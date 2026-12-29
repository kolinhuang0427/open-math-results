# Proof: `PSPACE`-Completeness of `Either-Local-Same` on Exact `3CNF`

## 1. Main Theorem

We adopt the exact definitions from Burke (`arXiv:1401.3687v2`, `eightQBFGamesArXivVersion.tex`, L254–262, L284, L457; published as *INTEGERS* **15A**, 2015, Paper A3, `doi:10.5281/zenodo.10428946`, which renames *"blatantly false"* to *"casually false"* with the identical inductive definition). A CNF formula $\psi = \bigwedge_{i} C_i$ (where each clause $C_i$ is a disjunction of literals) under a partial Boolean assignment $\rho$ is **blatantly false** (casually false) if and only if some clause $C_i$ has every literal assigned `False` (`F`) by $\rho$. (In particular, an empty conjunction is never blatantly false.)

Under the **`same`** goal in **`Either-Local-Same`**, two players alternate assigning `T` or `F` to the next unassigned variable $x_0, x_1, \dots, x_{m-1}$ in index order without making the resulting formula blatantly false; the first player with no legal move loses (normal play). A formula is in **`3CNF`** if it is a CNF formula with **up to three literals per clause**, and in **exact `3CNF`** if every clause is a disjunction of **exactly three literals over pairwise distinct variables**.

**Theorem 1.** **`Either-Local-Same`** is **`PSPACE`-complete** even restricted to **exact `3CNF`** formulas (and hence on `≤3`-CNF).

*(Scope note: the published Version of Record `INTEGERS 15A` (2015) Paper A3 already proves `PSPACE`-completeness on `2-CNF` for `By-Player-Anywhere-Same` [`Theorem 1`, pp. 8–9] and `Either-Anywhere-Same` [`Theorem 4`, p. 12], while proving only `4-CNF` for `Either-Local-Same` [`Table 1` p. 6, `Theorem 3` p. 11, `§9` p. 14] and leaving tightening open [`§10.2` p. 15]. Theorem 1 closes the `4-CNF → exact 3-CNF` gap for `Either-Local-Same`. Section 4 records only a non-claimed cleanup remark for pre-colored vertices in VoR Theorems 1 and 4.)*

---

## 2. `PSPACE` Membership

For `Either-Local-Same` on a CNF formula $\psi$ over $m$ variables, every move strictly decreases the number of unassigned variables by $1$, so every play terminates in at most $m$ moves. Checking whether a partial assignment makes $\psi$ blatantly false takes $O(|\psi|)$ time (scan each clause to check whether all of its literals are assigned `F`). Standard recursive minimax evaluation (alternating search over legal moves to depth $\le m$) uses $O(m \cdot |\psi|)$ space, so deciding whether the first player (Even) has a winning strategy lies in `PSPACE`.

---

## 3. `PSPACE`-Hardness: `Either-Local-Same` on Exact `3CNF`

We give a polynomial-time many-one reduction from **`Q3SAT`**:
$$\Phi \;=\; \exists x_0 \forall x_1 \exists x_2 \forall x_3 \cdots Q_{n-1} x_{n-1}\; \bigwedge_{i=0}^{c-1} \varphi_i,$$
where $Q_k = \exists$ for even $k$ and $Q_k = \forall$ for odd $k$, and each clause $\varphi_i$ is a disjunction of $3$ literals over pairwise distinct variables. `Q3SAT` is `PSPACE`-complete (`[SM73]`, matching the quantifier alternation convention of `1401.3687v2` L201; note any tautological clause containing both $x_k$ and $\bar{x}_k$ may be discarded in polynomial time without changing truth value).

### 3.1 Construction

If $c = 0$, $\Phi$ is vacuously true; output a single unused variable $x_0$ with the empty conjunction (Even assigns $x_0 = T$ and wins).

Assume $c \ge 1$. For each clause $\varphi_i$, order its literals by increasing variable index:
$$\varphi_i = (\ell_{i,1} \lor \ell_{i,2} \lor \ell_{i,3}), \qquad \mathrm{idx}(\ell_{i,1}) < \mathrm{idx}(\ell_{i,2}) < \mathrm{idx}(\ell_{i,3}) \le n-1.$$
(Here $\mathrm{idx}(x_k) = \mathrm{idx}(\bar{x}_k) = k$.)

