# Blind Audit: `targets/ckn-1112.2273-2outconn-orient`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof + explicit integrality-gap witness, internally audited; independently verified by exact zero-float computation, integer max-flow, and CP-SAT)

## 1. Primary Source Verification (`arXiv:1112.2273v2`, `orientation.tex`)

Checked directly against `orientation.tex` (`arXiv:1112.2273v2`, Marek Cygan, Guy Kortsarz, and Zeev Nutov, *"Steiner Forest Orientation Problems"*, Dec. 2011 / rev. Jul. 2012 / *ESA 2012* / *SIAM J. Discrete Math.* **27**(3):1503–1513, 2013):
- **Definitions & Open Problem (`orientation.tex` L79, L752–759):** Verbatim match (*"Moreover, even the decision version of determining whether an undirected graph admits a $2$-outconnected orientation is not known to be in P nor NP-complete"*). Hardness on simple undirected graphs immediately implies hardness on undirected multigraphs (L79) and mixed graphs.
- **Scope exclusions:** Honestly excludes `L748–750` (`P-Orientation` on mixed graphs by $|P|$), `L755–757` (min-cost approximation), `L761–766` ($k$-edge-connected true approximation), restricted classes (planar, Eulerian, $3$-vertex-connected), and fixed $k \ge 3$.

## 2. Line-by-Line Proof Audit

- **Proposition 1 (Menger Characterization for $k = 2$ & $\mathsf{NP}$-membership, L27–38):**
  - $2$-vertex-outconnectedness from $s$ $\iff$ $2$-arc-outconnected from $s$ + $D - x$ is $1$-outconnected from $s$ for all $x \in V \setminus \{s\}$ (holds identically for both direct arcs $(s, v)$ and indirect paths via mixed Menger cuts $(X, F)$ of size $|X| + |F| \le 1$). Arc-disjoint spanning arborescences $(T_1, T_2)$ suffice for (1); polynomial-time verification places the problem in $\mathsf{NP}$. Airtight.
- **Lemma 1 (3-Vertex Simple Diode $\mathrm{Diode}(a \to u)$, L44–66):**
  - Fresh vertices $\Delta = \{d, p, q\}$, $K_4$ on $\{d, p, q, u\}$ plus $\{a, d\}$.
  - (1) Forced entry direction: in $G - u$, $\{a, d\}$ is the unique edge crossing into $\Delta$ from $V \setminus (\Delta \cup \{u\}) \ni s$, forcing $(a, d)$ and $0$ incoming arcs to $a$.
  - (2) Standard orientation $\overrightarrow{\mathrm{Diode}}(a \to u)$ reachability verified for all deletions $x \notin \Delta$ and $x \in \{d, p, q\}$.
  - (3) Exact partition into disjoint $F_{\mathrm{fwd}}$ ($4$ arcs) and $F_{\mathrm{rev}}$ ($3$ arcs) cleanly extends any contracted pair $(T_1^{\mathrm{base}}, T_2^{\mathrm{base}})$ across every diode. Airtight.
- **Section 3 & Observation 1 (Reduction $G(\Phi)$, L70–97):**
  - Linear-time Boolean preprocessing yields either trivial $K_2$/$K_4$ or equisatisfiable $\Phi = (X, \mathcal{C})$ with $|C| \in \{2, 3\}$ (distinct variables) and $\mu(x) \ge 2$ (both polarities present for every $x \in X$, $|\mathcal{C}| \ge 2$).
  - Exact counts verified: $|V(G(\Phi))| = 4 + 2|\mathcal{C}| + 9L$, $|E(G(\Phi))| = 6 + 3|\mathcal{C}| + 19L$; simple (no parallel edges since $2\mu(x) \ge 4$), $\delta(G(\Phi)) \ge 3$ (all vertex degrees verified: $s, r_1 \ge 5$, $r_2, r_3, x_C, p, q = 3$, $c_C = 1 + |C| \ge 3$, $t, y, d = 4$, $u = 8$), and $2$-vertex-connected. Airtight.
- **Lemma 2 (Soundness, L103–129):**
  - Step 1: Lemma 1(1) forces diode entry edges $(t_{x,j}, d^{(1)})$ and $(y_{x,j}, d^{(2)})$.
  - Step 2: $\sum_{v \in V(B^x)} d_D^-(v) \ge 4\mu(x)$ meets upper bound $2\mu(x) + \mu(x) + \mu(x) + 0 = 4\mu(x)$ with exact equality, locking $(s, t_{x,j}), (u_{x,j}, y_{x,j})$ and forcing $D[V(B^x)]$ to be strictly clockwise $\overrightarrow{B^x}$ (`TRUE`) or counterclockwise $\overleftarrow{B^x}$ (`FALSE`).
  - Step 3: In $G - t_{x,j}$, verified that $\{w_{x,j}, y_{x,j}\}$ and $\{u_{x,j}, c_C\}$ are literally the ONLY two edges crossing out of the $8$-vertex set $W_{x,j} = \{y_{x,j}, u_{x,j}\} \cup \Delta_{x,j}^{(1)} \cup \Delta_{x,j}^{(2)}$; hence false literals force $(c_C, u_{x,j}) \in A(D)$ (contrapositively, $(u_{x,j}, c_C) \in A(D) \implies$ literal `TRUE`).
  - Step 4: In $G - x_C$, $1$-outconnectedness forces some $(u_{x,j}, c_C) \in A(D)$, satisfying every clause $C$. Airtight.
