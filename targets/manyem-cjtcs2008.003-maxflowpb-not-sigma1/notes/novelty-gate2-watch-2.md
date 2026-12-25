# Gate 2 Novelty Receipt — `manyem-cjtcs2008.003-maxflowpb-not-sigma1`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T09:59Z`–`2026-12-24T10:02Z`
- **Verdict:** **PASS** (0 prior rigorous proofs found; verified **`cs/0606050v2`** & **`0904.4331`** `.tex` directly — uncovered notable provenance that `cs/0606050` stated this as an informal `\begin{prop}`, *CJTCS'08* downgraded it to `Conjecture 2.6`, and `0904.4331` merely mis-cites `\cite{cjtcs08}` without proof! **`S2 ARXIV:cs/0606050 = 2/2`**, **`OCv2 = 2/2`**, **`S2 FUN-2008-84109 = 6/6`**, all 7 registries clean)
- **Target identifiers:** `doi:10.4086/cjtcs.2008.003` (*CJTCS* `2008`, Art. 3, pp. 1–24), `arXiv:cs/0606050v2` (`2006-10-06`).

## 1. Primary Source & Provenance Verification

- **`doi:10.4086/cjtcs.2008.003` (`cjtcs.cs.uchicago.edu`):** `HTTP 0` (unreachable from this environment).
- **`arXiv:cs/0606050v2`** (`https://arxiv.org/abs/cs/0606050`, `[v2] Fri, 6 Oct 2006`, `assumed-1991-2003`; e-print gzip `.tex` `58,856` B):
  - **Verbatim wording (`\label{piNOTsigma}`):**
    > "The property, that an edge belongs at most one edge-disjoint $s-t$ path in a solution, (and hence the MAXFLOW$_{PB}$ problem) can be expressed with a $\Pi_1$ formula, but not with a $\Sigma_1$ formula."
  - **Key provenance note (for Gate 3):** In `cs/0606050v2`, this statement appeared as `\begin{prop}` backed only by a 3-line informal heuristic (*"Using only existential quantifiers, one should enumerate the property individually for each edge. However, this will make the length of $\phi_2$ dependent on the number of edges in the graph."*) — ignoring auxiliary existential second-order relations $\vec{Q}$ and ordered vocabulary `{<, succ, min, max}`. *CJTCS 2008* Art. 3 downgraded it to **Conjecture 2.6** (formerly Conj. 7).

## 2. Local Dedup

- `targets/`: only `manyem-cjtcs2008.003-maxflowpb-not-sigma1` (and unrelated `ghr95-b96-01-maxflow`).
- `tools/novelty_grep.py 'cjtcs.2008.003' '0606050' 'MAXFLOWPB' 'Manyem'`: `0` hits.

## 3. Citation Graphs (`S2` + `OCv2`; `OpenAlex` skipped — `$0` until `2026-12-25T04:40Z`)

- **`S2` (`DOI:10.4086/cjtcs.2008.003`):** `HTTP 404`.
- **`S2` (`ARXIV:cs/0606050`):** `HTTP 200`, **`2/2`**:
  1. `2009` P. Manyem (`arXiv:0904.4331`) — **scanned full gzip `.tex` directly** (see below).
  2. `2008` O. Bueno & P. Manyem, *Polynomial-Time Maximisation Classes: Syntactic Hierarchy* (*Fund. Inf.* `84(1):111–133`, `10.3233/FUN-2008-84109`, paywalled).
- **`S2` (`DOI:10.3233/FUN-2008-84109`, sibling paper):** `HTTP 200`, **`6/6`**: `Wang 2018` PhD thesis (`10.17863/CAM.23470`), `Manyem 2013` (*Optimization*), `Gate & Stewart 2010` (*CSR'10*, Durham OA PDF returned `HTTP 403`), `0904.4331`, `Gate 2013` PhD thesis (`CorpusId:117546070`), `CJTCS'08`.
- **`OCv2` (`10.4086/cjtcs.2008.003`):** `HTTP 200`, **`2/2`**: `10.1080/02331934.2011.625027` (Manyem *Optimization* 2013) and `10.1103/8l54-9g97` (Bridi et al. 2026, quantum-walk optimization).
- **`Crossref`:** `HTTP 429` (stopped immediately).

### Direct Full-Text `.tex` Scans by `watch-2` (2/2 CLEAN)

1. **`arXiv:0904.4331`** (Manyem 2009, gzip `.tex`, `71,310` chars): **Clean** (no proof). Notably writes: *"In `\cite{cjtcs08}`, it was shown that the MaxFlow$_{PB}$ problem (the MaxFlow problem with unit weight edges) cannot be represented in Horn $\Pi_0$ or Horn $\Sigma_1$ first order form; it needs a Horn $\Pi_1$ sentence."* — this echoes the 2006 heuristic/downgraded Conjecture 2.6 without supplying any proof!
2. **`arXiv:1012.5568`** (Manyem–Ugon 2010/11, gzip `.tex`, `41,222` chars): **Clean** (`1` hit: bib ref to `manyem10` only).

## 4. Mandatory Registries

| Registry | Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`rc=0`) | `cjtcs.2008.003` / `0606050` / `MAXFLOWPB` / `Manyem` | `{}` × 4 | Clean |
| `lefttosolve.com` | `cjtcs.2008.003` / `0606050` / `MAXFLOWPB` | `200`, `246` / `0` / `0` | Exact IDs clean; fuzzy DOI tail |
| `hexagonmath.org` | `cjtcs.2008.003` / `0606050` / `MAXFLOWPB` | `200`, `0` / `0` / `0` | Clean |
| `zenodo.org` | `cjtcs.2008.003` / `0606050` / `MAXFLOWPB` | `200`, `4` / `0` / `0` | All 4 `cjtcs.2008.003` inspected (phytoflagellate, Watson binary rank, Legendre pairs, Grothendieck III — FPs) |
| `hal.science` | `cjtcs.2008.003` / `0606050` / `MAXFLOWPB` | `200`, `0` / `2` / `0` | Both `0606050` hits inspected (HEP meson physics, FPs) |
| `datacite.org` | `cjtcs.2008.003` / `0606050` / `MAXFLOWPB` | `HTTP 0` / `200, 1` / `200, 0` | `0606050` = self; `MAXFLOWPB=0` |
| `figshare.com` (POST) | `cjtcs.2008.003` / `0606050` / `MAXFLOWPB` | `200`, `5` / `0` / `0` | Generic FPs |
| `GitHub` repos & issues | `cjtcs.2008.003` / `0606050` / `MAXFLOWPB` | `200`, `0,0` / `1,6` / `0,0` | All `0606050` hits inspected (random repo/flutter/weblate/exotic-s4/etc., FPs) |

## 5. Web Searches (`search_web`, 7 queries)

Checked `cjtcs.2008.003`/`cs/0606050`/`MAXFLOWPB`, `Manyem` `Conjecture 2.6`/`7`, `Bueno–Manyem FUN-2008-84109`, `10.1080/02331934.2011.625027`, `10.1103/8l54-9g97`, `Prabhu Manyem` 2009–2015, and `Gate & Stewart`. Zero prior rigorous proofs separating `φ_2`/`MAXFLOWPB` from `ESO-Σ_1`/`MAXNPΣ_1` surfaced.

## 6. Disclosed Residuals (Priority Order for Gate 3)

1. **Unread / paywalled / `403` works:**
   - `Bueno & Manyem (2008)`, *Fund. Inf.* `84(1):111–133` (`10.3233/FUN-2008-84109`, paywalled).
   - `Gate & Stewart (2010)`, *CSR 2010* (`10.1007/978-3-642-13182-0_12`; `durham-repository.worktribe.com` returned **`HTTP 403`**, not bypassed) and `Gate (2013)` PhD thesis (`CorpusId:117546070`).
   - `Manyem (2011/2013)`, *Optimization* (`10.1080/02331934.2011.625027`, paywalled).
   - `Wang (2018)` Cambridge PhD thesis (`10.17863/CAM.23470`), `Bridi et al. (2026)` (`10.1103/8l54-9g97`).
2. **Unavailable APIs / hosts:** `cjtcs.cs.uchicago.edu` (`HTTP 0` — VoR PDF `cj08-03-1.pdf` not re-fetched independently), `OpenAlex` daily `$0` until `2026-12-25T04:40Z`, `Crossref` `429`, `DataCite` timeout on `cjtcs.2008.003`, `DBLP` Anubis PoW (skipped).
