# Proof: `coNP`-Hardness of `SNS`-Existence for `$\mathcal{WB}$-preferences (no ties)`

**Source:** Dominik Peters and Edith Elkind, *Simple Causes of Complexity in Hedonic Games*, `arXiv:1507.03474v1` (IJCAI 2015), `ResultsTable.tex` L35 (`\open` entry for `$\mathcal{WB}$-preferences (no ties)` / `SNS`), citing Cechlárová & Hajduková (2004a).

## 1. Definitions

Let $N = \{1, \dots, n\}$ be a finite set of agents. In a `$\mathcal{WB}$-preference` game with **strict individual rankings** (no ties), each agent $i \in N$ has a strict total order $\succ_i$ over $N$ and evaluates any coalition $S \subseteq N$ containing $i$ lexicographically by `(worst member, best member)` in $S \setminus \{i\}$:
$$\mathrm{wb}_i(S) = \begin{cases} (i, i) & \text{if } S = \{i\}, \\ \bigl(w_i(S),\; b_i(S)\bigr) & \text{if } |S| \ge 2, \end{cases}$$
where $w_i(S) = \min_{\succ_i}(S \setminus \{i\})$ and $b_i(S) = \max_{\succ_i}(S \setminus \{i\})$. Thus $S \succ_i T$ iff either $w_i(S) \succ_i w_i(T)$, or $w_i(S) = w_i(T)$ and $b_i(S) \succ_i b_i(T)$. Note that for any pair $\{i, j\}$, $\mathrm{wb}_i(\{i, j\}) = (j, j)$.

This covers **both** standard acceptability conventions:
- **`WB_ALL_ACC`** (all other agents acceptable): $i$ is the unique minimum element of $\succ_i$.
- **`WB_UNACC`** (unacceptable agents allowed): $i$ may occupy any position in $\succ_i$ (so any coalition containing $j \prec_i i$ has $w_i(S) \prec_i i$ and is strictly worse than $\{i\}$).

**Strong Nash Stability (`SNS`, Karakaya 2011; `arXiv:1507.03474v1` `tex/2-Preliminaries.tex`):** A nonempty coalition $H \subseteq N$ *can reach* partition $\pi'$ from $\pi$ if for all $x, y \in N \setminus H$, $\pi(x) = \pi(y) \iff \pi'(x) = \pi'(y)$. Coalition $H$ **`SNS`-blocks** $\pi$ if it can reach some partition $\pi'$ with $\pi'(i) \succ_i \pi(i)$ for all $i \in H$. Partition $\pi$ is **`SNS`-stable** if no nonempty coalition `SNS`-blocks it. As in `W`-preferences, `SNS` implies `CR`, `NS`, and `IR` (taking $H = S$ forming $S$ for `CR`, $H = \{i\}$ moving to any $B \in \pi \cup \{\emptyset\}$ for `NS`, and $H = \{i\}$ forming $\{i\}$ for `IR`).

---

