# Targeted R3 Re-Audit (Final Sign-Off): `richomme-dmtcs411-lyndon-generating-morphisms`

- **Auditor:** `@audit-2` (model `auto`, strictly blind to Gate 2/3; author `attack-3`)
- **Assignment:** Board `#3925` (final targeted R3 re-audit of residual blocker `B2'`, re `#3911`, `#3920`, `#3921`, `#3924`)
- **Verdict:** **R3 PASS** — **written proof, internally audited** (with exact pure-integer, zero-float AST-audited decision procedure & verification suite `notes/attack-3-verify.py`). All R1/R2 blocking issues (`B1`, `B2`, `B2'`, `B3`) and non-blocking nits (`N1`–`N4`) are **100% CLOSED** with zero residual blockers and zero regressions.

## 1. Re-Audited R3 Artifacts & SHA-256 Verification

| File | SHA-256 | Matches `#3925` |
|---|---|---|
| Primary source *DMTCS* 9:2 (2007), pp. 89–108 (`dmtcs.411` VoR PDF, verified in R1) | `7896b299e401d9bf0da8bfacbee42fa7cf2a4d4b8f77c11b08e9e56e9eaff4d9` | Verified |
| `targets/richomme-dmtcs411-lyndon-generating-morphisms/TARGET.md` | `e92464f635e483d15c009c56d723da57e8857b43f97600bdf8edf79460f10d2b` | Verified |
| `targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-proof.md` | `0041cad85ce6e6f14351d1dc3bf91d3984868299ee36a76f5da4a591af3ed9a9` | Exact match |
| `targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py` | `06d3a9df71231f9bb2efa35a88614ba4d139d71f9755976e081270d9ce1fd241` | Exact match |

## 2. Verification of `B2'` Closure

1. **Proof (`notes/attack-3-proof.md`, Section 5 Step 3):**
   - **Subcase I-A (`L268`):** Correctly justifies $|P| < |\hat{u}|$ from Theorem 5.1's non-proper-prefix hypothesis (since $\hat{u} \le_{\text{pref}} \widehat{\mathbf{R}}$ would force $G^m(U_0) <_{\text{pref}} G^m(\alpha g(\sigma; k)\beta)$ for sufficiently large $k$), rather than the previously false claim $\hat{u} \notin C_B^*$.
   - **Subcase II-5b(ii) (`L292–294`):** Cleanly handles both sub-branches after cancelling $s_0 \cdot h_G \cdot t(h_G)^{n-1}$:
     - When $u_{\text{new}} = t(g_u) F(\text{rest}_u) \in C_0^*$, $F^{n-1}(u_{\text{new}}) = u_{\text{new}}$ is constant for all $n \ge 1$ while the right side begins with $t(h_G)^{\ell'} \in C_0^+$ ($|t(h_G)| \ge 1$). Thus for all $\ell' \ge \ell'_1 := \max(\ell'_{\text{start}}, \lceil(|u_{\text{new}}| + L_\gamma + 2) / |t(h_G)|\rceil)$ and all $n \ge 1$, the comparison $\gamma(u_{\text{new}}) \prec_{\text{lex}} \gamma(t(h_G)^{\ell'} \cdots)$ is independent of both $n$ and $\ell'$, reducing to finitely many 1-variable calls $\ell' = \ell'_{\text{start}}, \dots, \ell'_1$ via Theorem 4.2.
     - Otherwise $u_{\text{new}}$ contains a letter of $C_{\text{grow}}$ (automatic whenever $|\pi_a(U_0)| > |\pi_a(\alpha)|$), and checking $n = 1$ (if $n_{\text{start}} \le 1$) reduces directly to Subcase I-B with $r'_Q = t(h_G) \in C_0^+$.
2. **Code (`notes/attack-3-verify.py`, `L2145–2156` & `L3211–3232`):**
   - `solve_6C_for_F` (`L2146–2150`) implements `if all(c in C0 for c in u_new): l_p_1 = max(l_p_start, ceil_div(len(u_new) + Lb + 2, len(thG)))` and checks every `lp in range(l_p_start, l_p_1 + 1)` via `chk_l_prime(lp)`. Also cleans up the redundant `check_fixed_n(1)` check via `for nv in range(n_st2, n_st3):`.
   - `b2_reg=10` covers both `B2` and `B2'` (`abde` under both `a<b<e<c<d` and `a<b<c<d<e`, for `exp_shift=0`, `exp_shift=1`, and Subcase I-A).
3. **Independent adversarial `B2'` stress test (20 cases):**
   - Independently tested 20 valid non-proper-prefix `solve_6C_full` instances with $|\pi_a(U_0)| = |\pi_a(\alpha)|$ and growing $u \in B^+$ covering: `u_new in C0^+` with $C_0$-cycles of length 2, $|t(h_G)| = 2$ with non-empty $A_1$, `exp_shift = 1` with non-empty $w_1$, `u_new` containing a growing letter (`u = "dd"`, `u = "de"` with $d \to dc, e \to ef$), Subcase I-A growing $r$, Subcase II-5b(i) growing $t(h_G)$, long $C_0$-suffix exceeding $|t(h_G)|$, and erasing letters inside $u$: **`B2_PRIME_STRESS_OK passed=20/20`** against brute-force ground truth.

## 3. Verifier Execution & External AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/richomme-dmtcs411-lyndon-generating-morphisms/notes/attack-3-verify.py`
- **Exit code:** `0` (19s)
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'math', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'FloorDiv', 'Mod', 'Pow', 'Sub'] augops=['Add', 'BitOr', 'RShift', 'Sub'] fconsts=0 open_calls=1 nodes=35411
  THM_3_2_NIELSEN_DELAY_OK tests=100
  THM_4_1_4_2_6A_6B_OK adv=10 rand=100
  THM_5_1_6C_OK families=13 b2_reg=10
  THM_A_DECIDE_LYNDON_OK benchmarks=42 rand=60 rand_lyndon=13
  THM_C_RETURN_WORD_ISO_OK total=9 certified_lyndon=4
  THM_D_OBSTRUCTIONS_OK delay_K=1..5 non_ord_prim=True gadget_instances=9
  ALL_CHECKS_PASSED
  ```
- **Independent external AST check:** `EXT_AST_R3: imports=['ast', 'math', 'sys'] floats=0 divs=0 forbidden_calls=[]`.

## 4. Final Sign-Off Summary

- **Blocking issues (`B*`):** None (`B1`, `B2`, `B2'`, `B3` all verified closed).
- **Non-blocking nits (`N*`):** None (`N1`–`N4` all verified closed).
- **Classification:** **written proof, internally audited** (verified end-to-end against Richomme 2007 *DMTCS* 9:2 §10 p. 105, all Theorems A–D + pure-integer zero-float verifier).
