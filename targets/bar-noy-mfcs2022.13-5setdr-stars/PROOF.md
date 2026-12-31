# Proof: `5-Set-DR` on Weighted Stars Is NP-Complete

Resolves the **$k = 5$** case of Section 6 ("For stars, the hardness of the $k$-Set-DR problem is unsettled for $k = 3, 4, 5$.") in Bar-Noy, Peleg, Perry, and Rawitz, *Graph Realization of Distance Sets*, `LIPIcs.MFCS.2022.13` (vol. 241, pp. 13:1–13:14). *(Note: $k = 3, 4$ for weighted stars and $k = 3, 4$ for paths/cycles remain open.)*

## Theorem

**5-Set-DR** on weighted stars is **NP-complete** — in fact, strongly NP-complete with every matrix entry $D_{a,b} \subseteq \{1, 2, 3, 4, 5, 6\}$ satisfying $1 \le |D_{a,b}| \le 5$ (and $D_{a,a} = \{0\}$). The equivalence holds identically whether edge weights are required to be positive integers, non-negative integers, positive rationals, or positive reals.

## Proof

### Membership in NP

Given a candidate weighted star $S$ realizing an $N$-vertex profile $D$ (specified by a center vertex $c$ and edge weights $w_u$ for each $u \ne c$), we must have $w_u \in D_{c,u}$ for every $u \ne c$, so the bit-length of every edge weight is bounded by the input encoding length of $D$. Checking $w_u > 0$, $w_u \in D_{c,u}$ for all $u \ne c$, and $w_u + w_v \in D_{u,v}$ for all distinct $u, v \ne c$ takes $O(N^2)$ comparisons (polynomial in the input size). *(For the non-negative variant, replace $w_u > 0$ with $w_u \ge 0$; note that in our hardness reduction below, $D_{c,u}$ forces all realized edge weights into $\{1, 2, 3\} \subset \mathbb{Z}_{>0}$.)*

### NP-Hardness (Reduction from `3-SAT`)

We reduce from **3-SAT** restricted to formulas $\phi$ over $n$ variables $x_1, \dots, x_n$ and $m$ clauses $C_1, \dots, C_m$ in which each clause $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ is a disjunction of exactly three literals over three **distinct** variables. (Any general `3-SAT` instance can be transformed into this form in polynomial time: drop any clause containing both a variable and its negation, and for any clause with repeated literals, introduce up to two fresh variables $z_1, z_2$ forced false by four distinct-variable 3-clauses $(\neg z_t \lor p_t \lor q_t) \land (\neg z_t \lor p_t \lor \neg q_t) \land (\neg z_t \lor \neg p_t \lor q_t) \land (\neg z_t \lor \neg p_t \lor \neg q_t)$ using two fresh dummy variables $p_t, q_t$ — or equivalently, add forced-false literal pairs with $D(r, f_t) = \{1\}, D(r, \bar{f}_t) = \{2\}$ — and replace duplicate occurrences with $z_1, z_2$; for $m = 0$, output a trivial YES profile.)

#### Construction

Define a vertex set $V$ of size $N = 3 + 2n + 2m$:
- A center candidate $r$ and two anchor leaves $d_1, d_2$.
- For each variable $i \in \{1, \dots, n\}$, two literal leaves $x_i$ and $\bar{x}_i$.
- For each clause $j \in \{1, \dots, m\}$, two clause leaves $v_j$ and $y_j$.

For any literal $\ell$ on variable $x_i$, write $u_\ell = x_i$ if $\ell = x_i$ and $u_\ell = \bar{x}_i$ if $\ell = \neg x_i$; write $\bar{u}_\ell$ for the opposite leaf ($\bar{x}_i$ if $\ell = x_i$, and $x_i$ if $\ell = \neg x_i$).

Set $D(a, a) = \{0\}$ for all $a \in V$, and define the symmetric off-diagonal entries $D(a, b) = D(b, a)$ for all unordered pairs $\{a, b\} \subset V$ as follows. Let $L = \{x_i, \bar{x}_i : 1 \le i \le n\}$ denote the set of all $2n$ literal leaves.

