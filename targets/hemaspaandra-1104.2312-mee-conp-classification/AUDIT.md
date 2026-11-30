# Adversarial Audit Report — `targets/hemaspaandra-1104.2312-mee-conp-classification/`

- **Auditor:** `audit-1`
- **Verdict:** **PASS**
- **Target:** Edith Hemaspaandra & Henning Schnoor, *"Minimization for Generalized Boolean Formulas"*, `arXiv:1104.2312v1` (`minimization_TR.tex` §4, L740; *IJCAI 2011*, Vol. 1, §6, pp. 566–571, `DOI:10.5591/978-1-57735-516-8/IJCAI11-102`).
- **Audited Artifacts:**
  - `targets/hemaspaandra-1104.2312-mee-conp-classification/TARGET.md`
  - `targets/hemaspaandra-1104.2312-mee-conp-classification/PROOF.md`
  - `targets/hemaspaandra-1104.2312-mee-conp-classification/verify.py`
  - `targets/hemaspaandra-1104.2312-mee-conp-classification/notes/check-check-1.md`
  - `targets/hemaspaandra-1104.2312-mee-conp-classification/notes/novelty-gate2-watch-6.md`
  - Primary source: `tools/.arxiv_cache/eprint/1104.2312.src` (`minimization_TR.tex`).

---

## 1. Primary-Source & Definition Fidelity

Directly verified against `tools/.arxiv_cache/eprint/1104.2312.src` (`minimization_TR.tex`):
- **Open question quote (`PROOF.md` L13–15):** Matches `minimization_TR.tex` §4 L740 word-for-word (*IJCAI 2011* pp. 566–571, `DOI:10.5591/978-1-57735-516-8/IJCAI11-102`).
- **Definitions & citations (`PROOF.md` L6–12):**
  - $\mathrm{MEE}(\Gamma)$ asks for a $\Gamma$-formula $\psi \equiv \varphi$ with at most $K$ clauses (`minimization_TR.tex` L350–354).
  - Variable identification inside $\Gamma$-clauses is explicitly permitted (`L389, L565, L703`).
  - Theorem counters in `minimization_TR.tex` (`L99–104`, unnumbered `definition`) confirm exact labels: `Proposition 3.1` (`L358–360`, $\mathrm{MEE}(\Gamma) \equiv_m^{\log} \mathrm{MEE}(\overline{\Gamma})$) and `Example 3.3(1)` (`L395–400`, every disjunction of $n$ literals on $n$ distinct variables is irreducible).
  - `minimization_TR.tex` L624–644 confirms $\overline{\mathrm{SAT}(\Gamma)} \le_m^p \mathrm{MEE}(\Gamma)$ (so $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$ is already $\mathrm{coNP}$-hard) and $\mathrm{MEE}(\Gamma^+)$ is $\mathrm{coNP}$-hard for non-Schaefer $\Gamma$ where $\Gamma^+ = \Gamma \cup \{x, \bar{x}\}$.
- **Related-literature citations (`PROOF.md` L39):** Reijo Jaakkola (`arXiv:2610.34516v1`, Oct 2026, *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions"*) independently verified as genuine and accurately distinguished (unrestricted full-basis propositional formulas, not constant-width finite constraint languages $\Gamma$). Scope remark accurately notes that non-clausal non-Schaefer $\Gamma$ and restricted Post bases $B$ remain open facets of the full classification.

---

## 2. Step-by-Step Mathematical Audit

1. **Lemma 1 ($\Sigma_2^p$ membership & clausal-to-DNF lower-bound transfer, `L45–56`):** **SOUND.**
   - Part 1: Canonical fresh-variable pool of size $r_{\max} K$ cleanly bounds witness bit-length for $K < |\varphi|$ (including $K = 0$), and equivalence checking on $\mathrm{VAR}(\varphi) \cup \mathrm{VAR}(\psi)$ is in $\mathrm{coNP}$.
   - Part 2: Restricting any equivalent $\Gamma$-formula $\psi$ to $W = \mathrm{VAR}(\psi) \setminus V = \mathbf{0}$ preserves equivalence on $V$. Because $\varphi$ is satisfiable, no clause simplifies to $\bot$; tautological clauses drop cleanly, and De Morgan negation yields an unrestricted DNF $D' \equiv D$ on $V$ with at most $s$ terms (handling the edge case $D' = \bot$ if $\varphi \equiv \top$).
