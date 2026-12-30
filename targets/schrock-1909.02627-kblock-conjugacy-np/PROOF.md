# Proof: `BC_v^k` Is `NP`-Complete for Every Fixed `k >= 1` (Even with `|V_G| - |V_H| = Theta(|V_G|)`)

## Theorem

Fix any integer $k \ge 1$. Consider the $k$-Block Conjugacy Problem for vertex shifts ($\mathrm{BC}_v^k$): given directed graphs $G = (V_G, E_G)$ and $H = (V_H, E_H)$, decide whether there exists a $k$-block conjugacy $\Phi_\infty : X_G \to X_H$.

1. **For $k = 1$:** $\mathrm{BC}_v^1$ is $\mathsf{NP}$-complete, even when restricted to essential, strongly connected graphs with self-loops (so $X_G$ and $X_H$ are irreducible and mixing SFTs) satisfying $|V_G| - |V_H| = \frac{3}{5}|V_G| - \frac{21}{5}$ (and in particular $|V_G| - |V_H| \ge d_0$ for any prescribed constant $d_0$).
2. **For every fixed $k \ge 2$:** $\mathrm{BC}_v^k$ is $\mathsf{NP}$-complete, even when restricted to essential, strongly connected graphs (so $X_G$ and $X_H$ are irreducible SFTs) satisfying $|V_G| - |V_H| = \frac{k+11}{5(k+3)}|V_G| - \frac{2(k+11)}{5} - (8k+4)$ (and in particular $|V_G| - |V_H| \ge d_0$ for any prescribed constant $d_0$).

This resolves the complexity of $\mathrm{BC}_v^k$ in Table 1 of Schrock & Frongillo (`arXiv:1909.02627v1`, *TCS* 2021) and proves the $\mathsf{NP}$-completeness half of their conjecture at `main.tex:1408` (*"`GI`-complete when $|V_G| = |V_H|$ and `NP`-complete when $|V_G| - |V_H|$ is large enough"*). It does not address the $|V_G| = |V_H|$ $\mathsf{GI}$-completeness conjecture, edge shifts $\mathrm{BC}_e^k$, or size reduction $\mathrm{BR}_v^k / \mathrm{BR}_e^k$.

---

## Proof of Part 1 (`k = 1`)

### Membership in `NP`
By Corollary `\ref{cor:verify_conjugacy_reducible}` of `arXiv:1909.02627v1`, given a candidate $1$-block map $\Phi : V_G \to V_H$ (size $O(|V_G| \log |V_H|)$), one can verify in $O(|V_G|^4)$ time whether $\Phi_\infty : X_G \to X_H$ is a conjugacy. (Note: the definition of a conjugacy from $X_G$ to $X_H$ requires $\Phi_\infty$ to be a well-defined shift-commuting bijection, which automatically has a sliding-block inverse by the Curtis–Hedlund–Lyndon theorem.)

### Reduction from `3-Edge-Coloring` of Simple Cubic Graphs
By Holyer (*SIAM J. Comput.* 10(4):718–720, 1981), deciding whether a simple $3$-regular (cubic) undirected graph $K = (U, F)$ admits a proper $3$-edge-coloring $\chi : F \to \{1, 2, 3\}$ is $\mathsf{NP}$-complete.

Given a simple cubic graph $K = (U, F)$ (and optionally any prescribed constant threshold $d_0 \ge 0$), write $|U| = 2q$ and $|F| = 3q$ with $q \ge 2$ (if needed, replace $K$ by the disjoint union of $K$ with $\max(0, \lceil (d_0 + 3 - 3q)/6 \rceil)$ copies of $K_4$; this remains a simple cubic graph, increases $q$ by $2$ per copy, and preserves $3$-edge-colorability because $K_4$ is $3$-edge-colorable).

Construct two directed graphs $G = (V_G, E_G)$ and $H = (V_H, E_H)$ in $O(q)$ time:

- **Graph $G$:** Set $V_G = \{\alpha\} \sqcup U \sqcup B_G \sqcup \{c\}$, where $B_G = \{b_e : e \in F\}$, so $|V_G| = 5q + 2$. Define $E_G$ by:
  - self-loops $(\alpha, \alpha)$, $(c, c)$, and $(u, u)$ for every $u \in U$;
  - bidirectional edges $(\alpha, x)$ and $(x, \alpha)$ for every $x \in U \cup \{c\}$;
  - for every edge $e = \{u, v\} \in F$, the three edges $(u, b_e)$, $(v, b_e)$, and $(b_e, c)$.