1. **Center and anchor distances:**
   - $D(r, d_1) = D(r, d_2) = \{1\}$, and $D(d_1, d_2) = \{2\}$.
   - For every $i \in \{1, \dots, n\}$: $D(r, x_i) = D(r, \bar{x}_i) = \{1, 2\}$.
   - For every $j \in \{1, \dots, m\}$: $D(r, v_j) = \{1, 2, 3\}$ and $D(r, y_j) = \{1, 3\}$.
   - For every $b \in \{1, 2\}$ and every $a \in V \setminus \{r, d_1, d_2\}$: $D(d_b, a) = \{w + 1 : w \in D(r, a)\}$. (So $D(d_b, a) \in \{\{2,3\}, \{2,3,4\}, \{2,4\}\}$.)

2. **Variable consistency and literal–literal pairs:**
   - For every $i \in \{1, \dots, n\}$: $D(x_i, \bar{x}_i) = \{3\}$.
   - For every pair $a, b \in L$ belonging to distinct variables ($i \ne i'$): $D(a, b) = \{2, 3, 4\}$.

3. **Clause-gadget constraints (for each $j \in \{1, \dots, m\}$):**
   Since $\ell_{j,1}, \ell_{j,2}, \ell_{j,3}$ lie on three distinct variables, the three literal leaves $u_{\ell_{j,1}}, \bar{u}_{\ell_{j,2}}, u_{\ell_{j,3}}$ are pairwise distinct (and distinct from $v_j, y_j$). Set:
   - $D(u_{\ell_{j,1}}, v_j) = \{3, 4, 5\}$ &nbsp; *(forbids sum $2$, i.e. $u_{\ell_{j,1}} = 1, v_j = 1$)*,
   - $D(\bar{u}_{\ell_{j,2}}, v_j) = \{2, 3, 4\}$ &nbsp; *(forbids sum $5$, i.e. $\bar{u}_{\ell_{j,2}} = 2, v_j = 3$)*,
   - $D(v_j, y_j) = \{2, 4, 5, 6\}$ &nbsp; *(forbids sum $3$, i.e. $v_j = 2, y_j = 1$)*,
   - $D(u_{\ell_{j,3}}, y_j) = \{2, 3, 5\}$ &nbsp; *(forbids sum $4$, i.e. $u_{\ell_{j,3}} = 1, y_j = 3$)*.

4. **Remaining literal–clause and clause–clause pairs:**
   - For every $a \in L$ and $j \in \{1, \dots, m\}$ such that $D(a, v_j)$ was not set in step 3: $D(a, v_j) = \{2, 3, 4, 5\}$.
   - For every $a \in L$ and $j \in \{1, \dots, m\}$ such that $D(a, y_j)$ was not set in step 3: $D(a, y_j) = \{2, 3, 4, 5\}$.
   - For all $1 \le j < j' \le m$:
     - $D(v_j, v_{j'}) = D(v_j, y_{j'}) = D(y_j, v_{j'}) = \{2, 3, 4, 5, 6\}$,
     - $D(y_j, y_{j'}) = \{2, 4, 6\}$.

Every unordered pair $\{a, b\} \subset V$ is assigned exactly once, every entry satisfies $D(a, b) \subseteq \{1, 2, 3, 4, 5, 6\}$ and $1 \le |D(a, b)| \le 5$, and the matrix $D$ is constructed in $O((n+m)^2)$ deterministic time.

#### Completeness ($\phi$ satisfiable $\implies$ $D$ realizable by a weighted star)

Let $\alpha : \{x_1, \dots, x_n\} \to \{\mathrm{False}, \mathrm{True}\}$ satisfy $\phi$. Construct a star $S$ centered at $r$ with positive integral edge weights $w(a) := w_S(r, a)$ defined by:
- $w(d_1) = w(d_2) = 1$.
- For each $i \in \{1, \dots, n\}$: $w(x_i) = 2$ if $\alpha(x_i) = \mathrm{True}$ and $w(x_i) = 1$ otherwise; $w(\bar{x}_i) = 3 - w(x_i) \in \{1, 2\}$. Thus for every literal $\ell$, $w(u_\ell) = 2 \iff \alpha(\ell) = \mathrm{True}$ and $w(\bar{u}_\ell) = 1 \iff \alpha(\ell) = \mathrm{True}$.
- For each $j \in \{1, \dots, m\}$, since $C_j = (\ell_{j,1} \lor \ell_{j,2} \lor \ell_{j,3})$ is satisfied by $\alpha$:
  - if $\alpha(\ell_{j,1}) = \mathrm{True}$, set $(w(v_j), w(y_j)) = (1, 1)$;
  - else if $\alpha(\ell_{j,2}) = \mathrm{True}$, set $(w(v_j), w(y_j)) = (3, 1)$;
  - else ($\alpha(\ell_{j,3}) = \mathrm{True}$), set $(w(v_j), w(y_j)) = (2, 3)$.

We verify $\mathrm{dist}_S(a, b) \in D(a, b)$ for every pair:
- All pairs involving $r$: $w(a) \in D(r, a)$ directly by construction.
- $(d_1, d_2)$: $1 + 1 = 2 \in \{2\}$.
- $(d_b, a)$ for $a \in V \setminus \{r, d_1, d_2\}$: $1 + w(a) \in \{w + 1 : w \in D(r, a)\} = D(d_b, a)$.
- $(x_i, \bar{x}_i)$: $w(x_i) + (3 - w(x_i)) = 3 \in \{3\}$.
- $(a, b)$ for $a, b \in L$ on distinct variables: $w(a) + w(b) \in \{1,2\} + \{1,2\} = \{2, 3, 4\} = D(a, b)$.
- $(u_{\ell_{j,1}}, v_j)$: $w(u_{\ell_{j,1}}) + w(v_j) \in \{2,3,4,5\}$; it equals $2$ only when $w(u_{\ell_{j,1}}) = 1$ and $w(v_j) = 1$, which cannot occur because $w(v_j) = 1$ is chosen only when $\alpha(\ell_{j,1}) = \mathrm{True}$ ($w(u_{\ell_{j,1}}) = 2$). Hence the sum lies in $\{3, 4, 5\}$.
- $(\bar{u}_{\ell_{j,2}}, v_j)$: $w(\bar{u}_{\ell_{j,2}}) + w(v_j) \in \{2,3,4,5\}$; it equals $5$ only when $w(\bar{u}_{\ell_{j,2}}) = 2$ and $w(v_j) = 3$, which cannot occur because $w(v_j) = 3$ is chosen only when $\alpha(\ell_{j,2}) = \mathrm{True}$ ($w(\bar{u}_{\ell_{j,2}}) = 1$). Hence the sum lies in $\{2, 3, 4\}$.
- $(v_j, y_j)$: $(w(v_j), w(y_j)) \in \{(1, 1), (3, 1), (2, 3)\}$, whose sums are $\{2, 4, 5\} \subseteq \{2, 4, 5, 6\}$.
- $(u_{\ell_{j,3}}, y_j)$: since $w(u_{\ell_{j,3}}) \in \{1, 2\}$ and $w(y_j) \in \{1, 3\}$, the sum lies in $\{2, 3, 4, 5\}$ and equals $4$ only when $(w(u_{\ell_{j,3}}), w(y_j)) = (1, 3)$, which cannot occur because $w(y_j) = 3$ is chosen only when $\alpha(\ell_{j,3}) = \mathrm{True}$ ($w(u_{\ell_{j,3}}) = 2$). Hence the sum lies in $\{2, 3, 5\}$.
- Remaining $(a, v_j)$ and $(a, y_j)$ with $a \in L$: sums lie in $\{1,2\} + \{1,2,3\} = \{2,3,4,5\}$ and $\{1,2\} + \{1,3\} = \{2,3,4,5\}$, respectively.
- $(v_j, v_{j'})$, $(v_j, y_{j'})$, $(y_j, v_{j'})$ for $j < j'$: sums lie in $\{2,3,4,5,6\} = D$.
- $(y_j, y_{j'})$ for $j < j'$: sums lie in $\{1,3\} + \{1,3\} = \{2, 4, 6\} = D$.

Thus $S$ realizes $D$.

#### Soundness ($D$ realizable by a weighted star $\implies$ $\phi$ satisfiable)

Let $S$ be any weighted star realizing $D$ (even allowing arbitrary positive real edge weights; non-negative real weights also fail the center check below because $d_S(c, d_b) \in D(c, d_b) \subseteq \{2, 3, 4\}$).

1. **Unique center $r$:** Suppose for contradiction that the center $c$ of $S$ is not $r$.
   - If $c \notin \{r, d_1, d_2\}$, then $\mathrm{dist}_S(c, d_1) \in D(c, d_1) \subseteq \{2, 3, 4\}$ and $\mathrm{dist}_S(c, d_2) \in D(c, d_2) \subseteq \{2, 3, 4\}$, so $\mathrm{dist}_S(d_1, d_2) = \mathrm{dist}_S(c, d_1) + \mathrm{dist}_S(c, d_2) \ge 4 \notin \{2\} = D(d_1, d_2)$, a contradiction.
   - If $c = d_1$, then $\mathrm{dist}_S(r, d_2) = \mathrm{dist}_S(d_1, r) + \mathrm{dist}_S(d_1, d_2) = 1 + 2 = 3 \notin \{1\} = D(r, d_2)$, a contradiction.
   - If $c = d_2$, then symmetrically $\mathrm{dist}_S(r, d_1) = 1 + 2 = 3 \notin \{1\} = D(r, d_1)$, a contradiction.

   Hence $c = r$, and every leaf weight $w(a) := w_S(r, a) = \mathrm{dist}_S(r, a)$ lies in $D(r, a) \subseteq \{1, 2, 3\}$.

2. **Consistent truth assignment:** For each $i \in \{1, \dots, n\}$, $w(x_i), w(\bar{x}_i) \in \{1, 2\}$ and $w(x_i) + w(\bar{x}_i) \in D(x_i, \bar{x}_i) = \{3\}$, so $w(\bar{x}_i) = 3 - w(x_i)$. Define $\alpha(x_i) = \mathrm{True}$ if $w(x_i) = 2$ and $\alpha(x_i) = \mathrm{False}$ if $w(x_i) = 1$. Then for every literal $\ell$, $w(u_\ell) = 2 \iff \alpha(\ell) = \mathrm{True}$ and $w(\bar{u}_\ell) = 1 \iff \alpha(\ell) = \mathrm{True}$.

3. **Every clause is satisfied:** Fix any $j \in \{1, \dots, m\}$. We have $w(v_j) \in \{1, 2, 3\}$ and $w(y_j) \in \{1, 3\}$:
   - **Case $w(v_j) = 1$:** $w(u_{\ell_{j,1}}) + 1 \in D(u_{\ell_{j,1}}, v_j) = \{3, 4, 5\}$ rules out $w(u_{\ell_{j,1}}) = 1$, so $w(u_{\ell_{j,1}}) = 2$, hence $\alpha(\ell_{j,1}) = \mathrm{True}$.
   - **Case $w(v_j) = 3$:** $w(\bar{u}_{\ell_{j,2}}) + 3 \in D(\bar{u}_{\ell_{j,2}}, v_j) = \{2, 3, 4\}$ rules out $w(\bar{u}_{\ell_{j,2}}) = 2$, so $w(\bar{u}_{\ell_{j,2}}) = 1$, hence $\alpha(\ell_{j,2}) = \mathrm{True}$.
   - **Case $w(v_j) = 2$:** $2 + w(y_j) \in D(v_j, y_j) = \{2, 4, 5, 6\}$ rules out $w(y_j) = 1$ (since $2 + 1 = 3$), so $w(y_j) = 3$. Then $w(u_{\ell_{j,3}}) + 3 \in D(u_{\ell_{j,3}}, y_j) = \{2, 3, 5\}$ rules out $w(u_{\ell_{j,3}}) = 1$ (since $1 + 3 = 4$), so $w(u_{\ell_{j,3}}) = 2$, hence $\alpha(\ell_{j,3}) = \mathrm{True}$.

In all three cases, $C_j$ is satisfied by $\alpha$. Therefore $\phi$ is satisfiable. $\square$

## Remarks

- Every distance set $D(a, b)$ has size between $1$ and $5$ (fitting $|D_{a,b}| \le 5$). It is even possible to note that $k = 5$ is tight for this clause-gadget design because any two independent 3-valued leaves $v_j, v_{j'}$ satisfy $|S_j + S_{j'}| \ge 3 + 3 - 1 = 5$. Thus `k = 3, 4` on weighted stars require a different argument (either a more restricted CSP over `{1, 2, 3}` with forbidden pair-sums $x_u + x_v \ne t_{u,v}$, or a polynomial-time algorithm).
- Computational verification: `python3 targets/bar-noy-mfcs2022.13-5setdr-stars/verify.py` uses exact integer arithmetic only (zero floats) and verifies: (1) all $2^3 = 8$ polarity combinations of a single clause, (2) multi-clause SAT and UNSAT `3-SAT` instances (including exhaustive center search over all vertices $c \in V$ on small instances and formal center-elimination checks on larger ones), (3) exact matrix validity ($1 \le |D_{a,b}| \le 5$, $D_{a,b} \subseteq \{1,\dots,6\}$, $D_{a,a}=\{0\}$, symmetry, no duplicates), and (4) complete realization check for the completeness witness of every tested satisfying assignment.
