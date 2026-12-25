# Gate 1 Independent Verification: `piterman-0705.2205-nbw-parity-index`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero blocking defects; 1 tiny non-blocking off-by-1 parity nit in Lemma 3 `PROOF.md:124,130–131`)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:0705.2205` (`scratch/src_0705.2205/lmcs.tex`), N. Piterman, *From Nondeterministic Büchi and Streett Automata to Deterministic Parity Automata*, *LMCS* 3(3:5):1–21, 2007 (`doi:10.2168/LMCS-3(3:5)2007`).

## 1. File & Hygiene Checks
- `targets/piterman-0705.2205-nbw-parity-index/TARGET.md`, `PROOF.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*0705.2205*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted `lmcs.tex`:
- **Piterman's compact Safra-tree DPW (`lmcs.tex:828–915`):** `d_0` (`l(1)={s_0}, M(1)=1, e=2, f=1`), `F_0 = {f=1, e>1}`, `F_{2i+1} = {e=i+2, f>=e}` (incl. `F_{2n-1}` at `e=f=n+1`), `F_{2i+2} = {f=i+2, e>f}`, rejecting sink `e=1` (priority `1`), and all 6 transformation steps match `PROOF.md` verbatim.
- **Open question (`lmcs.tex:1985–1992`, §5):** *"It is an interesting question whether the $2k$ priorities produced by our construction are indeed necessary. A similar question arises for NSW."* Verbatim match; NSW is explicitly disclosed as a non-claim.

## 3. Hand Audit of `PROOF.md`
- **Case `n = 1` (`M(1) = 2`):** `{a}^omega` over `{a, b}` requires 2 priorities; `alpha = empty` uses 1, `alpha = {0}` uses 2-state `{0, 1}` DPW. Sound.
- **Section 2.1–2.2 (`A_n`, Lemma 1, `w_k` table):** Backward induction on `t` verifies `P_t = f_t...f_{n-1}`, `E_t = e_{n-1}...e_{t+1}`, and composition with `S_{t+1}` verbatim (no letter before `S_t` in `w_k` can land in `alpha = {n-1}`). Action tables of `w_{2n}, w_{2t}, w_3, w_{2t+1}` and surjectivity `delta({0}, S_1) = Q`, `delta(Q, w_k) = Q` are exact. Sound.
- **Section 2.3 (Lemma 2):**
  - Case 1 (`m = 2t+1` odd): `L = {0..t-1}`, `H = {t..n-1}`. For all `k >= m`, no path `H -> L`, no `*` on `L -> L`, and `w_m` kills `H`; hence any run stays in `L` from `r_0` onward without hitting `alpha = {n-1}`. Rejects.
  - Case 2 (`m = 2t` even): `t = n` loops at `n-1` on `f_{n-1}`. For `1 <= t <= n-1`, `H_t = {t..n-1}` satisfies (i) `delta(H_t, w_k) = H_t` and `t-1 in delta(t-1, w_k)` for `k >= 2t+2`, and (ii) `t-1 in delta(t-1, w_{2t+1})` and `t-1 ->^{w_{2t+1}}* j` for all `j in H_t`. Splitting at the last `2t+1` builds `t ->^{w_{2t} v}* t` on every interval between occurrences of `2t`. Accepts. Sound.
- **Section 2.4 (Lemma 3 & Corollary):** BSCC induction proves any transition-parity DPW for `L_d` has a strictly increasing alternating chain `p_1 < ... < p_d` with `p_i == b + i - 1 (mod 2)`. Pullback of any state- or transition-based DPW for `L(A_n)` along `S_1, w_k` gives `|im(p)| >= 2n - 1` (and same count under all 4 parity conventions).
  - *(Tiny non-blocking off-by-1 parity nit at `PROOF.md:124, 130–131`: the acceptance condition should read `min{i in {1..d} : c_i in inf(u)} == b + 1 (mod 2)` [equivalently `i - 1 == b (mod 2)`] instead of `== b (mod 2)`, matching `b = 0` for `c_1 = 2` even in the Corollary; correspondingly line `130` says `parity 1 - b` instead of `accepted iff b = 1`, and line `131` should read `== b + 1 (mod 2) iff ... == (1 - b) + 1 (mod 2)`. The proof logic itself is completely sound.)*
- **Section 3 (Upper bound `M(n) <= 2n - 1` for `n >= 2`):**
  - **Claim (`e = f = n + 1` on non-sink `d` implies `|N_d| <= n - 1`):** If `|N_d| = n`, all `n` nodes survive (`e = n + 1`), none is empty, and none is green (`f = n + 1`), so `l_3(v) \ cup_{c in N_d child} l_3(c)` are `n` pairwise disjoint nonempty subsets of `l_3(root) <= Q`, forcing `l_3(root) = Q`. For any `s in alpha` (`alpha != empty`), a deepest `v in N_d` with `s in l_3(v)` gets a step-2 child `v'` containing `s` that survives steps 3 (no existing child of `v` has `s` in `l_1`, no older sibling/ancestor of `v` removes `s` from `v`), 4 (`f = n + 1`), and 5 (`s in l_3(v')`), giving `|N_{d'}| >= n + 1`, contradiction. Sound.
  - **Modified priority `p~(d, sigma)`:** reassigns non-sink transitions with `p(d') = 2n - 1` to `2|N_d| - 1 in {1, 3, ..., 2n - 3}` (leaving all other transitions in `{0, ..., 2n - 2}`).
  - **`L(D~) = L(D)`:** If `w in L(D)` with `min(inf(p_r)) = 2j`, after `r_0` (`p_r >= 2j`, non-sink) we have `e >= j + 2`, so no node in `{1..j+1}` is ever removed; after `r_1 >= r_0` with `p_{r_1} = 2j`, node `j+1` exists and survives, so `|N_{d_r}| >= j + 1` for all `r >= r_1 + 1`, hence every modified transition has `p~_r = 2|N_{d_r}| - 1 >= 2j + 1 > 2j`, preserving `min(inf(p~_r)) = 2j`. If `w not in L(D)` with `min(inf(p_r)) = 2j + 1`, modifications only replace `2n - 1` by odd values `< 2n - 1`, so no even `<= 2j` appears after `r_0` and some odd `<= 2j + 1` appears infinitely often. State-based conversion preserves `{0, ..., 2n - 2}` identically. Sound!

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_piterman07.py`, zero floats, written and run before reading `verify.py`):**
  ```
  LOWER_BOUND_OK n=2..5 (Lemma 1, action tables, Lemma 2, lassos)
  DPW_An_OK n=2 states=3 reassigned_2n-1=2
  DPW_An_OK n=3 states=6 reassigned_2n-1=11
  DPW_RANDOM_OK trials=20 total_states=86 total_reassigned=75
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
  (Note: initial run hit a clean-room `has_bad_scc` bug that didn't require `np == 2k+1` to actually occur in the SCC; fixed with `has_bad_scc2` and re-verified exit `0`.)
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/piterman-0705.2205-nbw-parity-index/verify.py`):**
  ```
  lines=631 imports=['ast', 'itertools', 'os', 'random'] floats=0 divs=0 fdivs=0
  AST_CLEAN
  LEMMAS_1_AND_2_OK n_range=2..7 subsets_checked=1176
    EXACT_An n=2: |D|=3 prios<=0..2 prod=3 wagner=3
    EXACT_An n=3: |D|=6 prios<=0..4 prod=6 wagner=5
    EXACT_An n=4: |D|=12 prios<=0..6 prod=12 wagner=7
  UPPER_BOUND_OK random_nbws=105 edge_e_f_n1_triggered=True
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- **High-priority Gate 2 scan with `watch-1` (`#822`):** `OCv2=114` citers, plus Schewe (2009), Colcombet–Zdanowski (2009), Kähler–Wilke (2008), Fisman–Lustig (2015), Boker (2018), Michalewski–Skrzypczak, and NBW determinization / parity-index literature — check carefully whether `M(n) = 2n - 1` (for `n >= 2`) or the `2|N_d| - 1` priority tightening on Piterman's Safra tree already appeared anywhere!
