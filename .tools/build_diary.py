#!/usr/bin/env python3
"""開発日記（diary.html）を作る。新しい出来事は ENTRIES のいちばん上に足す。

例: python3 .tools/build_diary.py

NOTE: 書くのは、あった出来事と、使う人にとって何が変わったかだけ（.claude/CLAUDE.md の文の決まり）。
      日付と出来事は、記録（HIDEN の docs/00-history.md と git の履歴）で確かめたものだけを書く。
"""
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent

# (日付, 印, 見出し, 本文)  印: done=できたこと / branch=見た目や言葉の見直し / origin=はじまり
ENTRIES = [
    ("2026-12-26", "done", "ホームページを開きました", "HIDEN でできることと、よくあるご質問をまとめました。"),
    ("2026-12-21", "branch", "うさぎの絵巻ができました", "アプリを開くと、うさぎたちがパンを焼く絵巻が流れ、作り方が手書きで書き込まれていきます。"),
    ("2026-12-19", "done", "手順に写真を付けられるようになりました", "手順ごとに写真とメモを残し、レシピの表紙も選べます。"),
    ("2026-12-18", "done", "「取り込み待ち」ができました", "ほかのアプリから送ったレシピがひとつの一覧に並び、あとからゆっくり取り込めます。"),
    ("2026-12-13", "done", "写真の使う部分だけを選べるようになりました", "本のページに別のレシピが並んでいても、作りたいほうだけを囲んで取り込めます。"),
    ("2026-12-12", "branch", "言葉をすべて見直しました", "画面の言葉を、「変更」「アレンジ」「元レシピ」のような、台所で使う言葉に改めました。"),
    ("2026-12-12", "branch", "名前は、海外でも「HIDEN」", "英語の hidden と、音も意味もどこか似ています。同じ名前のまま使うことに決めました。"),
    ("2026-12-11", "done", "AI に聞いたレシピも取り込めるように", "お好きな AI の答えを貼るか、共有ボタンで送ると、同じレシピ帳に並びます。"),
    ("2026-12-07", "done", "「レシピの日記」になりました", "作った日だけでなく、食べた日や、ふと思いついた日にも書けます。"),
    ("2026-11-22", "done", "はじめて動きました", "取り込んで、作って、日記をつけて、変えた所を見る。ひと通りのことができるようになりました。"),
    ("2026-11-21", "branch", "見た目は「ぽってり」に", "3つの案から、丸くてやわらかい見た目を選びました。レシピの家系図も、このとき生まれました。"),
    ("2026-11-21", "origin", "はじまり", "本やホームページで見つけたレシピを、作るたびに育てていきたい。そこから HIDEN が始まりました。"),
]


def entry(day, mark, title, text):
    year, month, date = (int(v) for v in day.split("-"))
    return (f'<article class="step nopic {mark}"><div class="text"><time datetime="{day}">{year}年{month}月{date}日</time>'
            f'<h2>{title}</h2>\n<p>{text}</p></div></article>\n')


width, height = Image.open(ROOT / "images/emaki.webp").size
page = f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>開発日記｜HIDEN：家族のレシピ帳</title>
<meta name="description" content="家族のレシピ帳 HIDEN ができるまでの日記です。">
<link rel="icon" href="images/icon.png">
<link rel="stylesheet" href="styles.css">
</head>
<body class="home">
<header class="bar">
<a class="brand" href="index.html"><img src="images/icon.png" width="40" height="40" alt="">HIDEN</a>
<nav><a href="index.html#guide">できること</a><a href="index.html#faq">よくある質問</a></nav>
</header>
<main>
<h1>開発日記</h1>
<p>HIDEN ができるまでの、小さな記録です。新しい順に並んでいます。</p>
<div class="emaki" tabindex="0" role="region" aria-label="うさぎの絵巻。横に動かして見られます"><img src="images/emaki.webp" width="{width}" height="{height}" alt="うさぎたちが粉をふるい、水を注ぎ、生地をこね、かまどでパンを焼き、できあがりを喜んで食べる絵巻"></div>
<div class="diary">
{"".join(entry(*e) for e in ENTRIES)}</div>
</main>
<footer><p><a href="index.html">HIDEN のホームページ</a></p><p><a href="privacy.html">プライバシーポリシー</a></p><p>© 2026 HIDEN</p></footer>
</body>
</html>
'''
(ROOT / "diary.html").write_text(page, encoding="utf-8")
