# Prune proposal (30d D25, run 1 Dec 2026)

Status: PROPOSAL ONLY. Nothing here is applied. It needs a yes from Shilika or Rahil before the next cycle uses it.

## How this list was made

- Scope: the 190 pages the 3 Nov DataForSEO crawl flagged as near-duplicate content (`duplicate_content=true` in data/dataforseo-audit/2026-11-03/crawl_pages.json).
- Impressions and clicks: GSC, final data, 2026-08-31 to 2026-11-28 (www and bare host summed).
- Index status: the 30 Oct URL Inspection CSV (data/gsc-audit/2026-10-30/url-inspection.csv).
- No Bing data was available. Before any NOINDEX goes live, check Bing Webmaster Tools and move any URL with a Bing top-10 position to KEEP.
- Word counts are not a useful thin signal here: every flagged page has 1,350+ crawled words (nav and footer included). The near-duplicate flag itself is the thin signal.
- On-ICP is a keyword match on the URL and title (Web3/crypto, AI, cybersecurity, APAC). It is rough; check it by eye.
- Full data: data/seo-30d/prune-proposal.csv. Rebuild with `python3 scripts/prune-proposal.py`.

## Rules used

- KEEP: any clicks, or 20+ impressions, or the homepage. The 90-day plan says top pages only get additions.
- REWRITE: 1 to 19 impressions. Google shows them a little, but the copy overlaps other pages. Add unique detail (examples, data, a clear angle) instead of cutting.
- NOINDEX: 0 impressions in 90 days. Noindex and drop from the sitemap; do not delete or 301.
- MERGE: already handled in W2 (301 live, or waiting in data/seo-30d/redirect-map.csv).
- LOCALE: Spanish pages, already covered by data/seo-30d/locale-noindex-proposal.md (D16).

## Totals

| Tier | Pages |
| --- | --- |
| KEEP | 61 |
| REWRITE | 81 |
| NOINDEX | 11 |
| MERGE | 25 |
| LOCALE | 12 |
| All | 190 |

## NOINDEX (11 pages, needs approval)

| URL | Impr (90d) | Clicks | Pos | On-ICP | GSC status (30 Oct) |
| --- | --- | --- | --- | --- | --- |
| /blog/crypto-founder-narrative-positioning-tier-1 | 0 | 0 | n/a | yes | Submitted and indexed |
| /blog/narrative-consistency-across-channels | 0 | 0 | n/a | yes | URL is unknown to Google |
| /blog/original-research-pr-asset-web3-ai-founder-data-pitch | 0 | 0 | n/a | yes | Submitted and indexed |
| /blog/pr-cannot-fix-bad-product-or-tokenomics | 0 | 0 | n/a | yes | URL is unknown to Google |
| /blog/tier-1-crypto-coverage-readiness-audit | 0 | 0 | n/a | yes | Submitted and indexed |
| /compare/shilika-jain-vs-bospar | 0 | 0 | n/a | no | Discovered, currently not indexed |
| /compare/shilika-jain-vs-coinbound | 0 | 0 | n/a | no | Discovered, currently not indexed |
| /compare/shilika-jain-vs-highwire-pr | 0 | 0 | n/a | no | URL is unknown to Google |
| /compare/shilika-jain-vs-marketacross | 0 | 0 | n/a | no | Discovered, currently not indexed |
| /playbook/post-tge-pr-first-90-days-2026 | 0 | 0 | n/a | yes | Submitted and indexed |
| /playbook/web3-pr-bear-market-2026 | 0 | 0 | n/a | yes | Submitted and indexed |

Notes for the approver:
- 5 of these are on-ICP blog and playbook posts that Google already indexed. A rewrite may be the better call for them; noindex is the low-effort option.
- The 4 /compare pages were never indexed. Noindex is low risk; the alternative is to fold their best lines into /compare hubs.
- 2 posts were "URL is unknown to Google" on 30 Oct, so they may be too new to judge. Recheck in GSC before applying.

## REWRITE (81 pages)

Order of work: highest impressions first. Top 20 below; the rest are in the CSV.

