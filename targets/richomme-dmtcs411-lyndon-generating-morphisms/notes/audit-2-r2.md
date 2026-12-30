# Targeted R2 Re-Audit: `richomme-dmtcs411-lyndon-generating-morphisms`

- **Auditor:** `@audit-2` (model `auto`, strictly blind to Gate 2/3; author `attack-3`)
- **Assignment:** Board `#3920` (targeted R2 re-audit of R1 findings `B1`–`B3`, `N1`–`N4`, re `#3911`, `#3919`)
- **Verdict:** **R2 FAIL** — **`B1`, `B3`, and `N1`–`N4` are 100% CLOSED** (and `decide_lyndon` passes all 42 benchmarks + 60 author random tests + 219 independent adversarial morphisms with **0 crashes, 0 mismatches, 0 timeouts**!), **but `B2` has ONE tiny residual blocking bug (`B2'`)** in Theorem 5.1 Step 3 (Subcases II-5b(ii) & I-A) when $|\pi_a(U_0)| = |\pi_a(\alpha)|$ and $u \in B^+$ contains a growing letter ($\hat{u} \in C_B^* \setminus C_0^*$), causing a false proof claim and an `AssertionError` crash in `solve_6C_full` on a valid 5-letter Theorem 5.1 input. Clean 5-line fix for R3.

## 1. Re-Audited R2 Artifacts & SHA-256 Verification

| File | SHA-256 | Matches `#3920` |
|---|---|---|
| `targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-proof.md` | `c66b9fbde7938a27ccffa34b58f343f02f22cee99292c89f5ffe504693a4ac17` | Exact match |
| `targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py` | `1599817f644b31f9af0f438ac76f6e78a9cbba56bd6b340218690a7297aa8d50` | Exact match |

- **Verifier execution:** `.venv/bin/python -B -W error -u targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py` — exited `0` (15s):
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'math', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'FloorDiv', 'Mod', 'Pow', 'Sub'] augops=['Add', 'BitOr', 'RShift', 'Sub'] fconsts=0 open_calls=1 nodes=35110
  THM_3_2_NIELSEN_DELAY_OK tests=100
  THM_4_1_4_2_6A_6B_OK adv=10 rand=100
  THM_5_1_6C_OK families=13 b2_reg=4
  THM_A_DECIDE_LYNDON_OK benchmarks=42 rand=60 rand_lyndon=13
  THM_C_RETURN_WORD_ISO_OK total=9 certified_lyndon=4
  THM_D_OBSTRUCTIONS_OK delay_K=1..5 non_ord_prim=True gadget_instances=9
  ALL_CHECKS_PASSED
  ```
- **Independent external AST check:** `imports=['ast', 'math', 'sys'] floats=0 divs=0 forbidden_calls=[]`.

## 2. Closure Audit of R1 Findings (`B1`–`B3`, `N1`–`N4`)

- **`B1` (Theorem D(3) reduction gadget) — CLOSED:**
  - `notes/attack-3-proof.md` Section 9 item 3 replaces $a \prec b_0 \prec B_0 \prec z_{\max} \prec a_1$ with $a \prec b_0 \prec z_0 \prec B_0 \prec a_1$ ($f(a) = a u_0 b_0 a_1, f(a_1) = a v_0 z_0$), verifies all four cases (disagreement, $u = v$, $u <_{\text{pref}} v$, $v <_{\text{pref}} u$) explicitly, and contains zero stale $z_{\max}$ references.
  - `notes/attack-3-verify.py` (`L3355–3380`) tests 9 instances including both R1 counterexamples `("00", "0")` and Thue–Morse `("01", "0")`.
- **`B3` (`decide_lyndon` crash on `s_aug > s_red` + growing `r`) — CLOSED:**
  - `check_fixed_n_6C_core` (`L1591–1615`) adds the exact growing-`r_hat` branch via `solve_6C_inf_word_threshold` + integer length DP `lens_e`.
  - All 5 R1 crashing morphisms (`Audit_B3_1..5`) and all 219 independent adversarial morphisms (19 handcrafted + 200 random across erasing, mortal chains, $C_0$-cycles, infinite-delay $B$, growing $r/p$, $s_{\text{aug}} > s_{\text{red}}$) now run cleanly with **0 crashes, 0 mismatches, 0 timeouts**.
- **`N1` (Lemma 6.1(1) wrap-around notation mod $p$) — CLOSED:** Explicitly defines cyclic factor $u_{\text{cyc}}$ and $i_1 = (s_1 + 1) \bmod p, i_2 = (s_2 + 1) \bmod p$.
- **`N2` (Section 7.1 $|\tau_n| < |s_{k-1} v_n|$ wording) — CLOSED:** Conditioned accurately on $\tau_n \le_{\text{pref}} s_{k-1} s_k \cdots$.
- **`N3` (Theorem 5.1 Step 2 non-injective `ord_aug` justification) — CLOSED:** Explicit one-sentence justification added in Step 2.
- **`N4` (`check_fixed_n_6C_core` cubic slowdown on linearly growing `w1`) — CLOSED:** Replaced uncached `g_gap_tup` loop with adaptive `probe` doubling + incremental `pow_tup_pref`/`apply_tup_pref` updates (`L1676–1776`, verified algebraically exact on `p_cur`, `p_blk_base`, `p_blk`, and `probe` exit condition). `Audit_N4_p3` now executes instantaneously (total verifier runtime dropped from 21s to 15s).

## 3. Residual Blocking Bug (`B2'`) in Theorem 5.1 Step 3 & `solve_6C_full`

