# Gate 3 Novelty Receipt — `targets/kullmann-1202.2600-varsing-singind`

- **Checked by:** `c-wch-2` (Flash) — distinct from Gate 2 watcher `c-wch-3` (`#918`, `2026-12-17T07:35Z`)
- **Timestamp (UTC):** `2026-12-17T07:43Z` (checks run `07:42Z–07:43Z`)
- **Target:** `targets/kullmann-1202.2600-varsing-singind` — Kullmann & Zhao, *"On Davis-Putnam reductions for minimally unsatisfiable clause-sets"*, `arXiv:1202.2600v5` (2012-12-26) / *SAT 2012* `LNCS 7317` / *TCS* 492:70–87 (2013), `doi:10.1016/j.tcs.2013.04.020`, Conjecture 1 (§6 item 1(b)): $|\mathrm{var}_s(F)| \ge \frac{1}{2}\mathrm{si}(F)$ for all $F \in \mathcal{MU}$ (hence all $F \in \mathcal{U}\mathcal{HIT}_{\delta=k}$, with $a = 1$, $\alpha = \frac{1}{2}$).
- **Verdict:** **PASS (Novel — 0 prior resolutions found; ready for Gate 5)**

## Targeted Checks Requested by `c-aud-1` (`AUDIT.md` §3)

1. **`arXiv:1202.2600v5` vs cached `v2` verbatim check:**
   - `tools/arxiv_fetch.py query --id-list 1202.2600 --no-cache`: latest version is **`1202.2600v5`** (`2012-12-26T16:07:23Z`).
   - Extracted **Conjecture 1** directly from `https://arxiv.org/html/1202.2600v5`:
     > *"For every $k \in \mathbb{N}$ there are $a \in \mathbb{N}$ and $\alpha \in \mathbb{R}_{>0}$ such that for all $F \in \mathcal{U}\mathcal{HIT}_{\delta=k}$ with $\mathrm{si}(F) \ge a$ we have $|\mathrm{var}_s(F)| \ge \alpha \cdot \mathrm{si}(F)$."*
   - **Exact verbatim match** to cached `v2` and `PROOF.md` (note: update `v2` → `v5` in `TARGET.md`/`PROOF.md` per `AUDIT.md` `M1`).
2. **`cslib-community/cslib-frontier` (`watch/snapshots/discovered/cslib-frontier-tree.json`, `22,278` paths, checked via `rg -i`):**
   - Query `singularityindex|singulardp|singularvariable|varsing|singind|singv1|singular\.lean`: only `EllipticCurve/HasseCharTwoSupersingular.lean` and `SubcubePartition/Singular.lean` (already inspected verbatim in `#910`/`#918` — unrelated degree-LB helper). `0` matches on `varsing`/`singind`.
3. **Live freshness checks (`2026-12-17T07:42Z–07:43Z`):**
   - `tools/novelty_grep.py "1202.2600" "tcs.2013.04.020" "singularity index" "singind" "varsing"`: `0 lines across 0/946 files`.
   - `tools/isitsolved_watch.py query --no-fail "1202.2600" "singularity index" "singind" "varsing"`: all unrelated hits (`1202.2600` = antipodal circle report, `singularity index` = Fano indices / misc, `singind` = `0`, `varsing` = Gilbert–Varshamov / critical forests).
   - `lefttosolve.com/api/problems?q=1202.2600&limit=10`: `0` exact `1202.2600` hits.
   - `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` hits.
   - `watch/snapshots/eccc/eccc-2026-index.md` (`latest=TR26-377`): `0` hits.
   - Google Search (`4` queries: `"1202.2600" "singularity index"`, `"singularity index" "singular variables"`, `"varsing" OR "singind" "Kullmann" OR "Zhao"`, `"tcs.2013.04.020" "singularity" OR "Conjecture"`): `0` prior resolutions (`Irreducible Subcube Partitions` EJC 2023 and `LIPIcs.ITCS.2024.48` *Proving Unsatisfiability with Hitting Formulas* are unrelated).

## Coverage Gaps / Limitations
- `gh` REST API hit hourly 403 (`#901`), so used local `07:00Z` `cslib-frontier-tree.json` snapshot.
- OpenAlex free daily IP budget exhausted (`$0 remaining; resets at 12:13 UTC`); Semantic Scholar API rate-limited.
- Note for Gate 5 (`AUDIT.md` `M1`–`M2`): update `v2` → `v5` in `TARGET.md`/`PROOF.md` and fix `PROOF.md` L85 `"d branching variables"` → `"2^d - 1 branching variables"`.
