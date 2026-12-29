# Proof: Every Stable One-Dimensional Cellular Automaton Has a Unique Subshift Attractor

This document resolves Question 4.1 (p. 346) of Pietro Di Lena and Luciano Margara, *Undecidable Properties of Limit Set Dynamics of Cellular Automata*, STACS 2009, LIPIcs Vol. 3, pp. 337–348 (`doi:10.4230/LIPIcs.STACS.2009.1819`).

> **Theorem.** Let $(A^\mathbb{Z}, F)$ be a stable one-dimensional cellular automaton over a finite alphabet $A$ ($|A| \ge 2$). Then its limit set $\Omega_F$ is its unique subshift attractor. In particular, no stable cellular automaton has two distinct subshift attractors.

---

## Setup and Reduction to a Mixing Sofic Shift

Recall that $F : A^\mathbb{Z} \to A^\mathbb{Z}$ is given by a local rule $f : A^{2r+1} \to A$ via $F(x)_i = f(x_{i-r}, \dots, x_{i+r})$. Without loss of generality assume $r \ge 1$ (if $r = 0$, replace $f(a)$ by $\tilde{f}(a_{-1}, a_0, a_1) = f(a_0)$).

Write $\Sigma := \Omega_F = \bigcap_{i=0}^\infty F^i(A^\mathbb{Z})$. By stability, there exists $N \in \mathbb{N}$ ($N \ge 0$) such that $F^N(A^\mathbb{Z}) = \Sigma$. Then:
1. $\Sigma$ is nonempty and compact (continuous image of the nonempty compact space $A^\mathbb{Z}$), and strongly shift-invariant ($\sigma(\Sigma) = \Sigma$ since $F^N \circ \sigma = \sigma \circ F^N$ and $\sigma(A^\mathbb{Z}) = A^\mathbb{Z}$).
2. $g := F|_{\Sigma} : \Sigma \to \Sigma$ is a continuous, $\sigma$-commuting **surjection**, since $F(\Sigma) = F^{N+1}(A^\mathbb{Z}) = \Sigma$ (as $F^N(A^\mathbb{Z}) = \Omega_F$ implies $F^{N+1}(A^\mathbb{Z}) = \Omega_F$).
3. $\Sigma$ is a **mixing sofic shift**: $F^N : A^\mathbb{Z} \to \Sigma$ is a continuous, surjective, $\sigma$-commuting map (a factor map) from the full shift $A^\mathbb{Z}$. Hence $L(\Sigma)$ is regular (image of the regular language $A^*$ under the finite-block map $(f^*)^N$ is regular, or standard closure of sofic shifts under factor maps), and $\Sigma$ is topologically mixing: for any nonempty open sets $O_1, O_2 \subseteq \Sigma$, their preimages $(F^N)^{-1}(O_1)$ and $(F^N)^{-1}(O_2)$ contain nonempty cylinders $[u]_i$ and $[v]_j$ in $A^\mathbb{Z}$; for every integer $m \ge \max(1, i - j + |u|)$, the intervals $[i - m, i - m + |u| - 1]$ and $[j, j + |v| - 1]$ are disjoint, so choosing $x \in A^\mathbb{Z}$ matching $u$ on the first and $v$ on the second gives $x \in \sigma^m([u]_i) \cap [v]_j$, hence $F^N(x) \in \sigma^m(O_1) \cap O_2$.
   (Note: in STACS 2009 p. 338, the quantifier order in the definition of mixing is written informally; what we actually use below is only irreducibility: for all $w_0, u \in L(\Sigma)$, there exists $z \in A^*$ with $w_0 z u \in L(\Sigma)$. If $w_0 = \varepsilon$ or $u = \varepsilon$, take $z = \varepsilon$. If $w_0, u$ are nonempty, set $O_1 = [w_0]_0 \cap \Sigma$ and $O_2 = [u]_0 \cap \Sigma$; since $F^N$ has radius at most $Nr$, their preimages $(F^N)^{-1}(O_1)$ and $(F^N)^{-1}(O_2)$ contain nonempty cylinders $[u_{\mathrm{pre}}]_{-Nr}$ and $[v_{\mathrm{pre}}]_{-Nr}$ of lengths $|u_{\mathrm{pre}}| = |w_0| + 2Nr$ and $|v_{\mathrm{pre}}| = |u| + 2Nr$. Applying the mixing bound above with $i = j = -Nr$ to any integer $m \ge \max(|w_0|, i - j + |u_{\mathrm{pre}}|) = |w_0| + 2Nr$ — in particular $m = |w_0| + 2Nr$ — yields $y \in \sigma^m(O_1) \cap O_2$, which satisfies $y_{[-m, -m + |w_0| - 1]} = w_0$ and $y_{[0, |u| - 1]} = u$; thus $z := y_{[-m + |w_0|, -1]} \in A^{m - |w_0|}$ gives $w_0 z u \in L(\Sigma)$.)

If $|\Sigma| = 1$, then $\Sigma$ is the unique nonempty subset of $\Omega_F$, and since every attractor $Y$ satisfies $\emptyset \neq Y \subseteq \Omega_F$, we have $Y = \Sigma$. Assume henceforth that $|\Sigma| \ge 2$ (equivalently, $|L_1(\Sigma)| \ge 2$, since any two distinct points of $\Sigma$ differ at some coordinate and $\Sigma$ is shift-invariant).

