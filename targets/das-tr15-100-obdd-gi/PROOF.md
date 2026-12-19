# Proof: $\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cnf}(\mathrm{GI}) \equiv_m^p \mathsf{dnf}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$

**Source problem:** Bireswar Das, Patrick Scharpfenecker, and Jacobo Torán, *Succinct Encodings of Graph Isomorphism*, `ECCC TR15-100` (June 16, 2015), §7, p. 15:
> *"A question that remains open is whether the OBDD version of GI is also equivalent to the other versions or easier."*

---

## Theorem 1

$\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cnf}(\mathrm{GI}) \equiv_m^p \mathsf{dnf}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$.

Specifically, there is a deterministic polynomial-time many-one reduction $\mathsf{cir}(\mathrm{GI}) \le_m^p \mathsf{obdd}(\mathrm{GI})$ which, given two Boolean circuits $C_0(x, y), C_1(x, y)$ encoding directed graphs $G_0, G_1$ on $\{0, 1\}^{n_0}$ and $\{0, 1\}^{n_1}$, outputs two canonical reduced OBDDs $O_0(a, b), O_1(a, b)$ over the **same** $2N$ variables with the **same** variable ordering $\pi$, encoding loopless simple directed graphs $G_0^*, G_1^*$ on $\{0, 1\}^N$ such that:
1. $G_0 \cong G_1 \iff G_0^* \cong G_1^*$, and
2. $|O_0|, |O_1| = O(s(n + s))$ where $n = n_0$ and $s = \max(|C_0|, |C_1|, 1)$.

Combined with Theorem 6 of `TR15-100` ($\mathsf{dnf}(\mathrm{GI}) \equiv_m^p \mathsf{cnf}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$ and $\mathsf{obdd}(\mathrm{GI}) \le_m^p \mathsf{cnf}(\mathrm{GI})$), all four problems are $\le_m^p$-equivalent.

---

## 1. Input Normalization

Let $(C_0, C_1)$ be an instance of $\mathsf{cir}(\mathrm{GI})$, where $C_b(x, y)$ has $|x| = |y| = n_b \ge 0$ and defines the directed graph $G_b = (\{0, 1\}^{n_b}, E_b)$ with $(x, y) \in E_b \iff C_b(x, y) = 1$ (self-loops permitted).

- If $n_0 \ne n_1$, then $|V(G_0)| \ne |V(G_1)|$, so $G_0 \not\cong G_1$; output a fixed pair of non-isomorphic 2-vertex OBDDs (e.g., empty graph vs. single directed edge).
- If $n_0 = n_1 = 0$, then $|V(G_0)| = |V(G_1)| = 1$, so $G_0 \cong G_1 \iff C_0() = C_1()$ (computable in polynomial time); output a fixed YES or NO pair of 2-vertex OBDDs.
- Otherwise set $n := n_0 = n_1 \ge 1$. Express each circuit $C_b$ as a topologically ordered sequence of fan-in-at-most-2 gates $g_{b, 0}, g_{b, 1}, \dots, g_{b, s_b - 1}$ over the basis $\{\mathrm{CONST}_0, \mathrm{CONST}_1, \mathrm{IN}_{x_p}, \mathrm{IN}_{y_q}, \neg, \land, \lor, \oplus, \mathrm{NAND}\}$ (any standard fan-in-2 circuit converts in linear time), where every gate $g_{b, j}$ takes inputs strictly from $\{x_0, \dots, x_{n-1}, y_0, \dots, y_{n-1}\}$ (for $\mathrm{IN}_x, \mathrm{IN}_y$) or $\{g_{b, 0}, \dots, g_{b, j-1}\}$ (for $\neg, \land, \lor, \oplus, \mathrm{NAND}$), and $g_{b, s_b - 1}$ is the output gate.
- Let $s := \max(s_0, s_1, 1)$. If $s_b < s$, pad $C_b$ by appending $s - 1 - s_b$ dummy gates $\mathrm{CONST}_0$ and a final gate $g_{b, s-1} := g_{b, s_b - 1} \lor g_{b, s_b - 1}$ copying the original output. Both padded circuits now have the exact same gate count $s \ge 1$ and compute the exact same functions $C_0(x, y), C_1(x, y)$.

