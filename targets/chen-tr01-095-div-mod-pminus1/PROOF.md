# Proof: If $\sharp\mathrm{AC}^0[m]$ Is Closed Under Division by Prime $p$, Then $\mathrm{MOD}\; (p-1) \in \mathrm{AC}^0[2m]$

**Target:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/chen-tr01-095-div-mod-pminus1/TARGET.md) — Hubie Chen, *"Arithmetic Versions of Constant Depth Circuit Complexity Classes"*, `ECCC TR01-095` (2001), Section 7, Bullet 2 (p. 10), improving Corollary 21.

---

## 1. Main Theorem

**Theorem 1.** *Let $m \in \mathbb{N}^+$ be any positive integer and let $p \ge 2$ be a prime. If $\sharp\mathrm{AC}^0[m]$ is closed under division by $p$ (i.e., $f \in \sharp\mathrm{AC}^0[m] \implies \lfloor f/p \rfloor \in \sharp\mathrm{AC}^0[m]$), then $\mathrm{MOD}\; (p-1) \in \mathrm{AC}^0[2m]$.*

> **Remark on $p = 2$ and primality.** In `TR01-095`, Corollary 21 asks for a divisor $q > 1$ of $p-1$, which implicitly requires $p \ge 3$ (while Section 6.2 Theorem 18 explicitly takes $p$ prime and Proof A.6 of Theorem 20 uses a generator of $(\mathbb{Z}/p\mathbb{Z})^\times$ of order $p-1$, which exists if and only if $p$ is prime). Theorem 1 holds for $p = 2$ as well: by Definition 2 of `TR01-095`, $\mathrm{MOD}\; 1(x_1,\dots,x_n) = 1$ whenever $1 \mid \sum_{i=1}^n x_i$, which holds for every $x \in \{0,1\}^n$, so $\mathrm{MOD}\; 1 \equiv 1 \in \mathrm{AC}^0 \subseteq \mathrm{AC}^0[2m]$. Henceforth assume $p \ge 3$ is an odd prime.

---

## 2. Proof of Theorem 1

Fix an odd prime $p \ge 3$ and a positive integer $m \ge 1$, and assume $\sharp\mathrm{AC}^0[m]$ is closed under division by $p$.

### Step 1: Primitive-root exponential and exact residue modulo $p$ in $\mathrm{DiffAC}^0[m]$

Because $p$ is an odd prime, the multiplicative group $(\mathbb{Z}/p\mathbb{Z})^\times$ is cyclic of order $p-1 \ge 2$. Pick a fixed primitive root (generator) $b \in \{2, \dots, p-1\}$ modulo $p$, so that $\mathrm{ord}_p(b) = p-1$ and $b^s \equiv 1 \pmod p \iff (p-1) \mid s$ for all $s \in \mathbb{N}$. Define $b' := b - 1 \in \{1, \dots, p-2\}$.

For each input length $n \ge 1$ and $x = (x_1, \dots, x_n) \in \{0,1\}^n$, consider
$$g_n(x) := \prod_{i=1}^n (1 + b' x_i) = (1 + b')^{\sum_{i=1}^n x_i} = b^{\sum_{i=1}^n x_i}.$$
Each factor $1 + b' x_i = 1 + \underbrace{x_i + \dots + x_i}_{b' \text{ terms}}$ is computed by an addition gate of constant fan-in $b' + 1 \le p - 1$, and their product is a single multiplication gate of fan-in $n$. Hence the family $g = \{g_n\}$ has depth $2$ and size $O(np)$, so $g \in \sharp\mathrm{AC}^0 \subseteq \sharp\mathrm{AC}^0[m]$. (This is the same function $g$ used in `TR01-095`, Appendix A.6.)

By the hypothesis that $\sharp\mathrm{AC}^0[m]$ is closed under division by $p$, the integer quotient function
$$q(x) := \left\lfloor \frac{g(x)}{p} \right\rfloor$$
belongs to $\sharp\mathrm{AC}^0[m]$. Multiplying $q(x)$ by the fixed constant $p$ adds one addition gate of constant fan-in $p$ ($p \cdot q(x) = \sum_{t=1}^p q(x)$), so $p \cdot q \in \sharp\mathrm{AC}^0[m]$. By Definition 6 (`TR01-095`, p. 5), their difference
$$r(x) := g(x) - p \cdot \left\lfloor \frac{g(x)}{p} \right\rfloor = (b^{\sum_{i=1}^n x_i} \bmod p)$$
belongs to $\mathrm{DiffAC}^0[m]$. Since $\gcd(b, p) = 1$, we have $r(x) \in \{1, 2, \dots, p-1\}$ for all $x \in \{0,1\}^n$, and by $\mathrm{ord}_p(b) = p-1$,
$$r(x) = 1 \iff b^{\sum_{i=1}^n x_i} \equiv 1 \pmod p \iff (p-1) \mid \sum_{i=1}^n x_i \iff x \in \mathrm{MOD}\; (p-1). \tag{1}$$

