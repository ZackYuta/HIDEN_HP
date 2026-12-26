#!/usr/bin/env python3
"""スクリーンショットに写っている名前を、アプリと同じ書体で別の名前に描き直す。

例:
  python3 .tools/rename_in_screenshots.py --app ../HIDEN --out .work/screenshots \\
      --rename 元の名前=新しい名前 --rename 元の名前2=新しい名前2

NOTE: このリポジトリは公開なので、元の名前はここに書かず、実行するときに渡す。
"""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SHOTS = "appstore/screenshots/ja/APP_IPHONE_67"
FONT = "HIDEN/Resources/Fonts/MPLUSRounded1c-{}.ttf"
WEIGHTS = ("Medium", "Bold", "ExtraBold")
NAME_SIZES = range(28, 48)       # 名前の文字の大きさ（px）
INITIAL_SIZES = range(44, 64)    # 丸い印の中の頭文字の大きさ（px）
THRESHOLD = 0.90                 # 一致とみなす値（1.0 が完全一致）
NEAR = 25                        # これより近い一致は同じ文字とみなす（px）
FOLLOW_GAP = 30                  # 名前の右にこの幅以内で続く文字は、一緒にずらす（px）
DATE_GAP = 17                    # 日付と名前のすき間はこれ以内。その左の「×」や線は動かさない（px）
CENTERED = ("Medium", 34)        # 家系図の点の上の文字（この太さで、この大きさ以下）は中央ぞろえ
GROW_LEFT = ("ExtraBold", 34)     # 家系図の枝の横の文字は、右の枝にぶつからないよう左へ広げる
GROW_LEFT_DATE = 0.50            # そのとき日付を左へずらす量（増えた幅に対する割合）。左の「×」に付かないよう控えめにする
GROW_LEFT_NAME = 0.68            # 同じく、名前を左へずらす量。日付との間を少し詰める
PAD = 2


def font(app, weight, size):
    return ImageFont.truetype(str(app / FONT.format(weight)), size)


def template(f, text):
    l, t, r, b = f.getbbox(text)
    m = Image.new("L", (r - l + PAD * 2, b - t + PAD * 2), 255)
    ImageDraw.Draw(m).text((PAD - l, PAD - t), text, font=f, fill=0)
    return np.array(m)


def find(gray, app, text, sizes):
    """text の (一致, x, y, 太さ, 大きさ, 幅, 高さ) の一覧"""
    hits = []
    for w in WEIGHTS:
        for s in sizes:
            t = template(font(app, w, s), text)
            r = cv2.matchTemplate(gray, t, cv2.TM_CCOEFF_NORMED)
            hits += [(float(r[y, x]), int(x), int(y), w, s, t.shape[1], t.shape[0])
                     for y, x in zip(*np.where(r > THRESHOLD))]
    kept = []
    for h in sorted(hits, reverse=True):
        if all(abs(h[1] - k[1]) > NEAR or abs(h[2] - k[2]) > NEAR for k in kept):
            kept.append(h)
    return kept


def text_run(a, x, y, h, bg, step, limit):
    """x から step の向きに続く文字の端（limit より広いすき間で止まる）"""
    end, gap = x, 0
    while 0 <= x < a.shape[1] and gap < limit:
        ink = np.abs(a[y:y + h, x].astype(int) - bg).sum(axis=1).max() > 60
        gap = 0 if ink else gap + 1
        end = x if ink else end
        x += step
    return end


def replace(im, app, hit, old, new):
    _, x, y, weight, size, w, h = hit
    f = font(app, weight, size)
    a = np.array(im)
    bg = a[y, x].astype(int)
    region = a[y:y + h, x:x + w].reshape(-1, 3)
    ink = tuple(int(v) for v in region[np.abs(region.astype(int) - bg).sum(axis=1).argmax()])
    delta = round(f.getlength(new) - f.getlength(old))
    bbox = f.getbbox(old)
    ox, oy = x + PAD - bbox[0], y + PAD - bbox[1]
    top, height = y - 6, h + 12
    if delta:
        centered = weight == CENTERED[0] and size <= CENTERED[1]
        grow_left = weight == GROW_LEFT[0] and size <= GROW_LEFT[1]
        if centered or grow_left:
            shift = delta // 2 if centered else round(delta * GROW_LEFT_NAME)
            date_shift = shift if centered else round(delta * GROW_LEFT_DATE)
            left = text_run(a, x - 1, y, h, bg, -1, DATE_GAP)
            part = im.crop((left, top, x, top + height))
            im.paste(tuple(int(v) for v in bg), (left, top, x, top + height))
            im.paste(part, (left - date_shift, top))
            im.paste(tuple(int(v) for v in bg), (x - date_shift, top, x + w, top + height))
            ox -= shift
        else:
            right = text_run(a, x + w, y, h, bg, 1, FOLLOW_GAP) + 1
            if right > x + w + 1:
                part = im.crop((x + w, top, right, top + height))
                im.paste(tuple(int(v) for v in bg), (x + w, top, right, top + height))
                im.paste(part, (x + w + delta, top))
    im.paste(tuple(int(v) for v in bg), (x, y, x + w, y + h))
    ImageDraw.Draw(im).text((ox, oy), new, font=f, fill=ink)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--app", type=Path, required=True, help="HIDEN（アプリ）のリポジトリ")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--rename", action="append", required=True, metavar="元=新")
    args = p.parse_args()
    pairs = [r.split("=", 1) for r in args.rename]
    args.out.mkdir(parents=True, exist_ok=True)
    for src in sorted((args.app / SHOTS).glob("*.png")):
        im = Image.open(src).convert("RGB")
        gray = np.array(im.convert("L"))
        # 先に全部の位置を探してから描く（描いた文字を拾わないため）
        jobs = [(h, o, n) for o, n in pairs for h in find(gray, args.app, o, NAME_SIZES)]
        jobs += [(h, o[0], n[0]) for o, n in pairs for h in find(gray, args.app, o[0], INITIAL_SIZES)
                 if h[3] == "ExtraBold" and h[0] > 0.98]
        for h, o, n in jobs:
            replace(im, args.app, h, o, n)
        im.save(args.out / src.name)
        print(f"{src.name}: {len(jobs)} か所")


if __name__ == "__main__":
    main()