- **Lemma 3 (Completeness, L135–195):**
  - (A) Single-vertex deletion reachability verified across all 5 cases (crucially confirming in Case 2/4/5 that whenever $w_{x,j} = y_{x,j'}$ ($j' \neq j$), the directed cycle $D[V(B^x)]$ contains $(t_{x,j'}, y_{x,j'})$, giving $s \to t_{x,j'} \to y_{x,j'} \to y_{x,j}$ avoiding $t_{x,j}, u_{x,j}, \Delta_{x,j}^{(1)}$!).
  - (B) Explicit contracted arborescences $(T_1^{\mathrm{base}}, T_2^{\mathrm{base}})$ checked arc-by-arc: completely arc-disjoint (for each variable $x$, choosing $j_F \neq j_T$ splits $(s, t_{x,j})$, both diode arcs, $(u_{x,j}, y_{x,j})$, all $2\mu(x)$ cycle arcs, and FALSE vs. TRUE literal edges cleanly), acyclic (in $T_1^{\mathrm{base}}$, $c_C$ is reached directly from $s \to x_C \to c_C$ before variable gadgets; in $T_2^{\mathrm{base}}$, all $u_{x,j}$ are reached from $s \to t_{x, j_T}$ before $(u_{x_C^*, j_C^*}, c_C)$!), and lifted across all diodes via Lemma 1(3). Airtight.
- **Theorem 1 & Corollary 1 (Half-Integral Integrality Gap, L200–210):**
  - Verified directly that the half-integral orientation $x \in \{0, \frac{1}{2}, 1\}^E$ ($1/2$ each way on $B^x$ and $\{u_{x,j}, c_C\}$, integral elsewhere) satisfies flow $\ge 4$ in $D(2x)$ and flow $\ge 2$ in $D(2x) - w$ universally on every $G(\Phi)$ with $|C| \ge 2$ (and hence implies existence of an integral $2$-edge-outconnected orientation by Nash-Williams/Tutte/Frank), and specifically on the $84$-vertex, $170$-edge simple $2$-vertex-connected $\delta \ge 3$ graph $G(\Phi_{\mathrm{unsat}})$ which admits no integral $2$-vertex-outconnected orientation. Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure integer Edmonds–Karp max-flow + independent CP-SAT, BEFORE inspecting `verify.py`):
1. **Lemma 1:** Exhaustive check over all $2^7 = 128$ orientations of $\mathrm{Diode}(a \to u)$ confirms exactly $8$ valid orientations and $0$ with backward arc $(d, a)$.
2. **Lemma 3:** Built $G(\Phi)$, $D(\alpha)$, and explicit lifted $(T_1, T_2)$ on `2SAT_3cl` (`|V|=64, |E|=129`), `3SAT_4cl` (`|V|=120, |E|=246`), and `3SAT_6cl` (`|V|=178, |E|=366`) — verified simplicity, $\delta \ge 3$, $2$-vertex-connectivity, arc-disjoint spanning arborescences $(T_1, T_2)$, and full Menger $2$-vertex-outconnectedness.
3. **Corollary 1 & Independent CP-SAT Soundness:** On `UNSAT2` (`n = 84, m = 170`): pure-integer Edmonds–Karp on $D(2x)$ confirms flow $\ge 4$ for all $83$ targets and flow $\ge 2$ for all $6{,}806$ pairs $(w, v)$ in $D(2x) - w$; independent general distance-reachability CP-SAT relaxation (zero gadget shortcuts!) proves `UNSAT2` is **INFEASIBLE** while `SAT2` (`n = 64, m = 129`) is **FEASIBLE**.
4. **Target `verify.py` (inspected post-audit):** AST-verified `0` float constants / `0` `float` identifiers / `0` `ast.Div`; ran `.venv/bin/python -B -W error -u targets/ckn-1112.2273-2outconn-orient/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (128 diode orientations, 25/25 SAT formulas up to $n = 381$, `UNSAT1`/`SAT0`/`UNSAT2` CP-SAT + $D(2x)$ half-integral gap).
