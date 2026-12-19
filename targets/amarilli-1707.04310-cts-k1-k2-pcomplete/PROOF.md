# Proof: $\mathrm{CTS}[K_1]$ and $\mathrm{CTS}[K_2]$ are $\mathbf{P}$-Complete

Let $A = \{a, b\}$, and let
$$K_1 := (ab)^*(\varepsilon + b A^*), \qquad K_2 := (ab)^*(\varepsilon + aa A^*).$$
For a word $w \in A^*$, write $\overline{w}$ for the word obtained by swapping $a \leftrightarrow b$ letterwise, and for an $A$-DAG $G = (V, E, \ell)$, write $\overline{G} = (V, E, \overline{\ell})$ for the DAG with swapped labels.

---

## Theorem 1 (Main Result)

Both $\mathrm{CTS}[K_1]$ and $\mathrm{CTS}[K_2]$ are $\mathbf{P}$-complete under deterministic logspace ($\le_L$) many-one reductions.

**Corollary 2 (Refutation of Amarilli–Paperman Conjectures).**
1. Unless $\mathbf{NL} = \mathbf{P}$, neither $\mathrm{CTS}[K_1]$ nor $\mathrm{CTS}[K_2]$ belongs to $\mathbf{NL}$, refuting the conjecture in `arXiv:1707.04310v3`, `closureproof.tex` L63 & L190–191.
2. Unless $\mathbf{NL} = \mathbf{P}$ or $\mathbf{P} = \mathbf{NP}$, the regular languages $K_1$ and $K_2$ are neither in $\mathbf{NL}$ nor $\mathbf{NP}$-complete for $\mathrm{CTS}$, refuting the $\mathrm{CTS}$ half of the Main Dichotomy Conjecture (`con:maincon`, `mainres.tex` L110–115 / *ICALP 2018*, `LIPIcs` 107:115:1–115:14). *(Note: our reduction uses vertices of in-degree $2$, so the $\mathrm{CSh}$ half of `con:maincon` is unaffected.)*

---

## Lemma 3 (Exact Logspace Equivalence $\mathrm{CTS}[K_1] \equiv_L \mathrm{CTS}[K_2]$)

For every finite word $w \in A^*$:
1. $w \in K_1 \iff a \overline{w} b \in K_2$.
2. If $|w|$ is even, then $w \in K_2 \iff a \overline{w} b \in K_1$.
3. If $|w|$ is odd, then $w \in K_2 \iff a \overline{w} a \in K_1$.

*(Remark: `closureproof.tex` L72 asserts $a^{-1} K_1 b^{-1} = (ba)^*(\varepsilon + bb A^*) = \overline{K_2}$, which is false on odd-length words such as $w = b$ since $abb \in K_1$ yet $a \notin K_2$; indeed $a^{-1} K_1 b^{-1} = (ba)^*(\varepsilon + b + bb A^*)$. Splitting on the parity of $|w|$ gives the exact equivalence in parts (2)–(3).)*

### Proof of Lemma 3

Notice that $\overline{K_1} = (ba)^*(\varepsilon + a A^*)$ and $\overline{K_2} = (ba)^*(\varepsilon + bb A^*)$.

**(1)** Let $v = \overline{w}$.
- $(\Rightarrow)$ If $v = (ba)^k$ ($k \ge 0$), then $avb = a(ba)^k b = (ab)^{k+1} \in K_2$. If $v = (ba)^k a z$ ($k \ge 0$, $z \in A^*$), then $avb = a(ba)^k a z b = (ab)^k aa z b \in (ab)^k aa A^* \subseteq K_2$.
- $(\Leftarrow)$ Suppose $avb \in K_2$. If $avb \in (ab)^*$, then since $|avb| \ge 2$ we have $avb = (ab)^{k+1}$ ($k \ge 0$), so $v = (ba)^k \in \overline{K_1}$. Otherwise $avb = (ab)^k aa z$ for some $k \ge 0$ and $z \in A^*$. Because $|avb| \ge 2k + 2$ and the final letter of $avb$ is $b$ whereas the $(2k+2)$-nd letter is $a$, we must have $|z| \ge 1$, so $z = z' b$ for some $z' \in A^*$. Stripping the first letter $a$ and last letter $b$ gives $v = (ba)^k a z' \in \overline{K_1}$ (check $k = 0$: $avb = aa z' b \implies v = a z'$; check $k \ge 1$: $avb = a(ba)^{k-1} b aa z' b \implies v = (ba)^k a z'$).