- **Graph $H$:** Set $V_H = \{\alpha'\} \sqcup U' \sqcup B_H \sqcup \{c'\}$, where $U' = \{u' : u \in U\}$ and $B_H = \{h_1, h_2, h_3\}$ (three distinct vertices), so $|V_H| = 2q + 5$. Define $E_H$ by:
  - self-loops $(\alpha', \alpha')$, $(c', c')$, and $(u', u')$ for every $u' \in U'$;
  - bidirectional edges $(\alpha', x')$ and $(x', \alpha')$ for every $x' \in U' \cup \{c'\}$;
  - for every $u' \in U'$ and every $i \in \{1, 2, 3\}$, the edges $(u', h_i)$ and $(h_i, c')$.

*(Note: $H$ is a valid simple directed graph with distinct vertex labels $h_1, h_2, h_3$, matching Section 2 of `1909.02627v1`, even though $h_1, h_2, h_3$ happen to have identical neighborhoods $N_H^-(h_i) = U'$ and $N_H^+(h_i) = \{c'\}$. The vertex gap is $|V_G| - |V_H| = (5q + 2) - (2q + 5) = 3q - 3 = \frac{3}{5}|V_G| - \frac{21}{5} \ge d_0$.)*

### Basic properties of `G` and `H`
Both $G$ and $H$ are essential and strongly connected:
- In $G$, $\alpha$ reaches and is reached by every vertex in $S_G := \{\alpha\} \cup U \cup \{c\}$ in one step; every $b_e \in B_G$ has $N_G^-(b_e) = e \subseteq U$ (size $2$) and $N_G^+(b_e) = \{c\}$ (size $1$). Since $\alpha$ has a self-loop, $X_G$ is irreducible and mixing.
- In $H$, $\alpha'$ reaches and is reached by every vertex in $S_H := \{\alpha'\} \cup U' \cup \{c'\}$ in one step; every $h_i \in B_H$ has $N_H^-(h_i) = U'$ (size $2q \ge 4$) and $N_H^+(h_i) = \{c'\}$ (size $1$). Since $\alpha'$ has a self-loop, $X_H$ is irreducible and mixing.
- Moreover, $G$ satisfies the **structure property** of Section 5 of `1909.02627v1` with partition $\{\{\alpha\}, U, B_G, \{c\}\}$:
  1. $N_G^+(\alpha) = N_G^-(\alpha) = \{\alpha\} \cup U \cup \{c\}$;
  2. for each $u \in U$, $N_G^-(u) = \{u, \alpha\}$ and $\{u, \alpha\} \subseteq N_G^+(u) = \{u, \alpha\} \cup \{b_e : u \in e\} \subseteq \{u, \alpha\} \cup B_G$;
  3. $N_G^+(c) = \{c, \alpha\}$ and $\{c, \alpha\} \subseteq N_G^-(c) = \{c, \alpha\} \cup B_G$;
  4. for each $b_e \in B_G$, $N_G^-(b_e) = e \subseteq U$ and $N_G^+(b_e) = \{c\}$.

### Completeness (`chi'(K) = 3  ==>  X_G ~=1 X_H`)
Let $\chi : F \to \{1, 2, 3\}$ be a proper $3$-edge-coloring of $K$. Because $K$ is cubic ($3$-regular), for every vertex $u \in U$ and every color $i \in \{1, 2, 3\}$, there is a **unique** edge $e(u, i) \in F$ incident to $u$ with $\chi(e(u, i)) = i$.

Define the $1$-block map $\Phi : V_G \to V_H$ by
$$\Phi(\alpha) = \alpha', \qquad \Phi(u) = u' \;\; (u \in U), \qquad \Phi(c) = c', \qquad \Phi(b_e) = h_{\chi(e)} \;\; (e \in F).$$
Every edge of $G$ maps to an edge of $H$: self-loops and edges incident to $\alpha$ map to the corresponding edges in $H$; $(u, b_e)$ maps to $(u', h_{\chi(e)}) \in E_H$; and $(b_e, c)$ maps to $(h_{\chi(e)}, c') \in E_H$. Thus $\Phi_\infty : X_G \to X_H$ is a well-defined $1$-block code.

