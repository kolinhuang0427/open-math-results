# Disproof of Simonsen's Conjecture 5.1 on Weak-Convergence Confluence

## Statement of the Problem

In *Weak Convergence and Uniform Normalization in Infinitary Rewriting* (*RTA 2010*, *LIPIcs* **6**:311–324, 2010, Section 5, p. 323), Jakob Grue Simonsen posed:

> **Conjecture 5.1.** Let $R$ be an orthogonal iTRS such that (i) $R$ has a finite set of rules, and (ii) $R$ is almost non-collapsing (that is, $R$ has at most one collapsing rule $l \to x$ and the only variable occurring in $l$ is $x$). Then $\mathrm{CR}^\infty_w(R)$.

We follow Definitions 2.1–2.6 of the paper verbatim:

- For a first-order signature $\Sigma$ and a denumerably infinite set of variables $V$, $\mathrm{Ter}(\Sigma, V)$ is the set of finite terms. Positions are finite strings over $\mathbb{Z}_{>0}$, with empty string $\epsilon$ and length $|p|$; $s|_p$ denotes the subterm of $s$ at position $p$.
- The term metric $d$ on $\mathrm{Ter}(\Sigma, V)$ is given by $d(s, t) = 0$ if $s = t$, and $d(s, t) = 2^{-k}$ if $s \neq t$, where $k$ is the length of a shortest position at which $s$ and $t$ differ. The set $\mathrm{Ter}^\infty(\Sigma, V)$ of finite and infinite terms is the metric completion of $(\mathrm{Ter}(\Sigma, V), d)$.
- An *infinitary term rewriting system (iTRS)* $R$ over $\mathrm{Ter}^\infty(\Sigma, V)$ is a set of rules $l \to r$ with $l \in \mathrm{Ter}(\Sigma, V) \setminus V$, $r \in \mathrm{Ter}^\infty(\Sigma, V)$, and every variable in $r$ occurring in $l$. A rule $l \to r$ is *collapsing* if $r \in V$.
- An iTRS $R$ is *orthogonal* if it is left-linear and non-overlapping: whenever $\sigma(l_1) = C[\theta(l_2)]$ for a one-hole context $C[\,]$ with hole at position $p$ and substitutions $\sigma, \theta$, either a variable of $l_1$ occurs at a prefix of $p$, or $p = \epsilon$ and $l_1 \to r_1 = l_2 \to r_2$.
- A transfinite reduction $(s_\beta, p_\beta, (l \to r)_\beta)_{\beta < \alpha}$ ($\alpha > 0$) is *weakly continuous* if for every limit ordinal $\gamma < \alpha$, $\lim_{\beta \to \gamma} d(s_\beta, s_\gamma) = 0$; it is *weakly convergent* if it is weakly continuous and closed ($\alpha = \alpha' + 1$), written $s \twoheadrightarrow_w t$ where $s = s_0$ and $t = s_{\alpha'}$. It is *strongly convergent* ($s \twoheadrightarrow_s t$) if in addition the contracted redex depths $|p_\beta|$ tend to $\infty$ as $\beta \to \gamma$ for every limit ordinal $\gamma < \alpha$.
- $\mathrm{CR}^\infty_w(R)$ asserts that for all $s, t_1, t_2 \in \mathrm{Ter}^\infty(\Sigma, V)$, if $s \twoheadrightarrow_w t_1$ and $s \twoheadrightarrow_w t_2$, then there exists $u \in \mathrm{Ter}^\infty(\Sigma, V)$ such that $t_1 \twoheadrightarrow_w u$ and $t_2 \twoheadrightarrow_w u$.

---

## Main Result

