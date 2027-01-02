#!/usr/bin/env python3
"""Build the project website into ``_site/``.

The page is generated from the same model pages the repository inventory
reads (``docs/scripts/repo_inventory.py``), so the model list and every count
on the site always match the repository.

    python3 site/build.py                 # writes _site/
    python3 -m http.server -d _site 8000  # preview at http://localhost:8000

Environment (all optional):
    SITE_URL      Public address of the site, used for canonical and share tags.
    GITHUB_TOKEN  Lets the build read the repository's star count.
    SITE_OFFLINE  Set to 1 to skip the star-count request.
"""

from __future__ import annotations

import hashlib
import html
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parent
REPO_ROOT = SITE_DIR.parent
OUT_DIR = REPO_ROOT / "_site"

REPO_SLUG = "Keychron/Keychron-Keyboards-Hardware-Design"
REPO_URL = f"https://github.com/{REPO_SLUG}"

# Series type -> filter group shown on the page.
TYPE_GROUP = {
    "Keyboard": "keyboard",
    "Programmable Key / Split Keyboard": "keyboard",
    "Hall Effect": "he",
    "Mouse": "mouse",
    "Keycap reference": "keycap",
}
GROUP_LABEL = {
    "keyboard": "Keyboards",
    "he": "Hall effect",
    "mouse": "Mice",
    "keycap": "Keycap profiles",
}

# Firmware a model page can link to: label -> (URL fragment to look for, home).
FIRMWARE = {
    "QMK": ("github.com/Keychron/qmk_firmware", "https://github.com/Keychron/qmk_firmware"),
    "ZMK": ("github.com/Keychron/zmk", "https://github.com/Keychron/zmk"),
    "MKF": ("github.com/Keychron/MKF", "https://github.com/Keychron/MKF"),
}

# File extension -> format name shown on the page.
FORMAT_NAME = {
    ".stp": "STEP",
    ".step": "STEP",
    ".dwg": "DWG",
    ".pdf": "PDF",
    ".dxf": "DXF",
}
FORMAT_NOTE = {
    "STEP": "3D models",
    "DWG": "2D drawings",
    "PDF": "2D drawings",
    "DXF": "2D drawings",
}

# Parts list. The inventory can tag one file with several labels (a plate for
# the knob version is tagged Plate and Knob). The page counts each file once,
# under the first label in this order, and shows it under the name on the right.
PART_ROWS = [
    ("Full Model", "Full models"),
    ("Top Case", "Top cases"),
    ("Bottom Case", "Bottom cases"),
    ("Plate", "Plates"),
    ("PCB", "PCBs"),
    ("Stabilizer", "Stabilizers"),
    ("Keycap", "Keycaps"),
    ("Knob", "Knobs"),
    ("PTFE Feet", "Mouse feet"),
    ("Receiver", "Receivers"),
    ("Case", "Other case parts"),
    # A 3D file named only after the product is that product's full model.
    ("3D Model", "Full models"),
]
PART_OTHER = "Other"

# Part filter in the model index: the inventory's labels, in the order shown.
# Labels not listed here ("Case", "2D Drawing") get no button.
PART_FILTERS = [
    "Full Model", "Top Case", "Bottom Case", "Plate", "PCB",
    "Knob", "Stabilizer", "Keycap", "PTFE Feet", "Receiver",
]
# A 3D file named only after the product is that product's full model.
PART_ALIAS = {"3D Model": "Full Model"}


def load_inventory_module():
    spec = importlib.util.spec_from_file_location(
        "repo_inventory", REPO_ROOT / "docs" / "scripts" / "repo_inventory.py"
    )
    module = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    return module


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def tree_url(path: str) -> str:
    return f"{REPO_URL}/tree/main/{urllib.parse.quote(path)}"


def blob_url(path: str) -> str:
    return f"{REPO_URL}/blob/main/{urllib.parse.quote(path)}"


def plural(count: int, noun: str) -> str:
    return f"{count:,} {noun}" if count == 1 else f"{count:,} {noun}s"


def last_updated() -> str:
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%cs"],
            cwd=REPO_ROOT, capture_output=True, text=True, check=True,
        ).stdout.strip()
        if out:
            return out
    except (OSError, subprocess.CalledProcessError):
        pass
    return date.today().isoformat()


def star_count() -> int | None:
    if os.environ.get("SITE_OFFLINE") == "1":
        return None
    request = urllib.request.Request(
        f"https://api.github.com/repos/{REPO_SLUG}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "site-build"},
    )
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return int(json.load(response)["stargazers_count"])
    except Exception:  # The star count is decoration; never fail the build on it.
        return None