For each $d \in \{0, 1\}$, $j \in \{0, \dots, s-1\}$, $x, y \in \{0, 1\}^n$, and $z = (z_0, \dots, z_{s-1}) \in \{0, 1\}^s$, write $\mathrm{val}_{d, j}(x, y, z) \in \{0, 1\}$ for the output of gate $g_{d, j}$ evaluated on $(x, y)$ and previous gate values $z_0, \dots, z_{j-1}$, and write $\mathrm{Gate}_{d, j}(x, y, z)$ for the predicate $z_j = \mathrm{val}_{d, j}(x, y, z)$. Note that for every $(d, x, y)$, there is a **unique** trace $z = \mathrm{tr}_d(x, y) \in \{0, 1\}^s$ satisfying $\bigwedge_{j=0}^{s-1} \mathrm{Gate}_{d, j}(x, y, z)$, and its final bit satisfies $z_{s-1} = C_d(x, y)$.

---

## 2. Construction of the Directed Graphs $G_0^*, G_1^*$

Let $m := \lceil \log_2(s + 2) \rceil \ge 2$ (so $\{0, 1, \dots, s + 1\} \subseteq \{0, 1\}^m$ via standard $m$-bit binary encoding), and set
$$N := 2 + m + 2n + s.$$
Identify each vertex $a \in \{0, 1\}^N$ with a 6-tuple
$$a = (t, d, j, x, y, z) \in \{0, 1\} \times \{0, 1\} \times \{0, 1\}^m \times \{0, 1\}^n \times \{0, 1\}^n \times \{0, 1\}^s.$$
(Writing $j$ for the integer in $\{0, \dots, 2^m - 1\}$ encoded by the $m$-bit string.)

For each $b \in \{0, 1\}$, define the following disjoint vertex subsets of $\{0, 1\}^N$:
- $V_{\mathrm{orig}}^{(b)} := \{(0, b, 0, x, 0^n, 0^s) : x \in \{0, 1\}^n\}$ ($2^n$ vertices; abbreviate $v_x^{(b)} := (0, b, 0, x, 0^n, 0^s)$).
- $V_{\mathrm{path}} := \{(1, d, j, x, y, z) : d \in \{0, 1\},\; 0 \le j \le s + 1,\; x, y \in \{0, 1\}^n,\; z \in \{0, 1\}^s\}$ ($2^{2n+s+1}(s + 2)$ vertices).
- $I_{\mathrm{pad}}^{(b)} := \{0, 1\}^N \setminus (V_{\mathrm{orig}}^{(b)} \sqcup V_{\mathrm{path}})$ (all remaining tuples; identical cardinality in both graphs since $|V_{\mathrm{orig}}^{(0)}| = |V_{\mathrm{orig}}^{(1)}| = 2^n$).

For each $b \in \{0, 1\}$, define the directed graph $G_b^* = (\{0, 1\}^N, E_b^*)$ to contain precisely the following three families of directed edges $a = (t, d, j, x, y, z) \longrightarrow a' = (t', d', j', x', y', z')$:

1. **Type 1 (Endpoint attachment — only for $d = b$):**
   - **Type 1a:** For all $x, y \in \{0, 1\}^n$ and $z \in \{0, 1\}^s$,
     $$(0, b, 0, x, 0^n, 0^s) \longrightarrow (1, b, 0, x, y, z).$$
   - **Type 1b:** For all $x, y \in \{0, 1\}^n$ and $z \in \{0, 1\}^s$,
     $$(1, b, 0, x, y, z) \longrightarrow (0, b, 0, y, 0^n, 0^s).$$
   *(Notice that $d = 1 - b$ receives **no** Type 1 edges; it acts as a disjoint garbage-cancellation copy.)*

