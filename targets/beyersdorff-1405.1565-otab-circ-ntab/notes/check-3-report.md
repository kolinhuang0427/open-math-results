# Independent Verification Report (`check-3`)

- **Target:** `targets/beyersdorff-1405.1565-otab-circ-ntab`
- **Checker:** `check-3` (Flash)
- **Date (UTC):** `2026-12-19T18:37Z`
- **Verdict:** **PASS** (core proofs, statements, exact computations, and zero-float audit all verified; 3 minor non-fatal wording/exponent slips noted below for cleanup during audit/edit).

---

## 1. Primary-Source Statement & Rule Verification

Checked verbatim against:
1. `tools/.arxiv_cache/eprint/1405.1565.src` (`circumscription-OTAB-final-version.tex`, extracted to scratch), specifically L71–98, L268–328 (`fig_contype`, rules (A)–(B), closure rules 1–3, ignorable types 1–2), L746–766 (Lemma `thm_incon`, Theorem `thm:sep-TAB-MLK`), and L775–778 (Section 5 Conclusion).
2. `ECCC TR14-014` / *IJCAR 2014* LNCS 8562 pp. 403–417 (`circumscription-CIRC-final-version.pdf`, 16 pp., downloaded from `https://eprints.whiterose.ac.uk/80489/1/circumscription-CIRC-final-version.pdf`), specifically p. 4 (minimal entailment & simulations), pp. 6–8 (Definition 4, Fig. 3 rules `(C1)`–`(C4)`, Lemma 5, Theorem 6), and pp. 13–14 (Section 6, Fig. 6 rules `(N1)`–`(N2)`, closure rules 1–3, Theorems 17–19).

### Exact-Statement Checks (`CHARTER.md` L15)
- **Quote match (`1405.1565.src` L777–778):** `TARGET.md` L28–29 matches the primary LaTeX source verbatim.
- **Open Problem 1 (`OTAB ≤ CIRC` / `OTAB ≤_p CIRC`):** Completely settled in the negative (`OTAB ≰ CIRC`). Minimal entailment $\Gamma_n \vdash_M \Delta_n$ matches $\emptyset; \Gamma_n \vdash_{P_n; \emptyset} \Delta_n$ with $P_n = \mathrm{VAR}(\Gamma_n \cup \Delta_n)$ per `TR14-014` p. 4 and Lemma 5. Combined with `CIRC ≰ OTAB` (noted in `1405.1565v1` L778 via $H_n$ / `thm:sep-TAB-MLK`), `OTAB` and `CIRC` are exponentially incomparable under both $\le$ and $\le_p$.
- **Open Problem 2 (`OTAB` vs `NTAB`):** Partially settled (`NTAB ≰ OTAB` via $H_n \vdash_M \bot$). Both `TARGET.md` L33 and `PROOF.md` L19 explicitly state that the converse direction (`OTAB ≤ NTAB` restricted to clausal $\Gamma$) is left open.
- **`OTAB` rules (`1405.1565.src` L272–325):**
  - `T(A ∨ B)` is $\beta$: `TA | TB` (L291).
  - `T(A ∧ B)` is $\alpha$: `TA, TB` (L276).
  - `F(A ∧ B)` is $\beta$: `FA | FB` (L294).
  - `F(A → B)` is $\alpha$: `F¬A, FB` (L281).
  - Completed: all unmarked formulae are literals (L309).
  - `TF`-closed: `TA` and `FA` on branch (L315).
  - Ignorable type-1: completed branch containing `F¬a` for an atom `a` with `Ta` absent (L321).
  - All match `PROOF.md` Claim 1.2 exactly.
