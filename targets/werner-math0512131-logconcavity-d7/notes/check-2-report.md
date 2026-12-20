# `check-2` Verification Report — `werner-math0512131-logconcavity-d7` (Round 2)

**Target:** Axel Werner, *"Unimodality and convexity of $f$-vectors of polytopes"*, `arXiv:math/0512131v1` (2005-12-06), §3 unnumbered **Conjecture** (`unimodality.tex` L346–348).

**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; Round 1 Lemma 1 repair verified in place).

## 1. Primary Source & Statement Fidelity (`PASS`)

Extracted `tools/.arxiv_cache/eprint/math_0512131.src` via `tar -xzf` (`unimodality.tex`, `489` lines, `22,448` bytes).

- **Verbatim match:**
  - Definitions of `(C)`, `(L)`, `(U)`, `(B)` (`unimodality.tex` L65–73) match `TARGET.md` L30–38 verbatim. Note `(L)` is $f_k^2 \ge f_{k-1} f_{k+1}$ for all $k \in \{1, \dots, d-2\}$ (Werner calls it *"logarithmic convexity"*).
  - Unnumbered `Conjecture` (`unimodality.tex` L346–348): `"\logconvexity\ holds for $d$-polytopes of dimension $d \leq 7$."` Exact verbatim match with `TARGET.md` L43–45.
  - `Table tab:summary` (`L331–343`), `prop:f-consum` (`L292–312`), `prop:logconv7` (`L314–321`) all match.
- **`CHARTER.md` L15 compliance:** Complete exact refutation (`FALSE`) of Werner's conjecture in **both** $d = 6$ and $d = 7$ (general convex $d$-polytopes, not restricted to simplicial/simple; both counterexamples are unimodal).
- **Proof audit (`PROOF.md`):**
  - Lemma 1 Step 1 (vertex truncation of simple $Q$): exact (`e_j = Q \cap \bigcap_{i\ne j} G_i`).
  - Lemma 1 Step 2 (projective map $\psi$, scaling $S_\varepsilon$, halfspace description of $R = \operatorname{conv}(Q' \cup P_\varepsilon) = Q' \cup P_\varepsilon$, facets $\{G_1', \dots, G_s', K_1^\varepsilon, \dots, K_r^\varepsilon\}$, and 3-case proper-face classification): exact.
  - Lemma 2 (3-neighborliness of $C_d(n)$ for $d \ge 6$ via $h(t) = \prod_{a \in A}(t-t_a)^2$): exact.
  - Lemma 3 (Gale-evenness facet & ridge counts of $C_6(m)$ for $m \ge 7$ and $C_7(m)$ for $m \ge 8$): all 5 cases for $d = 6$ (including boundary blocks merging with adjacent pairs) and parity-symmetry reduction for $d = 7$ are exact.
  - Section 3 counterexamples ($P_6 = C_6(33)\#C_6(10)^\Delta$, deficit $-2878$; $P_7 = C_7(34)\#C_7(11)^\Delta$, deficit $-4929$): exact.
  - Section 4 infinite families ($d = 6, m \ge 19$ incl. explicit $m = 19$ check; $d = 7, m \ge 25$): every intermediate inequality exact.

## 2. Independent Zero-Float Verification (`PASS`)

Wrote `check2_werner0512.py` independently from `unimodality.tex` + `PROOF.md` (before reading `verify.py`) using pure integer arithmetic and zero imports.

- **Independent script:** `.venv/bin/python -B -W error -u .../scratch/check2_werner0512.py` → exit `0`:
  `PASS: Gale==DS for C_6(7..10)/C_7(8..11), P_6 deficit=-2878 (unimodal), P_7 deficit=-4929 (unimodal), inf families d=6 (m>=11, proof>=19) & d=7 (m>=12, proof>=25), Lemma 2 h(t) exact for all k=1,2,3 subsets`
  - Complete Gale-evenness face-lattice enumeration matched Dehn–Sommerville and Lemma 3 formulas for `C_6(7..10)` (`C_6(10) = [10,45,120,185,150,50]`) and `C_7(8..11)` (`C_7(11) = [11,55,165,315,371,245,70]`).
  - Verified Lemma 3 against Dehn–Sommerville through `m = 35`.
  - Verified `P_6 = [82,678,5641,14013,13443,4475]` (Euler–Poincaré `0`, unimodal, `678^2 - 82·5641 = 459684 - 462562 = -2878`) and `P_7 = [103,806,6355,22940,37635,28475,8130]` (Euler–Poincaré `2`, unimodal, `806^2 - 103·6355 = 649636 - 654565 = -4929`).
  - Verified infinite families across `m = 7..60` (`d = 6`: fails iff `m >= 11`) and `m = 8..60` (`d = 7`: fails iff `m >= 12`), plus every cross-multiplied intermediate inequality in §4 (`m >= 19` and `m >= 25`) and explicit `m = 19` check (`1357020 - 1234620 = 122400`).
  - Verified Lemma 2 $h(t)$ polynomial certificate for **all** $k = 1, 2, 3$ subsets of `C_6(10)` and `C_7(11)`.
- **Author script:** `.venv/bin/python -B -W error -u targets/werner-math0512131-logconcavity-d7/verify.py` → exit `0` (`ALL 4 SUITES PASSED`).
- **External AST audit:**
  - `check2_werner0512.py`: `bad= []` (zero imports, floats, `Div`, `Pow`, or `pow`).
  - `verify.py`: `bad= []` (zero imports, floats, `Div`, `Pow`, or `pow`).

## 3. Round 2 Verification of Repairs (`PASS`)

All Round 1 items verified resolved in `PROOF.md`:
1. L47: clarified $e_j = Q \cap \bigcap_{i \ne j} G_i$.
2. L87–88: explicitly partitioned intersections into only $G_i'$'s, only $K_j^\varepsilon$'s, or both (forcing $Q' \cap P_\varepsilon = F_Q$).
3. L89–93: replaced the single-side intersection claim with the nonempty pair $I = \{i \in \{1, \dots, d\} : E \subseteq G_i'\}$ and $J = \{j \in \{1, \dots, r\} : E \subseteq K_j^\varepsilon\}$, showing $(\bigcap_{i\in I} G_i') \cap (\bigcap_{j\in J} K_j^\varepsilon) \subseteq Q' \cap P_\varepsilon = F_Q$ and hence equals $(\bigcap_{i\in I}(G_i'\cap F_Q)) \cap (\bigcap_{j\in J}(K_j^\varepsilon\cap F_Q)) = E \cap E = E$.