def short_number(value: int) -> str:
    if value >= 1000:
        return f"{value / 1000:.1f}".rstrip("0").rstrip(".") + "k"
    return str(value)


def firmware_kinds(model_path: str) -> list[str]:
    readme = REPO_ROOT / model_path / "README.md"
    if not readme.exists():
        return []
    text = readme.read_text(encoding="utf-8")
    return [label for label, (needle, _) in FIRMWARE.items() if needle in text]


def collect(inv_module) -> dict:
    inv = inv_module.collect_inventory()
    manifests_by_series: dict[str, list[dict]] = {}
    for manifest in inv["manifests"]:
        manifests_by_series.setdefault(manifest["series"], []).append(manifest)

    formats: Counter[str] = Counter()
    parts: Counter[str] = Counter()
    firmware_models: Counter[str] = Counter()
    series_rows = []

    for entry in inv["series"]:
        models = []
        series_firmware: list[str] = []
        for manifest in manifests_by_series.get(entry["series"], []):
            kinds = firmware_kinds(manifest["path"])
            for kind in kinds:
                firmware_models[kind] += 1
                if kind not in series_firmware:
                    series_firmware.append(kind)
            for ext, count in manifest["extensions"].items():
                formats[FORMAT_NAME.get(ext, "Other")] += count
            model_parts: set[str] = set()
            for url in manifest["urls"]:
                labels = inv_module.components_for([url])
                shown = next((name for label, name in PART_ROWS if label in labels), PART_OTHER)
                parts[shown] += 1
                model_parts.update(PART_ALIAS.get(label, label) for label in labels)
            models.append(
                {
                    "name": manifest["display_name"],
                    "url": tree_url(manifest["path"]),
                    "files": manifest["file_count"],
                    "firmware": kinds,
                    "parts": [label for label in PART_FILTERS if label in model_parts],
                }
            )
        series_rows.append(
            {
                "name": entry["display_name"],
                "url": tree_url(entry["series"]),
                "group": TYPE_GROUP.get(entry["type"], "keyboard"),
                "type": entry["type"],
                "models": models,
                "files": entry["file_count"],
                "parts": entry["components"],
                "firmware": series_firmware,
            }
        )

    return {
        "inv": inv,
        "series": series_rows,
        "formats": formats,
        "parts": parts,
        "firmware_models": firmware_models,
    }


# --------------------------------------------------------------------------
# Fragments
# --------------------------------------------------------------------------

def render_title_block(data: dict, updated: str) -> str:
    inv = data["inv"]
    cells = [
        ("Models", f"{inv['device_models']:,}", "num"),
        ("With CAD files", f"{inv['device_models_with_files']:,}", "num"),
        ("Design files", f"{inv['total_files']:,}", "num"),
        ("Formats", "STEP · DWG · DXF · PDF", "txt"),
        ("License", "Source-available", "txt"),
        ("Updated", updated, "txt"),
    ]
    out = ['<dl class="titleblock" aria-label="Project facts">']
    for label, value, kind in cells:
        out.append(
            f'<div class="tb-cell"><dt>{esc(label)}</dt>'
            f'<dd class="tb-{kind}">{esc(value)}</dd></div>'
        )
    out.append("</dl>")
    return "\n".join(out)


def render_parts(data: dict) -> str:
    names: list[str] = []
    for _, name in PART_ROWS:
        if name not in names:
            names.append(name)
    names.append(PART_OTHER)

    rows = []
    total = 0
    for name in names:
        count = data["parts"].get(name, 0)
        if count:
            total += count
            rows.append(f'<tr><th scope="row">{esc(name)}</th><td>{count:,}</td></tr>')
    if total != data["inv"]["total_files"]:
        raise SystemExit(
            f"Parts list adds up to {total}, but the inventory has {data['inv']['total_files']} files."
        )
    rows.append(f'<tr class="parts-total"><th scope="row">Total</th><td>{total:,}</td></tr>')
    return "\n".join(rows)


def render_formats(data: dict) -> str:
    formats = data["formats"]
    ordered = [name for name in ("STEP", "DWG", "PDF", "DXF") if formats.get(name)]
    top = max(formats[name] for name in ordered)
    out = []
    for name in ordered:
        count = formats[name]
        width = max(2.0, round(count / top * 100, 1))
        out.append(
            f'<li><span class="fmt-name">{name}</span>'
            f'<span class="fmt-note">{FORMAT_NOTE[name]}</span>'
            f'<span class="fmt-bar" aria-hidden="true"><i style="width:{width}%"></i></span>'
            f'<span class="fmt-count">{count:,}</span></li>'
        )
    other = formats.get("Other", 0)
    tail = ""
    if other:
        tail = f'<p class="fmt-other">Plus {plural(other, "other file")} such as ZIP bundles and STL meshes.</p>'
    return '<ul class="formats">\n' + "\n".join(out) + "\n</ul>\n" + tail


