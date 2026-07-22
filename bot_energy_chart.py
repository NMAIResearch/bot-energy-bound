#!/usr/bin/env python3
"""
bot_energy_chart.py — the deflation waterfall, as a vector SVG.

Pure Python stdlib (no matplotlib/pandas), so it runs anywhere with nothing to
install, matching the reproduce script's ethos.

Numbers are IMPORTED from reproduce_v1.2.py rather than retyped or re-parsed, so
the chart cannot drift from the paper. Change an input in the script and both the
figures and this chart move together. (The v0.3 forecast chart was rebuilt for
exactly this reason: it had been classifying rows by matching substrings in note
text, and mislabelled a row as a result. Drive charts from the coded values.)

What the chart is for: showing that the deflation is a sequence of NAMED CHOICES,
not a single adjustment, and that the two methods do not meet in the middle.

    $ python3 bot_energy_chart.py
    -> bot_energy_waterfall.svg
"""
import importlib.util
import os

BASE = os.path.dirname(os.path.abspath(__file__))

# "reproduce_v1.2.py" is not an importable module name (the dot), so load it by path.
_spec = importlib.util.spec_from_file_location(
    "reproduce_v12", os.path.join(BASE, "reproduce_v1.2.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)
OUT_PATH = os.path.join(BASE, "bot_energy_waterfall.svg")

# ---- canvas geometry ----
W, H = 920, 560
L, RM = 300, 90          # left (labels) / right margins
TOP = 74                 # title margin
MAIN_B = 330             # baseline of the main panel
DET_T, DET_B = 396, 486  # zoomed detail panel
XMAX_DET = 72.0          # detail axis, TWh
PLOT_L, PLOT_R = L, W - RM
XMAX = 275.0             # TWh axis, linear

# ---- colours (house palette) ----
C_NAIVE = "#b3402f"      # muted red: the constructed figure being deflated
C_STEP = "#2c6e9c"       # steel blue: each defensible choice
C_BAND = "#eef3f7"
C_BANDEDGE = "#b9cddc"
C_AXIS = "#444"
C_FAINT = "#bbb"
C_TEXT = "#222"


def x(v):
    return PLOT_L + (v / XMAX) * (PLOT_R - PLOT_L)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def build():
    b = R.BOT_FRAC_CLOUDFLARE
    naive = R.twh(R.DC_ENERGY_TOTAL_TWH, R.BOT_FRAC_IMPERVA, 1.0)
    carved = R.twh(R.POOL_CENTRE_TWH, R.BOT_FRAC_IMPERVA, 1.0)
    attrib = R.twh(R.POOL_CENTRE_TWH, b, R.ALLOC_AVERAGE)
    marginal = R.twh(R.POOL_CENTRE_TWH, b, R.ALLOC_MARGINAL)
    band_lo = R.twh(R.POOL_LOW_TWH, b, R.ALLOC_LOW)
    band_hi = R.twh(R.POOL_HIGH_TWH, R.BOT_FRAC_IMPERVA, R.ALLOC_HIGH)

    cf_yr = R.CF_REQ_PER_SEC * b * R.SECONDS_PER_YR
    glob_mid = cf_yr / ((R.CF_WEB_SHARE_LOW + R.CF_WEB_SHARE_HIGH) / 2)
    j_arith = (R.J_PER_REQUEST_LOW + R.J_PER_REQUEST_HIGH) / 2
    bottom_up = glob_mid * j_arith / R.J_PER_TWH

    rows = [
        ("Naive multiply (illustrative)",
         "full data-centre energy × web-app bot % × average", naive, C_NAIVE),
        ("Carve the energy pool",
         "request-serving + server-side network only", carved, C_STEP),
        ("Use the whole-network bot frame",
         "Cloudflare %.1f%%, not Imperva %.0f%%" % (b * 100, R.BOT_FRAC_IMPERVA * 100),
         attrib, C_STEP),
        ("Allocate marginally, not on average",
         "energy actually freed on a baseload system", marginal, C_STEP),
    ]

    p = []
    p.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
             'viewBox="0 0 %d %d" font-family="Arial, Helvetica, sans-serif">' % (W, H, W, H))
    p.append('<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H))

    p.append('<text x="24" y="32" font-size="17" font-weight="bold" fill="%s">'
             'Three choices, not one adjustment</text>' % C_TEXT)
    p.append('<text x="24" y="53" font-size="12.5" fill="#555">'
             'Marginal electricity of bot web traffic, TWh/yr. Each bar removes one '
             'unstated assumption from the bar above it.</text>')

    # ---- main panel axis ----
    for tick in (0, 50, 100, 150, 200, 250):
        p.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1"/>'
                 % (x(tick), TOP - 6, x(tick), MAIN_B, C_FAINT))
        p.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">%d</text>'
                 % (x(tick), MAIN_B + 18, C_AXIS, tick))
    p.append('<text x="%.1f" y="%d" font-size="11.5" fill="%s" text-anchor="middle">'
             'TWh per year</text>' % ((PLOT_L + PLOT_R) / 2, MAIN_B + 36, C_AXIS))

    # ---- bars ----
    bar_h, gap = 34, 24
    y = TOP + 6
    for label, sub, val, colour in rows:
        p.append('<text x="%d" y="%.1f" font-size="12.5" fill="%s" text-anchor="end" '
                 'font-weight="bold">%s</text>' % (L - 14, y + 14, C_TEXT, esc(label)))
        p.append('<text x="%d" y="%.1f" font-size="10.5" fill="#666" text-anchor="end">%s</text>'
                 % (L - 14, y + 28, esc(sub)))
        p.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s" opacity="0.9"/>'
                 % (x(0), y, x(val) - x(0), bar_h, colour))
        p.append('<text x="%.1f" y="%.1f" font-size="12.5" font-weight="bold" fill="%s">'
                 '%.0f</text>' % (x(val) + 8, y + 23, colour, val))
        y += bar_h + gap

    # ---- zoomed detail panel: the last bar is too small to read at the scale above ----
    def xd(v):
        return PLOT_L + (v / XMAX_DET) * (PLOT_R - PLOT_L)

    p.append('<line x1="24" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="1"/>'
             % (DET_T - 30, W - 24, DET_T - 30, "#e2e2e2"))
    p.append('<text x="24" y="%d" font-size="12.5" font-weight="bold" fill="%s">'
             'Detail: the bottom of the same chart, rescaled to 0 to 70 TWh</text>'
             % (DET_T - 12, C_TEXT))

    for tick in (0, 10, 20, 30, 40, 50, 60, 70):
        p.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1"/>'
                 % (xd(tick), DET_T, xd(tick), DET_B, C_FAINT))
        p.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">%d</text>'
                 % (xd(tick), DET_B + 18, C_AXIS, tick))

    p.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s" stroke="%s" '
             'stroke-dasharray="3,3"/>'
             % (xd(band_lo), DET_T + 8, xd(band_hi) - xd(band_lo), DET_B - DET_T - 16,
                C_BAND, C_BANDEDGE))
    p.append('<text x="%d" y="%d" font-size="12.5" fill="%s" text-anchor="end" '
             'font-weight="bold">Full band, all three ranges</text>' % (L - 14, DET_T + 26, C_TEXT))
    p.append('<text x="%d" y="%d" font-size="10.5" fill="#666" text-anchor="end">'
             '%.0f to %.0f TWh</text>' % (L - 14, DET_T + 42, band_lo, band_hi))

    marks = [(bottom_up, "bottom-up centre %.0f" % bottom_up, C_STEP, DET_T + 26),
             (marginal, "top-down centre %.0f" % marginal, C_STEP, DET_T + 62),
             (R.HEADLINE_ORDER_TWH, "published headline, order %d"
              % R.HEADLINE_ORDER_TWH, C_NAIVE, DET_T + 44)]
    for val, lab, colour, ty in marks:
        p.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>'
                 % (xd(val), DET_T + 4, xd(val), DET_B - 4, colour))
        p.append('<text x="%.1f" y="%d" font-size="10.5" fill="%s">%s</text>'
                 % (xd(val) + 6, ty, colour, esc(lab)))

    p.append('<text x="24" y="%d" font-size="10.5" fill="#666">'
             'The two methods disagree by %.1f\u00d7 on the central value while agreeing on the '
             'order of magnitude. That disagreement is the finding.</text>'
             % (H - 16, marginal / bottom_up))
    p.append('</svg>')
    return "\n".join(p)


if __name__ == "__main__":
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(build())
    print("written:", OUT_PATH)
