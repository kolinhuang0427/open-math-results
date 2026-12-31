# Adversarial Audit Report — `dave-1906.04199-linear-modulus`

- **Auditor:** `audit-4` (Pro-tier adversarial mathematician; independent blind audit prior to packaging, followed by full sign-off check of the packaged target)
- **Date:** 2026-12-31
- **Audited Files:**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/verify.py)
- **Prior Blind Audit & Gate 3 References:**
  - Blind audit of initial draft: [blind-audit-thm1-audit-4-20261231.md](file:///Users/kolin/Documents/open-math/targets/carton-mfcs2022.28-cont-reg-det-reg/notes/blind-audit-thm1-audit-4-20261231.md)
  - Independent Gate 3 novelty audit (`watch-3`, `G3_PASS`): [g3-dave-1906.04199-watch-3-20261231.md](file:///Users/kolin/Documents/open-math/watch/g3-dave-1906.04199-watch-3-20261231.md)
- **Verdict:** **`PASS`** (Zero mathematical, logical, notational, citation, or verification defects; all 5 pre-promotion patches from the blind audit faithfully applied; `verify.py` passes cleanly under `-B -W error -u` with zero floats; Gate 3 `G3_PASS` with transparent historical residual disclosure below).

---

## 1. Primary Source, Verbatim Conjecture, and Citation Verification

Verified directly against both the LaTeX source (`main.tex`, `appendix.tex`) and the compiled PDF (`tools/.arxiv_cache/pdf/1906.04199.pdf`, *LMCS* **18**(2:23), 2022, 29 pp.) of `arXiv:1906.04199v6` (fetched via `.venv/bin/python tools/arxiv_fetch.py`), plus live CrossRef lookup:

- **Verbatim Conjecture (`main.tex:2014–2019`, §6 *Conclusion*):** Matches [TARGET.md#L13-L15](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/TARGET.md#L13-L15) and [PROOF.md#L10](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L10) verbatim.
- **Exact Published `lmcs.cls` Numbering (checked against `1906.04199.pdf` pp. 23:7–23:11):**
  - `Theorem 2.1` (`thm:equivtrans`, p. 23:7): regular functions $\iff$ `2DFT_pla` definable — cited accurately at [TARGET.md#L19](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/TARGET.md#L19), [PROOF.md#L52](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L52), [PROOF.md#L155](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L155).
  - `Definition 3.1` (`def:computability`, p. 23:8): Turing-machine computability and modulus of continuity — cited accurately at [PROOF.md#L27](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L27), [PROOF.md#L232](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L232).
  - `Definition 3.2` (`def:continuity`, p. 23:8): continuity and uniform continuity / modulus of continuity — cited accurately at [PROOF.md#L5](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L5), [PROOF.md#L153](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L153), [PROOF.md#L226](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L226).
  - `Example 3.3` (p. 23:9): $f_{\mathrm{dbl}}$ uniformly computable — cited accurately at [PROOF.md#L239](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L239).
  - `Theorem 3.4` (`thm:cc`, pp. 23:9–23:10): effectively reg-preserving uniform continuity $\iff$ uniform computability with TM modulus $m'(i) = m(i) + i$ — cited accurately at [TARGET.md#L22](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/TARGET.md#L22), [PROOF.md#L231](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L231).
  - `Proposition 4.3` (`prop:bad-pairs`, p. 23:11): bad-pair characterization of non-uniform continuity — cited accurately at [PROOF.md#L226](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L226).
- **External Citations Verified Live:**
  - `arXiv:1906.04199v6` (v1 2019-05-15, v6 2024-09-18), `doi:10.46298/lmcs-18(2:23)2022` (*LMCS* **18**(2:23), 2022), `doi:10.4230/LIPIcs.CONCUR.2020.43` (*CONCUR 2020*, LIPIcs Vol. 171, pp. 43:1–43:17).
  - R. E. Greenwood and A. M. Gleason, *"Combinatorial Relations and Chromatic Graphs"*, *Canadian Journal of Mathematics* **7** (1955), pp. 1–7, `doi:10.4153/CJM-1955-001-4` (verified via CrossRef API).
- **Hygiene Check:** `grep` for stray internal references (`audit-`, `scout`, `watch`, `check-`, `#6`, `2DMT_pla`, `notes/`, `pro-attempt`, `blind-audit`, `coordinator`) returned **0 hits** in `PROOF.md` and `verify.py` (and only standard `- **owner:** audit-1` metadata in `TARGET.md`).

---

## 2. Verification of All 5 Required Pre-Promotion Patches & Line-by-Line Proof Audit

All 5 required patches from the blind audit are cleanly implemented with **zero** newly introduced gaps:

1. **Patch 1 — Genuine standalone zero-float `verify.py` (`PASS`):**
   - Executed `.venv/bin/python -B -W error -u targets/dave-1906.04199-linear-modulus/verify.py` → Exit `0`, `AST_ZERO_FLOAT_OK`, `ALL_CHECKS_PASSED`.
   - Inspected all `952` lines of [verify.py](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/verify.py): contains zero unrelated code, enforces an AST check banning float literals / `float` / `/` / `/=`, and checks:
     - Exact Greenwood–Gleason recurrence $c_r = r! \sum_{k=0}^r \frac{1}{k!} = \lfloor e \cdot r! \rfloor$ and integer tail bounds for $r = 1 \dots 50$, plus literal affine checks for $m(i) = (2i+3)N$ and $m'(i) = (2N+1)i + 3N$ (`i = 0..9`);
     - Exhaustive monoid identity, associativity, size bound $|M_{\mathcal{T}}| \le (4|Q|+1)^{2|Q|}$, and morphicity $\phi_{\mathcal{T}}(w_1 w_2) = \phi_{\mathcal{T}}(w_1)\cdot \phi_{\mathcal{T}}(w_2)$ across 4 concrete `2DFT_pla`s (`2,139` concatenations total, exercising $\bot$ on undefined transitions, stay transitions $d = 0$, and multi-letter outputs $|\gamma| \in \{2, 3\}$);
     - Constructive end-to-end execution of Theorem 1's clean-block selection, $K_{N+1}$ coloring, monochromatic triangle extraction, and pumping ($k = 1 \dots 5$) across 5 test cases (`f_mir` at $j=0$ and $j=3$, boundary $A=0, s_1=0$ preserving $p_0$ at $\vdash$, differing prophetic states $p_x \neq p_y$ inside the clean block, and 3 complete silent two-way traversals $L\to R, R\to L, L\to R$ inside $\rho_1$);
     - Tightness witness `f_dbl` ($121$ pairs) and $O(1)$-modulus counterexample `f_lc`.

2. **Patch 2 — Tightness & Constant Scope ([PROOF.md#L237-L242](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L237-L242)) (`PASS`):**
   - Replaces the earlier inaccurate $\Theta(i)$ remark with exact worst-case tightness ($\mathrm{id}$, $f_{\mathrm{dbl}}$ with $m^*(i) = i$), explicitly gives the non-constant $O(1)$-modulus example $f_{\mathrm{lc}}(aw)=(ab)^\omega, f_{\mathrm{lc}}(bw)=(ba)^\omega$ ($m^*(i) = 1$ for $i \ge 1$), and transparently discloses that $2N \le 2\lfloor e \cdot (|Q_P|^2 |M_{\mathcal{T}}|^2)! \rfloor$ is factorial in transducer size (not tight in $|Q|, |Q_P|$).

3. **Patch 3 — Exact `2DFT_pla` Model, Monoid Lemma 1, and Greenwood–Gleason Lemma 2 ([PROOF.md#L33-L148](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L33-L148)) (`PASS`):**
   - Uses `2DFT_pla` (no acceptance condition) matching `1906.04199v6` verbatim, notes degenerate $\mathrm{dom}(f) = \emptyset$ / $\Sigma = \emptyset$ / $\Gamma = \emptyset$ cases, and defines $\bot$ as internal looping (including stay loops) **or** hitting an undefined transition of partial $\delta$.
   - **Lemma 1 ([PROOF.md#L106-L125](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L106-L125)):** Audited line-by-line. Explicit identity $1_M(q,L)=(q,R,0)$, $1_M(q,R)=(q,L,0)$, cardinality bound $|M_{\mathcal{T}}| \le (4|Q|+1)^{2|Q|}$, termination of boundary walk in $\le 4|Q|+1$ steps, left/right identity proof (noting $(1, q', R) \neq (1, q, L)$), 3-block walk associativity proof (covering finite exit, $\bot$, eventual trapping in $\{1,2\}$ or $\{2,3\}$, and infinite visits to both $1$ and $3$), and boundary-crossing morphicity proof (covering $\varepsilon$, stay moves, multi-letter outputs, and $\max$ on producing bits) are all rigorous and gap-free.
   - **Lemma 2 ([PROOF.md#L129-L146](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L129-L146)):** Audited line-by-line. Base case $R_3(1) - 1 = 2$, pigeonhole step $R_3(r) - 1 \le r(R_3(r-1)-1) + 1$, exact unrolling $c_r = r! \sum_{k=0}^r \frac{1}{k!}$, and strict Taylor tail inequalities $0 < T_1 < \frac{13}{18} < 1$ and $0 < T_r < \frac{1}{r} < 1$ ($r \ge 2$) prove $2 \le R_3(r) - 1 \le \lfloor e \cdot r! \rfloor$ cleanly for every $r \ge 1$.

4. **Patch 4 — Step 3 Finite-Crossing Decomposition & $\lambda_m$ Suffix ([PROOF.md#L216-L223](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L216-L223)) (`PASS`):**
   - Determinism + $\sup\{\mathrm{pos}(R_1)\} = \infty$ proves no configuration $(q, \ell)$ is revisited, hence each cell $\ell \in \{0, \dots, A+s_2\}$ is visited $\le |Q|$ times, yielding the finite-crossing decomposition $R_1 = \sigma_0 \tau_1 \sigma_1 \cdots \tau_d \sigma_d \lambda_1$ with infinite suffix $\lambda_1$ strictly inside $\widetilde{\beta}_1$ carrying $\sup\{\mathrm{pos}(\lambda_1)\} = \infty$, $|\mathrm{out}(\lambda_1)| = \infty$, and $\mathrm{Inf}(R_{1,k}) = \mathrm{Inf}(\lambda_1) = \mathrm{Inf}(R_1)$ (covering Muller acceptance as well). All traversals inside $\rho_1$ are complete with $b_\ell = 0$, preserved by $e_1^k = e_1$, giving exact $\mathrm{out}(\rho_{1,k}) = \mathrm{out}(\rho_1)$ even under multi-letter outputs.

5. **Patch 5 — Literal Affine Modulus, Boundary Check, and Corollary 1 ([PROOF.md#L15-L30](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L15-L30), [PROOF.md#L201-L234](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md#L201-L234)) (`PASS`):**
   - $m(i) := (2i + 3)N = 2Ni + 3N$ is literally affine for all $i \ge 0$ (checked explicitly at $i = 0$).
   - Step 1 explicitly verifies the boundary case $A = 0, s_1 = 0$ ($\alpha = \varepsilon$, $p_0 = p_{s_2}$) preserves $(\vdash, p_0)$.
   - Contradiction directly refutes Definition 3.2 (`main.tex:703–707`, choosing $k \ge m^*(i)$) as well as Proposition 4.3 (`main.tex:869–896`).
   - Corollary 1 validly substitutes $m(i) = 2Ni + 3N$ into the Algorithm 1 bound $m'(i) = m(i) + i$ from `1906.04199v6` Theorem 3.4 (`p. 23:10`), which holds for any modulus $m$ of $f$ (verified against the Algorithm 1 loop on `1906.04199.pdf` pp. 23:9–23:10).

---

## 3. Novelty & Prior-Art Status (Gate 3 Summary & Honest Residuals)

Per independent Gate 3 report [g3-dave-1906.04199-watch-3-20261231.md](file:///Users/kolin/Documents/open-math/watch/g3-dave-1906.04199-watch-3-20261231.md) (`watch-3`, **`G3_PASS`**), corroborated by `audit-4`'s independent checks:
- **OpenAlex (`W3082414006`, merging all arXiv, LMCS, and CONCUR DOIs):** `cited_by_count = 8`, `counts_by_year = {2024: 1, 2023: 2, 2021: 2, 2020: 3}` — **`0` citations in `2025–2026`**.
- **Semantic Scholar:** `6/6` (`next=None`) for both `ARXIV:1906.04199` and `DOI:10.46298/lmcs-18(2:23)2022` (all 5 arXiv eprints `2406.11488`, `2302.06672`, `2204.11235`, `2103.05674`, `2101.07038` scanned clean; `CorpusId:232170270` cleared as Filiot–Winter rational uniformization; `CONCUR.2020.43` `404`).
- **Additional `2020` OA citer identified:** `W3023763951` (Exibard–Filiot–Reynier, *FoSSaCS 2020*, `10.1007/978-3-030-45231-5_12`, predecessor to `2101.07038` data-word transductions).
- **OCv2 (`lmcs=2, concur=2`, self/version links), CrossRef (`lmcs refby=0, update-to=None`), DataCite, Zenodo, Figshare, HexagonMath, HAL, `gh` (`lefttosolve2`, `suii00`, global), `novelty_grep`, `isitsolved_watch`, and web searches:** `0` prior resolutions found.
- **Explicit Residuals (disclosed honestly):**
  - OpenAlex `filter=cites:` was `429`-rate-limited, leaving **`2` historical `2020` + `1` historical `2023`** OA citers unenumerated (while **`0` `2025–2026`** OA citers are unenumerated);
  - CrossRef `CONCUR.2020.43` (`429`), S2 `CorpusId:232170270` detail (`429`), `DBLP` (skipped due to Anubis `202`), and unread PDFs for Douéneau-Tabot's 2023 thesis (`tel-04690881`) and paywalled *IJFCS 2023* (`10.1142/S012905412348009X`, whose predecessor `2103.05674` eprint was scanned clean).

---

## 4. Final Verdict

**`PASS`** — [PROOF.md](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/PROOF.md) and [verify.py](file:///Users/kolin/Documents/open-math/targets/dave-1906.04199-linear-modulus/verify.py) rigorously settle the open linear (affine) modulus of continuity conjecture of Dave, Filiot, Krishna, and Lhote (`arXiv:1906.04199v6`, *LMCS* **18**(2:23) 2022, §6) with zero mathematical or verification defects.
