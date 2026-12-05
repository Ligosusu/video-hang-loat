"""Tạo nội dung demo tổng hợp bằng Python stdlib và FFmpeg, không dùng stock asset."""
from __future__ import annotations

import csv
import subprocess
from pathlib import Path


def _ppm(path: Path, width: int, height: int, palette: tuple[tuple[int,int,int], tuple[int,int,int]], seed: int) -> None:
    # Gradient + decorative circles: deterministic synthetic artwork, not a third-party image.
    c1, c2 = palette
    data = bytearray()
    cx, cy = width * (0.52 if seed % 2 else 0.4), height * 0.4
    radius = min(width, height) * 0.26
    for y in range(height):
        t = y / max(1, height - 1)
        for x in range(width):
            blend = min(1.0, max(0.0, t * 0.72 + x / width * 0.28))
            rgb = [int(c1[i] * (1 - blend) + c2[i] * blend) for i in range(3)]
            dx, dy = x - cx, y - cy
            if dx*dx + dy*dy < radius*radius:
                glow = max(0.0, 1.0 - (dx*dx + dy*dy) ** 0.5 / radius)
                rgb = [min(255, int(v + glow * (30 + 8*i))) for i, v in enumerate(rgb)]
            # abstract card-like product silhouette
            if width*0.29 < x < width*0.71 and height*0.27 < y < height*0.65:
                if x < width*0.34 or x > width*0.66 or y < height*0.31 or y > height*0.61:
                    rgb = [min(255, v + 45) for v in rgb]
            data.extend(rgb)
    path.write_bytes(f"P6\n{width} {height}\n255\n".encode("ascii") + data)


def create_demo(directory: Path) -> dict[str, str]:
    directory.mkdir(parents=True, exist_ok=True)
    images = directory / "images"
    images.mkdir(exist_ok=True)
    palettes = [((21, 46, 76), (42, 122, 128)), ((78, 45, 73), (198, 117, 68)),
                ((31, 68, 53), (135, 151, 85))]
    for index, palette in enumerate(palettes, 1):
        ppm = images / f"product-{index}.ppm"
        png = images / f"product-{index}.png"
        _ppm(ppm, 720, 1280, palette, index)
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(ppm), str(png)], check=True)
        ppm.unlink(missing_ok=True)
    csv_path = directory / "products.csv"
    with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["tieu_de", "mo_ta", "gia"])
        writer.writeheader()
        writer.writerow({"tieu_de": "Bình giữ nhiệt Mộc", "mo_ta": "Giữ nóng 8 giờ · thép không gỉ", "gia": "249.000 ₫"})
        writer.writerow({"tieu_de": "Túi vải An Nhiên", "mo_ta": "Vải cotton dày · thân thiện môi trường", "gia": "159.000 ₫"})
        writer.writerow({"tieu_de": "Đèn bàn Ánh Mai", "mo_ta": "Ánh sáng dịu · thiết kế tối giản", "gia": "399.000 ₫"})
    music = directory / "background-demo.wav"
    if not music.exists():
        # A synthetic chord bed is used only as a technical test signal, not a commercial music track.
        source = "aevalsrc=0.08*sin(2*PI*196*t)+0.05*sin(2*PI*246.94*t)+0.035*sin(2*PI*293.66*t):s=48000:d=60"
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i", source,
                        "-ac", "2", "-c:a", "pcm_s16le", str(music)], check=True)
    logo = directory / "brand-logo.png"
    logo_text = directory / "brand-logo.txt"
    logo_text.write_text("Cờ Đầu", encoding="utf-8")
    font = Path(__file__).resolve().parents[1] / "assets" / "fonts" / "Roboto-Regular.ttf"
    if not logo.exists():
        vf = (f"drawbox=x=18:y=20:w=8:h=80:color=0x42D6C7:t=fill,"
              f"drawtext=fontfile='{font}':textfile='{logo_text}':fontsize=58:fontcolor=white:x=52:y=(h-text_h)/2")
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                        "color=c=0x153044:s=420x120:r=1:d=1", "-vf", vf, "-frames:v", "1", str(logo)], check=True)
    logo_text.unlink(missing_ok=True)
    return {"images": str(images), "csv": str(csv_path), "music": str(music), "logo": str(logo)}
