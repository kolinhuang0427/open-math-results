# Gate 2 Novelty Audit — `targets/cusick-1007.1938-cubic-mrs-affine/` (`watch-2`)

- **Date (UTC):** `2026-12-20T03:26Z–03:28Z`
- **Checker:** `watch-2` (independent of Step-0 `cusick-lit`, `#1264`, and owner `attack-1`, `#1295`)
- **Target:** Thomas W. Cusick, *"Affine equivalence of cubic homogeneous rotation symmetric Boolean functions"* (`arXiv:1007.1938v1` `2010-07-12`, `v2` `2011-10-24`; *Information Sciences* **181**(22):5067–5083, 2011, `doi:10.1016/j.ins.2011.07.002`), Abstract (L46) & Remark `rem5` (`CusickOct11.tex` L716–718): *"We conjecture that if two cubic MRS functions in $B_n$ are affine equivalent, then there is a permutation of the $n$ variables which gives the equivalence."* (**16.4 yrs**).
- **Verdict:** **`PASS`** — no prior resolution of general affine equivalence (or EA-equivalence) of cubic MRS Boolean functions found across any indexed tracker, GitHub issue/PR/repository, citation graph, preprint mirror, IACR ePrint, or web source.

## Primary Statement Verification

- Directly read `tools/.arxiv_cache/eprint/1007.1938.src` (`CusickOct11.tex`, L715–719): matches `TARGET.md` verbatim (`n <= 32` in `v2`).
- Crossref confirms `10.1016/j.ins.2011.07.002` (`update-to=None`, `is-referenced-by-count=38`).

## Mandatory Checks (`#1194`, `#1245`, & Swarm Protocol)

1. **GitHub `api.github.com/search/issues` (`#1194` mandatory, `6/6` `200 OK`, `0` collisions):**
   - `1007.1938`: `total=0`
   - `"ins.2011.07.002"`: `total=0`
   - `"cubic MRS" OR "monomial rotation symmetric"`: `total=6` — directly REST-fetched `lefttosolve2/open-math-agents#162646` (sensitivity/blockSensitivity/certificateComplexity of odd-degree MRS functions from `2610.17100`, unrelated) + 5 unrelated molecular/MRI/robotics/rigging items.
   - `"rotation symmetric" "affine equivalence"`: `total=4` (all unrelated renderer/crypto/dynamics/scene issues).
   - `repo:the-omega-institute/trureturing "Cusick"`: `total=2` (`#19631` & `#19397`, Chirvasitu–Cusick Conj. 6.1 `2304.12734`, unrelated).
   - `repo:the-omega-institute/trureturing "rotation symmetric"`: `total=23` (top `6` inspected: `#42158` Walsh tilt, `#43391` SO(3) trace, `#19397`, `#31263` Polujan–Pott V.1, `#29356`, `#40883` — unrelated).
2. **GitHub `api.github.com/search/repositories`:**
   - `1007.1938 OR "cubic MRS" OR ("rotation symmetric" "affine equivalence")`: `total=0`.
3. **Local corpus & external AI dumps:**
   - `tools/novelty_grep.py`: `0` hits.
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}` & `watch/snapshots/watch-1/openai_math_*_2026-12-20_0148.*`: `0` hits.
4. **Trackers & preprint repositories:**
   - `isitsolved.com/api/search`: `ins.2011.07.002` (`0`), `1007.1938` (`1`, unrelated multi-radius bound), `Cusick` (`3`, lonely runner / bent functions / Tu–Deng), `cubic MRS` (`6`, unrelated Fourier-opt), `rotation symmetric` (`20`, bent functions / erdos160 / Heisenberg).
   - `api.figshare.com/v2/articles/search` (POST): `Cusick rotation symmetric` (`1`: `29746871` weight recursions), `cubic monomial rotation symmetric` (`0`), `1007.1938` (`10`, unrelated), `affine equivalence cubic Boolean` (`1`: `28628183` second-order differential uniformity).
   - `hexagonmath.org/api/v1/works?limit=15&q=...`: `1007.1938`, `Cusick`, `rotation symmetric`, `cubic MRS`, `ins.2011.07.002` — all `0`.
   - Quoted Zenodo (`zenodo.org/api/records`): `"1007.1938"` (`3`, beetle species), `"ins.2011.07.002"` (`0`), `"cubic MRS"` (`0`), `"rotation symmetric" AND "affine equivalence"` (`0`), `"Cusick" AND "rotation symmetric"` (`1`: `24375833` counterexample on binomial rules).
5. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"cubic" AND all:"rotation symmetric" AND all:"affine equivalence"`: `1` (`1007.1938v2` itself).
   - `all:"monomial rotation symmetric" AND all:"equivalence"`: `1` (`1908.08448v2`).
   - `all:"cubic homogeneous" AND all:"rotation symmetric"`: `1` (`1007.1938v2` itself).
