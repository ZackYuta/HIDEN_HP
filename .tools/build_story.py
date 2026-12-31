#!/usr/bin/env python3
"""作った想いのページ（story.html・story-en.html）を作る。文は story.py を直す。

例: python3 .tools/build_story.py
"""
from pathlib import Path

import story
from layout import FOOTER, FOOTER_EN, head

ROOT = Path(__file__).resolve().parent.parent
PAIR = ("story.html", "story-en.html")


def body(title, groups):
    return f'<main class="story">\n<h1>{title}</h1>\n{story.paragraphs(groups)}</main>\n'


(ROOT / PAIR[0]).write_text(
    head(f"{story.JA_TITLE}｜HIDEN：家族のレシピ帳", "HIDEN という名前と、このアプリに込めた想いです。", pair=PAIR)
    + body(story.JA_TITLE, story.JA) + FOOTER, encoding="utf-8")
(ROOT / PAIR[1]).write_text(
    head(f"{story.EN_TITLE} | HIDEN: Family Recipe Book", "The name HIDEN, and why I made this app.", lang="en", pair=PAIR)
    + body(story.EN_TITLE, story.EN) + FOOTER_EN, encoding="utf-8")