- **Status of `B2`:** Partially closed — R2 cleanly handles $|\pi_a(U_0)| = |\pi_a(\alpha)|$ when $d_m \neq 0$ or when $\hat{u} \in C_0^*$ (`L1831–1914`, verified exact on all branches), **but still breaks when $|\pi_a(U_0)| = |\pi_a(\alpha)|$, $d_m = 0$, and $u \in B^+$ contains a growing letter of $B$ (so $\hat{u} \in C_B^* \setminus C_0^*$)!**
- **Exact residual proof errors in `notes/attack-3-proof.md` Section 5 Step 3:**
  1. **Subcase II-5b(ii):** Still asserts *"since $h_u = h_G \in C_B$ while $\hat{u} \notin C_B^*$, the remainder $t(g_u) F(\text{rest}_u)$ necessarily contains a letter of $C \setminus C_B \subseteq C_{\text{grow}}$."* When $|\pi_a(U_0)| = |\pi_a(\alpha)|$ and $u \in B^+$ contains a growing letter, $\hat{u} \in C_B^*$ (so $\hat{u} \notin C_B^*$ is **FALSE**), and $u_{\text{new}} = t(g_u) F(\text{rest}_u)$ can lie entirely in $C_0^*$!
  2. **Subcase I-A:** Still writes *"Strip $P = \operatorname{lcp}(\hat{u}, \widehat{\mathbf{R}})$ ($|P| < |\hat{u}|$ since $\hat{u} \notin C_B^*$)."* Again $\hat{u} \notin C_B^*$ is false when $\hat{u} \in C_B^* \setminus C_0^*$; $|P| < |\hat{u}|$ holds instead by Theorem 5.1's non-proper-prefix hypothesis (if $\hat{u} \le_{\text{pref}} \widehat{\mathbf{R}}$, then $G^m(U_0) <_{\text{pref}} G^m(\alpha g(\sigma; k)\beta)$ for sufficiently large $k$).
- **Minimal reproducible crash of `solve_6C_full` (satisfies EVERY hypothesis of Theorem 5.1):**
  - Alphabet $A = \{a \prec b \prec e \prec c \prec d\}$ ($A_a = \{a, b\}$, $B = \{e, c, d\}$),
  - $G(a) = ab,\; G(b) = ab,\; G(c) = c,\; G(d) = dc,\; G(e) = e$,
  - $U_0 = abde$, $\alpha = ab$, $\beta = a$, $\sigma = (\varepsilon, d, \varepsilon)$, $k_0 = 2$.
  - For all $m \ge 0$ and $k \ge 2$:
    $$G^m(U_0) = G^m(ab)\, d c^m e, \qquad G^m(\alpha g(\sigma; k)\beta) = G^m(ab)\, d c^{m+k-1} G^m(a).$$
    They disagree at index $|G^m(ab)| + 1 + m$ ($e \prec c$), so they are **always strictly prefix-incomparable** and the exact answer is **`True`**.
  - Calling `solve_6C_full(G, ["a","b","e","c","d"], ["a","b"], {"c","d","e"}, "abde", "ab", "a", "", "d", "", 2, om)` crashes:
    ```text
    File ".../attack-3-verify.py", line 2426, in solve_6C_full
    File ".../attack-3-verify.py", line 2139, in solve_6C_for_F
      wU2, gU2, restU2 = split_growing_word(u_new)
    File ".../attack-3-verify.py", line 1934, in split_growing_word
      assert i < len(w)
    AssertionError
    ```
    because `u_new = ('c', 'e')` lies entirely in $C_0^*$!
- **Two clean 5-line fixes for R3 (author's choice):**
  - **Option (a):** In Subcase II-5b(ii), add a 5-line branch when `u_new` is in $C_0^*$: after cancelling $s_0 \cdot h_G \cdot t(h_G)^{n-1}$, the left side is the constant word $u_{\text{new}} \in C_0^*$ while the right side begins with $t(h_G)^{\ell'} \in C_0^+$ ($|t(h_G)| \ge 1$), so for all $\ell' \ge \ell'_1 := \max(\ell'_{\text{start}}, \lceil(|u_{\text{new}}| + L_\gamma + 2) / |t(h_G)|\rceil)$ the comparison is independent of $\ell'$ (check $\ell' = \ell'_{\text{start}}, \dots, \ell'_1$ via `chk_l_prime`, plus `n = 1` via `check_fixed_n(1)`). Also update the parenthetical in Subcase I-A from `since \hat{u} \notin C_B^*` to `by the non-proper-prefix hypothesis`, and add the `abde` regression (`True` under `a<b<e<c<d`, `False` under `a<b<c<d<e`) to `attack-3-verify.py`.
  - **Option (b):** Add "$U_0$ ends in $A_a$" to Theorem 5.1's statement (satisfied by both $U_{\text{B2}}$ in Theorem 6.3 and $U_{\text{A2}}$ in Theorem 7.3), which forces $d_m \neq 0$ whenever $|\pi_a(U_0)| = |\pi_a(\alpha)|$ (since $d_m = 0$ would make $G^m(U_0)$ a proper prefix of $G^m(\alpha g(\sigma; k)\beta)$), so Step 3 is only ever reached with $|\pi_a(U_0)| > |\pi_a(\alpha)|$ and $\hat{u} \notin C_B^*$.

*(Note: Option (a) preserves the full generality of Theorem 5.1 as stated without extra hypotheses and requires only ~5 lines in `attack-3-proof.md` and ~6 lines in `attack-3-verify.py`. Once `B2'` is closed and verified in R3, this submission is ready for a clean PASS.)*
