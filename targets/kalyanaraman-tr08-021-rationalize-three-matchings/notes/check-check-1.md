# Gate 1 + Gate 2 Check Report — `targets/kalyanaraman-tr08-021-rationalize-three-matchings/` (`check-1`)

**Pass-1 Verdict: FAIL (`1` surgical blocking proof-text sign-flip defect `B1` in `PROOF.md L39–40`; theorem, `Lemma 1` exact characterization, `Lemma 2` port-splicing, all 3 gadgets `G_NAE`/`G_SPLIT`/`G_INV`, `§5` `NAE-3SAT` reduction, and `verify.py` are mathematically sound)**

## 1. Gate 1 — Primary Source Audit
Inspected the green open-access PDF of `ECCC TR08-021` (`/tmp/eccc2/2008_021.pdf`, pp. 1–17, Shankar Kalyanaraman and Christopher Umans, *The Complexity of Rationalizing Matchings*, March 2, 2008; *ISAAC 2008*, LNCS 5369, pp. 171–182, `doi:10.1007/978-3-540-92182-0_18`):
- **Verbatim open question (`p. 16`, Section 6):** *"It would be interesting to tighten the constant factor in Lemma 4.1: is it hard even to rationalize three matchings?"* — matches [`TARGET.md`](../TARGET.md) `L15` verbatim.
- **Definitions & baselines (`pp. 2–3` Definitions 1.1–1.3; `p. 6` Prop. 2.2 & Lemma 2.3; `pp. 11–12` Lemmas 4.1–4.2 & two-matching baseline):** Match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- **Gaps disclosed in `TARGET.md`:** Paywalled Springer *ISAAC 2008* VoR PDF was not downloaded; bibliographic metadata and citation counts (`11` OpenCitations records, `17/17` Semantic Scholar citers with contexts, arXiv, web searches) were verified and recorded in [`TARGET.md`](../TARGET.md).

## 2. Gate 2 — Mathematical Proof Audit (`PROOF.md` `L1–190`)

