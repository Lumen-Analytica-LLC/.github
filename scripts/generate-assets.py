#!/usr/bin/env python3
"""Generate the organization profile SVG assets.

Outputs (relative to the repository root):
  profile/assets/banner-light.svg
  profile/assets/banner-dark.svg
  profile/assets/logo.svg

All text is converted to vector outlines so the assets render in the brand
typefaces (Rubik, Public Sans) even though GitHub serves README images in a
sandbox that cannot load web fonts.

Build-time requirements only (nothing is needed to *view* the assets):
  python3 -m pip install -r scripts/requirements.txt
  python3 scripts/generate-assets.py

Fonts are downloaded from the Google Fonts repository (SIL Open Font License)
into scripts/.font-cache/ on first run. See docs/PROFILE_MAINTENANCE.md.
"""

from __future__ import annotations

import pathlib
import urllib.request

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / "scripts" / ".font-cache"
OUT = ROOT / "profile" / "assets"

FONT_SOURCES = {
    "Rubik": "https://github.com/google/fonts/raw/main/ofl/rubik/Rubik%5Bwght%5D.ttf",
    "PublicSans": "https://github.com/google/fonts/raw/main/ofl/publicsans/PublicSans%5Bwght%5D.ttf",
}

# ---------------------------------------------------------------------------
# Brand tokens: copied from lumenanalytica.io src/styles/global.css.
# Keep in sync with docs/BRAND_GUIDELINES.md.
# ---------------------------------------------------------------------------
THEMES = {
    "light": {
        "bg": "#ffffff",         # --gray-999
        "border": "#e3e6ee",     # --gray-800
        "wordmark": "#090b11",   # --gray-0 (site title)
        "tagline": "#3d4663",    # --gray-200 (body text)
        "muted": "#8490b5",      # --gray-500
        "track": "#c3cadb",      # --gray-700
        "accent": "#7611a6",     # --accent-regular (light-mode link colour)
    },
    "dark": {
        "bg": "#090b11",         # --gray-999 (dark)
        "border": "#283044",     # --gray-800 (dark)
        "wordmark": "#ffffff",   # --gray-0 (dark)
        "tagline": "#c3cadb",    # --gray-200 (dark)
        "muted": "#6474a2",      # --gray-500 (dark)
        "track": "#3d4663",      # --gray-700 (dark)
        "accent": "#c561f6",     # --accent-dark (dark-mode link colour)
    },
}

# Copy: taken verbatim from the lumenanalytica.io home page (src/i18n/home.ts).
EYEBROW = "OPERATIONAL DIGITAL TWINS"
WORDMARK = "Lumen Analytica"
TAGLINE = "See your operation’s day before it happens."
ALT = (
    "Lumen Analytica. Operational digital twins. "
    "See your operation’s day before it happens."
)


def fetch_font(name: str) -> pathlib.Path:
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"{name}.ttf"
    if not path.exists():
        urllib.request.urlretrieve(FONT_SOURCES[name], path)
    return path


class Face:
    """A variable font pinned to one weight, able to emit SVG path data."""

    def __init__(self, name: str, weight: int):
        path = fetch_font(name)
        blob = hb.Blob.from_file_path(str(path))
        self.hb_font = hb.Font(hb.Face(blob))
        self.hb_font.set_variations({"wght": weight})
        static = instancer.instantiateVariableFont(TTFont(path), {"wght": weight})
        self.glyphs = static.getGlyphSet()
        self.order = static.getGlyphOrder()
        self.upem = static["head"].unitsPerEm

    def text(self, s: str, size: float, x: float, baseline: float, tracking: float = 0.0):
        """Return (svg path data, advance width in px)."""
        buf = hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(self.hb_font, buf, {"kern": True, "liga": True})
        scale = size / self.upem
        pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        cursor = x
        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            gname = self.order[info.codepoint]
            ox = cursor + pos.x_offset * scale
            oy = baseline - pos.y_offset * scale
            self.glyphs[gname].draw(TransformPen(pen, (scale, 0, 0, -scale, ox, oy)))
            cursor += pos.x_advance * scale + tracking
        return pen.getCommands(), cursor - tracking - x


