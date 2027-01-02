# Refutation of the $O(|V_G|\cdot\log|V_G|)$ Hypothesis for Algorithm 3 on Site Graphs

**Target:** [TARGET.md](TARGET.md) — Nicolas Oury, Michael Pedersen, and Rasmus Petersen, *"Canonical Labelling of Site Graphs"*, *CompMod 2013*, *EPTCS* **116** (2013), pp. 13–28 (`doi:10.4204/EPTCS.116.3`, `arXiv:1306.2405v1`).

**Status / Verifier:** Self-contained proof below for all primes $p \ge 29$ (with construction valid for all primes $p \ge 11$). [verify.py](verify.py) is an independent standalone pure-integer verifier (strictly `ast`, `signal`, `sys`, zero floating point, SHA-256 `052dfc867faf6845367a76753fc460204eab990eaf5bfb6eca4a925e6dbe412d`, `863` lines, `29051` B, `7007` AST nodes, `2` exact `//` ops at lines `695`, `781`) checking $p \in \{5, 7, 11, 13\}$ (Definition 16, p. 26 $4$-site involution, $|\mathrm{Aut}(H_p)| = N$ negative control, $|\mathrm{Aut}(G_p)| = 1$, $1$ bisimulation class, exact $g_H$ and $g_G \ge g_0$, Algorithm 3 across $3$ colour orders $\times$ $3$ tie-breaking rules on both $G_p$ and $\rho(S_p)$, and Algorithm 2 distinctness/collisions) plus $1{,}456$ reduced $\mathrm{SL}_2(\mathbb{Z})$ words (length $1..6$) and exact integer inequalities across primes up to $1000$ (finite checks do not substitute for the general analytic proof).

---

## Scope & Main Result

In *EPTCS* **116**, pp. 13–28 (`arXiv:1306.2405v1`), the authors state:

- **§3.3 (pp. 19–20; Algorithm 3, p. 19):** *"The key question is how Algorithm 3 behaves in cases where there are few automorphisms, i.e. when the number of automorphisms is sub-linear in the number of vertices. One can hypothesise that asymmetry is then discovered sufficiently early to yield an $O(|V_G|\cdot\log(|V_G|))$ time complexity. If so, an overall $O(|V_G|\cdot\log(|V_G|))$ algorithm is obtained by running the pairwise and the parallel algorithms simultaneously, terminating when the first of the two algorithms terminates. However, this question remains open. Therefore also the question of whether a sub-quadratic time complexity bound exists in the general case remains open."*
- **§4.2 (p. 23):** *"More generally, this bound also holds if there are ``few'' bisimulations, i.e. if $V_G/\rho_G$ has size $O(|V_G|)$. This is due to all bisimulation equivalence classes having the same size as the following proposition shows..."*
- **§4.3 (p. 24):** *"Finally, we note that there is an open question of how the parallel edge enumeration algorithm behaves on graphs with ``few'' bisimulations. We conjecture that the algorithm may in these cases run in $O(|V_G|\cdot\log(|V_G|))$ time."*
- **§5 (p. 24):** Restates the §3.3 hypothesis for Algorithm 3 on graphs with few automorphisms.

> **What is proved (Theorem 1 & Corollary 1):** We construct an explicit infinite family of connected, rigid ($|\mathrm{Aut}(S_p)| = 1$) site graphs $S_p$ (over $1$ protein type and $4$ sites) with $N = |V(S_p)| = p(p^2 - 1)$ vertices whose coloured-graph encoding $\rho(S_p)$ forces **Algorithm 3** (and hence also running **Algorithms 2 and 3 in parallel**) to perform $\Omega(N^{7/6})$ work, unconditionally **refuting** the $O(|V_G|\cdot\log|V_G|)$ conjecture of §3.3 (and §5) — and of §4.3 under the literal §4.2 reading $|V_G/\rho_G| = O(|V_G|)$, as $\rho(S_p)$ has a single bisimulation class ($|V_G/\rho_G| = 1$).
>
> **What remains open (not claimed):**
> 1. Whether Algorithm 3 (or any canonical labeller for site graphs) achieves a *sub-quadratic* worst-case bound $o(N^2)$ (since $N^{7/6} \ll N^2$).
> 2. The §4.3 conjecture under the *intended* reading of "few bisimulations" as small bisimulation classes / few bisimilar *pairs* (i.e., $|M| = O(1)$, equivalently $|V_G/\rho_G| = \Omega(|V_G|)$), since $\rho(S_p)$ has one bisimulation class of size $N$.