We write $h_{\mathrm{top}}(X) := \lim_{n \to \infty} \frac{1}{n} \log |L_n(X)|$ for the topological entropy of any nonempty subshift $X$ (the limit exists by Fekete's subadditivity lemma since $|L_{a+b}(X)| \le |L_a(X)| \cdot |L_b(X)|$, and $\log$ denotes natural logarithm throughout).

---

## Lemma 1: Strongly Connected Right-Resolving Presentation

> **Lemma 1.** There exists a finite, strongly connected, right-resolving labeled directed multigraph $G = (V, E, i, t, \mathcal{L})$ (with source $i : E \to V$, target $t : E \to V$, and edge labels $\mathcal{L} : E \to A$) such that, letting $X_G \subseteq E^\mathbb{Z}$ be its edge shift and $\pi : X_G \to A^\mathbb{Z}$ the $1$-block map $\pi((e_k)_{k \in \mathbb{Z}}) = (\mathcal{L}(e_k))_{k \in \mathbb{Z}}$:
> 1. $\pi$ is a continuous, $\sigma$-commuting surjection from $X_G$ onto $\Sigma$;
> 2. $|\pi^{-1}(y)| \le |V|$ for every $y \in \Sigma$;
> 3. $h_{\mathrm{top}}(\Sigma) = h_{\mathrm{top}}(X_G) = \log \lambda$, where $\lambda = \rho(A_G) \ge 1$ is the spectral radius of the adjacency matrix $(A_G)_{u, v} = |\{e \in E : i(e) = u,\, t(e) = v\}|$.

**Proof.** For each $w \in L(\Sigma)$, define its follower set $F_\Sigma(w) := \{u \in A^* : wu \in L(\Sigma)\}$. Because $\Sigma$ is sofic, $L(\Sigma)$ is regular, so by Myhill–Nerode there are only finitely many distinct follower sets. Form the finite directed labeled graph $G_F$ with vertex set $\{F_\Sigma(w) : w \in L(\Sigma)\}$ and an edge $S \xrightarrow{a} F_\Sigma(wa)$ (whenever $S = F_\Sigma(w)$ and $a \in S \cap A$; this target is well-defined because $u \in F_\Sigma(wa) \iff au \in F_\Sigma(w) = S$). By construction, $G_F$ is right-resolving (outgoing edges from any vertex have distinct labels).

Since $G_F$ is finite and nonempty, its condensation DAG has a sink strongly connected component $G = (V, E, i, t, \mathcal{L})$.
- Every vertex $S = F_\Sigma(w) \in V$ has at least one outgoing edge in $G_F$ (since $w \in L(\Sigma)$ occurs in some $x \in \Sigma$, so the following symbol $a$ satisfies $wa \in L(\Sigma)$), and since $G$ is a sink SCC, every outgoing edge from $V$ ends in $V$. Thus every vertex in $G$ has out-degree $\ge 1$, and (by strong connectivity) in-degree $\ge 1$.
- Every finite path in $G$ starting at $S = F_\Sigma(w)$ with label $u$ satisfies $u \in F_\Sigma(w)$, so $wu \in L(\Sigma)$ and hence $u \in L(\Sigma)$. Since $\Sigma$ is closed and shift-invariant, every bi-infinite path label lies in $\Sigma$, i.e., $\pi(X_G) \subseteq \Sigma$.
- Conversely, fix any vertex $S_0 = F_\Sigma(w_0) \in V$. For any $u \in L(\Sigma)$, by irreducibility of $\Sigma$ there exists $z \in A^*$ such that $w_0 z u \in L(\Sigma)$. Tracing $z u$ from $S_0$ in $G_F$ stays entirely inside the sink SCC $G$, so $u$ is the label of a finite path in $G$. Extending finite paths for $x_{[-n, n]}$ backward and forward (using in-degree, out-degree $\ge 1$) yields points $z^{(n)} \in X_G$ with $\pi(z^{(n)})_{[-n, n]} = x_{[-n, n]}$. By compactness of $X_G$, a limit point $z \in X_G$ satisfies $\pi(z) = x$. Thus $\pi(X_G) = \Sigma$, proving (1).

For (2), fix $y \in \Sigma$ and suppose $|\pi^{-1}(y)| \ge |V| + 1$. Pick $|V| + 1$ distinct preimages $z^{(1)}, \dots, z^{(|V|+1)} \in \pi^{-1}(y)$, and choose $M \ge 1$ large enough that their finite blocks $z^{(s)}_{[-M, M]}$ are pairwise distinct. By pigeonhole, two distinct indices $s \neq s'$ satisfy $i(z^{(s)}_{-M}) = i(z^{(s')}_{-M})$. Since $G$ is right-resolving and both paths share the exact same label sequence $y_{[-M, M]}$, induction from $-M$ to $M$ forces $z^{(s)}_k = z^{(s')}_k$ for all $-M \le k \le M$, contradiction.

For (3), every word $w \in L_n(\Sigma)$ is the label of at least one path in $L_n(X_G)$ and (by right-resolvingness, given the starting vertex $v \in V$) at most $|V|$ paths in $L_n(X_G)$. Thus
$$|L_n(\Sigma)| \le |L_n(X_G)| \le |V| \cdot |L_n(\Sigma)|.$$
Since $|L_n(X_G)| = \sum_{u, v \in V} (A_G^n)_{u, v} = \|A_G^n\|_1$ (entrywise $\ell^1$ norm), Gelfand's spectral radius formula gives
$$h_{\mathrm{top}}(\Sigma) = \lim_{n \to \infty} \frac{1}{n} \log |L_n(\Sigma)| = \lim_{n \to \infty} \frac{1}{n} \log |L_n(X_G)| = \lim_{n \to \infty} \frac{1}{n} \log \|A_G^n\|_1 = \log \rho(A_G) = \log \lambda.$$
Since $L_n(X_G) \neq \emptyset$ for all $n$, $\lambda \ge 1$. $\blacksquare$

---

## Lemma 2: The Parry Measure on $X_G$ and Its Pushforward $\mu = \pi_* \nu$ on $\Sigma$

Since $G$ is strongly connected, $A_G$ is an irreducible nonnegative matrix with spectral radius $\lambda \ge 1$. By the Perron–Frobenius theorem:
- $\lambda$ is a simple eigenvalue of $A_G$;
- there exist strictly positive right and left eigenvectors $r, \ell \in \mathbb{R}_{>0}^{|V|}$ satisfying $A_G r = \lambda r$ and $\ell^\top A_G = \lambda \ell^\top$, unique up to positive scalar multiples; normalize them so that $\sum_{v \in V} \ell_v r_v = 1$.

Define the edge transition probabilities $P(e) := \frac{r_{t(e)}}{\lambda r_{i(e)}} > 0$ ($e \in E$) and vertex weights $p_v := \ell_v r_v > 0$ ($v \in V$). Observe:
- $\sum_{e : i(e) = u} P(e) = \frac{(A_G r)_u}{\lambda r_u} = 1$ for every $u \in V$;
- $\sum_{e : t(e) = w} p_{i(e)} P(e) = \frac{r_w}{\lambda} (\ell^\top A_G)_w = \ell_w r_w = p_w$ for every $w \in V$;
- $\sum_{v \in V} p_v = 1$.

By Kolmogorov's extension theorem, these define a unique $\sigma$-invariant Borel probability measure $\nu$ (the **Parry measure**) on $X_G$ whose value on any cylinder $[e_0 \cdots e_{n-1}]_k$ ($n \ge 1$, valid path in $G$) telescopes to
$$\nu([e_0 \cdots e_{n-1}]_k) = p_{i(e_0)} \prod_{j=0}^{n-1} \frac{r_{t(e_j)}}{\lambda r_{i(e_j)}} = \ell_{i(e_0)} r_{t(e_{n-1})} \lambda^{-n} > 0. \tag{1}$$

Let $\mu := \pi_* \nu$ be the pushforward Borel probability measure on $\Sigma$.

> **Lemma 2.** The measure $\mu$ on $\Sigma$ is $\sigma$-invariant, has full support (every nonempty open subset of $\Sigma$ has strictly positive $\mu$-measure), is $\sigma$-ergodic, and is the **unique** $\sigma$-invariant Borel probability measure on $\Sigma$ with Kolmogorov–Sinai entropy $h(\sigma) = \log \lambda$.

**Proof.**
1. **$\sigma$-invariance and full support.** Since $\pi \circ \sigma = \sigma \circ \pi$, $\sigma_* \mu = \pi_* (\sigma_* \nu) = \pi_* \nu = \mu$. If $O \subseteq \Sigma$ is nonempty and open, then $\pi^{-1}(O)$ is nonempty and open in $X_G$ (by continuity and surjectivity of $\pi$), so it contains a nonempty cylinder $[u]_k$ of $X_G$; by (1), $\mu(O) = \nu(\pi^{-1}(O)) \ge \nu([u]_k) > 0$.

2. **Ergodicity of $\nu$ and $\mu$.** Let $Q$ be the $|V| \times |V|$ stochastic matrix $Q_{u, w} = (A_G)_{u, w} \frac{r_w}{\lambda r_u}$, which is irreducible with unique stationary distribution $p^\top$ (any stationary row vector $s^\top Q = s^\top$ gives a left $\lambda$-eigenvector $\alpha_v = s_v / r_v$ of $A_G$, hence $s = p$ by simplicity of $\lambda$). Write $S_N := \frac{1}{N} \sum_{m=0}^{N-1} Q^m$. Since $0 \le (S_N)_{u, w} \le 1$, any subsequence of $(S_N)$ has a further convergent subsequence with limit $S$ satisfying $Q S = S = S Q$. For any column $c$ of $S$, if $c_u = \max_w c_w$, then $c_u = \sum_w Q_{u, w} c_w$ forces $c_w = c_u$ for every out-neighbor $w$ of $u$; by strong connectivity, $c$ is constant. Thus every row of $S$ equals the same stationary distribution of $Q$, namely $p^\top$, so $\lim_{N \to \infty} (S_N)_{u, w} = p_w$ for all $u, w \in V$.

   For any two valid paths $u \in L_a(X_G)$ and $v \in L_b(X_G)$ ($a, b \ge 1$) and any $m \ge a$, summing over all paths of length $m - a$ from $t(u)$ to $i(v)$ yields
   $$\nu([u]_0 \cap \sigma^{-m}([v]_0)) = \nu([u]_0) \, (Q^{m-a})_{t(u), i(v)} \, \frac{\nu([v]_0)}{p_{i(v)}}.$$
   Averaging over $0 \le m < N$ (the $m < a$ terms contribute $O(1/N)$) gives
   $$\lim_{N \to \infty} \frac{1}{N} \sum_{m=0}^{N-1} \nu([u]_0 \cap \sigma^{-m}([v]_0)) = \nu([u]_0) \cdot p_{i(v)} \cdot \frac{\nu([v]_0)}{p_{i(v)}} = \nu([u]_0) \nu([v]_0).$$
   For arbitrarily shifted cylinders $[u]_k, [v]_l$ ($k, l \in \mathbb{Z}$), $\sigma$-invariance gives $\nu([u]_k \cap \sigma^{-m}([v]_l)) = \nu([u]_0 \cap \sigma^{-(m + l - k)}([v]_0))$, which shifts the summation index $m$ by $l - k$ and changes the Cesàro average by at most $O(|l - k|/N) \to 0$; by finite additivity, the same limit holds for all clopen sets $C_1, C_2 \subseteq X_G$. For any $\sigma$-invariant Borel set $B \subseteq X_G$ and any $\varepsilon > 0$, choose a clopen set $C \subseteq X_G$ with $\nu(B \triangle C) < \varepsilon$. Then $|\nu(B) - \nu(C \cap \sigma^{-m}(C))| = |\nu(B \cap \sigma^{-m}(B)) - \nu(C \cap \sigma^{-m}(C))| \le 2\varepsilon$ for all $m$, so averaging gives $|\nu(B) - \nu(C)^2| \le 2\varepsilon$. Combined with $|\nu(B)^2 - \nu(C)^2| \le 2\varepsilon$, this yields $|\nu(B) - \nu(B)^2| \le 4\varepsilon$ for all $\varepsilon > 0$, hence $\nu(B) \in \{0, 1\}$. Thus $\nu$ is $\sigma$-ergodic. If $B' \subseteq \Sigma$ is a $\sigma$-invariant Borel set, then $\pi^{-1}(B')$ is $\sigma$-invariant in $X_G$, so $\mu(B') = \nu(\pi^{-1}(B')) \in \{0, 1\}$; hence $\mu$ is $\sigma$-ergodic.

