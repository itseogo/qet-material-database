#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""
Bulk-import verified GTIN/EAN numbers into data/<Category>/<Manufacturer>/<Series>.csv.

Usage:
    python scripts/import_gtins.py path/to/gtin_mapping.csv

Input CSV format (semicolon or comma separated, optional header):
    Bestellnummer;GTIN
    5TE6800;4001869311982

Matches against both Artikelnummer (col 2) and Bestellnummer (col 4), validates
every GTIN-8/12/13/14 check digit, and only updates matching rows. Run
`python scripts/build_lists.py` afterwards to regenerate combined DE + EN files.
"""

from pathlib import Path
import sys

from build_lists import COL_GTIN, DATA_DIR, EXPECTED_COLS, is_valid_gtin


def load_mapping(path: Path) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for lineno, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        sep = ";" if ";" in line else ","
        parts = [p.strip() for p in line.split(sep)]
        if len(parts) < 2:
            continue
        key, gtin = parts[0], parts[1]
        if key.lower() in ("bestellnummer", "artikelnummer", "designation", "manufacturer_reference"):
            continue
        if not is_valid_gtin(gtin):
            raise ValueError(f"{path}:{lineno}: invalid GTIN check digit for {key!r}: {gtin!r}")
        mapping[key] = gtin
    return mapping


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/import_gtins.py <gtin_mapping.csv>", file=sys.stderr)
        return 2

    mapping = load_mapping(Path(sys.argv[1]))
    updated_rows = 0
    updated_files = 0

    for csv_file in sorted(DATA_DIR.rglob("*.csv")):
        if csv_file.name.endswith("_all.csv"):
            continue
        lines = csv_file.read_text(encoding="utf-8").splitlines()
        if len(lines) < 2:
            continue
        changed = False
        out = lines[:2]
        for line in lines[2:]:
            if not line.strip():
                continue
            cols = line.split(";")
            if len(cols) != EXPECTED_COLS:
                raise ValueError(f"{csv_file}: expected {EXPECTED_COLS} columns, found {len(cols)}")
            art = cols[1].strip()
            ref = cols[3].strip()
            gtin = mapping.get(art) or mapping.get(ref)
            if gtin and cols[COL_GTIN].strip() != gtin:
                cols[COL_GTIN] = gtin
                changed = True
                updated_rows += 1
            out.append(";".join(cols))
        if changed:
            csv_file.write_text("\n".join(out) + "\n", encoding="utf-8")
            updated_files += 1

    print(f"Updated {updated_rows} rows across {updated_files} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
