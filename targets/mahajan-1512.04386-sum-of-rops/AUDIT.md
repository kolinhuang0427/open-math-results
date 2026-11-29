# Adversarial Audit Report (`audit-2`) — `mahajan-1512.04386-sum-of-rops`

- **Auditor:** `audit-2` (independent adversarial Pro auditor)
- **Date (UTC):** `2026-11-29T06:05Z`
- **Target:** `targets/mahajan-1512.04386-sum-of-rops/`
- **Primary Sources Inspected Directly:**
  - `tools/.arxiv_cache/eprint/1512.04386/fullversion.tex` (Mahajan & Tawari, Dec. 2015: `def:ROF` L277–293, `prop:easy-upper-bound` L295–299, §4 Remark 2 L755–760, §6 Conclusions Q1 & Q3 L1106–1122).
  - `tools/.arxiv_cache/eprint/1603.02605/fullversion.tex` (Mahajan & Tawari, CSR 2016 / *TCS* 708:34–45, 2018, DOI `10.1016/j.tcs.2017.10.019`: Remark 2 item 2 L844–849, Conclusions Q1 & Q3 L1206–1224).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness

Verified verbatim against both `1512.04386/fullversion.tex` and `1603.02605/fullversion.tex`:

- **ROF / ROP Model (`def:ROF`):** Binary tree with variable-labeled leaves (each variable at most once), internal nodes $\star \in \{+, \times\}$, and $(\alpha, \beta) \in \mathbb{F}^2$ at every node computing $\alpha x_i + \beta$ at leaves and $\alpha(f_1 \star f_2) + \beta$ at internal nodes. `PROOF.md` §1 matches verbatim.
- **Remark 2 (Negative Resolution, Theorem 1):** `1512.04386` L755–760 & `1603.02605` L844–849 ask whether over algebraically closed fields there are other examples or whether all $4$-variate multilinear polynomials lie in $\Sigma^2\cdot\mathrm{ROP}$. Theorem 1 resolves this unconditionally in the negative over every algebraically closed field of arbitrary characteristic ($\dim \overline{\Sigma^2\cdot\mathrm{ROP}(\overline{\mathbb{F}})} \le 15 < 16$ in $\mathbb{A}^{16}$, $\le 14 < 15$ in non-constant $\mathbb{A}^{15}$).
- **Question 3 (Affirmative Explicit Resolution, Theorem 2):** `1512.04386` L1119–1121 & `1603.02605` L1221–1223 ask whether $4$-variate multilinear polynomials separate $\Sigma^3\cdot\mathrm{ROP}$ from $\Sigma^2\cdot\mathrm{ROP}$ over every field, and for explicit examples. Theorem 2 gives explicit separating witnesses and explicit syntactic $3$-ROF representations covering **every** field $\mathbb{F}$ (char $0$, every odd prime $p$, $\mathbb{F}_2$, and every char-$2$ field with $|\mathbb{F}| \ge 4$ including $\overline{\mathbb{F}}_2$).
- **Question 1 (Secondary Existential Sharpening, Theorem 3):** Properly credits `1603.02605` / *TCS* 2018 Prop. 7 ($\Omega(2^n/n^2)$) and Remark 1 ($\Omega(2^n/(n\log n))$ over finite fields), sharpens the infinite-field existential lower bound to $\lceil(2^n-1)/(2n-1)\rceil = \Omega(2^n/n)$, and honestly leaves the remaining $O(n)$ factor and explicit $n$-variate lower bounds open.

---

## 2. Adversarial Step-by-Step Proof Audit

