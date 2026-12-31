"""すべてのページで使う、上のメニューと下のリンク。ページを足したら MENU に書く。"""
STORE_URL = "https://apps.apple.com/jp/app/hiden/id6850004365"
MENU = [("index.html#guide", "できること"), ("index.html#faq", "よくある質問"), ("ai-tips.html", "AI活用のヒント"), ("diary.html", "開発日記")]


def head(title, description):
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="images/icon.png">
<link rel="stylesheet" href="styles.css">
</head>
<body class="home">
<header class="bar">
<a class="brand" href="index.html"><img src="images/icon.png" width="40" height="40" alt="">HIDEN</a>
<nav>{"".join(f'<a href="{url}">{name}</a>' for url, name in MENU)}</nav>
</header>
'''


FOOTER = f'''<footer><p><a href="{STORE_URL}">App Store でダウンロード</a></p><p><a href="index.html">ホーム</a></p><p><a href="ai-tips.html">AI活用のヒント</a></p><p><a href="diary.html">開発日記</a></p><p><a href="updates.html">これまでの更新</a></p><p><a href="privacy.html">プライバシーポリシー</a></p><p>© 2026 HIDEN</p></footer>
</body>
</html>
'''