**Theorem.** *Conjecture 5.1 is **false**. There exists a $3$-rule orthogonal, right-linear, non-collapsing, finite-RHS iTRS $R_3$ over a finite signature $\Sigma_3$ that fails $\mathrm{CR}^\infty_w(R_3)$ (with both diverging reductions of length $\omega$, one weakly convergent and one strongly convergent). Moreover, adding a single non-collapsing finite-RHS rule yields a $4$-rule orthogonal, non-collapsing iTRS $R_4$ in which $\mathrm{CR}^\infty_w(R_4)$ already fails starting from a **finite ground term** $s_{\mathrm{fin}} \in \mathrm{Ter}(\Sigma_4, \emptyset)$ (again with both diverging reductions of length $\omega$).*

Because both $R_3$ and $R_4$ have **zero** collapsing rules (hence no hypercollapsing subterms at all), the equivalence $\sim_h$ modulo identification of hypercollapsing subterms is equality, so $R_3$ and $R_4$ also fail $\mathrm{CR}^\infty_w(R)/{\sim_h}$.

---

## Proof via the $3$-Rule Counterexample $R_3$

### 1. Definition of $R_3$ and Verification of Hypotheses

Let $\Sigma_3 = \{f/1, g/2, h/1, c/1, d/0, e/0\}$ and let $R_3$ consist of the three finite rules:
$$r_1 : f(g(x, y)) \to f(y), \qquad r_2 : h(c(x)) \to h(x), \qquad r_3 : h(d) \to e.$$

We verify every hypothesis of Conjecture 5.1:

1. **Valid iTRS (Definition 2.2) with finite rule set:** $|R_3| = 3 < \infty$. Every left-hand side $l_i$ is in $\mathrm{Ter}(\Sigma_3, V) \setminus V$, every right-hand side $r_i$ is finite (hence in $\mathrm{Ter}^\infty(\Sigma_3, V)$), and $\mathrm{Var}(r_1) = \{y\} \subseteq \{x, y\} = \mathrm{Var}(l_1)$, $\mathrm{Var}(r_2) = \{x\} \subseteq \{x\} = \mathrm{Var}(l_2)$, $\mathrm{Var}(r_3) = \emptyset \subseteq \emptyset = \mathrm{Var}(l_3)$. Moreover, every rule is right-linear.
2. **Almost non-collapsing (in fact strictly non-collapsing):** None of $f(y)$, $h(x)$, $e$ lies in $V$, so $R_3$ has $0$ collapsing rules.
3. **Orthogonality (Definition 2.4):**
   - *Left-linearity:* $x$ and $y$ each occur once in $l_1 = f(g(x, y))$; $x$ occurs once in $l_2 = h(c(x))$; no variables occur in $l_3 = h(d)$.
   - *Non-overlapping:* The non-variable positions and their root symbols in each $l_i$ are:
     - $l_1$: $\epsilon \mapsto f$, $1 \mapsto g$;
     - $l_2$: $\epsilon \mapsto h$, $1 \mapsto c$;
     - $l_3$: $\epsilon \mapsto h$, $1 \mapsto d$.
     The root symbols of $l_1, l_2, l_3$ are in $\{f, h\}$, which is disjoint from $\{g, c, d\}$, so no rule's LHS can unify with a strict non-variable subterm of any rule's LHS. At position $p = \epsilon$, $l_1$ has root $f \neq h = \mathrm{root}(l_2) = \mathrm{root}(l_3)$, while $l_2 = h(c(x))$ and $l_3 = h(d)$ disagree at position $1$ ($c \neq d$). Hence no two distinct rules overlap at any non-variable position, and no rule overlaps itself at any non-empty non-variable position. Thus $R_3$ is orthogonal.

### 2. Construction of the Infinite Terms $T_n$, $U$, and $E$

For integers $n, m \ge 0$, define finite ground terms $T_{n, m}, W_m, E_m \in \mathrm{Ter}(\Sigma_3, \emptyset)$ inductively by:
- $T_{n, 0} = d$ and $T_{n, m+1} = g(h(c^n(d)), T_{n+1, m})$;
- $W_0 = d$ and $W_m = \underbrace{g(h(c^m(d)), \dots, g(h(c^m(d)),}_{m \text{ copies}} d)\cdots)$ for $m \ge 1$;
- $E_0 = d$ and $E_{m+1} = g(e, E_m)$.

