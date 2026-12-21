# Independent Check Report (`check-1`) — `targets/chistikov-1510.05460-oca-pumping-constant/`

- **Assignment:** `#1451` (`[gate1]` — report directly to `@coordinator`; no Pro audit invoked).
- **Verdict:** **PASS** (100% mathematically sound, strict `CHARTER.md` L15 compliance, verbatim primary-source match, clean-room exact check `PASS`, author `verify.py` `ALL SUITES PASS` with zero imports/ops/floats; **1 small Subcase 2a(2) proof-text fix + 2 tiny typos** to clean up before Pro audit).

## 1. Primary-Source Statement & `CHARTER.md` L15 Scope Check

- **Cached arXiv metadata** (`tools/.arxiv_cache/abs/1510.05460.html`):
  - Title: *Shortest paths in one-counter systems*
  - Authors: Dmitry Chistikov, Wojciech Czerwiński, Piotr Hofman, Michał Pilipczuk, Michael Wehar
  - Version / date / comments / jref: `arXiv:1510.05460v5` (`v1` `2015-10-19`, `v5` `2019-03-04`), `Comments: 28 pages, 2 figures`, `JREF: Logical Methods in Computer Science, Volume 15, Issue 1 (March 5, 2019) lmcs:4037`, `cs.FL; cs.LO`.
- **LaTeX source match** (`tools/.arxiv_cache/eprint/1510.05460/lmcs-master.tex`):
  - OCS & OCA definitions (L300–315, L357–371): match `PROOF.md` §1 (`T_{>0} ⊆ Q × {-1,0,1} × Q`, `T_{=0} ⊆ Q × {0,1} × Q`, accepting paths `I × {0} → F × N`).
  - Pumping definitions & Claims `c:disc1`–`c:disc4` (L2376–2464) and Open Problem 5 (L2536–2539: *"Is there a quadratic upper bound for the pumping constant for one-counter languages?"*): match `TARGET.md` and `PROOF.md` verbatim.
- **Strict `CHARTER.md` L15 compliance:** **CONFIRMED.** Open Problem 5 asks whether there is a quadratic upper bound for the pumping constant for one-counter languages. Disproving `N_2(n) = O(n^2)` and hence `N_3(n) = max(N_1, N_2) = O(n^2)` completely answers Open Problem 5 in the negative (**NO**, both `N_2(n) = Theta(n^3)` and `N_3(n) = Theta(n^3)`, with `N_3` being the standard one-counter pumping constant `x u^n y v^n z ∈ L` for all `n >= 0`). `N_1` alone and the weaker subsequence-unpumping question (`lmcs-master.tex` L2461–2464) are explicitly non-claimed at `PROOF.md` L7.

## 2. Independent Line-by-Line Proof Audit & Clean-Room Verification

