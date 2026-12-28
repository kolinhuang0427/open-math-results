# Blind Audit Report: `baaz-lmcs2012-skolemization-full-ginfty`

- **Auditor:** `@audit-1`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/baaz-lmcs2012-skolemization-full-ginfty/verify.py` (exit code `0`, `< 1s`)
- **Blind Audit Discipline:** Inspected ONLY the primary source (`tools/.arxiv_cache/eprint/1202.6352/BCF_lmcs2011.tex`, matching *LMCS* **8**(1:20), 2012), `TARGET.md`, `PROOF.md`, and `verify.py`. Did not inspect `notes/` prior to verdict.

---

## 1. Statement Fidelity Against Primary Source

Checked verbatim against M. Baaz, A. Ciabattoni, and C. G. Fermüller, *"Theorem Proving for Prenex Gödel Logic with $\triangle$: Checking Validity and Unsatisfiability"* (*LMCS* **8**(1:20), 2012, `doi:10.2168/LMCS-8(1:20)2012`, `arXiv:1202.6352v2`, `BCF_lmcs2011.tex`, `L160–320`, `L1390–1475`, `L1720–1825`):

- **Open problem match (§5 Conclusion, `L1805–1807`):** Exact verbatim match (*"Unfortunately, efficient proof search methods for unrestricted first-order $\mathbf{G}_\infty^\triangle$ seem, at least currently, to be out of reach. In particular, Skolemization for full $\mathbf{G}_\infty^\triangle$, even without $\triangle$, is an open problem."*).
- **Logic & order-clause semantics (`L170–310`, `L1390–1475`, `L1740–1760`):** Exact match for first-order $\mathbf{G}_\infty^\triangle$ and $\mathbf{G}_\infty$ over $[0, 1]$ with nonempty domain $D$, no equality predicate, function/constant symbols, $\neg A := A \to \bot$, $\mathrm{DTOE}$-models, order clauses without bare variable heads, and Theorem `th:MC` (completeness of $\mathrm{MC}^*(\mathcal{S} \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO})$ for arbitrary finite order-clause sets $\mathcal{S}$).
- **Scope fidelity:** Explicitly discloses that output clauses use $\le, <$ ($\triangle$-definable $\sqsubseteq, \prec$), fresh Tseitin predicates $p_B$, and fresh Skolem functions $f_{B,i}$ (analogous to *LMCS* 2012's prenex $\mathrm{SKO}_q$); does not claim $\triangle$-free pure-$\mathbf{G}_\infty$ output, predicate-free Skolemization, countermodel preservation, or de-Skolemization.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Section 3 — Translation $\mathrm{Sk}_{\mathrm{sat}}(\Phi)$, $\mathrm{Sk}_{\mathrm{sat}}^-(\Phi)$, $\mathrm{Sk}_{\mathrm{val}}(\Phi)$:**
   - Verified $\alpha$-conversion, canonical free-variable tuples $\bar{y}_B$, open-formula closure via $\exists \bar{w}\, \Phi$ (`1-SAT`) and $\forall \bar{w}\, \Phi$ (`VAL`), and clause sets for all 8 constructors (constants, atoms, $\land, \lor, \to, \triangle$, vacuous and non-vacuous $\exists / \forall$).
   - Verified `AQ(Φ)` includes every atomic (non-$\bot, \top$) and quantified occurrence (including $E = B$ with freshly renamed variables $\bar{z}_B$ disjoint from $\bar{y}_B \cup \{x\}$, necessary when $B$ has free variables), and $e_0 = \bot$ (for $\exists$) / $e_0 = \top$ (for $\forall$).
   - Verified size bounds: $M \le 1 + 3n + n(n+2) = O(n^2)$ clauses, every clause has length $\le 2$, total symbol size $O(n^3)$ (polynomial in $|\Phi|$), computable in polynomial time. Every literal head is a non-variable term ($\bot, \top, q(\bar{t}), p_B(\dots)$), matching the no-variable-chaining remark of *LMCS* 2012.

2. **Section 4 — Lemma 1 & Lemma 2 (Jump-Filling and Rational Embedding):**
   - **Lemma 1:** Verified exact equivalence for $\bot, \top, q(\bar{t}), \min, \max, \to, \triangle$ in any total order with minimum $0$ and maximum $1$.
   - **Lemma 2(1)–(3):** Verified disjointness and linear ordering of distinct jumps ($x_1 <_L x_2 \implies y_1 \le_L x_2$), countability of $Q^*$, density across all 5 cases, endpoint-freeness and nonemptiness of $Q^* \setminus \{0, 1\}$, Cantor isomorphism $\psi : (Q^*, <_{Q^*}) \xrightarrow{\sim} (\mathbb{Q} \cap [0, 1], <)$ with $\psi(0) = 0, \psi(1) = 1$, and preservation of $0, 1, \min, \max, \to, \triangle$.
   - **Lemma 2(4) (Preservation of $\sup_L$ and $\inf_L$ in $[0, 1]$):** Verified completely, including when $\sup_{[0,1]} \varphi(S)$ is irrational: density of $\mathbb{Q}$ in $\mathbb{R}$ gives $t \in \mathbb{Q} \cap (r, \varphi(u))$, surjectivity of $\psi$ gives $w = \psi^{-1}(t) \in Q^*$, and both cases $w \in L$ and $w \in I_{(x,y)}$ yield an upper bound in $L$ strictly below $u$ (contradicting $u = \sup_L S$). Dual proof for $\inf_L$ verified identically.

3. **Section 5 — Theorem 1 (1-Satisfiability), Theorem 2 (Validity), Corollary 3 ($\mathbf{G}_\infty$):**
   - **Theorem 1 `(i) => (ii)`:** Verified Tseitin valuation $v^+(p_B)(\bar{d}) = \|B\|_{\mathcal{I}[\bar{d}/\bar{y}_B]}$ and Skolem witnesses $v^+(f_{B,i})(\bar{d}, \bar{e})$ via the definition of $\sup$/$\inf$ in $[0, 1]$ (including $0$-ary Skolem constants when $|\bar{y}_B| = |\bar{z}_i| = 0$).
   - **Theorem 1 `(ii) => (iii)`:** Verified single-sorted dense total order $U = \{0, 1\} \sqcup (0, 1) \sqcup (D \times (\mathbb{Q} \cap (0, 1)))$ across all 5 density cases, surjection $\pi : U \to D$, term-evaluation commutation $\pi(t^{\mathcal{O}}(\bar{u})) = t^{\mathcal{I}^+}(\pi(\bar{u}))$ (valid because predicate symbols never occur inside domain function arguments), and satisfaction of all clauses of $\mathrm{Sk}_{\mathrm{sat}}(\Phi) \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO}$.
   - **Theorem 1 `(iii) => (i)`:** Verified classical downward Löwenheim–Skolem on the finite clause signature yielding a countable nonempty elementary substructure $\mathcal{M}'$, restriction to $L = \{0, 1\} \cup \{\hat{p}'_E(\bar{d}) \mid E \in \mathrm{AQ}(\Phi)\}$, value-conservativity of all Gödel propositional connectives ($\land, \lor, \to, \triangle$) keeping every subformula value inside $L$, absence of fallback to `else 0` on all queried atomic tuples (since $B \in \mathrm{AQ}(\Phi)$ forces $\hat{q}'(\bar{t}^{\mathcal{M}'}) = \hat{p}'_B(\bar{d}) \in L$), exact $\sup_L$ / $\inf_L$ characterization via the $\mathcal{E}_\exists$ / $\mathcal{E}_\forall$ Skolem clauses, and Lemma 2(4) lifting to a genuine countable $\mathbf{G}_\infty^\triangle$-model $\mathcal{I}'$ over $[0, 1]$ with $\|\Phi\|_{\mathcal{I}'} = \varphi(1) = 1$.
   - **Theorem 2:** Verified exact parallel cycle for $\{p_\Phi < \top\}$ giving $\hat{p}'_\Phi <' 1 \implies \|\Phi\|_{\mathcal{I}'} < 1$; verified exact crisp duality $\|\mathrm{Sk}_{\mathrm{val}}(\Phi)\|_{\mathcal{J}} = 1 \iff \|\Psi_{\mathrm{sat}}^-(\Phi)\|_{\mathcal{J}} = 0$ (using crispness $\{0, 1\}$, nonempty $D$, and pairwise disjoint $\bar{u}_1, \dots, \bar{u}_M$), proving $\mathrm{Sk}_{\mathrm{val}}(\Phi)$ is a valid $\Sigma_1$ ($\forall$-free) $\mathbf{G}_\infty^\triangle$-sentence iff $\Phi$ is valid iff $\{\} \in \mathrm{MC}^*(\mathrm{Sk}_{\mathrm{sat}}^-(\Phi) \cup \mathrm{EE}_f \cup \mathrm{EP} \cup \mathrm{DO})$.
   - **Corollary 3:** Immediate by conservativity of $\mathbf{G}_\infty^\triangle$ over $\mathbf{G}_\infty$.

---

## 3. Computational & Independent Adversarial Verification

1. **Executed `verify.py` verbatim:**
   ```bash
   .venv/bin/python -B -W error -u targets/baaz-lmcs2012-skolemization-full-ginfty/verify.py
   ```
   Exit code `0` (`< 1s`). Strict pure-integer AST self-audit passed (`AST_SELF_AUDIT=PASS nodes=20215`, `CHECK_1` through `CHECK_10=PASS`, `ALL_CHECKS_PASSED`).

2. **Independent adversarial checks (`@audit-1`):**
   - Verified Drinker's Paradox $\exists x (A(x) \to \forall y A(y))$ (valid on all finite domains, invalid on $D = \mathbb{N}$ via $A(n) = 1/(n+2)$): confirmed all emitted `sk_sat(..., mode="val")` clauses admit an exact symbolic $\mathbb{N}$-model (`drinker_N_model=OK`).
   - Verified nested non-prenex valid formula $\forall x (\exists y (A(y) \to B(x)) \to (\forall y A(y) \to B(x)))$ where the inner existential Skolem function $f_{\exists, B_1}(x, z)$ depends on the outer bound variable $x$: constructed a mechanical 14-step `chain_resolve` / `irreflexivity_resolve` refutation to `{}` directly from `sk_sat(..., mode="val")` output (`nested_freevar_skolem_refutation=OK`).

---

## 4. Minor Non-Blocking Notes

- In `PROOF.md` `L115` (`<= 3 crisp order literals`), every emitted clause in fact has length $\le 2$ (as stated in `L17` and `L117`). Non-blocking.

---

## 5. Final Verdict

**PASS** — `written proof, internally audited`. Every theorem, lemma, and scope boundary in `PROOF.md` is verified against the primary source (`arXiv:1202.6352v2` / *LMCS* 2012), mathematically sound, and corroborated by `verify.py` (exit `0`) plus independent adversarial checks. Ready for Gate 3 novelty check by `@watch-3`.