Let $n_0 := \lceil n/2 \rceil$, so $2n_0 \ge n$ is even. Partition $\{0, \dots, c-1\}$ into:
- $I_{\mathrm{even}} := \{i : \mathrm{idx}(\ell_{i,3}) \text{ is even}\}$,
- $I_{\mathrm{odd}} := \{i : \mathrm{idx}(\ell_{i,3}) \text{ is odd}\}$.

Define the total number of variables
$$M := 2(n_0 + 2c) + 1.$$
Note that $M$ is **odd**, so the final variable $x_{M-1}$ has even index $M - 1 = 2(n_0 + 2c)$.

For each $i \in I_{\mathrm{odd}}$, designate two fresh **even-indexed** variables:
$$z_i := x_{2(n_0 + i)}, \qquad w_i := x_{2(n_0 + c + i)}.$$
These indices are all pairwise distinct, strictly greater than $n - 1$, strictly less than $M - 1$, and satisfy $\mathrm{idx}(z_i) < \mathrm{idx}(w_i)$.

Construct the CNF formula $\psi$ over $x_0, \dots, x_{M-1}$ as the conjunction of:
- for each $i \in I_{\mathrm{even}}$: the original clause $\varphi_i$ unchanged;
- for each $i \in I_{\mathrm{odd}}$: the three clauses
  $$G_i \;:=\; (\ell_{i,1} \lor \ell_{i,2} \lor z_i) \;\land\; (\bar{z}_i \lor \ell_{i,3} \lor w_i) \;\land\; (\bar{z}_i \lor \ell_{i,3} \lor \bar{w}_i).$$

**Remark (handling input clauses of size $1$ or $2$).** If an input `3-QBF` instance also contains non-tautological clauses of size $1$ or $2$ ending at an odd index, replace $(\ell_1 \lor \ell_2)$ by $(\ell_1 \lor \ell_2 \lor w_i) \land (\ell_1 \lor \ell_2 \lor \bar{w}_i)$, and replace $(\ell_1)$ by $(\ell_1 \lor z_i \lor w_i) \land (\ell_1 \lor z_i \lor \bar{w}_i) \land (\ell_1 \lor \bar{z}_i \lor w_i) \land (\ell_1 \lor \bar{z}_i \lor \bar{w}_i)$ (with fresh even $z_i, w_i$ as above); the exact same proof applies.

**Exact `3CNF` and size:** Every clause in $\psi$ contains exactly $3$ literals over pairwise distinct variables (for $G_i$: $\mathrm{idx}(\ell_{i,1}) < \mathrm{idx}(\ell_{i,2}) < n \le \mathrm{idx}(z_i)$, and $\mathrm{idx}(\ell_{i,3}) < n \le \mathrm{idx}(z_i) < \mathrm{idx}(w_i)$). Moreover $M = O(n + c)$ and $\psi$ has at most $3c$ clauses, so the reduction runs in polynomial time.

### 3.2 Correctness

In `Either-Local-Same`, players strictly alternate assigning $x_0, x_1, \dots, x_{M-1}$: the first player (**Even**) assigns every even-indexed variable, and the second player (**Odd**) assigns every odd-indexed variable. Notice that every clause of $\psi$ has its **largest** variable index **even**:
- for $i \in I_{\mathrm{even}}$, $\max\mathrm{idx}(\varphi_i) = \mathrm{idx}(\ell_{i,3})$ is even;
- for $i \in I_{\mathrm{odd}}$, the largest indices of the three clauses of $G_i$ are $\mathrm{idx}(z_i)$ and $\mathrm{idx}(w_i)$, both even.

Consequently, **Odd can never create a blatantly false clause**: assigning an odd-indexed variable always leaves at least one higher-indexed (even) variable unassigned in every clause containing it. Therefore, Odd has both choices (`T` and `F`) legally available on every odd turn $k < M$. In particular, at every turn $k \in \{0, \dots, n-1\}$ where $k$ is odd, Odd plays freely, matching the universal quantifier $\forall x_k$.