**(2)** Assume $|w|$ is even, and let $v = \overline{w}$ (also even).
- $(\Rightarrow)$ If $v = (ba)^k$ ($k \ge 0$), then $avb = (ab)^{k+1} \in K_1$. If $v = (ba)^k bb z$ ($k \ge 0$, $z \in A^*$), then $avb = a(ba)^k bb z b = (ab)^{k+1} b z b \in (ab)^{k+1} b A^* \subseteq K_1$.
- $(\Leftarrow)$ Suppose $avb \in K_1$. If $avb \in (ab)^*$, then $avb = (ab)^{k+1}$ ($k \ge 0$) and $v = (ba)^k \in \overline{K_2}$. Otherwise $avb = (ab)^k b z$ for some $k \ge 0$ and $z \in A^*$. Since $avb$ starts with $a$, we have $k \ge 1$. Since $|avb| = |v| + 2$ is even and $|(ab)^k b| = 2k + 1$ is odd, we have $|z| \ge 1$, so $z = z' b$ for some $z' \in A^*$. Stripping the initial $a$ and final $b$ gives $v = (ba)^{k-1} bb z' \in \overline{K_2}$ (check $k = 1$: $avb = abb z' b \implies v = bb z'$; check $k \ge 2$: $avb = a(ba)^{k-2} b abb z' b \implies v = (ba)^{k-1} bb z'$).

**(3)** Assume $|w|$ is odd, and let $v = \overline{w}$ (also odd).
- $(\Rightarrow)$ Since $|v|$ is odd and $v \in \overline{K_2}$, we have $v = (ba)^k bb z$ for some $k \ge 0$ and $z \in A^*$, so $ava = a(ba)^k bb z a = (ab)^{k+1} b z a \in K_1$.
- $(\Leftarrow)$ Suppose $ava \in K_1$. Since $|ava| = |v| + 2$ is odd, $ava \notin (ab)^*$, so $ava = (ab)^k b z$ for some $k \ge 0$ and $z \in A^*$. Since $ava$ starts with $a$, we have $k \ge 1$. Since $ava$ ends with $a$ whereas the $(2k+1)$-st letter is $b$, we have $|z| \ge 1$, so $z = z' a$ for some $z' \in A^*$. Stripping the initial $a$ and final $a$ yields $v = (ba)^{k-1} bb z' \in \overline{K_2}$.

**Consequence:** Given any $A$-DAG $G = (V, E, \ell)$ and letters $c, d \in A$, let $\mathrm{frame}_{c,d}(G)$ be the $A$-DAG obtained from $\overline{G}$ by adding two fresh vertices $r$ (labeled $c$) and $q$ (labeled $d$) with edges $(r, v)$ and $(v, q)$ for all $v \in V$. Then $\mathrm{frame}_{c,d}(G)$ is clearly acyclic, computable in deterministic logspace, and its topological sorts are precisely $r \cdot \sigma \cdot q$ for topological sorts $\sigma$ of $G$, achieving $c \overline{\ell(\sigma)} d$. By Lemma 3, $G \in \mathrm{CTS}[K_1] \iff \mathrm{frame}_{a,b}(G) \in \mathrm{CTS}[K_2]$, and $G \in \mathrm{CTS}[K_2] \iff \mathrm{frame}_{a,d}(G) \in \mathrm{CTS}[K_1]$ where $d = b$ if $|V|$ is even and $d = a$ if $|V|$ is odd. (Computing $|V| \bmod 2$ takes $O(\log |V|)$ space.) Hence $\mathrm{CTS}[K_1] \equiv_L \mathrm{CTS}[K_2]$. $\blacksquare$

---

## Lemma 4 ($\mathbf{P}$-Membership of $\mathrm{CTS}[K_1]$ and $\mathrm{CTS}[K_2]$)

We recall (for self-containment) the polynomial-time greedy algorithm of `arXiv:1707.04310v3` Proposition `prp:intersection` for $\mathrm{CTS}[K_1]$:

Maintain the set $R$ of remaining vertices (initially $V$). While $R \neq \emptyset$:
1. If some $b$-labeled vertex in $R$ has in-degree $0$ in $G[R]$, accept.
2. Otherwise, if some $a$-labeled vertex $v \in R$ of in-degree $0$ in $G[R]$ has a $b$-labeled out-neighbor $w \in R$ whose only in-neighbor in $G[R]$ is $v$ (call $(v, w)$ a *profitable pair*), remove $v$ and $w$ from $R$ and continue.
3. Otherwise, reject.

If the loop ends with $R = \emptyset$, accept.

Clearly this runs in polynomial time ($O(|V|(|V|+|E|))$).
- **Soundness:** Emit each removed pair $(v, w)$ as $ab$; if step 1 triggers at $b$-source $u$, emit $u$ followed by any topological sort of $G[R \setminus \{u\}]$ (giving $(ab)^* b A^* \subseteq K_1$); if $R = \emptyset$, the word is in $(ab)^* \subseteq K_1$.
- **Completeness:** Suppose $G$ has a topological sort $\sigma$ achieving $K_1$. If $\sigma$ differs from the greedy run, consider the first greedy step where the remaining DAG is $G[R]$ and $\sigma$'s remaining suffix $\tau$ (which achieves $K_1$ on $G[R]$) disagrees with the greedy choice. Step 1 cannot fail to match since any $b$-source can be moved to the front of $\tau$ (preserving topological order) to yield a word in $b A^* \subseteq K_1$. Step 3 cannot occur because $\tau$ cannot start with $b$ (no $b$-source) and if $\tau = v' w' \tau'$ with $\ell(v') = a$ then $\ell(w') = b$ (since $aa A^* \cap K_1 = \emptyset$ and $a \notin K_1$), making $(v', w')$ a profitable pair. In step 2, if greedy selects $(v, w)$ and $\tau$ starts with $v' w'$ (where $\ell(v') = a$, $\ell(w') = b$), consider where $v$ appears in $\tau$:
  - Otherwise, before $v$ is emitted, $\tau$ emits only $(ab)$-pairs; in particular, $w$ cannot appear before $v$ (since $v$ is a parent of $w$). Write $\tau = \rho \, v \, w' \, \tau_2$ where $\rho$ achieves $(ab)^r$ ($r \ge 0$). If $w' = w$, moving $(v, w)$ to the front yields $v \, w \, \rho \, \tau_2$, which preserves topological order and achieves $(ab)^{r+1} \ell(\tau_2) \in K_1$ (since $\ell(\rho \, \tau_2) \in K_1$). If $w' \neq w$, then $\ell(w') = b$ (since $\ell(\rho v) = (ab)^r a$ cannot be followed by $a$ in $K_1$), and $w$ occurs strictly inside $\tau_2$. Moving $(v, w)$ to the front yields $v \, w \, \rho \, w' \, (\tau_2 \setminus \{w\})$, which preserves topological order (since $v$ is a source and $w$'s unique parent in $R$ is $v$) and achieves $ab \, (ab)^r \, b \, \ell(\tau_2 \setminus \{w\}) \in (ab)^{r+1} b A^* \subseteq K_1$.
  - Note also in the earlier case where $\tau$ already achieved a winning prefix $(ab)^r b$ before emitting $v$: writing $\tau = \rho \, u \, \tau_1$ where $\rho$ achieves $(ab)^r$ and $\ell(u) = b$, both $v$ and $w$ lie strictly inside $\tau_1$ (since $v$ appears after the win and $w$'s parent is $v$). Moving $(v, w)$ to the front yields $v \, w \, \rho \, u \, (\tau_1 \setminus \{v, w\})$, which achieves $ab (ab)^r b \cdots \in (ab)^{r+1} b A^* \subseteq K_1$.
  Repeating this replacement strictly lengthens the agreed prefix, so the greedy algorithm accepts!

By Lemma 3, $\mathrm{CTS}[K_2] \in \mathbf{P}$ as well. $\blacksquare$

---

## Theorem 5 ($\mathbf{P}$-Hardness of $\mathrm{CTS}[K_1]$ under $\le_L$)

We give a deterministic logspace many-one reduction from the **NAND Circuit Value Problem** ($\mathrm{NAND\text{-}CVP}$), which is $\mathbf{P}$-complete under $\le_L$ (standard; e.g., Ladner 1975 / Greenlaw–Hoover–Ruzzo 1995, since $\mathrm{NAND}$ is functionally complete and every gate can be rewritten as $O(1)$ `NAND` gates in logspace).

An instance of $\mathrm{NAND\text{-}CVP}$ consists of an integer $n \ge 1$, input bits $x_1, \dots, x_n \in \{0, 1\}$, and gates $g = n+1, \dots, m$ ($m \ge n$), each of the form $g = \neg(u_g \wedge v_g)$ with $1 \le u_g, v_g < g$, with designated output node $o = m$. (If $m = n$, $o = n$ is an input directly.) Write $\mathrm{val}(i) = x_i$ for $i \le n$ and $\mathrm{val}(g) = 1 - \mathrm{val}(u_g)\mathrm{val}(v_g)$ for $g > n$; the instance is YES iff $\mathrm{val}(o) = 1$.

### Step 1: Dual-Rail Disjoint-OR Circuit $C'$

Define a Boolean circuit $C'$ with three node types — `IN`, `AND` (in-degree $1$ or $2$), and `DOR` (disjoint-OR, in-degree $2$) — as follows:
- For each input $i \in \{1, \dots, n\}$: two `IN` nodes $(i, T)$ and $(i, F)$ with $\mathrm{val}(i, T) = x_i$ and $\mathrm{val}(i, F) = 1 - x_i$.
- For each `NAND` gate $g \in \{n+1, \dots, m\}$ with inputs $u = u_g, v = v_g$: four nodes
  1. $(g, F)$: `AND` node with parents $\{(u, T), (v, T)\}$ (deduplicated if $u = v$), so $\mathrm{val}(g, F) = \mathrm{val}(u)\mathrm{val}(v) = 1 - \mathrm{val}(g)$;
  2. $(g, \mathrm{mid})$: unary `AND` node with parent $\{(u, F)\}$, so $\mathrm{val}(g, \mathrm{mid}) = 1 - \mathrm{val}(u)$;
  3. $(g, h)$: `AND` node with parents $\{(u, T), (v, F)\}$, so $\mathrm{val}(g, h) = \mathrm{val}(u)(1 - \mathrm{val}(v))$;
  4. $(g, T)$: `DOR` node with parents $\{(g, \mathrm{mid}), (g, h)\}$, so $\mathrm{val}(g, T) = \mathrm{val}(g, \mathrm{mid}) \vee \mathrm{val}(g, h) = 1 - \mathrm{val}(u)\mathrm{val}(v) = \mathrm{val}(g)$.
- One final unary `AND` node $\mathrm{fin}$ with parent $\{(o, T)\}$, so $\mathrm{val}(\mathrm{fin}) = \mathrm{val}(o)$.

By a trivial induction on $g = 1, \dots, m$, we have $\mathrm{val}(g, T) = \mathrm{val}(g)$ and $\mathrm{val}(g, F) = 1 - \mathrm{val}(g)$. Furthermore, $C'$ satisfies two crucial structural properties:
- **(P1) Disjointness:** For every `DOR` node $p = (g, T)$ with parents $q_1 = (g, \mathrm{mid}), q_2 = (g, h)$, we have
  $$\mathrm{val}(q_1) + \mathrm{val}(q_2) = (1 - \mathrm{val}(u)) + \mathrm{val}(u)(1 - \mathrm{val}(v)) = 1 - \mathrm{val}(u)\mathrm{val}(v) \in \{0, 1\} \le 1$$
  (even when $u = v$).
- **(P2) No `DOR` feeds a `DOR` or $b_{\mathrm{win}}$:** Both parents of every `DOR` node are `AND` nodes (namely $(g, \mathrm{mid})$ and $(g, h)$), and the unique parent of $b_{\mathrm{win}}$ is $a_{\mathrm{fin}}$ (where $\mathrm{fin}$ is an `AND` node). In particular, for every `DOR` node $p = (g, T)$, the only vertices of $V_b$ having $a_p$ as an in-neighbor are $b_{p, 1}$ and $b_{p, 2}$.

### Step 2: Construction of the $\{a, b\}$-DAG $G = (V, E, \ell)$

Define $G$ with vertex set $V = V_a \sqcup V_b$ (where $\ell(v) = a$ for $v \in V_a$ and $\ell(v) = b$ for $v \in V_b$) as follows:
- Include one $a$-vertex $s$ (the *sentinel*) and one $b$-vertex $b_{\mathrm{win}}$ (the *target*).
- For every node $p$ of $C'$, include one $a$-vertex $a_p$, and add vertices/edges according to $p$'s type:
  - If $p$ is an `IN` node with $\mathrm{val}(p) = 1$: add a private $b$-vertex $b_p$ and edge $(a_p, b_p)$.
  - If $p$ is an `IN` node with $\mathrm{val}(p) = 0$: add edge $(s, a_p)$ (no $b$-vertex).
  - If $p$ is an `AND` node with parent set $Q_p$ ($|Q_p| \in \{1, 2\}$): add edge $(a_q, a_p)$ for each $q \in Q_p$, and add a private $b$-vertex $b_p$ and edge $(a_p, b_p)$.
  - If $p = (g, T)$ is a `DOR` node with parents $q_1 = (g, \mathrm{mid}), q_2 = (g, h)$: add two private $b$-vertices $b_{p, 1}, b_{p, 2}$ and edges $(a_{q_1}, b_{p, 1})$, $(a_p, b_{p, 1})$, $(a_{q_2}, b_{p, 2})$, $(a_p, b_{p, 2})$.
- Add edge $(a_{\mathrm{fin}}, b_{\mathrm{win}})$.

**Basic properties:**
- **Size:** $|V| \le 2 + 3n + 9(m - n) + 2 = 9m - 6n + 4 \le 9m + 4$, and every vertex has in-degree $\le 2$ and simple edges (deduplicated when $u_g = v_g$).
- **Acyclicity:** Order $s$ first; then order the $a_p$ by gate index $g = 1, \dots, m$ (within gate $g$, place $(g, F), (g, \mathrm{mid}), (g, h)$ before $(g, T)$), then $a_{\mathrm{fin}}$; then place all vertices of $V_b$ last. Every edge of $G$ goes strictly forward in this order, so $G$ is a DAG.
- **Logspace computability:** Each vertex is indexed by a gate index $g \in \{1, \dots, m\}$ (or a constant symbol) together with a constant tag in $\{T, F, \mathrm{mid}, h, \mathrm{fin}\}$. Deciding whether $(x, y) \in E$ inspects only the single gate record(s) for $x, y$ (and at most one input bit $x_i$) on the read-only input tape, using $O(\log m)$ deterministic workspace.

### Step 3: Correctness ($\mathrm{val}(o) = 1 \iff G \in \mathrm{CTS}[K_1]$)

Define the *true* and *false* subsets of $V_a$:
$$T := \{a_p : \mathrm{val}(p) = 1\}, \qquad F := \{s\} \cup \{a_p : \mathrm{val}(p) = 0\}, \qquad V_a = T \sqcup F.$$
Define a partial assignment $\pi : T \to V_b$ as follows:
- If $p$ is a `1`-`IN` node or a true `AND` node ($\mathrm{val}(p) = 1$): $\pi(a_p) := b_p$.
- If $p = (g, T)$ is a true `DOR` node ($\mathrm{val}(p) = 1$): by **(P1)**, there is a **unique** $i \in \{1, 2\}$ with $\mathrm{val}(q_i) = 1$; set $\pi(a_p) := b_{p, i}$.

Observe the three exact properties of $\pi$:
- **(W1) Injectivity:** $\pi : T \to V_b$ is injective (distinct nodes $p$ have disjoint private $b$-vertices).
- **(W2) Parent of $\pi(a_p)$:** For every $a_p \in T$, $(a_p, \pi(a_p)) \in E$; moreover, every other in-neighbor of $\pi(a_p)$ (which exists only when $p$ is a `DOR` node) is $a_{q_i}$ where $\mathrm{val}(q_i) = 1$ (so $a_{q_i} \in T$) and $q_i$ precedes $p$ in the topological order of $C'$.
- **(W3) Outside $\mathrm{im}(\pi)$:** Every $b \in V_b \setminus \mathrm{im}(\pi)$ has **at least one in-neighbor in $F$**:
  - $b_{\mathrm{win}}$ has unique in-neighbor $a_{\mathrm{fin}}$ (which is in $F$ whenever $\mathrm{val}(o) = 0$);
  - $b_p$ for an `AND` node $p$ with $\mathrm{val}(p) = 0$ has in-neighbor $a_p \in F$;
  - $b_{p, i}$ for a `DOR` node $p$ with $\mathrm{val}(q_i) = 0$ has in-neighbor $a_{q_i} \in F$.

**(Completeness: $\mathrm{val}(o) = 1 \implies G \in \mathrm{CTS}[K_1]$.)**
List the nodes of $T$ in the topological order of $C'$ as $p_1, p_2, \dots, p_r$ (note $p_r = \mathrm{fin}$ since $\mathrm{val}(\mathrm{fin}) = \mathrm{val}(o) = 1$). Begin a vertex ordering $\sigma$ with
$$a_{p_1},\; \pi(a_{p_1}),\; a_{p_2},\; \pi(a_{p_2}),\; \dots,\; a_{p_r},\; \pi(a_{p_r}),\; b_{\mathrm{win}},$$
and append all remaining vertices of $V \setminus (\{a_{p_1}, \dots, a_{p_r}, \pi(a_{p_1}), \dots, \pi(a_{p_r}), b_{\mathrm{win}}\})$ in any topological order of the induced subgraph they form.
- All vertices in the prefix are distinct by **(W1)** and since $b_{\mathrm{win}} \notin \mathrm{im}(\pi)$.
- Every in-neighbor of $a_{p_j}$ is either empty (`IN` or `DOR`) or $a_q$ for a parent $q$ of $p_j$ in an `AND` node; since $\mathrm{val}(p_j) = 1$, we have $\mathrm{val}(q) = 1$, so $q = p_\ell$ with $\ell < j$ and $a_{p_\ell}$ appears earlier.
- By **(W2)**, every in-neighbor of $\pi(a_{p_j})$ is either $a_{p_j}$ or some $a_{p_\ell}$ with $\ell < j$, both appearing earlier.
- The unique in-neighbor of $b_{\mathrm{win}}$ is $a_{\mathrm{fin}} = a_{p_r}$, appearing earlier.
- Removing a downward-closed subset from a DAG leaves a DAG, so the suffix admits a valid topological order.
- The label word achieved by $\sigma$ is $(ab)^r b u \in (ab)^* b A^* \subseteq K_1$.

**(Soundness: $\mathrm{val}(o) = 0 \implies G \notin \mathrm{CTS}[K_1]$.)**
Assume $\mathrm{val}(o) = 0$, so $\mathrm{val}(\mathrm{fin}) = 0$ and $a_{\mathrm{fin}} \in F$. Hence **(W3)** holds for **all** $b \in V_b \setminus \mathrm{im}(\pi)$ (including $b_{\mathrm{win}}$).
Suppose for contradiction that $\sigma = (v_1, \dots, v_N)$ is a topological sort of $G$ whose label word $w = \ell(v_1) \cdots \ell(v_N)$ lies in $K_1 = (ab)^*(\varepsilon + b A^*)$.

First observe the **Prefix Claim**: for any prefix $D = \{v_1, \dots, v_t\}$ of $\sigma$ with $D \cap F = \emptyset$:
$$D \cap V_b \subseteq \pi(D \cap V_a), \qquad\text{hence}\qquad |D \cap V_b| \le |D \cap V_a|,$$
with equality $|D \cap V_b| = |D \cap V_a|$ forcing $D \cap V_b = \pi(D \cap V_a)$.
*Proof of Prefix Claim:* Let $b \in D \cap V_b$. Since $D$ is downward-closed in $G$ and $D \cap F = \emptyset$, all in-neighbors of $b$ lie in $D \setminus F$. By **(W3)**, we must have $b \in \mathrm{im}(\pi)$, so $b = \pi(a_p)$ for a unique $a_p \in T$. By **(W2)**, $a_p$ is an in-neighbor of $b$, so $a_p \in D \cap V_a$, giving $b \in \pi(D \cap V_a)$. Injectivity **(W1)** yields $|D \cap V_b| \le |\pi(D \cap V_a)| = |D \cap V_a|$, with equality iff $D \cap V_b = \pi(D \cap V_a)$.

Now let $k \in \{1, \dots, N\}$ be the **smallest** index such that either:
- **(E1)** $v_k \in F$, or
- **(E2)** $k$ is odd and $v_k \in V_b$.

Such a $k$ exists because $s \in F \subseteq V$ appears somewhere in $\sigma$. Let $D := \{v_1, \dots, v_{k-1}\}$. By minimality of $k$:
- $D \cap F = \emptyset$;
- for every $j < k$, $\ell(v_j) = a$ if $j$ is odd and $\ell(v_j) = b$ if $j$ is even (since if $j$ were odd with $\ell(v_j) = b$, then (E2) would hold at $j$; and if $j$ were even with $\ell(v_j) = a$, then since no earlier odd position had label $b$, the prefix $\ell(v_1)\cdots \ell(v_j)$ would lie in $(ab)^* a a$, contradicting $w \in K_1$).

Now examine $v_k$:
- **If (E2) holds:** $k = 2t + 1$ is odd and $v_k \in V_b$. Then $D' := D \cup \{v_k\}$ satisfies $D' \cap F = \emptyset$ (since $v_k \in V_b$ is disjoint from $F \subseteq V_a$), yet $|D' \cap V_b| = t + 1 > t = |D' \cap V_a|$, contradicting the Prefix Claim applied to $D'$.
- **If (E1) holds:** $v_k \in F \subseteq V_a$. Since every even position $j$ before any odd-$b$ position must have label $b$ (otherwise $w$ contains a prefix in $(ab)^* aa$, contradicting $w \in K_1$), $k = 2t + 1$ must be odd! Thus $|D \cap V_a| = |D \cap V_b| = t$, so by the Prefix Claim,
  $$D \cap V_b = \pi(D \cap V_a).$$
  Furthermore, because $k$ is odd, the prefix $\ell(v_1)\cdots \ell(v_k) = (ab)^t a$ is not yet in $K_1$ and cannot be followed by $a$, so $k < N$ and $v_{k+1} \in V_b$.
  All in-neighbors of $v_k \in F$ lie in $D$ (hence outside $F$):
  - $v_k$ cannot be $s$: otherwise $v_{k+1} \in V_b \setminus D$ has all in-neighbors in $D \cup \{s\}$. If $v_{k+1} = \pi(a_r) \in \mathrm{im}(\pi)$ ($a_r \in T$), then by **(W2)** $a_r \in (D \cup \{s\}) \cap T = D \cap V_a$, so $v_{k+1} \in \pi(D \cap V_a) = D \cap V_b$, contradicting $v_{k+1} \notin D$. If $v_{k+1} \notin \mathrm{im}(\pi)$, then by **(W3)** $v_{k+1}$ has an in-neighbor in $F$; since $D \cap F = \emptyset$, that in-neighbor must be $s$, impossible because $s$ has no outgoing edges to $V_b$.
  - $v_k$ cannot be $a_p$ for a `0`-`IN` node $p$ (its in-neighbor is $s \in F \setminus D$).
  - $v_k$ cannot be $a_p$ for a `0`-`AND` node $p$ (at least one parent $q \in Q_p$ satisfies $\mathrm{val}(q) = 0$, so $a_q \in F \setminus D$).
  - The remaining case is $v_k = a_p$ for a `0`-`DOR` node $p = (g, T)$ with parents $q_1 = (g, \mathrm{mid}), q_2 = (g, h)$ (both having $\mathrm{val}(q_i) = 0$, so $a_{q_1}, a_{q_2} \in F$).
    Consider $v_{k+1} \in V_b \setminus D$, whose in-neighbors all lie in $D \cup \{a_p\}$:
    - If $v_{k+1} \in \mathrm{im}(\pi)$, say $v_{k+1} = \pi(a_r)$ with $a_r \in T$, then by **(W2)** $a_r \in (D \cup \{a_p\}) \cap T = D \cap V_a$ (since $a_p \in F$), so $v_{k+1} \in \pi(D \cap V_a) = D \cap V_b$, contradicting $v_{k+1} \notin D$.
    - If $v_{k+1} \notin \mathrm{im}(\pi)$, then by **(W3)** $v_{k+1}$ has an in-neighbor in $F$. Since $D \cap F = \emptyset$, that in-neighbor must be $a_p$. By **(P2)**, the only vertices of $V_b$ having $a_p$ as an in-neighbor are $b_{p, 1}$ and $b_{p, 2}$. Thus $v_{k+1} = b_{p, i}$ for some $i \in \{1, 2\}$. However, $b_{p, i}$ also has in-neighbor $a_{q_i} \in F \setminus \{a_p\}$, which is not in $D \cup \{a_p\}$, contradicting that $\sigma$ is a topological sort!

In all cases we reach a contradiction. Therefore $\mathrm{val}(o) = 1 \iff G \in \mathrm{CTS}[K_1]$. Combining Theorem 5 with Lemma 3 and Lemma 4 establishes Theorem 1. $\blacksquare$
