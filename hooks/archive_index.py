"""日付別の Markdown から、既存サイトと同様に一覧をビルド時に生成する。"""

import re
from datetime import date
from itertools import groupby
from pathlib import Path

MARKER = "<!-- archive-index -->"
ENTRY = re.compile(r"daily/([0-9]{4})/([0-9]{4}-[0-9]{2}-[0-9]{2})\.md")


def _entries(docs_dir: Path) -> list[tuple[date, str]]:
    entries = []
    for path in (docs_dir / "daily").rglob("*.md"):
        relative = path.relative_to(docs_dir).as_posix()
        match = ENTRY.fullmatch(relative)
        if match is None or match[1] != match[2][:4]:
            raise ValueError(f"{relative}: daily/YYYY/YYYY-MM-DD.md の形式で保存してください")
        try:
            entry_date = date.fromisoformat(match[2])
        except ValueError as exc:
            raise ValueError(f"{relative}: 実在する日付を指定してください") from exc
        entries.append((entry_date, relative))
    return sorted(entries, reverse=True)


def on_page_markdown(markdown, page, config, files):
    if page.file.src_path != "index.md" or MARKER not in markdown:
        return markdown
    entries = _entries(Path(config["docs_dir"]))
    sections = []
    for year, group in groupby(entries, key=lambda entry: entry[0].year):
        links = "\n".join(f"- [{day.isoformat()}]({path})" for day, path in group)
        sections.append(f"## {year}年\n\n{links}")
    listing = "\n\n".join(sections) or "まだニュースはありません。"
    return markdown.replace(MARKER, listing, 1)
