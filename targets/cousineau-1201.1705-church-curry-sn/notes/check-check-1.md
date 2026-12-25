# Gate 1 Independent Verification: `cousineau-1201.1705-church-curry-sn`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero blocking defects; 1 minor wording nit in Lemma 2 proof)
- **Date:** 2026-12-23
- **Primary Source:** `arXiv:1201.1705` (`scratch/src_1201.1705/{crcalac,mdm,intro}.tex`), D. Cousineau, *On completeness of reducibility candidates as a semantics of strong normalization*, *LMCS* 8(1:3):1–25, 2012 (`doi:10.2168/LMCS-8(1:3)2012`).

## 1. File & Hygiene Checks
- `targets/cousineau-1201.1705-church-curry-sn/TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*1201.1705*`.

## 2. Verbatim Primary Source Alignment
Verified against extracted LaTeX sources:
- Conjecture (`crcalac.tex:370–379`): *"We also conjecture that strong normalization in Church style and in Curry style are equivalent, in which case, the criterion provided in this paper would also be complete for strong normalization in minimal deduction à la Church."* Also reiterated at `mdm.tex:541` for confusing theories.
- Signature & congruence (`mdm.tex:46–102`): non-empty predicate symbols (`P, Q, R, S`), constants (`0, 1`), congruence closed under `=>` and `forall x.` modulo alpha-conversion. Note `Substitutivity` (`mdm.tex:100`) is commented out in the paper, yet `T_2` is substitutive anyway.
- Typing rules (`mdm.tex:245–305`, Fig. `f:Typing`) & `beta`-reduction (`mdm.tex:369–371`): exact match, including context sharing/contraction (`alpha:P |- alpha alpha : Q`), matching the paper's own example at `mdm.tex:472–477`.
- Confusion definition (`mdm.tex:500–505`): `T_2` satisfies `P => Q == forall y. S(y)` by `(r4)`, so it is genuinely confusing.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
- **Lemma 1 (Termination, Confluence, Substitutivity, Inversion):**
  - Weight `w(A) = (#_forall(A), |A|)` strictly drops on `(r1): (0,2)>(0,1)`, `(r2): (0,2)>(0,1)`, `(r3): (1,5)>(0,1)`, `(r4): (1,3)>(0,3)`, and is strictly monotone in `=>` and `forall` contexts.
  - All four rules are closed and left-linear with distinct root shapes and no proper subformula matching any LHS (bound variables `x, y` cannot match `0, 1`). Zero critical pairs; Newman's lemma gives unique normal forms mod alpha.
  - Closedness gives substitutivity under capture-avoiding `(t/x)`.
  - Structural inversion (part 4) holds cleanly: no root rule for `=>`; only `(r3)` outputs `P` from a `forall`-headed formula and only `(r4)` outputs `P => Q` from a `forall`-headed formula; otherwise alpha-equivalence gives `(z/y)nf(A_0) =_alpha nf(A)` (with `z not in FV(nf(A_0))` if `y != z`), so `(u/y)A_0 == (u/z)A` for all `u`. Sound.
