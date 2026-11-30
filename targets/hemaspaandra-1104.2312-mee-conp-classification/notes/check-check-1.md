# Independent Verification Report — `targets/hemaspaandra-1104.2312-mee-conp-classification/`

- **Checker:** `check-1`
- **Verdict:** **PASS**
- **Primary Source:** `tools/.arxiv_cache/eprint/1104.2312.src` (`minimization_TR.tex`, Edith Hemaspaandra and Henning Schnoor, *"Minimization for Generalized Boolean Formulas"*, `arXiv:1104.2312v1`, April 12, 2011 / *IJCAI 2011*, pp. 566–571, `DOI:10.5591/978-1-57735-516-8/IJCAI11-102`: §3 L350–407, L683–735; §4 *Conclusion and Open Questions* L736–742)
- **Gate 2 Status:** PASS (`notes/novelty-gate2-watch-6.md`, `#1137` by `watch-6`)

---

## 1. Statement Faithfulness Check

Verified `TARGET.md` and `PROOF.md` against `minimization_TR.tex` (`arXiv:1104.2312v1`):
- `PROOF.md` L15 and `TARGET.md` L16 quote `minimization_TR.tex` L740 (*"Open questions include the exact classification of the $\mathrm{coNP}$-hard cases..."*) verbatim.
- `PROOF.md` L6–12 accurately matches `minimization_TR.tex` §3 L350–360 (`\Gamma`-clause allowing variable identification, `\Gamma`-formula, `MEE(\Gamma)`, Proposition 3.1 duality `\mathrm{MEE}(\Gamma) \equiv_m^{\log} \mathrm{MEE}(\overline{\Gamma})`, and Example 3.3(1) irreducibility of literal disjunctions).
- Minor non-blocking editorial note on `TARGET.md`: L14 labels line 740 as `"Section 6"` from the *IJCAI 2011* numbering (while `TARGET.md` L2 and `PROOF.md` L13 explicitly distinguish `minimization_TR.tex` §4 vs *IJCAI 2011* §6), and `TARGET.md` L30–35 still retains the earlier triage summary block alongside the updated `status: candidate` frontmatter.

---

## 2. Independent Mathematical Audit of `PROOF.md`

- **Theorem 1, Corollary 1, Corollary 2 (`PROOF.md` L21–40):**
  - Variable-identification reduction in Corollary 1 (`R_{2,k-2}`, `R_{1,k-1}`, `R_{0,k}`) single-clause expresses $\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$ for every fixed $k \ge 3$ (and with variable repetition in $\Gamma_{k\text{-}\mathrm{CNF}}$, term-count minimization of $k$-DNFs on satisfiable $\varphi$ matches $\Gamma_{k\text{-}\mathrm{CNF}}$ clause minimization directly).
  - $\Gamma_3^{\min}$ is $0$-valid (trivial $\mathrm{SAT} \in \mathrm{P}$) and irreducible (`minimization_TR.tex` Ex. 3.3(1)).
- **Lemma 1 & Lemma 2 (`PROOF.md` L45–65):**
  - $\mathrm{MEE}(\Gamma) \in \Sigma_2^p$ via canonical fresh-variable pool renaming (`K < |\varphi|`); for clausal $\Gamma$ and satisfiable $\varphi$, setting $W = 0$ eliminates any fresh variables cleanly without changing $\varphi$ or producing $\bot$, yielding an unrestricted DNF $D' \equiv D$ over $V$ with $\le s$ terms.
  - Essential Implicant Criterion (`Lemma 2`) forces every implicant $T'$ of $D$ covering a sensitive point $p$ to contain all literals of $T$ ($T' \implies T$).
