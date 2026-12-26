#!/usr/bin/env python3
"""スクリーンショットとアイコンから、HP 用の images/ を作る。

例: python3 .tools/build_images.py --app ../HIDEN --shots .work/screenshots
"""
import argparse
from pathlib import Path

from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "images"
WIDTH = 720
ICON = "HIDEN/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png"
# 出力名: (元の画像, 切り取る範囲。None は全体)
SHOTS = {
    "home": ("01_home.png", (0, 325, 1320, 2290)),
    "recipe": ("02_detail.png", None),
    "changes": ("03_changes.png", (0, 150, 1320, 2110)),
    # NOTE: 手順の「変更」の札がつぶれて写っているので、材料までで切る。撮り直したら広げてよい
    "diff": ("04_diff.png", (0, 150, 1320, 1190)),
    "cooking": ("05_cooking.png", None),
    "diary": ("06_diary.png", None),
}

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("--app", type=Path, required=True, help="HIDEN（アプリ）のリポジトリ")
p.add_argument("--shots", type=Path, required=True, help="スクリーンショットのフォルダ")
a = p.parse_args()
OUT.mkdir(exist_ok=True)
for name, (src, box) in SHOTS.items():
    im = Image.open(a.shots / src).convert("RGB")
    im = im.crop(box) if box else im
    im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS).save(OUT / f"{name}.webp", quality=84)
Image.open(a.app / ICON).convert("RGB").resize((192, 192), Image.LANCZOS).save(OUT / "icon.png")
