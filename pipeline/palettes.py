"""Deterministic offline ETL and mathematical tagging for color-design palettes.

Pure Python standard library (zero third-party dependencies).
Fetches 6 verified MIT / CC-BY-4.0 datasets into `.cache/palettes/` (gitignored),
normalizes HEX swatches and traditional colour names, computes objective colour
metrics + approximate Ou & Luo / Kobayashi sensory coordinates, and writes:
  - plugin/skills/color-design/data/palettes.jsonl
  - plugin/skills/color-design/data/colors.jsonl
  - plugin/skills/color-design/data/sources.json

Usage:
    python -m pipeline.palettes build
    python -m pipeline.palettes build --offline
"""

from __future__ import annotations

import argparse
import json
import math
import re
import urllib.request
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CACHE_DIR = ROOT / ".cache" / "palettes"
OUT_DIR = ROOT / "plugin" / "skills" / "color-design" / "data"

CHROMOTOME_FILES = [
    "cako.js", "colourscafe.js", "dale.js", "ducci.js", "duotone.js",
    "exposito.js", "flourish.js", "hilda.js", "iivonen.js", "judson.js",
    "jung.js", "kovecses.js", "mayo.js", "misc.js", "orbifold.js",
    "ranganath.js", "rohlfs.js", "roygbivs.js", "spatial.js", "system.js",
    "tsuchimochi.js", "tundra.js",
]

SOURCES_META = [
    {
        "id": "sanzo-wada",
        "name": "Sanzo Wada — A Dictionary of Colour Combinations (mattdesl)",
        "kind": "palettes",
        "url": "https://github.com/mattdesl/dictionary-of-colour-combinations",
        "license": "MIT",
        "raw_url": "https://raw.githubusercontent.com/mattdesl/dictionary-of-colour-combinations/master/colors.json",
        "cache_file": "sanzo-wada/colors.json",
    },
    {
        "id": "chromotome",
        "name": "chromotome (kgolid)",
        "kind": "palettes",
        "url": "https://github.com/kgolid/chromotome",
        "license": "MIT",
        "raw_url": "https://raw.githubusercontent.com/kgolid/chromotome/master/palettes/",
        "cache_file": "chromotome/",
    },
    {
        "id": "nice-color-palettes",
        "name": "nice-color-palettes (Experience-Monks)",
        "kind": "palettes",
        "url": "https://github.com/Experience-Monks/nice-color-palettes",
        "license": "MIT",
        "raw_url": "https://raw.githubusercontent.com/Experience-Monks/nice-color-palettes/master/1000.json",
        "cache_file": "nice-color-palettes/1000.json",
    },
    {
        "id": "primitives",
        "name": "Primitives — 100 Human Emotions in Color (secondrealm)",
        "kind": "palettes",
        "url": "https://github.com/secondrealm/primitives",
        "license": "MIT",
        "raw_url": "https://raw.githubusercontent.com/secondrealm/primitives/main/primitives.json",
        "cache_file": "primitives/primitives.json",
    },
    {
        "id": "nippon-colors",
        "name": "Traditional Japanese Colors (xiaohk/nippon-colors)",
        "kind": "colors",
        "url": "https://github.com/xiaohk/nippon-colors",
        "license": "MIT",
        "raw_url": "https://raw.githubusercontent.com/xiaohk/nippon-colors/master/nippon_colors.json",
        "cache_file": "nippon-colors/nippon_colors.json",
    },
    {
        "id": "traditional-chinese-colors",
        "name": "Traditional Chinese Colors (SelinLee)",
        "kind": "colors",
        "url": "https://github.com/SelinLee/traditional-chinese-colors",
        "license": "MIT (code) / CC-BY-4.0 (data)",
        "raw_url": "https://raw.githubusercontent.com/SelinLee/traditional-chinese-colors/open-source/data/colors.json",
        "cache_file": "traditional-chinese-colors/colors.json",
    },
]

