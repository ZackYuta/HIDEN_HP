# HIDEN_HP - HIDEN の紹介・サポートのページ

## 文の決まり（必ず守る）

正典は shared-dev-rules の `coding_rules/web_site_rules_v*.md`。

- 書くのは**端的なメリット**と**画面の動き**まで。アプリのロジック・技術・理由は書かない
- 迷ったら「同じアプリを作る人の参考になるか」で決める。参考になるなら書かない
- 初めから見える文は100字まで。長い説明・操作の手順・よくある質問は折りたたむ
- プライバシーポリシーは対象外（省かずに書く）
- 直したら `python3 .claude/shared-tools/check_site.py` を通す。通らないと公開されない（`.github/workflows/`）。検査を通すために、検査やこの決まりを緩めない

## 作り方

`index.html` は直接直さず、`.tools/build_page.py` を直して書き出す。手順は `.tools/README.md`。`check_site.py` は写しなので、正典の `agent/tools/check_site.py` を直して写し直す。