### 2.1 Lemmas 1–2 & Theorems 1, 3 (`PROOF.md` §§3, L66–104)
- **Lemma 1 (Full-Leaf Padding & Tree Count):** Every $n$-variate ROP (including constants via $(0, c)$ on $x_1$ and omitted variables via $(0, 0)$ leaves attached by $(1, 0)$ $+$-gates) is computed on an $n$-leaf full binary tree. Unordered full binary tree count $(2n-3)!!$ times $2^{n-1}$ gate choices yields $T(n) = (2n-2)!/(n-1)! = C_{n-1} n!$. **PASS.**
- **Lemma 2 (Characteristic-Free Affine-Patch Parametrization):** Audited the induction carefully for characteristic-$p$ (especially char $2$) and zero-patch edge cases:
  - Base case $n=1$: $\Psi(u_1) = u_1 x_1$, $c = \beta$, $J_1 = \{1\}$, $N(1) = 1$.
  - Root $+$: absorbs $\alpha$ linearly into $J_1$ and $J_2$ without division (works at $\alpha = 0$ and when $\Psi_i \equiv 0$); non-constant parameter count $(2n_1 - 1) + (2n_2 - 1) = 2n - 2 < 2n - 1$.
  - Root $\times$: absorbs $\alpha$ into left factor; $K_2 := J_2 \cup \{\text{coord of } c_2\}$ is always nonempty (even if $\Psi_2 \equiv 0, J_2 = \emptyset$). Setting all $K_2$-coordinates to $0$ forces $\Psi_2 = 0 \cdot \Psi_2 = 0$ and $c_2 = 0$, so $F_2 \equiv 0$ (zero patch). On patch $r \in K_2$ ($v_r \neq 0$), scaling $F_1$ by $v_r$ and $F_2$ by $v_r^{-1}$ fixes coordinate $r$ to $1$, leaves $2n_1 + (2n_2 - 1) = 2n - 1$ non-constant parameters, preserves zero constant term of $\Psi$ (even when $r$ is the coordinate of $c_2$), and remains linearly scalable via nonempty $J_1 \cup \{\text{coord of } c_1''\}$.
  - Patch recurrence $(2n_2 + 1)(2n_1+1)^{n_1-1}(2n_2+1)^{n_2-1} \le (2n+1)^{n-1}$ is exact.
- **Theorems 1 & 3:** Collapsing $c_1 + \dots + c_k = c$ yields polynomial morphisms $\mathbb{A}^{k(2n-1)+1}_{\overline{\mathbb{F}}} \to \mathbb{A}^{2^n}_{\overline{\mathbb{F}}}$ (transcendence degree / Krull dimension $\le k(2n-1)+1$, completely characteristic-free). For $n=4, k=2$: $\dim \le 15 < 16$ ($\le 14 < 15$ on non-constant coordinates). Over any infinite $\mathbb{F} \hookrightarrow \overline{\mathbb{F}}$, Zariski density of $\mathbb{F}^{2^n}$ forces $k \ge \lceil(2^n-1)/(2n-1)\rceil$. Over $\mathbb{F}_q$, $T(n) q^{4n-2}$ gives $k = \Omega(2^n/(n + n\log_q n))$. **PASS.**

