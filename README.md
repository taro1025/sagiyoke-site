# sagiyoke-site

迷惑電話・詐欺SMS対策アプリ「サギヨケ」（`~/sagiyoke`）の公開ページ。https://sagiyoke.process-craft-ai.com/ （GitHub Pages・独自ドメイン。リポジトリは `taro1025/sagiyoke-site`、DNS は Route 53 の CNAME `sagiyoke` → `taro1025.github.io`）。

- ページ: `/`・`/privacy.html`・`/terms.html`・`/support.html`（日本語だけ）。アプリの設定と課金の画面が開くので、パスを変えない。
- 書き直すときは `pages.py`（本文）を直して `uv run --with pillow python3 build.py`。アイコンと絵はアプリの Assets から作る。
- App Store に並んだら `build.py` の `APP_ID` を入れて作り直す（トップに App Store のボタンと `apple-itunes-app` が入る）。
- 値段・無料の期間・止める番号の範囲を変えたら、トップ・利用規約・サポートの文も直す。
