# Proof of Yang–Wu–Hong Conjecture 4.1: $N_{F_{l, e}^n} = \operatorname{wt}(F_{l, e}^n)$ for All $l \ge 5$

**Target:** Liping Yang, Rongjun Wu, and Shaofang Hong, *"Nonlinearity of quartic rotation symmetric Boolean functions"* (`arXiv:1212.1611v2 [cs.IT]`, Dec 2012; *Southeast Asian Bull. Math.* 37 (2013), 951–961), Section 4, Conjecture 4.1 (`main.tex`, ll. 668–687). *(Prior art: Yang, Hong, and Xu, *AIMS Math.* 5(5):4581–4595, 2020, `DOI:10.3934/math.2020294`, previously proved the cases $5 \le l \le 7$; the proof below uniformly establishes all $l \ge 5$, including all $l \ge 8$.)*

For integers $e \ge 1$, $l \ge 2$, and $n \ge 1$, define the Boolean function $F_{l, e}^n : \mathbb{F}_2^n \to \mathbb{F}_2$ by
$$F_{l, e}^n(x_0, \dots, x_{n-1}) := \sum_{i=0}^{n-1} \prod_{t=0}^{l-1} x_{(i + te) \bmod n} \pmod 2.$$
Its Walsh–Hadamard transform is $\widehat{F}(a) := \sum_{x \in \mathbb{F}_2^n} (-1)^{F(x) + a \cdot x}$ (for $a \in \mathbb{F}_2^n$), so $\operatorname{wt}(F) = 2^{n-1} - \frac{1}{2}\widehat{F}(0^n)$ and the nonlinearity is $N_F := \min_{a \in \mathbb{F}_2^n} d(F, l_a) = 2^{n-1} - \frac{1}{2}\max_{a \in \mathbb{F}_2^n} \widehat{F}(a)$ (and for affine approximations, $N_F^{\mathrm{aff}} := \min_{a \in \mathbb{F}_2^n, b \in \mathbb{F}_2} d(F, l_a + b) = 2^{n-1} - \frac{1}{2}\max_{a \in \mathbb{F}_2^n} |\widehat{F}(a)|$).

## Theorem

Let $l \ge 5$, $e \ge 1$, and $n \ge 1$ be integers with $n \nmid e$ (so $n_0 := n / \gcd(e, n) \ge 2$). Then:
1. $\widehat{F_{l, e}^n}(0^n) > 0$;
2. $|\widehat{F_{l, e}^n}(a)| < \widehat{F_{l, e}^n}(0^n)$ for every $a \in \mathbb{F}_2^n \setminus \{0^n\}$.

In particular, $N_{F_{l, e}^n} = N_{F_{l, e}^n}^{\mathrm{aff}} = \operatorname{wt}(F_{l, e}^n)$.

*(Remark on the degenerate case $n \mid e$: when $n \mid e$, every monomial reduces to $x_i^l = x_i$ in $\mathbb{F}_2[x]/(x_i^2 - x_i)$, so $F_{l, e}^n(x) = \sum_{i=0}^{n-1} x_i$ is linear, giving $N_{F_{l,e}^n} = 0 \neq 2^{n-1} = \operatorname{wt}(F_{l,e}^n)$; thus $n \nmid e$ is implicitly required in Conjecture 4.1, just as in Theorem 1.2 for $l = 4$ and in `[ZGFL]` for $l = 3$. Our proof below also handles every $n_0 \in \{2, \dots, l-1\}$ and every $n_0 \ge l$.)*

---

## Proof

The proof is completely elementary and self-contained.

### Step 1: Reduction to $e = 1$

Let $g := \gcd(e, n)$ and $n_0 := n / g \ge 2$. Write $e = g e'$ with $\gcd(e', n_0) = 1$. The residue classes modulo $n$ partition into $g$ disjoint cosets of the subgroup $\langle e \rangle = g\mathbb{Z}_n$, each ordered as $(c,\, c + e,\, c + 2e,\, \dots,\, c + (n_0 - 1)e) \pmod n$ for $c \in \{0, \dots, g - 1\}$. Relabeling variables along each coset as $y^{(c)}_j := x_{(c + je) \bmod n}$ ($0 \le j < n_0$) gives a decomposition into $g$ variable-disjoint copies:
$$F_{l, e}^n(x) = \sum_{c=0}^{g-1} H\bigl(y^{(c)}_0, \dots, y^{(c)}_{n_0 - 1}\bigr) \pmod 2, \qquad H(y_0, \dots, y_{n_0 - 1}) := \sum_{j=0}^{n_0 - 1} \prod_{t=0}^{l-1} y_{(j + t) \bmod n_0} \pmod 2.$$
By multiplicativity of the Walsh–Hadamard transform on disjoint variable blocks, writing $a$ in the same coordinates as $(a^{(0)}, \dots, a^{(g-1)})$,
$$\widehat{F_{l, e}^n}(a) = \prod_{c=0}^{g-1} \widehat{H}\bigl(a^{(c)}\bigr).$$
Therefore, to prove (1) and (2) for $F_{l, e}^n$, it suffices to prove $\widehat{H}(0^{n_0}) > 0$ and $|\widehat{H}(b)| < \widehat{H}(0^{n_0})$ for all $b \in \mathbb{F}_2^{n_0} \setminus \{0^{n_0}\}$!

