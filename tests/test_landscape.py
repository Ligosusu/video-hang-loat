import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from PIL import Image, ImageDraw, ImageOps

from engine.cli import TEMPLATES, build_parser, command_render, run_batch
from engine.config import load_config
from engine.landscape import detect_landscape_regions


ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures-landscape-sunset.jpg"


class LandscapeEngineTests(unittest.TestCase):
    def test_landscape_is_registered_and_uses_the_uploaded_photo_fixture(self):
        self.assertIn("phong_canh", TEMPLATES)
        self.assertTrue(FIXTURE.is_file())
        self.assertGreater(FIXTURE.stat().st_size, 10_000)

    def test_cli_landscape_defaults_to_thirty_seconds_without_uploaded_music(self):
        with tempfile.TemporaryDirectory(prefix="vhl-landscape-cli-test-") as temporary:
            root = Path(temporary)
            csv_path = root / "one.csv"
            csv_path.write_text("tieu_de,mo_ta,gia\nPhong cảnh,,\n", encoding="utf-8")
            image_dir = root / "images"
            image_dir.mkdir()
            output_dir = root / "out"
            output_dir.mkdir()
            args = build_parser().parse_args([
                "render", "--template", "phong_canh", "--csv", str(csv_path),
                "--images", str(image_dir), "--output", str(output_dir),
            ])
            self.assertIsNone(args.music)
            with patch("engine.cli.run_batch", return_value=([], {"errors": []})) as mocked:
                self.assertEqual(command_render(args), 0)
            config = mocked.call_args.args[2]
            self.assertEqual(config["duration_seconds"], 30.0)
            self.assertEqual(config["fps"], 24)
            self.assertEqual(config["workers"], 1)
            self.assertFalse(config["narration"]["enabled"])
            self.assertFalse(config["subtitles"]["enabled"])

    def test_region_segmentation_detects_water_and_protects_a_boat_silhouette(self):
        width, height = 360, 240
        rgb = np.zeros((height, width, 3), dtype=np.uint8)
        for y in range(height):
            if y < 100:
                rgb[y, :, :] = (105 + y // 12, 150 + y // 24, 190)
            elif y < 180:
                rgb[y, :, :] = (198, 165, 105)
            else:
                rgb[y, :, :] = (165, 140, 105)
        # A high-contrast boat hull and mast on calm water.
        canvas = Image.fromarray(rgb)
        draw = ImageDraw.Draw(canvas)
        draw.polygon([(145, 127), (207, 127), (194, 141), (156, 141)], fill=(15, 35, 42))
        draw.line((176, 110, 176, 127), fill=(18, 30, 34), width=3)
        regions = detect_landscape_regions(np.asarray(canvas))
        self.assertGreater(regions["water_fraction"], 0.08)
        self.assertTrue(90 <= regions["horizon_y"] <= 112)
        self.assertTrue(160 <= regions["shore_y"] <= 195)
        # The dilated high-contrast protection mask includes the hull and mast interior.
        self.assertTrue(regions["protected_mask"][132, 176])
        self.assertFalse(regions["water_mask"][132, 176])

    def test_batch_render_outputs_moving_portrait_video_and_normalized_ballad(self):
        self.assertTrue(FIXTURE.is_file(), "copy the supplied landscape fixture into tests/")
        with tempfile.TemporaryDirectory(prefix="vhl-landscape-test-") as temporary:
            root = Path(temporary)
            image_dir = root / "images"
            image_dir.mkdir()
            source = image_dir / "landscape.jpg"
            source.write_bytes(FIXTURE.read_bytes())
            config = load_config(None)
            config.update({
                "preset": "9:16", "fps": 12, "duration_seconds": 3,
                "audio_lufs": -15.0, "audio_true_peak_db": -1.5, "audio_lra": 11.0,
                "x264_preset": "ultrafast", "video_crf": 25,
                "landscape_max_dimension": 256, "workers": 1,
                "temp_dir": str(root / "tmp"),
            })
            config["narration"]["enabled"] = False
            config["subtitles"]["enabled"] = False
            results, stats = run_batch(
                [{"_index": "1", "tieu_de": "should-never-be-rendered-as-text"}],
                "phong_canh", config, image_dir, root / "unused-track.wav", root / "out", workers=1,
            )
            self.assertFalse(stats["errors"])
            self.assertEqual(len(results), 1)
            item = results[0]
            output = Path(item["path"])
            self.assertTrue(output.is_file())
            self.assertFalse(item["has_narration"])
            self.assertFalse(item["has_subtitles"])
            self.assertEqual(item["audio_style"], "offline-instrumental-ballad")
            self.assertLessEqual(abs(float(item["analysis"]["input_i"]) + 15.0), 1.0)
            self.assertGreater(item["landscape"]["water_fraction"], 0.03)
            self.assertGreater(item["landscape"]["protected_water_fraction"], 0.10)

            probe = subprocess.run(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,avg_frame_rate",
                 "-of", "json", str(output)], capture_output=True, text=True, check=True,
            )
            media = json.loads(probe.stdout)
            streams = media["streams"]
            video = next(stream for stream in streams if stream["codec_type"] == "video")
            audio = next(stream for stream in streams if stream["codec_type"] == "audio")
            self.assertAlmostEqual(float(media["format"]["duration"]), 3.0, delta=0.15)
            self.assertGreater(video["height"], video["width"])
            self.assertLess(abs(video["width"] / video["height"] - 9 / 16), 0.01)
            self.assertEqual(audio["codec_type"], "audio")

            # Confirm real frame-to-frame changes inside the detector's actual water mask.
            with Image.open(source) as original:
                oriented = ImageOps.exif_transpose(original).convert("RGB")
                landscape_frame = ImageOps.fit(oriented, (video["width"], video["height"]),
                                               method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
            water_mask = detect_landscape_regions(np.asarray(landscape_frame))["water_mask"]
            self.assertGreater(float(water_mask.mean()), 0.03)

            def frame_at(seconds):
                proc = subprocess.run(
                    ["ffmpeg", "-v", "error", "-ss", str(seconds), "-i", str(output), "-frames:v", "1",
                     "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"],
                    capture_output=True, check=True,
                )
                return np.frombuffer(proc.stdout, dtype=np.uint8).reshape(video["height"], video["width"], 3)

            first, later = frame_at(0.3), frame_at(2.3)
            water_delta = np.abs(first.astype(np.int16) - later.astype(np.int16))[water_mask].mean()
            self.assertGreater(water_delta, 1.0, "the water region should visibly change over time")


if __name__ == "__main__":
    unittest.main()
