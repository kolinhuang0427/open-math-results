# Counterexample: Nonnegative-Weight `(2k-2)`-Trail vs `LPA(k)` (`arXiv:1512.01781v1` §4.1)

**Target:** `singh-zenklusen-1512.01781-nonneg-2k-2-trail`
**Primary source:** Mohit Singh and Rico Zenklusen, *"$k$-Trails: Recognition, Complexity, and Approximations"*, `arXiv:1512.01781v1` (6 Dec 2015; *IPCO 2016* `doi:10.1007/978-3-319-33461-5_10`; *Math. Program.* 2018 `doi:10.1007/s10107-017-1113-z`), Section 4.1 (`main.tex` L1825–1828):

> "Thus, for nonnegative weights, it remains open whether one can efficiently compute a $(2k-1)$-trail [apparent typo for $(2k-2)$-trail, since Theorem `thm:weighted` at L1637 already computes a $(2k-1)$-trail of weight $\le \mathrm{OPT}_{\mathrm{LPA}(k)}$ even for arbitrary weights] whose weight is no more than the weight of a cheapest solution of $\mathrm{LPA}$ for degree $k$."

**Result (Complete Disproof for ALL $k \ge 2$):** For **every** integer $k \ge 2$, the simple, 2-connected, Hamiltonian **fan graph** $F_{1, 2k-1}$ (which contains a $2$-trail, and hence a $k$-trail for every $k \ge 2$) admits nonnegative edge weights for which **no** $(2k-2)$-trail contained in $F_{1, 2k-1}$ has weight $\le \mathrm{OPT}_{\mathrm{LPA}(k)}$:
1. With $\{0, 1\}$-weights (spokes weight $0$, path edges weight $1$):
   $$\mathrm{OPT}_{\mathrm{LPA}(k)} = \frac{k - 1}{k} < 1 = \mathrm{OPT}_{(2k-2)\text{-trail}}, \qquad \text{exact integrality gap} = \frac{k}{k - 1}.$$
   (For $k = 2$: gap $= 2$; for $k = 3$: gap $= 3/2$.)
2. With strictly positive integer weights (spokes weight $1$, path edges weight $2k$):
   $$\mathrm{OPT}_{\mathrm{LPA}(k)} = 4k - 3 < 4k - 2 = \mathrm{OPT}_{(2k-2)\text{-trail}}.$$

