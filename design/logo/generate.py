"""Generates the Keepdear logo SVG assets in this folder.

Run: python3 design/logo/generate.py
The watercolor look comes from SVG filters (turbulence + displacement), so the
files render the same in every browser. Petal jitter uses a fixed seed, so the
output is identical on every run.
"""
import json
from pathlib import Path

OUT = Path(__file__).parent

# Colors come from the shared design tokens (also read by the TypeScript app).
T = json.loads((OUT.parent / "tokens.json").read_text())
C, L = T["color"], T["logo"]
ORANGE, ORANGE_DARK = L["petal"]["light"], L["petal"]["dark"]
VERMILION, VERMILION_DARK = C["accent"]["light"], C["accent"]["dark"]
YELLOW, INK, CEILING = C["highlight"]["light"], C["text"]["light"], C["background"]["light"]
GREEN, GREEN_DARK = L["stem"]["light"], L["stem"]["dark"]

FILTERS = """<defs>
<filter id="kd-crisp" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4.5" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="0.25" result="b"/><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="9" result="gr"/><feColorMatrix in="gr" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -0.5 1.3" result="ga"/><feComposite in="b" in2="ga" operator="in"/></filter>
<filter id="kd-soft" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="0.5"/></filter>
</defs>"""


def flower(dark: bool, short: bool = False) -> str:
    """The gerbera in a 100x168 box (x 50-150, y 22-190); short=True ends the stem at y 140 with one leaf."""
    seed = 15

    def j(a):
        nonlocal seed
        seed = (seed * 16807) % 2147483647
        return (seed / 2147483647 - 0.5) * a

    blend = "" if dark else ' style="mix-blend-mode:multiply"'
    green = GREEN_DARK if dark else GREEN
    mx = 100 + j(6)
    end = "102 140" if short else "104 186"
    # stem starts under the petals so it doesn't show through the translucent flower head
    s = (f'<path{blend} d="M100 104 Q{mx:.1f} {125 if short else 145} {end}" fill="none" stroke="{green}" stroke-opacity="0.85" '
         f'stroke-width="4" stroke-linecap="round" filter="url(#kd-soft)"/>')
    leaves = ((103, 128, -25),) if short else ((102, 152, -160), (103, 134, -25))
    for x, y, rot in leaves:
        s += (f'<path{blend} d="M{x} {y} q11 -16.5 30.8 -14.3 q-8.8 16.5 -30.8 14.3z" transform="rotate({rot} {x} {y})" '
              f'fill="{green}" fill-opacity="0.7" filter="url(#kd-crisp)"/>')
    petals = "".join(
        f'<ellipse cx="100" cy="51" rx="10.9" ry="21" transform="rotate({i * 45 + j(10):.1f} 100 72)" '
        f'fill="{ORANGE_DARK if dark else ORANGE}" fill-opacity="{0.88 if dark else 0.8}" filter="url(#kd-crisp)"/>'
        for i in range(8))
    heart = (f'<circle cx="100" cy="72" r="12.6" fill="{VERMILION_DARK if dark else VERMILION}" fill-opacity="0.92" filter="url(#kd-crisp)"/>'
             f'<circle cx="100" cy="72" r="5.5" fill="{YELLOW if dark else INK}" fill-opacity="{0.9 if dark else 0.8}" filter="url(#kd-crisp)"/>')
    return s + f"<g{blend}>{petals}{heart}</g>"


def svg(w, h, vb, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}" role="img">'
            f"<title>{title}</title>{FILTERS}{body}</svg>\n")


def lockup(dark):
    text = CEILING if dark else INK
    # shortcut: wordmark uses Georgia as a placeholder until typography is decided; outline it then.
    return (f'<g transform="translate(-58 -2) scale(1.2)">{flower(dark, short=True)}</g>'
            f'<text x="130" y="118" font-family="Georgia, \'Times New Roman\', serif" font-size="78" fill="{text}">keepdear</text>')


def icon(dark):
    bg = INK if dark else "#FFFFFF"
    # short-stem flower (y 30-140) scaled to ~72% of the icon height, centered.
    k = 740 / 110
    tx, ty = 512 - 100 * k, 512 - 85 * k
    return f'<rect width="1024" height="1024" fill="{bg}"/><g transform="translate({tx:.1f} {ty:.1f}) scale({k:.3f})">{flower(dark, short=True)}</g>'


def glyph(filled):
    if filled:
        petals = "".join(f'<ellipse cx="12" cy="6.2" rx="2.4" ry="4.6" transform="rotate({i * 45} 12 12)" fill="{ORANGE}"/>' for i in range(8))
        return petals + f'<circle cx="12" cy="12" r="3.2" fill="{VERMILION}"/>'
    # outer silhouette only (a double-width stroke masked by the filled petals), so overlapping petals show no
    # crossing lines; then one divider per petal pair, from the notch where they meet (r 6.27) to the heart.
    petals = "".join(f'<ellipse cx="12" cy="6.2" rx="2.4" ry="4.6" transform="rotate({i * 45} 12 12)"/>' for i in range(8))
    dividers = "".join(f'<line x1="12" y1="5" x2="12" y2="8.8" transform="rotate({i * 45 + 22.5} 12 12)"/>' for i in range(8))
    return (f'<mask id="kd-glyph-outline" maskUnits="userSpaceOnUse" x="0" y="0" width="24" height="24">'
            f'<g fill="none" stroke="#fff" stroke-width="2.6">{petals}</g><g fill="#000">{petals}<circle cx="12" cy="12" r="3.2"/></g></mask>'
            f'<rect width="24" height="24" fill="currentColor" mask="url(#kd-glyph-outline)"/>'
            f'<g fill="none" stroke="currentColor" stroke-width="1.3">{dividers}<circle cx="12" cy="12" r="3.2"/></g>')


FILES = {
    "keepdear-logo.svg": svg(200, 336, "50 22 100 168", flower(False), "Keepdear logo"),
    "keepdear-logo-dark.svg": svg(200, 336, "50 22 100 168", flower(True), "Keepdear logo, dark mode"),
    "keepdear-lockup.svg": svg(500, 170, "0 0 500 170", lockup(False), "Keepdear logo with wordmark"),
    "keepdear-lockup-dark.svg": svg(500, 170, "0 0 500 170", lockup(True), "Keepdear logo with wordmark, dark mode"),
    "keepdear-app-icon.svg": svg(1024, 1024, "0 0 1024 1024", icon(False), "Keepdear app icon"),
    "keepdear-app-icon-dark.svg": svg(1024, 1024, "0 0 1024 1024", icon(True), "Keepdear app icon, dark mode"),
    "keepdear-glyph.svg": svg(24, 24, "0 0 24 24", glyph(True), "Keepdear favorite glyph"),
    "keepdear-glyph-outline.svg": svg(24, 24, "0 0 24 24", glyph(False), "Keepdear favorite glyph, outline"),
}

if __name__ == "__main__":
    for name, content in FILES.items():
        (OUT / name).write_text(content)
    assert all((OUT / n).read_text().startswith("<svg") for n in FILES), "an asset failed to write"
    print("\n".join(sorted(FILES)))