We check that each sequence is Cauchy in $(\mathrm{Ter}(\Sigma_3, V), d)$:
- For any $n \ge 0$ and $m_2 > m_1 \ge 0$, $T_{n, m_1}$ and $T_{n, m_2}$ agree at all positions except those with prefix $2^{m_1}$, so their shortest differing position is $2^{m_1}$ of length $m_1$, giving $d(T_{n, m_1}, T_{n, m_2}) = 2^{-m_1}$. Hence $(T_{n, m})_{m \ge 0}$ converges to a unique term $T_n \in \mathrm{Ter}^\infty(\Sigma_3, \emptyset)$. Since $T_{n, m+1} = g(h(c^n(d)), T_{n+1, m})$ and constructor application is continuous, $T_n = g(h(c^n(d)), T_{n+1})$ for all $n \ge 0$.
- For any $m_2 > m_1 \ge 0$, $W_{m_1}$ and $W_{m_2}$ agree at $2^j$ ($0 \le j < m_1$), differ at $2^{m_1}$ (depth $m_1$, symbols $d \neq g$), and inside $2^j \cdot 1$ ($0 \le j < m_1$) agree up to $2^j \cdot 1 \cdot 1^{m_1}$ and first differ at $2^j \cdot 1 \cdot 1^{m_1 + 1}$ (depth $j + m_1 + 2 > m_1$). Thus $d(W_{m_1}, W_{m_2}) = 2^{-m_1}$, so $(W_m)_{m \ge 0}$ converges to a unique term $U \in \mathrm{Ter}^\infty(\Sigma_3, \emptyset)$. Likewise $d(c^{m_1}(d), c^{m_2}(d)) = 2^{-m_1}$ yields a unique limit $c^\omega = \lim_{m \to \infty} c^m(d)$ with $c^\omega = c(c^\omega)$. Since $g(h(c^m(d)), W_m)$ and $W_{m+1}$ agree at all positions except $2^j \cdot 1 \cdot 1^{m+1}$ ($0 \le j \le m$, minimal length $m + 2$), we have $d(g(h(c^m(d)), W_m), W_{m+1}) = 2^{-(m+2)} \to 0$, so continuity of $g$ and $h$ yields $U = \lim_{m \to \infty} W_{m+1} = \lim_{m \to \infty} g(h(c^m(d)), W_m) = g(h(c^\omega), U)$.
- For $m_2 > m_1 \ge 0$, $E_{m_1}$ and $E_{m_2}$ first differ at $2^{m_1}$, so $d(E_{m_1}, E_{m_2}) = 2^{-m_1}$, and $(E_m)_{m \ge 0}$ converges to a unique term $E \in \mathrm{Ter}^\infty(\Sigma_3, \emptyset)$ satisfying $E = g(e, E)$.

Set the starting term and the two target terms to be:
$$s = f(T_0), \qquad t_1 = f(U), \qquad t_2 = f(E).$$

Explicitly, the positions and symbol labels of $f(T_n)$, $t_1$, and $t_2$ are:
- In $f(T_n)$: $\epsilon \mapsto f$; $1 \cdot 2^k \mapsto g$ ($k \ge 0$); $1 \cdot 2^k \cdot 1 \mapsto h$ ($k \ge 0$); $1 \cdot 2^k \cdot 1 \cdot 1^j \mapsto c$ ($k \ge 0$, $1 \le j \le n + k$); and $1 \cdot 2^k \cdot 1 \cdot 1^{n+k+1} \mapsto d$ ($k \ge 0$).
- In $t_1 = f(U)$: $\epsilon \mapsto f$; $1 \cdot 2^k \mapsto g$ ($k \ge 0$); $1 \cdot 2^k \cdot 1 \mapsto h$ ($k \ge 0$); and $1 \cdot 2^k \cdot 1 \cdot 1^j \mapsto c$ ($k \ge 0$, $j \ge 1$).
- In $t_2 = f(E)$: $\epsilon \mapsto f$; $1 \cdot 2^k \mapsto g$ ($k \ge 0$); and $1 \cdot 2^k \cdot 1 \mapsto e$ ($k \ge 0$).