- **Section 2 (Curry non-SN):** Every step (1)–(7) matches Fig. `f:Typing` exactly; `Omega = (lambda a. aa)(lambda a. aa)` is well-typed of type `Q` in the empty context and reduces `Omega ->_beta Omega` in one step. Sound.
- **Section 3.1–3.2 (Product encoding, `Gamma_0`, `tau`, Lemma 2):**
  - `A x B = forall Z. ((A -> B -> Z) -> Z)`, `pi_1/pi_2` reduce in 4 beta steps each.
  - `W, U, V` and `Gamma_0 = {c : W -> (U -> o), d : forall X. forall Z. ((X -> Z) -> W)}` are closed pure System F types (no rewrite rules; Girard's SN holds for open terms in `Gamma_0, tau(Gamma)`).
  - `tau` maps `R(0)->P` to `U = tau_R(0)`, `S(1)->P` to `U = tau_S(1)`, `forall x.(R(x)=>Q)` to `U = tau(P)`, and `forall y.S(y)` to `V = tau(P=>Q)` (handled by the `nf(B)=P=>Q` branch using `c` and `pi_2`). Alpha-invariance holds.
  - **Lemma 2 (`sigma_{x|->t}(tau(A)) =_alpha tau((t/x)A)`):** Sound. *(Minor non-blocking wording nit at `COUNTEREXAMPLE.md:94`: `(r4)` has RHS `P=>Q`, which contains `Q` on the right, so stating "no RHS has root `S` or `R`, and the only rule with root `=>` has RHS `P=>Q != R(y)=>Q`" is tighter than "never introduces `R(y)` or `S(y)` unless already present in `A_1`".)*
- **Section 3.3 & Lemma 3 (Translation, Substitution, Strict Simulation):**
  - All 5 rules type-check in `Gamma_0, tau(Gamma)` with matching `tau(C)`. Note `x not in FV(Gamma)` guarantees `X_x^R, X_x^S not in FTV(tau(Gamma))` (free occurrences of `x` inside `D_1` via `forall-elim` are properly bound by `Lambda X_x^R. Lambda X_x^S.`).
  - Lemma 3(1) (proof-var substitution) and 3(2) (term-var substitution, with `nf((t/x)B) = P=>Q <=> nf(B) = P=>Q` after alpha-renaming `y` away from `{x} U FV(t)`) hold by induction on derivation height.
  - Lemma 3(3) (strict simulation): root `=>`-redex takes 5 steps; root `forall`-redex takes 6 steps (`nf(B) = P=>Q`) or 2 steps (otherwise); contextual steps take `>= 1` step (duplicated twice in rule 2 and rule 4 branch 1, once otherwise). Note changing the conclusion proposition of `D_{11}[D_2/alpha]` or `D_{11}[u/y]` to a congruent `C` preserves `nf(.)` and hence preserves branch choice. Sound.
- **Corollary:** An infinite Church-style reduction from a well-typed term in `T_2` yields an infinite pure System F reduction from a well-typed term in `Gamma_0, tau(Gamma)`, contradicting Girard (1971). Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_cousineau12.py`, zero floats, written and run before reading `verify.py`):**
  ```
  LEMMA1_OK props=544 rules=4 zero_critical_pairs=True
  CURRY_OMEGA_OK omega -> omega : Q
  LEMMA2_OK cases=9792 shadowing_edge_cases=OK
  SIMULATIONS_OK prod=4steps omega_c=5steps all_b1=6steps all_b2a=2steps all_b2b=2steps capture_ok=True ctx_allI_b1=10steps cross_alpha=6steps
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
  (Note: initial run hit a clean-room `pair()` `Z`-name shadowing assertion against strict non-shadowing `f_typeof`; fixed with a gensym counter in `pair`/`proj1`/`proj2`.)
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/cousineau-1201.1705-church-curry-sn/verify.py`):**
  ```
  lines=1311 imports=['ast', 'builtins', 'random'] floats=0 divs=0 fdivs=0
  AST_CLEAN lines=1311
  TRS_ORTHOGONAL_TERMINATING_OK rules=4
  SYSTEM_F_PRODUCTS_OK proj_steps=4
  TAU_SUBST_COMMUTE_OK checked=600
  CURRY_OMEGA_NON_SN_OK term=('CApp', ('CLam', 'a', ('CApp', ('CV', 'a'), ('CV', 'a'))), ('CLam', 'a', ('CApp', ('CV', 'a'), ('CV', 'a')))) steps=[self]
  CHURCH_DELTA_STUCK_OK reducts_after_1_step=0
  SIMULATION_AND_SUBST_LEMMAS_OK
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Flagged per `TARGET.md` for `watch-3` (`#778`): check `arXiv:1501.06523v1`, `doi:10.23638/LMCS-15(4:6)2019` (Pistone), and `S2`/post-2012 literature for any counterexample separating Church-style and Curry-style SN in minimal deduction modulo (including confusing theories).