Now fix any complete assignment $\rho : \{x_0, \dots, x_{n-1}\} \to \{T, F\}$ reached after the first $n$ turns (assuming Even did not already lose on some clause $\varphi_i$ with $i \in I_{\mathrm{even}}$).

**Claim 1 ($\Phi$ is true $\implies$ Even wins `Either-Local-Same` on $\psi$).**
Suppose Even has a winning strategy $S$ in $\Phi$. In $\psi$, Even follows $S$ on every even variable $x_k$ with $k < n$. Since $S$ ensures every clause $\varphi_i$ evaluates to $T$ under the resulting assignment $\rho$ on $\{x_0, \dots, x_{n-1}\}$:
- For every $i \in I_{\mathrm{even}}$, $\varphi_i$ is satisfied by $\rho$ and therefore never becomes blatantly false on turn $\mathrm{idx}(\ell_{i,3})$ (or at any earlier turn).
- At turn $2(n_0 + i)$ for each $i \in I_{\mathrm{odd}}$, Even assigns $z_i$ as follows:
  - if at least one of $\ell_{i,1}, \ell_{i,2}$ evaluates to $T$ under $\rho$, Even sets $z_i := F$ (then $(\ell_{i,1} \lor \ell_{i,2} \lor z_i)$ is already satisfied by $\ell_{i,1}$ or $\ell_{i,2}$, and both $(\bar{z}_i \lor \ell_{i,3} \lor w_i)$ and $(\bar{z}_i \lor \ell_{i,3} \lor \bar{w}_i)$ are satisfied by $\bar{z}_i = T$);
  - otherwise, $\ell_{i,1} = \ell_{i,2} = F$ under $\rho$, so since $\rho \models \varphi_i$ we must have $\ell_{i,3} = T$ under $\rho$; Even sets $z_i := T$ (then $(\ell_{i,1} \lor \ell_{i,2} \lor z_i)$ is satisfied by $z_i = T$, and both $(\bar{z}_i \lor \ell_{i,3} \lor w_i)$ and $(\bar{z}_i \lor \ell_{i,3} \lor \bar{w}_i)$ are already satisfied by $\ell_{i,3} = T$).
- At turn $2(n_0 + c + i)$ for each $i \in I_{\mathrm{odd}}$, all three clauses of $G_i$ are already satisfied (true), so Even sets $w_i := T$ safely.
- At every remaining even turn (unused variables, including $x_{M-1}$), Even sets the variable to $T$ safely.

Since all $M$ variables are assigned with no blatantly false clause created, Even makes the final move on $x_{M-1}$ (as $M$ is odd), leaving Odd with no legal move. Thus Even wins.

**Claim 2 ($\Phi$ is false $\implies$ Odd wins `Either-Local-Same` on $\psi$).**
Suppose Odd has a winning strategy $T$ in $\Phi$. In $\psi$, Odd follows $T$ on every odd variable $x_k$ with $k < n$ (always legal because Odd can never create a blatantly false clause), and plays arbitrarily (say `T`) on all odd variables $x_k$ with $k \ge n$.

Suppose for contradiction that Even survives all $M$ turns without losing. Then the play determines a complete assignment $\rho$ on $\{x_0, \dots, x_{n-1}\}$ consistent with Odd's strategy $T$, and extends it to $z_i, w_i$ for all $i \in I_{\mathrm{odd}}$ without making any clause of $\psi$ blatantly false. Since $T$ is a winning strategy for Odd in $\Phi$, some clause $\varphi_{i^*}$ evaluates to $F$ under $\rho$.
- If $i^* \in I_{\mathrm{even}}$, then $\varphi_{i^*}$ itself is a clause of $\psi$ and all three of its literals are assigned `F` under $\rho$, so $\psi$ is blatantly false — contradiction.
- If $i^* \in I_{\mathrm{odd}}$, then $\ell_{i^*,1}, \ell_{i^*,2}, \ell_{i^*,3}$ are all assigned `F` under $\rho$.
  - If $z_{i^*}$ was assigned `F`, then $(\ell_{i^*,1} \lor \ell_{i^*,2} \lor z_{i^*})$ has all three literals `F` (blatantly false) — contradiction.
  - If $z_{i^*}$ was assigned `T`, then $\bar{z}_{i^*} = F$ and $\ell_{i^*,3} = F$. Whatever value is assigned to $w_{i^*}$, one of $(\bar{z}_{i^*} \lor \ell_{i^*,3} \lor w_{i^*})$ (if $w_{i^*} = F$) or $(\bar{z}_{i^*} \lor \ell_{i^*,3} \lor \bar{w}_{i^*})$ (if $w_{i^*} = T$) has all three literals `F` (blatantly false) — contradiction.

