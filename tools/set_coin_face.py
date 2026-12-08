#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replace the photos on the front and back of the glass coins.

The two photos are embedded in index.html as `COIN_FACE_FRONT_URL` and
`COIN_FACE_BACK_URL` (448×448 JPEG data URLs). This script crops/resizes the
two source photos and swaps those data URLs in place.

Usage:
  python3 tools/set_coin_face.py
  python3 tools/set_coin_face.py --front 正面.jpg --back 背面.jpg
  python3 tools/set_coin_face.py --front 正面.jpg --front-crop 200,220,1100,1120

Crops are x,y,w,h in source pixels. If --back-crop is omitted the back photo
is centre-cropped to a square. The back face is mirrored in the shader, so the
script keeps the image itself unflipped and the coin shows it the right way.
"""

from __future__ import annotations

import argparse
import base64
import io
import re
import shutil
import time
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
HTML = ROOT / "index.html"
DEFAULT_FRONT = ROOT / "examples" / "coin-faces" / "front.jpg"
DEFAULT_BACK = ROOT / "examples" / "coin-faces" / "back.jpg"
FRONT_PATTERN = re.compile(r"const COIN_FACE_FRONT_URL = 'data:image/jpeg;base64,[^']*';")
BACK_PATTERN = re.compile(r"const COIN_FACE_BACK_URL = 'data:image/jpeg;base64,[^']*';")


def parse_crop(value: str) -> tuple[int, int, int, int]:
    parts = [int(p.strip()) for p in value.split(",")]
    if len(parts) != 4 or parts[2] <= 0 or parts[3] <= 0:
        raise argparse.ArgumentTypeError("crop 格式为 x,y,w,h，例如 200,220,1100,1120")
    return tuple(parts)  # type: ignore[return-value]


def prepare(path: Path, crop: tuple[int, int, int, int] | None, size: int, quality: int) -> tuple[bytes, str]:
    if not path.is_file():
        raise FileNotFoundError(path)
    with Image.open(path) as im:
        photo = im.convert("RGB")
        if crop is None:
            side = min(photo.width, photo.height)
            x = (photo.width - side) // 2
            y = (photo.height - side) // 2
            crop = (x, y, side, side)
        x, y, w, h = crop
        if x < 0 or y < 0 or x + w > photo.width or y + h > photo.height:
            raise ValueError(f"crop {crop} 超出图片尺寸 {photo.width}×{photo.height}")
        face = photo.crop((x, y, x + w, y + h)).resize((size, size), Image.LANCZOS)
    buf = io.BytesIO()
    face.save(buf, "JPEG", quality=quality, optimize=True)
    return buf.getvalue(), path.name


def main() -> int:
    parser = argparse.ArgumentParser(description="换掉硬币正反面的照片")
    parser.add_argument("--front", "--source", dest="front", default=str(DEFAULT_FRONT), help="正面照片")
    parser.add_argument("--front-crop", "--crop", dest="front_crop", type=parse_crop, default=(200, 220, 1100, 1120), help="正面裁切 x,y,w,h")
    parser.add_argument("--back", dest="back", default=str(DEFAULT_BACK), help="背面照片（默认居中裁方）")
    parser.add_argument("--back-crop", dest="back_crop", type=parse_crop, default=None, help="背面裁切 x,y,w,h；不填则居中裁方")
    parser.add_argument("--size", type=int, default=448, help="输出边长（默认 448）")
    parser.add_argument("--quality", type=int, default=88, help="JPEG 质量（默认 88）")
    parser.add_argument("--dry-run", action="store_true", help="只预览，不写 index.html")
    parser.add_argument("--no-backup", action="store_true", help="不生成 index.html.<时间>.bak")
    args = parser.parse_args()

    front_path = Path(args.front)
    back_path = Path(args.back)
    if not front_path.is_absolute():
        front_path = ROOT / front_path
    if not back_path.is_absolute():
        back_path = ROOT / back_path

    try:
        front_data, front_name = prepare(front_path, args.front_crop, args.size, args.quality)
        back_data, back_name = prepare(back_path, args.back_crop, args.size, args.quality)
    except (FileNotFoundError, ValueError) as exc:
        print(f"[error] {exc}")
        return 1

    front_b64 = base64.b64encode(front_data).decode("ascii")
    back_b64 = base64.b64encode(back_data).decode("ascii")
    front_line = f"const COIN_FACE_FRONT_URL = 'data:image/jpeg;base64,{front_b64}';"
    back_line = f"const COIN_FACE_BACK_URL = 'data:image/jpeg;base64,{back_b64}';"

    html = HTML.read_text(encoding="utf-8")
    if len(FRONT_PATTERN.findall(html)) != 1 or len(BACK_PATTERN.findall(html)) != 1:
        print("[error] index.html 里没有找到唯一的 COIN_FACE_FRONT_URL / COIN_FACE_BACK_URL")
        return 1

    new_html = FRONT_PATTERN.sub(lambda _: front_line, html, count=1)
    new_html = BACK_PATTERN.sub(lambda _: back_line, new_html, count=1)

    print(f"[ok] 正面 {front_name}: {len(front_data):,} B, base64 {len(front_b64):,} 字符")
    print(f"[ok] 背面 {back_name}: {len(back_data):,} B, base64 {len(back_b64):,} 字符")

    if args.dry_run:
        print("[dry] 未写入 index.html")
        return 0

    if not args.no_backup:
        stamp = time.strftime("%Y%m%d-%H%M%S")
        backup = HTML.with_name(f"index.html.{stamp}.bak")
        shutil.copy2(HTML, backup)
        print(f"[bak] {backup.name}")

    HTML.write_text(new_html, encoding="utf-8")
    print(f"[ok] 已更新 index.html（{len(html):,} → {len(new_html):,} 字符），刷新页面即可。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
