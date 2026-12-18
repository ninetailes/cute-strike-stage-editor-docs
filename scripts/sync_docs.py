#!/usr/bin/env python3
"""
CuteStrike/docs/stage-edit/ の資料と画像を Quartz の content/ へ同期するスクリプト。

使い方:
    python3 scripts/sync_docs.py
    python3 scripts/sync_docs.py --source /path/to/CuteStrike/docs/stage-edit
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

# デフォルトの同期元（CuteStrike の stage-edit フォルダ）
DEFAULT_SOURCE_DIR = Path("/Users/origin/Projects/Game/CuteStrike/docs/stage-edit")

REPO_ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = REPO_ROOT / "content"

# Markdown リンク・画像リンクの正規表現
MD_LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+(?:\s+\"[^\"]*\")?)\)")
MEDIA_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".avif", ".mp4", ".mov", ".webm"}


def extract_title(md_path: Path) -> str:
    """Markdown のフロントマター title または最初の H1 見出しを取得する。"""
    text = md_path.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            for line in parts[1].splitlines():
                m = re.match(r"^\s*title\s*:\s*(.+?)\s*$", line)
                if m:
                    return m.group(1).strip().strip("\"'")
    for line in text.splitlines():
        m = re.match(r"^#\s+(.+?)\s*$", line)
        if m:
            return m.group(1).strip()
    return md_path.stem


def split_url_and_title(raw_target: str) -> tuple[str, str]:
    """Markdown リンク内の URL 部分と任意のタイトル部分を分ける。"""
    m = re.match(r'^(\S+)(\s+"[^"]*")?$', raw_target.strip())
    if not m:
        return raw_target.strip(), ""
    return m.group(1), m.group(2) or ""


def sanitize_external_doc_links(
    md_path: Path,
    source_dir: Path,
    excluded_links: set[str],
) -> str:
    """stage-edit フォルダ外のドキュメントへのリンクをテキスト化してリンク切れを防ぐ。"""
    text = md_path.read_text(encoding="utf-8")
    source_resolved = source_dir.resolve()

    def replace_link(match: re.Match[str]) -> str:
        bang, label, raw_target = match.group(1), match.group(2), match.group(3)
        url, _ = split_url_and_title(raw_target)

        if not url or url.startswith(("http://", "https://", "mailto:", "#")) or "://" in url:
            return match.group(0)

        url_no_hash = url.split("#", 1)[0]
        if not url_no_hash:
            return match.group(0)

        decoded = unquote(url_no_hash)
        resolved = (md_path.parent / decoded).resolve()

        # stage-edit フォルダ内に収まるリンク・画像はそのまま残す
        try:
            resolved.relative_to(source_resolved)
            return match.group(0)
        except ValueError:
            pass

        # フォルダ外の未公開ドキュメントはリンク切れ防止のためプレーンテキスト化
        if bang == "!":
            print(
                f"警告: stage-edit 外のメディア参照があります ({md_path.relative_to(source_dir)}): {decoded}",
                file=sys.stderr,
            )
            return match.group(0)

        excluded_links.add(decoded)
        return label

    return MD_LINK_RE.sub(replace_link, text)


def build_index_md(source_dir: Path, included_mds: list[Path]) -> str:
    """トップページ（content/index.md）を生成する。"""
    included_set = set(included_mds)
    lines = [
        "---",
        "title: CuteStrike Stage Editor Documents",
        "---",
        "",
        "CuteStrike のステージエディターに関する公式ドキュメント・実践レッスン集です。",
        "",
        "## ガイド一覧",
        "",
    ]

    guide_entries = [
        ("stage-edit-lessons.md", "ステージエディット実践レッスン（全10面・目次＆第1面）"),
        ("stage-edit-guide.md", "ステージエディット 基本編ガイド"),
        ("stage-edit-advanced.md", "ステージエディット 応用編ガイド"),
    ]
    for rel_str, fallback_title in guide_entries:
        rel = Path(rel_str)
        if rel in included_set:
            title = extract_title(source_dir / rel) or fallback_title
            lines.append(f"- [{title}]({rel_str})")

    lesson_files = sorted(p for p in included_mds if p.parent == Path("lessons"))
    if lesson_files:
        lines.extend(["", "## 実践レッスン（第2面〜）", ""])
        for rel in lesson_files:
            title = extract_title(source_dir / rel)
            lines.append(f"- [{title}]({rel.as_posix()})")

    lines.append("")
    return "\n".join(lines)


def sync(source_dir: Path) -> None:
    if not source_dir.is_dir():
        print(f"エラー: 同期元フォルダが見つかりません: {source_dir}", file=sys.stderr)
        sys.exit(1)

    if CONTENT_DIR.exists():
        shutil.rmtree(CONTENT_DIR)
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    (CONTENT_DIR / ".gitkeep").touch()

    included_mds: list[Path] = []
    media_count = 0
    excluded_links: set[str] = set()

    for item in sorted(source_dir.rglob("*")):
        if not item.is_file() or item.name == ".DS_Store":
            continue
        rel = item.relative_to(source_dir)
        dest = CONTENT_DIR / rel
        dest.parent.mkdir(parents=True, exist_ok=True)

        if item.suffix.lower() == ".md":
            converted = sanitize_external_doc_links(item, source_dir, excluded_links)
            dest.write_text(converted, encoding="utf-8")
            included_mds.append(rel)
        elif item.suffix.lower() in MEDIA_EXTS:
            shutil.copy2(item, dest)
            media_count += 1

    if (CONTENT_DIR / "index.md").exists():
        print("同期元の index.md を使用します。")
    else:
        (CONTENT_DIR / "index.md").write_text(
            build_index_md(source_dir, included_mds), encoding="utf-8"
        )

    print(
        f"同期完了: Markdown {len(included_mds)} 件 + index.md、メディア {media_count} 件をコピーしました。"
    )
    if excluded_links:
        print(
            f"stage-edit フォルダ外のリンク {len(excluded_links)} 種類をリンク切れ防止のためテキスト化しました。"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="CuteStrike/docs/stage-edit の資料を Quartz content/ へ同期します。"
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=DEFAULT_SOURCE_DIR,
        help=f"同期元の stage-edit フォルダ（既定: {DEFAULT_SOURCE_DIR}）",
    )
    args = parser.parse_args()
    sync(args.source)


if __name__ == "__main__":
    main()