# ---------------------------------------------------------------------------
# Colour math (pure Python stdlib)
# ---------------------------------------------------------------------------

_HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def normalize_hex(value: str) -> str:
    m = _HEX_RE.match(value.strip())
    if not m:
        raise ValueError(f"Invalid hex colour: {value!r}")
    h = m.group(1).upper()
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return f"#{h}"


def hex_to_rgb(hx: str) -> tuple[int, int, int]:
    h = normalize_hex(hx)[1:]
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rec709_luma_pct(hx: str) -> int:
    r, g, b = hex_to_rgb(hx)
    return round((0.2126 * r + 0.7152 * g + 0.0722 * b) / 255.0 * 100.0)


def _srgb_to_linear(c: int) -> float:
    x = c / 255.0
    return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4


def _linear_to_srgb(x: float) -> float:
    x = max(0.0, min(1.0, x))
    v = 12.92 * x if x <= 0.0031308 else 1.055 * (x ** (1.0 / 2.4)) - 0.055
    return v * 255.0


def rgb_to_lab(r: int, g: int, b: int) -> tuple[float, float, float]:
    """Convert sRGB (0..255) to CIELAB (D65)."""
    lr, lg, lb = _srgb_to_linear(r), _srgb_to_linear(g), _srgb_to_linear(b)
    x = (0.4124564 * lr + 0.3575761 * lg + 0.1804375 * lb) / 0.95047
    y = (0.2126729 * lr + 0.7151522 * lg + 0.0721750 * lb) / 1.00000
    z = (0.0193339 * lr + 0.1191920 * lg + 0.9503041 * lb) / 1.08883

    def f(t: float) -> float:
        return t ** (1.0 / 3.0) if t > 0.008856 else 7.787 * t + 16.0 / 116.0

    fx, fy, fz = f(x), f(y), f(z)
    L = 116.0 * fy - 16.0
    a = 500.0 * (fx - fy)
    bb = 200.0 * (fy - fz)
    return L, a, bb


def hex_to_lab(hx: str) -> tuple[float, float, float]:
    return rgb_to_lab(*hex_to_rgb(hx))


def lab_to_lch(L: float, a: float, b: float) -> tuple[float, float, float]:
    C = math.hypot(a, b)
    h = math.degrees(math.atan2(b, a)) % 360.0
    return L, C, h


def delta_e(lab1: tuple[float, float, float], lab2: tuple[float, float, float]) -> float:
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(lab1, lab2)))


def _vienot_deuteranopia(r: int, g: int, b: int) -> tuple[int, int, int]:
    lr, lg, lb = _srgb_to_linear(r), _srgb_to_linear(g), _srgb_to_linear(b)
    sr = 0.280 * lr + 0.720 * lg
    sg = 0.280 * lr + 0.720 * lg
    sb = -0.004 * lr + 0.004 * lg + 1.000 * lb
    return round(_linear_to_srgb(sr)), round(_linear_to_srgb(sg)), round(_linear_to_srgb(sb))


def _hue_diff(h1: float, h2: float) -> float:
    d = abs(h1 - h2) % 360.0
    return min(d, 360.0 - d)


def classify_hue_strategy(lch_list: list[tuple[float, float, float]]) -> str:
    chromatic = [x for x in lch_list if x[1] >= 10.0]
    if not chromatic:
        return "monochromatic"
    if len(chromatic) == 1:
        return "achromatic-plus-accent" if len(lch_list) > 1 else "monochromatic"
    hues = sorted(x[2] for x in chromatic)
    diffs = [_hue_diff(hues[i], hues[(i + 1) % len(hues)]) for i in range(len(hues))]
    max_gap = max(diffs)
    span = 360.0 - max_gap
    if span <= 25.0:
        return "monochromatic"
    if span <= 75.0:
        return "analogous"
    if len(chromatic) == 2:
        return "complementary" if _hue_diff(hues[0], hues[1]) >= 145.0 else "analogous"
    if len(chromatic) == 3:
        if max(diffs) >= 150.0 and min(diffs) <= 50.0:
            return "split-complementary"
        if all(80.0 <= d <= 160.0 for d in diffs):
            return "triadic"
        return "multi-hue"
    if len(chromatic) == 4 and all(55.0 <= d <= 125.0 for d in diffs):
        return "tetradic"
    return "multi-hue"


