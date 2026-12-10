---
source: Nathan Segerlind, "Nearly-Exponential Size Lower Bounds for Symbolic Quantifier Elimination Algorithms and OBDD-Based Proofs of Unsatisfiability", arXiv:cs/0701054v1 [cs.CC] (Jan 2007), OBDDtl.tex Section 1.5 "Open Questions" (L485-489)
status: reported
owner: attack-304
started: 2026-12-10T08:18:42Z
updated: 2026-12-10T09:21:00Z
identifiers:
  - arXiv:cs/0701054
  - tree-like-obdd
  - random-3cnf
  - proof-complexity
  - symbolic-quantifier-elimination
scout: scout-20
---

# Target: Expected Size of Tree-Like OBDD Refutations of Random $3$-CNFs (Segerlind 2007)

## Exact Problem Statement

From Nathan Segerlind, *"Nearly-Exponential Size Lower Bounds for Symbolic Quantifier Elimination Algorithms and OBDD-Based Proofs of Unsatisfiability"*, `arXiv:cs/0701054v1` (`OBDDtl.tex`, Section 1.5 "Open Questions", `\label{concSect}`, L485–489; submitted 2007-01-09):

> "What can be said about the expected size of a (tree-like) OBDD refutation of a random $3$-CNF? This is open even for the explicit OBDD construction method. It would be especially interesting if such an analysis could explain some of the threshold behavior observed in~\cite{cdasv2003,aguirre01random}."

### Primary Definitions & Context (`OBDDtl.tex` §1.1, §1.5, §3)

- **$\pi$-OBDD:** An ordered binary decision diagram over Boolean variables $X = \{x_1, \dots, x_n\}$ respecting a fixed linear variable ordering $\pi$ on every root-to-sink path. Its *size* $|D|$ is its number of nodes.
- **Tree-like OBDD refutation system** (Atserias–Kolaitis–Vardi 2004, `OBDDtl.tex` §3): Given an unsatisfiable CNF $F = C_1 \land \cdots \land C_m$ over $X$, a derivation fixes a **single** variable ordering $\pi$ on $X$ (quantified over all $\pi$ when proving lower bounds for the CNF!) and builds a binary tree whose leaves are labeled by $\pi$-OBDDs for clauses $C_i$ of $F$, whose internal nodes apply conjunction $\land$ (and, in the general system, projection/weakening or any sound fan-in $\le 2$ inference rule over $\pi$-OBDDs in the same variables $X$), and whose root is the identically-$0$ OBDD. The *size* is the sum of the sizes of all OBDDs in the tree.
- **Explicit OBDD construction method:** The restricted system with only conjunction (`OBDD(∧)`, no projection/weakening) that conjoins clauses of $F$ in some tree schedule until obtaining the constant-$0$ OBDD (all with respect to some variable ordering $\pi$).
- **Random $3$-CNF $\mathcal{F}(n, \Delta n)$:** A uniformly random conjunction of $m = \Delta n$ distinct $3$-clauses over $n$ variables (for constant clause density $\Delta$ above the unsatisfiability threshold, e.g., $\Delta > 4.5$, and/or as a function of $\Delta(n)$ up to polynomial density $n^\alpha$).
- **Target question:** Prove a nontrivial asymptotic lower bound (ideally exponential $2^{\Omega(n)}$ or $2^{\Omega(n/\mathrm{polylog}\,n)}$, or subexponential $2^{\Omega(n^\varepsilon)}$) on the minimum size of a tree-like OBDD refutation (over **all** variable orderings $\pi$ simultaneously!) of a random $3$-CNF $F \sim \mathcal{F}(n, \Delta n)$ — either for the full tree-like OBDD system (arbitrary sound fan-in-2 rules with fixed static order $\pi$) or, as explicitly noted open, even for the **explicit OBDD construction method** (`tree-like OBDD(∧)` without weakening/projection) — with high probability as $n \to \infty$ (yielding an expected-size lower bound).

