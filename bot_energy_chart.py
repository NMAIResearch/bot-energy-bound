#!/usr/bin/env python3
"""
bot_energy_chart.py: draws bot_energy_chart.svg.

    python3 bot_energy_chart.py

The numbers come from reproduce_v1.3.py beside it, so the chart cannot drift from the paper. Python 3 and nothing else.
Bars: joules per web request, from live data of two operators. Dashed line: what the higher estimate would need for every bot request.
Written with assistance from Claude, a model of Anthropic.
"""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("reproduce", HERE / "reproduce_v1.3.py")
reproduce = importlib.util.module_from_spec(spec)
spec.loader.exec_module(reproduce)

WIDTH, LEFT, RIGHT, TOP, BAND, BAR = 920, 330, 850, 112, 46, 22
AXIS_END, STEP = 40, 10
SURFACE, INK, SOFT, GRID, BLUE = "#ffffff", "#191919", "#666666", "#e3e3e3", "#257de0"


def text(x, y, words, size=13, colour=INK, anchor="start", bold=False):
    words = words.replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{colour}" text-anchor="{anchor}"{" font-weight=" + chr(34) + "600" + chr(34) if bold else ""}>{words}</text>'


def build():
    v = {k: r[0] for k, r in reproduce.calculate().items()}
    bars = [("OpenStreetMap, average request", v["light_joules"], 1), ("Wikimedia, average request", v["wm_joules"], 1),
            ("Wikimedia, a bot's request, as its figures suggest", v["wm_joules_bot"], 1), ("Wikimedia, a request that no cache can answer", v["wm_joules_heavy"], 0)]
    need = v["need_servers"]
    if max(need, *(b[1] for b in bars)) > AXIS_END:
        raise SystemExit("a value is longer than the axis; change AXIS_END")
    x = lambda joules: LEFT + joules / AXIS_END * (RIGHT - LEFT)
    bottom = TOP + BAND * len(bars)
    height = bottom + 84
    said = "; ".join(f"{name}: {value:.{d}f} joules" for name, value, d in bars) + f"; needed by the higher estimate: {need:.0f} joules"
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" font-family="Arial, Helvetica, sans-serif" role="img" aria-label="Electricity per web request. {said}">',
         f'<rect width="{WIDTH}" height="{height}" fill="{SURFACE}"/>',
         text(24, 34, "Electricity per web request", 18, bold=True),
         text(24, 56, "Joules at the servers, with cooling. The bars come from live data of two operators.", 13, SOFT)]
    for tick in range(0, AXIS_END + 1, STEP):
        p += [f'<line x1="{x(tick):.1f}" y1="{TOP - 4}" x2="{x(tick):.1f}" y2="{bottom}" stroke="{GRID}" stroke-width="1"/>', text(x(tick), bottom + 18, str(tick), 12, SOFT, "middle")]
    for k, (name, value, d) in enumerate(bars):
        y, w = TOP + k * BAND + (BAND - BAR) / 2, x(value) - LEFT
        r = min(4, w / 2)
        p += [text(LEFT - 14, y + BAR / 2 + 4.5, name, 13, INK, "end"),
              f'<path d="M{LEFT} {y:.1f}h{w - r:.1f}a{r:.1f} {r:.1f} 0 0 1 {r:.1f} {r:.1f}v{BAR - 2 * r:.1f}a{r:.1f} {r:.1f} 0 0 1 -{r:.1f} {r:.1f}h-{w - r:.1f}z" fill="{BLUE}"/>',
              text(x(value) + 8, y + BAR / 2 + 4.5, f"{value:.{d}f}", 13, INK, bold=True)]
    p += [f'<line x1="{x(need):.1f}" y1="{TOP - 12}" x2="{x(need):.1f}" y2="{bottom}" stroke="{SOFT}" stroke-width="1.5" stroke-dasharray="6 4"/>',
          text(x(need) + 4, TOP - 20, f"The higher estimate needs {need:.0f} for every bot request", 13, INK, "end"),
          text(24, bottom + 46, "Wikimedia: average of December 2025 to November 2026, the two bars below it November 2026. OpenStreetMap: November 2026,", 12, SOFT),
          text(24, bottom + 63, "with a delivery network assumed to be as economical as Cloudflare's. From the public monitoring of both, read on 24 December 2026.", 12, SOFT), "</svg>"]
    return "\n".join(p) + "\n"


if __name__ == "__main__":
    (HERE / "bot_energy_chart.svg").write_text(build(), encoding="utf-8")
    print("wrote bot_energy_chart.svg")
