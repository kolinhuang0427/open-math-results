# Disproof of Conjectures 10.4, 10.5, and 10.6 of Ésik & Kuich (`BRICS-RS-00-27` / *TCS* 324, 2004)

**Target:** Zoltán Ésik and Werner Kuich, *Inductive $*$-Semirings*, BRICS Report Series RS-00-27 (October 2000, `doi:10.7146/brics.v7i27.20158`; *Theoretical Computer Science* 324(1), pp. 3–33, September 2004, `doi:10.1016/j.tcs.2004.03.050`; **26.2 yr**).

**Exact Open Conjectures (Section 10, p. 31 / PDF p. 33 of `BRICS-RS-00-27`):**
> **Conjecture 10.4.** *For any set $A$, the semiring $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$ is the free inductive $*$-semiring on $A$.*
>
> **Conjecture 10.5.** *For any set $A$, the (unordered reduct of the) $*$-semiring $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$ is the free iteration semiring on $A$ satisfying the equation $1^* = 1^{**}$.*
>
> **Conjecture 10.6.** *An equation holds in all inductive $*$-semirings iff it holds in all iteration semirings satisfying $1^* = 1^{**}$.*

**Main Theorem (All Three Conjectures Are FALSE).**
Let $S_0 = \{0, \eta\} \cup \mathbb{N}_+ \cup \{\infty\}$ (with a fresh symbol $\eta$, linearly ordered $0 < \eta < 1 < 2 < \cdots < \infty$) be the sub-$*$-semiring of the function semiring $F_{\mathbb{N}_\infty}$ (Example 2.6 of `BRICS-RS-00-27`) defined below, and let $S_0^{\mathrm{op}}$ be its multiplicative dual. Then:
1. $S_0$ is a (sum-ordered) **inductive $*$-semiring**, and therefore (by Theorem 6.5 and Corollary 10.2) an **iteration semiring satisfying $1^* = 1^{**}$**.
2. $S_0^{\mathrm{op}}$ is an **iteration semiring satisfying $1^* = 1^{**}$** (by Corollary 7.11, since $1^* = 1^{**}$ is self-dual).
3. In $S_0$, $1^* \cdot \eta = \eta \neq \infty = \eta \cdot 1^*$, whereas for every non-empty set $A$ and every $x \in A$, the equation $1^* \cdot x = x \cdot 1^*$ holds in $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$. Consequently, **Conjecture 10.4** and **Conjecture 10.5** are **FALSE** for every non-empty set $A$. *(For $A = \emptyset$, $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle \emptyset^*\rangle\rangle = \mathbb{N}_\infty$ is initial in both classes by Theorem 10.1.)*
4. The equation $1^* \cdot x + x \cdot 1^* = x \cdot 1^*$ holds in **every** inductive $*$-semiring, yet **fails** in $S_0^{\mathrm{op}}$ at $x = \eta$ (where $1^* \cdot^{\mathrm{op}} \eta + \eta \cdot^{\mathrm{op}} 1^* = \infty + \eta = \infty \neq \eta = \eta \cdot^{\mathrm{op}} 1^*$). Consequently, **Conjecture 10.6** is **FALSE**.

*(Why finite counterexamples cannot work: in any finite inductive $*$-semiring, the chain $1, 2, 3, \ldots$ stabilizes at some $n$ with $n + 1 = n$, so fixed-point induction forces $1^* = n$, making $1^*$ central. The counterexample $S_0$ escapes this via the single non-continuous element $\eta$ with $\eta(n) = 0$ for all $n \in \mathbb{N}$ and $\eta(\infty) = \infty$.)*

---

## 1. Construction of $S_0$ and Verification That It Is an Inductive $*$-Semiring

Let $\mathbb{N}_\infty = \{0, 1, 2, \ldots, \infty\}$ with its usual total order $0 < 1 < 2 < \cdots < \infty$ and addition ($n + m$ usual on $\mathbb{N}$, $x + \infty = \infty + x = \infty$). Define the following functions $\mathbb{N}_\infty \to \mathbb{N}_\infty$:
- $f_0(x) = 0$ for all $x \in \mathbb{N}_\infty$;
- $f_\eta(n) = 0$ for all $n \in \mathbb{N}$, and $f_\eta(\infty) = \infty$;
- $f_k(n) = k n$ for all $n \in \mathbb{N}$, and $f_k(\infty) = \infty$ (for each integer $k \ge 1$; note $f_1 = \mathrm{id}_{\mathbb{N}_\infty}$);
- $f_\infty(0) = 0$, and $f_\infty(x) = \infty$ for all $x \ge 1$ (including $x = \infty$).

