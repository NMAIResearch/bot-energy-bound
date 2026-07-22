#!/usr/bin/env python3
"""
reproduce_v1.2.py  --  Reproduces every figure in
"How Much Electricity Does Bot Web Traffic Actually Use? (v1.2)"

Runs with the Python standard library only (no third-party deps).
    $ python3 reproduce_v1.2.py
Optionally pulls the live whole-HTTP bot fraction from Cloudflare Radar
(needs a free API token with Account Analytics: Read):
    $ CF_RADAR_TOKEN=xxxxx python3 reproduce_v1.2.py --live

Every input below is a documented assumption, not a measurement. The point of
the paper is that the OUTPUT is a range, and that three choices move it.
Every input carries the date of the source it was read from.

CHANGES IN v1.2 (anchor refresh, 2026-07-22)
--------------------------------------------
* WITHDRAWN FRAMING REMOVED. v1.1 of this script labelled the top-down marginal
  row "[HEADLINE]" and printed "~0.048% of global electricity". The paper's
  headline is the order-of-magnitude bound across BOTH methods (order ~10 TWh,
  plausibly 1-70), not the top-down centre. The two shipped artefacts therefore
  disagreed with each other. The script now labels the row TOP-DOWN CENTRE and
  prints the headline separately.
* GLOBAL ELECTRICITY DENOMINATOR CORRECTED. Was 30,500 TWh, undated and on an
  apparent generation basis. Now 28,200 TWh: IEA Electricity 2026, global
  electricity CONSUMPTION in 2025, the same basis as the numerator.
* BOT FRACTION on first-party measurement. Was 0.31 (press snapshot). Now
  0.328, self-pulled from the Cloudflare Radar API on 2026-06-01.
* CLOUDFLARE WEB SHARE REFRESHED. Was 0.15-0.20. W3Techs (read 2026-07-22)
  reports Cloudflare on 24.1% of all websites. See the frame caveat below.
* BOTTOM-UP CENTRE DERIVED, not asserted. v1.1 hardcoded "centre ~2-3" in a
  print statement.

All sources: Cloudflare Radar + W3Techs (bot fraction, web share), IEA
(data-centre energy, global electricity), Barroso & Hoelzle / SPECpower
(allocation derivation).
"""

import argparse
import json
import urllib.request

# --- Unit helpers -----------------------------------------------------------
J_PER_TWH = 3.6e15               # 1 TWh = 3.6e15 joules
MWH_PER_TWH = 1e6                # 1 TWh = 1e6 MWh
SECONDS_PER_YR = 365.25 * 24 * 3600

# --- Documented inputs (see paper, "The three parameters") ------------------
# IEA, Key Questions on Energy and AI (16 Apr 2026): data-centre electricity
# demand grew 17% in 2025 to 485 TWh, projected to ~950 TWh by 2030. In v1.1
# the 485 was a projection; it is now the IEA's own 2025 outturn.
DC_ENERGY_TOTAL_TWH = 485        # IEA, read 2026-07-22

# IEA, Electricity 2026: global electricity CONSUMPTION 28,200 TWh in 2025
# (33,600 TWh forecast for 2030). Consumption basis, matching the numerator.
# v1.1 used 30,500 TWh, which is undated and looks like a generation-basis
# figure; dividing a consumption numerator by a generation denominator
# understates the share by roughly 8%.
GLOBAL_ELECTRICITY_TWH = 28_200  # IEA, read 2026-07-22. For scale only.

# (1) Energy pool, after carving out non-request workloads (mostly AI training)
POOL_CENTRE_TWH = 235            # request-serving DC slice + server-side network
POOL_LOW_TWH, POOL_HIGH_TWH = 150, 320

# (2) Bot fraction -- frame-dependent range, NOT a point.
# Whole-HTTP: self-pulled from the Cloudflare Radar API on 2026-06-01 with the
# author's own token, trailing 28d: bot 32.787% / human 67.213%. This is a
# first-party measurement, not a press snapshot. Third-party reporting puts the
# Q2-2026 figure near 33.2%, consistent, but not verified at primary here.
BOT_FRAC_CLOUDFLARE = 0.328
# Web-application frame: Imperva (Thales) Bad Bot Report 2026, published
# 2026-04-29, covering calendar 2025: 53% automated, up from 51% in 2024.
BOT_FRAC_IMPERVA = 0.53