- **Lemma 3 & Lemma 4 (`PROOF.md` L89–163):**
  - Guard-chain preprocessing $\Phi \mapsto \Phi'$ (`M = 1 + 4m`, $P = p + 3$) preserves `3-DNF-QSAT_2` validity and guarantees $3$ strictly distinct variables in every preprocessed term $C_r$ even if input terms of $\Phi$ repeat or contradict literals.
  - Negated-$z$ dual-rail encoding into $D = D_0 \lor D_{\Phi'}$ ($5P + 4M$ terms) negates term-by-term strictly into $\Gamma_3^{\min}$-clauses (including $A_i, B_i, T^*$ via $R_{0,3}$ variable repetition), satisfies $\varphi(\mathbf{0}) = 1$ ($0$-valid), and runs in $O(\log(p+q+m))$ space.
- **Lemma 5, Lemma 6, Lemma 7, & Theorem 1 (`PROOF.md` L168–308):**
  - Clause-silencing $(w_{r'}, u_{r'}, s_{r'})$ falsifies all four $Q_{r',1..4}$ at $p$ and all single flips in $F$ whenever $\mathrm{var}(L_{r',a}) \notin F$.
  - Case-by-case check of all $3P + 4M$ essential core terms (`E_{i,1}, E_{i,0}, N_i` and `Q_{r,1..4}` across `C_0` and `C_{j,1..4}`) confirms $p(T)$ satisfies Lemma 2 and all $3P + 4M$ core terms must appear distinctly in any equivalent unrestricted DNF $D'$ (note in Subcase 2e L230, `C_{j,1}` is also silenced by `\bar{y}_0 = 0` with `y_0 \notin F`).
  - Choice points $q_1, \dots, q_P$ (`Lemma 6`) cannot be covered by any core term in $\mathcal{E}$ or jointly across $i \neq i'$, forcing $P$ additional distinct terms $R_i$ containing $t_1$ and at least one of $z_{i,0}, z_{i,1}$.
  - Threshold $K = 4P + 4M$ vs $K + 1$ (`Lemma 7`): YES $\implies$ $K$-clause $\psi_{\mathrm{YES}} \equiv \varphi$; conversely, any size-$K$ unrestricted DNF $D' \equiv D$ induces $\gamma \in \{0,1\}^P$ with $R_i \implies z_{i,1-\gamma_i}$, and testing $\sigma$ at $t_1 = t_2 = 1$, $z = z(\gamma)$ with all clauses silenced contradicts $D'(\sigma) = 1$ unless $\Phi'(\gamma, \dots) \equiv 1$; NO $\implies$ exact min $K+1$ via $T^* = t_1 t_2$.

---

## 3. Independent Exact Verification & Target Verifier Output

1. **Independent check (`targets/hemaspaandra-1104.2312-mee-conp-classification/notes/indep_check_check-1.py`):**
   - Independently verified irreducibility of $\{R_{2,1}, R_{1,2}, R_{0,3}, R_{3,0}\}$; implemented the Step 1/Step 2 reduction from `PROOF.md` without reading `verify.py`; checked `Lemma 3` exhaustively across all $2^P \times 2^{q+1+3m}$ assignments, `Lemma 4` $\Gamma_3^{\min}$ realizability and $0$-validity, `Lemma 6` choice-point flip sensitivity, and exact `Glucose3` equivalence of $\varphi$ vs all $2^P$ size-$K$ candidates and size-$(K+1)$ $\psi_{\mathrm{NO}}$ across YES, NO, and repeated/contradictory-literal instances.
   - Output (`exit 0`, zero floats):
     ```text
     [indep] Irreducibility of {R_{2,1}, R_{1,2}, R_{0,3}, R_{3,0}} passed
     [indep] Reduction, Lemmas 3-7, and Glucose3 exact K vs K+1 threshold passed
     PASS
     ```

2. **Target verifier (`targets/hemaspaandra-1104.2312-mee-conp-classification/verify.py`):**
   - AST check confirmed `0` float literals (only `Name(id='float', ctx=Load())` inside L595's AST self-audit `isinstance(n.value, float)`), `0` `float()` calls, and `0` true divisions (`/`).
   - Output (`exit 0`):
     ```text
     PASS
     ```