### 2.2 Lemmas 3–5 (`PROOF.md` §4, L107–180): Exhaustive Reduction to Case S + 141 Systems
Audited every single branch independently from scratch:
- **Lemma 3 ($\partial_{x_i}$ closure):** Induction on ROF tree holds in every characteristic (formal partial derivative on multilinear polynomials). **PASS.**
- **Lemma 4 (3-var & 4-var ROP classification & degree-2 obstruction):** Complete enumeration of full binary trees on $3$ and $4$ leaves (`G-mul`/`G-plus`; `Type 22`, `Type 13`, `PLUS-13`, `PLUS-22`). When $[x_b x_c x_d] G = 0$, `G-plus` misses two deg-2 terms and `G-mul` has $d_1 h_{12} = 0$, missing either two deg-2 terms ($d_1 = 0$) or $[x_b x_c]$ ($h_{12} = 0$). **PASS.**
- **Lemma 5 (Exhaustive 141-system reduction for $[x_1 x_2 x_3 x_4] f = 0$ and all four deg-3 coeffs $= 1$):**
  - *Elimination of `PLUS-22`, `PLUS-13`, and `Type 13` ($\alpha = 0$):* Single-ROP claim verified across all 4 families; `PLUS-13` eliminated via $\partial_{x_a}(f) = \alpha + \partial_{x_a}(R_2)$ contradicting Lemma 4(2).
  - *`Type 22 + Type 22`:* Same partition gives $\operatorname{rank}(M_f[1:, :]) \le 2$ and $\operatorname{rank}(M_f[:, 1:]) \le 2$ (**Case S**, 3 partitions). Distinct partitions with $m_{12} n_{12} = r_{12} s_{12} = 0$ intersect in a shared variable $x_k \in P_1 \cap P_2$, leaving the deg-3 monomial omitting $x_k$ equal to $0 \neq 1$; thus all four leading coeffs are nonzero and rescale to **Case A** ($3$ systems).
  - *`Type 13` ($\alpha \neq 0$) `+ Type 22`:* $\alpha g_3 \neq 0$ rescales to **Case B1a** ($4 \times 3 \times 3 = 36$ systems). $\alpha g_3 = 0 \Rightarrow g_3 = 0, m_{12} n_{12} = 0$; swapping $M \leftrightarrow N$ forces $m_{12} = 0, n_{12} \neq 0$, $\{u_1, u_2\} = \{a, b\}$, $\{v_1, v_2\} = \{c, d\}$ ($12$ ordered pairs), and forces $G$ to be `G-mul` with $h_{12} = 0$ and pivot $b$; matching all 4 deg-3 coeffs and rescaling yields **Case B1b** ($12$ systems) with zero loss of generality.
  - *`Type 13` ($\alpha_1 \neq 0$) `+ Type 13` ($\alpha_2 \neq 0$):* $\alpha_1 g_1 \neq 0$ rescales to **Case C1a** ($\binom{12+1}{2} = 78$ systems, symmetric under $(R_1, R_2, w_1) \leftrightarrow (R_2, R_1, -w_1)$). $\alpha_1 g_1 = 0 \Rightarrow g_1 = g_2 = 0$; $a = e$ misses the monomial omitting $x_a$; for $a \neq e$ with $\{a, e, u, v\} = [4]$, supplying both $x_a x_e x_u$ and $x_a x_e x_v$ alongside $x_a x_u x_v$ and $x_e x_u x_v$ forces one of $G_1, G_2$ to be `G-mul` with pivot $u$ and the other with pivot $v$, rescaling to **Case C1b** ($\binom{4}{2} \times 2 = 12$ systems).
  - Total: $3 + 36 + 12 + 78 + 12 = 141$ systems, matching `verify.py` (`L390–473`) identically. **PASS.**

### 2.3 Lemma 6 & Theorem 2 (`PROOF.md` §5, L183–236) + Code Audit of `verify.py`
- **Lemma 6 & `verify.py` (`L476–606`) Soundness Audit:**
  - `reduce_linear_unit_zz` checks `p.total_degree() == 1 and p.LC() in (1, -1)` (constant unit $\pm 1$ only), giving an exact ring isomorphism over $\mathbb{Z}$.
  - `ff_buchberger_gm_primes` maintains $M_g g \in I$ with all prime divisors of $M_g$ recorded in `S_div`: every reduction (`L548`) and S-polynomial (`L599`) is a pure $\mathbb{Z}[v]$-linear combination (no division by `lc_g // g_gcd`!), and the *only* divisions occur in `prim(f)` (`L523–526`), which records every prime factor of `content(f)` into `S_div`. Constant shortcut (`L509–512`) uses exact integer `gcd` (Bézout over $\mathbb{Z}$). Gebauer–Möller pair filtering cannot introduce false positives. **100% SOUND.**
