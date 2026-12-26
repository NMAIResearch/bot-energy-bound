#!/usr/bin/env python3
"""
collect.py: where the seven data files of this package come from, and how they were made.

    python3 collect.py --addresses        prints the name and the public address of every answer that was saved
    python3 collect.py SAVED OUT          turns a folder of saved answers into the data files

Every address answers without an account. The answers were saved on 24 December 2026 and are not part of this package. Wikimedia's
service keeps its readings for about 14 months and accepts at most 375 days in one query; ask it slowly, it is a public service.
Nothing is estimated here. Times are UTC. Needs Python 3 and nothing else.
Written with assistance from Claude, a model of Anthropic.
"""
import csv
import datetime
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlencode

UTC = datetime.timezone.utc
WIKIMEDIA = "https://grafana.wikimedia.org/api/datasources/proxy/uid/PA7DE9A562EF40E24/api/v1/query_range?"
OSM = "https://prometheus.openstreetmap.org/api/datasources/proxy/uid/oCW3xcdMz/api/v1/query_range?"
VIEWS = "https://wikimedia.org/api/rest_v1/metrics/pageviews/aggregate/all-projects/all-access/"
POWER = "sum(ipmi_dcmi_power_consumption_watts)"
REQUESTS = 'sum(cluster_code:haproxy_frontend_http_responses_total:rate5m{cluster=~"cache_text|cache_upload"}) by (cluster)'
ORIGIN = 'sum(rate(trafficserver_backend_requests_seconds_count{backend!~"localhost|127.0.0.1"}[5m])) by (cluster)'
NOV = ("2026-11-01T00:00:00Z", "2026-11-30T23:00:00Z")
MONTHS = ("2025-12", "2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10")
WEEKS = (("01T03", "07T21"), ("08T03", "14T21"), ("15T03", "21T21"), ("22T03", "28T21"))


def query(base, text, start, end, step):
    return base + urlencode({"query": text, "start": start, "end": end, "step": step})