### Step 2: Binary bit extraction via Choose Closure and Lucas' Theorem

Let $L := \lfloor \log_2(p-1) \rfloor \ge 1$. Notice that $L$ is a fixed constant depending only on $p$ and independent of the input length $n$. Every integer $z \in \{1, \dots, p-1\}$ lies in $[1, 2^{L+1}-1]$ and therefore is uniquely determined by its $L+1$ binary digits $\mathrm{bit}_0(z), \dots, \mathrm{bit}_L(z) \in \{0,1\}$, where $z = \sum_{j=0}^L \mathrm{bit}_j(z) 2^j$.

For each fixed $j \in \{0, 1, \dots, L\}$, set $k_j := 2^j \in \mathbb{N}^+$ and define
$$h_j(x) := \binom{r(x)}{2^j}.$$
By **Theorem 22** of `TR01-095` (Section 6.3, p. 10), $\mathrm{DiffAC}^0[m]$ is closed under the choose operation $f \mapsto \binom{f}{k}$ for every fixed constant $k \in \mathbb{N}^+$. (For complete self-containment, Appendix A below gives a standalone proof of Theorem 22 for both $\sharp\mathrm{AC}^0[m]$ and $\mathrm{DiffAC}^0[m]$ without relying on external references.) Consequently,
$$h_j \in \mathrm{DiffAC}^0[m] \qquad \text{for every } j \in \{0, 1, \dots, L\}. \tag{2}$$

By **Lucas' Theorem modulo $2$**, for every non-negative integer $z = \sum_{i \ge 0} \mathrm{bit}_i(z) 2^i$ and every $j \ge 0$ (whose binary representation has $1$ in position $j$ and $0$ in all positions $i \neq j$),
$$\binom{z}{2^j} \equiv \binom{\mathrm{bit}_j(z)}{1} \prod_{i \neq j} \binom{\mathrm{bit}_i(z)}{0} \equiv \mathrm{bit}_j(z) \pmod 2.$$
Since $r(x) \in \{1, \dots, p-1\} \subseteq \mathbb{N}$, we have $h_j(x) \in \mathbb{N}$ and
$$(h_j(x) \bmod 2) = \mathrm{bit}_j(r(x)) \qquad \text{for all } x \in \{0,1\}^n,\ 0 \le j \le L. \tag{3}$$

### Step 3: Placing every binary bit of $r(x)$ in $\mathrm{AC}^0[2m]$

For each $j \in \{0, \dots, L\}$, let $B_j \subseteq \{0,1\}^*$ be the language whose characteristic function is $\ell_j(x) := \mathrm{bit}_j(r(x)) = h_j(x) \bmod 2$. By Definition 7 (`TR01-095`, p. 5) and (2)–(3),
$$B_j \in \mathrm{LowOrdDiffAC}^0[m] \qquad \text{for every } j \in \{0, 1, \dots, L\}.$$
By **Theorem 5** (`TR01-095`, p. 6),
$$\mathrm{LowOrdDiffAC}^0[m] = \mathrm{LowOrd}\sharp\mathrm{AC}^0[m] \subseteq \mathrm{AC}^0[2, m]$$
(when $m$ is odd; and when $m$ is even, Theorem 5 states all classes in the chain coincide with $\mathrm{AC}^0[m] = \mathrm{AC}^0[2, m]$). Moreover, by the standard Boolean modular-gate collapse cited in the proof of **Theorem 9** (`TR01-095`, p. 8, citing `[9, Proposition 1]`),
$$\mathrm{AC}^0[2, m] = \mathrm{AC}^0[2m] \qquad \text{for all } m \in \mathbb{N}^+.$$
(Specifically, any $\mathrm{AC}^0[2, m]$ circuit is simulated by replacing $\mathrm{MOD}\; 2$ and $\mathrm{MOD}\; m$ gates by $\mathrm{MOD}\; 2m$ gates via padding/repeating inputs by factors $m$ and $2$, respectively.) Therefore, for every $j \in \{0, \dots, L\}$, there is an $\mathrm{AC}^0[2m]$ circuit family $\{C^{(j)}_n\}_{n \ge 1}$ computing $\ell_j(x) = \mathrm{bit}_j(r(x))$.