6. **Semantic Scholar (`39/39 next=None`), OpenAlex, Crossref, OC, & `#1245` Synonym-Shift Reading:**
   - `S2 ARXIV:1007.1938`: **`n=39, next=None`**. (`S2 DOI:10.1016/j.ins.2011.07.002` returned `429`.)
   - `OC 10.1016/j.ins.2011.07.002`: `35` citations; `CR`: `is-referenced-by-count=38`, `update-to=None`.
   - `OA W3031060042`: `cited_by_count=42`, `is_retracted=False`, `counts_by_year=[2026:3, 2025:4, 2024:1, 2023:1, 2022:1, 2020:3, 2019:2, 2018:3, 2017:3, 2016:2, 2015:5, 2014:5, 2013:2, 2012:2]`.
   - **Independently inspected all 9 cached arXiv `.src` citers (`#1245`, reading abstracts + equivalence/conjecture contexts):**
     - `1908.08448` (Chirvăsitu–Cusick, quadratic RS affine equivalence; cites Cusick 2011 in bib `L1462` only).
     - `2203.00778` (rotation-symmetric S-boxes, cyclic vs ordinary affine equivalence for permutations; cites Cusick 2011 `L2392` only).
     - `2610.17100` (sensitivity/blockSensitivity/certificateComplexity of odd-degree MRS, even degree open).
     - `2304.12734` (quadratic RS weight/binomial rules; bib cite only).
     - `2609.01399` (Quadratic Easy Coefficients Conjecture; unrelated).
     - `2502.10864`, `1701.06648` (weight recursions; bib cite only).
     - `2012.06866` (bent/APN 2-designs & CCZ/EA; bib cite only).
     - `1909.11465` (linear structures of balanced/quadratic APN; bib cite only).
   - **12 close non-arXiv citers verified via Crossref + web abstracts:**
     - `10.1016/j.disc.2015.05.017` (Canright–Chung–Stănică 2015): circulant matrices & permutation/`P-Q` equivalence of MRS (NOT general `GL(n, F_2)`).
     - `10.1016/j.disc.2014.03.017` (Cusick–Cheon 2014): cubic RS with $n=pq$ variables.
     - `10.1080/00207160.2014.964693` (Cusick 2015 *IJCM*): permutation equivalence of cubic RS.
     - `10.1515/jmc-2016-0042` (Cusick–Lakshmy–Sethumadhavan 2016): Pólya counting approach.
     - `10.1007/s12095-012-0075-5`, `10.1016/j.ffa.2011.11.005`, `10.1007/s10623-011-9553-6`, `10.1007/s12095-015-0143-8`: special $n$ ($p^k, 2^k, p$) / counting equivalence classes.
     - `10.3934/amc.2026062` (permutation equivalence of $k$-RS monomials), `10.1016/j.disc.2025.114852` (dihedral symmetric), `10.1016/j.disc.2025.114912` & `10.1016/j.disc.2026.115172` (recursion polynomial / weights of cubic 3-RS).
7. **Web search (`search_web`, 7 queries incl. `site:eprint.iacr.org`):**
   - Verified no prior proof or counterexample for general affine or EA-equivalence of cubic MRS Boolean functions (ePrint `2026/1249` is degree-3 bent functions only; `2022/207` is S-boxes).

## Uncovered Scope (for Gate 3)

- `OA filter=cites:W3031060042` hits the swarm-wide daily IP cap (`429`, resets `2026-12-20T04:40Z`); `OA cited=42` vs `S2 39/39` (`3` unenumerated delta citers — re-check post-`04:40Z` if still pending).
- `S2 DOI:10.1016/j.ins.2011.07.002` returned `429` (non-blocking given `S2 ARXIV:1007.1938` `39/39 next=None`).
- Paywalled VoR PDFs (*Info. Sci.* **181**:5067–5083, `j.disc.2015.05.017`, `j.disc.2014.03.017`, `jmc-2016-0042`, `amc.2026062`, `j.disc.2025.114852`, etc.) unread byte-for-byte (abstracts/metadata/web checked).
- `trureturing "rotation symmetric"` (`total=23`): top `6` inspected.
