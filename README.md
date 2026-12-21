# QElectroTech Material & Cable Database

Offene, modulare Artikel- und Kabeldatenbank im nativen **QElectroTech**-CSV-Format (`;` getrennt, 2 Kopfzeilen, inkl. Adernzahl, VDE-Aderfarben und Außendurchmesser in `Breite [mm]`).

*Open, modular parts and cable database in native **QElectroTech** CSV format (`;` separated, 2 header rows, including core count, VDE core colors, and cable outer diameters in `Breite [mm]`).*

> **Direkt-Download komplette Datenbank (alle 419 Artikel):**
> 👉 [qet_material_list.csv herunterladen (Raw)](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list.csv) *(Rechtsklick → „Ziel speichern unter…“)*
> Oder gesamtes Repository als ZIP: **Code → Download ZIP**

---

## Aufbau / Structure

Jede CSV-Datei in diesem Repository ist direkt in QElectroTech nutzbar (entweder als eigene Materialliste oder über den Import im Materiallisten-Manager). Du kannst genau die Granularität herunterladen, die du brauchst:

1. **Komplette Datenbank (alle Kategorien & Hersteller):**
   - [`qet_material_list.csv`](qet_material_list.csv)
2. **Ganze Kategorie (alle Hersteller einer Kategorie):**
   - [`data/Kabel/Kabel_all.csv`](data/Kabel/Kabel_all.csv)
   - [`data/Klemmen/Klemmen_all.csv`](data/Klemmen/Klemmen_all.csv)
   - [`data/Schutzeinrichtung/Schutzeinrichtung_all.csv`](data/Schutzeinrichtung/Schutzeinrichtung_all.csv)
3. **Ganzer Hersteller innerhalb einer Kategorie:**
   - `data/<Kategorie>/<Hersteller>/<Hersteller>_all.csv` (z. B. [`data/Kabel/Lapp/Lapp_all.csv`](data/Kabel/Lapp/Lapp_all.csv))
4. **Einzelne Baureihe / Kabelserie:**
   - `data/<Kategorie>/<Hersteller>/<Serie>.csv` (z. B. [`data/Kabel/Lapp/NYM-J.csv`](data/Kabel/Lapp/NYM-J.csv), [`data/Kabel/Lapp/OELFLEX_CLASSIC_110_CY.csv`](data/Kabel/Lapp/OELFLEX_CLASSIC_110_CY.csv), [`data/Kabel/Telegaertner/Patchkabel_RJ45.csv`](data/Kabel/Telegaertner/Patchkabel_RJ45.csv))

---

## Enthaltene Kategorien & Hersteller / Included Categories

### `data/Kabel/` (381 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Lapp** | [`Lapp_all.csv`](data/Kabel/Lapp/Lapp_all.csv) | `NYM-J`, `NYY-J`, `OELFLEX_CLASSIC_110`, `OELFLEX_CLASSIC_110_CY`, `H07RN-F` (bis 240 mm²), `LiYCY`, `Cat7_Verlegekabel` (Simplex & Duplex) |
| **Helukabel** | [`Helukabel_all.csv`](data/Kabel/Helukabel/Helukabel_all.csv) | `NYM-J`, `NYY-J`, `JZ-500_OZ-500`, `Y-CY-JZ_Y-CY-OZ`, `H07RN-F` (bis 300 mm²), `LiYCY`, `Cat7_Verlegekabel` |
| **Faber Kabel** | [`Faber_Kabel_all.csv`](data/Kabel/Faber_Kabel/Faber_Kabel_all.csv) | `NYM-J`, `NYY-J`, `YSLY-JZ_YSLY-OZ`, `YSLYCY-JZ_YSLYCY-OZ`, `H07RN-F` (bis 300 mm²), `LiYCY`, `Cat7_Verlegekabel` (Simplex & Duplex) |
| **Telegärtner** | [`Telegaertner_all.csv`](data/Kabel/Telegaertner/Telegaertner_all.csv) | `Patchkabel_RJ45` (Cat.6A S/FTP, 0,5 m – 10,0 m, fertig konfektioniert) |

### `data/Klemmen/` (21 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Wago** | [`Wago_all.csv`](data/Klemmen/Wago/Wago_all.csv) | `TOPJOB_S_Durchgangsklemmen`, `TOPJOB_S_Installationsetagenklemmen`, `TOPJOB_S_Trennklemmen` |

### `data/Schutzeinrichtung/` (17 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Eaton** | [`Eaton_all.csv`](data/Schutzeinrichtung/Eaton/Eaton_all.csv) | `LS-Schalter_PXL`, `FI-LS_PXK`, `FI-Schalter_PXF` |
| **Siemens** | [`Siemens_all.csv`](data/Schutzeinrichtung/Siemens/Siemens_all.csv) | `LS-Schalter_5SY` |

---

## Verwendung in QElectroTech / Usage in QElectroTech

1. Gewünschte CSV-Datei über GitHub (**Raw → Speichern unter…**) herunterladen.
2. In QElectroTech unter **Einstellungen → Allgemein → Sammlungen → Datei der Materialliste** auswählen (oder in eine bestehende Materialliste importieren).
3. Für gemeinsame Material- und Kabelliste zusätzlich die Option **Materialliste für Kabeltypen verwenden** (Kategorie `Kabel`) aktivieren.
4. Bei Kabeln enthält das Feld **`Breite [mm]`** den ca.-Außendurchmesser in mm (bei Duplex-Kabeln `Breite [mm]` × `Höhe [mm]`) für Kabeleinführungs- und Verschraubungstabellen.

---

## Mitwirken / Contributing

Neue Artikel oder Serien bitte immer in die jeweilige Einzeldatei unter `data/<Kategorie>/<Hersteller>/<Serie>.csv` eintragen und anschließend das Build-Skript ausführen, damit alle Sammeldateien (`*_all.csv` und `qet_material_list.csv`) automatisch neu erzeugt und validiert werden:

```bash
python scripts/build_lists.py
```

Bitte nur sachliche, öffentlich zugängliche technische Daten eintragen – **keine** Produktbilder, **keine** Herstellerlogos, **keine** PDF-Datenblätter, **keine** kopierten Werbetexte und **keine** Einkaufspreise.

---

## Lizenz & Rechtlicher Hinweis / License & Disclaimer

- **Lizenz:** Die Datensätze in diesem Repository stehen unter **CC0 1.0 Universal** (siehe [`LICENSE`](LICENSE)).
- **Markenhinweis:** Dies ist ein unabhängiges Open-Source-Community-Projekt und steht in keiner Verbindung zu den genannten Herstellern. Alle genannten Marken-, Firmen- und Produktnamen sind Eigentum der jeweiligen Rechteinhaber und dienen ausschließlich der eindeutigen Identifikation realer Bauteile.
- **Haftungsausschluss:** Alle Angaben (Artikelnummern, Querschnitte, Aderfarben, Abmessungen, Außendurchmesser) erfolgen nach bestem Wissen, jedoch **ohne Gewähr**. Für verbindliche Elektroplanung, Auslegung, Sicherheit und Bestellung sind ausschließlich die jeweils aktuellen offiziellen Herstellerdatenblätter maßgeblich.