2. **Type 2 (Gate-verification forward chain — for both $d \in \{0, 1\}$):**
   For all $d \in \{0, 1\}$, $0 \le j \le s - 1$, $x, y \in \{0, 1\}^n$, and $z \in \{0, 1\}^s$,
   $$(1, d, j, x, y, z) \longrightarrow (1, d, j + 1, x, y, z) \quad \Longleftrightarrow \quad \mathrm{Gate}_{d, j}(x, y, z).$$

3. **Type 3 (Output edge — for both $d \in \{0, 1\}$):**
   For all $d \in \{0, 1\}$, $x, y \in \{0, 1\}^n$, and $z \in \{0, 1\}^s$,
   $$(1, d, s, x, y, z) \longrightarrow (1, d, s + 1, x, y, z) \quad \Longleftrightarrow \quad z_{s - 1} = 1.$$

No other edges exist. In particular, every edge changes either $t$ (Type 1) or increases $j$ by $1$ (Types 2–3), so $G_b^*$ is a **loopless simple directed graph** (self-loops $(x, x) \in E_b$ of $G_b$ are faithfully represented via directed 2-cycles $v_x^{(b)} \to (1, b, 0, x, x, z) \to v_x^{(b)}$).

---

## 3. Structural Decomposition and Exact Path-Length Distribution

For each $(d, x, y, z) \in \{0, 1\} \times \{0, 1\}^n \times \{0, 1\}^n \times \{0, 1\}^s$, define the chain length from $j = 0$:
$$\ell(d, x, y, z) := \max\bigl\{\, r \in \{0, \dots, s + 1\} : \text{there is a path } (1, d, 0, x, y, z) \to \dots \to (1, d, r, x, y, z) \text{ in } G_b^* \,\bigr\}.$$
Because Types 2–3 depend only on $d, x, y, z, j$ (not on $b$), $\ell(d, x, y, z)$ is independent of $b$. Specifically:
- If there is a smallest $r \in \{0, \dots, s - 1\}$ such that $\neg \mathrm{Gate}_{d, r}(x, y, z)$, then $\ell(d, x, y, z) = r$.
- Otherwise $\mathrm{Gate}_{d, j}(x, y, z)$ holds for all $0 \le j \le s - 1$ (so $z = \mathrm{tr}_d(x, y)$ and $z_{s-1} = C_d(x, y)$), and $\ell(d, x, y, z) = s + C_d(x, y) \in \{s, s + 1\}$.

**Lemma 1 (Exact distribution of $\ell$).** *For every $d \in \{0, 1\}$ and every $(x, y) \in \{0, 1\}^{2n}$, as $z$ ranges over $\{0, 1\}^s$:*
1. *For every $r \in \{0, \dots, s - 1\}$, exactly $2^{s - 1 - r}$ values of $z$ satisfy $\ell(d, x, y, z) = r$.*
2. *Exactly $1$ value of $z$ (namely $z = \mathrm{tr}_d(x, y)$) satisfies $\ell(d, x, y, z) \ge s$, and this value equals $s + 1$ if $C_d(x, y) = 1$ and $s$ if $C_d(x, y) = 0$.*

*Proof.* Fix $(d, x, y)$ and $r \in \{0, \dots, s - 1\}$. Because circuit $C_d$ is topologically ordered, each gate predicate $\mathrm{Gate}_{d, j}(x, y, z)$ expresses $z_j = \mathrm{val}_{d, j}(x, y, z_0, \dots, z_{j-1})$. Hence $\ell(d, x, y, z) = r$ holds if and only if:
- $z_j = \mathrm{val}_{d, j}(x, y, z_0, \dots, z_{j-1})$ for each $0 \le j \le r - 1$ (determining $z_0, \dots, z_{r-1}$ uniquely by induction on $j$),
- $z_r = 1 - \mathrm{val}_{d, r}(x, y, z_0, \dots, z_{r-1})$ (determining $z_r$ uniquely), and
- $z_{r+1}, \dots, z_{s-1} \in \{0, 1\}$ are completely unconstrained ($2^{s - 1 - r}$ choices).

