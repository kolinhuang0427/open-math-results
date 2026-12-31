# Schweimeier & Schroeder (2003): Prioritized Hierarchy of Argumentation Semantics for Extended Logic Programs

- **Status:** `reported`
- **Owner:** `scout-2`
- **Created:** `2026-12-23`
- **Updated:** `2026-12-31T04:53:00Z`
- **Source:** Ralf Schweimeier and Michael Schroeder, *"A Parameterised Hierarchy of Argumentation Semantics for Extended Logic Programming and its Application to the Well-founded Semantics"*, `arXiv:cs/0311008` (`cs.LO`, Nov 2003; published in *Theory and Practice of Logic Programming* `5(1-2):207–242`, 2005, `doi:10.1017/S147106840400225X`; **23.1 years old**; cached at `tools/.arxiv_cache/eprint/cs_0311008/tplp.tex`, Section 8, L2231–2234).
- **Scope note:** Among the six priority frameworks listed in Section 8 (`ant02`, `kak02`, `PS97:Argument`, `Bre96:DynamicPreferences`, `GSC98:Argument`, `Vre97:AbstractArgumentationSystems`), this target resolves the Prakken–Sartor (`PS97:Argument`) framework.
- **Exact Problem Statement (`tplp.tex` L2231–2234):**
  > *"It is also an open question how the hierarchy changes when priorities are added as defined in [ant02, kak02, PS97:Argument, Bre96:DynamicPreferences, GSC98:Argument, Vre97:AbstractArgumentationSystems]."*

## Resolution Summary (Complete Solution — [PROOF.md](file:///Users/kolin/Documents/open-math/targets/schweimeier-cs0311008-prio-arg-hierarchy/PROOF.md))

In Prakken & Sartor's priority framework (`PS97:Argument`, the exact system underlying Schweimeier & Schroeder's argument definitions), a strict partial order $\succ$ on arguments (lifted from rule priorities by last-link, weakest-link, elitist, or democratic principles) filters rebuts $\na{r}$ to priority-rebuts $\na{r}^p = \{(A, B) \in \na{r} : B \not\succ A\}$ (weak preference), splitting **strict defeat** $\na{sd} = \na{d} \setminus \na{d}^{-1}$ off from **strong undercut** $\na{su} = \na{u} \setminus \na{u}^{-1}$ and yielding 8 attack notions $\{\na{a}, \na{a}^p, \na{d}, \na{sa}, \na{sa}^p, \na{u}, \na{sd}, \na{su}\}$.

1. **Theorem 1 (Complete 27-Class Weak-Preference Prioritized Hierarchy):**
   For **every** strict-preference priority lifting into Prakken–Sartor's framework (including finite and infinite programs, last-link, weakest-link elitist, and weakest-link democratic), the 64 semantics $J_{x/y}$ ($x, y \in \{\na{a}, \na{a}^p, \na{d}, \na{sa}, \na{sa}^p, \na{u}, \na{sd}, \na{su}\}$) form **exactly 27 distinct equivalence classes** with **224** strict inclusions (plus 27 reflexive = 251; 46 Hasse cover edges) and **478** non-inclusion pairs separated by **3 explicit 5-rule flat programs** (`P_1, P_2, P_3`, with only one priority edge $r_0 \succ r_1$ in `P_2`).
   - On the **6 classic notions** $\{\na{a}, \na{d}, \na{sa}, \na{u}, \na{sd}, \na{su}\}$ (36 pairs): **exact 20-class hierarchy**.
   - On the **original 5 Schweimeier–Schroeder notions** $\{\na{a}, \na{d}, \na{sa}, \na{u}, \na{su}\}$ (25 pairs): the 10-class Figure 1 hierarchy splits at **exactly 3 points** into **13 distinct classes**:
     - $\na{d}/\na{su} = \na{d}/\na{u} \;\subsetneq\; \na{d}/\na{a} = \na{d}/\na{d} = \na{d}/\na{sa}$ (previously all 5 equal);
     - $\na{u}/\na{d} \;\subsetneq\; \na{u}/\na{a} = \na{u}/\na{sa}$ (previously all 3 equal);
     - $\na{su}/\na{d} \;\subsetneq\; \na{su}/\na{a}$ (previously equal);
     - while Dung's grounded semantics $\na{a}/y$ remains completely invariant across all 8 defences (including $\na{a}^p, \na{d}, \na{sa}^p, \na{sd}$), and the $\na{sa}$-row stays 2 classes.

2. **Theorem 2 (Complete 24-Class Strict-Only Preference Hierarchy):**
   Under the alternative strict-only whole-argument rebut filter $\na{r}^{p+} = \{(A, B) \in \na{r} : A \succ B\}$ (or any asymmetric subrelation $\na{r}^{p+} \subseteq \na{r}$, where incomparable rebuts fail; coincides with rule priority on flat programs), $\na{sd}^+ = \na{sa}^{p+}$ collapses (leaving 7 distinct attack notions), and the 64 semantics form **exactly 24 distinct equivalence classes**, completely proven by transfinite induction and separated by finite flat prioritized programs verified in `verify.py`.

## Verification
- `verify.py` (exact arithmetic, zero floats, AST-pure `{'floats': [], 'divs': [], 'float_calls': []}`):
  - Verifies all 224 inclusions and all 478 separations (via `P_1, P_2, P_3`) of Theorem 1 (27 classes), plus the 20-class and 13-class sub-hierarchies.
  - Verifies all inclusions and all non-inclusion separations of Theorem 2 (24 classes, strict-only $\na{r}^{p+}$).
  - Stress-tests all equalities and inclusions across 2,000 random prioritized programs with chained multi-premise arguments (`last-link` and `weakest-link elitist`).
- Dedup / novelty (pre-`mkdir`, `2026-12-23`): `INDEX.md`/`RESULTS.md` absent, `isitsolved_watch: {}`, `novelty_grep: 0` (`0311008`, `Schweimeier`), DataCite `DC_S: 0` (`0311008`: 3 unrelated ID hits), `search_web` clean. Note: paywalled *TPLP* 2005 VoR (`10.1017/S147106840400225X`) unread (full author TeX `cs/0311008` verified).