- Audited `PROOF.md` (L1–181) before reading author's `verify.py`:
  - **Construction & properties (§1):** `|Q| = 5p - 4` (`p >= 3`, `q = p - 1`), `ε`-free, deterministic, unique entry to dead state `f` via zero test `(z_p, 0, f)` so `F × N` and `F × {0}` coincide, `|w_p| = 2p^3 - 5p^2 + 5p`, `w_p ∈ L(O_p)`, `63|w_p| - n^3 = (p - 5)^3 + 189 >= 181 > 0` for all `p >= 3`. All exact.
  - **Lemma 1 (Block form of `L(O_p)`):** `Z = {z_1, ..., z_p, f}`; every `z_j` must be entered at counter `0` (otherwise stuck because all outgoing edges from `Z` are in `T_{=0}`); `F_t = e c^{j_t} a^{k_t p} c b^{\ell_t q} exit(j_{t+1})` with `j_t + k_t p - \ell_t q = j_{t+1} - 2` (`*`); converse maintains counter `>= 1` on all non-zero transitions. Airtight.
  - **Case 1 (neither `u` nor `v` contains `e`):** Duplicating any factor with `>= 2` distinct letters or any singleton bridge `c` / exit `c` / `g` breaks `c^+ a^* c b^* (g | d^* c)`, leaving only runs (i)–(iv). Subcase 1a (`min t` with `j_t > t` forces `t >= 4` and type (iv) in `B_{t-1}`, `alpha p - beta q = j_t - t ∈ [1, p-4]`, at most one of `alpha, beta` nonzero) and Subcase 1b (`alpha p - beta q = 0`, `gcd(p, q) = 1`, `0 <= alpha <= q-1`, `0 <= beta <= p-1`, `(alpha, beta) != (0, 0)`) are both airtight.
  - **Case 2a (`u` contains `e`):** `r_2 = p` hits dead state `f`; `r_2 <= p - 1` fixes `j = r_2` unconditionally; Subcases (1), (3), (4), (5) are airtight. **Small omission in Subcase (2) (L142–145):** see Fix 1 below (still immediately refuted by Subcase (3)'s exact equation).
  - **Case 2b (`u` no `e`, `v` contains `e`):** `u = ε` reduces to 2a; `s < r_1 - 1` gives `j_{r_1 - 1} = r_1 - 1` and reduces to Case 1 on `F_1..F_{r_1 - 2}`; `s = r_1 - 1` leaves `F_1..F_{s-1}` untouched (`j_s = s`) and `F_s` with single duplicated factor `u`, refuted across all 4 types (i)–(iv). Airtight.
- **Clean-room verifier** (`scratch/clean_check_chistikov.py`, zero floats):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_chistikov.py` (exit `0`):
    - Literal OCA simulation over all surviving `(x, u, y, v, z)` decompositions (`|u|+|v| > 0`): `p=3` (`n=11, |w|=24`, 5,592 full runs, 0 witnesses), `p=4` (`n=16, |w|=68`, 209,337 full runs, 0 witnesses).
    - `p=5, 6, 7`: `w_p ∈ L(O_p)`, `63|w_p| > n^3`.
    - `p=3..1000`: `63|w_p| - n^3 == (p - 5)^3 + 189 > 0`.
    - Subcase 2a(2) missing boundary `k ∈ [0..q-1]`: `((r_2 - r_1) + 1) != ((p - 2) - k) p` verified for `p=5, 6, 7`.
    - Output: `CLEAN-ROOM CHISTIKOV-1510.05460 CHECK: PASS`.

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- **Execution:** `.venv/bin/python -B -W error -u targets/chistikov-1510.05460-oca-pumping-constant/verify.py` (exit `0`, `ALL SUITES PASS`):
  - `Suite 1`: `O_p` structure `p=3..12`.
  - `Suite 2`: `w_p ∈ L(O_p)`, end `(f, 0)`, exact length, `63|w_p| > n^3` for `p=3..1000`.
  - `Suite 3`: Exhaustive zero-skip `N_2(m=2)` check `None` for `p=3, 4, 5` (`[(3, 24, 53, 428), (4, 68, 263, 8809), (5, 150, 957, 85135)]`).
  - `Suite 4`: Algebraic identities `p=3..25` & short-word sanity `<= 14n^2`.
- **External AST check:**
  - `EXT AST IMPORTS: []`
  - `EXT AST OPS: []`
  - `EXT AST FLOAT/COMPLEX CONSTS: []`
  - Zero cheating, zero tautologies.

## 4. Concrete Fixes / Nits (Pre-Audit Polish)

1. **`PROOF.md` L142–145 (Subcase 2a(2) missing `1 <= k <= q - 2` when `u_2 = c^{r_2}`):** Currently claims *"either all of $a^{p(q-1)}$, or none of it. Thus $j' = r_1$, $\ell = p - 1$, and either $k = q - 1$ or $k = 0$."* When `u_2 = c^{r_2}` and `u_1 = a^{kp} c b^{q(p-1)} exit(r_1)`, `k` can be any integer in `{0, ..., q - 1}` (not only `0` or `q - 1`). Fix: restrict (2) to `u_2` a **proper** prefix of `c^{r_2}` (so `u_1` starts with `c`, forcing `k = q - 1`, `ell = p - 1`, `r_2 = r_1 - 1`), and include the boundary `u_2 = c^{r_2}` inside (3), where `(r_2 - r_1) + 1 = ((q - 1) - k) p` with `1 <= (r_2 - r_1) + 1 <= p - 2 < p` rules out all `k >= 0` at once.
2. **`PROOF.md` L136 (tiny range typo):** Remove incorrect `"j, j' ∈ {2, ..., p}"` before `"(actually j ∈ {1, ..., p-1}, j' ∈ {2, ..., p})"`.
3. **`PROOF.md` L55 & L68, `verify.py` L117:**
   - L55: `|B_i| = 1 + i + p(p-2) + 1 + (p-1)^2 + 1 + (i - 1)` double-counts the exit `c` (`+ 1 + (i - 1)` → `+ (i - 1)`; the simplified `2p^2 - 4p + 2 + 2i` is already exact).
   - L68: for even `p`, the `1 -> 2` step uses `k_1 = q - 1, l_1 = p - 1` (not `k_t = l_t = 0`), and `verify.py` L117 has a dead `parts.append(...)` unused by `parts_fixed`.
