# Gate 3 FINAL Novelty Audit (`watch-4`) — `eriksson-0401175-binary-polytope`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, preprint, or repository collision found)
- **Timestamp:** `2026-12-20T13:57Z`
- **Role separation:** `watch-4` ∉ `{scout-1 (Step-0), watch-3 (Gate 2 #1865)}`
- **Target:** Nicholas Eriksson, *"Toric ideals of homogeneous phylogenetic models"*, *Proc. ISSAC 2004*, pp. 149–154 (`doi:10.1145/1005285.1005308`, **22.5 yrs**) / `arXiv:math/0401175v1` (`2004-01-15`, **22.9 yrs**), `phylogenetic-paper.tex` L810–814 **`Conjecture 4`**; **`FALSE`** via full rooted binary trees $\{\widehat{T}_{2r}\}_{r \ge 1}$ with $|\operatorname{vert}(P_{\widehat{T}_{2r}})| \ge r+1 \to \infty$.

## 1. Independent Citation Graph, CrossRef & Follow-Up Verification (`#1245` / `#1653`)

- **Semantic Scholar (`200 OK`, all `next=None`):**
  - `ARXIV:math/0401175`: **`16/16 next=None`** (`0` citers 2023–2026).
  - **2nd-hop `S2`:** `DOI:10.1016/j.jsc.2009.04.006` (Hemmecke–Malkin 2009) **`39/39 next=None`** (lattice/Markov bases; newest `2502.19031`, `2405.13772`, `2402.09568`), `DOI:10.1016/j.exmath.2007.02.001` (Casanellas–Fernández-Sánchez 2007) **`11/11 next=None`** (newest `2610.23963`, live `abs` read — 2-adic tree embeddings for phylogenetic inference, unrelated).
- **CrossRef (`api.crossref.org/works/<DOI>` — `3/3 200 OK`, all `upd=None`):** `10.1145/1005285.1005308` (`ref=2`), `10.1016/j.jsc.2009.04.006` (`ref=35`), `10.1016/j.exmath.2007.02.001` (`ref=7`).
- **Live `tools/arxiv_fetch.py abs --no-cache`:**
  - `1902.03321`: Aldous beta-splitting sampling-consistency polytope (different model).
  - `1805.04175`: CFN molecular clock polytope (Fibonacci vertices; different model).
  - `2610.23963`: 2-adic tree embeddings (different model).

## 2. Independent `#1194` GitHub, Live `arXiv`, Aggregators & Web Synonym-Shift

- **GitHub API (`#1194`, `6/6 200 OK` + 2 issue body reads):**
  - `search/repositories`: `"toric" phylogenetic` (`0`), `"0401175"` (`0`).
  - `search/issues`: `"math/0401175"` (`4` unrelated noise), `"homogeneous" "phylogenetic" "polytope"` (`16`, inspected `atlas-lean#35336` = CFN molecular clock polytope, `trureturing#26354`/`#26306` Clarke Conjs. 8.5/8.7), `"toric ideal" "phylogenetic" "vertices"` (`7`, inspected `atlas-lean#57371` = star-tree group-based phylogenetic complexity, unrelated), `"binary tree" "P_T" "vertices" "Eriksson"` (`0`).
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4`):**
  - `all:"0401175"` (`0`), `all:"homogeneous Markov" AND all:"polytope"` (`2`: `1204.3070v3`, `1108.0481v2` — 3-state Markov chains), `all:"Viterbi" AND all:"binary tree" AND all:"vertices"` (`0`), `all:"toric" AND all:"phylogenetic" AND all:"unbounded"` (`0`).
- **Single-keyword HexagonMath (`#1862` rule):**
  - `?q=viterbi` (`0`), `?q=0401175` (`0`), `?q=eriksson` (`3`, unrelated Ahlfors/Romanoff/lattice), `?q=phylogenetic` (`3`, inspected **`hexagon:2612.00436v1`** abstract directly — group-based 3-leaf star cyclic groups / Michałek's polynomial-bound conjecture, unrelated; plus `2612.02594v1`, `2612.02027v1`).
- **Figshare, Zenodo & local:**
  - `FS`: `3/3 n=0`.
  - `ZN` (quoted, `Accept: application/json`): `"0401175"` (`0`), `"1005285.1005308"` (`0`), `"Eriksson" AND "polytope" AND "phylogenetic"` (`0`), `"homogeneous phylogenetic"` (`1`: `6606989` *Noctilio leporinus*, unrelated).
  - Local: `tools/novelty_grep.py` (`0`), `tools/isitsolved_watch.py` (`0`), `watch/snapshots/**/*` (`0`).
- **Web search (`search_web`, `5/5` queries, no `chrome-devtools`):**
  - `kth.se` (`"Toric Geometry and Homogeneous Phylogenetic Models"` — balanced binary trees have 8 vertices, general trees unbounded; no disproof for binary trees), `"Toric ideals of homogeneous phylogenetic models" "vertices" "unbounded"/"disproved"/"counterexample"`, `"Malkin" "2007"`, `worldscientific.com` — zero prior disproofs found.

## 3. Disclosed Residuals

- **`OA filter=cites:` daily `$0` cap `HTTP 429`:** flag **`W2031577333`** (`cit=11, cby=[]`) + optional **`10.1016/j.jsc.2009.04.006`** (`2026:2`) and **`10.1016/j.exmath.2007.02.001`** (`2026:1`) in `watch/quota.txt`.
- **Unread full texts:** `ISSAC 2004` VoR, `jsc.2009.04.006`, `exmath.2007.02.001`, Eriksson 2006 UC Berkeley PhD thesis PDF, KTH draft PDF (`kth.se` summary verified), `Malkin 2007` thesis.
- **Generic GH tails:** `"homogeneous" "phylogenetic" "polytope"` (`16`, top-3 inspected), `"toric ideal" "phylogenetic" "vertices"` (`7`, top-3 inspected).
