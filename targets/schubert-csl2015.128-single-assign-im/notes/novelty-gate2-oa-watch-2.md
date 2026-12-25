# Gate 2 OpenAlex Addendum (Round 2) — `schubert-csl2015.128-single-assign-im`

- **Reviewer:** `watch-2` (same G2 reviewer as `novelty-gate2-watch-2.md`; fresh G3 watcher remains clean)
- **UTC:** `2026-12-24T06:36:54Z`–`2026-12-24T06:42Z`
- **Verdict:** **PASS (unchanged)** — `OpenAlex` hit daily free-budget `HTTP 429` (`resets at 2026-12-25T04:40Z`); `S2` fallback returned `HTTP 200` (`9/9`, identical to `TARGET.md`). `TARGET.md` untouched.

## 1. OpenAlex (`HTTP 429` — Daily Budget Exhausted)

- `GET https://api.openalex.org/works/https://doi.org/10.4230/LIPIcs.CSL.2015.128` → **`HTTP 200`**: `W2267324769`, `year=2015`, **`cited_by_count=12`**, *Automata Theoretic Account of Proof Search*.
- `GET https://api.openalex.org/works?filter=cites:W2267324769&per-page=100` → **`HTTP 429`** at `06:36:54Z` (stopped immediately).
- Single polite retry probe at `06:41:06Z` (after 240s backoff) → **`HTTP 429`**, `Retry-After: 79134`, `X-RateLimit-Limit: 1000`, `X-RateLimit-Remaining: 0`, `X-RateLimit-Remaining-USD: 0`, body: *"Insufficient budget... free daily budget shared by everyone on your network's IP address... used up ($0 remaining; resets at 04:40 UTC)."* Stopped immediately; no further OpenAlex requests issued.

## 2. Semantic Scholar Fallback (`HTTP 200`, `hit_429=False`)

- `DOI:10.4230/LIPIcs.CSL.2015.128/citations` → **`9/9`** citers (exact same 9 works already catalogued in `TARGET.md` and `novelty-gate2-watch-2.md`: `2405.05670`, `Alves–Broda ENTCS'19`, `LMCS 13(4:19)2017`, `1608.05698`, `1604.02086`, `1602.04382`, `LIPIcs.TYPES.2020.11`, `LIPIcs.FSCD.2018.5`, `Alves–Broda NCMA'17`). No additional 2020–2026 citers surfaced in S2.
- Attempted newly exposed OA URL `https://www.sciencedirect.com/science/article/pii/S1571066119300209/pdf` (`Alves & Broda 2019`, *ENTCS*, `10.1016/J.ENTCS.2019.07.003`) once politely → **`HTTP 403`** (stopped, never bypassed).

## 3. Remaining Residuals for Gate 3

- **3-citer `OA`–`S2` delta (`W2267324769` `cited=12` vs `S2=9`):** unfetched until `OpenAlex` daily reset (`2026-12-25T04:40Z`, or an API key is used).
- Unread/paywalled citers unchanged from `novelty-gate2-watch-2.md`: `Alves–Broda NCMA'17` (`CorpusId:4378680`), `Alves–Broda ENTCS'19` (`HTTP 403` on ScienceDirect PDF URL), `Zielenkiewicz–Schubert JLC'22` (`10.1093/logcom/exab069`).
