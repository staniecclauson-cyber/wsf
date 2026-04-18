#!/usr/bin/env python3
"""将图片2覆盖到图片1左侧产品展示区域并输出 JPG。"""
from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="把图片2覆盖到图片1左侧产品展示位置")
    p.add_argument("image1", type=Path, help="底图（图片1）路径")
    p.add_argument("image2", type=Path, help="覆盖图（图片2）路径")
    p.add_argument("output", type=Path, help="输出 JPG 路径（建议 .jpg/.jpeg）")
    p.add_argument(
        "--region",
        default="0,80,780,930",
        help="目标区域 x1,y1,x2,y2（默认按你给的示例截图左侧产品区）",
    )
    return p.parse_args()


def parse_region(region_text: str) -> tuple[int, int, int, int]:
    parts = [v.strip() for v in region_text.split(",")]
    if len(parts) != 4:
        raise ValueError("region 必须是 x1,y1,x2,y2 四个整数")

    try:
        x1, y1, x2, y2 = [int(v) for v in parts]
    except ValueError as exc:
        raise ValueError("region 只能包含整数") from exc

    if x2 <= x1 or y2 <= y1:
        raise ValueError("region 必须满足 x2>x1 且 y2>y1")
    return x1, y1, x2, y2


def resize_cover(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """等比缩放并中心裁切，保证完整覆盖目标区域（不留白）。"""
    src_w, src_h = img.size
    scale = max(target_w / src_w, target_h / src_h)
    resized_w = int(round(src_w * scale))
    resized_h = int(round(src_h * scale))
    resized = img.resize((resized_w, resized_h), Image.Resampling.LANCZOS)

    left = max(0, (resized_w - target_w) // 2)
    top = max(0, (resized_h - target_h) // 2)
    right = left + target_w
    bottom = top + target_h
    return resized.crop((left, top, right, bottom))


def main() -> None:
    args = parse_args()
    x1, y1, x2, y2 = parse_region(args.region)

    base = Image.open(args.image1).convert("RGB")
    overlay = Image.open(args.image2).convert("RGB")

    w = x2 - x1
    h = y2 - y1
    overlay = resize_cover(overlay, w, h)
    base.paste(overlay, (x1, y1))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    output = args.output
    if output.suffix.lower() not in {".jpg", ".jpeg"}:
        output = output.with_suffix(".jpg")
    base.save(output, format="JPEG", quality=95, optimize=True)
    print(f"已输出: {output}")


if __name__ == "__main__":
    main()