### 3. Weakly Convergent Reduction $s \twoheadrightarrow_w t_1$ (Length $\omega$)

For every $n < \omega$, let $s_n = f(T_n)$, and set $s_\omega = t_1 = f(U)$. Since $T_n = g(h(c^n(d)), T_{n+1})$, applying rule $r_1 : f(g(x, y)) \to f(y)$ at position $p_n = \epsilon$ with substitution $\theta_n = \{x \mapsto h(c^n(d)),\, y \mapsto T_{n+1}\}$ gives the rewrite step
$$s_n = f(g(h(c^n(d)), T_{n+1})) \;\xrightarrow{\;r_1,\, \epsilon\;}\; f(T_{n+1}) = s_{n+1}.$$

Comparing the position tables of $s_n$ and $t_1$: they agree at $\epsilon$, at all $1 \cdot 2^k$, at all $1 \cdot 2^k \cdot 1$, and at all $1 \cdot 2^k \cdot 1 \cdot 1^j$ with $1 \le j \le n + k$. The minimal positions at which $s_n$ and $t_1$ differ are precisely
$$q_{n, k} = 1 \cdot 2^k \cdot 1 \cdot 1^{n+k+1} \qquad (k \ge 0),$$
where $s_n$ has symbol $d$ and $t_1$ has symbol $c$. The length of $q_{n, k}$ is
$$|q_{n, k}| = 1 + k + 1 + (n + k + 1) = n + 2k + 3.$$
The minimum over all $k \ge 0$ is attained uniquely at $k = 0$ with $|q_{n, 0}| = n + 3$. Therefore,
$$d(s_n, t_1) = 2^{-(n+3)} \xrightarrow{\;n \to \infty\;} 0.$$
The only limit ordinal less than $\omega + 1$ is $\omega$, so $(s_\beta)_{\beta < \omega + 1}$ is a closed, weakly continuous reduction of length $\omega$ witnessing $s \twoheadrightarrow_w t_1$.

### 4. Strongly (Hence Weakly) Convergent Reduction $s \twoheadrightarrow_s t_2$ (Length $\omega$)

For each $k \ge 0$, let $N_k = \sum_{j=0}^{k-1} (j + 1) = \frac{k(k+1)}{2}$, so $N_0 = 0$ and $N_{k+1} = N_k + k + 1$. Define one-hole contexts $C_k[\,]$ inductively by $C_0[\,] = f(\square)$ and $C_{k+1}[\,] = C_k[g(e, \square)]$, so the hole of $C_k[\,]$ is at position $1 \cdot 2^k$. We define $(u_m)_{m < \omega + 1}$ with $u_0 = C_0[T_0] = s$ and $u_\omega = t_2 = f(E)$ as follows. For each stage $k \ge 0$, starting from $u_{N_k} = C_k[T_k] = C_k[g(h(c^k(d)), T_{k+1})]$, set $u_{N_k + r} = C_k[g(h(c^{k-r}(d)), T_{k+1})]$ for $0 \le r \le k$; the $k + 1$ steps at indices $m = N_k + r$ ($0 \le r \le k$) all occur at position $p_m = 1 \cdot 2^k \cdot 1$ (depth $|p_m| = k + 2$):
- For $0 \le r < k$: $u_{N_k + r}|_{1 \cdot 2^k \cdot 1} = h(c^{k-r}(d)) = h(c(c^{k-r-1}(d)))$, and contracting $r_2 : h(c(x)) \to h(x)$ at $1 \cdot 2^k \cdot 1$ yields $u_{N_k + r + 1}$.
- For $r = k$: $u_{N_k + k}|_{1 \cdot 2^k \cdot 1} = h(d)$, and contracting $r_3 : h(d) \to e$ at $1 \cdot 2^k \cdot 1$ yields $C_k[g(e, T_{k+1})] = C_{k+1}[T_{k+1}] = u_{N_{k+1}}$.

