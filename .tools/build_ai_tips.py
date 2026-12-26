#!/usr/bin/env python3
"""AI活用のヒント（ai-tips.html）を作る。ヒントは GROUPS に足す。

例: python3 .tools/build_ai_tips.py

NOTE: アプリの使い方は書かない。AI にどうレシピを作らせるか、料理の腕をどう上げるかだけを書く。
      ヒントは、読んで確かめた記事（SOURCES）に沿わせる。記事の文は写さず、自分の言葉で書く。
"""
from html import escape
from pathlib import Path

from layout import FOOTER, head

ROOT = Path(__file__).resolve().parent.parent

# (印, 見出し, リード, [(ヒント, 良いところ, 説明, 頼み方の例 または "")])
GROUPS = [
    ("origin", "好みのレシピを作ってもらう", "ただ「おいしいレシピを」と頼むと、平均的な答えになりがちです。好みを渡すほど、自分の一皿に近づきます。", [
        ("好みと台所の条件を、具体的に伝える", "ねらった味を、家にある道具で作れます", "食感と味は、どこがどうなってほしいかまで。オーブン・型の大きさ・人数・時間も伝えます。言葉にしにくいときは、AI から質問してもらいます。",
         "チョコチップクッキーのレシピを作ってください。外側はカリッと、中はしっとり、甘さは控えめで。家庭用の電気オーブンで20枚、準備は30分までです。作る前に、足りないことを質問してください。"),
        ("国内外のレシピを集めて、比べてもらう", "おいしさの分かれ目が見えてきます", "粉を100とした割合でそろえると、違いがはっきりします。出典のページも開いて確かめます。",
         "タルト生地のレシピを、日本・フランス・アメリカから2つずつ探してください。小麦粉を100としたときの、バター・砂糖・卵の割合を表にし、食感の違いも書いてください。出典の URL も付けてください。"),
        ("信頼できるレシピを渡して、変えてもらう", "ゼロから頼むより、失敗が減ります", "作り慣れたレシピや、本のレシピを土台にします。変えた所を並べてもらうと、見直しも楽になります。",
         "次のレシピを土台に、甘さ控えめで、レモンの香りがするものに変えてください。変えた所は、元の分量と並べて書いてください。\n（ここにレシピを貼る）"),
    ]),
    ("done", "料理の腕を上げる", "作り方の「答え」だけでなく「考え方」を聞くと、ほかの料理にも生かせます。", [
        ("「なぜ？」と、できあがりの目安を聞く", "時間まかせにせず、自分で判断できます", "ひとつずつの意味がわかると、応用がききます。同じ20分でも、オーブンが変われば焼け方は変わります。色・音・香り・手ざわりの目安も聞いておきます。",
         "このレシピの手順ごとに、なぜそうするのか、省くとどうなるのかを教えてください。うまくいったかどうかを、色・音・香り・手ざわりで見分ける目安もお願いします。\n（ここにレシピを貼る）"),
        ("失敗を相談して、1回に1つだけ変える", "何が効いたのか、はっきりわかります", "レシピ・変えたこと・できあがりの様子をそろえて渡すと、答えがしぼられます。砂糖も温度も同時に変えると、どちらのおかげかわからなくなります。",
         "次のレシピで作ったら、底が生焼けになりました。オーブンは200度、25分です。考えられる原因と、次に試すことを、可能性の高い順に3つ教えてください。1回に変えるのは1つだけにします。\n（ここにレシピを貼る）"),
        ("ひとつの技を、3品で練習する", "知識が、手の感覚になります", "身につけたい技を伝えて、練習の献立を組んでもらいます。",
         "「乳化」を身につけたいです。やさしい順に3品、練習になる料理を選んでください。それぞれで気をつける所と、よくある失敗も教えてください。"),
    ]),
    ("branch", "おいしさを決めるのは、あなた", "AI は味見ができません。最後のひと押しは、作る人の舌と経験です。", [
        ("作る前に、配合と手順を見直す", "材料を無駄にせず、途中で困りません", "お菓子とパンは、少しの違いが仕上がりに出ます。粉・バター・砂糖・水分・ふくらし粉の割合を、本など信頼できるレシピと見比べます。",
         "このレシピの手順に、あいまいな所や、材料と合わない所がないか見直してください。\n（ここにレシピを貼る）"),
        ("気に入った答えは、その日に残す", "あの味を、もう一度作れます", "同じ頼み方でも、別の日には違うレシピが返ってくることがあります。食べた感想も一緒に残すと、次に頼むときの材料になります。", ""),
        ("安全にかかわることは、公的な情報で確かめる", "家族に、安心して出せます", "肉や魚の加熱、保存の期間、アレルギーは、AI の答えだけで決めないでください。食品の表示や、公的機関の案内で確かめます。", ""),
    ]),
]

SOURCES = [
    ("NPR：AI と人のクッキーのレシピを食べ比べた記事（アメリカ・英語）", "https://www.npr.org/transcripts/nx-s1-5055853"),
    ("Sugar Spun Run：AI のマフィンのレシピを焼いて試した記事（アメリカ・英語）", "https://sugarspunrun.com/are-ai-recipes-actually-any-good-i-put-one-to-the-test"),
    ("Tom’s Guide：料理が上達する AI への頼み方（英語）", "https://www.tomsguide.com/ai/chatgpt-is-a-hidden-goldmine-for-home-cooks-heres-five-prompts-to-become-a-better-chef"),
    ("Promptement：料理の技を AI に教わる頼み方（フランス語）", "https://www.promptement.fr/applications-pratiques/ces-10-prompts-vont-metamorphoser-votre-ia-prefere-en-chef-etoile-a-domicile-pour-0-euros/"),
]


def tip(title, good, text, example):
    ask = (f'<div class="ask"><p class="say">{escape(example).replace(chr(10), "<br>")}</p>'
           '<button type="button" class="copy">頼み方をコピー</button></div>') if example else ""
    return f'<details><summary><b>{title}</b><span>{good}</span></summary><p>{text}</p>{ask}</details>\n'


def group(mark, title, lead, tips):
    return (f'<section class="step nopic {mark}"><div class="text"><h2>{title}</h2>\n<p>{lead}</p>\n'
            f'<div class="items">\n{"".join(tip(*t) for t in tips)}</div></div></section>\n')


page = head("AI活用のヒント｜HIDEN：家族のレシピ帳", "AI に好みのレシピを作ってもらい、料理の腕を上げるためのヒントです。") + f'''<main>
<h1>AI活用のヒント</h1>
<p>AI は、レシピを出してもらうだけではもったいない。好みの味を探す相棒にも、料理の先生にもなります。</p>
<p class="hint">項目を押すと、そのまま使える頼み方の例が開きます。</p>
<div class="line tips">
{"".join(group(*g) for g in GROUPS)}</div>
<section class="plain">
<h2>参考にした記事</h2>
<div class="items"><details><summary><b>海外の記事を見る</b></summary><ul>{"".join(f'<li><a href="{url}">{name}</a></li>' for name, url in SOURCES)}</ul></details></div>
</section>
</main>
<script>
document.querySelectorAll(".copy").forEach(b => b.addEventListener("click", async () => {{
  const say = b.previousElementSibling;
  try {{ await navigator.clipboard.writeText(say.innerText); b.textContent = "コピーしました"; }}
  catch {{ getSelection().selectAllChildren(say); b.textContent = "文を選びました。コピーしてください"; }}
  setTimeout(() => b.textContent = "頼み方をコピー", 2500);
}}));
</script>
''' + FOOTER
(ROOT / "ai-tips.html").write_text(page, encoding="utf-8")
