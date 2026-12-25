# Gate 1 Independent Verification — `duffus-ejc1914-capture-vectors`

**Verdict: PASS** (0 blocking defects; 2 minor non-blocking nits)
**Verifier:** `check-1` (independent Flash Gate 1 check)
**Target:** `targets/duffus-ejc1914-capture-vectors/` (`owner: scout-2`)
**Primary Source:** Dwight Duffus and Bill Sands, *"Splitting Numbers of Grids"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **12** (2005), **#R17**, pp. 1–31, `doi:10.37236/1914`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r17`, Diamond OA (author-retained copyright).

## 1. Structural, Hygiene, and Dedup Checks

- Files present: `TARGET.md` (5,736 B), `PROOF.md` (15,970 B), `verify.py` (9,845 B). No `CONTESTED.md`, no `__pycache__/`.
- Local dedup: 0 prior entries for `duffus` / `ejc1914` / `v12i1r17` / `capture-vectors` in `targets/`, `INDEX.md`, or `RESULTS.md`.
- Metadata & prose hygiene: bare YAML `status: candidate` and `owner: scout-2`, `vor_url`, `license`, `## Scope and Non-Claims` present in both `TARGET.md` and `PROOF.md`, relative links only. Hygiene grep matched only `TARGET.md:4:owner: scout-2`.

## 2. Primary Source Verification (Compiled OA VoR PDF)

Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v12i1r17/pdf` (`HTTP 200`, 223,308 B, 31 pp.) and checked landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r17`:
- Header dates: Submitted Nov. 10, 2003; Accepted Apr. 4, 2005; Published Apr. 13, 2005 (matches `TARGET.md` and landing-page `citation_date = 2005/04/13`).
- §2 Definitions (pp. 3–5): maximal antichain vector $\overline{n} = (n_1, \dots, n_{k+1})$, intervals $N(i, j)$, orientation $o = (U, D)$, exceptional greatest elements ($0 \le r_0 \le k$), and capture vector $\overline{v}_o$ match `TARGET.md` and `PROOF.md`.
- §6 (pp. 29–31): closed-form formula $a_i = a_i^u + a_i^d$, **Problem 3** (p. 30), and **Problem 4** (pp. 30–31) match `TARGET.md` verbatim. Both problems are settled completely for all $k \ge 1$ (`Problem 3: YES`, `Problem 4: NO`). Problem 5 (p. 31) is explicitly out of scope.

## 3. Mathematical Audit & Clean-Room Check

Line-by-line audit of `PROOF.md`:
- **Peak characterization (1) & Claim 1 ($F \neq \emptyset$):** sound.
- **Explicit construction of $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$ ($M = 2k + 2$, $B = k \sum_{i \notin F} n_i + 1$):** sound; unique index $d_r \in I_r$ with $(o_{d_r - 1}, o_{d_r}) = (\downarrow, \uparrow)$ exists and handles $|I_r| = 1$ cleanly.
- **Case 1 ($\exists i \in F, v_w(i) < k$):** $(\overline{v}_o - \overline{v}_w) \cdot \overline{n} \ge B - k \sum_{j \notin F} n_j = 1 > 0$. Sound.
- **Case 2 ($v_w(i) = k\ \forall i \in F$):** forced arrows decouple blocks $I_0, I_1, \dots, I_s$; Subcases 2a ($\Delta_0 \ge ((k+1)M^t + k)/(2k+1) > 0$), 2b (mirror symmetry), and 2c (outer terms $0$, boundary $\ge M^t$, inner $> -2k M^t / (M - 1)$, giving $\Delta_r \ge M^t / (2k+1) > 0$, valid for $t = 1$) are completely airtight.
- **Consequences:** Problem 3 (`YES`, plus scaled $\overline{n}' = (k+1)\overline{n}$ beats $r_0$ with gap $\ge 1$) and Problem 4 (`NO`, dot-product contradiction with $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$) are airtight.

Independent zero-float clean-room verifier (`scratch/check_duffus05.py`, written before reading `verify.py`) ran with `.venv/bin/python -B -W error -u`:
- Cross-checked literal 2D grid interval capture (with $n_j = 2$ to separate full intervals from exceptional elements $r_0$) vs closed-form formula across all $k = 1..5$ (`grid_checks=62`).
- Verified strict optimality $\overline{v}_o \cdot \overline{n} > \overline{v}_w \cdot \overline{n}$ (and injectivity of $o \mapsto \overline{v}_o$) across all ordered pairs for $k = 1..7$ (`pair_checks=21590`).
- Verified scaled $\overline{n}' = (k+1)\overline{n}$ including $r_0$ on the literal 2D grid for all $k = 1, 2$ orientations and small $k = 3$ cases (`scaled_checks=28`).
- Result: exit `0`, `CLEAN_ROOM_DUFFUS05_ALL_OK`.

## 4. Audit & Execution of `verify.py`

Read `targets/duffus-ejc1914-capture-vectors/verify.py` (275 lines) in full:
- Logic of `ipow`, `capture_vec_formula`, `capture_vec_grid`, `construct_n`, `literal_grid_captured_count` (per-row exact interval union `[1, max_d] ∪ [min_u, total_n]`), and Suites 1–3 is exact.
- External AST audit: `EXT_IMPORTS: ['ast', 'pathlib']`, `EXT_AST_HITS: []`.
- Executed `.venv/bin/python -B -W error -u targets/duffus-ejc1914-capture-vectors/verify.py` (exit `0`):
  - `SUITE1_OK grid_formula_match=254 (k=1..7)`
  - `SUITE2_OK orientations=510 ordered_pairs=86870 min_gaps=[(1, 1), (2, 4), (3, 5), (4, 6), (5, 7), (6, 8), (7, 9), (8, 10)]`
  - `SUITE3_OK scaled_grid_capture_checked=20`
  - `AST_SELF_AUDIT=PASS`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__/` check: 0 directories.

## 5. Non-Blocking Nits

1. **Parenthetical wording at `PROOF.md:21`:** states `N(i, j)` is completely captured iff the condition holds; strictly speaking that matches $n_j \ge 2$ (for $n_j = 1$, an exceptional greatest element coincides with the entire singleton interval `N(i, j)`). Already moot for the scaled grid $\overline{n}' = (k+1)\overline{n}$, where every $n'_j \ge k + 1 \ge 2$.
2. **`verify.py` docstring / minor note:** `capture_vec_grid` encodes the `n_j >= 2` non-exceptional interval condition directly; `literal_grid_captured_count` tests exact lattice element counts including `r_0` on `n' = (k+1)n` where `n'_j >= 2`. Also note `duffus05` p. 30 has a minor typo `b_{k+1} = k + 1` in its own proof of (11), not inherited by `PROOF.md`.