For every $m \in [N_k, N_{k+1})$:
- All positions $1 \cdot 2^j \cdot 1$ with $0 \le j < k$ already carry $e$ in both $u_m$ and $t_2$.
- At position $1 \cdot 2^k \cdot 1$ (length $k + 2$), $u_m$ has root symbol $h$ whereas $t_2$ has symbol $e$.
- Every other differing position lies inside $1 \cdot 2^j \cdot 1$ for some $j > k$, hence has length $\ge j + 2 \ge k + 3 > k + 2$.

Therefore, for every $m \in [N_k, N_{k+1})$, both $d(u_m, t_2) = 2^{-(k+2)}$ and $|p_m| = k + 2$. As $m \to \infty$, $k \to \infty$, so $d(u_m, t_2) \to 0$ and $|p_m| \to \infty$. Thus $(u_m)_{m < \omega + 1}$ is strongly convergent (hence weakly convergent) of length $\omega$, witnessing $s \twoheadrightarrow_s t_2$ and $s \twoheadrightarrow_w t_2$.

### 5. Non-Joinability of $t_1$ and $t_2$

**Lemma 1.** *For every $t' \in \mathrm{Ter}^\infty(\Sigma_3, V)$: (a) if $t_1 \to_{R_3} t'$, then $t' = t_1$; (b) if $t_2 \to_{R_3} t'$, then $t' = t_2$.*

*Proof.*
(a) Inspect every position $p$ of $t_1 = f(U)$:
- $p = \epsilon$: $t_1|_\epsilon = f(g(h(c^\omega), U))$. Root $f$ excludes $r_2, r_3$; applying $r_1 : f(g(x, y)) \to f(y)$ yields $f(U) = t_1$.
- $p = 1 \cdot 2^k$ ($k \ge 0$): root symbol is $g \notin \{f, h\}$, so no rule applies.
- $p = 1 \cdot 2^k \cdot 1$ ($k \ge 0$): $t_1|_p = h(c^\omega) = h(c(c^\omega))$. Root $h$ excludes $r_1$; child symbol $c \neq d$ excludes $r_3$; applying $r_2 : h(c(x)) \to h(x)$ replaces $t_1|_p$ by $h(c^\omega) = t_1|_p$, leaving $t' = t_1$.
- $p = 1 \cdot 2^k \cdot 1 \cdot 1^j$ ($k \ge 0, j \ge 1$): root symbol is $c \notin \{f, h\}$, so no rule applies.

(b) Inspect every position $p$ of $t_2 = f(E)$:
- $p = \epsilon$: $t_2|_\epsilon = f(g(e, E))$. Root $f$ excludes $r_2, r_3$; applying $r_1$ yields $f(E) = t_2$.
- $p = 1 \cdot 2^k$ ($k \ge 0$): root symbol is $g \notin \{f, h\}$, so no rule applies.
- $p = 1 \cdot 2^k \cdot 1$ ($k \ge 0$): root symbol is $e \notin \{f, h\}$, so no rule applies. $\square$

**Lemma 2.** *For every $t \in \{t_1, t_2\}$ and every $u \in \mathrm{Ter}^\infty(\Sigma_3, V)$, if $t \twoheadrightarrow_w u$, then $u = t$.*