### Step 4: Recognizing $r(x) = 1$ in $\mathrm{AC}^0[2m]$

An integer $r(x) \in \{1, \dots, p-1\}$ equals $1$ if and only if $\mathrm{bit}_0(r(x)) = 1$ and $\mathrm{bit}_j(r(x)) = 0$ for all $j \in \{1, \dots, L\}$. Combining (1) and Step 3, for all $x \in \{0,1\}^n$,
$$\chi_{\mathrm{MOD}\; (p-1)}(x) = 1 \iff \ell_0(x) \land \bigwedge_{j=1}^L \neg \ell_j(x).$$
Notice that each negation $\neg \ell_j(x)$ can be computed inside $\mathrm{AC}^0[2m]$ either via De Morgan negation propagation (Footnote 2 of `TR01-095`, p. 4, since $L+1$ is constant so depth does not increase and size scales by at most $O(\log p)$) or directly by a single $\mathrm{MOD}\; 2m$ gate
$$\neg \ell_j(x) = \mathrm{MOD}\; 2m\big(\ell_j(x),\, \underbrace{1, 1, \dots, 1}_{2m}\big),$$
which outputs $1$ iff $\ell_j(x) + 2m \equiv 0 \pmod{2m} \iff \ell_j(x) = 0$ (valid for all $m \ge 1$ since $2m \ge 2$). Finally, taking the $\mathrm{AND}$ of the $L+1 = O(1)$ predicates $\ell_0, \neg \ell_1, \dots, \neg \ell_L$ adds depth $1$ and $O(\log p)$ wires. The resulting circuit family has constant depth and polynomial size over $\{\mathrm{AND}, \mathrm{OR}, \mathrm{MOD}\; 2m\}$, establishing $\mathrm{MOD}\; (p-1) \in \mathrm{AC}^0[2m]$. $\blacksquare$

---

## Appendix A: Self-Contained Proof of Choose Closure (`TR01-095`, Theorem 22)

For completeness, we verify `TR01-095` Theorem 22 directly so that no step depends implicitly on external `[1, Theorem 9]`. Fix $m \in \mathbb{N}^+$ and any constant $k \in \mathbb{N}^+$.

### A.1. Closure of $\sharp\mathrm{AC}^0[m]$ under $f \mapsto \binom{f}{k}$

Let $f \in \sharp\mathrm{AC}^0[m]$ be computed by a constant-depth polynomial-size circuit family $\{C_n\}$. By **Theorem 6** (`TR01-095`, p. 7), we may assume $\{C_n\}$ is in **normal form**, meaning every $\mathrm{AMOD}\; m$ gate receives only $\{0,1\}$-valued inputs on all inputs $x \in \{0,1\}^n$.

By induction on the depth of $C_n$ (noting that there are only $O(1)$ layers), we construct for every gate $g$ of $C_n$ and every constant $0 \le r \le k$ a subcircuit computing $\binom{g}{r}$ (where $\binom{g}{0} := 1$):

1. **Inputs and constants:** If $g \in \{0, 1, x_i, \overline{x_i}\}$, then $\binom{g}{0} = 1$, $\binom{g}{1} = g$, and $\binom{g}{r} = 0$ for $r \ge 2$. If $g$ is a constant $c \in \mathbb{N}$, $\binom{c}{r}$ is a fixed constant in $\mathbb{N}$.
2. **Normal-form $\mathrm{AMOD}\; m$ gates:** If $g = \mathrm{AMOD}\; m(g_1, \dots, g_s)$, normal form guarantees $g(x) \in \{0,1\}$ on all $x$, so $\binom{g}{0} = 1$, $\binom{g}{1} = g$, and $\binom{g}{r} = 0$ for all $r \ge 2$ (`TR01-095`, p. 10).
3. **Sum gates ($g = \sum_{i=1}^s g_i$):** Comparing coefficients of $T^r$ in $(1+T)^{\sum_{i=1}^s g_i} = \prod_{i=1}^s (1+T)^{g_i}$ gives
   $$\binom{\sum_{i=1}^s g_i}{r} = \sum_{\substack{I \subseteq \{1,\dots,s\} \\ 1 \le |I| \le r}} \ \sum_{\substack{(j_i)_{i \in I} \in (\mathbb{N}^+)^I \\ \sum_{i \in I} j_i = r}} \prod_{i \in I} \binom{g_i}{j_i}.$$
   Since $r \le k = O(1)$, there are at most $\sum_{t=1}^r \binom{s}{t} = O(s^k)$ subsets $I$ and at most $2^{r-1} = O(1)$ positive compositions per $I$, each involving a product of $|I| \le k$ subcircuits $\binom{g_i}{j_i}$. This adds constant depth $2$ and polynomial size.
