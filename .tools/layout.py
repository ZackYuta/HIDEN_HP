"""すべてのページで使う、上のメニューと下のリンク。ページを足したら MENU に書く。"""
APP_ID = "6850004365"
STORE_URL = f"https://apps.apple.com/jp/app/hiden/id{APP_ID}"
MENU = [("index.html#guide", "できること"), ("index.html#faq", "よくある質問"), ("ai-tips.html", "AI活用のヒント"), ("diary.html", "開発日記")]


MENU_EN = [("en.html#guide", "What you can do"), ("story-en.html", "Why I made HIDEN")]
HOME = {"ja": "index.html", "en": "en.html"}


def switch(lang, pair):
    """言語の切り替え。pair は (日本語のページ, 英語のページ)。英語の無いページには出さない"""
    links = [(code, name, url, ' aria-current="page"' if code == lang else "")
             for (code, name), url in zip((("ja", "日本語"), ("en", "English")), pair)]
    return '<div class="lang">' + "".join(f'<a href="{url}" lang="{code}" hreflang="{code}"{now}>{name}</a>' for code, name, url, now in links) + "</div>"


def head(title, description, lang="ja", pair=None):
    alternates = "".join(f'<link rel="alternate" hreflang="{code}" href="https://hiden.yutazack.com/{url}">\n'
                         for code, url in zip(("ja", "en"), pair or ()))
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<title>{title}</title>
<meta name="description" content="{description}">
{alternates}<link rel="icon" href="images/icon.png">
<link rel="stylesheet" href="styles.css">
</head>
<body class="home">
<header class="bar">
<a class="brand" href="{HOME[lang]}"><img src="images/icon.png" width="40" height="40" alt="">HIDEN</a>
{switch(lang, pair) if pair else ""}
<nav>{"".join(f'<a href="{url}">{name}</a>' for url, name in (MENU if lang == "ja" else MENU_EN))}</nav>
</header>
'''


FOOTER = f'''<footer><p><a href="{STORE_URL}">App Store でダウンロード</a></p><p><a href="index.html">ホーム</a></p><p><a href="story.html">HIDEN を作った想い</a></p><p><a href="ai-tips.html">AI活用のヒント</a></p><p><a href="diary.html">開発日記</a></p><p><a href="updates.html">これまでの更新</a></p><p><a href="privacy.html">プライバシーポリシー</a></p><p>© 2026 HIDEN</p></footer>
</body>
</html>
'''

FOOTER_EN = f'''<footer><p><a href="{STORE_URL}">Download on the App Store</a></p><p><a href="en.html">Home</a></p><p><a href="story-en.html">Why I made HIDEN</a></p><p><a href="privacy.html" hreflang="ja">Privacy Policy (Japanese)</a></p><p>© 2026 HIDEN</p></footer>
</body>
</html>
'''