The remaining $2^s - \sum_{r=0}^{s-1} 2^{s - 1 - r} = 1$ vector $z$ satisfies all $s$ gate predicates, i.e., $z = \mathrm{tr}_d(x, y)$, whose final bit is $z_{s-1} = C_d(x, y)$, yielding $\ell(d, x, y, z) = s + C_d(x, y)$. $\square$

**Lemma 2 (Disjoint decomposition and exact cancellation of broken suffixes).** For each $d \in \{0, 1\}$, partition the $d$-slice $V_{\mathrm{path}}^{(d)} := \{(1, d, j, x, y, z) \in V_{\mathrm{path}}\}$ into:
- $P_d := \{(1, d, j, x, y, z) : 0 \le j \le \ell(d, x, y, z)\}$ (the initial paths starting at $j = 0$), and
- $U_d := \{(1, d, j, x, y, z) : \ell(d, x, y, z) + 1 \le j \le s + 1\}$ (the broken suffixes unreachable from $j = 0$).

By definition of $\ell(d, x, y, z)$, there is no Type 2 or Type 3 edge between $P_d$ and $U_d$ in either direction (the edge from $j = \ell$ to $j = \ell + 1$ is absent), and there are no Type 1 edges incident to any vertex of $U_d$ (since every vertex of $U_d$ has $j \ge 1$). Moreover, the induced subgraph of $G_b^*$ on $U_d$ is **completely identical** (same vertex set, same edge set) for $b = 0$ and $b = 1$, because Type 2 and Type 3 edges do not depend on $b$.

Let:
- $R_b^{\mathrm{att}}$ be the induced subgraph of $G_b^*$ on $V_{\mathrm{orig}}^{(b)} \sqcup P_b$, and
- $R_{1-b}^{\mathrm{bare}}$ be the induced subgraph of $G_b^*$ on $P_{1-b}$.

Then no edge crosses between any two of the five sets $V_{\mathrm{orig}}^{(b)} \sqcup P_b$, $P_{1-b}$, $U_0$, $U_1$, and $I_{\mathrm{pad}}^{(b)}$, yielding the exact disjoint-union decomposition:
$$G_0^* \;=\; R_0^{\mathrm{att}} \;\sqcup\; R_1^{\mathrm{bare}} \;\sqcup\; U_0 \;\sqcup\; U_1 \;\sqcup\; I_{\mathrm{pad}}^{(0)},$$
$$G_1^* \;=\; R_1^{\mathrm{att}} \;\sqcup\; R_0^{\mathrm{bare}} \;\sqcup\; U_0 \;\sqcup\; U_1 \;\sqcup\; I_{\mathrm{pad}}^{(1)}.$$

*(Crucial point: although the broken-suffix subgraphs $U_0$ and $U_1$ may be completely non-isomorphic — reflecting the differing gate topologies and corrupted-trace behaviors of $C_0$ and $C_1$ — each appears **exactly once** in $G_0^*$ and **exactly once** in $G_1^*$, so they cancel identically via the identity map!)*

---

## 4. Correctness: $G_0 \cong G_1 \iff G_0^* \cong G_1^*$

### Forward direction ($G_0 \cong G_1 \implies G_0^* \cong G_1^*$)

Let $\sigma : \{0, 1\}^n \to \{0, 1\}^n$ be a bijection satisfying $(x, y) \in E_0 \iff (\sigma(x), \sigma(y)) \in E_1$ (equivalently $C_0(x, y) = C_1(\sigma(x), \sigma(y))$ for all $x, y \in \{0, 1\}^n$). We define a bijection $\phi : V(G_0^*) \to V(G_1^*)$ piecewise across the five disjoint components:

1. **On $R_0^{\mathrm{att}} \to R_1^{\mathrm{att}}$:**
   - Set $\phi(v_x^{(0)}) := v_{\sigma(x)}^{(1)}$ for every $x \in \{0, 1\}^n$.
   - For each $(x, y) \in \{0, 1\}^{2n}$, by Lemma 1 and $C_0(x, y) = C_1(\sigma(x), \sigma(y))$, the multisets $\{\ell(0, x, y, z) : z \in \{0, 1\}^s\}$ and $\{\ell(1, \sigma(x), \sigma(y), z') : z' \in \{0, 1\}^s\}$ are identical (for every $r \in \{0, \dots, s - 1\}$ both have multiplicity $2^{s - 1 - r}$; for $r = s + C_0(x, y) = s + C_1(\sigma(x), \sigma(y))$ both have multiplicity $1$; for the other value in $\{s, s+1\}$ both have multiplicity $0$). Pick any length-preserving bijection $\beta_{x, y}^{(0 \to 1)} : \{0, 1\}^s \to \{0, 1\}^s$ with $\ell(1, \sigma(x), \sigma(y), \beta_{x, y}^{(0 \to 1)}(z)) = \ell(0, x, y, z)$, and set
     $$\phi(1, 0, j, x, y, z) := \bigl(1, 1, j, \sigma(x), \sigma(y), \beta_{x, y}^{(0 \to 1)}(z)\bigr) \qquad (0 \le j \le \ell(0, x, y, z)).$$
   This is a bijection $P_0 \to P_1$ preserving $j = 0$ (hence all Type 1a/1b edges between $V_{\mathrm{orig}}^{(0)} \leftrightarrow P_0$ and $V_{\mathrm{orig}}^{(1)} \leftrightarrow P_1$) and preserving all path lengths (hence all Type 2/3 edges inside $P_0 \to P_1$, since for each $(d, x, y, z)$, the induced subgraph on $\{(1, d, j, x, y, z) : 0 \le j \le \ell(d, x, y, z)\}$ is precisely the directed path $0 \to 1 \to \dots \to \ell(d, x, y, z)$).

2. **On $R_1^{\mathrm{bare}} \to R_0^{\mathrm{bare}}$:**
   For each $(x', y') \in \{0, 1\}^{2n}$, writing $(x, y) = (\sigma^{-1}(x'), \sigma^{-1}(y'))$, we have $C_1(x', y') = C_0(x, y)$. By Lemma 1 again, pick a length-preserving bijection $\beta_{x', y'}^{(1 \to 0)} : \{0, 1\}^s \to \{0, 1\}^s$ with $\ell(0, x, y, \beta_{x', y'}^{(1 \to 0)}(z')) = \ell(1, x', y', z')$, and set
   $$\phi(1, 1, j, x', y', z') := \bigl(1, 0, j, x, y, \beta_{x', y'}^{(1 \to 0)}(z')\bigr) \qquad (0 \le j \le \ell(1, x', y', z')).$$
   This is a bijection $P_1 \to P_0$ preserving all directed path edges (and neither side has any Type 1 edges).

3. **On $U_0 \to U_0$ and $U_1 \to U_1$:**
   Set $\phi(v) := v$ (the identity map). By Lemma 2, $U_0$ and $U_1$ have identical vertex and edge sets in $G_0^*$ and $G_1^*$.

4. **On $I_{\mathrm{pad}}^{(0)} \to I_{\mathrm{pad}}^{(1)}$:**
   Since $|I_{\mathrm{pad}}^{(0)}| = |I_{\mathrm{pad}}^{(1)}|$ and all vertices in both sets are isolated, choose any bijection $I_{\mathrm{pad}}^{(0)} \to I_{\mathrm{pad}}^{(1)}$.

Since no edges cross between the five components in either graph, $\phi$ is a graph isomorphism $G_0^* \cong G_1^*$.

### Reverse direction ($G_0^* \cong G_1^* \implies G_0 \cong G_1$)

Let $\phi : V(G_0^*) \to V(G_1^*)$ be any directed-graph isomorphism.

1. **Identification of $V_{\mathrm{orig}}^{(b)}$:**
   In $G_b^*$ (since $n \ge 1$ and $s \ge 1$):
   - Every $v_x^{(b)} \in V_{\mathrm{orig}}^{(b)}$ has $\mathrm{outdeg}(v_x^{(b)}) = \mathrm{indeg}(v_x^{(b)}) = 2^{n + s} \ge 4$.
   - Every $w = (1, d, j, x, y, z) \in V_{\mathrm{path}}$ has $\mathrm{outdeg}(w) \le 2$ (at most one Type 1b edge to $v_y^{(b)}$ and at most one Type 2/3 edge to $j + 1$) and $\mathrm{indeg}(w) \le 1$ (either one Type 1a edge if $j = 0, d = b$, or at most one Type 2/3 edge if $j \ge 1$).
   - Every vertex in $I_{\mathrm{pad}}^{(b)}$ has $\mathrm{outdeg} = \mathrm{indeg} = 0$.

   Therefore $V_{\mathrm{orig}}^{(b)} = \{v \in V(G_b^*) : \mathrm{outdeg}_{G_b^*}(v) \ge 4\}$. Since $\phi$ preserves outdegrees, $\phi(V_{\mathrm{orig}}^{(0)}) = V_{\mathrm{orig}}^{(1)}$. Define the bijection $\sigma : \{0, 1\}^n \to \{0, 1\}^n$ by $\phi(v_x^{(0)}) = v_{\sigma(x)}^{(1)}$.

2. **Recovery of edges of $G_b$:**
   For any $x, y \in \{0, 1\}^n$ and $b \in \{0, 1\}$, the set of common out-neighbors of $v_x^{(b)}$ and in-neighbors of $v_y^{(b)}$ in $G_b^*$ is precisely
   $$W_b(x, y) := N^+(v_x^{(b)}) \cap N^-(v_y^{(b)}) = \bigl\{(1, b, 0, x, y, z) : z \in \{0, 1\}^s\bigr\},$$
   because the only out-neighbors of $v_x^{(b)}$ are $(1, b, 0, x, y', z)$ (via Type 1a) and the only in-neighbors of $v_y^{(b)}$ are $(1, b, 0, x', y, z)$ (via Type 1b). Since $\phi$ is an isomorphism with $\phi(v_x^{(0)}) = v_{\sigma(x)}^{(1)}$ and $\phi(v_y^{(0)}) = v_{\sigma(y)}^{(1)}$, it maps $W_0(x, y)$ bijectively onto $W_1(\sigma(x), \sigma(y))$, and also restricts to a directed-graph isomorphism $G_0^* - V_{\mathrm{orig}}^{(0)} \xrightarrow{\sim} G_1^* - V_{\mathrm{orig}}^{(1)}$.

   In $G_b^* - V_{\mathrm{orig}}^{(b)}$, the outgoing edges from any vertex $(1, d, j, x, y, z)$ form a unique directed path of length $\ell(d, x, y, z)$ starting at $w = (1, b, 0, x, y, z) \in W_b(x, y)$. By Lemma 1, there exists a vertex $w \in W_b(x, y)$ that starts a directed path of length $s + 1$ in $G_b^* - V_{\mathrm{orig}}^{(b)}$ if and only if $C_b(x, y) = 1$, i.e., $(x, y) \in E_b$.

   Since $\phi$ maps $W_0(x, y)$ bijectively to $W_1(\sigma(x), \sigma(y))$ and preserves directed paths of length $s + 1$ inside $G_b^* - V_{\mathrm{orig}}^{(b)}$, we conclude for every $(x, y) \in \{0, 1\}^{2n}$:
   $$(x, y) \in E_0 \iff (\sigma(x), \sigma(y)) \in E_1.$$
   Hence $\sigma$ is a graph isomorphism $G_0 \cong G_1$. $\square$

---

## 5. Polynomial-Size OBDD Construction

Fix the **same** variable ordering $\pi$ on the $2N$ variables $(a, b)$ for both $O_0$ and $O_1$:
$$\underbrace{t,\, t',\, d,\, d',\, j_0, \dots, j_{m-1},\, j'_0, \dots, j'_{m-1}}_{\text{header: } 4 + 2m \text{ variables}},\; \underbrace{(x_0, y_0, x'_0, y'_0), \dots, (x_{n-1}, y_{n-1}, x'_{n-1}, y'_{n-1})}_{4n \text{ variables}},\; \underbrace{(z_0, z'_0), \dots, (z_{s-1}, z'_{s-1})}_{2s \text{ variables}}.$$

We construct the canonical reduced OBDD $O_b$ top-down (and reduce bottom-up / memoize via a unique table, which takes time linear in the unreduced DAG size):

1. **Header layers ($t, t', d, d'$):** Branch completely on the 4 bits $(t, t', d, d')$ ($15$ internal nodes). All 12 combinations outside $\{(0, 1, b, b), (1, 0, b, b), (1, 1, 0, 0), (1, 1, 1, 1)\}$ point directly to the $0$-sink.

2. **Index layers ($j_0, \dots, j_{m-1}, j'_0, \dots, j'_{m-1}$):**
   - For $(0, 1, b, b)$ and $(1, 0, b, b)$: check $j = 0$ and $j' = 0$ ($2m$ nodes each) and jump to the sweep sub-OBDDs $R_{1a}$ and $R_{1b}$.
   - For $(1, 1, d, d)$ ($d \in \{0, 1\}$): build a binary decision tree on $j_0, \dots, j_{m-1}$ with at most $2^{m} - 1 < 2(s + 2)$ internal nodes. Each leaf $j \in \{0, \dots, s\}$ tests $j' = j + 1$ ($m$ nodes) and jumps to the sweep sub-OBDD $R_{\mathrm{gate}, d, j}$ (if $0 \le j \le s - 1$) or $R_{\mathrm{out}}$ (if $j = s$); all leaves $j > s$ jump to the $0$-sink.
   - Total header + index nodes: $O(s \log s)$.

3. **Sweep sub-OBDDs (over the remaining $4n + 2s$ variables):**
   - **$R_{1a}$** ($y = 0^n,\; z = 0^s,\; x = x'$): at each block $(x_r, y_r, x'_r, y'_r)$, read $x_r$ (store 1 bit), verify $y_r = 0$, verify $x'_r = x_r$, ignore $y'_r$ — at most $6$ nodes per block; at each block $(z_r, z'_r)$, verify $z_r = 0$ and ignore $z'_r$ — $1$ node per block. Total size: $O(n + s)$.
   - **$R_{1b}$** ($y' = 0^n,\; z' = 0^s,\; y = x'$): symmetric, checking $y_r = x'_r$, $y'_r = 0$, $z'_r = 0$. Total size: $O(n + s)$.
   - **$R_{\mathrm{out}}$** ($x = x',\; y = y',\; z = z',\; z_{s-1} = 1$): at each block $(x_r, y_r, x'_r, y'_r)$, store $(x_r, y_r)$ (at most 4 states) and verify $x'_r = x_r, y'_r = y_r$ — at most $11$ nodes per block; at each block $(z_r, z'_r)$, verify $z'_r = z_r$ (and $z_{s-1} = 1$ at $r = s - 1$) — at most $3$ nodes per block. Total size: $O(n + s)$.
   - **$R_{\mathrm{gate}, d, j}$** ($x = x',\; y = y',\; z = z',\; \mathrm{Gate}_{d, j}(x, y, z)$) for each $d \in \{0, 1\}$ and $0 \le j \le s - 1$:
     Because gate $g_{d, j}$ is a topologically ordered gate of fan-in at most $2$, its predicate $\mathrm{Gate}_{d, j}(x, y, z)$ depends on **at most $2$ input bits** $u_1, u_2 \in \{x_0, \dots, x_{n-1}, y_0, \dots, y_{n-1}, z_0, \dots, z_{j-1}\}$, **all** of which appear strictly before $z_j$ in $\pi$!
     As the sweep passes from left to right, it simultaneously:
     - verifies $x_r = x'_r, y_r = y'_r, z_r = z'_r$ within each block (requiring at most $2$ buffered bits inside a 4-variable block and $1$ bit inside a 2-variable block), and
     - remembers the values of whichever of $\{u_1, u_2\}$ have already been read and have not yet been consumed by $z_j$ (at most $2$ remembered bits, i.e., factor $\le 4$ states at every layer), checks $z_j = \mathrm{val}_{d, j}(u_1, u_2)$ at variable $z_j$, and immediately forgets $(u_1, u_2)$.
     Thus every layer of $R_{\mathrm{gate}, d, j}$ has at most $4 \cdot 4 = 16$ live states (in fact $\le 16$ nodes per variable, hence $\le 64(n + s)$ nodes per gate branch; in our reduced OBDD implementation the constant is much smaller).

Summing across $2s$ gate branches and $3$ auxiliary branches ($R_{1a}, R_{1b}, R_{\mathrm{out}}$), both $O_0$ and $O_1$ have size
$$|O_0|, |O_1| \;=\; O\bigl(s \log s + s(n + s)\bigr) \;=\; O\bigl(s(n + s)\bigr)$$
(and even if padded to complete/levelized OBDDs where no variable is skipped along any path, the size stays $O(s(n + s))$). All steps — topological sorting, padding, and unique-table OBDD construction — run in deterministic time $\mathrm{poly}(|C_0| + |C_1|)$.

*(Check of edge cases: if a gate is $\mathrm{CONST}_0/\mathrm{CONST}_1$, it remembers $0$ bits and checks $z_j = c$; if a binary gate takes the same wire twice, e.g., $g_a \land g_a$, it remembers $1$ bit; if $s = 1$, $m = 2$, $j \in \{0, 1, 2\}$, $2^{n+s} \ge 4$ holds for all $n \ge 1$. In every case, $O_0$ and $O_1$ are exact, canonical reduced OBDDs encoding $E_0^*$ and $E_1^*$ over the exact same $2N$ variables and variable order $\pi$.)*

This proves $\mathsf{cir}(\mathrm{GI}) \le_m^p \mathsf{obdd}(\mathrm{GI})$. Combined with `TR15-100` Theorem 6, $\mathsf{obdd}(\mathrm{GI}) \equiv_m^p \mathsf{cnf}(\mathrm{GI}) \equiv_m^p \mathsf{dnf}(\mathrm{GI}) \equiv_m^p \mathsf{cir}(\mathrm{GI})$. $\blacksquare$

---

## Remark (Undirected graphs)

Although `TR15-100` §4 explicitly states that $\mathsf{cir}(\mathrm{GI}), \mathsf{cnf}(\mathrm{GI}), \mathsf{dnf}(\mathrm{GI}), \mathsf{obdd}(\mathrm{GI})$ are defined for directed graphs, the same proof adapts immediately to loopless undirected graphs (where $\{x, y\} \in E_b \iff x \ne y \land (C_b(x, y) \lor C_b(y, x))$): replace each $C_b$ by $C_b^{\mathrm{sym}}(x, y) := C_b(x, y) \lor C_b(y, x)$, symmetrize edge families 1–3 by adding their reverses, and restrict Type 1 to $x \ne y$ (1 extra state bit during the $(x_r, y_r, x'_r, y'_r)$ sweep). Then every $v_x^{(b)} \in V_{\mathrm{orig}}^{(b)}$ has undirected degree $2(2^n - 1) 2^s \ge 4$ (for $n \ge 1, s \ge 1$) while every vertex in $V_{\mathrm{path}}$ has degree $\le 3$, so $\phi(V_{\mathrm{orig}}^{(0)}) = V_{\mathrm{orig}}^{(1)}$ and the common-neighbor set $W_b(\{x, y\}) = \{(1, b, 0, x, y, z), (1, b, 0, y, x, z) : z \in \{0, 1\}^s\}$ recovers $\{x, y\} \in E_b$ identically.
