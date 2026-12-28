#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""
Build combined QElectroTech material list CSV files (English default + optional German)
from the single-source granular data-german/<Category>/<Manufacturer>/<Series>.csv files.

Generates (English — default):
  - data-english/<EnglishCategory>/<Manufacturer>/<Series>.csv
  - data-english/<EnglishCategory>/<Manufacturer>/<Manufacturer>_all.csv
  - data-english/<EnglishCategory>/<EnglishCategory>_all.csv
  - manufacturers/<id>.csv (per-manufacturer combined English CSV for online catalog)
  - index.json (online catalog manifest with database_updated, commit, manufacturers)
  - qet_material_list.csv

Generates (German — optional):
  - data-german/<Category>/<Manufacturer>/<Manufacturer>_all.csv
  - data-german/<Category>/<Category>_all.csv
  - manufacturers_de/<id>.csv (per-manufacturer combined German CSV for online catalog)
  - index_de.json (online catalog manifest for German catalog)
  - qet_material_list_de.csv

Also validates column counts (26 columns, including GTIN, coil_voltage, power_rating), GTIN-8/12/13/14 check digits,
unique article numbers, and complete German -> English category mappings.
"""

from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

from i18n_en import translate_function, translate_text

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data-german"
EN_DIR = REPO_ROOT / "data-english"
MFR_DIR = REPO_ROOT / "manufacturers"
MFR_DIR_DE = REPO_ROOT / "manufacturers_de"

HEADER_LINES_DE = [
    "Artikelbeschreibung;Artikelnummer;Hersteller;Bestellnummer;Interne Nummer;Lieferant;Menge;Einheit;Funktion;Kommentar;Anmerkungen;Modell;Kategorie;Nennspannung;Nennstrom;Anlage (=);Ort (+);Breite [mm];Höhe [mm];Tiefe [mm];Hilfsblock;Anzahl Adern;Aderfarben;GTIN;Spulenspannung;Leistung",
    "description;designation;manufacturer;manufacturer_reference;machine_manufacturer_reference;supplier;quantity;unity;function;comment;notes;model;category;voltage_rating;current_rating;plant;location;width;height;depth;auxiliary;cores;core_colors;GTIN;coil_voltage;power_rating",
]

HEADER_LINES_EN = [
    "Textual description;Article number;Manufacturer;Order number;Internal number;Supplier;Quantity;Unity;Function;Annotation;Notes;Model;Category;Rated voltage;Rated current;Plant (=);Location (+);Width [mm];Height [mm];Depth [mm];Auxiliary block;Number of cores;Core colors;GTIN;Coil voltage;Power rating",
    "description;designation;manufacturer;manufacturer_reference;machine_manufacturer_reference;supplier;quantity;unity;function;comment;notes;model;category;voltage_rating;current_rating;plant;location;width;height;depth;auxiliary;cores;core_colors;GTIN;coil_voltage;power_rating",
]

EXPECTED_COLS = 26
COL_DESC = 0
COL_UNITY = 7
COL_FUNC = 8
COL_COMMENT = 9
COL_NOTES = 10
COL_CATEGORY = 12
COL_GTIN = 23

DIR_TO_EN = {
    "Allgemeine": "General",
    "Elektromobilitaet": "E_Mobility",
    "Heizung": "Heater",
    "Kabel": "Cables",
    "Kabeleinfuehrung": "Cable_Entries",
    "Klemmen": "Terminals",
    "Klimatisierung": "Climate_Control",
    "KNX": "KNX",
    "Leuchte": "Light",
    "Mechanik": "Mechanics",
    "Messgeraete_Pruefeinrichtungen": "Measuring_Instruments",
    "Photovoltaik": "Photovoltaics",
    "Relais_Schuetze": "Relays_Contactors",
    "Schutzeinrichtungen": "Protection_Devices",
    "Sensorik_Schalter_Taster": "Sensors_Switches_Pushbuttons",
    "Spannungsquelle_und_Generator": "Voltage_Source_Generator",
    "SPS": "PLC",
    "Stecker": "Plugs",
    "Transformatoren": "Transformers",
    "Umformer": "Converters",
}

CATEGORY_TO_EN = {
    "Allgemeine": "General",
    "Elektromobilität": "E-Mobility",
    "Heizung": "Heater",
    "Kabel": "Cable",
    "Kabeleinführung": "Cable Entry",
    "Klemmen": "Terminals",
    "Klimatisierung": "Climate Control",
    "KNX": "KNX",
    "Leuchte": "Light",
    "Mechanik": "Mechanics",
    "Messgeräte, Prüfeinrichtungen": "Measuring instruments, testing equipment",
    "Photovoltaik": "Photovoltaics",
    "Relais, Schütze": "Relays, contactors",
    "Schutzeinrichtungen": "Protection devices",
    "Sensorik, Schalter und Taster": "Sensors, switches and pushbuttons",
    "Spannungsquelle und Generator": "Voltage source and generator",
    "SPS": "PLC",
    "Stecker": "Plugs",
    "Transformatoren": "Transformers",
    "Umformer": "Converters",
}

UNITY_TO_EN = {
    "stk": "pcs",
    "Stk": "pcs",
}


def is_valid_gtin(gtin: str) -> bool:
    if not gtin.isdigit() or len(gtin) not in (8, 12, 13, 14):
        return False
    digits = [int(ch) for ch in gtin]
    total = sum(d * (3 if i % 2 == 0 else 1) for i, d in enumerate(reversed(digits[:-1])))
    return (10 - (total % 10)) % 10 == digits[-1]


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
        gtin = cols[COL_GTIN].strip()
        if gtin and not is_valid_gtin(gtin):
            raise ValueError(f"{path}:{lineno}: invalid GTIN check digit: {gtin!r}")
        rows.append(line)
    return rows


def translate_row_to_en(row: str, source_path: Path) -> str:
    cols = row.split(";")
    cols[COL_DESC] = translate_text(cols[COL_DESC])
    cols[COL_FUNC] = translate_function(cols[COL_FUNC])
    if cols[COL_COMMENT]:
        cols[COL_COMMENT] = translate_text(cols[COL_COMMENT])
    if cols[COL_NOTES]:
        cols[COL_NOTES] = translate_text(cols[COL_NOTES])
    cat = cols[COL_CATEGORY]
    if cat in CATEGORY_TO_EN:
        cols[COL_CATEGORY] = CATEGORY_TO_EN[cat]
    elif cat:
        print(
            f"WARNING: unmapped category {cat!r} in {source_path.relative_to(REPO_ROOT)}",
            file=sys.stderr,
        )
    unit = cols[COL_UNITY]
    if unit in UNITY_TO_EN:
        cols[COL_UNITY] = UNITY_TO_EN[unit]
    return ";".join(cols)


def write_csv(path: Path, rows: list[str], header_lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(header_lines + rows) + "\n")


def slugify_manufacturer(name: str) -> str:
    slug = name.strip().lower()
    slug = slug.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    slug = re.sub(r"[^a-z0-9]+", "_", slug).strip("_")
    return slug or "unknown"


def git_short_commit() -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=REPO_ROOT,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return out
    except Exception:
        return ""


def git_latest_timestamp(paths: list[Path], fallback: str) -> str:
    if not paths:
        return fallback
    try:
        rel_paths = [str(p.relative_to(REPO_ROOT)).replace("\\", "/") for p in paths]
        out = subprocess.check_output(
            ["git", "log", "-1", "--format=%cI", "--", *rel_paths],
            cwd=REPO_ROOT,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        if out:
            dt = datetime.fromisoformat(out)
            return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:
        pass
    return fallback


def main() -> int:
    if EN_DIR.exists():
        shutil.rmtree(EN_DIR)
    EN_DIR.mkdir(parents=True, exist_ok=True)

    if MFR_DIR.exists():
        shutil.rmtree(MFR_DIR)
    MFR_DIR.mkdir(parents=True, exist_ok=True)

    if MFR_DIR_DE.exists():
        shutil.rmtree(MFR_DIR_DE)
    MFR_DIR_DE.mkdir(parents=True, exist_ok=True)

    all_rows_de: list[str] = []
    all_rows_en: list[str] = []
    seen_global: dict[str, Path] = {}
    mfr_rows_by_id: dict[str, list[str]] = defaultdict(list)
    mfr_rows_by_id_de: dict[str, list[str]] = defaultdict(list)
    mfr_display_name: dict[str, str] = {}
    mfr_source_files: dict[str, list[Path]] = defaultdict(list)

    for cat_dir in sorted((p for p in DATA_DIR.iterdir() if p.is_dir()), key=lambda p: p.name.casefold()):
        en_cat_name = DIR_TO_EN.get(cat_dir.name)
        if not en_cat_name:
            print(
                f"WARNING: unmapped category folder {cat_dir.name!r}, using original name for en/",
                file=sys.stderr,
            )
            en_cat_name = cat_dir.name
        en_cat_dir = EN_DIR / en_cat_name

        cat_rows_de: list[str] = []
        cat_rows_en: list[str] = []

        for mfr_dir in sorted((p for p in cat_dir.iterdir() if p.is_dir()), key=lambda p: p.name.casefold()):
            mfr_all_name = f"{mfr_dir.name}_all.csv"
            en_mfr_dir = en_cat_dir / mfr_dir.name
            mfr_rows_de: list[str] = []
            mfr_rows_en: list[str] = []

            for csv_file in sorted(mfr_dir.glob("*.csv"), key=lambda p: p.name.casefold()):
                if csv_file.name == mfr_all_name:
                    continue
                rows_de = read_series_rows(csv_file)
                rows_en: list[str] = []
                for row in rows_de:
                    cols = row.split(";")
                    art = cols[1].strip()
                    if art:
                        if art in seen_global:
                            print(
                                f"WARNING: duplicate article number {art!r} in {csv_file.relative_to(REPO_ROOT)} "
                                f"(already in {seen_global[art].relative_to(REPO_ROOT)})",
                                file=sys.stderr,
                            )
                        else:
                            seen_global[art] = csv_file
                    row_en = translate_row_to_en(row, csv_file)
                    rows_en.append(row_en)

                    mfr_name = cols[2].strip() or mfr_dir.name.replace("_", " ")
                    mfr_id = slugify_manufacturer(mfr_name)
                    mfr_rows_by_id[mfr_id].append(row_en)
                    mfr_rows_by_id_de[mfr_id].append(row)
                    mfr_display_name.setdefault(mfr_id, mfr_name)
                    if csv_file not in mfr_source_files[mfr_id]:
                        mfr_source_files[mfr_id].append(csv_file)

                write_csv(en_mfr_dir / csv_file.name, rows_en, HEADER_LINES_EN)
                mfr_rows_de.extend(rows_de)
                mfr_rows_en.extend(rows_en)

            if mfr_rows_de:
                write_csv(mfr_dir / mfr_all_name, mfr_rows_de, HEADER_LINES_DE)
                write_csv(en_mfr_dir / mfr_all_name, mfr_rows_en, HEADER_LINES_EN)
                cat_rows_de.extend(mfr_rows_de)
                cat_rows_en.extend(mfr_rows_en)

        if cat_rows_de:
            write_csv(cat_dir / f"{cat_dir.name}_all.csv", cat_rows_de, HEADER_LINES_DE)
            write_csv(en_cat_dir / f"{en_cat_name}_all.csv", cat_rows_en, HEADER_LINES_EN)
            all_rows_de.extend(cat_rows_de)
            all_rows_en.extend(cat_rows_en)

    all_csv_path = REPO_ROOT / "qet_material_list.csv"
    all_csv_de_path = REPO_ROOT / "qet_material_list_de.csv"
    write_csv(all_csv_path, all_rows_en, HEADER_LINES_EN)
    write_csv(all_csv_de_path, all_rows_de, HEADER_LINES_DE)

    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manufacturers_index: list[dict[str, object]] = []
    manufacturers_index_de: list[dict[str, object]] = []
    for mfr_id in sorted(mfr_rows_by_id.keys(), key=lambda k: mfr_display_name[k].casefold()):
        rows = mfr_rows_by_id[mfr_id]
        mfr_csv = MFR_DIR / f"{mfr_id}.csv"
        write_csv(mfr_csv, rows, HEADER_LINES_EN)
        sha256 = hashlib.sha256(mfr_csv.read_bytes()).hexdigest()
        updated = git_latest_timestamp(mfr_source_files[mfr_id], now_utc)
        manufacturers_index.append(
            {
                "id": mfr_id,
                "name": mfr_display_name[mfr_id],
                "file": f"manufacturers/{mfr_id}.csv",
                "items": len(rows),
                "updated": updated,
                "sha256": sha256,
            }
        )

        rows_de = mfr_rows_by_id_de[mfr_id]
        mfr_csv_de = MFR_DIR_DE / f"{mfr_id}.csv"
        write_csv(mfr_csv_de, rows_de, HEADER_LINES_DE)
        sha256_de = hashlib.sha256(mfr_csv_de.read_bytes()).hexdigest()
        manufacturers_index_de.append(
            {
                "id": mfr_id,
                "name": mfr_display_name[mfr_id],
                "file": f"manufacturers_de/{mfr_id}.csv",
                "items": len(rows_de),
                "updated": updated,
                "sha256": sha256_de,
            }
        )

    db_updated = max(
        (str(entry["updated"]) for entry in manufacturers_index),
        default=now_utc,
    )
    commit_short = git_short_commit()
    index_payload = {
        "database_updated": db_updated,
        "commit": commit_short,
        "all_csv": "qet_material_list.csv",
        "all_sha256": hashlib.sha256(all_csv_path.read_bytes()).hexdigest(),
        "manufacturers": manufacturers_index,
    }
    (REPO_ROOT / "index.json").write_text(
        json.dumps(index_payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    index_payload_de = {
        "database_updated": db_updated,
        "commit": commit_short,
        "all_csv": "qet_material_list_de.csv",
        "all_sha256": hashlib.sha256(all_csv_de_path.read_bytes()).hexdigest(),
        "manufacturers": manufacturers_index_de,
    }
    (REPO_ROOT / "index_de.json").write_text(
        json.dumps(index_payload_de, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(
        f"Built combined EN (default) + DE (optional) lists + index.json + index_de.json successfully: "
        f"{len(all_rows_en)} total items across {len(manufacturers_index)} manufacturers."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
