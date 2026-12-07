# Adversarial Gate 4 Audit Report (`audit-75`)

- **Target:** `targets/kaltofen-1987-vp-factors-char-p`
- **Auditor:** `audit-75` (strictly blind Pro auditor, `CHARTER.md` Gate 4)
- **Pass 1 Date (UTC):** `2026-12-07T14:32Z` — Verdict: `FAIL` (3 repairable bugs + 2 minor gaps + citation nits reported to author)
- **Pass 2 Date (UTC):** `2026-12-07T14:44Z` — Verdict: **`PASS`** (all 3 bugs, Gap 4, Slip 5, and all minor nits & citations verified resolved; zero remaining mathematical defects)
- **Strict Blindness Compliance:** Across both Pass 1 and Pass 2, inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources (`arXiv:2506.19604v2`, `arXiv:2506.23214v1`, `arXiv:2005.10885v1` via `tools/arxiv_fetch.py`). Did NOT read any file in `notes/` or any board posts by `attack-113`.

---

## 1. Primary-Source Fidelity Audit

Verified directly against extracted arXiv TeX sources in `tools/.arxiv_cache/eprint/`:

1. **Bhargav–Dwivedi–Saxena (`arXiv:2506.19604v2`, submitted `Tue, 9 Jun 2026 18:15:01 UTC`, `main.tex`):**
   - **Open Problem `question:vp-factors-fq` (ll. 969–972):** *"Is the class $\mathrm{VP}$ closed under taking factors over fields of positive characteristic?"* — **EXACT MATCH.**
   - **Open Problem `question:vbp-factors-fq` (ll. 1076–1079):** *"Is the class $\mathrm{VBP}$ closed under taking factors over fields of positive characteristic?"* — **EXACT MATCH.**
   - **Remark (l. 1168):** *"Thus, it only remains to settle the closure of $\mathrm{VNP}$ over infinite non-perfect fields (e.g. the fraction field $\mathbb{F}_p(t)$ for some indeterminate $t$)."* — **EXACT MATCH.**
   - **Open Problem (ll. 1171–1173):** *"Is the class $\mathrm{VNP}$ closed under taking factors over infinite non-perfect fields of positive characteristic?"* — **EXACT MATCH.** Confirmed genuinely left open in `2506.19604v2` (including $\mathbb{F}_p(t)$ and all finite-$p$-degree non-perfect fields).
   - **Open Problem (ll. 1773–1775):** *"Is the class $\mathrm{VF}$ closed under taking factors over fields of positive characteristic?"* — **EXACT MATCH.**
   - **Definitions cited (`PROOF.md` l. 38):** Definitions `2.1, 4.8, 4.10, 4.12, 4.14, 7.2` — **EXACT MATCH** with `main.tex` (`def:circuits`, `def:vp`, `def:abp`, `def:vbp`, `def:vnp`, `def:vf`).
   - **Hensel Lifting (`thm:hensel`, ll. 587–597):** Confirmed present; applied inductively across $\langle T^{2^k} \rangle \to \langle T^{2^{k+1}} \rangle$ in Lemma 5.1.
2. **Bhattacharjee–Kumar–Rai–Ramanathan–Saptharishi–Saraf (`arXiv:2506.23214v1`, `furstenberg-closure.tex`):**
   - **Section 7 Open Question 2 (l. 915)** and **Appendix A (ll. 942–1068)** — **EXACT MATCH.**
3. **Andrews (`arXiv:2005.10885v1` / CCC 2020, `main.tex`):**
   - Mod-$p$ decomposition for circuits (`lem:mod-p decomp circuit`, Lemma 3.4, ll. 533–590) and ABPs (`lem:mod-p decomp abp`, Lemma 3.11, ll. 738–788) — **EXACT MATCH** (`PROOF.md` l. 335).