# (3) Allocation factor -- marginal energy actually freed on baseload.
# ratio = (1-f)u / [f + (1-f)u], idle f ~0.3-0.5, utilisation u ~0.1-0.5
# => ~0.1 (older HW, low util) to ~0.4-0.5 (modern HW, mid util). Tail -> 1.0 IF
# bots drive capacity provisioning rather than ride spare capacity.
ALLOC_MARGINAL = 0.2             # representative central (the MARGINAL/savings answer)
ALLOC_LOW, ALLOC_HIGH = 0.1, 0.4
ALLOC_AVERAGE = 1.0              # the ATTRIBUTIONAL answer (share of energy used)

# The published headline, stated once here so no row can be mistaken for it.
HEADLINE_ORDER_TWH = 10
HEADLINE_LOW_TWH, HEADLINE_HIGH_TWH = 1, 70

# Bottom-up cross-check inputs -- DERIVED, not asserted (v1.1)
CF_REQ_PER_SEC = 81e6            # Cloudflare Radar whole-network HTTP req/s, as
                                 # cited in v1 (2026-06). Not re-verified at
                                 # primary in v1.2: the Radar API needs a token.
# Cloudflare share of the web, used to scale its traffic to a global figure.
# W3Techs (read 2026-07-22): Cloudflare fronts 24.1% of ALL websites, and 84.0%
# of sites that use a reverse proxy. FRAME CAVEAT, and it is the same trap this
# paper is about: the quantity needed is Cloudflare's share of global HTTP
# REQUESTS, and W3Techs measures WEBSITES. Cloudflare fronts a long tail of
# low-traffic sites, so its request share may sit below its site share. The
# lower bound retains the top of the v1.1 range for that reason.
CF_WEB_SHARE_LOW, CF_WEB_SHARE_HIGH = 0.20, 0.241
J_PER_REQUEST_LOW, J_PER_REQUEST_HIGH = 0.5, 5.0   # OOM engineering estimate (flagged, uncited)

# Economic cross-check inputs
ELECTRICITY_PRICE_PER_MWH = 70
DEFENSIVE_FLOOR_LOW_USD, DEFENSIVE_FLOOR_HIGH_USD = 0.8e9, 1.3e9  # bot-mitigation TAM


def twh(pool, bot_frac, alloc):
    return pool * bot_frac * alloc


def section(title):
    print("\n" + title + "\n" + "-" * len(title))


def waterfall(bot_frac=BOT_FRAC_CLOUDFLARE):
    section("1. TOP-DOWN WATERFALL  (each row adds one defensible choice)")
    rows = [
        ("Naive (illustrative) full DC x web-app bot% x average", DC_ENERGY_TOTAL_TWH, BOT_FRAC_IMPERVA, 1.0),
        ("+ carve the pool (request-serving + network, not training)", POOL_CENTRE_TWH, BOT_FRAC_IMPERVA, 1.0),
        ("+ honest bot frame (Cloudflare whole-HTTP) [ATTRIBUTIONAL]", POOL_CENTRE_TWH, bot_frac, ALLOC_AVERAGE),
        ("+ marginal allocation (energy freed)   [TOP-DOWN CENTRE]", POOL_CENTRE_TWH, bot_frac, ALLOC_MARGINAL),
    ]
    for label, pool, bf, al in rows:
        print(f"  {twh(pool, bf, al):6.1f} TWh/yr   {label}")
    naive = twh(DC_ENERGY_TOTAL_TWH, BOT_FRAC_IMPERVA, 1.0)
    centre = twh(POOL_CENTRE_TWH, bot_frac, ALLOC_MARGINAL)
    attributional = twh(POOL_CENTRE_TWH, bot_frac, ALLOC_AVERAGE)
    print(f"\n  => illustrative naive ~{naive:.0f} TWh  vs  top-down marginal centre "
          f"~{centre:.0f} TWh (~{naive/centre:.0f}x), entirely methodological.")
    print(f"     attributional ('share bots use') ~{attributional:.0f} TWh, larger than the "
          f"marginal centre. Different question.")
    print("     NOTE: neither row is the paper's headline. See the HEADLINE block at the foot.")
    return centre


