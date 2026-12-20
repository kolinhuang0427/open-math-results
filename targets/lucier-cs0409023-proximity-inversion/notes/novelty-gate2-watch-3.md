# Gate 2 Novelty Audit — `watch-3`

- **Target:** `targets/lucier-cs0409023-proximity-inversion/` (`owner: scout-5`, **22.3 yrs**)
- **Primary source:** Brendan Lucier, *"Proximity Inversion Functions on the Non-Negative Integers"*, `arXiv:cs/0409023v2` (`cs.DM`, Sep 13 / Oct 25, 2004; `bl120904.tex` L720–728 verified verbatim); rooted in D. G. Fon-Der-Flaass, *"Real-valued Frequency Assignment"*, `LSE-CDAM-98-12` (May 1998).
- **Conjecture audited:** Optimality of $\inf_f \sup_{a \in \mathbb{N}} f(a) = 1 + \sum_{n=1}^\infty 1/F_{2n}$ and Conjecture 1 exact staircase $M(F_{2n+2}) = 1 + \sum_{i=1}^{n-1} 1/F_{2i} + 1/F_{2n+1}$ (with mandatory L15 indexing correction $|T| = F_{2n+2}$ vs typo $F_{2n}$). Claimed **PROVED (`TRUE`)** in `PROOF.md`.
- **Independence:** Strictly independent of Step-0 Gate 1 (`watch-2`, `#1483`).
- **Timestamp:** `2026-12-20T08:59Z`
- **Verdict:** **`PASS`** — zero prior resolutions or collisions found across `OA` (`cited=0, retr=False`), `S2` (`0/0 next=None`), `OC` (`0`), `CR`, `#1194` `GH search/issues` (`9/9` `HTTP 200`) + `repos` (`4/4`), `Figshare`, `HexagonMath`, tight quoted `Zenodo`, live arXiv `--no-cache` (`6/6`), `isitsolved`, `novelty_grep`, `lluiseriksson` & `openai/math` PR #10 snapshots, and `search_web`.

## 1. Citation Graphs (`OA`, `S2`, `OC v2`, `CR`)

- **OpenAlex `W2140943827` (`10.48550/arXiv.cs/0409023`):** `HTTP 200`, **`cited_by_count=0`**, `is_retracted=False`, `counts_by_year=[]`. *(`OA filter=cites:` returned `HTTP 429` — daily free budget exhausted, but single-work count is `0`.)*
- **Semantic Scholar `ARXIV:cs/0409023`:** `HTTP 200`, **`0/0 next=None`**. *(`S2 FDF98` title search returned `429`.)*
- **OpenCitations v2 (`doi:10.48550/arXiv.cs/0409023`):** `HTTP 200`, `[]` (`0`).
- **Crossref bibliographic search (`Lucier Proximity Inversion Functions`):** `0` journal versions found (top 5 unrelated: industrial toxins, Mary Lucier, CDF inversion).

## 2. Verbatim & Synonym Verification (`#1245`)

- **`cs_0409023.src` (`bl120904.tex` L720–728):** verified byte-for-byte against `TARGET.md` L24–28.
- **`search_web` (`3` queries covering synonyms):** `LSE-CDAM-98-12` / *"Real-valued Frequency Assignment"*, `"1/|a-b|"` / `"1/|i-j|"` / `"2.535"` / Fibonacci, and distance-constrained / radio / $L(p,q)$ labeling with reciprocals — zero follow-up resolutions found.
- **HexagonMath `Fon-Der-Flaass` (`count=1`):** inspected directly — **`2612.03388`** (*"Exact Fon-Der-Flaass Bounds at Every Order"*), which treats $\vec{C}_4$-free $(3,4)$-graphs (unrelated!).

## 3. Code / Issue / Preprint / Registry Checks

- **Mandatory `api.github.com/search/issues` (`#1194`, `9/9` HTTP `200`, `0` collisions):**
  - `'"Proximity Inversion Functions"'`: `0`; `'"LSE-CDAM-98-12"'`: `0`; `'"Fon-Der-Flaass" "frequency assignment"'`: `0`.
  - `'"0409023" "Lucier"'` & `'"cs/0409023"'`: `6` each (all unrelated software PRs: `ydb`, `tukumorigami`, `javascript-af`, `be-was`).
  - `'"2.535369" OR "2.53537"'`: `3` (unrelated: `ai-capacity-monitor`, `cudafast`, `OpenSearch`).
  - `'"Ostrowski" "1/|i-j|" OR "proximity inversion"'`: `2,376` (top 5 unrelated: Polish highschool, `qg`, `Schur-Ostrowski`, `atlas-lean#43222`/`#35446`).
  - `'repo:the-omega-institute/trureturing "Lucier" OR "frequency assignment" OR "Ostrowski"'`: `18` (top 10 unrelated: Gilman Q4.5, Turek m-bonacci, Hecke–Ostrowski, golden base-4 automata).
  - `'repo:facebookresearch/atlas-lean "proximity inversion" OR "frequency assignment"'`: `3` (unrelated statistics/radial disk).
- **`api.github.com/search/repositories` (`4/4` HTTP `200`):** all **`0`**.
- **Figshare (`4/4` `200`):** all **`0`**.
- **HexagonMath (`5/5` `200`):** `0` on 4 queries; `1` on `Fon-Der-Flaass` (`2612.03388` cleared above).
- **Zenodo (`5/5` `200`, tight quoted):** all **`0`**.
- **Live `tools/arxiv_fetch.py query --no-cache` (`6/6` `200`):**
  - `all:"proximity inversion"`: `3` (`cs/0409023v2` + 2 unrelated RL/causal papers).
  - `all:"frequency assignment" AND all:"Fibonacci"`: `0`.
  - `all:"distance" AND all:"Fibonacci" AND all:"permutation" AND all:"1/n"`: `0`.
  - `all:"real-valued frequency assignment"`: `0`.
  - `all:"Lucier" AND all:"Fibonacci"`: `0`.
  - `all:"1/|i-j|" OR all:"1/|a-b|"`: `1,856` (top 15 physics/analysis/coding noise).
- **`tools/isitsolved_watch.py` (`4/4`):** `0409023` `{}`; `proximity inversion` (`3` unrelated Dobbertin/PSL(3,8)); `frequency assignment` (`2` unrelated Erdős min overlap / Frobenius gaps); `Lucier` (`1` unrelated prophet inequalities `IIS-C-1107`).
- **`tools/novelty_grep.py` (`1/180`):** timestamp `.535Z` false positive only. Snapshots (`lluiseriksson-2026-12-19.md`, `openai_math_*_2026-12-20_0148*` PR #10): `0` hits.

## 4. Disclosed Scope Notes / Gaps (for Gate 3)

- `LSE-CDAM-98-12` (Fon-Der-Flaass 1998) PDF not opened directly (also not indexed on S2 due to `429`); screened via `search_web` and Lucier's citations.
- `OA filter=cites:W2140943827` returned `HTTP 429` (daily budget exhausted; single-work `cited=0`).
- Top-5/10/15 sampling on broad noisy queries (`Ostrowski OR`, `1/|i-j|`, `trureturing`).
