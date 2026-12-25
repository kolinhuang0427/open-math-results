# Novelty Gate 3 — `chalermsook-cjtcs2013.013-gvp-trees` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:57:30Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-1`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4` [`notes/novelty-gate2-{,s2-}watch-4.md`], blind Pro audit `audit-5` [`AUDIT.md`, `PASS` `#1846`])
- **Verdict:** **PASS** (`0` prior exact polynomial-time algorithms or NP-hardness proofs for GVP on simple trees found; closed Gate 2's `OpenAlex` & `Crossref` residuals — `CJTCS'13 W4242246358 = 1/1`, `arXiv:1203.1940 W1498441779 = 4/5`, `CR = 1`, `OCv2 = 0/0` — plus PDFKit-scanned all 3 OA arXiv citers clean: `1405.0740`, `1308.2617`, `1202.2840`)

## 1. Citation Graph Coverage (Closed Gate 2 `OpenAlex` & `CR` Residuals)

- **`OpenAlex` `W4242246358` (`10.4086/cjtcs.2013.013`):** `HTTP 200`, `1/1` (`10.1016/j.ynirp.2026.100327`, Parkinson's brain connectivity — citation noise).
- **`OpenAlex` `W1498441779` (`arXiv:1203.1940`):** `HTTP 200`, **`4/5` citers** (`STOC'15` / `arXiv:1405.0740`, `FOCS'13` / `arXiv:1308.2617`, `arXiv:1202.2840`).
- **`OpenCitations v2`:** `0` for `10.4086/cjtcs.2013.013` and `0` for `10.48550/arXiv.1203.1940`.
- **`Crossref` (`10.4086/cjtcs.2013.013`):** `HTTP 200`, `is-referenced-by-count: 1` (closed G2's `CR 429`).
- **`Semantic Scholar`:** `ARXIV:1203.1940` → `HTTP 429` (stopped immediately without retrying; `TARGET.md` recorded `scout-1`'s earlier `S2 7/7` clean).

## 2. Newly Downloaded & Swift `PDFKit`-Scanned OA Full Texts (3 PDFs)

Scanned for `tree`/`trees`, `1203.1940`, `cjtcs.2013.013`, `dynamic program`, `polynomial-time`, `breakpoint`, `integral`:

1. **`arXiv:1405.0740`** (Euiwoong Lee, *STOC'15*, *Hardness of Graph Pricing through Generalized Max-Dicut*, 74,972 chars): cites `CJTCS'13` for bounded-treewidth FPTAS only; all `tree` hits concern random multicut tree decompositions and Otter's tree count. **CLEARED.**
2. **`arXiv:1308.2617`** (Chalermsook–Laekhanukit–Nanongkai, *FOCS'13*, *Independent Set, Induced Matching, and Pricing*, 130,416 chars): bib ref to `1203.1940` only; single `tree` hit mentions Stackelberg spanning tree pricing. **CLEARED.**
3. **`arXiv:1202.2840`** (*Geometric Pricing: How Low Dimensionality Helps in Approximability*, 96,331 chars): DP is a $(1-\varepsilon)$-approximation over geometric tree profiles, not exact GVP on trees. **CLEARED.**

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "1203.1940"` → `{}`; `query "cjtcs.2013.013"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `total: 2` (`mo-511601` graph-coloring without choice; `R(3,10)` — unrelated).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** `HTTP 200`, `total: 0` (`1203.1940`).
- **`HAL`:** `HTTP 200`, `numFound: 0` (`"Chalermsook" "pricing" "tree"`).
- **`Zenodo`:** `HTTP 200`, `total: 108,570` broad noise (top 5 unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `0` entries (`("graph vertex pricing" OR "graph pricing") AND tree`).
- **`GitHub`:** repos `0`, issues `0` (`"1203.1940" OR "cjtcs.2013.013"`).
- **`tools/novelty_grep.py`:** `"1203.1940" "cjtcs.2013.013" "graph vertex pricing" "Chalermsook"` → **`0` lines across `0/672` files**.
- **`search_web` (3 queries):** `"graph vertex pricing" "trees" "polynomial" OR "NP-hard"`, `"Graph Pricing Problem on Bounded Treewidth" "trees" "open"`, `"GVP" "trees" "pricing" "dynamic programming"` → `0` prior resolutions.

## 4. Disclosed Residuals

- **`S2` `HTTP 429`** (stopped immediately; `TARGET.md` notes `scout-1`'s earlier `S2 7/7` clean, incl. 2015/2016 theses).
- **`1/5` `OpenAlex` count gap** on `W1498441779` (`arXiv:1203.1940`).
- Broad `Zenodo` (`108,570`) noise top-filtered.
- Scope note confirmed: resolves GVP on **simple trees** (matching §6.2); parallel-edge "multi-trees" remain structurally distinct as disclosed in `TARGET.md` and `PROOF.md` Remark 1.
