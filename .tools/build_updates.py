#!/usr/bin/env python3
"""これまでの更新（updates.html）を作る。新しい版は VERSIONS のいちばん上に足す。

例: python3 .tools/build_updates.py

NOTE: アプリの設定「このアプリについて」から開く。URL（updates.html）は変えない。
      App Store で公開された版だけを、公開された日（日本時間）で載せる。
      書くのは、使う人ができるようになったことだけ。作り方・直した中身は書かない（.claude/CLAUDE.md の文の決まり）。
"""
from pathlib import Path

from layout import FOOTER, STORE_URL, head

ROOT = Path(__file__).resolve().parent.parent

# (版, 公開日, 印, ひとこと, [できるようになったこと])  印: done / origin=はじまり
VERSIONS = [
    ("1.00.01", "2026年12月31日", "done", "気づいたその場で、すぐ書きとめられます。",
     ["材料や手順を押すだけで、その場で書きかえられます", "いつもの画面を触りながら、使い方を練習できます。レシピは変わりません",
      "本の「A」などの材料のまとまりを、写真からまとめて取り込めます", "ガイドの新着の数が、ひと目で読めます"]),
    ("1.0", "2026年12月28日", "origin", "HIDEN のはじまりです。",
     ["本や Web のレシピを、写真や URL から残せます", "人数に合わせた分量で作れます", "作った日の気づきを日記に残し、わが家の味に育てられます",
      "元のレシピとの違いを、色で見くらべられます"]),
]


def entry(version, day, mark, text, good):
    points = "".join(f"<li>{g}</li>" for g in good)
    return (f'<article class="step nopic {mark}"><div class="text"><time>{day}</time>'
            f'<h2>{version}</h2>\n<p>{text}</p>\n<ul class="good">{points}</ul></div></article>\n')


page = head("更新履歴｜HIDEN：家族のレシピ帳", "HIDEN のこれまでの更新です。") + f'''<main>
<h1>これまでの更新</h1>
<p>新しい順に並んでいます。最新の版は <a href="{STORE_URL}">App Store</a> から入手できます。</p>
<div class="diary">
{"".join(entry(*v) for v in VERSIONS)}</div>
</main>
''' + FOOTER
(ROOT / "updates.html").write_text(page, encoding="utf-8")
