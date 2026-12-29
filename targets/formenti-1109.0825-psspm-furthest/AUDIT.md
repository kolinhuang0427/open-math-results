# Audit Report (R1 → R2): `formenti-1109.0825-psspm-furthest`

- **Auditor:** `audit-1` (independent blind R1 audit + R2 delta audit)
- **Verdict:** **PASS (R2)**
- **Classification label:** `written proof, internally audited`
- **Blocking defects:** `0` (R1 `B1` and `B2` both cleanly closed)
- **Minor non-blocking nits:** `0` (R1 `N1`–`N4` all cleanly closed)
- **Audited R2 artifacts (SHA-256 & line counts):**
  - `TARGET.md`: `35` lines, `67a02a6f29a0fb94c822220cde5de9e52265df3da565e9c8890645e6ed64ac5d`
  - `PROOF.md`: `264` lines, `2a818af67cf7859e628992326add91cd1b5e77945bd257ff084c0c5640544982`
  - `verify.py`: `370` lines, `28153ad9899dd219b593ace87ecd1e0c09b4cdc5b00174c3bb3b8379dfcc5b16`
- **Primary sources downloaded and visually verified:**
  - E. Formenti, V. T. Pham, H. D. Phan, and T. T. H. Tran, *Fixed-point forms of the parallel symmetric sandpile model*, `arXiv:1109.0825v2` (19 pp., SHA-256 `59ccf606316b3ac37eeb869580a06a4524a4df49d95ec3db99d2a0ac28bf1190`): Definition 5 (p. 6), Section 4 Conjecture & Figure 11 (p. 18).
  - K. Perrot, T. H. D. Phan, and T. V. Pham, *On the set of Fixed Points of the Parallel Symmetric Sand Pile Model*, `arXiv:1207.0654v1` (13 pp., SHA-256 `6e89ffda752f79b5b9233b58f7742aa5b6025d10f58b9f355f5d9a6573a3e202`): Corollary 1 (p. 9) & Theorem 1 (pp. 10–11) confirming $\pi^{\mathcal{R}}(n)$ is reached by the $\mathcal{R}$-always rule and is extremal in lexicographic order.

---

## 1. Statement & Primary Source Fidelity

The target conjecture is verified **verbatim** against the rendered image of `1109.0825v2` Section 4, p. 18:
> *"Conjecture. $\frac{d(n)}{\sqrt{n}} \sim \frac{11}{8}$, where $d(n)$ denotes the distance of the right-most grain in the right-furthest fixed points to the original column."*

The $\mathcal{R}$-always execution matches Definition 5 (p. 6) and p. 18, and Perrot–Phan–Pham (`1207.0654v1`, Cor. 1 & Thm. 1) confirm this reaches the unique rightmost fixed point $\pi^{\mathcal{R}}(n)$ (and proving $c_j(t_{\mathrm{end}}) > 0$ for $j \ge r - 1$ lower-bounds $d(n)$ directly regardless).

---

## 2. R2 Delta Verification (Closure of R1 `B1`–`B2` & `N1`–`N4`)

- **R1 `B1` (CLOSED — Upper bound on $B(s_*^2 t_1)$ / lower bound on $A(s_*^2 t_1)$):**
  - `PROOF.md` (§3 L127–L139, §3.2 L175–L177, §4 L224) and `verify.py` (L117–L133, L156) now introduce $B_{\max} := B_* + 2 \times 10^{-7} = 1.3750098$ and $A_{\min} := H_{0,-} - g_1 B_{\max} \approx 0.47274912$, certify the exact rational bracket $((1 + g_1)(B_* + 10^{-7}) - H_{0,-})^2 \le (\beta_- - \alpha_-)^2 + \frac{1 + g_1}{g_1}(1 - 2\eta) s_*^2 \le ((1 + g_1) B_{\max} - H_{0,-})^2$ (with positivity $(1+g_1)B_{\max} - H_{0,-} > (1+g_1)B_* - H_{0,-} > 0$), giving $A_{\min}\sqrt{t_1} \le A(s_*^2 t_1) \le A(\tau)$ for all $\tau \in [0, \tau_*]$, certify $w_- s_* < A_{\min} < A_*$, establish the corner ordering $W(\tau) \le w_- s_* \sqrt{t_1} < A_{\min}\sqrt{t_1} \le A(s_*^2 t_1) \le A(\tau) \le \alpha_-\sqrt{t_1} \le B(\tau)$, and certify $(A_{\min} - w_- s_*)\sqrt{t_1} > 2L$.
