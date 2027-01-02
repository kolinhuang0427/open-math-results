# Blind Adversarial Audit (Pass-1): `barcelo-libkin-lmcs2016-oi-colored-grids`

**Verdict (Pass-1):** `PASS` (`blockers=0`, `nits=3`)

**Audited file SHAs:**
- [TARGET.md](TARGET.md): `c6a9eef736f96d0cde25de8bb6bf1108806ae51f6390283cd7af35780831623d` (`sha8=c6a9eef7`, `37` lines)
- [PROOF.md](PROOF.md): `136a12da6441c17b3c5b59b24726ed34ed51e83b9012f00b59dd84037b7cb88d` (`sha8=136a12da`, `162` lines)
- [verify.py](verify.py): `51a9df2e01b46eb015e7a8e1e096331401c08846b79d1fb9aac45821a29ad5b1` (`sha8=51a9df2e`, `581` lines, `4451` AST nodes)

---

## 1. Primary-Source Alignment & Prior-Work Check

- **Compiled VoR PDF verified directly:** Downloaded `https://lmcs.episciences.org/1632/pdf` (`17` pp., `247,016` bytes, SHA-256 `87868c0f4407111544b16284564749bff364095bb1989cdd76de976485ace98d`), exact match with [TARGET.md](TARGET.md) L10 and L22.
- **Authors, title, venue & license (VoR p. 1 & p. 17):** Pablo Barceló and Leonid Libkin (exact order), *"Order-Invariant Types and Their Applications"*, *Logical Methods in Computer Science* **12**(1:9), pp. `1–17`, submitted Aug. 8, 2015, published Mar. 31, 2016, `doi:10.2168/LMCS-12(1:9)2016`. Page 17 footer prints *"Creative Commons Attribution-NoDerivs License ... https://creativecommons.org/licenses/by-nd/2.0/"* (`CC BY-ND 2.0`), matching [TARGET.md](TARGET.md) L12.
- **Verbatim open problem & scope (VoR Section 5, pp. 14–15):**
  - Visually verified both quoted paragraphs on VoR pp. 14–15 against [TARGET.md](TARGET.md) L28–30 (noting minor Nit 1 below for `[Makowsky-apal]` vs. printed `[16]`, already disclosed on L32).
  - Scope is strictly and transparently **Question 2 only** (whether transductions/interpretations preserve $<$-invariant types, VoR p. 15 *Final remarks*); Question 1 (arbitrarily colored grids, VoR p. 14), unbounded-modulus $\mathrm{CMSO}$, and general Feferman–Vaught operations beyond $\sqcup, \times$ are explicitly left open ([TARGET.md](TARGET.md) L37, [PROOF.md](PROOF.md) Section 5).
  - Verified VoR definitions in Sections 2–3 (pp. 3–6: finite relational structures possibly with constants, quantifier rank, EF games, $(\mathcal{L}+\{<\})_{\mathrm{inv}}^{\mathcal{D}}$, $k$-flips, Lemma 3.1, Proposition 3.1, Example 1 counting quantifiers) and Section 5 (pp. 12–15: Theorem 5.1, Lemma 5.2, Corollary 5.3, Proposition 5.1 including the prose slip on p. 15 bullet 3).
- **Brief web check for prior resolution (2016–2026):** Web searches across 2016–2026 surface Barceló–Libkin (2016) and related order-invariance literature on grids/tame classes, with no published direct resolution of the Section 5 p. 15 type-preservation question under interpretations and transductions (full novelty review runs separately).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Preliminaries (Section 1, L13–27)
- Fixing finite relational vocabularies $\sigma, \tau$ (possibly with constants), finite structures, $\mathcal{L} \in \{\mathrm{FO}, \mathrm{MSO}, \mathrm{CMSO}_M\}$ (fixed modulus bound $M \ge 2$), and rank $k$ guarantees only finitely many inequivalent rank-$\le k$ formulas, so every rank-$k$ $<$-invariant type $\theta$ is definable by a single sentence $\varphi_\theta \in (\mathcal{L}+\{<\})_{\mathrm{inv}}^{\mathcal{D}}$ of quantifier rank $\le k$.
- The distinction between type preservation (Makowsky, *APAL* **126**(1–3):159–213, 2004) and collapse preservation (counterexample $(V, E, <) \mapsto (V, E)$) is exact and clarifying.