4. **Kaltofen (STOC 1987 / JCSS 1989):** Confirmed in `2506.19604v2/ref.bib` (`@inproceedings{Kal1987}`, STOC '87) — **EXACT MATCH** (`TARGET.md` ll. 2, 27; `PROOF.md` l. 5).

---

## 2. Pass-2 Resolution Verification of All Pass-1 Findings

Every blocking bug, technical gap, and minor nit flagged in Pass 1 has been inspected line-by-line in the patched `PROOF.md` and `TARGET.md` and confirmed fully resolved:

1. **Bug 1 (`PROOF.md` l. 26 — Executive Summary table):**
   - *Pass-1 defect:* Falsely claimed $\rho_p(A; \mathbb{F}) \cdot \ell = O(\log n)$ (refuted at $p = 2, \ell = 2$ by $A = \{t_1, t_1 + t_2^2, \dots, t_1 + t_s^2\}$ with $\rho_2(A; \mathbb{F}) = 1$ yet $[\mathbb{F}(A^{1/4}) : \mathbb{F}] = 2^{s+1}$).
   - *Pass-2 verification:* Replaced with the exact condition $\log_p[\mathbb{F}(A^{1/p^\ell}) : \mathbb{F}] = O(\log n)$ (matching Theorem 1(c)(1) l. 186, since $p$ is fixed for fixed $\mathbb{F}$). **VERIFIED FIXED.**
2. **Bug 2 (`PROOF.md` ll. 312–328 — Theorem 3a minor degree & finite-field threshold):**
   - *Pass-1 defect:* Falsely asserted $\deg(\det M_{I, J}) \le d = \deg(\det M)$ and used $|\mathbb{F}| \le d^2 + d + 1$ (refuted by explicit $3 \times 3$ matrix $M_2$ over $\mathbb{F}_{11}$ with $d = 2$, $|\mathbb{F}_{11}| = 11 > 7$, yet all 7 $v_g = 1$ minors having degrees in $\{26, 38, 50\}$ and $F_{[d_F]} \equiv 0$ on $\mathbb{F}_{11}^2$).
   - *Pass-2 verification:* Correctly notes $d_0 < s_0$ for affine-linear ABPs and uses $D_M := m d_0 < m s_0$ throughout: $d_F = \deg(\det M_{I, J}) \le j d_0 \le D_M$, finite-field threshold $|\mathbb{F}| \le D_M^2 + D_M + 1$, extension degree $t = \lceil \log_q(D_M^2 + D_M + 2) \rceil = O(\log(m s_0))$, Lemma 5.1 calls with degree bound $D_M$, and final ABP size $\operatorname{poly}(m, s_0, n)$. **VERIFIED FIXED.**
3. **Bug 3 (`PROOF.md` l. 198 — Theorem 1(c)(1) finite-$F_0$ specialization):**
   - *Pass-1 defect:* Specialized extra transcendentals into $F_0$ without handling finite $F_0$ (where e.g. $t_1^2 + t_1$ vanishes identically on $F_0 = \mathbb{F}_2$) and omitted Gauss's lemma for descending factors.
   - *Pass-2 verification:* Explicitly sets $F_0' := F_0$ if $F_0$ is infinite and $F_0' := F_0(t_0)$ ($t_0 \in T$) if $F_0$ is finite (guaranteeing infinite $F_0'$ with $k(F_0') \le \max(k(F_0), 1) < \infty$ and $\mathbb{F}/F_0'$ purely transcendental), invokes Gauss's lemma on $F_0[T][\mathbf{x}]$ to write $g = c \cdot g_0$ with $g_0 \in F_0[\mathbf{x}] \subseteq F_0'[\mathbf{x}]$, specializes the remaining finitely many transcendentals into $F_0'$ avoiding denominators, and applies Theorem 1(b) over $F_0'$. **VERIFIED FIXED.**
4. **Gap 4 (`PROOF.md` ll. 132–162, 187, 198, 202 — Lemma 2.5 & Theorem 1(c)(2)):**
   - *Pass-2 verification:* Lemma 2.5 is now stated cleanly for arbitrary $f_1(\mathbf{x}) = \sum_{\mathbf{w}} q_1(\mathbf{x}, \mathbf{w})$ (handling $D_1 < p^\ell$ explicitly and extracting $H_1(\mathbf{x}) = \sum c_{p^\ell \mathbf{r}} \mathbf{x}^{\mathbf{r}}$ and $H_2(\mathbf{x}) = \sum c_{p^\ell \mathbf{r}}^{1/p^\ell} \mathbf{x}^{\mathbf{r}}$ with $c_{\mathbf{0}} \in \mathbb{F}_p[A]$, $c_{\mathbf{0}}^{1/p^\ell} \in K$); Theorem 1(c)(2) explicitly drops unused $z_j$ so $s \le s_1$ and invokes Lemma 2.5(2) directly on $\tilde{q}_1(\mathbf{x}, \mathbf{w}, \mathbf{z})$ over $\mathbb{F}^{p^\ell}$. **VERIFIED FIXED.**
5. **Slip 5 (`PROOF.md` ll. 297, 299 — Lemma 5.1):**
   - *Pass-2 verification:* Explicitly splits up to $s^2$ edges to restore affine-linear edge labels for $F(T\mathbf{x}, y)$ in size $s' = O(s^2)$ (giving $s_{k+1} \le 11 s_k + 2 s' + O(1)$ and $s_t = O(d_T^{\log_2 12}(s^2 + d)) = \operatorname{poly}(s, d)$), and explicitly applies `thm:hensel`(3) inductively $t$ times across $\langle T^{2^k} \rangle \to \langle T^{2^{k+1}} \rangle$ multiplying the units $1 + \mu_k$. **VERIFIED FIXED.**
