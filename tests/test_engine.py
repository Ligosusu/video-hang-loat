import tempfile
import unittest
from pathlib import Path

from engine.cli import read_rows, run_batches
from engine.config import PRESETS, choose_workers, load_config
from engine.renderer import _two_pass_loudnorm_video
from engine.speech import script_for_row, write_karaoke_ass
from unittest.mock import patch


class EngineTests(unittest.TestCase):
    def test_platform_presets(self):
        self.assertEqual(PRESETS["9:16"], {"width": 1080, "height": 1920})
        self.assertEqual(PRESETS["16:9"], {"width": 1920, "height": 1080})
        self.assertEqual(PRESETS["1:1"], {"width": 1080, "height": 1080})

    def test_workers_obey_cpu_and_ram_caps(self):
        cfg = {"ram_reserve_gb": 1.0, "ram_per_worker_gb": 2.0, "workers": None}
        count, detail = choose_workers(cfg, requested=99)
        self.assertLessEqual(count, detail["cpu_count"])
        self.assertLessEqual(count, detail["ram_cap_workers"])
        self.assertGreaterEqual(count, 1)

    def test_csv_schema(self):
        from pathlib import Path
        sample = Path(__file__).resolve().parents[1] / "assets" / "demo" / "products.csv"
        if sample.exists():
            rows = read_rows(sample)
            self.assertTrue(rows)
            self.assertIn("tieu_de", rows[0])

    def test_config_default(self):
        cfg = load_config(None)
        self.assertEqual(cfg["audio_lufs"], -15.0)
        self.assertEqual(cfg["preset"], "9:16")
        self.assertFalse(cfg["narration"]["enabled"])

    def test_csv_narration_column_overrides_composed_text(self):
        settings = {"text_column": "loi_thoai", "include_title": True, "include_description": True}
        row = {"tieu_de": "Tiêu đề", "mo_ta": "Mô tả", "loi_thoai": "Câu thoại do CSV chỉ định."}
        self.assertEqual(script_for_row(row, settings), "Câu thoại do CSV chỉ định.")
        del row["loi_thoai"]
        self.assertEqual(script_for_row(row, settings), "Tiêu đề. Mô tả")

    def test_karaoke_word_cues_cover_exact_audio_window(self):
        with tempfile.TemporaryDirectory() as tmp:
            caption = Path(tmp) / "caption.ass"
            cues = write_karaoke_ass("Xin chào tiếng Việt.", 2.5, caption, offset=0.8,
                                     playres_x=480, playres_y=854)
            self.assertEqual([cue["word"] for cue in cues], ["Xin", "chào", "tiếng", "Việt."])
            self.assertAlmostEqual(cues[0]["start"], 0.8)
            self.assertAlmostEqual(cues[-1]["end"], 3.3)
            for left, right in zip(cues, cues[1:]):
                self.assertAlmostEqual(left["end"], right["start"], places=3)
            ass = caption.read_text(encoding="utf-8-sig")
            self.assertIn("\\kf", ass)
            self.assertIn("PlayResX: 480", ass)
            self.assertIn("PlayResY: 854", ass)

    def test_two_pass_loudnorm_uses_measurements_and_checks_final_aac(self):
        initial = {"input_i": "-16.26", "input_tp": "-1.47", "input_lra": "2.10",
                   "input_thresh": "-26.61", "target_offset": "0.42"}
        final = {"input_i": "-15.02", "input_tp": "-1.89", "input_lra": "1.80",
                 "input_thresh": "-25.40", "target_offset": "0.02"}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            video = root / "source.mp4"
            video.write_bytes(b"before")
            commands = []

            def fake_ffmpeg(command, label):
                commands.append(command)
                Path(command[-1]).write_bytes(b"normalized")
                return "ok"

            with patch("engine.renderer._measure_loudnorm", side_effect=[initial, final]), \
                    patch("engine.renderer._ffmpeg", side_effect=fake_ffmpeg):
                measured, passes, _ = _two_pass_loudnorm_video(video, root, 6.5, -15.0, -1.5, 11.0, "QA")
            self.assertEqual(passes, 1)
            self.assertEqual(measured, final)
            self.assertIn("measured_I=-16.26", commands[0][commands[0].index("-af") + 1])
            self.assertIn("linear=true", commands[0][commands[0].index("-af") + 1])
            self.assertEqual(commands[0][commands[0].index("-c:v") + 1], "copy")
            self.assertEqual(video.read_bytes(), b"normalized")

    def test_run_batches_is_sequential_and_emits_boundary_before_next_chunk(self):
        rows = [{"_index": str(i), "tieu_de": f"Video {i}"} for i in range(1, 6)]
        events = []
        invoked_chunks = []
        def fake_run_batch(chunk, template, config, images, music, out, workers, progress_callback=None):
            indices = [int(row["_index"]) for row in chunk]
            if invoked_chunks:
                previous_end = invoked_chunks[-1][-1]
                self.assertIn(("batch", "completed", (previous_end + 1) // 2),
                              [(e.get("stage"), e.get("status"), e.get("batch_number")) for e in events])
            invoked_chunks.append(indices)
            results = [{"index": index, "path": f"{index}.mp4"} for index in indices]
            return results, {"errors": [], "effective_workers": workers or 1,
                             "tts_elapsed_seconds": 0.25, "jobs": len(chunk)}
        with tempfile.TemporaryDirectory() as tmp, patch("engine.cli.run_batch", side_effect=fake_run_batch):
            results, stats = run_batches(rows, "text_video", {}, None, Path(tmp) / "music.wav",
                                         Path(tmp) / "out", batch_size=2, workers=2,
                                         progress_callback=events.append)
        self.assertEqual(invoked_chunks, [[1, 2], [3, 4], [5]])
        boundaries = [(event["batch_number"], event["status"]) for event in events if event["stage"] == "batch"]
        self.assertEqual(boundaries, [(1, "running"), (1, "completed"),
                                      (2, "running"), (2, "completed"),
                                      (3, "running"), (3, "completed")])
        self.assertEqual([result["index"] for result in results], [1, 2, 3, 4, 5])
        self.assertEqual(stats["batch_count"], 3)
        self.assertEqual([batch["batch_size"] for batch in stats["batches"]], [2, 2, 1])


if __name__ == "__main__":
    unittest.main()