### 2.2 Theorem 1: Deterministic $d$-Dimensional $\mathrm{FO}$-Interpretations (Section 2, L29–73)
- **Lexicographic order `<^d` and canonical representatives `minrep`:** $<^d$ is quantifier-free (`qr = 0`) and linearly orders $\mathrm{dom}(\mathcal{A})^d$. $\mathrm{minrep}(\bar x)$ has rank $\le d + r$ and selects a unique representative from every $\varepsilon$-equivalence class in $\delta(\mathcal{A})$ (handling empty domains $\mathrm{dom}(\mathcal{A}) = \emptyset$ or $\delta(\mathcal{A}) = \emptyset$ cleanly when $\tau_{\mathrm{const}} = \emptyset$; when $\tau_{\mathrm{const}} \neq \emptyset$, every $\mathcal{B} \in \mathcal{D}'$ is nonempty). The optional $\varepsilon$-congruence wrapper for non-congruent $\rho_R, \rho_c$ adds $a_R d$ to $r$, matching L34.
- **Root constant elimination & quantifier rank bound:** Eliminating all $s = |\tau_{\mathrm{const}}|$ output constants once at the root keeps $\mathrm{qr}(\varphi_0) \le k$. Structural induction verifies $\mathrm{qr}(\mathcal{I}_0^*(\theta)) \le d(\mathrm{qr}(\theta) + 1) + r$ (base: $\le r \le d + r$; $\exists y\,\theta'$: $d + \max(d + r, d(\mathrm{qr}(\theta') + 1) + r) = d(\mathrm{qr}(\theta') + 2) + r$), and prefixing $s$ root tuples yields $\mathrm{qr}(\mathcal{I}^*(\varphi)) \le d(k + 1 + |\tau_{\mathrm{const}}|) + r = m$ (and without quotient, $\mathrm{minrep} = \delta$ of rank $r$ gives $m = d(k + |\tau_{\mathrm{const}}|) + r$, exact). Input constants in $\sigma_{\mathrm{const}}$ contribute rank $0$.
- **Semantic equivalence & $<$-invariance:** For any $\mathcal{A} \in \mathcal{D}$ and linear orders $<_1, <_2$, the isomorphism $\pi : \mathcal{I}(\mathcal{A}, <_1) \xrightarrow{\sim} \mathcal{I}(\mathcal{A}, <_2)$ pushes $<_{1,\mathcal{I}}$ forward to a linear order $\pi(<_{1,\mathcal{I}})$ on $\mathrm{dom}(\mathcal{I}(\mathcal{A}, <_2)) \in \mathcal{D}'$; isomorphism invariance of $\mathrm{FO}$ plus $<$-invariance of $\varphi$ over $\mathcal{D}'$ yields $\mathcal{I}^*(\varphi) \in (\mathrm{FO}+\{<\})_{\mathrm{inv}}^{\mathcal{D}}$ of rank $\le m$. Also verified the $k$-flip remark on L73. Airtight.

### 2.3 Theorem 2: Element-Parameterized $\mathrm{FO}$, $c$-Copying $\mathrm{MSO}$, and $\mathrm{CMSO}_M$ Transductions (Section 3, L77–128)
- **Part (1) (Element-parameterized $d$-dim $\mathrm{FO}$):** $\psi_\theta := \exists \bar a\,(\chi(\bar a) \wedge \mathcal{I}^*_{\bar a}(\varphi_\theta))$ has rank $\le p + \max(\mathrm{qr}(\chi), m) = m'$. Since $\chi(\mathcal{A}, <_1) = \chi(\mathcal{A}, <_2)$ as sets of $p$-tuples and each $\bar a \in \chi(\mathcal{A})$ has order-independent output isomorphism type in $\mathcal{D}'$, $\psi_\theta \in (\mathrm{FO}+\{<\})_{\mathrm{inv}}^{\mathcal{D}}$ and detects $\theta \in S^k_{(\mathrm{FO}+\{<\})_{\mathrm{inv}}^{\mathcal{D}'}}(\mathcal{T}(\mathcal{A}))$ (including when $\chi(\mathcal{A}) = \emptyset$ or $p = 0$). Airtight.
- **Part (2) ($c$-copying $\mathrm{MSO}$):** Verified $(x, i) <^c (y, j) \iff (x < y \text{ if } i \ge j, \text{ else } x \le y)$, $\mathrm{qr}(\mathrm{minrep}_i) \le r + 1$, bijection between subsets $Y$ of minimal representatives and guarded $c$-tuples $(Y_1, \dots, Y_c)$ (each guard of rank $\le r + 2$ in parallel), inductive bound $\mathrm{qr}(\mathcal{T}^*_\eta(\theta)) \le c \cdot \mathrm{qr}(\theta) + r + 2$ for $c \ge 1$ ($\exists y$: $1 + \max(r+1, ck'+r+2) = ck'+r+3 \le c(k'+1)+r+2$; $\exists Y$: $c + \max(r+2, ck'+r+2) = c(k'+1)+r+2$), $+|\tau_{\mathrm{const}}|$ for sequential root constant eliminators, and $+p$ for $\exists \bar W$. Airtight.
- **Part (3) (Bounded-modulus $\mathrm{CMSO}_M$):** Verified the remainder-partition rule for $\mathsf{Q}_q y\,\theta$ ($2 \le q \le M$) across $c$ disjoint copies and both directions of $\mathsf{Q}_q^{(s)} x\,\psi(x) \iff N_i \equiv s \pmod q$ for $0 \le s \le q - 1$ (since $N_i \ge 0$ and $1 \le s \le q - 1$ imply $N_i \equiv s \pmod q \implies N_i \ge s$). Verified $\mathsf{Q}_q^{(s)}$ adds $s + 1 \le M$ quantifiers, yielding $\mathrm{qr}(\mathcal{T}^*_\eta(\theta)) \le \max(c, M)\cdot \mathrm{qr}(\theta) + r + 2$, $m' = p + \max(\mathrm{qr}(\chi), \max(c, M)k + r + 2 + |\tau_{\mathrm{const}}|)$, and all moduli $\le M$. Airtight.

### 2.4 Proposition 3: Failure for Monadic-Parameterized $\mathrm{FO}$-Transductions (Section 4, L132–150)
- **Boolean-algebra characterization:** Verified that items (1)–(2) — reflexivity, transitivity, antisymmetry, unique minimum $v_0$, corrected atom definition excluding $v' = v_0, v' = v$ (fixing the genuine prose slip in VoR Proposition 5.1, p. 15), injectivity of $A(v)$ on $V \setminus \{v_0\}$ (with finiteness + partial order ensuring $A(v) \neq \emptyset$ for all $v \neq v_0$ while $A(v_0) = \emptyset$), binary union closure (giving surjectivity onto $2^A$), AND the order-reflection axiom $C(u, v) \leftrightarrow A(u) \subseteq A(v)$ (ruling out posets like $2^3 \setminus \{(3, 7)\}$) — characterize $(V, C) \cong (2^A, \subseteq)$ in fixed-rank $\mathrm{FO}$, and that $\varphi_{\mathrm{even}} \in (\mathrm{FO}+\{<\})_{\mathrm{inv}}^{\mathsf{Un}(\mathcal{C})}$ has fixed rank $k_0$.
- **Rank-doubling & EF threshold:** Relativizing to $V, E$, eliminating $\exists e \in E$ via $\exists e_l, e_r \in V$, and ordering $E$ lexicographically above $V$ translates any rank-$\le m$ sentence in $(\mathrm{FO}+\{<\})_{\mathrm{inv}}^{\mathcal{C}}$ to an $\mathrm{FO}(<)$ sentence over $(V, <)$ of rank $\le 2m$. For $n \ge m \ge 1$, $|V_2| = 2^{2n+1} > |V_1| = 2^{2n} \ge 2^{2m} > 2^{2m} - 1$ places both above the exact linear-order EF threshold $2^{2m} - 1$, giving identical rank-$m$ $<$-invariant types while $\varphi_{\mathrm{even}}$ is satisfiable in $\mathcal{T}(\mathcal{A}_1)$ and unsatisfiable in $\mathcal{T}(\mathcal{A}_2)$.
- **Ordinary-$\mathrm{FO}$ remark (L150):** Verified $2^n \ge 2^m \ge 2m$ for all $n \ge m \ge 1$, giving $(V_1, =) \equiv_{2m}^{\mathrm{FO}} (V_2, =)$ for $|V_1| = 2^n, |V_2| = 2^n + 1$, while finite-Boolean-algebra satisfiability separates $\mathcal{T}(\mathcal{A}_1)$ from $\mathcal{T}(\mathcal{A}_2)$. Airtight.

---

## 3. Verifier, `//` Exactness Audit, Determinism & Hygiene

- **Script metadata & AST purity ([verify.py](verify.py)):**
  - SHA-256: `51a9df2e01b46eb015e7a8e1e096331401c08846b79d1fb9aac45821a29ad5b1` (`sha8=51a9df2e`), `581` lines, `4451` AST nodes — exact match with [TARGET.md](TARGET.md) L37 and [PROOF.md](PROOF.md) L162.
  - Imports: `['ast', 'signal', 'sys']` only (zero `ImportFrom`, zero aliases). Zero `/`, `**`, `float`, `complex`, `pow`, `random`, `eval`, `exec`, `input`, `compile`, `__import__`, `sys.argv` (`bad=[]`). Hardened `ast_self_audit()` enforces all of these plus `open_calls == 1` (`__file__`), `floor_divs == 1`, and `signal.alarm(30)`.
- **Line-by-line inspection of the single `//` (`FloorDiv`) operator at L351:**
  - `L351` (`ef_linear_order` $\to$ `capped_reps(n, pts, cap)`): `out.append(lo + (ln // 2))` inside the `else` branch where `ln = hi - lo + 1 > 2 * cap + 1` (`cap = 1 << (rem - 1) >= 1`, so `ln >= 4`).
  - Since `ln >= 2 * cap + 2`, both `lo + (ln // 2) >= lo + cap + 1 > lo + cap` and `hi - (lo + (ln // 2)) >= cap + 1 > cap` hold strictly, selecting a valid interior gap representative at distance $> 2^{\mathrm{rem}-1}$ from both endpoints of `[lo, hi]`. Zero truncation bug. Independently cross-checked against an uncapped brute-force EF solver on `(1,2,1)`, `(0,1,1)`, `(2,3,2)`, `(3,4,2)`, `(4,8,3)`, `(6,7,3)`, `(7,8,3)`: 100% agreement.
- **Execution & determinism:** Ran `.venv/bin/python -u -B -W error targets/barcelo-libkin-lmcs2016-oi-colored-grids/verify.py` with `PYTHONHASHSEED=1` and `2`:
  - `RC=[0, 0]`, `DET=True`, empty stderr, `0.08–0.09`s per run, `NO_PYCACHE=OK`.
  - Stdout: `SUITE1_DDIM=PASS orders=4 reps=4 cong_inv=OK bad_varies=OK rank=OK`, `SUITE2_CCOPY=PASS lt_pairs=256 reps=4 cmso_tuples=2200 rank=OK`, `SUITE3_EF_UNC=PASS l4_ne3_l8=OK thr_r123=OK ba_ok=OK omit_refl_cex=OK`, `SUITE4_PRES=PASS interp_iso=OK m_formula=5`, `AST_AUDIT=PASS imports=ast,signal,sys nodes=4451 div=0 pow=0 float=0 cli=0`, `OVERALL=PASS`.
- **Hygiene & balance:** [PROOF.md](PROOF.md) (`36` display / `1156` inline) and [TARGET.md](TARGET.md) (`0` display / `18` inline) have balanced math delimiters, zero local URI links, zero local user paths, zero stray mention tokens, zero raw TeX/source/line references, zero sibling repo slugs, and `NO_PYCACHE=OK`.

---

## 4. Blockers & Non-Blocking Nits

### Blockers (`0`)
None.

### Minor Non-Blocking Nits (`3`)
1. **BibTeX citation key in [TARGET.md](TARGET.md) L30 verbatim block:** L30 prints `[Makowsky-apal]` (disclosed transparently on L32 as VoR ref. `[16]`, p. 16) rather than `[16]` as printed on VoR PDF p. 15; rendering `[16]` directly makes the excerpt 100% VoR-verbatim.
2. **Body status echo in [TARGET.md](TARGET.md) L35–37:** While YAML `status:` and `owner:` are mandatory repo metadata, the body heading `## Candidate Status` and bullet `` `status: candidate` `` duplicate candidate-stage metadata outside YAML.
3. **Rank alignment in [verify.py](verify.py) Suite 4 (L563–570):** `suite4_concrete_preservation` tests $L_8$ vs. $L_9$ at EF rank $3$ (`ef_linear_order(8, 9, 3)`) while checking the Theorem 1 rank formula $m = 5$ (threshold $2^5 - 1 = 31$), transparently noted in the inline comment on L563; purely illustrative and non-blocking.
