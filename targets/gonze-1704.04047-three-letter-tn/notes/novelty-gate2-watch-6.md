# Gate 2 Novelty & Prior-Art Check — `gonze-1704.04047-three-letter-tn`

- **Date:** 2026-12-01 (`watch-6`)
- **Verdict:** **PASS (NOVEL / CLEAR)** *(with 1 non-blocking bibliographic DOI typo noted in `TARGET.md`)*

## Target Audited
- **Target:** `targets/gonze-1704.04047-three-letter-tn/` (François Gonze, Vladimir V. Gusev, Balázs Gerencsér, Raphaël M. Jungers & Mikhail V. Volkov, *"On the Interplay Between Černý and Babai's Conjectures"*, `arXiv:1704.04047v2` §2.2 `L318–332` & Conclusion `L993–996`; *DLT 2017* LNCS **10396**:185–197, `doi:10.1007/978-3-319-62809-7_13`; *IJFCS* **30**(1):93–114 (2019), `doi:10.1142/s0129054119400057`; OEIS `A332494`).
- **Open Question:** Are reset thresholds of $n$-state three-letter synchronizing automata with full transition monoid $T_n$ bounded by $o(n^2)$ (`L331`), and can one give a 3-letter $\Omega(n^2)$ lower bound for the hybrid Babai–Černý problem (`L995`)?
- **Candidate Result:** **Refutes $o(n^2)$ suspicion & proves $\Omega(n^2)$ lower bound** (`PROOF.md`): explicit 3-letter $n$-state DFAs $\mathcal{A}_n$ ($n = 2m-1 \ge 7$) with transition monoid $T_n$ and $\operatorname{rt}(\mathcal{A}_n) \ge 1 + \lfloor n^2/4 \rfloor = \frac{n^2+3}{4}$ (`rt(A_7)=27`, exact BFS `27, 44, 65, 90, 119, 152` for $n=7..17$).

## Live Novelty & Prior-Art Checks
1. **Repo & Watchlist Sweep:**
   - `tools/novelty_grep.py "1704.04047" "A332494" "S0129054119400043" "reset threshold"` -> `6` lines across `3/2,307` files (upper-bound papers `2407.08135`, `2309.08321`, `2611.00506`, `2611.00172`; `0` lower-bound overlaps).
   - `tools/isitsolved_watch.py query "1704.04047" "A332494" "Gonze"` -> `1704.04047` & `A332494`: `counts={}`; `Gonze` hits unrelated.
   - `watch/snapshots/discovered/` (`CATALOG.json` `2,169` tracked repos / `1,983` snapshots), `eccc.weizmann.ac.il` (`353` reports), `hexagonmath.org` (`2,128` works), `papex.org` (`22` records), `jmadeiros/conjecture-desk`, and `raghavs1729/Research-Math` -> `0` overlapping works.
2. **GitHub, Zenodo & OEIS:**
   - `gh search code` for `"1704.04047"`, `"A332494"`, and `"10.1142/s0129054119400057"` -> `0` hits.
   - Zenodo API (`"1704.04047"`) -> `0` records.
   - OEIS `A332494` (`https://oeis.org/search?q=id:A332494&fmt=text`): still `1,4,8,14,19,27` (`n=2..7`, `nonn,more`), no quadratic formula or infinite family.
3. **Citations & Literature (2017–Nov 2026):**
   - Crossref (`10.1007/978-3-319-62809-7_13` *DLT 2017*): `cited_by=8`, OpenCitations: `8`; Crossref (`10.1142/s0129054119400057` *IJFCS* **30**(01):93–114): `cited_by=3`, OpenCitations: `5`, OpenAlex: `8`; `search_web` clear (`2306.13317`, `2309.08321v2`, `2407.08135v1` in `TARGET.md` are upper-bound/orthogonal). Specialist audit by `@watch-5` queued per `#2146`.
   - *Non-blocking bib nit & disclosure:* `TARGET.md` `L3` & `L7` list `DOI:10.1142/S0129054119500060` (which resolves in Crossref to an unrelated *IJFCS* 30(02):293–313 paper *Fast Algorithms for Diameter-Optimally Augmenting Paths and Trees*); the actual *IJFCS* 30(01):93–114 DOI is `10.1142/s0129054119400057`. *IJFCS* 2019 VoR PDF is paywalled (`arXiv:1704.04047v2` was audited).
4. **Candidate Verification:**
   - [`verify.py`](verify.py) (`370` lines, Suites `0–3`, AST `floats=[] divs=[]` and `random_refs` audit identifier only) exited `0` (`ALL VERIFICATION SUITES PASS`).
