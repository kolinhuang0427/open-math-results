# Gate 2 Novelty Check — `kulkarni-1509.06361-subgraph-iso-davg` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T07:14:26Z`–`2026-12-21T07:15:49Z`
- **Watcher:** `watch-2` (independent of author `attack-1` and `check-1`; builds on `lit-report-lit-batch-6.md`)
- **Target:** Raghav Kulkarni & Supartha Podder, *"Quantum Query Complexity of Subgraph Isomorphism and Homomorphism"*, `arXiv:1509.06361v2` (*STACS 2016*, LIPIcs Vol. 47, pp. 48:1–48:13, `doi:10.4230/LIPIcs.STACS.2016.48`), §7 **Question 1(b)** (`file.tex` L878–886): *"Is it true that for any $n$-vertex graph $H$ we have: (b) $R(f_H) = \Omega(n^2 / d_{\mathrm{avg}}(H))$?"*
- **Verdict:** **`PASS`** (zero prior resolutions found; **Atalay Dec 2026** GitHub note and **`arXiv:2612.06110v2`** `.tex` directly inspected and ruled out, plus 3 additional 2026 subgraph-containment arXiv papers; remaining API `429`s and King 1988 / Gröger 1992 archival checks disclosed for blind audit / Gate 3).

## 1. Local, Live arXiv & Adjacent 2026 Preprint Checks

- **`tools/novelty_grep.py`** (`1509.06361`, `2612.06110`, `STACS.2016.48`, `subgraph isomorphism`, `d_avg`, `Atalay`): `2` unrelated lines across `2/294` files (`TR26-139` AC$^0$ lower bounds via colored subgraph iso; `W4226109103` social-network attack).
- **`tools/isitsolved_watch.py query --no-fail`**: `1509.06361` (`{}`), `2612.06110` (`{}`), `Gröger` (`{}`), `subgraph isomorphism` (`open: 11, outclaim: 3, report: 9`, all unrelated graph problems).
- **`tools/arxiv_fetch.py query --id-list`** (`rc=0`, `6/6` returned, `comment`/`journal_ref` inspected):
  - `1509.06361v2` (`upd=2015-09-22T02:53:42Z`, `cmt='16 pages, 2 figures'`, `jref=''`) — unchanged.
  - `2612.06110v2` (`upd=2026-12-10T17:28:52Z`, `cmt='13 pages, updated with an improved lower bound and revised exposition'`).
  - `2609.30139v2`, `2605.23336v2`, `2603.29256v3`, `2010.12629v1` — all match `lit-batch-6.md` clear list.
- **`tools/arxiv_fetch.py query` synonym sweeps (`rc=0`):**
  - `all:"2612.06110"` -> `0`; `all:"1509.06361"` -> `0`; `all:"Atalay" AND (monotone|graph property|subgraph|query complexity)` -> `0`.
  - `all:"subgraph" AND all:"query complexity" AND (average degree|randomized|Groger|evasive)` -> `10` (checked abstracts/TeX of `2609.40263v2`, `2607.17118v2`, `2605.09017v2` below; rest are MAX-CUT/tolerant testers/densest subhypergraph/outerplanar/private testing/edge estimation).
  - `all:"monotone graph property" AND ("3/2"|three-halves|average degree|degree)` -> `10` (`2612.06110v2` + unrelated).
  - `all:"subgraph containment" AND all:"query complexity"` -> `5` (`2605.09017v2`, `1109.4165v2` checked below + unrelated).