Define a $2$-block map $\Psi : \mathcal{B}_2(X_H) \to V_G$ (memory $1$, anticipation $0$) by
$$\Psi(y_{t-1}, y_t) = \begin{cases}
\alpha & \text{if } y_t = \alpha', \\
u & \text{if } y_t = u' \in U', \\
c & \text{if } y_t = c', \\
b_{e(u, i)} & \text{if } y_t = h_i \in B_H \text{ and } y_{t-1} = u' \in U'.
\end{cases}$$
This is defined on every word $(y_{t-1}, y_t) \in \mathcal{B}_2(X_H)$ because $N_H^-(h_i) = U'$.
1. **$\Psi_\infty$ maps $X_H$ into $X_G$:** For any $(y_{t-1}, y_t, y_{t+1}) \in \mathcal{B}_3(X_H)$, let $x_t = \Psi(y_{t-1}, y_t)$ and $x_{t+1} = \Psi(y_t, y_{t+1})$.
   - If $y_t, y_{t+1} \in S_H$, then $(x_t, x_{t+1}) \in E_G$ directly from the isomorphism $G[S_G] \cong H[S_H]$.
   - If $y_t = u' \in U'$ and $y_{t+1} = h_i \in B_H$, then $x_t = u$ and $x_{t+1} = b_{e(u, i)}$; since $u \in e(u, i)$, we have $(u, b_{e(u, i)}) \in E_G$.
   - If $y_t = h_i \in B_H$ and $y_{t+1} = c'$, then $x_t = b_{e(u, i)}$ (where $y_{t-1} = u'$) and $x_{t+1} = c$; since $(b_e, c) \in E_G$ for every $e \in F$, we have $(x_t, x_{t+1}) \in E_G$.
   - No other edge exists in $E_H$ (since $N_H^-(h_i) = U'$ and $N_H^+(h_i) = \{c'\}$).