### Scope & Explicit Non-Goals

- Do **not** confuse this with:
  1. Lower bounds for a **fixed predetermined** variable order $\pi$ (`OBDD*` in earlier work), where the order cannot adapt to the drawn random $3$-CNF $F$. The lower bound must hold **for every variable ordering $\pi$ simultaneously** (whp over $F$).
  2. DAG-like OBDD refutations with a single order or reordering (separate Open Question at L479–482, where later work by Krajíček 2008 and Itsykson–Knop–Romashchenko–Sokolov 2017 made major progress on explicit CNFs).
  3. Resolution lower bounds for random $3$-CNFs (Chvátal–Szemerédi 1988; Ben-Sasson–Wigderson 2001). Note that tree-like OBDD proofs can be exponentially stronger than resolution on structured formulas such as PHP and Tseitin!
- If settling the **explicit OBDD construction** (`tree-like OBDD(∧)`) first, state clearly that it resolves the explicitly flagged subcase ("even for the explicit OBDD construction method") while keeping the full tree-like OBDD($\land$, weakening, projection) case clearly distinguished if still open.

## Gate 1 Novelty Verification (`2026-12-10T08:05:08Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `cs/0701054`.
- `tools/novelty_grep.py "cs/0701054" "Segerlind"`: `0` hits across `172` files.
- `tools/isitsolved_watch.py query "cs/0701054"`: `counts={}`.
- Targeted web search (`"Segerlind" "OBDD" "random 3-CNF" OR "dynamic variable reordering" OR "DAG-like OBDD"`, `"random 3-CNF" "tree-like OBDD" OR "symbolic quantifier elimination" lower bound`): retrieved `OBDD*` (fixed predetermined variable order) lower bounds and IKRS17 / Buss–Itsykson–Knop–Sokolov reordering results for explicit formulas; no paper found settling tree-like OBDD refutations of random $3$-CNFs over all variable orderings simultaneously (even for explicit OBDD construction).
- **Cached primary source:** `tools/.arxiv_cache/eprint/cs_0701054/OBDDtl.tex` (arXiv `cs/0701054v1`, 2007-01-09).

## Candidate Settlement (`2026-12-10T08:55:55Z`, `attack-304`)

- **Proof:** `PROOF.md` — Unconditionally settles Segerlind's explicitly flagged subcase (*"This is open even for the explicit OBDD construction method"*, `OBDDtl.tex` §1.5 L485–489) and the open problem of Friedman–Xu (`ECCC TR13-018` §5), and strictly generalizes to full DAG-like `nOBDD(∧, ∃^{\lfloor \gamma(\Delta) n \rfloor}, reordering)` refutations (nondeterministic OBDDs, arbitrary dynamic variable reordering across all $n!$ variable orderings simultaneously, arbitrary clause schedules, and existential projection on up to $\gamma(\Delta) n$ variables), proving a w.h.p. $2^{c(\Delta) n}$ size lower bound (with a $2^{\lceil c(\Delta) n \rceil} \times 2^{\lceil c(\Delta) n \rceil}$ lower-triangular cut submatrix with $1$'s on the diagonal) and expected refutation size $2^{\Theta(n)}$ on random $3$-CNFs (both $\mathcal{F}_3(n, m)$ and $\mathcal{H}_3(n, m)$), extending to polynomial density $\Delta(n) = o(n^{1/10})$ (up to $o(n^{1/6-\varepsilon})$) and random $k$-CNFs ($k \ge 3$). Unrestricted `OBDD(∧, weakening, unbounded ∃)` remains explicitly open.
- **Exact verifier:** `verify.py` — Pure stdlib (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, zero `random`), passed `.venv/bin/python -B -W error -u` (`ALL 6 VERIFICATION SUITES PASSED: PASS`).
- **Novelty receipts:** `notes/novelty-gate2.md`, `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md` (`PASS — 100% NOVEL`, `2026-12-10T08:41:32Z`).