---

## 1. Construction of the Family $S_p$, $G_p$, and $\rho(S_p)$

Let $p \ge 11$ be any prime, and set $H = \mathrm{SL}_2(\mathbb{F}_p)$. Then
$$N := |H| = p(p^2 - 1) < p^3.$$
Define the matrices
$$A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z}),$$
and denote their reductions modulo $p$ by the same symbols $A, B \in H$.

### Step 1: The Cayley digraph $H_p$
Define the edge-$2$-coloured directed graph $H_p = (H, E_R \cup E_B)$ with two distinct colours $R$ and $B$:
- $E_R = \{(u, uA) : u \in H\}$ (colour $R$),
- $E_B = \{(u, uB) : u \in H\}$ (colour $B$).

Since $p$ is odd, $\frac{p+1}{2} \in \mathbb{Z}$ satisfies $2\cdot\frac{p+1}{2} \equiv 1 \pmod p$, so
$$A^{(p+1)/2} = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad B^{(p+1)/2} = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix} \in \langle A, B \rangle.$$
These elementary transvections generate $\mathrm{SL}_2(\mathbb{F}_p)$, so $H_p$ is strongly connected. Because $p \ge 5$, the four elements $A, A^{-1}, B, B^{-1}$ are pairwise distinct and distinct from $I$ (as $2 \not\equiv 0$ and $4 \not\equiv 0 \pmod p$), and $\mathrm{ord}(A) = \mathrm{ord}(B) = p$. Thus $H_p$ is a simple digraph (no self-loops, parallel edges, or antiparallel edges) with $\mathrm{out}_R(u) = \mathrm{in}_R(u) = \mathrm{out}_B(u) = \mathrm{in}_B(u) = 1$ for every $u \in H$. Its underlying undirected graph is $4$-regular.

### Step 2: Logarithmic girth lower bound for $H_p$
Define
$$g_0 := \lceil \log_3(p - 1) \rceil.$$
We claim that the undirected girth $g_H$ of $H_p$ satisfies $g_H \ge g_0$.

First, we recall Sanov's ping-pong proof that $\langle A, B \rangle \subseteq \mathrm{SL}_2(\mathbb{Z})$ is free on $\{A, B\}$. Set
$$U = \{(x, y)^T \in \mathbb{R}^2 : |x| > |y|\}, \qquad V = \{(x, y)^T \in \mathbb{R}^2 : |y| > |x|\}.$$
Note $U \cap V = \emptyset$. For every integer $k \neq 0$ and every $(x, y)^T \in V$,
$$|x + 2ky| \ge 2|k||y| - |x| \ge 2|y| - |x| > |y|,$$
so $A^k(V) \subseteq U$. Symmetrically, $B^k(U) \subseteq V$ for every $k \neq 0$. Now let $w$ be any nonempty reduced word in $\{A^{\pm 1}, B^{\pm 1}\}$, written in alternating block form with nonzero exponents. If the first and last blocks are both powers of $A$, then $w(V) \subseteq U$, so $w \neq I$; if both are powers of $B$, then $w(U) \subseteq V$, so $w \neq I$. If the first block is $A^{k_1}$ and the last block is $B^{\ell_r}$, choose $t \in \mathbb{Z} \setminus \{0, -k_1\}$; then $A^t w A^{-t}$ is a nonempty reduced word whose first and last blocks are $A^{k_1+t}$ and $A^{-t}$, so $A^t w A^{-t} \neq I$ and hence $w \neq I$. The remaining case (first block in $\langle B \rangle$, last in $\langle A \rangle$) follows by taking $w^{-1}$.

