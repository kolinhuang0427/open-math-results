# Proof: Tight Complexity of Theorems 15 and 16 ($\Pi_2^p$-Complete and $\mathrm{NP}$-Complete)

We close all three complexity gaps in Theorems 15 and 16 of Orna Kupferman and Gal Vardi, *"Eulerian Paths with Regular Constraints"*, *MFCS 2016*, LIPIcs Vol. 58, pp. 62:1–62:15, `doi:10.4230/LIPIcs.MFCS.2016.62`, Section 8 (p. 62:13):

- **Theorem A (Theorem 16a & Theorem 15):** Deciding $\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ (for two labeled directed graphs $G, G'$) and deciding $L \subseteq \mathrm{EL}(G)$ (for a labeled directed graph $G$ and a regular language $L$ given by a DFA, NFA, or RE) are both **$\Pi_2^p$-complete**, even when $G$ and $G'$ are **simple** (no self-loops, no parallel edges) and $L$ is given by an acyclic DFA or a star-free RE.
- **Theorem B (Theorem 16b):** Deciding $\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$ (for two labeled directed graphs $G, G'$) is **$\mathrm{NP}$-complete**.

Upper bounds for Theorem A ($\Pi_2^p$) and the lower bound for Theorem B ($\mathrm{NP}$-hard) are already established in Theorems 15 and 16 of the paper.

---

## 1. Proof of Theorem B ($\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$ is $\mathrm{NP}$-complete)

$\mathrm{NP}$-hardness is proved in Theorem 16 of the paper (given $G$ and $w$, let $G'$ be a simple directed path labeled $w$; then $w \in \mathrm{EL}(G) \iff \mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$).

For membership in $\mathrm{NP}$: let $G = \langle V, E, l \rangle$ and $G' = \langle V', E', l' \rangle$ be two $\Sigma$-labeled directed graphs (possibly with loops and parallel edges). If $|E| \neq |E'|$, reject (every word in $\mathrm{EL}(G)$ has length $|E|$ and every word in $\mathrm{EL}(G')$ has length $|E'|$). If $|E| = |E'| = 0$, accept iff $\mathrm{EL}(G) \neq \emptyset$ and $\mathrm{EL}(G') \neq \emptyset$ (decidable in linear time by Theorem 1). Otherwise let $k := |E| = |E'| \ge 1$. A nondeterministic polynomial-time Turing machine guesses a sequence $P = (e_1, \dots, e_k)$ of edges from $E$ and a sequence $P' = (e'_1, \dots, e'_k)$ of edges from $E'$, and verifies in polynomial time that:
1. $P$ is a permutation of $E$ and for every $1 \le t < k$ the head of $e_t$ equals the tail of $e_{t+1}$ (so $P$ is an EP in $G$);
2. $P'$ is a permutation of $E'$ and for every $1 \le t < k$ the head of $e'_t$ equals the tail of $e'_{t+1}$ (so $P'$ is an EP in $G'$);
3. $l(e_t) = l'(e'_t)$ for every $1 \le t \le k$ (so $l(P) = l'(P')$).

Clearly $(P, P')$ exists iff $\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$, and the certificate has size $O(|E| \log |E|)$ and is checked in polynomial time. Thus $\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset \in \mathrm{NP}$, completing Theorem B. $\square$

---

## 2. Proof of Theorem A ($\Pi_2^p$-Completeness of $\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ and $L \subseteq \mathrm{EL}(G)$)

### 2.1 Source Problem and Normalization

We reduce from $\forall\exists\text{-3SAT}$ (known to be $\Pi_2^p$-complete): given a quantified 3-CNF formula
$$\Phi \;=\; \forall y_1 \dots \forall y_r \; \exists x_1 \dots \exists x_n \; \bigwedge_{k=1}^m C_k(\vec{x}, \vec{y}),$$
where each clause $C_k$ is a disjunction of $3$ literals over $\{y_1, \dots, y_r, x_1, \dots, x_n\}$, decide whether for every assignment $\vec{y} \in \{0,1\}^r$ there exists an assignment $\vec{x} \in \{0,1\}^n$ satisfying every $C_k$.

By introducing unused dummy variables or a tautological clause $(x_1 \lor \neg x_1 \lor y_1)$ if needed, assume without loss of generality that $r \ge 1$, $n \ge 1$, and $m \ge 1$. Note that a clause may contain repeated literals; we distinguish the $3m$ **literal occurrences** $\Lambda := \{(k, s) : k \in [m],\, s \in \{1, 2, 3\}\}$, where $[t] := \{1, \dots, t\}$.

For each variable $v \in \{y_1, \dots, y_r, x_1, \dots, x_n\}$, let $\Lambda^+(v) \subseteq \Lambda$ be the set of literal occurrences of the positive literal $v$, and $\Lambda^-(v) \subseteq \Lambda$ the set of literal occurrences of the negative literal $\neg v$. Define:
$$d_j := \max\bigl(|\Lambda^+(y_j)|,\, |\Lambda^-(y_j)|,\, 1\bigr) \quad (j \in [r]), \qquad d'_i := \max\bigl(|\Lambda^+(x_i)|,\, |\Lambda^-(x_i)|,\, 1\bigr) \quad (i \in [n]).$$
Observe that
$$\sum_{j=1}^r 2 d_j + \sum_{i=1}^n 2 d'_i \;\ge\; \sum_{j=1}^r \bigl(|\Lambda^+(y_j)| + |\Lambda^-(y_j)|\bigr) + \sum_{i=1}^n \bigl(|\Lambda^+(x_i)| + |\Lambda^-(x_i)|\bigr) \;=\; |\Lambda| \;=\; 3m.$$
Since $m \ge 1$, dividing by $2$ yields
$$N_c := \sum_{j=1}^r d_j + \sum_{i=1}^n d'_i - m \;\ge\; \frac{3m}{2} - m \;=\; \frac{m}{2} \;>\; 0,$$
so $N_c$ is a positive integer.

### 2.2 Alphabet and Fixed Lengths

Define the alphabet (size $3r + n + m + 4$), writing $\mathsf{r}$ for the cleanup letter (distinct from the integer $r$):
$$\Sigma := \{c, g, \mathsf{r}\} \;\cup\; \{a_j, b_j, f_j : j \in [r]\} \;\cup\; \{f'_i : i \in [n]\} \;\cup\; \{d_0, d_1, \dots, d_m\}.$$

Define the prefix length
$$P := \sum_{j=1}^r (2 + 3 d_j) + \sum_{i=1}^n 3 d'_i + (4m + 1),$$
and the cleanup word
$$S_{\mathrm{clean}} := (\mathsf{r}\mathsf{r})^P \cdot \Bigl(\prod_{j=1}^r (\mathsf{r} a_j \mathsf{r})(\mathsf{r} b_j \mathsf{r})(\mathsf{r} f_j \mathsf{r})^{2 d_j}\Bigr) \cdot \Bigl(\prod_{i=1}^n (\mathsf{r} f'_i \mathsf{r})^{2 d'_i}\Bigr) \cdot (\mathsf{r} g \mathsf{r})^{4m} \cdot (\mathsf{r} c \mathsf{r})^{N_c}.$$

For each assignment $\vec{y} = (y_1, \dots, y_r) \in \{0,1\}^r$, define the word
$$w(\vec{y}) := \Bigl(\prod_{j=1}^r u_j(y_j) \, (f_j c f_j)^{d_j}\Bigr) \cdot \Bigl(\prod_{i=1}^n (f'_i c f'_i)^{d'_i}\Bigr) \cdot d_0 \, (g c g) d_1 \, (g c g) d_2 \cdots (g c g) d_m \cdot S_{\mathrm{clean}},$$
where $u_j(0) := a_j b_j$ and $u_j(1) := b_j a_j$. Notice that every $w(\vec{y})$ has prefix length exactly $P$ (before $S_{\mathrm{clean}}$) and total length $P + |S_{\mathrm{clean}}|$. Moreover, define the language
$$L_\Phi := \{w(\vec{y}) : \vec{y} \in \{0,1\}^r\}.$$

### 2.3 Construction of $G'$ (and $L_\Phi$)

Build a $\Sigma$-labeled directed graph $G'$ as a single directed backbone chain whose length equals $P + |S_{\mathrm{clean}}| - 2r$, with two self-loops added at $r$ distinguished vertices $z_1, \dots, z_r$ along the prefix:
- Start at $w_0$.
- For $j = 1, \dots, r$: arrive at vertex $z_j$; attach one self-loop $(z_j, z_j)$ labeled $a_j$ and one self-loop $(z_j, z_j)$ labeled $b_j$; then attach a directed path of length $3 d_j$ labeled $(f_j c f_j)^{d_j}$ ending at $z_{j+1}$ (with $z_{r+1} := z'_1$).
- Append a single directed path of length $\sum_{i=1}^n 3 d'_i + (4m + 1) + |S_{\mathrm{clean}}|$ from $z'_1$ to a terminal vertex $w_{\mathrm{end}}$, labeled
  $$\Bigl(\prod_{i=1}^n (f'_i c f'_i)^{d'_i}\Bigr) \cdot d_0 (g c g) d_1 \cdots (g c g) d_m \cdot S_{\mathrm{clean}}.$$

**Claim 1.** $\mathrm{EL}(G') = L_\Phi$, and $L_\Phi$ is recognized by an acyclic DFA (hence NFA) of size $O(|E(G')|)$ and by the regular expression
$$R_\Phi := \Bigl(\prod_{j=1}^r (a_j b_j + b_j a_j)(f_j c f_j)^{d_j}\Bigr) \cdot \Bigl(\prod_{i=1}^n (f'_i c f'_i)^{d'_i}\Bigr) \cdot d_0 (g c g) d_1 \cdots (g c g) d_m \cdot S_{\mathrm{clean}},$$
all constructible in polynomial time in $|\Phi|$.

*Proof of Claim 1.* In $G'$, $\mathrm{outdeg}(w_0) = \mathrm{indeg}(w_0) + 1$, $\mathrm{indeg}(w_{\mathrm{end}}) = \mathrm{outdeg}(w_{\mathrm{end}}) + 1$, and all other vertices satisfy $\mathrm{indeg} = \mathrm{outdeg}$. Since $G'$ is connected, every EP starts at $w_0$ and ends at $w_{\mathrm{end}}$. Each $z_j$ is visited once along the backbone (before leaving via the unique outgoing $f_j$-edge, since $d_j \ge 1$), so at $z_j$ the EP must traverse both self-loops before departing, choosing either $a_j b_j$ or $b_j a_j$; every other edge lies on a unique deterministic chain. Thus $\mathrm{EL}(G') = \{w(\vec{y}) : \vec{y} \in \{0,1\}^r\} = L_\Phi$. Replacing each $(z_j, a_j/b_j)$ self-loop pair by a 4-vertex diamond $(z_j \xrightarrow{a_j} z_j^{0} \xrightarrow{b_j} \hat{z}_j,\; z_j \xrightarrow{b_j} z_j^{1} \xrightarrow{a_j} \hat{z}_j)$ gives an acyclic DFA of size $|E(G')| + r + 1$ accepting $L_\Phi$, and $R_\Phi$ has literal length $O(|E(G')|)$. $\square$

### 2.4 Construction of $G$

We first construct a set of **core** (non-$\mathsf{r}$) directed labeled edges $E_{\mathrm{core}}$ on a vertex set $V$, and then add cleanup $\mathsf{r}$-edges incident to a designated hub vertex $H \in V$.

**Shared literal-occurrence edges.** For every literal occurrence $\lambda \in \Lambda$, create two distinct vertices $u_\lambda, v_\lambda \in V$ and a single core edge
$$e_\lambda := (u_\lambda, v_\lambda) \quad \text{with label } c.$$
Intuitively, $e_\lambda$ is *unconsumed* after the variable phase iff the literal at $\lambda$ evaluates to **true**.

**Universal variable gadgets ($j = 1, \dots, r$).** Create distinct vertices $s_1, \dots, s_r, s_{r+1}$ (we identify $s_{r+1} := s'_1$). For each $j \in [r]$:
- Create $m_j^0, t_j^0, m_j^1, t_j^1 \in V$, and add core edges:
  - Branch $0$ ($y_j = 0$): $(s_j, m_j^0)$ labeled $a_j$, and $(m_j^0, t_j^0)$ labeled $b_j$.
  - Branch $1$ ($y_j = 1$): $(s_j, m_j^1)$ labeled $b_j$, and $(m_j^1, t_j^1)$ labeled $a_j$.
- For each polarity $\sigma \in \{0, 1\}$, we associate the literal occurrences that evaluate to **false** when $y_j = \sigma$: let $\Lambda_{j,\sigma} := \Lambda^+(y_j)$ if $\sigma = 0$, and $\Lambda_{j,\sigma} := \Lambda^-(y_j)$ if $\sigma = 1$. Since $|\Lambda_{j,\sigma}| \le d_j$, list its elements and pad with $d_j - |\Lambda_{j,\sigma}|$ fresh dummy pairs $(u, v)$ (each with a fresh core edge $(u, v)$ labeled $c$, NOT connected to any clause gadget) to obtain a sequence of exactly $d_j$ distinct pairs $(u_{j,\sigma,1}, v_{j,\sigma,1}), \dots, (u_{j,\sigma,d_j}, v_{j,\sigma,d_j})$.
- Create $d_j - 1$ distinct chain vertices $p_{j,\sigma,1}, \dots, p_{j,\sigma,d_j-1} \in V$, and set $p_{j,\sigma,0} := t_j^\sigma$ and $p_{j,\sigma,d_j} := s_{j+1}$. For each $t \in [d_j]$, add two core edges:
  $$(p_{j,\sigma,t-1}, u_{j,\sigma,t}) \text{ labeled } f_j, \qquad (v_{j,\sigma,t}, p_{j,\sigma,t}) \text{ labeled } f_j.$$
  (Each pair $(u_{j,\sigma,t}, v_{j,\sigma,t})$ already contains the core $c$-edge $(u_{j,\sigma,t}, v_{j,\sigma,t})$, either $e_\lambda$ for a real literal occurrence $\lambda \in \Lambda_{j,\sigma}$ or a dummy $c$-edge.)

**Existential variable gadgets ($i = 1, \dots, n$).** Create distinct vertices $s'_1, \dots, s'_n, s'_{n+1}$ (we identify $s'_{n+1} := s_{\mathrm{end}}$). For each $i \in [n]$ and each polarity $\sigma \in \{0, 1\}$:
- Let $\Lambda'_{i,\sigma} := \Lambda^+(x_i)$ if $\sigma = 0$, and $\Lambda'_{i,\sigma} := \Lambda^-(x_i)$ if $\sigma = 1$. Pad with $d'_i - |\Lambda'_{i,\sigma}|$ fresh dummy pairs $(u, v)$ (each with a fresh core $c$-edge $(u, v)$) to obtain a sequence of exactly $d'_i$ distinct pairs $(u'_{i,\sigma,1}, v'_{i,\sigma,1}), \dots, (u'_{i,\sigma,d'_i}, v'_{i,\sigma,d'_i})$.
- Create $d'_i - 1$ distinct chain vertices $p'_{i,\sigma,1}, \dots, p'_{i,\sigma,d'_i-1} \in V$, and set $p'_{i,\sigma,0} := s'_i$ and $p'_{i,\sigma,d'_i} := s'_{i+1}$. For each $t \in [d'_i]$, add two core edges:
  $$(p'_{i,\sigma,t-1}, u'_{i,\sigma,t}) \text{ labeled } f'_i, \qquad (v'_{i,\sigma,t}, p'_{i,\sigma,t}) \text{ labeled } f'_i.$$

**Clause gadgets ($k = 1, \dots, m$).** Create distinct vertices $p_1, q_1, \dots, p_m, q_m, H \in V$ (set $p_{m+1} := H$).
- Add core edge $d_0 := (s_{\mathrm{end}}, p_1)$ labeled $d_0$.
- For each $k \in [m]$:
  - Add core edge $d_k := (q_k, p_{k+1})$ labeled $d_k$ (note $d_m = (q_m, H)$).
  - For each slot $s \in \{1, 2, 3\}$, let $\lambda = (k, s) \in \Lambda$ and add two core edges:
    $$(p_k, u_\lambda) \text{ labeled } g, \qquad (v_\lambda, q_k) \text{ labeled } g.$$

**Cleanup $\mathsf{r}$-edges.** Add to $E(G)$ the following $\mathsf{r}$-labeled edges (parallel edges are allowed in $G$):
- For every core edge $e = (x, y) \in E_{\mathrm{core}} \setminus \{d_m\}$: add $r_e^{\mathrm{in}} := (H, x)$ and $r_e^{\mathrm{out}} := (y, H)$, both labeled $\mathsf{r}$.
- For $d_m = (q_m, H)$: add $r_{d_m}^{\mathrm{in}} := (H, q_m)$, labeled $\mathsf{r}$.
- Add $r_{\mathrm{start}} := (s_1, H)$, labeled $\mathsf{r}$.

### 2.5 Exact Edge Counts and Structural Properties of $G$

We tally every edge in $E_{\mathrm{core}}$ by label:
- $a_j$: $2$ edges per $j \in [r]$ (one on Branch $0$, one on Branch $1$).
- $b_j$: $2$ edges per $j \in [r]$ (one on Branch $0$, one on Branch $1$).
- $f_j$: $4 d_j$ edges per $j \in [r]$ ($2 d_j$ on Branch $0$, $2 d_j$ on Branch $1$).
- $f'_i$: $4 d'_i$ edges per $i \in [n]$ ($2 d'_i$ on Branch $0$, $2 d'_i$ on Branch $1$).
- $d_0, \dots, d_m$: $1$ edge each ($m + 1$ total).
- $g$: $6m$ edges ($2$ per literal occurrence in $\Lambda$).
- $c$: each $\lambda \in \Lambda$ appears once in $E_{\mathrm{core}}$ ($3m$ real edges), plus $\sum_j (2 d_j - |\Lambda^+(y_j)| - |\Lambda^-(y_j)|) + \sum_i (2 d'_i - |\Lambda^+(x_i)| - |\Lambda^-(x_i)|)$ dummy edges; since $\sum |\Lambda^\pm| = 3m$, the total number of $c$-edges is exactly $2 \sum_{j=1}^r d_j + 2 \sum_{i=1}^n d'_i$.

Let $N_{\mathrm{rem}} := \sum_{j=1}^r (2 + 2 d_j) + \sum_{i=1}^n 2 d'_i + 4m + N_c$. Then:
- $|E_{\mathrm{core}}| = \sum_{j=1}^r (4 + 4 d_j) + \sum_{i=1}^n 4 d'_i + (m + 1) + 6m + (2 \sum_{j=1}^r d_j + 2 \sum_{i=1}^n d'_i) = P + N_{\mathrm{rem}}$ (check: $P = \sum_j (2 + 3 d_j) + \sum_i 3 d'_i + 4m + 1$, and $P + N_{\mathrm{rem}} = \sum_j (4 + 5 d_j) + \sum_i 5 d'_i + 8m + 1 + (\sum_j d_j + \sum_i d'_i - m) = \sum_j (4 + 6 d_j) + \sum_i 6 d'_i + 7m + 1$ — exact!).
- Number of $\mathsf{r}$-edges: $2(|E_{\mathrm{core}}| - 1) + 1 + 1 = 2 |E_{\mathrm{core}}| = 2P + 2 N_{\mathrm{rem}}$.
- Total edges in $G$: $|E(G)| = 3 |E_{\mathrm{core}}| = 3P + 3 N_{\mathrm{rem}}$.
- Length of $S_{\mathrm{clean}}$: $2P + \sum_j (6 + 6 d_j) + \sum_i 6 d'_i + 12m + 3 N_c = 2P + 3 N_{\mathrm{rem}}$.
- Hence $|w(\vec{y})| = P + |S_{\mathrm{clean}}| = 3P + 3 N_{\mathrm{rem}} = |E(G)|$!

**Degrees and connectivity.** Each triple $\{e = (x,y), r_e^{\mathrm{in}} = (H,x), r_e^{\mathrm{out}} = (y,H)\}$ ($e \in E_{\mathrm{core}} \setminus \{d_m\}$) contributes $0$ to $\mathrm{outdeg}(v) - \mathrm{indeg}(v)$ for every $v \in V$. The pair $\{d_m = (q_m, H), r_{d_m}^{\mathrm{in}} = (H, q_m)\}$ contributes $0$ to $\mathrm{outdeg}(v) - \mathrm{indeg}(v)$ for every $v \in V$. The remaining edge $r_{\mathrm{start}} = (s_1, H)$ gives:
$$\mathrm{outdeg}(s_1) = \mathrm{indeg}(s_1) + 1, \qquad \mathrm{indeg}(H) = \mathrm{outdeg}(H) + 1, \qquad \mathrm{indeg}(v) = \mathrm{outdeg}(v) \;\; \forall v \in V \setminus \{s_1, H\}.$$
Since every vertex $v \in V \setminus \{H\}$ is incident to at least one core edge, it has a directed edge to or from $H$ via $\mathsf{r}$-edges, so $G$ is connected (in fact strongly connected). Therefore, by Theorem 1 of the paper, every Eulerian path in $G$ starts at $s_1$ and ends at $H$.

Finally, notice $|V| = O(r + n + m)$, $|E(G)| = O(r + n + m)$, and $G$ is constructed in polynomial time in $|\Phi|$.

### 2.6 Correctness: $\Phi$ is True $\iff \mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ ($\iff L_\Phi \subseteq \mathrm{EL}(G)$)

Since $\mathrm{EL}(G') = L_\Phi = \{w(\vec{y}) : \vec{y} \in \{0,1\}^r\}$, it suffices to show that for every $\vec{y} \in \{0,1\}^r$,
$$w(\vec{y}) \in \mathrm{EL}(G) \iff \exists \vec{x} \in \{0,1\}^n \text{ such that } \bigwedge_{k=1}^m C_k(\vec{x}, \vec{y}) = 1.$$

**($\Leftarrow$)** Fix $\vec{y} \in \{0,1\}^r$ and suppose $\vec{x} \in \{0,1\}^n$ satisfies every clause $C_k$. Build a prefix path $Q_{\mathrm{pref}}$ of length $P$ from $s_1$ to $H$ using only core edges:
1. For $j = 1, \dots, r$: starting at $s_j$, traverse Branch $y_j$ ($s_j \to m_j^{y_j} \to t_j^{y_j}$, reading $u_j(y_j)$), followed by its entire chain $p_{j,y_j,0} \to u_{j,y_j,1} \to v_{j,y_j,1} \to p_{j,y_j,1} \to \dots \to p_{j,y_j,d_j} = s_{j+1}$ (reading $(f_j c f_j)^{d_j}$). This uses $e_\lambda$ for all $\lambda \in \Lambda_{j,y_j}$ (i.e., precisely the literal occurrences of $y_j$ falsified by $y_j$).
2. For $i = 1, \dots, n$: starting at $s'_i$, traverse Branch $x_i$ ($p'_{i,x_i,0} \to u'_{i,x_i,1} \to v'_{i,x_i,1} \to \dots \to p'_{i,x_i,d'_i} = s'_{i+1}$, reading $(f'_i c f'_i)^{d'_i}$). This uses $e_\lambda$ for all $\lambda \in \Lambda'_{i,x_i}$ (precisely the literal occurrences of $x_i$ falsified by $x_i$).
3. Traverse $d_0 = (s_{\mathrm{end}}, p_1)$.
4. For $k = 1, \dots, m$: since $(\vec{x}, \vec{y})$ satisfies $C_k$, choose a literal occurrence $\lambda_k = (k, s_k) \in \Lambda$ evaluating to **true** under $(\vec{x}, \vec{y})$. Because $\lambda_k$ is not falsified, the core edge $e_{\lambda_k} = (u_{\lambda_k}, v_{\lambda_k})$ was NOT used in steps 1–2. Traverse $p_k \xrightarrow{g} u_{\lambda_k} \xrightarrow{c} v_{\lambda_k} \xrightarrow{g} q_k \xrightarrow{d_k} p_{k+1}$ (reading $g c g d_k$), arriving at $p_{m+1} = H$.

All edges in $Q_{\mathrm{pref}}$ are pairwise distinct core edges: the variable chains use disjoint sets of $(u, v)$ pairs (distinct literal occurrences $\lambda \in \Lambda$ and distinct dummy pairs), and step 4 uses only true literal occurrences $\lambda_k$, which are disjoint from all falsified occurrences and all dummies; every other edge is unique to its step. Thus $Q_{\mathrm{pref}}$ is a simple-in-edges path $s_1 = \nu_0 \xrightarrow{e_1} \nu_1 \xrightarrow{e_2} \cdots \xrightarrow{e_P} \nu_P = H$ of length $P$ with $e_P = d_m$ and $e_1, \dots, e_{P-1} \in E_{\mathrm{core}} \setminus \{d_m\}$.

Now complete $Q_{\mathrm{pref}}$ from $H$ to $H$ using every remaining edge of $G$ exactly once, reading $S_{\mathrm{clean}}$:
- None of the $2 |E_{\mathrm{core}}|$ $\mathsf{r}$-edges have been used yet.
- For each $e = (x, y) \in E_{\mathrm{rem}} := E_{\mathrm{core}} \setminus \{e_1, \dots, e_P\}$ (note $d_m \notin E_{\mathrm{rem}}$), reserve the 3-edge cycle $\gamma_e := (r_e^{\mathrm{in}}, e, r_e^{\mathrm{out}})$, i.e., $H \xrightarrow{\mathsf{r}} x \xrightarrow{e} y \xrightarrow{\mathsf{r}} H$, which reads $\mathsf{r} \cdot l(e) \cdot \mathsf{r}$.
- The remaining unreserved $\mathsf{r}$-edges are precisely:
  - $r_{e_{t+1}}^{\mathrm{in}} = (H, \nu_t)$ for $t = 0, \dots, P - 1$ (since $e_P = d_m$ has $r_{d_m}^{\mathrm{in}} = (H, \nu_{P-1})$),
  - $r_{\mathrm{start}} = (\nu_0, H)$, and
  - $r_{e_t}^{\mathrm{out}} = (\nu_t, H)$ for $t = 1, \dots, P - 1$.
  For $t = 0$, follow $(r_{e_1}^{\mathrm{in}}, r_{\mathrm{start}})$ ($H \xrightarrow{\mathsf{r}} \nu_0 \xrightarrow{\mathsf{r}} H$); for each $t = 1, \dots, P - 1$, follow $(r_{e_{t+1}}^{\mathrm{in}}, r_{e_t}^{\mathrm{out}})$ ($H \xrightarrow{\mathsf{r}} \nu_t \xrightarrow{\mathsf{r}} H$). Together these $P$ cycles return to $H$ and read $(\mathsf{r}\mathsf{r})^P$.
- Finally, from $H$, execute the cycles $\gamma_e$ for all $e \in E_{\mathrm{rem}}$ in the exact label order of $S_{\mathrm{clean}}$: the label multiplicities in $E_{\mathrm{rem}}$ are $1$ of each $a_j, b_j$; $2 d_j$ of each $f_j$; $2 d'_i$ of each $f'_i$; $6m - 2m = 4m$ of $g$; $(2\sum_j d_j + 2\sum_i d'_i) - (\sum_j d_j + \sum_i d'_i + m) = N_c$ of $c$; and $0$ of $d_0, \dots, d_m$.

Every edge of $G$ is traversed exactly once and the resulting word is $w(\vec{y})$, so $w(\vec{y}) \in \mathrm{EL}(G)$.

**($\Rightarrow$)** Fix $\vec{y} \in \{0,1\}^r$ and suppose $w(\vec{y}) \in \mathrm{EL}(G)$, witnessed by an Eulerian path $Q$ of $G$. By the degree condition, $Q$ starts at $s_1$. Consider the first $P$ edges of $Q$, which read the prefix of $w(\vec{y})$ before $S_{\mathrm{clean}}$. Because $\mathsf{r}$ does **not** occur among the first $P$ letters of $w(\vec{y})$, no $\mathsf{r}$-edge is used in this prefix.

We trace the prefix step by step using only core edges:
1. For $j = 1, \dots, r$ inductively, the prefix enters $s_j$ right before reading $u_j(y_j)(f_j c f_j)^{d_j}$.
   - The only core edges leaving $s_j$ are $(s_j, m_j^0)$ (labeled $a_j$) and $(s_j, m_j^1)$ (labeled $b_j$). Thus reading $u_j(y_j)$ ($a_j b_j$ if $y_j = 0$, $b_j a_j$ if $y_j = 1$) uniquely forces the path to take Branch $y_j$ and arrive at $t_j^{y_j} = p_{j,y_j,0}$.
   - Next, for each $t = 1, \dots, d_j$, upon standing at $p_{j,y_j,t-1}$ and reading $f_j c f_j$: the unique outgoing core edge of $p_{j,y_j,t-1}$ is $(p_{j,y_j,t-1}, u_{j,y_j,t})$ (labeled $f_j$); the unique outgoing core edge of $u_{j,y_j,t}$ is the $c$-edge $(u_{j,y_j,t}, v_{j,y_j,t})$; and the unique outgoing $f_j$-edge of $v_{j,y_j,t}$ is $(v_{j,y_j,t}, p_{j,y_j,t})$ (its only other outgoing core edge, if $\lambda$ is non-dummy, is labeled $g \neq f_j$). Hence the path arrives at $p_{j,y_j,d_j} = s_{j+1}$, having traversed $e_\lambda$ for **every** $\lambda \in \Lambda_{j,y_j}$.
2. For $i = 1, \dots, n$ inductively, the prefix enters $s'_i$ right before reading $(f'_i c f'_i)^{d'_i}$.
   - The only outgoing core edges of $s'_i$ are $(s'_i, u'_{i,0,1})$ and $(s'_i, u'_{i,1,1})$, both labeled $f'_i$. Let $x_i \in \{0,1\}$ denote the branch chosen by the first $f'_i$-edge.
   - By the exact same uniqueness of outgoing core edges ($c$ from $u'_{i,x_i,t}$, and $f'_i$ from $v'_{i,x_i,t}$ and $p'_{i,x_i,t}$), reading $(f'_i c f'_i)^{d'_i}$ uniquely forces the path through all $d'_i$ pairs of Branch $x_i$ to $p'_{i,x_i,d'_i} = s'_{i+1}$, having traversed $e_\lambda$ for **every** $\lambda \in \Lambda'_{i,x_i}$.
3. This defines an assignment $\vec{x} = (x_1, \dots, x_n) \in \{0,1\}^n$ such that every literal occurrence $\lambda \in \Lambda$ falsified by $(\vec{x}, \vec{y})$ has already had its edge $e_\lambda$ traversed by $Q$.
4. At $s_{\mathrm{end}}$, the unique outgoing core edge is $d_0 = (s_{\mathrm{end}}, p_1)$, landing at $p_1$.
5. For $k = 1, \dots, m$ inductively, the prefix stands at $p_k$ right before reading $g c g d_k$.
   - The only outgoing core edges of $p_k$ are $(p_k, u_\lambda)$ (labeled $g$) for the $3$ literal occurrences $\lambda = (k, s)$ ($s \in \{1, 2, 3\}$) in $C_k$. Let $\lambda_k$ be the one chosen.
   - The unique outgoing core edge of $u_{\lambda_k}$ is $e_{\lambda_k} = (u_{\lambda_k}, v_{\lambda_k})$ (labeled $c$). Because $Q$ traverses every edge of $G$ only once, $e_{\lambda_k}$ cannot have been traversed in steps 1–2. Therefore $\lambda_k$ is NOT falsified by $(\vec{x}, \vec{y})$, i.e., $\lambda_k$ evaluates to **true** under $(\vec{x}, \vec{y})$, satisfying clause $C_k$.
   - The unique outgoing $g$-edge of $v_{\lambda_k}$ goes to $q_k$, and the unique outgoing core edge of $q_k$ is $d_k = (q_k, p_{k+1})$, landing at $p_{k+1}$.

Thus $\vec{x}$ satisfies every clause $C_1, \dots, C_m$, proving $\exists \vec{x} \in \{0,1\}^n \bigwedge_{k=1}^m C_k(\vec{x}, \vec{y}) = 1$.

### 2.7 Simplification to Simple Graphs

If simple graphs (no loops, no parallel edges) are required, apply the uniform edge-subdivision transform with one fresh alphabet symbol $\# \notin \Sigma$: replace every edge $e = (x, y)$ labeled $\sigma$ in $G$ (and likewise in $G'$) by a fresh vertex $w_e$ and two edges $(x, w_e)$ labeled $\sigma$ and $(w_e, y)$ labeled $\#$. Since every vertex $w_e$ is distinct and has $\mathrm{indeg}(w_e) = \mathrm{outdeg}(w_e) = 1$, both resulting graphs $G_{\mathrm{simp}}$ and $G'_{\mathrm{simp}}$ are simple (no self-loops since $x \neq w_e \neq y$, and no parallel edges since each $w_e$ is unique to $e$). Moreover, EPs of $G_{\mathrm{simp}}$ (resp. $G'_{\mathrm{simp}}$) are in exact bijection with EPs of $G$ (resp. $G'$) under the injective morphism $h(\sigma) := \sigma\#$. Therefore
$$\mathrm{EL}(G'_{\mathrm{simp}}) \subseteq \mathrm{EL}(G_{\mathrm{simp}}) \iff \mathrm{EL}(G') \subseteq \mathrm{EL}(G),$$
and replacing each letter $\sigma$ in $R_\Phi$ (or the acyclic DFA for $L_\Phi$) by $\sigma\#$ yields $h(L_\Phi) \subseteq \mathrm{EL}(G_{\mathrm{simp}}) \iff L_\Phi \subseteq \mathrm{EL}(G)$, all of polynomial size.

Combining Claims 1, 2.5, 2.6, and 2.7 with the $\Pi_2^p$ upper bounds of Theorems 15 and 16 completes the proof of Theorem A. $\square$
