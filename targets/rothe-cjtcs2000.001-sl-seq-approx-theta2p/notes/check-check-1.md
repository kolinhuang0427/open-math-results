# Gate 1 Check — `rothe-cjtcs2000.001-sl-seq-approx-theta2p` (`check-1`)

**Verdict: PASS** *(main theorem and proof are completely sound; 3 tiny non-blocking nits noted below)*

## 1. Files & Primary Source Verified
- `TARGET.md` (45 lines), `PROOF.md` (154 lines), and `verify.py` (338 lines) exist; no `CONTESTED.md`.
- Local dedup clean (`targets/*rothe*` has only the distinct siblings `sl-seq-exact-color` [`r = 1`], `dd-seq-exact-color`, `dd-seq-approx-theta2p`; `INDEX.md`/`RESULTS.md` have 0 hits for `sl-seq` / `2000.001`).
- Verbatim open question verified directly in `scratch/rothe00/cj00-01.pdf` PDF p. 16 (= numbered p. 14): matches `TARGET.md:21`.
- Reused lemmas (Lemmas 1, 3, 4 and `D_{u, s}` Helper Claim) checked against sibling `targets/rothe-cjtcs2000.001-sl-seq-exact-color/PROOF.md` (lines 1–135; already Gate 1 PASS).

## 2. Proof Audit — SOUND
- **Upper bound (`∈ P^{NP}_{||}`):** `2n` parallel non-adaptive `NP` queries compute exact `χ(G)` and `sl(G)`; accept iff `q · sl(G) ≤ p · χ(G)` (with `n = 0` accepted immediately).
- **Lemma A (`K_{A, B}` Twin-Forcing):** Exact — `R` has no edges to `{a, b}`, so `b`'s already-colored neighbors carry `F ∪ U_1 ∪ U_2`, and `c(a) ∉ U_2` (as `a` is joined to all of `L`), yielding `c(b) = c(a) ∉ F`.
- **Lemma A Corollary (`C_s^{forc}`):** `r_i = 10^{4T + 4(s - i + 1)} C` strictly separates core `L_1..L_T` (max init deg `< 3 · 10^{4T-1} C < r_s`) and blocks `i = s, ..., 1` (`r_i + N < 10^4 r_i = r_{i-1}`). Every `SL`-ordering deletes `L_1..L_T` before `H_s ∪ {a_s, b_s}`, then blocks `s, ..., 1` in order, forcing `s` distinct colors on `V(C_s)`. Witness deletion order checks at `(r_i, r_i)`, `(r_i-1, r_i)`, `(m-2, m)`, `(m-2, m-1)`, `(0, 2)`, and `(0, 1)` (both `i ≥ 2` and `i = 1`), yielding `V(C_s) = {1, ..., s}` and all `L_i, R_i ⊆ {1, 2}`.
- **Lemma B (`D_3^{\circ k}`):**
  - Claim 1 (`χ = 2^k X`): upper bound colors `c=a` with `{1..Y}` and `c=b` with `{Y+1..2Y}`; lower bound `6Y ≤ 3|U \ T| + 2|T| = 3|U| - |T| ≤ 3|U|` gives `|U| ≥ 2Y`.
  - Claim 2 (`SEQ ≥ 3^k X` for any meta-layer-respecting ordering and finite blocked `F`): order-isomorphism `ι: ℤ_{≥1} ≅ ℤ_{≥1} \ F` reduces to `F = ∅`; gap-free initial segments `S_{1,a} = {1..α}`, `S_{1,b} = {1..β}` with WLOG `α ≥ β`; `G'_{2,b}` has exact external color set `S_{1,a}` (no edges to `G'_{1,b}` or `G'_{2,a}`), so `S_{2,b} ⊆ {α+1, ...}` is disjoint from `S_{1,b}`; `G'_{3,a}` has exact external color set `S_{1,b} ∪ S_{2,b}`, giving pairwise disjoint `S_{1,b}, S_{2,b}, S_{3,a}` of total size `≥ 3Y = 3^k X`.
  - Claim 3 (`SEQ = 3^k X` witness): pairwise non-adjacent copies of `B_0^{core}` in each layer `L_ℓ` see the exact same blocked set `F`, use `ι({1..X})` independently, and private `D_{u, s_{\ell, g}}` attachments (`c(u) ≥ s + 1 ≥ 4`) stay in `{1, 2} ⊆ {1..s}`.