def render_series(data: dict) -> str:
    """One closed <details> per series: the row names the series, the panel lists its models."""
    out = []
    for series in data["series"]:
        chips = []
        for model in series["models"]:
            search = esc((model["name"] + " " + series["name"]).lower())
            facets = (
                f'data-firmware="{esc("|".join(model["firmware"]))}" '
                f'data-parts="{esc("|".join(model["parts"]))}"'
            )
            if model["files"]:
                chips.append(
                    f'<li><a class="chip" href="{esc(model["url"])}" data-search="{search}" data-files="1" {facets} '
                    f'title="{esc(model["name"])}: {plural(model["files"], "design file")}">'
                    f'{esc(model["name"])}<span class="chip-n">{model["files"]}</span></a></li>'
                )
            else:
                chips.append(
                    f'<li><a class="chip chip-pending" href="{esc(model["url"])}" data-search="{search}" data-files="0" {facets} '
                    f'title="{esc(model["name"])}: page published, files not uploaded yet">'
                    f'{esc(model["name"])}</a></li>'
                )
        count = len(series["models"])
        summary_title = f'{plural(count, "model")}, {plural(series["files"], "design file")}'
        tags = "".join(f'<span class="fw">{kind}</span>' for kind in series["firmware"])
        links = [f'<a href="{esc(series["url"])}">Series page</a>']
        links += [
            f'<a href="{esc(FIRMWARE[kind][1])}">{kind} firmware</a>'
            for kind in series["firmware"]
        ]
        parts = ", ".join(series["parts"])
        out.append(
            f'<details class="series" data-group="{series["group"]}">\n'
            f'  <summary title="{esc(summary_title)}">'
            f'<h3>{esc(series["name"])}</h3>{tags}'
            f'<span class="series-n" data-total="{count}">{plural(count, "model")}</span>'
            f'</summary>\n'
            f'  <div class="series-body">\n'
            f'    <ul class="chips">\n      ' + "\n      ".join(chips) + "\n    </ul>\n"
            + (f'    <p class="series-parts">{esc(parts)}</p>\n' if parts else "")
            + f'    <p class="series-links">{" ".join(links)}</p>\n'
            f'  </div>\n'
            f'</details>'
        )
    return "\n".join(out)


def render_filters(data: dict) -> str:
    groups = Counter()
    for series in data["series"]:
        groups[series["group"]] += len(series["models"])
    total = sum(groups.values())
    out = [
        f'<button type="button" class="seg" data-group="all" aria-pressed="true">All<span>{total}</span></button>'
    ]
    for key in ("keyboard", "he", "mouse", "keycap"):
        if groups.get(key):
            out.append(
                f'<button type="button" class="seg" data-group="{key}" aria-pressed="false">'
                f'{GROUP_LABEL[key]}<span>{groups[key]}</span></button>'
            )
    return "\n".join(out)


def render_firmware_filters(data: dict) -> str:
    return "\n".join(
        f'<button type="button" class="seg" data-firmware="{kind}" aria-pressed="false">'
        f'{kind}<span>{data["firmware_models"][kind]}</span></button>'
        for kind in FIRMWARE
        if data["firmware_models"].get(kind)
    )


def render_part_filters(data: dict) -> str:
    present = {label for series in data["series"] for model in series["models"] for label in model["parts"]}
    return "\n".join(
        f'<button type="button" class="seg" data-part="{label}" aria-pressed="false">{label}</button>'
        for label in PART_FILTERS
        if label in present
    )


def render_firmware(data: dict) -> str:
    counts = data["firmware_models"]
    rows = [
        ("Keychron QMK", "QMK firmware for Keychron and Lemokey keyboards.",
         counts.get("QMK", 0), FIRMWARE["QMK"][1], "github.com/Keychron/qmk_firmware"),
        ("Keychron ZMK", "ZMK firmware for the Ultra 8K and B Pro boards.",
         counts.get("ZMK", 0), FIRMWARE["ZMK"][1], "github.com/Keychron/zmk"),
        ("Keychron MKF", "Firmware for magnetic switch 8K keyboards.",
         counts.get("MKF", 0), FIRMWARE["MKF"][1], "github.com/Keychron/MKF"),
        ("ZGM", "Open source gaming mouse firmware.",
         0, "https://zgm.gg/", "zgm.gg"),
    ]
    out = []
    for name, note, count, url, shown in rows:
        linked = f'<span class="fwrow-n">{plural(count, "model page")} linked</span>' if count else '<span class="fwrow-n"></span>'
        out.append(
            f'<li class="fwrow"><a href="{esc(url)}">'
            f'<span class="fwrow-name">{esc(name)}</span>'
            f'<span class="fwrow-note">{esc(note)}</span>'
            f'{linked}'
            f'<span class="fwrow-url">{esc(shown)}</span></a></li>'
        )
    return "\n".join(out)


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------

