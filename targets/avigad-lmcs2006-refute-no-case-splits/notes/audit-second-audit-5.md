# Second Blind Adversarial Pass-1 Pro Audit (`audit-5`) — `avigad-lmcs2006-refute-no-case-splits`

- **Verdict:** **`NEEDS_FIX`**
- **Target:** `targets/avigad-lmcs2006-refute-no-case-splits/`
- **Primary Source (VoR independently verified):** Jeremy Avigad and Harvey Friedman, *Combining Decision Procedures for the Reals*, *Logical Methods in Computer Science* **2**(4:4), 2006, pp. 1–42 (`doi:10.2168/LMCS-2(4:4)2006`, `arXiv:cs/0601134v4`, `lmcs:2240`; published 2006-10-18).
- **Blindness confirmation:** Read **ONLY** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md), [verify.py](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py), and the canonical *LMCS* VoR PDF (`https://lmcs.episciences.org/2240/pdf`). Did **not** read `AUDIT.md`, any file in `notes/`, or any prior/concurrent audit messages.

---

## 1. Executive Summary

The core mathematical resolution — **Theorem 1(1)–(2)** (Lemmas 1–3, exact 6-type polar-cone / cofinal-family reduction $\Phi_{\mathrm{dec}}(F, \Delta)$, Tarski quantifier elimination + Avigad–Friedman Theorem 7.5), **Theorem 2(1)–(2)** ($\Delta_{\sqrt{d}}$ iff $\sqrt{d} \in F$, $T[\mathbb{Q}] \neq T[\mathbb{A}]$), and the **Section 4** Type-1 irrational-half-plane example — is **mathematically sound and genuinely impressive**.

However, adversarial auditing uncovered **one genuine mathematical error in Theorem 2(3)** (overstating "$\Sigma^0_1$-complete" for *arbitrary* c.e. non-computable sets $S$, which is refuted by Theorem 1(2) itself + Friedberg–Muchnik incomplete c.e. degrees) and **one docstring-vs-implementation mismatch in `verify.py`** (item 6 advertised in the docstring is absent from the code), plus two minor proof-clarity polish items. Both blocking defects are trivial to fix cleanly, so the verdict is **`NEEDS_FIX`**.

---

## 2. Primary-Source & VoR Verification

- **VoR PDF downloaded (`https://lmcs.episciences.org/2240/pdf`):**
  - Exact size: `449,625` bytes (matches `TARGET.md` and `PROOF.md`).
  - Exact page count: `42` pages == `pp. 1–42` (matches).
  - Exact SHA-256: `e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318` (exact match).
  - License (PDF p. 42): `Creative Commons Attribution-NoDerivs License`, `http://creativecommons.org/licenses/by-nd/2.0/` (`CC BY-ND 2.0`, exact match).
- **Exact definitions verified against VoR:**
  - $T_{\mathrm{add}}[F]$, $T_{\mathrm{mult}}[F]$ (with $x \div 0 = 0$ on p. 8), $T_{\mathrm{comm}}[F]$, $T[F]$ (§4, pp. 8–9), Theorem 4.4 (p. 9–10): exact match.
  - Theorem 7.3 & Theorem 7.5 (§7, pp. 17–19): exact match. Notably, `PROOF.md` Theorem 1(2) improves upon a minor wording slip in Avigad–Friedman p. 17 ("real algebraic number") by stating *"elements of $\mathbb{R}$ that are real algebraic over $F$"* for arbitrary proper computable subfields $F \subsetneq \mathbb{R}$, and noting *"in particular, every sufficiently computable subfield $F \subseteq \mathbb{A}$"* where algebraic over $F$ coincides with algebraic over $\mathbb{Q}$.
  - Definition 12.1 (pp. 36–37) and §12 open question (p. 38): quoted verbatim in `TARGET.md`; `PROOF.md` accurately notes the original typo $m < n$ (intending $m \le n$) in bullet 3 on p. 37 and proves additive/multiplicative termination equivalence in Lemma 1.

---

## 3. Blocking Defects (`NEEDS_FIX`)