def full_band(bot_frac_low=BOT_FRAC_CLOUDFLARE):
    section("2. FULL HONEST BAND  (marginal; all three params across their ranges)")
    lo = twh(POOL_LOW_TWH, bot_frac_low, ALLOC_LOW)
    hi = twh(POOL_HIGH_TWH, BOT_FRAC_IMPERVA, ALLOC_HIGH)
    centre = twh(POOL_CENTRE_TWH, bot_frac_low, ALLOC_MARGINAL)
    print(f"  low  = {POOL_LOW_TWH} x {bot_frac_low} x {ALLOC_LOW}  = {lo:.1f} TWh/yr")
    print(f"  high = {POOL_HIGH_TWH} x {BOT_FRAC_IMPERVA} x {ALLOC_HIGH}  = {hi:.1f} TWh/yr")
    print(f"\n  => TOP-DOWN BAND: ~{lo:.0f}-{hi:.0f} TWh/yr  (top-down centre ~{centre:.0f} TWh)")
    print(f"     the top-down centre alone is {centre/GLOBAL_ELECTRICITY_TWH*100:.3f}% of global "
          f"electricity, ONE METHOD, not the headline.")
    return lo, hi, centre


def bottom_up_check(bot_frac=BOT_FRAC_CLOUDFLARE):
    section("3. BOTTOM-UP CROSS-CHECK  (DERIVED from the Cloudflare anchor)")
    cf_bot_req_yr = CF_REQ_PER_SEC * bot_frac * SECONDS_PER_YR
    glob_lo = cf_bot_req_yr / CF_WEB_SHARE_HIGH      # larger web-share -> smaller global multiplier
    glob_hi = cf_bot_req_yr / CF_WEB_SHARE_LOW       # smaller web-share -> larger global multiplier
    print(f"  Cloudflare: {CF_REQ_PER_SEC:.0e} req/s x {bot_frac} bots x {SECONDS_PER_YR:.3e} s/yr")
    print(f"            = {cf_bot_req_yr:.2e} bot req/yr ON CLOUDFLARE")
    print(f"  scale to global by Cloudflare web share {CF_WEB_SHARE_LOW}-{CF_WEB_SHARE_HIGH} "
          f"(W3Techs 2026-07-22; the load-bearing assumption):")
    print(f"            = {glob_lo:.2e} - {glob_hi:.2e} global bot req/yr")
    e_lo = glob_lo * J_PER_REQUEST_LOW / J_PER_TWH
    e_hi = glob_hi * J_PER_REQUEST_HIGH / J_PER_TWH
    # Centre DERIVED, not asserted: mid web share, then both readings of "mid J".
    glob_mid = cf_bot_req_yr / ((CF_WEB_SHARE_LOW + CF_WEB_SHARE_HIGH) / 2)
    j_arith = (J_PER_REQUEST_LOW + J_PER_REQUEST_HIGH) / 2
    j_geom = (J_PER_REQUEST_LOW * J_PER_REQUEST_HIGH) ** 0.5
    c_arith = glob_mid * j_arith / J_PER_TWH
    c_geom = glob_mid * j_geom / J_PER_TWH
    print(f"  x {J_PER_REQUEST_LOW}-{J_PER_REQUEST_HIGH} J/request (OOM estimate, uncited -- flagged)")
    print(f"            = ~{e_lo:.1f}-{e_hi:.1f} TWh/yr")
    print(f"  centre, derived: ~{c_geom:.1f} TWh (geometric mid J) to ~{c_arith:.1f} TWh "
          f"(arithmetic mid J)")
    return e_lo, e_hi, c_arith


def method_gap(top_down_centre, bottom_up_centre):
    section("5. THE GAP BETWEEN THE TWO METHODS  (this is the finding)")
    print(f"  top-down marginal centre  = ~{top_down_centre:.1f} TWh/yr")
    print(f"  bottom-up centre          = ~{bottom_up_centre:.1f} TWh/yr")
    print(f"  => they disagree by ~{top_down_centre/bottom_up_centre:.1f}x on the central value")
    print("     while agreeing on the order of magnitude. Two soft inputs sit under the")
    print("     bottom-up (the global scaling AND J/request), so it is a coarse bracket,")
    print("     not a precise independent corroborator. The disagreement is the result.")


