#!/usr/bin/env python3
"""公開する Web サイトの文を、共有ルール（web_site_rules）で検査する。

使い方（サイトのリポジトリの中で）:
  python3 .claude/shared-tools/check_site.py            公開する *.html をすべて見る
  python3 .claude/shared-tools/check_site.py <ファイル>...

規則:
  no-reason  理由を書かない          no-logic  アプリのロジック・技術を書かない
  fold-long  見える段落は 100 字まで  fold-faq  よくある質問は <details> にする
  no-impl    実装の話（作った・足した・直した・対応した）を書かない
  diary-good 開発日記・お知らせの <article> には、使う人にとっての良いところ（<li>）を必ず付ける

見つかったら 1 で終わる。プライバシーポリシー・利用規約は見ない（LEGAL）。
サイトの都合で要る言葉は、.claude/site-rules.json の {"allow": ["言葉"]} に書く。
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

MAX_CHARS = 100
LEGAL = re.compile(r"privacy|terms|tokushoho|legal|license", re.I)
SKIP_DIRS = {"node_modules", "build", "dist"}
REASON = re.compile(r"ので|ため[、。]|ためです|なぜなら|理由は|(?:です|ます|ない|だ)から[、。]")
LOGIC = re.compile(r"仕組み|しくみ|ロジック|アルゴリズム|係数|しきい値|閾値|内部で|内部処理|データ構造|データベース"
                   r"|機械学習|プロンプト|\b(?:OCR|API|LLM|JSON|Swift|SwiftUI|SwiftData|CloudKit|StoreKit|Vision)\b")
IMPL = re.compile(r"実装|機能(?:を|の)?(?:追加|足し|搭載|開発)|(?:に|を)対応(?:しました|させ|済み)|不具合を(?:直|修正)|バグ|リファクタ|ソースコード"
                  r"|アップデートしました|改修|フレームワーク|ライブラリ|サーバー|自動で(?:判定|判別|計算)|(?:画面|デザイン|UI)を(?:作り|選び|変え|見直し)")
DIARY = re.compile(r"日記|お知らせ|更新履歴|リリース|ニュース")
FAQ = re.compile(r"質問|\bFAQ\b|Q\s*&\s*A", re.I)
BLOCKS = {"p", "li", "dd", "dt", "h1", "h2", "h3", "h4", "h5", "h6", "summary", "figcaption", "td", "th", "title", "blockquote"}
LONG = {"p", "li", "dd", "blockquote", "td"}
HEADINGS = {"h1", "h2"}
REGIONS = {"section", "article", "main", "header", "footer", "nav"}  # よくある質問の範囲は、この区切りで終わる
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Page(HTMLParser):
    """(行, 種類, 折りたたみの中か, よくある質問の中か, 文) を集める"""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.texts, self.stack, self.faq = [], [], False
        self.title, self.articles = "", []  # articles: (行, 良いところ（<li>）があるか)

    def folded(self):
        tags = [b["tag"] for b in self.stack]
        return "details" in tags and "summary" not in tags

    def add(self, kind, text, line=None, faq=None):
        text = re.sub(r"\s+", " ", text).strip()
        if text:
            self.texts.append((line or self.getpos()[0], kind, self.folded(), self.faq if faq is None else faq, text))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("alt", "title", "aria-label"):
            self.add(key, attrs.get(key) or "")
        if tag == "meta" and re.search(r"description|title", attrs.get("name") or attrs.get("property") or ""):
            self.add("meta", attrs.get("content") or "")
        if tag in REGIONS:
            self.faq = False
        if tag not in VOID:
            self.stack.append({"tag": tag, "text": "", "line": self.getpos()[0], "faq": self.faq})

    def handle_endtag(self, tag):
        if tag not in [b["tag"] for b in self.stack]:
            return
        while self.stack:
            block = self.stack[-1]
            kind = block["tag"]
            if kind in HEADINGS:
                self.faq = bool(FAQ.search(block["text"]))
            if kind not in ("script", "style"):
                self.add(kind if kind in BLOCKS else "text", block["text"], block["line"],
                         self.faq if kind == "section" else block["faq"])
            if kind in REGIONS:
                self.faq = False
            if kind == "title":
                self.title = block["text"]
            if kind == "li" and block["text"].strip():
                for outer in self.stack:
                    outer["good"] = True
            if kind == "article":
                self.articles.append((block["line"], block.get("good", False)))
            self.stack.pop()
            if kind == tag:
                break

    def handle_data(self, data):
        # NOTE: <a>・<b> などの文は、それを含む段落の文として数える
        for block in reversed(self.stack):
            if block["tag"] in BLOCKS or block["tag"] in ("script", "style", "div", "section", "main", "body", "details"):
                block["text"] += data
                return

    def handle_comment(self, data):
        self.add("コメント", data)


def check(html, allow=()):
    """[(行, 規則, 説明)]"""
    page = Page()
    page.feed(html)
    page.close()
    found = []
    for line, kind, folded, faq, text in page.texts:
        plain = text
        for word in allow:
            plain = plain.replace(word, "")
        for rule, pattern, message in (("no-reason", REASON, "理由は書かない"),
                                       ("no-logic", LOGIC, "アプリのロジック・技術は書かない"),
                                       ("no-impl", IMPL, "実装の話は書かない。使う人にとっての良さを書く")):
            m = pattern.search(plain)
            if m:
                found.append((line, rule, f"{message}（「{m.group(0)}」）: {text[:40]}"))
        body = kind in LONG or kind == "text"
        if body and not folded and len(text) > MAX_CHARS:
            found.append((line, "fold-long", f"見える文は {MAX_CHARS} 字まで（{len(text)} 字）。削るか <details> に入れる: {text[:40]}"))
        if faq and body and not folded:
            found.append((line, "fold-faq", f"よくある質問は <details> にする: {text[:40]}"))
    if DIARY.search(page.title):
        found += [(line, "diary-good", "使う人にとっての良いところ（<li>）が無い。書けない出来事は載せない")
                  for line, has_good in page.articles if not has_good]
    return sorted(found)


def site_files(root):
    return sorted(p for p in root.rglob("*.html")
                  if not any(part.startswith(".") or part in SKIP_DIRS for part in p.relative_to(root).parts))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", type=Path)
    args = parser.parse_args()
    config = Path(".claude/site-rules.json")
    allow = json.loads(config.read_text(encoding="utf-8")).get("allow", []) if config.exists() else []
    files = [p for p in (args.files or site_files(Path("."))) if not LEGAL.search(p.name)]
    if not files:
        sys.exit("検査する HTML がありません")
    total = 0
    for path in files:
        for line, rule, message in check(path.read_text(encoding="utf-8"), allow):
            print(f"{path}:{line}: [{rule}] {message}")
            total += 1
    if total:
        sys.exit(1)
    print(f"Web サイトの検査: 問題なし（{len(files)} ファイル）")


if __name__ == "__main__":
    main()