- **Gadgets & Final Threshold:**
  - `M = 3^k - 2^k ≥ 1`, `a = p - q ≥ 1`, `b = q·3^k - p·2^k ≥ 0`, `s = ⌊2p/q⌋ + 1 ≥ 3` satisfy `a·2^k + b = qM`, `a·3^k + b = pM`, and `0 < qs - 2p ≤ q < 2q ≤ pqM` (using `p ≥ 2, M ≥ 1`).
  - `T = a·3^k + b` layers (`b = 0` works seamlessly, e.g., `r = 3/2` gives `k=1, M=1, a=1, b=0, s=4, T=3`).
  - Degree separation holds strictly: `2 s_{\ell, g} + N < 10 s_{\ell, g}` (as `N < C ≤ s_{\ell, g}`), `2 s_{1,1} + N < 10 s_{1,1} < r_s`, `r_i + N < r_{i-1}`, and `deg_out(u) ∈ [2s, N]` satisfies the Helper Claim (`s ≥ 3`).
  - `A_0^{good}` has `qM` copies of `A_0^{core}` with `C = N + 10 > qM|V(A_0^{core})| + 2`, giving `χ = sl = qMY + 2`.
  - `B_0^{bad}` has `χ = qMX + 2`, `sl = pMX + s`.
  - Complete joins `B_0^{core} = ⊕ G_{2j-1}`, `A_0^{core} = ⊕ G_{2j}` give `Y - X = 1` iff `t` is odd (`Y - X = 0` if `t` is even).
  - For `H = B_0^{bad} ⊔ A_0^{good}`, `q(qMY+2) < p(qMY+2)` always, so `q·sl(H) ≤ p·χ(H) ⇔ qs - 2p ≤ pqM(Y - X) ⇔ Y - X = 1 ⇔ x ∈ L`. Polynomial size `O_r(N^2)`.

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** (`scratch/check_rothe00_sl_approx.py`, zero floats, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`:
  - Exit `0`, `CLEANROOM_ROTHE00_SL_APPROX_ALL_OK` (`LEMMA_A_OK perms=720 sets=6`, `CROWN_FORC_OK s=3,4,5`, `LEMMA_B_OK` incl. exact `χ(D_3(K_2))=4`, exhaustive `24^3` meta-layer perms on `D_3(K_2)` across 3 blocked sets, 200 random interleaved orders on `D_3(C_5)` and `D_3^2(K_2)`, `RATIONAL_PARAMS_OK count=12`).
- **Finder's `verify.py`** (`lines=338`):
  - AST audit: `imports=['ast', 'itertools', 'math', 'pathlib']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
  - Run `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-sl-seq-approx-theta2p/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`K42=720 F=5`, `C_s^{forc} s=3..5`, `D_3 k=1,2 asym_p4=6 k2_d3=18`, `ratios=12 X=3..20`).

## 4. Non-Blocking Nits
1. `PROOF.md:63`: explicitly note that layer `(i-1)·3^{k-1} + j` pairs the `j`-th layer of `G'_{i, a}` with the `j`-th layer of `G'_{i, b}` (`j = 1, ..., 3^{k-1}`), matching the `3^k` count and `PROOF.md:124` (and `verify.py:165-171`).
2. `PROOF.md:148`: `verify.py` verifies the 6-coloring upper bound for `D_3(K_3)` and exact layered `SEQ` counts (`9` for `D_3(K_3), D_3(C_5)`, `6` for asymmetric `P_4`, `18` for `D_3^2(K_2)`), relying on Lemma B(1)'s 3-line proof for the `χ` lower bounds rather than running backtracking `χ` on `D_3(K_3)`/`D_3(C_5)`/`D_3^2(K_2)`.
3. `verify.py:199`: unused local variable `pi_asym: list[str] = []`.

## 5. Residuals (Gate 2/3)
- Awaiting `watch-4` Gate 2 note on `SL-SEQ-r-APPROX` (same pure-OA *CJTCS* 2000 Art. 1 source cleared on `DD-SEQ` `#1056`/`#1083` and `SL-SEQ r=1` `#1129`, carrying GRRW'10 Ch. 7 paywalled residual and `OA $0`/`S2 429` cooldown).
