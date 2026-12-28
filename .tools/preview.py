#!/usr/bin/env python3
"""画像と CSS を埋め込んだ、1ファイルの確認用 HTML を作る（スマホに送って見るため）。

例: python3 .tools/preview.py .work/HIDEN_HP_preview.html
    python3 .tools/preview.py .work/HIDEN_HP_diary.html diary.html
"""
import base64
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://zackyuta.github.io/HIDEN_HP/"


def embed(m):
    kind = "png" if m[2].endswith("png") else "webp"
    return f'{m[1]}="data:image/{kind};base64,{base64.b64encode((ROOT / m[2]).read_bytes()).decode()}"'


page = (ROOT / (sys.argv[2] if len(sys.argv) > 2 else "index.html")).read_text(encoding="utf-8")
css = (ROOT / "styles.css").read_text(encoding="utf-8")
css = re.sub(r'(url)\("(images/[^"]+)"\)', lambda m: "url(" + embed(m).split("=", 1)[1] + ")", css)
page = page.replace('<link rel="stylesheet" href="styles.css">', f"<style>{css}</style>")
page = re.sub(r'(src|href)="(images/[^"]+)"', embed, page)
page = re.sub(r'href="(index|privacy|diary|ai-tips)\.html(#[a-z]+)?"', rf'href="{SITE}\1.html\2"', page)
out = Path(sys.argv[1])
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8")