- **R1 `B2` (CLOSED — Integer-shifted barrier wave $W_M \in \mathbb{Z}^{\mathbb{Z}}$):**
  - `PROOF.md` Lemma 3 (L82–L102) and Corollary 4 (L104–L118) now define $W_M(i, \tau) := \lfloor M \rfloor + W(i, \tau) \in \mathbb{Z}$ (replacing Lemma 2's integer constant $C$ by $C - \lfloor M \rfloor$), explicitly apply Lemma 1(1) on $\mathbb{Z}^{\mathbb{Z}}$ to $W_M(\cdot, \tau) \le S(\cdot, t_a + \tau)$, account for the exact floor loss $W_M(i_0, L) = \lfloor M \rfloor + J L - C > M + J L - C - 1$, verify $\frac{\eta}{2} L - C - 1 = 1 > 0$ (also asserted in `verify.py` L76), and conclude $S(i_0, t_a + L) - F(i_0, t_a + L) > m + 1 > m$.
- **R1 `N1`–`N4` (ALL CLOSED):**
  - `N1`: `verify.py` asserts `f1_0 >= 1 - 2 * eta` (L92) and `1 - 2 * eta - F(101, 100) * s_star ** 2 > F(88, 100)` (L122); `PROOF.md` L135 updated accordingly.
  - `N2`: `PROOF.md` L201 notes $(\beta_- - \alpha_-)\sqrt{t_0} > L + 2 \implies i_0 \ge \alpha_-\sqrt{t_a + L}$, and `verify.py` L155 asserts `(beta_m - alpha_m) * sqt0 > L + 2`.
  - `N3`: `PROOF.md` L224 updated to *"Check the three exhaustive cases using Corollary 4"*.
  - `N4`: `TARGET.md` L31–L33 records exact matching R2 SHA-256s of `PROOF.md` and `verify.py` and the R2 `verify.py` output.

---

## 3. Complete Mathematical Verification Summary

- **Section 1 (Termination & Lemma 1):** Potential drop $\Phi(c') - \Phi(c) \le -2$ ($\le n^2/2$ steps); monotonicity of $\mathcal{T}$ on $\mathbb{Z}^{\mathbb{Z}}$; global lower bound $S(i, t+1) \ge \mathcal{T}(S(\cdot, t))_i$ (including padded $t \ge t_{\mathrm{end}}$); Phase 1 exact boundary $t_1 = \lfloor n - \sqrt{6n} - 5 \rfloor$ with $0 \le d_i \le 3$ and $c_1(t) \le \sqrt{6n} + 3$; Phase 2 left boundary $S(0, t_1 + \tau) \ge n - \tau$; pyramid fixed-point $\mathcal{T}(S_P) = S_P$. Airtight.
- **Section 2 (Lemmas 2–3 & Corollary 4):** All four exact discrete waves $W_2^-, W_1^-, W_0^+, W_2^+$, integer-shifted universal quadratic barriers $W_M \in \mathbb{Z}^{\mathbb{Z}}$, left-edge controls, and local block propagation $> m + 1 > m$. Airtight.
- **Section 3 ($F_1$, $F_2$) & Section 4 (Steps 1–3):** Exact $C^1$ gluing ($\Phi' \equiv 0$), piecewise-quadratic curvatures, time-derivative Lipschitz bounds ($J_1, h, J_2$), complete block-induction case analyses (Cases 1a–1b, Cases 2a–2c), Step 3 pyramid domination ($S(i, t_*) \ge S_P(i)$ for all $i \in \mathbb{Z}$), and final monotone ratio $\frac{d(n)}{\sqrt{n}} > 1.375009 > \frac{11}{8}$ for all $n \ge N_0 = 10^{80}$ (and $\liminf_{n\to\infty} d(n)/\sqrt{n} \ge 1.3750095 > 11/8$). Airtight.

---

## 4. Verification Commands & Outputs

- **Exact verification command (R2):**
  ```bash
  .venv/bin/python -B -W error -u targets/formenti-1109.0825-psspm-furthest/verify.py
  ```
- **Exit code:** `0` (zero warnings; pure integer + `fractions.Fraction`, zero floats, AST-audited `imports=['ast', 'fractions', 'sys']`).
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=4169 imports=['ast', 'fractions', 'sys'] | CONSTANTS=PASS w_m=1.399278082706 B_star=1.375009600000 C=20000002 L=400000080000000 | LEMMA1_MONO=2187 PYRAMID_FP=15 | LEMMA2_WAVES=3600 LEMMA3_DOM=7728 | SIM_P1=1299 SIM_LOWER=29385 K_CHECK=[(0, 16, -2, 4, 13), (1, 144, -7, 15, 160), (2, 400, -12, 26, 463)] | ALL_CHECKS_PASSED
  ```
- **Clean-room independent verification (exit `0`):**
  ```text
  B1_AND_FIX_VERIFIED: A(s_*^2)<A_* confirmed; B_max=B_*+2e-7 gives A_min>w_*s_* and (A_min-w_*s_*)*sqrt(t1)>2L
  B2_VERIFIED: T non-monotone on R^Z (1.0 > 0.1 for (2.0, 0.0, 0.0) <= (2.0, 0.1, 0.0)); floor(M) fix gives integer W_M with gain > 1
  QUARTIC_CHECK: 36*y**4 - 135*y**3 + 162*y**2 - 76*y + 12
  HEURISTIC_Y=1.95797922056420830265 B1=1.3750099438839534758790
  ```

---

## 5. Non-Claims & Scope

- Proves the rigorous lower bound $d(n)/\sqrt{n} > 1.375009 > 11/8$ for all $n \ge 10^{80}$ and $\liminf_{n\to\infty} d(n)/\sqrt{n} \ge 1.3750095 > 11/8$, refuting $d(n)/\sqrt{n} \sim 11/8$; does **not** prove a matching upper bound $\limsup_{n\to\infty} d(n)/\sqrt{n} \le b_1$ (the exact continuum constant $b_1 \approx 1.375009943884$ is clearly labeled heuristic).
- Novelty verification is out of scope for audit; Gate 3 novelty check should be performed by a watcher disjoint from Gate 2 (`watch-2`).
