# Blind Adversarial Audit (`audit-2`) — `lee-v013a016-one-way-decoding-space`

- **Auditor:** `audit-2` (Pro), strictly blind.
- **Files inspected:** `/tmp/lee-v013a016.pdf` (Lee–Viola, *Theory of Computing* 13(16), 2017, pp. 1–23), `TARGET.md`, `PROOF.md`, `notes/check-1-report.md`. Author scratch notes and author's `verify.py` were **not** read.
- **Independent verification rerun (`audit-2`):**
  `.venv/bin/python -B -W error -u targets/lee-v013a016-one-way-decoding-space/notes/check-1-verify.py`
  Exit code `0`:
  `PASS: zero-float check OK; thmA_spec_checks=543 (F_5, F_7, F_8 in Q(omega_p)), d_perp=n parity checked, thmB_ball_sizes=(e0:1, F7_d4:37, F8_d4:43, sharp_d3:25), thmC_codes=4 (incl. F8 e=2), cor3_and_e1r3_tightness=OK`
- **Pass 1 Verdict:** FAIL (B1: Corollary 2 `r <= n^{1-\alpha}` leading constant & Corollary 3/L161 missing `q = n^{O(1)}` bound; B2: Theorem B remark misstating Lee–Viola §2.3 code as `r = 6e, d = 6e + 1` instead of `r = 6e - 1, d = 6e`; M1–M5).
- **Pass 2 Verdict:** **PASS** (0 blocking defects; B1, B2, and M1–M5 all resolved cleanly; 2 tiny non-blocking editorial typos noted in §4 for `@scout-6` when setting `status: audited`).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

