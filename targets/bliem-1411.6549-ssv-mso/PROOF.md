# Proof: Secure Set Verification (`SSV`) Is Not Expressible in $\mathrm{MSO}_2$ (or $\mathrm{MSO}_1$)

**Target:** `bliem-1411.6549-ssv-mso` (`arXiv:1411.6549`, Bliem & Woltran, *Complexity of Secure Sets*).

## 1. Definitions & Witness Structures
Per `arXiv:1411.6549`, given a finite simple undirected graph $G = (V, E)$ and a vertex subset $S \subseteq V$, the pair $(G, S)$ is a **YES-instance of `SSV`** iff for every subset $X \subseteq S$,
$$|N_G[X] \cap S| \ge |N_G[X] \setminus S|,$$
where $N_G[X] = X \cup \{v \in V \mid \exists u \in X,\; \{u, v\} \in E\}$ is the closed neighborhood of $X$.

For integers $a, b \ge 1$, define the star instance $(G_{a, b}, S_{a, b})$:
- Vertex set $V_{a, b} = \{c\} \sqcup U \sqcup W$, with $|U| = a$ and $|W| = b$;
- Edge set $E_{a, b} = \{e_v \mid v \in U \cup W\}$, where $e_v = \{c, v\}$;
- Candidate set $S_{a, b} = \{c\} \sqcup U$.

Note that $G_{a, b} \cong K_{1, a+b}$ is a finite simple connected tree of treewidth $1$ (diameter $2$, clique-width $2$), and $S_{a, b}$ is nonempty, proper, and induces a connected subgraph ($K_{1, a}$).

Encode $(G_{a, b}, S_{a, b})$ as the standard $\mathrm{MSO}_2$ incidence structure
$$\mathfrak{A}_{a, b} = \bigl(V_{a, b} \sqcup E_{a, b},\; \mathsf{V},\; \mathsf{E},\; \mathsf{Inc},\; S_{a, b}\bigr),$$
where $\mathsf{V} = V_{a, b}$, $\mathsf{E} = E_{a, b}$, and $\mathsf{Inc} = \{(c, e_v), (v, e_v) \mid v \in U \cup W\}$. (Note that $\mathrm{MSO}_1$ is strictly contained in $\mathrm{MSO}_2$, because adjacency $E_{\mathrm{adj}}(x, y) \equiv \mathsf{V}(x) \land \mathsf{V}(y) \land x \neq y \land \exists e\,(\mathsf{E}(e) \land \mathsf{Inc}(x, e) \land \mathsf{Inc}(y, e))$ is first-order definable in $\mathfrak{A}_{a, b}$.)

---

## 2. Lemma 1 (Exact `SSV` Threshold on $G_{a, b}$)
**Lemma 1.** For all integers $a, b \ge 1$,
$$(G_{a, b}, S_{a, b}) \in \mathsf{SSV} \iff a + 1 \ge b.$$

**Proof.** We check every subset $X \subseteq S_{a, b} = \{c\} \sqcup U$:
1. If $X = \emptyset$: $N[\emptyset] = \emptyset$, so $|N[X] \cap S| = 0 \ge 0 = |N[X] \setminus S|$.
2. If $X \neq \emptyset$ and $c \notin X$: then $\emptyset \neq X \subseteq U$, and every vertex in $U$ has closed neighborhood $\{u, c\} \subseteq S_{a, b}$. Hence $N[X] = X \cup \{c\} \subseteq S_{a, b}$, giving $|N[X] \cap S| = |X| + 1 \ge 2 > 0 = |N[X] \setminus S|$.
3. If $c \in X$: since $c$ is adjacent to every vertex of $U \cup W$, we have $N[X] = V_{a, b}$. Therefore $|N[X] \cap S| = |S_{a, b}| = a + 1$ and $|N[X] \setminus S| = |W| = b$, so the inequality holds iff $a + 1 \ge b$.