def build() -> None:
    inv_module = load_inventory_module()
    data = collect(inv_module)
    inv = data["inv"]
    updated = last_updated()
    stars = star_count()
    site_url = os.environ.get("SITE_URL", "").strip().rstrip("/")

    css = (SITE_DIR / "styles.css").read_bytes()
    js = (SITE_DIR / "app.js").read_bytes()
    version = hashlib.sha256(css + js).hexdigest()[:10]

    total_models = sum(len(series["models"]) for series in data["series"])
    description = (
        f"Production CAD files for {inv['device_models_with_files']} Keychron keyboards and mice: "
        "cases, plates, PCBs, knobs and keycaps in STEP, DWG, DXF and PDF. Source-available."
    )

    head_extra = []
    if site_url:
        head_extra.append(f'<link rel="canonical" href="{esc(site_url)}/">')
        head_extra.append(f'<meta property="og:url" content="{esc(site_url)}/">')
        head_extra.append(f'<meta property="og:image" content="{esc(site_url)}/assets/og.jpg">')
        head_extra.append('<meta property="og:image:width" content="1200">')
        head_extra.append('<meta property="og:image:height" content="630">')
        head_extra.append('<meta name="twitter:card" content="summary_large_image">')

    values = {
        "description": esc(description),
        "head_extra": "\n".join(head_extra),
        "asset_version": version,
        "repo_url": REPO_URL,
        "stars": f'<span class="stars">{short_number(stars)} stars</span>' if stars else "",
        "with_files": f"{inv['device_models_with_files']:,}",
        "device_models": f"{inv['device_models']:,}",
        "total_files": f"{inv['total_files']:,}",
        "total_models": f"{total_models:,}",
        "series_count": f"{len(data['series']):,}",
        "updated": esc(updated),
        "title_block": render_title_block(data, updated),
        "parts_rows": render_parts(data),
        "formats": render_formats(data),
        "filters": render_filters(data),
        "firmware_filters": render_firmware_filters(data),
        "part_filters": render_part_filters(data),
        "series": render_series(data),
        "firmware_rows": render_firmware(data),
        "url_license": blob_url("LICENSE"),
        "url_license_faq": blob_url("docs/license-faq.md"),
        "url_getting_started": blob_url("docs/getting-started.md"),
        "url_formats": blob_url("docs/file-format-guide.md"),
        "url_printing": blob_url("docs/3d-printing-guide.md"),
        "url_contributing": blob_url("docs/CONTRIBUTING.md"),
        "url_inventory": blob_url("docs/repo-inventory.md"),
        "url_file_request": f"{REPO_URL}/issues/new?template=file-request.yml",
        "url_bug_report": f"{REPO_URL}/issues/new?template=bug-report.yml",
    }

    page = (SITE_DIR / "template.html").read_text(encoding="utf-8")
    for key, value in values.items():
        page = page.replace("{{" + key + "}}", value)
    if "{{" in page:
        start = page.index("{{")
        raise SystemExit(f"Unfilled placeholder in template: {page[start:start + 40]!r}")

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    (OUT_DIR / "assets").mkdir(parents=True)
    (OUT_DIR / "index.html").write_text(page, encoding="utf-8")
    (OUT_DIR / "styles.css").write_bytes(css)
    (OUT_DIR / "app.js").write_bytes(js)
    for asset in sorted((SITE_DIR / "assets").iterdir()):
        if asset.is_file():
            shutil.copy2(asset, OUT_DIR / "assets" / asset.name)
    shutil.copy2(
        REPO_ROOT / "docs" / "assets" / "keychron-keyboards-structures.webp",
        OUT_DIR / "assets" / "exploded-view.webp",
    )
    # Some clients ask for /favicon.ico without reading the page.
    shutil.copy2(SITE_DIR / "assets" / "favicon.ico", OUT_DIR / "favicon.ico")
    (OUT_DIR / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    # GitHub Pages: serve the files as they are, without a Jekyll pass.
    (OUT_DIR / ".nojekyll").write_text("", encoding="utf-8")

    print(
        f"Built {OUT_DIR.relative_to(REPO_ROOT)}/: {total_models} model pages in "
        f"{len(data['series'])} series, {inv['total_files']:,} design files, updated {updated}."
    )


if __name__ == "__main__":
    build()