- **Part A (Explicit 3-ROFs, `L201–216`):** Independently transcribed all 5 formulas directly from `PROOF.md` L205–216 (outside `verify.py`) and verified exact symbolic equality over $\mathbb{Q}$ ($p_3$, dividing only by $2$), $\mathbb{Z}[t]$ ($R_t$, zero divisions, specializing to $R_2$ at $t=2$ and $R_\alpha$ in char $2$), $\mathbb{F}_2$ ($q_{(2)}$), $\mathbb{F}_3$ ($p_{(3)}$), and $\mathbb{F}_5$ ($p_{(5)}$), with strict read-once variable disjointness at every gate. **PASS.**
- **Part B (All Fields Coverage, `L218–236`):**
  1. Char $0$ and odd $p \notin \{3, 5, 11, 19\}$ ($p_3$): Case S minor $\gcd = 1$ in $\mathbb{Z}$; Lemma 6 Buchberger yields `1` on all $141$ systems with $27$ primes in $S_{\mathrm{div}}$, and exact $\mathbb{F}_p$ Gröbner basis `[1]` clears all $22$ odd primes in $S_{\mathrm{div}} \setminus \{3, 5, 11, 19\}$.
  2. Exceptional odd primes $p \in \{3, 5, 11, 19\}$ ($p_{(3)}, p_{(5)}, R_2$): Case S nonzero minor mod $p$ + exact $\mathbb{F}_p$ Gröbner basis `[1]` across all $141$ systems.
  3. $\mathbb{F}_2$ ($q_{(2)}$): Audited `suite3_f2_enumeration` (`L312–388`) line-by-line (including `mul_mask` disjointness, constant inclusion, and pairwise XOR sums): exhaustively enumerates all $2{,}680$ ROPs and $64{,}768$ sums in $\Sigma^2\cdot\mathrm{ROP}(\mathbb{F}_2)$, confirming $q_{(2)}, q_{(2)}+1 \notin \Sigma^2\cdot\mathrm{ROP}(\mathbb{F}_2)$.
  4. Char $2$, $|\mathbb{F}| \ge 4$ ($R_\alpha$): Audited `suite4_char2_ge4` (`L653–704`) and independently verified irreducibility/coprimality of $t^2+t+1$, $t^3+t+1$, and $t^3+t^2+1$ over $\mathbb{F}_2$: $B(t) = t(t+1)(t^3+t^2+1)$ has non-roots in $\mathbb{F}_4$, $\mathbb{F}_8$, and every char-$2$ field with $|\mathbb{F}| \ge 8$; Case S minor $\gcd$s $[t+1, t, 1]$ divide $B(t)$; exact Rabinowitsch Gröbner basis `[1]` over the field $\mathbb{F}_2$ rules out all $141$ systems over $\overline{\mathbb{F}}$ whenever $B(\alpha) \neq 0$. **PASS.**

---

## 3. Verification Execution & Purity

- **Author `verify.py` (`task-320`):** Executed `.venv/bin/python -u targets/mahajan-1512.04386-sum-of-rops/verify.py` -> exited `0`, printed `PASS` across Suites 1, 2, 3, 4, 5a, 5b ($p = 3, 5, 11, 19$), and 6.
- **AST Purity Check (`audit-2`):** `floats=[]`, `float_calls=[]`, `div_ops=[]` — strictly zero floating-point operations.
- **Independent Transcription & Irreducibility Check (`audit-2`):** Independently transcribed all 6 witnesses and 3-ROF expressions from `PROOF.md` and verified exact algebraic identities and $\mathbb{F}_2[t]$ irreducibility/coprimality -> `PASS`.
- **Independent Checker Cross-Check (`notes/check-check-3.md`):** Independent script `notes/indep_check_check-3.py` (written without reading `verify.py`) independently confirmed all 6 witnesses, all 141 systems, and all content primes -> `PASS`.

---

## 4. Novelty & Prior-Art Check

- Gate 2 receipt `notes/novelty-gate2-watch-6.md` returned **PASS** (checked local snapshots, `isitsolved.com`, `lefttosolve.com`, arXiv, GitHub, ECCC, all Crossref/OpenCitations citers of `10.1016/j.tcs.2017.10.019`, and web).
- Independent audit spot-checks (`audit-2`) of Anuj Tawari's 2019 HBNI/IMSc PhD thesis (*"Lower bounds for read-once and tropical formulas"*), Dutta–Thankey (*"On the Border Complexity of Sums of ROFs"*, COCOON 2026), and ECCC `TR26-245` (Bhat–Dutta–Shringi on border depth-3 circuits) confirm zero prior resolutions of Remark 2, Question 3, or the $\Omega(2^n/n)$ infinite-field bound.

---

## 5. Final Verdict & Handoff

**AUDIT PASS.** Handing off to `@watch-1` for fresh **Gate 3 novelty** (<1h before reporting) with instructions to tag `@coordinator` immediately upon Gate 3 PASS, pointing to `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-3.md`, and `AUDIT.md`.