These functions are pairwise distinct (distinguished by their values at $x = 1$ and $x = \infty$). Set $S_0 = \{f_0, f_\eta\} \cup \{f_k : k \ge 1\} \cup \{f_\infty\}$, ordered pointwise:
$$f_0 < f_\eta < f_1 < f_2 < \cdots < f_\infty.$$
Equip $S_0$ with pointwise addition $(f + g)(x) = f(x) + g(x)$, composition $(f \cdot g)(x) = f(g(x))$, additive identity $0 = f_0$, multiplicative identity $1 = f_1$, and star operation:
$$f_0^* = f_1, \qquad f_\eta^* = f_1, \qquad f_k^* = f_\infty \;\; (k \ge 1), \qquad f_\infty^* = f_\infty.$$

**Claim 1 ($S_0$ is a well-defined sum-ordered ordered semiring).**
Every $f \in S_0$ is strict ($f(0) = 0$), monotonic ($x \le y \implies f(x) \le f(y)$), and additive ($f(x + y) = f(x) + f(y)$):
- Trivial for $f_0$ and $f_k$ ($k \ge 1$, since $k(n + m) = kn + km$ and $k \ge 1$ maps $\infty$ to $\infty$).
- For $f_\eta$: if $x, y \in \mathbb{N}$, then $x + y \in \mathbb{N}$, so $f_\eta(x + y) = 0 = 0 + 0 = f_\eta(x) + f_\eta(y)$; if $\infty \in \{x, y\}$, then $x + y = \infty$, so $f_\eta(x + y) = \infty = f_\eta(x) + f_\eta(y)$.
- For $f_\infty$: if $x = y = 0$, then $f_\infty(0) = 0 = 0 + 0$; otherwise $x + y \ge 1$, so $f_\infty(x + y) = \infty = f_\infty(x) + f_\infty(y)$.

Checking closure on all pairs of generators:
- **Addition:** $f_0$ is neutral; $f_\eta + f_\eta = f_\eta$; $f_\eta + f_k = f_k$ ($k \ge 1$); $f_j + f_k = f_{j+k}$ ($j, k \ge 1$); $f + f_\infty = f_\infty$ for all $f \in S_0$.
- **Multiplication (composition):** $f_0$ is an annihilator ($f_0 \cdot f = f \cdot f_0 = f_0$); $f_1$ is the unit; $f_j \cdot f_k = f_{jk}$ ($j, k \ge 1$); $f_\infty \cdot f_k = f_k \cdot f_\infty = f_\infty$ ($k \ge 1$); $f_\infty \cdot f_\infty = f_\infty$;
  $$f_\eta \cdot f_\eta = f_\eta, \qquad f_k \cdot f_\eta = f_\eta \cdot f_k = f_\eta \;\; (k \ge 1), \qquad \mathbf{f_\infty \cdot f_\eta = f_\eta}, \qquad \mathbf{f_\eta \cdot f_\infty = f_\infty}.$$
  Indeed: $(f_\infty \cdot f_\eta)(n) = f_\infty(0) = 0$ and $(f_\infty \cdot f_\eta)(\infty) = f_\infty(\infty) = \infty$, so $f_\infty \cdot f_\eta = f_\eta$; while $(f_\eta \cdot f_\infty)(0) = f_\eta(0) = 0$ and $(f_\eta \cdot f_\infty)(x) = f_\eta(\infty) = \infty$ for all $x \ge 1$, so $f_\eta \cdot f_\infty = f_\infty$.

Pointwise addition is associative, commutative, with unit $f_0$; function composition is associative with unit $f_1$, annihilator $f_0$, right-distributes over pointwise addition automatically, and left-distributes because every $f \in S_0$ is additive. Both operations preserve the pointwise order (since every $f \in S_0$ is monotonic). Note the pointwise order is also the sum order ($f_0 + g = g$, $f_\eta + f_k = f_k$, $f_j + f_{k-j} = f_k$ for $1 \le j < k$, $f + f_\infty = f_\infty$). $\square$

**Claim 2 ($S_0$ is an inductive $*$-semiring, and hence an iteration semiring satisfying $1^* = 1^{**}$).**
We verify Definition 2.1 directly (with zero reliance on transfinite ordinals or Knaster–Tarski; note $S_0$ is also a sub-$*$-semiring of $F_{\mathbb{N}_\infty}$ from Example 2.6 of `BRICS-RS-00-27`):
1. **Fixed-point inequation $u \cdot u^* + 1 \le u^*$:**
   - $u = f_0$: $f_0 \cdot f_1 + f_1 = f_1 \le f_1$.
   - $u = f_\eta$: $f_\eta \cdot f_1 + f_1 = f_\eta + f_1 = f_1 \le f_1$.
   - $u = f_k$ ($k \ge 1$) or $u = f_\infty$: $u \cdot f_\infty + f_1 = f_\infty + f_1 = f_\infty \le f_\infty$.
