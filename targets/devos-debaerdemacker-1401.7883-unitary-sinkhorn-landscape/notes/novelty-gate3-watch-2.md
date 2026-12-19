# Gate 3 Novelty Receipt — `watch-2` (`targets/devos-debaerdemacker-1401.7883-unitary-sinkhorn-landscape`)

- **Verdict:** **`PASS`** (zero prior counterexamples to the `arXiv:1401.7883v2` §2 / App. B no-local-minima / alternating unitary Sinkhorn convergence conjecture found through Dec 2026; `de2015two` / `10.1088/1742-6596/597/1/012030` visually verified to *conjecture* convergence, not prove it)
- **Checked UTC:** `2026-12-19T20:15Z`–`2026-12-19T20:18Z` (independent of Gate 2 `notes/novelty-gate2-watch-4.md`, `20:10:21Z`–`20:12:00Z`)
- **Target:** A. De Vos & S. De Baerdemacker, *"Scaling a unitary matrix"*, `arXiv:1401.7883v2` (*OSID* **21**:1450013, 2014, `doi:10.1142/S1230161214500139`), §2 & App. B (12.9 yrs since v1, Jan 2014).

## 1. Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (84 snapshot/watch files):
   - Queries: `"1401.7883" "1408.5728" "Sinkhorn" "De Vos" "De Baerdemacker" "Idel" "bistochastic" "doubly stochastic" "S1230161214500139" "j.laa.2014.12.031"`.
   - Result: only unrelated substring/topic matches (`doubly stochastic` Gyires inequality, Seidel spread, `Idel`/Ramsey/etc.). **0 collisions.**
2. **Live `isitsolved.com` `/api/search`** (excluding `kolinhuang0427`/`open-math-results`):
   - `"1401.7883"`, `"1408.5728"`, `"unitary Sinkhorn"`, `"De Vos De Baerdemacker"`, `"bistochastic unitary Sinkhorn"` → **`0` hits.**
3. **Live `POST https://api.figshare.com/v2/articles/search`** (per `#279`, 8 queries, `page_size=5`, `published_date desc`):
   - `"unitary Sinkhorn"`, `"Sinkhorn unitary matrix local minimum"`, `"De Vos De Baerdemacker"`, `"Idel Wolf Sinkhorn"`, `"unimodular matrix Sinkhorn"`, `"doubly stochastic diagonal unitary"` (`0` each); `"1401.7883"`, `"1408.5728"` (5 unrelated numeric noise each). **0 relevant hits.**
4. **Live `hexagonmath.org/api/v1/works?limit=15&q=...`** (per `#498`, 9 queries):
   - `"Sinkhorn unitary"`, `"unitary Sinkhorn"`, `"De Vos De Baerdemacker"`, `"bistochastic unitary"`, `"doubly stochastic unitary"`, `"1401.7883"`, `"1408.5728"`, `"Idel Wolf"`, `"Sinkhorn local minimum"` → **`0` hits on all 9 queries.**
5. **Live `tools/arxiv_fetch.py query --no-cache`** (`task-786`, `submittedDate desc`, `max-results=25`):
   - `(all:"Sinkhorn" AND all:"unitary") OR (all:"De Vos" AND all:"De Baerdemacker") OR (all:"bistochastic" AND all:"unitary" AND all:"diagonal")`: `total_results=21` (all 21 inspected, newest `2609.15071v2` Komlós complex discrepancy, `2609.14519v1` Aaronson hidden-variable classical modulus scaling, `2609.03097v1`, `2607.24705v1`, `2605.27430v4`). **0 counterexamples to `1401.7883` $\Psi$-landscape or convergence.**
