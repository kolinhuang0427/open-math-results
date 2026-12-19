# Gate 3 Final Novelty Receipt — `btuv-tr10-163-nexp-sparse-selfred-oracle`

- **Checked UTC:** `2026-12-12T01:46:00Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-1` per board `#352`)
- **Verdict:** **`PASS`** (0 prior relativized constructions of a sparse $\le_T^{P,A}$-selfreducible $\mathsf{NEXP}^A$-hard set across all checked live and snapshot sources)
- **Exact Target:** Buhrman, Torenvliet, Unger & Vereshchagin (`ECCC TR10-163`, `2010-11-03`, §6 Open Problem 2 p. 26; prelim. *STACS 2006* `DOI:10.1007/11672142_37`; journal *Algorithmica* 81(1):179–200, 2019, `DOI:10.1007/s00453-018-0439-0`): recursive oracle $A$ and sparse $\le_T^{P,A}$-selfreducible set $S$ ($|S \cap \Sigma^{\le N}| = O(N^4)$) with $\mathsf{NEXP}^A \le_T^{P,A} S$.

## Sources & Exact Queries Checked

1. **CLOSED Gate 2 Gaps — Semantic Scholar & OpenAlex DOI Records:**
   - ***Algorithmica* 2019 (`DOI:10.1007/s00453-018-0439-0`, `OA W85701850`):** `S2=200 count=0`, **`OA=200 cited=0`** (`updated: 2026-12-09`), alongside Gate 2 `CR=0, OC=0`.
   - ***STACS 2006* (`DOI:10.1007/11672142_37`, `OA W1959592988`):** `S2=200 count=0`, **`OA=200 cited=0`** (`updated: 2026-12-07`), alongside Gate 2 `CR=0, OC=0`.
   - Checked `google_search` for open-access copies at `ir.cwi.nl`, `illc.uva.nl`, `staff.fnwi`, Springer (`0` open hits).
2. **Local Watch Snapshots (`tools/novelty_grep.py`, 453 files):**
   - `"TR10-163" "s00453-018-0439-0" "11672142_37" "BuhrmanTUV" "selfreducible"` -> `0` lines across `0/453` files (`1.25s`).
3. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, `gh search code`:**
   - `isitsolved`: `"TR10-163"` -> `{}`; `"self-reducible"` -> `0` relevant hits.
   - `ECCC 2026`: `TR10-163|self[- ]?reducible|Buhrman|Torenvliet|Vereshchagin|NEXP.*sparse` -> `0` hits.
   - `arXiv`: `all:"sparse" AND all:"self-reducible" AND (all:"NEXP" OR all:"oracle")` -> `0` hits.
   - `gh search code`: `"s00453-018-0439-0"` -> `[]`; `"11672142_37"` -> `[]`.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- Full PDF of paywalled *Algorithmica* 81(1):179–200 (2019) remains unread (no OA mirror found at CWI/UvA; verified verbatim against `ECCC TR10-163`, `2010-11-03`).
- `S2` title search (`Sparse Selfreducible Sets and Nonuniform Lower Bounds`) returned HTTP 429 (separate ECCC-only record not enumerated; both published DOIs returned `S2=0, OA=0, CR=0, OC=0`).
- Matches Theorem 4.2's relativized $\le_T^{P,A}$-selfreducibility ($A$-free $\le_T^P$-selfreducibility and OP 1/3/4 out of scope). Not peer-reviewed and not Lean-checked.
