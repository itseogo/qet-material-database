#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""
Collect remaining untranslated German words from qet_material_list.csv and
translate them into scripts/i18n_en_extra.json without using AI tokens.

Run after updating data-german/ and building once:
    python scripts/translate_missing_en.py
    python scripts/build_lists.py
"""

from collections import Counter
import json
from pathlib import Path
import re
import sys
import time
import urllib.parse
import urllib.request

from i18n_en import DESC_REPLACEMENTS

REPO_ROOT = Path(__file__).resolve().parent.parent
EN_CSV = REPO_ROOT / "qet_material_list.csv"
INDEX_JSON = REPO_ROOT / "index.json"
EXTRA_JSON = Path(__file__).resolve().parent / "i18n_en_extra.json"

UMLAUT_RE = re.compile(r"[äöüÄÖÜß]")
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß]{3,}")

# Non-umlaut German technical word suffixes / roots (matched case-insensitively on words >= 5 chars)
GERMAN_TECH_RE = re.compile(
    r"(?:schalter|klemme|klemmen|stecker|steckdose|steckdosen|leitung|leitungen|kabel|"
    r"kanal|platte|platten|schiene|schienen|kasten|halter|winkel|blende|kappe|kappen|"
    r"muffe|schelle|schellen|sockel|einsatz|kontakt|kontakte|relais|melder|leuchte|leuchten|"
    r"lampe|strahler|antrieb|taster|regler|wandler|trafo|netzteil|netzteile|leiste|leisten|"
    r"teil|teile|satz|rohr|schlauch|draht|ader|adern|polig|phasig|reihig|fach|spannung|"
    r"strom|leistung|schutz|sicherung|trenner|abzweig|durchgang|anschluss|einbau|aufbau|"
    r"unterputz|aufputz|montage|befestigung|verbindung|abdeckung|verriegelung|beleuchtung|"
    r"steuerung|messung|hilfs|haupt|zwischen|quer|flach|innen|oben|unten|links|rechts|"
    r"schwarz|grau|blau|gelb|braun|silber|kunststoff|stahl|kupfer|messing|glas|gummi|"
    r"verzinkt|lackiert|isoliert|geschirmt|offen|geschlossen|drehbar|klappbar|steckbar|"
    r"schraub|feder|ung|heit|keit|schaft|deckel|boden|wand|schrank|verteiler|rahmen|"
    r"sammel|erdung|potential|kupplung|buchse|stift|blech|profil|winkel|dichtung|blende|"
    r"front|haube|sockel|modul|block|element|anzeige|leucht|blink|ton|hupe|summer|"
    r"hebel|dreh|druck|zug|kipp|wipp|schiebe|notaus|notschalt|pilz|kalotte|linse|"
    r"beschriftung|markierung|schild|etikett|trenn|stiftsammelschiene|phasenschiene)$",
    re.I,
)

# Words never to translate (brands, standards, proper nouns, international terms)
SKIP_WORDS = {
    "weidmüller", "wöhner", "bürkert", "kübler", "schüco", "bürkle", "küpper",
    "müller", "köhler", "röhr", "jäger", "telegärtner", "klöckner", "schröder",
    "böhler", "götze", "löffelhardt", "rösler", "vögele", "stiebel", "moeller",
    "hager", "busch", "jung", "gira", "berker", "merten", "siemens", "schneider",
    "legrand", "wago", "eaton", "rittal", "phoenix", "omron", "lapp", "helukabel",
    "fronius", "kostal", "keba", "mennekes", "walther", "bals", "spelsberg",
    "hensel", "dehn", "bettermann", "cimco", "knipex", "klauke", "rutenbeck",
    "metz", "corning", "draka", "siedle", "ritto", "mobotix", "theben", "finder",
    "eltako", "doepke", "eska", "mersen", "bender", "janitza", "ziehl", "pilz",
    "schmersal", "sick", "balluff", "pepperl", "fuchs", "turck", "leuze",
    "beckhoff", "westermo", "moxa", "hirschmann", "ubiquiti", "mikrotik",
    "teltonika", "lucom", "intesis", "puls", "murrelektronik", "wieland",
    "mayr", "stego", "pfannenberg", "werma", "auer", "trilux", "ledvance",
    "philips", "siteco", "schuch", "steinel", "esylux", "bega", "maico",
    "vaillant", "bosch", "viessmann", "danfoss", "allen", "bradley", "panasonic",
    "mitsubishi", "socomec", "lovato", "chint", "noark", "gewiss", "vimar",
    "bticino", "niko", "albrecht", "sirius", "simatic", "sentron", "sinamics",
    "sinumerik", "scalance", "tesys", "modicon", "acti", "prisma", "compact",
    "masterpact", "harmon", "harmony", "zelio", "altivar", "vario", "kaedra",
    "mureva", "odace", "unica", "ovalis", "asfora", "sedna", "d-line",
    "profibus", "profinet", "modbus", "ethercat", "ethernet", "canopen",
    "bacnet", "knx", "dali", "enoc", "enocean", "zigbee", "matter", "wlan",
    "bluetooth", "lora", "lorawan", "rs485", "rs232", "shdsl", "umts", "lte",
    # Common English words that accidentally match a suffix (e.g. -ung, -bar, -ring, -set)
    "mounting", "housing", "locking", "switching", "relay", "contact", "contacts",
    "terminal", "terminals", "connector", "cable", "cables", "wire", "wires",
    "module", "modules", "block", "blocks", "frame", "cover", "plate", "rail",
    "busbar", "switch", "switches", "button", "sensor", "meter", "power",
    "supply", "voltage", "current", "control", "circuit", "breaker", "fuse",
    "socket", "plug", "plugs", "adapter", "holder", "bracket", "clip", "clamp",
    "gland", "seal", "gasket", "ring", "strip", "bar", "rod", "tube", "pipe",
    "hose", "box", "enclosure", "cabinet", "panel", "door", "wall", "floor",
    "base", "top", "side", "front", "rear", "back", "left", "right", "inner",
    "outer", "upper", "lower", "short", "long", "wide", "deep", "high", "low",
    "small", "large", "mini", "micro", "black", "grey", "gray", "blue", "red",
    "green", "yellow", "white", "brown", "orange", "silver", "gold", "metal",
    "plastic", "steel", "copper", "brass", "glass", "rubber", "silicone",
    "spring", "screw", "push", "pull", "rotary", "toggle", "rocker", "key",
    "knob", "handle", "lever", "actuator", "operator", "drive", "motor",
    "starter", "contactor", "overload", "surge", "arrestor", "arrester",
    "filter", "fan", "heater", "thermostat", "lamp", "light", "beacon",
    "sounder", "buzzer", "siren", "horn", "alarm", "signal", "indicator",
    "display", "touch", "screen", "router", "gateway", "bridge", "coupler",
    "repeater", "extender", "converter", "inverter", "transformer", "choke",
    "coil", "core", "shield", "shielded", "insulated", "galvanized", "painted",
    "open", "closed", "fixed", "movable", "hinged", "pluggable", "modular",
    "universal", "standard", "industrial", "compact", "electronic", "digital",
    "analog", "analogue", "safety", "emergency", "auxiliary", "main", "spare",
    "replacement", "accessory", "accessories", "kit", "set", "pack", "piece",
    "unit", "device", "system", "series", "type", "size", "class", "grade",
    "version", "model", "part", "number", "label", "marker", "tag", "legend",
    "test", "testing", "measuring", "monitoring", "protection", "protective",
    "distribution", "board", "element", "component", "assembly", "combination",
    "direct", "indirect", "remote", "local", "manual", "automatic", "auto",
    "flush", "surface", "recessed", "built", "inline", "through", "feed",
    "end", "middle", "center", "centre", "corner", "angle", "straight",
    "angled", "flat", "round", "square", "rectangular", "single", "double",
    "triple", "quad", "multi", "dual", "twin", "pole", "phase", "row", "way",
    "channel", "port", "pin", "slot", "step", "steps", "range", "rating",
    "rated", "nominal", "max", "min", "input", "output", "interface", "port",
    "network", "data", "fiber", "fibre", "optic", "optical", "copper", "patch",
    "cord", "lead", "harness", "trunking", "duct", "conduit", "tray", "ladder",
    "support", "spacer", "divider", "partition", "baffle", "shroud", "hood",
    "cap", "lid", "plug", "blanking", "blind", "dummy", "endcap", "stop",
    "stopper", "retainer", "latch", "catch", "lock", "cylinder", "insert",
    "padlock", "interlock", "mechanical", "electrical", "thermal", "magnetic",
    "hydraulic", "pneumatic", "solenoid", "valve", "pump", "flow", "pressure",
    "temperature", "humidity", "level", "distance", "proximity", "inductive",
    "capacitive", "photoelectric", "ultrasonic", "optical", "rotary", "linear",
    "encoder", "counter", "timer", "clock", "time", "astro", "staircase",
    "dimmer", "shutter", "blind", "curtain", "heating", "cooling", "climate",
    "solar", "inverter", "battery", "charger", "wallbox", "charging", "station",
    "smart", "home", "building", "room", "outdoor", "indoor", "weather",
    "waterproof", "dustproof", "explosion", "atex", "hazardous", "marine",
    "railway", "automotive", "medical", "food", "hygienic", "stainless",
    "aluminum", "aluminium", "polycarbonate", "polyamide", "polyester", "pvc",
    "halogen", "free", "flame", "retardant", "resistant", "uv", "oil",
    "with", "without", "for", "and", "or", "to", "from", "in", "on", "at",
    "by", "of", "the", "a", "an", "not", "no", "yes", "all", "only",
    "version", "edition", "white", "polar", "pure", "cream", "arctic", "alpine",
    "anthracite", "titanium", "ivory", "beige", "champagne", "bronze", "chrome",
    "nickel", "zinc", "tin", "lead", "iron", "cast", "sheet", "foil", "tape",
    "sleeve", "ferrule", "lug", "crimp", "solder", "weld", "bolt", "nut",
    "washer", "rivet", "pin", "peg", "dowel", "anchor", "nail", "hook", "eye",
    "chain", "rope", "strap", "tie", "band", "belt", "spring", "coil", "core",
    "winding", "turn", "tap", "tapped", "shielding", "earthing", "grounding",
    "bonding", "equipotential", "lightning", "arrester", "varistor", "diode",
    "resistor", "capacitor", "inductor", "rectifier", "transistor", "thyristor",
    "triac", "mosfet", "igbt", "opto", "optocoupler", "isolator", "barrier",
    "repeater", "amplifier", "conditioner", "transmitter", "transducer",
    "controller", "processor", "memory", "card", "rack", "chassis", "backplane",
    "slot", "bay", "shelf", "drawer", "tray", "bin", "box", "case", "bag",
    "pouch", "roll", "reel", "drum", "spool", "coil", "bundle", "ring",
    "cut", "length", "width", "height", "depth", "diameter", "thickness",
    "weight", "mass", "volume", "area", "section", "cross", "pitch", "spacing",
    "clearance", "creepage", "torque", "force", "load", "capacity", "power",
    "energy", "frequency", "speed", "rate", "ratio", "factor", "efficiency",
    "loss", "drop", "rise", "gain", "offset", "drift", "error", "accuracy",
    "precision", "resolution", "sensitivity", "threshold", "hysteresis",
    "delay", "pulse", "cycle", "duty", "burst", "peak", "rms", "avg", "mean",
    "true", "false", "active", "passive", "static", "dynamic", "synchronous",
    "asynchronous", "brushless", "step", "stepper", "servo", "gear", "gearbox",
    "brake", "clutch", "coupling", "shaft", "bearing", "seal", "flange",
    "foot", "feet", "leg", "legs", "wheel", "caster", "castor", "plinth",
    "roof", "ceiling", "canopy", "visor", "hood", "vent", "louver", "louvre",
    "grille", "grid", "mesh", "screen", "window", "view", "viewing", "glass",
    "acrylic", "plexiglass", "hinge", "handle", "knob", "lock", "key",
    "gasket", "seal", "packing", "o-ring", "bushing", "grommet", "boot",
    "strain", "relief", "clamp", "grip", "saddle", "bridge", "jumper", "link",
    "shunt", "comb", "fork", "pin", "blade", "spade", "tab", "receptacle",
    "header", "wafer", "housing", "shell", "body", "insert", "carrier",
    "frame", "cage", "clamp", "screw", "bolt", "stud", "post", "lug",
    "bar", "rail", "din", "hat", "tophat", "omega", "c-rail", "g-rail",
    "slotted", "solid", "perforated", "punched", "drilled", "threaded",
    "tapped", "plain", "smooth", "knurled", "ribbed", "corrugated", "flexible",
    "rigid", "semi", "half", "full", "complete", "empty", "blank", "plain",
    "pre", "post", "sub", "super", "over", "under", "inter", "intra", "extra",
    "ultra", "hyper", "mega", "kilo", "milli", "micro", "nano", "pico",
    "giga", "tera", "deci", "centi", "hecto", "deca",
}


def load_brand_tokens() -> set[str]:
    brands = set(SKIP_WORDS)
    if INDEX_JSON.exists():
        data = json.loads(INDEX_JSON.read_text(encoding="utf-8"))
        for m in data.get("manufacturers", []):
            for tok in WORD_RE.findall(m.get("name", "")):
                brands.add(tok.lower())
    return brands


def translate_batch(words: list[str]) -> list[str]:
    text = "\n".join(words)
    url = (
        "https://translate.googleapis.com/translate_a/single"
        "?client=gtx&sl=de&tl=en&dt=t&q="
        + urllib.parse.quote(text)
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            joined = "".join(seg[0] for seg in data[0] if seg and seg[0])
            out = [line.strip() for line in joined.splitlines()]
            if len(out) == len(words):
                return out
            # Fallback: translate individually if line count drifted
            break
        except Exception as exc:
            if attempt == 3:
                print(f"WARNING: batch failed ({exc}), skipping {len(words)} words", file=sys.stderr)
                return words
            time.sleep(2.0 * (attempt + 1))

    # Individual fallback when newline count mismatched
    results: list[str] = []
    for w in words:
        u = (
            "https://translate.googleapis.com/translate_a/single"
            "?client=gtx&sl=de&tl=en&dt=t&q="
            + urllib.parse.quote(w)
        )
        r = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(r, timeout=15) as resp:
                d = json.loads(resp.read().decode("utf-8"))
            results.append("".join(seg[0] for seg in d[0] if seg and seg[0]).strip())
        except Exception:
            results.append(w)
        time.sleep(0.15)
    return results


def sanitize_translation(de: str, en: str) -> str | None:
    en = en.strip()
    if not en or ";" in en or "\n" in en or "\r" in en:
        return None
    if en.lower() == de.lower():
        return None
    # Reject obvious untranslated umlaut remnants
    if UMLAUT_RE.search(en):
        return None
    # Domain sanity fixes for electrical engineering terms
    low_de = de.lower()
    if "schütz" in low_de and any(bad in en.lower() for bad in ("sagittarius", "archer", "shooter", "marksman")):
        return None
    # Match capitalization style: lowercase if German word was lowercase
    if de[0].islower():
        en = en[0].lower() + en[1:]
    return en


def main() -> int:
    if not EN_CSV.exists():
        print(f"ERROR: {EN_CSV} not found. Run scripts/build_lists.py first.", file=sys.stderr)
        return 1

    brands = load_brand_tokens()
    existing_keys = {de for de, _ in DESC_REPLACEMENTS}
    extra: dict[str, str] = {}
    if EXTRA_JSON.exists():
        extra = json.loads(EXTRA_JSON.read_text(encoding="utf-8"))

    counts: Counter[str] = Counter()
    for line in EN_CSV.read_text(encoding="utf-8").splitlines()[2:]:
        if not line.strip():
            continue
        desc = line.split(";", 1)[0]
        for w in WORD_RE.findall(desc):
            if w.isupper():
                continue
            lw = w.lower()
            if lw in brands or w in existing_keys or w in extra:
                continue
            if UMLAUT_RE.search(w):
                counts[w] += 1
            elif len(w) >= 5 and GERMAN_TECH_RE.search(w):
                counts[w] += 1

    # Filter by minimum occurrence: >=2 for umlaut words, >=3 for non-umlaut
    candidates = [
        w for w, c in counts.most_common()
        if (UMLAUT_RE.search(w) and c >= 2) or (not UMLAUT_RE.search(w) and c >= 3)
    ]
    print(f"Found {len(candidates)} candidate German words to translate (already in extra: {len(extra)}).")

    batch_size = 50
    added = 0
    for i in range(0, len(candidates), batch_size):
        batch = candidates[i : i + batch_size]
        translated = translate_batch(batch)
        for de, en in zip(batch, translated):
            clean = sanitize_translation(de, en)
            if clean:
                extra[de] = clean
                added += 1
        if (i // batch_size) % 10 == 0 or i + batch_size >= len(candidates):
            print(f"  Progress: {min(i + batch_size, len(candidates))}/{len(candidates)} (added {added})")
        time.sleep(0.35)

    ordered = dict(sorted(extra.items(), key=lambda kv: kv[0].casefold()))
    EXTRA_JSON.write_text(
        json.dumps(ordered, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Saved {len(ordered)} entries to {EXTRA_JSON} (+{added} new).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
