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
step('import','origin','レシピを取り込む','本でも Web でも、お好きな AI の答えでも、そのまま残せます。何度変えても、元レシピはいつでも見られます。',[
('写真から','料理本や袋の裏のレシピを、撮って残せます','ホームの「＋」→「写真から」で、撮るか写真を選びます。確認の画面が開き、直してから保存できます。'),
('URL から','気になったページのレシピを、すぐ残せます','ホームの「＋」→「URL から」で、ページの URL を入れます。材料と手順が画面に並びます。'),
('AI のリサーチ結果を貼る','お使いのどの AI からでも、自由に取り込めます','ホームの「＋」→「AI のリサーチ結果を貼る」で、AI の答えを貼ります。'),
('ほかのアプリから送る','見ているページから、そのまま送れます','共有ボタンで「HIDEN に取り込む」を選びます。次に HIDEN を開くと、取り込み待ちの一覧に出ます。'),
('出典を登録する','どの本のレシピか、あとからわかります','写真から取り込むときに、本や雑誌を選びます。')]),
step('cook','done','作る','材料と手順が1つの画面に並びます。作っている間、画面は消えません。',[
('人数・倍率を変える','分量を計算し直す手間がありません','レシピの「作る」を押し、何人分・何倍で作るかを選びます。画面の分量が変わります。'),
('手順を追いながら作る','次にすることが、ひと目でわかります','済んだ手順を押すと薄くなり、次の手順に「次はここ」が付きます。手順ごとにタイマーとメモもあります。')],
im('cooking','作る画面。1.5倍の材料と、手順1「バターと砂糖を白っぽくなるまで混ぜる」が並んでいる')),
step('grow','done','作ったあとに残す','「次は砂糖を減らそう」。その気づきが、次に作るときのレシピになります。',[
('日記をつける','作った日の写真と感想を残せます','作り終えたら「できた！ 日記をつける」を押します。写真・評価・メモを入れる画面が開きます。'),
('変えた分量を残す','次に開くと、いちばん新しい分量が出ます','日記をつけるときにレシピを直して「変更」で保存します。'),
('前回の案を試す','試したかったことを、忘れません','レシピに「前回の案」の札が付きます。作ったあとの日記で「よかった」か「イマイチ（戻す）」を選べます。'),
('アレンジを別のレシピに','いつもの味を残したまま、新しい味を試せます','レシピの … →「アレンジする」を選びます。別のレシピとして並びます。'),
('AI に相談したコツを残す','AI に聞いたコツを、レシピと一緒に残せます','レシピの … →「AI のコツを取り込む」を選び、開いた画面に AI の答えを貼ります。'),
('手順の写真と表紙','写真で見返せるレシピになります','手順の「写真を足す」で足せます。上の写真の「写真」ボタンで、表紙を選べます。')],
im('diary','レシピの日記。作った日ごとに、評価と「焼き色がちょうど良くなった」などのメモが並んでいる')),
step('compare','done','違いとコツを見る','いつ、どこを変えて今の味になったのか、ひと目でわかります。',[
('元レシピ・前の分量と比べる','変えた所に色が付きます','「変更」のタブを開くと、変更が日付の順に並びます。家系図の点を押すと、そのときの変更が開きます。'),
('コツを見る','同じコツを使う、ほかのレシピも見つかります','手順の「コツ」を押すと、全文が出ます。')],
im('changes','バターケーキの変更の一覧。砂糖を80gから60gにした日や、元に戻した案が順に並んでいる')+im('diff','変えたところの画面。砂糖80gから60gの行に色が付いている')),
step('find','branch','探す・整理する','作りたいレシピが、すぐ見つかります。',[
('ピン留め・よく作る','いつものレシピが、ホームの上に並びます','レシピを長押しして「ホームにピン留め」を選びます。'),
('分類と検索','お菓子・主菜などの分類や、材料の名前で探せます','ホームの上の札で分類を選ぶと、その一覧になります。検索欄には、レシピの名前か材料を入れます。')],
im('home','ホーム。よく作るレシピのカードが並んでいる')),
]
faq=[('写真の読み取りが間違っていました','数字や記号を読み違えることがあります。保存する前に、確認の画面で元のレシピと見比べて直してください。保存したあとは、レシピの … →「変更する」で直せます。'),
('元の分量に戻せますか','戻せます。次の日記で「イマイチ（戻す）」を選びます。元レシピや前の分量は、「変更」のタブでいつでも見られます。'),
('変えた分量を次も使えますか','使えます。日記をつけるときにレシピを直して「変更」で保存すると、次からその分量が出ます。'),
('人数を変えて作れますか','作れます。レシピの「作る」を押すと、何人分・何倍で作るかを選べます。'),
('ほかのアプリから送ったレシピが見つかりません','ホームの右上の、トレイの形のボタンを押すと、取り込み待ちの一覧が開きます。'),
('同じレシピが2つになってしまいました','いらないほうを長押しして「削除」で消せます。'),
('AI の料金はかかりますか','HIDEN ではかかりません。写真からの取り込みでも、かかりません。お使いの AI アプリの料金は、そのアプリの案内をご確認ください。'),
('ふだん使っている AI からも取り込めますか','取り込めます。AI の種類は問いません。お好きな AI の答えを、ホームの「＋」→「AI のリサーチ結果を貼る」で貼ってください。'),
('データはどこに保存されますか','お使いの iPhone の中だけです。アプリを削除すると、データも消えます。詳しくは<a href="privacy.html">プライバシーポリシー</a>をご覧ください。'),
('取り込んだレシピを公開してもよいですか','ご家庭での利用の範囲でお使いください。'),
('ここを見ても解決しないとき','アプリの 設定 ＞「使い方のガイド」もご覧ください。それでも解決しないときは、iPhone の機種・iOS の版・アプリの版（設定の下に出ます）と、どの画面で何をしたかを添えて、<a href="https://x.com/YutaZacky">X（@YutaZacky）</a>へお寄せください。')]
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
<nav><a href="#guide">できること</a><a href="#faq">よくある質問</a><a href="diary.html">開発日記</a></nav>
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
<p>本で見つけたバターケーキの砂糖を、80 g から60 g へ。変えたことが1本の線でつながり、わが家の味になるまでをたどれます。</p>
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
<div class="items">
{"".join(f"<details><summary><b>{q}</b></summary><p>{a}</p></details>{chr(10)}" for q,a in faq)}</div>
</section>
</main>
<footer><p><a href="diary.html">開発日記</a></p><p><a href="privacy.html">プライバシーポリシー</a></p><p>© 2026 HIDEN</p></footer>
</body>
</html>
'''
(ROOT / 'index.html').write_text(page, encoding='utf-8')
