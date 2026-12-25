# Proof: Full Orthogonality Is Not Essential for the Strong $p$-Convergence Compression Lemma

## Target Statement

We answer the open question in Patrick Bahr, *Partial Order Infinitary Term Rewriting*, *LMCS* **10**(2:6)2014, pp. 1–52 (`doi:10.2168/LMCS-10(2:6)2014`, `arXiv:1403.5644`), Section 6.3, VoR p. 49, right after **Theorem 6.15** (`thr:prsCompr`, `paper.tex:4374–4376`):

> *"We do not know whether full orthogonality is essential for the Compression Lemma."*

**Answer: NO.** Neither non-overlappingness nor weak orthogonality is needed.

**Theorem (Generalized Compression Lemma for Strong $p$-Convergence).**
Let $\mathcal{R} = (\Sigma, R)$ be any **left-linear, left-finite** TRS (over a countable signature $\Sigma$ of symbols with finite arities $\mathrm{rank}(f) \in \mathbb{N}$, with rules $l \to r$ where $l \in \mathcal{T}^\infty(\Sigma, \mathcal{V}) \setminus \mathcal{V}$ is finite and linear, $r \in \mathcal{T}^\infty(\Sigma, \mathcal{V})$ may be infinite, and $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$). For all partial terms $s, t \in \mathcal{T}_\bot^\infty(\Sigma, \mathcal{V})$, if there is a strongly $p$-convergent reduction $s \twoheadrightarrow_p t$ in $\mathcal{R}$, then there is a strongly $p$-convergent reduction $s \to_p^{\le \omega} t$ of length at most $\omega$.

Notice that $\mathcal{R}$ may be arbitrarily overlapping (not even weakly orthogonal), collapsing, erasing, duplicating, non-terminating, and right-infinite.

---

## Preliminaries (Matching Bahr 2014 Exactly)

- Positions $\mathrm{Pos}(t) \subseteq \mathbb{N}^*$ are finite sequences; $\varepsilon$ is the root; $\pi_1 \le \pi_2$ means $\pi_1$ is a prefix of $\pi_2$; $\pi_1 \perp \pi_2$ means neither $\pi_1 \le \pi_2$ nor $\pi_2 \le \pi_1$.
- For a partial term $t \in \mathcal{T}_\bot^\infty(\Sigma, \mathcal{V})$, $\mathrm{Pos}_\bot(t) = \{\pi \in \mathrm{Pos}(t) : t(\pi) \neq \bot\}$ and $\mathrm{Pos}_\Sigma(t) = \{\pi \in \mathrm{Pos}(t) : t(\pi) \in \Sigma\}$. A position $\pi \in \mathrm{Pos}(t)$ is a **minimal $\bot$-position** of $t$ if $t(\pi) = \bot$ and every strict prefix of $\pi$ lies in $\mathrm{Pos}_\bot(t)$.
- The prefix order satisfies $s \le_\bot t \iff \forall \pi \in \mathrm{Pos}_\bot(s),\ s(\pi) = t(\pi)$. Two partial terms are equal iff they agree on all non-$\bot$ positions (equivalently, $s \le_\bot t$ and no minimal $\bot$-position of $s$ lies in $\mathrm{Pos}_\bot(t)$).
- For any ordinal-indexed sequence $(c_\iota)_{\iota < \alpha}$ of partial terms ($\alpha$ a limit ordinal), $\liminf_{\iota \to \alpha} c_\iota = \bigsqcup_{\beta < \alpha} \bigsqcap_{\beta \le \iota < \alpha} c_\iota$ satisfies:
  $$(\liminf_{\iota \to \alpha} c_\iota)(\pi) = g \in \Sigma \cup \mathcal{V} \iff \exists \beta < \alpha,\ \forall \iota \in [\beta, \alpha),\ c_\iota(\pi) = g.$$
  In particular, if $u = \liminf_{\iota \to \alpha} c_\iota$ and $\pi$ is a minimal $\bot$-position of $u$, then for every $\beta < \alpha$ there exists $\iota \in [\beta, \alpha)$ with $c_\iota(\pi) = \bot$.