Combining Cases 1–3 yields $(G_{a, b}, S_{a, b}) \in \mathsf{SSV} \iff a + 1 \ge b$. $\square$

*(Remark: The same star family works for open neighborhoods $N(X)$ and/or strict majority $>$ over nonempty $X \subseteq S$, where Case 3 becomes $a \ge b$, $a + 1 > b$, or $a > b$; picking $(a, b) = (4^r + 1, 4^r)$ and $(a', b') = (4^r + 1, 4^r + 3)$ separates YES from NO in all four conventions simultaneously.)*

---

## 3. Theorem 1 ($\mathrm{MSO}_2$ Indistinguishability)
**Theorem 1.** For every integer $r \ge 0$, let $a = a' = 4^r$, $b = 4^r + 1$, and $b' = 4^r + 2$ (or any $a = a' \ge 4^r$ and $b, b' \ge 4^r$, such as $(4^r + 1, 4^r)$ vs. $(4^r + 1, 4^r + 3)$). Then Duplicator has a winning strategy in the $r$-round $\mathrm{MSO}_2$ Ehrenfeucht–Fraïssé game between $\mathfrak{A}_{a, b}$ and $\mathfrak{A}_{a', b'}$ (allowing both element moves in $V \sqcup E$ and set moves $Z \subseteq V \sqcup E$ in every round). Consequently, $\mathfrak{A}_{a, b} \equiv_r^{\mathrm{MSO}_2} \mathfrak{A}_{a', b'}$.

**Proof.** Refer to each pair $(v, e_v)$ for $v \in U \cup W$ as a *branch* of *color* $U$ (if $v \in U$) or $W$ (if $v \in W$), and similarly in $\mathfrak{A}_{a', b'}$.

After $r - k$ rounds (with $k \in \{0, \dots, r\}$ rounds remaining), suppose element pairs $(x_1, x'_1), \dots, (x_q, x'_q)$ and set pairs $(Z_1, Z'_1), \dots, (Z_t, Z'_t)$ have been played ($q + t = r - k$). We maintain the following invariant $\mathrm{Inv}_k$:
1. **Center match:** For all $j \in \{1, \dots, q\}$, $x_j = c \iff x'_j = c'$; for all $i \in \{1, \dots, t\}$, $c \in Z_i \iff c' \in Z'_i$.
2. **Played-branch bijection:** Let $P \subseteq U \cup W$ be the set of leaves $v$ such that some $x_j$ equals $v$ or $e_v$, and define $P' \subseteq U' \cup W'$ analogously. There is a color-preserving bijection $\beta : P \to P'$ such that for every $v \in P$:
   - for all $j \in \{1, \dots, q\}$: $(x_j = v \iff x'_j = \beta(v))$ and $(x_j = e_v \iff x'_j = e_{\beta(v)})$;
   - for all $i \in \{1, \dots, t\}$: $(v \in Z_i \iff \beta(v) \in Z'_i)$ and $(e_v \in Z_i \iff e_{\beta(v)} \in Z'_i)$.
3. **Unplayed-branch threshold:** For each unplayed leaf $v \in (U \cup W) \setminus P$, define its *branch signature*
   $$\sigma(v) = \bigl(\mathbf{1}_{v \in Z_1}, \mathbf{1}_{e_v \in Z_1}, \dots, \mathbf{1}_{v \in Z_t}, \mathbf{1}_{e_v \in Z_t}\bigr) \in \{0, 1\}^{2t},$$
   and define $\sigma'(v')$ analogously for $v' \in (U' \cup W') \setminus P'$. For each color $C \in \{U, W\}$ and each $\sigma \in \{0, 1\}^{2t}$, letting
   $$n_{C, \sigma} = |\{v \in C \setminus P \mid \sigma(v) = \sigma\}|, \qquad n'_{C, \sigma} = |\{v' \in C' \setminus P' \mid \sigma'(v') = \sigma\}|,$$
   either $n_{C, \sigma} = n'_{C, \sigma}$, or both $n_{C, \sigma} \ge 4^k$ and $n'_{C, \sigma} \ge 4^k$.