### Defect 1 (Mathematical Error): Theorem 2(3) Overclaims $\Sigma^0_1$-Completeness for *Any* C.E. Non-Computable $S$
- **Location:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md#L36-L37) (`Theorem 2(3)`), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md#L231-L238) (proof of part 3), and [TARGET.md](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/TARGET.md#L50).
- **Claimed statement:** *"For **any** computably enumerable non-computable set $S \subseteq \mathbb{N}$, the subfield $F_S := \mathbb{Q}(\{\sqrt{p_k} : k \in S\}) \subseteq \mathbb{A}$ ... admits a computable ordered-field presentation, yet deciding whether $T[F_S]$ refutes a finite set $\Delta$ without case splits is **$\Sigma^0_1$-complete** (undecidable)."*
- **Why it is false as stated:**
  1. The proof only gives a many-one reduction $k \in S \iff T[F_S]$ refutes $\Delta_{\sqrt{p_k}}$ without case splits (establishing $S \le_m \mathrm{Refute}(T[F_S])$) and observes $\mathrm{Refute}(T[F_S]) \in \Sigma^0_1$. That proves $\mathrm{Refute}(T[F_S])$ is **undecidable** for any c.e. non-computable $S$, **not** $\Sigma^0_1$-complete!
  2. In fact, $\mathrm{Refute}(T[F_S])$ is **provably NOT $\Sigma^0_1$-complete** whenever $S$ has strictly intermediate c.e. Turing degree $0 < \deg_T(S) < 0'$ (which exists by the Friedberg–Muchnik theorem): for any $\alpha \in \mathbb{A}$ with primitive minimal polynomial $P \in \mathbb{Z}[X]$ (leading coefficient $a_0$, discriminant $\Delta(P) \neq 0$), any odd prime $q \nmid 2 a_0 \Delta(P)$ is unramified in $\mathbb{Q}(\alpha)$ while ramifying in $\mathbb{Q}(\sqrt{q})$ and remaining unramified in $\mathbb{Q}(\{\sqrt{p} : p \neq q\})$; by Galois theory (inertia at $q$), $\alpha \in F_S \iff \alpha \in \mathbb{Q}(\{\sqrt{p_k} : k \in S,\; p_k \mid 2 a_0 \Delta(P)\})$. Thus the algebraic-membership oracle for $F_S$ is Turing reducible to $S$, so by **Theorem 1(2)** + **Theorem 2(1)**,
     $$\mathrm{Refute}(T[F_S]) \;\equiv_T\; S.$$
     Hence for an incomplete c.e. non-computable set $S$ ($\deg_T(S) < 0'$), $\mathrm{Refute}(T[F_S])$ has degree $< 0'$ and cannot be $\Sigma^0_1$-complete.
- **Required fix:** Split the two quantifiers cleanly in `PROOF.md` (Theorem 2(3) and its proof) and `TARGET.md`:
  - For **any** c.e. non-computable $S \subseteq \mathbb{N}$, $F_S$ is a computable ordered subfield of $\mathbb{A}$ for which refutation without case splits in $T[F_S]$ is **undecidable** (via $S \le_m \mathrm{Refute}(T[F_S])$; in fact $\equiv_T S$).
  - Taking $S$ to be **$\Sigma^0_1$-complete** (e.g., the halting set $K$), refutation without case splits in $T[F_S]$ is **$\Sigma^0_1$-complete**.

### Defect 2 (Verifier Docstring Mismatch): Missing Item 6 in `verify.py`
- **Location:** [verify.py](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py#L24-L25) vs. `main()` ([verify.py](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py#L467-L483)).
- **Issue:** Item `6` in the module docstring claims *"Exact verification of the p. 37 non-atomic separation example via the empty-cone K-witness"*, but no function verifying the p. 37 example exists or is called in `verify.py`.
- **Required fix:** Either implement the exact p. 37 witness check in `verify.py` (note: on Avigad & Friedman p. 37's $\Delta_{\mathrm{add}} = \{x+y \ge 2, w+z \ge 2\}$, $\Delta_{\mathrm{mult}} = \{u x^2 < u x, u y^2 < u y, u w^2 > u w, u z^2 > u z\}$, the exact pairwise cone on $(x, y)$ and $(w, z)$ is the open half-plane $x + y > 0$ / $w + z > 0$, i.e., Type 4 with $x + y > 0$ and $w + z > 0$, NOT the empty cone! Both $\Delta_{\mathrm{add}}$ and $\Delta_{\mathrm{mult}}$ are consistent with $x + y > 0 \land w + z > 0$ and entail no stronger 2-variable atomic formulas) — or remove the inaccurate item 6 from the docstring. Also recommended: add an `ast.Call` guard for `float`/`complex`/`pow`/`divmod`/`round` inside `ast_self_audit` (none are currently called, so this is a defensive hardening).

---

## 4. Detailed Adversarial Audit of Every Proof Step (Verified Sound)

1. **Lemma 1 (Fixed-Point Characterization, `PROOF.md` pp. 2–3):**
   - Verified $k = 0$ base case, compactness of first-order logic, parity-aligned prefix concatenation (padding with $x_1 \le 1 \cdot x_1$), and the 3-step explosion conversion from $T_{\mathrm{mult}}$-contradiction to $T_{\mathrm{add}}$-contradiction ($x_1 > 0$, pad, $x_1 < 0$, $\bot$). **Sound.**
2. **Lemma 2 (Homogeneous Reduction & 6-Type Polar-Cone Cofinality, `PROOF.md` pp. 3–5):**
   - Checked equivalence between $\mathcal{L}_{\mathrm{at}}(F, \bar{x})$ and $\mathcal{H}(F, k)$ under $x_0 = 1$, including same-variable comparisons $x_i \triangleleft a x_i$ and cross-pair consistency of single-variable inequalities like $x_1 \ge 0$ appearing on multiple pairs $(0, 1), (1, j)$ (automatically enforced by Conditions (4)–(5) of $\Phi_{\mathrm{dec}}$).
   - Verified compactness proof of polar-cone interior (Lemma 2(1)), exhaustiveness of the 6 closed convex cone types in $\mathbb{R}^2$, forced $z_0 = 0$ in Types 1–3, forced $\vec{n} \in S^1_K$ in Types 3–4, and all consistent boundary-flag combinations in Types 5 and 6 — including the special conjunct $(\vec{n}_1 + \vec{n}_2) \cdot \vec{v} > 0$ for Type 6 $(b_1, b_2) = (\mathrm{ge}, \mathrm{ge}), z_0 = 1$, and non-unit normals $\vec{n}_\ell = \sigma_\ell(1, -r_\ell)$ when $b_\ell = \mathrm{out\_irr}$. **Sound.**
3. **Lemma 3 (Master Equivalence with $\Phi_{\mathrm{dec}}(F, \Delta)$, `PROOF.md` pp. 5–7):**
   - Verified quantifier-free polynomial definability of $\mathrm{InK}_{\tau_{i, j}}(\bar{r}_{i, j}, \bar{a}_{i, j}; p, q, s)$ across all 6 types (using dot products and Cramer determinants, zero square roots or divisions).
   - Verified **($\Rightarrow$)** across all 6 possible types of $\mathcal{E}_{\mathrm{add}}$ and $\mathcal{E}_{\mathrm{mult}}$ (including independent Type-1 slopes $r^{\mathrm{add}}_{i, j}, r^{\mathrm{mult}}_{i, j} \in \mathbb{R} \setminus F$, density of $S^1_F$ forcing $C_1 = C_0$ and $z_0(\mathcal{E}) = z_0(\widehat{\mathcal{K}})$ in Types 5–6, and exclusion of irrational boundary rays via `irr`/`out_irr`).
   - Verified **($\Leftarrow$)** even when unconstrained real parameters $\bar{a} \in \mathbb{R}^{d_2}$ take irrational values (e.g., Type 3 or Type 4 with $\vec{n} \notin S^1_F$): intersecting $\widehat{\mathcal{K}}$ with $\mathcal{H}(F, k)$ only drops irrational inequalities, weakening $\widehat{\mathcal{K}}$ to $\mathcal{K}^\sharp \subseteq \widehat{\mathcal{K}}$, which preserves satisfiability in Conditions (2)–(5) (exact analogue of Avigad–Friedman Lemma 7.1), while no $(p, q) \in F^2 \setminus \{(0, 0)\}$ can ever satisfy $p r + q = 0$ for $r \in \mathbb{R} \setminus F$.
   - *Non-blocking polish note 1:* Explicitly note $\varepsilon$-monotonicity ($\widehat{\mathcal{K}}[\varepsilon'] \implies \widehat{\mathcal{K}}[\varepsilon]$ for $0 < \varepsilon' \le \varepsilon < 1$, which holds identically for all 6 types by positive linear combinations) to make the finite-entailment closure of $\mathcal{E}_{\mathrm{add}}$ and $\mathcal{E}_{\mathrm{mult}}$ completely explicit.
   - *Non-blocking polish note 2:* Note explicitly that nested $\div$-subterms in $\Delta_{\mathrm{mult}}$ are flattened via fresh existentially quantified variables before applying $(v = 0 \land w = 0) \lor (v \neq 0 \land vw = u)$. (Negative and zero variables are already handled cleanly with no $\bar{x} > 0$ restriction.) **Sound.**
4. **Step 4 (Theorem 1(1) and Theorem 1(2), `PROOF.md` p. 7):**
   - Theorem 1(1): Verified $\mathrm{RCF}$ elementary-substructure transfer $F \preceq \mathbb{R}$ on fixed-length syntactic refutation templates $\exists \bar{a}\; \Psi_{n, \mathrm{tmpl}}(\bar{c}, \bar{a})$, reducing to $\Phi_{\mathrm{dec}}(\mathbb{R}, \Delta)$ ($d_1 = 0$) and deciding via Tarski QE + computable ordered field $F$. **Sound.**
   - Theorem 1(2): Verified that $\psi_\tau(\bar{r}, \bar{a}; \bar{y})$ is strictly parameter-free first-order $\mathrm{RCF}$, Tarski QE eliminates $\exists \bar{a} \in \mathbb{R}^{d_2}$ (and inner quantifiers) to parameter-free semialgebraic $E_\tau(\bar{r}, \bar{y})$, and Avigad–Friedman Theorem 7.5 eliminates $\exists \bar{r} \in (\mathbb{R} \setminus F)^{d_1}$ (strictly complement-restricted — **zero** existential quantifiers over $F$, completely avoiding Hilbert's 10th!) into $D(\bar{c})$ and $g(\bar{c}) \notin F$ where each $g(\bar{c})$ is explicitly real algebraic over $\mathbb{Q}(\bar{c}) \subseteq F$. Also cross-checked consistency on $F = \mathbb{A}$ where both Theorem 1(1) and Theorem 1(2) apply and agree identically. **Sound.**
5. **Theorem 2(1)–(2) ($\Delta_{\sqrt{d}}$) and Computable Presentation of $F_S$ (`PROOF.md` pp. 7–8):**
   - Verified all 12 pairwise ratios outside $\{x_0, u, v\}$ have nonzero $\sqrt{d}$-coefficient over any $F$ with $\sqrt{d} \notin F$ (even for non-squarefree non-square $d$ like $d = 8, 12$!), and verified $P_{\mathrm{add}}(\delta)$ and $P_{\mathrm{mult}}(\delta)$ satisfy (K1)–(K5).
   - Verified Besicovitch linear independence and computability of $+, -, \times, {}^{-1}, <$ on canonical codes for $F_S$ (for any infinite c.e. $S$). **Sound** (aside from Defect 1's $\Sigma^0_1$-completeness overstatement).
6. **Section 4 (Type-1 Irrational Half-Plane Example, `PROOF.md` pp. 8–9):**
   - Independently verified across all $\binom{12}{2} = 66$ variable pairs that the 11-variable system genuinely has a consistent closed fixed point over $\mathbb{Q}$ (including derived rational consequences $v = -x$, $u' = -u$, $t + t' \ge 0$, $y + y' \ge 0$, $s > |x|$, $\sqrt{2} s > |u|$, $y < 3s$, $y' < 3s$) while maintaining $\mathcal{K}_{x, y} = \mathcal{K}_{x, y'} = \emptyset$ (Type 1 with $\mathrm{exc}_{\mathrm{mult}} = 1$, slopes $\pm\sqrt{2}$). **Sound.**

---

## 5. Computational Verification

### 5.1 Existing `verify.py`
Command:
```sh
.venv/bin/python -B -W error -u targets/avigad-lmcs2006-refute-no-case-splits/verify.py
```
Exit code `0`, `0` `__pycache__`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3607 imports=['ast', 'sys']
COFINAL_6TYPE_OK wedge_checks=64 ray_checks=60
MOBIUS_R1_WITNESS_OK N_tested=100 bound_checks=80
THEOREM2_SQRT_D_OK d_count=6 irr_ratios=72 witness_checks=186
IRRATIONAL_HALFPLANE_OK rat_normals_refuted=120
ALL_CHECKS_PASSED
```
*(All implemented checks pass cleanly; see Defect 2 regarding unimplemented docstring item 6.)*

### 5.2 Independent Zero-Shared-Code Clean-Room Verification
A standalone clean-room script using `fractions.Fraction` (zero shared code with `verify.py`, deleted after run) independently verified:
1. All `13` consistent Type-6 `(b1, b2, z0)` cases and all `10` consistent Type-5 `(bp, bm, z0)` cases with non-unit normals — checking origin inclusion/exclusion, explicit boundary non-entailment counter-vectors, and $\varepsilon$-monotonicity ($\varepsilon' = 1/50 \Rightarrow \varepsilon = 1/10$ across the $[-4..4]^2$ grid);
2. Full `66`-pair / `6,336`-inequality consistency of Section 4's 11-variable irrational-half-plane system over $\mathbb{Q}(\sqrt{2})$ (`ASYM=0` between additive and multiplicative witness families);
3. Extended Theorem 2 verification across `12` non-square integers $d \in \{2..15\}$ (including non-squarefree $d = 8, 12$) and `3` squares $d \in \{4, 9, 16\}$.

Verbatim stdout (exit code `0`):
```text
CLEANROOM_AUDIT_OK | LEMMA2_T6=13 LEMMA2_T5=10 | SEC4_66PAIRS_INEQ=6336 ASYM=0 | THM2_NONSQ=12 THM2_SQ=3
```


---

## 6. Pass-2 Delta Sign-Off (`audit-5`, `2026-12-27`)

- **Pass-2 Verdict:** **`PASS`**
- **Reviewed revision:** `updated: "2026-12-27T01:13:54Z"` — strictly blind to `AUDIT.md` and all other files in `notes/`; re-read only updated [TARGET.md](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/avigad-lmcs2006-refute-no-case-splits/verify.py).

### Delta Verification Checklist

1. **Theorem 2(3) — Kummer/Discriminant Proof of $\mathrm{Refute}(T[F_S]) \equiv_{\mathrm{T}} S$ & $\Sigma^0_1$ Enumeration (`FIXED — SOUND, ZERO GAPS`):**
   - Statement cleanly split across `TARGET.md` and `PROOF.md`: **undecidable** (indeed $\mathrm{Refute}(T[F_S]) \equiv_{\mathrm{T}} S$) for any c.e. non-computable $S$, and **$\Sigma^0_1$-complete** when $S$ is $\Sigma^0_1$-complete (explicitly noting Friedberg–Muchnik incomplete c.e. $S <_{\mathrm{T}} 0'$).
   - Verified every step of the new proof:
     - For $\alpha \in \mathbb{A}$ with irreducible primitive minimal polynomial $P(x) = a_n x^n + \dots + a_0 \in \mathbb{Z}[x]$ ($a_n > 0$), $Q(x) = a_n^{n-1} P(x/a_n) \in \mathbb{Z}[x]$ is monic irreducible of degree $n$ with root $\beta = a_n \alpha \in \mathcal{O}_E$ ($E = \mathbb{Q}(\alpha) = \mathbb{Q}(\beta)$) and $\operatorname{disc}(Q) \neq 0$ (including $n = 1$, where $\operatorname{disc}(Q) = 1$, $T(\alpha) = \emptyset$, and $\alpha \in \mathbb{Q} \subseteq F_S$).
     - Since $p_k > 0$ forces $F_S \subseteq \mathbb{R}$ ($-1 \notin (F_S^\times)^2$), Kummer duality for exponent $2$ gives $E = \mathbb{Q}(\sqrt{m_1}, \dots, \sqrt{m_r})$ for positive squarefree $m_j$ whose prime factors all lie in $\{p_k : k \in S\}$.
     - Every prime $p_k \mid m_j$ (including $p_k = 2$, where $m_j \equiv 2 \pmod 4 \implies d_{\mathbb{Q}(\sqrt{m_j})} = 4m_j$) divides $d_{\mathbb{Q}(\sqrt{m_j})} \mid d_E \mid \operatorname{disc}(Q) = [\mathcal{O}_E : \mathbb{Z}[\beta]]^2 d_E$, while any extra primes dividing $a_n$ or $[\mathcal{O}_E : \mathbb{Z}[\beta]]$ are harmless because $T(\alpha) \cap S \subseteq S$. Hence $\alpha \in F_S \iff \alpha \in \mathbb{Q}(\{\sqrt{p_k} : k \in T(\alpha) \cap S\})$, yielding a truth-table reduction of the algebraic-membership oracle for $F_S$ to $S$ and (via Theorem 1(2), which explicitly covers parameter-free $\mathrm{RCF}$ definitions for $F_S \subseteq \mathbb{A}$) $\mathrm{Refute}(T[F_S]) \le_{\mathrm{T}} S$.
     - Independently cross-checked on `12` algebraic numbers (including `5/7`, $\sqrt{2}/3$, $1/\sqrt{3}$, $(1+\sqrt{21})/2$, $\sqrt{6}$, $\sqrt{2}+\sqrt{3}$, $(\sqrt{2}+3\sqrt{7})/14$, $\sqrt{2}+\sqrt{3}+\sqrt{5}$): all `12/12` passed.
     - Verified $\mathrm{Refute}(T[F]) \in \Sigma^0_1$ for every computable ordered subfield $F \subseteq \mathbb{R}$ via computable enumeration of finite Definition 12.1 sequences and Tarski QE (after flattening $\div$) evaluated using $F$'s computable field operations and ordering.
2. **Theorem 1(1)–(2) Exact Wording & License Note (`FIXED`; 1 non-blocking bibliographic note):**
   - `TARGET.md` (`problem_type`, Resolution Summary, Scope and Non-Claims) and `PROOF.md` (Verdict, Theorem 1(1)–(2), Step 4) consistently use the exact hypotheses (computable real closed $F \subseteq \mathbb{R}$; proper computable ordered subfield $F \subsetneq \mathbb{R}$ with algebraic-over-$F$ membership oracle), with no unqualified `"every sufficiently computable"`.
   - `TARGET.md` `license` field explicitly documents both PDF p. 42 `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`) and the Episciences landing page's `https://arxiv.org/licenses/assumed-1991-2003`.
   - *Non-blocking note:* `zbl:1127.03006` is **not** present in `TARGET.md` (`identifiers: ["doi:10.2168/LMCS-2(4:4)2006", "arXiv:cs/0601134v4", "lmcs:2240"]`) or `PROOF.md` (optional secondary index; all canonical VoR identifiers are present and verified).
3. **`verify.py` (`FIXED — VERIFIED`):**
   - Docstring item #6 removed cleanly; §4 comment updated to `2` full rounds (`4` alternating half-steps).
   - `ast_self_audit` hardened with `banned_calls = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}`, `attr:open` rejection, and `assert open_calls == 1`.
   - Executed `.venv/bin/python -B -W error -u targets/avigad-lmcs2006-refute-no-case-splits/verify.py`: exit `0`, `0` `__pycache__`, `nodes=3729`, `imports=['ast', 'sys']`, pure integer `Add`/`Sub`/`Mult` only (`augops={}`, `bad_calls=[]`), verbatim stdout matches both `TARGET.md` and `PROOF.md` byte-for-byte:
     ```text
     AST_SELF_AUDIT=PASS nodes=3729 imports=['ast', 'sys']
     COFINAL_6TYPE_OK wedge_checks=64 ray_checks=60
     MOBIUS_R1_WITNESS_OK N_tested=100 bound_checks=80
     THEOREM2_SQRT_D_OK d_count=6 irr_ratios=72 witness_checks=186
     IRRATIONAL_HALFPLANE_OK rat_normals_refuted=120
     ALL_CHECKS_PASSED
     ```
4. **Polish Items & Hygiene (`FIXED — VERIFIED`):**
   - Verified all minor polish updates in `PROOF.md`: trivial `a = 1` formulas ($x_i \triangleleft x_i$) in Step 2; positive rescaling of non-unit normals in Types 5–6 in Step 3; nested `÷` flattening in Condition (3); algebraically verified $\varepsilon$-monotonicity identities in Lemma 3; $\bar{x} \in \mathbb{R}^{k+1}$ in Conditions (2)–(5); $F \subseteq \mathbb{A}$ parameter-free $\mathrm{RCF}$-definition remark in Step 4(2); and §4 `v = -x` transfer ($2$ full rounds / $4$ alternating half-steps).
   - Delimiters balanced (raw and stripped): `TARGET.md` (`$$=2`, `$=172`, `fences=4`, `bt=42`), `PROOF.md` (`$$=28`, `$=1924`, `fences=4`, `bt=32`); zero internal leaks (`0` `__pycache__`).
