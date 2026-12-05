#!/usr/bin/env python3
"""Re-run of the 30 Oct Search Console audit (read-only).

  gsc-audit-rerun.py inspect OUTDIR   URL Inspection: live sitemap + 30 Oct URL set
  gsc-audit-rerun.py perf OUTDIR      L28/P28/baseline performance, fixed pairs

Key path comes from GSC_KEY or the default below. Never print it.
"""
import ast, csv, os, re, socket, sys, time, datetime as dt, urllib.request
from concurrent.futures import ThreadPoolExecutor

# IPv6 to googleapis times out on this machine; force IPv4.
_gai = socket.getaddrinfo
socket.getaddrinfo = lambda h, p, f=0, *a, **k: _gai(h, p, socket.AF_INET, *a, **k)
socket.setdefaulttimeout(30)

from google.oauth2 import service_account
from googleapiclient.discovery import build

KEY = os.environ.get("GSC_KEY", "/Users/thunderbolt/Downloads/rahil-jain-defd2457949c.json")
SITE = "sc-domain:shilikajain.com"
BASE = "https://www.shilikajain.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_CSV = os.path.join(ROOT, "data/gsc-audit/2026-10-30/url-inspection.csv")
BASE_L28 = (dt.date(2026, 10, 1), dt.date(2026, 10, 28))
JUNK = re.compile(r'@gmail\.com|-site:|site:|after:|before:|[0-9a-f]{16,}|<|>|respond in english')

mode, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
creds = service_account.Credentials.from_service_account_file(
    KEY, scopes=["https://www.googleapis.com/auth/webmasters.readonly"])


def client():
    return build("searchconsole", "v1", credentials=creds, cache_discovery=False)