*(Check: if $a \neq 0^n$, then at least one block $a^{(c)} \neq 0^{n_0}$, so $|\widehat{H}(a^{(c)})| < \widehat{H}(0^{n_0})$ while $|\widehat{H}(a^{(c')})| \le \widehat{H}(0^{n_0})$ for all $c'$, giving $|\widehat{F_{l,e}^n}(a)| < \widehat{H}(0^{n_0})^g = \widehat{F_{l,e}^n}(0^n)$.)*

- **Subcase $2 \le n_0 \le l - 1$:** Since $l > n_0$, for every $j \in \{0, \dots, n_0 - 1\}$ the $l$ consecutive residues $(j + t) \bmod n_0$ ($0 \le t < l$) cover all of $\{0, \dots, n_0 - 1\}$. Because $y_r^2 = y_r$ in Boolean arithmetic, every summand equals $y_0 y_1 \cdots y_{n_0 - 1}$, so $H(y) = n_0 \cdot y_0 \cdots y_{n_0 - 1} \pmod 2$.
  - If $n_0$ is even: $H \equiv 0$, so $\widehat{H}(0^{n_0}) = 2^{n_0} > 0$ and $\widehat{H}(b) = 0 < 2^{n_0}$ for all $b \neq 0^{n_0}$.
  - If $n_0$ is odd (so $n_0 \ge 3$): $H(y) = y_0 \cdots y_{n_0 - 1}$ vanishes everywhere except $y = 1^{n_0}$, so $\widehat{H}(0^{n_0}) = 2^{n_0} - 2 \ge 6$, while for every $b \neq 0^{n_0}$,
    $$\widehat{H}(b) = \sum_{y \in \mathbb{F}_2^{n_0}} (-1)^{b \cdot y} - 2(-1)^{b \cdot 1^{n_0}} = -2(-1)^{b \cdot 1^{n_0}} \in \{-2, +2\},$$
    so $|\widehat{H}(b)| = 2 < 6 \le \widehat{H}(0^{n_0})$.

Assume henceforth that $n_0 \ge l$ (writing $n$ in place of $n_0$ for brevity), so $H = F_{l, 1}^n$.

---

### Step 2: Small Cyclic Lengths $l \le n \le 2l - 2$

For any $a \in \mathbb{F}_2^n \setminus \{0^n\}$, by cyclic symmetry we may assume $a_0 = 1$. Pair each $x \in \mathbb{F}_2^n$ with $x \oplus e_0$ (flipping coordinate $x_0$, restricting to $x_0 = 0$). Since $a_0 = 1$, $(-1)^{a \cdot (x \oplus e_0)} = -(-1)^{a \cdot x}$, so the pair sums to $0$ whenever $F_{l,1}^n(x) = F_{l,1}^n(x \oplus e_0)$ and to $\pm 2$ whenever $\partial_0 F_{l,1}^n(x) := F_{l,1}^n(x \oplus e_0) \oplus F_{l,1}^n(x) = 1$.

Now $\partial_0 F_{l,1}^n(x) = 1$ implies that at least one of the $l$ monomials containing $x_0$ (namely $i \equiv -(l-1), \dots, 0 \pmod n$, all distinct since $n \ge l$) has all $l - 1$ variables other than $x_0$ equal to $1$. By a union bound over these $l$ monomials (each fixing $l - 1$ distinct coordinates among $x_1, \dots, x_{n-1}$),
$$\bigl|\widehat{F_{l,1}^n}(a)\bigr| \le 2 \cdot \#\bigl\{x \in \mathbb{F}_2^n : x_0 = 0,\ \partial_0 F_{l,1}^n(x) = 1\bigr\} \le 2 \cdot l \cdot 2^{n - l} = \frac{2l}{2^l} \cdot 2^n.$$
On the other hand, $\operatorname{wt}(F_{l,1}^n) \le \sum_{i=0}^{n-1} \#\{x \in \mathbb{F}_2^n : x_i = \dots = x_{(i+l-1)\bmod n} = 1\} = n \cdot 2^{n - l}$, so
$$\widehat{F_{l,1}^n}(0^n) = 2^n - 2\operatorname{wt}(F_{l,1}^n) \ge \left(1 - \frac{2n}{2^l}\right) 2^n.$$
Since $n \le 2l - 2$, we have $2n + 2l \le 6l - 4$. For all $l \ge 5$, we have $6l - 4 < 2^l$ (base case $l = 5$: $26 < 32$; induction step: $6(l+1) - 4 = (6l - 4) + 6 < 2^l + 2^l = 2^{l+1}$ since $6 < 32 \le 2^l$). Hence $2n < 2^l$ (giving $\widehat{F_{l,1}^n}(0^n) > 0$) and $\frac{2l}{2^l} < 1 - \frac{2n}{2^l}$ (giving $|\widehat{F_{l,1}^n}(a)| < \widehat{F_{l,1}^n}(0^n)$ for all $a \neq 0^n$).

---

### Step 3: Open-Chain Recurrence and Growth Bounds

Fix $l \ge 5$ and define
$$\rho_l := 2 - 2^{2-l}, \qquad c_l := \frac{1}{\rho_l - 1}.$$
Note that since $l \ge 5$, we have $\frac{15}{8} \le \rho_l < 2$ and $1 < c_l \le \frac{8}{7}$.

For every integer $m \ge 0$ and every $y = (y_0, \dots, y_{m-1}) \in \mathbb{F}_2^m$, define the open-chain Boolean function
$$F_{\mathrm{open}}(y) := \sum_{i=0}^{m-l} y_i y_{i+1} \cdots y_{i+l-1} \pmod 2$$
(the empty sum $0$ whenever $m < l$). For any $a \in \mathbb{F}_2^m$, define the open-chain, one-end-pinned, and two-end-pinned Walsh sums:
$$\begin{aligned}
h(a) &:= \sum_{y \in \mathbb{F}_2^m} (-1)^{F_{\mathrm{open}}(y) + a \cdot y}, & g_m &:= h(0^m), \\
S_R(a) &:= \sum_{y \in \mathbb{F}_2^m} (-1)^{F_{\mathrm{open}}(1^{l-1}, y) + a \cdot y}, & S_m &:= S_R(0^m), \\
S_L(a) &:= \sum_{y \in \mathbb{F}_2^m} (-1)^{F_{\mathrm{open}}(y, 1^{l-1}) + a \cdot y}, & U(a) &:= \sum_{y \in \mathbb{F}_2^m} (-1)^{F_{\mathrm{open}}(1^{l-1}, y, 1^{l-1}) + a \cdot y}.
\end{aligned}$$
By string reversal, $S_L(a) = S_R(a^{\mathrm{rev}})$. Note that for $m = 0$ (the empty word $\emptyset$), $g_0 = S_0 = 1$ and $|h(\emptyset)| = |S_R(\emptyset)| = |S_L(\emptyset)| = |U(\emptyset)| = 1$.

**Lemma 1.** For every $l \ge 5$:
1. $(2 / \rho_l)^{l-1} \le 2$ (and in fact $(2 / \rho_l)^{l-1} < \frac{3}{2} < \rho_l$);
2. For all $m \ge 0$, $g_m > 0$ and $0 \le S_m \le g_m$;
3. For all $m \ge 1$, $\rho_l\, g_{m-1} \le g_m \le 2 g_{m-1}$.

*Proof.*
For (1): Since $l \ge 5$, write $x := 2^{1-l} \le \frac{1}{16}$. Then $\frac{2}{\rho_l} = \frac{1}{1 - x} = 1 + \frac{x}{1 - x} \le 1 + \frac{16}{15} x \le \exp\!\bigl(\frac{16}{15} x\bigr)$. Thus
$$\left(\frac{2}{\rho_l}\right)^{l-1} \le \exp\!\left(\frac{16}{15} \cdot \frac{l - 1}{2^{l-1}}\right).$$
Since $t \mapsto t / 2^t$ is strictly decreasing for integers $t \ge 2$ (as $\frac{t+1}{2t} \le \frac{3}{4} < 1$), for all $l \ge 5$ we have $\frac{l-1}{2^{l-1}} \le \frac{4}{16} = \frac{1}{4}$, so $\frac{16}{15} \cdot \frac{l-1}{2^{l-1}} \le \frac{4}{15} < \frac{1}{3}$. Since $e < 3 < \frac{27}{8} = \left(\frac{3}{2}\right)^3$, we obtain $(2/\rho_l)^{l-1} \le e^{1/3} < \frac{3}{2} < \frac{15}{8} \le \rho_l < 2$.

For (2) and (3): First observe two exact recurrences.
- For every $m \ge 1$, split $S_m$ on $y_0 = 0$ vs. $y_0 = 1$: when $y_0 = 0$, no $l$-block of $1$s contains $y_0$ and the prefix $1^{l-1}$ has length $< l$, leaving $F_{\mathrm{open}}(y_1, \dots, y_{m-1})$ (summing to $g_{m-1}$); when $y_0 = 1$, the first $l$-block $(1^{l-1}, 1)$ equals $1$ and the remaining $l$-blocks equal $F_{\mathrm{open}}(1^{l-1}, y_1, \dots, y_{m-1})$ (summing to $-S_{m-1}$). Hence
  $$S_m = g_{m-1} - S_{m-1} \qquad (m \ge 1).$$
- For every $m \ge l$, write $g_m = \sum_{x' \in \mathbb{F}_2^{m-1}} \bigl((-1)^{F_{\mathrm{open}}(0, x')} + (-1)^{F_{\mathrm{open}}(1, x')}\bigr)$. Since $F_{\mathrm{open}}(0, x') = F_{\mathrm{open}}(x')$, and $F_{\mathrm{open}}(1, x')$ differs from $F_{\mathrm{open}}(x')$ in the single monomial $x_0 x'_0 \cdots x'_{l-2}$ (which equals $1$ iff $x'_{0..l-2} = 1^{l-1}$),
  $$2 g_{m-1} - g_m = \sum_{x' \in \mathbb{F}_2^{m-1}} \Bigl((-1)^{F_{\mathrm{open}}(x')} - (-1)^{F_{\mathrm{open}}(1, x')}\Bigr) = 2 \sum_{y \in \mathbb{F}_2^{m-l}} (-1)^{F_{\mathrm{open}}(1^{l-1}, y)} = 2 S_{m-l},$$
  so $g_m = 2 g_{m-1} - 2 S_{m-l}$ for all $m \ge l$.

We now prove (2) and (3) by strong induction on $m \ge 0$.
- For $0 \le m \le l - 1$: $F_{\mathrm{open}} \equiv 0$, so $g_m = 2^m > 0$ (and $g_m = 2 g_{m-1} \ge \rho_l g_{m-1}$ for $m \ge 1$). Also $S_0 = 1 = g_0$, and for $1 \le m \le l - 1$, $S_m = g_{m-1} - S_{m-1}$ with $0 \le S_{m-1} \le g_{m-1}$ implies $0 \le S_m \le g_{m-1} < g_m$.
- For $m = l$: $S_0 = 1 = g_0$, so $g_l = 2 g_{l-1} - 2 = (2 - 2^{2-l}) 2^{l-1} = \rho_l\, g_{l-1} \le 2 g_{l-1}$ (and $g_l > 0$). Also $S_l = g_{l-1} - S_{l-1}$ with $0 \le S_{l-1} \le g_{l-1}$ yields $0 \le S_l \le g_{l-1} < g_l$.
- For $m \ge l + 1$: By IH(2), $0 \le S_{m-l} \le g_{m-l}$, so $g_m = 2 g_{m-1} - 2 S_{m-l} \le 2 g_{m-1}$. Moreover, since $m - l \ge 1$, the recurrence $S_{m-l} = g_{m-l-1} - S_{m-l-1}$ and IH(2) ($S_{m-l-1} \ge 0$) give the sharper bound $S_{m-l} \le g_{m-l-1}$. By IH(3) applied $l$ times, $g_{m-1} \ge \rho_l^{l} g_{m-l-1}$, so $S_{m-l} \le \rho_l^{-l} g_{m-1}$. Therefore
  $$g_m \ge \bigl(2 - 2\rho_l^{-l}\bigr) g_{m-1} = \left(2 - 2^{2-l} \cdot \frac{(2/\rho_l)^{l-1}}{\rho_l}\right) g_{m-1} > \bigl(2 - 2^{2-l}\bigr) g_{m-1} = \rho_l\, g_{m-1} > 0,$$
  using $(2 / \rho_l)^{l-1} < \rho_l$ from (1). Finally, $S_m = g_{m-1} - S_{m-1}$ with $0 \le S_{m-1} \le g_{m-1}$ (IH(2)) yields $0 \le S_m \le g_{m-1} < g_m$. $\square$

---

### Step 4: The Key Constant $\Sigma_l < \frac{1}{2}$ and the Decoupling Bound

Define $\phi_l : \{0, 1, \dots, l - 1\} \to \mathbb{R}_{>0}$ by
$$\phi_l(p) := \begin{cases} 2^{-p} & \text{if } 0 \le p \le l - 2, \\ c_l\, \rho_l^{-(l-1)} & \text{if } p = l - 1, \end{cases}$$
and define the finite sum
$$\Sigma_l := \sum_{\substack{0 \le p, q \le l - 1 \\ p + q \ge l - 1,\; p + q \equiv l - 1 \pmod 2}} \phi_l(p)\, \phi_l(q).$$

**Lemma 2.** For every integer $l \ge 5$, we have $\Sigma_l < \frac{1}{2}$.

*Proof.* Split $\Sigma_l$ into three parts according to whether $p, q \le l - 2$, exactly one of $p, q$ equals $l - 1$, or $p = q = l - 1$:
- For $l = 5$: $\rho_5 = \frac{15}{8}$, $c_5 = \frac{8}{7}$, $\phi_5(p) = 2^{-p}$ ($0 \le p \le 3$), $\phi_5(4) = \frac{8}{7}\left(\frac{8}{15}\right)^4$. The surviving pairs $(p, q)$ with $p + q \in \{4, 6, 8\}$ are:
  - $p, q \le 3$: $(1,3), (2,2), (3,1)$ ($s = 4$) and $(3,3)$ ($s = 6$), summing to $3 \cdot 2^{-4} + 2^{-6} = \frac{13}{64}$.
  - one of $p, q$ equal to $4$: $(4, 0), (4, 2), (0, 4), (2, 4)$, summing to $2 \phi_5(4) (1 + \frac{1}{4}) = \frac{5}{2} \cdot \frac{8}{7}\left(\frac{8}{15}\right)^4 = \frac{20}{7} \cdot \frac{4096}{50625} = \frac{16384}{70875}$.
  - $(p, q) = (4, 4)$: $\phi_5(4)^2 = \left(\frac{8}{7}\right)^2\left(\frac{8}{15}\right)^8 = \frac{1073741824}{125581640625}$.
  Hence
  $$\Sigma_5 < \frac{13}{64} + \frac{16384}{70875} + \frac{1}{100} < \frac{21}{100} + \frac{24}{100} + \frac{1}{100} = \frac{46}{100} < \frac{1}{2}.$$
  *(Check: $13 \cdot 100 = 1300 < 1344 = 21 \cdot 64$; $16384 \cdot 100 = 1638400 < 1701000 = 24 \cdot 70875$; and $100 \cdot 1073741824 = 107374182400 < 125581640625$!)*
- For $l \ge 6$: Since $\rho_l \ge \frac{15}{8}$ and $c_l \le \frac{8}{7}$, we have $\phi_l(l - 1) \le \frac{8}{7}\left(\frac{8}{15}\right)^{l-1}$.
  - For $p, q \le l - 2$: for each $s = p + q \in \{l - 1, l + 1, \dots, 2l - 4\}$, there are at most $l - 2$ pairs $(p, q)$, so the contribution is at most
    $$(l - 2) \sum_{t=0}^\infty 2^{-(l - 1 + 2t)} = \frac{4(l - 2)}{3 \cdot 2^{l - 1}}.$$
    For $l \ge 6$, this sequence is strictly decreasing (ratio $\frac{l - 1}{2(l - 2)} \le \frac{5}{8} < 1$), so it is at most its value at $l = 6$: $\frac{4 \cdot 4}{3 \cdot 32} = \frac{1}{6}$.
  - For $p = l - 1, 0 \le q \le l - 2$ (and symmetrically $q = l - 1$): since $(l - 1) + q \equiv l - 1 \pmod 2$ means $q \equiv 0 \pmod 2$ (even $q$), $\sum_q 2^{-q} \le \sum_{t=0}^\infty 2^{-2t} = \frac{4}{3}$, so the contribution is at most
    $$2 \cdot \frac{4}{3} \cdot \frac{8}{7} \left(\frac{8}{15}\right)^{l-1} \le \frac{64}{21} \left(\frac{8}{15}\right)^5 = \frac{64 \cdot 32768}{21 \cdot 759375} = \frac{2097152}{15946875} < \frac{1}{7}.$$
    *(Check: $7 \cdot 2097152 = 14680064 < 15946875$!)*
  - For $p = q = l - 1$: $\phi_l(l - 1)^2 \le \left(\frac{8}{7}\right)^2\left(\frac{8}{15}\right)^{10} < \left(\frac{1}{7}\right)^2 = \frac{1}{49} < \frac{1}{12}$ (since $\frac{8}{7}(8/15)^5 < \frac{1}{7}$: $8 \cdot 32768 = 262144 < 759375$!).
  Summing yields
  $$\Sigma_l < \frac{1}{6} + \frac{1}{7} + \frac{1}{12} = \frac{14 + 12 + 7}{84} = \frac{33}{84} < \frac{1}{2}. \qquad \square$$

*(Useful consequence of Lemma 1(1): for every $0 \le p \le l - 2$ and every $l \ge 5$, $\rho_l^{-(p+1)} \le 2^{-p} = \phi_l(p)$. Indeed, $(2 / \rho_l)^p \le (2 / \rho_l)^{l-1} < \rho_l$ by Lemma 1(1), which rearranges to $2^p < \rho_l^{p+1}$.)*

**Lemma 3 (Decoupling bound for an open chain with a marked coordinate).**
Fix $l \ge 5$. For every $m \ge 0$ and every $a \in \mathbb{F}_2^m$:
1. $|h(a)| \le g_m$;
2. $|S_R(a)| \le c_l\, g_m$ and $|S_L(a)| \le c_l\, g_m$;
3. $|U(a)| \le c_l^2\, g_m$.

*Proof.* We first note the general geometric-sum inequality: for every $m \ge 0$, using $g_k \le \rho_l^{-(m - k)} g_m$ (Lemma 1(3)) and $1 \le \frac{1}{\rho_l - 1}$ (since $\rho_l < 2$),
$$1 + \sum_{k=0}^{m-1} g_k = g_0 + \sum_{k=0}^{m-1} g_k \le g_m \left(\rho_l^{-m} + \sum_{j=1}^{m} \rho_l^{-j}\right) \le g_m \left(\frac{\rho_l^{-m}}{\rho_l - 1} + \sum_{j=1}^{m} \rho_l^{-j}\right) = g_m \sum_{j=1}^{\infty} \rho_l^{-j} = c_l\, g_m.$$
*(At $m = 0$, the LHS is $1 = g_0 < c_l g_0$ directly.)*

Now suppose (1) holds for all lengths $m' < m$. Then:
- **Proof of (2) at length $m$:** If $m = 0$, $|S_R(\emptyset)| = 1 < c_l g_0$. If $m \ge 1$, partition $y \in \mathbb{F}_2^m$ into $y = 1^m$ (contributing $\pm 1$) and those with first zero at $j \in \{0, \dots, m - 1\}$ (so $y_0 = \dots = y_{j-1} = 1$, $y_j = 0$, completely decoupling the suffix $y_{j+1..m-1}$ of length $m - 1 - j < m$ from $1^{l-1}$!). By (1) on each suffix,
  $$|S_R(a)| \le 1 + \sum_{j=0}^{m-1} |h(a_{j+1..m-1})| \le 1 + \sum_{k=0}^{m-1} g_k \le c_l\, g_m.$$
  By reversal, $|S_L(a)| = |S_R(a^{\mathrm{rev}})| \le c_l\, g_m$ as well.
- **Proof of (3) at length $m$:** If $m = 0$, $|U(\emptyset)| = 1 < c_l^2 g_0$. If $m \ge 1$, partition $y \in \mathbb{F}_2^m$ into $y = 1^m$ (contributing $\pm 1$) and those with first zero at $j \in \{0, \dots, m - 1\}$ (so $y_j = 0$ decouples the suffix $(y_{j+1..m-1}, 1^{l-1})$, yielding $\pm S_L(a_{j+1..m-1})$ of length $m - 1 - j < m$). By (2) at lengths $< m$ and $c_l > 1$,
  $$|U(a)| \le 1 + \sum_{j=0}^{m-1} c_l\, g_{m-1-j} \le c_l \left(1 + \sum_{k=0}^{m-1} g_k\right) \le c_l^2\, g_m.$$

We now prove (1) for all $m \ge 0$ by strong induction on $m$. For $0 \le m \le l - 1$, $F_{\mathrm{open}} \equiv 0$, so $h(0^m) = 2^m = g_m$ and $h(a) = 0 \le g_m$ for $a \neq 0^m$. For $m \ge l$, assume (1) holds for all $m' < m$ (hence (2) and (3) hold for all $m' \le m$). If $a = 0^m$, then $h(0^m) = g_m$.

If $a \neq 0^m$, choose any index $r \in \{0, \dots, m - 1\}$ with $a_r = 1$. Pair $y$ with $y \oplus e_r$ (restricting to $y_r = 0$):
$$h(a) = \sum_{\substack{y \in \mathbb{F}_2^m :\, y_r = 0 \\ \partial_r F_{\mathrm{open}}(y) = 1}} 2 (-1)^{F_{\mathrm{open}}(y) + a \cdot y}.$$
Partition the assignments $y$ with $y_r = 0$ according to $(p, q) \in \{0, \dots, \min(r, l - 1)\} \times \{0, \dots, \min(m - 1 - r, l - 1)\}$ defined as follows:
- $p$ is the number of consecutive $1$s immediately to the left of $r$, capped at $l - 1$: so $y_{r-p..r-1} = 1^p$, and if $p < \min(r, l - 1)$ then $y_{r-p-1} = 0$;
- $q$ is the number of consecutive $1$s immediately to the right of $r$, capped at $l - 1$: so $y_{r+1..r+q} = 1^q$, and if $q < \min(m - 1 - r, l - 1)$ then $y_{r+q+1} = 0$.

An $l$-block $B = \{t, \dots, t + l - 1\} \subseteq \{0, \dots, m - 1\}$ containing $r$ consists of $u := r - t$ positions left of $r$ and $v := l - 1 - u$ positions right of $r$; all $l - 1$ positions of $B \setminus \{r\}$ equal $1$ iff $u \le p$ and $l - 1 - u \le q$, i.e. $\max(0, l - 1 - q) \le u \le \min(l - 1, p)$. The number of such blocks is $\max(0, p + q - l + 2)$ (notice automatically $u \le p \le r$ and $v = l - 1 - u \le q \le m - 1 - r$, so every counted block lies inside $\{0, \dots, m - 1\}$!). Thus $\partial_r F_{\mathrm{open}}(y) = 1$ iff $p + q \ge l - 1$ and $p + q \equiv l - 1 \pmod 2$.

Fix any such $(p, q)$. Because $y_r = 0$, the left variables $(y_0, \dots, y_{r-1})$ and right variables $(y_{r+1}, \dots, y_{m-1})$ completely decouple, so the contribution of class $(p, q)$ factors as $2 \cdot \sigma_{p, q} \cdot L_p \cdot R_q$ (with $|\sigma_{p, q}| = 1$). Bound $|L_p|$:
- If $p < l - 1$ and $p < r$: $y_{r-p-1} = 0$ decouples the remaining $r - p - 1 < m$ left variables, so $|L_p| = |h(a_{0..r-p-2})| \le g_{r - p - 1} \le \rho_l^{-(p+1)} g_r \le \phi_l(p)\, g_r$ (by IH(1), Lemma 1(3), and $\rho_l^{-(p+1)} \le 2^{-p}$).
- If $p < l - 1$ and $p = r$: all left variables are fixed to $1^r$, and $g_r = 2^r = 2^p$, so $|L_p| = 1 = 2^{-p} g_r = \phi_l(p)\, g_r$.
- If $p = l - 1$: $y_{r-l+1..r-1} = 1^{l-1}$ leaves $L_{l-1} = S_L(a_{0..r-l})$ of length $r - (l - 1) < m$, so by (2) (at length $r - l + 1 < m$) and Lemma 1(3), $|L_{l-1}| \le c_l\, g_{r - l + 1} \le c_l\, \rho_l^{-(l-1)} g_r = \phi_l(l - 1)\, g_r$.

In every case, $|L_p| \le \phi_l(p)\, g_r$. Symmetrically, $|R_q| \le \phi_l(q)\, g_{m - 1 - r}$.

Now apply the exact same $(p, q)$ partition to $g_m = \sum_{y : y_r = 0} \bigl((-1)^{F_{\mathrm{open}}(y)} + (-1)^{F_{\mathrm{open}}(y \oplus e_r)}\bigr) = 2 g_r g_{m - 1 - r} - 2 \sum_{y : y_r = 0,\, \partial_r F_{\mathrm{open}}(y) = 1} (-1)^{F_{\mathrm{open}}(y)}$! By the exact same bounds on $|L_p|$ and $|R_q|$ (for $a = 0^m$):
$$|h(a)| \le 2 \Sigma_l\, g_r\, g_{m - 1 - r} \qquad \text{and} \qquad g_m \ge 2(1 - \Sigma_l)\, g_r\, g_{m - 1 - r}.$$
By Lemma 2, $\Sigma_l < \frac{1}{2}$, so $\Sigma_l < 1 - \Sigma_l$, and therefore $|h(a)| < g_m$! This completes the induction and proves Lemma 3. $\square$

---

### Step 5: Cyclic Case $n \ge 2l - 1$

Let $l \ge 5$ and $n \ge 2l - 1$. Consider $F_{l, 1}^n(x_0, \dots, x_{n-1})$ on $\mathbb{Z}_n$. For any $x' = (x_1, \dots, x_{n-1}) \in \mathbb{F}_2^{n-1}$, define $p, q \in \{0, 1, \dots, l - 1\}$ as:
- $q$: the number of consecutive $1$s starting at $x_1$ and moving right ($x_1, x_2, \dots$), capped at $l - 1$ (so $x_{1..q} = 1^q$, and if $q < l - 1$ then $x_{q+1} = 0$);
- $p$: the number of consecutive $1$s starting at $x_{n-1}$ and moving left ($x_{n-1}, x_{n-2}, \dots$), capped at $l - 1$ (so $x_{n-p..n-1} = 1^p$, and if $p < l - 1$ then $x_{n-p-1} = 0$).

Because $n \ge 2l - 1$, we have $n - 1 \ge 2(l - 1)$, so the pinned blocks $\{1, \dots, q\}$ and $\{n - p, \dots, n - 1\}$ are always disjoint; moreover, when $p, q \le l - 2$, $q + 1 \le l - 1 < l \le n - l + 1 \le n - p - 1$, so even the separator zeros $x_{q+1} = 0$ and $x_{n-p-1} = 0$ are disjoint! Thus the remaining free middle block $y$ has nonnegative length
$$m_{p, q} := (n - 1) - \bigl(q + \mathbf{1}_{q < l-1}\bigr) - \bigl(p + \mathbf{1}_{p < l-1}\bigr) \ge 0.$$
Likewise, since $n \ge 2l - 1$, the $l$ cyclic $l$-blocks containing $0$ are pairwise distinct and take the form $\{n - u, \dots, n - 1, 0, 1, \dots, l - 1 - u\}$ for $u = 0, \dots, l - 1$. Such a block has all $l - 1$ positions other than $0$ equal to $1$ iff $u \le p$ and $l - 1 - u \le q$, so there are $\max(0, p + q - l + 2)$ such blocks; hence
$$\partial_0 F_{l, 1}^n(0, x') = 1 \iff p + q \ge l - 1 \text{ and } p + q \equiv l - 1 \pmod 2.$$

For any $b = (b_1, \dots, b_{n-1}) \in \mathbb{F}_2^{n-1}$, define
$$M(b) := \sum_{\substack{x' \in \mathbb{F}_2^{n-1} \\ \partial_0 F_{l, 1}^n(0, x') = 1}} (-1)^{F_{\mathrm{open}}(x') + b \cdot x'}.$$
When $x_0 = 0$, no cyclic $l$-block of $1$s wraps across $x_0 = 0$, so $F_{l, 1}^n(0, x') = F_{\mathrm{open}}(x')$. For each surviving pair $(p, q)$, let $b_{\mathrm{mid}}$ denote the restriction of $b$ to the $m_{p, q}$ free middle coordinates; the sum over $y \in \mathbb{F}_2^{m_{p, q}}$ is (up to sign $\pm 1$):
- $h(b_{\mathrm{mid}})$ if $p, q < l - 1$, bounded in absolute value by $g_{m_{p,q}} \le \rho_l^{-(p+1)-(q+1)} g_{n-1} \le \phi_l(p)\phi_l(q)\, g_{n-1}$;
- $S_L(b_{\mathrm{mid}})$ if $p = l - 1, q < l - 1$ (or $S_R(b_{\mathrm{mid}})$ if $q = l - 1, p < l - 1$), bounded by $c_l\, g_{m_{p,q}} \le c_l \rho_l^{-(l-1)} \rho_l^{-(q+1)} g_{n-1} \le \phi_l(p)\phi_l(q)\, g_{n-1}$;
- $U(b_{\mathrm{mid}})$ if $p = q = l - 1$, bounded by $c_l^2\, g_{m_{p,q}} \le c_l^2 \rho_l^{-2(l-1)} g_{n-1} = \phi_l(l - 1)^2\, g_{n-1}$,

using Lemma 3, Lemma 1(3), and $\rho_l^{-(t+1)} \le 2^{-t} = \phi_l(t)$ for $0 \le t \le l - 2$. Summing over all surviving pairs $(p, q)$ gives, for **every** $b \in \mathbb{F}_2^{n-1}$,
$$|M(b)| \le \Sigma_l\, g_{n-1}.$$

Finally:
1. For $a = 0^n$, splitting $\widehat{F_{l, 1}^n}(0^n)$ on $x_0 = 0$ vs. $x_0 = 1$ yields
   $$\widehat{F_{l, 1}^n}(0^n) = \sum_{x' \in \mathbb{F}_2^{n-1}} \Bigl(2(-1)^{F_{\mathrm{open}}(x')} - \bigl((-1)^{F_{\mathrm{open}}(x')} - (-1)^{F_{l,1}^n(1, x')}\bigr)\Bigr) = 2 g_{n-1} - 2 M(0^{n-1}) \ge 2(1 - \Sigma_l)\, g_{n-1}.$$
2. For any $a \in \mathbb{F}_2^n \setminus \{0^n\}$, by cyclic rotation symmetry assume $a_0 = 1$, and write $a = (1, a')$ with $a' \in \mathbb{F}_2^{n-1}$. Pairing $(0, x')$ with $(1, x')$ yields
   $$\widehat{F_{l, 1}^n}(a) = 2 M(a'), \qquad \text{so} \qquad \bigl|\widehat{F_{l, 1}^n}(a)\bigr| = 2|M(a')| \le 2 \Sigma_l\, g_{n-1}.$$

By Lemma 2, $\Sigma_l < \frac{1}{2}$, so $0 < 2 \Sigma_l\, g_{n-1} < 2(1 - \Sigma_l)\, g_{n-1}$. Therefore $\widehat{F_{l, 1}^n}(0^n) > 0$ and $|\widehat{F_{l, 1}^n}(a)| < \widehat{F_{l, 1}^n}(0^n)$ for every $a \in \mathbb{F}_2^n \setminus \{0^n\}$. Combining Steps 1, 2, and 5 yields the Theorem and establishes Conjecture 4.1 of `arXiv:1212.1611` completely. $\blacksquare$