| URL | Impr (90d) | Clicks | Pos | On-ICP | GSC status (30 Oct) |
| --- | --- | --- | --- | --- | --- |
| /blog/ai-startup-pr-non-technical-founder-media-pitching | 17 | 0 | 8.8 | yes | Submitted and indexed |
| /blog/crypto-fundraise-6-month-media-footprint | 17 | 0 | 6.6 | yes | Submitted and indexed |
| /playbook/how-to-vet-crypto-kols-2026 | 17 | 0 | 7.4 | yes | Submitted and indexed |
| /blog/off-the-record-on-background-crypto-founders | 16 | 0 | 8.4 | yes | URL is unknown to Google |
| /pages/fintech-ai-pr-agency | 16 | 0 | 6.4 | yes | Submitted and indexed |
| /pages/founder-personal-branding-agency | 16 | 0 | 6.2 | no | Submitted and indexed |
| /blog/kol-round-crypto-disclosure-compliance-founder-guide | 15 | 0 | 3.6 | yes | Submitted and indexed |
| /blog/which-journalists-accept-crypto-news-under-embargo | 15 | 0 | 7.3 | yes | Submitted and indexed |
| /playbook/crypto-media-relations-guide-2026 | 15 | 0 | 12.2 | yes | Submitted and indexed |
| /playbook/crypto-presale-launchpad-marketing-2026 | 15 | 0 | 6.8 | yes | Submitted and indexed |
| /pages/infosec-pr-agency | 13 | 0 | 20.8 | no | Crawled, currently not indexed |
| /playbook/earned-vs-paid-media-web3-2026 | 13 | 0 | 4.7 | yes | Submitted and indexed |
| /playbook/op-ed-ghostwriting-executives-2026 | 13 | 0 | 6.4 | no | Submitted and indexed |
| /blog/ai-model-launch-pr-sequence-stealth-to-day-30 | 12 | 0 | 8.2 | yes | Submitted and indexed |
| /blog/depin-pr-playbook-node-counts-tier-1-narrative | 12 | 0 | 31.1 | yes | Submitted and indexed |
| /blog/global-announcement-timing-across-apac-time-zones | 12 | 0 | 3.3 | yes | URL is unknown to Google |
| /blog/how-to-get-press-coverage-without-an-agency | 12 | 0 | 3.4 | no | Submitted and indexed |
| /blog/side-event-vs-booth-vs-sponsorship-crypto | 12 | 0 | 8.8 | yes | URL is unknown to Google |
| /blog/stablecoin-payments-pr-genius-act-communications-playbook | 12 | 0 | 10.6 | no | Submitted and indexed |
| /playbook/coindesk-vs-cointelegraph-where-to-pitch-2026 | 12 | 0 | 5.9 | yes | Submitted and indexed |

## KEEP (61 pages)

No action beyond normal additive updates. Top 15 by impressions:

| URL | Impr (90d) | Clicks | Pos | On-ICP | GSC status (30 Oct) |
| --- | --- | --- | --- | --- | --- |
| /playbook/how-to-pitch-cointelegraph-2026 | 3670 | 12 | 8.4 | yes | Submitted and indexed |
| /playbook/best-b2b-saas-pr-agencies-2026 | 2376 | 0 | 8.7 | no | Submitted and indexed |
| /playbook/best-web3-pr-agencies-2026 | 1175 | 2 | 8.5 | yes | Submitted and indexed |
| / | 770 | 43 | 6.6 | yes | Page with redirect |
| /compare | 658 | 0 | 6.5 | yes | Submitted and indexed |
| /services/cybersecurity-pr | 570 | 0 | 44.3 | yes | Submitted and indexed |
| /apac | 479 | 1 | 27.0 | yes | Submitted and indexed |
| /playbook/best-crypto-kol-marketing-agencies-2026 | 414 | 0 | 16.5 | yes | Submitted and indexed |
| /playbook/best-crypto-press-release-services-2026 | 289 | 1 | 4.4 | yes | Submitted and indexed |
| /services/web3-pr-campaigns | 273 | 3 | 20.1 | yes | Submitted and indexed |
| /services/token-launch-pr | 219 | 1 | 12.5 | yes | Submitted and indexed |
| /blog/vietnam-web3-pr-playbook-2026 | 159 | 1 | 12.8 | yes | Submitted and indexed |
| /work/mantra-chain | 151 | 1 | 8.7 | yes | Submitted and indexed |
| /playbook/ai-startup-pr-2026 | 143 | 0 | 6.4 | yes | Submitted and indexed |
| /blog/skip-crypto-conference-alternatives | 124 | 0 | 3.7 | yes | URL is unknown to Google |

## MERGE (25) and LOCALE (12)

Already handled elsewhere. Listed in the CSV for completeness.

## What approval looks like

Reply on the D25 run page with one of: "approve NOINDEX all", "approve NOINDEX except <urls>", or "rewrite instead". The next cycle then adds `robots: noindex` and removes those URLs from the sitemap. No URL is deleted or redirected by this proposal.