4. **Product gates ($g = \prod_{i=1}^s g_i$):** For $r = 1$, $\binom{g}{1} = \prod_{i=1}^s g_i$. For $2 \le r \le k$, $\binom{g}{r}$ counts $r$-element subsets $S = \{v^{(1)} <_{\mathrm{lex}} v^{(2)} <_{\mathrm{lex}} \dots <_{\mathrm{lex}} v^{(r)}\}$ of $[g_1] \times \dots \times [g_s]$ ordered lexicographically. As coordinate $i$ runs from $1$ to $s$, the equal-prefix partition of $\{v^{(1)}, \dots, v^{(r)}\}$ can refine strictly at at most $r - 1 \le k - 1$ split coordinates $1 \le i_1 < \dots < i_d \le s$ ($1 \le d \le r - 1$). Let $\mathcal{T}_r$ be the finite set (size $O_r(1) = O(1)$) of strict contiguous refinement chains $(\pi_0 \succ \pi_1 \succ \dots \succ \pi_d)$ from the single block $\pi_0 = \{\{1,\dots,r\}\}$ down to singletons $\pi_d = \{\{1\},\dots,\{r\}\}$, where at step $u \in \{1,\dots,d\}$ each block $B \in \pi_{u-1}$ splits into $c_u(B) \ge 1$ contiguous sub-blocks (at least one having $c_u(B) \ge 2$). Conditioning on the refinement chain $T \in \mathcal{T}_r$ and the split indices $1 \le i_1 < \dots < i_d \le s$:
   - at split coordinate $i = i_u$, the coordinates of elements in $B \in \pi_{u-1}$ are equal within each sub-block and strictly increasing across the $c_u(B)$ sub-blocks, giving $\prod_{B \in \pi_{u-1}} \binom{g_{i_u}}{c_u(B)}$ choices;
   - at any non-split coordinate $i \in (i_u, i_{u+1})$ (putting $i_0 = 0, i_{d+1} = s+1$), the $|\pi_u|$ active blocks have already diverged lexicographically, so each block chooses any value in $[g_i]$ independently, giving $g_i^{|\pi_u|}$ choices.
   Summing over $T \in \mathcal{T}_r$ and the $\binom{s}{d} \le s^{r-1}$ split index tuples $(i_1,\dots,i_d)$ expresses $\binom{\prod_{i=1}^s g_i}{r}$ purely using $+$, $*$, and $\{\binom{g_i}{c} : 1 \le c \le r\}$, adding constant depth $2$ and $O(s^k)$ size.

Because the original circuit has constant depth $D = O(1)$ and each inductive layer adds constant depth $O(1)$ and multiplies size by $O(\mathrm{poly}(n))$ (since $k = O(1)$), the resulting circuit for $\binom{f}{k}$ lies in $\sharp\mathrm{AC}^0[m]$.

### A.2. Closure of $\mathrm{DiffAC}^0[m]$ under $f \mapsto \binom{f}{k}$

Suppose $f = f_1 - f_2$ with $f_1, f_2 \in \sharp\mathrm{AC}^0[m]$ (taking values in $\mathbb{N}$). Expanding $(1+T)^{f_1 - f_2} = (1+T)^{f_1} (1+T)^{-f_2}$ in $\mathbb{Z}[[T]]$ and extracting the coefficient of $T^k$ yields Vandermonde's signed identity (valid for all $u, v \in \mathbb{N}$ and $k \in \mathbb{N}^+$, since both sides are degree-$k$ polynomials in $u, v$ agreeing for $u - v \ge k$):
$$\binom{f_1 - f_2}{k} = \sum_{a=0}^k (-1)^{k-a} \binom{f_1}{a} \binom{f_2 + k - a - 1}{k - a}.$$
Put $b = k - a \in \{0, \dots, k\}$. For $b = 0$, the second factor is $\binom{f_2 - 1}{0} = 1 \in \sharp\mathrm{AC}^0[m]$; for $b \ge 1$, $f_2 + (b-1) \in \sharp\mathrm{AC}^0[m]$, so $\binom{f_2 + b - 1}{b} \in \sharp\mathrm{AC}^0[m]$ by A.1. Likewise $\binom{f_1}{a} \in \sharp\mathrm{AC}^0[m]$ for all $0 \le a \le k$. Grouping even-$b$ terms into $P(x)$ and odd-$b$ terms into $Q(x)$ gives $P, Q \in \sharp\mathrm{AC}^0[m]$ with $\binom{f}{k} = P - Q \in \mathrm{DiffAC}^0[m]$. $\blacksquare$