Next, each of $A, A^{-1}, B, B^{-1}$ has $\ell_1$ operator norm (maximum absolute column sum) equal to $1 + 2 = 3$. By submultiplicativity, any word $w$ of length $L \ge 1$ in $\{A^{\pm 1}, B^{\pm 1}\}$ satisfies $\|w\|_1 \le 3^L$, so every entry satisfies $|w_{ij}| \le 3^L$. A simple undirected cycle of length $L$ in $H_p$ corresponds to a nonempty reduced word $w$ of length $L$ with $w \equiv I \pmod p$. Since $w \neq I$ in $\mathrm{SL}_2(\mathbb{Z})$, some entry of $w - I$ is a nonzero multiple of $p$, whence
$$p \le |w_{ij} - \delta_{ij}| \le |w_{ij}| + 1 \le 3^L + 1,$$
so $3^L \ge p - 1$ and $L \ge \lceil \log_3(p - 1) \rceil = g_0$. Therefore $g_H \ge g_0$. Note that for every prime $p \ge 11$, $p - 1 \ge 10 > 9 = 3^2$, so $g_0 \ge 3$.

### Step 3: Two cycle-merging $2$-switches producing $G_p$
In the $4$-regular undirected graph underlying $H_p$, for any vertex $x \in H$ the closed ball $B_{H_p}(x, g_0 + 1)$ of radius $g_0 + 1$ satisfies
$$|B_{H_p}(x, g_0 + 1)| \le 1 + 4\sum_{j=0}^{g_0} 3^j = 2\cdot 3^{g_0+1} - 1 < 18p,$$
because $g_0 < \log_3(p - 1) + 1$ implies $3^{g_0+1} < 9(p - 1) < 9p$. Moreover, $|\langle A \rangle| = |\langle B \rangle| = p$, so $|\langle B \rangle \langle A \rangle| \le p^2$ and $|\langle A \rangle \langle B \rangle| \le p^2$. For every prime $p \ge 11$,
$$18p + p^2 < 36p + 2p^2 < p(p^2 - 1) = N$$
(checking at $p = 11$: $36\cdot 11 + 2\cdot 121 = 638 < 1320$; for $p \ge 11$, $p^3 - 2p^2 - 37p = p(p^2 - 2p - 37) \ge 11\cdot 62 > 0$). Hence we can choose vertices $g, h \in H$ such that:
- $g \in H \setminus \bigl(B_{H_p}(I, g_0 + 1) \cup \langle B \rangle \langle A \rangle\bigr)$,
- $h \in H \setminus \bigl(B_{H_p}(I, g_0 + 1) \cup B_{H_p}(g, g_0 + 1) \cup \langle A \rangle \langle B \rangle \cup g\langle A \rangle \langle B \rangle\bigr)$.

Notice that:
- $g \notin I\langle A \rangle$ (since $I\langle A \rangle \subseteq \langle B \rangle \langle A \rangle$), so the right cosets $I\langle A \rangle$ and $g\langle A \rangle$ are distinct $R$-cycles of length $p$ in $H_p$;
- $h \notin I\langle B \rangle$ (since $I\langle B \rangle \subseteq \langle A \rangle \langle B \rangle$), so the right cosets $I\langle B \rangle$ and $h\langle B \rangle$ are distinct $B$-cycles of length $p$ in $H_p$;
- the pairwise undirected distances in $H_p$ satisfy $d_{H_p}(I, g) \ge g_0 + 2$, $d_{H_p}(I, h) \ge g_0 + 2$, and $d_{H_p}(g, h) \ge g_0 + 2$.