Thus Even must lose on or before turn $M-1$, so Odd wins. This proves Theorem 1. $\blacksquare$

---

## 4. Non-Claimed Remark: Pre-Colored Cleanup for VoR Theorems 1 and 4

The published VoR (`INTEGERS 15A`, 2015, Paper A3) already establishes `PSPACE`-completeness on `2-CNF` for both `By-Player-Anywhere-Same` (`Theorem 1`, pp. 8–9) and `Either-Anywhere-Same` (`Theorem 4`, p. 12), via reductions from `Snort` (`[Sch78]`) and `Proper 2-Coloring` (`[BBD13]`), respectively. As a minor remark (not claimed as a new theorem), when an input graph $G = (V, E)$ contains pre-colored Blue/Red vertices (with no invalid monochromatic/bichromatic edge), partitioning the uncolored vertices into $V_{\mathrm{dead}}$ (adjacent to both colors), $V_B$ (adjacent to Blue only), $V_R$ (adjacent to Red only), and $V_0$ (adjacent to neither) and setting $U := V_B \cup V_R \cup V_0$ gives exact move-by-move isomorphic `2-CNF` formulas:
- For `By-Player-Anywhere-Same` (`Snort`, Blue $\leftrightarrow T$, Red $\leftrightarrow F$):
  $$\psi_S(G) \;:=\; \bigwedge_{u \in V_B} (x_u) \;\land\; \bigwedge_{u \in V_R} (\bar{x}_u) \;\land\; \bigwedge_{\substack{\{u, v\} \in E \\ u, v \in U}} \bigl((x_u \lor \bar{x}_v) \land (\bar{x}_u \lor x_v)\bigr).$$
- For `Either-Anywhere-Same` (`Proper 2-Coloring`, Blue $\leftrightarrow T$, Red $\leftrightarrow F$):
  $$\psi_C(G) \;:=\; \bigwedge_{u \in V_B} (\bar{x}_u) \;\land\; \bigwedge_{u \in V_R} (x_u) \;\land\; \bigwedge_{\substack{\{u, v\} \in E \\ u, v \in U}} \bigl((x_u \lor x_v) \land (\bar{x}_u \lor \bar{x}_v)\bigr).$$

(In both cases, $V_{\mathrm{dead}}$ vertices have no legal move for either player and are omitted; the unit clauses forbid painting $V_B/V_R$ vertices with the disallowed color.)

---

## 5. Verification

Executed `.venv/bin/python -B -W error -u targets/burke-1401.3687-qbf-games-3cnf/verify.py`: zero-float AST audit passes (`AST_BAD: []`), and exact minimax game-tree evaluation confirms Theorem 1 (`Suite 1`: `17` tiny/unopt + `126` `Q3SAT` instances, `107W/13L` + `6` size-1/2 remarks), as well as the non-claimed §4 remark (`Suites 2–3`).

---

## References

- **[BBD13]** G. Beaulieu, K. G. Burke, and É. Duchêne. *Impartial coloring games.* Theoretical Computer Science, 485:49–60, 2013 (`doi:10.1016/j.tcs.2013.02.032`).
- **[Bur15]** K. Burke. *$2^3$ Quantified Boolean Formula Games and Their Complexities.* arXiv:1401.3687v2, 2014. Published in *INTEGERS* **15A** (2015), Paper A3 (`doi:10.5281/zenodo.10428946`).
- **[Sch78]** T. J. Schaefer. *On the complexity of some two-person perfect-information games.* Journal of Computer and System Sciences, 16(2):185–225, 1978 (`doi:10.1016/0022-0000(78)90045-4`).
- **[SM73]** L. J. Stockmeyer and A. R. Meyer. *Word problems requiring exponential time (Preliminary Report).* In *STOC '73*, pp. 1–9, 1973 (`doi:10.1145/800125.804029`).