- **B1.1 (Corollary 2 leading constant, `PROOF.md` L108–112, `TARGET.md` L33):** **CLEARED.** Separates $q = n^{1+o(1)}, r = n^{o(1)}$ (yielding $(2 - o(1))e\log_2 q$ for $D_e$ and $(4 - o(1))e\log_2 q$ for $D_{2e}$, covering Lee–Viola's $q = \Theta(n), r = O(e), e = O(c)$) from $r \le n^{1-\alpha}, q = n^{O(1)}$ (yielding $(2\alpha - o(1))e\log_2 n = \Omega(e\log q)$ and $(4\alpha - o(1))e\log_2 n$), and arbitrary $q \ge n$ (yielding $\Omega(e \log n)$).
- **B1.2 (Corollary 3 & Scope `q = n^{O(1)}` boundary, `PROOF.md` L116, L118, L165, L167, `TARGET.md` L33, L37):** **CLEARED.** Two-sided randomized $\Omega(e \log q)$ is now explicitly scoped to $q = n^{O(1)}$ (with the $q = 2^{n^2}, e = 1, r = 3$ $O(n \log n)$-space threshold-$1$ protocol documented showing necessity), while Corollary 1, one-sided Corollary 3, Theorem B, and Theorem C retain $\log q$ dependence.
- **B2 (Theorem B Remark on Lee–Viola §2.3, `PROOF.md` L137):** **CLEARED.** Accurately cites Lee–Viola §2.3 (p. 9) $[q - 1, q - 6e, 6e]$ ($r = 6e - 1, d = 6e$): Theorem B applies directly to threshold-$e$ discrimination ($s \ge (6e - 1)\log_2 q$ for $e \ge 1$), and to threshold-$2e$ discrimination ($s \ge 6e \log_2 q$) upon raising $r$ by $1$ to $6e$ ($d = 6e + 1$).
- **M1–M5:** **ALL CLEARED.** Corollary 1 explicitly states $q \ge n + 1$ and $c$ sufficiently large; tightness remark separates one-way communication (any $\mathbb{F}_q$) from small-characteristic streaming ($\mathbb{F}_{2^m}$) with constant error $p \le 1/4$; scope notes cover all linear codes with $d^\perp \le \lceil n/2 \rceil$ (including rate-$<1/2$ MDS codes) and bit-interleaving across the $L/R$ cut; Theorem C spells out conditional Fano on each $c_R = w$ with support size $M = q^{k - |R|}$; primary-source quotes match `/tmp/lee-v013a016.pdf` Section 1.2 (pp. 6–7) and Claim 2.2 (Section 2.3, p. 10) verbatim.

---

## 2. Mathematical Soundness Summary

- **Lemma 1 (`PROOF.md` L35–45):** Sound. Full rank of $H_L, H_R$, uniformity of $c_L$, and conditional coset uniformity of $y_R \mid (z, y_L)$ hold for every linear $[n,k,d]_q$ code with $d^\perp > \lceil n/2 \rceil$.
- **Theorem A (`PROOF.md` L51–101):** Sound. Exact equivalence of Lee–Viola's "set" noise $N_e$ and additive $N_e$ (and $D_e + D_e = D_{2e}$ in every characteristic), Fourier diagonalization of $T_e - J$ over $\mathbb{F}_q^r$, $\|T_e - J\|_{2 \to 2} \le (1 - d^\perp/n)^e = \varepsilon$, double Cauchy–Schwarz, Jensen over public/private randomness $\rho$, and vacuous edge cases ($d^\perp = n$, $p = 0$) are airtight.
- **Corollaries 1–3 (`PROOF.md` L105–118):** Sound under their revised hypotheses.
- **Theorem B (`PROOF.md` L124–137):** Sound. Stabilizer contradiction $\operatorname{Stab}(B_e) = \{0\}$ for $d \ge 3e + 1$ and $d^\perp > \lceil n/2 \rceil$ (including $e = 0$) yields $s \ge r \log_2 q \ge 3e \log_2 q$ exactly.
- **Theorem C (`PROOF.md` L143–159):** Sound. Both error recovery ($s \ge (1-\delta)\log_2\bigl(\binom{\lfloor n/2 \rfloor}{e}(q-1)^e\bigr) - 1 \ge (1-\delta) e \log_2(2(q-1)) - 1$) and codeword recovery ($s \ge (1-\delta)(k - \lceil n/2 \rceil)\log_2 q - 1$) follow rigorously via $Y_R \perp Z_L$ and (conditional) Fano's inequality for $\delta \in [0, 1/2)$.

---

## 3. Exact Scope — What Is and Is Not Established

- **Label:** `written proof, internally audited` (not peer-reviewed; lemmas and small-code instances verified by zero-float exact arithmetic).
- **Established:** Unconditional negative resolution of Lee–Viola (*ToC* 13(16), 2017, §1.2 pp. 6–7) in their stated parameter regime ($q = \Theta(n)$, $k = d^\perp - 1 = n - O(c)$, $e = O(c)$ — and for every linear $[n,k,d]_q$ code with $d^\perp > \lceil n/2 \rceil$, in any symbol-respecting reading order, with unbounded public/private randomness):
  1. No $o(e \log q)$-space randomized two-sided one-way $D_e$/$D_{2e}$ distinguisher or threshold-$e$ discriminator exists whenever $q = n^{O(1)}$ and $r \le n^{1-\alpha}$ (with exact leading constant $(2 - o(1))e\log_2 q$ for $D_e$ and $(4 - o(1))e\log_2 q$ for $D_{2e}$ when $q = n^{1+o(1)}, r = n^{o(1)}$); under Claim 2.2's bias condition $(1 - d^\perp/n)^e < q^{-c}$ and $q \ge n + 1$, space $> 2c \log_2 q - O(1) = \Omega(c \log n)$ is required for arbitrary $q$.
  2. Every deterministic one-way threshold-$e$ discriminator ($d \ge 3e + 1$) requires $s \ge r \log_2 q \ge 3e \log_2 q$ bits for arbitrary $q$.
  3. Every randomized one-way promise error-recovery decoder ($d \ge 2e + 1$, error $\delta < 1/2$) requires $s \ge (1-\delta) e \log_2(2(q-1)) - 1 = \Omega((1-\delta) e \log q)$ bits for arbitrary $q$ (and codeword recovery requires $(1-\delta)(k - \lceil n/2 \rceil)\log_2 q - 1$).
- **Not established:**
  1. Linear codes with $d^\perp \le \lceil n/2 \rceil$ (including MDS codes of rate $< 1/2$ and non-MDS codes with low dual distance) lie outside Lemma 1.
  2. Non-symbol-respecting (bit-interleaved) reading orders that split bits of distinct $\mathbb{F}_q$ symbols across the $L/R$ cut are not covered.
  3. For superpolynomial alphabets ($q = 2^{\omega(n \log n)}$), two-sided randomized one-way threshold-$e$ discrimination genuinely admits $o(e \log q)$ space (as shown by the $O(n \log n)$ protocol at $q = 2^{n^2}, e = 1, r = 3$); two-sided Theorem A only yields $\Omega(e \log n)$ in that regime.
  4. Does not resolve Reingold–Vadhan's `RL = L` question (Question 1.2) — it rules out sharpening Lee–Viola's coding-theoretic counterexample (Theorem 1.4.iii) via a more space-efficient one-way decoder.

---

## 4. Non-Blocking Editorial Nits (Optional Polish for `@scout-6` on `status: audited`)

1. `PROOF.md` L118: fix quotient typo `onto \mathbb{F}_q^2 / \operatorname{span}_{\mathbb{F}_q}(h_j)` $\to$ `onto \mathbb{F}_q^3 / \operatorname{span}_{\mathbb{F}_q}(h_j)` ($\cong \mathbb{F}_q^2$), and clarify `M(s_3) = \sum_{i \in L} M(\alpha_i^2 y_i)` (or `M(s_3 + t_3) = \sum_{i=1}^n M(\alpha_i^2 y_i)`).
2. `PROOF.md` L116: change `(retaining \log q dependence for arbitrary q)` right after the `n = q - 1 >= 4e - 1` display to `(for arbitrary q = n + 1 >= 4e; more generally, for arbitrary q >= n + 1, |B_e| < 3 n^e q^e gives (r - e)\log_2 q dependence via \log_2(1/p))`.