3. **Uniqueness of $\nu$ as MME on $X_G$.** Let $\mathcal{Q} = \{[e]_0 : e \in E\}$ be the generating $1$-cylinder partition of $X_G$. Let $\tilde{\theta}$ be any $\sigma$-invariant Borel probability measure on $X_G$ with $h_{\tilde{\theta}}(\sigma) = \log \lambda$. By the Kolmogorov–Sinai theorem, $h_{\tilde{\theta}}(\sigma) = \lim_{m \to \infty} H_{\tilde{\theta}}(e_0 \mid e_{-1}, \dots, e_{-m})$. Since conditioning cannot increase entropy, for every $n \ge 1$ and $1 \le k \le n$, $\sigma$-invariance gives
   $$H_{\tilde{\theta}}(e_k \mid e_0, \dots, e_{k-1}) = H_{\tilde{\theta}}(e_0 \mid e_{-1}, \dots, e_{-k}) \ge h_{\tilde{\theta}}(\sigma) = \log \lambda.$$
   Summing over $k = 1, \dots, n$ yields $H_{\tilde{\theta}}(e_1, \dots, e_n \mid e_0) \ge n \log \lambda$.

   For any $e_0 \in E$ with $\tilde{\theta}([e_0]_0) > 0$, the transition weights $P(u \mid t(e_0)) := \prod_{j=1}^n P(e_j)$ over all valid length-$n$ continuations $u = e_1 \cdots e_n$ starting at $t(e_0)$ are strictly positive and sum to $1$. By the inequality $\log t \le t - 1$ (with equality iff $t = 1$), the Kullback–Leibler divergence satisfies
   $$0 \le \sum_{u} \tilde{\theta}(u \mid e_0) \log \frac{\tilde{\theta}(u \mid e_0)}{P(u \mid t(e_0))}$$
   (with convention $0 \log 0 = 0$), with equality if and only if $\tilde{\theta}(u \mid e_0) = P(u \mid t(e_0))$ for all $u$. Multiplying by $\tilde{\theta}([e_0]_0)$ and summing over all $e_0 \in E$ with $\tilde{\theta}([e_0]_0) > 0$ gives
   $$0 \le -H_{\tilde{\theta}}(e_1, \dots, e_n \mid e_0) - \sum_{e_0 u \in L_{n+1}(X_G)} \tilde{\theta}([e_0 u]_0) \log P(u \mid t(e_0)).$$
   Since $\log P(u \mid t(e_0)) = -n \log \lambda + \log r_{t(e_n)} - \log r_{t(e_0)}$ and $\sigma$-invariance of $\tilde{\theta}$ gives $\mathbb{E}_{\tilde{\theta}}[\log r_{t(e_n)}] = \mathbb{E}_{\tilde{\theta}}[\log r_{t(e_0)}]$, the second term equals $+n \log \lambda$, while the first term is at most $-n \log \lambda$. Therefore the right-hand side is $\le 0$, so every divergence vanishes and
   $$\tilde{\theta}([e_0 e_1 \cdots e_n]_0) = \tilde{\theta}([e_0]_0) \prod_{j=1}^n P(e_j) \tag{2}$$
   for all $n \ge 1$ and all valid paths $e_0 \cdots e_n \in L_{n+1}(X_G)$ (trivially also when $\tilde{\theta}([e_0]_0) = 0$).

   Let $q_v := \tilde{\theta}(\{z \in X_G : i(z_0) = v\}) = \tilde{\theta}(\{z \in X_G : t(z_0) = v\})$ (by $\sigma$-invariance). Summing (2) for $n = 1$ over all $e_0$ with $t(e_0) = i(e_1)$ yields $\tilde{\theta}([e_1]_0) = q_{i(e_1)} P(e_1)$. Summing next over all $e_1$ with $t(e_1) = w$ yields $q_w = \sum_{v \in V} q_v Q_{v, w}$, so $q^\top$ is a stationary distribution of $Q$. By uniqueness of $p^\top$, $q = p$, so $\tilde{\theta}([e_0]_0) = p_{i(e_0)} P(e_0) = \nu([e_0]_0)$, and by (2), $\tilde{\theta}$ agrees with $\nu$ on all cylinders (and by $\sigma$-invariance on all shifted cylinders). Hence $\tilde{\theta} = \nu$.