Define $G_p$ from $H_p$ by performing two $2$-switches:
1. Replace the $R$-edges $(I, A)$ and $(g, gA)$ with $e_1 = (I, gA)$ and $e_2 = (g, A)$.
2. Replace the $B$-edges $(I, B)$ and $(h, hB)$ with $e_3 = (I, hB)$ and $e_4 = (h, B)$.

### Step 4: Strong connectivity, rigidity ($|\mathrm{Aut}(G_p)| = 1$), and bisimulation classes
Every vertex of $G_p$ still has $\mathrm{out}_R = \mathrm{in}_R = \mathrm{out}_B = \mathrm{in}_B = 1$, and $G_p$ remains simple (the new edges connect distinct pairs at distance $\ge g_0 + 1 \ge 4$ in $H_p$, so no self-loops, parallel edges, or antiparallel edges are created).

- **Cycle decomposition & strong connectivity:** The $R$-switch merges the two disjoint $p$-cycles $I\langle A \rangle$ and $g\langle A \rangle$ into a single directed $R$-cycle $C_R$ of length $2p$ on vertex set $I\langle A \rangle \cup g\langle A \rangle$:
  $$I \to gA \to gA^2 \to \dots \to g \to A \to A^2 \to \dots \to I.$$
  All other $p^2 - 3$ directed $R$-cycles retain length $p$. Symmetrically, the $B$-switch merges $I\langle B \rangle$ and $h\langle B \rangle$ into a single directed $B$-cycle $C_B$ of length $2p$ on vertex set $I\langle B \rangle \cup h\langle B \rangle$, while all other $p^2 - 3$ directed $B$-cycles retain length $p$. Because $A$ remains reachable from $I$ along $C_R$, $gA$ from $g$ along $C_R$, $B$ from $I$ along $C_B$, and $hB$ from $h$ along $C_B$, every directed edge of $H_p$ can be simulated by a directed path in $G_p$; hence $G_p$ is strongly connected.

- **Rigidity ($|\mathrm{Aut}(G_p)| = 1$):** We compute $C_R \cap C_B$:
  - $I\langle A \rangle \cap I\langle B \rangle = \{I\}$: if $A^a \equiv B^b \pmod p$, comparing the off-diagonal entries gives $2a \equiv 0$ and $2b \equiv 0 \pmod p$, so $a \equiv b \equiv 0 \pmod p$.
  - $g\langle A \rangle \cap I\langle B \rangle = \emptyset$: if $gA^a = B^b$, then $g = B^b A^{-a} \in \langle B \rangle \langle A \rangle$, contradicting the choice of $g$.
  - $I\langle A \rangle \cap h\langle B \rangle = \emptyset$: if $A^a = hB^b$, then $h = A^a B^{-b} \in \langle A \rangle \langle B \rangle$, contradicting the choice of $h$.
  - $g\langle A \rangle \cap h\langle B \rangle = \emptyset$: if $gA^a = hB^b$, then $h = gA^a B^{-b} \in g\langle A \rangle \langle B \rangle$, contradicting the choice of $h$.

  Therefore $C_R \cap C_B = \{I\}$. Any colour-preserving digraph automorphism $\phi \in \mathrm{Aut}(G_p)$ maps the unique $2p$-cycle $C_R$ of colour $R$ to itself and the unique $2p$-cycle $C_B$ of colour $B$ to itself, so $\phi(I) = I$. Since $G_p$ is strongly connected and every vertex has unique outgoing $R$- and $B$-edges, induction along directed paths from $I$ yields $\phi(u) = u$ for all $u \in H$. Hence $|\mathrm{Aut}(G_p)| = 1$.