2. **Fixed-point induction rule $u \cdot x + b \le x \implies u^* \cdot b \le x$:**
   - $u \in \{f_0, f_\eta\}$: $u^* = f_1$. Since $f_0 \le u \cdot x$, $b \le u \cdot x + b \le x$, so $u^* \cdot b = f_1 \cdot b = b \le x$.
   - $u \in \{f_k : k \ge 1\} \cup \{f_\infty\}$: $u^* = f_\infty$.
     - If $b = f_0$: $f_\infty \cdot f_0 = f_0 \le x$.
     - If $b = f_\eta$: $f_\eta = b \le u \cdot x + b \le x$, so $f_\infty \cdot f_\eta = f_\eta \le x$.
     - If $b \in \{f_m : m \ge 1\} \cup \{f_\infty\}$: then $f_1 \le b \le x$ (so $x \ge f_1$) and $x \le u \cdot x$ (since $f_1 \le u$). Hence $x + f_1 \le u \cdot x + b \le x$. Evaluating at $1 \in \mathbb{N}_\infty$ gives $x(1) + 1 \le x(1)$, forcing $x(1) = \infty$, i.e., $x = f_\infty$. Therefore $f_\infty \cdot b = f_\infty \le f_\infty = x$.

Thus $S_0$ is an inductive $*$-semiring! Also $1^* = f_1^* = f_\infty$ and $1^{**} = f_\infty^* = f_\infty$, so $1^* = 1^{**}$ holds in $S_0$. By Theorem 6.5 (and Corollary 10.2) of `BRICS-RS-00-27`, $S_0$ is an **iteration semiring satisfying $1^* = 1^{**}$**. $\square$

*(Remark: $S_0$ also embeds in $F_{\mathbb{N}_\infty}$ preserving $*$, because for every $f \in S_0$ and $x \in \mathbb{N}_\infty$, $f^*(x)$ as defined above is the least pre-fixed point of $y \mapsto f(y) + x$ in $\mathbb{N}_\infty$: $f_0(y)+x \le y \iff x \le y$; $f_\eta(y)+x \le y$ has least solution $x$ since $f_\eta(n)+n = n$ and $f_\eta(\infty)+\infty = \infty$; and for $u \ge f_1$, $u(0)+0 = 0$, while for $x \ge 1$, $u(y)+x \le y$ implies $y \ge x \ge 1$ and $y+1 \le y$, forcing $y = \infty$.)*

---

## 2. Disproof of Conjectures 10.4, 10.5, and 10.6

**Disproof of Conjectures 10.4 and 10.5.**
Let $A$ be any non-empty set and choose any letter $x \in A$. In the power series semiring $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$, $1$ is the series with $(1, \varepsilon) = 1$ and $(1, w) = 0$ for $w \neq \varepsilon$; by Definition 8.1, $(1^*, \varepsilon) = 1^* = \infty$ and $(1^*, w) = 0$ for $w \neq \varepsilon$; and $x$ is the series with $(x, x) = 1$ and $(x, w) = 0$ for $w \neq x$. By Cauchy product:
$$(1^* \cdot x, x) = \infty \cdot 1 = \infty = 1 \cdot \infty = (x \cdot 1^*, x),$$
and $(1^* \cdot x, w) = 0 = (x \cdot 1^*, w)$ for all $w \neq x$. Hence **$1^* \cdot x = x \cdot 1^*$ holds in $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$**.

Suppose for contradiction that $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$ is free on $A$ either in the class of inductive $*$-semirings (**Conjecture 10.4**) or (as an unordered $*$-semiring) in the class of iteration semirings satisfying $1^* = 1^{**}$ (**Conjecture 10.5**). Since $S_0$ belongs to both classes (Claim 2), the constant map $h : A \to S_0$ given by $h(y) = f_\eta$ for all $y \in A$ must extend to a $*$-semiring morphism $h^\sharp : \mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle \to S_0$. Applying $h^\sharp$ to $1^* \cdot x = x \cdot 1^*$ gives:
$$f_\eta = f_\infty \cdot f_\eta = 1^* \cdot h(x) = h^\sharp(1^* \cdot x) = h^\sharp(x \cdot 1^*) = h(x) \cdot 1^* = f_\eta \cdot f_\infty = f_\infty,$$
contradicting $f_\eta \neq f_\infty$ (since $f_\eta(1) = 0 \neq \infty = f_\infty(1)$).

