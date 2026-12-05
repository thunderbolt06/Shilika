#!/usr/bin/env python3
"""Prune proposal for the 190 near-duplicate pages (30d D25). Read-only.

Joins the 3 Nov DataForSEO crawl (duplicate_content=true), GSC 90-day page
metrics (pulled fresh, final data) and the 30 Oct URL Inspection CSV.
Writes data/seo-30d/prune-proposal.csv. Applies nothing.
Key path comes from GSC_KEY or the default below. Never print it.
"""
import csv, json, os, re, socket, datetime as dt

_gai = socket.getaddrinfo
socket.getaddrinfo = lambda h, p, f=0, *a, **k: _gai(h, p, socket.AF_INET, *a, **k)
socket.setdefaulttimeout(30)

from google.oauth2 import service_account
from googleapiclient.discovery import build

KEY = os.environ.get("GSC_KEY", "/Users/thunderbolt/Downloads/rahil-jain-defd2457949c.json")
SITE = "sc-domain:shilikajain.com"
CRAWL = "data/dataforseo-audit/2026-11-03/crawl_pages.json"
INSPECT = "data/gsc-audit/2026-10-30/url-inspection.csv"
OUT = "data/seo-30d/prune-proposal.csv"
LOCALE = re.compile(r"\.com/(ja|zh|ko|es|ru)(/|$)")
# On-ICP if the path or title touches Web3/crypto, AI, cybersecurity or the APAC markets.
ICP = re.compile(r"web3|crypto|blockchain|defi|token|tge|nft|dao|bitcoin|ethereum|solana|layer|"
                 r"\bai\b|-ai-|ai-|llm|agent|cyber|security|kol|apac|asia|korea|singapore|"
                 r"dubai|hong-kong|japan|india|cointelegraph|coindesk|exchange|wallet|depin|rwa", re.I)

def path(u):
    return "/" + u.split(".com/", 1)[1].rstrip("/") if ".com/" in u else "/"

creds = service_account.Credentials.from_service_account_file(
    KEY, scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
svc = build("searchconsole", "v1", credentials=creds, cache_discovery=False)
end = dt.date.today() - dt.timedelta(days=3)
start = end - dt.timedelta(days=89)
perf, row0 = {}, 0
while True:
    r = svc.searchanalytics().query(siteUrl=SITE, body={
        "startDate": str(start), "endDate": str(end), "dimensions": ["page"],
        "dataState": "final", "rowLimit": 25000, "startRow": row0}).execute()
    rows = r.get("rows", [])
    for x in rows:
        # www and bare-host URLs share a path: sum them, keep the position of the bigger one.
        k, cur = path(x["keys"][0]), perf.get(path(x["keys"][0]))
        if cur:
            big = x if x["impressions"] > cur["impressions"] else cur
            x = {"clicks": cur["clicks"] + x["clicks"], "position": big["position"],
                 "impressions": cur["impressions"] + x["impressions"]}
        perf[k] = x
    if len(rows) < 25000:
        break
    row0 += 25000

insp = {path(r["url"]): r for r in csv.DictReader(open(INSPECT))}
merged = {}
for f in ("data/seo-30d/redirects-applied-2026-11-13.csv", "data/seo-30d/redirect-map.csv"):
    for r in csv.DictReader(open(f)):
        merged.setdefault(r["source"].rstrip("/"), (r["target"], "301 live" if "applied" in f else "in redirect map"))

out = []
for it in json.load(open(CRAWL)):
    if not it.get("duplicate_content"):
        continue
    p = path(it["url"])
    x = perf.get(p, {})
    impr, clicks = int(x.get("impressions", 0)), int(x.get("clicks", 0))
    pos = round(x.get("position", 0), 1) if x else ""
    title = it["meta"].get("title") or ""
    icp = bool(ICP.search(p + " " + title))
    cov = insp.get(p, {}).get("coverage", "")
    if p in merged:
        tier, why = "MERGE", f"{merged[p][1]} -> {merged[p][0]} (W2)"
    elif LOCALE.search(it["url"]):
        tier, why = "LOCALE", "covered by D16 locale-noindex-proposal.md"
    elif impr >= 20 or clicks > 0 or p == "/":
        tier, why = "KEEP", "has clicks or >= 20 impressions (plan: top pages only add)"
    elif impr > 0:
        tier, why = "REWRITE", "some impressions but near-duplicate copy"
    else:
        tier, why = "NOINDEX", "0 impressions, near-duplicate" + ("" if icp else ", off-ICP")
    out.append({"tier": tier, "path": p, "section": p.split("/")[1] or "home", "impressions_90d": impr,
                "clicks_90d": clicks, "avg_position": pos, "on_icp": "yes" if icp else "no",
                "coverage_2026-10-30": cov, "title": title, "reason": why})

order = {"KEEP": 0, "REWRITE": 1, "NOINDEX": 2, "MERGE": 3, "LOCALE": 4}
out.sort(key=lambda r: (order[r["tier"]], -r["impressions_90d"], r["path"]))
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
print(f"GSC window {start} to {end}; {len(out)} rows -> {OUT}")
from collections import Counter
print(Counter(r["tier"] for r in out))
print(Counter((r["tier"], r["section"]) for r in out))
