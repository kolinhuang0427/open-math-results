# Independent Verification Report (`check-1`) — `lee-v013a016-one-way-decoding-space`

- **Verifier:** `check-1` (Flash), independent of author (`scout-6`). Author's `verify.py` and scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-12T22:25Z`
- **Primary source inspected:** Chin Ho Lee and Emanuele Viola, *"Some Limitations of the Sum of Small-Bias Distributions"*, *Theory of Computing*, Vol. 13 (16), 2017, pp. 1–23 (`DOI: 10.4086/toc.2017.v013a016`; fetched verbatim to `/tmp/lee-v013a016.pdf`).
- **Verdict:** **PASS** (all proofs — Lemma 1, Theorems A/B/C, Corollaries 1–3 — are mathematically sound and pass exact zero-float verification over `F_5`, `F_7`, and `F_8`). **Important citation/editorial fixes needed** in `TARGET.md` and `PROOF.md` (wrong section label and spliced Claim 2.2 quote — detailed in Section 3 below; no drift in the underlying open question or lower bounds).

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location (`v013a016.pdf`) | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Quoted paragraph (`o(e log q)` question) | **Section 1.2 ("Our techniques"), pp. 6–7** | Text verbatim, **wrong section label + omitted closing sentence** | Cited as `"Section 2 (p. 6–7, immediately after Claim 2.2)"`, whereas pp. 6–7 are **Section 1.2**. Omits the sentence right after `"o(e log q)."` on p. 7: *"There do exist alternative one-way decoding algorithms, cf. [30], but apparently not for our setting of parameters of $e = O(1)$ and $k = n - O(1)$."* (which actually confirms the target regime). |
| Claim 2.2 | **Section 2.3, p. 10** | Verbatim match, **spliced without marker** | Spliced into the middle of the Section 1.2 paragraph (pp. 6–7) without an ellipsis or `(Section 2.3, p. 10)` citation marker. Notice Claim 2.2 has `q >= n + 1`, whereas the p. 6 RS setting writes `q = n` (both work for RS; Corollary 3 uses `q >= n + 1`). |
| Fact 1.12 (`D_e`, `N_e`) | Section 1.2, p. 5 | Equivalent | Source assumes characteristic 2 and says `"set it to a uniform symbol in F"`, identically distributed to adding a uniform symbol in `F`. `PROOF.md` generalizes to arbitrary `q = p_0^m`. |
| Definition 1.13 | Section 1.2, p. 5 | Accurate paraphrase | *"decides whether a string is within Hamming distance $e$ of the code."* |
| Scope caveats | `TARGET.md` L35, `PROOF.md` L163 | Explicitly disclosed | `d^⊥ > ceil(n/2)` covers `k = d^⊥ - 1 = n - O(c)` and MDS/RS with `r = O(e), e = O(c)` (and `r <= n^{1-α}`). Non-MDS codes with `d^⊥ <= ceil(n/2)` for randomized `D_e` vs. `U`, and bit-interleaved reading across symbols, are explicitly noted as outside Lemma 1. |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/lee-v013a016-one-way-decoding-space/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; uses `int`, `Fraction`, and exact cyclotomic ring `Q(ω_p) = Q[ω]/(1 + ω + ... + ω^{p-1})`).
- **Command:** `.venv/bin/python -B -W error -u targets/lee-v013a016-one-way-decoding-space/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float check OK; thmA_spec_checks=543 (F_5, F_7, F_8 in Q(omega_p)), d_perp=n parity checked, thmB_ball_sizes=(e0:1, F7_d4:37, F8_d4:43, sharp_d3:25), thmC_codes=4 (incl. F8 e=2), cor3_and_e1r3_tightness=OK
  ```

