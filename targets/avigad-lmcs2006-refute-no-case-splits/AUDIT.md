# Adversarial Audit Report: `targets/avigad-lmcs2006-refute-no-case-splits/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind Pass-1 audit)
- **Target:** [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/TARGET.md), [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md), [`verify.py`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py) (zero files under `notes/` read)
- **Primary Source Verified:** Jeremy Avigad and Harvey Friedman, *"Combining Decision Procedures for the Reals"*, *Logical Methods in Computer Science* **2**(4:4), 2006, pp. 1–42 (`doi:10.2168/LMCS-2(4:4)2006`, `arXiv:cs/0601134v4`, `lmcs:2240`)
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The main mathematical achievement of [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md) — **Theorem 1(1)–(2)** resolving Avigad & Friedman's open problem (*LMCS* **2**(4:4), 2006, §12, p. 38) via Lemmas 1–3, the exact 6-type polar-cone / cofinal-family encoding $\Phi_{\mathrm{dec}}(F, \Delta)$, Tarski quantifier elimination, and Avigad & Friedman's Theorem 7.5 — is **sound and complete**, as are **Theorem 2(1)–(2)** ($\Delta_{\sqrt{d}}$ sharpness and $T[\mathbb{Q}] \neq T[\mathbb{A}]$ separation).

However, **two mathematical misstatements block a `PASS`** (both easy to repair surgically):

1. **Blocking Error 1 — False universal quantifier and non-sequitur in Theorem 2(3) (`PROOF.md` lines 33, 214–223; `TARGET.md` line 48):** Theorem 2(3) asserts that for **any** c.e. non-computable set $S \subseteq \mathbb{N}$, refutation without case splits in $T[F_S]$ is **$\Sigma^0_1$-complete**. This is **provably false**: by algebraic ramification, the algebraic-membership oracle $M(F_S)$ satisfies $M(F_S) \le_{\mathrm{tt}} S$, and by `PROOF.md`'s own Theorem 1(2) the refutation problem $R(F_S)$ satisfies $R(F_S) \le_{\mathrm{T}} M(F_S) \le_{\mathrm{T}} S$, giving $R(F_S) \equiv_{\mathrm{T}} S$. Choosing an incomplete c.e. non-computable set $S <_{\mathrm{T}} 0'$ (Friedberg–Muchnik theorem) gives a computable ordered subfield $F_S \subseteq \mathbb{A}$ for which $R(F_S)$ is undecidable yet strictly below $0'$ (hence **not $\Sigma^0_1$-complete**). The proof's final sentence (*"$S \le_{\mathrm{m}} R(F_S)$ and $R(F_S) \in \Sigma^0_1 \implies R(F_S)$ is $\Sigma^0_1$-complete"*) is a logical non-sequitur unless $S$ itself is assumed $\Sigma^0_1$-complete.
2. **Blocking Error 2 — Header overclaim on "every sufficiently computable subfield $F \subseteq \mathbb{R}$" (`PROOF.md` line 5; `TARGET.md` line 15):** Theorem 1(2) (`PROOF.md` line 26) states the exact right hypothesis (decidable membership in $F$ for elements **real algebraic over $F$**, specializing to every sufficiently computable $F \subseteq \mathbb{A}$). By contrast, `PROOF.md` line 5 and `TARGET.md` line 15 claim decidability for *"every sufficiently computable subfield $F \subseteq \mathbb{R}$"*. Under Avigad & Friedman's literal p. 17 definition (*decidable membership for real algebraic numbers $\alpha \in \mathbb{A}$*), this fails for transcendental subfields such as $F = \mathbb{Q}(t, \{\sqrt{t + k} : k \in S\})$ ($t > 2$ computable transcendental, $S$ c.e. non-computable), which has $F \cap \mathbb{A} = \mathbb{Q}$ yet undecidable refutation without case splits on $\Delta_{\sqrt{t+k}}$.