def banner(theme: str, faces: dict) -> str:
    c = THEMES[theme]
    W, H = 1280, 320
    left = 88

    eyebrow, _ = faces["label"].text(EYEBROW, 15, left, 132, tracking=2.6)
    wordmark, _ = faces["brand"].text(WORDMARK, 68, left - 3, 206)
    tagline, tag_w = faces["body"].text(TAGLINE, 26, left, 252)
    assert left + tag_w < 720, "tagline collides with the motif; shorten or resize"

    # Motif: an observed event stream and its twin, synchronized up to "now",
    # with the twin continuing past it. Mirrors the website's
    # "replay real days" / "see the day before it happens" language.
    x0, now, x1 = 800, 1040, 1192
    y_obs, y_twin = 156, 236
    observed = [822, 850, 866, 904, 946, 962, 1004, 1024]
    projected = [1066, 1088, 1128, 1166]

    lab_obs, _ = faces["label"].text("OBSERVED", 11, x0, y_obs - 22, tracking=1.8)
    lab_twin, _ = faces["label"].text("TWIN", 11, x0, y_twin - 22, tracking=1.8)

    sync = "".join(f"M{x} {y_obs + 8}V{y_twin - 8}" for x in observed)
    ticks = "".join(f"M{x} {y_twin + 14}v6" for x in range(x0, x1 + 1, 32))
    obs_dots = "".join(f'<circle cx="{x}" cy="{y_obs}" r="4.5"/>' for x in observed)
    twin_dots = "".join(f'<circle cx="{x}" cy="{y_twin}" r="4.5"/>' for x in observed)
    proj_dots = "".join(f'<circle cx="{x}" cy="{y_twin}" r="4.5"/>' for x in projected)

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
        f'width="{W}" height="{H}" role="img" aria-labelledby="t">'
        f'<title id="t">{ALT}</title>'
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" '
        f'fill="{c["bg"]}" stroke="{c["border"]}"/>'
        # brand block
        f'<rect x="{left}" y="98" width="32" height="3" fill="{c["accent"]}"/>'
        f'<path fill="{c["accent"]}" d="{eyebrow}"/>'
        f'<path fill="{c["wordmark"]}" d="{wordmark}"/>'
        f'<path fill="{c["tagline"]}" d="{tagline}"/>'
        # motif
        f'<path fill="{c["muted"]}" d="{lab_obs}{lab_twin}"/>'
        f'<g fill="none" stroke-linecap="round">'
        f'<path stroke="{c["track"]}" stroke-width="1.5" d="M{x0} {y_obs}H{now}M{x0} {y_twin}H{x1}"/>'
        f'<path stroke="{c["track"]}" d="{ticks}"/>'
        f'<path stroke="{c["muted"]}" stroke-dasharray="2 4" opacity=".6" d="{sync}"/>'
        f'<path stroke="{c["accent"]}" stroke-dasharray="3 5" opacity=".7" '
        f'd="M{now} {y_obs - 30}V{y_twin + 24}"/>'
        f"</g>"
        f'<g fill="{c["bg"]}" stroke="{c["wordmark"]}" stroke-width="1.5">{obs_dots}</g>'
        f'<g fill="{c["accent"]}">{twin_dots}</g>'
        f'<g fill="{c["bg"]}" stroke="{c["accent"]}" stroke-width="1.5">{proj_dots}</g>'
        f"</svg>\n"
    )


def logo(faces: dict) -> str:
    size, pad = 68, 4
    path, width = faces["brand"].text(WORDMARK, size, pad, pad + size * 0.76)
    w, h = round(width + pad * 2), round(size * 0.76 + size * 0.06 + pad * 2)
    light, dark = THEMES["light"]["wordmark"], THEMES["dark"]["wordmark"]
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-labelledby="t">'
        f'<title id="t">Lumen Analytica</title>'
        f"<style>path{{fill:{light}}}@media (prefers-color-scheme:dark){{path{{fill:{dark}}}}}</style>"
        f'<path d="{path}"/></svg>\n'
    )


def main() -> None:
    faces = {
        "brand": Face("Rubik", 600),      # --font-brand, headings weight 600
        "body": Face("PublicSans", 400),  # --font-body
        "label": Face("PublicSans", 700),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (OUT / f"banner-{theme}.svg").write_text(banner(theme, faces))
    (OUT / "logo.svg").write_text(logo(faces))
    for f in sorted(OUT.glob("*.svg")):
        print(f"{f.relative_to(ROOT)}  {f.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
