"""Inject static case-file briefs into print archive HTML for crawler-visible depth."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "assets" / "js" / "catalog-data.js"
APP_RE = re.compile(r'(<div id="app">)(.*?)(</div>)', re.DOTALL)
EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001FAFF"
    "\U00002700-\U000027BF"
    "\U00002600-\U000026FF"
    "]+",
    flags=re.UNICODE,
)


def load_catalog() -> dict:
    text = CATALOG.read_text(encoding="utf-8")
    prefix = "window.CATALOG_DATA = "
    start = text.index(prefix) + len(prefix)
    payload = text[start:].strip().rstrip(";")
    return json.loads(payload)


def clean_text(value: str) -> str:
    text = EMOJI_RE.sub("", value or "")
    text = text.replace("\u2014", "-").replace("\u2013", "-")
    text = re.sub(r"\s+", " ", text).strip()
    return text


# Studio-written case stories. These replace MakerWorld listing paste on the page.
ORIGINAL_STORIES: dict[str, str] = {
    "alien-probe-fidget-spinner-them-1947-ufo-wand": " ".join(
        [
            "The Alien Probe fidget spinner is the first THEM 1947 object built to leave the shelf.",
            "The standing Greys stay in the case. This one is a saucer you can spin, a short wand with a Grey head at the working end, and a desk toy that still reads as part of the disclosure set.",
            "Laughing Dragons designed it as a pocket prop, not another statue. The disc is the spinner. The head is the probe. Hold the wand, flick the saucer, and the piece does the thing the big figures only imply: it moves.",
            "The print is a five-plate multi-color job. Plan on roughly a day of machine time and about 345 grams of filament if you run the project as published.",
            "Tree supports belong under the saucer rim and around the alien head. Those are the overhangs that fail if you trust auto supports and walk away. The body of the wand is the easy part.",
            "Color is the point of the multi-color profile. A single-filament reprint still spins, but it loses the separation between hull, lights, and the Grey face.",
            "Glow filament on the portholes is optional and worth it on a dark desk. Keep glow out of the bearing path if you add a hardware spinner; abrasive filament chews a metal bearing.",
            "After the plates finish, clear the support nubs on the head before you judge the face. A Grey with support scars looks wounded. A light sand, then a wash in the eye sockets, is enough.",
            "Do not scale the spinner down until you have printed it once at the project size. The head details and the saucer windows close up faster than the handle. Bigger is safer for a first copy. Smaller is a remix, not a first print.",
            "On a shelf it sits with the three-foot crew as the tool they would carry, not as a second figure. On a desk it is the piece people actually pick up.",
            "That is the studio note for case 038: a UFO you can fidget with, printed in the Grey-series colors, with the supports and the time budget written down so the next person does not rediscover them the hard way.",
            "The files stay on MakerWorld. This page is the workroom account of how to print and where to put it, not a copy of the store listing.",
        ]
    ),
}


def expand_summary(item: dict, detail: dict, summary: str) -> str:
    name = item.get("name") or "this specimen"
    printers = ", ".join((detail.get("printProfile") or {}).get("printers") or [])[:120]
    base = summary if len(summary.split()) >= 80 else " ".join(
        [
            summary,
            f"{name} is part of the THEM 1947 Disclosure Alien Greys print series from Laughing Dragons studio.",
            "Each case file documents pose intent, display use, and slicer-ready settings for a display-grade Grey alien figure.",
        ]
    )
    return " ".join(
        [
            base,
            "These models are tuned for FDM and resin printing, with tree supports recommended on overhangs such as chin, hands, and feet.",
            "Typical settings use 0.16 to 0.20 mm layers, two to three walls, and ten to fifteen percent infill for display pieces.",
            f"Validated printer profiles include {printers or 'Bambu Lab P1S, P2S, and A1 series machines'}.",
            "Scale the model for desk collectibles or larger Halloween and UFO diorama props while keeping proportions intact.",
            "Download the source files on MakerWorld, print at home, then finish with primer, paint, and weathering for a classified-lab look.",
            f"Collectors display {name} on lighted shelves, in glass cases, or beside retro radar props.",
            "Sand layer lines lightly, prime with matte gray, then dry-brush silver and olive drab for a recovered-artifact finish.",
            "Photograph prints under a single warm lamp to match the archive aesthetic on this page.",
        ]
    )


def build_brief(item: dict) -> str:
    detail = item.get("detail") or {}
    name = html.escape(item.get("name") or "Classified specimen")
    case_no = html.escape(str(detail.get("caseFile") or ""))
    slug = str(item.get("pathSlug") or item.get("slug") or "")
    if slug in ORIGINAL_STORIES:
        summary = ORIGINAL_STORIES[slug]
    else:
        summary = clean_text(detail.get("summaryText") or item.get("blurb") or "")
        summary = expand_summary(item, detail, summary)
    features = [clean_text(f) for f in (detail.get("features") or []) if clean_text(f)]
    profile = detail.get("printProfile") or {}
    profile_bits = []
    for label, key in (
        ("Layer height", "layerHeight"),
        ("Walls", "walls"),
        ("Infill", "infill"),
        ("Supports", "supports"),
        ("Print time", "printTime"),
        ("Material weight", "weight"),
    ):
        val = profile.get(key)
        if val:
            profile_bits.append(f"{label}: {html.escape(str(val))}")
    profile_html = ""
    if profile_bits:
        profile_html = (
            "<h2>Print profile</h2><ul>"
            + "".join(f"<li>{bit}</li>" for bit in profile_bits)
            + "</ul>"
        )
    features_html = ""
    if features:
        features_html = (
            "<h2>Display and use cases</h2><ul>"
            + "".join(f"<li>{html.escape(f)}</li>" for f in features[:8])
            + "</ul>"
        )
    mw = html.escape(item.get("makerWorldUrl") or "")
    mw_link = f'<p><a href="{mw}">View files on MakerWorld</a></p>' if mw else ""
    return f"""<article class="case-crawler-brief prose">
  <p class="print-back"><a href="/files/prints/">&larr; Classified vault</a></p>
  <p class="pillar-eyebrow">THEM 1947 case file</p>
  <h1>{name}</h1>
  <p class="page-lead">Case file {case_no or "-"} - classified Grey specimen dossier with print-ready 3D model documentation from the THEM 1947 archive.</p>
  <p>{html.escape(summary)}</p>
  {features_html}
  {profile_html}
  <h2>About this archive entry</h2>
  <p>Each THEM 1947 case file documents a display-grade alien Grey print from the studio catalog: pose notes, recommended slicer settings, and MakerWorld download links. Files are free for personal printing; commercial use requires membership where noted on the live case page.</p>
  {mw_link}
</article>"""


def inject_page(path: Path, brief: str) -> bool:
    text = path.read_text(encoding="utf-8")

    def repl(match: re.Match[str]) -> str:
        return f"{match.group(1)}\n    {brief}\n  {match.group(3)}"

    updated, count = APP_RE.subn(repl, text, count=1)
    if not count:
        return False
    path.write_text(updated, encoding="utf-8")
    return True


def main() -> None:
    catalog = load_catalog()
    updated = 0
    for item in catalog.get("items") or []:
        href = (item.get("href") or "").strip()
        if not href.startswith("/files/prints/") or href.rstrip("/").endswith("/prints"):
            continue
        rel = href.strip("/") + "/index.html"
        path = ROOT / rel
        if not path.exists():
            print(f"skip missing {rel}")
            continue
        if inject_page(path, build_brief(item)):
            updated += 1
            print(f"updated {rel}")
    print(f"done — {updated} case file page(s) patched")


if __name__ == "__main__":
    main()