Therefore **both Conjecture 10.4 and Conjecture 10.5 are FALSE** for every non-empty set $A$. $\square$

*(Note: $S_0$ is even sum-ordered, so Conjecture 10.4 fails regardless of whether $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$ is ordered pointwise or by the sum order, and regardless of whether freeness is asked among all inductive $*$-semirings or only sum-ordered inductive $*$-semirings.)*

**Disproof of Conjecture 10.6.**
First, we prove that the single $*$-semiring equation
$$1^* \cdot x + x \cdot 1^* = x \cdot 1^*$$
holds in **every** inductive $*$-semiring $S$:
- By Theorem 10.1 of `BRICS-RS-00-27`, $\mathbb{N}_\infty$ is initial in the class of inductive $*$-semirings, so there is a unique $*$-semiring morphism $\iota : \mathbb{N}_\infty \to S$. Since $1^* + 1^* = \infty + \infty = \infty = 1^*$ in $\mathbb{N}_\infty$, applying $\iota$ yields $1^* + 1^* = 1^*$ in $S$.
- By the fixed-point equation (Proposition 2.2), $1 \cdot 1^* + 1 = 1^*$, so by left distributivity:
  $$1 \cdot (x \cdot 1^*) + x = x \cdot (1^* + 1) = x \cdot 1^*.$$
  By the fixed-point induction rule (Definition 2.1(2)), **$1^* \cdot x \le x \cdot 1^*$** holds in $S$.
- By Proposition 2.11, $0 \le 1^* \cdot x$. By monotonicity of addition and left distributivity:
  $$x \cdot 1^* = 0 + x \cdot 1^* \;\le\; 1^* \cdot x + x \cdot 1^* \;\le\; x \cdot 1^* + x \cdot 1^* = x \cdot (1^* + 1^*) = x \cdot 1^*.$$
- By antisymmetry of $\le$, **$1^* \cdot x + x \cdot 1^* = x \cdot 1^*$** holds in every inductive $*$-semiring $S$.

Second, let $S_0^{\mathrm{op}}$ be the dual $*$-semiring of $S_0$ (same carrier, $+$, $*$, $0$, $1$, reversed multiplication $u \cdot^{\mathrm{op}} v = v \cdot u$). Since $S_0$ is an iteration semiring (Claim 2), $S_0^{\mathrm{op}}$ is an **iteration semiring** by **Corollary 7.11** of `BRICS-RS-00-27`, and $1^* = 1^{**}$ holds in $S_0^{\mathrm{op}}$ because $1^* = f_\infty = f_\infty^* = 1^{**}$ does not depend on multiplication order. Yet in $S_0^{\mathrm{op}}$ at $x = f_\eta$:
$$1^* \cdot^{\mathrm{op}} f_\eta + f_\eta \cdot^{\mathrm{op}} 1^* = (f_\eta \cdot f_\infty) + (f_\infty \cdot f_\eta) = f_\infty + f_\eta = f_\infty \;\neq\; f_\eta = f_\infty \cdot f_\eta = f_\eta \cdot^{\mathrm{op}} 1^*.$$
Thus the equation $1^* \cdot x + x \cdot 1^* = x \cdot 1^*$ holds in all inductive $*$-semirings and **fails** in an iteration semiring satisfying $1^* = 1^{**}$. Therefore **Conjecture 10.6 is FALSE**. $\blacksquare$

*(Bonus remark: the equation $1^* \cdot x = x \cdot 1^*$ also holds in all symmetric inductive $*$-semirings — since the dual induction rule yields $x \cdot 1^* \le 1^* \cdot x$ — and in all continuous $*$-semirings, matching Bloom & Ésik `arXiv:0712.1337v2` / I&C 2009, who had to explicitly add $1^* x = x 1^*$ as an axiom beyond $1^* = 1^{**}$ to axiomatize $\mathbb{N}_\infty^{\mathrm{rat}}\langle\langle A^*\rangle\rangle$. Moreover, $S_0$ also exposes that the phrase "sum ordered (symmetric)" in `arXiv:0712.1337v2` (line 2102 of `ratarXiv4.tex`) is genuinely stronger than sum-ordered alone.)*

---

## 3. Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/esik-kuich-brics0027-free-inductive-star-semiring/verify.py
```