*Proof.* Let $(z_\beta)_{\beta < \alpha + 1}$ be any weakly convergent reduction in $R_3$ with $z_0 = t$. We prove $z_\beta = t$ for all $\beta \le \alpha$ by transfinite induction on $\beta$:
- Base case $\beta = 0$: $z_0 = t$.
- Successor case $\beta = \delta + 1$: by the induction hypothesis $z_\delta = t$, and since $z_\delta \to_{R_3} z_{\delta + 1}$, Lemma 1 gives $z_{\delta + 1} = t$.
- Limit case $\beta = \gamma$ (a limit ordinal): by the induction hypothesis $z_\delta = t$ for all $\delta < \gamma$. By weak continuity at $\gamma$, $\lim_{\delta \to \gamma} d(z_\delta, z_\gamma) = 0$; since $d(z_\delta, z_\gamma) = d(t, z_\gamma)$ is constant for all $\delta < \gamma$, we must have $d(t, z_\gamma) = 0$, hence $z_\gamma = t$.

In particular, $u = z_\alpha = t$. $\square$

Finally, $t_1 \neq t_2$: at position $p = 1 \cdot 1$ (length $2$), $t_1|_{1 \cdot 1} = h(c^\omega)$ has root symbol $h$, while $t_2|_{1 \cdot 1} = e$ has symbol $e \neq h$, so $d(t_1, t_2) = 2^{-2}$. By Lemma 2, there is no $u \in \mathrm{Ter}^\infty(\Sigma_3, V)$ with $t_1 \twoheadrightarrow_w u$ and $t_2 \twoheadrightarrow_w u$. Therefore $\mathrm{CR}^\infty_w(R_3)$ fails. $\square$

---

## Strengthening to a Finite Ground Starting Term ($R_4$)

If one additionally demands that the peak originate from a **finite ground term**, extend $\Sigma_3$ by a fresh unary symbol $G/1$ to $\Sigma_4 = \Sigma_3 \cup \{G/1\}$ and extend $R_3$ by a single finite non-collapsing rule:
$$R_4 = R_3 \cup \{\, r_4 : G(x) \to g(h(x), G(c(x))) \,\}.$$

1. **Hypotheses:** $|R_4| = 4 < \infty$, $r_4$ is left-linear and non-collapsing ($g(h(x), G(c(x))) \notin V$), and $G$ does not appear in any rule of $R_3$ while none of $f, h$ appears in $l_4 = G(x)$, so $R_4$ is orthogonal and non-collapsing.
2. **Starting term:** $s_{\mathrm{fin}} = f(G(d)) \in \mathrm{Ter}(\Sigma_4, \emptyset)$ is a finite ground term.
3. **Length-$\omega$ weakly convergent reduction $f(G(d)) \twoheadrightarrow_w t_1$:** For each $k \ge 0$, define the finite ground term
   $$w_k = f\bigl(g(h(c^k(d)),\, g(h(c^{k+1}(d)),\, \dots,\, g(h(c^{2k-1}(d)),\, G(c^{2k}(d)))\cdots))\bigr)$$
   (with $k$ nested occurrences of $g$, so $w_0 = f(G(d))$ and $G$ sits at position $1 \cdot 2^k$ of length $k + 1$). Starting from $w_k$, perform three steps:
   - $v_{3k} = w_k \xrightarrow{r_4,\, 1 \cdot 2^k} v_{3k+1}$ (unfolds $G(c^{2k}(d))$, moving $G$ to $1 \cdot 2^{k+1}$ of length $k + 2$);
   - $v_{3k+1} \xrightarrow{r_4,\, 1 \cdot 2^{k+1}} v_{3k+2}$ (unfolds $G(c^{2k+1}(d))$, moving $G$ to $1 \cdot 2^{k+2}$ of length $k + 3$);
   - $v_{3k+2} \xrightarrow{r_1,\, \epsilon} v_{3k+3} = w_{k+1}$ (drops the outermost $g(h(c^k(d)), \cdot)$, leaving $k + 1$ copies of $g$ starting at $h(c^{k+1}(d))$ with $G(c^{2k+2}(d))$ at $1 \cdot 2^{k+1}$).

   For every $k \ge 0$ and $j \in \{0, 1, 2\}$, $v_{3k+j}$ has $k + j$ nested copies of $g$, with $G$ at position $1 \cdot 2^{k+j}$ (length $k + j + 1$, where $t_1$ has $g$) and left children $h(c^{k+i}(d))$ at $1 \cdot 2^i \cdot 1$ ($0 \le i < k + j$), whose shortest difference from $h(c^\omega)$ in $t_1$ is at length $k + 2i + 3 \ge k + 3 \ge k + j + 1$. Thus the shortest differing position between $v_{3k+j}$ and $t_1$ has length $k + j + 1$, giving
   $$d(v_{3k+j}, t_1) = 2^{-(k + j + 1)} \xrightarrow{\;k \to \infty\;} 0.$$
   Setting $v_\omega = t_1$ yields a weakly convergent reduction $f(G(d)) \twoheadrightarrow_w t_1$ of length $\omega$. (Alternatively, $f(G(d)) \twoheadrightarrow_s^\omega f(T_0) \twoheadrightarrow_w^\omega t_1$ gives a reduction of length $\omega + \omega$.)