- **`CIRC` rules (`TR14-014` pp. 6–7, Fig. 3, Def. 4, Lemma 5):**
  - `(C1)`: `Γ, ¬P ⊬ q` $\Rightarrow$ `q, Σ; Γ ⊢_{P; ∅} Δ` (`q` atomic, `q ∉ P`).
  - `(C2)`: `Σ, Γ ⊢ Δ` $\Rightarrow$ `Σ; Γ ⊢_{P; R} Δ`.
  - `(C3)`: `q, Σ; Γ ⊢_{P; R} Δ` and `Σ; Γ, ¬q ⊢_{P; R} Δ` $\Rightarrow$ `Σ; Γ ⊢_{P,q; R} Δ` (`q` atomic, `q ∉ P ∪ R`).
  - `(C4)`: conclusion always has `q ∈ R`, so `R ≠ ∅`.
  - Since $\Gamma_n = \{D_1\}$ contains no negated atoms $\neg x$, $\Gamma_n$ and $\neg P^-$ are syntactically disjoint for every $P^- \subseteq P_n$, so Lemma 5 uniquely determines $(P^+, P^-, P^0)$.
  - `LK` and `AC` only derive classical sequents/antisequents, and `CIRC` has no circumscriptive axioms, so every involved circumscriptive sequent is an intermediate line per Def. 4.
  - Note on DAG vs tree proofs: in any `(C3)` step on $x$, every circumscriptive premise of the left child carries $x \in P^+$ while every circumscriptive premise of the right child carries $x \in P^-$ (since `(C3)` never removes atoms from $P^+$ or $P^-$ and `Lemma 5` enforces $P^+ \cap P^- = \emptyset$). Hence no two sibling sub-proofs can ever share an intermediate line; the minimum number of distinct intermediate lines in a DAG-like `CIRC` proof equals the minimum tree-like `CIRC` count!
- **`NTAB` rules (`TR14-014` pp. 13–14, Fig. 6):**
  - Initial branch for clausal $\Gamma$ and $\phi = \bot$: clauses of $\Gamma \cup \mathrm{CNF}(\neg \bot) = \Gamma$ (confirmed explicitly in `TR14-014` Theorem 19 p. 14).
  - `(N2)` with $k = 0$ negative literals is valid (used identically in `TR14-014` Theorem 19 on the positive clauses $\bigvee_{j \in [n]} x_{i,j}$ of $PHP_n^{n+1}$).
  - `(N1)` and classical closure rule 1 match `PROOF.md` Section 2 exactly.
  - For $H_n \vdash_M \bot$ in `OTAB`: `F(⊥)` has no expansion rule in `fig_contype`, cannot trigger `F`-closure (no `F(¬⊥)`), and cannot trigger `TF`-closure (no `T(⊥)` since $\bot$ never appears in $H_n$ or rule outputs). By `1405.1565.src` Lemma `thm_incon`, every completed branch is `T`-closed, eliminating type-1 and type-2 ignorable branches. Hence every `OTAB`-tableau for $H_n \vdash_M \bot$ reduces to a classical analytic tableau for $H_n$, which has $\ge n!$ branches by D'Agostino (1992, Prop. 1) as applied in `thm:sep-TAB-MLK`.

---

## 2. Independent Zero-Float Verification Script

Wrote a completely independent script at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_verify.py` (without reading or copying `targets/beyersdorff-1405.1565-otab-circ-ntab/verify.py`).

### Raw Output (`check3_verify.py`)
```
=== 1. Claim 1.1: Minimal models & validity of Gamma_n |-_M Delta_n ===
  n=1: |min models|=1, all satisfy Delta_n (classical fails=False)
  n=2: |min models|=2, all satisfy Delta_n (classical fails=True)
  n=3: |min models|=3, all satisfy Delta_n (classical fails=True)
  n=4: |min models|=4, all satisfy Delta_n (classical fails=True)
  n=5: |min models|=5, all satisfy Delta_n (classical fails=True)
  n=6: |min models|=6, all satisfy Delta_n (classical fails=True)

=== 2. Claim 1.2: Exact OTAB tableau T_n construction & token counts ===
  n=1: nodes=10 (=8n^2+2n), leaves=2 (=2n^2), tok_single=24, tok_dup=136
  n=2: nodes=36 (=8n^2+2n), leaves=8 (=2n^2), tok_single=108, tok_dup=1249
  n=3: nodes=78 (=8n^2+2n), leaves=18 (=2n^2), tok_single=272, tok_dup=4720
  n=4: nodes=136 (=8n^2+2n), leaves=32 (=2n^2), tok_single=540, tok_dup=12701
  n=5: nodes=210 (=8n^2+2n), leaves=50 (=2n^2), tok_single=936, tok_dup=28112
  n=6: nodes=300 (=8n^2+2n), leaves=72 (=2n^2), tok_single=1484, tok_dup=54641
  n=7: nodes=406 (=8n^2+2n), leaves=98 (=2n^2), tok_single=2208, tok_dup=96744
  n=8: nodes=528 (=8n^2+2n), leaves=128 (=2n^2), tok_single=3132, tok_dup=159645

