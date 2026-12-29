# Refutation: `fix_x.t = lim_{n -> infty} t^n.Const{x}` Fails to Converge with Demonic or Angelic Nondeterminism

**Target:** `arXiv:cs/0309024v1` (McIver–Morgan, *Results on the quantitative $\mu$-calculus $qM\mu$*, §7, `qMuGames.tex` L1426–1438; *ACM TOCL* 8(1):3, 2007, `doi:10.1145/1182613.1182616`).

**Question:** For an expectation transformer $t : \mathcal{E}S \to \mathcal{E}S$ in $qM\mu$ and a constant expectation $\underline{x}$ ($0 < x < 1$), is $\lim_{n\to\infty} t^n.\underline{x}$ guaranteed to converge when $t$ may contain angelic or demonic nondeterminism?

**Answer: NO.** Convergence fails unconditionally on a **3-state** finite state space $S = \{0,1,2\}$ for both:
1. a **purely demonic** single-modality formula $\phi_{\mathrm{dem}}(X) = [\{k_1, k_2\}] X$ (for every $x \in (0, 1)$, choosing $p \in [x, 1)$, e.g. $p = x$ or $p = 1/2$ for all $x \in (0, 1/2]$);
2. a **purely angelic** single-modality formula $\phi_{\mathrm{ang}}(X) = \langle\{k'_1, k'_2\}\rangle X$ (for every $x \in (0, 1)$, choosing $q \in (0, x]$, e.g. $q = x$ or $q = 1/2$ for all $x \in [1/2, 1)$).

In addition:
3. A **single fixed 6-state transformer** $\phi_{\mathrm{all}}(X)$ (with transition probability $1/2$ and payoffs in $\{0,1\}$) fails to converge for **every** $x \in (0, 1)$ simultaneously.
4. A **payoff-free** ($k.s.\$ = 0$ identically for all $s, k$) **3-state purely demonic** formula $\phi_{\mathrm{dem}}^0(X) = [\{k^0_1, k^0_2\}] X \sqcup \mathbf{A}$ with constant expectation $\mathbf{A} = (0,0,1)$ also oscillates strictly with period $2$ for every $x \in (0, p]$.
5. In every counterexample above, the Cesàro average $\frac{1}{N}\sum_{n=1}^{N} t^n.\underline{x}$ converges to a value that **strictly disagrees** with the game-interpretation value proposed at L1441–1445.
6. **Positive boundary (for precision):** (a) If $t$ is purely probabilistic (almost-linear, `Def d1156`), $t^n.\underline{x}$ converges for all $x \in [0, 1]$ (confirming L1433); (b) if $t$ is payoff-free ($k.s.\$ = 0$ everywhere), constant-free (no $\mathbf{A}$), and $\nu$-free, then $t.\underline{x} \le \underline{x}$ so $t^n.\underline{x}$ is monotone nonincreasing and converges for all $x \in [0, 1]$.

---

## Theorem 1 (Purely Demonic 3-State Counterexample)

Let $S = \{0, 1, 2\}$, fix any $p \in (0, 1)$, and define two transitions $k_1, k_2 \in \mathcal{R}.S = S \to \overline{S_\$}$ (with $S_\$ = S \cup \{\$\}$) by specifying the nonzero entries:
- $k_1.0.1 = 1$, $\quad k_1.1.0 = 1$, $\quad k_1.2.\$ = 1$;
- $k_2.0.1 = 1$, $\quad k_2.1.2 = p$, $\quad k_2.2.\$ = 1$.

