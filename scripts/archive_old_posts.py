#!/usr/bin/env python3
"""
古い記事を _posts/ から archive/ へ移動するスクリプト（Git履歴に残したままJekyllビルドから除外）
"""
import os
import re
import shutil
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

JST = timezone(timedelta(hours=9))
REPO_ROOT = Path(__file__).parent.parent
ARCHIVE_AFTER_DAYS = int(os.environ.get("ARCHIVE_AFTER_DAYS", "60"))
_DATE_PREFIX_RE = re.compile(r"^\d{4}-\d{2}-\d{2}")


def archive_old_posts(
    repo_root: Path = REPO_ROOT,
    keep_days: int = ARCHIVE_AFTER_DAYS,
    today: date | None = None,
) -> list[tuple[Path, Path]]:
    """keep_days より古い記事を _posts/<sub> から archive/<sub> へ移動する（各サブフォルダ最低1件は残す）"""
    base_date = today or datetime.now(JST).date()
    cutoff_str = (base_date - timedelta(days=keep_days)).isoformat()
    moved: list[tuple[Path, Path]] = []

    for sub in ("daily_news", "arxiv"):
        src_dir = repo_root / "_posts" / sub
        if not src_dir.exists():
            continue
        files = sorted(f for f in src_dir.glob("*.md") if _DATE_PREFIX_RE.match(f.name))
        if len(files) <= 1:
            continue
        # 全件が cutoff より古くても、最新1件は必ず _posts/ に残す
        candidates = files[:-1]
        sub_moved = 0
        for src in candidates:
            if src.name[:10] < cutoff_str:
                dst_dir = repo_root / "archive" / sub
                dst_dir.mkdir(parents=True, exist_ok=True)
                dst = dst_dir / src.name
                shutil.move(str(src), str(dst))
                moved.append((src, dst))
                sub_moved += 1
        print(f"archive [{sub}]: cutoff={cutoff_str} 移動={sub_moved} 件 / 残り={len(files) - sub_moved} 件")

    return moved


def main() -> None:
    moved = archive_old_posts()
    print(f"アーカイブ完了: 計 {len(moved)} 件を archive/ へ移動")


if __name__ == "__main__":
    main()