def write(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def sitemap(url):
    req = urllib.request.Request(url, headers={"User-Agent": "seo-audit"})
    xml = urllib.request.urlopen(req, timeout=60).read().decode()
    locs = [m.replace("&amp;", "&") for m in re.findall(r"<loc>\s*(.*?)\s*</loc>", xml)]
    if "<sitemapindex" in xml:
        return [u for s in locs for u in sitemap(s)]
    return locs


def inspect_url(url):
    c, err = client(), ""
    for _ in range(3):
        try:
            r = c.urlInspection().index().inspect(
                body={"inspectionUrl": url, "siteUrl": SITE}).execute()
            s = r["inspectionResult"]["indexStatusResult"]
            return [url, s.get("coverageState", ""), s.get("lastCrawlTime", ""),
                    s.get("pageFetchState", ""), s.get("userCanonical", ""),
                    s.get("googleCanonical", "")]
        except Exception as e:
            err = type(e).__name__
            time.sleep(3)
    return [url, "ERROR " + err, "", "", "", ""]


if mode == "inspect":
    live = set(sitemap(BASE + "/sitemap.xml"))
    old = {r["url"] for r in csv.DictReader(open(BASE_CSV))}
    urls = sorted(live | old)
    print(f"sitemap {len(live)}, baseline {len(old)}, union {len(urls)}", flush=True)
    with ThreadPoolExecutor(12) as ex:
        res = []
        for i, row in enumerate(ex.map(inspect_url, urls), 1):
            res.append(row + [int(row[0] in live), int(row[0] in old)])
            if i % 100 == 0:
                print(i, flush=True)
    write("url-inspection.csv", ["url", "coverage", "last_crawl", "fetch", "user_canonical",
                                 "google_canonical", "in_sitemap", "in_baseline"], res)
    print(f"done {len(res)}")
    sys.exit()

svc = client()


def query(s, e, dims, final=True):
    rows, off = [], 0
    while True:
        body = {"startDate": str(s), "endDate": str(e), "dimensions": dims, "type": "web",
                "rowLimit": 25000, "startRow": off}
        if final:
            body["dataState"] = "final"
        r = svc.searchanalytics().query(siteUrl=SITE, body=body).execute().get("rows", [])
        rows += r
        if len(r) < 25000:
            return rows
        off += 25000


today = dt.date.today()
end = max(dt.date.fromisoformat(r["keys"][0])
          for r in query(today - dt.timedelta(days=12), today, ["date"]))
W = {"base": BASE_L28,
     "p28": (end - dt.timedelta(days=55), end - dt.timedelta(days=28)),
     "l28": (end - dt.timedelta(days=27), end)}
for k, (s, e) in W.items():
    print(k, s, e)

# Fixed pairs: reuse the definitions in gsc-weekly.py without running it.
src = open(os.path.join(ROOT, "scripts/gsc-weekly.py")).read()
PAIRS = ast.literal_eval(re.search(r"PAIRS = (\[.*?\n\])", src, re.S).group(1))

data = {}
for k, (s, e) in W.items():
    d = {
        "tot": query(s, e, [])[0],
        "pages": {r["keys"][0]: r for r in query(s, e, ["page"])},
        "queries": {r["keys"][0]: r for r in query(s, e, ["query"])},
        "qp": {tuple(r["keys"]): r for r in query(s, e, ["query", "page"])},
        "dev": {r["keys"][0]: r for r in query(s, e, ["device"])},
        "country": {r["keys"][0]: r for r in query(s, e, ["country"])},
    }
    data[k] = d
    t, home = d["tot"], d["pages"].get(BASE + "/", {"clicks": 0, "impressions": 0})
    print(f"\n[{k}] clicks {t['clicks']} impr {t['impressions']} ctr {100*t['ctr']:.2f}% pos {t['position']:.1f}")
    print(f"  non-home clicks {t['clicks']-home['clicks']}  home {home['clicks']}/{home['impressions']}")
    for dev, r in d["dev"].items():
        print(f"  {dev} {r['clicks']}/{r['impressions']} ctr {100*r['ctr']:.2f}% pos {r['position']:.1f}")
    for c in ["usa", "ind", "are", "gbr", "sgp", "kor"]:
        r = d["country"].get(c, {"clicks": 0, "impressions": 0})
        print(f"  {c} {r['clicks']}/{r['impressions']}")
    b = {"normal": [0, 0, 0], "long": [0, 0, 0], "junk": [0, 0, 0], "brand": [0, 0, 0]}
    for q, r in d["queries"].items():
        key = "junk" if JUNK.search(q) else "long" if len(q.split()) >= 8 else "normal"
        for key in [key] + (["brand"] if "shilika" in q else []):
            b[key][0] += 1
            b[key][1] += r["impressions"]
            b[key][2] += r["clicks"]
    print("  query mix [queries, impr, clicks]", b)

# Like for like: every query+page pair present in both windows.
for k in ["base", "p28"]:
    both = [x for x in data["l28"]["qp"] if x in data[k]["qp"] and not JUNK.search(x[0])]
    if both:
        a = sum(data[k]["qp"][x]["position"] for x in both) / len(both)
        z = sum(data["l28"]["qp"][x]["position"] for x in both) / len(both)
        up = sum(data["l28"]["qp"][x]["position"] < data[k]["qp"][x]["position"] - 0.5 for x in both)
        dn = sum(data["l28"]["qp"][x]["position"] > data[k]["qp"][x]["position"] + 0.5 for x in both)
        print(f"\ncommon pairs {k}->l28: n={len(both)} pos {a:.1f}->{z:.1f} better {up} worse {dn}")

pair_rows = []
for q, path, _ in PAIRS:
    row = [q, path]
    for k in W:
        r = data[k]["qp"].get((q, BASE + path))
        row += [round(r["position"], 1), r["impressions"], r["clicks"]] if r else ["", 0, 0]
    pair_rows.append(row)
cols = [f"{m}_{k}" for k in W for m in ["pos", "impr", "clicks"]]
write("fixed-pairs.csv", ["query", "page"] + cols, pair_rows)

for name, field in [("pages-l28.csv", "pages"), ("queries-l28.csv", "queries")]:
    keys = set().union(*(data[k][field] for k in W))
    rows = []
    for key in keys:
        row = [key]
        for k in W:
            r = data[k][field].get(key)
            row += [r["clicks"], r["impressions"], round(r["position"], 1)] if r else [0, 0, ""]
        rows.append(row)
    rows.sort(key=lambda r: (-r[8], -r[2], r[0]))
    write(name, [field[:-1] if field == "pages" else "query"] +
          [f"{m}_{k}" for k in W for m in ["clicks", "impr", "pos"]], rows)

weeks = {}
for r in query(dt.date(2026, 10, 5), end, ["date"]):
    d = dt.date.fromisoformat(r["keys"][0])
    w = weeks.setdefault(d - dt.timedelta(days=d.weekday()), [0, 0, 0.0, 0])
    w[0] += r["clicks"]
    w[1] += r["impressions"]
    w[2] += r["position"] * r["impressions"]
    w[3] += 1
rows = [[str(k), v[3], v[0], v[1], round(v[2] / v[1], 1)] for k, v in sorted(weeks.items())]
write("weekly.csv", ["week_start", "days", "clicks", "impressions", "avg_pos"], rows)
print("\nweekly", rows)
