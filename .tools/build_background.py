#!/usr/bin/env python3
"""アプリの紙の画像（LaunchPaper）から、上下左右につないでも継ぎ目の見えない背景 images/paper.webp を作る。

例: python3 .tools/build_background.py --app ../HIDEN
"""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "images/paper.webp"
SRC = "HIDEN/Resources/Assets.xcassets/Launch/LaunchPaper.imageset/LaunchPaper.jpeg"
PAPER = (244, 230, 203)   # 紙の地の色。文字が読みやすいよう、元より明るくする
FLATTEN = 130             # これより大きな明るさのムラ（中央の光・四隅の影）をならす（px）
CONTRAST = 1.15           # 繊維・しわの濃さ
LIMIT = 34                # 目立つしみを抑える（つないだとき、同じしみの繰り返しに見えないように）
OVERLAP_Y, OVERLAP_X = 320, 160   # 端を重ねてなじませる幅（px）


def wrap(a, overlap):
    """上端に下端を重ねて、縦につながるようにする（質感が薄まらないよう、二乗和が1になる重みで混ぜる）"""
    t = np.linspace(0, np.pi / 2, overlap, dtype=np.float32)[:, None, None]
    body = a[:-overlap].copy()
    body[:overlap] = a[:overlap] * np.sin(t) + a[-overlap:] * np.cos(t)
    return body


p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("--app", type=Path, required=True, help="HIDEN（アプリ）のリポジトリ")
a = p.parse_args()
src = np.array(Image.open(a.app / SRC).convert("RGB")).astype(np.float32)
detail = (src - cv2.GaussianBlur(src, (0, 0), FLATTEN, borderType=cv2.BORDER_REFLECT)) * CONTRAST
detail = LIMIT * np.tanh(detail / LIMIT)
detail = wrap(detail, OVERLAP_Y)
detail = wrap(detail.transpose(1, 0, 2), OVERLAP_X).transpose(1, 0, 2)
out = np.clip(detail + np.array(PAPER, np.float32), 0, 255).astype(np.uint8)
Image.fromarray(out).save(OUT, quality=62, method=6)
seam = np.abs(out[0].astype(int) - out[-1]).mean(), np.abs(out[:, 0].astype(int) - out[:, -1]).mean()
inner = np.abs(np.diff(out.astype(int), axis=0)).mean(), np.abs(np.diff(out.astype(int), axis=1)).mean()
print(f"{out.shape[1]}x{out.shape[0]} {OUT.stat().st_size // 1024} KB / つなぎ目の段差 縦 {seam[0]:.1f}・横 {seam[1]:.1f}（紙の中の隣どうし 縦 {inner[0]:.1f}・横 {inner[1]:.1f}）")
