# QElectroTech Material & Cable Database

[🇬🇧 English](#english) | [🇩🇪 Deutsch](#deutsch) | [🇫🇷 Français](#francais)

---

<a id="english"></a>
## 🇬🇧 English

Open, modular parts and cable database in native **QElectroTech** CSV format (`;` separated, 2 header rows, including core count, DIN/VDE core colors, cable outer diameters in `Breite [mm]` / `width`, and a `GTIN` column with GTIN-8/12/13/14 check-digit validation).

> **Direct download – complete database (all 167,986 items, English default):**
> 👉 [Download `qet_material_list.csv` (Raw)](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list.csv) *(Right-click → "Save link as…")*
> *(Optional German edition: [`qet_material_list_de.csv`](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list_de.csv) & `data-german/` folder · Optional French edition: [`qet_material_list_fr.csv`](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list_fr.csv))*
> Or download the entire repository as a ZIP archive: **Code → Download ZIP**

### Online Material Catalog URLs (QElectroTech)

This database is currently available in **English**, **German**, and **French** (additional languages may be added in the future — community contributions are welcome).

In QElectroTech's **Online Material Catalog** dialog, click the settings icon (gear/sliders) at the top right and enter one of the following **Data source URL (`index.json`)** links, then click **Apply**:

| Edition | Data source URL (`index.json`) |
| :--- | :--- |
| **English (default)** | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index.json` |
| **German (Deutsch)** | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index_de.json` |
| **French (Français)** – category, unit and function only, other texts in English | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index_fr.json` |

All three manifests provide the full **Manufacturers** tab (160 manufacturers with individual CSV downloads and SHA-256 verification) as well as the **Articles (Article no. / GTIN)** search tab. Click **Reset to default** in the dialog at any time to switch back to the English default.

> [!NOTE]
> **Community Database Disclaimer:** This is an independent, community-maintained database and is **not** affiliated with, endorsed by, or officially provided by any of the listed manufacturers. All trademarks, company names, and product designations belong to their respective owners and are used solely for identification. Always verify technical data against official manufacturer datasheets before use.

### Structure

Every CSV file in this repository is ready to use directly in QElectroTech (either as your main materials list or via import in the Materials List manager). **English is the default** (`qet_material_list.csv` & `data-english/`), with an **optional German edition** (`qet_material_list_de.csv` & `data-german/`), both automatically generated from a single source:

1. **Complete database (all categories & manufacturers):**
   - [`qet_material_list.csv`](qet_material_list.csv) *(English — default)*
   - [`qet_material_list_de.csv`](qet_material_list_de.csv) *(German — optional)*
2. **Entire category (all manufacturers in one category — English):**
   - [`data-english/Cable_Entries/Cable_Entries_all.csv`](data-english/Cable_Entries/Cable_Entries_all.csv)
   - [`data-english/Cables/Cables_all.csv`](data-english/Cables/Cables_all.csv)
   - [`data-english/Climate_Control/Climate_Control_all.csv`](data-english/Climate_Control/Climate_Control_all.csv)
   - [`data-english/Converters/Converters_all.csv`](data-english/Converters/Converters_all.csv)
   - [`data-english/E_Mobility/E_Mobility_all.csv`](data-english/E_Mobility/E_Mobility_all.csv)
   - [`data-english/General/General_all.csv`](data-english/General/General_all.csv)
   - [`data-english/Heater/Heater_all.csv`](data-english/Heater/Heater_all.csv)
   - [`data-english/KNX/KNX_all.csv`](data-english/KNX/KNX_all.csv)
   - [`data-english/Light/Light_all.csv`](data-english/Light/Light_all.csv)
   - [`data-english/Measuring_Instruments/Measuring_Instruments_all.csv`](data-english/Measuring_Instruments/Measuring_Instruments_all.csv)
   - [`data-english/Mechanics/Mechanics_all.csv`](data-english/Mechanics/Mechanics_all.csv)
   - [`data-english/Photovoltaics/Photovoltaics_all.csv`](data-english/Photovoltaics/Photovoltaics_all.csv)
   - [`data-english/PLC/PLC_all.csv`](data-english/PLC/PLC_all.csv)
   - [`data-english/Plugs/Plugs_all.csv`](data-english/Plugs/Plugs_all.csv)
   - [`data-english/Protection_Devices/Protection_Devices_all.csv`](data-english/Protection_Devices/Protection_Devices_all.csv)
   - [`data-english/Relays_Contactors/Relays_Contactors_all.csv`](data-english/Relays_Contactors/Relays_Contactors_all.csv)
   - [`data-english/Sensors_Switches_Pushbuttons/Sensors_Switches_Pushbuttons_all.csv`](data-english/Sensors_Switches_Pushbuttons/Sensors_Switches_Pushbuttons_all.csv)
   - [`data-english/Terminals/Terminals_all.csv`](data-english/Terminals/Terminals_all.csv)
   - [`data-english/Transformers/Transformers_all.csv`](data-english/Transformers/Transformers_all.csv)
   - [`data-english/Voltage_Source_Generator/Voltage_Source_Generator_all.csv`](data-english/Voltage_Source_Generator/Voltage_Source_Generator_all.csv)
3. **Entire manufacturer within a category:**
   - `data-english/<Category>/<Manufacturer>/<Manufacturer>_all.csv` (e.g. [`data-english/Cables/Lapp/Lapp_all.csv`](data-english/Cables/Lapp/Lapp_all.csv))
4. **Individual product series:**
   - `data-english/<Category>/<Manufacturer>/<Series>.csv` (e.g. [`data-english/Cables/Lapp/NYM-J.csv`](data-english/Cables/Lapp/NYM-J.csv), [`data-english/Cables/Lapp/OELFLEX_CLASSIC_110_CY.csv`](data-english/Cables/Lapp/OELFLEX_CLASSIC_110_CY.csv), [`data-english/Cables/Telegaertner/Patchkabel_RJ45.csv`](data-english/Cables/Telegaertner/Patchkabel_RJ45.csv))

### Included Categories & Manufacturers

#### `data-english/General/` (176 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Bürkert GmbH & Co. KG** | [`Buerkert_all.csv`](data-english/General/Buerkert/Buerkert_all.csv) | `Magnetventile_6013_6213` (15: Type 6013 direct-acting & Type 6213 EV diaphragm 2/2-way solenoid valves 24 V DC) |
| **ekey biometric systems** | [`ekey_all.csv`](data-english/General/ekey/ekey_all.csv) | `ekey_Fingerprint_Zutrittskontrolle` (9: ekey dLine, xLine & sLine fingerprint scanners & REG/dLine controllers) |
| **FRITZ!** | [`FRITZ_all.csv`](data-english/General/FRITZ/FRITZ_all.csv) | `FRITZ_Box_Router` (FRITZ!Box 7690, 5690 Pro, 5590 Fiber, 6690 Cable, 7590 AX, 7530 AX, 4050, 6860 5G, 4690 – Wi-Fi 6/7, DSL/fibre/cable/5G), `FRITZ_Repeater` (Repeater 1200 AX, 6000, 3000 AX), `FRITZ_Powerline` (Powerline 1240 AX WLAN Set, 1260 WLAN Set), `FRITZ_Smart_Home` (Smart Gateway Zigbee/Matter, Smart Energy 250 power sensor) |
| **Hager** | [`Hager_all.csv`](data-english/General/Hager/Hager_all.csv) | `Zaehlerplatz_APZ_EnWG14a_Lastmanagement` (APZ/RfZ power supply kits `ZY3N2LS`/`ZY3N1LS`/`ZY5N2LS`, `ZZ45ZP6`/`ZZ45DS500`, § 14a EnWG kits `ZY14AEHZ`/`ZY14A3P`, load management CT sets `ZY1255LM`/`ZY2505LM`/`ZY4005LM`, `XEM470`/`XEM510` & `EC370`) |
| **Mobotix** | [`Mobotix_all.csv`](data-english/General/Mobotix/Mobotix_all.csv) | `IP_Kameras_und_Tuerstationen` (24: Mobotix IP cameras, T26 door stations & camera accessories) |
| **Ritto** | [`Ritto_all.csv`](data-english/General/Ritto/Ritto_all.csv) | `TwinBus_Sprechanlagen` (30: TwinBus indoor intercom stations, IP video sets, power supplies, Entravox & Acero door stations) |
| **Siedle** | [`Siedle_all.csv`](data-english/General/Siedle/Siedle_all.csv) | `Siedle_Sprechanlagen_und_Netzgeraete` (31: BTS/BTSV 850 bus telephones, BNG 650/NG 602 power supplies, Vario & Compact door stations) |
| **TCS TürControlSysteme AG** | [`TCS_all.csv`](data-english/General/TCS/TCS_all.csv) | `TCS_Tuersprechanlagen` (18: BVS20-SG/VBVS05-SG power supplies, TASTA/ecoos/sky audio & video indoor stations, ASI/AVU/AVC door stations & FBS/FFL modules) |
| **TechniSat Digital GmbH** | [`TechniSat_all.csv`](data-english/General/TechniSat/TechniSat_all.csv) | `SAT_Multischalter_LNB_Antennendosen` (20: TechniSwitch, TechniRouter SCR/Unicable & GigaSwitch multiswitches, UNYSAT LNBs, SATMAN 850 & RV 600 antenna outlets) |

#### `data-english/E_Mobility/` (55 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-english/E_Mobility/ABB/ABB_all.csv) | `Terra_AC_Wallbox` (Terra AC W11/W22-G5-R-0 & -C-0 11/22 kW 5 m Type 2 RFID WLAN/LAN/4G) |
| **ABL** | [`ABL_all.csv`](data-english/E_Mobility/ABL/ABL_all.csv) | `eMH1_eM4_Wallbox` (eMH1 / eMH1 Basic 11/22 kW 6.35 m Type 2 & eM4 Single Controller 22 kW) |
| **Fronius** | [`Fronius_all.csv`](data-english/E_Mobility/Fronius/Fronius_all.csv) | `Wattpilot_Wallbox` (Wattpilot Home & Go 11/22 J 2.0 & Wattpilot Flex Home/Pro 11/22 C6/C6E) |
| **go-e** | [`go-e_all.csv`](data-english/E_Mobility/go-e/go-e_all.csv) | `Gemini_flex_Wallbox` (go-e Charger Gemini flex & Gemini flex 2.0 11/22 kW CEE WLAN/LTE eSIM) |
| **Hager** | [`Hager_all.csv`](data-english/E_Mobility/Hager/Hager_all.csv) | `witty_Wallbox` (witty one 11 kW, witty solar / witty+ solar 22 kW, witty share 22 kW & witty pro 22 kW) |
| **Huawei** | [`Huawei_all.csv`](data-english/E_Mobility/Huawei/Huawei_all.csv) | `SCharger_Wallbox` (FusionCharge SCharger-7KS-S0 7.4 kW 1-phase & SCharger-22KT-S0 22 kW 3-phase) |
| **KEBA** | [`KEBA_all.csv`](data-english/E_Mobility/KEBA/KEBA_all.csv) | `KeContact_P30_P40_Wallbox` (KeContact P30 c-/x-series 22 kW & KeContact P40 11 kW Socket/6 m cable MID/MessEV) |
| **Mennekes** | [`Mennekes_all.csv`](data-english/E_Mobility/Mennekes/Mennekes_all.csv) | `AMTRON_Wallbox` (AMTRON Compact 2.0, Charge Control & 4You 110 11 kW Type 2 cable) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-english/E_Mobility/Schneider_Electric/Schneider_Electric_all.csv) | `EVlink_Wallbox` (EVlink Home / Home Smart 11 kW & EVlink Pro AC 11/22 kW Type 2/2S) |
| **SMA** | [`SMA_all.csv`](data-english/E_Mobility/SMA/SMA_all.csv) | `SMA_EV_Charger_Wallbox` (SMA EV Charger 22 & SMA eCharger 22 1.3–22 kW AC-Bidi) |
| **Tesla** | [`Tesla_all.csv`](data-english/E_Mobility/Tesla/Tesla_all.csv) | `Wall_Connector_Gen3` (Tesla Wall Connector Gen 3 22 kW 7.3 m Type 2 cable WLAN IP55) |
| **Tinkerforge** | [`Tinkerforge_all.csv`](data-english/E_Mobility/Tinkerforge/Tinkerforge_all.csv) | `WARP3_Charger_Wallbox` (WARP3 Charger Smart & Pro 11/22 kW 5 m / 7.5 m Type 2 cable MID/RFID) |
| **VW / Elli** | [`VW_Elli_all.csv`](data-english/E_Mobility/VW_Elli/VW_Elli_all.csv) | `ID_Charger_Elli_Wallbox` (ID. Charger Connect 2 & Pro 2 11/22 kW 4.5 m / 7.5 m Type 2 cable MID/LTE) |

#### `data-english/Sensors_Switches_Pushbuttons/` (1,111 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Berker** | [`Berker_all.csv`](data-english/Sensors_Switches_Pushbuttons/Berker/Berker_all.csv) | `S1_und_W1_IP55` (41: Berker S.1/B.3/B.7 flush-mount & W.1 IP55 surface-mount switches, pushbuttons & SCHUKO sockets) |
| **Busch-Jaeger** | [`Busch-Jaeger_all.csv`](data-english/Sensors_Switches_Pushbuttons/Busch-Jaeger/Busch-Jaeger_all.csv) | `Schalter_Steckdosen_UP_Ocean_IP44` (25: 2000/6 US, 20 EUC flush-mount & Ocean IP44 surface-mount switches & SCHUKO sockets) |
| **di-soric GmbH & Co. KG** | [`di-soric_all.csv`](data-english/Sensors_Switches_Pushbuttons/di-soric/di-soric_all.csv) | `Gabellichtschranken_und_Sensoren` (18: OGU fork light barriers 20–120 mm, IR inductive ring sensors, DCC inductive & OT 18/OR 18 photoelectric sensors) |
| **EUCHNER** | [`Euchner_all.csv`](data-english/Sensors_Switches_Pushbuttons/Euchner/Euchner_all.csv) | `Sicherheitsschalter_NZ_TZ_CES_MGB` (84: NZ1/TZ1/CES/MGB safety switches & position switches), `Positionsschalter_und_Grenztaster` (48: NG/N1A/NB01/SN/EGT position switches, single & multiple limit switches), `Sicherheitsschalter_CTP_CEM_NP` (56: CTP/CEM/NP/NZ safety switches & interlocks) |
| **ESYLUX** | [`ESYLUX_all.csv`](data-english/Sensors_Switches_Pushbuttons/ESYLUX/ESYLUX_all.csv) | `Praesenz_und_Bewegungsmelder` (25: PD-C 360i, MD-C 360i & RC 230i presence & motion detectors) |
| **Fuhrmeister** | [`Fuhrmeister_all.csv`](data-english/Sensors_Switches_Pushbuttons/Fuhrmeister/Fuhrmeister_all.csv) | `FR_Thermostate` (FR-SET NC/NO/CO & twin thermostats for enclosures) |
| **Gira** | [`Gira_all.csv`](data-english/Sensors_Switches_Pushbuttons/Gira/Gira_all.csv) | `System_55_und_Aufputz_IP44` (13: System 55 flush-mount & WG IP44 surface-mount switches & SCHUKO sockets) |
| **Hager** | [`Hager_all.csv`](data-english/Sensors_Switches_Pushbuttons/Hager/Hager_all.csv) | `Lumina_Cubyko_SVN_SBN_Schalter` (23: lumina flush-mount, cubyko W.1 IP55 surface-mount & SVN/SBN DIN-rail switches, pushbuttons & LED indicators), `REG_Steckdose_und_Signalgeraete` (3: SN016 DIN-rail SCHUKO socket & SU212/SU213 modular buzzers) |
| **Heinrich Kopp GmbH** | [`Kopp_all.csv`](data-english/Sensors_Switches_Pushbuttons/Kopp/Kopp_all.csv) | `Blue_Electric_Paris_Milano_Europa` (18: Blue Electric IP44 surface-mount & Paris/Milano/Europa flush-mount switches & SCHUKO sockets) |
| **Indexa** | [`Indexa_all.csv`](data-english/Sensors_Switches_Pushbuttons/Indexa/Indexa_all.csv) | `Rauchwarnmelder` (RA260 9 V block, RA170Q/RA290Q 10-year lithium battery, RA702LB 230 V AC + 9 V lithium, RA360F radio smoke alarm 868 MHz, SD283ST combined smoke/heat detector, I-NB380F-S4R, 500IDO, 500IDO/R & CHOR-E EN 54-7 detectors, Ø 98–126 mm) |
| **Jung** | [`Jung_all.csv`](data-english/Sensors_Switches_Pushbuttons/Jung/Jung_all.csv) | `WG_800_Aufputz_IP44` (surface-mount IP44 switches & sockets), `A-Serie_Unterputz` (flush-mount inserts `505 U`–`539 VU`, `A 1520 WW`, rockers & frames) |
| **Leuze** | [`Leuze_all.csv`](data-english/Sensors_Switches_Pushbuttons/Leuze/Leuze_all.csv) | `Induktive_Sensoren` (360: IS 203/204/205/206/208/212/218/230/232/240/244/255/288 & IS D08/D12/D18/D30 cylindrical Ø3–30 mm and cubic inductive sensors, Sn 1–40 mm, PNP/NPN/2× PNP/relay, NO/NC/antivalent, cable, M8/M12 connector or terminal, IP67/IP68), `Kapazitive_Sensoren` (135: LCS-1 & LCS-2 cylindrical Ø12–30 mm and cubic capacitive sensors, Sn 1–30 mm, PNP/NPN/push-pull, NO/NC (programmable), cable or M8/M12 connector, IP65/IP67) |
| **Merten** | [`Merten_all.csv`](data-english/Sensors_Switches_Pushbuttons/Merten/Merten_all.csv) | `System_M_und_Aquastar_IP44` (6: Aquastar IP44 surface-mount switches, SCHUKO sockets & combinations) |
| **Pilz** | [`Pilz_all.csv`](data-english/Sensors_Switches_Pushbuttons/Pilz/Pilz_all.csv) | `Sicherheitsschalter_PSEN` (PSEN cs3.1/3.1p RFID coded safety switches IP6K9K, PSEN 1.1p-20 & ma1.1p-10 magnetic safety switches 24 V DC, PSEN ml b 1.1 safety door system IP67, PSEN ix1 interface) |
| **Rittal** | [`Rittal_all.csv`](data-english/Sensors_Switches_Pushbuttons/Rittal/Rittal_all.csv) | `SK_Thermostate_Hygrostate` (SK 3110.000 thermostat, SK 3118.000 hygrostat, SK 3114.200 digital temperature controller) |
| **Schmersal** | [`Schmersal_all.csv`](data-english/Sensors_Switches_Pushbuttons/Schmersal/Schmersal_all.csv) | `Sicherheitsschalter_AZ_AZM_BNS` (41: AZ 15/16 & BNS safety switches, AZM 161 safety interlocks) |
| **SICK** | [`SICK_all.csv`](data-english/Sensors_Switches_Pushbuttons/SICK/SICK_all.csv) | `Induktive_und_Optische_Sensoren` (43: IME12/18 inductive, WTB4 & WL100 photoelectric sensors) |
| **Siemens** | [`Siemens_all.csv`](data-english/Sensors_Switches_Pushbuttons/Siemens/Siemens_all.csv) | `SIRIUS_ACT_3SU1_Kunststoff` (22 mm plastic pushbuttons, E-STOP, selector/key switches, indicator lights, contact & LED modules, enclosures), `SIRIUS_ACT_3SU1_Komplettgeraete` (22 mm plastic & metal complete pushbuttons, illuminated pushbuttons, E-STOPs, indicator lights 24 V/230 V, buzzers & potentiometers), `DELTA_SENTRON_Steckdosen` (SENTRON `5TE6800/01/03` DIN-rail REG sockets, DELTA i-system `5UB1` flush sockets & DELTA fläche `5UB4711` IP44) |
| **STEGO** | [`STEGO_all.csv`](data-english/Sensors_Switches_Pushbuttons/STEGO/STEGO_all.csv) | `STEGO_Thermostate_Hygrotherme` (KTO 011 NC, KTS 011 NO, ZR 011 twin thermostat, ETF 012 electronic hygrotherm) |
| **Turck** | [`Turck_all.csv`](data-english/Sensors_Switches_Pushbuttons/Turck/Turck_all.csv) | `Induktive_Sensoren_BI` (23: BI2/BI5 inductive proximity sensors M12/M18) |

#### `data-english/Plugs/` (231 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Bals** | [`Bals_all.csv`](data-english/Plugs/Bals/Bals_all.csv) | `SCHUKO_CEE_QuickConnect` (230 V SCHUKO, CEE 400 V 16–125 A screw & QUICK-CONNECT) |
| **CobiNet GmbH** | [`CobiNet_all.csv`](data-english/Plugs/CobiNet/CobiNet_all.csv) | `CobiDat_RJ45_Keystone_Patchpanel` (11: CobiDat KS Cat.6/6A RJ45 keystone modules & CobiDat LS 19" 1U 24-port patch panels) |
| **GEWISS** | [`GEWISS_all.csv`](data-english/Plugs/GEWISS/GEWISS_all.csv) | `CEE_Stecker_Kupplungen_Steckdosen` (31: IEC 309 CEE plugs, couplers, wall & panel-mount sockets, appliance inlets 16–125 A IP44/IP67) |
| **HARTING** | [`HARTING_all.csv`](data-english/Plugs/HARTING/HARTING_all.csv) | `Han_Industriesteckverbinder` (Han 3A–24B inserts 3+PE–24+PE, screw & crimp, bulkhead & hood housings, IP65/IP67) |
| **Mennekes** | [`Mennekes_all.csv`](data-english/Plugs/Mennekes/Mennekes_all.csv) | `SCHUKO_CEE_PowerTOP_Xtra` (230 V SCHUKO IP44, CEE 400 V 16–125 A AM-TOP & PowerTOP Xtra screw / SafeCONTACT) |
| **METZ CONNECT** | [`Metz_Connect_all.csv`](data-english/Plugs/Metz_Connect/Metz_Connect_all.csv) | `RJ45_Stecker_REG_Buchsen` (field-terminable Cat.6A RJ45 plugs, E-DAT/C6Amodul RJ45 jacks & REG/REGplus DIN-rail sockets) |
| **Murrelektronik** | [`Murrelektronik_all.csv`](data-english/Plugs/Murrelektronik/Murrelektronik_all.csv) | `M12_Steckverbinder` (M12 A-coded 4/5-pole straight & 90° plugs, screw & IDC termination, IP67) |
| **Neutrik** | [`Neutrik_all.csv`](data-english/Plugs/Neutrik/Neutrik_all.csv) | `XLR_Steckverbinder` (13: NC3/NC5/NC7 XX & DL XLR plugs/couplers/chassis), `etherCON_USB_HDMI_Steckverbinder` (11: NE8 etherCON RJ45, NAUSB/NAUSB3 USB, NAHDMI-W HDMI & Sub-D D-shape feedthroughs), `powerCON_und_speakON_Steckverbinder` (12: NAC3 powerCON 20 A / TRUE1 TOP & NL2/NL4/NL8 speakON) |
| **PCE** | [`PCE_all.csv`](data-english/Plugs/PCE/PCE_all.csv) | `SCHUKO_CEE_Shark_PowerTwist` (Taurus2 SCHUKO, SHARK 16/32 A screw & Turbo Twist `tt`, POWER TWIST 63/125 A) |
| **Rutenbeck** | [`Rutenbeck_all.csv`](data-english/Plugs/Rutenbeck/Rutenbeck_all.csv) | `Netzwerkdosen_UP_Cat6A` (Cat.6A iso & ClassEA iso flush-mount network outlets 8/8 & 8, shielded, IP21), `Patchpanel_19Zoll_Cat6A` (PP-Cat.6A iso-24/1 & PP-ClassEA iso-24/1 19"/1 HE 24-port patch panels), `LWL_Dosen_UP_Montageadapter` (SC-D/LC-Q-MA Up flush-mount fibre adapters 1/2-way, pure white & mouse grey), `LWL_Keystone_Module` (KMK-LC-D & KMK-SC fibre keystone modules, OM3/OM4/OM5/OS2, with & without shutter) |
| **Walther-Werke** | [`Walther_all.csv`](data-english/Plugs/Walther/Walther_all.csv) | `CEE_NEO` (CEE 400 V 16/32 A NEO screw `SK` & spring-loaded `CC`, 63/125 A) |

#### `data-english/Transformers/` (42 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Hager** | [`Hager_all.csv`](data-english/Transformers/Hager/Hager_all.csv) | `Klingel_und_Sicherheitstransformatoren` (5: ST301/ST303/ST305 bell transformers 4–16 VA & ST312/ST314 safety transformers 25–40 VA) |
| **Murrelektronik** | [`Murrelektronik_all.csv`](data-english/Transformers/Murrelektronik/Murrelektronik_all.csv) | `MST_230-400V_auf_24V` (63 VA–1 kVA), `MST_MET_230-400V_auf_230V` (63 VA–6.3 kVA), `MDT_Drehstrom_400V` (3-phase 1.5–10 kVA) |
| **Siemens** | [`Siemens_all.csv`](data-english/Transformers/Siemens/Siemens_all.csv) | `SITAS_4AM_Transformatoren` (SITAS 4AM control/isolation/safety transformers 100–1000 VA, 400 V/230 V & 230/400 V → 24 V) |

#### `data-english/Converters/` (187 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Adamczewski** | [`Adamczewski_all.csv`](data-english/Converters/Adamczewski/Adamczewski_all.csv) | `Adamczewski_Trennverstaerker` (`AD-TV`, `AD-STV`, `AD-MV`) |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-english/Converters/Allen_Bradley/Allen_Bradley_all.csv) | `PowerFlex_525_Frequenzumrichter` (8: PowerFlex 525 25B VFDs) |
| **Danfoss** | [`Danfoss_all.csv`](data-english/Converters/Danfoss/Danfoss_all.csv) | `VLT_Micro_Drive_FC51` (VLT Micro Drive FC 51 VFDs 0.37–1.5 kW 1~ 230 V & 0.37–7.5 kW 3~ 400 V), `VLT_AQUA_Drive_FC202` (VLT AQUA Drive FC 202 VFDs 0.37–30 kW 3~ 380–480 V IP20 frames A2–B4) |
| **Endress+Hauser** | [`Endress_Hauser_all.csv`](data-english/Converters/Endress_Hauser/Endress_Hauser_all.csv) | `RN22_RN42_Speisetrenner` (RN22 1-/2-channel & RN42 wide-range active barriers / power supply isolators 4–20 mA HART, standard & Ex i) |
| **Chr. Mayr** | [`Mayr_all.csv`](data-english/Converters/Mayr/Mayr_all.csv) | `ROBA_Schaltmodule` (ROBA switch 017.110.2 & ROBA multiswitch 019.100.2 fast-switching rectifiers 100–500 V AC 1.5/2 A IP65/IP20, ROBA switch 24V 018.100.2 DC module 24 V DC 5 A IP00) |
| **Omron** | [`Omron_all.csv`](data-english/Converters/Omron/Omron_all.csv) | `Frequenzumrichter_J1000` (JZAB0P7BAA 1.1 kW 1~ 230 V AC VFD) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-english/Converters/Phoenix_Contact/Phoenix_Contact_all.csv) | `MINI_Analog_Pro_Trennverstaerker` (`MINI MCR-2` isolation amps, passive isolators, RTD/TC), `MINI_Analog_und_Schnittstellenumsetzer` (`MINI MCR-SL-U-I-0` isolation amp, `MINI MCR-SL-UI-F` frequency transducer, `PSM-ME-RS232/RS485-P` & `RS232/RS232-P` interface converters) |
| **PR electronics** | [`PR_electronics_all.csv`](data-english/Converters/PR_electronics/PR_electronics_all.csv) | `PR_3000_4000_Trennverstaerker` (`3103`–`3114` & `4104`–`4131`) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-english/Converters/Schneider_Electric/Schneider_Electric_all.csv) | `Altivar_ATV320` (Altivar Machine ATV320 VFDs 0.37–2.2 kW 1~ 230 V & 0.75–15 kW 3~ 400 V) |
| **SEW-EURODRIVE** | [`SEW_Eurodrive_all.csv`](data-english/Converters/SEW_Eurodrive/SEW_Eurodrive_all.csv) | `MOVITRAC_B_Frequenzumrichter` (MOVITRAC B MC07B VFDs 0.55–11 kW 3~ 400 V), `MOVIDRIVE_und_Zubehoer` (MOVIDRIVE B `MDX61B0110-5A3-4-00`, braking resistor `BW072-005`, brake rectifier `BMK 1,5`, operator panels `DBG60B-10` & `FBG11B`) |
| **Siemens** | [`Siemens_all.csv`](data-english/Converters/Siemens/Siemens_all.csv) | `SINAMICS_V20_Frequenzumrichter` (SINAMICS V20 VFDs 0.37–1.5 kW 1~ 230 V & 0.75–15 kW 3~ 400 V), `Sanftstarter_3RW30_3RW52` (SIRIUS 3RW30 soft starters 1.5–55 kW & 3RW52 3-phase soft starters 5.5–110 kW, 24 V & 230 V) |
| **VEGA** | [`VEGA_all.csv`](data-english/Converters/VEGA/VEGA_all.csv) | `VEGATRENN_Ex_Trenner` (VEGATRENN 141/142 1-/2-channel Ex i power supply isolators 4–20 mA HART) |
| **Victron Energy** | [`Victron_Energy_all.csv`](data-english/Converters/Victron_Energy/Victron_Energy_all.csv) | `Orion_Tr_DC_DC_Wandler` (Orion-Tr 48/24-16A (380W) isolated DC-DC converter 48 V to 24 V 16 A) |
| **Wago** | [`Wago_all.csv`](data-english/Converters/Wago/Wago_all.csv) | `JUMPFLEX_857_Trennverstaerker` (`857-400`–`857-810` isolation amps, passive isolators, RTD/TC/freq/current), `Messumformer_und_Trennverstaerker` (22) |

#### `data-english/Cable_Entries/` (87 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Helukabel** | [`Helukabel_all.csv`](data-english/Cable_Entries/Helukabel/Helukabel_all.csv) | `HELUTOP_HT-PA_Kabelverschraubungen` (HELUTOP HT-PA polyamide cable glands M12–M63 light grey IP68) |
| **icotek** | [`icotek_all.csv`](data-english/Cable_Entries/icotek/icotek_all.csv) | `KEL_Kabeleinfuehrungen_KT_Tuellen` (KEL-ER 24/10/7/4 IP66 & KEL-U 24/10 split cable entry frames, KEL-DPZ 24/32 & 24/42 membrane plates, KT 4–14 grommets) |
| **Kleinhuis** | [`Kleinhuis_all.csv`](data-english/Cable_Entries/Kleinhuis/Kleinhuis_all.csv) | `IPON_Kabelverschraubungen` (IPON polyamide cable glands M12–M63 light grey IP68) |
| **Lapp** | [`Lapp_all.csv`](data-english/Cable_Entries/Lapp/Lapp_all.csv) | `SKINTOP_ST-M_MS-M_Kabelverschraubungen` (SKINTOP ST-M polyamide M12–M63, MS-M brass M16–M40 & MS-SC-M EMC M16–M40 IP68) |
| **OBO Bettermann** | [`OBO_Bettermann_all.csv`](data-english/Cable_Entries/OBO_Bettermann/OBO_Bettermann_all.csv) | `V-TEC_VM_Kabelverschraubungen` (V-TEC VM12–VM63 polyamide cable glands light grey IP68), `Buegelschellen_2056_C-Schienen` (2056 FT cable clamps Ø 8–64 mm & CM3015/MS4121/MS4141 C-profile rails 2 m) |
| **Rittal** | [`Rittal_all.csv`](data-english/Cable_Entries/Rittal/Rittal_all.csv) | `SZ_Kabelverschraubungen_Polyamid` (SZ 2411.601–671 polyamide cable glands M12–M63 incl. locknut IP68) |
| **WISKA** | [`WISKA_all.csv`](data-english/Cable_Entries/WISKA/WISKA_all.csv) | `SPRINT_ESKV_Kabelverschraubungen` (SPRINT ESKV 12–63 polyamide cable glands light grey IP68) |

#### `data-english/Cables/` (700 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Lapp** | [`Lapp_all.csv`](data-english/Cables/Lapp/Lapp_all.csv) | `NYM-J`, `NYY-J`, `OELFLEX_CLASSIC_110`, `OELFLEX_CLASSIC_110_CY`, `H07RN-F` (up to 240 mm²), `H05V-K` (0.5–1.0 mm²), `H07V-K` (1.5–25 mm²), `NSGAFOEU` (1.8/3 kV short-circuit-proof 1.5–240 mm²), `LiYCY`, `A-2YL2Y`, `J-YStY`, `Fernmelde_und_Datenkabel_UNITRONIC` (UNITRONIC LiYCY TP, Li2YCYv TP, BUS LD & A-2YF(L)2Y), `KNX_EIB_Busleitung` (UNITRONIC BUS EIB PVC/H/COMBI), `Cat7_Verlegekabel` (Simplex & Duplex) |
| **Helukabel** | [`Helukabel_all.csv`](data-english/Cables/Helukabel/Helukabel_all.csv) | `NYM-J`, `NYY-J`, `JZ-500_OZ-500`, `Y-CY-JZ_Y-CY-OZ`, `H07RN-F` (up to 300 mm²), `NSGAFOEU` (1.8/3 kV short-circuit-proof 1.5–240 mm²), `LiYCY`, `A-2YL2Y`, `J-YStY`, `KNX_EIB_Busleitung` (E-BUS KNX PVC/FRNC/PE), `Cat7_Verlegekabel` |
| **Faber Kabel** | [`Faber_Kabel_all.csv`](data-english/Cables/Faber_Kabel/Faber_Kabel_all.csv) | `NYM-J`, `NYY-J`, `YSLY-JZ_YSLY-OZ`, `YSLYCY-JZ_YSLYCY-OZ`, `H07RN-F` (up to 300 mm²), `LiYCY`, `A-2YL2Y`, `J-YStY`, `Fernmeldekabel_J-HStH` (halogen-free J-H(St)H), `Brandmeldekabel_J-YStY_J-HStH_JE-HStH` (J-Y(St)Y BMK red, J-H(St)H BMK red, JE-H(St)H FE180/E30–E90 orange), `Halogenfreie_Kabel_NHXMH_N2XH_NHXH` (NHXMH-J, N2XH-J, (N)HXH-J FE180/E30 & E90), `KNX_EIB_Busleitung` (EIB KNX PVC/FRNC/PE), `Cat7_Verlegekabel` (Simplex & Duplex) |
| **Draka** | [`Draka_all.csv`](data-english/Cables/Draka/Draka_all.csv) | `LWL_Universalkabel_und_Aussenkabel` (27: UCFibre U-DQ(ZN)BH universal, A-DQ(ZN)B2Y outdoor, I-V(ZN)H & UC home fibre I-DH indoor fiber optic cables, OS2/OM1–OM5), `UC_Datenkabel_Cat6_Cat7_Cat7A` (12: UC400 Cat.6, UC900 Cat.7 LSHF/PE, UC1500 Cat.7A & UC HOME Cat.7 Simplex/Duplex copper data cables) |
| **DIGITUS** | [`DIGITUS_all.csv`](data-english/Cables/DIGITUS/DIGITUS_all.csv) | `LWL_Patchkabel` (22: LSZH OM4 & OS2 LC/LC, SC/LC duplex & LC-APC simplex fiber optic patch cables, 1–15 m) |
| **Easylan** | [`Easylan_all.csv`](data-english/Cables/Easylan/Easylan_all.csv) | `LWL_Universalkabel_U-DQZNBH` (8: U-DQ(ZN)BH 4–48F OS2/OM3/OM4 halogen-free fiber optic universal cables) |
| **Corning** | [`Corning_all.csv`](data-english/Cables/Corning/Corning_all.csv) | `LWL_Universalkabel_und_Aussenkabel` (5: U-DQ(ZN)BH OM3/OM4 universal & A-DQ(ZN)2Y 48–96F OS2 outdoor fiber optic cables) |
| **KERPEN DATACOM** | [`Kerpen_Datacom_all.csv`](data-english/Cables/Kerpen_Datacom/Kerpen_Datacom_all.csv) | `LWL_Universalkabel_GigaLine` (3: GigaLine KL-U-DQ(ZN)BH OS2/OM3 B2ca/Cca/Eca fiber optic universal cables) |
| **EFB-Elektronik** | [`EFB_Elektronik_all.csv`](data-english/Cables/EFB_Elektronik/EFB_Elektronik_all.csv) | `LWL_Kabel` (3: I-V(ZN)H OS2 zipcord indoor cable & U-DQ(ZN)BH 12F LC/LC pre-terminated fiber optic trunk cables) |
| **Telegärtner** | [`Telegaertner_all.csv`](data-english/Cables/Telegaertner/Telegaertner_all.csv) | `Patchkabel_RJ45` (Cat.6A S/FTP, 0.5 m – 10.0 m, pre-assembled) |
| **TechniSat Digital GmbH** | [`TechniSat_all.csv`](data-english/Cables/TechniSat/TechniSat_all.csv) | `CoaxSat_Koaxialkabel` (2: CoaxSat 120-4.6 Class A+ 120 dB coaxial cable & F-Quick jumper) |
| **Balluff** | [`Balluff_all.csv`](data-english/Cables/Balluff/Balluff_all.csv) | `M12_Sensor_Aktor_Leitungen` (BCC M12/M8 sensor/actuator cordsets: socket straight & 90° angled, open end, M12–M12 & M12–M8 double-ended, 0.6–5 m, 4 A) |

#### `data-english/Terminals/` (1,605 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-english/Terminals/ABB/ABB_all.csv) | `Hauptleitungsabzweigklemmen_ZHK_ZKH` (Striebel & John ZKH5 25/16 mm² & ZHK355 35/25 mm² 5-pole main line branch terminals) |
| **ABN** | [`ABN_all.csv`](data-english/Terminals/ABN/ABN_all.csv) | `Hauptleitungsabzweigklemmen_XHKB` (XHKB1254 1-pole grey/blue/PE & XHKB5254/5354 5-pole 25/35 mm² main line branch terminals) |
| **CobiNet GmbH** | [`CobiNet_all.csv`](data-english/Terminals/CobiNet/CobiNet_all.csv) | `LSA_Leisten_und_Verteilergehaeuse` (11: LSA Series 2/10 disconnect & connection strips & VKA1/VKA4 distribution boxes) |
| **Hager** | [`Hager_all.csv`](data-english/Terminals/Hager/Hager_all.csv) | `Hauptleitungsabzweigklemmen_KH_KJ` (KH25C 5-pole 80 A main line branch terminal & KJ01A–D distribution blocks 80–160 A), `QuickConnect_PE_N_Klemmen` (9: KN14E–KN26E PE & KN14N–KN26N N QuickConnect terminal bars & KZ059 busbar end caps) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-english/Terminals/Phoenix_Contact/Phoenix_Contact_all.csv) | `PT_Durchgangsklemmen` (PT 1,5/S–16 N, grey/blue/PE), `PTI_Installationsetagenklemmen` (PTI 2,5/4), `PT_Mehrstockklemmen` (PTTB 2,5 / PT 2,5-3L), `PT_Trennklemmen` (PT-MT/TG), `PT_Sicherungsklemmen` (PT 4-HESI/FSI), `PT_Zubehoer` (D-PT/D-ST, FBS, CLIPFIX), `PTFIX_Verteilerbloecke` (PTFIX 6X10/S, 6/6X2,5, 12X2,5, 18X2,5 & PTFIX-NS35 adapter) |
| **Pollmann** | [`Pollmann_all.csv`](data-english/Terminals/Pollmann/Pollmann_all.csv) | `HLAK_Hauptleitungsabzweigklemmen` (HLAK 25-1/2 M2 1-pole grey/blue/green & HLAK 25/35-4/8-S 4-pole main line branch terminals), `Potentialausgleich_und_Sammelschienenklemmen` (6: POT 16/25 & POT 25/V equipotential bonding bars, SK35/SK120 busbar clamps & EB earthing pipe clamps) |
| **Rittal** | [`Rittal_all.csv`](data-english/Terminals/Rittal/Rittal_all.csv) | `RiLine60_Sammelschienensystem` (72: RiLine60/RiLine Compact/RiLineX/Mini-PLS busbar supports, E-Cu copper busbars, component & connection adaptors, base trays & cover sections), `RiLine60_Leiteranschlussklemmen` (21: SV 3450–3459 screw & push-in conductor connection clamps 0.5–185 mm² & SV 3460/3554–3563 plate clamps) |
| **Siemens** | [`Siemens_all.csv`](data-english/Terminals/Siemens/Siemens_all.csv) | `ALPHA_FIX_8WH1_Schraubklemmen` (screw 2.5–16 mm², grey/blue/PE), `ALPHA_FIX_8WH2_Federzugklemmen` (spring-loaded 2.5–16 mm²), `ALPHA_FIX_8WH6_PushIn_Klemmen` (Push-in iPo 2.5–16 mm²) |
| **Wago** | [`Wago_all.csv`](data-english/Terminals/Wago/Wago_all.csv) | `TOPJOB_S_Durchgangsklemmen` (1–16 mm², grey/blue/PE), `TOPJOB_S_Installationsetagenklemmen` (2003/2005), `TOPJOB_S_Mehrstockklemmen` (2002), `TOPJOB_S_Trennklemmen` (2002–2016), `TOPJOB_S_Sicherungsklemmen` (2002/2006), `TOPJOB_S_Zubehoer` (end plates, jumpers, end stops), `COMPACT_221_2273_Verbindungsklemmen` (221 lever splicing connectors 4/6 mm² & inline, 2273 push-wire connectors & mounting carriers), `POWER_CAGE_CLAMP_285_Hochstromklemmen` (Series 285 high-current terminals 35/50/95/185 mm² grey/blue/PE, jumpers & power taps), `Reihenklemmen` (466), `Steckverbinder` (57), `Uebergabemodule_und_Systemverkabelung` (18), `Zubehoer` (18), `Bauteilmodule` (10) |
| **Weidmüller** | [`Weidmueller_all.csv`](data-english/Terminals/Weidmueller/Weidmueller_all.csv) | `A-Reihe_Durchgangsklemmen` (A2C/A3C/A4C 1.5–16, beige/blue/PE), `AITB_Installationsetagenklemmen` (AITB 2.5), `A-Reihe_Mehrstockklemmen` (A2T/A3T 2.5), `A-Reihe_Trennklemmen` (ADT 2.5/4), `A-Reihe_Sicherungsklemmen` (AFS 4), `A-Reihe_Zubehoer` (AEP, ZQV, ZEW 35), `MultiCard_und_THM_Markierer` (32: DEK/WS/ESG/SM/SF/TM-I MultiCard & THM MT30X/WO/EL/GEW thermal transfer printer markers) |
| **Wieland** | [`Wieland_all.csv`](data-english/Terminals/Wieland/Wieland_all.csv) | `selos_WTPN_PushIn_Klemmen` (147: WTPN 1.5–6 push-in terminal blocks – feed-through, PE, multi-level, fuse, knife & cutting clamp, sensor, motor connection terminals, 0.5–76 A, 24–1000 V), `selos_WTN_Schraub_Klemmen` (203: WTN screw terminal blocks – feed-through, PE, multi-level, fuse, disconnect, plug-in & initiator terminals, 0.5–415 A), `Europa_Reihenklemmen` (74: Europa terminal strips 2–20-pole, 1.5 mm², 17.5–57 A, 400/500 V), `Sonderklemmen_WRTN_WST_WKIF_WAK` (55: WRTN high-current terminals 76–415 A, WST shield connection terminals, WKIF installation & neutral disconnect terminals, WAK serial terminals) |

#### `data-english/KNX/` (321 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-english/KNX/ABB/ABB_all.csv) | `KNX_i-bus_REG` (SV/S 30.640.5.1, IPS/S 3.1.1, SA/S 8.16.2.2, JRA/S 4.230.5.1, UD/S 4.210.2.1) |
| **Busch-Jaeger** | [`Busch-Jaeger_all.csv`](data-english/KNX/Busch-Jaeger/Busch-Jaeger_all.csv) | `KNX_Busch-Jaeger` (6197/13–15 universal dimmers, 6186/01 UP, 6320/38 Busch-triton) |
| **ESYLUX** | [`ESYLUX_all.csv`](data-english/KNX/ESYLUX/ESYLUX_all.csv) | `KNX_Praesenzmelder` (4: PD-C 360i KNX UP presence detectors) |
| **Gira** | [`Gira_all.csv`](data-english/KNX/Gira/Gira_all.csv) | `KNX_Gira_REG` (212200/213000 power supplies, 216700 IP router, 502800/503800 actuators, 217400 dimmer), `KNX_Gira_Aktoren_Tastsensoren_Server` (30: OneKNX/Secure switch & blind actuators, push-button sensors 3/4, Gira X1/S1, presence detector Mini) |
| **Hager** | [`Hager_all.csv`](data-english/KNX/Hager/Hager_all.csv) | `KNX_Hager_Aktoren_und_Melder` (31: TYAS/TXA/TRM switch & blind actuators, power supplies, TXC/TXD/TCC KNX presence detectors) |
| **Hörmann** | [`Hoermann_all.csv`](data-english/KNX/Hoermann/Hoermann_all.csv) | `KNX_Gateway` (3: KNX-Gateway 4511630 for Series 4 HCP2 drives, UAP 1 HCP & HAP 1 HCP adapter boards) |
| **Intesis** | [`Intesis_all.csv`](data-english/KNX/Intesis/Intesis_all.csv) | `KNX_Intesis_Gateways` (15: IN701KNX multiprotocol, INKNXMBM Modbus, INKNXMEB M-Bus & AC-to-KNX gateways for Daikin/Mitsubishi/Panasonic/Fujitsu) |
| **Jung** | [`Jung_all.csv`](data-english/KNX/Jung/Jung_all.csv) | `KNX_Jung_REG` (20640 REG, IPS/IPR 300 SREG, 2308.16 REGHM, 2504 REGHE, 3904 REGHE), `KNX_Jung_Aktoren_und_Tastsensoren` (31: switch/blind actuators, F40/F50 push-button sensors, presence detectors) |
| **Lingg & Janke** | [`Lingg_und_Janke_all.csv`](data-english/KNX/Lingg_und_Janke/Lingg_und_Janke_all.csv) | `KNX_Energiezaehler_und_Geraete` (10: EZ-EMU 3-phase direct 75 A & CT 1/5 A Standard/Superior KNX/Secure energy meters, eHZ KNX interface & REG dimmer) |
| **MDT** | [`MDT_all.csv`](data-english/KNX/MDT/MDT_all.csv) | `KNX_MDT_REG_UP` (STV-0640.02, SCN-IP000.03, AKI/AKS, JAL, AKD, AKH, BE-08000.02, BE-GT2TW.02; extended with AKK Kompakt & AKI Industrie & AKS Standard switch actuators 2–24-way 10/16 A, STC/STR/STV bus power supplies 160–1280 mA, SCN-IP100.03 IP router, SCN-LK001.03 line coupler, SCN-SAFE.01 safety module, SCN-USBR.02 USB interface, AIO 0-10 V analog actuators; plus older series AMI/AMS-xx16.02 & AZI-xx16.01 with current/active-power measurement and SCN-LOG1.02 logic module) |
| **MEAN WELL** | [`MEAN_WELL_all.csv`](data-english/KNX/MEAN_WELL/MEAN_WELL_all.csv) | `KNX_MEAN_WELL_REG_LED` (12: KNX-20E-640/40E-1280 power supplies, KAA-8R/4R4V actuators, KSI-01U USB, KSR-01IP IP router, KSC-01L line coupler, KDA-64 DALI gateway, LCM-40/60KN & PWM-60/120KN KNX LED drivers) |
| **PEAKnx** | [`PEAKnx_all.csv`](data-english/KNX/PEAKnx/PEAKnx_all.csv) | `KNX_Touchpanels` (10: Controlmicro 8" 24 V/PoE, Controlmini 11.6", Control 16 15.6", Controlpro 18.5" KNX touch panels & flush/surface mounting boxes) |
| **ProKNX** | [`ProKNX_all.csv`](data-english/KNX/ProKNX/ProKNX_all.csv) | `KNX_realKNX_Aragon` (3: realKNX Air server, Aragon Satellite PoE 55×55 mm KNX voice unit & pack-realKNX bundle) |
| **Siemens** | [`Siemens_all.csv`](data-english/KNX/Siemens/Siemens_all.csv) | `KNX_GAMMA_REG` (N 125/22, N 148/23, N 512/12, N 523/02, N 562/02), `KNX_GAMMA_Aktoren_und_Gateways` (28: 5WG1 GAMMA instabus switch/blind/dimming actuators, power supplies & DALI gateway), `KNX_Displays_und_Systemgeraete` (23: Touch Control TC5, UP 588/13, UP 227/11, QMX3.P34/P74, RDG200KN/RDF800KN displays & thermostats, UP 258 presence detectors, UP 285/287 pushbuttons, UP 117, N 140/146/152/262/554) |
| **Theben** | [`Theben_all.csv`](data-english/KNX/Theben/Theben_all.csv) | `KNX_MIX2_FIX1` (PS 640 mA T, Sec coupler, RMG/RME, JMG/JME, DMG, HMG, RM 8 T, thePrema/theRonda P360, TA 4.1, Meteodata 140 S) |
| **Weinzierl** | [`Weinzierl_all.csv`](data-english/KNX/Weinzierl/Weinzierl_all.csv) | `KNX_Weinzierl_Schnittstellen_und_Gateways` (17: IP Interface 731/732/740.2, IP Router 751/752, IP BAOS 777, LineMaster 762/762.1, LineCoupler 650, Modbus 716/886, ENO 626, KNX IO 510/511 & USB 332) |
| **Zennio** | [`Zennio_all.csv`](data-english/KNX/Zennio/Zennio_all.csv) | `KNX_Zennio` (ZPSU640, KIPI SC, MAXinBOX 8/16/24, DIMinBOX DX2/DX4/1-10V, HeatingBOX 2X/6X/8X, RailQUAD 8, Z41 Pro/Z35/Z50) |

#### `data-english/Climate_Control/` (235 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Bosch** | [`Bosch_all.csv`](data-english/Climate_Control/Bosch/Bosch_all.csv) | `Climate_Split_Klimageraete` (24: Climate 3000i/3200i/5000i/7000i split & multi-split AC indoor & outdoor units) |
| **ELMEKO** | [`ELMEKO_all.csv`](data-english/Climate_Control/ELMEKO/ELMEKO_all.csv) | `LV_Filterluefter_PK_Kuehlgeraete` (PK 50/100 Peltier cooling units 24 V DC, LV 100–410 filter fans & GV 100–400 exhaust filters) |
| **Fuhrmeister** | [`Fuhrmeister_all.csv`](data-english/Climate_Control/Fuhrmeister/Fuhrmeister_all.csv) | `FC-IND_Filterluefter` (Series D FC-IND filter fans 230 V AC / 24 V DC & exhaust filters F112–F325 IP54) |
| **Helios** | [`Helios_all.csv`](data-english/Climate_Control/Helios/Helios_all.csv) | `Kleinraumventilatoren_MiniVent_M1` (16: MiniVent M1/100, M1/120, M1/150 two-stage small room fans incl. F, N/C, P and black variants, 9/5–4.5/8 W, 90–260 m³/h, IP45), `Kleinraumventilatoren_Wand_Decke_Fenster` (10: GX 225/300, GX EC 150, HR 90 KE/KEZ, HV 200/4 R, HV 250/4 R, HVR 150/2 E/RE, HVR 150/4 E, 30–125 W, 95–1650 m³/h, IP44–IP54), `Rohreinschubventilatoren` (4: REW 90 K, REW 150/2, REW 200/2, REW 200/4), `Aussenwandventilatoren` (4: AV 100/125/150/200), `Deckenventilatoren` (4: DVW 90/140, DVAM 130, DVAW 130), `Heizluefter` (4: STH 3/5/9 T/15 T fan heaters 3–15 kW, 230/400 V AC) |
| **Maico** | [`Maico_all.csv`](data-english/Climate_Control/Maico/Maico_all.csv) | `Kleinraumventilatoren_ECA_ipro_piano` (29: ECA 100/150 ipro, ECA piano & AKE 100/150 small room fans), `Einbau_und_Aufputzventilatoren_ER` (31: ER 60/100 fan inserts & ER-AP/APB 60/100 surface-mount fans), `Radial_Rohrventilatoren_ERR` (16: ERR AC & EC centrifugal duct fans DN 100–315) |
| **Pfannenberg GmbH** | [`Pfannenberg_all.csv`](data-english/Climate_Control/Pfannenberg/Pfannenberg_all.csv) | `PF_PFA_Filterluefter` (16: PF 11000–65000 filter fans 230 V AC IP54/IP55 & PFA 10000–40000 exhaust filters) |
| **Rittal** | [`Rittal_all.csv`](data-english/Climate_Control/Rittal/Rittal_all.csv) | `TopTherm_Filterluefter` (SK 3237.100–3244.100 filter fans & SK 3237.200–3243.200 exhaust filters), `Blue_e_Plus_Kuehlgeraete` (SK 3185–3189 Blue e+ wall-mounted cooling units 1.6–5.5 kW), `TopTherm_und_Blue_e_Kuehlgeraete` (26: Blue e+ S/roof/IT & TopTherm/Blue e wall- and roof-mounted cooling units 0.5–3 kW & VX IT fan module) |
| **STEGO** | [`STEGO_all.csv`](data-english/Climate_Control/STEGO/STEGO_all.csv) | `FPI_018_Filterluefter` (FPI 018 Filter Fan Plus sizes 1–5 230 V AC & FPI 118 exhaust filters sizes 1–5) |

#### `data-english/Heater/` (42 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Fuhrmeister** | [`Fuhrmeister_all.csv`](data-english/Heater/Fuhrmeister/Fuhrmeister_all.csv) | `FH_Schaltschrankheizungen` (FH-AM0 15–100 W, FH-AT0 touch-safe 25/50 W, FH-AL0 fan heaters 150/300 W) |
| **Pfannenberg GmbH** | [`Pfannenberg_all.csv`](data-english/Heater/Pfannenberg/Pfannenberg_all.csv) | `FLH_Schaltschrankheizungen` (3: FLH 100 enclosure radiant heaters 100 W AC/DC) |
| **Rittal** | [`Rittal_all.csv`](data-english/Heater/Rittal/Rittal_all.csv) | `SK_Schaltschrankheizungen` (SK 3105.310–370 10–150 W without fan & SK 3105.380–400 250–800 W with fan) |
| **STEGO** | [`STEGO_all.csv`](data-english/Heater/STEGO/STEGO_all.csv) | `STEGO_Schaltschrankheizungen` (HG 140 15–150 W, CS 060 / CSF 060 touch-safe 50–150 W, HGL 046 250 W & CR 027 550 W fan heaters) |
| **Vaillant Deutschland** | [`Vaillant_all.csv`](data-english/Heater/Vaillant/Vaillant_all.csv) | `aroTHERM_uniTOWER_VED_Heiztechnik` (8: aroTHERM plus R290 heat pumps 5–12 kW, uniTOWER plus, sensoCOMFORT VRC 720/3, myVAILLANT connect VR 940f & electronicVED 21 kW) |

#### `data-english/Light/` (240 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **DOTLUX** | [`DOTLUX_all.csv`](data-english/Light/DOTLUX/DOTLUX_all.csv) | `LED_Wand_Deckenleuchten_LUNA` (LUNA / LUNAbasic / LUNAsensor / LUNAexit / LUNApioneer / LUNAsilver Ø260–490 mm 12–36 W IP40–IP64), `LED_Einbauleuchten_Downlights` (CIRCLEvario 20–35 W, CIRCLEmini-flat 6 W, UNISIZE 10–22 W, DISCugr Ø400–1000 mm 40–90 W), `LED_Sanierungsleuchten_QUICK-FIXac` (500–1410 mm 10–24 W 4000 K & meat 2800 K), `LED_Stehleuchte_INFINITY` (100 W 13,600 lm), `LED_Rettungsleuchte_EXIT` (3 W 6000 K IP65 with 4 pictograms) |
| **ifm** | [`ifm_all.csv`](data-english/Light/ifm/ifm_all.csv) | `LED_Signalisierung` (DV1152 RGBW LED strip 500 mm, 24 V DC, 360 mA, IP68, IO-Link) |
| **ELMEKO** | [`ELMEKO_all.csv`](data-english/Light/ELMEKO/ELMEKO_all.csv) | `ELMEKO_LED_Schrankleuchten` (LMX-360, LLX-400/800, LEX-350 LED enclosure lights) |
| **ESYLUX** | [`ESYLUX_all.csv`](data-english/Light/ESYLUX/ESYLUX_all.csv) | `Notleuchten_SLX` (3: SLX 14 LED escape-sign luminaires) |
| **icotek** | [`icotek_all.csv`](data-english/Light/icotek/icotek_all.csv) | `ALLIOLiGHT_Schrankleuchten` (ALLIO 24 V/230 V & ALU-LINE LED enclosure lights) |
| **LEDVANCE** | [`LEDVANCE_all.csv`](data-english/Light/LEDVANCE/LEDVANCE_all.csv) | `LED_Feuchtraumleuchten_Damp_Proof` (23: Damp Proof 1200/1500 IP65/IP66 LED damp-proof luminaires), `LED_Panel_und_Fluter` (21: Panel 600 LED ceiling panels & LED floodlights) |
| **Pfannenberg GmbH** | [`Pfannenberg_all.csv`](data-english/Light/Pfannenberg/Pfannenberg_all.csv) | `PATROL_Signalgeber` (5: PATROL PA 1 electronic sounders 105 dB DC/AC) |
| **Philips** | [`Philips_all.csv`](data-english/Light/Philips/Philips_all.csv) | `Ledinaire_und_CoreLine_LED_Strahler` (28: Ledinaire & CoreLine Tempo BVP LED floodlights) |
| **R. STAHL** | [`R_Stahl_all.csv`](data-english/Light/R_Stahl/R_Stahl_all.csv) | `EXLUX_ATEX_LED` (EXLUX 6002 Zone 1/21 LED linear luminaires & EXLUX 6009 emergency luminaires), `EXLUX_6402_6050_6036_LED` (EXLUX 6402 Zone 2/22 LED wall/ceiling luminaires, 6036 tubular & 6050 universal LED luminaires) |
| **Rittal** | [`Rittal_all.csv`](data-english/Light/Rittal/Rittal_all.csv) | `SZ_LED_Systemleuchten` (SZ 2500.100–310 LED system lights 400–1200 lm) |
| **RZB** | [`RZB_all.csv`](data-english/Light/RZB/RZB_all.csv) | `RZB_LED_Wand_Deckenleuchten` (Flat Polymero Kreis Slim Ø300–460 mm 3000K/4000K/DALI/HF, Sidelite ECO 300 & Less is more 21) |
| **Schuch** | [`Schuch_all.csv`](data-english/Light/Schuch/Schuch_all.csv) | `Schuch_LED_Feuchtraum_Deckenleuchten` (Series 161 & 162 H50 damp-proof LED wall/ceiling luminaires 1.2/1.5 m IP65), `FOCO_LED_Strahler` (10: FOCO LED floodlights) |
| **Steinel** | [`Steinel_all.csv`](data-english/Light/Steinel/Steinel_all.csv) | `XLED_und_LS_LED_Strahler` (22: XLED & LS 150/300 LED floodlights with & without sensor) |
| **TRILUX GmbH** | [`TRILUX_all.csv`](data-english/Light/TRILUX/TRILUX_all.csv) | `Oleveon_Arimo_Mirona_LED` (10: Oleveon Fit IP66 damp-proof, Arimo Fit recessed & Mirona Fit IP65 high-bay LED luminaires) |
| **WERMA Signaltechnik** | [`WERMA_all.csv`](data-english/Light/WERMA/WERMA_all.csv) | `KombiSIGN_eSIGN_Signalsaeulen` (11: KombiSIGN 71/72 LED & buzzer elements, terminal bases, eSIGN signal towers & Midi beacon) |

#### `data-english/Measuring_Instruments/` (226 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Adolf Thies GmbH & Co. KG** | [`Adolf_Thies_all.csv`](data-english/Measuring_Instruments/Adolf_Thies/Adolf_Thies_all.csv) | `Wetterstationen_und_Sensoren` (10: WSC11 compact weather stations RS485/Modbus RTU, Clima Sensor US ultrasonic stations, Windgeber compact & opto-electronic precipitation sensors) |
| **Balluff** | [`Balluff_all.csv`](data-english/Measuring_Instruments/Balluff/Balluff_all.csv) | `Balluff_Induktive_Sensoren` (BES inductive sensors M8/M12/M18, flush & non-flush, Sn 1.5–20 mm, PNP/NPN NO/NC, M8/M12 connector or cable) |
| **Bürkert GmbH & Co. KG** | [`Buerkert_all.csv`](data-english/Measuring_Instruments/Buerkert/Buerkert_all.csv) | `Durchflussmesser_8025_8030_8045` (6: Type 8025/8030 paddlewheel flow transmitters & sensors, Type 8045 electromagnetic flowmeters) |
| **Eltako** | [`Eltako_all.csv`](data-english/Measuring_Instruments/Eltako/Eltako_all.csv) | `Eltako_Stromzaehler` (WSZ15D 32/65 A, DSZ15D/DE/DM 80 A, DSZ15WD 5 A, Series 16 WSZ16D/DE/DZ/DZE 63 A, DSZ16D/DE/DZ/DZE 100 A, DSZ16WD 5 A Modbus RTU/S0 & ZGW16WL-IP gateway) |
| **EMU Electronic** | [`EMU_all.csv`](data-english/Measuring_Instruments/EMU/EMU_all.csv) | `EMU_EMCT_Stromwandler` (EMCT 31 100/250/400/5 A current transformers) |
| **ifm electronic** | [`ifm_all.csv`](data-english/Measuring_Instruments/ifm/ifm_all.csv) | `ifm_Sensoren_IOLink` (IFS204/IGS204, PN7094/PN2094, TN2511, SM6000/SM8000, LK8122, O5D100, AL1100) |
| **Janitza** | [`Janitza_all.csv`](data-english/Measuring_Instruments/Janitza/Janitza_all.csv) | `Janitza_Stromwandler` (ASK/CTB plug-on & KUW1/2/4 split-core current transformers 100–600/5 A), `Janitza_UMG_Energiezaehler` (UMG 103-CBM, UMG 604E-PRO, UMG 96RM-E, UMG 96-PA/-MID+, UMG 96-PQ-L & UMG 801) |
| **JUMO** | [`JUMO_all.csv`](data-english/Measuring_Instruments/JUMO/JUMO_all.csv) | `JUMO_Sensoren` (7: Pt100/Pt1000 RTD probes 902020/902150/902190/902006, dTRANS T100 & MIDAS/dTRANS p30 pressure transmitters), `JUMO_Regler_und_Auswertegeraete` (13: dTRON 316, diraTRON 132/116/108, iTRON 32, quantrol, DICON touch, safetyM STB/STW & dTRANS T05/T07/pH 02/CR 02 transmitters) |
| **NZR** | [`NZR_all.csv`](data-english/Measuring_Instruments/NZR/NZR_all.csv) | `NZR_ENZR_Stromwandler` (ENZR 3010 MessEV calibrated 100/250/400/5 A current transformers) |
| **Endress+Hauser** | [`Endress_Hauser_all.csv`](data-english/Measuring_Instruments/Endress_Hauser/Endress_Hauser_all.csv) | `Druck_Fuellstand_Cerabar_Micropilot` (Cerabar PMC21/PMP21/PMC51B/PMP51B pressure, Deltapilot FMB50, Waterpilot FMX21, Micropilot FMR10/10B/20/60B/62B radar), `Analyse_Sauerstoff_NH4_Liquiline` (Oxymax COS61D/51D/81E O2, ISEmax CAS40D & CA80AM NH4+, Liquiline CM442/444/448/442R/444R/CM82 transmitters) |
| **Oppermann Regelgeräte** | [`Oppermann_all.csv`](data-english/Measuring_Instruments/Oppermann/Oppermann_all.csv) | `Oppermann_HLK_Sensoren_KRM` (PT1000 duct/strap-on/outdoor sensors & KRM-X duct smoke detectors) |
| **Pepperl+Fuchs** | [`Pepperl_Fuchs_all.csv`](data-english/Measuring_Instruments/Pepperl_Fuchs/Pepperl_Fuchs_all.csv) | `Pepperl_Fuchs_Sensoren_K-System` (NBB/NBN inductive, UC500 ultrasonic, KFD2 Ex i barriers) |
| **Siemens** | [`Siemens_all.csv`](data-english/Measuring_Instruments/Siemens/Siemens_all.csv) | `SENTRON_PAC_Multifunktionsmessgeraete` (27: SENTRON PAC2200, PAC3120, PAC3220, PAC4200/PAC4220 multifunction power meters & 7KM9300 communication modules) |
| **Socomec** | [`Socomec_all.csv`](data-english/Measuring_Instruments/Socomec/Socomec_all.csv) | `Energiezaehler_DIRIS` (23: DIRIS multifunction meters & power monitoring devices) |
| **VEGA** | [`VEGA_all.csv`](data-english/Measuring_Instruments/VEGA/VEGA_all.csv) | `VEGA_Fuellstand_Druck` (VEGAPULS C 11–23, VEGABAR 28/38, VEGAPOINT 21, VEGASWING 51, VEGAMET 841, VEGAWELL 52, VEGABOX 03) |
| **Wago** | [`Wago_all.csv`](data-english/Measuring_Instruments/Wago/Wago_all.csv) | `WAGO_855_Stromwandler` (Series 855-305/301 plug-on & 855-4001 split-core current transformers 100–600 A), `WAGO_879_Energiezaehler` (Series 879-3000/3020/3040/3001/3021 MID/METAS direct & CT energy meters Modbus/M-Bus), `Energiemesstechnik` (3) |
| **Xylem WTW** | [`Xylem_WTW_all.csv`](data-english/Measuring_Instruments/Xylem_WTW/Xylem_WTW_all.csv) | `IQ_Sensor_Net_Analyser` (25: MIQ/TC 2020 3G, DIQ/S 282 & 284 controllers, Alyza IQ NH4/PO4 analyzers, FDO 700/701 O2, VARiON Plus 700 NH4/NO3 & ViSolid 700 turbidity sensors) |
| **ZIEHL** | [`Ziehl_all.csv`](data-english/Measuring_Instruments/Ziehl/Ziehl_all.csv) | `Ziehl_STWA_Stromwandler` (STWA1/1H/1AH/2AH current transformers) |

#### `data-english/Mechanics/` (834 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-english/Mechanics/ABB/ABB_all.csv) | `UK600_Kleinverteiler` (Striebel & John UK612E3–UK660E3 flush-mount 12–60 mod.), `ComfortLine_A_Zaehlerschraenke` (A17–A47 1100 mm & A29–A49 1400 mm IP44) |
| **ABN** | [`ABN_all.csv`](data-english/Mechanics/ABN/ABN_all.csv) | `Amigo_Kleinverteiler` (A12UP–A48UP flush-mount & A12A–A48A surface-mount 12–48 mod.), `S-Serie_Zaehlerschraenke` (S27–S47 1100 mm & S29–S49 1400 mm IP43) |
| **Bals** | [`Bals_all.csv`](data-english/Mechanics/Bals/Bals_all.csv) | `MODBOX_und_VARIABOX_Energieverteiler` (28: MODBOX & VARIABOX socket outlet combinations & power distributors) |
| **Eaton** | [`Eaton_all.csv`](data-english/Mechanics/Eaton/Eaton_all.csv) | `CI-K_Isolierstoffgehaeuse` (CI-K1 to CI-K4 IP65 insulated terminal boxes with DIN rail `-TS` or mounting plate `-M`), `CI_und_KLV_Kunststoffgehaeuse` (47: xEnergy Safety CI/CI-K insulated plastic enclosures & KLV distribution boards) |
| **f-tronic** | [`f_tronic_all.csv`](data-english/Mechanics/f_tronic/f_tronic_all.csv) | `Kleinverteiler_AP_VISION` (VISION12+2–VISION60+10 surface-mount 1–5 rows 14–70 mod. 400 V/63 A, plus VISION-K communication boards), `Kleinverteiler_Jumbo_UP_HW` (Jumbo UPV/HWV/Jumbo/Twin flush-mount, hollow-wall & combination boards 14–70 mod.), `Feuchtraumverteiler_NEPTUN_APV` (NEPTUN12–NEPTUN48 / `SQ` IP65 damp-proof boards & APV4/APV6), `Verteilerschraenke_VS` (VS1-6–VS5-9 1–5 fields 6–9 rows up to 540 mod. IP31/IP43), `Feldverteiler_FV` (FV1-4–FV4-6 surface-mount field distributors 1–4 fields 3–6 rows 165 mm deep), `Zaehlerschrank_Leergehaeuse_ZA` (ZA091–ZA145 meter cabinet empty enclosures 950–1400 mm IP31/IP43) |
| **GEWISS** | [`GEWISS_all.csv`](data-english/Mechanics/GEWISS/GEWISS_all.csv) | `Kleinverteiler_GW40` (7: GW40 surface-mount & flush-mount small distribution boards 6–60 mod. IP40), `Steckdosenkombinationen_68_Q-DIN` (20: 68 Q-DIN / Q-BOX socket outlet combinations & power distributors) |
| **Hager** | [`Hager_all.csv`](data-english/Mechanics/Hager/Hager_all.csv) | `Volta_Kleinverteiler` (VU12NC–VU60NC flush-mount & VA12CN–VA48CN surface-mount), `Volta_Hohlwand_und_Multimedia` (21: Volta hollow-wall VH & multimedia distribution boards), `mini_gamma_vector_Kleinverteiler` (mini gamma GD102N–GD110N 2–10 mod. IP30 & vector VE103L–VE312L 3–36 mod. IP65), `univers_Z_Zaehlerschraenke_ZB` (ZB31S–ZB35S 1100 mm & ZB51S–ZB55S 1400 mm IP44), `univers_N_Verteilersysteme_bis_1600A` (22: univers N FG/FR floor-standing cabinets up to 1600 A, FP wall cabinets IP44 & FW flush-mount field distributors), `univers_N_Innenausbau_Bausteine` (30: univers N interior system modules up to 630 A — UD DIN-rail/mounting-plate, UE/UK/UC NH00 & breaker modules, UN mounting rails & US covers), `Verteilerschrank_Zubehoer_FZ` (13: FZ401–406M cable entry flanges, FZ441–445 wiring ducts, FZ449/597N/598N locks, FZ794 plan pocket & S35S blanking strips) |
| **Hensel** | [`Hensel_all.csv`](data-english/Mechanics/Hensel/Hensel_all.csv) | `ENYCASE_DK_Kabelabzweigkaesten` (DK 0200–1600 G empty & DK 0202–1616 G with 5-pole terminals, 2.5–16 mm², IP66), `ENYCASE_DK_KF_FK_WP_Abzweigdosen` (42: ENYCASE DK, KF weatherproof, FK fire-resistant E30–E90 & WP IP68 waterproof junction boxes) |
| **Mennekes** | [`Mennekes_all.csv`](data-english/Mechanics/Mennekes/Mennekes_all.csv) | `AMAXX_und_EverGUM_Energieverteiler` (28: AMAXX wall socket outlet combinations & EverGUM solid-rubber power distributors) |
| **OBO Bettermann** | [`OBO_Bettermann_all.csv`](data-english/Mechanics/OBO_Bettermann/OBO_Bettermann_all.csv) | `T-Serie_Kabelabzweigkaesten` (T 40–T 350 junction boxes with plug-in seals, IP55/IP66) |
| **Pollmann** | [`Pollmann_all.csv`](data-english/Mechanics/Pollmann/Pollmann_all.csv) | `Verschlussstreifen_ZA` (ZA1 220 mm / 12 mod. & ZA2 1000 mm blanking strips, white & grey) |
| **Rittal** | [`Rittal_all.csv`](data-english/Mechanics/Rittal/Rittal_all.csv) | `KX_Kleingehaeuse` (terminal boxes & E-Boxes IP66), `AX_Kompaktschaltschraenke` (compact enclosures 300×300–800×1200 mm IP66), `VX25_Schaltschraenke` (baying enclosures 600–1200×2000 mm IP55), `VX25_und_VX_IT_Schraenke` (11: VX25 1800/2000/2200 mm, VX IT 19" racks & PC cabinets), `Edelstahl_Schraenke_KX_AX_VX25` (25: KX, AX & VX25 stainless steel 1.4301 enclosures), `Montageplatten` (KX/AX/VX25 mounting plates), `VX_Teilmontageplatten_und_Montageplatten` (23: VX partial mounting plates, AX plates & mounting hardware), `VX_Seitenwaende_und_Bodenbleche` (31: VX bolt-on side panels, gland plates & VX IT multi-piece gland plates), `VX_System_Chassis_und_Zubehoer` (36: VX system chassis, support/combination rails & VX/VX IT accessories), `VX_Sockel_und_Blenden` (28: VX plinth corner pieces 100/200 mm, side & brush-strip trim panels), `VX_Sockel_Edelstahl` (14: VX stainless steel 1.4301 plinth corner pieces & side trim panels 100/200 mm) |
| **Siemens** | [`Siemens_all.csv`](data-english/Mechanics/Siemens/Siemens_all.csv) | `ALPHA_SIMBOX_Schaltschraenke` (SIMBOX WP IP65 18–54 mod., ALPHA 400 wall cabinets & ALPHA 630 floor-standing cabinets) |
| **Spelsberg** | [`Spelsberg_all.csv`](data-english/Mechanics/Spelsberg/Spelsberg_all.csv) | `Abox_i12_TK_Abzweigdosen` (i 12-L IP55, Abox 025–160 empty & with terminals IP65, TK PC polycarbonate terminal boxes IP66) |
| **Striebel & John** | [`Striebel_und_John_all.csv`](data-english/Mechanics/Striebel_und_John/Striebel_und_John_all.csv) | `TwinLine_ComfortLine_CombiLine` (34: TwinLine cabinets & accessories, ComfortLine service/meter enclosures & CombiLine modules), `ComfortLine_A_B_CA_Schraenke` (21: ComfortLine A Class II, ComfortLine B Class I IP44 meter/wall cabinets & Compact CA cabinets), `ComfortLine_Innenausbau_Zaehlerbereich` (17: BF eHZ/BKE-I & DF 3-point meter fields, FV distribution & FM multimedia fields, ZAA2/ZAE+/ZB5/ZB3/CZB215/CZE623 accessories), `ComfortLine_Compact_CA_CU_Kleinverteiler` (27: Compact CA surface-mount IP44 & CU flush-mount IP30 small distribution & multimedia boards 36–216 mod.) |
| **WISKA** | [`WISKA_all.csv`](data-english/Mechanics/WISKA/WISKA_all.csv) | `COMBI_Kabelabzweigkaesten` (COMBI 108–1210 LG junction boxes IP66/IP67) |

#### `data-english/Photovoltaics/` (80 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **BYD** | [`BYD_all.csv`](data-english/Photovoltaics/BYD/BYD_all.csv) | `Battery_Box_Premium_HVS_HVM` (HVS 5.1–12.8 kWh & HVM 11.0–22.1 kWh HV battery systems & modules) |
| **Fronius** | [`Fronius_all.csv`](data-english/Photovoltaics/Fronius/Fronius_all.csv) | `Symo_GEN24_Wechselrichter` (Symo GEN24 3.0–5.0 & GEN24 6.0–10.0 Plus hybrid inverters), `Fronius_Verto_Wechselrichter` (Verto 25.0–33.3 & Verto 15.0–33.3 Plus hybrid inverters SPD 1+2), `Fronius_Smart_Meter` (Smart Meter IP, TS 65A-3, TS 5kA-3, TS 100A-1) |
| **GoodWe** | [`GoodWe_all.csv`](data-english/Photovoltaics/GoodWe/GoodWe_all.csv) | `Hybrid_Wechselrichter_ET` (GW10K-ET Plus+ 10 kW 3-phase hybrid inverter) |
| **Huawei** | [`Huawei_all.csv`](data-english/Photovoltaics/Huawei/Huawei_all.csv) | `SUN2000_LUNA2000` (SUN2000-M1/MB0/M3 inverters 6–30 kW & LUNA2000-S0/S1 battery storage), `Huawei_Smart_Power_Sensor_EMMA` (DTSU666-H 100A/250A, DDSU666-H & EMMA-A02) |
| **KOSTAL** | [`KOSTAL_all.csv`](data-english/Photovoltaics/KOSTAL/KOSTAL_all.csv) | `PLENTICORE_PIKO_Wechselrichter` (PLENTICORE G3 S/M/L hybrid & PIKO CI 30/50/100 commercial inverters) |
| **my-PV GmbH** | [`my-PV_all.csv`](data-english/Photovoltaics/my-PV/my-PV_all.csv) | `AC-THOR_ELWA_PV_Waerme` (10: AC-THOR / AC-THOR 9s / SOL-THOR PV power managers, AC/DC ELWA & HEA-THOR immersion heaters, WiFi Meter & heating elements) |
| **SMA** | [`SMA_all.csv`](data-english/Photovoltaics/SMA/SMA_all.csv) | `Sunny_Tripower_Home_Storage` (Sunny Tripower Smart Energy 5–10 kW, Tripower X 12–25 kW & SMA Home Storage), `SMA_Home_Manager_Energy_Meter` (Sunny Home Manager 2.0 `HM-20` & Energy Meter `EMETER-20`) |
| **Sungrow** | [`Sungrow_all.csv`](data-english/Photovoltaics/Sungrow/Sungrow_all.csv) | `Hybrid_Wechselrichter_SH_und_SBR_Batterien` (6: SH6.0RT/SH8.0RT/SH10RT hybrid inverters & SBR096/SBR128/SBR160 HV LFP batteries) |

#### `data-english/PLC/` (614 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-english/PLC/Allen_Bradley/Allen_Bradley_all.csv) | `POINT_IO_1734` (12: POINT I/O 1734-AENT, 1734-IB4/IB8S/OB4E/OB8S/IR2/OE2V/OW2/EP24DC/TB modules), `CompactLogix_1769_Micro800_2080` (7: CompactLogix 1769 & Micro800 2080 modules) |
| **B&R** | [`BR_Automation_all.csv`](data-english/PLC/BR_Automation/BR_Automation_all.csv) | `X20_System` (X20CP1584/1586/0484, X20BC0083, X20PS9400, DI/DO/AI/AO/AT, X20BM11 & X20TB12) |
| **Beckhoff** | [`Beckhoff_all.csv`](data-english/PLC/Beckhoff/Beckhoff_all.csv) | `Beckhoff_EtherCAT_IO` (29 items: EtherCAT couplers EK1814/EK1818/EK1828/EK1914, terminals EL1008/EL2008/EL2872/EL2904/EL2911/EL2912/EL4132/EL6021/EL6900/EL6910/EL6930/EL9012/EL9410, EtherCAT boxes EP1008/EP1918/EPP1008/EPP2339) |
| **Brainboxes** | [`Brainboxes_all.csv`](data-english/PLC/Brainboxes/Brainboxes_all.csv) | `Ethernet_IO_Module` (ED-538 Ethernet to 4 relays & 8 digital inputs + serial gateway, 5–30 V DC) |
| **Eaton** | [`Eaton_all.csv`](data-english/PLC/Eaton/Eaton_all.csv) | `easyE4_Steuerrelais` (13 items: easyE4 control relays UC/DC/AC-12RC1/12TC1/12RC1P, digital & analog I/O expansions 8RE1/16RE1/8TE1/16TE1/6AE1/4PE1 & SmartWire-DT module EASY-COM-SWD-C1) |
| **FlexDSL** | [`FlexDSL_all.csv`](data-english/PLC/FlexDSL/FlexDSL_all.csv) | `Orion3_MiniFlex_SHDSL_Modems` (10: MiniFlex 2N-2Eth & Orion3 RAIL2N/RAIL4N SHDSL.bis DIN-rail modems 12/24/48 V DC & 230 V AC) |
| **Intesis** | [`Intesis_all.csv`](data-english/PLC/Intesis/Intesis_all.csv) | `Intesis_BACnet_Modbus_Gateways` (7: BACnet/Modbus/M-Bus/LG AC protocol converter gateways) |
| **LUCOM** | [`LUCOM_all.csv`](data-english/PLC/LUCOM/LUCOM_all.csv) | `Industrie_Router_ICR_LR77` (12: LR77 v2, ICR-1601/2031/2431/2734/3201/3231/4453 4G LTE/5G, SmartFlex SR304 & SmartStart SL305 industrial DIN-rail routers) |
| **Moxa** | [`Moxa_all.csv`](data-english/PLC/Moxa/Moxa_all.csv) | `EDS_Switches` (EDS-2005/2008-EL, EDS-G2005/G2008-EL Gigabit, EDS-208A) |
| **Omron** | [`Omron_all.csv`](data-english/PLC/Omron/Omron_all.csv) | `CJ1W_IO_Module` (12: CJ1W-ID211/ID232, OD212/OD232, OC201/OC211, AD041-V1/AD04U/AD081-V1, DA041/DA08V, MAD42), `CJ_CPU_Netzteile_Systemmodule` (11: CJ2M-CPU31/32/33, MD212, CJ1W-PA202/PA205R/PD022/PD025, ETN21, IC101/II101) |
| **Panasonic** | [`Panasonic_all.csv`](data-english/PLC/Panasonic/Panasonic_all.csv) | `FP0H_FP0R_FPXH_FP7_SPS` (17: FP0H/FP0R/FP-XH compact PLCs & FP7 modular CPUs/I/O/PSU), `GT_HMI_Bedienpanels` (5: GT02G/GT05/GT12G/GT32/GT707 touch HMI panels) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-english/PLC/Phoenix_Contact/Phoenix_Contact_all.csv) | `PLCnext_Axioline_F` (AXC F 2152/3152, AXL F BK PN, DI/DO/AI/AO/RTD), `FL_SWITCH` (FL SWITCH 1005N/1008N/1016N unmanaged & 2005/2008 managed), `SHDSL_Ethernet_Extender` (8: TC EXTENDER 2001/4001/6004, PT-IQ-1S/2S surge plugs & PSI-MODEM-SHDSL ETH/PB/SERIAL) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-english/PLC/Schneider_Electric/Schneider_Electric_all.csv) | `Modicon_M262_TM3_STB` (10 items: Modicon M262 controller `TM262L10MESE8T`, TM3 I/O `TM3DI32K`/`TM3DQ8RG`/`TM3TI4G`, STB I/O kits `STBACI1400K`/`STBACO1225K`/`STBAVO1255K`/`STBDDI3725KC`/`STBDDO3605K`/`STBDDO3705KC`) |
| **Siemens** | [`Siemens_all.csv`](data-english/PLC/Siemens/Siemens_all.csv) | `LOGO_8` (12/24RCE, 230RCE, DM8, AM2), `SIMATIC_S7-1200` (CPU 1211C–1217C, SM1221/1222/1223/1231/1234, PM 1207), `SIMATIC_S7-1500` (CPU 1511–1515, DI/DQ/AI), `SIMATIC_ET200SP` (IM155-6 PN, DI/DQ/AI, BaseUnits), `SIMATIC_HMI_Basic_Panels` (KTP700 Basic color PN), `SCALANCE_Switches` (XB005/XB008/XC208, CSM 1277), `AS_Interface_3RK1` (AS-i IP67 I/O modules: K60 4I/4O 2 A, K45 4I) |
| **TP-Link** | [`TP-Link_all.csv`](data-english/PLC/TP-Link/TP-Link_all.csv) | `Switches_Omada_und_Industrial` (14: TL-SG105–1024D unmanaged/Easy Smart, TL-SG2008P/2210P/2218P/3428/3428MP Omada JetStream & IES206G/208G/210GPP industrial DIN-rail switches) |
| **Trendnet** | [`Trendnet_all.csv`](data-english/PLC/Trendnet/Trendnet_all.csv) | `Industrie_Switches` (TI-G80 unmanaged industrial Gigabit DIN-rail switch, 8x RJ45, IP50, 12–56 V DC) |
| **Turck** | [`Turck_all.csv`](data-english/PLC/Turck/Turck_all.csv) | `TBEN_IO_Module` (24: TBEN-S & TBEN-L IP67 multiprotocol Ethernet I/O modules) |
| **Ubiquiti** | [`Ubiquiti_all.csv`](data-english/PLC/Ubiquiti/Ubiquiti_all.csv) | `UniFi_Switches` (USW-Flex-Mini, USW-Flex, USW-Lite-8/16-PoE, USW-24/48-PoE, USW-Pro-24/48-PoE, USW-Aggregation), `UniFi_Access_Points` (U6+, U6-Pro, U6-LR, U6-Mesh, U6-IW, U7-Pro, U7-Pro-Max, U7-Outdoor), `UniFi_Gateways_CloudKey` (UCG-Ultra, UCG-Max, UXG-Lite, UDM-Pro, UDM-SE, UDM-Pro-Max, UCK-G2-PLUS), `UniFi_SFP_Module` (1G/10G LC Duplex/Simplex SFP/SFP+, RJ45 copper & DAC cables) |
| **Wago** | [`Wago_all.csv`](data-english/PLC/Wago/Wago_all.csv) | `WAGO_IO_750_PFC200` (PFC200 750-8212/8210, CC100 751-9301, 750-375 PN, DI/DO/AI/AO/RTD), `Industrial_Switches_852` (852-111/112 ECO, 852-1102 Gigabit, 852-1305 Managed), `Smart_Home_2757_und_750` (9: 2757 Home Relay/Dimmer/Blind Control & 750-940 EnOcean gateway), `Modbus_Gateways_750` (750-653 RS-485 serial interface), `IO_Systeme` (168), `Controller` (32), `Industrial_Switches` (10), `Edge_Devices` (4) |
| **Waveshare** | [`Waveshare_all.csv`](data-english/PLC/Waveshare/Waveshare_all.csv) | `Modbus_Gateways_und_Relaismodule` (12: RS485/2-CH/4-CH/RS232-485-422 to Ethernet/PoE/Wi-Fi Modbus gateways & Modbus RTU/PoE ETH 8-channel relay modules) |
| **Weidmüller** | [`Weidmueller_all.csv`](data-english/PLC/Weidmueller/Weidmueller_all.csv) | `u-control_u-remote_UR20` (26 items: UC20-WL2000-AC, UR20 fieldbus couplers PROFINET/CANopen/EtherCAT/EtherNet/IP/Modbus TCP/PROFIBUS DP, DI/DO/DIO/AI/AO/RTD/TC, FSoE safe DI, IO-Link, energy/stepper modules & UR20-PF-I/16AUX-FE/ES) |
| **Westermo** | [`Westermo_all.csv`](data-english/PLC/Westermo/Westermo_all.csv) | `Wolverine_SHDSL_Extender` (12: Wolverine DDW-120, DDW-142, DDW-242, DDW-225 & DDW-226 industrial SHDSL Ethernet extenders), `Merlin_Mobilfunk_Router` (9: Merlin-3103 LTE/5G/450 MHz, Merlin-4407 & Merlin-4610 Dual-Radio industrial cellular routers), `Lynx_und_RedFox_Switches` (15: Lynx L110/L210/L108/L208 L2/L3 switches, RedFox RFI-211/219 & ODW-720/730 fiber optic modems) |
| **Xylem Flygt** | [`Xylem_Flygt_all.csv`](data-english/PLC/Xylem_Flygt/Xylem_Flygt_all.csv) | `Gateways_FPG_CCD_MAS801` (7: FPG 411/412/414 Concertor VFD gateways, CCD 301 gateway/modem, MAS 801 CU/BU/PEM monitoring modules) |

#### `data-english/Voltage_Source_Generator/` (248 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-english/Voltage_Source_Generator/Allen_Bradley/Allen_Bradley_all.csv) | `Netzteile_1606` (2: 1606-XLE/XLP DIN-rail 24 V DC power supplies) |
| **APC** | [`APC_all.csv`](data-english/Voltage_Source_Generator/APC/APC_all.csv) | `Smart_UPS_und_Back_UPS` (24: Smart-UPS, Back-UPS, Back-UPS Pro & external battery packs) |
| **J. Schneider Elektrotechnik** | [`J_Schneider_all.csv`](data-english/Voltage_Source_Generator/J_Schneider/J_Schneider_all.csv) | `UNOTEC_und_TRETEC_Netzteile` (7: UNOTEC 1-phase 5–20 A & TRETEC 3-phase 6–48 A 24 V DC power supplies), `AKKUTEC_und_C-TEC_DC_USV` (14: AKKUTEC 3–40 A battery DC-UPS & C-TEC ultracapacitor DC-UPS), `NBBH_Batteriemodule` (9: NBBH 24 V DC VRLA/AGM battery modules 1.2–100 Ah) |
| **MEAN WELL** | [`MEAN_WELL_all.csv`](data-english/Voltage_Source_Generator/MEAN_WELL/MEAN_WELL_all.csv) | `HDR_NDR_SDR_Netzteile` (HDR-15–150, NDR-120–480 & SDR-240/480 DIN-rail 24 V DC power supplies), `MDR_EDR_TDR_DUPS_Netzteile` (12: MDR-20–100, EDR-75–150, TDR-240/480/960 3-phase & DUPS20/40 DC-UPS modules) |
| **Murrelektronik** | [`Murrelektronik_all.csv`](data-english/Voltage_Source_Generator/Murrelektronik/Murrelektronik_all.csv) | `Emparro_Netzteile` (Emparro 1AC 5–20 A & 3AC 10–40 A, 24 V DC) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-english/Voltage_Source_Generator/Phoenix_Contact/Phoenix_Contact_all.csv) | `QUINT4_TRIO_Netzteile` (QUINT4-PS 1AC/3AC 2.5–40 A & TRIO-PS-2G 3–20 A, 24 V DC), `QUINT_TRIO_USV_Batterien` (QUINT4-UPS 5–40 A / 500 VA, TRIO-UPS-2G & UPS-BAT PB/LI battery modules) |
| **PULS** | [`PULS_all.csv`](data-english/Voltage_Source_Generator/PULS/PULS_all.csv) | `DIMENSION_Netzteile` (CS5/CS10, CP5/CP10/CP20, QS10/QS20, QT20/QT40, 24 V DC) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-english/Voltage_Source_Generator/Schneider_Electric/Schneider_Electric_all.csv) | `Modicon_ABL8_Netzteile` (Modicon ABL8 Universal `ABL8RPS24050` 100–500 V AC → 24 V DC 5 A 120 W) |
| **Siemens** | [`Siemens_all.csv`](data-english/Voltage_Source_Generator/Siemens/Siemens_all.csv) | `SITOP_PSU6200_Netzteile` (SITOP PSU6200 1AC 1.3–20 A & 3AC 20–40 A, 24 V DC), `SITOP_LOGO_Power_UPS1600` (4AC2402 REG, LOGO!Power 1.3–4 A, SITOP PSU8200/8600, UPS1600 10/20 A & UPS1100/BAT1600 battery modules) |
| **TDK-Lambda** | [`TDK_Lambda_all.csv`](data-english/Voltage_Source_Generator/TDK_Lambda/TDK_Lambda_all.csv) | `DRB_DRL_DRF_DSP_Netzteile` (19: DRB 15–960 W 1~/3~, DRL 30–100 W Low Profile, DRF 120–960 W High Efficiency & DSP 30–100 W REG 24 V DC power supplies) |
| **Wago** | [`Wago_all.csv`](data-english/Voltage_Source_Generator/Wago/Wago_all.csv) | `Pro2_Eco2_Netzteile` (Pro 2 1AC/3AC 5–40 A & Eco 2 1.25–20 A, 24 V DC), `Stromversorgungen` (51) |
| **Weidmüller** | [`Weidmueller_all.csv`](data-english/Voltage_Source_Generator/Weidmueller/Weidmueller_all.csv) | `PROtop_PROeco_Netzteile` (PRO TOP1/TOP3 5–40 A & PRO ECO 3–20 A, 24 V DC) |

#### `data-english/Relays_Contactors/` (636 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-english/Relays_Contactors/ABB/ABB_all.csv) | `ABB_Relais_Zeitrelais` (`E290`, `CT-MFS`/`CT-ERD`, `CR-M`/`CR-P`), `Schuetze_AF` (AF09–AF65, 4–30 kW AC-3), `Schuetze_AF80_AF116_B6` (25: AF80/AF96/AF116 power contactors & B6/BC6 mini contactors), `Installationsschuetze_ESB` (ESB20–ESB63 REG), `Ueberlast_und_Thermistorrelais_TF42_CM-MSS` (28: TF42 thermal overload relays & CM-MSS thermistor motor protection relays) |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-english/Relays_Contactors/Allen_Bradley/Allen_Bradley_all.csv) | `Schuetze_100C_Sicherheitsrelais_440R` (13: 100-C power contactors & 440R Guardmaster safety relays) |
| **Doepke** | [`Doepke_all.csv`](data-english/Relays_Contactors/Doepke/Doepke_all.csv) | `Schuetze_HS` (HS 25-20 / HS25-40 25 A & HS63-40 63 A, 230 V AC; HS 2-024AC/25-40 & HS 3-024AC/63-40 with 24 V AC coil) |
| **Dold** | [`Dold_all.csv`](data-english/Relays_Contactors/Dold/Dold_all.csv) | `Sicherheitsrelais_LG_BN_BG` (16: LG5925, BN5983 & BG5925 emergency-stop safety modules), `Ueberwachungsrelais_BA_IK_MK` (23: BA9053, IK9170 & MK9163 current & voltage monitoring relays) |
| **Eaton** | [`Eaton_all.csv`](data-english/Relays_Contactors/Eaton/Eaton_all.csv) | `Eaton_Relais_Zeitrelais` (`Z-S`, `Z-R`, `TLE`, `ETR2`/`ETR4`), `Schuetze_DILM` (DILM7–DILM65, 3–30 kW AC-3, 230 V AC & 24 V DC, screw & Push-in), `Ueberlast_und_Thermistorrelais_ZB_EMT6` (22: ZB12/ZB32 thermal overload relays & EMT6 thermistor relays) |
| **Eltako** | [`Eltako_all.csv`](data-english/Relais_Contactors/Eltako/Eltako_all.csv) | `Eltako_Reiheneinbau_Relais` (`ES12` impulse switches, `TLZ12` staircase timers, `MFZ12` multifunction timers, `ER12` relays), `Smart_Home_Baureihe14_und_61` (8: Series 14 FAM14/FSR14/FSB14/FUD14/FGW14-USB & Series 61 FSR61NP/FT55 EnOcean Smart Home) |
| **Finder** | [`Finder_all.csv`](data-english/Relays_Contactors/Finder/Finder_all.csv) | `Finder_Relais_Zeitrelais` (Series `20`/`26` impulse, `14` staircase, `80` timer, `22` installation relays, `38`/`48`/`58` coupling relays, `40`/`55` plug-in relays) |
| **Hager** | [`Hager_all.csv`](data-english/Relays_Contactors/Hager/Hager_all.csv) | `Installationsschuetze_Relais_Zeitschaltuhren` (17: ESC installation contactors 25–63 A, EPN impulse switches, EG/EE/EH digital & analog time switches, EMN001 staircase & EZN001 multifunction timer) |
| **Legrand** | [`Legrand_all.csv`](data-english/Relays_Contactors/Legrand/Legrand_all.csv) | `Installationsschuetze_CX3` (CX³ 25 A 2 NO / 4 NO REG with & without manual override) |
| **Omron** | [`Omron_all.csv`](data-english/Relays_Contactors/Omron/Omron_all.csv) | `Sicherheitsrelais_G9SE` (G9SE-221-T05 DC24 24 V DC safety relay with 5 s off-delay) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-english/Relays_Contactors/Phoenix_Contact/Phoenix_Contact_all.csv) | `RIFLINE_Koppelrelais` (2 CO & 4 CO, 24 V DC & 230 V AC, with & without manual test button), `PLC_INTERFACE_Koppelrelais` (22: PLC-RSC & PLC-RPT coupling relays 24–230 V) |
| **Pilz** | [`Pilz_all.csv`](data-english/Relays_Contactors/Pilz/Pilz_all.csv) | `Sicherheitsrelais_PNOZ` (PNOZ s3/s4/s4.1/s4 C/s6 C 24 V DC & 48–240 V AC/DC, PNOZ X2.1 24 V AC/DC, PNOZ ms2p expansion module; 17.5/22.5 mm width) |
| **Schmersal** | [`Schmersal_all.csv`](data-english/Relays_Contactors/Schmersal/Schmersal_all.csv) | `Sicherheitsrelais_SRB` (24: SRB safety relay modules) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-english/Relays_Contactors/Schneider_Electric/Schneider_Electric_all.csv) | `Schneider_Relais_Zeitrelais` (`Acti9 iTL`, `Zelio RE17/RE22`, `Harmony RXM`), `Schuetze_TeSys_Deca_LC1D` (LC1D09–LC1D65A, 4–30 kW AC-3), `Installationsschuetze_Acti9_iCT` (25/40/63 A REG) |
| **Shelly** | [`Shelly_all.csv`](data-english/Relays_Contactors/Shelly/Shelly_all.csv) | `Shelly_WLAN_Aktoren` (38 Wi-Fi devices: Shelly 1 / 1PM / 1L / 2L / 2PM / Plus 1 / Plus 1PM / Plus 2PM relays, Dimmer / Dimmer 2 / DALI Dimmer / 0-10V dimmers, Shutter, RGBW2 & Plus RGBW PM, EM / EM Mini / PM Mini energy meters, i4 & Plus i4 inputs; Gen3/Gen4/Mini/Plus variants) |
| **Siemens** | [`Siemens_all.csv`](data-english/Relays_Contactors/Siemens/Siemens_all.csv) | `Siemens_5TT4_3RP25_Relais` (`5TT4`, `7LF45`, `3RP25`), `Schuetze_3RT2` (SIRIUS 3RT2 S00/S0/S2, 3–30 kW AC-3, screw & spring-loaded), `Stern_Dreieck_3RA24` (SIRIUS 3RA24 star-delta combinations 5.5–90 kW, 3RA29 assembly kits & 3RA2816 function module), `Installationsschuetze_5TT5` (20–63 A REG), `Ueberlast_und_Thermistorrelais_3RU21_3RN20` (28: SIRIUS 3RU21 thermal overload relays & 3RN20 thermistor motor protection relays) |
| **Theben** | [`Theben_all.csv`](data-english/Relays_Contactors/Theben/Theben_all.csv) | `Theben_Zeitschaltuhren_ELPA` (`ELPA 6`/`ELPA 8` staircase timers, `TR 610`/`612 top3` & `SELEKTA 170 top3` digital/astro time switches) |
| **Wago** | [`Wago_all.csv`](data-english/Relays_Contactors/Wago/Wago_all.csv) | `WAGO_788_858_Koppelrelais` (Series 788 2 CO & Series 858 4 CO, 24 V & 230 V, with & without manual override), `Relais_und_Optokopplermodule` (70) |
| **Weidmüller** | [`Weidmueller_all.csv`](data-english/Relays_Contactors/Weidmueller/Weidmueller_all.csv) | `TERMSERIES_und_D_SERIES_Koppelrelais` (24: TERMSERIES TRS/TRP & D-SERIES DRI/DRM coupling relays & retaining clips) |
| **Xylem Flygt** | [`Xylem_Flygt_all.csv`](data-english/Relays_Contactors/Xylem_Flygt/Xylem_Flygt_all.csv) | `MiniCAS_II_Ueberwachungsrelais` (4: MiniCAS II pump supervision relays 24 V AC/DC, 120 V AC, 230 V AC & 11-pin DIN-rail socket) |
| **ZIEHL** | [`Ziehl_all.csv`](data-english/Relays_Contactors/Ziehl/Ziehl_all.csv) | `Thermistor_und_Temperaturrelais_MS220_TR` (6: MS220/MSF220 thermistor & TR temperature monitoring relays) |

#### `data-english/Protection_Devices/` (1,680 items)
| Manufacturer | Combined file | Individual series |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-english/Protection_Devices/ABB/ABB_all.csv) | `LS-Schalter_S200` (S201/S203, 6 kA), `FI_FILS_F200_DS201` (F202/F204 Type A 30/300 mA & DS201 RCBO), `Motorschutzschalter_MS132` (MS132-0.63 to MS132-32), `Motorschutzschalter_MS116_MS165` (20: MS116 up to 32 A & MS165 up to 80 A), `SLS-Schalter_S751` (S751/3 40 mm busbar & S751/3DR DIN rail, E25–E63), `Hauptschalter_Leistungsschalter_SD200_E200_Tmax` (SD200/E200 REG 32–125 A & Tmax XT 100–250 A), `Hauptschalter_Lasttrennschalter_OT` (16: OT16F3–OT250E03 3-pole switch-disconnectors & change-over switches), `Lastumschalter_OT` (OT16F4C–OT125F4C 4-pole manual change-over switches), `D02_Neozed_Lasttrennschalter` (ILTS-E3D0 / ILTS-E3+N), `Sicherungen_E90_XLP_OFAF` (28: E 91/E 93 fuse holders, XLP00/XLP1 NH switch-disconnectors & OFAF000/OFAF00 NH fuse links) |
| **AEG** | [`AEG_all.csv`](data-english/Protection_Devices/AEG/AEG_all.csv) | `ElfaPlus_LS_und_FP_FI_Schalter` (18: ElfaPlus 6/10/25 kA MCBs & FP Type A/B RCCBs) |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-english/Protection_Devices/Allen_Bradley/Allen_Bradley_all.csv) | `Motorschutzschalter_140M` (140M motor protection circuit breaker) |
| **DEHN** | [`DEHN_all.csv`](data-english/Protection_Devices/DEHN/DEHN_all.csv) | `Ueberspannungsschutz_Typ1_2_3` (DEHNshield ZP / DSH, DEHNventil M/M2, DEHNguard M, DEHNrail M, DEHNflex M), `BLITZDUCTOR_MSR_Ueberspannungsschutz` (15: BLITZDUCTOR XT/XTU/Ex, BLITZDUCTORconnect & DEHNpatch MCR surge arresters), `DEHNrapid_LSA_Ueberspannungsschutz` (10: DEHNrapid LSA DRL/DPL magazines, protection plugs, earthing frame & LSA strips) |
| **Doepke** | [`Doepke_all.csv`](data-english/Protection_Devices/Doepke/Doepke_all.csv) | `FI_Schutzschalter_DFS` (DFS4 40/63 A & DFS2 25 A, Type A/B/B+/F, 30–500 mA, 2-/4-pole), `Leitungsschutzschalter_DLS` (DLS 6i 10 kA, DLS 6HSL 6 kA & DLS 6hdc 250 V DC, B/C, 1–3-pole) |
| **Eaton** | [`Eaton_all.csv`](data-english/Protection_Devices/Eaton/Eaton_all.csv) | `LS-Schalter_PXL` (10 kA), `LS-Schalter_PL6` (6 kA), `Motorschutzschalter_PKZM` (PKZM0 screw & Push-in, PKZM4 up to 65 A), `FI-LS_PXK`, `FI-Schalter_PXF`, `D02_Neozed_Lasttrennschalter_Sicherungen` (Z-SLS/CEK, D01/D02 fuse links & gauge pieces), `NH_Sicherungseinsaetze_Bussmann` (NH000–NH3 gG 16–630 A) |
| **ESKA** | [`Eska_all.csv`](data-english/Protection_Devices/Eska/Eska_all.csv) | `NH_Sicherungseinsaetze_gG_gS` (NH00C gS 16–125 A 690 V AC 100 kA, NH1C gG 25–160 A 500 V AC 120 kA, 78×52×21 mm), `NH_Sicherungseinsaetze_gPV_DC` (NH0 gPV 750 V DC & NH01 gPV 1000 V DC, 32–160 A, 20 kA, size 0) |
| **E-T-A** | [`E-T-A_all.csv`](data-english/Protection_Devices/E-T-A/E-T-A_all.csv) | `ESX10_REX12D_2210_Schutzschalter` (13: ESX10-TB & REX12D 24 V DC electronic circuit protectors & 2210 thermal-magnetic circuit breakers) |
| **ETI** | [`ETI_all.csv`](data-english/Protection_Devices/ETI/ETI_all.csv) | `ETIMAT6_und_EFI_Schutzgeraete` (9: ETIMAT 6 6 kA MCBs 1p/3p & EFI-P4/EFI-4 Type A RCCBs) |
| **Finder** | [`Finder_all.csv`](data-english/Protection_Devices/Finder/Finder_all.csv) | `Ueberspannungsschutz_7P` (Series 7P Type 1+2, Type 2 1p/3p TN-S/TT/TN-C & Type 2+3 SPDs) |
| **GEWISS** | [`GEWISS_all.csv`](data-english/Protection_Devices/GEWISS/GEWISS_all.csv) | `Leitungsschutzschalter_MT_MTC` (31: MT60/MTC60 6 kA & MT100 10 kA MCBs), `FI_und_FILS_Schalter` (48: SD/IDP RCCBs, MDC60/MDC100 RCBOs & ReStart Autotest Pro), `Lasttrennschalter_90AM` (5: 90AM switch-disconnectors 40–125 A & residual current relay) |
| **Hager** | [`Hager_all.csv`](data-english/Protection_Devices/Hager/Hager_all.csv) | `LS-Schalter_MBS_MCS` (QuickConnect, 6 kA), `FI_FILS_CDS_CDA_ADS` (CDS/CDA/CFA Type A 30/300 mA & ADS/ADA RCBO), `FI_Schutzschalter_TypA_F_B_S` (19: CDA/CFA/CD Type A 25–80 A, CDF Type F, CDB/CFB Type B & CPA selective Type S 40–125 A RCCBs), `SLS-Schalter_HTS_HTN` (HTS 40 mm busbar & HTN DIN rail, E25–E63), `Hauptschalter_Leistungsschalter_SBN_h3` (SH363N/SBN REG 32–125 A & h3 100–250 A), `Leistungsschalter_h3plus_h1600` (6: h3+ P250/P630, h1000 & h1600 MCCBs 250–1600 A), `Lasttrennschalter_HAB_HAC_HAD_HA` (12: HAB/HAC/HAD/HA 3p/4p load break switches 20–250 A), `NH_D02_Lasttrennschalter` (LT NH000–NH3, L71M/L73M & LD043/LD046 D02), `Ueberspannungsschutz_SPN_SPA` (6: SPN240D/415D/440D/440R Type 2 & SPA701Z/801Z Type 1+2+3 surge arresters) |
| **Heinrich Kopp GmbH** | [`Kopp_all.csv`](data-english/Protection_Devices/Kopp/Kopp_all.csv) | `PRCD_Personenschutzschalter` (4: PRCD-S & PRCD-K portable RCDs 16 A 30 mA IP44/IP55) |
| **Legrand** | [`Legrand_all.csv`](data-english/Protection_Devices/Legrand/Legrand_all.csv) | `LS-Schalter_TX3` (TX3 6 kA & DX3 C63), `FI_FILS_DX3` (DX3-ID Type A RCCB & DX3 RCBO) |
| **Mersen** | [`Mersen_all.csv`](data-english/Protection_Devices/Mersen/Mersen_all.csv) | `Linocur_D02_Sicherungen` (Linocur 1P/3P 63 A D02 fuse disconnectors, NEOZED D01/D02 gG 2–63 A & gauge pieces), `NH_Sicherungseinsaetze_gG` (NH000–NH3 gG 16–630 A) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-english/Protection_Devices/Phoenix_Contact/Phoenix_Contact_all.csv) | `Ueberspannungsschutz_SEC` (FLT-SEC-P Type 1+2, VAL-SEC Type 2 TN-S/TT/TN-C & PLT-SEC Type 3 SPDs with FM), `TERMITRAB_PT-IQ_MSR_Ueberspannungsschutz` (19: TERMITRAB complete TTC-6P & PLUGTRAB PT-IQ MCR surge protection), `COMTRAB_LSA_Ueberspannungsschutz` (10: COMTRAB CTM / CT 10 LSA-PLUS surge protection magazines, plugs & earthing rails), `CBM_CBMC_Elektronische_Schutzschalter` (CBMC E4 1–4 A/1–10 A & CBM E4/E8 0.5–10 A 24 V DC electronic circuit breakers) |
| **Rittal** | [`Rittal_all.csv`](data-english/Protection_Devices/Rittal/Rittal_all.csv) | `RiLine60_NH_Lasttrennschalter` (SV 9343.000–310 NH00–NH3 for 60 mm busbar & SV 9635.700 RiLine Compact NH000 125 A) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-english/Protection_Devices/Schneider_Electric/Schneider_Electric_all.csv) | `Acti9_LS_FI` (iC60N 1P/3P B10–C32 6 kA & iID 2P/4P 40 A 30 mA Type A RCCB), `Motorschutzschalter_TeSys_GV2_GV3` (GV2ME05–GV2ME32 & GV3P40–GV3P65) |
| **Siemens** | [`Siemens_all.csv`](data-english/Protection_Devices/Siemens/Siemens_all.csv) | `LS-Schalter_5SY` (5SY4, 10 kA), `LS-Schalter_5SL` (5SL6, 6 kA), `FI_FILS_5SV3_5SU1` (5SV3 Type A/F/B/B+ SIQUENCE 25–125 A 30/300 mA, 5SU1 & 5SV1 1TE Type A/F RCBOs & 5ST3 AUX/FC/ST/UR/RCA accessories), `Brandschutzschalter_AFDD_5SM6_5SV6` (5SM6 AFDD blocks, 5SV6 AFDD/MCB 1TE B6–C40, 5SV6 COM & Powercenter 1000/1100), `Motorschutzschalter_3RV2` (S00/S0/S2, screw & spring-loaded, up to 65 A), `SLS-Schalter_5SP3` (1p/3p E25–E63), `Hauptschalter_Leistungsschalter_5TL1_3VA1` (5TL1 REG 32–125 A & 3VA1/3VA2 MCCB 100–630 A), `Kompaktleistungsschalter_3VA_Zubehoer` (3VA9 AUX/LCS/TAS/SAS/EAS switches, STL/UVR/UNI releases, rotary handles, MO320 motor operators, box terminals, covers & RCD510/520/820 modules), `Netz_Not_Umschalter_3KC` (3KC0 manual 16–630 A 3p/4p, 3KC3/3KC4 RTSE 40–630 A, 3KC6/3KC8 ATSE 40–630 A, 3KC9/8UD1/3KD9 accessories & 3KC ATC3100/6300/6500 controllers), `Lastumschalter_3LD2` (3LD2 change-over switches 25–250 A front/base/enclosed & 3LD9 accessories), `MINIZED_NEOZED_5SG_Lasttrennschalter` (5SG76 D01, 5SG71 D02, 5SG72 60 mm busbar switch-disconnectors, 5SG1/5SG5/5SG6 NEOZED bases & 5TT3170 monitor), `NH_Lasttrennschalter_3NP1` (NH00–NH3 panel & 60 mm busbar), `NH_Sicherungseinsaetze_3NA3` (NH000–NH3 gG 16–630 A), `NEOZED_D01_D02_Sicherungen_Passhuelsen` (5SE2 D01–D03 gG 2–100 A & 5SH5 gauge pieces), `DIAZED_Sicherungen_Sockel` (5SF bases, 5SB/5SC DII–DIV gG 2–100 A & 5SH3 gauge screws), `Zylindersicherungen_3NW` (3NW7 holders & 3NW6 gG / 3NW8 aM cylindrical fuses), `SITOP_PSE200U_SEL1200_SEL1400` (24 V DC 4-/8-channel electronic selectivity modules) |
| **Socomec** | [`Socomec_all.csv`](data-english/Protection_Devices/Socomec/Socomec_all.csv) | `Lasttrenn_und_Umschalter_SIRCO_SIRCOVER` (28: SIRCO & SIRCOVER load break switches & manual transfer switches 40–630 A) |
| **Wago** | [`Wago_all.csv`](data-english/Protection_Devices/Wago/Wago_all.csv) | `EPSITRON_787_Elektronische_Schutzschalter` (787-1662/1664/1668 2-/4-/8-channel & 787-2861 1-channel 24 V DC electronic circuit breakers), `Schutzgeraete_und_Elektronik` (3) |
| **Wöhner** | [`Woehner_all.csv`](data-english/Protection_Devices/Woehner/Woehner_all.csv) | `Sicherungshalter_Panel` (83: cylindrical fuse holders 10x38 / 14x51 / Class J, 16–400 A, for DIN rail incl. LED, signalling-switch & semiconductor-protection versions, D0/D built-in fuse bases), `Sicherungshalter_Reiter_60Classic_30Compact` (33: busbar fuse holders & bases 10x38 / Class CC / Class J, D0/D, 30–400 A), `Sicherungslasttrennschalter_CrossBoard` (10: fuse switch-disconnectors for D01/D02, 10x38, Class CC and NH 000/00, 16–160 A), `NH_Sicherungs_Lasttrennleisten_185Power` (108: NH fuse switch-disconnector bars 160–1000 A, NH fuse bars 160–630 A, bar-version NH fuse switch-disconnectors Gr. 00–3, double NH 1250 A), `Lasttrennschalter_60Classic_30Compact` (84: D0, busbar & NH fuse switch-disconnectors 25–1600 A for 30Compact, 60Classic and panel mounting), `NH_Sicherungs_Unterteile` (38: NH fuse bases 160–630 A for 185Power, 60Classic, 100Energy and panel mounting) |
| **ZIEHL** | [`Ziehl_all.csv`](data-english/Protection_Devices/Ziehl/Ziehl_all.csv) | `Ziehl_NA_Schutz_PAVE` (UFR1001E grid & plant protection VDE-AR-N 4105, EFR4001IP/4002IP PAV,E controllers & ER6 frame) |

### Usage in QElectroTech

1. Download the desired CSV file via GitHub (**Raw → Save link as…**).
2. In QElectroTech, go to **Settings → General → Collections → Materials list file** and select the file (or import it into your existing materials list).
3. To use the unified material and cable list, also enable **Use the materials list file for cable types** (default category `Cable` for `qet_material_list.csv` / `data-english/`, or `Kabel` for the optional German files).
4. For cables, the **`width` (`Width [mm]`)** column stores the approximate outer diameter in mm (for duplex cables, `width` × `height`) for cable gland and cable entry tables.

### Contributing

Always add or edit items in the single-source series file under `data-german/<Category>/<Manufacturer>/<Series>.csv`, then run the build script to automatically regenerate and validate all combined English (default) **and** optional German files (`data-english/**`, `qet_material_list.csv`, `data-german/*_all.csv`, and `qet_material_list_de.csv`):

```bash
python scripts/build_lists.py
```

Please only contribute factual, publicly available technical data — **no** product photos, **no** manufacturer logos, **no** PDF datasheets, **no** copied marketing descriptions, and **no** distributor/purchase prices.

### License & Disclaimer

- **Data (`*.csv`):** Licensed under **CC0 1.0 Universal** (see [`LICENSE`](LICENSE)) — fully compatible with QElectroTech (`GPL-2.0-or-later`).
- **Build script (`scripts/build_lists.py`):** `GPL-2.0-or-later`.
- **Trademarks:** This is an independent open-source community project and is not affiliated with any of the listed manufacturers. All brand, company, and product names are the property of their respective owners and are used solely to identify real-world components.
- **No warranty:** All technical specifications (article numbers, cross-sections, core colors, dimensions, outer diameters) are provided **without warranty**. For binding electrical design, safety, and ordering, always refer to the official manufacturer datasheets.

---

<a id="deutsch"></a>
## 🇩🇪 Deutsch

Offene, modulare Artikel- und Kabeldatenbank im nativen **QElectroTech**-CSV-Format (`;` getrennt, 2 Kopfzeilen, inkl. Adernzahl, DIN/VDE-Aderfarben, Außendurchmesser in `Breite [mm]` sowie `GTIN`-Spalte mit GTIN-8/12/13/14-Prüfziffernvalidierung).

> **Direkt-Download komplette Datenbank (alle 167.986 Artikel):**
> 👉 **Standard (Englisch):** [`qet_material_list.csv` herunterladen (Raw)](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list.csv) *(Rechtsklick → „Ziel speichern unter…“)*
> 👉 **Optional (Deutsch):** [`qet_material_list_de.csv` herunterladen (Raw)](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list_de.csv) *(Ordner `data-german/`)*
> 👉 **Optional (Französisch):** [`qet_material_list_fr.csv` herunterladen (Raw)](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list_fr.csv)
> Oder gesamtes Repository als ZIP: **Code → Download ZIP**

### Online-Materialkatalog-URLs (QElectroTech)

Diese Datenbank ist aktuell auf **Englisch**, **Deutsch** und **Französisch** verfügbar (weitere Sprachen können in Zukunft hinzukommen – Beiträge aus der Community sind willkommen).

Im QElectroTech-Dialog **Online Material Catalog** oben rechts auf das Einstellungs-Symbol klicken, eine der folgenden **Data source URL (`index.json`)**-Adressen eintragen und mit **Apply** bestätigen:

| Version | Data source URL (`index.json`) |
| :--- | :--- |
| **Englisch (Standard)** | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index.json` |
| **Deutsch** | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index_de.json` |
| **Französisch** – nur Kategorie, Einheit und Funktion, übrige Texte auf Englisch | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index_fr.json` |

Alle drei Manifeste unterstützen sowohl den **Hersteller-Tab** (alle 160 Hersteller einzeln ladbar inkl. SHA-256-Prüfung) als auch die **Einzelartikel-Suche (Artikelnummer / GTIN)**. Über **Reset to default** im Dialog lässt sich jederzeit wieder auf die englische Standard-URL zurückwechseln.

> [!NOTE]
> **Rechtlicher Hinweis (Community-Datenbank):** Dies ist ein unabhängiges Community-Projekt. Es besteht **keine** Verbindung, Partnerschaft oder offizielle Freigabe durch die genannten Hersteller. Alle Marken-, Firmen- und Produktbezeichnungen sind Eigentum der jeweiligen Rechteinhaber und dienen ausschließlich der eindeutigen Artikelidentifikation. Technische Daten vor Verwendung stets anhand der offiziellen Herstellerdatenblätter prüfen.

### Aufbau

Jede CSV-Datei in diesem Repository ist direkt in QElectroTech nutzbar (entweder als eigene Materialliste oder über den Import im Materiallisten-Manager). **Standard ist die englische Datenbank** (`qet_material_list.csv` & `data-english/`), die **deutsche Version ist optional** (`qet_material_list_de.csv` & `data-german/`):

1. **Komplette Datenbank (alle Kategorien & Hersteller):**
   - [`qet_material_list.csv`](qet_material_list.csv) *(Englisch — Standard)*
   - [`qet_material_list_de.csv`](qet_material_list_de.csv) *(Deutsch — optional)*
2. **Ganze Kategorie (alle Hersteller einer Kategorie):**
   - [`data-german/Allgemeine/Allgemeine_all.csv`](data-german/Allgemeine/Allgemeine_all.csv)
   - [`data-german/Elektromobilitaet/Elektromobilitaet_all.csv`](data-german/Elektromobilitaet/Elektromobilitaet_all.csv)
   - [`data-german/Heizung/Heizung_all.csv`](data-german/Heizung/Heizung_all.csv)
   - [`data-german/Kabel/Kabel_all.csv`](data-german/Kabel/Kabel_all.csv)
   - [`data-german/Kabeleinfuehrung/Kabeleinfuehrung_all.csv`](data-german/Kabeleinfuehrung/Kabeleinfuehrung_all.csv)
   - [`data-german/Klemmen/Klemmen_all.csv`](data-german/Klemmen/Klemmen_all.csv)
   - [`data-german/Klimatisierung/Klimatisierung_all.csv`](data-german/Klimatisierung/Klimatisierung_all.csv)
   - [`data-german/KNX/KNX_all.csv`](data-german/KNX/KNX_all.csv)
   - [`data-german/Leuchte/Leuchte_all.csv`](data-german/Leuchte/Leuchte_all.csv)
   - [`data-german/Mechanik/Mechanik_all.csv`](data-german/Mechanik/Mechanik_all.csv)
   - [`data-german/Messgeraete_Pruefeinrichtungen/Messgeraete_Pruefeinrichtungen_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Messgeraete_Pruefeinrichtungen_all.csv)
   - [`data-german/Photovoltaik/Photovoltaik_all.csv`](data-german/Photovoltaik/Photovoltaik_all.csv)
   - [`data-german/Relais_Schuetze/Relais_Schuetze_all.csv`](data-german/Relais_Schuetze/Relais_Schuetze_all.csv)
   - [`data-german/Schutzeinrichtungen/Schutzeinrichtungen_all.csv`](data-german/Schutzeinrichtungen/Schutzeinrichtungen_all.csv)
   - [`data-german/Sensorik_Schalter_Taster/Sensorik_Schalter_Taster_all.csv`](data-german/Sensorik_Schalter_Taster/Sensorik_Schalter_Taster_all.csv)
   - [`data-german/Spannungsquelle_und_Generator/Spannungsquelle_und_Generator_all.csv`](data-german/Spannungsquelle_und_Generator/Spannungsquelle_und_Generator_all.csv)
   - [`data-german/SPS/SPS_all.csv`](data-german/SPS/SPS_all.csv)
   - [`data-german/Stecker/Stecker_all.csv`](data-german/Stecker/Stecker_all.csv)
   - [`data-german/Transformatoren/Transformatoren_all.csv`](data-german/Transformatoren/Transformatoren_all.csv)
   - [`data-german/Umformer/Umformer_all.csv`](data-german/Umformer/Umformer_all.csv)
3. **Ganzer Hersteller innerhalb einer Kategorie:**
   - `data-german/<Kategorie>/<Hersteller>/<Hersteller>_all.csv` (z. B. [`data-german/Kabel/Lapp/Lapp_all.csv`](data-german/Kabel/Lapp/Lapp_all.csv))
4. **Einzelne Baureihe / Kabelserie:**
   - `data-german/<Kategorie>/<Hersteller>/<Serie>.csv` (z. B. [`data-german/Kabel/Lapp/NYM-J.csv`](data-german/Kabel/Lapp/NYM-J.csv), [`data-german/Kabel/Lapp/OELFLEX_CLASSIC_110_CY.csv`](data-german/Kabel/Lapp/OELFLEX_CLASSIC_110_CY.csv), [`data-german/Kabel/Telegaertner/Patchkabel_RJ45.csv`](data-german/Kabel/Telegaertner/Patchkabel_RJ45.csv))

### Enthaltene Kategorien & Hersteller

#### `data-german/Allgemeine/` (176 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Bürkert GmbH & Co. KG** | [`Buerkert_all.csv`](data-german/Allgemeine/Buerkert/Buerkert_all.csv) | `Magnetventile_6013_6213` (15: Typ 6013 direktwirkende & Typ 6213 EV Membran-2/2-Wege-Magnetventile 24 V DC) |
| **ekey biometric systems** | [`ekey_all.csv`](data-german/Allgemeine/ekey/ekey_all.csv) | `ekey_Fingerprint_Zutrittskontrolle` (9: ekey dLine, xLine & sLine Fingerscanner & REG-/dLine-Controller) |
| **FRITZ!** | [`FRITZ_all.csv`](data-german/Allgemeine/FRITZ/FRITZ_all.csv) | `FRITZ_Box_Router` (FRITZ!Box 7690, 5690 Pro, 5590 Fiber, 6690 Cable, 7590 AX, 7530 AX, 4050, 6860 5G, 4690 – Wi-Fi 6/7, DSL/Glasfaser/Kabel/5G), `FRITZ_Repeater` (Repeater 1200 AX, 6000, 3000 AX), `FRITZ_Powerline` (Powerline 1240 AX WLAN Set, 1260 WLAN Set), `FRITZ_Smart_Home` (Smart Gateway Zigbee/Matter, Smart Energy 250 Stromsensor) |
| **Hager** | [`Hager_all.csv`](data-german/Allgemeine/Hager/Hager_all.csv) | `Zaehlerplatz_APZ_EnWG14a_Lastmanagement` (APZ/RfZ-Bestückungspakete `ZY3N2LS`/`ZY3N1LS`/`ZY5N2LS`, `ZZ45ZP6`/`ZZ45DS500`, § 14a EnWG-Pakete `ZY14AEHZ`/`ZY14A3P`, Lastmanagement-Wandler-Sets `ZY1255LM`/`ZY2505LM`/`ZY4005LM`, `XEM470`/`XEM510` & `EC370`) |
| **Mobotix** | [`Mobotix_all.csv`](data-german/Allgemeine/Mobotix/Mobotix_all.csv) | `IP_Kameras_und_Tuerstationen` (24: Mobotix IP-Kameras, T26 Türstationen & Kamera-Zubehör) |
| **Ritto** | [`Ritto_all.csv`](data-german/Allgemeine/Ritto/Ritto_all.csv) | `TwinBus_Sprechanlagen` (30: TwinBus Wohntelefone, IP Video Sets, Netzgeräte, Entravox & Acero Türstationen) |
| **Siedle** | [`Siedle_all.csv`](data-german/Allgemeine/Siedle/Siedle_all.csv) | `Siedle_Sprechanlagen_und_Netzgeraete` (31: BTS/BTSV 850 Bus-Telefone, BNG 650/NG 602 Netzgeräte, Vario & Compact Türstationen) |
| **TCS TürControlSysteme AG** | [`TCS_all.csv`](data-german/Allgemeine/TCS/TCS_all.csv) | `TCS_Tuersprechanlagen` (18: BVS20-SG/VBVS05-SG Versorgungs-/Steuergeräte, TASTA/ecoos/sky Audio-/Video-Innenstationen, ASI/AVU/AVC Türstationen & FBS/FFL-Module) |
| **TechniSat Digital GmbH** | [`TechniSat_all.csv`](data-german/Allgemeine/TechniSat/TechniSat_all.csv) | `SAT_Multischalter_LNB_Antennendosen` (20: TechniSwitch, TechniRouter SCR/Unicable & GigaSwitch Multischalter, UNYSAT LNBs, SATMAN 850 & RV 600 Antennendosen) |

#### `data-german/Elektromobilitaet/` (55 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-german/Elektromobilitaet/ABB/ABB_all.csv) | `Terra_AC_Wallbox` (Terra AC W11/W22-G5-R-0 & -C-0 11/22 kW 5 m Typ 2 RFID WLAN/LAN/4G) |
| **ABL** | [`ABL_all.csv`](data-german/Elektromobilitaet/ABL/ABL_all.csv) | `eMH1_eM4_Wallbox` (eMH1 / eMH1 Basic 11/22 kW 6,35 m Typ 2 & eM4 Single Controller 22 kW) |
| **Fronius** | [`Fronius_all.csv`](data-german/Elektromobilitaet/Fronius/Fronius_all.csv) | `Wattpilot_Wallbox` (Wattpilot Home & Go 11/22 J 2.0 & Wattpilot Flex Home/Pro 11/22 C6/C6E) |
| **go-e** | [`go-e_all.csv`](data-german/Elektromobilitaet/go-e/go-e_all.csv) | `Gemini_flex_Wallbox` (go-e Charger Gemini flex & Gemini flex 2.0 11/22 kW CEE WLAN/LTE eSIM) |
| **Hager** | [`Hager_all.csv`](data-german/Elektromobilitaet/Hager/Hager_all.csv) | `witty_Wallbox` (witty one 11 kW, witty solar / witty+ solar 22 kW, witty share 22 kW & witty pro 22 kW) |
| **Huawei** | [`Huawei_all.csv`](data-german/Elektromobilitaet/Huawei/Huawei_all.csv) | `SCharger_Wallbox` (FusionCharge SCharger-7KS-S0 7,4 kW 1-phasig & SCharger-22KT-S0 22 kW 3-phasig) |
| **KEBA** | [`KEBA_all.csv`](data-german/Elektromobilitaet/KEBA/KEBA_all.csv) | `KeContact_P30_P40_Wallbox` (KeContact P30 c-/x-series 22 kW & KeContact P40 11 kW Socket/6 m Kabel MID/MessEV) |
| **Mennekes** | [`Mennekes_all.csv`](data-german/Elektromobilitaet/Mennekes/Mennekes_all.csv) | `AMTRON_Wallbox` (AMTRON Compact 2.0, Charge Control & 4You 110 11 kW Typ 2 Kabel) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-german/Elektromobilitaet/Schneider_Electric/Schneider_Electric_all.csv) | `EVlink_Wallbox` (EVlink Home / Home Smart 11 kW & EVlink Pro AC 11/22 kW Typ 2/2S) |
| **SMA** | [`SMA_all.csv`](data-german/Elektromobilitaet/SMA/SMA_all.csv) | `SMA_EV_Charger_Wallbox` (SMA EV Charger 22 & SMA eCharger 22 1,3–22 kW AC-Bidi) |
| **Tesla** | [`Tesla_all.csv`](data-german/Elektromobilitaet/Tesla/Tesla_all.csv) | `Wall_Connector_Gen3` (Tesla Wall Connector Gen 3 22 kW 7,3 m Typ 2 Kabel WLAN IP55) |
| **Tinkerforge** | [`Tinkerforge_all.csv`](data-german/Elektromobilitaet/Tinkerforge/Tinkerforge_all.csv) | `WARP3_Charger_Wallbox` (WARP3 Charger Smart & Pro 11/22 kW 5 m / 7,5 m Typ 2 Kabel MID/RFID) |
| **VW / Elli** | [`VW_Elli_all.csv`](data-german/Elektromobilitaet/VW_Elli/VW_Elli_all.csv) | `ID_Charger_Elli_Wallbox` (ID. Charger Connect 2 & Pro 2 11/22 kW 4,5 m / 7,5 m Typ 2 Kabel MID/LTE) |

#### `data-german/Sensorik_Schalter_Taster/` (1.111 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Berker** | [`Berker_all.csv`](data-german/Sensorik_Schalter_Taster/Berker/Berker_all.csv) | `S1_und_W1_IP55` (41: Berker S.1/B.3/B.7 UP & W.1 IP55 Aufputz Schalter, Taster & SCHUKO-Steckdosen) |
| **Busch-Jaeger** | [`Busch-Jaeger_all.csv`](data-german/Sensorik_Schalter_Taster/Busch-Jaeger/Busch-Jaeger_all.csv) | `Schalter_Steckdosen_UP_Ocean_IP44` (25: 2000/6 US, 20 EUC UP & Ocean IP44 Aufputz Schalter & SCHUKO-Steckdosen) |
| **di-soric GmbH & Co. KG** | [`di-soric_all.csv`](data-german/Sensorik_Schalter_Taster/di-soric/di-soric_all.csv) | `Gabellichtschranken_und_Sensoren` (18: OGU Gabellichtschranken 20–120 mm, IR induktive Ringsensoren, DCC Induktiv- & OT 18/OR 18 optische Sensoren) |
| **EUCHNER** | [`Euchner_all.csv`](data-german/Sensorik_Schalter_Taster/Euchner/Euchner_all.csv) | `Sicherheitsschalter_NZ_TZ_CES_MGB` (84: NZ1/TZ1/CES/MGB Sicherheits- & Positionsschalter), `Positionsschalter_und_Grenztaster` (48: NG/N1A/NB01/SN/EGT Positionsschalter, Endschalter, Einzel- & Reihen-Grenztaster), `Sicherheitsschalter_CTP_CEM_NP` (56: CTP/CEM/NP/NZ Sicherheitsschalter & Sicherheitszuhaltungen) |
| **ESYLUX** | [`ESYLUX_all.csv`](data-german/Sensorik_Schalter_Taster/ESYLUX/ESYLUX_all.csv) | `Praesenz_und_Bewegungsmelder` (25: PD-C 360i, MD-C 360i & RC 230i Präsenz- & Bewegungsmelder) |
| **Fuhrmeister** | [`Fuhrmeister_all.csv`](data-german/Sensorik_Schalter_Taster/Fuhrmeister/Fuhrmeister_all.csv) | `FR_Thermostate` (FR-SET Öffner/Schließer/Wechsler & Doppelthermostat für Schaltschränke) |
| **Gira** | [`Gira_all.csv`](data-german/Sensorik_Schalter_Taster/Gira/Gira_all.csv) | `System_55_und_Aufputz_IP44` (13: System 55 UP & WG IP44 Aufputz Schalter & SCHUKO-Steckdosen) |
| **Hager** | [`Hager_all.csv`](data-german/Sensorik_Schalter_Taster/Hager/Hager_all.csv) | `Lumina_Cubyko_SVN_SBN_Schalter` (23: lumina Unterputz, cubyko W.1 IP55 Aufputz & SVN/SBN Reiheneinbau-Schalter, -Taster & -LED-Leuchtmelder), `REG_Steckdose_und_Signalgeraete` (3: SN016 Hutschienen-SCHUKO-Steckdose & SU212/SU213 Einbau-Summer) |
| **Heinrich Kopp GmbH** | [`Kopp_all.csv`](data-german/Sensorik_Schalter_Taster/Kopp/Kopp_all.csv) | `Blue_Electric_Paris_Milano_Europa` (18: Blue Electric IP44 Aufputz & Paris/Milano/Europa Unterputz Schalter & SCHUKO-Steckdosen) |
| **Indexa** | [`Indexa_all.csv`](data-german/Sensorik_Schalter_Taster/Indexa/Indexa_all.csv) | `Rauchwarnmelder` (RA260 9-V-Block, RA170Q/RA290Q 10-Jahres-Lithiumbatterie, RA702LB 230 V AC + 9 V Lithium, RA360F Funkrauchmelder 868 MHz, SD283ST Rauch- und Hitzemelder, I-NB380F-S4R, 500IDO, 500IDO/R & CHOR-E EN-54-7-Melder, Ø 98–126 mm) |
| **Jung** | [`Jung_all.csv`](data-german/Sensorik_Schalter_Taster/Jung/Jung_all.csv) | `WG_800_Aufputz_IP44` (Aufputz-Feuchtraum IP44 Schalter & Steckdosen), `A-Serie_Unterputz` (UP-Einsätze `505 U`–`539 VU`, `A 1520 WW`, Wippen & Rahmen alpinweiß) |
| **Leuze** | [`Leuze_all.csv`](data-german/Sensorik_Schalter_Taster/Leuze/Leuze_all.csv) | `Induktive_Sensoren` (360: IS 203/204/205/206/208/212/218/230/232/240/244/255/288 & IS D08/D12/D18/D30 induktive Zylinder- (Ø3–30 mm) und Quader-Sensoren, Sn 1–40 mm, PNP/NPN/2× PNP/Relais, Schließer/Öffner/antivalent, Kabel, M8-/M12-Stecker oder Klemme, IP67/IP68), `Kapazitive_Sensoren` (135: LCS-1 & LCS-2 kapazitive Zylinder- (Ø12–30 mm) und Quader-Sensoren, Sn 1–30 mm, PNP/NPN/Gegentakt, Öffner/Schließer (programmierbar), Kabel oder M8-/M12-Stecker, IP65/IP67) |
| **Merten** | [`Merten_all.csv`](data-german/Sensorik_Schalter_Taster/Merten/Merten_all.csv) | `System_M_und_Aquastar_IP44` (6: Aquastar IP44 Aufputz Schalter, SCHUKO-Steckdosen & Kombinationen) |
| **Pilz** | [`Pilz_all.csv`](data-german/Sensorik_Schalter_Taster/Pilz/Pilz_all.csv) | `Sicherheitsschalter_PSEN` (PSEN cs3.1/3.1p RFID-Sicherheitsschalter IP6K9K, PSEN 1.1p-20 & ma1.1p-10 magnetische Sicherheitsschalter 24 V DC, PSEN ml b 1.1 Schutztürsystem IP67, PSEN ix1 Interface) |
| **Rittal** | [`Rittal_all.csv`](data-german/Sensorik_Schalter_Taster/Rittal/Rittal_all.csv) | `SK_Thermostate_Hygrostate` (SK 3110.000 Thermostat, SK 3118.000 Hygrostat, SK 3114.200 Digital-Temperaturregler) |
| **Schmersal** | [`Schmersal_all.csv`](data-german/Sensorik_Schalter_Taster/Schmersal/Schmersal_all.csv) | `Sicherheitsschalter_AZ_AZM_BNS` (41: AZ 15/16 & BNS Sicherheitsschalter, AZM 161 Sicherheitszuhaltungen) |
| **SICK** | [`SICK_all.csv`](data-german/Sensorik_Schalter_Taster/SICK/SICK_all.csv) | `Induktive_und_Optische_Sensoren` (43: IME12/18 induktive Sensoren, WTB4 & WL100 Lichttaster/-schranken) |
| **Siemens** | [`Siemens_all.csv`](data-german/Sensorik_Schalter_Taster/Siemens/Siemens_all.csv) | `SIRIUS_ACT_3SU1_Kunststoff` (22 mm Kunststoff Drucktaster, NOT-HALT, Wahl-/Schlüsselschalter, Leuchtmelder, Kontakt-/LED-Module, Gehäuse), `SIRIUS_ACT_3SU1_Komplettgeraete` (22 mm Kunststoff & Metall Komplett-Drucktaster, Leuchtdrucktaster, NOT-HALT, Leuchtmelder 24 V/230 V, Summer & Potentiometer), `DELTA_SENTRON_Steckdosen` (SENTRON `5TE6800/01/03` Hutschienen-Steckdosen REG, DELTA i-system `5UB1` UP & DELTA fläche `5UB4711` IP44) |
| **STEGO** | [`STEGO_all.csv`](data-german/Sensorik_Schalter_Taster/STEGO/STEGO_all.csv) | `STEGO_Thermostate_Hygrotherme` (KTO 011 Öffner, KTS 011 Schließer, ZR 011 Zwillings-Thermostat, ETF 012 elektronischer Hygrotherm) |
| **Turck** | [`Turck_all.csv`](data-german/Sensorik_Schalter_Taster/Turck/Turck_all.csv) | `Induktive_Sensoren_BI` (23: BI2/BI5 induktive Näherungssensoren M12/M18) |

#### `data-german/SPS/` (614 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-german/SPS/Allen_Bradley/Allen_Bradley_all.csv) | `POINT_IO_1734` (12: POINT I/O 1734-AENT, 1734-IB4/IB8S/OB4E/OB8S/IR2/OE2V/OW2/EP24DC/TB Module), `CompactLogix_1769_Micro800_2080` (7: CompactLogix 1769 & Micro800 2080 Module) |
| **B&R** | [`BR_Automation_all.csv`](data-german/SPS/BR_Automation/BR_Automation_all.csv) | `X20_System` (X20CP1584/1586/0484, X20BC0083, X20PS9400, DI/DO/AI/AO/AT, X20BM11 & X20TB12) |
| **Beckhoff** | [`Beckhoff_all.csv`](data-german/SPS/Beckhoff/Beckhoff_all.csv) | `Beckhoff_EtherCAT_IO` (29 Artikel: EtherCAT-Koppler EK1814/EK1818/EK1828/EK1914, Klemmen EL1008/EL2008/EL2872/EL2904/EL2911/EL2912/EL4132/EL6021/EL6900/EL6910/EL6930/EL9012/EL9410, EtherCAT-Boxen EP1008/EP1918/EPP1008/EPP2339) |
| **Brainboxes** | [`Brainboxes_all.csv`](data-german/SPS/Brainboxes/Brainboxes_all.csv) | `Ethernet_IO_Module` (ED-538 Ethernet auf 4 Relais & 8 digitale Eingänge + Serial Gateway, 5–30 V DC) |
| **Eaton** | [`Eaton_all.csv`](data-german/SPS/Eaton/Eaton_all.csv) | `easyE4_Steuerrelais` (13 Artikel: easyE4 Steuerrelais UC/DC/AC-12RC1/12TC1/12RC1P, Digital-/Analog-Erweiterungen 8RE1/16RE1/8TE1/16TE1/6AE1/4PE1 & SmartWire-DT Kommunikationsmodul EASY-COM-SWD-C1) |
| **FlexDSL** | [`FlexDSL_all.csv`](data-german/SPS/FlexDSL/FlexDSL_all.csv) | `Orion3_MiniFlex_SHDSL_Modems` (10: MiniFlex 2N-2Eth & Orion3 RAIL2N/RAIL4N SHDSL.bis Hutschienen-Modems 12/24/48 V DC & 230 V AC) |
| **Intesis** | [`Intesis_all.csv`](data-german/SPS/Intesis/Intesis_all.csv) | `Intesis_BACnet_Modbus_Gateways` (7: BACnet/Modbus/M-Bus/LG-Klima Protokoll-Gateways) |
| **LUCOM** | [`LUCOM_all.csv`](data-german/SPS/LUCOM/LUCOM_all.csv) | `Industrie_Router_ICR_LR77` (12: LR77 v2, ICR-1601/2031/2431/2734/3201/3231/4453 4G LTE/5G, SmartFlex SR304 & SmartStart SL305 Industrie-Hutschienenrouter) |
| **Moxa** | [`Moxa_all.csv`](data-german/SPS/Moxa/Moxa_all.csv) | `EDS_Switches` (EDS-2005/2008-EL, EDS-G2005/G2008-EL Gigabit, EDS-208A) |
| **Omron** | [`Omron_all.csv`](data-german/SPS/Omron/Omron_all.csv) | `CJ1W_IO_Module` (12: CJ1W-ID211/ID232, OD212/OD232, OC201/OC211, AD041-V1/AD04U/AD081-V1, DA041/DA08V, MAD42), `CJ_CPU_Netzteile_Systemmodule` (11: CJ2M-CPU31/32/33, MD212, CJ1W-PA202/PA205R/PD022/PD025, ETN21, IC101/II101) |
| **Panasonic** | [`Panasonic_all.csv`](data-german/SPS/Panasonic/Panasonic_all.csv) | `FP0H_FP0R_FPXH_FP7_SPS` (17: FP0H/FP0R/FP-XH Kompakt-SPS & FP7 Modular-CPUs/E/A/Netzteil), `GT_HMI_Bedienpanels` (5: GT02G/GT05/GT12G/GT32/GT707 Touch-HMI-Bedienpanels) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-german/SPS/Phoenix_Contact/Phoenix_Contact_all.csv) | `PLCnext_Axioline_F` (AXC F 2152/3152, AXL F BK PN, DI/DO/AI/AO/RTD), `FL_SWITCH` (FL SWITCH 1005N/1008N/1016N Unmanaged & 2005/2008 Managed), `SHDSL_Ethernet_Extender` (8: TC EXTENDER 2001/4001/6004, PT-IQ-1S/2S Schutzstecker & PSI-MODEM-SHDSL ETH/PB/SERIAL) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-german/SPS/Schneider_Electric/Schneider_Electric_all.csv) | `Modicon_M262_TM3_STB` (10 Artikel: Modicon M262 Steuerung `TM262L10MESE8T`, TM3 E/A `TM3DI32K`/`TM3DQ8RG`/`TM3TI4G`, STB E/A-Kits `STBACI1400K`/`STBACO1225K`/`STBAVO1255K`/`STBDDI3725KC`/`STBDDO3605K`/`STBDDO3705KC`) |
| **Siemens** | [`Siemens_all.csv`](data-german/SPS/Siemens/Siemens_all.csv) | `LOGO_8` (12/24RCE, 230RCE, DM8, AM2), `SIMATIC_S7-1200` (CPU 1211C–1217C, SM1221/1222/1223/1231/1234, PM 1207), `SIMATIC_S7-1500` (CPU 1511–1515, DI/DQ/AI), `SIMATIC_ET200SP` (IM155-6 PN, DI/DQ/AI, BaseUnits), `SIMATIC_HMI_Basic_Panels` (KTP700 Basic color PN), `SCALANCE_Switches` (XB005/XB008/XC208, CSM 1277), `AS_Interface_3RK1` (AS-i IP67 E/A-Module: K60 4E/4A 2 A, K45 4E) |
| **TP-Link** | [`TP-Link_all.csv`](data-german/SPS/TP-Link/TP-Link_all.csv) | `Switches_Omada_und_Industrial` (14: TL-SG105–1024D Unmanaged/Easy Smart, TL-SG2008P/2210P/2218P/3428/3428MP Omada JetStream & IES206G/208G/210GPP Industrie-Hutschienen-Switches) |
| **Trendnet** | [`Trendnet_all.csv`](data-german/SPS/Trendnet/Trendnet_all.csv) | `Industrie_Switches` (TI-G80 unmanaged Industrial Gigabit DIN-Rail-Switch, 8x RJ45, IP50, 12–56 V DC) |
| **Turck** | [`Turck_all.csv`](data-german/SPS/Turck/Turck_all.csv) | `TBEN_IO_Module` (24: TBEN-S & TBEN-L IP67 Multiprotokoll-Ethernet-I/O-Module) |
| **Ubiquiti** | [`Ubiquiti_all.csv`](data-german/SPS/Ubiquiti/Ubiquiti_all.csv) | `UniFi_Switches` (USW-Flex-Mini, USW-Flex, USW-Lite-8/16-PoE, USW-24/48-PoE, USW-Pro-24/48-PoE, USW-Aggregation), `UniFi_Access_Points` (U6+, U6-Pro, U6-LR, U6-Mesh, U6-IW, U7-Pro, U7-Pro-Max, U7-Outdoor), `UniFi_Gateways_CloudKey` (UCG-Ultra, UCG-Max, UXG-Lite, UDM-Pro, UDM-SE, UDM-Pro-Max, UCK-G2-PLUS), `UniFi_SFP_Module` (1G/10G LC Duplex/Simplex SFP/SFP+, RJ45 Kupfer & DAC-Kabel) |
| **Wago** | [`Wago_all.csv`](data-german/SPS/Wago/Wago_all.csv) | `WAGO_IO_750_PFC200` (PFC200 750-8212/8210, CC100 751-9301, 750-375 PN, DI/DO/AI/AO/RTD), `Industrial_Switches_852` (852-111/112 ECO, 852-1102 Gigabit, 852-1305 Managed), `Smart_Home_2757_und_750` (9: 2757 Home Relay/Dimmer/Blind Control & 750-940 EnOcean-Gateway), `Modbus_Gateways_750` (750-653 RS-485 Schnittstelle), `IO_Systeme` (168), `Controller` (32), `Industrial_Switches` (10), `Edge_Devices` (4) |
| **Waveshare** | [`Waveshare_all.csv`](data-german/SPS/Waveshare/Waveshare_all.csv) | `Modbus_Gateways_und_Relaismodule` (12: RS485/2-CH/4-CH/RS232-485-422 auf Ethernet/PoE/WLAN Modbus-Gateways & Modbus RTU/PoE ETH 8-Kanal Relaismodule) |
| **Weidmüller** | [`Weidmueller_all.csv`](data-german/SPS/Weidmueller/Weidmueller_all.csv) | `u-control_u-remote_UR20` (26 Artikel: UC20-WL2000-AC, UR20 Feldbuskoppler PROFINET/CANopen/EtherCAT/EtherNet/IP/Modbus TCP/PROFIBUS DP, DI/DO/DIO/AI/AO/RTD/TC, FSoE Safe-DI, IO-Link, Energie-/Schrittmotormodule & UR20-PF-I/16AUX-FE/ES) |
| **Westermo** | [`Westermo_all.csv`](data-german/SPS/Westermo/Westermo_all.csv) | `Wolverine_SHDSL_Extender` (12: Wolverine DDW-120, DDW-142, DDW-242, DDW-225 & DDW-226 industrielle SHDSL Ethernet-Extender), `Merlin_Mobilfunk_Router` (9: Merlin-3103 LTE/5G/450 MHz, Merlin-4407 & Merlin-4610 Dual-Radio Mobilfunkrouter), `Lynx_und_RedFox_Switches` (15: Lynx L110/L210/L108/L208 L2/L3 Switches, RedFox RFI-211/219 & ODW-720/730 LWL-Modems) |
| **Xylem Flygt** | [`Xylem_Flygt_all.csv`](data-german/SPS/Xylem_Flygt/Xylem_Flygt_all.csv) | `Gateways_FPG_CCD_MAS801` (7: FPG 411/412/414 Concertor FU-Gateways, CCD 301 Gateway/Modem, MAS 801 CU/BU/PEM Überwachungsmodule) |

#### `data-german/Stecker/` (231 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Bals** | [`Bals_all.csv`](data-german/Stecker/Bals/Bals_all.csv) | `SCHUKO_CEE_QuickConnect` (230 V SCHUKO, CEE 400 V 16–125 A Schraub & QUICK-CONNECT) |
| **CobiNet GmbH** | [`CobiNet_all.csv`](data-german/Stecker/CobiNet/CobiNet_all.csv) | `CobiDat_RJ45_Keystone_Patchpanel` (11: CobiDat KS Cat.6/6A RJ45 Keystone-Module & CobiDat LS 19" 1HE 24-Port Patchpanel) |
| **GEWISS** | [`GEWISS_all.csv`](data-german/Stecker/GEWISS/GEWISS_all.csv) | `CEE_Stecker_Kupplungen_Steckdosen` (31: IEC 309 CEE-Stecker, Kupplungen, Wand-/Anbausteckdosen & Wandgerätestecker 16–125 A IP44/IP67) |
| **HARTING** | [`HARTING_all.csv`](data-german/Stecker/HARTING/HARTING_all.csv) | `Han_Industriesteckverbinder` (Han 3A–24B Stift-/Buchseneinsätze 3+PE–24+PE, Schraub & Crimp, Anbau- & Tüllengehäuse, IP65/IP67) |
| **Mennekes** | [`Mennekes_all.csv`](data-german/Stecker/Mennekes/Mennekes_all.csv) | `SCHUKO_CEE_PowerTOP_Xtra` (230 V SCHUKO IP44, CEE 400 V 16–125 A AM-TOP & PowerTOP Xtra Schraub / SafeCONTACT) |
| **METZ CONNECT** | [`Metz_Connect_all.csv`](data-german/Stecker/Metz_Connect/Metz_Connect_all.csv) | `RJ45_Stecker_REG_Buchsen` (feldkonfektionierbare Cat.6A RJ45-Stecker, E-DAT/C6Amodul Buchsen & REG/REGplus Hutschienen-Buchsen) |
| **Murrelektronik** | [`Murrelektronik_all.csv`](data-german/Stecker/Murrelektronik/Murrelektronik_all.csv) | `M12_Steckverbinder` (M12 A-kodiert 4/5-polig, gerade & gewinkelt, Schraub- & Schneidklemme, IP67) |
| **Neutrik** | [`Neutrik_all.csv`](data-german/Stecker/Neutrik/Neutrik_all.csv) | `XLR_Steckverbinder` (13: NC3/NC5/NC7 XX & DL XLR-Stecker/-Kupplungen/-Einbaubuchsen), `etherCON_USB_HDMI_Steckverbinder` (11: NE8 etherCON RJ45, NAUSB/NAUSB3 USB, NAHDMI-W HDMI & Sub-D D-Norm Durchführungen), `powerCON_und_speakON_Steckverbinder` (12: NAC3 powerCON 20 A / TRUE1 TOP & NL2/NL4/NL8 speakON) |
| **PCE** | [`PCE_all.csv`](data-german/Stecker/PCE/PCE_all.csv) | `SCHUKO_CEE_Shark_PowerTwist` (Taurus2 SCHUKO, SHARK 16/32 A Schraub & Turbo Twist `tt`, POWER TWIST 63/125 A) |
| **Rutenbeck** | [`Rutenbeck_all.csv`](data-german/Stecker/Rutenbeck/Rutenbeck_all.csv) | `Netzwerkdosen_UP_Cat6A` (Cat.6A iso & ClassEA iso Netzwerkdosen Unterputz 8/8 & 8, geschirmt, IP21), `Patchpanel_19Zoll_Cat6A` (PP-Cat.6A iso-24/1 & PP-ClassEA iso-24/1 19"/1 HE 24-Port Patchpanel), `LWL_Dosen_UP_Montageadapter` (SC-D/LC-Q-MA Up Montageadapter 1/2-fach für LWL-Keystonemodul, reinweiß & mausgrau), `LWL_Keystone_Module` (KMK-LC-D & KMK-SC LWL-Keystonemodule OM3/OM4/OM5/OS2, mit & ohne Shutter) |
| **Walther-Werke** | [`Walther_all.csv`](data-german/Stecker/Walther/Walther_all.csv) | `CEE_NEO` (CEE 400 V 16/32 A NEO Schraub `SK` & Federzug `CC`, 63/125 A) |

#### `data-german/Transformatoren/` (42 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Hager** | [`Hager_all.csv`](data-german/Transformatoren/Hager/Hager_all.csv) | `Klingel_und_Sicherheitstransformatoren` (5: ST301/ST303/ST305 Klingeltransformatoren 4–16 VA & ST312/ST314 Sicherheitstransformatoren 25–40 VA) |
| **Murrelektronik** | [`Murrelektronik_all.csv`](data-german/Transformatoren/Murrelektronik/Murrelektronik_all.csv) | `MST_230-400V_auf_24V` (63 VA–1 kVA), `MST_MET_230-400V_auf_230V` (63 VA–6,3 kVA), `MDT_Drehstrom_400V` (Drehstrom 1,5–10 kVA) |
| **Siemens** | [`Siemens_all.csv`](data-german/Transformatoren/Siemens/Siemens_all.csv) | `SITAS_4AM_Transformatoren` (SITAS 4AM Steuer-/Trenn-/Sicherheitstransformatoren 100–1000 VA, 400 V/230 V & 230/400 V → 24 V) |

#### `data-german/Umformer/` (187 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Adamczewski** | [`Adamczewski_all.csv`](data-german/Umformer/Adamczewski/Adamczewski_all.csv) | `Adamczewski_Trennverstaerker` (`AD-TV`, `AD-STV`, `AD-MV`) |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-german/Umformer/Allen_Bradley/Allen_Bradley_all.csv) | `PowerFlex_525_Frequenzumrichter` (8: PowerFlex 525 25B Frequenzumrichter) |
| **Danfoss** | [`Danfoss_all.csv`](data-german/Umformer/Danfoss/Danfoss_all.csv) | `VLT_Micro_Drive_FC51` (VLT Micro Drive FC 51 Frequenzumrichter 0,37–1,5 kW 1~ 230 V & 0,37–7,5 kW 3~ 400 V), `VLT_AQUA_Drive_FC202` (VLT AQUA Drive FC 202 Frequenzumrichter 0,37–30 kW 3~ 380–480 V IP20 Baugrößen A2–B4) |
| **Endress+Hauser** | [`Endress_Hauser_all.csv`](data-german/Umformer/Endress_Hauser/Endress_Hauser_all.csv) | `RN22_RN42_Speisetrenner` (RN22 1-/2-Kanal & RN42 Weitbereich Speisetrenner / Aktive Barrieren 4–20 mA HART, Standard & Ex i) |
| **Chr. Mayr** | [`Mayr_all.csv`](data-german/Umformer/Mayr/Mayr_all.csv) | `ROBA_Schaltmodule` (ROBA switch 017.110.2 & ROBA multiswitch 019.100.2 Schnellschaltgleichrichter 100–500 V AC 1,5/2 A IP65/IP20, ROBA switch 24V 018.100.2 Gleichstrommodul 24 V DC 5 A IP00) |
| **Omron** | [`Omron_all.csv`](data-german/Umformer/Omron/Omron_all.csv) | `Frequenzumrichter_J1000` (JZAB0P7BAA 1,1 kW 1~ 230 V AC Frequenzumrichter) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-german/Umformer/Phoenix_Contact/Phoenix_Contact_all.csv) | `MINI_Analog_Pro_Trennverstaerker` (`MINI MCR-2` Trennverstärker, Passivtrenner, RTD/TC), `MINI_Analog_und_Schnittstellenumsetzer` (`MINI MCR-SL-U-I-0` Trennverstärker, `MINI MCR-SL-UI-F` Frequenzmessumformer, `PSM-ME-RS232/RS485-P` & `RS232/RS232-P` Schnittstellenumsetzer) |
| **PR electronics** | [`PR_electronics_all.csv`](data-german/Umformer/PR_electronics/PR_electronics_all.csv) | `PR_3000_4000_Trennverstaerker` (`3103`–`3114` & `4104`–`4131`) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-german/Umformer/Schneider_Electric/Schneider_Electric_all.csv) | `Altivar_ATV320` (Altivar Machine ATV320 Frequenzumrichter 0,37–2,2 kW 1~ 230 V & 0,75–15 kW 3~ 400 V) |
| **SEW-EURODRIVE** | [`SEW_Eurodrive_all.csv`](data-german/Umformer/SEW_Eurodrive/SEW_Eurodrive_all.csv) | `MOVITRAC_B_Frequenzumrichter` (MOVITRAC B MC07B Frequenzumrichter 0,55–11 kW 3~ 400 V), `MOVIDRIVE_und_Zubehoer` (MOVIDRIVE B `MDX61B0110-5A3-4-00`, Bremswiderstand `BW072-005`, Bremsgleichrichter `BMK 1,5`, Bediengeräte `DBG60B-10` & `FBG11B`) |
| **Siemens** | [`Siemens_all.csv`](data-german/Umformer/Siemens/Siemens_all.csv) | `SINAMICS_V20_Frequenzumrichter` (SINAMICS V20 Frequenzumrichter 0,37–1,5 kW 1~ 230 V & 0,75–15 kW 3~ 400 V), `Sanftstarter_3RW30_3RW52` (SIRIUS 3RW30 Sanftstarter 1,5–55 kW & 3RW52 3-phasige Sanftstarter 5,5–110 kW, 24 V & 230 V) |
| **VEGA** | [`VEGA_all.csv`](data-german/Umformer/VEGA/VEGA_all.csv) | `VEGATRENN_Ex_Trenner` (VEGATRENN 141/142 1-/2-kanalige Ex-i Speisetrenner 4–20 mA HART) |
| **Victron Energy** | [`Victron_Energy_all.csv`](data-german/Umformer/Victron_Energy/Victron_Energy_all.csv) | `Orion_Tr_DC_DC_Wandler` (Orion-Tr 48/24-16A (380W) isolierter DC-DC-Wandler 48 V auf 24 V 16 A) |
| **Wago** | [`Wago_all.csv`](data-german/Umformer/Wago/Wago_all.csv) | `JUMPFLEX_857_Trennverstaerker` (`857-400`–`857-810` Trennverstärker, Passivtrenner, RTD/TC/Frequenz/Strom), `Messumformer_und_Trennverstaerker` (22) |

#### `data-german/Kabeleinfuehrung/` (87 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Helukabel** | [`Helukabel_all.csv`](data-german/Kabeleinfuehrung/Helukabel/Helukabel_all.csv) | `HELUTOP_HT-PA_Kabelverschraubungen` (HELUTOP HT-PA Polyamid-Kabelverschraubungen M12–M63 lichtgrau IP68) |
| **icotek** | [`icotek_all.csv`](data-german/Kabeleinfuehrung/icotek/icotek_all.csv) | `KEL_Kabeleinfuehrungen_KT_Tuellen` (KEL-ER 24/10/7/4 IP66 & KEL-U 24/10 teilbare Kabeleinführungsleisten, KEL-DPZ 24/32 & 24/42 Membranplatten, KT 4–14 Tüllen) |
| **Kleinhuis** | [`Kleinhuis_all.csv`](data-german/Kabeleinfuehrung/Kleinhuis/Kleinhuis_all.csv) | `IPON_Kabelverschraubungen` (IPON Polyamid-Kabelverschraubungen M12–M63 lichtgrau IP68) |
| **Lapp** | [`Lapp_all.csv`](data-german/Kabeleinfuehrung/Lapp/Lapp_all.csv) | `SKINTOP_ST-M_MS-M_Kabelverschraubungen` (SKINTOP ST-M Polyamid M12–M63, MS-M Messing M16–M40 & MS-SC-M EMV M16–M40 IP68) |
| **OBO Bettermann** | [`OBO_Bettermann_all.csv`](data-german/Kabeleinfuehrung/OBO_Bettermann/OBO_Bettermann_all.csv) | `V-TEC_VM_Kabelverschraubungen` (V-TEC VM12–VM63 Polyamid-Kabelverschraubungen lichtgrau IP68), `Buegelschellen_2056_C-Schienen` (Bügelschellen 2056 FT Ø 8–64 mm & C-Profilschienen CM3015/MS4121/MS4141 2 m) |
| **Rittal** | [`Rittal_all.csv`](data-german/Kabeleinfuehrung/Rittal/Rittal_all.csv) | `SZ_Kabelverschraubungen_Polyamid` (SZ 2411.601–671 Polyamid-Kabelverschraubungen M12–M63 inkl. Gegenmutter IP68) |
| **WISKA** | [`WISKA_all.csv`](data-german/Kabeleinfuehrung/WISKA/WISKA_all.csv) | `SPRINT_ESKV_Kabelverschraubungen` (SPRINT ESKV 12–63 Polyamid-Kabelverschraubungen lichtgrau IP68) |

#### `data-german/Kabel/` (700 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Lapp** | [`Lapp_all.csv`](data-german/Kabel/Lapp/Lapp_all.csv) | `NYM-J`, `NYY-J`, `OELFLEX_CLASSIC_110`, `OELFLEX_CLASSIC_110_CY`, `H07RN-F` (bis 240 mm²), `H05V-K` (0,5–1,0 mm²), `H07V-K` (1,5–25 mm²), `NSGAFOEU` (1,8/3 kV kurzschlussfest 1,5–240 mm²), `LiYCY`, `A-2YL2Y`, `J-YStY`, `Fernmelde_und_Datenkabel_UNITRONIC` (UNITRONIC LiYCY TP, Li2YCYv TP, BUS LD & A-2YF(L)2Y), `KNX_EIB_Busleitung` (UNITRONIC BUS EIB PVC/H/COMBI), `Cat7_Verlegekabel` (Simplex & Duplex) |
| **Helukabel** | [`Helukabel_all.csv`](data-german/Kabel/Helukabel/Helukabel_all.csv) | `NYM-J`, `NYY-J`, `JZ-500_OZ-500`, `Y-CY-JZ_Y-CY-OZ`, `H07RN-F` (bis 300 mm²), `NSGAFOEU` (1,8/3 kV kurzschlussfest 1,5–240 mm²), `LiYCY`, `A-2YL2Y`, `J-YStY`, `KNX_EIB_Busleitung` (E-BUS KNX PVC/FRNC/PE), `Cat7_Verlegekabel` |
| **Faber Kabel** | [`Faber_Kabel_all.csv`](data-german/Kabel/Faber_Kabel/Faber_Kabel_all.csv) | `NYM-J`, `NYY-J`, `YSLY-JZ_YSLY-OZ`, `YSLYCY-JZ_YSLYCY-OZ`, `H07RN-F` (bis 300 mm²), `LiYCY`, `A-2YL2Y`, `J-YStY`, `Fernmeldekabel_J-HStH` (halogenfreies J-H(St)H), `Brandmeldekabel_J-YStY_J-HStH_JE-HStH` (J-Y(St)Y BMK rot, J-H(St)H BMK rot, JE-H(St)H FE180/E30–E90 orange), `Halogenfreie_Kabel_NHXMH_N2XH_NHXH` (NHXMH-J, N2XH-J, (N)HXH-J FE180/E30 & E90), `KNX_EIB_Busleitung` (EIB KNX PVC/FRNC/PE), `Cat7_Verlegekabel` (Simplex & Duplex) |
| **Draka** | [`Draka_all.csv`](data-german/Kabel/Draka/Draka_all.csv) | `LWL_Universalkabel_und_Aussenkabel` (27: UCFibre U-DQ(ZN)BH Universal-, A-DQ(ZN)B2Y Außen-, I-V(ZN)H & UC home fibre I-DH Innen-LWL-Kabel, OS2/OM1–OM5), `UC_Datenkabel_Cat6_Cat7_Cat7A` (12: UC400 Cat.6, UC900 Cat.7 LSHF/PE, UC1500 Cat.7A & UC HOME Cat.7 Simplex/Duplex Kupfer-Datenkabel) |
| **DIGITUS** | [`DIGITUS_all.csv`](data-german/Kabel/DIGITUS/DIGITUS_all.csv) | `LWL_Patchkabel` (22: LSZH OM4 & OS2 LC/LC, SC/LC Duplex & LC-APC Simplex LWL-Patchkabel, 1–15 m) |
| **Easylan** | [`Easylan_all.csv`](data-german/Kabel/Easylan/Easylan_all.csv) | `LWL_Universalkabel_U-DQZNBH` (8: U-DQ(ZN)BH 4–48F OS2/OM3/OM4 halogenfreie LWL-Universalkabel) |
| **Corning** | [`Corning_all.csv`](data-german/Kabel/Corning/Corning_all.csv) | `LWL_Universalkabel_und_Aussenkabel` (5: U-DQ(ZN)BH OM3/OM4 Universal- & A-DQ(ZN)2Y 48–96F OS2 LWL-Außenkabel) |
| **KERPEN DATACOM** | [`Kerpen_Datacom_all.csv`](data-german/Kabel/Kerpen_Datacom/Kerpen_Datacom_all.csv) | `LWL_Universalkabel_GigaLine` (3: GigaLine KL-U-DQ(ZN)BH OS2/OM3 B2ca/Cca/Eca LWL-Universalkabel) |
| **EFB-Elektronik** | [`EFB_Elektronik_all.csv`](data-german/Kabel/EFB_Elektronik/EFB_Elektronik_all.csv) | `LWL_Kabel` (3: I-V(ZN)H OS2 Zipcord-Innenkabel & U-DQ(ZN)BH 12F LC/LC vorkonfektionierte LWL-Trunkkabel) |
| **Telegärtner** | [`Telegaertner_all.csv`](data-german/Kabel/Telegaertner/Telegaertner_all.csv) | `Patchkabel_RJ45` (Cat.6A S/FTP, 0,5 m – 10,0 m, fertig konfektioniert) |
| **TechniSat Digital GmbH** | [`TechniSat_all.csv`](data-german/Kabel/TechniSat/TechniSat_all.csv) | `CoaxSat_Koaxialkabel` (2: CoaxSat 120-4.6 Klasse A+ 120 dB Koaxialkabel & F-Quick-Patchkabel) |
| **Balluff** | [`Balluff_all.csv`](data-german/Kabel/Balluff/Balluff_all.csv) | `M12_Sensor_Aktor_Leitungen` (BCC Sensor-/Aktor-Leitungen M12/M8: Buchse gerade & gewinkelt 90 Grad, offenes Ende, M12–M12 & M12–M8 beidseitig, 0,6–5 m, 4 A) |

#### `data-german/Klemmen/` (1.605 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-german/Klemmen/ABB/ABB_all.csv) | `Hauptleitungsabzweigklemmen_ZHK_ZKH` (Striebel & John ZKH5 25/16 mm² & ZHK355 35/25 mm² 5-polige Hauptleitungsabzweigklemmen) |
| **ABN** | [`ABN_all.csv`](data-german/Klemmen/ABN/ABN_all.csv) | `Hauptleitungsabzweigklemmen_XHKB` (XHKB1254 1-polig grau/blau/PE & XHKB5254/5354 5-polige Hauptleitungsabzweigklemmen 25/35 mm²) |
| **CobiNet GmbH** | [`CobiNet_all.csv`](data-german/Klemmen/CobiNet/CobiNet_all.csv) | `LSA_Leisten_und_Verteilergehaeuse` (11: LSA Baureihe 2/10 Trenn- & Anschlussleisten sowie VKA1/VKA4 Verteilergehäuse) |
| **Hager** | [`Hager_all.csv`](data-german/Klemmen/Hager/Hager_all.csv) | `Hauptleitungsabzweigklemmen_KH_KJ` (KH25C 5-polige Hauptleitungsabzweigklemme 80 A & KJ01A–D Verteilerblöcke 80–160 A), `QuickConnect_PE_N_Klemmen` (9: KN14E–KN26E PE- & KN14N–KN26N N-QuickConnect-Klemmen & KZ059 Endstücke) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-german/Klemmen/Phoenix_Contact/Phoenix_Contact_all.csv) | `PT_Durchgangsklemmen` (PT 1,5/S–16 N, grau/blau/PE), `PTI_Installationsetagenklemmen` (PTI 2,5/4), `PT_Mehrstockklemmen` (PTTB 2,5 / PT 2,5-3L), `PT_Trennklemmen` (PT-MT/TG), `PT_Sicherungsklemmen` (PT 4-HESI/FSI), `PT_Zubehoer` (D-PT/D-ST, FBS, CLIPFIX), `PTFIX_Verteilerbloecke` (PTFIX 6X10/S, 6/6X2,5, 12X2,5, 18X2,5 & PTFIX-NS35 Adapter) |
| **Pollmann** | [`Pollmann_all.csv`](data-german/Klemmen/Pollmann/Pollmann_all.csv) | `HLAK_Hauptleitungsabzweigklemmen` (HLAK 25-1/2 M2 1-polig grau/blau/grün & HLAK 25/35-4/8-S 4-polige Hauptleitungsabzweigklemmen), `Potentialausgleich_und_Sammelschienenklemmen` (6: POT 16/25 & POT 25/V Potentialausgleichsschienen, SK35/SK120 Sammelschienenklemmen & EB Erdungsbandschellen) |
| **Rittal** | [`Rittal_all.csv`](data-german/Klemmen/Rittal/Rittal_all.csv) | `RiLine60_Sammelschienensystem` (72: RiLine60/RiLine Compact/RiLineX/Mini-PLS Sammelschienenhalter, E-Cu-Sammelschienen, Geräte- & Anschlussadapter, Bodenwannen & Abdeckprofile), `RiLine60_Leiteranschlussklemmen` (21: SV 3450–3459 Schraub- & Push-in-Leiteranschlussklemmen 0,5–185 mm² & SV 3460/3554–3563 Plattenklemmen) |
| **Siemens** | [`Siemens_all.csv`](data-german/Klemmen/Siemens/Siemens_all.csv) | `ALPHA_FIX_8WH1_Schraubklemmen` (Schraub 2,5–16 mm², grau/blau/PE), `ALPHA_FIX_8WH2_Federzugklemmen` (Federzug 2,5–16 mm²), `ALPHA_FIX_8WH6_PushIn_Klemmen` (Push-in iPo 2,5–16 mm²) |
| **Wago** | [`Wago_all.csv`](data-german/Klemmen/Wago/Wago_all.csv) | `TOPJOB_S_Durchgangsklemmen` (1–16 mm², grau/blau/PE), `TOPJOB_S_Installationsetagenklemmen` (2003/2005), `TOPJOB_S_Mehrstockklemmen` (2002), `TOPJOB_S_Trennklemmen` (2002–2016), `TOPJOB_S_Sicherungsklemmen` (2002/2006), `TOPJOB_S_Zubehoer` (Abschlussplatten, Kammbrücker, Endklammern), `COMPACT_221_2273_Verbindungsklemmen` (221 Hebelklemmen 4/6 mm² & Durchgangsverbinder, 2273 Dosenklemmen & Befestigungsadapter), `POWER_CAGE_CLAMP_285_Hochstromklemmen` (Serie 285 Hochstromklemmen 35/50/95/185 mm² grau/blau/PE, Brücker & Potentialabgriffe), `Reihenklemmen` (466), `Steckverbinder` (57), `Uebergabemodule_und_Systemverkabelung` (18), `Zubehoer` (18), `Bauteilmodule` (10) |
| **Weidmüller** | [`Weidmueller_all.csv`](data-german/Klemmen/Weidmueller/Weidmueller_all.csv) | `A-Reihe_Durchgangsklemmen` (A2C/A3C/A4C 1.5–16, dunkelbeige/blau/PE), `AITB_Installationsetagenklemmen` (AITB 2.5), `A-Reihe_Mehrstockklemmen` (A2T/A3T 2.5), `A-Reihe_Trennklemmen` (ADT 2.5/4), `A-Reihe_Sicherungsklemmen` (AFS 4), `A-Reihe_Zubehoer` (AEP, ZQV, ZEW 35), `MultiCard_und_THM_Markierer` (32: DEK/WS/ESG/SM/SF/TM-I MultiCard & THM MT30X/WO/EL/GEW Thermotransfer-Druckermarkierer) |
| **Wieland** | [`Wieland_all.csv`](data-german/Klemmen/Wieland/Wieland_all.csv) | `selos_WTPN_PushIn_Klemmen` (147: WTPN 1.5–6 Push-in-Reihenklemmen – Durchgangs-, Schutzleiter-, Mehrstock-, Sicherungs-, Messer- & Schneidklemm-, Sensor-, Motoranschlussklemmen, 0,5–76 A, 24–1000 V), `selos_WTN_Schraub_Klemmen` (203: WTN Schraub-Reihenklemmen – Durchgangs-, Schutzleiter-, Mehrstock-, Sicherungs-, Trenn-, Steck- & Initiatorklemmen, 0,5–415 A), `Europa_Reihenklemmen` (74: Europa-Reihenklemmen 2–20-polig, 1,5 mm², 17,5–57 A, 400/500 V), `Sonderklemmen_WRTN_WST_WKIF_WAK` (55: WRTN Hochstromklemmen 76–415 A, WST Schirmanschlussklemmen, WKIF Installations- & Neutralleiter-Trennklemmen, WAK Reihenklemmen) |

#### `data-german/KNX/` (321 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-german/KNX/ABB/ABB_all.csv) | `KNX_i-bus_REG` (SV/S 30.640.5.1, IPS/S 3.1.1, SA/S 8.16.2.2, JRA/S 4.230.5.1, UD/S 4.210.2.1) |
| **Busch-Jaeger** | [`Busch-Jaeger_all.csv`](data-german/KNX/Busch-Jaeger/Busch-Jaeger_all.csv) | `KNX_Busch-Jaeger` (6197/13–15 Universal-Dimmer, 6186/01 UP, 6320/38 Busch-triton) |
| **ESYLUX** | [`ESYLUX_all.csv`](data-german/KNX/ESYLUX/ESYLUX_all.csv) | `KNX_Praesenzmelder` (4: PD-C 360i KNX UP Präsenzmelder) |
| **Gira** | [`Gira_all.csv`](data-german/KNX/Gira/Gira_all.csv) | `KNX_Gira_REG` (212200/213000 Spannungsversorgungen, 216700 IP-Router, 502800/503800 Aktoren, 217400 Dimmer), `KNX_Gira_Aktoren_Tastsensoren_Server` (30: OneKNX/Secure Schalt- & Jalousieaktoren, Tastsensoren 3/4, Gira X1/S1, Präsenzmelder Mini) |
| **Hager** | [`Hager_all.csv`](data-german/KNX/Hager/Hager_all.csv) | `KNX_Hager_Aktoren_und_Melder` (31: TYAS/TXA/TRM Schalt- & Jalousieaktoren, Spannungsversorgungen, TXC/TXD/TCC KNX Präsenzmelder) |
| **Hörmann** | [`Hoermann_all.csv`](data-german/KNX/Hoermann/Hoermann_all.csv) | `KNX_Gateway` (3: KNX-Gateway 4511630 für Serie-4-Antriebe HCP2, Universaladapterplatine UAP 1 HCP & Adapterplatine HAP 1 HCP) |
| **Intesis** | [`Intesis_all.csv`](data-german/KNX/Intesis/Intesis_all.csv) | `KNX_Intesis_Gateways` (15: IN701KNX Multiprotokoll-, INKNXMBM Modbus-, INKNXMEB M-Bus- & Klima-KNX-Gateways für Daikin/Mitsubishi/Panasonic/Fujitsu) |
| **Jung** | [`Jung_all.csv`](data-german/KNX/Jung/Jung_all.csv) | `KNX_Jung_REG` (20640 REG, IPS/IPR 300 SREG, 2308.16 REGHM, 2504 REGHE, 3904 REGHE), `KNX_Jung_Aktoren_und_Tastsensoren` (31: Schalt-/Jalousieaktoren, F40/F50 Tastsensoren, Präsenzmelder) |
| **Lingg & Janke** | [`Lingg_und_Janke_all.csv`](data-german/KNX/Lingg_und_Janke/Lingg_und_Janke_all.csv) | `KNX_Energiezaehler_und_Geraete` (10: EZ-EMU 3-phasige Direkt- 75 A & Wandler- 1/5 A Standard/Superior KNX/Secure Energiezähler, eHZ KNX-Schnittstelle & REG-Dimmaktor) |
| **MDT** | [`MDT_all.csv`](data-german/KNX/MDT/MDT_all.csv) | `KNX_MDT_REG_UP` (STV-0640.02, SCN-IP000.03, AKI/AKS, JAL, AKD, AKH, BE-08000.02, BE-GT2TW.02; erweitert um AKK Kompakt & AKI Industrie & AKS Standard Schaltaktoren 2–24-fach 10/16 A, STC/STR/STV Busspannungsversorgungen 160–1280 mA, SCN-IP100.03 IP-Router, SCN-LK001.03 Linienkoppler, SCN-SAFE.01 Sicherheitsmodul, SCN-USBR.02 USB-Interface, AIO 0-10 V Analogaktoren; dazu Alt-Serien AMI/AMS-xx16.02 & AZI-xx16.01 mit Strom-/Wirkleistungsmessung und SCN-LOG1.02 Logikmodul) |
| **MEAN WELL** | [`MEAN_WELL_all.csv`](data-german/KNX/MEAN_WELL/MEAN_WELL_all.csv) | `KNX_MEAN_WELL_REG_LED` (12: KNX-20E-640/40E-1280 Busspannungsversorgungen, KAA-8R/4R4V Aktoren, KSI-01U USB, KSR-01IP IP-Router, KSC-01L Linienkoppler, KDA-64 DALI-Gateway, LCM-40/60KN & PWM-60/120KN KNX-LED-Treiber) |
| **PEAKnx** | [`PEAKnx_all.csv`](data-german/KNX/PEAKnx/PEAKnx_all.csv) | `KNX_Touchpanels` (10: Controlmicro 8" 24 V/PoE, Controlmini 11,6", Control 16 15,6", Controlpro 18,5" KNX-Touchpanels sowie Unterputz-/Aufputzzubehör) |
| **ProKNX** | [`ProKNX_all.csv`](data-german/KNX/ProKNX/ProKNX_all.csv) | `KNX_realKNX_Aragon` (3: realKNX Air Server, Aragon Satellite PoE 55×55 mm KNX-Sprachsteuerung & pack-realKNX Komplettpaket) |
| **Siemens** | [`Siemens_all.csv`](data-german/KNX/Siemens/Siemens_all.csv) | `KNX_GAMMA_REG` (N 125/22, N 148/23, N 512/12, N 523/02, N 562/02), `KNX_GAMMA_Aktoren_und_Gateways` (28: 5WG1 GAMMA instabus Schalt-/Jalousie-/Dimmaktoren, Spannungsversorgungen & DALI-Gateway), `KNX_Displays_und_Systemgeraete` (23: Touch Control TC5, UP 588/13, UP 227/11, QMX3.P34/P74, RDG200KN/RDF800KN Displays & Raumthermostate, UP 258 Präsenzmelder, UP 285/287 Taster, UP 117, N 140/146/152/262/554) |
| **Theben** | [`Theben_all.csv`](data-german/KNX/Theben/Theben_all.csv) | `KNX_MIX2_FIX1` (PS 640 mA T, Sec Koppler, RMG/RME, JMG/JME, DMG, HMG, RM 8 T, thePrema/theRonda P360, TA 4.1, Meteodata 140 S) |
| **Weinzierl** | [`Weinzierl_all.csv`](data-german/KNX/Weinzierl/Weinzierl_all.csv) | `KNX_Weinzierl_Schnittstellen_und_Gateways` (17: IP Interface 731/732/740.2, IP Router 751/752, IP BAOS 777, LineMaster 762/762.1, LineCoupler 650, Modbus 716/886, ENO 626, KNX IO 510/511 & USB 332) |
| **Zennio** | [`Zennio_all.csv`](data-german/KNX/Zennio/Zennio_all.csv) | `KNX_Zennio` (ZPSU640, KIPI SC, MAXinBOX 8/16/24, DIMinBOX DX2/DX4/1-10V, HeatingBOX 2X/6X/8X, RailQUAD 8, Z41 Pro/Z35/Z50) |

#### `data-german/Klimatisierung/` (235 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Bosch** | [`Bosch_all.csv`](data-german/Klimatisierung/Bosch/Bosch_all.csv) | `Climate_Split_Klimageraete` (24: Climate 3000i/3200i/5000i/7000i Split- & Multisplit-Klimageräte Innen- & Außeneinheiten) |
| **ELMEKO** | [`ELMEKO_all.csv`](data-german/Klimatisierung/ELMEKO/ELMEKO_all.csv) | `LV_Filterluefter_PK_Kuehlgeraete` (PK 50/100 Peltier-Kühlgeräte 24 V DC, LV 100–410 Filterlüfter & GV 100–400 Austrittsfilter) |
| **Fuhrmeister** | [`Fuhrmeister_all.csv`](data-german/Klimatisierung/Fuhrmeister/Fuhrmeister_all.csv) | `FC-IND_Filterluefter` (Serie D FC-IND Filterlüfter 230 V AC / 24 V DC & Austrittsfilter F112–F325 IP54) |
| **Helios** | [`Helios_all.csv`](data-german/Klimatisierung/Helios/Helios_all.csv) | `Kleinraumventilatoren_MiniVent_M1` (16: MiniVent M1/100, M1/120, M1/150 zweistufige Kleinraumventilatoren inkl. F-, N/C-, P- und black-Varianten, 9/5–4,5/8 W, 90–260 m³/h, IP45), `Kleinraumventilatoren_Wand_Decke_Fenster` (10: GX 225/300, GX EC 150, HR 90 KE/KEZ, HV 200/4 R, HV 250/4 R, HVR 150/2 E/RE, HVR 150/4 E, 30–125 W, 95–1650 m³/h, IP44–IP54), `Rohreinschubventilatoren` (4: REW 90 K, REW 150/2, REW 200/2, REW 200/4), `Aussenwandventilatoren` (4: AV 100/125/150/200), `Deckenventilatoren` (4: DVW 90/140, DVAM 130, DVAW 130), `Heizluefter` (4: STH 3/5/9 T/15 T Heizlüfter 3–15 kW, 230/400 V AC) |
| **Maico** | [`Maico_all.csv`](data-german/Klimatisierung/Maico/Maico_all.csv) | `Kleinraumventilatoren_ECA_ipro_piano` (29: ECA 100/150 ipro, ECA piano & AKE 100/150 Kleinraumventilatoren), `Einbau_und_Aufputzventilatoren_ER` (31: ER 60/100 Ventilatoreinsätze & ER-AP/APB 60/100 Aufputzventilatoren), `Radial_Rohrventilatoren_ERR` (16: ERR AC & EC Radial-Rohrventilatoren DN 100–315) |
| **Pfannenberg GmbH** | [`Pfannenberg_all.csv`](data-german/Klimatisierung/Pfannenberg/Pfannenberg_all.csv) | `PF_PFA_Filterluefter` (16: PF 11000–65000 Filterlüfter 230 V AC IP54/IP55 & PFA 10000–40000 Austrittsfilter) |
| **Rittal** | [`Rittal_all.csv`](data-german/Klimatisierung/Rittal/Rittal_all.csv) | `TopTherm_Filterluefter` (SK 3237.100–3244.100 Filterlüfter & SK 3237.200–3243.200 Austrittsfilter), `Blue_e_Plus_Kuehlgeraete` (SK 3185–3189 Blue e+ Wandanbau-Kühlgeräte 1,6–5,5 kW), `TopTherm_und_Blue_e_Kuehlgeraete` (26: Blue e+ S/Dach/IT & TopTherm/Blue e Wand- & Dachaufbau-Kühlgeräte 0,5–3 kW & VX IT Lüftermodul) |
| **STEGO** | [`STEGO_all.csv`](data-german/Klimatisierung/STEGO/STEGO_all.csv) | `FPI_018_Filterluefter` (FPI 018 Filterlüfter Plus Gr. 1–5 230 V AC & FPI 118 Austrittsfilter Gr. 1–5) |

#### `data-german/Heizung/` (42 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Fuhrmeister** | [`Fuhrmeister_all.csv`](data-german/Heizung/Fuhrmeister/Fuhrmeister_all.csv) | `FH_Schaltschrankheizungen` (FH-AM0 15–100 W, FH-AT0 mit Berührungsschutz 25/50 W, FH-AL0 Heizgebläse 150/300 W) |
| **Pfannenberg GmbH** | [`Pfannenberg_all.csv`](data-german/Heizung/Pfannenberg/Pfannenberg_all.csv) | `FLH_Schaltschrankheizungen` (3: FLH 100 Schaltschrankheizungen 100 W AC/DC) |
| **Rittal** | [`Rittal_all.csv`](data-german/Heizung/Rittal/Rittal_all.csv) | `SK_Schaltschrankheizungen` (SK 3105.310–370 10–150 W ohne Lüfter & SK 3105.380–400 250–800 W mit Lüfter) |
| **STEGO** | [`STEGO_all.csv`](data-german/Heizung/STEGO/STEGO_all.csv) | `STEGO_Schaltschrankheizungen` (HG 140 15–150 W, CS 060 / CSF 060 berührsicher 50–150 W, HGL 046 250 W & CR 027 550 W Heizgebläse) |
| **Vaillant Deutschland** | [`Vaillant_all.csv`](data-german/Heizung/Vaillant/Vaillant_all.csv) | `aroTHERM_uniTOWER_VED_Heiztechnik` (8: aroTHERM plus R290 Wärmepumpen 5–12 kW, uniTOWER plus, sensoCOMFORT VRC 720/3, myVAILLANT connect VR 940f & electronicVED 21 kW) |

#### `data-german/Leuchte/` (240 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **DOTLUX** | [`DOTLUX_all.csv`](data-german/Leuchte/DOTLUX/DOTLUX_all.csv) | `LED_Wand_Deckenleuchten_LUNA` (LUNA / LUNAbasic / LUNAsensor / LUNAexit / LUNApioneer / LUNAsilver Ø260–490 mm 12–36 W IP40–IP64), `LED_Einbauleuchten_Downlights` (CIRCLEvario 20–35 W, CIRCLEmini-flat 6 W, UNISIZE 10–22 W, DISCugr Ø400–1000 mm 40–90 W), `LED_Sanierungsleuchten_QUICK-FIXac` (500–1410 mm 10–24 W 4000 K & meat 2800 K), `LED_Stehleuchte_INFINITY` (100 W 13.600 lm), `LED_Rettungsleuchte_EXIT` (3 W 6000 K IP65 mit 4 Piktogrammen) |
| **ifm** | [`ifm_all.csv`](data-german/Leuchte/ifm/ifm_all.csv) | `LED_Signalisierung` (DV1152 RGBW LED-Streifen 500 mm, 24 V DC, 360 mA, IP68, IO-Link) |
| **ELMEKO** | [`ELMEKO_all.csv`](data-german/Leuchte/ELMEKO/ELMEKO_all.csv) | `ELMEKO_LED_Schrankleuchten` (LMX-360, LLX-400/800, LEX-350 LED-Schaltschrankleuchten) |
| **ESYLUX** | [`ESYLUX_all.csv`](data-german/Leuchte/ESYLUX/ESYLUX_all.csv) | `Notleuchten_SLX` (3: SLX 14 LED-Rettungszeichenleuchten) |
| **icotek** | [`icotek_all.csv`](data-german/Leuchte/icotek/icotek_all.csv) | `ALLIOLiGHT_Schrankleuchten` (ALLIO 24 V/230 V & ALU-LINE LED-Schaltschrankleuchten) |
| **LEDVANCE** | [`LEDVANCE_all.csv`](data-german/Leuchte/LEDVANCE/LEDVANCE_all.csv) | `LED_Feuchtraumleuchten_Damp_Proof` (23: Damp Proof 1200/1500 IP65/IP66 LED-Feuchtraumleuchten), `LED_Panel_und_Fluter` (21: Panel 600 LED-Deckenpanels & LED-Fluter) |
| **Pfannenberg GmbH** | [`Pfannenberg_all.csv`](data-german/Leuchte/Pfannenberg/Pfannenberg_all.csv) | `PATROL_Signalgeber` (5: PATROL PA 1 elektronische Schallgeber 105 dB DC/AC) |
| **Philips** | [`Philips_all.csv`](data-german/Leuchte/Philips/Philips_all.csv) | `Ledinaire_und_CoreLine_LED_Strahler` (28: Ledinaire & CoreLine Tempo BVP LED-Strahler/-Fluter) |
| **R. STAHL** | [`R_Stahl_all.csv`](data-german/Leuchte/R_Stahl/R_Stahl_all.csv) | `EXLUX_ATEX_LED` (EXLUX 6002 ATEX Zone 1/21 LED-Langfeldleuchten & EXLUX 6009 Notleuchten), `EXLUX_6402_6050_6036_LED` (EXLUX 6402 Zone 2/22 LED-Wand-/Deckenleuchten, 6036 Rohrleuchten & 6050 Universalstrahler) |
| **Rittal** | [`Rittal_all.csv`](data-german/Leuchte/Rittal/Rittal_all.csv) | `SZ_LED_Systemleuchten` (SZ 2500.100–310 LED-Systemleuchten 400–1200 lm) |
| **RZB** | [`RZB_all.csv`](data-german/Leuchte/RZB/RZB_all.csv) | `RZB_LED_Wand_Deckenleuchten` (Flat Polymero Kreis Slim Ø300–460 mm 3000K/4000K/DALI/HF, Sidelite ECO 300 & Less is more 21) |
| **Schuch** | [`Schuch_all.csv`](data-german/Leuchte/Schuch/Schuch_all.csv) | `Schuch_LED_Feuchtraum_Deckenleuchten` (Baureihen 161 & 162 H50 Feuchtraum-LED-Wand-/Deckenleuchten 1,2/1,5 m IP65), `FOCO_LED_Strahler` (10: FOCO LED-Strahler/-Fluter) |
| **Steinel** | [`Steinel_all.csv`](data-german/Leuchte/Steinel/Steinel_all.csv) | `XLED_und_LS_LED_Strahler` (22: XLED & LS 150/300 LED-Strahler mit & ohne Sensor) |
| **TRILUX GmbH** | [`TRILUX_all.csv`](data-german/Leuchte/TRILUX/TRILUX_all.csv) | `Oleveon_Arimo_Mirona_LED` (10: Oleveon Fit IP66 Feuchtraum-, Arimo Fit Einbau- & Mirona Fit IP65 Hallen-LED-Leuchten) |
| **WERMA Signaltechnik** | [`WERMA_all.csv`](data-german/Leuchte/WERMA/WERMA_all.csv) | `KombiSIGN_eSIGN_Signalsaeulen` (11: KombiSIGN 71/72 LED- & Summer-Elemente, Anschlusselemente, eSIGN Signalsäulen & Midi Signalleuchte) |

#### `data-german/Mechanik/` (834 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-german/Mechanik/ABB/ABB_all.csv) | `UK600_Kleinverteiler` (Striebel & John UK612E3–UK660E3 UP 12–60 PLE), `ComfortLine_A_Zaehlerschraenke` (A17–A47 1100 mm & A29–A49 1400 mm IP44) |
| **ABN** | [`ABN_all.csv`](data-german/Mechanik/ABN/ABN_all.csv) | `Amigo_Kleinverteiler` (A12UP–A48UP UP & A12A–A48A AP 12–48 TE), `S-Serie_Zaehlerschraenke` (S27–S47 1100 mm & S29–S49 1400 mm IP43) |
| **Bals** | [`Bals_all.csv`](data-german/Mechanik/Bals/Bals_all.csv) | `MODBOX_und_VARIABOX_Energieverteiler` (28: MODBOX & VARIABOX Steckdosenkombinationen & Energieverteiler) |
| **Eaton** | [`Eaton_all.csv`](data-german/Mechanik/Eaton/Eaton_all.csv) | `CI-K_Isolierstoffgehaeuse` (CI-K1 bis CI-K4 IP65 Isolierstoff-Klemmenkästen mit Tragschiene `-TS` oder Montageplatte `-M`), `CI_und_KLV_Kunststoffgehaeuse` (47: xEnergy Safety CI/CI-K Isolierstoffgehäuse & KLV Kleinverteiler) |
| **f-tronic** | [`f_tronic_all.csv`](data-german/Mechanik/f_tronic/f_tronic_all.csv) | `Kleinverteiler_AP_VISION` (VISION12+2–VISION60+10 Aufputz 1–5-reihig 14–70 TE 400 V/63 A, dazu VISION-K Kommunikationsverteiler), `Kleinverteiler_Jumbo_UP_HW` (Jumbo UPV/HWV/Jumbo/Twin UP-, Hohlwand- & Kombiverteiler 14–70 TE), `Feuchtraumverteiler_NEPTUN_APV` (NEPTUN12–NEPTUN48 / `SQ` IP65 Feuchtraumverteiler & APV4/APV6), `Verteilerschraenke_VS` (VS1-6–VS5-9 1–5-feldrig 6–9-reihig bis 540 TE IP31/IP43), `Feldverteiler_FV` (FV1-4–FV4-6 AP-Feldverteiler 1–4-feldrig 3–6-reihig 165 mm tief), `Zaehlerschrank_Leergehaeuse_ZA` (ZA091–ZA145 Zählerschrank-Leergehäuse 950–1400 mm IP31/IP43) |
| **GEWISS** | [`GEWISS_all.csv`](data-german/Mechanik/GEWISS/GEWISS_all.csv) | `Kleinverteiler_GW40` (7: GW40 Aufputz- & Unterputz-Kleinverteiler 6–60 TE IP40), `Steckdosenkombinationen_68_Q-DIN` (20: 68 Q-DIN / Q-BOX Steckdosenkombinationen & Energieverteiler) |
| **Hager** | [`Hager_all.csv`](data-german/Mechanik/Hager/Hager_all.csv) | `Volta_Kleinverteiler` (VU12NC–VU60NC UP & VA12CN–VA48CN AP), `Volta_Hohlwand_und_Multimedia` (21: Volta Hohlwand VH & Multimediaverteiler), `mini_gamma_vector_Kleinverteiler` (mini gamma GD102N–GD110N 2–10 PLE IP30 & vector VE103L–VE312L 3–36 PLE IP65), `univers_Z_Zaehlerschraenke_ZB` (ZB31S–ZB35S 1100 mm & ZB51S–ZB55S 1400 mm IP44), `univers_N_Verteilersysteme_bis_1600A` (22: univers N FG/FR Standschränke bis 1600 A, FP Wandschränke IP44 & FW Unterputz-Feldverteiler), `univers_N_Innenausbau_Bausteine` (30: univers N Innenausbausystem bis 630 A — UD Hutschienen-/Montageplatten-, UE/UK/UC NH00-/Schalter-Bausteine, UN Tragschienen & US Abdeckungen), `Verteilerschrank_Zubehoer_FZ` (13: FZ401–406M Leitungseinführungen, FZ441–445 Rangierkanäle, FZ449/597N/598N Schließungen, FZ794 Plantasche & S35S Abdeckstreifen) |
| **Hensel** | [`Hensel_all.csv`](data-german/Mechanik/Hensel/Hensel_all.csv) | `ENYCASE_DK_Kabelabzweigkaesten` (DK 0200–1600 G leer & DK 0202–1616 G 5-polig mit Klemmen, 2,5–16 mm², IP66), `ENYCASE_DK_KF_FK_WP_Abzweigdosen` (42: ENYCASE DK, KF wetterfest, FK Funktionserhalt E30–E90 & WP IP68 wasserdichte Abzweigdosen) |
| **Mennekes** | [`Mennekes_all.csv`](data-german/Mechanik/Mennekes/Mennekes_all.csv) | `AMAXX_und_EverGUM_Energieverteiler` (28: AMAXX Wand-Steckdosenkombinationen & EverGUM Vollgummi-Energieverteiler) |
| **OBO Bettermann** | [`OBO_Bettermann_all.csv`](data-german/Mechanik/OBO_Bettermann/OBO_Bettermann_all.csv) | `T-Serie_Kabelabzweigkaesten` (T 40–T 350 Kabelabzweigkästen mit Einsteckdichtungen, IP55/IP66) |
| **Pollmann** | [`Pollmann_all.csv`](data-german/Mechanik/Pollmann/Pollmann_all.csv) | `Verschlussstreifen_ZA` (ZA1 220 mm / 12 TE & ZA2 1000 mm Verschlussstreifen, weiß & grau) |
| **Rittal** | [`Rittal_all.csv`](data-german/Mechanik/Rittal/Rittal_all.csv) | `KX_Kleingehaeuse` (Klemmenkästen & E-Boxen IP66), `AX_Kompaktschaltschraenke` (Kompaktschaltschränke 300×300–800×1200 mm IP66), `VX25_Schaltschraenke` (Anreih-Schaltschränke 600–1200×2000 mm IP55), `VX25_und_VX_IT_Schraenke` (11: VX25 1800/2000/2200 mm, VX IT 19"-Schränke & PC-Schränke), `Edelstahl_Schraenke_KX_AX_VX25` (25: KX, AX & VX25 Edelstahl-Schaltschränke 1.4301), `Montageplatten` (Montageplatten für KX/AX/VX25), `VX_Teilmontageplatten_und_Montageplatten` (23: VX Teilmontageplatten, AX Montageplatten & Befestigung), `VX_Seitenwaende_und_Bodenbleche` (31: VX Seitenwände, Bodenbleche & VX IT Bodenbleche), `VX_System_Chassis_und_Zubehoer` (36: VX System-Chassis, Trag-/Kombischienen & VX/VX IT Zubehör), `VX_Sockel_und_Blenden` (28: VX Sockel-Eckstücke 100/200 mm, Seiten- & Bürstenleisten-Blenden), `VX_Sockel_Edelstahl` (14: VX Edelstahl-Sockel-Eckstücke & Seitenblenden 1.4301 100/200 mm) |
| **Siemens** | [`Siemens_all.csv`](data-german/Mechanik/Siemens/Siemens_all.csv) | `ALPHA_SIMBOX_Schaltschraenke` (SIMBOX WP IP65 18–54 TE, ALPHA 400 Wandverteiler & ALPHA 630 Standschränke) |
| **Spelsberg** | [`Spelsberg_all.csv`](data-german/Mechanik/Spelsberg/Spelsberg_all.csv) | `Abox_i12_TK_Abzweigdosen` (i 12-L IP55, Abox 025–160 leer & mit Klemmen IP65, TK PC Polycarbonat-Leergehäuse IP66) |
| **Striebel & John** | [`Striebel_und_John_all.csv`](data-german/Mechanik/Striebel_und_John/Striebel_und_John_all.csv) | `TwinLine_ComfortLine_CombiLine` (34: TwinLine Schränke & Zubehör, ComfortLine Einspeise-/Zählerschränke & CombiLine-Module), `ComfortLine_A_B_CA_Schraenke` (21: ComfortLine A SK II, ComfortLine B SK I IP44 Zähler-/Wandschränke & Compact CA Schränke), `ComfortLine_Innenausbau_Zaehlerbereich` (17: BF eHZ/BKE-I & DF 3-Punkt Zählerfelder, FV Verteiler- & FM Multimediafelder, ZAA2/ZAE+/ZB5/ZB3/CZB215/CZE623 Zubehör), `ComfortLine_Compact_CA_CU_Kleinverteiler` (27: Compact CA Aufputz IP44 & CU Unterputz IP30 Klein- & Multimediaverteiler 36–216 PLE) |
| **WISKA** | [`WISKA_all.csv`](data-german/Mechanik/WISKA/WISKA_all.csv) | `COMBI_Kabelabzweigkaesten` (COMBI 108–1210 LG Kabelabzweigkästen IP66/IP67) |

#### `data-german/Messgeraete_Pruefeinrichtungen/` (226 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Adolf Thies GmbH & Co. KG** | [`Adolf_Thies_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Adolf_Thies/Adolf_Thies_all.csv) | `Wetterstationen_und_Sensoren` (10: WSC11 Kompakt-Wetterstationen RS485/Modbus RTU, Clima Sensor US Ultraschall-Stationen, Windgeber compact & opto-elektronische Niederschlagssensoren) |
| **Balluff** | [`Balluff_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Balluff/Balluff_all.csv) | `Balluff_Induktive_Sensoren` (BES induktive Sensoren M8/M12/M18, bündig & nicht bündig, Sn 1,5–20 mm, PNP/NPN Schließer/Öffner, M8/M12-Steckverbinder oder Kabel) |
| **Bürkert GmbH & Co. KG** | [`Buerkert_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Buerkert/Buerkert_all.csv) | `Durchflussmesser_8025_8030_8045` (6: Typ 8025/8030 Flügelrad-Durchflussmessgeräte/-sensoren & Typ 8045 magnetisch-induktive Durchflussmesser) |
| **Eltako** | [`Eltako_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Eltako/Eltako_all.csv) | `Eltako_Stromzaehler` (WSZ15D 32/65 A, DSZ15D/DE/DM 80 A, DSZ15WD 5 A, Baureihe 16 WSZ16D/DE/DZ/DZE 63 A, DSZ16D/DE/DZ/DZE 100 A, DSZ16WD 5 A Modbus RTU/S0 & ZGW16WL-IP Gateway) |
| **EMU Electronic** | [`EMU_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/EMU/EMU_all.csv) | `EMU_EMCT_Stromwandler` (EMCT 31 100/250/400/5 A Aufsteck-Stromwandler) |
| **ifm electronic** | [`ifm_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/ifm/ifm_all.csv) | `ifm_Sensoren_IOLink` (IFS204/IGS204, PN7094/PN2094, TN2511, SM6000/SM8000, LK8122, O5D100, AL1100) |
| **Janitza** | [`Janitza_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Janitza/Janitza_all.csv) | `Janitza_Stromwandler` (ASK/CTB Aufsteck- & KUW1/2/4 Kabelumbau-Stromwandler 100–600/5 A), `Janitza_UMG_Energiezaehler` (UMG 103-CBM, UMG 604E-PRO, UMG 96RM-E, UMG 96-PA/-MID+, UMG 96-PQ-L & UMG 801) |
| **JUMO** | [`JUMO_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/JUMO/JUMO_all.csv) | `JUMO_Sensoren` (7: Pt100/Pt1000 Widerstandsthermometer 902020/902150/902190/902006, dTRANS T100 & MIDAS/dTRANS p30 Druckmessumformer), `JUMO_Regler_und_Auswertegeraete` (13: dTRON 316, diraTRON 132/116/108, iTRON 32, quantrol, DICON touch, safetyM STB/STW & dTRANS T05/T07/pH 02/CR 02 Messumformer) |
| **NZR** | [`NZR_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/NZR/NZR_all.csv) | `NZR_ENZR_Stromwandler` (ENZR 3010 MessEV geeicht 100/250/400/5 A Aufsteck-Stromwandler) |
| **Endress+Hauser** | [`Endress_Hauser_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Endress_Hauser/Endress_Hauser_all.csv) | `Druck_Fuellstand_Cerabar_Micropilot` (Cerabar PMC21/PMP21/PMC51B/PMP51B Druck, Deltapilot FMB50, Waterpilot FMX21, Micropilot FMR10/10B/20/60B/62B Radar), `Analyse_Sauerstoff_NH4_Liquiline` (Oxymax COS61D/51D/81E O2, ISEmax CAS40D & CA80AM NH4+, Liquiline CM442/444/448/442R/444R/CM82 Controller) |
| **Oppermann Regelgeräte** | [`Oppermann_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Oppermann/Oppermann_all.csv) | `Oppermann_HLK_Sensoren_KRM` (PT1000 Kanal-/Anlege-/Außenfühler & KRM-X Kanalrauchmelder) |
| **Pepperl+Fuchs** | [`Pepperl_Fuchs_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Pepperl_Fuchs/Pepperl_Fuchs_all.csv) | `Pepperl_Fuchs_Sensoren_K-System` (NBB/NBN Induktiv, UC500 Ultraschall, KFD2 Ex-i-Trennbarrieren) |
| **Siemens** | [`Siemens_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Siemens/Siemens_all.csv) | `SENTRON_PAC_Multifunktionsmessgeraete` (27: SENTRON PAC2200, PAC3120, PAC3220, PAC4200/PAC4220 Multifunktionsmessgeräte & 7KM9300 Kommunikationsmodule) |
| **Socomec** | [`Socomec_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Socomec/Socomec_all.csv) | `Energiezaehler_DIRIS` (23: DIRIS Multifunktionsmessgeräte & Energiemessgeräte) |
| **VEGA** | [`VEGA_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/VEGA/VEGA_all.csv) | `VEGA_Fuellstand_Druck` (VEGAPULS C 11–23, VEGABAR 28/38, VEGAPOINT 21, VEGASWING 51, VEGAMET 841, VEGAWELL 52, VEGABOX 03) |
| **Wago** | [`Wago_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Wago/Wago_all.csv) | `WAGO_855_Stromwandler` (Serie 855-305/301 Aufsteck- & 855-4001 Kabelumbau-Stromwandler 100–600 A), `WAGO_879_Energiezaehler` (Serie 879-3000/3020/3040/3001/3021 MID/METAS Direkt- & Wandler-Energiezähler Modbus/M-Bus), `Energiemesstechnik` (3) |
| **Xylem WTW** | [`Xylem_WTW_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Xylem_WTW/Xylem_WTW_all.csv) | `IQ_Sensor_Net_Analyser` (25: MIQ/TC 2020 3G, DIQ/S 282 & 284 Messumformer, Alyza IQ NH4/PO4 Analysatoren, FDO 700/701 O2, VARiON Plus 700 NH4/NO3 & ViSolid 700 Trübungssensoren) |
| **ZIEHL** | [`Ziehl_all.csv`](data-german/Messgeraete_Pruefeinrichtungen/Ziehl/Ziehl_all.csv) | `Ziehl_STWA_Stromwandler` (STWA1/1H/1AH/2AH Stromwandler) |

#### `data-german/Spannungsquelle_und_Generator/` (248 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-german/Spannungsquelle_und_Generator/Allen_Bradley/Allen_Bradley_all.csv) | `Netzteile_1606` (2: 1606-XLE/XLP Hutschienen-Netzteile 24 V DC) |
| **APC** | [`APC_all.csv`](data-german/Spannungsquelle_und_Generator/APC/APC_all.csv) | `Smart_UPS_und_Back_UPS` (24: Smart-UPS, Back-UPS, Back-UPS Pro & externe Batteriesätze) |
| **J. Schneider Elektrotechnik** | [`J_Schneider_all.csv`](data-german/Spannungsquelle_und_Generator/J_Schneider/J_Schneider_all.csv) | `UNOTEC_und_TRETEC_Netzteile` (7: UNOTEC 1-phasig 5–20 A & TRETEC 3-phasig 6–48 A 24 V DC Netzteile), `AKKUTEC_und_C-TEC_DC_USV` (14: AKKUTEC 3–40 A Batterie-DC-USV & C-TEC Ultrakondensator-DC-USV), `NBBH_Batteriemodule` (9: NBBH 24 V DC Blei-AGM-Batteriemodule 1,2–100 Ah) |
| **MEAN WELL** | [`MEAN_WELL_all.csv`](data-german/Spannungsquelle_und_Generator/MEAN_WELL/MEAN_WELL_all.csv) | `HDR_NDR_SDR_Netzteile` (HDR-15–150, NDR-120–480 & SDR-240/480 Hutschienen-Netzteile 24 V DC), `MDR_EDR_TDR_DUPS_Netzteile` (12: MDR-20–100, EDR-75–150, TDR-240/480/960 3-phasig & DUPS20/40 DC-USV-Module) |
| **Murrelektronik** | [`Murrelektronik_all.csv`](data-german/Spannungsquelle_und_Generator/Murrelektronik/Murrelektronik_all.csv) | `Emparro_Netzteile` (Emparro 1-phasig 5–20 A & 3-phasig 10–40 A, 24 V DC) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-german/Spannungsquelle_und_Generator/Phoenix_Contact/Phoenix_Contact_all.csv) | `QUINT4_TRIO_Netzteile` (QUINT4-PS 1AC/3AC 2,5–40 A & TRIO-PS-2G 3–20 A, 24 V DC), `QUINT_TRIO_USV_Batterien` (QUINT4-UPS 5–40 A / 500 VA, TRIO-UPS-2G & UPS-BAT Blei-AGM / LiFePO4 Batteriemodule) |
| **PULS** | [`PULS_all.csv`](data-german/Spannungsquelle_und_Generator/PULS/PULS_all.csv) | `DIMENSION_Netzteile` (CS5/CS10, CP5/CP10/CP20, QS10/QS20, QT20/QT40, 24 V DC) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-german/Spannungsquelle_und_Generator/Schneider_Electric/Schneider_Electric_all.csv) | `Modicon_ABL8_Netzteile` (Modicon ABL8 Universal `ABL8RPS24050` 100–500 V AC → 24 V DC 5 A 120 W) |
| **Siemens** | [`Siemens_all.csv`](data-german/Spannungsquelle_und_Generator/Siemens/Siemens_all.csv) | `SITOP_PSU6200_Netzteile` (SITOP PSU6200 1-phasig 1,3–20 A & 3-phasig 20–40 A, 24 V DC), `SITOP_LOGO_Power_UPS1600` (4AC2402 REG, LOGO!Power 1,3–4 A, SITOP PSU8200/8600, UPS1600 10/20 A & UPS1100/BAT1600 Batteriemodule) |
| **TDK-Lambda** | [`TDK_Lambda_all.csv`](data-german/Spannungsquelle_und_Generator/TDK_Lambda/TDK_Lambda_all.csv) | `DRB_DRL_DRF_DSP_Netzteile` (19: DRB 15–960 W 1~/3~, DRL 30–100 W Low Profile, DRF 120–960 W High Efficiency & DSP 30–100 W REG Hutschienen-Netzteile 24 V DC) |
| **Wago** | [`Wago_all.csv`](data-german/Spannungsquelle_und_Generator/Wago/Wago_all.csv) | `Pro2_Eco2_Netzteile` (Pro 2 1AC/3AC 5–40 A & Eco 2 1,25–20 A, 24 V DC), `Stromversorgungen` (51) |
| **Weidmüller** | [`Weidmueller_all.csv`](data-german/Spannungsquelle_und_Generator/Weidmueller/Weidmueller_all.csv) | `PROtop_PROeco_Netzteile` (PRO TOP1/TOP3 5–40 A & PRO ECO 3–20 A, 24 V DC) |

#### `data-german/Photovoltaik/` (80 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **BYD** | [`BYD_all.csv`](data-german/Photovoltaik/BYD/BYD_all.csv) | `Battery_Box_Premium_HVS_HVM` (HVS 5,1–12,8 kWh & HVM 11,0–22,1 kWh Hochvolt-Speicher & Module) |
| **Fronius** | [`Fronius_all.csv`](data-german/Photovoltaik/Fronius/Fronius_all.csv) | `Symo_GEN24_Wechselrichter` (Symo GEN24 3.0–5.0 & GEN24 6.0–10.0 Plus Hybrid-Wechselrichter), `Fronius_Verto_Wechselrichter` (Verto 25.0–33.3 & Verto 15.0–33.3 Plus Hybrid-Wechselrichter SPD 1+2), `Fronius_Smart_Meter` (Smart Meter IP, TS 65A-3, TS 5kA-3, TS 100A-1) |
| **GoodWe** | [`GoodWe_all.csv`](data-german/Photovoltaik/GoodWe/GoodWe_all.csv) | `Hybrid_Wechselrichter_ET` (GW10K-ET Plus+ 10 kW 3-phasiger Hybrid-Wechselrichter) |
| **Huawei** | [`Huawei_all.csv`](data-german/Photovoltaik/Huawei/Huawei_all.csv) | `SUN2000_LUNA2000` (SUN2000-M1/MB0/M3 Wechselrichter 6–30 kW & LUNA2000-S0/S1 Batteriespeicher), `Huawei_Smart_Power_Sensor_EMMA` (DTSU666-H 100A/250A, DDSU666-H & EMMA-A02) |
| **KOSTAL** | [`KOSTAL_all.csv`](data-german/Photovoltaik/KOSTAL/KOSTAL_all.csv) | `PLENTICORE_PIKO_Wechselrichter` (PLENTICORE G3 S/M/L Hybrid & PIKO CI 30/50/100 Gewerbe-Wechselrichter) |
| **my-PV GmbH** | [`my-PV_all.csv`](data-german/Photovoltaik/my-PV/my-PV_all.csv) | `AC-THOR_ELWA_PV_Waerme` (10: AC-THOR / AC-THOR 9s / SOL-THOR PV Power-Manager, AC/DC ELWA & HEA-THOR Heizstäbe, WiFi Meter & Heizkörper) |
| **SMA** | [`SMA_all.csv`](data-german/Photovoltaik/SMA/SMA_all.csv) | `Sunny_Tripower_Home_Storage` (Sunny Tripower Smart Energy 5–10 kW, Tripower X 12–25 kW & SMA Home Storage), `SMA_Home_Manager_Energy_Meter` (Sunny Home Manager 2.0 `HM-20` & Energy Meter `EMETER-20`) |
| **Sungrow** | [`Sungrow_all.csv`](data-german/Photovoltaik/Sungrow/Sungrow_all.csv) | `Hybrid_Wechselrichter_SH_und_SBR_Batterien` (6: SH6.0RT/SH8.0RT/SH10RT Hybrid-Wechselrichter & SBR096/SBR128/SBR160 Hochvolt-LFP-Batteriespeicher) |

#### `data-german/Relais_Schuetze/` (636 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-german/Relais_Schuetze/ABB/ABB_all.csv) | `ABB_Relais_Zeitrelais` (`E290`, `CT-MFS`/`CT-ERD`, `CR-M`/`CR-P`), `Schuetze_AF` (AF09–AF65, 4–30 kW AC-3), `Schuetze_AF80_AF116_B6` (25: AF80/AF96/AF116 Leistungsschütze & B6/BC6 Mini-Schütze), `Installationsschuetze_ESB` (ESB20–ESB63 REG), `Ueberlast_und_Thermistorrelais_TF42_CM-MSS` (28: TF42 thermische Überlastrelais & CM-MSS Thermistor-Motorschutzrelais) |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-german/Relais_Schuetze/Allen_Bradley/Allen_Bradley_all.csv) | `Schuetze_100C_Sicherheitsrelais_440R` (13: 100-C Leistungsschütze & 440R Guardmaster Sicherheitsrelais) |
| **Doepke** | [`Doepke_all.csv`](data-german/Relais_Schuetze/Doepke/Doepke_all.csv) | `Schuetze_HS` (HS 25-20 / HS25-40 25 A & HS63-40 63 A mit 230 V AC; HS 2-024AC/25-40 & HS 3-024AC/63-40 mit 24 V AC Spule) |
| **Dold** | [`Dold_all.csv`](data-german/Relais_Schuetze/Dold/Dold_all.csv) | `Sicherheitsrelais_LG_BN_BG` (16: LG5925, BN5983 & BG5925 Not-Aus-Module), `Ueberwachungsrelais_BA_IK_MK` (23: BA9053, IK9170 & MK9163 Strom- & Spannungsüberwachungsrelais) |
| **Eaton** | [`Eaton_all.csv`](data-german/Relais_Schuetze/Eaton/Eaton_all.csv) | `Eaton_Relais_Zeitrelais` (`Z-S`, `Z-R`, `TLE`, `ETR2`/`ETR4`), `Schuetze_DILM` (DILM7–DILM65, 3–30 kW AC-3, 230 V AC & 24 V DC, Schraub & Push-in), `Ueberlast_und_Thermistorrelais_ZB_EMT6` (22: ZB12/ZB32 thermische Überlastrelais & EMT6 Thermistorrelais) |
| **Eltako** | [`Eltako_all.csv`](data-german/Relais_Schuetze/Eltako/Eltako_all.csv) | `Eltako_Reiheneinbau_Relais` (`ES12` Stromstoßschalter, `TLZ12` Treppenlicht, `MFZ12` Multifunktions-Zeitrelais, `ER12` Schaltrelais), `Smart_Home_Baureihe14_und_61` (8: Baureihe 14 FAM14/FSR14/FSB14/FUD14/FGW14-USB & Baureihe 61 FSR61NP/FT55 EnOcean Smart Home) |
| **Finder** | [`Finder_all.csv`](data-german/Relais_Schuetze/Finder/Finder_all.csv) | `Finder_Relais_Zeitrelais` (Serie `20`/`26` Stromstoß, `14` Treppenlicht, `80` Zeitrelais, `22` Installationsrelais, `38`/`48`/`58` Koppelrelais, `40`/`55` Steck-/Industrierelais) |
| **Hager** | [`Hager_all.csv`](data-german/Relais_Schuetze/Hager/Hager_all.csv) | `Installationsschuetze_Relais_Zeitschaltuhren` (17: ESC Installationsschütze 25–63 A, EPN Stromstoßschalter, EG/EE/EH digitale & analoge Zeitschaltuhren, EMN001 Treppenlicht- & EZN001 Multifunktions-Zeitrelais) |
| **Legrand** | [`Legrand_all.csv`](data-german/Relais_Schuetze/Legrand/Legrand_all.csv) | `Installationsschuetze_CX3` (CX³ 25 A 2S / 4S REG mit & ohne Handschalter) |
| **Omron** | [`Omron_all.csv`](data-german/Relais_Schuetze/Omron/Omron_all.csv) | `Sicherheitsrelais_G9SE` (G9SE-221-T05 DC24 24 V DC Sicherheitsrelais mit 5 s Ausschaltverzögerung) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-german/Relais_Schuetze/Phoenix_Contact/Phoenix_Contact_all.csv) | `RIFLINE_Koppelrelais` (2 Wechsler & 4 Wechsler, 24 V DC & 230 V AC, mit & ohne Handbedienung/Prüftaste), `PLC_INTERFACE_Koppelrelais` (22: PLC-RSC & PLC-RPT Koppelrelais 24–230 V) |
| **Pilz** | [`Pilz_all.csv`](data-german/Relais_Schuetze/Pilz/Pilz_all.csv) | `Sicherheitsrelais_PNOZ` (PNOZ s3/s4/s4.1/s4 C/s6 C 24 V DC & 48–240 V AC/DC, PNOZ X2.1 24 V AC/DC, PNOZ ms2p Erweiterungsmodul; Baubreite 17,5/22,5 mm) |
| **Schmersal** | [`Schmersal_all.csv`](data-german/Relais_Schuetze/Schmersal/Schmersal_all.csv) | `Sicherheitsrelais_SRB` (24: SRB Sicherheitsrelaisbausteine) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-german/Relais_Schuetze/Schneider_Electric/Schneider_Electric_all.csv) | `Schneider_Relais_Zeitrelais` (`Acti9 iTL`, `Zelio RE17/RE22`, `Harmony RXM`), `Schuetze_TeSys_Deca_LC1D` (LC1D09–LC1D65A, 4–30 kW AC-3), `Installationsschuetze_Acti9_iCT` (25/40/63 A REG) |
| **Shelly** | [`Shelly_all.csv`](data-german/Relais_Schuetze/Shelly/Shelly_all.csv) | `Shelly_WLAN_Aktoren` (38 WLAN-Geräte: Shelly 1 / 1PM / 1L / 2L / 2PM / Plus 1 / Plus 1PM / Plus 2PM Schaltaktoren, Dimmer / Dimmer 2 / DALI Dimmer / 0-10V-Dimmer, Shutter, RGBW2 & Plus RGBW PM, EM / EM Mini / PM Mini Energiezähler, i4 & Plus i4 Eingangsmodule; Gen3/Gen4/Mini/Plus-Varianten) |
| **Siemens** | [`Siemens_all.csv`](data-german/Relais_Schuetze/Siemens/Siemens_all.csv) | `Siemens_5TT4_3RP25_Relais` (`5TT4`, `7LF45`, `3RP25`), `Schuetze_3RT2` (SIRIUS 3RT2 S00/S0/S2, 3–30 kW AC-3, Schraub & Federzug), `Stern_Dreieck_3RA24` (SIRIUS 3RA24 Stern-Dreieck-Kombinationen 5,5–90 kW, 3RA29 Bausätze & 3RA2816 Funktionsmodul), `Installationsschuetze_5TT5` (20–63 A REG), `Ueberlast_und_Thermistorrelais_3RU21_3RN20` (28: SIRIUS 3RU21 thermische Überlastrelais & 3RN20 Thermistor-Motorschutzrelais) |
| **Theben** | [`Theben_all.csv`](data-german/Relais_Schuetze/Theben/Theben_all.csv) | `Theben_Zeitschaltuhren_ELPA` (`ELPA 6`/`ELPA 8` Treppenlicht, `TR 610`/`612 top3` & `SELEKTA 170 top3` Digital-/Astro-Zeitschaltuhren) |
| **Wago** | [`Wago_all.csv`](data-german/Relais_Schuetze/Wago/Wago_all.csv) | `WAGO_788_858_Koppelrelais` (Serie 788 2 Wechsler & Serie 858 4 Wechsler, 24 V & 230 V, mit & ohne Handbedienung), `Relais_und_Optokopplermodule` (70) |
| **Weidmüller** | [`Weidmueller_all.csv`](data-german/Relais_Schuetze/Weidmueller/Weidmueller_all.csv) | `TERMSERIES_und_D_SERIES_Koppelrelais` (24: TERMSERIES TRS/TRP & D-SERIES DRI/DRM Koppelrelais & Haltebügel) |
| **Xylem Flygt** | [`Xylem_Flygt_all.csv`](data-german/Relais_Schuetze/Xylem_Flygt/Xylem_Flygt_all.csv) | `MiniCAS_II_Ueberwachungsrelais` (4: MiniCAS II Überwachungsrelais 24 V AC/DC, 120 V AC, 230 V AC & 11-poliger Hutschienensockel) |
| **ZIEHL** | [`Ziehl_all.csv`](data-german/Relais_Schuetze/Ziehl/Ziehl_all.csv) | `Thermistor_und_Temperaturrelais_MS220_TR` (6: MS220/MSF220 Thermistor- & TR Temperaturüberwachungsrelais) |

#### `data-german/Schutzeinrichtungen/` (1.680 Artikel)
| Hersteller | Gesamtdatei | Einzelserien |
| :--- | :--- | :--- |
| **ABB** | [`ABB_all.csv`](data-german/Schutzeinrichtungen/ABB/ABB_all.csv) | `LS-Schalter_S200` (S201/S203, 6 kA), `FI_FILS_F200_DS201` (F202/F204 Typ A 30/300 mA & DS201 FI/LS), `Motorschutzschalter_MS132` (MS132-0.63 bis MS132-32), `Motorschutzschalter_MS116_MS165` (20: MS116 bis 32 A & MS165 bis 80 A), `SLS-Schalter_S751` (S751/3 40 mm Sammelschiene & S751/3DR Hutschiene, E25–E63), `Hauptschalter_Leistungsschalter_SD200_E200_Tmax` (SD200/E200 REG 32–125 A & Tmax XT 100–250 A), `Hauptschalter_Lasttrennschalter_OT` (16: OT16F3–OT250E03 3-polige Lasttrenn- & Umschalter), `Lastumschalter_OT` (OT16F4C–OT125F4C 4-polige Hand-Lastumschalter), `D02_Neozed_Lasttrennschalter` (ILTS-E3D0 / ILTS-E3+N), `Sicherungen_E90_XLP_OFAF` (28: E 91/E 93 Sicherungshalter, XLP00/XLP1 NH-Lasttrennschalter & OFAF000/OFAF00 NH-Sicherungseinsätze) |
| **AEG** | [`AEG_all.csv`](data-german/Schutzeinrichtungen/AEG/AEG_all.csv) | `ElfaPlus_LS_und_FP_FI_Schalter` (18: ElfaPlus 6/10/25 kA LS-Schalter & FP Typ A/B FI-Schalter) |
| **Allen-Bradley** | [`Allen_Bradley_all.csv`](data-german/Schutzeinrichtungen/Allen_Bradley/Allen_Bradley_all.csv) | `Motorschutzschalter_140M` (140M Motorschutzschalter) |
| **DEHN** | [`DEHN_all.csv`](data-german/Schutzeinrichtungen/DEHN/DEHN_all.csv) | `Ueberspannungsschutz_Typ1_2_3` (DEHNshield ZP / DSH, DEHNventil M/M2, DEHNguard M, DEHNrail M, DEHNflex M), `BLITZDUCTOR_MSR_Ueberspannungsschutz` (15: BLITZDUCTOR XT/XTU/Ex, BLITZDUCTORconnect & DEHNpatch MSR-Überspannungsschutz), `DEHNrapid_LSA_Ueberspannungsschutz` (10: DEHNrapid LSA DRL/DPL Steckmagazine, Schutzstecker, Erdungsrahmen & LSA-Leisten) |
| **Doepke** | [`Doepke_all.csv`](data-german/Schutzeinrichtungen/Doepke/Doepke_all.csv) | `FI_Schutzschalter_DFS` (DFS4 40/63 A & DFS2 25 A, Typ A/B/B+/F, 30–500 mA, 2-/4-polig), `Leitungsschutzschalter_DLS` (DLS 6i 10 kA, DLS 6HSL 6 kA & DLS 6hdc 250 V DC, B/C, 1–3-polig) |
| **Eaton** | [`Eaton_all.csv`](data-german/Schutzeinrichtungen/Eaton/Eaton_all.csv) | `LS-Schalter_PXL` (10 kA), `LS-Schalter_PL6` (6 kA), `Motorschutzschalter_PKZM` (PKZM0 Schraub & Push-in, PKZM4 bis 65 A), `FI-LS_PXK`, `FI-Schalter_PXF`, `D02_Neozed_Lasttrennschalter_Sicherungen` (Z-SLS/CEK, D01/D02 Einsätze & Passhülsen), `NH_Sicherungseinsaetze_Bussmann` (NH000–NH3 gG 16–630 A) |
| **ESKA** | [`Eska_all.csv`](data-german/Schutzeinrichtungen/Eska/Eska_all.csv) | `NH_Sicherungseinsaetze_gG_gS` (NH00C gS 16–125 A 690 V AC 100 kA, NH1C gG 25–160 A 500 V AC 120 kA, 78×52×21 mm), `NH_Sicherungseinsaetze_gPV_DC` (NH0 gPV 750 V DC & NH01 gPV 1000 V DC, 32–160 A, 20 kA, Größe 0) |
| **E-T-A** | [`E-T-A_all.csv`](data-german/Schutzeinrichtungen/E-T-A/E-T-A_all.csv) | `ESX10_REX12D_2210_Schutzschalter` (13: ESX10-TB & REX12D 24 V DC elektronische Schutzschalter & 2210 thermisch-magnetische Geräteschutzschalter) |
| **ETI** | [`ETI_all.csv`](data-german/Schutzeinrichtungen/ETI/ETI_all.csv) | `ETIMAT6_und_EFI_Schutzgeraete` (9: ETIMAT 6 6 kA LS-Schalter 1p/3p & EFI-P4/EFI-4 Typ A FI-Schalter) |
| **Finder** | [`Finder_all.csv`](data-german/Schutzeinrichtungen/Finder/Finder_all.csv) | `Ueberspannungsschutz_7P` (Serie 7P Typ 1+2, Typ 2 1p/3p TN-S/TT/TN-C & Typ 2+3 Ableiter) |
| **GEWISS** | [`GEWISS_all.csv`](data-german/Schutzeinrichtungen/GEWISS/GEWISS_all.csv) | `Leitungsschutzschalter_MT_MTC` (31: MT60/MTC60 6 kA & MT100 10 kA LS-Schalter), `FI_und_FILS_Schalter` (48: SD/IDP FI-Schalter, MDC60/MDC100 FI/LS & ReStart Autotest Pro), `Lasttrennschalter_90AM` (5: 90AM Lasttrennschalter 40–125 A & Fehlerstromrelais) |
| **Hager** | [`Hager_all.csv`](data-german/Schutzeinrichtungen/Hager/Hager_all.csv) | `LS-Schalter_MBS_MCS` (QuickConnect, 6 kA), `FI_FILS_CDS_CDA_ADS` (CDS/CDA/CFA Typ A 30/300 mA & ADS/ADA FI/LS), `FI_Schutzschalter_TypA_F_B_S` (19: CDA/CFA/CD Typ A 25–80 A, CDF Typ F, CDB/CFB Typ B & CPA selektiv Typ S 40–125 A FI-Schalter), `SLS-Schalter_HTS_HTN` (HTS 40 mm Sammelschiene & HTN Hutschiene, E25–E63), `Hauptschalter_Leistungsschalter_SBN_h3` (SH363N/SBN REG 32–125 A & h3 100–250 A), `Leistungsschalter_h3plus_h1600` (6: h3+ P250/P630, h1000 & h1600 Leistungsschalter 250–1600 A), `Lasttrennschalter_HAB_HAC_HAD_HA` (12: HAB/HAC/HAD/HA 3p/4p Lasttrennschalter 20–250 A), `NH_D02_Lasttrennschalter` (LT NH000–NH3, L71M/L73M & LD043/LD046 D02), `Ueberspannungsschutz_SPN_SPA` (6: SPN240D/415D/440D/440R Typ 2 & SPA701Z/801Z Typ 1+2+3 Überspannungsableiter) |
| **Heinrich Kopp GmbH** | [`Kopp_all.csv`](data-german/Schutzeinrichtungen/Kopp/Kopp_all.csv) | `PRCD_Personenschutzschalter` (4: PRCD-S & PRCD-K Personenschutzschalter 16 A 30 mA IP44/IP55) |
| **Legrand** | [`Legrand_all.csv`](data-german/Schutzeinrichtungen/Legrand/Legrand_all.csv) | `LS-Schalter_TX3` (TX3 6 kA & DX3 C63), `FI_FILS_DX3` (DX3-ID Typ A FI & DX3 FI/LS) |
| **Mersen** | [`Mersen_all.csv`](data-german/Schutzeinrichtungen/Mersen/Mersen_all.csv) | `Linocur_D02_Sicherungen` (Linocur 1p/3p 63 A D02 Lasttrennschalter, NEOZED D01/D02 gG 2–63 A & Passhülsen), `NH_Sicherungseinsaetze_gG` (NH000–NH3 gG 16–630 A) |
| **Phoenix Contact** | [`Phoenix_Contact_all.csv`](data-german/Schutzeinrichtungen/Phoenix_Contact/Phoenix_Contact_all.csv) | `Ueberspannungsschutz_SEC` (FLT-SEC-P Typ 1+2, VAL-SEC Typ 2 TN-S/TT/TN-C & PLT-SEC Typ 3 Ableiter mit FM), `TERMITRAB_PT-IQ_MSR_Ueberspannungsschutz` (19: TERMITRAB complete TTC-6P & PLUGTRAB PT-IQ MSR-Überspannungsschutz), `COMTRAB_LSA_Ueberspannungsschutz` (10: COMTRAB CTM / CT 10 LSA-PLUS Überspannungsschutz-Magazine, Stecker & Erdungsschienen), `CBM_CBMC_Elektronische_Schutzschalter` (CBMC E4 1–4 A/1–10 A & CBM E4/E8 0,5–10 A elektronische 24 V DC Schutzschalter) |
| **Rittal** | [`Rittal_all.csv`](data-german/Schutzeinrichtungen/Rittal/Rittal_all.csv) | `RiLine60_NH_Lasttrennschalter` (SV 9343.000–310 NH00–NH3 für 60 mm Sammelschiene & SV 9635.700 RiLine Compact NH000 125 A) |
| **Schneider Electric** | [`Schneider_Electric_all.csv`](data-german/Schutzeinrichtungen/Schneider_Electric/Schneider_Electric_all.csv) | `Acti9_LS_FI` (iC60N 1p/3p B10–C32 6 kA & iID 2p/4p 40 A 30 mA Typ A FI), `Motorschutzschalter_TeSys_GV2_GV3` (GV2ME05–GV2ME32 & GV3P40–GV3P65) |
| **Siemens** | [`Siemens_all.csv`](data-german/Schutzeinrichtungen/Siemens/Siemens_all.csv) | `LS-Schalter_5SY` (5SY4, 10 kA), `LS-Schalter_5SL` (5SL6, 6 kA), `FI_FILS_5SV3_5SU1` (5SV3 Typ A/F/B/B+ SIQUENCE 25–125 A 30/300 mA, 5SU1 & 5SV1 1TE Typ A/F FI/LS & 5ST3 Zubehör AS/FC/ST/UR/RCA), `Brandschutzschalter_AFDD_5SM6_5SV6` (5SM6 AFDD-Blöcke, 5SV6 AFDD/LS 1TE B6–C40, 5SV6 COM & Powercenter 1000/1100), `Motorschutzschalter_3RV2` (S00/S0/S2, Schraub & Federzug, bis 65 A), `SLS-Schalter_5SP3` (1p/3p E25–E63), `Hauptschalter_Leistungsschalter_5TL1_3VA1` (5TL1 REG 32–125 A & 3VA1/3VA2 Kompaktleistungsschalter 100–630 A), `Kompaktleistungsschalter_3VA_Zubehoer` (3VA9 Hilfs-/Meldeschalter AUX/LCS/TAS/SAS/EAS, Auslöser STL/UVR/UNI, Drehantriebe, Motorantriebe MO320, Rahmenklemmen, Abdeckungen & RCD510/520/820), `Netz_Not_Umschalter_3KC` (3KC0 manuell 16–630 A 3p/4p, 3KC3/3KC4 RTSE 40–630 A, 3KC6/3KC8 ATSE 40–630 A, 3KC9/8UD1/3KD9 Zubehör & 3KC ATC3100/6300/6500 Steuergeräte), `Lastumschalter_3LD2` (3LD2 Lastumschalter 25–250 A Front/Boden/Gehäuse & 3LD9 Zubehör), `MINIZED_NEOZED_5SG_Lasttrennschalter` (5SG76 D01, 5SG71 D02, 5SG72 60 mm Reiter-Lasttrennschalter, 5SG1/5SG5/5SG6 NEOZED-Sockel & 5TT3170 Überwachung), `NH_Lasttrennschalter_3NP1` (NH00–NH3 Montageplatte & 60 mm Sammelschiene), `NH_Sicherungseinsaetze_3NA3` (NH000–NH3 gG 16–630 A), `NEOZED_D01_D02_Sicherungen_Passhuelsen` (5SE2 D01–D03 gG 2–100 A & 5SH5 Passhülsen), `DIAZED_Sicherungen_Sockel` (5SF Sockel, 5SB/5SC DII–DIV gG 2–100 A & 5SH3 Passschrauben), `Zylindersicherungen_3NW` (3NW7 Halter & 3NW6 gG / 3NW8 aM Zylindersicherungen), `SITOP_PSE200U_SEL1200_SEL1400` (24 V DC 4-/8-kanalige elektronische Selektivitätsmodule) |
| **Socomec** | [`Socomec_all.csv`](data-german/Schutzeinrichtungen/Socomec/Socomec_all.csv) | `Lasttrenn_und_Umschalter_SIRCO_SIRCOVER` (28: SIRCO & SIRCOVER Lasttrennschalter & Lastumschalter 40–630 A) |
| **Wago** | [`Wago_all.csv`](data-german/Schutzeinrichtungen/Wago/Wago_all.csv) | `EPSITRON_787_Elektronische_Schutzschalter` (787-1662/1664/1668 2-/4-/8-kanalig & 787-2861 1-kanalig 24 V DC elektronische Schutzschalter), `Schutzgeraete_und_Elektronik` (3) |
| **Wöhner** | [`Woehner_all.csv`](data-german/Schutzeinrichtungen/Woehner/Woehner_all.csv) | `Sicherungshalter_Panel` (83: Halter für zylindrische Sicherungen 10x38 / 14x51 / Class J, 16–400 A, für DIN-Tragschiene inkl. LED-, Meldeschalter- & Halbleiterschutz-Varianten, D0-/D-Einbau-Sicherungssockel), `Sicherungshalter_Reiter_60Classic_30Compact` (33: Reiter-Sicherungshalter & -sockel 10x38 / Class CC / Class J, D0/D, 30–400 A), `Sicherungslasttrennschalter_CrossBoard` (10: Lasttrennschalter mit Sicherungen D01/D02, 10x38, Class CC und NH 000/00, 16–160 A), `NH_Sicherungs_Lasttrennleisten_185Power` (108: NH-Sicherungs-Lasttrennleisten 160–1000 A, NH-Sicherungsleisten 160–630 A, NH-Lasttrennschalter Leistenform Gr. 00–3, Doppel-NH 1250 A), `Lasttrennschalter_60Classic_30Compact` (84: D0-, Reiter- & NH-Sicherungs-Lasttrennschalter 25–1600 A für 30Compact, 60Classic und Aufbau), `NH_Sicherungs_Unterteile` (38: NH-Sicherungs-Unterteile 160–630 A für 185Power, 60Classic, 100Energy und Montageplatte) |
| **ZIEHL** | [`Ziehl_all.csv`](data-german/Schutzeinrichtungen/Ziehl/Ziehl_all.csv) | `Ziehl_NA_Schutz_PAVE` (UFR1001E Zentraler NA-Schutz VDE-AR-N 4105, EFR4001IP/4002IP PAV,E-Regler & ER6 Einbaurahmen) |

### Verwendung in QElectroTech

1. Gewünschte CSV-Datei über GitHub (**Raw → Ziel speichern unter…**) herunterladen.
2. In QElectroTech unter **Einstellungen → Allgemein → Sammlungen → Datei der Materialliste** auswählen (oder in eine bestehende Materialliste importieren).
3. Für die gemeinsame Material- und Kabelliste zusätzlich die Option **Materialliste für Kabeltypen verwenden** (Kategorie `Kabel`) aktivieren.
4. Bei Kabeln enthält das Feld **`Breite [mm]`** den ca.-Außendurchmesser in mm (bei Duplex-Kabeln `Breite [mm]` × `Höhe [mm]`) für Kabeleinführungs- und Verschraubungstabellen.

### Mitwirken

Neue Artikel oder Serien bitte immer in die jeweilige Einzeldatei unter `data-german/<Kategorie>/<Hersteller>/<Serie>.csv` eintragen und anschließend das Build-Skript ausführen, damit alle englischen (Standard) **und** optionalen deutschen Sammeldateien (`data-english/**`, `qet_material_list.csv`, `data-german/*_all.csv` und `qet_material_list_de.csv`) automatisch neu erzeugt und validiert werden:

```bash
python scripts/build_lists.py
```

Bitte nur sachliche, öffentlich zugängliche technische Daten eintragen – **keine** Produktbilder, **keine** Herstellerlogos, **keine** PDF-Datenblätter, **keine** kopierten Werbetexte und **keine** Einkaufspreise.

### Lizenz & Rechtlicher Hinweis

- **Daten (`*.csv`):** Lizenziert unter **CC0 1.0 Universal** (siehe [`LICENSE`](LICENSE)) – voll kompatibel mit QElectroTech (`GPL-2.0-or-later`).
- **Build-Skript (`scripts/build_lists.py`):** `GPL-2.0-or-later`.
- **Markenhinweis:** Dies ist ein unabhängiges Open-Source-Community-Projekt und steht in keiner Verbindung zu den genannten Herstellern. Alle genannten Marken-, Firmen- und Produktnamen sind Eigentum der jeweiligen Rechteinhaber und dienen ausschließlich der eindeutigen Identifikation realer Bauteile.
- **Haftungsausschluss:** Alle Angaben (Artikelnummern, Querschnitte, Aderfarben, Abmessungen, Außendurchmesser) erfolgen nach bestem Wissen, jedoch **ohne Gewähr**. Für verbindliche Elektroplanung, Auslegung, Sicherheit und Bestellung sind ausschließlich die jeweils aktuellen offiziellen Herstellerdatenblätter maßgeblich.

---

<a id="francais"></a>
## 🇫🇷 Français

Base de données ouverte et modulaire de matériel électrique et de câbles au format CSV natif **QElectroTech** (séparateur `;`, 2 lignes d'en-tête, incluant le nombre d'âmes, les couleurs normalisées DIN/VDE, les diamètres extérieurs des câbles dans `Largeur [mm]` / `width`, les colonnes `GTIN`, `Tension de bobine` (`coil_voltage`) et `Puissance` (`power_rating`), ainsi que la validation des chiffres de contrôle GTIN-8/12/13/14).

> **Téléchargement direct – base complète (163 514 articles, 160 fabricants) :**
> 👉 **Français (optionnel) :** [Télécharger `qet_material_list_fr.csv` (Raw)](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list_fr.csv) *(Clic droit → « Enregistrer le lien sous… »)*
> 👉 **Anglais (par défaut) :** [Télécharger `qet_material_list.csv` (Raw)](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list.csv)
> 👉 **Allemand (optionnel) :** [Télécharger `qet_material_list_de.csv` (Raw)](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list_de.csv)

### URLs du catalogue matériel en ligne (QElectroTech)

Cette base de données est disponible en **anglais**, **allemand** et **français** (les contributions de la communauté pour d'autres langues sont les bienvenues).

Dans la fenêtre **Catalogue matériel en ligne** de QElectroTech, cliquez sur l'icône des paramètres en haut à droite, saisissez l'une des adresses **URL de source de données (`index.json`)** ci-dessous, puis cliquez sur **Appliquer** :

| Édition | URL de source de données (`index.json`) |
| :--- | :--- |
| **Français** – en-têtes, catégories, unités et fonctions en français (descriptions en anglais) | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index_fr.json` |
| **Anglais (par défaut)** | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index.json` |
| **Allemand (Deutsch)** | `https://raw.githubusercontent.com/itseogo/qet-material-database/main/index_de.json` |

Les trois manifestes donnent accès à l'onglet **Fabricants** (tous les **160 fabricants** téléchargeables individuellement avec vérification SHA-256 via `manufacturers_fr/*.csv`) ainsi qu'à l'onglet de recherche **Articles (Référence / GTIN)**. Vous pouvez revenir à l'édition anglaise par défaut à tout moment via **Réinitialiser**.

> [!NOTE]
> **Avertissement (base communautaire) :** Ce projet est une base de données communautaire indépendante et n'est **ni** affilié, **ni** approuvé, **ni** fourni officiellement par les fabricants cités. Toutes les marques, dénominations sociales et références produits appartiennent à leurs propriétaires respectifs et servent uniquement à l'identification des composants. Vérifiez toujours les caractéristiques techniques sur les fiches officielles des fabricants avant utilisation.

### Utilisation dans QElectroTech

1. Ouvrez le **Catalogue matériel en ligne** dans QElectroTech avec `index_fr.json` (recommandé), ou téléchargez [`qet_material_list_fr.csv`](https://raw.githubusercontent.com/itseogo/qet-material-database/main/qet_material_list_fr.csv) directement.
2. Dans QElectroTech, sélectionnez le fichier sous **Configuration → Général → Collections → Fichier de la liste de matériel** (ou importez-le dans une liste existante).
3. Pour partager la même base avec les types de câbles, activez l'option **Utiliser la liste de matériel pour les types de câbles**.

### Contribuer

Ajoutez les nouveaux articles ou séries dans le fichier source unique sous `data-german/<Catégorie>/<Fabricant>/<Série>.csv`, puis lancez le script de génération pour produire et valider automatiquement les trois éditions (EN, DE et FR) :

```bash
python scripts/build_lists.py
```

Merci de ne soumettre que des données techniques factuelles et publiques — **aucune** photo produit, **aucun** logo de fabricant, **aucune** fiche PDF, **aucun** texte marketing copié et **aucun** prix d'achat.

### Licence & Mentions

- **Données (`*.csv`) :** Licence **CC0 1.0 Universal** (voir [`LICENSE`](LICENSE)) — entièrement compatible avec QElectroTech (`GPL-2.0-or-later`).
- **Script de génération (`scripts/build_lists.py`) :** `GPL-2.0-or-later`.
- **Aucune garantie :** Toutes les caractéristiques techniques sont fournies **sans garantie**. Seules les fiches techniques officielles des fabricants font foi pour la conception, la sécurité et la commande.
