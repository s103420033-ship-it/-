#!/usr/bin/env python3
"""Validate the Library image metadata CSV and key manga workflow constraints.

This does not validate image pixels, SHA-256, source conversations, or final adoption.
Those require human review and access to the original Library assets.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "assets" / "IMAGE_INVENTORY.csv"
MANIFEST_PATH = ROOT / "assets" / "IMAGE_INVENTORY_MANIFEST.json"
PAGE_TEMPLATE_PATH = ROOT / "templates" / "PAGE_RECORD.md"
PAGE_STATUS_PATH = ROOT / "projects" / "無聲的證詞" / "PAGE_STATUS.md"

REQUIRED_HEADERS = [
    "Asset ID", "File Name", "Library Path", "Project Group",
    "Provisional Status", "Classification Basis", "MIME Type",
    "Size Bytes", "Created At (UTC)", "SHA-256", "Notes",
]
MIME_BY_EXT = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


def main() -> None:
    if not CSV_PATH.exists():
        fail(f"Missing inventory: {CSV_PATH.relative_to(ROOT)}")
    if not MANIFEST_PATH.exists():
        fail(f"Missing manifest: {MANIFEST_PATH.relative_to(ROOT)}")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    expected_total = int(manifest["total_images"])
    expected_groups = manifest["project_group_counts"]
    expected_formats = manifest["format_counts"]

    with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_HEADERS:
            fail(f"Unexpected CSV headers: {reader.fieldnames}")
        rows = list(reader)

    if len(rows) != expected_total:
        fail(f"Expected {expected_total} rows, found {len(rows)}")

    asset_ids = [r["Asset ID"].strip() for r in rows]
    paths = [r["Library Path"].strip() for r in rows]
    if any(not x for x in asset_ids):
        fail("Blank Asset ID detected")
    if any(not x for x in paths):
        fail("Blank Library Path detected")
    if len(asset_ids) != len(set(asset_ids)):
        fail("Duplicate Asset ID detected")
    if len(paths) != len(set(paths)):
        fail("Duplicate Library Path detected")

    groups = Counter(r["Project Group"].strip() for r in rows)
    if dict(groups) != expected_groups:
        fail(f"Project group counts differ from manifest: {dict(groups)}")

    formats = Counter(Path(r["File Name"].strip()).suffix.lower().lstrip(".") for r in rows)
    if dict(formats) != expected_formats:
        fail(f"File extension counts differ from manifest: {dict(formats)}")

    for row in rows:
        filename = row["File Name"].strip()
        ext = Path(filename).suffix.lower()
        expected_mime = MIME_BY_EXT.get(ext)
        if not expected_mime:
            fail(f"Unsupported image extension: {filename}")
        if row["MIME Type"].strip() != expected_mime:
            fail(f"MIME/extension mismatch for {filename}")
        try:
            if int(row["Size Bytes"]) <= 0:
                fail(f"Non-positive size for {filename}")
        except (TypeError, ValueError):
            fail(f"Invalid Size Bytes for {filename}")
        try:
            datetime.fromisoformat(row["Created At (UTC)"].replace("Z", "+00:00"))
        except ValueError:
            fail(f"Invalid Created At timestamp for {filename}")
        sha = row["SHA-256"].strip()
        if sha and not re.fullmatch(r"[0-9a-fA-F]{64}", sha):
            fail(f"Invalid SHA-256 format for {filename}")

    if not PAGE_TEMPLATE_PATH.exists():
        fail("Missing PAGE_RECORD template")
    template = PAGE_TEMPLATE_PATH.read_text(encoding="utf-8")
    panel_rows = re.findall(r"^\|\s*[1-6]\s*\|", template, flags=re.MULTILINE)
    if len(panel_rows) != 6:
        fail(f"PAGE_RECORD template must contain 6 panel rows; found {len(panel_rows)}")
    if "六格，2 欄 × 3 排" not in template:
        fail("PAGE_RECORD template is missing the 2-column x 3-row page standard")

    if not PAGE_STATUS_PATH.exists():
        fail("Missing 無聲的證詞 page status")
    page_status = PAGE_STATUS_PATH.read_text(encoding="utf-8")
    page_rows = re.findall(r"^\|\s*第[1-6]頁\s*\|", page_status, flags=re.MULTILINE)
    if len(page_rows) != 6:
        fail(f"PAGE_STATUS must list pages 1–6; found {len(page_rows)}")

    print(
        "PASS: "
        f"{len(rows)} image metadata rows; "
        f"{len(paths)} unique Library paths; "
        f"{len(groups)} project groups; "
        f"{len(formats)} file extensions; "
        "6-panel page template; pages 1–6 status table."
    )
    print("NOTE: Image binaries, visual duplicates, source proof, and adoption are not automatically verified.")


if __name__ == "__main__":
    main()