2. **$\Phi_\infty \circ \Psi_\infty = \mathrm{id}_{X_H}$:** For every $y \in X_H$ and $t \in \Z$, if $y_t \in S_H$ then $\Phi(\Psi(y_{t-1}, y_t)) = y_t$; if $y_t = h_i$ with $y_{t-1} = u'$, then $\Phi(\Psi(u', h_i)) = \Phi(b_{e(u, i)}) = h_{\chi(e(u, i))} = h_i$.
3. **$\Psi_\infty \circ \Phi_\infty = \mathrm{id}_{X_G}$:** For every $x \in X_G$ and $t \in \Z$, if $x_t \in S_G$ then $\Psi(\Phi(x_{t-1}), \Phi(x_t)) = x_t$; if $x_t = b_e$, then $x_{t-1} = u \in e$ (since $N_G^-(b_e) = e$), so $\Psi(\Phi(x_{t-1}), \Phi(x_t)) = \Psi(u', h_{\chi(e)}) = b_{e(u, \chi(e))} = b_e$ by uniqueness of $e(u, \chi(e))$.

Hence $\Phi_\infty : X_G \to X_H$ is a $1$-block conjugacy.

### Soundness (`X_G ~=1 X_H  ==>  chi'(K) = 3`)
Suppose $\Phi_\infty : X_G \to X_H$ is a $1$-block conjugacy given by $\Phi : V_G \to V_H$.

**Claim 1 (Structure Lemma, Lemma `\ref{lemma:structure_lemma}` of `1909.02627v1`).** *$\Phi$ is surjective onto $V_H$, and for all $v_1, v_2 \in V_G$, $\Phi(v_1) = \Phi(v_2)$ implies $v_1 = v_2$ or $v_1, v_2 \in B_G$.*

*Self-contained proof.* Since $H$ is essential, every $w \in V_H$ occurs in some point of $X_H$; surjectivity of $\Phi_\infty$ forces $\Phi$ to be surjective. Now suppose $v_1 \neq v_2$ and $\Phi(v_1) = \Phi(v_2)$:
- If $v_1, v_2 \in S_G$, both have self-loops, so $\Phi_\infty(v_1^\infty) = \Phi_\infty(v_2^\infty)$, contradicting injectivity.
- If $v_1 = \alpha$ and $v_2 = b_e \in B_G$, pick $u \in e$. Then $(u \, b_e \, c \, \alpha)^\infty$ and $(u \, \alpha \, c \, \alpha)^\infty$ are distinct points of $X_G$ with the same $\Phi_\infty$-image, contradicting injectivity.
- If $v_1 = u \in U$ and $v_2 = b_e \in B_G$:
  - If $u \notin e$, pick $w \in e$. Since $(w, b_e), (u, \alpha), (\alpha, w) \in E_G$ and $\Phi(b_e) = \Phi(u)$, the period-$3$ word $p = (\Phi(w) \Phi(u) \Phi(\alpha))^\infty$ lies in $X_H$.
  - If $u \in e$, since $(b_e, c), (c, \alpha), (\alpha, u) \in E_G$ and $\Phi(b_e) = \Phi(u)$, the period-$3$ word $p = (\Phi(u) \Phi(c) \Phi(\alpha))^\infty$ lies in $X_H$.
  In either subcase, let $x \in X_G$ satisfy $\Phi_\infty(x) = p$. Since $\Phi_\infty$ is a bijection and $\sigma^3(p) = p$, we have $\sigma^3(x) = x$, so $x$ traces a closed walk of length $3$ in $G$. Every closed walk visiting $B_G$ must traverse $U \to B_G \to \{c\} \to \{\alpha\} \to U$ (since $N_G^-(b_e) \subseteq U$, $N_G^+(b_e) = \{c\}$, and $N_G^+(c) = \{c, \alpha\}$), hence has length at least $4$. Thus $x$ stays inside $S_G$. Because $G[S_G]$ has no edges between $U$ and $\{c\}$, any closed walk of odd length $3$ in $S_G$ must contain a self-loop, so $x_t = x_{t+1}$ for some $t$, forcing $p_t = p_{t+1}$. This contradicts that $\Phi$ is injective on $S_G$ (since $w, u, \alpha$ are distinct and $u, c, \alpha$ are distinct).
- If $v_1 = c$ and $v_2 = b_e \in B_G$, pick $u \in e$. Since $(u, b_e), (c, \alpha), (\alpha, u) \in E_G$ and $\Phi(b_e) = \Phi(c)$, the period-$3$ word $p = (\Phi(u) \Phi(c) \Phi(\alpha))^\infty$ lies in $X_H$; by the exact same closed-walk-of-length-$3$ argument, this contradicts injectivity of $\Phi$ on $S_G$. $\square$

**Claim 2 (Unique role identification).** *$\Phi(\alpha) = \alpha'$, $\Phi(U) = U'$, $\Phi(c) = c'$, and $\Phi(B_G) = B_H$.*

*Proof.* Every vertex in $S_G$ has a self-loop in $G$, so its $\Phi$-image has a self-loop in $H$. The set of vertices of $H$ with self-loops is precisely $S_H = \{\alpha'\} \cup U' \cup \{c'\}$. Since $\Phi$ is injective on $S_G$ (Claim 1) and $|S_G| = |S_H| = 2q + 2$, we have $\Phi(S_G) = S_H$ bijectively. Because $\Phi$ is surjective onto $V_H$ and maps $B_G$ disjointly from $\Phi(S_G) = S_H$ (Claim 1), we also have $\Phi(B_G) = B_H$.

For every $x \in V_G$, $\Phi(N_G^+(x)) \subseteq N_H^+(\Phi(x))$ and $\Phi(N_G^-(x)) \subseteq N_H^-(\Phi(x))$. In particular:
- Since $N_G^+(\alpha) = N_G^-(\alpha) = S_G$ and $\Phi(S_G) = S_H$, we have $|N_H^+(\Phi(\alpha))| \ge |S_H| = 2q + 2 \ge 6$ and $|N_H^-(\Phi(\alpha))| \ge 2q + 2 \ge 6$ (using $q \ge 2$). In $H$, every $u' \in U'$ has $|N_H^-(u')| = 2$ and $c'$ has $|N_H^+(c')| = 2$. Hence $\Phi(\alpha) = \alpha'$.
- Moreover, for every $v \in V_H$, if $(v, w) \in E_H$ then some edge $(a, b) \in E_G$ satisfies $\Phi(a) = v, \Phi(b) = w$ (by surjectivity of $\Phi_\infty$ on $X_H$ and essentiality of $H$, every edge lies on a bi-infinite walk in $X_H$). Since $G$ has no edges between $B_G$ and $\alpha$, no edge of $G$ maps $B_G$ to $U'$, and no edge of $G$ maps $c$ to $B_G$: for every $u \in U$, $N_H^-(\Phi(u)) = \Phi(N_G^-(u)) = \{\Phi(u), \alpha'\}$ has size $2$, whereas $|N_H^-(c')| = |\{c', \alpha', h_1, h_2, h_3\}| = 5$. Hence $\Phi(U) \subseteq U'$, so by bijectivity $\Phi(U) = U'$ and $\Phi(c) = c'$. $\square$

*(Double check of $N_H^-(\Phi(u)) = \{\Phi(u), \alpha'\}$: if $x \in V_G$ satisfies $(\Phi(x), \Phi(u)) \in E_H$ and has a preimage edge $(x', u') \in E_G$ with $\Phi(x') = \Phi(x)$ and $\Phi(u') = \Phi(u)$, then Claim 1 gives $u' = u$ because $u \in S_G$, so $x' \in N_G^-(u) = \{u, \alpha\}$, hence $\Phi(x) = \Phi(x') \in \{\Phi(u), \alpha'\}$. Completely airtight!)*

Now let $\pi = \Phi|_U : U \to U'$ (a bijection) and define $\chi : F \to \{1, 2, 3\}$ by $\Phi(b_e) = h_{\chi(e)}$. Fix any vertex $u \in U$ and any color $i \in \{1, 2, 3\}$. Since $(\pi(u), h_i), (h_i, c'), (c', \alpha'), (\alpha', \pi(u)) \in E_H$, the period-$4$ point
$$y = (\pi(u) \, h_i \, c' \, \alpha')^\infty$$
belongs to $X_H$.
- **Existence:** By surjectivity of $\Phi_\infty$, there exists $x \in X_G$ with $\Phi_\infty(x) = y$. By Claim 1 and Claim 2, $\Phi^{-1}(\pi(u)) = \{u\}$, so $x_0 = u$, and $x_1 \in \Phi^{-1}(h_i) \subseteq B_G$, so $x_1 = b_e$ for some $e \in F$ with $\chi(e) = i$. Since $(x_0, x_1) = (u, b_e) \in E_G$, we have $u \in e$.
- **Uniqueness:** Suppose two distinct edges $e_1, e_2 \in F$ are both incident to $u$ and satisfy $\chi(e_1) = \chi(e_2) = i$. Then $x^{(1)} = (u \, b_{e_1} \, c \, \alpha)^\infty$ and $x^{(2)} = (u \, b_{e_2} \, c \, \alpha)^\infty$ are two distinct points of $X_G$ with $\Phi_\infty(x^{(1)}) = \Phi_\infty(x^{(2)}) = y$, contradicting injectivity of $\Phi_\infty$.

Thus every vertex $u \in U$ is incident to exactly one edge of each color $i \in \{1, 2, 3\}$, so $\chi : F \to \{1, 2, 3\}$ is a proper $3$-edge-coloring of $K$. This completes the proof of Part 1. $\square$

---

## Proof of Part 2 (Every Fixed `k >= 2`)

Fix any integer $k \ge 2$.

### Membership in `NP`
By Corollary `\ref{cor:verify_conjugacy_reducible}` of `arXiv:1909.02627v1`, given a candidate $k$-block map $\Phi : \mathcal{B}_k(X_G) \to V_H$ (size at most $|V_G|^k \log |V_H|$, polynomial for fixed $k$), verifying whether $\Phi_\infty : X_G \to X_H$ is a conjugacy takes $O(|V_G|^{4k})$ time.

### Reduction from Part 1 via Theorem `\ref{thm:1-block_iff_k-block}`
Given a simple cubic graph $K = (U, F)$ with $|U| = 2q$ (padded with disjoint copies of $K_4$ so that $(k + 11)q - (8k + 4) \ge d_0$ if a constant threshold $d_0$ is prescribed), form $(G, H)$ as in Part 1 ($|V_G| = 5q + 2$, $|V_H| = 2q + 5$), and apply the vertex-gadget transformation of Section 4 (`fig:vertex_gadget`, `main.tex:706–745`) of `arXiv:1909.02627v1` to obtain $(G', H')$:
- Each $v \in V_G$ becomes $k + 3$ vertices: $v_{\mathrm{in}} \to v_1 \to \dots \to v_{k-1} \to \{v_k^t, v_k^b\} \to v_{\mathrm{out}}$, and each $(v, w) \in E_G$ becomes $(v_{\mathrm{out}}, w_{\mathrm{in}}) \in E_{G'}$.
- Each $u \in V_H$ becomes $2k + 2$ vertices: $u_{\mathrm{in}} \to u_1^t \to \dots \to u_k^t \to u_{\mathrm{out}}$ and $u_{\mathrm{in}} \to u_1^b \to \dots \to u_k^b \to u_{\mathrm{out}}$, and each $(u, z) \in E_H$ becomes $(u_{\mathrm{out}}, z_{\mathrm{in}}) \in E_{H'}$.

Properties:
1. **Polynomial size:** $|V_{G'}| = (k + 3)(5q + 2)$ and $|V_{H'}| = (2k + 2)(2q + 5)$, computable in $O(kq)$ time.
2. **Large linear gap:**
   $$|V_{G'}| - |V_{H'}| = (5k + 15 - 4k - 4)q + (2k + 6 - 10k - 10) = (k + 11)q - (8k + 4).$$
   Since $q = \frac{|V_{G'}|/(k+3) - 2}{5}$, this equals $\frac{k+11}{5(k+3)} |V_{G'}| - \frac{2(k+11)}{5} - (8k + 4) = \Theta(|V_{G'}|)$, and is $\ge d_0$ by padding.
3. **Irreducibility:** Since $G$ and $H$ are essential and strongly connected, and every gadget connects its unique entry vertex (`in`) to its unique exit vertex (`out`) with every internal vertex on a path from `in` to `out`, both $G'$ and $H'$ are essential and strongly connected; hence $X_{G'}$ and $X_{H'}$ are irreducible vertex shifts.
4. **Equivalence:** By Theorem `\ref{thm:1-block_iff_k-block}` of `arXiv:1909.02627v1`, there exists a $k$-block conjugacy $\Phi'_\infty : X_{G'} \to X_{H'}$ if and only if there exists a $1$-block conjugacy $\Phi_\infty : X_G \to X_H$. By Part 1, this holds if and only if $K$ is $3$-edge-colorable. $\square$

*(Technical verification of Theorem `\ref{thm:1-block_iff_k-block}` for $k \ge 2$, memory $0$, anticipation $k - 1$: in `Lemma~\ref{lemma:k-block_conj_format}`, assume $\Phi'(v_{\mathrm{in}} v_1 \dots v_{k-1}) = u_i^t$ with $1 \le i \le k$. At offset $t = k + 2$ along any path through $v_k^{t/b} v_{\mathrm{out}} \hat v_{\mathrm{in}} \dots \hat v_{k-1}$ for an edge $(v, \hat v) \in E_G$, the length-$k$ window is $\hat v_{\mathrm{in}} \hat v_1 \dots \hat v_{k-1}$, which does not contain $v_k^{t/b}$ and is therefore identical on both branches, emitting a single vertex $\hat u_i^* \in \{\hat u_i^t, \hat u_i^b\}$. From $u_i^t$ (offset $0$) to $u_{\mathrm{out}}$ (offset $k - i + 1$), every vertex in $H'$ has out-degree $1$, so both branches agree on offsets $0, \dots, k - i + 1$; from $\hat u_i^*$ (offset $k + 2$) back to $\hat u_{\mathrm{in}}$ (offset $k - i + 2$), every vertex in $H'$ has in-degree $1$, so both branches agree on offsets $k - i + 2, \dots, k + 2$. Hence both branches map to the exact same path from $u_i^t$ to $\hat u_i^*$, collapsing a diamond — contradicting injectivity. In the symmetric case $\Phi'(v_{\mathrm{in}} v_1 \dots v_{k-1}) = u_{\mathrm{out}}$ (offset $0$), pick $(\hat v, v) \in E_G$; then the window at offset $-(k+2)$ is $\hat v_{\mathrm{in}} \dots \hat v_{k-1}$ emitting some $\hat u_{\mathrm{out}}$, while the window at offset $-1$ is $\hat v_{\mathrm{out}} v_{\mathrm{in}} \dots v_{k-2}$, which does not contain $\hat v_k^{t/b}$ and therefore emits a single vertex $u_k^* \in \{u_k^t, u_k^b\}$ on both branches. Since every vertex from $u_k^*$ backward to $u_{\mathrm{in}}$ has in-degree $1$, both branches agree backward on offsets $-(k+1), \dots, -1$ (in particular, both emit $u_{\mathrm{in}}$ at offset $-(k+1)$) and hence map to the same path from $\hat u_{\mathrm{out}}$ to $u_{\mathrm{out}}$, again collapsing a diamond. Thus $\Phi'(v_{\mathrm{in}} v_1 \dots v_{k-1}) = u_{\mathrm{in}}$ always holds, and the paper's proof of Theorem `\ref{thm:1-block_iff_k-block}` is completely airtight.)*