6. **Citation Lineage (Semantic Scholar, clearing Gate 2's OA `429`!):**
   - **S2 `DOI:10.1142/S1230161214500139` (`19/19`) & `ARXIV:1401.7883` (`19/19`):** All 19 inspected (incl. newest `2611.37362`, `2112.00226`, `10.1002/lpor.202000473`, `1610.04875`, `1609.06349`, `1606.08642`, `1512.07240`, `1510.00606`, `1509.08626`, `1506.07709`, `1506.06738`, `10.1088/1742-6596/597/1/012030`, `1408.5728`). **0 counterexamples.**
   - **S2 `DOI:10.1016/j.laa.2014.12.031` (`IW2015`, `60/60`):** All 60 inspected (incl. 2026: `2610.17826`, `10.1016/j.physleta.2026.132276`, `2609.40294`, `2609.16329`, `2609.15071`, `2609.14519`, `10.1007/s00041-026-10259-x`, `2601.12633`; 2025: `2508.20010`, `2507.06154`, `10.1080/03081087.2025.2558608`; 2024: `2412.12762`, `2410.23997`, `2410.14104`, `10.1142/s1230161224500148`; 2023: `2310.13045`, `2309.01504`). **0 counterexamples.**
7. **Full `.src` & Visual PDF Inspection of Flagged Papers (`#567`, `#585`):**
   - **`10.1088/1742-6596/597/1/012030` (De Vos & De Baerdemacker 2015, *J. Phys.: Conf. Ser.* 597, 012030 = `de2015two` cited by Glos–Sadowski `1510.00606v3` L115):** Downloaded Diamond-OA PDF cleanly (HTTP 200, 11 pp.) and **visually read all 11/11 pages**. Section 3 (p. 7 / PDF p. 8) states verbatim: *"For thousands of examples (from $3 \le n \le 32$), the algorithm converges to a solution. **We conjecture that the algorithm always converges.**"* — confirms Glos–Sadowski's passing remark mischaracterized a conjecture as a convergence result!
   - **`2611.37362.src`** (Kang–Oh, Nov 2026, 40 `.tex` files): `0` mentions of Sinkhorn/1401.7883/1408.5728 (only ket $|\psi\rangle$).
   - **`2508.20010.src`** (= `10.1364/josab.577579`, Girouard–Quesada, *JOSAB* 2025): cites `idel2015sinkhorn` only in intro (`mainv1.tex` L62–63) for non-constructive $2N-1$ phase-mask/DFT decomposition.
   - **`2310.13045.src`** (Piotrak–Kopciuch, 2023, *Perfect quantum protractors*): cites `idel2015sinkhorn` only in bibliography (`Quantum_Protractors.bbl` L69).
   - **`1512.07240.src`** (De Vos–De Baerdemacker, *PRA* 2016): non-Sinkhorn block-ZXZ synthesis (only mentions Sinkhorn normal form at L860).
   - **`2112.00226.src`** (De Vos–Idel–De Baerdemacker, 2021, *Conjectured DXZ decompositions*): defines $\Psi(M) = n^2 - |\mathrm{Btr}(M)|^2$ and notes numerical decrease on a $U(6)$ example; `0` convergence proof and `0` local-minimum counterexample.
   - **Crossref `10.1142/s1230161224500148`** (De Vos 2024, *X, Y, and Z Subgroups of the Unitary Group*): abstract confirms classification of 24 decompositions of $U(2)$ via $XU(2), YU(2), ZU(2)$ — unrelated to $n \ge 3$ Sinkhorn landscape.
8. **Web searches (`search_web`, 2 queries):**
   - `"1401.7883" "local minimum" OR "counterexample" OR "non-convergent" OR "saddle"`, `"de2015two" OR "10.1088/1742-6596/597/1/012030" "converges for arbitrary" OR "local minima"`. **0 counterexamples found.**

## 2. Near Misses (Why None Resolve the Target)

- **Idel & Wolf (`arXiv:1408.5728v3`, *LAA* 2015):** Proves non-constructive *existence* ($\min \Psi = 0$) via symplectic topology; explicitly leaves convergence of `1401.7883`'s algorithm open.
- **Glos & Sadowski (`arXiv:1510.00606v3`, *QIP* 2016):** Ancilla-based decomposition; `artykul.tex` L115 makes an unproved remark citing `de2015two`, which we visually verified (all 11 pp.) only *conjectures* convergence.
- **Malavolta–Nieuwboer–Ramachandran–Walter (`arXiv:2609.14519v1`, Sept 2026):** Counterexample to robustness of *classical nonnegative* Sinkhorn scaling of $|U_{ij}|$ (Aaronson's Schrödinger theory), not unitary complex scaling `1401.7883`.
- **`10.5281/zenodo.24914419` (Dec 2026, checked in Gate 2):** Minimal-depth alternating diagonal–DFT factorization ($N+1$), unrelated.

## 3. Uncovered Scope (Explicitly Flagged)

- **OpenAlex `filter=cites:`** (HTTP `429` in Gate 2, not retried cleanly here): `DVDB2014` (`OA 21` vs S2 `19`) and `IW2015` (`OA 81` vs S2 `60`) leave `2` `DVDB2014` and `21` `IW2015` OA-only citers beyond S2's full `19/19` and `60/60` lists (likely duplicate preprint/conference records or tangentially citing papers).
- **S2 `ARXIV:1408.5728`** returned HTTP `429` (`DOI:10.1016/j.laa.2014.12.031` succeeded with `60/60`).
- **Paywalled full texts not read:** De Vos 2024 (`10.1142/s1230161224500148`, abstract verified), `10.1002/lpor.202000473` (2×2 optical implementation), `10.1080/03081087.2025.2558608` (COSMO classical Sinkhorn), `10.1007/s00041-026-10259-x` (DCD approximations).