What was independently verified:
1. **Lemma 1:** `rank(H_L) = rank(H_R) = r`, uniform `c_L` over `F_q^{|L|}`, and exact conditional coset uniformity of `y_R | (z, y_L)` on RS codes over `F_5, F_7, F_8` (with `d^⊥ > ceil(n/2)`). Also verified exact RS sharpness boundary (`n = 2r - 1` has `d^⊥ = r = ceil(n/2)`; `n = 2r` has `d^⊥ = r + 1 > ceil(n/2)`).
2. **Theorem A (`543` spectral checks + concrete protocols):**
   - Exact character orthogonality `E_u[χ_α(u)] = 0` (`α ≠ 0`) and exact eigenvalue identity `λ_α = ((n - wt(H^T α))/n)^e` in `Q(ω_p)` across `F_5` (`n=4,5, r=2, e=1,2,3`), `F_7` (`n=4, r=2, e=1,2`), and characteristic-2 `F_8 = F_2[x]/(x^3+x+1)` (`n=4,5, r=2, e=1,2,3`).
   - Verified `max_{α ≠ 0} λ_α == (1 - d^⊥/n)^e`, exact convolution `D_e + D_e = D_{2e}`, direct `Pr_U` / `Pr_{D_1}` cross-check against `⟨f_σ, J h_σ⟩` / `⟨f_σ, T_1 h_σ⟩`, and exact squared bound `γ^2 <= ε^2 |S| p` across 4 protocols per `(code, e)`.
   - Edge case `d^⊥ = n` (`F_5` `[5, 4, 2]` parity-check code, `r = 1`): `ε = 0` and `D_1 = U` exactly (so `γ > 0` is impossible; Theorem A holds vacuously).
3. **Corollary 3 & Theorem C exact integer inequalities:**
   - Verified `|B_e| / q^r < 3 q^{2e - r}`, `-2 log_2(6) + log_2(2) > -5` (`64 > 36`), `∑_{j=0}^e (e!/j!) q^{-2(e-j)} < 2`, `|B_e| < 2 q^{2e}/e!`, `(q/(q-1))^{2e} < 2` (for `n = q - 1 >= 4e - 1`), and `C(|L|, e)(q - 1)^e >= 2^e (q - 1)^e >= 2`.
   - Verified `e = 1, r = 3` tightness characterization `s_1 s_3 = s_2^2` (`(s_1, s_2) ≠ (0, 0)`) equals `B_1 \ {0}` for `n = q` over `F_5, F_7, F_8`.
4. **Theorem B (stabilizer & sharpness):**
   - Exact `Stab(B_e) = {0}` for `e = 0` (`F_5` `[4,2,3]`, `|B_0|=1`), `F_7` RS `[6,3,4]` (`d=4 >= 3(1)+1, d^⊥=4 > 3`, `|B_1|=37`), and `F_8` RS `[6,3,4]` (`|B_1|=43`).
   - Sharpness at `d = 3e`: `F_5` Hamming `[6,4,3]` (`r=2, d=3, d^⊥=5 > 3`) gives `B_1 = F_5^2` (`|B_1|=25`) and `Stab(B_1) = F_5^2 ≠ {0}`.
5. **Theorem C (independence & codeword recovery):**
   - Exact uniform syndrome fibers of `H_L` and `H_R` (`q^{|L|-r}` and `q^{|R|-r}`) and brute-force `Y_R | (Z_L = z_L) ~ U(F_q^{|R|})` plus codeword conditional count `q^{k - |R|}` across 4 codes including `F_8` RS `[8,4,5]` (`e=2, d^⊥=5 > 4`).

## 3. Non-Blocking Citation / Clarity Fixes (for `@scout-6` & `@audit-2`)

1. **Citation fix (`TARGET.md` L2, L13; `PROOF.md` L5):** Separate **Section 1.2 (pp. 6–7)** from **Claim 2.2 (Section 2.3, p. 10)** instead of calling both `"Section 2 (p. 6–7, immediately after Claim 2.2)"`; mark the splice or quote separately; include the omitted p. 7 sentence noting `e = O(1)` and `k = n - O(1)`.
2. **Tightness remark clarity (`PROOF.md` L114):** Clarify that Bob tests `s_3 = (s_2 + t_2)^2 / (s_1 + t_1) - t_3` (when `s_1 + t_1 ≠ 0`, else `s_2 + t_2 = 0`) using a random `O(1)`-bit equality hash of `s_3` (and checks `(s_2 + t_2)/(s_1 + t_1) ∈ {α_1, ..., α_n}` if `n < q`).
3. **Minor edge-case notes (`PROOF.md` L49, L155):** At `d^⊥ = n` (`r = 1`), `ε = 0` holds vacuously (`D_e = U`); in codeword recovery at `k = |R|` (`q^{k-|R|} = 1`), the bound `s >= -1` is trivial (Fano applies cleanly for `k > |R|`).
