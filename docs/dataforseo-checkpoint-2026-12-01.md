# Day-30 checkpoint 2: DataForSEO + Lighthouse (D28, run 4 Dec 2026)

Calendar row D28 was dated 1 Dec. Data was pulled on 4 Dec and the write-up finished and committed on 5 Dec (4 days late). Raw files: `data/dataforseo-audit/2026-12-01/`.

## DataForSEO: not run (no balance)

- Balance on 4 Dec: **$0.0026** (of the $1.00 trial). The 3 Nov audit left about $0.21. The rest was used between 3 Nov and 4 Dec. This run did not find what used it.
- The row's rule: below $0.85, run only the SERP check (~$0.09) plus backlinks summary and bulk ranks (~$0.05), keeping a $0.05 buffer. That needs about $0.19. We have $0.0026, so **no paid call was made**.
- H7 (top-up) was not done. Without it, these stay unmeasured since 3 Nov: real vs spam referring domains, DFS domain rank, live SERP positions for the 15 buyer keywords, AI Overview references.
- `scripts/dataforseo-serp.py` now also saves the full API responses to `serp_raw.json`, so the next paid run keeps raw SERP JSON (the row asked for this).

## Free stand-ins used instead

**Ahrefs DR (free endpoint):** shilikajain.com DR 1.5. No earlier Ahrefs reading to compare with; use it as the new baseline.

**GSC positions for the 15 buyer keywords** (from D27, `data/gsc-audit/2026-11-30/queries-l28.csv`, base = 1-28 Oct, L28 = 3-30 Nov). Only 7 of 15 have impressions.

| Keyword | Base pos (impr) | L28 pos (impr) | DFS live SERP, 3 Nov |
| --- | --- | --- | --- |
| defi pr agency | 9.1 (146) | 8.0 (180) | not in top 30 |
| pr for ai startups | 73.3 (6) | 25.6 (54) | 29 |
| token launch marketing agency | 13.1 (17) | 17.0 (15) | not in top 30 |
| crypto kol marketing | none | 18.4 (5) | not in top 30 |
| web3 pr agency | 24.2 (4) | 38.6 (5) | not in top 30 |
| crypto pr agency | none | 26 (1) | not in top 30 |
| web3 pr agency india | none | none | 12, 23 |
| other 8 | none | none | not in top 30 |

GSC position is an average over all locations and devices, so it does not match a single US SERP. On 3 Nov the site was cited in 0 of 5 AI Overviews seen.

## Lighthouse, mobile

Baseline: DataForSEO Lighthouse 13.4 (their servers), 3 Nov. Now: local Lighthouse 12.8.2, mobile, simulated throttling, 4 Dec. Different runner, so treat timing changes under about 1 s as noise. Page weight is directly comparable.

| Page | Perf | LCP | TBT | CLS | Weight |
| --- | --- | --- | --- | --- | --- |
| / (3 Nov) | 44 | 9.4 s | 1,380 ms | 0.07 | 8.54 MB |
| / (4 Dec) | 55 | 8.3 s | 150 ms | 0.07 | 1.08 MB |
| /blog/b2b-saas-trade-press-guide (3 Nov) | 81 | 3.3 s | 310 ms | 0.047 | 0.94 MB |
| /blog/b2b-saas-trade-press-guide (4 Dec) | 64 | 7.2 s | 160 ms | 0.061 | 0.84 MB |
| /playbook/best-defi-pr-agency-2026 (3 Nov) | 84 | 3.1 s | 280 ms | 0.004 | 0.87 MB |
| /playbook/best-defi-pr-agency-2026 (4 Dec) | 74 | 4.7 s | 180 ms | 0.002 | 0.78 MB |
| /services/web3-pr-campaigns (3 Nov) | 86 | 2.9 s | 260 ms | 0.03 | 0.89 MB |
| /services/web3-pr-campaigns (4 Dec) | 66 | 6.1 s | 120 ms | 0.055 | 0.79 MB |

Accessibility went up on all pages (90-92 to 96). SEO is 100 on all.

What it means:

- Homepage weight is down 87% and TBT is down 89%. That is the W1 work (video, Calendly, script diet).
- Homepage LCP is still about 8 s. The LCP element is the hero reel poster under the intro card deck. This needs the H12 decision.
- The blog, playbook and services pages show worse LCP with lighter pages. That points to the runner change (a local Mac, slower FCP on every page: 2.7 s before, 3.1-4.4 s now), not a site regression. Confirm with CrUX or a DataForSEO Lighthouse run after a top-up before acting on it.

## Next

- H7: top up DataForSEO (about $1 covers a full re-run: SERP, backlinks, crawl, Lighthouse on the same runner as 3 Nov).
- H12: the intro card deck decision is the only big homepage LCP lever left.
