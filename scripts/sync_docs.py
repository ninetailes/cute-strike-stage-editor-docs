#!/usr/bin/env python3
"""
CuteStrike/docs/ から公開対象のステージエディット資料・仕様書・用語集および
参照画像を抽出し、Quartz の content/ へ同期するスクリプト。

使い方:
    python3 scripts/sync_docs.py
    python3 scripts/sync_docs.py --source /path/to/CuteStrike/docs
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

# デフォルトの同期元（CuteStrike の docs フォルダ）
DEFAULT_DOCS_ROOT = Path("/Users/origin/Projects/Game/CuteStrike/docs")

# 公開対象の仕様書（DOCS_ROOT からの相対パス）
SPEC_FILES = [
    "specs/ui-icons.md",
    "specs/gimmicks.md",
    "specs/stage.md",
    "specs/floors.md",
    "specs/walls.md",
    "specs/devices.md",
    "specs/pickups.md",
    "specs/enemy-abilities.md",
    "specs/status-ailments.md",
    "specs/quest-rules.md",
]

# ルート3ガイドの公開用タイトル（Explorer の並び順を「基本編 → 実践レッスン → 応用編」に揃える）
TITLE_OVERRIDES: dict[str, str] = {
    "stage-edit-guide.md": "1. はじめてのステージ・クエスト制作ガイド（基本編）",
    "stage-edit-lessons.md": "2. 黒曜宮のステージ制作レッスン　全10面",
    "stage-edit-advanced.md": "3. ステージ・クエスト制作ガイド（応用編・アドバンスド）",
}

REPO_ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = REPO_ROOT / "content"

MD_LINK_RE = re.compile(r'(!?)\[([^\]]*)\]\(([^)\s]+(?:\s+"[^"]*")?)\)')
HTML_ATTR_RE = re.compile(r'((?:src|href)=["\'])([^"\']+)(["\'])')
MEDIA_EXTS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".svg",
    ".avif",
    ".mp4",
    ".mov",
    ".webm",
}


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


def apply_title_override(text: str, dest_rel_posix: str) -> str:
    """公開用フロントマターの title を必要に応じて上書きする。"""
    override = TITLE_OVERRIDES.get(dest_rel_posix)
    if not override:
        return text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            fm = parts[1]
            if re.search(r"^\s*title\s*:", fm, flags=re.MULTILINE):
                fm = re.sub(
                    r"^(\s*title\s*:\s*).*$",
                    rf"\g<1>{override}",
                    fm,
                    count=1,
                    flags=re.MULTILINE,
                )
            else:
                fm = f"\ntitle: {override}" + fm
            return f"---{fm}---{parts[2]}"
    return f"---\ntitle: {override}\n---\n\n{text}"


def collect_file_map(docs_root: Path) -> dict[Path, Path]:
    """
    同期対象 Markdown の「元パス（docs_root 相対）→ 公開先パス（content/ 相対）」マップを作る。
    stage-edit/ 配下は content/ 直下へ、specs/ と glossary/ はそのままの階層へ配置する。
    """
    file_map: dict[Path, Path] = {}

    # 1. stage-edit/ 配下の全 Markdown
    stage_edit_dir = docs_root / "stage-edit"
    if stage_edit_dir.is_dir():
        for md in sorted(stage_edit_dir.rglob("*.md")):
            src_rel = md.relative_to(docs_root)
            dest_rel = md.relative_to(stage_edit_dir)
            file_map[src_rel] = dest_rel
    else:
        print(f"警告: stage-edit フォルダが見つかりません: {stage_edit_dir}", file=sys.stderr)

    # 2. 公開対象の specs/
    for spec_str in SPEC_FILES:
        src_rel = Path(spec_str)
        if (docs_root / src_rel).is_file():
            file_map[src_rel] = src_rel
        else:
            print(f"警告: 仕様書が見つかりません: {docs_root / src_rel}", file=sys.stderr)

    # 3. glossary/ 配下の全 Markdown
    glossary_dir = docs_root / "glossary"
    if glossary_dir.is_dir():
        for md in sorted(glossary_dir.rglob("*.md")):
            src_rel = md.relative_to(docs_root)
            # glossary/README.md はそのまま残しつつ、index.md も別途生成する
            file_map[src_rel] = src_rel

    return file_map


def map_media_dest(src_rel: Path) -> Path:
    """メディアファイルの公開先パス（content/ 相対）を決める。"""
    parts = src_rel.parts
    if parts and parts[0] == "stage-edit":
        return Path(*parts[1:])
    return src_rel


def process_markdown(
    src_rel: Path,
    dest_rel: Path,
    docs_root: Path,
    file_map: dict[Path, Path],
    media_map: dict[Path, Path],
    excluded_links: set[str],
) -> str:
    """Markdown 内のリンクとメディア参照を公開先パスに合わせて書き換える。"""
    full_src = docs_root / src_rel
    docs_resolved = docs_root.resolve()
    text = full_src.read_text(encoding="utf-8")

    def resolve_and_rewrite_url(
        raw_url: str, is_media_ctx: bool
    ) -> tuple[str | None, bool]:
        """
        戻り値: (書き換え後URL or None[未公開リンク], 変更有無)
        """
        if (
            not raw_url
            or raw_url.startswith(("http://", "https://", "mailto:", "#", "vscode://"))
            or "://" in raw_url
        ):
            return raw_url, False

        if "#" in raw_url:
            path_part, hash_part = raw_url.split("#", 1)
            hash_suffix = "#" + hash_part
        else:
            path_part, hash_suffix = raw_url, ""
        if not path_part:
            return raw_url, False

        decoded = unquote(path_part)
        resolved = (full_src.parent / decoded).resolve()

        try:
            target_src_rel = resolved.relative_to(docs_resolved)
        except ValueError:
            if is_media_ctx:
                return raw_url, False
            excluded_links.add(decoded)
            return None, True

        # 画像・動画ファイル
        if is_media_ctx or resolved.suffix.lower() in MEDIA_EXTS:
            if resolved.is_file():
                target_dest_rel = map_media_dest(target_src_rel)
                media_map[target_src_rel] = target_dest_rel
                new_rel = Path(
                    os.path.relpath(
                        CONTENT_DIR / target_dest_rel, (CONTENT_DIR / dest_rel).parent
                    )
                ).as_posix()
                return new_rel + hash_suffix, True
            else:
                print(
                    f"警告: 参照メディアが見つかりません ({src_rel}): {decoded}",
                    file=sys.stderr,
                )
                return raw_url, False

        # 公開対象の Markdown ファイル
        if target_src_rel in file_map:
            target_dest_rel = file_map[target_src_rel]
            new_rel = Path(
                os.path.relpath(
                    CONTENT_DIR / target_dest_rel, (CONTENT_DIR / dest_rel).parent
                )
            ).as_posix()
            return new_rel + hash_suffix, True

        # 未公開ファイル
        excluded_links.add(target_src_rel.as_posix())
        return None, True

    def repl_md(match: re.Match[str]) -> str:
        bang, label, raw_target = match.group(1), match.group(2), match.group(3)
        url, title_part = split_url_and_title(raw_target)
        new_url, _ = resolve_and_rewrite_url(url, is_media_ctx=(bang == "!"))
        if new_url is None:
            return label
        return f"{bang}[{label}]({new_url}{title_part})"

    def repl_html(match: re.Match[str]) -> str:
        prefix, raw_url, suffix = match.group(1), match.group(2), match.group(3)
        new_url, _ = resolve_and_rewrite_url(raw_url.strip(), is_media_ctx=True)
        if new_url is None:
            return match.group(0)
        return f"{prefix}{new_url}{suffix}"

    converted = MD_LINK_RE.sub(repl_md, text)
    converted = HTML_ATTR_RE.sub(repl_html, converted)
    converted = apply_title_override(converted, dest_rel.as_posix())
    return converted


def build_index_md(docs_root: Path, file_map: dict[Path, Path]) -> str:
    """トップページ（content/index.md）を生成する。"""
    dest_to_src = {v: k for k, v in file_map.items()}
    lines = [
        "---",
        "title: CuteStrike Stage Editor Documents",
        "---",
        "",
        "CuteStrike のステージエディターに関する公式ドキュメント・実践レッスン集です。",
        "はじめての方は、上から順番に読み進めるのがおすすめです。",
        "",
        "## 読む順番ガイド",
        "",
    ]

    guide_entries = [
        (
            "stage-edit-guide.md",
            "はじめてのステージ・クエスト制作ガイド（基本編）",
            "まずは 1 面作って試遊 → 基本操作・`F1〜F4`・ブロック・ルート・投稿まで",
        ),
        (
            "stage-edit-lessons.md",
            "黒曜宮のステージ制作レッスン　全10面",
            "第1面〜第10面を実際に作りながらギミックとイベントを学ぶ実践コース（各面の目次つき）",
        ),
        (
            "stage-edit-advanced.md",
            "ステージ・クエスト制作ガイド（応用編・アドバンスド）",
            "共通ギミック設定・`F5 イベント`・地雷／ルール・`HP / TTK`・バランス設計ノウハウ",
        ),
    ]
    step_no = 1
    for rel_str, fallback_title, desc in guide_entries:
        dest_rel = Path(rel_str)
        if dest_rel in dest_to_src:
            title = extract_title(docs_root / dest_to_src[dest_rel]) or fallback_title
            lines.append(f"{step_no}. **[{title}]({rel_str})**  ")
            lines.append(f"   {desc}")
            step_no += 1

    lines.extend(
        [
            "",
            "## リファレンス・用語集",
            "",
            "クエスト作成時にギミックやアイコンの仕様を確認したいときに参照してください。",
            "",
            "- **[アイコンの一覧](specs/ui-icons.md)** — エディターやバトル画面に表示されるアイコン一覧",
            "- **[ギミックの一覧](specs/gimmicks.md)** — ステージに置けるギミックの全体像",
            "- **[仕様・リファレンス一覧](specs/index.md)** — ステージの仕掛け・床・外壁・装置・拾う物・敵能力・状態異常・クエストルール",
            "- **[ゲーム用語集](glossary/index.md)** — 画面の英語表記 ↔ 日本語対応表と主要概念（`TTK`・`GimmickSettings`・`HP_LINK` など）",
            "",
        ]
    )
    return "\n".join(lines)


def build_lessons_index_md(docs_root: Path, file_map: dict[Path, Path]) -> str:
    """lessons フォルダのインデックスを生成する。"""
    dest_to_src = {v: k for k, v in file_map.items()}
    lesson_dests = sorted(p for p in dest_to_src if p.parent == Path("lessons"))
    lines = [
        "---",
        "title: 実践レッスン各面（02〜10）",
        "---",
        "",
        "黒曜宮のステージ制作レッスンの第2面〜第10面の一覧です。",
        "全体目次・第1面・共通設定は [黒曜宮のステージ制作レッスン　全10面](../stage-edit-lessons.md) をご覧ください。",
        "",
    ]
    for dest_rel in lesson_dests:
        title = extract_title(docs_root / dest_to_src[dest_rel])
        lines.append(f"- [{title}]({dest_rel.name})")
    lines.append("")
    return "\n".join(lines)


def build_specs_index_md(docs_root: Path, file_map: dict[Path, Path]) -> str:
    """specs フォルダのインデックスを生成する。"""
    dest_to_src = {v: k for k, v in file_map.items()}
    lines = [
        "---",
        "title: 仕様・リファレンス",
        "---",
        "",
        "クエスト・ステージ作成時に参照できるギミック・アイコン・ルールの仕様書一覧です。",
        "",
    ]
    for spec_str in SPEC_FILES:
        dest_rel = Path(spec_str)
        if dest_rel in dest_to_src:
            title = extract_title(docs_root / dest_to_src[dest_rel])
            lines.append(f"- [{title}]({dest_rel.name})")
    lines.append("")
    return "\n".join(lines)


def build_glossary_index_md(docs_root: Path, file_map: dict[Path, Path]) -> str:
    """glossary フォルダのインデックスを生成する。"""
    dest_to_src = {v: k for k, v in file_map.items()}
    glossary_dests = sorted(
        p
        for p in dest_to_src
        if p.parent == Path("glossary") and p.name.lower() != "readme.md"
    )
    lines = [
        "---",
        "title: 用語集",
        "---",
        "",
        "CuteStrike の画面表記やステージ制作で使われる用語の解説です。",
        "",
    ]
    if Path("glossary/README.md") in dest_to_src:
        lines.append("- **[ゲーム用語集（総合一覧）](README.md)**")
    for dest_rel in glossary_dests:
        title = extract_title(docs_root / dest_to_src[dest_rel])
        lines.append(f"- [{title}]({dest_rel.name})")
    lines.append("")
    return "\n".join(lines)


def sync(docs_root: Path) -> None:
    if not docs_root.is_dir():
        print(f"エラー: 同期元フォルダが見つかりません: {docs_root}", file=sys.stderr)
        sys.exit(1)

    file_map = collect_file_map(docs_root)
    if not file_map:
        print("エラー: 公開対象の Markdown ファイルが 0 件です。", file=sys.stderr)
        sys.exit(1)

    if CONTENT_DIR.exists():
        shutil.rmtree(CONTENT_DIR)
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    (CONTENT_DIR / ".gitkeep").touch()

    media_map: dict[Path, Path] = {}
    excluded_links: set[str] = set()

    # Markdown を変換してコピー
    for src_rel, dest_rel in sorted(file_map.items()):
        converted = process_markdown(
            src_rel, dest_rel, docs_root, file_map, media_map, excluded_links
        )
        dest_path = CONTENT_DIR / dest_rel
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        dest_path.write_text(converted, encoding="utf-8")

    # 参照メディアをコピー
    for src_rel, dest_rel in sorted(media_map.items()):
        src_path = docs_root / src_rel
        dest_path = CONTENT_DIR / dest_rel
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_path, dest_path)

    # 各種インデックスページを生成
    (CONTENT_DIR / "index.md").write_text(
        build_index_md(docs_root, file_map), encoding="utf-8"
    )
    if (CONTENT_DIR / "lessons").is_dir():
        (CONTENT_DIR / "lessons" / "index.md").write_text(
            build_lessons_index_md(docs_root, file_map), encoding="utf-8"
        )
    if (CONTENT_DIR / "specs").is_dir():
        (CONTENT_DIR / "specs" / "index.md").write_text(
            build_specs_index_md(docs_root, file_map), encoding="utf-8"
        )
    if (CONTENT_DIR / "glossary").is_dir():
        (CONTENT_DIR / "glossary" / "index.md").write_text(
            build_glossary_index_md(docs_root, file_map), encoding="utf-8"
        )

    print(
        f"同期完了: Markdown {len(file_map)} 件 + インデックス 4 件、メディア {len(media_map)} 件をコピーしました。"
    )
    if excluded_links:
        print(
            f"未公開ドキュメントへのリンク {len(excluded_links)} 種類をリンク切れ防止のためテキスト化しました。"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="CuteStrike/docs から公開対象ドキュメントと画像を Quartz content/ へ同期します。"
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=DEFAULT_DOCS_ROOT,
        help=f"同期元の docs フォルダ（既定: {DEFAULT_DOCS_ROOT}）",
    )
    args = parser.parse_args()
    sync(args.source)


if __name__ == "__main__":
    main()