**Initialization ($k = r$, $q = t = 0$).** $P = P' = \emptyset$, there is a single empty signature $\sigma = ()$, and $n_{U, ()} = a = a' = n'_{U, ()}$ while $n_{W, ()} = b \ge 4^r$ and $n'_{W, ()} = b' \ge 4^r$. Thus $\mathrm{Inv}_r$ holds.

**Inductive step ($k \ge 1 \to k - 1$).** Assume $\mathrm{Inv}_k$ holds. By symmetry between $\mathfrak{A}_{a, b}$ and $\mathfrak{A}_{a', b'}$, suppose Spoiler moves in $\mathfrak{A}_{a, b}$:
- **Case 1 (element move $x_{q+1} \in V_{a, b} \sqcup E_{a, b}$):**
  - If $x_{q+1} = c$, Duplicator picks $x'_{q+1} = c'$.
  - If $x_{q+1} = v$ (resp. $e_v$) for some $v \in P$, Duplicator picks $x'_{q+1} = \beta(v)$ (resp. $e_{\beta(v)}$).
  - In both subcases, $P, P', \beta$ and all $n_{C, \sigma}, n'_{C, \sigma}$ are unchanged, and $4^k \ge 4^{k-1}$, so $\mathrm{Inv}_{k-1}$ holds.
  - Otherwise $x_{q+1} = v$ (resp. $e_v$) for an unplayed leaf $v \in C \setminus P$ ($C \in \{U, W\}$) with signature $\sigma = \sigma(v)$. Since $n_{C, \sigma} \ge 1$, $\mathrm{Inv}_k$ implies $n'_{C, \sigma} \ge 1$. Duplicator chooses any $v' \in C' \setminus P'$ with $\sigma'(v') = \sigma$, replies with $x'_{q+1} = v'$ (resp. $e_{v'}$), and extends $\beta$ by $\beta(v) = v'$. Both $n_{C, \sigma}$ and $n'_{C, \sigma}$ decrease by $1$ (all other counts stay unchanged): if they were equal, they remain equal; if both were $\ge 4^k$, both remain $\ge 4^k - 1 \ge 4^{k-1}$ (as $k \ge 1$). Hence $\mathrm{Inv}_{k-1}$ holds.
- **Case 2 (set move $Z_{t+1} \subseteq V_{a, b} \sqcup E_{a, b}$):**
  - Duplicator places $c' \in Z'_{t+1} \iff c \in Z_{t+1}$.
  - For each $v \in P$, Duplicator places $\beta(v) \in Z'_{t+1} \iff v \in Z_{t+1}$ and $e_{\beta(v)} \in Z'_{t+1} \iff e_v \in Z_{t+1}$.
  - For each color $C \in \{U, W\}$ and each signature $\sigma \in \{0, 1\}^{2t}$, let $A_{C, \sigma} = \{v \in C \setminus P \mid \sigma(v) = \sigma\}$ and $A'_{C, \sigma} = \{v' \in C' \setminus P' \mid \sigma'(v') = \sigma\}$. The move $Z_{t+1}$ partitions $A_{C, \sigma}$ into four subsets indexed by $d = (\mathbf{1}_{v \in Z_{t+1}}, \mathbf{1}_{e_v \in Z_{t+1}}) \in \{0, 1\}^2$, of cardinalities $m_d$ summing to $n_{C, \sigma}$. We choose cardinalities $m'_d$ summing to $n'_{C, \sigma}$ and partition $A'_{C, \sigma}$ arbitrarily into four subsets of sizes $m'_d$ (defining membership of $v', e_{v'}$ in $Z'_{t+1}$ according to $d$):
    - If $n_{C, \sigma} = n'_{C, \sigma}$, set $m'_d = m_d$ for all $d \in \{0, 1\}^2$.
    - Otherwise, $n_{C, \sigma} \ge 4^k$ and $n'_{C, \sigma} \ge 4^k$. Set $s_d = \min(m_d, 4^{k-1})$ for each $d \in \{0, 1\}^2$. Since $\sum_d m_d = n_{C, \sigma} \ge 4^k = 4 \cdot 4^{k-1}$, at least one $d^* \in \{0, 1\}^2$ satisfies $m_{d^*} \ge 4^{k-1}$ (so $s_{d^*} = 4^{k-1}$). Moreover $\sum_d s_d \le 4 \cdot 4^{k-1} = 4^k \le n'_{C, \sigma}$. Set $m'_d = s_d$ for $d \neq d^*$, and $m'_{d^*} = n'_{C, \sigma} - \sum_{d \neq d^*} s_d$. Then $m'_d \ge 0$, $\sum_d m'_d = n'_{C, \sigma}$, $m'_{d^*} \ge s_{d^*} = 4^{k-1}$, and for every $d \in \{0, 1\}^2$: if $m_d < 4^{k-1}$ then $d \neq d^*$ and $m'_d = m_d$, while if $m_d \ge 4^{k-1}$ then $m'_d \ge s_d = 4^{k-1}$.
  - Thus $\mathrm{Inv}_{k-1}$ holds for every extended signature $(\sigma, d) \in \{0, 1\}^{2(t+1)}$.