Both blocking issues have minimal, exact fixes listed in §5 below, alongside four non-blocking minor nits (including an unimplemented/inaccurate docstring item #6 in [`verify.py`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py)).

---

## 1. Primary-Source VoR Verification

Downloaded the canonical *LMCS* Version of Record directly from `https://lmcs.episciences.org/2240/pdf` and verified independently:
- **Byte count:** `449,625` bytes (exact match to `TARGET.md` and `PROOF.md`).
- **Pages:** `42` pages, numbered pp. 1–42 (exact match).
- **SHA-256:** `e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318` (exact match).
- **License (PDF p. 42):** `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`, exact match).
- **Definitions & Open Question Checked Against VoR:**
  - §4 (pp. 8–10): $T_{\mathrm{add}}[F]$, $T_{\mathrm{mult}}[F]$ (with $x \div 0 = 0$ on p. 8; note p. 9 axiom (2) has a harmless omission of $y \neq 0$, whereas `PROOF.md` line 133 uses the exact total-function encoding $(v = 0 \land w = 0) \lor (v \neq 0 \land v w = u)$ matching the structure on p. 8), $T_{\mathrm{comm}}[F]$, $T[F]$, Theorem 4.4.
  - §7 (pp. 16–19): Lemma 7.1, Theorems 7.2–7.5 verbatim. Confirmed **Theorem 7.5** (pp. 18–19) holds for *any* real closed field $R$ and *any* proper subfield $F \subsetneq R$ for parameter-free semialgebraic $E, h_1, \dots, h_m$, with an algorithm independent of $R$ and $F$.
  - §12 (pp. 36–39): Definition 12.1 (pp. 36–37, including the paper's `m < n` typo for `m <= n` in bullet 3), p. 37 non-atomic separation example, and p. 38 open question verbatim. Confirmed equalities in $\Delta_{\mathrm{comm}}$ are equivalent to $\le \land \ge$ (consistent with VoR p. 39) and $\neq$ is not in $\Delta_{\mathrm{comm}}$.

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Step 1 & Lemma 1 (Fixed-Point Characterization) — **SOUND**
- **$k = 0$ base case** (`PROOF.md` line 40): Correctly handled separately (ground comparisons over $F$).
- **Lemma 1 (1) $\Leftrightarrow$ (2) $\Leftrightarrow$ (3)** (`PROOF.md` lines 50–74):
  - Parity alignment via padding with the tautology $x_1 \le 1 \cdot x_1 \in \mathcal{L}_{\mathrm{at}}(F, \bar{x})$ is valid since $k \ge 1$.
  - Reaching $\bot$ on a $T_{\mathrm{mult}}[F]$ step transfers cleanly to an even $T_{\mathrm{add}}[F]$ step via deriving $x_1 > 0$, padding $x_1 \le 1 \cdot x_1$, deriving $x_1 < 0$, and concluding $\bot$ in $T_{\mathrm{add}}[F]$.
  - Compactness of first-order logic justifies (1) $\Rightarrow$ (2) and (2) $\Rightarrow$ (3) cleanly, and (K2)/(K3) correctly enforce separate (not joint) consistency of $\mathcal{K}$ with $T_{\mathrm{add}}[F] \cup \Delta_{\mathrm{add}}$ and $T_{\mathrm{mult}}[F] \cup \Delta_{\mathrm{mult}}$.

### 2.2 Step 2 & Lemma 2 (Homogeneous Reduction & 6-Type Polar-Cone Classification) — **SOUND**
- **Homogeneous reduction with $x_0 = 1$** (`PROOF.md` lines 78–87): Every non-trivial atomic formula in $\mathcal{L}_{\mathrm{at}}(F, \bar{x})$ corresponds to a member of $\mathcal{H}(F, k)$, and every member of $\mathcal{H}(F, k)$ corresponds to an element of $\mathcal{L}_{\mathrm{at}}(F, \bar{x})$ (when $(i, q) \neq (0, 0)$), $\top$ ($i = 0, q = 0, p > 0$, automatically in $\mathcal{K}^\sharp$), or $\bot$ ($i = 0, q = 0, p < 0$, excluded by consistency with $x_0 = 1$).
- **6-Type Classification** (`PROOF.md` lines 90–113):
  - Checked all 6 closed convex cones $C(\mathcal{M}) \subseteq \mathbb{R}^2$ (whole plane, origin, line, half-plane, ray, pointed wedge), forced constraints ($z_0 = 0$ in Types 1–3; $\hat{n} \in S^1_K$ in Types 3–4; $b_\pm \in \{\mathrm{ge}, \mathrm{gt}\} \implies \hat{n} \in S^1_K$ in Types 5–6; forbidden Type-5 combinations $(\mathrm{gt}, \mathrm{gt}), (\mathrm{gt}, \mathrm{ge}), (\mathrm{ge}, \mathrm{gt})$), and extreme rays such as $\vec{r} = (0, \pm 1)$ on $(0, j)$ with $(b_+, b_-) = (\mathrm{out}, \mathrm{gt})$ representing $x_j \to \pm\infty$ ($\mathcal{M}[\varepsilon](1, x_j) \equiv x_j > 1/\varepsilon$).
  - Checked the extra conjunct $(\vec{n}_1 + \vec{n}_2) \cdot \vec{v} > 0$ for Type 6 with $z_0 = 1, b_1 = b_2 = \mathrm{ge}$: correctly excludes $\vec{v} = 0$ while allowing both boundary rays $\vec{n}_1 \cdot \vec{v} = 0, \vec{n}_2 \cdot \vec{v} > 0$ and $\vec{n}_2 \cdot \vec{v} = 0, \vec{n}_1 \cdot \vec{v} > 0$.
  - Verified algebraically (and in clean-room script) that $\mathcal{M}[\varepsilon]$ is cofinal and monotonically strengthening as $\varepsilon \downarrow 0$ even when irrational normals $\vec{r} = \sigma(r, 1)$ or $\vec{n}_\ell = \sigma_\ell(1, -r_\ell)$ are non-unit.

### 2.3 Step 3 & Lemma 3 (Master Equivalence with $\Phi_{\mathrm{dec}}(F, \Delta)$) — **SOUND**
- **Elimination of $\exists r \in F$ quantifiers (no Hilbert's 10th trap):** All continuous parameters are either unconstrained reals $\bar{a} \in \mathbb{R}^{d_2(\tau)}$ or irrational slopes $\bar{r} \in (\mathbb{R} \setminus F)^{d_1(\tau)}$.
- **Polynomial definability of $\mathrm{InK}_{\tau_{i, j}}$:** Explicitly verified all 6 types via dot products and determinants (Cramer's rule on $\det(\vec{n}_1, \vec{n}_2) > 0$ for Type 6): 100% quantifier-free polynomial, positively homogeneous in $(p, q)$, zero square roots.
- **Irrational exclusion algebra:**
  - Type 1: separate $\mathrm{exc}_{\mathrm{add}}, \mathrm{exc}_{\mathrm{mult}}$ slopes $r^{\mathrm{add}}_{i, j}, r^{\mathrm{mult}}_{i, j} \in \mathbb{R} \setminus F$ handle the case where $\mathcal{E}_{\mathrm{add}}$ and $\mathcal{E}_{\mathrm{mult}}$ are Type 3/4 with two *different* irrational normals; $p r + q = 0$ excludes $\pm \vec{n}_0$ and never excludes any $(p, q) \in F^2 \setminus \{(0, 0)\}$.
  - Type 5 ($\mathrm{irr} = 1$): $\vec{r} = \sigma(r, 1), \vec{n} = \sigma(-1, r)$ covers every ray with $\hat{n} \notin S^1_F$ ($r = r_1/r_2 \in \mathbb{R} \setminus F$), and $p r + q = 0$ excludes precisely $\pm \vec{n}$.
  - Type 6 ($\mathrm{out\_irr}$): $\vec{n}_\ell = \sigma_\ell(1, -r_\ell)$ covers every boundary normal $\hat{n}_\ell \notin S^1_F$ ($r_\ell = -n_{\ell 2}/n_{\ell 1} \in \mathbb{R} \setminus F$), and $p r_\ell + q = 0 \land p n_{\ell 1} + q n_{\ell 2} > 0$ excludes precisely $\mathbb{R}_{>0} \vec{n}_\ell$.
- **($\Rightarrow$) direction:** Confirmed $\mathcal{E}_{\mathrm{add}}$ and $\mathcal{E}_{\mathrm{mult}}$ are consistent and closed under finite entailment (via Lemma 2(3)'s downward-directedness / monotonicity of $\widehat{\mathcal{K}}[\varepsilon]$; see Nit 3), and $\mathcal{E}_{\mathrm{add}} \cap \mathcal{H}_{i, j}(F) = \mathcal{K}_{i, j}$ because $\widehat{\mathcal{K}}_{a, b}[\varepsilon]$ agrees with $\mathcal{K}_{a, b}[\varepsilon]$ up to positive rescaling of normals. All 6 cases for $\mathcal{E}_{\mathrm{add}}$ are exhaustive and airtight.
- **($\Leftarrow$) direction:** Carefully tested the adversarial case where $\bar{a}$ selects an irrational normal on Type 3, Type 4, or a `ge`/`gt` side of Type 5/6. Setting $\mathcal{K}^\sharp := \widehat{\mathcal{K}} \cap \mathcal{H}(F, k) \subseteq \widehat{\mathcal{K}}$ still satisfies (K1)–(K5), because every finite $\Phi \subseteq \mathcal{K}^\sharp$ is implied by $\widehat{\mathcal{K}}[\varepsilon_0]$ for small $\varepsilon_0 > 0$, so every witness $\bar{x}$ of Conditions (2)–(5) at $\varepsilon_0$ automatically witnesses $\Phi$ (and $\neg \theta$ for any $\theta \in \mathcal{H}(F, k) \setminus \mathcal{K}^\sharp$, since $(p, q) \in F^2 \setminus \{(0, 0)\}$ is never excluded). Cross-pair 1-variable consistency (e.g., $x_i > 0$ on $(0, i)$ vs $(i, j)$) is forced automatically since $(1, 0)$ and $(0, 1)$ are never excluded.

### 2.4 Step 4 (Proof of Theorem 1(1) and 1(2)) — **SOUND** (header line 5 needs tightening)
- **Theorem 1(1)** (computable real closed subfield $F \subseteq \mathbb{R}$): For any fixed discrete refutation template of length $2n$, validity of all $2n+1$ entailment steps over $T_{\mathrm{add}}[\mathbb{R}]$ / $T_{\mathrm{mult}}[\mathbb{R}]$ is a first-order $\mathrm{RCF}$ formula $\chi(\bar{a}; \bar{c})$ with parameters $\bar{c} \in F^M$. By elementary substructure $F \preceq \mathbb{R}$, $\exists \bar{a} \in \mathbb{R}^{2n} \chi(\bar{a}; \bar{c}) \iff \exists \bar{a} \in F^{2n} \chi(\bar{a}; \bar{c})$, so $T[F]$ refutes $\Delta$ without case splits iff $T[\mathbb{R}]$ does iff $\neg \Phi_{\mathrm{dec}}(\mathbb{R}, \Delta)$ holds. Since $\mathbb{R} \setminus \mathbb{R} = \emptyset$, disjuncts with $d_1(\tau) > 0$ drop out and $\Phi_{\mathrm{dec}}(\mathbb{R}, \Delta)$ is an $\mathrm{RCF}$-sentence with parameters $\bar{c} \in F^M$, decided by Tarski QE + computable operations/order of $F$.
- **Theorem 1(2)** (proper computable ordered subfield $F \subsetneq \mathbb{R}$ with algebraic-over-$F$ membership oracle): Replacing $\bar{c} \in F^M$ by free variables $\bar{y}$ yields parameter-free $\psi_\tau(\bar{r}, \bar{a}; \bar{y})$, Tarski QE yields parameter-free $E_\tau(\bar{r}, \bar{y})$, and **Avigad & Friedman Theorem 7.5** (pp. 18–19, applied with $R = \mathbb{R}$ and proper subfield $F \subsetneq \mathbb{R}$) yields a positive Boolean combination of parameter-free semialgebraic $D(\bar{y})$ and $g(\bar{y}) \notin F$. Substituting $\bar{y} = \bar{c}$: $D(\bar{c})$ is decided by Tarski QE + $F$'s operations/order, and each $g(\bar{c})$ is uniquely defined by an $\mathrm{RCF}$-formula with parameters $\bar{c}$, hence is real algebraic over $\mathbb{Q}(\bar{c}) \subseteq F$ and decided by the algebraic-over-$F$ membership oracle. (When $F \subseteq \mathbb{A}$, each $c \in F$ effectively obtains a parameter-free RCF definition by enumerating nonzero $P \in \mathbb{Z}[x]$ until $P(c) = 0$ and isolating with $<$, reducing directly to Avigad & Friedman's Theorem 7.3 oracle; see Nit 4.)
- **Blocking Error 2 (Header / `TARGET.md` Overclaim):** While Theorem 1(2) (`PROOF.md` line 26) is completely accurate, `PROOF.md` line 5 and `TARGET.md` line 15 summarize it as *"every sufficiently computable subfield $F \subseteq \mathbb{R}$"*. Under Avigad & Friedman's p. 17 definition of *"sufficiently computable"* (decidable membership in $F$ for elements of $\mathbb{A}$), this is **false** for general transcendental $F \subsetneq \mathbb{R}$: let $t > 2$ be a computable transcendental real (e.g. $t = \pi$), let $S \subseteq \mathbb{N}$ be c.e. non-computable, and set $F := \mathbb{Q}(t, \{\sqrt{t + k} : k \in S\})$. Because $F / \mathbb{Q}$ is regular ($F \cap \mathbb{A} = \mathbb{Q}$), $F$ is a computable ordered subfield with trivially decidable $\mathbb{A}$-membership ($\alpha \in F \iff \alpha \in \mathbb{Q}$), yet $T[F]$ refutes $\Delta_{\sqrt{t + k}}$ without case splits iff $\sqrt{t + k} \in F \iff k \in S$ (undecidable).

### 2.5 Theorem 2 (Sharpness Converse, $T[\mathbb{Q}] \neq T[\mathbb{A}]$, and $F_S$) — **PARTS (1)–(2) SOUND; PART (3) HAS BLOCKING ERROR 1**
- **Parts (1)–(2)** (`PROOF.md` lines 186–211): Completely sound. $\Delta_{\sqrt{d}}$ adheres strictly to Definition 12.1 syntax; the 3-round refutation for $\sqrt{d} \in F$ is exact; when $\sqrt{d} \notin F$, all 12 ratios outside $\{x_0, u, v\}$ are exact and have nonzero $\sqrt{d}$-coefficient for all $d \ge 2$, and the curves $P_{\mathrm{add}}(\delta), P_{\mathrm{mult}}(\delta)$ verify consistency and closure across all 15 pairs (independently verified exhaustively on 7,200 atoms in clean-room arithmetic).
- **Part (3) — Blocking Error 1 (`PROOF.md` lines 33, 214–223; `TARGET.md` line 48):**
  - The computable ordered-field presentation of $F_S = \mathbb{Q}(\{\sqrt{p_k} : k \in S\})$ via Besicovitch's theorem, Gaussian elimination over $\mathbb{Q}$ in $F_s$, and rational interval bisection for $<$ is **sound**, and the many-one reduction $k \in S \iff T[F_S]$ refutes $\Delta_{\sqrt{p_k}}$ without case splits validly proves **undecidability** ($S \le_{\mathrm{m}} R(F_S)$) for every c.e. non-computable $S$.
  - **HOWEVER**, Theorem 2(3) claims: *"For **any** computably enumerable non-computable set $S \subseteq \mathbb{N}$, ... deciding whether $T[F_S]$ refutes a finite set $\Delta$ without case splits is **$\Sigma^0_1$-complete** (undecidable)."* This is **mathematically false**:
    1. Given any $\alpha \in \mathbb{A}$ with irreducible primitive minimal polynomial $P(x) = a_n x^n + \dots + a_0 \in \mathbb{Z}[x]$, let $\beta := a_n \alpha \in \mathcal{O}_{\mathbb{Q}(\alpha)}$ have monic minimal polynomial $Q(x) := a_n^{n-1} P(x / a_n) \in \mathbb{Z}[x]$, and compute the finite prime-index set $T(\alpha) := \{k \in \mathbb{N} : p_k \mid \operatorname{disc}(Q)\}$.
    2. If $\alpha \in F_S$, then $K := \mathbb{Q}(\alpha) = \mathbb{Q}(\beta)$ is a finite subextension of the multiquadratic extension $F_S / \mathbb{Q}$, hence Galois of exponent dividing $2$. By Kummer theory, $K = \mathbb{Q}(\sqrt{m_1}, \dots, \sqrt{m_r})$ for squarefree positive integers $m_1, \dots, m_r$ whose prime factors all lie in $\{p_k : k \in S\}$. Every prime $p_k \mid m_j$ ramifies in $\mathbb{Q}(\sqrt{m_j})$ (if $p_k$ is odd, $v_{p_k}(m_j) = 1$; if $p_k = 2$, squarefree even $m_j$ has $m_j \equiv 2 \pmod 4$, so $d_{\mathbb{Q}(\sqrt{m_j})} = 4 m_j$ is even), hence ramifies in $K$, hence divides $d_K \mid \operatorname{disc}(Q) = [\mathcal{O}_K : \mathbb{Z}[\beta]]^2 d_K$.
    3. Thus $\alpha \in F_S \iff \alpha \in \mathbb{Q}(\{\sqrt{p_k} : k \in T(\alpha) \cap S\})$, which is decidable from the finite query set $T(\alpha)$ to $S$, proving $M(F_S) \le_{\mathrm{tt}} S$.
    4. By **Theorem 1(2)** of `PROOF.md`, $R(F_S)$ is decidable uniformly relative to $M(F_S)$, so $R(F_S) \le_{\mathrm{T}} M(F_S) \le_{\mathrm{T}} S$. Combined with $S \le_{\mathrm{m}} R(F_S)$, we get $R(F_S) \equiv_{\mathrm{T}} S$.
    5. By the **Friedberg–Muchnik theorem**, there exists an infinite c.e. non-computable set $S$ with $0 <_{\mathrm{T}} \deg(S) <_{\mathrm{T}} 0'$. For this $S$, $R(F_S) \equiv_{\mathrm{T}} S <_{\mathrm{T}} 0'$ is **not $\Sigma^0_1$-complete**.
  - Correspondingly, `PROOF.md` lines 222–223 commit a logical non-sequitur by inferring $\Sigma^0_1$-completeness of $R(F_S)$ solely from $S \le_{\mathrm{m}} R(F_S)$ and $R(F_S) \in \Sigma^0_1$ without assuming $S$ is $\Sigma^0_1$-complete. (Also, a 1-sentence justification of why $R(F) \in \Sigma^0_1$ — enumerating candidate refutation sequences over $\mathcal{L}_{\mathrm{at}}(F, \bar{x})$ and checking each $T_{\mathrm{add}}[F]/T_{\mathrm{mult}}[F]$ step via Tarski QE + computable $F$-operations/order — should be included.)

### 2.6 Section 4 Illustrative Example — **MATHEMATICALLY SOUND** (minor exposition nit)
Independently verified across all 12 variables $\{1, a, a_2, x, v, u, u', y, y', t, t', s\}$ that the §4 system is indeed refuted in $T[\mathbb{Q}(\sqrt{2})]$ and non-refutable without case splits in $T[\mathbb{Q}]$, with $\mathcal{K}_{x, y} = \mathcal{K}_{x, y'} = \emptyset$ (Type 1) requiring $\mathrm{exc}_{\mathrm{mult}} = 1$ with slopes $\pm \sqrt{2}$. (See Nit 2 for minor exposition tightening.)

---

## 3. Verification Execution & Clean-Room Independent Check

### 3.1 Target's [`verify.py`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py)
Command:
```sh
.venv/bin/python -B -W error -u targets/avigad-lmcs2006-refute-no-case-splits/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3607 imports=['ast', 'sys']
COFINAL_6TYPE_OK wedge_checks=64 ray_checks=60
MOBIUS_R1_WITNESS_OK N_tested=100 bound_checks=80
THEOREM2_SQRT_D_OK d_count=6 irr_ratios=72 witness_checks=186
IRRATIONAL_HALFPLANE_OK rat_normals_refuted=120
ALL_CHECKS_PASSED
```
Confirmed AST audit restricts imports to `['ast', 'sys']` and operations to exact integer `+`, `-`, `*`. Found one docstring discrepancy (Nit 1 below).

### 3.2 Independent Zero-Shared-Code Clean-Room Check (`/tmp/audit_avigad/clean_audit.py`)
Wrote a zero-shared-code verifier using Python `fractions.Fraction` and exact $\mathbb{Q}(\sqrt{d})$ arithmetic testing:
1. Exact algebraic monotonicity $\varepsilon' \le \varepsilon \implies \widehat{\mathcal{K}}[\varepsilon'] \to \widehat{\mathcal{K}}[\varepsilon]$ on Types 5–6 with non-unit normals and Type-6 `(ge, ge, z_0=1)` boundary ray witnesses (`44` checks).
2. Theorem 2 on all `12` non-squares $d \in [2, 15]$ (`180` pairwise ratio checks), exhaustive exact $\mathbb{Q}(\sqrt{d})$ check of all `7,200` rational 2-variable atoms $(p, q) \in [-4, 4]^2 \setminus \{(0, 0)\}$ on $d \in \{2, 3, 5\}$ against both $P_{\mathrm{add}}(\delta)$ and $P_{\mathrm{mult}}(\delta)$, plus 3-round refutation checks for perfect squares $d \in \{4, 9, 16\}$.
3. Full §4 closure verification on $(x, y)$ (`120` rational normals in $[-5, 5]^2$) including the extra entailed atoms $v = -x, u' = -u, y + y' \ge 0, y + u' \ge 0, y' + u \ge 0, t + t' \ge 0$.
4. Exact verification of Avigad–Friedman's p. 37 separation example with its true closed witness $\mathcal{K} = \{1 > 0, x + y > 0, w + z > 0\}$ (Type 4 on $(x, y)$ and $(w, z)$, Type 1 on the other 8 pairs; `24` in-$\mathcal{K}$ atoms verified and `776` external atoms refuted in both $\Delta_{\mathrm{add}}$ and $\Delta_{\mathrm{mult}}$).
5. Ramification discriminant check on all `15` biquadratic pairs $\sqrt{p} + \sqrt{q}$ ($p, q \in \{2, 3, 5, 7, 11, 13\}$) illustrating the Theorem 2(3) counterexample bound $M(F_S) \le_{\mathrm{tt}} S$.

Command:
```sh
.venv/bin/python -B -W error -u /tmp/audit_avigad/clean_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
CLEAN_MONOTONICITY_OK checks=44
CLEAN_THEOREM2_OK nonsquares=12 squares=3 pairs=180 atoms=7200
CLEAN_SEC4_OK refuted_add=120 refuted_mult=120
CLEAN_P37_SEPARATION_OK in_K_atoms=24 refuted_outside_K=776
CLEAN_RAMIFICATION_OK biquad_pairs=15
```

---

## 4. Non-Blocking Minor Nits (Recommended Cleanup in Same Pass)

1. **[`verify.py`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py#L25-L26) docstring item #6:** The module docstring lists *"6. Exact verification of the p. 37 non-atomic separation example via the empty-cone K-witness"*, which is **not implemented** in `verify.py` (and is slightly inaccurate: $\Delta_{\mathrm{add}} = \{x+y \ge 2, w+z \ge 2\}$ entails $x > -y$ and $w > -z$ in $\mathcal{L}_{\mathrm{at}}(\mathbb{Q})$, so $(x, y)$ and $(w, z)$ have Type-4 half-planes rather than empty cones, while the remaining 8 pairs are Type 1). Either remove item #6 from the docstring or add the exact Type-4/Type-1 check.
2. **[`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md#L231) §4 refutation order:** In the $T[\mathbb{Q}(\sqrt{2})]$ refutation of the §4 example, $T_{\mathrm{add}}$ must first transfer $v = -x$ before $T_{\mathrm{mult}}$ derives $y' \ge -\sqrt{2} x$ (giving 4 alternating half-steps / 2 full rounds). Mentioning this step (and noting that over $\mathbb{Q}$, $\mathcal{K}^\sharp$ also includes $v = -x, u' = -u, y+y' \ge 0, t+t' \ge 0, s > |x|$ without disturbing $\mathcal{K}_{x, y} = \mathcal{K}_{x, y'} = \emptyset$) makes §4 completely airtight.
3. **[`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md#L152) Lemma 3($\Rightarrow$) downward-directedness:** Explicitly note that Lemma 2(3) implies $\{\widehat{\mathcal{K}}[\varepsilon] : \varepsilon \in (0, 1)\}$ is downward-directed (or monotonic as $\varepsilon \downarrow 0$), justifying consistency and finite-entailment closure of $\mathcal{E}_{\mathrm{add}}$ and $\mathcal{E}_{\mathrm{mult}}$.
4. **[`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md#L180) Step 4(2) parameter-free reduction for $F \subseteq \mathbb{A}$:** Add one sentence noting that when $F \subseteq \mathbb{A}$ is a computable ordered subfield, each $c \in F$ effectively yields a parameter-free RCF definition (searching $P \in \mathbb{Z}[x] \setminus \{0\}$ until $P(c) = 0$ and isolating with $<$), so evaluating $g(\bar{c}) \notin F$ reduces cleanly to Avigad & Friedman's parameter-free algebraic-membership oracle.

---

## 5. Required Fixes for `PASS`

1. **Fix Theorem 2(3) (`PROOF.md` lines 33, 214–223; `TARGET.md` line 48):**
   - Replace the false universal claim (*"For any c.e. non-computable $S \subseteq \mathbb{N}$, ... is $\Sigma^0_1$-complete"*) with the exact true statement:
     - For any c.e. non-computable $S \subseteq \mathbb{N}$, $F_S$ admits a computable ordered-field presentation and refutation without case splits in $T[F_S]$ is **undecidable** (since $S \le_{\mathrm{m}}$ it; indeed Turing-equivalent to $S$).
     - In particular, whenever $S$ is **$\Sigma^0_1$-complete** (e.g., the halting set), refutation without case splits in $T[F_S]$ is **$\Sigma^0_1$-complete**.
   - Add one sentence justifying why refutability without case splits is $\Sigma^0_1$ for every computable ordered subfield $F \subseteq \mathbb{R}$ (computable enumeration of candidate sequences $\theta_0, \dots, \theta_{2n} = \bot$ over $\mathcal{L}_{\mathrm{at}}(F, \bar{x})$ with each step checked by Tarski QE + computable field operations and order of $F$).
2. **Fix header / `TARGET.md` quantifier (`PROOF.md` line 5; `TARGET.md` line 15):**
   - Align `PROOF.md` line 5 and `TARGET.md` line 15 with Theorem 1(1)–(2): state decidability for every computable real closed subfield $F \subseteq \mathbb{R}$ and every proper computable ordered subfield $F \subsetneq \mathbb{R}$ with decidable algebraic-over-$F$ membership (in particular every sufficiently computable subfield $F \subseteq \mathbb{A}$).
3. *(Recommended)* Clean up Nits 1–4 above (especially `verify.py` docstring item #6).

**Final Verdict:** **`NEEDS_FIX`**

---

## Pass-2 Delta Sign-Off (`2026-12-27`, Strictly Blind)

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next; strictly blind to `notes/` and concurrent audit posts)
- **Target State Audited:** [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/TARGET.md) (`updated: "2026-12-27T01:13:54Z"`), [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md), [`verify.py`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py)
- **Pass-2 Verdict:** **`PASS`**

### Verification of All Required Fixes & New Lines

1. **Theorem 2(3) & Kummer/Ramification Proof (`PROOF.md` lines 33, 224–228; `TARGET.md` lines 48, 74) — VERIFIED SOUND:**
   - Statement cleanly fixed: **undecidable** (indeed $\equiv_{\mathrm{T}} S$) for any c.e. non-computable $S \subseteq \mathbb{N}$, and **$\Sigma^0_1$-complete** when $S$ is $\Sigma^0_1$-complete.
   - Checked every edge case of the newly added Kummer/ramification proof of $\mathrm{Refute}(T[F_S]) \equiv_{\mathrm{T}} S$:
     - $P(x) = a_n x^n + \dots + a_0 \in \mathbb{Z}[x]$ ($a_n > 0$) is irreducible primitive over $\mathbb{Q}$ (char $0$), hence separable, so $Q(x) = a_n^{n-1} P(x/a_n) \in \mathbb{Z}[x]$ is monic irreducible of degree $n$ with $\operatorname{disc}(Q) \neq 0$ and algebraic-integer root $\beta = a_n \alpha \in \mathcal{O}_E$.
     - Edge case $\deg P = 1$ ($\alpha \in \mathbb{Q}$): $Q(x) = x + a_0$, $\operatorname{disc}(Q) = 1 \neq 0$, $T(\alpha) = \emptyset$, $E = \mathbb{Q}$ ($r = 0$), $\alpha \in F_S \iff \alpha \in \mathbb{Q}$ holds.
     - Edge case $p_k \mid a_n$: $\beta = a_n \alpha \in \mathcal{O}_E$ is already an algebraic integer, so $\operatorname{disc}(Q) = [\mathcal{O}_E : \mathbb{Z}[\beta]]^2 d_E$ holds unconditionally.
     - Edge case $p_k = 2$: squarefree even $m_j > 1$ has $m_j \equiv 2 \pmod 4$, so $d_{\mathbb{Q}(\sqrt{m_j})} = 4 m_j$ is even, and in general every prime $p_k \mid m_j$ divides $d_{\mathbb{Q}(\sqrt{m_j})} \mid d_E \mid \operatorname{disc}(Q)$, giving $M(F_S) \le_{\mathrm{tt}} S$ and $\mathrm{Refute}(T[F_S]) \equiv_{\mathrm{T}} S$ by Theorem 1(2).
     - $\mathrm{Refute}(T[F]) \in \Sigma^0_1$ for every computable ordered subfield $F \subseteq \mathbb{R}$ is explicitly justified (enumerating candidate sequences over $\mathcal{L}_{\mathrm{at}}(F, \bar{x})$ and checking each step via Tarski QE + computable field operations/order).
2. **Theorem 1(1)–(2) Exact Hypothesis Wording & Metadata (`PROOF.md` line 5; `TARGET.md` lines 12, 15) — VERIFIED CLEAN:**
   - `PROOF.md` line 5 and `TARGET.md` line 15 now state the exact hypotheses of Theorem 1(1)–(2) (no overclaim on arbitrary transcendental $F \subsetneq \mathbb{R}$).
   - `TARGET.md` line 12 cleanly records both PDF p. 42 `CC BY-ND 2.0` and the Episciences landing-page note `https://arxiv.org/licenses/assumed-1991-2003`. *(Factual note: `zbl:1127.03006` is not listed in `TARGET.md` `identifiers` — non-blocking.)*
3. **[`verify.py`](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py) Execution & Independent External AST Audit — VERIFIED PASS:**
   - Docstring item #6 removed; item #5 updated to 2 full rounds / 4 alternating half-steps.
   - New `banned_calls`, `attr:open`, and `open_calls == 1` guards verified.
   - Executed `.venv/bin/python -B -W error -u targets/avigad-lmcs2006-refute-no-case-splits/verify.py`: exit `0`, `0` `__pycache__`/`.pyc`, exact stdout matches `TARGET.md` and `PROOF.md`:
     ```text
     AST_SELF_AUDIT=PASS nodes=3729 imports=['ast', 'sys']
     COFINAL_6TYPE_OK wedge_checks=64 ray_checks=60
     MOBIUS_R1_WITNESS_OK N_tested=100 bound_checks=80
     THEOREM2_SQRT_D_OK d_count=6 irr_ratios=72 witness_checks=186
     IRRATIONAL_HALFPLANE_OK rat_normals_refuted=120
     ALL_CHECKS_PASSED
     ```
   - Independent external AST walk confirmed: `nodes=3729 imports=['ast', 'sys'] froms=[] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] consts=['int', 'str'] open_lines=[34] suspicious_calls=[]`.
4. **Minor Polish Notes & Hygiene — VERIFIED CLEAN:**
   - Verified all 4 newly added algebraic $\varepsilon$-monotonicity identities in Lemma 3($\Rightarrow$) (`PROOF.md` line 153), the Step 4(2) parameter-free RCF reduction for $F \subseteq \mathbb{A}$ (`PROOF.md` line 181), the Step 2/3 clarifications (`a = 1`, non-unit rescaling, nested $\div$ flattening), and the §4 exposition (`PROOF.md` lines 236–237).
   - Zero internal leaks across `TARGET.md` body, `PROOF.md`, and `verify.py`.
   - Balanced raw/stripped `$`/`$$`/backticks: `TARGET.md` raw `($$=2, $=172, `=54)` stripped `($$=2, $=172)`; `PROOF.md` raw `($$=28, $=1924, `=44)` stripped `($$=28, $=1924)`.

**Final Pass-2 Sign-Off Verdict:** **`PASS`**