### Step 5: Girth preservation ($\mathrm{girth}(G_p) \ge g_0$)
Let $g_G$ be the undirected girth of $G_p$. We prove $g_G \ge g_0$. Let $C$ be any simple undirected cycle in $G_p$, and let $s \in \{0, 1, 2, 3, 4\}$ be the number of new edges from $E_{\mathrm{new}} = \{e_1, e_2, e_3, e_4\}$ contained in $C$.

- If $s = 0$, then $C$ is a simple cycle in $H_p$, so $|C| \ge g_H \ge g_0$.
- If $s = 1$, removing the single edge $e_i \in C$ leaves a simple path in $H_p$ joining the two endpoints of $e_i$. By the triangle inequality, $d_{H_p}(I, gA) \ge d_{H_p}(I, g) - 1 \ge g_0 + 1$, and identically for $(g, A)$, $(I, hB)$, and $(h, B)$. Thus $|C| \ge g_0 + 2$.
- If $s \ge 2$, removing the $s$ edges of $C \cap E_{\mathrm{new}}$ decomposes the remainder of $C$ into $s$ edge-disjoint (possibly length-$0$) paths $P_1, \dots, P_s$ in $H_p' := H_p \setminus \{(I, A), (g, gA), (I, B), (h, hB)\}$. Group the endpoints of $E_{\mathrm{new}}$ into three clusters:
  $$K_0 = \{I, A, B\}, \qquad K_1 = \{g, gA\}, \qquad K_2 = \{h, hB\}.$$
  By the triangle inequality, any two vertices from distinct clusters lie at undirected distance at least $(g_0 + 2) - 2 = g_0$ in $H_p$.
  - **Subcase 5a:** Some path $P_j$ connects two distinct clusters. Then $|P_j| \ge g_0$, so $|C| \ge |P_j| + s \ge g_0 + 2$.
  - **Subcase 5b:** Every path $P_j$ has both endpoints in the same cluster. First, note that every positive-length intra-cluster path $P_j$ in $H_p'$ connects two *distinct* vertices in the same cluster — i.e., one of the five pairs $(I, A)$, $(I, B)$, $(g, gA)$, $(h, hB)$, or $(A, B)$ — and satisfies $|P_j| \ge g_0 - 2$ (and $|P_j| \ge g_0 - 1$ for the first four pairs):
    - For $(I, A)$, $(I, B)$, $(g, gA)$, or $(h, hB)$, the direct edge between the pair is absent from $H_p'$; adding that edge back to $P_j$ yields a simple cycle in $H_p$, so $|P_j| \ge g_H - 1 \ge g_0 - 1$.
    - For $(A, B)$, if $I$ lies in the interior of $P_j$, splitting $P_j$ at $I$ yields paths $A \leadsto I$ and $I \leadsto B$ in $H_p'$, each of length $\ge g_H - 1 \ge g_0 - 1$, so $|P_j| \ge 2g_0 - 2 \ge g_0 - 2$. If $I$ is not in $P_j$, adjoining the length-$2$ path $A - I - B$ yields a simple cycle in $H_p$, so $|P_j| \ge g_H - 2 \ge g_0 - 2$.
    Next, because $C$ is a simple cycle and $I$ is the unique vertex incident to more than one edge of $E_{\mathrm{new}}$, **at most one** path among $P_1, \dots, P_s$ can have length $0$ (namely the trivial path $(I)$ joining $e_1 = (I, gA)$ and $e_3 = (I, hB)$).
    - If a length-$0$ path occurs at $I$, then $e_1, e_3 \in C$: for $s = 2$, $P_2$ links $gA \in K_1$ to $hB \in K_2$ (distinct clusters, contradicting Subcase 5b); for $s = 3$, $C \cap E_{\mathrm{new}}$ contains $e_1, e_3$ and exactly one of $e_2, e_4$, leaving one of $K_1, K_2$ with a single endpoint of $C \cap E_{\mathrm{new}}$ and forcing an inter-cluster path $P_j$ (contradicting Subcase 5b); for $s = 4$, $C \cap E_{\mathrm{new}} = E_{\mathrm{new}}$, so the remaining three paths $P_1, P_2, P_3$ all have positive length and pair the remaining endpoints inside their clusters as $(gA, g)$ in $K_1$, $(hB, h)$ in $K_2$, and $(A, B)$ in $K_0$, giving
      $$|C| = 4 + |P_1| + |P_2| + |P_3| \ge 4 + (g_0 - 1) + (g_0 - 1) + (g_0 - 2) = 3g_0 > g_0.$$
    - If no $P_j$ has length $0$, then all $s \ge 2$ paths have positive length $\ge g_0 - 2$ (with $g_0 \ge 3$), giving $|C| = s + \sum_{j=1}^s |P_j| \ge 2 + 2(g_0 - 2) = 2g_0 - 2 \ge g_0$.

