# HP を作る道具

`.` で始まるフォルダなので、S3 には上がらない（`deploy-site.yml` の `--exclude ".*"`）。

準備: `pip install pillow numpy opencv-python-headless`。アプリのリポジトリ `HIDEN`（develop）を隣に clone しておく。

```bash
# 1. HP 用に切り取り・縮小して images/ に置く
python3 .tools/build_images.py --app ../HIDEN --shots ../HIDEN/appstore/screenshots/ja/APP_IPHONE_67
# 2. index.html を作る（文言・項目は build_page.py を直す）
python3 .tools/build_page.py
# 2-2. diary.html を作る（開発日記。build_diary.py の ENTRIES のいちばん上に足す）
python3 .tools/build_diary.py
# 2-3. ai-tips.html を作る（AI活用のヒント。build_ai_tips.py の GROUPS に足す）
python3 .tools/build_ai_tips.py
# 2-4. updates.html を作る（これまでの更新。App Store で公開されたら build_updates.py の VERSIONS のいちばん上に足す）
python3 .tools/build_updates.py
# 2-5. story.html・story-en.html を作る（HIDEN を作った想い。文は story.py。日本語はアプリと同じ文にする）
python3 .tools/build_story.py
# 2-6. en.html を作る（英語のトップページ。index.html の要点だけ）
python3 .tools/build_en.py
# 3. 文の決まりを確かめる（通らないと公開されない）
python3 .claude/shared-tools/check_site.py
# 4. 1ファイルの確認用 HTML を作る
python3 .tools/preview.py .work/HIDEN_HP_preview.html
```

- 画像に写った名前を差し替えたいときだけ、1 の前に次を実行し、`--shots` に `.work/screenshots` を渡す（今の画像では使っていない）
  `python3 .tools/rename_in_screenshots.py --app ../HIDEN --out .work/screenshots --rename 元の名前=新しい名前`
- 上のメニューと下のリンクは `layout.py`（直したらすべてのページを作り直す）
- 見た目は `styles.css`。色はアプリの `Assets.xcassets/Colors` に合わせている
- 項目は、アプリの「使い方のガイド」の分類に合わせている。文は写さず、HP の決まり（`.claude/CLAUDE.md`）で書く
