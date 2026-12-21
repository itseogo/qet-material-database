#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""
Build combined QElectroTech material list CSV files from the granular
data/<Category>/<Manufacturer>/<Series>.csv source files.

Generates:
  - data/<Category>/<Manufacturer>/<Manufacturer>_all.csv
  - data/<Category>/<Category>_all.csv
  - qet_material_list.csv (all categories and manufacturers combined)

Also validates column counts (23 columns) and unique article numbers.
"""

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"

HEADER_LINES = [
    "Artikelbeschreibung;Artikelnummer;Hersteller;Bestellnummer;Interne Nummer;Lieferant;Menge;Einheit;Funktion;Kommentar;Anmerkungen;Modell;Kategorie;Nennspannung;Nennstrom;Anlage (=);Ort (+);Breite [mm];Höhe [mm];Tiefe [mm];Hilfsblock;Anzahl Adern;Aderfarben",
    "description;designation;manufacturer;manufacturer_reference;machine_manufacturer_reference;supplier;quantity;unity;function;comment;notes;model;category;voltage_rating;current_rating;plant;location;width;height;depth;auxiliary;cores;core_colors",
]
EXPECTED_COLS = 23


def read_series_rows(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) < 2:
        raise ValueError(f"{path}: missing 2-line QET header")
    rows: list[str] = []
    for lineno, line in enumerate(lines[2:], start=3):
        if not line.strip():
            continue
        cols = line.split(";")
        if len(cols) != EXPECTED_COLS:
            raise ValueError(f"{path}:{lineno}: expected {EXPECTED_COLS} columns, found {len(cols)}")
        rows.append(line)
    return rows


def write_csv(path: Path, rows: list[str]) -> None:
    path.write_text("\n".join(HEADER_LINES + rows) + "\n", encoding="utf-8")


def main() -> int:
    all_rows: list[str] = []
    seen_global: dict[str, Path] = {}

    for cat_dir in sorted(p for p in DATA_DIR.iterdir() if p.is_dir()):
        cat_rows: list[str] = []
        for mfr_dir in sorted(p for p in cat_dir.iterdir() if p.is_dir()):
            mfr_all_name = f"{mfr_dir.name}_all.csv"
            mfr_rows: list[str] = []
            for csv_file in sorted(mfr_dir.glob("*.csv")):
                if csv_file.name == mfr_all_name:
                    continue
                rows = read_series_rows(csv_file)
                for row in rows:
                    art = row.split(";")[1].strip()
                    if art:
                        if art in seen_global:
                            print(
                                f"WARNING: duplicate article number {art!r} in {csv_file.relative_to(REPO_ROOT)} "
                                f"(already in {seen_global[art].relative_to(REPO_ROOT)})",
                                file=sys.stderr,
                            )
                        else:
                            seen_global[art] = csv_file
                mfr_rows.extend(rows)

            if mfr_rows:
                write_csv(mfr_dir / mfr_all_name, mfr_rows)
                cat_rows.extend(mfr_rows)

        if cat_rows:
            write_csv(cat_dir / f"{cat_dir.name}_all.csv", cat_rows)
            all_rows.extend(cat_rows)

    write_csv(REPO_ROOT / "qet_material_list.csv", all_rows)
    print(f"Built combined lists successfully: {len(all_rows)} total items.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