Hence $g_G \ge g_0$ for every prime $p \ge 11$.

### Step 6: Valid site-graph realization $S_p$ and encoding $\rho(S_p)$
Following Definition 16 (Appendix A, p. 26) and the encoding $\rho$ (Appendix A, pp. 26–27) of *EPTCS* **116**, fix constant disjoint linearly ordered sets:
- protein names $\Sigma_p = \{P\}$ ($|\Sigma_p| = 1$),
- site names $\Sigma_s = \{r_{\mathrm{out}}, r_{\mathrm{in}}, b_{\mathrm{out}}, b_{\mathrm{in}}\}$ ($|\Sigma_s| = 4$) ordered by $r_{\mathrm{out}} < r_{\mathrm{in}} < b_{\mathrm{out}} < b_{\mathrm{in}}$.

Define the site graph $S_p = (H, E_p, \varphi_p)$ by $\varphi_p(u) = P$ for all $u \in H$ and
$$E_p = \bigl\{\{(u, r_{\mathrm{out}}), (v, r_{\mathrm{in}})\} : (u, v) \in E_R(G_p)\bigr\} \cup \bigl\{\{(u, b_{\mathrm{out}}), (v, b_{\mathrm{in}})\} : (u, v) \in E_B(G_p)\bigr\}.$$
Every site occurs exactly once on every vertex, so $S_p$ is a valid connected site graph with constant alphabet sizes. Because $G_p$ is simple ($g_G \ge g_0 \ge 3$), no two vertices share multiple or antiparallel edges. Under $\rho$, every $R$-edge directs as $(u, v)$ with colour $c_R := \{(r_{\mathrm{out}}, r_{\mathrm{in}})\}$, every $B$-edge directs as $(u, v)$ with colour $c_B := \{(b_{\mathrm{out}}, b_{\mathrm{in}})\}$, and every vertex $u \in H$ receives a single self-loop $(u, u)$ of colour $c_0 := \{P\}$ (Appendix A, step 3(b), p. 26). Thus $\rho(S_p)$ is exactly $G_p$ augmented with one identical self-loop of colour $c_0$ at each vertex.

Because $\rho$ preserves isomorphism (Proposition 18, p. 27), $|\mathrm{Aut}(\rho(S_p))| = |\mathrm{Aut}(S_p)| = |\mathrm{Aut}(G_p)| = 1$. Moreover, every vertex of $\rho(S_p)$ has the exact same multiset of incident directed edge colours ($\mathrm{out}_R = \mathrm{in}_R = \mathrm{out}_B = \mathrm{in}_B = 1$ plus one $c_0$-self-loop), so all $N$ vertices belong to a single bisimulation equivalence class (Definition 12, p. 21): $|V(\rho(S_p)) / \rho_G| = 1$.

---

## 2. Main Lower Bound Theorem

