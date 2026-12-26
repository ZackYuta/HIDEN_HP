#!/usr/bin/env python3
"""index.html を作る。文言・項目を変えるときは、index.html ではなくこのファイルを直す。

例: python3 .tools/build_page.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def item(t,tip,how): return f'<details><summary><b>{t}</b><span>{tip}</span></summary><p>{how}</p></details>\n'
def img(n,w,h,alt): return f'<img src="images/{n}.webp" width="{w}" height="{h}" alt="{alt}" loading="lazy">'
from PIL import Image
def im(n,alt):
    w,h=Image.open(ROOT / f'images/{n}.webp').size; return img(n,w,h,alt)
def step(id,mark,title,lead,items,pics=''):
    p=f'<div class="shots">{pics}</div>' if pics else ''
    return f'<section class="step {mark}{"" if pics else " nopic"}" id="{id}">\n<div class="text"><h3>{title}</h3>\n<p>{lead}</p>\n<div class="items">\n{"".join(item(*i) for i in items)}</div></div>\n{p}\n</section>\n'
steps=[
step('import','origin','レシピを取り込む','本や雑誌、Web、AI の答え。どこで見つけたレシピも、まず「元レシピ」として残します。このあと何度変えても、元レシピは書き換わりません。',[
('写真から','料理本や袋の裏のレシピを撮ると、材料と手順を読み取ります','ホームの「＋」→「写真から」で、撮るか写真を選びます。読み違えることがあるので、保存する前の確認の画面で確かめて直してください。読み違いが疑われる所には色が付きます。'),
('URL から','レシピのページの材料・手順・コツを読み取ります','ホームの「＋」→「URL から」で、ページの URL を入れます。ページ全体も元レシピとして残します。'),
('AI のリサーチ結果を貼る','AI に調べてもらったレシピの文を、貼って取り込めます','ホームの「＋」→「AI のリサーチ結果を貼る」で、AI の答えを貼ります。読み取りやすい形で答えてもらうための、頼み方の文もコピーできます。'),
('ほかのアプリから送る','Safari などの共有ボタンから HIDEN に送れます','共有ボタンで「HIDEN に取り込む」を選ぶと「取り込み待ち」にたまります。次に HIDEN を開いたとき、取り込む・後で検討・捨てる を選べます。'),
('出典を登録する','同じ本から取り込むとき、出典を選ぶだけで済みます','写真から取り込むときに、本や雑誌を出典として選べます。表紙を撮ると名前を読み取ります。')]),
step('cook','done','作る','材料と手順が1つの画面に並び、作っている間は画面が消えません。何人分・何倍で作るかを選ぶと、分量は自動で計算します。',[
('人数・倍率を変える','塩分のある調味料は、増え方を控えめにできます','レシピの「作る」を押すと、何人分・何倍で作るかを選べます。塩分のある調味料の増え方は、設定の係数で変えられます。'),
('手順を追いながら作る','次にすることが、ひと目でわかります','済んだ手順を押すと薄くなり、次の手順に「次はここ」が付きます。手順ごとにタイマーとメモがあります。')],
im('cooking','作る画面。1.5倍に計算した材料と、手順1「バターと砂糖を白っぽくなるまで混ぜる」が並んでいる')),
step('grow','done','作ったあとに残す','「次は砂糖を減らそう」。作った日の気づきを日記に書き、レシピを直して保存すると、次に開いたときはその分量が出ます。前の分量もすべて残ります。',[
('日記をつける','写真・評価・手順ごとのメモを残せます','作り終えたら「できた！ 日記をつける」を押します。作っていなくても、食べたことや思いついたことを日記にできます。'),
('変えた分量を残す','次に開くと、いちばん新しい分量が出ます','日記をつけるときにレシピを直して「変更」で保存します。'),
('前回の案を試す','まだ試していない案は、次に作るときに知らせます','まだ試していない変更には「前回の案」の札が付きます。次に作ったときの日記で「よかった」か「イマイチ（戻す）」を選べます。'),
('アレンジを別のレシピに','アレンジ元は変えずに、分けて残せます','レシピの … →「アレンジする」か、日記の保存で「アレンジ」を選びます。アレンジ元とのつながりは残ります。'),
('AI に相談したコツを残す','いつもの AI に聞いたコツを、手順に当てて取り込めます','レシピの … →「AI のコツを取り込む」で、相談する文をコピーして AI のアプリに貼り、答えを HIDEN に貼り戻します。HIDEN は AI とつながっていないので、HIDEN で AI の料金はかかりません。'),
('手順の写真と表紙','手順ごとに写真とメモを残せます','手順の「写真を足す」で、何枚でも足せます。上の写真の「写真」ボタンで、表紙にする写真を選べます。')],
im('diary','レシピの日記。作った日ごとに、評価と「焼き色がちょうど良くなった」などのメモが並んでいる')),
step('compare','done','違いとコツを見る','いつ、どこを変えたのか。元レシピから今の味になるまでを、あとからたどれます。',[
('元レシピ・前の分量と比べる','変えた所には色が付きます','「変更」のタブで、変えたときごとの違いを見比べられます。家系図の点を押すと、元レシピやそのときの変更を開けます。'),
('コツを見る','同じコツを使う、ほかのレシピもわかります','手順の「コツ」を押すと、全文が出ます。')],
im('changes','バターケーキの変更の一覧。砂糖を80gから60gにした日や、元に戻した案が順に並んでいる')+im('diff','変えたところの画面。砂糖80gから60gの行に色が付いている')),
step('find','branch','探す・整理する','よく作るレシピはホームの上に。増えてきても、分類と検索ですぐ見つかります。',[
('ピン留め・よく作る','いつものレシピを、ホームの上に並べます','レシピを長押しして「ホームにピン留め」を選びます。ピン留めが3つ以下のときは、作った回数の多いレシピも並びます。'),
('分類と検索','お菓子・主菜・汁物などの分類や、材料の名前で探せます','ホームの「分類から探す」か上の札で分類を選びます。検索欄では、レシピの名前と材料で探せます。')],
im('home','ホーム。よく作るレシピのカードと、分類から探すボタンが並んでいる')),
]
faq=[('写真の読み取りが間違っていました','写真の読み取りは、数字や記号を読み違えることがあります。保存する前の確認の画面で直せます。保存したあとは、レシピの … →「変更する」で直せます。'),
('元の分量に戻せますか','前回の案は、次の日記で「イマイチ（戻す）」を選ぶと戻ります。元レシピや前の分量は、「変更」のタブからいつでも見られます。'),
('同じレシピが2つになってしまいました','いらないほうを長押しして「削除」で消せます。'),
('AI の料金はかかりますか','HIDEN ではかかりません。いつも使っている AI のアプリに文を貼って相談し、答えを HIDEN に貼り戻す仕組みです。'),
('データはどこに保存されますか','お使いの iPhone の中だけです。詳しくは<a href="privacy.html">プライバシーポリシー</a>をご覧ください。')]
rec=Image.open(ROOT / 'images/recipe.webp').size
page=f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HIDEN：家族のレシピ帳</title>
<meta name="description" content="作るたびに少しずつ変えた分量やコツを、つぎたしの秘伝のタレのように重ねていく、家族のレシピ帳です。">
<link rel="icon" href="images/icon.png">
<link rel="stylesheet" href="styles.css">
</head>
<body class="home">
<header class="bar">
<a class="brand" href="index.html"><img src="images/icon.png" width="40" height="40" alt="">HIDEN</a>
<nav><a href="#guide">できること</a><a href="#faq">質問</a><a href="#contact">お問い合わせ</a></nav>
</header>
<main>
<section class="hero">
<div>
<h1>作るたび、<br>わが家の味になる。</h1>
<p>HIDEN は「秘伝」。作るたびに少しずつ変えた分量やコツを、つぎたしの秘伝のタレのように重ねていく、家族のレシピ帳です。</p>
</div>
<div class="shots"><img src="images/recipe.webp" width="{rec[0]}" height="{rec[1]}" alt="バターケーキのレシピ。元レシピから今日までの変更が、1本の線でつながっている"></div>
</section>

<section class="idea">
<h2>レシピにも、家系図がある</h2>
<p>本で見つけたバターケーキ。卵を室温に戻し、焼く温度を下げ、砂糖を80 g から60 g へ。HIDEN は、その一つひとつを線でつないで残します。うまくいかなかった案も、枝分かれしたアレンジも消えません。</p>
<ul class="legend">
<li><i class="m origin"></i>元レシピ</li><li><i class="m done"></i>変更</li><li><i class="m pending"></i>前回の案</li><li><i class="m drop"></i>お蔵入り</li><li><i class="m branch"></i>アレンジ</li>
</ul>
</section>

<section id="guide">
<h2>できること</h2>
<p class="hint">項目を押すと、使い方が開きます。アプリの 設定 ＞「使い方のガイド」でも見られます。</p>
<div class="line">
{"".join(steps)}</div>
</section>

<section class="plain" id="faq">
<h2>よくあるご質問</h2>
{"".join(f"<h3>{q}</h3><p>{a}</p>" for q,a in faq)}
</section>

<section class="plain" id="contact">
<h2>お問い合わせ</h2>
<p>ご質問・ご要望・不具合のご報告は、<a href="https://x.com/YutaZacky">X（@YutaZacky）</a>までお寄せください。不具合のときは、iPhone の機種・iOS の版・アプリの版（設定の下に出ます）と、どの画面で何をしたかを書いていただけると助かります。</p>
<p>取り込んだレシピは、ご家庭での利用の範囲でお使いください。</p>
</section>
</main>
<footer><p><a href="privacy.html">プライバシーポリシー</a></p><p>© 2026 HIDEN</p></footer>
</body>
</html>
'''
(ROOT / 'index.html').write_text(page, encoding='utf-8')