def economic_check(lo_twh, hi_twh):
    section("4. ECONOMIC CROSS-CHECK  (non-circular: built blind, then compared)")
    cost_lo = lo_twh * MWH_PER_TWH * ELECTRICITY_PRICE_PER_MWH
    cost_hi = hi_twh * MWH_PER_TWH * ELECTRICITY_PRICE_PER_MWH
    print(f"  energy bound {lo_twh:.0f}-{hi_twh:.0f} TWh x ${ELECTRICITY_PRICE_PER_MWH}/MWh "
          f"= ${cost_lo/1e9:.2f}-{cost_hi/1e9:.1f}B/yr of electricity")
    print(f"  bot-mitigation market (defensive spend)       "
          f"= ${DEFENSIVE_FLOOR_LOW_USD/1e9:.1f}-{DEFENSIVE_FLOOR_HIGH_USD/1e9:.1f}B/yr")
    print("  => same order of magnitude, BUT different channel (harm-avoided, not power).")
    print("     A coarse sniff-test (flags a 100x error), NOT corroboration of the estimate.")


def headline():
    section("HEADLINE  (the published claim, across BOTH methods)")
    share = HEADLINE_ORDER_TWH / GLOBAL_ELECTRICITY_TWH * 100
    print(f"  Marginal energy of bot web traffic: order ~{HEADLINE_ORDER_TWH} TWh/yr, "
          f"plausibly ~{HEADLINE_LOW_TWH}-{HEADLINE_HIGH_TWH}.")
    print(f"  For scale: ~{HEADLINE_ORDER_TWH} TWh = {share:.3f}% of global electricity "
          f"({GLOBAL_ELECTRICITY_TWH:,} TWh, IEA Electricity 2026, 2025 consumption).")
    naive = twh(DC_ENERGY_TOTAL_TWH, BOT_FRAC_IMPERVA, 1.0)
    print(f"  The illustrative naive ~{naive:.0f} TWh would be "
          f"{naive/GLOBAL_ELECTRICITY_TWH*100:.2f}% of the same denominator.")
    print("  The headline is MARGINAL (energy freed if bots stopped). The attributional")
    print("  ('share bots use') quantity is larger. Both are reported on purpose.")


def live_bot_fraction(token):
    url = ("https://api.cloudflare.com/client/v4/radar/http/summary/"
           "bot_class?dateRange=28d&format=json")
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    summary = data["result"]["summary_0"]
    bot = float(summary["bot"]) / 100.0
    print(f"\n[live] Cloudflare Radar (28d) bot fraction = {bot:.4f}")
    return bot


def main():
    ap = argparse.ArgumentParser(description="Reproduce the v1.2 bot-energy bound.")
    ap.add_argument("--live", action="store_true",
                    help="pull live bot fraction from Cloudflare Radar (needs CF_RADAR_TOKEN)")
    args = ap.parse_args()

    print("=" * 70)
    print("Bot web-traffic energy -- v1.2 reproduction")
    print("=" * 70)

    bot = BOT_FRAC_CLOUDFLARE
    if args.live:
        import os
        token = os.environ.get("CF_RADAR_TOKEN")
        if not token:
            print(f"\n[!] --live set but CF_RADAR_TOKEN not in environment; "
                  f"using the logged {BOT_FRAC_CLOUDFLARE} (self-pulled 2026-06-01).")
        else:
            try:
                bot = live_bot_fraction(token)
            except Exception as e:
                print(f"\n[!] live pull failed ({e}); falling back to the logged "
                      f"{BOT_FRAC_CLOUDFLARE} (self-pulled 2026-06-01).")

    td_centre = waterfall(bot_frac=bot)
    lo, hi, _ = full_band(bot_frac_low=bot)   # full top-down band
    _, _, bu_centre = bottom_up_check(bot_frac=bot)
    economic_check(lo, hi)                     # sniff-test uses the full band, not bottom-up
    method_gap(td_centre, bu_centre)
    headline()

    print("\n" + "=" * 70)
    print("Change any input above and watch the bound move. That movement IS the finding.")
    print("=" * 70)


if __name__ == "__main__":
    main()