*(Honest scope note: This strictly refutes the $\mathrm{LPA}(k)$ rounding/upper-bound question verbatim at `main.tex` L1825–1828 (corrected for the `2k-1 -> 2k-2` typo). It does **not** refute Sebő's separate 2015 conjecture at `main.tex` L408–414 comparing a poly-time $(2k-2)$-trail against the cheapest **integral $k$-trail** $\mathrm{OPT}_{k\text{-trail}}$, since on $F_{1,2k-1}$ we have $\mathrm{OPT}_{k\text{-trail}} = \mathrm{OPT}_{(2k-2)\text{-trail}}$.)*

---

## 1. Construction

Fix any integer $k \ge 2$. Let $G_k = F_{1, 2k-1} = (V, E)$ be the **fan graph** on $2k$ vertices $V = \{0, 1, \dots, 2k - 1\}$ with:
- **Spokes** $E_{\mathrm{sp}} := \{e_i = \{0, i\} : i = 1, \dots, 2k - 1\}$ ($2k - 1$ edges), and
- **Path edges** $E_{\mathrm{pa}} := \{p_i = \{i, i + 1\} : i = 1, \dots, 2k - 2\}$ ($2k - 2$ edges).

Notice $G_k$ is simple, $2$-connected, and contains the Hamiltonian path $0 - 1 - 2 - \dots - (2k - 1)$ (a $2$-trail, hence a $k$-trail for every $k \ge 2$). Vertex degrees in $G_k$ are:
$$\deg_E(0) = 2k - 1, \qquad \deg_E(1) = \deg_E(2k - 1) = 2, \qquad \deg_E(i) = 3 \quad (2 \le i \le 2k - 2).$$

Consider two nonnegative weight functions $w : E \to \mathbb{Z}_{\ge 0}$:
- **Weight A ($\{0, 1\}$-weights):** $w_A(e) = 0$ for $e \in E_{\mathrm{sp}}$, $w_A(e) = 1$ for $e \in E_{\mathrm{pa}}$.
- **Weight B (strictly positive weights):** $w_B(e) = 1$ for $e \in E_{\mathrm{sp}}$, $w_B(e) = 2k$ for $e \in E_{\mathrm{pa}}$.

---

## 2. Auxiliary Graph $G_k'$ and Exact `LPA(k)` Solution

Following `main.tex` §4 (`Property \ref{prop:eqAux2}` and `LPA`, L1583–1626):
- For each $v \in V$, create a vertex set $V_v'$ of size $\deg_E(v)$ (one copy per edge incident to $v$), and place a complete graph $K_v$ on $V_v'$ with edge weight $0$.
  Explicitly:
  - $V_0' = \{u_1, \dots, u_{2k-1}\}$ (size $2k - 1$),
  - $V_1' = \{a_{1,0}, a_{1,2}\}$ (size $2$, single edge $f_1 = \{a_{1,0}, a_{1,2}\}$),
  - $V_{2k-1}' = \{a_{2k-1,0}, a_{2k-1,2k-2}\}$ (size $2$, single edge $f_{2k-1} = \{a_{2k-1,0}, a_{2k-1,2k-2}\}$),
  - $V_i' = \{a_{i,0}, a_{i,i-1}, a_{i,i+1}\}$ for $2 \le i \le 2k - 2$ (size $3$, edges $f_i^- = \{a_{i,0}, a_{i,i-1}\}$, $f_i^+ = \{a_{i,0}, a_{i,i+1}\}$, and $\{a_{i,i-1}, a_{i,i+1}\}$).
  Total vertices: $|V'| = \sum_{v \in V} \deg_E(v) = 2|E| = 2(4k - 3) = 8k - 6$.
- $\bar{E}$ contains one weight-$w(e)$ copy of each edge $e \in E$:
  - spoke $e_i = \{u_i, a_{i,0}\}$ ($1 \le i \le 2k - 1$),
  - path edge $p_i = \{a_{i,i+1}, a_{i+1,i}\}$ ($1 \le i \le 2k - 2$).

Define the shared forest $F_0 \subseteq E'$ consisting of:
- all $2k - 1$ spokes $e_1, \dots, e_{2k-1}$,
- the $2k - 3$ clique edges $\{u_2, u_3\}, \{u_3, u_4\}, \dots, \{u_{2k-2}, u_{2k-1}\} \in K_0$,
- the edge $f_1 \in K_1$, the edge $f_{2k-1} \in K_{2k-1}$, and both edges $f_i^-, f_i^+ \in K_i$ for every $2 \le i \le 2k - 2$.

Count edges in $F_0$:
$$|F_0| = (2k - 1) + (2k - 3) + 1 + 1 + 2(2k - 3) = 8k - 8 = |V'| - 2.$$
Moreover, $F_0$ is acyclic and has **exact two connected components**:
- $C_1 := \{u_1, a_{1,0}, a_{1,2}\}$ (a path $u_1 - a_{1,0} - a_{1,2}$), and
- $C_2 := V' \setminus C_1$ (the path $u_2 - u_3 - \dots - u_{2k-1}$ with the star $a_{i,0}$ and its incident path-edge stubs attached at each $u_i$, $2 \le i \le 2k - 1$).

Therefore, adding any single edge between $C_1$ and $C_2$ yields a spanning tree of $G_k'$:
- $T_1 := F_0 \cup \{\{u_1, u_2\}\}$ (uses $0$ path edges, $|T_1 \cap K_0| = 2k - 2$),
- $T_2 := F_0 \cup \{p_1\}$ where $p_1 = \{a_{1,2}, a_{2,1}\}$ (uses $1$ path edge $p_1$, $|T_2 \cap K_0| = 2k - 3$).

Set
$$x := \frac{1}{k}\,\mathbf{1}_{T_1} + \frac{k - 1}{k}\,\mathbf{1}_{T_2}.$$

**Verification of all `LPA(k)` constraints:**
1. **Spanning tree polytope:** Since $T_1, T_2$ are spanning trees of $G_k'$ and $\frac{1}{k}, \frac{k-1}{k} \ge 0$ sum to $1$, $x$ lies in the convex hull of spanning trees of $G_k'$, so $x(E') = |V'| - 1$, $x(E'(S)) \le |S| - 1$ for **every** non-empty $S \subseteq V'$, and $x_e \in [0, 1]$ for all $e \in E'$.
2. **Degree constraints $x(\delta_{E'}(V_v')) + k\,x(E'(V_v')) \le k \cdot \deg_E(v)$:**
   - $v = 0$ ($\deg_E = 2k - 1$): $x(\delta(V_0')) = 2k - 1$, and $x(E'(V_0')) = (2k - 3) + \frac{1}{k} = 2k - 3 + \frac{1}{k}$. LHS $= (2k - 1) + k(2k - 3) + 1 = k(2k - 1) = k \cdot \deg_E(0)$ (exact equality!).
   - $v = 1$ ($\deg_E = 2$): $x(\delta(V_1')) = 1 + \frac{k-1}{k}$, $x(E'(V_1')) = 1$. LHS $= k + 2 - \frac{1}{k} \le 2k$ since $k - 2 + \frac{1}{k} = \frac{(k-1)^2}{k} \ge 0$.
   - $v = 2$ ($\deg_E = 3$): $x(\delta(V_2')) = 1 + \frac{k-1}{k}$, $x(E'(V_2')) = 2$. LHS $= 2k + 2 - \frac{1}{k} < 3k$ for all $k \ge 2$.
   - $3 \le v \le 2k - 2$ ($\deg_E = 3$): $x(\delta(V_v')) = 1$, $x(E'(V_v')) = 2$. LHS $= 2k + 1 < 3k$ for all $k \ge 2$.
   - $v = 2k - 1$ ($\deg_E = 2$): $x(\delta(V_{2k-1}')) = 1$, $x(E'(V_{2k-1}')) = 1$. LHS $= k + 1 < 2k$ for all $k \ge 2$.
3. **Objective value of $x$:**
   - Under Weight A ($w_A$): $w_A(x) = \frac{k - 1}{k}$.
   - Under Weight B ($w_B$): $w_B(x) = (2k - 1) \cdot 1 + \frac{k - 1}{k} \cdot 2k = 4k - 3$.

---

## 3. Exact `LPA(k)` Optimality (3-Line Dual Lower Bound)

Let $y$ be **any** feasible solution of `LPA(k)` on $G_k'$, and write $S := y(\bar{E}_{\mathrm{sp}})$ and $P := y(\bar{E}_{\mathrm{pa}})$.
By the subtour constraints on each $V_i'$ ($1 \le i \le 2k - 1$), $y(E'(V_i')) \le |V_i'| - 1$. Since $|V'| = (2k - 1) + \sum_{i=1}^{2k-1} |V_i'|$ and $y(E') = |V'| - 1$, we get:
$$y(E'(V_0')) + S + P = y(E') - \sum_{i=1}^{2k-1} y(E'(V_i')) \ge (|V'| - 1) - \sum_{i=1}^{2k-1}(|V_i'| - 1) = 4k - 3.$$
Multiplying by $k$ and subtracting the degree constraint $S + k\,y(E'(V_0')) \le k(2k - 1)$ at $v = 0$ yields:
$$(k - 1)S + kP \ge k(4k - 3) - k(2k - 1) = 2k(k - 1).$$
Since each spoke has $y_e \le 1$, we have $S \le 2k - 1$. Therefore:
- **Weight A:** $kP \ge 2k(k - 1) - (k - 1)(2k - 1) = k - 1 \implies w_A(y) = P \ge \frac{k - 1}{k}$.
- **Weight B:** $w_B(y) = S + 2kP = 2\bigl((k-1)S + kP\bigr) - (2k - 3)S \ge 4k(k - 1) - (2k - 3)(2k - 1) = 4k - 3$.

Hence $\mathrm{OPT}_{\mathrm{LPA}(k)}(G_k, w_A) = \frac{k - 1}{k}$ and $\mathrm{OPT}_{\mathrm{LPA}(k)}(G_k, w_B) = 4k - 3$ **exactly**.

---

## 4. Exact $(2k - 2)$-Trail Lower Bound

Let $\hat{G} = (V, \hat{E})$ be **any** $(2k - 2)$-trail contained in $G_k$ ($\hat{E} \subseteq E$). Since $\hat{G}$ is connected on $|V| = 2k$ vertices, $|\hat{E}| \ge 2k - 1$.

**Claim:** $\hat{E} \cap E_{\mathrm{pa}} \ne \emptyset$ (i.e., $\hat{G}$ contains at least one path edge).

*Proof.* Suppose for contradiction $\hat{E} \subseteq E_{\mathrm{sp}}$. Since $\hat{G}$ is connected on $2k$ vertices, $\hat{G}$ must equal the entire star $K_{1, 2k-1}$. By definition (`main.tex` L165–176), there exist a connected graph $H = (W, F)$ with maximum degree $\le 2k - 2$ and an onto map $\phi : W \to V$ such that for all $u, v \in V$, the number of edges in $H$ mapping to $\{u, v\}$ equals the number of edges in $K_{1, 2k-1}$ between $u$ and $v$. In particular:
- No edge of $H$ connects two vertices in $\phi^{-1}(0)$, or connects $\phi^{-1}(i)$ to $\phi^{-1}(j)$ for $1 \le i, j \le 2k - 1$.
- For each $i \in \{1, \dots, 2k - 1\}$, **exactly one** edge $h_i \in F$ connects $\phi^{-1}(0)$ to $\phi^{-1}(i)$.

Since every edge of $H$ is one of $h_1, \dots, h_{2k-1}$, no path in $H$ can connect two distinct vertices of $\phi^{-1}(0)$: any path leaving $w \in \phi^{-1}(0)$ crosses some $h_i$ into $\phi^{-1}(i)$, where $h_i$ is the **only** edge exiting $\phi^{-1}(i)$. Since $H$ is connected and $\phi$ is onto, $|\phi^{-1}(0)| = 1$. Its sole vertex $w_0 \in \phi^{-1}(0)$ is incident to all $2k - 1$ distinct edges $h_1, \dots, h_{2k-1}$, so $\deg_H(w_0) \ge 2k - 1 > 2k - 2$, a contradiction. $\square$

Consequently, every $(2k - 2)$-trail $\hat{G} = (V, \hat{E})$ in $G_k$ satisfies $|\hat{E} \cap E_{\mathrm{pa}}| \ge 1$ and $|\hat{E}| \ge 2k - 1$, giving:
- **Weight A:** $w_A(\hat{E}) = |\hat{E} \cap E_{\mathrm{pa}}| \ge 1 > \frac{k - 1}{k} = \mathrm{OPT}_{\mathrm{LPA}(k)}(G_k, w_A)$.
- **Weight B:** $w_B(\hat{E}) \ge 2k \cdot 1 + 1 \cdot (2k - 2) = 4k - 2 > 4k - 3 = \mathrm{OPT}_{\mathrm{LPA}(k)}(G_k, w_B)$.

Both lower bounds are **attained** by the spanning tree $\hat{E} = (E_{\mathrm{sp}} \setminus \{e_1\}) \cup \{p_1\}$ (where vertex $0$ has degree $2k - 2$, vertex $2$ has degree $2$, and all other vertices have degree $1$, so $\hat{G}$ is already a $(2k - 2)$-tree with exact weights $w_A(\hat{E}) = 1$ and $w_B(\hat{E}) = (2k - 2) \cdot 1 + 2k = 4k - 2$). *(And $E_{\mathrm{sp}} \cup \{p_1\}$, certified by $T_2$, is also a $(2k - 2)$-trail with $w_A = 1, w_B = 4k - 1$.)*

---

## 5. Verification

Run `.venv/bin/python -B -W error -u targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/verify.py` (pure Python stdlib, exact `fractions.Fraction`, zero floats). It checks $G_k = F_{1, 2k-1}$ for all $k = 2, \dots, 20$ (exact spanning trees $T_1, T_2$, exact `Fraction` `LPA(k)` constraints, exact dual optimality bounds, explicit $(2k-2)$-trail attainment, 2-connectivity, Hamiltonicity), plus exhaustive checking of **all** $2^{|V'|}$ subtour constraints ($2^{10}$ subsets) and **all** $2^{|E|} = 32$ subgraphs for $k = 2$.