6. **All Minor Edge-Case & Citation Nits:**
   - Lemma 2.1 l. 67 (`j < N_k`), Lemma 2.2 ll. 86 & 104 ($D_B = 0$ handled), Lemma 2.4 ll. 128–129 ($P_{t, k} = \operatorname{homog}_k((\sum_{j=1}^k \tilde{g}_{1,[j]})^t)$ and $\sum_{j=t-1}^{k-1}$), Lemma 4.2 l. 232 ($\operatorname{char}(K) = p$, $D \ge 1$), Theorem 3b ll. 331 & 335 ($\ell \ge 1$), plus STOC 1987 / `2506.19604v2` Definitions `2.1, 4.8, 4.10, 4.12, 4.14, 7.2` / Andrews `2005.10885v1` Lemmas `3.4, 3.11` citations — **ALL VERIFIED FIXED.**

---

## 3. Component-by-Component Final Audit Table

| Component | Verdict | Summary of Adversarial Checks |
|---|---|---|
| **Lemma 2.1** (Preorder tree bijection) | **PASS** | Strong induction on $L \ge 1$ is airtight; covers $[1, 2k-1]$ bijectively. |
| **Lemma 2.2** (Char-free $\mathrm{VNP}$ Composition) | **PASS** | Core-gate collapsing, unused-code annihilation, degree $\le k$ forcing via Lemma 2.1, char-2 guard $\prod(1 - w_t^{(j)})$, $D_B = 0$ edge case, and $\prod(1 - y_t)$ padding verified mathematically and literally over $\mathbb{F}_2(t)$ (`Audit Test 2`). |
| **Lemma 2.3** (Derivative-free Sylvester recurrence) | **PASS** | Linear automorphism + Gauss's lemma + exact isobaric resultant degree $\le r d_2$, $(d, d)$ bi-homogenization valid even for $\deg(q) > d$, weighted-homogeneous formal degree $\le d_1$, invertible Sylvester matrix even for inseparable $g$. |
| **Lemma 2.4** (Homogeneous $\hat{e}$-th root DP) | **PASS** | Zero $t!$ divisions ($\binom{\hat{e}}{t} \bmod p$, $\hat{e}^{-1} \in \mathbb{F}_p^\times$); size $O(\hat{e} d_0^2) \le O(d^3)$; clean index bounds $j = t - 1 \dots k - 1$. |
| **Lemma 2.5** (Parse-tree exponent division) | **PASS** | Single parse tree $\mathbf{u}$ inside $\mathrm{VNP}$ sum enables independent 1D $O(k^2)$ exponent DPs per variable (no $(p^\ell)^n$ blowup); handles general $f_1$, $D_1 < p^\ell$, cross-$k$ and non-square cancellation via Freshman's dream and injectivity of Frobenius on $K$. Verified on a **literal** preorder circuit (`Audit Test 1`). |
| **Lemma 2.6** (Finite-degree field descent) | **PASS** | $O(D_{\text{ext}}^3 S)$ circuit/$\mathrm{VNP}$ simulation and $D_{\text{ext}} S$ ABP simulation with $b_0 = 1$ projection are completely rigorous. |
| **Theorem 1(a)–(c)** ($\mathrm{VNP}_{\mathbb{F}}$ factor closure) | **PASS** | For every fixed finite-$p$-degree field ($k(\mathbb{F}) = k < \infty$, including $\mathbb{F}_p(t)$), $p^{\ell_t} \le d \implies [K_t : \mathbb{F}] \le p^{\ell_t k} \le d^k = \operatorname{poly}(n)$ independent of $|A|$; finite-field case ($k = 0$) works even when $g$ splits over $\mathbb{E}$ (`Audit Test 3`); infinite-$p$-degree extensions (1c(1)–(2)) now completely rigorous. |
| **Theorem 2a** (Equivalence to purely inseparable descent) | **PASS** | Common-exponent twisting $\gamma \mapsto \gamma^{p^{\Lambda_n - \ell_{n, j}}}$ commutes with $\{0,1\}$-hypercube sum; single-family packing $H_n(\mathbf{x}, y) = \sum_j g_{n, j} y^j$ avoids non-uniformity. |
| **Lemmas 4.1–4.2 & Theorem 2b** (Linear-projection barrier) | **PASS** | Exact convolution in $R_p$, guaranteed $c_0 = \widetilde{Q}_\pi(\mathbf{t}) \neq 0$ for every $\pi$ with $\pi(1) = 1$, nilpotent inversion mod $\langle y_i^p \rangle$, Lemma 4.2 degree-$0$ pre-evaluation avoiding $2^S$ blowup, $\mathrm{VNP}_K$ sum preserving $\mathbf{z}$-degree $\le (2D-1) S'$, active-witness bound $M_{\text{used}} = O(S)$, and Lemma 4.1 counting give $S D^2 = \Omega(p^n / n)$ (`Audit Test 7`). |
| **Lemma 5.1** (Unit-triangular Hensel–Cramer ABP factoring) | **PASS** | $s' = O(s^2)$ scaling, division-free classical Hensel lifting, inductive `thm:hensel`(3), $W = U^{-1}$ degree bound $\le r D_y$, square block-lower-triangular system with upper-triangular $(\pm 1)$-diagonal blocks ($\det(A) = \pm 1$), and $(T, y)$ ABP bi-homogenization + Mahajan–Vinay substitution (`Audit Test 9`). |
| **Theorem 3a** (Smith-valuation determinantal $p$-th roots in $\mathrm{VBP}$) | **PASS** | DVR Smith normal form + Cauchy–Binet minor valuation $e^* = p^{\ell'} \hat{e}'$, repaired minor degree bound $D_M = m d_0 < m s_0$ and finite-field threshold $|\mathbb{F}| \le D_M^2 + D_M + 1$, two Lemma 5.1 applications + Lemma 2.6(2) descent yield ABP size $\operatorname{poly}(m, s_0, n)$. |
| **Theorem 3b** (Andrews descent to finite-$p$-degree fields) | **PASS** | For $\ell \ge 1$, $\mathbf{e}_i \in [p^\ell]^n$ and carry vector lies in $\{0, 1\}^n$; Lemma 2.6(1)–(2) yields exact circuit and ABP bounds (and parenthetical formula remark properly assumes constant $p^{\ell k}$). |
| **Theorem 3c** ($\mathrm{VNP}_{\mathbb{F}_p}$-hardness of $\Pi_{\mathbf{0}}$) | **PASS** | Depth-3 $\Pi\Sigma\Pi$ formula $P_{G_n, p}(X, \mathbf{z})$ of size $O(p n^6)$, exact independent-set / Hamiltonian-cycle bijection (with disjoint $X$-variables on all independent sets), and survival criterion $(p-1)\mathbf{1}[\nu \in S] + \mathbf{1}[c_e = \nu] \in \{0, p\}$ hold for all primes $p \ge 2$ including $p = 2$ (`Audit Test 8`). |

---

## 4. Verification Confirmation

- **In-tree `verify.py` (Pass-2 re-run):** `.venv/bin/python -W error -u targets/kaltofen-1987-vp-factors-char-p/verify.py` — exited `0`, **ALL 7 SUITES (Suites 0–6) PASSED 100%** (AST self-audit: pure stdlib `{ast, itertools, sys}`, zero `float`/`complex`/`ast.Div`/`ast.Pow`).
- **Out-of-tree adversarial tests (`/tmp/audit75_kaltofen.py`):** Exited `0` — verified literal Lemma 2.5 circuit (cross-$k$ cancellation, non-square cancellation, $g(\mathbf{0}) \neq 0$), literal Lemma 2.2 char-2 padded sum (4096 witness points), finite-field $\mathbb{F}_2$ splitting extension, Theorem 2b across adversarial $\pi$ functionals, Theorem 3c $n = 6$ ($120$ cycles, $1221$ independent sets all disjoint in $X$) + $K_3, C_4$ full $\Pi_{\mathbf{0}}$ expansion, and Lemma 5.1 inseparable $d_1 = 2, d_T = 3$ over $\mathbb{F}_2(t)$.

**Final Gate 4 Verdict:** **`PASS`** (written proof, internally audited; not externally peer-reviewed).