def month_end(month):
    y, m = map(int, month.split("-"))
    return (datetime.datetime(y + m // 12, m % 12 + 1, 1) - datetime.timedelta(hours=1)).strftime("%Y-%m-%dT%H:00:00Z")


def addresses():
    """name of the saved answer: its public address"""
    a = {"wikimedia_power_2025": query(WIKIMEDIA, POWER, "2025-01-01T00:00:00Z", "2026-01-01T00:00:00Z", 3600)}
    for m in MONTHS:
        a[f"wikimedia_power_{m}"] = query(WIKIMEDIA, POWER, m + "-01T00:00:00Z", month_end(m), 3600)
    a["wikimedia_power_2026-11"] = query(WIKIMEDIA, POWER, *NOV, 3600)
    a["wikimedia_requests_2025"] = query(WIKIMEDIA, REQUESTS, "2025-01-01T00:00:00Z", "2026-01-01T00:00:00Z", 3600)
    a["wikimedia_requests_2026"] = query(WIKIMEDIA, REQUESTS, "2026-01-01T00:00:00Z", "2026-12-24T00:00:00Z", 3600)
    a["wikimedia_groups"] = query(WIKIMEDIA, POWER + " by (cluster)", *NOV, 21600)
    a["wikimedia_servers"] = query(WIKIMEDIA, "count(ipmi_dcmi_power_consumption_watts) by (cluster)", "2026-11-15T00:00:00Z", "2026-11-15T01:00:00Z", 3600)
    for k, (s, e) in enumerate(WEEKS, 1):
        a[f"wikimedia_origin_{k}"] = query(WIKIMEDIA, ORIGIN, f"2026-11-{s}:00:00Z", f"2026-11-{e}:00:00Z", 21600)
    for y in (2024, 2025, 2026):
        for who in ("user", "spider", "automated", "all-agents"):
            a[f"wikimedia_views_{y}_{who}"] = f"{VIEWS}{who}/monthly/{y}010100/" + ("2026120100" if y == 2026 else f"{y + 1}010100")
    a["osm_power_controller"] = query(OSM, "ipmi_dcmi_power_consumption_watts", *NOV, 21600)
    a["osm_power_meter"] = query(OSM, 'node_hwmon_power_average_watt{chip="lnxsybus:00_acpi000d:00"}', *NOV, 21600)
    a["osm_own_requests"] = query(OSM, "sum(rate(apache_accesses_total[5m])) by (instance)", *NOV, 21600)
    a["osm_network_requests"] = query(OSM, "sum(rate(fastly_rt_requests_total[5m])) by (service_name)", *NOV, 21600)
    a["osm_network_passed_on"] = query(OSM, "sum(rate(fastly_rt_origin_fetches_total[5m])) by (service_name)", *NOV, 21600)
    a["cloudflare_traffic"] = "https://radar.cloudflare.com/year-in-review/2026/data/traffic.WW.json"
    a["w3techs"] = "https://w3techs.com/technologies/history_overview/proxy/all"
    return a


def stamp(t):
    return datetime.datetime.fromtimestamp(int(float(t)), UTC).strftime("%Y-%m-%dT%H:%MZ")


def convert(saved, out):
    def series(name):
        d = json.loads((saved / name).read_text(encoding="utf-8"))
        if d["status"] != "success":
            sys.exit(f"{name}: the service answered with an error")
        return d["data"]["result"]

    def summed(*names):
        """one total for each time, over all parts of the answers"""
        q = {}
        for n in names:
            for s in series(n):
                for t, v in s["values"]:
                    q[int(t)] = q.get(int(t), 0) + float(v)
        return q

    def write(name, head, lines):
        with open(out / name, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(head)
            w.writerows(lines)
        print(f"{name}: {len(lines)} rows")

    # Wikimedia: power of all servers and requests answered, hour by hour, November 2025 to November 2026
    power, requests = {}, {}
    for n in ["2025", *MONTHS, "2026-11"]:
        for t, v in series(f"wikimedia_power_{n}")[0]["values"]:
            power[int(t)] = float(v)
    for n in ("2025", "2026"):
        for s in series(f"wikimedia_requests_{n}"):
            for t, v in s["values"]:
                if v != "NaN":
                    requests.setdefault(int(t), {})[s["metric"]["cluster"]] = float(v)
    first, last = (int(datetime.datetime(*d, tzinfo=UTC).timestamp()) for d in ((2025, 11, 1), (2026, 11, 30, 23)))
    write("wikimedia_hourly.csv", ["hour_utc", "watts_all_servers", "requests_per_s_text", "requests_per_s_media"],
          [[stamp(t), round(power[t]), round(requests[t]["cache_text"], 1), round(requests[t]["cache_upload"], 1)] for t in range(first, last + 1, 3600) if t in power and len(requests.get(t, {})) == 2])

    # Wikimedia: mean power of each group of servers in November 2026, readings every six hours
    servers = {s["metric"].get("cluster"): s["values"][0][1] for s in series("wikimedia_servers")}
    lines = []
    for s in series("wikimedia_groups"):
        v = [float(x) for _, x in s["values"]]
        lines.append([s["metric"].get("cluster"), servers.get(s["metric"].get("cluster"), ""), len(v), round(sum(v) / 120, 1)])
    write("wikimedia_groups_nov2026.csv", ["group", "servers_on_15_nov", "readings", "mean_watts"], sorted(lines, key=lambda r: -r[3]))

    # Wikimedia: requests that the cache passed on, every six hours, 1 to 28 November 2026
    write("wikimedia_origin_nov2026.csv", ["time_utc", "requests_per_s_reaching_the_core"], [[stamp(t), round(v, 1)] for t, v in sorted(summed(*(f"wikimedia_origin_{k}" for k in (1, 2, 3, 4))).items())])

    # Wikimedia: page views by month and kind of reader
    views = {}
    for y in (2024, 2025, 2026):
        for who in ("user", "spider", "automated", "all-agents"):
            for i in json.loads((saved / f"wikimedia_views_{y}_{who}").read_text(encoding="utf-8"))["items"]:
                if i["timestamp"][:4] == str(y):
                    views.setdefault(i["timestamp"][:6], {})[who] = i["views"]
    write("wikimedia_pageviews.csv", ["month", "user", "spider", "automated", "all_agents"], [[f"{m[:4]}-{m[4:]}", r["user"], r["spider"], r["automated"], r["all-agents"]] for m, r in sorted(views.items())])

    # OpenStreetMap: one power reading for each server, its management controller's or, where that is silent, its power meter's
    watts = {}
    for n in ("osm_power_meter", "osm_power_controller"):
        for s in series(n):
            for t, v in s["values"]:
                if float(v) >= 30:
                    watts.setdefault(int(t), {})[s["metric"]["instance"]] = float(v)
    own, edge, passed = (summed(n) for n in ("osm_own_requests", "osm_network_requests", "osm_network_passed_on"))
    write("openstreetmap_nov2026.csv", ["time_utc", "servers_with_power", "watts_own_servers", "requests_per_s_own_servers", "requests_per_s_delivery_network", "requests_per_s_passed_on"],
          [[stamp(t), len(watts[t]), round(sum(watts[t].values())), round(own[t], 1), round(edge[t], 1), round(passed[t], 1)] for t in sorted(watts) if t in own and t in edge and t in passed])

    # Cloudflare: requests on a fixed set of websites, 7-day averages, 1 = the busiest day
    d = json.loads((saved / "cloudflare_traffic").read_text(encoding="utf-8"))
    a, h = d["requests"], d["requests_html"]
    write("cloudflare_fixed_sites_2026.csv", ["day", "humans_all", "bots_all", "humans_pages", "bots_pages"], [[stamp(t)[:10], *r] for t, *r in zip(a["time"], a["humans"], a["bots"], h["humans"], h["bots"])])

    # W3Techs: Cloudflare's share of all websites on the first of each month and on 24 December 2026
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", (saved / "w3techs").read_text(encoding="utf-8", errors="replace")))
    shares = re.search(r"Cloudflare ((?:\d+\.\d% ?){14})", text)[1].split()
    write("w3techs_cloudflare_websites.csv", ["day", "share_of_websites_percent"], [[d, x.strip("%")] for d, x in zip(["2025-12-01"] + [f"2026-{m:02d}-01" for m in range(1, 13)] + ["2026-12-24"], shares)])


if __name__ == "__main__":
    if sys.argv[1:] == ["--addresses"]:
        for name, address in addresses().items():
            print(f"{name}\t{address}")
    elif len(sys.argv) == 3 and all(Path(x).is_dir() for x in sys.argv[1:]):
        convert(Path(sys.argv[1]), Path(sys.argv[2]))
    else:
        sys.exit(__doc__)