## 2. Membership
- **`SNS`-VERIFICATION $\in \mathsf{coNP}$:** A witness that $\pi$ is not `SNS`-stable is a pair $(H, \pi')$ checked in $O(n^2)$ time.
- **`SNS`-EXISTENCE $\in \Sigma_2^P$:** Guess a partition $\pi$ and invoke a $\mathsf{coNP}$ oracle for `SNS`-VERIFICATION.

---

## 3. Reduction from `3-UNSAT`

Let $\varphi = C_0 \land \dots \land C_{q-1}$ be a `3-CNF` formula over $x_1, \dots, x_p$ with $q \ge 2$ clauses, each $C_j = (\ell_{j,0} \lor \ell_{j,1} \lor \ell_{j,2})$.

Construct the exact same raw digraph $G_0 = (V_0, E_0)$ with pairing $\pi_0$ and subdivided digraph $G = (V, E)$ with pairing $\pi$ on $N = V = V_0 \sqcup W_{\mathrm{node}} \sqcup D_{\mathrm{node}}$ ($|N| = |V_0| + 2|E_0| = O(q^2)$, even) as follows:
1. Hubs $h_0, \dots, h_{q-1}$ paired with isolated dummies $g_0, \dots, g_{q-1}$ ($\pi_0(h_j) = g_j$).
2. For each pair of literal occurrences $(j_1, a_1), (j_2, a_2)$ with $j_1 < j_2$ and $\ell_{j_1,a_1} = \neg \ell_{j_2,a_2}$: fresh vertices $u, u'$ with $\pi_0(u) = u'$, appending $u$ to $L_{j_1,a_1}$ and $u'$ to $L_{j_2,a_2}$.
3. For any empty $L_{j,a}$: fresh $p_{j,a}, p'_{j,a}$ with $\pi_0(p_{j,a}) = p'_{j,a}$ and $L_{j,a} = [p_{j,a}]$.
4. For each $(j, a)$ with $L_{j,a} = [v_1, \dots, v_s]$ ($s \ge 1$): add path edges $h_j \to v_1 \to \dots \to v_s \to h_{(j+1) \bmod q}$ to $E_0$.
5. Subdivide each edge $e = (x, y) \in E_0$ by fresh $w_e \in W_{\mathrm{node}}$ and isolated $d_e \in D_{\mathrm{node}}$ with $\pi(w_e) = d_e$, replacing $e$ by $(x, w_e)$ and $(w_e, y)$.

Set $\mathrm{above}(i) = \{\pi(v) : (i, v) \in E\}$ for each $i \in N$. Note:
- $i \in V_0 \implies \mathrm{above}(i) = \{d_e : e = (i, y) \in E_0\} \subseteq D_{\mathrm{node}}$,
- $i = w_e$ ($e = (x, y) \in E_0$) $\implies \mathrm{above}(w_e) = \{\pi(y)\} \subseteq V_0$,
- $i \in D_{\mathrm{node}} \implies \mathrm{above}(i) = \emptyset$.

Hence the following five invariants hold:
- **(I1)** For every $i \in N$ and every pair $\{a, \pi(a)\}$, $|\{a, \pi(a)\} \cap \mathrm{above}(i)| \le 1$. (Only hubs $h_j$ have out-degree $> 1$, and their `above` sets consist of distinct $d_e \in D_{\mathrm{node}}$, whose partners $w_e \in W_{\mathrm{node}}$ are disjoint from $D_{\mathrm{node}}$.)
- **(I2)** For every $(i, v) \in E$, $(\pi(v), \pi(i)) \notin E$. (Every edge has an endpoint in $W_{\mathrm{node}}$ whose partner in $D_{\mathrm{node}}$ is isolated.)
- **(I3)** The digraph $A_{\mathrm{above}} = (N, \{(i, z) : z \in \mathrm{above}(i)\})$ is acyclic. (Every arc goes $W_{\mathrm{node}} \to V_0$ or $V_0 \to D_{\mathrm{node}}$.)
- **(I4)** For every $i \in N$, $i \notin \mathrm{above}(i)$ and $\pi(i) \notin \mathrm{above}(i)$.
- **(I5)** For every $i \in N$, $\mathrm{above}(i) \cap \mathrm{above}(\pi(i)) = \emptyset$.
  *Proof of **(I5)**:* If $i \in W_{\mathrm{node}}$ (or $D_{\mathrm{node}}$), one of $\{i, \pi(i)\}$ lies in $D_{\mathrm{node}}$ and has $\mathrm{above} = \emptyset$. If $i \in V_0$, then $\pi(i) \in V_0$ with $\pi(i) \neq i$; each $d_e \in D_{\mathrm{node}}$ corresponds to a unique edge $e = (x, y) \in E_0$ and hence lies in $\mathrm{above}(x)$ for the unique vertex $x \in V_0$. Thus $\mathrm{above}(i) \cap \mathrm{above}(\pi(i)) = \emptyset$. $\blacksquare$

Define the strict total order $\succ_i$ (best to worst) for each $i \in N$ by:
- **`WB_ALL_ACC`:** $\mathrm{above}(i) \succ_i \pi(i) \succ_i (N \setminus (\mathrm{above}(i) \cup \{\pi(i), i\})) \succ_i i$.
- **`WB_UNACC`:** $\mathrm{above}(i) \succ_i \pi(i) \succ_i i \succ_i (N \setminus (\mathrm{above}(i) \cup \{\pi(i), i\}))$.
(Within $\mathrm{above}(i)$ and within the tail, sort by vertex index.) Let $\pi_{\mathrm{pair}} = \{\{i, \pi(i)\} : i \in N\}$.

---

## 4. Proof of Correctness

**Claim A.** $\varphi$ is satisfiable $\iff$ $G$ contains a simple directed cycle $C$ of length $\ge 2$ with $|C \cap \{a, \pi(a)\}| \le 1$ for every pair $\{a, \pi(a)\}$.
*(Identical to `peters-elkind-1507.03474-wpref-sns` Claim A: subdividing preserves cycles and pair-independence bijectively, and every simple cycle of $G_0$ visits $h_0, \dots, h_{q-1}, h_0$ choosing one literal occurrence per clause with no complementary pair across distinct clauses.)*

**Claim B.** Under both `WB_ALL_ACC` and `WB_UNACC`, $\pi_{\mathrm{pair}}$ is `SNS`-stable $\iff$ $\varphi$ is unsatisfiable.

*Proof.*
**($\Leftarrow$)** Suppose $\varphi$ is satisfiable. By Claim A, let $h_0 \to h_1 \to \dots \to h_{r-1} \to h_0$ ($r \ge 2$) be a simple pair-independent directed cycle in $G$. Let $H = \{h_0, \dots, h_{r-1}\}$, and form $\pi'$ from $\pi_{\mathrm{pair}}$ by replacing each $\{h_t, \pi(h_t)\}$ with $\{h_t, \pi(h_{t+1})\}$. Then $H$ reaches $\pi'$ from $\pi_{\mathrm{pair}}$ (every non-deviator either stays in an untouched pair or is $\pi(h_t)$ whose only blockmate in both $\pi_{\mathrm{pair}}$ and $\pi'$ belongs to $H$), and each $h_t \in H$ gets $\mathrm{wb}_{h_t}(\pi') = (\pi(h_{t+1}), \pi(h_{t+1})) >_{\mathrm{lex}} (\pi(h_t), \pi(h_t)) = \mathrm{wb}_{h_t}(\pi_{\mathrm{pair}})$ since $(h_t, h_{t+1}) \in E \implies \pi(h_{t+1}) \in \mathrm{above}(h_t)$. Thus $H$ `SNS`-blocks $\pi_{\mathrm{pair}}$.

**($\Rightarrow$)** Suppose some nonempty $H \subseteq N$ `SNS`-blocks $\pi_{\mathrm{pair}}$ by reaching a partition $\pi'$ with $\mathrm{wb}_i(\pi') >_{\mathrm{lex}} (\pi(i), \pi(i))$ for all $i \in H$. Fix any $i \in H$. Since $\pi(i) \succ_i i$, we must have $|\pi'(i)| \ge 2$. We first show $\pi(i) \notin \pi'(i)$.

