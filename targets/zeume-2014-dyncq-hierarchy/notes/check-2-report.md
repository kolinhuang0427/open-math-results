# Independent Verification Report (`check-2`): `zeume-2014-dyncq-hierarchy`

**Verdict:** **PASS** (0 blocking defects; 2 minor non-blocking notes)
**Verifier:** `check-2` (Flash)
**Date:** 2026-12-20

## 1. Primary Source & Statement Fidelity

- **Source inspected directly:** `tools/.arxiv_cache/eprint/1704.01286.src` (extracted `all-in-one.tex`, Zeume–Schwentick, *"Dynamic Conjunctive Queries"*, *JCSS* **88**:3–26, 2017 / `ICDT 2014` §6 p. 49).
- **Verbatim checks:**
  - `all-in-one.tex` §4 (`\section{$\Delta$-semantics}`), L1831–1838 (`def:updateprog`): exact match to `PROOF.md` §2.3 (global unsatisfiability of $\varphi^{R^+}_\delta \land \varphi^{R^-}_\delta$, update $R' = (R \cup R^+) \setminus R^-$).
  - `all-in-one.tex` §4, L1866 (`Theorem \ref{theorem:dynefoandddynefoequivalence}` = Theorem 4.2), L1908 (`Lemma \ref{lemma:deltanegationfree}` = Lemma 4.5), L1929 (`Lemma \ref{lemma:qfotodeltaqfo}` = Lemma 4.6), L1967 (`Lemma \ref{lemma:deltaefotoefo}` = Lemma 4.7): all theorem/lemma numbers match `PROOF.md`.
  - `all-in-one.tex` §4, **L1927** (exact verbatim match to `PROOF.md` L8): *"The only-if-direction of Theorem 4.2 can be generalized to arbitrary quantifier prefixes. It is open whether the if-direction generalizes as well."*
  - `all-in-one.tex` §7, **L2205–2210** (exact verbatim match to `PROOF.md` L11 and `TARGET.md` L37–41): *"Furthermore, the equivalence of $\exists^*\mathrm{FO}$ with absolute and $\Delta$-semantics does not immediately translate to fragments of $\mathrm{FO}$ with alternating quantifiers (although one of the direction does, see Lemma 4.6)."*
- **`CHARTER.md` L15 compliance:** **YES.** Completely and unconditionally settles the standalone alternating-quantifier $\Delta$-semantics open problem explicitly posed at `all-in-one.tex` L1927 and restated at L2210 (and strengthens it to $\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO} = \mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \Delta\text{-}\mathrm{Dyn}\overline{\mathcal{Q}}\text{-}\mathrm{FO} = \mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO}) = \Delta\text{-}\mathrm{Dyn}\mathrm{BC}(\mathcal{Q}\text{-}\mathrm{FO})$ for every finite prefix $\mathcal{Q} \in \{\exists, \forall\}^*$, plus all $\Sigma_i, \Pi_i$, arbitrary/FO/perm-invariant/empty-DB initializations, and negation-free $\Delta\text{-}\mathrm{Dyn}\mathcal{Q}\text{-}\mathrm{FO}^+$). The separate `DynCQ`/`DynCQ¬`/`DynFO` and `Dyn\Sigma_i` strictness questions in L2208–2210 are explicitly excluded.

## 2. Independent Zero-Float Verification

- **Script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_zeume14.py` (636 lines, written independently from `PROOF.md` before reading the target's `verify.py`).
- **Command:** `.venv/bin/python -B -W error -u .../check2_zeume14.py` — **exit `0`**.
- **External AST audit:** `bad = []` (zero `float`, zero `ast.Div`, zero `ast.Pow`, zero `pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).
- **Results:** `[PASS] All Zeume-14 independent suites: 4-stage round-trip (11 steps), 0-ary+overlapping Delta, Lemma 3 global unsat`:
  - Compiled the exact §7 worked $\Delta\text{-}\mathrm{Dyn}\Sigma_2$ program (augmented with `0`-ary input `Z` and `0`-ary aux `B`) through the full 4-stage round-trip $\Delta\text{-}\mathrm{Dyn}\Sigma_2 \xrightarrow{\text{Cor. 1}} \mathrm{Dyn}\Sigma_2 \xrightarrow{\text{Lem. 3}} \Delta\text{-}\mathrm{Dyn}\Sigma_2 \xrightarrow{\text{Prop. 1}} \Delta\text{-}\mathrm{Dyn}\Sigma_2^+ \xrightarrow{\text{Thm. 1}} \mathrm{Dyn}\Sigma_2$, confirming exact prefix `('ex','all')`, strictly negation-free AST in Stage 3, global/reachable disjointness `T^+ \cap T^- = \emptyset, T^+ \cap T = \emptyset, T^- \subseteq T`, and identical query output across all 5 programs on `|D|=1, 2`.
  - Verified `0`-ary query `Q = B` and overlapping `R^+ \cap R^- \neq \emptyset` under Theorem 1.
  - Verified Lemma 3 global unsatisfiability of `\varphi^+ \land \varphi^-` over all `2`-element test structures.