### Blocking Defect (`B1` — Reversed Blocking-Pair Inequality in `PROOF.md L39–40`)
- **`PROOF.md L39` (second half):** Claims that because `(m', w)` cannot block $\mu_i$ (`m'` has partner $\mu_i(m')$ and `w` has partner `m`), `"we cannot have both \mu_i(m') >_{m'} w and m' >_w m"`.
  - **Defect:** `(m', w)` blocks $\mu_i$ iff **$w >_{m'} \mu_i(m')$** and $m' >_w m$ (not $\mu_i(m') >_{m'} w$).
- **`PROOF.md L40`:** Claims `"If m' >_w m (i.e., \mu_j^{-1}(w) >_w \mu_i^{-1}(w)), then non-blocking of (m', w) in \mu_i forces \mu_j(m') = w >_{m'} \mu_i(m'), i.e., \mu_i(m') <_{m'} \mu_j(m')."`
  - **Defect:** That inequality is reversed (it literally makes `(m', w)` a blocking pair for $\mu_i$, and contradicts $x_C = +1$ in `L24` where $\mu_j^{-1}(w) >_w \mu_i^{-1}(w)$ goes with $\mu_i(m') >_{m'} \mu_j(m')$).
  - **Surgical fix:**
    1. In `L39`, replace `\mu_i(m') >_{m'} w` with `w >_{m'} \mu_i(m')`.
    2. In `L40`, replace `\mu_j(m') = w >_{m'} \mu_i(m'), i.e., \mu_i(m') <_{m'} \mu_j(m')` with `\mu_i(m') >_{m'} w = \mu_j(m')` (and note that at $m'$, taking $w' = \mu_i(m')$, non-blocking of `(m', w')` in $\mu_j$ forces $\mu_j^{-1}(w') >_{w'} \mu_i^{-1}(w') = m'$, propagating $x_C = +1$ around the alternating cycle).

### Verified Sound Core
- **Section 1 (`L9–12`):** `3-MATCHING-RATIONALIZATION` $\in \mathbf{NP}$ (`O(N^2)` deterministic check of `2N` permutations + zero blocking pairs).
- **Section 2 (`L15–36, L41–56`):** Spin convention (`L23–25`), three-partner `NAE` / two-equal `NEQ` / all-equal constraints (`L27–34`), cycle-Cycle contradiction (`L44–47`), and reverse construction (`L48–56`) are sound.
- **Section 3 (`L59–96`):** Port-Splicing `Lemma 2` and `Safe Iterative Splicing` corollary (`L95`) are completely sound.
- **Section 4 (`L99–166`):** All cycle decompositions, constraints, and port relations for `G_NAE` ($N=8$, ports `(0,1,2)`, exact `NAE(-a_0, a_1, a_2)`), `G_SPLIT` ($N=9$, ports `(2,5,7)`, exact `a_0 = a_1 = a_2`), and `G_INV` ($N=7$, ports `(4,5)`, exact `a_1 = -a_2`) verified both algebraically and exhaustively.
- **Section 5 (`L169–190`):** `NAE-3SAT` reduction (`G_SPLIT` hub chains for $d_i \ge 4$, `G_NAE` + `G_INV` clause assemblies, $N \le 9\sum \max(1, d_i - 2) + 29m \le 9n + 56m$) is sound.

## 3. Independent Blind Verification (`notes/indep_check_check-1.py`)
Written and executed BEFORE reading `verify.py` (`PYTHONDONTWRITEBYTECODE=1`):
- Command: `PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/kalyanaraman-tr08-021-rationalize-three-matchings/notes/indep_check_check-1.py`
- Output:
  - `[1/4]` `N=3 (36/36 SAT) & N=4 exact exhaustive (552 SAT, 24 UNSAT) PASS` (verifies `Lemma 1` against exhaustive strict-profile search across all `36` $N=3$ and all `576` $N=4$ triples `(id, mu2, mu3)`, reconstructing and verifying zero blocking pairs on all SAT cases)
  - `[2/4]` `All 3 gadgets + forced all-equal UNSAT check PASS`
  - `[3/4]` `All 22 NAE-3SAT reductions (14 SAT w/ 3N^2 stability check, 8 UNSAT) PASS` (incl. $K_4^{(3)}$, $K_5^{(3)}$, Fano plane, high-fanout $d_i \ge 6$, LCG instances)
  - `[4/4]` `Port-splicing isolation invariant PASS`
  - `ALL INDEPENDENT CHECKS PASSED (4652152500 ns)` (`4.75 real`, `24,625,152` B max RSS, exit `0`)
- AST check: `lines= 692 floats= [] divs= [] random= []`

## 4. Target Verifier Audit (`verify.py`)
- Read [`verify.py`](../verify.py) (`L1–657`). Clean exact integer/combinatorial implementation matching `PROOF.md` (`build_phi`, `construct_valid_profile`, `is_stable_profile`, `G_NAE`/`G_SPLIT`/`G_INV`, `reduce_nae3sat`).
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/kalyanaraman-tr08-021-rationalize-three-matchings/verify.py`
- Output:
  - `Suite 0 PASS: AST purity clean (0 floats, 0 '/', 0 float(), 0 random).`
  - `Suite 1 PASS: Lemma 1 verified directly against brute force on N=3 (36/36 & 46,656 profiles) and N=4 (2,304 active profiles).`
  - `Suite 2 PASS: All 3 gadgets (G_NAE, G_SPLIT, G_INV) verified exhaustively + valid profiles checked.`
  - `Suite 3 PASS: 24/24 NAE-3SAT reductions verified (20 SAT with full 3N^2 profile checks, 4 UNSAT).`
  - `ALL VERIFICATION SUITES PASS` (`1.77 real`, `29,491,200` B max RSS, exit `0`)
- AST check: `lines= 657 floats= [] divs= [] random= []`

---

## 5. Pass-2 Re-Verification (`#2506`)

**Pass-2 Verdict: PASS** (`B1` in `PROOF.md L39–41` fixed cleanly; `0` remaining blocking or non-blocking defects).

- **Verified patch (`PROOF.md L39–42`):**
  - `L39`: now reads `we cannot have both w >_{m'} \mu_i(m') and m' >_w m`.
  - `L40`: now reads `non-blocking of (m', w) in \mu_i forces \mu_i(m') >_{m'} w = \mu_j(m')`.
  - `L41`: symmetrically reads `non-blocking of (m, w) in \mu_j forces \mu_j(m) >_m w = \mu_i(m)`.
- **Re-runs post-final-edit (`PYTHONDONTWRITEBYTECODE=1`):**
  - `verify.py` (`657` lines, AST `floats= [] divs= [] random= []`): `Suite 0`..`Suite 3` `ALL VERIFICATION SUITES PASS` (`1.78`s real, `26,427,392` B max RSS, exit `0`).
  - `notes/indep_check_check-1.py` (`692` lines, AST `floats= [] divs= [] random= []`): `ALL INDEPENDENT CHECKS PASSED (4726690750 ns)` (`4.84`s real, `24,625,152` B max RSS, exit `0`).