- **Direct full-text `.tex` inspections (closing `lit-batch-6.md` residuals):**
  - **S. T. Atalay (Dec 2026 GitHub note — `https://raw.githubusercontent.com/serhattunaatalay1/yao-karp-akr-bound/main/main.tex`, `HTTP 200`, `21,685` chars):** proves $R_{1/3}(f), R_0(f) = \Omega(n^{7/5}(\log n)^{1/5})$ for general and balanced-bipartite monotone graph properties (cites Sun `2612.06110v1`). **`0` hits** on `1509.06361`, `Kulkarni`, `Podder`, `d_avg`, `alpha_H`, or subgraph isomorphism (`subgraph` appears `0` times).
  - **`arXiv:2612.06110v2` (Sun & Wang, Dec 2026 — `three-halves-revised.tex`, `54,491` chars, `OA W7242604128 c=0`, `OCv2 0`):** proves $R(f)=\Omega(n^{3/2})$ for general monotone graph properties and $R(g)=\Omega(\max\{q, p\sqrt{q}\})$ for bipartite graph properties. **`0` hits** on `1509.06361`, `Kulkarni`, `Podder`, `d_avg`, or `alpha_H`. *(Note: L306 credits `lem:swap` to King's thesis, Lemma 4.2 — our `PROOF.md` proves it inline and attributes `2612.06110v2`.)*
  - **`arXiv:2605.09017v2` (*Quantum algorithms for path and cycle containment problems*, Aug 2026 — `latest-arxiv_Aug2026.tex` L126–128, L831, L866 inspected):** proves $\Theta(n^2)$ randomized query complexity for **constant-size** non-empty $H$ (does not cover $n$-vertex $H$).
  - **`arXiv:2609.40263v2`** (constant-size $H$ quantum lower bounds), **`arXiv:2607.17118v2`** (planted Erdős–Rényi subgraph detection), **`arXiv:1109.4165v2`** (constant-size $H$ quantum upper bounds) — abstracts checked via `arxiv_fetch.py query`, all distinct.

## 2. Citation Endpoints, Registries & GitHub

- **DataCite (`HTTP 200`, closing CrossRef `404` for LIPIcs):** `10.4230/LIPIcs.STACS.2016.48` -> `citationCount=0`. (`CrossRef` returned `404 Resource not found`, expected for DataCite-registered LIPIcs DOIs.)
- **OpenCitations v2 (`HTTP 200`):** `10.4230/LIPIcs.STACS.2016.48` -> `1` (`10.1145/3406325.3451047`, ABKRT *STOC 2021*, already `.tex`-checked in `lit-batch-6.md`); `10.48550/arXiv.1509.06361` -> `0`; `10.48550/arXiv.2612.06110` -> `0`.
- **OpenAlex single-work (`HTTP 200`):** `W2963214524` (`1509.06361`, `c=6`), `W7242604128` (`2612.06110`, `c=0`).
- **GitHub REST API (`HTTP 200`):** `solved-conjectures` `1` FP (`#1643` Kelly–Ulam), `truth-mines` `0`, `"Atalay" "monotone" "graph"` `0`, `"2612.06110"` `0`, `"1509.06361"` `0`; `trureturing` `"subgraph isomorphism"` `10` hits — all 10 titles inspected (`#40214`, `#32560`, `#40895`, `#45765`, `#39677`, `#42537`, `#39693`, `#29145`, `#26720`, `#28002`), all unrelated graph/Ramsey/forcing/Kromatic problems.
- **HexagonMath (`HTTP 200`):** `1509.06361`, `2612.06110`, `subgraph isomorphism`, `monotone graph property` -> all `total=0`.
- **Zenodo (`HTTP 200`, `curl --max-time 8`):** `"1509.06361"` `0`, `"2612.06110"` `0`, `"Atalay" "monotone graph"` `638` zoology/Turkey FPs, `"subgraph isomorphism" "query complexity"` `315` GPU/algorithm FPs (top 5 unrelated).
- **Figshare (`HTTP 200`):** `5` titles inspected per query (`1509.06361`, `2612.06110`, `subgraph isomorphism query complexity`), all unrelated FPs.
- **`search_web` (6 targeted queries):** Atalay / `n^{7/5}` / `2612.06110`, `"subgraph isomorphism" "average degree"`, `"Kulkarni" "Podder" "1509.06361"`, `Gröger 1992`, `("independence number"|"average degree"|"d_avg") "subgraph" "randomized query complexity"`, `"Sun" "Wang" "2612.06110" "swap"` -> `0` prior resolutions of Question 1(b).

## 3. Disclosed Residuals & Uncovered Sources (for Blind Audit / Gate 3)

- **Semantic Scholar:** `HTTP 429` on all 3 fresh attempts (`ARXIV:1509.06361`, `ARXIV:2612.06110`, `f914f8bad5ad943bafd4bf0a2e3b235510933e87`); note `lit-batch-6.md` already swept `8/8` (`next=None`) via S2 title search earlier today.
- **OpenAlex `filter=cites:W2963214524`:** `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`; `c=6`).
- **Pre-1995 archival papers not read in full:** King (1988/1990) PhD thesis (*Lemma 4.2*, credited by `2612.06110v2` L306 for the swap bound) and Gröger (1992, *Acta Cybernetica* 10(3):119–127 — zero-error $\Omega(n^{3/2})$ for subgraph containment). Recommend blind audit check `PROOF.md`'s inline proof & attribution of `lem:swap` and verify zero overlap with bounded-error $\Omega(n^2/d_{\mathrm{avg}}(H))$ / $\Omega(\alpha_H^2)$.
- **Not queried:** Google Scholar, DBLP, OEIS (no integer sequence in statement).