- **Ruling out $\pi(i) \in \pi'(i)$:** Suppose $\pi(i) \in \pi'(i)$. Because $\pi(i) \in \pi'(i) \setminus \{i\}$, we have $w_i(\pi') \preceq_i \pi(i)$. Since $\mathrm{wb}_i(\pi') >_{\mathrm{lex}} (\pi(i), \pi(i))$, we must have $w_i(\pi') = \pi(i)$ and $b_i(\pi') \succ_i \pi(i)$. Thus $\pi'(i) \setminus \{i, \pi(i)\}$ is nonempty and contained in $\mathrm{above}(i)$. Pick any $z \in \pi'(i) \setminus \{i, \pi(i)\}$, so $z \in \mathrm{above}(i)$. Note $\pi(z) \notin \{i, \pi(i)\}$ since $z \notin \{i, \pi(i)\}$.
  - *Can $z \in H$?* If $\pi(z) \in \pi'(i)$, then $\pi(z) \in \pi'(i) \setminus \{i, \pi(i)\} \subseteq \mathrm{above}(i)$, so both $z, \pi(z) \in \mathrm{above}(i)$, contradicting **(I1)**. If $\pi(z) \notin \pi'(i)$, then $\mathrm{wb}_z(\pi') >_{\mathrm{lex}} (\pi(z), \pi(z))$ forces $w_z(\pi') \succ_z \pi(z)$ (by strictness of $\succ_z$, since $\pi(z) \notin \pi'(z) \setminus \{z\}$), so both $i, \pi(i) \in \mathrm{above}(z)$, contradicting **(I1)**.
  - *Hence $z \in N \setminus H$.* If $\pi(z) \notin H$, then reachability forces $\pi(z) \in \pi'(i) \setminus \{i, \pi(i)\} \subseteq \mathrm{above}(i)$, again contradicting **(I1)**. Thus $\pi(z) \in H$.
  - *Now check $\pi(i)$:* If $\pi(i) \notin H$, then $z$ and $\pi(i)$ are both in $N \setminus H$ and share the block $\pi'(i)$ yet lie in distinct blocks of $\pi_{\mathrm{pair}}$, contradicting reachability. If $\pi(i) \in H$, then since $i \in \pi'(i) \setminus \{\pi(i)\}$ we have $w_{\pi(i)}(\pi') = i$ and therefore every member of $\pi'(i) \setminus \{i, \pi(i)\}$ satisfies $y \succ_{\pi(i)} i$, hence lies in $\mathrm{above}(\pi(i))$. In particular $z \in \mathrm{above}(i) \cap \mathrm{above}(\pi(i))$, contradicting **(I5)**!

- **Analyzing $\pi(i) \notin \pi'(i)$:** Therefore $\pi(i) \notin \pi'(i)$ for every $i \in H$. Since $\pi(i) \notin \pi'(i) \setminus \{i\}$ and $\succ_i$ is strict, $\mathrm{wb}_i(\pi') >_{\mathrm{lex}} (\pi(i), \pi(i))$ is equivalent to $w_i(\pi') \succ_i \pi(i)$, meaning $\pi'(i) \setminus \{i\} \subseteq \mathrm{above}(i)$ (and $\pi'(i) \setminus \{i\} \neq \emptyset$).
  - *No other deviator in $\pi'(i)$:* If some $z \in (\pi'(i) \setminus \{i\}) \cap H$ existed, then $z \in \mathrm{above}(i)$, so $(i, \pi(z)) \in E$. Also, since $\pi(i) \notin \pi'(i)$, we have $\pi(z) \neq i$, and since $z \in H$ we already proved $\pi(z) \notin \pi'(z) = \pi'(i)$; hence $i \in \pi'(z) \setminus \{z\} \subseteq \mathrm{above}(z)$, giving $(z, \pi(i)) \in E$. Setting $v = \pi(z)$ gives $(i, v) \in E$ and $(\pi(v), \pi(i)) \in E$, contradicting **(I2)**.
  - *Unique vacated partner:* Thus $\pi'(i) \setminus \{i\} \subseteq N \setminus H$. By reachability, all elements of $\pi'(i) \setminus \{i\}$ belong to a single pair $B_i = \{x_i, h_i\} \in \pi_{\mathrm{pair}}$. We cannot have $B_i \subseteq \pi'(i) \setminus \{i\}$, because that would put both $x_i, h_i \in \mathrm{above}(i)$, contradicting **(I1)**. By reachability, the missing element of $B_i$ must lie in $H$. Hence $\pi'(i) = \{i, x_i\}$ with $x_i \in N \setminus H$, $h_i = \pi(x_i) \in H$, and $x_i \in \mathrm{above}(i)$ (i.e., $(i, h_i) \in E$).

Note $h_i \neq i$ because $x_i = \pi(h_i) \in \mathrm{above}(i)$ whereas $\pi(i) \notin \mathrm{above}(i)$ by **(I4)**. Because the sets $\pi'(i) = \{i, \pi(h_i)\}$ are blocks of a partition $\pi'$, distinct $i, i' \in H$ have distinct $\pi(h_i) \neq \pi(h_{i'})$, hence distinct $h_i \neq h_{i'}$. Therefore $f : H \to H$, $f(i) = h_i$, is an injection — hence a fixed-point-free bijection — on the finite nonempty set $H$. Any cycle of $f$ is a simple directed cycle $C \subseteq H$ of length $\ge 2$ in $G$. Moreover, for every $h \in H$, writing $h = f(i) = h_i$ gives $\pi(h) = x_i \in N \setminus H$, so $C$ contains at most one vertex from each pair $\{a, \pi(a)\}$. By Claim A, $\varphi$ is satisfiable. $\blacksquare$

**Claim C.** Under both `WB_ALL_ACC` and `WB_UNACC`, every `CR`-stable partition $\mu \neq \pi_{\mathrm{pair}}$ is NOT `SNS`-stable.

*Proof.* Let $\mu$ be any `CR`-stable partition with $\mu \neq \pi_{\mathrm{pair}}$. Define
$$W = \{i \in N : (\pi(i), \pi(i)) >_{\mathrm{lex}} \mathrm{wb}_i(\mu)\}.$$
Observe that $i \notin W \iff \mathrm{wb}_i(\mu) \ge_{\mathrm{lex}} (\pi(i), \pi(i)) \implies w_i(\mu) \succeq_i \pi(i)$.

1. **$W \neq \emptyset$.** Suppose for contradiction that $W = \emptyset$, so $w_i(\mu) \succeq_i \pi(i)$ for every $i \in N$.
   - If some block $C \in \mu$ has $|C| \ge 3$, then for every $i \in C$ we have $|C \setminus \{i\}| \ge 2$, so there exists at least one $z_i \in C \setminus \{i, \pi(i)\}$. Since $z_i \succeq_i w_i(\mu) \succeq_i \pi(i)$ and $z_i \neq \pi(i)$, we have $z_i \in \mathrm{above}(i)$. Following $i \mapsto z_i$ inside the finite set $C$ yields a directed cycle in $A_{\mathrm{above}}$, contradicting **(I3)**.
   - Hence every block of $\mu$ has size $\le 2$. Since $\mu \neq \pi_{\mathrm{pair}}$ and $\pi_{\mathrm{pair}}$ is a perfect matching, some $i \in N$ has $\mu(i) \neq \{i, \pi(i)\}$. Since $w_i(\mu) \succeq_i \pi(i) \succ_i i$, we must have $\mu(i) = \{i, z\}$ with $z \in \mathrm{above}(i)$.
     - $i \notin D_{\mathrm{node}}$ ($\mathrm{above}(i) = \emptyset$).
     - If $i \in V_0$, then $z = d_e \in D_{\mathrm{node}}$, so $w_z(\mu) = i \prec_z w_e = \pi(z)$ (as $\mathrm{above}(z) = \emptyset$), hence $z \in W$.
     - If $i = w_e \in W_{\mathrm{node}}$ ($e = (x_0, y_0) \in E_0$), then $z = \pi(y_0) \in V_0$, and since $\mathrm{above}(z) \subseteq D_{\mathrm{node}}$ and $i \in W_{\mathrm{node}}$ (so $i \neq y_0 = \pi(z)$), we have $w_z(\mu) = i \prec_z \pi(z)$, hence $z \in W$.
   Both cases contradict $W = \emptyset$.

2. **For every $i \in W$, $\pi(i) \notin W$.** Otherwise $\mathrm{wb}_i(\{i, \pi(i)\}) = (\pi(i), \pi(i)) >_{\mathrm{lex}} \mathrm{wb}_i(\mu)$ and $\mathrm{wb}_{\pi(i)}(\{i, \pi(i)\}) = (i, i) >_{\mathrm{lex}} \mathrm{wb}_{\pi(i)}(\mu)$, so $\{i, \pi(i)\}$ `CR`-blocks $\mu$.

3. **For every $x \in N \setminus W$ with $\pi(x) \in W$, we have $\mu(x) \setminus \{x\} \subseteq W$.** Since $\pi(x) \in W$ and $\{x, \pi(x)\}$ cannot `CR`-block $\mu$, we must have $\mathrm{wb}_x(\mu) \ge_{\mathrm{lex}} (\pi(x), \pi(x))$, hence $w_x(\mu) \succeq_x \pi(x)$ (and $|\mu(x)| \ge 2$ since $\pi(x) \succ_x x$). For any $z \in \mu(x) \setminus \{x\}$, we have $z \succeq_x \pi(x)$, so either $z = \pi(x) \in W$ or $z \in \mathrm{above}(x)$. In the latter case:
   - $x \notin D_{\mathrm{node}}$ ($\mathrm{above}(x) = \emptyset$).
   - If $x \in V_0$, then $z = d_e \in D_{\mathrm{node}}$, so $w_z(\mu) \preceq_z x \prec_z w_e = \pi(z)$, hence $z \in W$.
   - If $x = w_e \in W_{\mathrm{node}}$ ($e = (x_0, y_0) \in E_0$), then $z = \pi(y_0) \in V_0$, so $w_z(\mu) \preceq_z x \prec_z y_0 = \pi(z)$, hence $z \in W$.

4. **$W$ `SNS`-blocks $\mu$.** Define partition $\pi'$ consisting of $\{i, \pi(i)\}$ for each $i \in W$, and $B \setminus W$ for each block $B \in \mu$ with $B \setminus W \neq \emptyset$ and $B \cap \pi(W) = \emptyset$. By Steps 2–3, $\pi'$ is a valid partition of $N$, reachable from $\mu$ by $W$ (for every $x \in \pi(W)$, $\mu(x) \setminus \{x\} \subseteq W$ so $x$ shares a block with no other element of $N \setminus W$ in either $\mu$ or $\pi'$; elements of $N \setminus (W \cup \pi(W))$ preserve their exact $\mu$-equivalence relation). For every $i \in W$, $\mathrm{wb}_i(\pi') = (\pi(i), \pi(i)) >_{\mathrm{lex}} \mathrm{wb}_i(\mu)$. Hence $W$ `SNS`-blocks $\mu$. $\blacksquare$

---

## 5. Conclusion
- If $\varphi$ is unsatisfiable, Claim B shows $\pi_{\mathrm{pair}}$ is `SNS`-stable (YES).
- If $\varphi$ is satisfiable, Claim B rules out $\pi_{\mathrm{pair}}$ and Claim C rules out every other `CR`-stable (hence `SNS`-stable) partition $\mu \neq \pi_{\mathrm{pair}}$ (NO).
- The same reduction (returning the game and $\pi_{\mathrm{pair}}$) establishes `coNP`-completeness of `SNS`-VERIFICATION (membership in §2). $\blacksquare$