**Theorem 1.** *For every prime $p \ge 29$, on the encoded site graph $\rho(S_p)$ with $N = p(p^2 - 1)$ vertices (and likewise directly on $G_p$):*
1. $|\mathrm{Aut}(\rho(S_p))| = 1$ *and* $|V(\rho(S_p))/\rho_G| = 1$.
2. *Under any linear ordering of the three edge colours $\{c_0, c_R, c_B\}$, Algorithm 3 (p. 19) with the lazy BFS edge enumerator of Algorithm 1 (p. 17) keeps $|\mathrm{Pending}| = N$ for at least $2(3^r - 1) + (2\cdot 3^{r-1} - 1) = 8\cdot 3^{r-1} - 3$ loop iterations (where $r = \lfloor (g_0 - 2)/2 \rfloor \ge 1$), performing total work*
   $$\Omega\!\bigl(N \cdot 3^r\bigr) = \Omega\!\bigl(N \cdot p^{1/2}\bigr) = \Omega\!\bigl(N^{7/6}\bigr) \gg O(N \log N).$$

*Proof.* Property (1) is proved in Steps 4 and 6. For (2), let $p \ge 29$, so $p - 1 \ge 28 > 27 = 3^3$, hence $g_0 = \lceil \log_3(p - 1) \rceil \ge 4$ and $r := \lfloor (g_0 - 2)/2 \rfloor \ge 1$. Note that
$$2r + 1 \le g_0 - 1 < g_0 \le g_G.$$
For any start vertex $u \in H$, consider the closed ball $B_{G_p}(u, r)$ of radius $r$ in the undirected graph underlying $G_p$. If $B_{G_p}(u, r)$ contained a cycle, or if any edge existed between two vertices at distance $\le r$ from $u$ outside the BFS spanning tree, there would exist a simple undirected cycle in $G_p$ of length at most $2r + 1 < g_G$, a contradiction. Likewise, no edge from a vertex at depth $\le r - 1$ leads to a vertex at depth $\le r$ other than its parent and its $3$ (or $4$, at depth $0$) fresh children.

Hence $B_{G_p}(u, r)$ is isomorphic as a rooted $R/B$-directed-edge-labelled tree to the depth-$r$ ball $T_r$ of the infinite $4$-regular Cayley tree of the free group $F_2$ (with $1$ vertex at depth $0$ and $4\cdot 3^{j-1}$ vertices at depth $j \ge 1$). While Algorithm 1 (p. 17) dequeues all vertices at depths $0, 1, \dots, r - 1$ (strictly before any depth-$r$ vertex is dequeued):
- The number of vertices dequeued is $|V(T_{r-1})| = 1 + 4\sum_{j=0}^{r-2} 3^j = 2\cdot 3^{r-1} - 1$ (for $r = 1$, this is $1$).
- The number of non-loop tree edges emitted is $|E(T_r)| = 4\sum_{j=0}^{r-1} 3^j = 2(3^r - 1)$.
- In $\rho(S_p)$, each dequeued vertex additionally emits its single $c_0$-self-loop once (skipping the duplicate occurrence in `inEdges`), contributing $|V(T_{r-1})|$ self-loop emissions. (Directly on $G_p$, no self-loops occur, leaving exactly $2(3^r - 1)$ emissions.)

Because every vertex of $\rho(S_p)$ has the same unique incident colours in both `outEdges` and `inEdges`, under **any** linear order on $\{c_0, c_R, c_B\}$ the sequence of the first
$$L(r) := |V(T_{r-1})| + |E(T_r)| = 8\cdot 3^{r-1} - 3$$
alpha-converted coloured edges emitted by Algorithm 1 is **identical** across all $N$ starting vertices $u \in H$. (The same holds on $G_p$ for the first $2(3^r - 1)$ edges.)