**End of game ($k = 0$).** Conditions (1) and (2) of $\mathrm{Inv}_0$ directly guarantee that the mapping $x_j \mapsto x'_j$ is a partial isomorphism on the played elements preserving equality, $\mathsf{V}$, $\mathsf{E}$, $S$, $\mathsf{Inc}$ (since the only incident pairs are $(c, e_v)$ and $(v, e_v)$), and membership $x_j \in Z_i \iff x'_j \in Z'_i$. (In particular, standard $\mathrm{MSO}_2$ restrictions requiring set moves to be pure vertex subsets or pure edge subsets are special cases of arbitrary $Z \subseteq V \sqcup E$.)

Hence Duplicator wins the $r$-round $\mathrm{MSO}_2$ EF-game, so $\mathfrak{A}_{a, b}$ and $\mathfrak{A}_{a', b'}$ satisfy the exact same $\mathrm{MSO}_2$ sentences of quantifier rank at most $r$. $\square$

---

## 4. Corollary (Main Result)
**Corollary.** No sentence of $\mathrm{MSO}_2$ (and hence no sentence of $\mathrm{MSO}_1$) defines `SSV`, even when restricted to connected trees of treewidth $1$ with nonempty proper connected candidate sets $S$. Likewise, no $\mathrm{MSO}_2$ formula $\varphi(S)$ with a single free vertex-set variable $S$ defines `SSV` (since $\varphi(S)$ has some finite quantifier rank $r$, and starting the game above with $Z_1 = S$, $Z'_1 = S'$ already satisfies $\mathrm{Inv}_r$ on the two colors $U, W$ with $a = a' = 4^r$ and $b = 4^r + 1, b' = 4^r + 2$).

**Proof.** Suppose for contradiction that an $\mathrm{MSO}_2$ sentence $\varphi$ of quantifier rank $r \ge 0$ defines `SSV`. Put $a = a' = 4^r$, $b = 4^r + 1$, $b' = 4^r + 2$. By Theorem 1, $\mathfrak{A}_{a, b} \models \varphi \iff \mathfrak{A}_{a', b'} \models \varphi$. By Lemma 1, $(G_{a, b}, S_{a, b}) \in \mathsf{SSV}$ (as $4^r + 1 \ge 4^r + 1$) whereas $(G_{a', b'}, S_{a', b'}) \notin \mathsf{SSV}$ (as $4^r + 1 < 4^r + 2$), a contradiction. $\square$
