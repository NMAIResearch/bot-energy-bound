#!/usr/bin/env python3
"""
reproduce_v1.3.py: works out the estimates of "Electricity for Web Bots: Two Estimates", version 1.3.

    python3 reproduce_v1.3.py

Needs Python 3 and the CSV files beside it, nothing else. It prints the tables of the paper and compares every calculated
figure of the paper (paper_figures.csv) with its own result. The last line says whether they agree. Exit 0 if they do, 1 if not.

To try another value, change it in inputs.csv and run the program again. It then lists the figures that move.
Written with assistance from Claude, a model of Anthropic.
"""
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
YEAR = 365.25 * 24 * 3600        # seconds in a year
KWH, TWH = 3.6e6, 3.6e15         # joules


def rows(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def mean(values):
    values = list(values)
    return sum(values) / len(values)


def calculate():
    """All results, each as (value, unit, what it is). Shares are in per cent."""
    I = {r["name"]: float(r["value"]) for r in rows("inputs.csv")}
    out = {}

    def put(name, value, unit, what):
        out[name] = (value, unit, what)
        return value

    # 1. The share of bots -------------------------------------------------------------------------------------------
    fixed = rows("cloudflare_fixed_sites_2026.csv")
    days = [r["day"] for r in fixed]

    def bots_until(day, n):
        """Share of bots on the fixed set of websites over the n days that end on this day. The file holds 7-day averages."""
        part = fixed[days.index(day) - n + 1:days.index(day) + 1]
        bots, people = (sum(float(r[c]) for r in part) for c in ("bots_all", "humans_all"))
        return 100 * bots / (bots + people)

    june = put("fixed_june", bots_until("2026-06-01", 28), "%", "bots on a fixed set of websites, 28 days to 1 June 2026")
    november = put("fixed_november", bots_until("2026-11-30", 28), "%", "bots on a fixed set of websites, 28 days to 30 November 2026")
    put("fixed_22_sept", bots_until("2026-09-22", 1), "%", "bots on the fixed set, week to 22 September 2026")
    put("fixed_30_sept", bots_until("2026-09-30", 1), "%", "bots on the fixed set, week to 30 September 2026")
    put("whole_network_from_own_june", 100 * I["bot_share_own_june"] * november / june, "%", "the June reading of the whole network, raised by the same rise")
    bot = I["bot_share_all"]
    put("bot_share", 100 * bot, "%", "share of bots used in both estimates")
    put("verified_part_of_bot_requests", 100 * I["verified_bots_per_week"] / (I["cf_requests_per_s"] * 7 * 86400 * bot), "%", "verified bots in all bot requests on Cloudflare's network")

    put("bots_per_page_request", bot / (I["bot_share_pages"] * I["page_share_of_requests"]), "requests", "bot requests for each one that fetches a page")

    # 2. Electricity per request, measured ---------------------------------------------------------------------------
    cooling = I["pue_world_2025"]
    hours = [(r["hour_utc"], float(r["watts_all_servers"]), float(r["requests_per_s_text"]) + float(r["requests_per_s_media"])) for r in rows("wikimedia_hourly.csv")]
    year = [h for h in hours if "2025-12-01" <= h[0][:10] <= "2026-11-30"]
    nov = [h for h in hours if h[0][:7] == "2026-11"]
    if (len(year), len(nov)) != (8760, 720):
        sys.exit("wikimedia_hourly.csv: an hour is missing")
    watts = put("wm_watts_year", mean(w for _, w, _ in year), "W", "Wikimedia, all servers, December 2025 to November 2026")
    requests = put("wm_requests_year", mean(q for _, _, q in year), "requests/s", "Wikimedia, requests answered, the same twelve months")
    put("wm_joules_plug", watts / requests, "J", "per request, at the servers")
    average = put("wm_joules", watts / requests * cooling, "J", "per request, with cooling and power supply")
    views = sum(float(r["all_agents"]) for r in rows("wikimedia_pageviews.csv") if "2025-12" <= r["month"] <= "2026-11")
    put("wm_joules_per_view_2024", I["wm_kwh_per_million_views_2024"] * KWH / 1e6, "J", "per page view, from Wikimedia's report for 2024")
    per_view = put("wm_joules_per_view_year", watts * 8760 * 3600 * cooling / views, "J", "per page view, from the live data")
    put("wm_requests_per_view", requests * 8760 * 3600 / views, "requests", "per page view")
    groups = rows("wikimedia_groups_nov2026.csv")
    servers = put("wm_servers", sum(int(r["servers_on_15_nov"] or 0) for r in groups), "servers", "Wikimedia, servers that report their power")
    power_nov, requests_nov = mean(w for _, w, _ in nov), put("wm_requests_nov", mean(q for _, _, q in nov), "requests/s", "Wikimedia, requests answered, November 2026")
    cache = put("wm_cache_watts", sum(float(r["mean_watts"]) for r in groups if r["group"] in ("cache_text", "cache_upload")), "W", "Wikimedia, cache servers, November 2026")
    put("wm_joules_cache", cache / requests_nov, "J", "per request, cache servers only")
    core = put("wm_core_watts", power_nov - cache, "W", "Wikimedia, servers behind the cache, November 2026")
    origin = [(r["time_utc"], float(r["requests_per_s_reaching_the_core"])) for r in rows("wikimedia_origin_nov2026.csv")]
    requests_core = put("wm_requests_core", mean(q for _, q in origin), "requests/s", "Wikimedia, requests that reach the servers behind the cache")
    put("wm_joules_core", core / requests_core, "J", "per request that reaches the servers behind the cache")
    put("wm_cache_answers", 100 * (1 - requests_core / requests_nov), "%", "of Wikimedia's requests are answered by the cache servers themselves")
    heavy = put("wm_joules_heavy", (core / requests_core + cache / requests_nov) * cooling, "J", "a request that no cache can answer, with cooling")
    osm = rows("openstreetmap_nov2026.csv")
    osm_watts = put("osm_watts", mean(float(r["watts_own_servers"]) for r in osm), "W", "OpenStreetMap, its own servers, November 2026")
    osm_own = put("osm_requests_own", mean(float(r["requests_per_s_own_servers"]) for r in osm), "requests/s", "OpenStreetMap, requests that reach its own servers")
    osm_edge = mean(float(r["requests_per_s_delivery_network"]) for r in osm)
    put("osm_servers", max(int(r["servers_with_power"]) for r in osm), "servers", "OpenStreetMap, servers that report their power")
    put("osm_joules_own", osm_watts / osm_own, "J", "per request that reaches OpenStreetMap's own servers")
    put("cf_requests_2025", I["cf_requests_per_s_2025"], "requests/s", "Cloudflare, requests answered in 2025")
    cloudflare = put("cf_joules_2025", I["cf_energy_2025"] * 1e6 * KWH / (I["cf_requests_per_s_2025"] * YEAR), "J", "per request, Cloudflare, all its services, 2025")
    put("cf_megawatts_2025", I["cf_energy_2025"] * 1e9 / 8760, "W", "Cloudflare, mean power in 2025")
    light = put("light_joules", (osm_watts / osm_edge + cloudflare) * cooling, "J", "OpenStreetMap's average with a delivery network like Cloudflare's, with cooling")
    put("lab_lightest", I["lab_lightest_mwh"] * 3.6, "J", "laboratory: logging a user out")
    put("lab_heaviest", I["lab_heaviest_mwh"] * 3.6, "J", "laboratory: logging a user in")
    march = mean(q for t, _, q in hours if t[:7] == "2026-03") * 86400
    bots_wm = I["wm_blocked_per_day"] / I["wm_blocked_share_of_bots"] / march
    put("wm_bot_share_requests", 100 * bots_wm, "%", "bots in Wikimedia's requests, March 2026")
    bots_power = (bots_wm * cache + I["wm_bot_share_of_core"] * core) / (cache + core)
    put("wm_bot_part_of_power", 100 * bots_power, "%", "bots' part of the electricity of Wikimedia's servers")
    a_bot = put("wm_joules_bot", bots_power * (cache + core) / (bots_wm * requests_nov) * cooling, "J", "per bot request at Wikimedia, with cooling")

    # 3. The higher estimate: a share of data centres and networks ---------------------------------------------------
    s_low, s_high, n_low, n_high = I["pool_servers_low"], I["pool_servers_high"], I["pool_networks_low"], I["fixed_networks_2023"]
    low, high = november / 100, I["bot_share_web_applications"]
    pool = put("pool", (s_low + s_high + n_low + n_high) / 2, "TWh", "electricity behind web requests, middle")
    put("pool_low", s_low + n_low, "TWh", "electricity behind web requests, low")
    put("pool_high", s_high + n_high, "TWh", "electricity behind web requests, high")
    put("share_web_applications", 100 * high, "%", "share of bots in web applications")
    put("dc_total_2025", I["dc_total_2025"], "TWh", "all data centres")
    put("quick_sum", I["dc_total_2025"] * high, "TWh", "shortcut: all data centres, share in web applications")
    put("shortcut_pool", pool * high, "TWh", "only work that answers web requests, plus fixed networks")
    down = put("down_used", pool * bot, "TWh", "higher estimate, middle")
    put("down_used_low", (s_low + n_low) * low, "TWh", "higher estimate, low")
    put("down_used_high", (s_high + n_high) * high, "TWh", "higher estimate, high")
    down_servers = put("down_used_servers", (s_low + s_high) / 2 * bot, "TWh", "higher estimate, servers only")
    put("down_used_servers_low", s_low * low, "TWh", "higher estimate, servers only, low")
    put("down_used_servers_high", s_high * high, "TWh", "higher estimate, servers only, high")
    put("down_used_networks", (n_low + n_high) / 2 * bot, "TWh", "higher estimate, networks only")

    # 4. The lower estimate: requests times measured electricity -----------------------------------------------------
    c_low, c_high = I["cf_share_low"], float(rows("w3techs_cloudflare_websites.csv")[-1]["share_of_websites_percent"]) / 100
    c_mid = (c_low + c_high) / 2
    put("cf_share_high", 100 * c_high, "%", "websites behind Cloudflare, 24 December 2026")
    put("crawl_pages", 100 * I["crawl_cdn_pages"] * I["crawl_cf_pages"], "%", "Cloudflare's part of requests for pages in a crawl of July 2025")
    put("crawl_third", 100 * I["crawl_cdn_third"] * I["crawl_cf_third"], "%", "Cloudflare's part of requests to third parties in the same crawl")
    put("crawl_subdomain", 100 * I["crawl_cdn_subdomain"] * I["crawl_cf_subdomain"], "%", "Cloudflare's part of requests to sub-domains in the same crawl")
    put("bots_cf_per_s", I["cf_requests_per_s"] * bot, "requests/s", "bot requests on Cloudflare's network")
    n_cf = I["cf_requests_per_s"] * bot * YEAR
    n = put("bots_world", n_cf / c_mid, "requests", "bot requests a year, worldwide, middle")
    put("bots_world_low", n_cf / c_high, "requests", "bot requests a year, worldwide, low")
    put("bots_world_high", n_cf / c_low, "requests", "bot requests a year, worldwide, high")
    up = put("up_used", n * average / TWH, "TWh", "lower estimate, average request")
    up_bots = put("up_used_bots", n * a_bot / TWH, "TWh", "lower estimate, heavier bot request")
    put("up_used_low", n_cf / c_high * light / TWH, "TWh", "lower estimate, low")
    put("up_used_high", n_cf / c_low * heavy / TWH, "TWh", "lower estimate, high")
    put("up_used_pages", I["cf_requests_per_s"] * YEAR / c_mid * I["page_share_of_requests"] * I["bot_share_pages"] * per_view / TWH, "TWh", "if every page that a bot fetches cost a whole Wikimedia page view")
    put("up_used_share10", n_cf / 0.10 * average / TWH, "TWh", "lower estimate if Cloudflare handled 10% of all requests")
    put("ranges_meet_share", 100 * c_low * out["up_used_high"][0] / out["down_used_servers_low"][0], "%", "Cloudflare's part of all requests at which the two ranges for servers would meet")
    put("up_part_of_world_bots", 100 * up_bots / I["world_electricity_2025"], "%", "lower estimate, heavier bot request, in world electricity")

    # 5. The gap -----------------------------------------------------------------------------------------------------
    need = put("need_servers", down_servers * TWH / n, "J", "per bot request that the higher estimate needs at the servers")
    put("gap_servers", down_servers / up, "times", "servers only: higher against lower, average request")
    put("gap_servers_bots", down_servers / up_bots, "times", "servers only: higher against lower, heavier bot request")
    everything = put("all_requests_twh", up / bot, "TWh", "all web requests, bots and people, at Wikimedia's average")
    put("all_requests_part", 100 * everything / I["dc_conventional_2025"], "%", "the same in the electricity of conventional data centres")
    put("wm_requests_per_server", requests / servers, "requests/s", "for each server of Wikimedia")
    put("need_requests_per_server", watts / servers * cooling / need, "requests/s", "for each such server at which the higher estimate would hold")
    put("small_site_joules_visitor", I["small_site_kwh"] * KWH / I["small_site_visitors"], "J", "per visitor, a small website on its own mini-computer")

    # 6. How far power follows the load, and what stopping bots would save --------------------------------------------
    clock = {}
    for t, w, q in nov:
        clock.setdefault(t[11:13], []).append((q, w))
    day = [(mean(q for q, _ in v), mean(w for _, w in v)) for v in clock.values()]
    put("day_requests_low", min(q for q, _ in day), "requests/s", "Wikimedia, average day in November 2026, quietest hour")
    put("day_requests_high", max(q for q, _ in day), "requests/s", "the same, busiest hour")
    put("day_watts_low", min(w for _, w in day), "W", "the same, lowest power")
    put("day_watts_high", max(w for _, w in day), "W", "the same, highest power")
    power_at = {t: w for t, w, _ in nov}
    pairs = [(q, power_at[t]) for t, q in origin]
    mq, mw = mean(q for q, _ in pairs), mean(w for _, w in pairs)
    slope = sum((q - mq) * (w - mw) for q, w in pairs) / sum((q - mq) ** 2 for q, _ in pairs)
    follow = slope * mq / mw
    put("follow_core_ten", 10 * follow, "%", "more power for 10% more requests that reach the servers behind the cache")
    put("wm_less_power", 100 * I["wm_bot_share_of_core"] * follow, "%", "less power at Wikimedia without bots")
    saved = I["wm_bot_share_of_core"] * follow / bots_power
    put("saved_part_measured", 100 * saved, "%", "of the electricity bots use would be saved if servers stay on and follow the traffic as at Wikimedia")
    put("up_saved", up * saved, "TWh", "saved, lower estimate, average request")
    put("up_saved_bots", up_bots * saved, "TWh", "saved, lower estimate, heavier bot request")
    put("down_saved_servers", down_servers * saved, "TWh", "saved, higher estimate, servers only")

    def server_model(idle, load):
        """Part of a server's electricity that follows its load, if power rises in a straight line from idle to full load."""
        return 100 * (1 - idle) * load / (idle + (1 - idle) * load)

    model = [server_model(i, u) for i in (I["lbnl_idle_low"], I["lbnl_idle_high"]) for u in (I["lbnl_load_low"], I["lbnl_load_high"])]
    put("saved_part_model_low", min(model), "%", "of a server's electricity follows its load, model, low")
    put("saved_part_model_high", max(model), "%", "of a server's electricity follows its load, model, high")

    # 7. Two comparisons ----------------------------------------------------------------------------------------------
    put("down_co2", down * I["power_co2"] / I["world_electricity_2025"], "Mt CO2", "higher estimate at the world average for power generation")
    put("down_co2_part", 100 * down * I["power_co2"] / I["world_electricity_2025"] / I["fuel_co2_2025"], "%", "the same in the CO2 from burning fuels in 2025")
    put("ai_answer_low", I["ai_answer_low_wh"] * 3600, "J", "one answer of an AI model, 2025, low")
    put("ai_answer_high", I["ai_answer_high_wh"] * 3600, "J", "one answer of an AI model, 2025, high")
    return out


def show(title, lines):
    print(f"\n{title}\n{'-' * len(title)}")
    for line in lines:
        print("  " + line)


def compare(results):
    """Each printed figure against the result, at the precision in which the paper prints it."""
    wrong = []
    figures = rows("paper_figures.csv")
    for r in figures:
        value, unit, _ = results[r["result"]]
        if unit != r["unit"] or abs(value - float(r["value"])) > float(r["rounded_to"]) / 2 * 1.000001:
            wrong.append(f"{r['place']}: {r['what']}: the paper has {r['printed']}, the program {value:,.4g} {unit}")
    return len(figures), wrong


def main():
    r = calculate()
    v = {k: x[0] for k, x in r.items()}
    line = "{:86s}{:32s}{:>12s}{:>9s}{:>8s}".format
    show("Electricity per request, at the servers", [
        line("What was measured", "Period", "Requests/s", "Power", "Joules"),
        line("Cloudflare, all its services", "2025", f"{v['cf_requests_2025'] / 1e6:.0f} million", f"{v['cf_megawatts_2025'] / 1e6:.0f} MW", f"{v['cf_joules_2025']:.2f}"),
        line("Wikimedia, cache servers", "November 2026", f"{round(v['wm_requests_nov'], -3):,.0f}", f"{v['wm_cache_watts'] / 1e3:.0f} kW", f"{v['wm_joules_cache']:.2f}"),
        line(f"Wikimedia, all {v['wm_servers']:,} servers", "December 2025 to November 2026", f"{round(v['wm_requests_year'], -3):,.0f}", f"{v['wm_watts_year'] / 1e3:.0f} kW", f"{v['wm_joules_plug']:.1f}"),
        line("Wikimedia, servers behind the cache, per request that reaches them", "November 2026", f"{round(v['wm_requests_core'], -3):,.0f}", f"{v['wm_core_watts'] / 1e3:.0f} kW", f"{v['wm_joules_core']:.0f}"),
        line(f"OpenStreetMap, {v['osm_servers']} servers with a power reading, per request that reaches its servers", "November 2026", f"{round(v['osm_requests_own'], -2):,.0f}", f"{v['osm_watts'] / 1e3:.1f} kW", f"{v['osm_joules_own']:.1f}"),
        f"With cooling: {v['wm_joules']:.1f} joules for an average request at Wikimedia, {v['wm_joules_bot']:.1f} for a bot's, {v['wm_joules_heavy']:.0f} if no cache can answer."])
    show("Lower estimate: requests times measured electricity", [
        f"{v['bots_world']:.2g} bot requests a year ({v['bots_world_low']:.2g} to {v['bots_world_high']:.2g})",
        f"{v['up_used']:.1f} TWh a year for average requests, {v['up_used_bots']:.1f} for heavier bot requests; range {v['up_used_low']:.0f} to {v['up_used_high']:.0f}"])
    line = "{:60s}{:>18s}{:>18s}{:>14s}".format
    apps, bots = f"{v['share_web_applications']:.0f}%", f"{v['bot_share']:.1f}%"
    show("Higher estimate: a share of data centres and networks", [
        line("Step", "Electricity (TWh)", "x Share of bots", "= TWh a year"),
        line("Shortcut: all data centres, share in web applications", f"{v['dc_total_2025']:.0f}", apps, f"{v['quick_sum']:.0f}"),
        line("Only work that answers web requests, plus fixed networks", f"{v['pool']:.0f}", apps, f"{v['shortcut_pool']:.0f}"),
        line("Share of bots in all requests", f"{v['pool']:.0f}", bots, f"{v['down_used']:.0f}"),
        line("Range", f"{v['pool_low']:.0f} to {v['pool_high']:.0f}", f"{v['fixed_november']:.1f}% to {apps}", f"{v['down_used_low']:.0f} to {v['down_used_high']:.0f}"),
        f"For servers alone: {v['down_used_servers']:.0f} TWh, range {v['down_used_servers_low']:.0f} to {v['down_used_servers_high']:.0f}."])
    show("The gap, for servers alone", [
        f"the higher estimate is {v['gap_servers_bots']:.1f} to {v['gap_servers']:.1f} times the lower and needs {v['need_servers']:.0f} J for each bot request"])
    show("Saved if every bot stopped, the servers stayed on and their power followed the traffic as at Wikimedia", [
        f"{v['up_saved']:.1f} to {v['up_saved_bots']:.1f} TWh a year by the lower estimate, {v['down_saved_servers']:.0f} by the higher; {v['saved_part_measured']:.0f}% of what bots use",
        f"A model of a single server gives {v['saved_part_model_low']:.0f}% to {v['saved_part_model_high']:.0f}%."])
    count, wrong = compare(r)
    print()
    for line in wrong:
        print("DIFFERENT  " + line)
    print(f"All {count} calculated figures of the paper agree with the data." if not wrong else f"{len(wrong)} of {count} calculated figures of the paper do not agree with the data.")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