- A non-empty reduction $S = (\phi_\iota : t_\iota \to_{\pi_\iota, \rho_\iota} t_{\iota+1})_{\iota < \alpha}$ in $\mathcal{R}_\bot = (\Sigma_\bot, R)$ has contexts $c_\iota = t_\iota[\bot]_{\pi_\iota}$. It is **strongly $p$-continuous** if $\liminf_{\iota \to \lambda} c_\iota = t_\lambda$ for every limit ordinal $\lambda < \alpha$, and **strongly $p$-convergent to $t$** (written $S : t_0 \to_p^\alpha t$ or $t_0 \twoheadrightarrow_p t$) if it is strongly $p$-continuous and either $\alpha = \beta + 1$ with $t = t_{\beta+1}$ (closed) or $\alpha$ is a limit ordinal with $t = \liminf_{\iota \to \alpha} c_\iota$ (open). The empty reduction $\varepsilon : t \to_p^0 t$ is strongly $p$-convergent for every $t$.
- **Basic monotonicity facts** (immediate because no rule has $l \in \mathcal{V}$ or $l(\varepsilon) = \bot$):
  1. No rewrite step ever matches $\bot$, so if $t(\pi) = \bot$ and no step occurs at a strict prefix of $\pi$, then $t'(\pi) = \bot$ forever after.
  2. No rewrite step introduces $\bot$ outside its variable substitutions, so if $t_0 \to^* t_n$ is finite and $t_0$ is total, all $t_i$ are total.
  3. **Prefix observation:** If $S : t_0 \to_p^\alpha t$ and $\gamma < \alpha$, then the proper prefix $S|_\gamma : t_0 \to_p^\gamma t_\gamma$ is strongly $p$-convergent to $t_\gamma$, and the suffix starting at $\gamma$ is strongly $p$-convergent from $t_\gamma$ to $t$ of length $\beta'$ with $\gamma + \beta' = \alpha$.
  4. **No-root-step observation:** Suppose $S : t_0 \to_p^\alpha t$ contains a root step ($\pi_\iota = \varepsilon$) and $t(\varepsilon) \neq \bot$. Let $E = \{\iota < \alpha : \pi_\iota = \varepsilon\}$ and $\gamma = \sup E \le \alpha$. Then $\gamma \in E$ (so $\gamma < \alpha$ is the **last** root step of $S$): otherwise $\gamma$ would be a limit ordinal with cofinal root steps, whence $t_\gamma(\varepsilon) = (\liminf_{\iota \to \gamma} c_\iota)(\varepsilon) = \bot$, and by Fact (1) $t(\varepsilon) = \bot$, contradiction.
  5. **Restriction observation:** Suppose $S : g(v_0, \dots, v_{a-1}) \to_p^\alpha g(u_0, \dots, u_{a-1})$ ($g \in \Sigma^{(a)}$) has **no root steps** ($\pi_\iota \neq \varepsilon$ for all $\iota < \alpha$). Fix $j < a$, let $I_j = \{\iota < \alpha : \exists p,\ \pi_\iota = j \cdot p\}$, let $\alpha_j \le \alpha$ be the order type of $I_j$, and let $\theta : \alpha_j \to I_j$ be the unique order-isomorphism. Applying rule $\rho_{\theta(\xi)}$ at position $p_{\theta(\xi)}$ yields a strongly $p$-convergent reduction $S|_j : v_j \to_p^{\alpha_j} u_j$.
     *Proof:* Non-$I_j$ steps leave the $j$-th subterm unchanged (and since no step occurs at $\varepsilon$, a transfinite induction on $\iota$ gives $t_\iota(\varepsilon) = g$ and confirms $t_\iota|_j$ is constant across any $I_j$-free interval), so the terms of $S|_j$ are $t'_\xi = t_{\theta(\xi)}|_j$ and the contexts are $c'_\xi = c_{\theta(\xi)}|_j$. If $\alpha_j = 0$, $v_j = u_j$ and $S|_j = \varepsilon$. If $\alpha_j = \delta + 1$, no $I_j$-step occurs after $\theta(\delta)$, so $t'_{\delta+1} = t_{\theta(\delta)+1}|_j = u_j$. For any limit ordinal $\lambda \le \alpha_j$, put $\mu = \sup\{\theta(\xi) : \xi < \lambda\} \le \alpha$ (a limit ordinal). For any position $q \in \mathbb{N}^*$ and any $h \in \Sigma \cup \mathcal{V}$, we show:
     $$\bigl(\exists \xi_0 < \lambda,\ \forall \xi \in [\xi_0, \lambda),\ c'_\xi(q) = h\bigr) \iff \bigl(\exists \iota_0 < \mu,\ \forall \iota \in [\iota_0, \mu),\ c_\iota(j \cdot q) = h\bigr).$$
     - ($\Leftarrow$): Given $\iota_0 < \mu$, pick $\xi_0 < \lambda$ with $\theta(\xi_0) \ge \iota_0$ (possible since $\mu = \sup_{\xi < \lambda} \theta(\xi)$). For every $\xi \in [\xi_0, \lambda)$, we have $\theta(\xi) \in [\iota_0, \mu)$ and thus $c'_\xi(q) = c_{\theta(\xi)}(j \cdot q) = h$.
     - ($\Rightarrow$): Given $\xi_0 < \lambda$ with $c'_\xi(q) = h$ for all $\xi \in [\xi_0, \lambda)$, set $\iota_0 := \theta(\xi_0) < \mu$. We prove by transfinite induction on $\iota \in [\iota_0, \mu)$ that $t_\iota(j \cdot q) = h$ and $c_\iota(j \cdot q) = h$ (covering $\iota = \theta(\xi)$, open intervals $(\theta(\xi), \theta(\xi+1))$, and all limit gaps $[\sup_{\xi < \nu} \theta(\xi), \theta(\nu))$):
       - If $\iota \in I_j$, then $\iota = \theta(\xi)$ for a unique $\xi \in [\xi_0, \lambda)$, so $c_\iota(j \cdot q) = c'_\xi(q) = h$; since $c_\iota = t_\iota[\bot]_{\pi_\iota}$ agrees with $t_\iota$ on all non-$\bot$ positions, $t_\iota(j \cdot q) = h$ as well.
       - If $\iota \notin I_j$, then (since $\pi_\iota \neq \varepsilon$) $\pi_\iota$ is disjoint from $j$, so $c_\iota(j \cdot q) = t_\iota(j \cdot q)$. If $\iota = \delta + 1$ with $\delta \ge \iota_0$, by IH $c_\delta(j \cdot q) = t_\delta(j \cdot q) = h$, so $\pi_\delta \not\le j \cdot q$ (as $c_\delta(\pi_\delta) = \bot \neq h$) and hence $t_{\delta+1}(j \cdot q) = t_\delta(j \cdot q) = h$. If $\iota$ is a limit ordinal with $\iota_0 < \iota < \mu$, by IH $c_\delta(j \cdot q) = h$ for all $\delta \in [\iota_0, \iota)$, so strong $p$-continuity of $S$ yields $t_\iota(j \cdot q) = (\liminf_{\delta \to \iota} c_\delta)(j \cdot q) = h$.
     Hence (matching Bahr's Lemma 3.11) $\liminf_{\xi \to \lambda} c'_\xi = (\liminf_{\iota \to \mu} c_\iota)|_j = t_\mu|_j$, which equals $t_{\theta(\lambda)}|_j = t'_\lambda$ when $\lambda < \alpha_j$ (no $I_j$-step in $[\mu, \theta(\lambda))$) and equals $u_j$ when $\lambda = \alpha_j$ (no $I_j$-step in $[\mu, \alpha)$). $\square$

---

## Lemma 1 (Single-Step Pushback Across $\le \omega$)

Let $\mathcal{R}$ be a left-linear, left-finite TRS. Suppose $S : s \to_p^{\le \omega} t$ and $\phi : t \to_{\pi, \rho} u$, where $\rho : l \to r \in R$. Then there exists $N < \omega$ such that $s \to^N s_N \to_{\pi, \rho} w$ and $w \to_p^{\le \omega} u$.

*Proof.*
If $S$ has finite length $k$, take $N = k$, $w = u$, and the empty reduction $u \to_p^0 u$.

Now suppose $S = (s_i \to_{\pi_i, \rho_i} s_{i+1})_{i < \omega}$ has length $\omega$, with contexts $c_i = s_i[\bot]_{\pi_i}$ satisfying $\liminf_{i \to \omega} c_i = t$. Since $t|_\pi = l\sigma$ for some substitution $\sigma$ into $\mathcal{T}_\bot^\infty(\Sigma, \mathcal{V})$ and $l$ is finite, the set
$$Q = \{p : p < \pi\} \cup \{\pi \cdot p : p \in \mathrm{Pos}_\Sigma(l)\}$$
is a **finite** subset of $\mathrm{Pos}_\bot(t)$. (Since $l \notin \mathcal{V}$, we have $\varepsilon \in \mathrm{Pos}_\Sigma(l)$, so $\pi \in Q$.) For each $q \in Q$, there is $N_q < \omega$ such that $c_i(q) = t(q)$ for all $i \ge N_q$. Set $N = \max_{q \in Q} N_q < \omega$.

For every $i \ge N$:
- Because $c_i(\pi_i) = \bot \neq t(q) = c_i(q)$ for all $q \in Q$, we have $\pi_i \notin Q$.
- Therefore $\pi_i$ is neither a prefix of $\pi$ nor at any non-variable position of $l$ under $\pi$. So each $i \ge N$ falls into exactly one of two cases:
  - **(a)** $\pi_i \perp \pi$ (disjoint from $\pi$);
  - **(b)** $\pi_i = \pi \cdot v_x \cdot p_i$ for a unique variable $x \in \mathrm{Var}(l)$, where $v_x$ is the **unique** position of $x$ in $l$ (unique by left-linearity) and $p_i \in \mathbb{N}^*$ (possibly $p_i = \varepsilon$).
- Moreover, $s_N$ agrees with $t$ on all of $Q$, so $s_N|_\pi$ agrees with $l$ on $\mathrm{Pos}_\Sigma(l)$. By left-linearity of $l$, $s_N|_\pi = l\sigma_N$ for a unique substitution $\sigma_N$ on $\mathrm{Var}(l)$ (with $\sigma_N(x) = s_N|_{\pi \cdot v_x}$). Hence $\phi$ applies at $\pi$ in $s_N$:
  $$s_N \to_{\pi, \rho} w := s_N[r\sigma_N]_\pi.$$

For each $x \in \mathrm{Var}(l)$, let $V_x = \{q \in \mathrm{Pos}(r) : r|_q = x\}$ (note distinct positions in $V_x$ are pairwise disjoint, and $V_x$ may be empty, finite, or countably infinite if $r$ is infinite). Define the countable event set
$$M = \{(i, \mathrm{out}) : i \ge N,\ \text{case (a)}\} \cup \{(i, q) : i \ge N,\ \text{case (b) for } x,\ q \in V_x\}.$$
Define $|\mathrm{out}| = 0$ and order $M$ by the key $\kappa(i, \xi) = (i + |\xi|, i, \xi)$, using any fixed total order on $\{\mathrm{out}\} \cup \mathrm{Pos}(r)$ for tie-breaking. Because every symbol in $\Sigma$ has finite arity, for each $k \in \mathbb{N}$ there are only finitely many positions $q \in \mathrm{Pos}(r)$ with $|q| \le k$, and hence only finitely many $(i, \xi) \in M$ with $i + |\xi| \le k$. Thus $(M, <_\kappa)$ has order type $\beta \le \omega$; enumerate it as $(e_k)_{k < \beta}$.

Notice that $<_\kappa$ strictly preserves $i$ among all events sharing the same $\xi$: if $i < i'$, then $(i, \xi) <_\kappa (i', \xi)$. For each $k \le \beta$ and each $\xi \in \{\mathrm{out}\} \cup \bigcup_{x \in \mathrm{Var}(l)} V_x$, the set $I_k(\xi) = \{i \ge N : (i, \xi) \in \{e_m : m < k\}\}$ is therefore an initial segment of $A(\xi)$ (where $A(\mathrm{out})$ is all case-(a) indices $\ge N$, and $A(q)$ for $q \in V_x$ is all case-(b)-for-$x$ indices $\ge N$). Let $m_k(\xi) = \min(A(\xi) \setminus I_k(\xi))$ if non-empty, and $\infty$ otherwise (putting $s_\infty := t$).

We construct a reduction $S' = (w_k \to_{\pi'_k, \rho'_k} w_{k+1})_{k < \beta}$ starting from $w_0 = w$ by setting, for $e_k = (i, \xi)$:
- if $\xi = \mathrm{out}$: $\pi'_k = \pi_i$ and $\rho'_k = \rho_i$;
- if $\xi = q \in V_x$: $\pi'_k = \pi \cdot q \cdot p_i$ and $\rho'_k = \rho_i$.

By induction on $k \le \beta$ (for $k < \omega$), $w_k$ satisfies:
1. for every $y$ with $y \perp \pi$ or $y < \pi$: $w_k(y) = s_{m_k(\mathrm{out})}(y)$ (and in particular $w_k(y) = t(y) = u(y)$ for $y < \pi$);
2. for every $p \in \mathrm{Pos}_\Sigma(r)$: $w_k(\pi \cdot p) = r(p) = u(\pi \cdot p)$;
3. for every $x \in \mathrm{Var}(l)$ and every $q \in V_x$: $w_k|_{\pi \cdot q} = s_{m_k(q)}|_{\pi \cdot v_x}$.

*Verification of the step invariant:* At $k = 0$, $m_0(\xi) = \min A(\xi)$ (or $\infty$ if $A(\xi) = \emptyset$). Since steps in $S_{\ge N}$ outside $A(\mathrm{out})$ occur strictly below $\pi$, $s_{m_0(\mathrm{out})}$ agrees with $s_N$ outside $\pi$ (and with $t$ if $A(\mathrm{out}) = \emptyset$); similarly, steps outside $A(q)$ ($q \in V_x$) are disjoint from $\pi \cdot v_x$ (by left-linearity of $l$ and $\pi_j \notin Q$), so $s_{m_0(q)}|_{\pi \cdot v_x} = s_N|_{\pi \cdot v_x}$ (and equals $t|_{\pi \cdot v_x}$ if $A(q) = \emptyset$). At step $k$ with $e_k = (i, \xi)$:
- If $\xi = \mathrm{out}$, then $i = m_k(\mathrm{out})$, so by (1) $w_k|_{\pi_i} = s_i|_{\pi_i}$ (since $\pi_i \perp \pi$), making $\rho_i$ applicable at $\pi_i$. After firing it, the outside-$\pi$ part equals $s_{i+1}$, which agrees with $s_{m_{k+1}(\mathrm{out})}$ (as no index in $(i, m_{k+1}(\mathrm{out}))$ lies in $A(\mathrm{out})$), while the subterm at $\pi$ is unchanged.
- If $\xi = q \in V_x$, then $i = m_k(q)$, so by (3) $w_k|_{\pi \cdot q \cdot p_i} = s_i|_{\pi \cdot v_x \cdot p_i} = s_i|_{\pi_i}$, making $\rho_i$ applicable at $\pi \cdot q \cdot p_i$. After firing it, $w_{k+1}|_{\pi \cdot q} = s_{i+1}|_{\pi \cdot v_x} = s_{m_{k+1}(q)}|_{\pi \cdot v_x}$ (as no index in $(i, m_{k+1}(q))$ lies in $A(q)$), while all other regions (outside $\pi$, $\mathrm{Pos}_\Sigma(r)$, and all $q' \neq q$, which are pairwise disjoint from $q$) are unchanged.

It remains to verify convergence to $u$. Let $c'_k = w_k[\bot]_{\pi'_k}$.

**Case 1: $\beta = \omega$.** We show $\liminf_{k \to \omega} c'_k = u$.
- ($u \le_\bot \liminf_{k \to \omega} c'_k$.) Let $y \in \mathrm{Pos}_\bot(u)$ and $g = u(y)$.
  - If $y < \pi$ or $y = \pi \cdot p$ ($p \in \mathrm{Pos}_\Sigma(r)$): no event hits $\le y$, so $c'_k(y) = g$ for all $k < \omega$.
  - If $y \perp \pi$: then $t(y) = u(y) = g$, so there is $M_y \ge N$ with $c_i(y) = g$ for all $i \ge M_y$. Choose $K < \omega$ such that all finitely many $(i, \mathrm{out}) \in M$ with $i < M_y$ have index $< K$. For all $k \ge K$, either $e_k = (i, \mathrm{out})$ with $i \ge M_y$ (so $c'_k(y) = c_i(y) = g$), or $e_k = (i, q)$ (disjoint from $y$, so $c'_k(y) = w_k(y) = s_{m_k(\mathrm{out})}(y) = g$, since $m_k(\mathrm{out}) \ge M_y$).
  - If $y = \pi \cdot q \cdot z$ ($q \in V_x$): put $y' = \pi \cdot v_x \cdot z$. Then $t(y') = \sigma(x)(z) = u(y) = g$, so there is $M_y \ge N$ with $c_i(y') = g$ for all $i \ge M_y$. Choose $K < \omega$ past all finitely many $(i, q) \in M$ with $i < M_y$. For all $k \ge K$, either $e_k = (i, q)$ with $i \ge M_y$ (so $c'_k(y) = c_i(y') = g$), or $e_k$ is disjoint from $\pi \cdot q$ (so $c'_k(y) = w_k(y) = s_{m_k(q)}(y') = g$, since $m_k(q) \ge M_y$).
- ($\liminf_{k \to \omega} c'_k \le_\bot u$.) Let $y$ be any minimal $\bot$-position of $u$. Then $y$ cannot satisfy $y < \pi$ or $y = \pi \cdot p$ ($p \in \mathrm{Pos}_\Sigma(r)$).
  - If $y \perp \pi$: put $y' = y$ and $\xi = \mathrm{out}$. Every strict prefix $p < y'$ lies in $\mathrm{Pos}_\bot(t)$, so choose $M_0 \ge N$ such that $c_i(p) = t(p) \neq \bot$ for all $i \ge M_0$ and all $p < y'$ (ensuring both $y' \in \mathrm{Pos}(s_i)$ and $\pi_i \not< y'$). Hence for $i \ge M_0$, $c_i(y') = \bot$ iff $\pi_i = y'$ or $s_i(y') = \bot$. If $\pi_i = y'$ for infinitely many $i \ge M_0$, all such $i$ lie in $A(\mathrm{out})$, so $(i, \mathrm{out})$ sets $c'_k(y) = \bot$ for infinitely many $k$. Otherwise, there is $M_1 \ge M_0$ with $\pi_i \not\le y'$ for all $i \ge M_1$; since $t(y') = \bot$, we must have $s_i(y') = \bot$ for all $i \ge M_1$, so past the finitely many $(i, \mathrm{out})$ with $i < M_1$, we have $w_k(y) = s_{m_k(\mathrm{out})}(y') = \bot$ and thus $c'_k(y) = \bot$ for all sufficiently large $k$. Either way, $(\liminf_{k \to \omega} c'_k)(y) = \bot$.
  - If $y = \pi \cdot q \cdot z$ ($q \in V_x$): put $y' = \pi \cdot v_x \cdot z$ and $\xi = q$. Every strict prefix $p < y'$ lies in $\mathrm{Pos}_\bot(t)$ (for prefixes $< \pi \cdot v_x$, they lie in $Q$; for prefixes $\pi \cdot v_x \cdot z'$ with $z' < z$, $\pi \cdot q \cdot z' < y$ lies in $\mathrm{Pos}_\bot(u)$). Choose $M_0 \ge N$ such that $c_i(p) = t(p) \neq \bot$ for all $i \ge M_0$ and all $p < y'$ (ensuring both $y' \in \mathrm{Pos}(s_i)$ and $\pi_i \not< y'$). If $\pi_i = y'$ for infinitely many $i \ge M_0$, then $\pi_i = \pi \cdot v_x \cdot z$ puts $i \in A(q)$, so $(i, q)$ sets $c'_k(y) = \bot$ for infinitely many $k$. Otherwise, there is $M_1 \ge M_0$ with $\pi_i \not\le y'$ for all $i \ge M_1$, whence $s_i(y') = \bot$ for all $i \ge M_1$, so $w_k(y) = s_{m_k(q)}(y') = \bot$ and $c'_k(y) = \bot$ for all sufficiently large $k$. Either way, $(\liminf_{k \to \omega} c'_k)(y) = \bot$.

**Case 2: $\beta < \omega$.** At $k = \beta$, $m_\beta(\xi) = \infty$ for every $\xi$, so by (1)–(3) we have $w_\beta(y) = u(y)$ for all $y \in \mathrm{Pos}_\bot(u)$ and for every minimal $\bot$-position $y$ of $u$ (where $y' = y$ or $\pi \cdot v_x \cdot z$ has $t(y') = \bot$), giving $w_\beta = u$.

In both cases, $S' : w \to_p^{\le \omega} u$. $\square$

---

## Lemma 2 ($\omega + \omega$ Compression via Round-by-Round Frontier)

Let $\mathcal{R}$ be a left-linear, left-finite TRS. If $S_1 : s \to_p^{\le \omega} t$ and $S_2 : t \to_p^{\le \omega} u$, then there exists a strongly $p$-convergent reduction $S : s \to_p^{\le \omega} u$.

*Proof.* We construct a sequence of finite reductions $w^{(0)} \to^* w^{(1)} \to^* w^{(2)} \to^* \cdots$ starting from $w^{(0)} = s$, together with finite sets $F_d \subseteq \mathbb{N}^*$ ($d \in \mathbb{N}$) of **pairwise disjoint** positions in $\mathrm{Pos}(w^{(d)}) \cap \mathrm{Pos}(u)$, such that at the start of round $d$:
- For every $p \in F_d$, there are strongly $p$-convergent reductions $S_{1, p} : w^{(d)}|_p \to_p^{\le \omega} t_p$ and $S_{2, p} : t_p \to_p^{\le \omega} u|_p$ for some $t_p$.
- Every position $q \in \mathrm{Pos}(u)$ with $|q| < d$ and $q \notin \bigcup_{p \in F_d} \{p \cdot r : r \in \mathbb{N}^*\}$ satisfies: if $q \in \mathrm{Pos}_\bot(u)$, then $w^{(d)}(q) = u(q)$; if $q$ is a minimal $\bot$-position of $u$, then $w^{(d)}(q) = \bot$.
- Every $p \in F_d$ with $|p| < d$ is a minimal $\bot$-position of $u$ with $w^{(d)}(p) \neq \bot$.
- Every step emitted in round $d$ occurs at a position $\ge p$ for some $p \in F_d$ (hence preserves all non-$\bot$ positions of depth $< d$ and all settled $\bot$-positions).

Initialize $F_0 = \{\varepsilon\}$, $S_{1, \varepsilon} = S_1$, $S_{2, \varepsilon} = S_2$, and $t_\varepsilon = t$.

In **round $d$**, we process each $p \in F_d$ in turn (they are pairwise disjoint, so updates do not interfere) to produce a finite reduction $w^{(d)}|_p \to^* w'_p$ and build $F_{d+1}$:

- **Case A: $u|_p = \bot$.**
  - If $w^{(d)}(p) = \bot$: emit 0 steps and **drop** $p$ from $F_{d+1}$ (by Fact (1), $w(p) = \bot$ forever after).
  - If $w^{(d)}(p) \neq \bot$ and $S_{2, p}$ contains at least one root step: let $m < \omega$ be the **first** root step of $S_{2, p}$, so $S_{2, p}$ decomposes into a finite prefix $t_p \to^m s' \to_\varepsilon t'_p$ followed by $S'_{2, p} : t'_p \to_p^{\le \omega} \bot$. Applying **Lemma 1** $m + 1$ times pushes $t_p \to^m s' \to_\varepsilon t'_p$ back into $S_{1, p}$: pushing the first $m$ steps $t_p \to t_1 \to \dots \to t_m = s'$ one by one yields $w^{(d)}|_p \to^* v_m$ and $R_m : v_m \to_p^{\le \omega} s'$, and then pushing the final root step $s' \to_\varepsilon t'_p$ into $R_m$ yields $v_m \to^{N'} v' \to_\varepsilon w'_p$ and $S'_{1, p} : w'_p \to_p^{\le \omega} t'_p$. Because $\pi = \varepsilon$, the very last emitted step is a root step at $p$, so the emitted finite reduction $w^{(d)}|_p \to^+ w'_p$ has length $\ge 1$. If $w'_p = \bot$ (possible on partial terms via a collapsing step pulling up an existing $\bot$), **drop** $p$ from $F_{d+1}$ (by Fact (1), $w(p) = \bot$ forever after); otherwise keep $p$ in $F_{d+1}$ with $(S'_{1, p}, S'_{2, p})$ and $t'_p$.
  - If $w^{(d)}(p) \neq \bot$ and $S_{2, p}$ contains **no** root step: then $t_p(\varepsilon) = u|_p(\varepsilon) = \bot$, so $t_p = \bot$. Split on the length of $S_{1, p} : w^{(d)}|_p \to_p^{\le \omega} \bot$:
    - If $S_{1, p}$ is **finite** (necessarily length $\ge 1$ since $w^{(d)}(p) \neq \bot$, ending at $\bot$ via a collapsing step pulling up an existing $\bot$): emit **all** of $S_{1, p}$ (reaching $w'_p = \bot$) and **drop** $p$ from $F_{d+1}$ (by Fact (1), $w(p) = \bot$ forever after).
    - If $S_{1, p}$ has **length $\omega$** (open, converging to $\bot$): it must contain infinitely many root steps (if it had a last root step $k < \omega$, then since steps continue past $k$ we have $s_{k+1} \neq \bot$ as $\bot$ has no redexes, so $s_{k+1}(\varepsilon) \neq \bot$ would persist to $\liminf = t_p$, contradicting $t_p = \bot$). Take the finite prefix of $S_{1, p}$ up to and including its **first** root step: $w^{(d)}|_p \to^+ w'_p$ (at least 1 step, last step at the root of $p$, with $w'_p \neq \bot$ since the suffix $S'_{1, p} : w'_p \to_p^\omega \bot$ has length $\omega$), and keep $p$ in $F_{d+1}$ with $(S'_{1, p}, \varepsilon : \bot \to_p^0 \bot)$ and $\bot$.

- **Case B: $u|_p = g(u_0, \dots, u_{a-1})$ with $g \in \Sigma^{(a)}$ (or $u|_p \in \mathcal{V}$).**
  (If $u|_p \in \mathcal{V}$, treat $a = 0$.)
  - If $S_{2, p}$ has at least one root step: by the **no-root-step observation** (Fact (4)), $S_{2, p}$ has a **last** root step $m < \omega$, decomposing into $t_p \to^m s' \to_\varepsilon t'_p$ followed by $S'_{2, p} : t'_p \to_p^{\le \omega} u|_p$ with **no root steps**. Push the finite prefix $t_p \to^m s' \to_\varepsilon t'_p$ back into $S_{1, p}$ by $m + 1$ applications of **Lemma 1**, yielding $w^{(d)}|_p \to^* v$ and $R : v \to_p^{\le \omega} t'_p$.
  - If $S_{2, p}$ has no root steps: put $v = w^{(d)}|_p$, $t'_p = t_p$, $R = S_{1, p}$, and $S'_{2, p} = S_{2, p}$.
  - In either case, $t'_p(\varepsilon) = u|_p(\varepsilon) = g \neq \bot$, so by Fact (4), $R : v \to_p^{\le \omega} t'_p$ has only **finitely many** root steps (possibly zero). Move the finite prefix of $R$ up to and including its last root step onto $w^{(d)}|_p \to^* v$, giving $w^{(d)}|_p \to^* w'_p$ and $R' : w'_p \to_p^{\le \omega} t'_p$ with **no root steps** in either $R'$ or $S'_{2, p}$.
  - Therefore $w'_p = g(v_0, \dots, v_{a-1})$ and $t'_p = g(z_0, \dots, z_{a-1})$. Remove $p$ from $F_{d+1}$, and for each $j < a$, add $p \cdot j$ to $F_{d+1}$ with the restricted reductions $(R'|_j, S'_{2, p}|_j)$ (by Fact (5), each has length $\le \omega$) and intermediate term $z_j$.

Since $F_d$ is finite (each step replaces a position by finitely many children, since every $g \in \Sigma$ has finite arity), round $d$ emits a finite reduction $w^{(d)} \to^* w^{(d+1)}$.

Let $S$ be the concatenation of all rounds $d = 0, 1, 2, \dots$. Its length is $\le \omega$.
- If $S$ emits only **finitely many** steps ending at $w^*$ (either because some $F_d = \emptyset$ or because all rounds from some point emit 0 steps): then for every $d \in \mathbb{N}$, $w^* = w^{(d)}$ (for large $d$) agrees with $u$ on all non-$\bot$ positions of depth $< d$ and has $w^*(q) = \bot$ on all minimal $\bot$-positions of depth $< d$; hence $w^* = u$.
- If $S$ emits **infinitely many** steps (length $\omega$, contexts $c'_k$):
  - For any $q \in \mathrm{Pos}_\bot(u)$: $q$ is processed in Case B during round $|q|$, stabilized to $u(q)$, and never touched at any prefix $\le q$ in any round $> |q|$. Hence $c'_k(q) = u(q)$ for all sufficiently large $k$, so $(\liminf_{k \to \omega} c'_k)(q) = u(q)$.
  - For any minimal $\bot$-position $q$ of $u$: $q$ enters $F_{|q|}$. If $w^{(d)}(q) = \bot$ for some $d \ge |q|$, then $w(q) = \bot$ and $c'_k(q) = \bot$ for all subsequent $k$. Otherwise, $w^{(d)}(q) \neq \bot$ for every $d \ge |q|$, so Case A emits a step **at $q$** during every round $d \ge |q|$, giving $c'_k(q) = \bot$ for infinitely many $k$. In both cases, $(\liminf_{k \to \omega} c'_k)(q) = \bot$.

Therefore $S : s \to_p^{\le \omega} u$. $\square$

---

## Proof of the Main Theorem (Transfinite Induction on $\alpha$)

We prove by transfinite induction on the ordinal $\alpha$ that for all left-linear, left-finite TRSs $\mathcal{R}$ and all $s, t \in \mathcal{T}_\bot^\infty(\Sigma, \mathcal{V})$:
$$s \to_p^\alpha t \implies s \to_p^{\le \omega} t.$$

1. **$\alpha \le \omega$:** Immediate (take the reduction itself).
2. **Successor $\alpha = \beta + 1$ with $\beta \ge \omega$:** Decompose $S$ into $S|_\beta : s \to_p^\beta t_\beta$ (Fact (3)) and a single step $\phi : t_\beta \to t$. By the induction hypothesis on $\beta$, there is $S' : s \to_p^{\le \omega} t_\beta$. By **Lemma 1**, pushing $\phi$ back into $S'$ gives $s \to_p^{\le \omega} t$.
3. **Limit $\alpha > \omega$:** Run the exact same **round-by-round frontier construction** as in Lemma 2, maintaining for each $p \in F_d$ a pair of strongly $p$-convergent reductions
   $$S_{1, p} : w^{(d)}|_p \to_p^{\le \omega} t_p \quad\text{and}\quad S_{2, p} : t_p \to_p^{\beta_p} u|_p \quad\text{with } \beta_p \le \alpha.$$
   Initialize $F_0 = \{\varepsilon\}$, $w^{(0)} = s$, $t_\varepsilon = s$, $S_{1, \varepsilon} = \varepsilon : s \to_p^0 s$, and $S_{2, \varepsilon} = S : s \to_p^\alpha u$.
   In round $d$, process each $p \in F_d$ as in Lemma 2, replacing the finite prefix pushback by:
   - **Case A ($u|_p = \bot$, $w^{(d)}(p) \neq \bot$):**
     - If $S_{2, p}$ has at least one root step, let $\gamma < \beta_p \le \alpha$ be the **first** (least) root step of $S_{2, p}$. Decompose $S_{2, p}$ into $S_{2, p}|_\gamma : t_p \to_p^\gamma s_\gamma$, the root step $\phi_\gamma : s_\gamma \to_\varepsilon t'_p$, and the suffix $S'_{2, p} : t'_p \to_p^{\beta'_p} \bot$ (with $\gamma + 1 + \beta'_p = \beta_p$, so $\beta'_p \le \beta_p \le \alpha$). Since $\gamma < \alpha$, the **induction hypothesis** yields $T : t_p \to_p^{\le \omega} s_\gamma$. By **Lemma 2**, compressing $S_{1, p}$ followed by $T$ yields $U : w^{(d)}|_p \to_p^{\le \omega} s_\gamma$. By **Lemma 1**, pushing $\phi_\gamma : s_\gamma \to_\varepsilon t'_p$ back into $U$ yields a non-empty finite reduction $w^{(d)}|_p \to^+ w'_p$ (ending with a root step at $p$) and $S'_{1, p} : w'_p \to_p^{\le \omega} t'_p$. If $w'_p = \bot$, **drop** $p$ from $F_{d+1}$; otherwise keep $p$ in $F_{d+1}$ with $(S'_{1, p}, S'_{2, p})$ and $t'_p$.
     - If $S_{2, p}$ has no root steps, then $t_p = \bot$. If $S_{1, p} : w^{(d)}|_p \to_p^{\le \omega} \bot$ is **finite**, emit all of $S_{1, p}$ (reaching $w'_p = \bot$) and **drop** $p$ from $F_{d+1}$. Otherwise $S_{1, p}$ has length $\omega$ with infinitely many root steps (as in Lemma 2); take the finite prefix of $S_{1, p}$ up to its first root step (reaching $w'_p \neq \bot$), leaving $S'_{1, p} : w'_p \to_p^\omega \bot$ and $S'_{2, p} = \varepsilon : \bot \to_p^0 \bot$ ($\beta'_p = 0 \le \alpha$), and keep $p$ in $F_{d+1}$.
   - **Case B ($u|_p = g(u_0, \dots, u_{a-1})$ with $g \in \Sigma^{(a)}$, or $u|_p \in \mathcal{V}$ with $a = 0$):**
     - If $S_{2, p}$ has at least one root step, by Fact (4) it has a **last** root step $\gamma < \beta_p \le \alpha$. Decompose $S_{2, p}$ into $S_{2, p}|_\gamma : t_p \to_p^\gamma s_\gamma$, $\phi_\gamma : s_\gamma \to_\varepsilon t'_p$, and $S'_{2, p} : t'_p \to_p^{\beta'_p} u|_p$ (with $\beta'_p \le \beta_p \le \alpha$ and **no root steps**). Since $\gamma < \alpha$, the **induction hypothesis** yields $T : t_p \to_p^{\le \omega} s_\gamma$. By **Lemma 2**, compressing $S_{1, p}$ followed by $T$ yields $U : w^{(d)}|_p \to_p^{\le \omega} s_\gamma$. By **Lemma 1**, pushing $\phi_\gamma$ back into $U$ yields $w^{(d)}|_p \to^* v$ and $R : v \to_p^{\le \omega} t'_p$.
     - If $S_{2, p}$ has no root steps, set $v = w^{(d)}|_p$, $t'_p = t_p$, $R = S_{1, p}$, $S'_{2, p} = S_{2, p}$.
     - Since $t'_p(\varepsilon) = u|_p(\varepsilon) = g \neq \bot$, by Fact (4) $R$ has only finitely many root steps; move the finite prefix of $R$ up to its last root step onto $w^{(d)}|_p \to^* v$, obtaining $w^{(d)}|_p \to^* w'_p$ and $R' : w'_p \to_p^{\le \omega} t'_p$ with no root steps in either $R'$ or $S'_{2, p}$. Pass the restricted pairs $(R'|_j, S'_{2, p}|_j)$ (by Fact (5), lengths $\le \omega$ and $\le \beta'_p \le \alpha$) to children $p \cdot j$ ($j < a$) in $F_{d+1}$.

*(Note on uncountable cofinality: we never select a cofinal sequence in $\alpha$. Case A selects the least root step $\gamma < \beta_p \le \alpha$, and Case B selects the unique greatest root step $\gamma < \beta_p \le \alpha$; both strictly satisfy $\gamma < \alpha$ even when $\mathrm{cf}(\alpha) > \omega$.)*

The exact same convergence argument as in Lemma 2 shows that the concatenated sequence $S$ has length $\le \omega$ and satisfies $S : s \to_p^{\le \omega} u$. $\square$

---

## Immediate Corollaries (Extending Bahr 2014)

1. **Corollary (Corollary 6.17 / `cor:prsMrsEq` for left-linear, left-finite TRSs).** Let $\mathcal{R}$ be a left-linear, left-finite TRS and $s, t \in \mathcal{T}^\infty(\Sigma, \mathcal{V})$ total terms. Then $s \twoheadrightarrow_m t \iff s \twoheadrightarrow_p t$.
   *Proof:* ($\Rightarrow$) holds by Bahr's **Theorem 4.12** (`thr:strongExt`, which holds for all TRSs). ($\Leftarrow$): by the Main Theorem, $s \to_p^{\le \omega} t$. If finite, it is trivially strongly $m$-convergent. If of length $\omega$ with contexts $c_i$, for each depth $d \in \mathbb{N}$ there are only finitely many positions of depth $\le d$ in the total term $t$, and all lie in $\mathrm{Pos}_\bot(t)$. Hence there exists $N_d < \omega$ such that $c_i$ agrees with $t$ on all positions of depth $\le d$ for all $i \ge N_d$. This forces $|\pi_i| > d$ and $\mathbf{d}(t_i, t) < 2^{-d}$ for all $i \ge N_d$, so $s \to_m^\omega t$. $\square$

2. **Corollary (Proposition 6.8 / `prop:comprPerpRed` for left-linear, left-finite TRSs).** Let $\mathcal{R}$ be a left-linear, left-finite TRS and $s \in \mathcal{T}_\bot^\infty(\Sigma, \mathcal{V})$. If there is a destructive reduction starting at $s$ (matching Bahr's Definition 6.1 / Fact 6.2, pp. 42–43: an **open** strongly $p$-convergent reduction $S : s \to_p^\lambda \bot$, where $\lambda$ is a limit ordinal and $\varepsilon$ is volatile in $S$), then there is a destructive reduction of length $\omega$ starting at $s$.
   *Proof:* Introduce a fresh constant $c_\bot \notin \Sigma$, let $\mathcal{R}' = (\Sigma \uplus \{c_\bot\}, R)$ (still left-linear and left-finite, with countable signature of finite arities), and let $s^* \in \mathcal{T}^\infty(\Sigma \uplus \{c_\bot\}, \mathcal{V})$ be the **total** term obtained by replacing every occurrence of $\bot$ in $s$ by $c_\bot$. Replaying the exact same sequence of steps $(\pi_\iota, \rho_\iota)_{\iota < \lambda}$ from $s^*$ yields a strongly $p$-convergent reduction $S^* : s^* \to_p^\lambda \bot$ in $\mathcal{R}'$: by transfinite induction on $\iota < \lambda$, $t_\iota \le_\bot t^*_\iota$ and $t_\iota, t^*_\iota$ agree on all non-$\bot$ positions (preserving every left-linear redex match $\rho_\iota$ at $\pi_\iota$ at successor steps, and preserving $\liminf$ on all non-$\bot$ positions at limit steps); and since $\varepsilon$ is volatile in $S$ (cofinally many steps have $\pi_\iota = \varepsilon$), we have $(\liminf_{\iota \to \lambda} c^*_\iota)(\varepsilon) = \bot$, hence $\liminf_{\iota \to \lambda} c^*_\iota = \bot$. By the Main Theorem applied to $\mathcal{R}'$, there exists $T^* : s^* \to_p^{\le \omega} \bot$ in $\mathcal{R}'$. Because $s^*$ is **total** in $\Sigma \uplus \{c_\bot\}$ and no rule of $R$ contains $\bot$, Fact (2) rules out finite length; hence $T^* : s^* \to_p^\omega \bot$ has length $\omega$ and satisfies $\liminf_{k \to \omega} c^*_k = \bot$ (infinitely many root steps). Finally, apply the term homomorphism $h : c_\bot \mapsto \bot$ (fixing all symbols in $\Sigma \cup \mathcal{V}$ and $\bot$) to every term in $T^*$. Because $c_\bot$ appears in no rule of $R$ and every rule is left-linear with $l(\varepsilon) \in \Sigma$, each step $t^*_k \to_{\pi_k, \rho_k} t^*_{k+1}$ projects to a valid step $h(t^*_k) \to_{\pi_k, \rho_k} h(t^*_{k+1})$ in $\mathcal{R}$ at the exact same position $\pi_k$. Thus $T : s \to_p^\omega \bot$ is an open strongly $p$-convergent reduction of length $\omega$ in $\mathcal{R}$ with infinitely many root steps, i.e., a destructive reduction of length $\omega$ starting at $s$. $\square$

## Remark on Why Both Hypotheses Remain Essential
- **Left-linearity** fails Lemma 1 because $s_N$ agreeing with $t$ on $\mathrm{Pos}_\Sigma(l)$ does not force equal substitutions at repeated variables (Bahr's example `f(x,x)->c, a->g(a), b->g(b)`).
- **Left-finiteness** fails Lemma 1 because $Q$ is infinite, so no finite $N < \omega$ stabilizes all of $\mathrm{Pos}_\Sigma(l)$ (Bahr's example `a->f(a), f^ω->b`).
