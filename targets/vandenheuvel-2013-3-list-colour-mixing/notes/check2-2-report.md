# Independent Verification Report (`check2-2`) — `vandenheuvel-2013-3-list-colour-mixing`

**Verdict:** **PASS**
**Date (UTC):** 2026-12-17
**Target:** `targets/vandenheuvel-2013-3-list-colour-mixing/`

## 1. Verbatim Primary-Source Statement & CHARTER.md L15 Check

- **Primary source checked:** `tools/.arxiv_cache/eprint/1312.2816/article.tex` (Jan van den Heuvel, *The Complexity of Change*, Surveys in Combinatorics 2013 / `arXiv:1312.2816v1`, Section 3.1).
  - Problem setup (`article.tex` L517–518, L546–580): For a fixed positive integer $k$, given a finite simple graph $G = (V, E)$ and list assignments $L(v)$ with $|L(v)| \le k$ for every $v \in V$, is $G$ $L$-list-mixing (i.e., can every pair of proper $L$-colourings $\alpha, \beta$ be transformed into each other by single-vertex recolourings within $L(v)$)?
  - Open question (`article.tex` L789–791): *"Two remaining questions are the complexity class of \textsc{$k$-Colour-Mixing} for $k\ge4$ and \textsc{$k$-List-Colour-Mixing} for $k\ge3$."*
- **`TARGET.md` & `PROOF.md` match:**
  - `TARGET.md` L13 quotes `article.tex` L789–798 verbatim, and L15–20 accurately states the instance and question from L546–580 (minor editorial note: `TARGET.md` cites `L553–585` / `L560–585`, whereas the list-colouring paragraph starts at `L546` and the Problem environment ends at `L580`).
  - `PROOF.md` settles the **exact full statement for every fixed integer $k \ge 3$** ($\mathsf{PSPACE}$-complete), matching all quantifiers, graph class (all finite simple graphs for membership; already $\mathsf{PSPACE}$-hard for $k = 3$ on bipartite graphs with total palette $\{0,1,2,3,4\}$), and list-size constraint ($|L(v)| \le k$, with $|L(v)| \in \{1,2,3\}$ in the $k=3$ hardness construction). The separate sibling question ($k$-Colour-Mixing for $k \ge 4$) is explicitly excluded. **CHARTER.md L15 is fully satisfied.**
- **External lemma check (`arXiv:cs/0609072v2`):** Checked `tools/.arxiv_cache/eprint/cs_0609072/jsiam.tex` (`lem:machine`, L1398–1575; cited in `article.tex` Theorem 2.1). Its reduction from space-bounded TM halting maps to a $3$-CNF formula $\varphi$ guaranteed to possess at least two satisfying assignments (initial and accepting configurations), confirming `PROOF.md` §1's remark that empty-space conventions do not affect hardness.

## 2. Independent Zero-Float Verification (`notes/check2_2_indep_verify.py`)

Written from scratch from `PROOF.md` and `article.tex` §3.1 **before** reading `verify.py`.

- **Command:** `.venv/bin/python targets/vandenheuvel-2013-3-list-colour-mixing/notes/check2_2_indep_verify.py`
- **Output:** `PASS: independent zero-float verification succeeded across 214 instances/checks.`
- **Self-AST float check:** Built-in AST check passed with zero float literals, zero `/` (`ast.Div`) nodes, and zero `float` identifiers.
- **Coverage (214 exact checks):**
  - Empty formulas ($m=0$, $n=0..3$); all $14$ single-clause polarity gadgets ($k_j \in \{1,2,3\}$); tautology/duplicate-literal normalization edge cases.
  - 6 structured multi-clause edge cases (unsatisfiable formulas, unique-solution pure 3-CNF, 4-component parity formula, 2-component asymmetric and pure 3-CNF formulas).
  - All $\binom{8}{2} + \binom{8}{3} = 84$ 2-clause and 3-clause combinations on 3 variables.
  - 100 deterministic pseudo-random mixed 1/2/3-CNF formulas ($n \in \{2,3,4\}$, $m \in \{1..4\}$).
  - 3 non-reduction membership sanity graphs ($C_6$ non-3-mixing, $C_4$ 3-mixing, $K_{2,2}$ frozen 2-list-colouring).
  - Explicitly checked: graph simplicity (no self-loops or parallel edges), bipartition $(A,B)$, $|L(w)| \in \{1,2,3\}$, $L(w) \subseteq \{0,1,2,3,4\}$, $|V_\varphi| \le n+4m$, $|E_\varphi| \le 6m$, Lemma 1 exact support and exact fiber cardinality $t \cdot 2^{t-1}$, Lemma 2 fiber connectivity and explicit constructive canonical path ($\le k_j+1$ steps per clause), Lemma 3 explicit transition witnesses, and exact connected-component bijection $\pi_0(G(\varphi)) \cong \pi_0(\mathcal{C}_L(G_\varphi))$.

## 3. Author Verifier Audit (`verify.py`)

Inspected and executed **after** completing `notes/check2_2_indep_verify.py`:

- **Command:** `.venv/bin/python targets/vandenheuvel-2013-3-list-colour-mixing/verify.py`
- **Output:** `PASS: 14/14 clause polarity gadgets verified; 7 deterministic edge cases verified; 60/60 randomized 3-CNF formulas exact component match (conn=55, disconn=2, unsat=3).`
- **AST check:** `floats=[], truedivs=[], float_names=[]` (strictly zero-float exact arithmetic).
- **Non-vacuity:** Full backtracking enumeration of $L$-colourings and exact BFS on $\mathcal{C}_L(G_\varphi)$ and $G(\varphi)$, testing all 14 gadgets (faithful expressibility), 7 structured edge cases, and 60 mixed 3-CNF instances with both connected and disconnected cases explicitly asserted (`n_disconn > 0 and n_conn_nonempty > 0`). (Minor non-blocking note: `verify.py` docstring L13 mentions an exponential witness check not present as a separate suite, though Suites 1–3 thoroughly verify the reduction.)
