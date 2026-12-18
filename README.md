# CuteStrike Stage Editor Documents

CuteStrike のステージエディターに関するドキュメント（`CuteStrike/docs/stage-edit/`）を [Quartz](https://quartz.jzhao.xyz/) で生成し、GitHub Pages で公開するためのリポジトリです。

- 公開 URL: https://ninetailes.github.io/cute-strike-stage-editor-docs/

## 更新・公開の手順

1. `CuteStrike/docs/stage-edit/` から最新ファイルを同期する:
   ```bash
   npm run sync
   ```
2. （任意）ローカルで表示を確認する:
   ```bash
   npm run preview
   ```
   ブラウザで `http://localhost:8080` を開いて確認できます。
3. 変更をコミットして `main` ブランチへ push すると、GitHub Actions が自動でビルド＆公開します。

## 同期の仕組み

- `scripts/sync_docs.py` が `CuteStrike/docs/stage-edit/` 配下の Markdown と画像（`images/`）をそのまま `content/` へ同期します。
- `stage-edit/` フォルダ外の未公開ドキュメント（`specs/` や `glossary/` など）へのリンクは、公開サイト上でリンク切れにならないよう自動でプレーンテキスト化します。