4. **Length-$\omega$ strongly convergent reduction $f(G(d)) \twoheadrightarrow_s t_2$:** For each stage $k = 0, 1, 2, \dots$, starting from $f(g(e, \dots, g(e, G(c^k(d)))\cdots))$ ($k$ copies of $g(e, \cdot)$):
   - contract $r_4$ once at position $1 \cdot 2^k$ (depth $k + 1$) to expose $g(h(c^k(d)), G(c^{k+1}(d)))$;
   - contract $r_2$ exactly $k$ times and $r_3$ once at position $1 \cdot 2^k \cdot 1$ (depth $k + 2$) to reduce $h(c^k(d)) \to^{k+1} e$.

   During stage $k$, every contracted redex has depth $\ge k + 1$, and a shortest differing position from $t_2 = f(E)$ has length $k + 1$ before the $r_4$-step (at $1 \cdot 2^k$) and length $k + 2$ during the $r_2, r_3$-steps (at $1 \cdot 2^k \cdot 1$ and $1 \cdot 2^{k+1}$). Thus $d(\cdot, t_2) \le 2^{-(k+1)} \to 0$ and redex depth $\ge k + 1 \to \infty$, giving $f(G(d)) \twoheadrightarrow_s t_2$ of length $\omega$.
5. **Non-joinability in $R_4$:** Neither $t_1 = f(U)$ nor $t_2 = f(E)$ contains the symbol $G$, so $r_4$ cannot apply at any position of $t_1$ or $t_2$. Hence Lemmas 1 and 2 hold verbatim for $R_4$, so $t_1$ and $t_2$ have no common weakly convergent reduct in $R_4$. $\square$

---

## Scope and Non-Claims

- This proof strictly refutes **Conjecture 5.1** of Simonsen (*RTA 2010*, *LIPIcs* **6**:311–324, p. 323), both as stated ($\mathrm{CR}^\infty_w(R)$ for finite orthogonal almost non-collapsing iTRSs) and modulo $\sim_h$ (since $R_3$ and $R_4$ are non-collapsing, hence have no hypercollapsing subterms).
- **Conjecture 5.2** on the same page ($\mathrm{CR}^\infty_w(R)/{\sim_c}$ for finite non-collapsing iTRSs modulo identification of cyclic subterms) is **not** part of this problem and is **not** refuted by $R_3$ or $R_4$: indeed, both $t_1 = f(U)$ and $t_2 = f(E)$ admit $1$-cycles ($t_1 \to t_1$ and $t_2 \to t_2$), so $t_1 \sim_c t_2$.
- Both $R_3$ and $R_4$ are consistent with all theorems in Simonsen (*RTA 2010*): in particular, $R_3$ and $R_4$ admit $1$-cycles (so Corollary 4.2 does not apply), and neither $t_1$ nor $t_2$ is a normal form (consistent with Proposition 2.13 and unique normal forms for finite orthogonal iTRSs).