**Validity in $\mathcal{R}.S$ (`qMuGames.tex` L345–357):**
- At $s = 0$ (both $k_1, k_2$) and $s = 1$ ($k_1$): $\sum_{s'\in S} k_i.s.s' = 1$, $k_i.s.\$ = 0$, total sum $1 \le 1$, actual and expected payoff $0$ (footnote at L357).
- At $s = 1$ ($k_2$): $\sum_{s'\in S} k_2.1.s' = p < 1$, deficit $1 - p > 0$, $k_2.1.\$ = 0$, total sum $p \le 1$, actual payoff $0/(1-p) = 0 \in [0,1]$.
- At $s = 2$ (both $k_1, k_2$): $\sum_{s'\in S} k_i.2.s' = 0$, deficit $1$, $k_i.2.\$ = 1$, total sum $1 \le 1$, actual payoff $1/1 = 1 \in [0,1]$.

Let $\phi_{\mathrm{dem}}(X) := [\{k_1, k_2\}] X$ (in the reduced grammar L476–486: $\{K_1\} X \sqcap \{K_2\} X$, with valuation $\mathcal{V}(K_i) = k_i$). Its expectation transformer $t_{\mathrm{dem}} : \mathcal{E}S \to \mathcal{E}S$ is given for every $e = (e_0, e_1, e_2) \in [0, 1]^3$ by (Fig. `f1210`, L512–527):
$$t_{\mathrm{dem}}(e_0, e_1, e_2) = \bigl(\, e_1,\; \min(e_0,\, p\, e_2),\; 1 \,\bigr).$$
(In particular, $t_{\mathrm{dem}}$ is monotone, continuous, sub-linear, 1-bounded, and purely demonic — containing no $\sqcup$, no $\langle\cdot\rangle$, no $\mathbf{A}$, no $\mathbf{G}$, and no nested fixed points.)

**Claim.** For every $x \in (0, p]$ and every integer $m \ge 0$,
$$t_{\mathrm{dem}}^{2m+1}.\underline{x} = (x,\; p x,\; 1), \qquad t_{\mathrm{dem}}^{2m+2}.\underline{x} = (p x,\; x,\; 1).$$
In particular, since $0 < p < 1$ and $x > 0$ imply $px < x$, the sequence $(t_{\mathrm{dem}}^n.\underline{x})_{n \ge 0}$ oscillates strictly with period $2$ at states $0$ and $1$, so $\lim_{n\to\infty} t_{\mathrm{dem}}^n.\underline{x}$ does not exist.

**Proof (induction on $m$).**
- Initial state: $t_{\mathrm{dem}}^0.\underline{x} = (x, x, x)$.
- Step $n = 1$: Since $0 < p < 1$ and $x > 0$, we have $px < x$, so
  $$t_{\mathrm{dem}}^1.\underline{x} = \bigl(x,\; \min(x, px),\; 1\bigr) = (x,\; px,\; 1).$$
- Inductive step: Given $t_{\mathrm{dem}}^{2m+1}.\underline{x} = (x, px, 1)$, since $x \le p$ we have
  $$t_{\mathrm{dem}}^{2m+2}.\underline{x} = \bigl(px,\; \min(x, p \cdot 1),\; 1\bigr) = (px,\; x,\; 1).$$
  Applying $t_{\mathrm{dem}}$ once more, since $px < x \le p$ we have
  $$t_{\mathrm{dem}}^{2m+3}.\underline{x} = \bigl(x,\; \min(px, p \cdot 1),\; 1\bigr) = (x,\; px,\; 1). \qquad\square$$

**Explicit rational instance.** Taking $x = p = \frac{1}{2}$ yields $t_{\mathrm{dem}}^0.\underline{\frac{1}{2}} = (\frac{1}{2}, \frac{1}{2}, \frac{1}{2})$, $t_{\mathrm{dem}}^{2m+1}.\underline{\frac{1}{2}} = (\frac{1}{2}, \frac{1}{4}, 1)$, and $t_{\mathrm{dem}}^{2m+2}.\underline{\frac{1}{2}} = (\frac{1}{4}, \frac{1}{2}, 1)$ for all $m \ge 0$. For any given $x \in (0, 1)$, setting $p = x$ yields period-$2$ oscillation between $(x, x^2, 1)$ and $(x^2, x, 1)$.

---

## Theorem 2 (Purely Angelic 3-State Counterexample)

Let $S = \{0, 1, 2\}$, fix any $q \in (0, 1)$, and define $k'_1, k'_2 \in \mathcal{R}.S$ by specifying the nonzero entries:
- $k'_1.0.1 = 1$, $\quad k'_1.1.0 = 1$ (and $k'_1.2$ identically $0$, deficit $1$, payoff $0$);
- $k'_2.0.1 = 1$, $\quad k'_2.1.2 = 1 - q$, $\quad k'_2.1.\$ = q$ (and $k'_2.2$ identically $0$, deficit $1$, payoff $0$).

**Validity in $\mathcal{R}.S$:**
- At $s = 0$ (both) and $s = 1$ ($k'_1$): sum over $S$ is $1$, $k'_i.s.\$ = 0$, total sum $1 \le 1$.
- At $s = 1$ ($k'_2$): sum over $S$ is $1 - q$, deficit is $q > 0$, $k'_2.1.\$ = q$, total sum $(1 - q) + q = 1 \le 1$, actual payoff $q/q = 1 \in [0, 1]$ (`e0946`).
- At $s = 2$ (both): sum over $S$ is $0$, deficit $1$, $k'_i.2.\$ = 0$, total sum $0 \le 1$, actual payoff $0/1 = 0 \in [0, 1]$.

Let $\phi_{\mathrm{ang}}(X) := \langle\{k'_1, k'_2\}\rangle X$ (reduced grammar: $\{K'_1\} X \sqcup \{K'_2\} X$). Its expectation transformer is
$$t_{\mathrm{ang}}(e_0, e_1, e_2) = \bigl(\, e_1,\; \max(e_0,\, q + (1 - q) e_2),\; 0 \,\bigr).$$

**Claim.** For every $x \in [q, 1)$ and every integer $m \ge 0$, setting $y := q + (1 - q) x$, we have $y > x$ and
$$t_{\mathrm{ang}}^{2m+1}.\underline{x} = (x,\; y,\; 0), \qquad t_{\mathrm{ang}}^{2m+2}.\underline{x} = (y,\; x,\; 0).$$
Hence $\lim_{n\to\infty} t_{\mathrm{ang}}^n.\underline{x}$ does not exist at states $0$ or $1$.

**Proof.** Note that $y - x = q(1 - x) > 0$, so $q \le x < y$.
- Step $n = 1$: $t_{\mathrm{ang}}^1.\underline{x} = (x,\, \max(x, y),\, 0) = (x, y, 0)$.
- Inductive step: Given $t_{\mathrm{ang}}^{2m+1}.\underline{x} = (x, y, 0)$, since $x \ge q$ we get $t_{\mathrm{ang}}^{2m+2}.\underline{x} = (y,\, \max(x, q),\, 0) = (y, x, 0)$. Applying $t_{\mathrm{ang}}$ again, since $y > x \ge q$, we get $t_{\mathrm{ang}}^{2m+3}.\underline{x} = (x,\, \max(y, q),\, 0) = (x, y, 0)$. $\square$

**Explicit rational instance.** Taking $x = q = \frac{1}{2}$ yields $y = \frac{3}{4}$ and period-$2$ oscillation between $(\frac{1}{2}, \frac{3}{4}, 0)$ and $(\frac{3}{4}, \frac{1}{2}, 0)$. For any given $x \in (0, 1)$, setting $q = x$ yields $y = 2x - x^2 > x$.

*(Duality check: $t_{\mathrm{ang}}(e) = \underline{1} - t_{\mathrm{dem}}(\underline{1} - e)$ with $p = 1 - q$, mapping $x \mapsto 1 - x$.)*

---

## Corollaries

### Corollary 1 (Single Fixed Transformer Failing for Every $x \in (0, 1)$)
Let $S = \{0, 1, 2, 3, 4, 5\}$ and $G = \{0, 1, 2\}$. Define $k_1, k_2$ as in Theorem 1 with $p = \frac{1}{2}$ on $\{0, 1, 2\}$ (and self-loops $s \xrightarrow{1} s$ on $\{3, 4, 5\}$), and $k'_1, k'_2$ as in Theorem 2 with $q = \frac{1}{2}$ on $\{3, 4, 5\}$ (and self-loops on $\{0, 1, 2\}$). Set
$$\phi_{\mathrm{all}}(X) := \bigl([\{k_1, k_2\}] X\bigr) \lhd G \rhd \bigl(\langle\{k'_1, k'_2\}\rangle X\bigr).$$
Then its transformer $t_{\mathrm{all}}$ acts independently as $t_{\mathrm{dem}}$ (with $p = \frac{1}{2}$) on $\{0, 1, 2\}$ and as $t_{\mathrm{ang}}$ (with $q = \frac{1}{2}$) on $\{3, 4, 5\}$. Since $(0, 1) = (0, \frac{1}{2}] \cup [\frac{1}{2}, 1)$, the sequence $t_{\mathrm{all}}^n.\underline{x}$ fails to converge for **every** $x \in (0, 1)$ simultaneously (at $x = \frac{1}{2}$, both halves oscillate).

### Corollary 2 (Payoff-Free Demonic Counterexample Using a Constant $\mathbf{A}$)
Even if every transition is required to satisfy $k.s.\$ = 0$ identically (no payoff state $\$$), let $S = \{0,1,2\}$, define $k^0_1, k^0_2$ identically to $k_1, k_2$ in Theorem 1 except $k^0_1.2.2 = k^0_2.2.2 = 1$ and $k^0_1.2.\$ = k^0_2.2.\$ = 0$, and let $\mathbf{A} = (0, 0, 1) \in \mathcal{E}S$. Then $\phi_{\mathrm{dem}}^0(X) := [\{k^0_1, k^0_2\}] X \sqcup \mathbf{A}$ has the exact same transformer $t_{\mathrm{dem}}$ as Theorem 1, hence fails to converge for all $x \in (0, p]$.

### Corollary 3 (Failure of Cesàro Averaging vs. Proposed Game Semantics)
Under the game interpretation proposed at `qMuGames.tex` L1441–1445 (where infinite paths coloured by $\textsf{fix}_x$ receive payoff $x$):
- In Theorem 1 ($x \in (0, p]$), from state $1$, *Min* can either loop $1 \to 0 \to 1 \to \cdots$ forever (payoff $x$) or take $k_2$ (expected payoff $p \cdot 1 + (1-p)\cdot 0 = p \ge x$). Hence the game value is $(x, x, 1)$ (which satisfies $t_{\mathrm{dem}}(x, x, 1) = (x, x, 1)$). Yet the Cesàro limit of $(t_{\mathrm{dem}}^n.\underline{x})_{n\ge 1}$ is $\bigl(\frac{1+p}{2} x,\, \frac{1+p}{2} x,\, 1\bigr)$, which is strictly less than $(x, x, 1)$ at states $0$ and $1$ (for $x = p = \frac{1}{2}$: $(\frac{3}{8}, \frac{3}{8}, 1) \neq (\frac{1}{2}, \frac{1}{2}, 1)$).
- In Theorem 2 ($x \in [q, 1)$), the game value is $(x, x, 0)$ (a fixed point of $t_{\mathrm{ang}}$), yet the Cesàro limit is $\bigl(x + \frac{q(1-x)}{2},\, x + \frac{q(1-x)}{2},\, 0\bigr)$, strictly greater at states $0$ and $1$ (for $x = q = \frac{1}{2}$: $(\frac{5}{8}, \frac{5}{8}, 0) \neq (\frac{1}{2}, \frac{1}{2}, 0)$).

---

## Remark (Positive Boundary Cases)

For completeness, we record two classes where $\lim_{n\to\infty} t^n.\underline{x}$ **does** always converge (even on countable $S$):

1. **Purely probabilistic (almost-linear) $t$ (`qMuGames.tex` L1433):** If $t(e) = w + g(e)$ with $w \in \mathcal{E}S$ and $g$ linear satisfying $w + g(\underline{1}) \le \underline{1}$, then by induction
   $$t^n.\underline{x} = \sum_{j=0}^{n-1} g^j(w) + x \cdot g^n(\underline{1}).$$
   Since $g$ is positive (monotone with $g(\underline{0}) = \underline{0}$), the partial sums $\sum_{j=0}^{n-1} g^j(w)$ are pointwise nondecreasing and bounded above by $\underline{1}$, while $g(\underline{1}) \le \underline{1}$ implies $g^{n+1}(\underline{1}) \le g^n(\underline{1})$ is pointwise nonincreasing and bounded below by $\underline{0}$. Hence both terms converge pointwise for every $x \in [0, 1]$ (to $\mu.t + x(\nu.t - \mu.t)$).
2. **Payoff-free, constant-free, $\nu$-free $t$:** If $t$ is denoted by a formula $\phi(X)$ containing no constant terms $\mathbf{A}$, no $\nu$-subformulas, and only transitions $k$ with $k.s.\$ = 0$ for all $s \in S$, then by structural induction $\llbracket\phi\rrbracket_{\mathcal{V}[X\mapsto\underline{x}]} \le \underline{x}$ (for $\NextTime{\KK}\psi$: $\int_{k.s} \llbracket\psi\rrbracket \le \sum_{s'\in S} k.s.s'\cdot x \le x$; $\sqcap, \sqcup, \lhd\cdot\rhd$ preserve $\le \underline{x}$; for $\mu Y.\psi$: the least-fixed-point rule gives $\mu Y.\psi(\underline{x}, Y) \le \underline{x}$ whenever $\psi(\underline{x}, \underline{x}) \le \underline{x}$). By monotonicity of $t$, $t^{n+1}.\underline{x} \le t^n.\underline{x}$ is pointwise nonincreasing and bounded below by $\underline{0}$, so $\lim_{n\to\infty} t^n.\underline{x}$ exists for every $x \in [0, 1]$ (even with arbitrary angelic and demonic nondeterminism). Note that $\nu$-subformulas break this (e.g. $\nu Y. Y = \underline{1} \not\le \underline{x}$).

## Non-Claims

- We do **not** claim that the *game-theoretic* semantics proposed in L1441–1445 fails to be well-defined; we refute only the convergence of the proposed *logical* iteration $\lim_{n\to\infty} t^n.\underline{x}$ (`Eqn (e0931)`).
- We do **not** claim non-convergence for purely probabilistic (almost-linear) $t$ or for payoff-free constant-free $\nu$-free $t$ (both converge, as noted above).
- We do **not** require uncountability of $S$, non-continuity of $t$, or mixing angelic and demonic choice together; $3$ states and a single modality suffice.
- We have **not** tested whether strongly connected finite-state demonic/angelic transformers in $\mathcal{R}.S$ can also oscillate (not needed for the exact question in L1438).

## References

- A. McIver and C. Morgan, *Results on the quantitative $\mu$-calculus $qM\mu$*, `arXiv:cs/0309024v1` (2003); journal version in *ACM Trans. Comput. Logic* 8(1):3 (2007), `doi:10.1145/1182613.1182616`.