def compute_palette_metrics(hexes: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
    labs = [hex_to_lab(h) for h in hexes]
    lchs = [lab_to_lch(*lab) for lab in labs]
    lumas = [rec709_luma_pct(h) for h in hexes]
    rgbs = [hex_to_rgb(h) for h in hexes]

    chromatic_lchs = [x for x in lchs if x[1] >= 10.0]
    mean_luma = sum(lumas) / len(lumas)
    min_luma, max_luma = min(lumas), max(lumas)
    luma_range = max_luma - min_luma
    mean_chroma = sum(x[1] for x in lchs) / len(lchs)
    max_chroma = max(x[1] for x in lchs)

    key = "high-key" if mean_luma >= 66 else ("low-key" if mean_luma <= 38 else "mid-key")
    value_span = "high" if luma_range >= 50 else ("medium" if luma_range >= 25 else "low")
    hue_strategy = classify_hue_strategy(lchs)

    # Warm-cool projection anchored at h = 50 deg (Ou & Luo warm peak)
    warm_scores = [
        (x[1] / 60.0) * math.cos(math.radians(x[2] - 50.0)) for x in lchs
    ]
    mean_wc = sum(warm_scores) / len(warm_scores)
    has_warm = any(s >= 0.18 for s in warm_scores)
    has_cool = any(s <= -0.18 for s in warm_scores)
    if has_warm and has_cool:
        temperature = "warm-cool-contrast"
    elif mean_wc >= 0.12:
        temperature = "warm"
    elif mean_wc <= -0.12:
        temperature = "cool"
    else:
        temperature = "neutral"

    # PBR dielectric safe range: 30..240 sRGB
    pbr_safe = all(30 <= ch <= 240 for rgb in rgbs for ch in rgb)

    # Halation risk: two high-chroma opposite hues at similar lightness
    halation_risk = False
    for i in range(len(lchs)):
        for j in range(i + 1, len(lchs)):
            l1, c1, h1 = lchs[i]
            l2, c2, h2 = lchs[j]
            if c1 >= 45.0 and c2 >= 45.0 and _hue_diff(h1, h2) >= 145.0 and abs(l1 - l2) <= 14.0:
                halation_risk = True
                break

    # CVD-safe: pairs that differ clearly in normal vision must remain distinguishable
    # under Viénot deuteranopia simulation (simple ΔE >= 10 threshold when normal ΔE >= 18).
    cvd_labs = [rgb_to_lab(*_vienot_deuteranopia(*rgb)) for rgb in rgbs]
    cvd_safe = True
    for i in range(len(labs)):
        for j in range(i + 1, len(labs)):
            if delta_e(labs[i], labs[j]) >= 18.0 and delta_e(cvd_labs[i], cvd_labs[j]) < 10.0:
                cvd_safe = False
                break

    computed_metrics = {
        "swatch_count": len(hexes),
        "chromatic_count": len(chromatic_lchs),
        "key": key,
        "min_luma": min_luma,
        "max_luma": max_luma,
        "value_span": value_span,
        "mean_chroma": round(mean_chroma, 1),
        "max_chroma": round(max_chroma, 1),
        "hue_strategy": hue_strategy,
        "temperature": temperature,
        "pbr_safe": pbr_safe,
        "halation_risk": halation_risk,
        "cvd_safe": cvd_safe,
    }

    # Approximate Ou & Luo 3-axis coordinates + Kobayashi 8 quadrants (explicitly marked approx)
    mean_L = sum(x[0] for x in labs) / len(labs)
    heavy_light = round((mean_L - 50.0) / 50.0, 2)  # + light/soft, - heavy/hard
    active_passive = round(max(-1.0, min(1.0, (mean_chroma - 30.0) / 40.0)), 2)  # + clear/active, - grayish/passive
    warm_cool_scalar = round(max(-1.0, min(1.0, mean_wc)), 2)

    max_de = 0.0
    for i in range(len(labs)):
        for j in range(i + 1, len(labs)):
            max_de = max(max_de, delta_e(labs[i], labs[j]))
    tension = "high" if (max_de >= 65.0 or (has_warm and has_cool)) else ("medium" if max_de >= 40.0 else "low")

    is_warm = warm_cool_scalar >= 0
    is_soft = heavy_light >= 0
    is_clear = active_passive >= 0
    quadrant_map = {
        (True, True, True): "warm-soft-clear",
        (True, True, False): "warm-soft-grayish",
        (False, True, True): "cool-soft-clear",
        (False, True, False): "cool-soft-grayish",
        (True, False, True): "warm-hard-clear",
        (True, False, False): "warm-hard-grayish",
        (False, False, True): "cool-hard-clear",
        (False, False, False): "cool-hard-grayish",
    }

    estimated_feel = {
        "basis": "ou-luo-cielab-approx + spread-heuristic",
        "warm_cool": warm_cool_scalar,
        "heavy_light": heavy_light,
        "active_passive": active_passive,
        "tension": tension,
        "quadrant": quadrant_map[(is_warm, is_soft, is_clear)],
    }
    return computed_metrics, estimated_feel


# ---------------------------------------------------------------------------
# Fetching & caching
# ---------------------------------------------------------------------------

def _download(url: str, dest: Path, offline: bool) -> Path:
    if dest.is_file():
        return dest
    if offline:
        raise FileNotFoundError(f"Missing cached file in --offline mode: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "ekotoba-palette-etl/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        dest.write_bytes(resp.read())
    return dest


def fetch_all(offline: bool = False) -> None:
    for meta in SOURCES_META:
        if meta["id"] == "chromotome":
            for fname in CHROMOTOME_FILES:
                _download(meta["raw_url"] + fname, CACHE_DIR / "chromotome" / fname, offline)
        else:
            _download(meta["raw_url"], CACHE_DIR / meta["cache_file"], offline)


# ---------------------------------------------------------------------------
# Source parsers
# ---------------------------------------------------------------------------

def parse_sanzo_wada() -> list[dict[str, Any]]:
    raw = json.loads((CACHE_DIR / "sanzo-wada" / "colors.json").read_text(encoding="utf-8"))
    combos: dict[int, list[dict[str, str]]] = {}
    for entry in raw:
        hx = normalize_hex(entry["hex"])
        name = entry.get("name", "")
        for cid in entry.get("combinations", []):
            combos.setdefault(int(cid), []).append({"hex": hx, "name": name})
    out = []
    for cid in sorted(combos):
        swatches = combos[cid]
        hexes = [s["hex"] for s in swatches]
        metrics, feel = compute_palette_metrics(hexes)
        out.append({
            "id": f"sanzo-{cid:03d}",
            "source": "sanzo-wada",
            "name": f"Sanzo Wada #{cid}",
            "swatches": [{"hex": s["hex"], "name": s["name"], "luma": rec709_luma_pct(s["hex"])} for s in swatches],
            "computed_metrics": metrics,
            "estimated_feel": feel,
            "source_tags": ["1930s", "japanese", "classic", "dictionary-of-colour-combinations"],
        })
    return out


_JS_OBJ_RE = re.compile(r"\{[^{}]*\}", re.S)
_JS_NAME_RE = re.compile(r"name\s*:\s*['\"]([^'\"]+)['\"]")
_JS_COLORS_RE = re.compile(r"colors\s*:\s*\[([^\]]+)\]")
_JS_BG_RE = re.compile(r"background\s*:\s*['\"](#[0-9a-fA-F]{3,6})['\"]")
_JS_STROKE_RE = re.compile(r"stroke\s*:\s*['\"](#[0-9a-fA-F]{3,6})['\"]")
_HEX_LITERAL_RE = re.compile(r"#[0-9a-fA-F]{3,6}")


def parse_chromotome() -> list[dict[str, Any]]:
    out = []
    folder = CACHE_DIR / "chromotome"
    for fname in CHROMOTOME_FILES:
        pack = fname.removesuffix(".js")
        text = (folder / fname).read_text(encoding="utf-8")
        for idx, block in enumerate(_JS_OBJ_RE.findall(text), start=1):
            cm = _JS_COLORS_RE.search(block)
            if not cm:
                continue
            hexes = [normalize_hex(h) for h in _HEX_LITERAL_RE.findall(cm.group(1))]
            if len(hexes) < 2:
                continue
            nm = _JS_NAME_RE.search(block)
            name = nm.group(1) if nm else f"{pack}_{idx}"
            bm = _JS_BG_RE.search(block)
            sm = _JS_STROKE_RE.search(block)
            metrics, feel = compute_palette_metrics(hexes)
            rec: dict[str, Any] = {
                "id": f"chromo-{re.sub(r'[^a-zA-Z0-9_-]', '-', name).lower()}",
                "source": "chromotome",
                "name": name,
                "swatches": [{"hex": h, "luma": rec709_luma_pct(h)} for h in hexes],
                "computed_metrics": metrics,
                "estimated_feel": feel,
                "source_tags": ["chromotome", pack],
            }
            if bm:
                rec["background"] = normalize_hex(bm.group(1))
            if sm:
                rec["stroke"] = normalize_hex(sm.group(1))
            out.append(rec)
    # Deduplicate IDs deterministically
    seen: dict[str, int] = {}
    for rec in out:
        base_id = rec["id"]
        if base_id in seen:
            seen[base_id] += 1
            rec["id"] = f"{base_id}-{seen[base_id]}"
        else:
            seen[base_id] = 1
    out.sort(key=lambda r: r["id"])
    return out


def parse_nice_color_palettes() -> list[dict[str, Any]]:
    raw = json.loads((CACHE_DIR / "nice-color-palettes" / "1000.json").read_text(encoding="utf-8"))
    out = []
    for idx, arr in enumerate(raw, start=1):
        hexes = [normalize_hex(h) for h in arr]
        metrics, feel = compute_palette_metrics(hexes)
        out.append({
            "id": f"ncp-{idx:04d}",
            "source": "nice-color-palettes",
            "name": f"Nice Color Palette #{idx}",
            "swatches": [{"hex": h, "luma": rec709_luma_pct(h)} for h in hexes],
            "computed_metrics": metrics,
            "estimated_feel": feel,
            "source_tags": ["curated", "5-color"],
        })
    return out


def parse_primitives() -> list[dict[str, Any]]:
    raw = json.loads((CACHE_DIR / "primitives" / "primitives.json").read_text(encoding="utf-8"))
    out = []
    for idx, item in enumerate(raw, start=1):
        hexes: list[str] = []
        # Extract hex codes from colors field or SVG image fallback
        if isinstance(item.get("colors"), list):
            for c in item["colors"]:
                if isinstance(c, str) and _HEX_RE.match(c.strip()):
                    hexes.append(normalize_hex(c))
                elif isinstance(c, dict) and c.get("hex"):
                    hexes.append(normalize_hex(c["hex"]))
        if not hexes and isinstance(item.get("image"), str):
            found = re.findall(r"%23([0-9a-fA-F]{6})|#([0-9a-fA-F]{6})", item["image"])
            seen_h: set[str] = set()
            for a, b in found:
                hx = f"#{(a or b).upper()}"
                if hx not in seen_h:
                    seen_h.add(hx)
                    hexes.append(hx)
        if not hexes:
            continue
        metrics, feel = compute_palette_metrics(hexes)
        tags: list[str] = ["emotion"]
        for key in ("emotion", "category", "sentiment", "name"):
            val = item.get(key)
            if isinstance(val, str) and val.strip():
                tags.append(val.strip())
        if isinstance(item.get("tags"), list):
            tags.extend(str(t).strip() for t in item["tags"] if str(t).strip())
        out.append({
            "id": f"prim-{idx:03d}",
            "source": "primitives",
            "name": str(item.get("name") or f"Primitive #{idx}"),
            "description": str(item.get("description") or "").strip(),
            "swatches": [{"hex": h, "luma": rec709_luma_pct(h)} for h in hexes],
            "computed_metrics": metrics,
            "estimated_feel": feel,
            "source_tags": list(dict.fromkeys(tags)),
        })
    return out


def parse_nippon_colors() -> list[dict[str, Any]]:
    raw = json.loads((CACHE_DIR / "nippon-colors" / "nippon_colors.json").read_text(encoding="utf-8"))
    out = []
    for idx, item in enumerate(raw, start=1):
        hx = normalize_hex(item["hex"])
        out.append({
            "id": f"jp-{idx:03d}",
            "culture": "jp",
            "source": "nippon-colors",
            "name": item.get("kanji") or item.get("romanji", ""),
            "reading": item.get("romanji", ""),
            "hex": hx,
            "luma": rec709_luma_pct(hx),
        })
    return out


def parse_chinese_colors() -> list[dict[str, Any]]:
    raw = json.loads((CACHE_DIR / "traditional-chinese-colors" / "colors.json").read_text(encoding="utf-8"))
    if isinstance(raw, dict):
        items = raw.get("colors", [])
    else:
        items = raw
    out = []
    for idx, item in enumerate(items, start=1):
        hx = normalize_hex(item["hex"])
        out.append({
            "id": f"zh-{idx:03d}",
            "culture": "zh",
            "source": "traditional-chinese-colors",
            "name": item.get("name") or item.get("zh", ""),
            "reading": item.get("pinyin", ""),
            "english": item.get("english") or item.get("en", ""),
            "hex": hx,
            "luma": rec709_luma_pct(hx),
        })
    return out


def _write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    content = "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows)
    path.write_text(content, encoding="utf-8")


def build(offline: bool = False) -> dict[str, int]:
    fetch_all(offline=offline)
    palettes = [
        *parse_sanzo_wada(),
        *parse_chromotome(),
        *parse_nice_color_palettes(),
        *parse_primitives(),
    ]
    colors = [
        *parse_nippon_colors(),
        *parse_chinese_colors(),
    ]

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    _write_jsonl(OUT_DIR / "palettes.jsonl", palettes)
    _write_jsonl(OUT_DIR / "colors.jsonl", colors)

    counts: dict[str, int] = {}
    for row in (*palettes, *colors):
        counts[row["source"]] = counts.get(row["source"], 0) + 1

    today = date.today().isoformat()
    sources_out = {
        "schema_version": 1,
        "generated_by": "pipeline/palettes.py",
        "sources": [
            {
                "id": m["id"],
                "name": m["name"],
                "kind": m["kind"],
                "url": m["url"],
                "license": m["license"],
                "retrieved_at": today,
                "count": counts.get(m["id"], 0),
            }
            for m in SOURCES_META
        ],
    }
    (OUT_DIR / "sources.json").write_text(
        json.dumps(sources_out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return {"palettes": len(palettes), "colors": len(colors), **counts}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build offline color-design palette corpus.")
    sub = parser.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build", help="Fetch (unless --offline) and build JSONL datasets.")
    b.add_argument("--offline", action="store_true", help="Read only from .cache/palettes/.")
    args = parser.parse_args(argv)
    if args.cmd == "build":
        summary = build(offline=args.offline)
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
