# Complete Proof of Conjecture 15 in Klein–Zimmermann (*CSL 2015*, *LIPIcs* 41:519–533)

## Notation and Definitions (*CSL 2015* VoR §§2–5, §7, pp. 521–532)

Let $\Sigma_I, \Sigma_O$ be non-empty finite alphabets, $\square \notin \Sigma_O$ a fresh skip symbol (denoted $\triangleright$ in the *CSL 2015* VoR §3, p. 523, and $\triangleleft$ in `arXiv:1504.02627v1`), $\Sigma_O^\square = \Sigma_O \cup \{\square\}$, and $h : (\Sigma_O^\square)^* \cup (\Sigma_O^\square)^\omega \to \Sigma_O^* \cup \Sigma_O^\omega$ the morphism erasing $\square$ ($h(\square) = \epsilon$, $h(b) = b$ for $b \in \Sigma_O$). For a finite or infinite word $w$, we write $w(k)$ for its $k$-th letter ($0$-indexed) and $w[0..k-1]$ for its prefix of length $k$ (so $w[0..-1] = \epsilon$). We write $x' \sqsubset x$ for proper prefix.

For an arbitrary language $L \subseteq (\Sigma_I \times \Sigma_O)^\omega$:
$$\mathrm{skip}(L) = \left\{ \binom{\alpha}{\beta'} \in (\Sigma_I \times \Sigma_O^\square)^\omega \;\middle|\; h(\beta') \in \Sigma_O^\omega \text{ and } \binom{\alpha}{h(\beta')} \in L \right\}.$$
(If $h(\beta')$ is finite, i.e., Player $O$ plays $\square$ all but finitely often, then $\binom{\alpha}{\beta'} \notin \mathrm{skip}(L)$ and Player $I$ wins.)

In the delay-free game $\Gamma(\mathrm{skip}(L))$:
- A strategy for Player $I$ is a mapping $\tau : (\Sigma_O^\square)^* \to \Sigma_I$.
- A play $\binom{\alpha}{\beta'} \in (\Sigma_I \times \Sigma_O^\square)^\omega$ is consistent with $\tau$ iff $\alpha(k) = \tau(\beta'[0..k-1])$ for every $k \in \mathbb{N}$.
- $\tau$ is winning for Player $I$ iff every play consistent with $\tau$ lies outside $\mathrm{skip}(L)$.
- Given a strategy $\sigma : (\Sigma_O^\square)^* \to \Sigma_I$, the equivalence relation $\approx_\sigma$ on $(\Sigma_O^\square)^*$ is defined by $x_0 \approx_\sigma x_1$ iff $|x_0| = |x_1|$, $h(x_0) = h(x_1)$, and $\sigma(x_0') = \sigma(x_1')$ for all proper prefixes $x_0' \sqsubset x_0$ and $x_1' \sqsubset x_1$ with $|x_0'| = |x_1'|$.
- $\sigma$ is **i.o.-uniform** iff $\sigma(x_0) = \sigma(x_1)$ for all $x_0 \approx_\sigma x_1$.

For any word $y \in (\Sigma_O^\square)^* \cup (\Sigma_O^\square)^\omega$ with $m = |h(y)| \in \mathbb{N}$ non-skip symbols, let
$$P(y) = (p_0(y), p_1(y), \dots, p_{m-1}(y)) \in \mathbb{N}^m$$
be the strictly increasing tuple of indices where $y$ carries a non-skip letter (so $0 \le p_0(y) < p_1(y) < \dots < p_{m-1}(y)$, and if $y$ is finite then $p_{m-1}(y) < |y|$; for $m = 0$, $P(y) = ()$ is the unique empty tuple). Observe that any finite word $y \in (\Sigma_O^\square)^n$ is **uniquely determined** by the triple $(n, h(y), P(y))$: for $0 \le i < n$, $y(i) = h(y)(r)$ if $i = p_r(y)$ for some (unique) $r < |h(y)|$, and $y(i) = \square$ otherwise.

We write $\le_{\mathrm{lex}}$ for standard lexicographic order on $\mathbb{N}^m$: $(a_0, \dots, a_{m-1}) <_{\mathrm{lex}} (b_0, \dots, b_{m-1})$ iff there exists $j < m$ such that $a_r = b_r$ for all $r < j$ and $a_j < b_j$. (For $m = 0$, $() \le_{\mathrm{lex}} ()$.)

---

## Theorem 1 (Proof of Conjecture 15, §7 p. 532, for Arbitrary $L$)

Let $\Sigma_I, \Sigma_O$ be non-empty finite alphabets and let $L \subseteq (\Sigma_I \times \Sigma_O)^\omega$ be **arbitrary** (no Borel or regularity assumption). If Player $I$ wins $\Gamma(\mathrm{skip}(L))$, then Player $I$ has an i.o.-uniform winning strategy for $\Gamma(\mathrm{skip}(L))$.

### Proof

Fix a winning strategy $\tau : (\Sigma_O^\square)^* \to \Sigma_I$ for Player $I$ in $\Gamma(\mathrm{skip}(L))$, and fix an arbitrary letter $a_0 \in \Sigma_I$.

For every pair $(u, v) \in \Sigma_I^* \times \Sigma_O^*$ with $|u| \ge |v|$, define the set of $\tau$-consistent Player-$O$ histories matching $(u, v)$:
$$S(u, v) = \bigl\{ y \in (\Sigma_O^\square)^{|u|} \;\big|\; h(y) = v \text{ and } \tau(y[0..k-1]) = u(k) \text{ for all } 0 \le k < |u| \bigr\}.$$
Note that $S(u, v) \subseteq (\Sigma_O^\square)^{|u|}$ is finite. Whenever $S(u, v) \neq \emptyset$, since every $y \in S(u, v)$ has the same triple-components $|y| = |u|$ and $h(y) = v$, the map $y \mapsto P(y)$ is injective on $S(u, v)$. Because $\le_{\mathrm{lex}}$ is a total order on $\mathbb{N}^{|v|}$, there exists a **unique** element $y^*(u, v) \in S(u, v)$ minimizing $P(y)$ under $\le_{\mathrm{lex}}$.

Define $\sigma : (\Sigma_O^\square)^* \to \Sigma_I$ recursively on $|x|$ as follows. Given $x \in (\Sigma_O^\square)^*$ of length $n = |x|$, let $u_x \in \Sigma_I^n$ be the word of $\sigma$'s previous responses along $x$, given by
$$u_x(k) = \sigma(x[0..k-1]) \quad \text{for } 0 \le k < n$$
(with $u_\epsilon = \epsilon$), and let $v_x = h(x) \in \Sigma_O^*$. Note $|v_x| \le |x| = |u_x|$. Set:
$$\sigma(x) = \begin{cases} \tau(y^*(u_x, v_x)) & \text{if } S(u_x, v_x) \neq \emptyset, \\ a_0 & \text{otherwise.} \end{cases}$$

*(Intuition: at each step, $\sigma$ forgets when Player $O$ placed skips and instead feeds $\tau$ the consistent history $y^*(u_x, v_x)$ that pushes non-skip letters as early as possible in lexicographic order. Every actual move of Player $O$ extends $y^*(u_x, v_x)$ to a valid witness for the next step, so the non-skip positions of $y^*(u_x, v_x)$ can only move earlier — hence each $j$-th non-skip position stabilizes after finitely many steps to produce a true $\tau$-consistent play $\binom{\alpha}{y_\infty}$ with $h(y_\infty) = h(\beta')$.)*

We verify three claims.

#### Claim 1 ($\sigma$ is i.o.-uniform)
Suppose $x_0, x_1 \in (\Sigma_O^\square)^*$ satisfy $x_0 \approx_\sigma x_1$. Then $|x_0| = |x_1| = n$, $v_{x_0} = h(x_0) = h(x_1) = v_{x_1}$, and for every $0 \le k < n$, the proper prefixes $x_0[0..k-1] \sqsubset x_0$ and $x_1[0..k-1] \sqsubset x_1$ have equal length $k$, so $u_{x_0}(k) = \sigma(x_0[0..k-1]) = \sigma(x_1[0..k-1]) = u_{x_1}(k)$. Thus $(u_{x_0}, v_{x_0}) = (u_{x_1}, v_{x_1})$. Since $\sigma(x)$ depends solely on $(u_x, v_x)$, we have $\sigma(x_0) = \sigma(x_1)$. $\square$

#### Claim 2 (Non-emptiness and one-step persistence)
For every $x \in (\Sigma_O^\square)^*$, $S(u_x, v_x) \neq \emptyset$; moreover, for every $c \in \Sigma_O^\square$,
$$y^*(u_x, v_x) \cdot c \in S(u_{xc}, v_{xc}).$$

*Proof by induction on $n = |x|$.*
- **Base case ($n = 0$):** $x = \epsilon$, $u_\epsilon = \epsilon$, $v_\epsilon = \epsilon$. The condition $\forall 0 \le k < 0$ is vacuous and $h(\epsilon) = \epsilon$, so $\epsilon \in S(\epsilon, \epsilon) \neq \emptyset$.
- **Inductive step:** Assume $S(u_x, v_x) \neq \emptyset$ for $x$ of length $n$, and let $c \in \Sigma_O^\square$. Put $y^* = y^*(u_x, v_x) \in S(u_x, v_x)$. By definition of $\sigma$, $\sigma(x) = \tau(y^*)$, so $u_{xc} = u_x \cdot \tau(y^*)$ (length $n + 1$) and $v_{xc} = h(x) \cdot h(c) = v_x \cdot h(c)$. Consider $y' = y^* \cdot c \in (\Sigma_O^\square)^{n+1}$:
  1. $h(y') = h(y^*) \cdot h(c) = v_x \cdot h(c) = v_{xc}$.
  2. For every $0 \le k < n$, $y'[0..k-1] = y^*[0..k-1]$, so $\tau(y'[0..k-1]) = \tau(y^*[0..k-1]) = u_x(k) = u_{xc}(k)$.
  3. For $k = n$, $y'[0..n-1] = y^*$, so $\tau(y'[0..n-1]) = \tau(y^*) = u_{xc}(n)$.
  Thus $y^* \cdot c \in S(u_{xc}, v_{xc})$, so $S(u_{xc}, v_{xc}) \neq \emptyset$. This proves both the "moreover" clause for $x$ and the induction step for $xc$. $\square$

#### Claim 3 ($\sigma$ is winning for Player $I$ in $\Gamma(\mathrm{skip}(L))$)
Let $\binom{\alpha}{\beta'} \in (\Sigma_I \times \Sigma_O^\square)^\omega$ be any play consistent with $\sigma$. If $h(\beta')$ is finite, then $\binom{\alpha}{\beta'} \notin \mathrm{skip}(L)$ immediately by definition.

Assume now that $\beta := h(\beta') \in \Sigma_O^\omega$ is infinite. For each $n \in \mathbb{N}$, set $x_n = \beta'[0..n-1]$, $u_n = u_{x_n} = \alpha[0..n-1]$ (since $\binom{\alpha}{\beta'}$ is consistent with $\sigma$), $v_n = h(x_n)$, and $y_n = y^*(u_n, v_n) \in S(u_n, v_n)$ (well-defined by Claim 2). Let $m_n = |v_n|$.

First observe the one-step lexicographic bound: for every $n \in \mathbb{N}$, Claim 2 gives $y' := y_n \cdot \beta'(n) \in S(u_{n+1}, v_{n+1})$, so by minimality of $y_{n+1}$,
$$P(y_{n+1}) \le_{\mathrm{lex}} P(y'). \tag{$*$}$$
Notice that $P(y') = P(y_n)$ if $\beta'(n) = \square$, and $P(y') = (p_0(y_n), \dots, p_{m_n - 1}(y_n), n)$ if $\beta'(n) \in \Sigma_O$. In either case, $p_r(y') = p_r(y_n)$ for all $0 \le r < m_n$.

Since $\beta = h(\beta')$ is infinite, for each $j \in \mathbb{N}$ there exists $t_j = p_j(\beta') + 1 \in \mathbb{N}$ such that $m_n \ge j + 1$ for all $n \ge t_j$.

**Subclaim (coordinatewise stabilization).** For every $j \in \mathbb{N}$, there exist $N_j, P_j \in \mathbb{N}$ such that for all $n \ge N_j$, we have $m_n \ge j + 1$ and $p_j(y_n) = P_j$; moreover, if $j > 0$, then $P_j > P_{j-1}$.

*Proof by induction on $j$.* Fix $j \in \mathbb{N}$ and assume the claim holds for all $0 \le r < j$ (vacuous if $j = 0$). Set
$$M_j = \max(\{N_r \mid 0 \le r < j\} \cup \{t_j\}).$$
For every $n \ge M_j$:
- $m_n \ge j + 1$ (since $n \ge t_j$), so $p_j(y_n)$ and $p_j(y_{n+1})$ are defined.
- For every $0 \le r < j$, since $n \ge N_r$ and $n + 1 > N_r$, we have $p_r(y_{n+1}) = P_r = p_r(y_n) = p_r(y_n \cdot \beta'(n))$.
- By $(*)$, $P(y_{n+1}) \le_{\mathrm{lex}} P(y_n \cdot \beta'(n))$. Because the first $j$ coordinates of both tuples coincide, comparing coordinate $j$ yields
  $$p_j(y_{n+1}) \le p_j(y_n \cdot \beta'(n)) = p_j(y_n)$$
  (where the last equality holds because $j < j + 1 \le m_n$).

Thus $(p_j(y_n))_{n \ge M_j}$ is a weakly decreasing sequence of non-negative integers, so there exist $N_j \ge M_j$ and $P_j \in \mathbb{N}$ such that $p_j(y_n) = P_j$ for all $n \ge N_j$. If $j > 0$, evaluating at $n = N_j \ge N_{j-1}$ gives $P_{j-1} = p_{j-1}(y_{N_j}) < p_j(y_{N_j}) = P_j$ because $P(y_{N_j})$ is strictly increasing. $\square$

*(Remark: wait until all smaller coordinates $r < j$ have stabilized before invoking monotonicity of $p_j$, so we never assume $p_j(y_{n+1}) \le p_j(y_n)$ globally when some $p_r$ with $r < j$ drops.)*

Now define an infinite word $y_\infty \in (\Sigma_O^\square)^\omega$ by:
$$y_\infty(i) = \begin{cases} \beta(j) & \text{if } i = P_j \text{ for some (unique) } j \in \mathbb{N}, \\ \square & \text{otherwise.} \end{cases}$$
Because $0 \le P_0 < P_1 < P_2 < \cdots$ is strictly increasing, $y_\infty$ is well-defined, $h(y_\infty) = \beta(0)\beta(1)\beta(2)\cdots = \beta = h(\beta')$, and $P_r \ge r$ for all $r \in \mathbb{N}$.

We verify that $\binom{\alpha}{y_\infty}$ is consistent with $\tau$. Fix any $k \in \mathbb{N}$ and set
$$N = \max(\{N_r \mid 0 \le r < k\} \cup \{k + 1\}).$$
We claim that $y_N[0..k-1] = y_\infty[0..k-1]$:
- If $k = 0$, both words are $\epsilon$.
- If $k \ge 1$, fix any index $i \in \{0, \dots, k-1\}$.
  - For every $0 \le r < k$, since $N \ge N_r$, we have $m_N > r$, $p_r(y_N) = P_r$, and $v_N(r) = \beta(r)$ (since $v_N = h(\beta'[0..N-1])$ is a prefix of $\beta = h(\beta')$).
  - For every $r \ge k$ with $r < m_N$, strict monotonicity of $P(y_N)$ gives $p_r(y_N) \ge r \ge k > i$.
  - For every $r \ge k$, strict monotonicity of $(P_r)$ gives $P_r \ge r \ge k > i$.
  - Therefore: if $i = P_r$ for some $r$ (necessarily $r < k$), then $p_r(y_N) = i$ and hence $y_N(i) = v_N(r) = \beta(r) = y_\infty(i)$; otherwise $i \notin \{P_0, \dots, P_{k-1}\}$, so $i \neq p_r(y_N)$ for all $r < m_N$, and hence $y_N(i) = \square = y_\infty(i)$.

Thus $y_N[0..k-1] = y_\infty[0..k-1]$. Since $k < k + 1 \le N = |u_N|$ and $y_N \in S(u_N, v_N)$, we obtain
$$\tau(y_\infty[0..k-1]) = \tau(y_N[0..k-1]) = u_N(k) = \alpha(k).$$
As $k \in \mathbb{N}$ was arbitrary, the play $\binom{\alpha}{y_\infty}$ is consistent with $\tau$. Because $\tau$ is winning for Player $I$ in $\Gamma(\mathrm{skip}(L))$, we have $\binom{\alpha}{y_\infty} \notin \mathrm{skip}(L)$, which means $\binom{\alpha}{h(y_\infty)} \notin L$. Since $h(y_\infty) = \beta = h(\beta')$, it follows that $\binom{\alpha}{h(\beta')} \notin L$, and hence $\binom{\alpha}{\beta'} \notin \mathrm{skip}(L)$.

Thus $\sigma$ is an i.o.-uniform winning strategy for Player $I$ in $\Gamma(\mathrm{skip}(L))$. $\blacksquare$

---

## Corollary 1 (Collapse of Omnipotent `i.o.t.` and `h.t.` Strategies)

For **every** winning condition $L \subseteq (\Sigma_I \times \Sigma_O)^\omega$, the following are equivalent:
1. Player $I$ has an omnipotent i.o.t. strategy for $L$.
2. Player $I$ has an omnipotent h.t. strategy for $L$.
3. Player $I$ has a winning strategy in $\Gamma(\mathrm{skip}(L))$.
4. Player $I$ has an i.o.-uniform winning strategy in $\Gamma(\mathrm{skip}(L))$.

Consequently, **Theorem 8** (§5, p. 528) and **Corollary 9** (§5, p. 529) of *CSL 2015* hold verbatim with "omnipotent h.t. strategy" replaced by "omnipotent i.o.t. strategy" (for all Borel $L$, and more generally whenever $\Gamma(\mathrm{skip}(L))$ is determined), and access to both players' previous moves (without the delay function) always suffices for omnipotent strategies of Player $I$.

### Proof
- $(1) \implies (2)$: Immediate from §4.1 (p. 525; an h.t. strategy reconstructs Player $I$'s past moves using the delay values and simulates the i.o.t. strategy).
- $(2) \implies (3)$: Let $\tau_I : \Sigma_O^* \times (\mathbb{N}^+)^* \to \Sigma_I^\omega$ be an omnipotent h.t. strategy for $L$. Every $x \in (\Sigma_O^\square)^*$ decomposes uniquely as
  $$x = \square^{n_0 - 1} v_0 \square^{n_1 - 1} v_1 \cdots \square^{n_{i-1} - 1} v_{i-1} \square^r$$
  with $i = |h(x)|$, $v_j \in \Sigma_O$, $n_j \in \mathbb{N}^+$ ($0 \le j < i$), and $r \in \mathbb{N}$. Define $\tau(x)$ to be the $r$-th letter ($0$-indexed) of $\tau_I(v_0 \cdots v_{i-1}, n_0 \cdots n_{i-1})$. Consider any play $\binom{\alpha}{\beta'}$ consistent with $\tau$. If $h(\beta')$ is finite, Player $I$ wins automatically. If $h(\beta') = \beta \in \Sigma_O^\omega$ is infinite, then $\beta' = \mathrm{shift}_f(\beta)$ for a unique delay function $f : \mathbb{N} \to \mathbb{N}^+$. Setting $s_i = \sum_{j=0}^{i-1} f(j)$ and $u_i = \alpha[s_i..s_{i+1}-1] \in \Sigma_I^{f(i)}$, the definition of $\tau$ gives that $u_i$ is the prefix of length $f(i)$ of $\tau_I(\beta(0)\cdots\beta(i-1), f(0)\cdots f(i-1))$ for every $i \in \mathbb{N}$. Thus $(u_0, \beta(0))(u_1, \beta(1))\cdots$ is consistent with $\tau_I$ in $\Gamma_f(L)$, so $\binom{\alpha}{\beta} \notin L$, hence $\binom{\alpha}{\beta'} \notin \mathrm{skip}(L)$.
- $(3) \implies (4)$: Theorem 1.
- $(4) \implies (1)$: **Lemma 14** (§7, p. 531). Explicitly, given the i.o.-uniform winning strategy $\sigma$ from Theorem 1 (built from $\tau$ with fixed fallback letter $a_0 \in \Sigma_I$), define $\hat{\sigma}_I : \Sigma_O^* \times \Sigma_I^* \to \Sigma_I^\omega$ (using the argument order $(v, u) \in \Sigma_O^* \times \Sigma_I^*$, matching **Theorem 6(2)**, §4.1 p. 526; note §4.1 item 3, p. 525, writes consistency with $(u_0\cdots u_{i-1}, v_0\cdots v_{i-1})$) by setting, for $|u| \ge |v|$, $\hat{\sigma}_I(v, u) = w_0 w_1 w_2 \cdots$ where $w_r = \tau(y^*(u \, w_0 \cdots w_{r-1}, v))$ whenever $S(u \, w_0 \cdots w_{r-1}, v) \neq \emptyset$ (and the fixed fallback letter $a_0$ otherwise; output $a_0^\omega$ if $|u| < |v|$). For any delay function $f$ and any play $(u_0, v_0)(u_1, v_1)\cdots$ consistent with $\hat{\sigma}_I$, induction on $i$ shows that letting $x' = \square^{f(0)-1} v_0 \cdots \square^{f(i-1)-1} v_{i-1}$, we have $u_{x'} = u_0 \cdots u_{i-1}$, $v_{x'} = v_0 \cdots v_{i-1}$, and $u_i(r) = w_r = \sigma(x' \square^r)$ for all $0 \le r < f(i)$. Hence $\binom{u_0 u_1 \cdots}{\mathrm{shift}_f(v_0 v_1 \cdots)}$ is consistent with $\sigma$ in $\Gamma(\mathrm{skip}(L))$, so $\binom{u_0 u_1 \cdots}{v_0 v_1 \cdots} \notin L$. $\blacksquare$

---

## Corollary 2 (Decidability and Complexity of Omnipotent `i.o.t.` Strategies)

1. Given a deterministic parity automaton $\mathcal{A}$, deciding whether Player $I$ has an omnipotent i.o.t. strategy for $L(\mathcal{A})$ is **$\mathsf{EXPTIME}$-complete**. (This settles the `i.o.t.` case of §8, p. 532.)
2. Given a deterministic $\omega$-pushdown automaton $\mathcal{A}$, deciding whether Player $I$ has an omnipotent i.o.t. strategy for $L(\mathcal{A})$ is **undecidable**.

### Proof
By Corollary 1 ($(1) \iff (2)$), for every $L$ the existence of an omnipotent i.o.t. strategy is identical to the existence of an omnipotent h.t. strategy. Applying **Theorem 11(1)** and **Theorem 12(1)** (§6, p. 530) yields (1) and (2) verbatim. $\blacksquare$

---

## Machine Verification Summary

`verify.py` (exact integer/string arithmetic, zero `float`/`complex`/`/`/`//`, exit `0` under `.venv/bin/python -B -W error -u`):
- Exhaustively verifies Claims 1–3 of Theorem 1 up to depth `5` over `Sigma_I = Sigma_O = {0, 1}` against diverse adversarial strategies $\tau$ (timing-dependent, parity-of-skip, XOR-of-indices, cascading-drop, deterministic pseudo-random).
- Tests an explicit $p_0$-drop witness (verifying why Theorem 1 waits for earlier coordinates $r < j$ to stabilize before invoking monotonicity of $p_j$).
- Tests Corollary 1's `i.o.t.` strategy $\hat{\sigma}_I$ and `(2) => (3)` `h.t. -> Gamma(skip(L))` translation across multiple delay functions, including the paper's $L_2$ winning condition (**Theorem 6(2)**, §4.1, p. 526).
- Runs an AST self-audit confirming zero `float`/`complex`/`Div`/`FloorDiv`.