=== 3. Claim 1.3: Exhaustive partition verification & CIRC line counts ===
  [CIRC n=1] checked 0 (*,k>=2) states; min_tree=1, min_dag=1, canon_dag=1, lower_bound=1
  [CIRC n=2] checked 1 (*,k>=2) states; min_tree=19, min_dag=19, canon_dag=19, lower_bound=2
  [CIRC n=3] checked 22 (*,k>=2) states; min_tree=47, canon_dag=69, lower_bound=4
  [CIRC n=4] checked 323 (*,k>=2) states; min_tree=97, canon_dag=207, lower_bound=8

=== 4. Theorem 2: Exact NTAB proof of H_n |-_M bot ===
  n=1: N2=1, N1=1, closed_leaves=2, n!=1
  n=2: N2=3, N1=3, closed_leaves=4, n!=2
  n=3: N2=7, N1=7, closed_leaves=8, n!=6
  n=4: N2=15, N1=15, closed_leaves=16, n!=24
  n=5: N2=31, N1=31, closed_leaves=32, n!=120
  n=6: N2=63, N1=63, closed_leaves=64, n!=720
  n=7: N2=127, N1=127, closed_leaves=128, n!=5040
  n=8: N2=255, N1=255, closed_leaves=256, n!=40320

=== 5. Sanity check exact analytic tableau minimum for H_1, H_2 ===
  H_1: min analytic tableau leaves = 1 >= 1! = 1
  H_2: min analytic tableau leaves = 6 >= 2! = 2

ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).
```

### Author `verify.py` & Zero-Float AST Audit
- `python3 targets/beyersdorff-1405.1565-otab-circ-ntab/verify.py` exited `0` with `PASS`, matching our independent counts (`1, 19, 47, 97` for `CIRC`, `8n^2+2n` nodes and `2n^2` leaves for `OTAB`).
- Python AST audit (`ast.Constant(float)`, `ast.Div`, `float`/`complex` names):
  - `check3_verify.py`: `AST_BAD= []`
  - `targets/beyersdorff-1405.1565-otab-circ-ntab/verify.py`: `AST_BAD= []`

---

## 3. Minor Non-Fatal Slips Noted (Do Not Affect Any Theorem)

1. **`PROOF.md` L8 (Theorem 1 summary bit-size exponents):** States *"bit-size $O(n^2 \log n)$ storing one signed formula per node, and $O(n^3 \log n)$ even if every node stores its entire branch"*. Actual token counts (`tok_single = 24, 108, 272, 540, 936, 1484, 2208, 3132` for `n=1..8`, exact 3rd difference `24`) scale as $\Theta(n^3)$ tokens, i.e., **$\Theta(n^3 \log n)$ bits** storing one signed formula per node (which matches `PROOF.md` L54 accurately), and **$\Theta(n^4 \log n)$ bits** if every node duplicates its entire branch (`tok_dup = 136..159645`). ($O(n^2 \log n)$ bits holds only with DAG/subformula-ID sharing.) Still polynomial in $n$.
2. **`PROOF.md` L38 (Claim 1.2 Phase 1):** Writes *"marked compound disjunctions $T(D_1), \dots, T(D_i)$"*; for $i = n$, $D_n = p_n \land q_n$ is a conjunction and remains unmarked after Phase 1, so this should read $T(D_1), \dots, T(D_{\min(i, n-1)})$.
3. **`PROOF.md` L99 (misplaced parenthetical):** Writes *"*(Remark on the proof of `NTAB ≰ OTAB` below: Claim 1.3 also checks the exact minimum number of distinct intermediate lines in `CIRC` for $n=1,2,3,4$ as $1, 19, 47, 97 \ge 1, 2, 4, 8$ in `verify.py`.)*"*. The parenthetical belongs to Claim 1.3 (and the 1-sentence justification that `min_dag == min_tree` because sibling `(C3)` sub-proofs have disjoint $P^+/P^-$ constraints on the split variable can be noted explicitly).

*(Note: `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.)*
