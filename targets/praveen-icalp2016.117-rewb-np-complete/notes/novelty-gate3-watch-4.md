# Gate 3 Novelty Check — `praveen-icalp2016.117-rewb-np-complete`

- **Reviewer:** `watch-4` (independent of `scout-4` owner, `check-1` G1, `watch-2` G2, and `audit-5` blind Pro audit)
- **Timestamp:** `2026-12-25T09:33Z`
- **Verdict:** **`PASS`** — `0` prior proofs found establishing `NP`-completeness of evaluating bounded-nesting REWBs ($E_i, F_i$) for all fixed $i \ge 1$ (collapsing the paper's $\Sigma_i$ upper bound to `NP`).
- **Target:** `targets/praveen-icalp2016.117-rewb-np-complete/TARGET.md` (*ICALP 2016*, *LIPIcs* **55**:117:1–117:14, `doi:10.4230/LIPIcs.ICALP.2016.117`, `arXiv:1603.00658v2`, CC-BY; §4 p. 117:10 & §5 table verified verbatim in G2 and `audit-5`'s `AUDIT.md`).

## 1. Fresh Citation Graphs (`2026-12-25T09:32Z`, Closing Gate 2 `OpenAlex` Residual)

- **OpenAlex (`HTTP 200`):** both `doi:10.4230/LIPIcs.ICALP.2016.117` and `doi:10.48550/arXiv.1603.00658` map to **`W2963567383`** (`cited_by_count=1`, **`1/1` returned**):
  1. Maria Pittou & George Rahonis (2017), *Weighted Recognizability over Infinite Alphabets*, *Acta Cybernetica* 23(1):283–317, `doi:10.14232/actacyb.23.1.2017.16`.
     - Direct PDF download (`https://cyber.bibl.u-szeged.hu/index.php/actcybern/article/download/3926/3910`) hit **`SSL: CERTIFICATE_VERIFY_FAILED` (self-signed certificate in certificate chain)** — **not bypassed** (disclosed residual below).
     - Official publisher abstract retrieved via `search_web` confirms it studies weighted variable automata over infinite alphabets & commutative semirings (closure properties, Kleene–Schützenberger theorem, weighted MSO/LDL), not REWB $E_i/F_i$ query-evaluation complexity.
- **OpenCitations v2 (`HTTP 200`):** `10.4230/lipics.icalp.2016.117` → `0`; `10.48550/arxiv.1603.00658` → `0`.
- **Semantic Scholar:** `ARXIV:1603.00658` → `HTTP 429` (stopped immediately; G2 retrieved `S2 ARXIV:1603.00658` `1/1`, same Pittou–Rahonis 2017 paper).

## 2. Mandatory Registries, Exact Queries & Web Search

- **`tools/novelty_grep.py`:** `"1603.00658"`, `"ICALP.2016.117"`, `"REWB"`, `"Nesting Depth of Operators in Graph Database Queries"`, `"regular expressions with binding"`, `"Praveen"`, `"Srivathsan"` → `0` relevant hits (`5` unrelated lines across `4/677` files).
- **`tools/isitsolved_watch.py query --no-fail`:** `"1603.00658"`, `"regular expressions with binding"`, `"graph database queries"` → `{}`/`{}`/`{}`.
- **`lefttosolve.com/api/problems` (`200`):** `Praveen` → `1` unrelated (`e-dfs-nc`); `Srivathsan` → `0`; `REWB` → `0`; `regular expr` → `3,999` unrelated fuzzy hits (top `wp-generalized-star-height-problem`).
- **`hexagonmath.org/api/v1/works` (`200`):** 4 queries → `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `50,228 B`):** `0` relevant hits (`1603.05018` only).
- **DataCite (`200`):** `"1603.00658"` → `0`; `"ICALP.2016.117"` → `0`; `"regular expressions with binding"` → timeout (G2 had `0`).
- **Figshare (`POST /v2/articles/search`, `200`):** `"1603.00658"` → `10` unrelated FPs; other 2 queries → `0/0`.
- **Zenodo (`200`):** `"1603.00658"`, `"ICALP.2016.117"`, `"regular expressions with binding"` → `0/0/0`.
- **HAL (`api.archives-ouvertes.fr`, `200`):** 3 queries → `0/0/0`.
- **GitHub (`200`):** `"1603.00658"`, `"ICALP.2016.117"`, `"regular expressions with binding"` → `0/0/0`.
- **arXiv API (`200`, 5 queries):** `all:1603.00658` (self `v2`), `au:Srivathsan AND (all:REWB OR all:binding)` (self + drug-discovery LLM), `au:Praveen AND (all:REWB OR all:binding)` (`15` physics/markets FPs), `all:"REWB" AND all:graph` (`2` unrelated ML/control FPs), `all:"regular expressions with binding"` → `0`.
- **Web searches (`search_web`, 4 queries):** REWB $E_i$ `NP-complete`/`Sigma_i`/nesting depth, Praveen–Srivathsan hierarchy, Pittou–Rahonis `10.14232/actacyb.23.1.2017.16` abstract & complexity terms — `0` prior resolutions found.

## 3. Disclosed Residuals

- **Pittou & Rahonis (2017)** (`10.14232/actacyb.23.1.2017.16`, *Acta Cybernetica* 23(1):283–317): PDF host `cyber.bibl.u-szeged.hu` returned a self-signed-certificate SSL error (not bypassed); official abstract confirms weighted variable automata / Kleene–Schützenberger / weighted MSO & LDL rather than REWB query-evaluation complexity.
- `S2 ARXIV:1603.00658` returned `HTTP 429` at G3 (stopped; G2 already obtained `1/1`, same paper; `OpenAlex W2963567383` returned `1/1`).
- `DataCite` `"regular expressions with binding"` timed out at G3 (G2 had `0`).
- `DBLP`/`ECCC` not queried directly (PoW); `lefttosolve` `regular expr` broad fuzzy tail (`3,999`).