- **Line-by-line analytic audit of `PROOF.md`:**
  - Lemma 1 (padding + QF side-formula pulling on nonempty `D`): exact.
  - §3.1 `\theta^{in}_{\delta_0, I}` (`k >= 1`, `k = 0`, `ins`/`del`/other, no `\top`/`\bot`): exact.
  - Lemma 2 (simultaneous QF substitution, constants, capture-freedom, `k = 0`, repeated variables, prefix preservation): exact.
  - Theorem 1 (multi-component squirrel compilation, `\tau_{in}=\emptyset`, propositional constants via `v=v` or `0`-ary `J`, disjoint `\vec{u}_0,\vec{u}_1,\vec{x},\vec{y}`, invariant `(I1)/(I2)`, induction on `t`, arity bound `+\max ar(I)`): exact.
  - Corollary 1 (`\Delta`-to-absolute, compact dual-squirrel, alternative `(R \setminus R^-) \cup R^+` semantics): exact.
  - Corollary 2 (dual-prefix equivalence via De Morgan + Theorem 1): exact.
  - Lemma 3 (Stage 1 atomic query update + Stage 2 even/odd alternating buffers with `0`-ary `Odd`, global unsatisfiability via Lemma 1(2) on nonempty `D`, reachable `T^+ \cap T = \emptyset` and `T^- \subseteq T`): exact.
  - Theorem 2 (closed inclusion cycle for `\mathcal{Q}` and finite-max block-length padding for `\Sigma_i, \Pi_i, \mathrm{BC}(\Sigma_i)`): exact.
  - Proposition 1 (`F_0, Neq, \widehat{S}`, exact set identity `D^k \setminus ((R \cup R^+) \setminus R^-) = ((D^k \setminus R) \cup R^-) \setminus R^+`, NNF negation elimination, reachable-state disjointness caveat): exact.
  - Proposition 2 (FO-definable parameter/order-free initialization preserving all 4 init classes): exact.
  - Section 7 worked example (L342–367): all formulas verified exact.

## 3. Author `verify.py` & AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/zeume-2014-dyncq-hierarchy/verify.py` — **exit `0`** (`3.95s` noted; clean synchronous pass).
- **Output:** all 7 suites passed (`1,386` exact dynamic state/invariant/symmetry checks, `0` errors), incl. `DynBC(Q-FO)` for `EA, AE, EAE`, `Q=()`, purely `0`-ary schema, `DynPi_2 -> DynSigma_2`, 4-stage round-trip + global unsat, overlapping `R^+ \cap R^-` + alt semantics + `S_3` perm-invariance, and ZS Lemma 4.7 `EA -> EAEA` negative control.
- **External AST audit:** `lines = 1830`, `bad = [('import', 14, 'random'), ...]` (9 references to `random.Random(20142017)` / `rng.randrange(2)` only; zero floats, zero `ast.Div`, zero `ast.Pow`, zero `pow`).

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L376 (Section 8, Remark 3): cites `"[ZS17, Lemma 3.6]"` for disjunction elimination — in `all-in-one.tex` (shared `[theorem]` counter), `lemma:negationfree` is **Lemma 3.6** (L1461) and `lemma:disjunctionfree` is **Lemma 3.8** (L1506).
2. `TARGET.md` currently holds the pre-proof screening draft centered on `DynCQ`/`DynCQ¬`/`DynFO` (and does not quote `all-in-one.tex` L1927 verbatim); on promotion, update `TARGET.md` to highlight the exact alternating-quantifier $\Delta$-semantics settlement (L1927 & L2210) and keep `DynCQ`/`DynCQ¬`/`DynFO` and `Dyn\Sigma_i` strictness explicitly marked open.