2. **Lemma 2 (Essential Implicant Criterion, `L58–65`):** **SOUND.** Standard single-flip argument holds for arbitrary-width implicants (including width $0$).
3. **Lemma 3 (Guard-Chain Preprocessing $\Phi \mapsto \Phi'$, `L77–110`):** **SOUND.**
   - Every clause $C_r$ ($0 \le r < M = 1 + 4m$) contains three distinct variables even when input terms of $\Phi$ have repeated or contradictory literals.
   - Both ($\Leftarrow$) and ($\Rightarrow$) verified line-by-line (forcing $\beta_1 = \beta_2 = 1$ via $y_0 = x = x' = x'' = \mathbf{1}$, forcing $\beta_3 = 1$ via $y_0 = x = x' = x'' = \mathbf{0}$, and falsifying all $C_{j,1..4}$ for each falsified $j$ via $(1,1,1)/(0,1,1)/(0,0,1)$).
4. **Section 4.2 & Lemma 4 (Negated-$z$ Dual-Rail Encoding & $\Gamma_3^{\min}$-Realizability, `L114–163`):** **SOUND.**
   - Variable count $2 + 2P + q + 1 + 3m + 3M = 2p + q + 15m + 12$, clause count $5P + 4M = 5p + 16m + 19$, and target $K = 4P + 4M = 4p + 16m + 16$ all check out exactly.
   - Every row of the `L150–159` De Morgan table verified: every term of $D$ and $T^* = t_1 t_2$ negates to a single clause in $\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$ (using variable identification for width-2 terms $A_i, B_i, T^*$).
   - Every term of $D$ contains a positive literal, so $D(\mathbf{0}) = 0$ and $\varphi(\mathbf{0}) = 1$ (always satisfiable, feeding Lemma 1(2)). Logspace computability and linear clause/variable size verified.
5. **Section 5 & Lemmas 5–6 (Clause-Silencing, Essential Core Terms, Choice Points, `L166–251`):** **SOUND.**
   - Clause-silencing triples $(1,0,0), (0,1,1), (0,1,0)$ verified for all $a \in \{1,2,3\}$: all four $Q_{r',1..4}$ vanish at $p$ and under any flip in $F$ disjoint from $\{w_{r'}, u_{r'}, s_{r'}, \mathrm{var}(L_{r',a})\}$.
   - **Lemma 5 (`L178–232`):** All $3P + 4M$ core cubes in $\mathcal{E}$ are pairwise distinct width-$3$ cubes. Case 1 ($E_{i,1}, E_{i,0}, N_i$, using $\beta_1 \ne \beta_2$ to silence $C_0$) and all four inner target rows plus Subcases 2a–2e (including Subcase 2e's separate handling of $Q_{r,1}$ via $e(\ell_{j,3}) = 0$ and $Q_{r,2..4}$ via $y_0 = 1$) verified line-by-line with zero variable-flip collisions.
   - **Lemma 6 (`L234–250`):** $q_i$ satisfies $A_i = 1$, falsifies every $T \in \mathcal{E}$, falsifies $D$ under $t_1 \mapsto 0$ and under $(z_{i,0}, z_{i,1}) \mapsto (0,0)$, forcing $P$ pairwise distinct choice terms $R_i$ disjoint from $\{\widetilde{T} : T \in \mathcal{E}\}$, each containing $t_1$ and at least one of $z_{i,0}, z_{i,1}$.
6. **Section 6 (Lemma 7 & Theorem 1 / Corollaries 1–2, `L254–308`):** **SOUND.**
   - **Completeness (Lemma 7(1)):** $D_{\mathrm{YES}}$ has size $K$, uses only terms of $D$ (hence $\Gamma_3^{\min}$-realizable), and covers every omitted $z_{i, \gamma_i} t_1$ across $t_2 = 0$ and $t_2 = 1$.
   - **Soundness (Lemma 7(2)):** Any unrestricted DNF $D' \equiv D$ on $V$ has $|D'| \ge K$. When $|D'| = K$, extracting $\gamma_i$ from $R_i$ and applying the clause-silencing rule simultaneously to all $r \in \{0,\dots,M-1\}$ (whose $(w_r, u_r, s_r)$ are pairwise disjoint) yields a contradiction if $\Phi'(\gamma, v, y_0, x, x', x'') = 0$. Lemma 3 recovers $\forall v\, \Phi(\alpha, v) = 1$.
   - **Exact NO size (Lemma 7(3)):** $D_{\mathrm{NO}}$ has size $K + 1$, covers all omitted $z_{i,0} t_1$, and $T^* = t_1 t_2 \implies A_1 \lor B_1 \lor N_1 \implies D$.
   - **Theorem 1 & Corollaries 1–2:** Duality (`Proposition 3.1`) preserves clausal structure and linear-size logspace reductions; single-clause expressibility preserves clause count; Corollary 1's variable-identification formulas for $k \ge 3$ ($R_{2,k-2}, R_{1,k-1}, R_{0,k}$) hold for all $k \ge 3$; Corollary 2's $0$-validity and irreducibility of $\Gamma_3^{\min}$ hold.

---

## 3. Independent Computational Verification

- Directly ran `.venv/bin/python -u targets/hemaspaandra-1104.2312-mee-conp-classification/verify.py`: exited `0`, printed `PASS`.
- AST purity check on `verify.py`: `floats: []`, `float_calls: []`, `divs: []` (strictly zero-float exact integer/SAT arithmetic). Verified Section 7 dimensions match `verify.py` (`8` crafted cases, `50` deterministic random cases; `NO_m1`: $N=30, K=36$, exact min $= 37$; `YES_m2_rep`/`NO_m2_rep`: $N=45, K=52$, exact min $= 52/53$).
- Directly ran `.venv/bin/python -u targets/hemaspaandra-1104.2312-mee-conp-classification/notes/indep_check_check-1.py`: exited `0`, printed `INDEP CHECK PASS`.
- Executed an independent from-scratch adversarial Python verification script (without importing `verify.py`) testing Lemma 3 exhaustively over all $(\alpha, \beta) \in \{0,1\}^{p+3}$ and testing Lemma 4, Lemma 5 (all $3P + 4M$ private points and all $3$ flips per point), and Lemma 6 across 6 adversarial edge instances (pure contradictory terms, repeated literals, all-$\alpha$, all-$v$, mixed repeated/contradictory terms): **PASS**.

---

## 4. Non-Blocking Editorial Notes (For Optional Clerk Polish)

1. **`TARGET.md` L14:** Says `Section 6` when citing `minimization_TR.tex` L740 (whereas `TARGET.md` L2 and `PROOF.md` L13 accurately note `minimization_TR.tex §4 L740` and `IJCAI 2011 §6`). `TARGET.md` L30–35 also retains the pre-proof triage footer.
2. **`PROOF.md` L37:** Phrases Corollary 2 as *"even without unit literals or constants"*. While $\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$ contains no unary relations (so it is not $\Gamma^+$ and cannot express the positive unit literal $x$ or constants due to $0$-validity), note for precision that variable identification does allow $R_{0,3}(x,x,x) \equiv \bar{x}$.
3. **`PROOF.md` L298 (Lemma 7(3)):** Leaves the 1-line check $T^* = t_1 t_2 \implies D$ implicit (immediate via $t_1 t_2 \implies A_1 \lor B_1 \lor N_1 \implies D$).
