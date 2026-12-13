# the-back-of-a-flyer

私が知りたい情報だけ貯めておくチラシの裏

閲覧先: [チラシの裏](https://hayaosuzuki.github.io/the-back-of-a-flyer/)

## Markdownを追加する

- 日本時間の日付で、1日につき1ファイルを `docs/daily/YYYY/YYYY-MM-DD.md` に置きます。
- [テンプレート](templates/daily.md) をコピーし、カテゴリ、見出し、要点、関連する理由、出典リンクを書きます。テンプレート自体は公開されません。
- トップの一覧はビルド時に年別・新着順で生成されるので、一覧を手で更新する必要はありません。
- このリポジトリとサイトは公開です。非公開の関心メモ、認証情報、個人情報は記事に含めません。

## プレビューと公開

```sh
uv sync --locked
uv run --locked python -m unittest discover -s tests
uv run --locked mkdocs build --strict
uv run --locked mkdocs serve
```

GitHub Pages の公開元を初回だけ **GitHub Actions** に設定します。その後は `main` への更新で自動ビルド・公開されます。必要なら `gh workflow run pages.yml` で手動実行できます。

この公開ワークフローは、すでに保存された Markdown を表示するだけです。ニュースの定期収集やカテゴリの決定は別段階です。
