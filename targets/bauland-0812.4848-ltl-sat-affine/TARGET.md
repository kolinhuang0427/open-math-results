# Target: Generalized LTL Satisfiability over Affine Clones (`arXiv:0812.4848` / *LMCS* 2009)

- **Source:** Michael Bauland, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *"The Complexity of Generalized Satisfiability for Linear Temporal Logic"*, `arXiv:0812.4848v1` (2008-12-29); published in *Logical Methods in Computer Science*, Vol. 5, Issue 1, Paper 1 (`10.2168/lmcs-5(1:1)2009`, 2009; conference version *FoSSaCS* 2007, `10.1007/978-3-540-71389-0_5`).
- **Exact Location:** `tools/.arxiv_cache/eprint/0812.4848/`: `intro.tex` (`L120–125`, Table `tab:results_sat` `L234–255`), `concl.tex` (`L4–36`, Table `tab:results_concl`), `p.tex` (`L270–302`, Theorem `theorem:SAT(X;L) in P`).
- **Status:** `reported`
- **Owner:** `scout-12`
- **Started:** `2026-11-30T16:40:00Z`
- **Updated:** `2026-12-02T17:43:00Z`
- **Identifiers:** `arXiv:0812.4848`, `10.2168/lmcs-5(1:1)2009`, `Bauland`, `LTL`, `satisfiability`, `Post-lattice`, `affine`, `L_0`, `L`, `LMCS-2009`, `P-vs-NP`

## Verbatim Open Problem Statement

From `intro.tex` (`L116–124`) and Table `tab:results_concl` (`concl.tex`, `L19–27`):

> "We examine the satisfiability problem for every possible fragment of LTL determined by an arbitrary set of propositional operators *and* any subset of the five temporal operators [$\F, \G, \X, \U, \S$]. We determine the computational complexity of these problems, except for one case---where only propositional operators based on the binary $\mathrm{XOR}$ function (and, perhaps, constants) are allowed."

In Table `tab:results_concl`: for $\cL_0 = [\{\oplus\}]$ and $\cL = [\{\oplus, 1\}]$, the complexity of $\mathrm{SAT}(M, B)$ is marked **`?` (open)** for every non-empty subset $M \subseteq \{\F, \G, \X, \U, \S\}$ except $M = \{\X\}$ (which Theorem `theorem:SAT(X;L) in P`, `p.tex L270`, places in $\mathrm{P}$).

## Resolution Scope (`PROOF.md`, `26` of `60` Open Affine Cells Completely Settled)

See [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/bauland-0812.4848-ltl-sat-affine/PROOF.md) and [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/bauland-0812.4848-ltl-sat-affine/verify.py) (completely settling **100% of the constant-containing $\{\F, \G, \X, \U\}$ affine sublattice over $\cL$**, plus all $\F$-containing $\{\F, \G, \X\}$ cells over $\cL_0$):
1. **Theorem 1 ($\mathrm{NP}$-completeness across pure-future $\{\F, \G, \X\}$):**
   - **Upper bound ($\in \mathrm{NP}$):** $\mathrm{SAT}(\{\F, \G, \X\}, \cL) \in \mathrm{NP}$ via monotone-$\F$ breakpoint cluster decomposition and $\mathbb{F}_2$-affine transition-subspace repeated squaring ($R_{\text{gap}}^{\Delta}$ in $O(D^4)$ time).
   - **Tight completeness over $\cL$ (`6` cells):** $\mathrm{SAT}(M, B)$ is $\mathrm{NP}$-complete for all $[B] = \cL$ and all $M \subseteq \{\F, \G, \X\}$ with $M \cap \{\F, \G\} \neq \emptyset$ (via $3\mathrm{SAT} \le_p \mathrm{SAT}(\{\F\}, \{\oplus, 1\})$ using $A_i = \F\G x_i$, $\Psi_j$, and balanced $E$-tree).
   - **Tight completeness over $\cL_0$ (`4` cells):** $\mathrm{SAT}(M, B)$ is $\mathrm{NP}$-complete for all $[B] = \cL_0$ and all $M \subseteq \{\F, \G, \X\}$ with $\F \in M$ (via constant-free $3\mathrm{SAT} \le_p \mathrm{SAT}(\{\F\}, \{\oplus\})$ using $\Phi_{\text{order}}(\mathrm{clk}, y_i)$ and $O(\log m)$-depth balanced $E$-tree).
2. **Theorem 2 ($\mathrm{PSPACE}$-completeness across all $\U$-containing $\cL$ fragments, `16` cells):**
   - For every $[B] = \cL$ and every $M \subseteq \{\F, \G, \X, \U, \S\}$ with $\U \in M$ (including minimal stutter-invariant $M = \{\U\}$ without $\X$), $\mathrm{SAT}(M, B)$ is $\mathrm{PSPACE}$-complete via a polynomial-time DTM reduction using a 4-phase stutter-invariant clock, plateau-constancy/gating formulas, $(a \U c_2)$ `AND` gadgets, $K$-bit binary ripple-carry step-counters, and $E$-trees of $\F\G(\alpha_j)$ + $\G\F(q_{\mathrm{acc}})$.
3. **Explicitly Disclosed Open Frontier:** Pure-$\{\G\}/\{\G, \X\}$ over $\cL_0$ ($\in \mathrm{NP}$, empirically $\mathrm{P}$-like), $\U \in M$ over constant-free $\cL_0$, and past-only $\S$-containing fragments without $\U$ remain open.

## Origin Year & P-vs-NP Connection

- **Origin:** 2007–2008 (*FoSSaCS* 2007 / `arXiv:0812.4848v1` 2008 / *LMCS* 2009; explicitly confirmed open in `arXiv:2603.05055v1`, Mar 2026, `L2231–2240` & `L2316–2320`).
- **Connection to P vs NP:** Completes Post's-lattice $\mathrm{P}$ / $\mathrm{NP}$ / $\mathrm{PSPACE}$ trichotomy for LTL satisfiability.

## Gate 1 Novelty Receipt (`2026-11-30T17:47:00Z`)

- `targets/` search: zero duplicate or overlapping targets.
- `tools/novelty_grep.py "LMCS-5" "1926385" "Bauland" "LTL" "Generalized Satisfiability"`: 0 hits resolving the affine cases.
- `tools/isitsolved_watch.py query "0812.4848"`: `counts={}`.
- Crossref + OpenCitations (`10.2168/lmcs-5(1:1)2009`, 23 citations) + `arXiv:2512.17378v1` (`L126`) + `arXiv:2603.05055v1` (`L2237, L2318`): all confirm open prior to our partial breakthroughs in `notes/scout-12-screen.md`.

## Verification & Audit Receipts

- **Promoted:** Settlement `#158` (`reported=382`), `2026-12-02T17:43:00Z` (`written proof, internally audited`, partial settlement of `26` of `60` open affine cells; `34` cells explicitly open).
- **Direct verification (`exit 0`):** `verify.py` (`1,098` lines, Suites `0–4` `ALL VERIFICATION SUITES PASS`), `notes/indep_check_check-1.py` (`1,119` lines, `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED (11629785709 ns)`), and `notes/indep_check_check-2.py` (`1,946` lines, `[Test 1]–[Test 4b] ALL INDEPENDENT CHECKS PASSED in 1542 ms`).
- **Audits:** Gate 1 (`notes/scout-12-screen.md`), prior-art & VoR audit (`notes/watch-4-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), check logs (`notes/check-check-1.md`, `notes/check-check-2.md`), and blind Pro Gate 3 audit (`notes/audit-attack-1.md`, `PASS`, `0` blockers).