4. **Entropy and uniqueness of $\mu$ on $\Sigma$.** Let $\mathcal{P} = \{[a]_0 : a \in L_1(\Sigma)\}$ be the generating $1$-cylinder partition of $\Sigma$, and let $C := (\max_{v \in V} \ell_v)(\max_{v \in V} r_v) > 0$. By (1) and Lemma 1(2) (in fact, by right-resolvingness, each $w \in L_n(\Sigma)$ has at most $|V|$ preimage paths in $L_n(X_G)$), we have $\mu([w]_0) \le |V| C \lambda^{-n}$ for every $w \in L_n(\Sigma)$. Hence
   $$\frac{1}{n} H_\mu(\mathcal{P}^{(n)}) = \frac{1}{n} \sum_{\substack{w \in L_n(\Sigma) \\ \mu([w]_0) > 0}} \mu([w]_0) \log \frac{1}{\mu([w]_0)} \ge \log \lambda - \frac{\log(|V| C)}{n}.$$
   On the other hand, by concavity of $\log$ (Jensen's inequality), $\frac{1}{n} H_\mu(\mathcal{P}^{(n)}) \le \frac{1}{n} \log |L_n(\Sigma)| \to h_{\mathrm{top}}(\Sigma) = \log \lambda$. Taking $n \to \infty$ gives $h_\mu(\sigma) = \log \lambda$.

   Finally, let $\theta$ be any $\sigma$-invariant Borel probability measure on $\Sigma$ with $h_\theta(\sigma) = \log \lambda$. We lift $\theta$ to $X_G$: on the closed subspace $\{h \circ \pi : h \in C(\Sigma)\} \subseteq C(X_G)$, define the linear functional $\Lambda_0(h \circ \pi) = \int_\Sigma h \, d\theta$ (well-defined since $\pi$ is surjective, with $\|\Lambda_0\| = 1$ and $\Lambda_0(1) = 1$). By Hahn–Banach, extend $\Lambda_0$ to $\Lambda \in C(X_G)^*$ with $\|\Lambda\| = 1$ and $\Lambda(1) = 1$; for any $0 \le \varphi \le 1$ in $C(X_G)$, $1 - \Lambda(\varphi) = \Lambda(1 - \varphi) \le \|1 - \varphi\|_\infty \le 1$ gives $\Lambda(\varphi) \ge 0$, so $\Lambda$ is positive. By Riesz–Markov–Kakutani, $\Lambda$ is represented by a Borel probability measure $\eta_0$ on $X_G$ with $\pi_* \eta_0 = \theta$. The Cesàro averages $\eta_N := \frac{1}{N} \sum_{k=0}^{N-1} \sigma_*^k \eta_0$ satisfy $\pi_* \eta_N = \theta$ (since $\pi \circ \sigma = \sigma \circ \pi$ and $\sigma_* \theta = \theta$). By weak$^*$ compactness of probability measures on $X_G$, a subsequence $\eta_{N_j}$ converges weak$^*$ to a Borel probability measure $\tilde{\theta}$ on $X_G$, which is $\sigma$-invariant (since $|\int (\varphi \circ \sigma - \varphi)\,d\eta_{N_j}| \le 2\|\varphi\|_\infty / N_j \to 0$) and satisfies $\pi_* \tilde{\theta} = \theta$.

   Since $\pi^{-1}(\mathcal{P})$ is a finite partition of $X_G$ with $H_{\tilde{\theta}}((\pi^{-1}\mathcal{P})^{(n)}) = H_\theta(\mathcal{P}^{(n)})$, we have
   $$\log \lambda = h_\theta(\sigma) = h_{\tilde{\theta}}(\sigma, \pi^{-1}\mathcal{P}) \le h_{\tilde{\theta}}(\sigma) \le \lim_{n \to \infty} \frac{1}{n} \log |L_n(X_G)| = \log \lambda.$$
   Hence $h_{\tilde{\theta}}(\sigma) = \log \lambda$. By part 3, $\tilde{\theta} = \nu$, so $\theta = \pi_* \tilde{\theta} = \pi_* \nu = \mu$. $\blacksquare$

---

## Lemma 3: Invariance $g_* \mu = \mu$ via Absence of Diamonds

Consider the composition $\psi := g \circ \pi : X_G \to \Sigma$. Since $g$ is induced by the $(2r+1)$-block rule $f$ (with $r \ge 1$) and $\pi$ is the $1$-block label map $\mathcal{L}$, $\psi$ is induced by the $(2r+1)$-block map $\tilde{f}(e_{-r}, \dots, e_r) = f(\mathcal{L}(e_{-r}), \dots, \mathcal{L}(e_r))$. For any $L \ge 2r + 1$, let $\psi^* : L_L(X_G) \to L_{L-2r}(\Sigma)$ be the induced finite-block map, given by $\psi^*(e_0 \cdots e_{L-1})_j = \tilde{f}(e_j, \dots, e_{j+2r})$ for $0 \le j \le L - 2r - 1$.

> **Lemma 3.** The measure $\mu$ is $g$-invariant, i.e., $g_* \mu = \mu$.

**Proof.** We first show that $\psi$ has **no diamond**: there do not exist an integer $L > 4r$ and two distinct valid paths $p, q \in L_L(X_G)$ ($p \neq q$) that agree on their first $2r$ edges and on their last $2r$ edges and satisfy $\psi^*(p) = \psi^*(q)$.

Suppose for contradiction that such $L, p, q$ exist. Fix an arbitrary total order on the finite set $E$, and order $E^m$ lexicographically; swapping $p$ and $q$ if necessary, assume $q <_{\mathrm{lex}} p$. Given any $m \ge L$ and any $w \in L_m(X_G)$, repeatedly replace the leftmost occurrence of $p$ in $w$ by $q$ until $p$ no longer occurs:
- **Validity:** Because $r \ge 1$, $p$ and $q$ share the same first edge ($p_0 = q_0$) and last edge ($p_{L-1} = q_{L-1}$), so substituting $q$ for $p$ preserves all edge adjacencies and keeps the word in $L_m(X_G)$.
- **Image preservation:** Suppose $p$ occurs at indices $[j, j + L - 1]$ in $w$, and let $w'$ be obtained by replacing $p$ with $q$. Any index $t$ where $w_t \neq w'_t$ satisfies $j + 2r \le t \le j + L - 2r - 1$ (because $p$ and $q$ agree on their first $2r$ and last $2r$ edges). Hence any $(2r+1)$-window $[s, s + 2r]$ containing $t$ satisfies $s \ge t - 2r \ge j$ and $s + 2r \le t + 2r \le j + L - 1$, so $[s, s + 2r] \subseteq [j, j + L - 1]$. Therefore $\psi^*(w')_s = \psi^*(q)_{s-j} = \psi^*(p)_{s-j} = \psi^*(w)_s$, so $\psi^*(w') = \psi^*(w)$.
- **Termination:** Since $q <_{\mathrm{lex}} p$, each replacement strictly decreases $w$ in the lexicographic order on the finite set $E^m$, so the procedure terminates at a word $w^* \in Z_m := \{u \in L_m(X_G) : p \text{ does not occur in } u\}$ with $\psi^*(w^*) = \psi^*(w)$.

Since $\psi : X_G \to \Sigma$ is surjective, every word in $L_{m-2r}(\Sigma)$ lies in $\psi^*(L_m(X_G)) = \psi^*(Z_m)$, so
$$1 \le |L_{m-2r}(\Sigma)| \le |Z_m| \qquad \text{for all } m \ge L. \tag{3}$$

Now consider the $L$-th higher-block graph $G^{[L]}$ whose vertices are $L_{L-1}(X_G)$ and whose edges are $L_L(X_G)$, with each $e = e_0 \cdots e_{L-1} \in L_L(X_G)$ directed from $e_0 \cdots e_{L-2}$ to $e_1 \cdots e_{L-1}$. Since $L > 4r \ge 4$, $G^{[L]}$ is a simple directed graph (the endpoints uniquely determine $e$). Moreover, $G^{[L]}$ is strongly connected: for any $a, b \in L_{L-1}(X_G)$, strong connectivity of $G$ gives a path $c$ in $G$ from $t(a)$ to $i(b)$, and the overlapping $(L-1)$-subpaths of $a c b$ form a walk from $a$ to $b$ in $G^{[L]}$. The number of walks of length $k$ in $G^{[L]}$ equals $|L_{k+L-1}(X_G)|$, so Gelfand's formula gives
$$\rho(A_{G^{[L]}}) = \lim_{k \to \infty} |L_{k+L-1}(X_G)|^{1/k} = \lambda.$$

Let $H := G^{[L]} \setminus \{p\}$ be obtained by deleting the single edge $p$. Then $0 \le A_H \le A_{G^{[L]}}$ and $A_H \neq A_{G^{[L]}}$, and walks of length $m - L + 1$ in $H$ biject with $Z_m$, so $|Z_m| = \|A_H^{m-L+1}\|_1$. By Perron–Frobenius for general nonnegative matrices, $\rho(A_H)$ is an eigenvalue of $A_H$ with some nonzero nonnegative eigenvector $v \ge 0$. Letting $\tilde{\ell} > 0$ be a strictly positive left $\lambda$-eigenvector of the irreducible matrix $A_{G^{[L]}}$, we obtain
$$\rho(A_H) \, \tilde{\ell}^\top v = \tilde{\ell}^\top A_H v \le \tilde{\ell}^\top A_{G^{[L]}} v = \lambda \, \tilde{\ell}^\top v.$$
Since $\tilde{\ell}^\top v > 0$, we have $\rho(A_H) \le \lambda$. If $\rho(A_H) = \lambda$, then $\tilde{\ell}^\top (A_{G^{[L]}} - A_H) v = 0$, forcing $(A_{G^{[L]}} - A_H) v = 0$ and hence $A_{G^{[L]}} v = \lambda v$. By irreducibility of $A_{G^{[L]}}$, $v$ must be strictly positive (if $v_a = 0$, then for every $b$ pick $k$ with $(A_{G^{[L]}}^k)_{a, b} > 0$; then $0 = \lambda^k v_a = (A_{G^{[L]}}^k v)_a \ge (A_{G^{[L]}}^k)_{a, b} v_b$, forcing $v_b = 0$, contradicting $v \neq 0$). Then $v > 0$ and $A_{G^{[L]}} - A_H \ge 0$ nonzero give $(A_{G^{[L]}} - A_H) v \neq 0$, contradiction. Therefore $\rho(A_H) < \lambda$.

By (3), $\|A_H^{m-L+1}\|_1 = |Z_m| \ge 1$ for all $m \ge L$, so $A_H$ is not nilpotent and hence $\rho(A_H) > 0$; Gelfand's formula then yields
$$h_{\mathrm{top}}(\Sigma) = \lim_{m \to \infty} \frac{1}{m} \log |L_{m-2r}(\Sigma)| \le \lim_{m \to \infty} \frac{m - L + 1}{m} \cdot \frac{1}{m - L + 1} \log \|A_H^{m-L+1}\|_1 = \log \rho(A_H) < \log \lambda = h_{\mathrm{top}}(\Sigma),$$
a contradiction. Thus $\psi$ has no diamond.

It follows that $|(\psi^*)^{-1}(w)| \le |E|^{4r} =: K$ for every $n \ge 1$ and every $w \in L_n(\Sigma)$:
- if $n \le 2r$, then $n + 2r \le 4r$, so $|(\psi^*)^{-1}(w)| \le |L_{n+2r}(X_G)| \le |E|^{4r}$;
- if $n > 2r$, then $L := n + 2r > 4r$, so by the absence of diamonds, each pair of prefix in $E^{2r}$ and suffix in $E^{2r}$ determines at most one path $u \in (\psi^*)^{-1}(w)$.

Now set $\eta := g_* \mu = \psi_* \nu$. Since $g \circ \sigma = \sigma \circ g$, $\eta$ is a $\sigma$-invariant Borel probability measure on $\Sigma$. For every $n \ge 1$ and every $w \in L_n(\Sigma)$, we have $\psi^{-1}([w]_0) = \bigcup_{u \in (\psi^*)^{-1}(w)} [u]_{-r}$, so by (1),
$$\eta([w]_0) = \sum_{u \in (\psi^*)^{-1}(w)} \nu([u]_{-r}) \le K C \lambda^{-(n+2r)}.$$
Therefore, with $\mathcal{P} = \{[a]_0 : a \in L_1(\Sigma)\}$,
$$\frac{1}{n} H_\eta(\mathcal{P}^{(n)}) = \frac{1}{n} \sum_{\substack{w \in L_n(\Sigma) \\ \eta([w]_0) > 0}} \eta([w]_0) \log \frac{1}{\eta([w]_0)} \ge \frac{n + 2r}{n} \log \lambda - \frac{\log(K C)}{n}.$$
Together with $\frac{1}{n} H_\eta(\mathcal{P}^{(n)}) \le \frac{1}{n} \log |L_n(\Sigma)| \to \log \lambda$, letting $n \to \infty$ gives $h_\eta(\sigma) = \log \lambda$. By the uniqueness in Lemma 2, $g_* \mu = \eta = \mu$. $\blacksquare$

---

## Completion of the Proof of the Theorem

Let $Y \subseteq A^\mathbb{Z}$ be any subshift attractor of $(A^\mathbb{Z}, F)$. By Definitions 1.2, 1.5, and 1.6 and Proposition 1.7 of Di Lena–Margara (STACS 2009), there exist a clopen $F$-invariant set $U \subseteq A^\mathbb{Z}$ ($F(U) \subseteq U$) and an integer $k > 0$ such that
$$Y = \omega_F(U) \qquad \text{and} \qquad F^k(U) \subseteq \sigma^{-1}(U) \cap U \cap \sigma(U).$$

Define $V := U \cap \Sigma$ (where $\Sigma = \Omega_F$). We verify the following properties:
1. **$V$ is nonempty and clopen in $\Sigma$.** Since $F(U) \subseteq U$ and $U$ is closed, $F^m(U) \subseteq U$ for all $m \ge 1$, so $Y = \omega_F(U) \subseteq U$. Since $F^m(U) \subseteq F^m(A^\mathbb{Z}) = \Sigma$ for all $m \ge N$ and $\Sigma$ is closed, $Y \subseteq \Sigma$. As $Y$ is nonempty, $\emptyset \neq Y \subseteq V$. Since $U$ is clopen in $A^\mathbb{Z}$, $V$ is clopen in $\Sigma$.
2. **Spreading inside $\Sigma$.** Since $F(\Sigma) = \Sigma$ and $\sigma(\Sigma) = \Sigma$, we have $g(V) \subseteq V$ and
   $$g^k(V) \subseteq F^k(U) \cap \Sigma \subseteq \bigl(\sigma^{-1}(U) \cap U \cap \sigma(U)\bigr) \cap \Sigma = \sigma^{-1}(V) \cap V \cap \sigma(V).$$
3. **Induction.** For every integer $m \ge 1$,
   $$g^{mk}(V) \subseteq \bigcap_{j=-m}^{m} \sigma^j(V). \tag{4}$$
   Indeed, $m = 1$ holds by (2). Assuming (4) for $m$, applying $g^k$ and using $g^k \circ \sigma^j = \sigma^j \circ g^k$ yields
   $$g^{(m+1)k}(V) \subseteq \bigcap_{j=-m}^{m} \sigma^j(g^k(V)) \subseteq \bigcap_{j=-m}^{m} \sigma^j\bigl(\sigma^{-1}(V) \cap V \cap \sigma(V)\bigr) = \bigcap_{j=-(m+1)}^{m+1} \sigma^j(V).$$

Let $W_m := \bigcap_{j=-m}^m \sigma^j(V)$ and $W_\infty := \bigcap_{m=1}^\infty W_m = \bigcap_{j \in \mathbb{Z}} \sigma^j(V)$. Each $W_m$ (and each $g^{mk}(V)$) is compact, hence Borel, and $W_1 \supseteq W_2 \supseteq \cdots$. By Lemma 3, $(g^{mk})_* \mu = \mu$ for all $m \ge 1$. Since $V \subseteq g^{-mk}(g^{mk}(V))$, inclusion (4) implies
$$\mu(V) \le \mu\bigl(g^{-mk}(g^{mk}(V))\bigr) = \mu\bigl(g^{mk}(V)\bigr) \le \mu(W_m) \qquad \text{for all } m \ge 1.$$
By continuity of the probability measure $\mu$ from above, letting $m \to \infty$ gives
$$\mu(V) \le \mu(W_\infty).$$

Because $V$ is a nonempty open subset of $\Sigma$ and $\mu$ has full support (Lemma 2), $\mu(V) > 0$, so $\mu(W_\infty) > 0$. Because $W_\infty = \bigcap_{j \in \mathbb{Z}} \sigma^j(V)$ is $\sigma$-invariant ($\sigma^{-1}(W_\infty) = W_\infty$) and $\mu$ is $\sigma$-ergodic (Lemma 2), we must have $\mu(W_\infty) = 1$. Since $W_\infty \subseteq V \subseteq \Sigma$, this forces $\mu(V) = 1$ and therefore $\mu(\Sigma \setminus V) = 0$.

Since $V$ is closed in $\Sigma$, the complement $\Sigma \setminus V$ is open in $\Sigma$. By full support of $\mu$, we conclude $\Sigma \setminus V = \emptyset$, i.e., $V = \Sigma$, which means $\Omega_F = \Sigma \subseteq U \subseteq A^\mathbb{Z}$.

Finally, because $F(\Omega_F) = \Omega_F$ and $F^N(A^\mathbb{Z}) = \Omega_F$, for every $m \ge N$ we have
$$\Omega_F = F^m(\Omega_F) \subseteq F^m(U) \subseteq F^m(A^\mathbb{Z}) = \Omega_F,$$
so $F^m(U) = \Omega_F$ for all $m \ge N$. Therefore $Y = \omega_F(U) = \bigcap_{n > 0} \overline{\bigcup_{m > n} F^m(U)} = \Omega_F$.

Since $Y$ was an arbitrary subshift attractor of $(A^\mathbb{Z}, F)$, $\Omega_F$ is the unique subshift attractor of $(A^\mathbb{Z}, F)$. Consequently, no stable cellular automaton has two distinct subshift attractors. $\blacksquare$