Now trace Algorithm 3 (p. 19). Because $|\mathrm{Aut}(\rho(S_p))| = 1$, by Lemma 5 (p. 16) no two distinct starting vertices produce the same alpha-converted graph; hence their lazy continuations $\eta'$ in `StepMap` and `Pending` are pairwise distinct throughout all iterations. During each of the first $L(r)$ iterations, all $N$ pending enumerators emit the exact same alpha-converted coloured edge $(e, c)$, so `Steps` contains a single element of multiplicity $N$ (no tie-breaking occurs), `LeastEdge` equals that element, and all $N$ enumerators are retained in `Pending`. Consequently, line 3 advances $N$ enumerators in each of the first $L(r)$ iterations, requiring at least $\Omega(N \cdot L(r))$ steps (in fact $\Omega(N \cdot 3^r)$ work in any word-RAM or pointer-machine implementation).

Finally, since $r = \lfloor (g_0 - 2)/2 \rfloor \ge \frac{g_0 - 3}{2} \ge \frac{\log_3(p - 1) - 3}{2}$,
$$3^r \ge \frac{(p - 1)^{1/2}}{3^{3/2}} = \Omega(p^{1/2}).$$
Since $N = p(p^2 - 1) < p^3$, we have $p > N^{1/3}$, and thus $3^r = \Omega(N^{1/6})$. Therefore the total work of Algorithm 3 is $\Omega(N \cdot N^{1/6}) = \Omega(N^{7/6})$. $\square$

**Corollary 1 (Algorithms 2 and 3 in parallel).** *On $\rho(S_p)$ ($p \ge 29$), Algorithm 2 (p. 18) runs in $\Theta(N^2)$ time, and running Algorithms 2 and 3 simultaneously (halting when the first finishes) takes $\min(\Theta(N^2), \Omega(N^{7/6})) = \Omega(N^{7/6}) \gg O(N \log N)$ time.*

*Proof.* Because $|\mathrm{Aut}(\rho(S_p))| = 1$, by Lemma 5 (p. 16) no two distinct vertices in Algorithm 2 produce equal alpha-converted enumerations, so Algorithm 2 never deletes additional pending vertices in its `else if` branch and invokes Algorithm 1 (which runs in $\Theta(N)$ time on the connected graph $\rho(S_p)$) on all $N$ vertices, taking $\Theta(N^2)$ time. Combined with Theorem 1, the faster of the two algorithms still takes $\Omega(N^{7/6})$ time. $\square$

---

## 3. Remarks

1. **Small-prime verification:** While the guaranteed lower bound $r \ge 1$ takes effect at $p \ge 29$ ($g_0 = 4$), smaller primes already satisfy Steps 1–6 with $|\mathrm{Aut}(\rho(S_p))| = 1$, $1$ bisimulation class, and actual girths $g_H$ and $g_G$ above $g_0$ (for the $(g, h)$ chosen by [verify.py](verify.py): at $p = 11$, $N = 1320$, $g_0 = 3$, $g_H = 9$, and $g_G = 5$; at $p = 13$, $N = 2184$, $g_0 = 3$, $g_H = 10$, and $g_G = 5$, confirmed via 7-cluster BFS combined with vertex-transitivity of $H_p$; full all-vertex BFS is run on $p = 5, 7$), exhibiting long identical prefixes across all $N$ vertices (note finite checks do not substitute for the general analytic proof).
2. **Tighter exponent (unneeded for refutation):** Replacing $H_p$ with a constant-degree Ramanujan Cayley graph of girth $\sim \frac{4}{3}\log_3 N$ and applying two cycle-merging $2$-switches would raise the lower bound toward $\Omega(N^{5/3})$ (still $o(N^2)$), whereas $\mathrm{SL}_2(\mathbb{F}_p)$ suffices to refute $O(N \log N)$ with zero external theorems.
3. **Note on §4.2–4.3 wording:** Section 4.2 (p. 23) writes *"if $V_G/\rho_G$ has size $O(|V_G|)$"*, which literally holds for $\rho(S_p)$ ($|V_G/\rho_G| = 1$). Under the intended reading (bounded class size $|M| = O(1)$, i.e., $|V_G/\rho_G| = \Omega(|V_G|)$), the behaviour of Algorithm 3 remains open.
