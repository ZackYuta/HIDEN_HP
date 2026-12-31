#!/usr/bin/env python3
"""英語のトップページ（en.html）を作る。index.html の要点だけを載せる。

例: python3 .tools/build_en.py

NOTE: アプリの画面は日本語だけなので、そのことを最初の画面に書く。ボタンの名前を使う説明は載せない。
"""
from pathlib import Path

from PIL import Image

import story
from layout import FOOTER_EN, STORE_URL, head

ROOT = Path(__file__).resolve().parent.parent

# (id, 印, 見出し, ひとこと, [できること], [(画像, 説明)])
STEPS = [
    ("import", "origin", "Save a recipe", "From a book, a website, or an answer from your favorite AI. The original is always there.",
     ["Snap a page of a cookbook or the back of a package", "Keep a recipe from a web page you like", "Note which book it came from"], []),
    ("cook", "done", "Cook", "Ingredients and steps sit side by side, and the screen stays on while you cook.",
     ["Change the servings, and the amounts change with them", "See what to do next at a glance"],
     [("cooking", "The cooking screen, with ingredients at 1.5 times and the first step")]),
    ("grow", "done", "Remember it for next time", "“Less sugar next time.” That thought becomes part of the recipe.",
     ["Keep photos and notes from the day you cooked", "Open it next time with the amounts you settled on", "Try a new version and keep the old favorite"],
     [("diary", "A recipe diary, with ratings and notes for each day")]),
    ("compare", "done", "See what changed", "Look back at when, and how, it came to taste the way it does now.",
     ["Compare with the original, with changes in color", "Find other recipes that share the same tip"],
     [("changes", "The list of changes to a butter cake recipe"), ("diff", "A comparison with sugar changed from 80 g to 60 g")]),
    ("find", "branch", "Find it fast", "The recipe you want to make is right there.",
     ["Pin your favorites to the home screen", "Search by dish or by ingredient"], [("home", "The home screen, with cards of often-made recipes")]),
]


def image(name, alt, lazy=' loading="lazy"'):
    width, height = Image.open(ROOT / f"images/{name}.webp").size
    return f'<img src="images/{name}.webp" width="{width}" height="{height}" alt="{alt}"{lazy}>'


def step(anchor, mark, title, lead, points, pictures):
    shots = f'<div class="shots">{"".join(image(*p) for p in pictures)}</div>' if pictures else ""
    return (f'<section class="step {mark}{"" if pictures else " nopic"}" id="{anchor}">\n<div class="text"><h3>{title}</h3>\n<p>{lead}</p>\n'
            f'<ul class="good">{"".join(f"<li>{p}</li>" for p in points)}</ul></div>\n{shots}\n</section>\n')


page = head("HIDEN: Family Recipe Book", "A family recipe book that grows a little every time you cook.", lang="en", pair=("index.html", "en.html")) + f'''<main>
<section class="hero">
<div>
<h1>Every time you cook, it becomes more yours.</h1>
<p>HIDEN is a family recipe book.</p>
<p>Add your small changes and tips each time, like a secret sauce topped up over the years.</p>
<p class="get"><a class="store" href="{STORE_URL}">Download on the App Store</a><span>Free, for iPhone. The app is in Japanese.</span></p>
</div>
<div class="shots">{image("recipe", "A butter cake recipe, with every change since the original joined by one line", "")}</div>
</section>

<section class="idea">
<h2>A family tree for your recipes</h2>
<p>A butter cake from a book, with the sugar cut from 80 g to 60 g.</p>
<p>One line joins every change, all the way to your family’s own taste.</p>
</section>

<section class="idea" id="story">
<h2>{story.EN_TITLE}</h2>
{story.paragraphs(story.EN[:2])}<p><a href="story-en.html">Read more</a></p>
</section>

<section id="guide">
<h2>What you can do</h2>
<div class="line">
{"".join(step(*s) for s in STEPS)}</div>
</section>
</main>
''' + FOOTER_EN
(ROOT / "en.html").write_text(page, encoding="utf-8")
