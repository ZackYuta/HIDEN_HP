# HP を作る道具

`.` で始まるフォルダなので、S3 には上がらない（`deploy-site.yml` の `--exclude ".*"`）。

準備: `pip install pillow numpy opencv-python-headless`。アプリのリポジトリ `HIDEN`（develop）を隣に clone しておく。

```bash
# 1. スクリーンショットの名前を差し替える（元の名前は公開しないので、ここには書かない）
python3 .tools/rename_in_screenshots.py --app ../HIDEN --out .work/screenshots --rename 元の名前=ひでお --rename 元の名前2=でんこ
# 2. HP 用に切り取り・縮小して images/ に置く
python3 .tools/build_images.py --app ../HIDEN --shots .work/screenshots
# 3. index.html を作る（文言・項目は build_page.py を直す）
python3 .tools/build_page.py
# 4. 1ファイルの確認用 HTML を作る
python3 .tools/preview.py .work/HIDEN_HP_preview.html
```

- 撮り直した画像に差し替えたい名前が無ければ、1 は飛ばし、2 の `--shots` に元のフォルダを渡す
- 見た目は `styles.css`。色はアプリの `Assets.xcassets/Colors` に合わせている
- 項目の文は、アプリの `HIDEN/Views/Guide/HidenGuide.swift` をもとにしている。ガイドが変わったら見直す
