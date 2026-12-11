# Complete Resolution of the Open Problems of Raz–Tardos–Verbitsky–Vereshchagin (`ECCC TR97-054`, §6)

**Target:** `targets/rtvv-tr97-054-am-vs-nd-dt`
**Primary Reference:** Ran Raz, Gábor Tardos, Oleg Verbitsky, and Nikolai Vereshchagin, *"Arthur–Merlin Games in Boolean Decision Trees"*, ECCC TR97-054 (1997), §6 p. 28; CCC 1998; *J. Comput. Syst. Sci.* 59(2):346–372 (1999).

---

## Summary of Results

We completely resolve **all** open problems posed in Section 6 (p. 28) of `TR97-054`:

1. **Theorem 1 (Disproof of Q1, Bounded-Witness Q1, and Q2):** For every integer $q \ge 2$ and every integer $z \ge 1$, we construct an **explicit** total Boolean function $F_{q, z} : \{0, 1\}^n \to \{0, 1\}$ with $n \le 9 q^2 z^2$ variables (via a linear-size carry-save NAND circuit and Tseitin-gated wire blocks) satisfying:
   - $\mathrm{nd}(F_{q, z}) = z + 1 = \Omega(\sqrt{n} / q)$ (exact for $z \ge 3$; $\ge z + 1$ for all $z \ge 1$),
   - $\mathrm{am}_{0, \varepsilon}^{(\lceil \log_2(3n) \rceil)}(F_{q, z}) \le 3$ for every $\varepsilon > 1/q$,
   - $\mathrm{ma}_{0, \varepsilon}^{(\lceil \log_2(3 q z n) \rceil)}(F_{q, z}) \le 4$ for every $\varepsilon > 1/q$.

   Taking $q = \lceil 1/\varepsilon \rceil + 1$ for any fixed $\varepsilon \in (0, 1)$ gives $\mathrm{am}_{0, \varepsilon}^{(O(\log n))}(F_{q, z}) \le 3$ and $\mathrm{ma}_{0, \varepsilon}^{(O(\log n))}(F_{q, z}) \le 4$ while $\mathrm{nd}(F_{q, z}) = \Omega_\varepsilon(\sqrt{n})$. This simultaneously refutes:
   - **Q1 (main):** $\mathrm{am}_\varepsilon(f)$ and $\mathrm{nd}(f)$ are **not** polynomially related (in fact, no function of $\mathrm{am}_\varepsilon(f)$ bounds $\mathrm{nd}(f)$).
   - **Q1 (bounded-witness variations):** Neither $\mathrm{am}_\varepsilon^{(\mathrm{polylog}\,n)}(f) = \mathrm{polylog}\,n$ nor $\mathrm{ma}_\varepsilon^{(\mathrm{polylog}\,n)}(f) = \mathrm{polylog}\,n$ implies $\mathrm{nd}(f) = \mathrm{polylog}\,n$.
   - **Q2:** $\mathrm{am}_\varepsilon(f) = O(1)$ does **not** imply $\mathrm{nd}(f) = O(1)$, already failing at depth $3$ (even with one-sided error and logarithmic nondeterminism).

2. **Theorem 2 (Sharp Depth-2 One-Sided AM Collapse):** Complementing Theorem 1, depth $3$ is the **exact** threshold for one-sided Arthur–Merlin trees: for every $\varepsilon \in (0, 1)$ and every total Boolean function $f : \{0, 1\}^n \to \{0, 1\}$,
   $$\mathrm{am}_{0, \varepsilon}(f) \le 2 \implies \mathrm{nd}(f) < \frac{2}{1 - \varepsilon}, \quad \text{i.e.,} \quad \mathrm{nd}(f) \le \left\lceil \frac{2}{1 - \varepsilon} \right\rceil - 1.$$
   This bound is exact for every $\varepsilon \in (0, 1)$, attained by $f = \mathrm{AND}_d$ with $d = \lceil 2/(1 - \varepsilon) \rceil - 1$.

3. **Theorem 3 (Complete Resolution of Q3(a) — Exact Threshold $\varepsilon^* = \frac{1}{3}$ for $\mathrm{ma}_{0, \varepsilon}(f) \le 2$):** For every $\sigma > 0$, there exists $\alpha = \alpha(\sigma) > 0$ and a family of total Boolean functions $F : \{0, 1\}^n \to \{0, 1\}$ (check functions of a two-part biased random code) satisfying simultaneously:
   $$\mathrm{ma}_{0, \frac{1}{3} + \sigma}(F) \le 2 \qquad \text{and} \qquad \mathrm{nd}(F) > \alpha n.$$
   Combined with Theorem 5.2(iii) of `TR97-054` ($\mathrm{ma}_{0, 1/3}(f) \le 2 \implies \mathrm{nd}(f) \le 2$), this proves that **$\varepsilon^* = \frac{1}{3}$ is the exact threshold** for depth-$2$ one-sided Merlin–Arthur decision trees, completely closing the open interval $(\frac{1}{3}, \frac{4}{9}]$.

4. **Theorem 4 (Complete Resolution of Q3(b) — Universal Strictness of $\mathrm{err}_d(f) < \mathrm{err}_1(f)^d$):** For every total Boolean function $f : \{0, 1\}^n \to \{0, 1\}$ and every integer $d \ge 2$,
   $$\mathrm{err}_d(f) < \mathrm{err}_1(f)^d \iff \mathrm{nd}(f) \ge 2 \iff \mathrm{err}_1(f) > 0.$$
   For $d = 2$ and $\mathrm{nd}(f) \ge 2$, letting $e_1 = \mathrm{err}_1(f)$ and $e_2 = \mathrm{err}_2(f)$, we obtain the quantitative separation
   $$e_1^2 - e_2 \ge \frac{e_2^2 (1 - e_1)^2}{n e_1^2 (1 - e_2)},$$
   which is tight up to a constant factor on $\mathrm{AND}_n$.

5. **Theorem 5 (Asymptotic Strict Inequality for RTVV's Code-Check Function $F$ — Specific Question of Q3(b)):** For every $\sigma > 0$, the unbiased random code-check function $F_{\text{unif}}$ of `TR97-054` Theorem 5.3 (which satisfies $\mathrm{nd}(F_{\text{unif}}) = \Omega(n)$, $\mathrm{err}_1(F_{\text{unif}}) \le \frac{2}{3} + \sigma$, and $\mathrm{err}_2(F_{\text{unif}}) \le \frac{4}{9} + \sigma$) satisfies
   $$\frac{2}{3} \le \mathrm{err}_1(F_{\text{unif}}) \le \frac{2}{3} + \sigma \qquad \text{and} \qquad \frac{2}{5} - \sigma \le \mathrm{err}_2(F_{\text{unif}}) \le \frac{2}{5} + \sigma.$$
   Hence $\mathrm{err}_2(F_{\text{unif}}) = \frac{2}{5} \pm o(1)$ is separated by an asymptotic constant $\frac{2}{45}$ below $\mathrm{err}_1(F_{\text{unif}})^2 = \frac{4}{9} \pm o(1)$.

6. **Theorem 6 (Improving $\mathrm{am}_\varepsilon(F) = \Omega(\log n)$ for $\alpha n$-Uniform Codes — Side Question of Q1):** For every $\alpha \in (0, 1)$, $\varepsilon \in (0, 1/2)$, and every $\alpha n$-uniform code $U \subseteq \{0, 1\}^n$ with $|U| \le 2^{n-1}$ (including all codes of `TR97-054` Theorem 4.1), its check function $F(x) = \mathbf{1}[x \notin U]$ satisfies
   $$\mathrm{am}_\varepsilon(F) = \Omega_{\alpha, \varepsilon}\!\left(\frac{\sqrt{n}}{\log n}\right),$$
   exponentially improving the $\Omega(\log n)$ bound of `TR97-054` Lemma 4.5.

---

## Preliminaries & Exact Definitions (`TR97-054` §2, pp. 6–9)

Let $f : \{0, 1\}^n \to \{0, 1\}$ be a total Boolean function, with $W := f^{-1}(1)$ and $U := f^{-1}(0)$.

- A **$d$-cylinder** is a subcube of $\{0, 1\}^n$ obtained by fixing at most $d$ coordinates. A **$d$-neighborhood** of $w \in \{0, 1\}^n$ is a $d$-cylinder containing $w$. A set $W \subseteq \{0, 1\}^n$ is **$d$-open** if it is a union of $d$-cylinders.
- **Nondeterministic complexity $\mathrm{nd}(f)$:** A depth-$d$ nondeterministic decision tree $S$ is a finite collection of depth-$\le d$ deterministic decision trees; $S(x) = 1 \iff \exists T \in S,\, T(x) = 1$. Its nondeterminism (witness length) is $\log_2 |S|$. As noted in `TR97-054` §2 (p. 9), depth-$d$ nondeterministic trees are equivalent to width-$d$ DNFs (every accepting path defines a $d$-cylinder), and $\mathrm{nd}(f) \le d \iff W$ is $d$-open $\iff U$ is definable by a $d$-CNF. Equivalently, $\mathrm{nd}(f) = C_1(f) = \max_{w \in W} C_1(f, w)$.
- **Arthur–Merlin complexity $\mathrm{am}_\varepsilon(f)$ and $\mathrm{am}_{0, \varepsilon}(f)$:** An Arthur–Merlin decision tree of depth $d$ is a probability distribution $Q$ over depth-$d$ nondeterministic decision trees $S$. It computes $f$ with (two-sided) error $\varepsilon \in (0, 1/2)$ if $\Pr_{S \sim Q}[S(x) = f(x)] > 1 - \varepsilon$ for every $x \in \{0, 1\}^n$. It computes $f$ with **one-sided error** $\varepsilon \in (0, 1)$ (denoted $\mathrm{am}_{0, \varepsilon}(f) \le d$) if:
  1. for every $w \in W$, $\Pr_{S \sim Q}[S(w) = 1] = 1$, and
  2. for every $u \in U$, $\Pr_{S \sim Q}[S(u) = 1] < \varepsilon$.

  The superscript $(l)$ (as in $\mathrm{am}_\varepsilon^{(l)}(f)$ and $\mathrm{am}_{0, \varepsilon}^{(l)}(f)$) restricts every $S$ in the support of $Q$ to have $\log_2 |S| \le l$. Notice that $\mathrm{am}_\varepsilon^{(l)}(f) \le \mathrm{am}_{0, \varepsilon}^{(l)}(f)$ for all $\varepsilon \in (0, 1/2)$.
- **Merlin–Arthur complexity $\mathrm{ma}_\varepsilon(f)$ and $\mathrm{ma}_{0, \varepsilon}(f)$:** A depth-$d$ probabilistic decision tree $R$ is a probability distribution over depth-$\le d$ deterministic decision trees. A Merlin–Arthur decision tree of depth $d$ is a collection $Q$ of depth-$d$ probabilistic decision trees (with nondeterminism $\log_2 |Q|$). Following `TR97-054` §2 (p. 8) verbatim, $Q$ computes $f$ with **one-sided error** $\varepsilon \in (0, 1)$ (denoted $\mathrm{ma}_{0, \varepsilon}(f) \le d$) if:
  1. for every $w \in W$, there exists $R \in Q$ such that $\Pr[R(w) = 1] = 1$ (zero error on $1$-inputs), and
  2. for every $u \in U$ and every $R \in Q$, $\Pr[R(u) = 1] < \varepsilon$ (error $< \varepsilon$ on $0$-inputs).

  *(Note: all theorems and proofs in `TR97-054` pp. 8–10 and 22–28 consistently use the above convention: perfect completeness on $W = f^{-1}(1)$ and soundness $< \varepsilon$ on $U = f^{-1}(0)$.)*
- **Optimal one-sided MA error $\mathrm{err}_d(f)$ (`TR97-054` §6, p. 28):**
  $$\mathrm{err}_d(f) := \inf\{\varepsilon > 0 : \mathrm{ma}_{0, \varepsilon}(f) \le d\} \qquad (\inf \emptyset := 1).$$
- **Minimax characterization of $\mathrm{err}_d(f)$:** Let $1 \le d \le n$ and $w \in W$. If $T$ is any deterministic decision tree of depth $\le d$ with $T(w) = 1$, then along the unique root-to-leaf path taken by $w$, $T$ queries a subset $I_T(w) \subseteq [n]$ of size $|I_T(w)| \le d$ and outputs $1$. Padding $I_T(w)$ to any $d$-subset $J \in \binom{[n]}{d}$ yields the non-adaptive depth-$d$ test $T_{w, J}(x) := \mathbf{1}[x|_J = w|_J]$, which satisfies $T_{w, J}(w) = 1$ and $T_{w, J}(u) \le \mathbf{1}[u|_{I_T(w)} = w|_{I_T(w)}] \le T(u)$ for every $u \in U$. Thus adaptivity confers no advantage for $\mathrm{ma}_{0, \varepsilon}$, and by von Neumann's Minimax Theorem (since $U$ and $\binom{[n]}{d}$ are finite):
  $$\mathrm{err}_d(f) = \max_{w \in W} \mathrm{err}_d(f, w), \qquad \mathrm{err}_d(f, w) = \min_{\mu \in \Delta(\binom{[n]}{d})} \max_{u \in U} \Pr_{J \sim \mu}[u|_J = w|_J] = \max_{\nu \in \Delta(U)} \min_{J \in \binom{[n]}{d}} \Pr_{u \sim \nu}[u|_J = w|_J],$$
  with $\mathrm{err}_d(f) = 0$ if $W = \emptyset$ or $U = \emptyset$, and $\mathrm{err}_d(f) = 0$ whenever $d \ge n$.

---

## Section 1: Explicit Separation of $\mathrm{am}_{0, \varepsilon}^{(O(\log n))}$ and $\mathrm{ma}_{0, \varepsilon}^{(O(\log n))}$ from $\mathrm{nd}$ (Disproof of Q1 and Q2)

### Lemma 1.1 (Linear-Size Exact-Weight NAND Circuit)
For every integer $m \ge 2$ and every $z \in \{0, 1, \dots, m\}$, there is an explicit fan-in-$2$ NAND circuit $C_{m, z} : \{0, 1\}^m \to \{0, 1\}$ with $s(m) < 9 m$ gates (where each gate computes $w_g = \mathrm{NAND}(a_g, b_g) := 1 - a_g b_g$) such that $C_{m, z}(y) = 1 \iff \sum_{r=1}^m y_r = z$.

**Proof.**
Let $L := \lfloor \log_2 m \rfloor + 1$, so $2^{L-1} \le m < 2^L$. Implement standard primitives using fan-in-$2$ NAND gates:
- $\mathrm{NOT}(a) = \mathrm{NAND}(a, a)$ ($1$ gate);
- $\mathrm{AND}(a, b) = \mathrm{NOT}(\mathrm{NAND}(a, b))$ ($2$ gates);
- **Half adder** on $(a, b)$: $t_1 = \mathrm{NAND}(a, b)$, $t_2 = \mathrm{NAND}(a, t_1)$, $t_3 = \mathrm{NAND}(b, t_1)$, sum $s = \mathrm{NAND}(t_2, t_3)$, carry $c = \mathrm{NOT}(t_1)$ ($5$ gates; satisfies $a + b = s + 2c$);
- **Full adder** on $(a, b, c)$: $t_1 = \mathrm{NAND}(a, b)$, $t_2 = \mathrm{NAND}(a, t_1)$, $t_3 = \mathrm{NAND}(b, t_1)$, $u = \mathrm{NAND}(t_2, t_3)$ ($= a \oplus b$), $t_4 = \mathrm{NAND}(u, c)$, $t_5 = \mathrm{NAND}(u, t_4)$, $t_6 = \mathrm{NAND}(c, t_4)$, sum $s = \mathrm{NAND}(t_5, t_6)$, carry $c_{\mathrm{out}} = \mathrm{NAND}(t_1, t_4)$ ($9$ gates; since $(a \land b) \lor (c \land (a \oplus b)) = \mathrm{NAND}(\mathrm{NAND}(a, b), \mathrm{NAND}(u, c))$, this satisfies $a + b + c = s + 2 c_{\mathrm{out}}$).

Maintain buckets $B_0, B_1, \dots, B_L$ of wires (where wires in $B_k$ have weight $2^k$), initialized with $B_0 = \{y_1, \dots, y_m\}$ and $B_k = \emptyset$ for $k \ge 1$. For $k = 0, 1, \dots, L - 1$ sequentially:
1. While $|B_k| \ge 3$, remove $3$ wires from $B_k$, apply a full adder, place the sum wire in $B_k$ and the carry wire in $B_{k+1}$.
2. If $|B_k| = 2$, remove both wires from $B_k$, apply a half adder, place the sum wire in $B_k$ and the carry wire in $B_{k+1}$.

Let $c_k$ be the number of wires in $B_k$ just before processing $B_k$. We prove by induction on $k$ that $c_k = \lfloor m / 2^k \rfloor$:
- For $k = 0$, $c_0 = m = \lfloor m / 2^0 \rfloor$.
- Processing $B_k$: if $c_k = 2t + 1$ ($t \ge 0$), step 1 runs $t$ full adders (reducing $|B_k|$ to $1$) and step 2 does not run, emitting $t = \lfloor c_k / 2 \rfloor$ carries into $B_{k+1}$. If $c_k = 2t$ ($t \ge 1$), step 1 runs $t - 1$ full adders (reducing $|B_k|$ to $2$) and step 2 runs $1$ half adder (reducing $|B_k|$ to $1$), emitting $(t - 1) + 1 = t = \lfloor c_k / 2 \rfloor$ carries into $B_{k+1}$. If $c_k = 0$, $0$ carries are emitted. Hence $c_{k+1} = \lfloor c_k / 2 \rfloor = \lfloor m / 2^{k+1} \rfloor$.

Since $2^{L-1} \le m < 2^L$, we have $c_k \ge 1$ for all $0 \le k \le L - 1$ and $c_L = 0$. Therefore, after processing $B_{L-1}$, every bucket $B_k$ ($0 \le k \le L - 1$) holds exactly one wire $b_k$, and since each adder preserves the weighted sum, $\sum_{k=0}^{L-1} 2^k b_k = \sum_{r=1}^m y_r$.

Each full adder reduces the total number of wires across all buckets by $1$, while each half adder leaves it unchanged. Since the wire count starts at $m$ and ends at $L$, the circuit uses exactly $m - L$ full adders and at most $L - 1$ half adders (at most one per bucket $0 \le k \le L - 2$, as $c_{L-1} = 1$). Finally, letting $z = \sum_{k=0}^{L-1} 2^k z_k$ ($z_k \in \{0, 1\}$), define $\ell_k := b_k$ if $z_k = 1$ and $\ell_k := \mathrm{NOT}(b_k)$ if $z_k = 0$ (at most $L$ gates), and conjoin $\ell_0, \dots, \ell_{L-1}$ via $L - 1$ binary $\mathrm{AND}$ gates ($2(L - 1)$ gates). The total number of NAND gates is
$$s(m) \le 9(m - L) + 5(L - 1) + L + 2(L - 1) = 9 m - L - 7 < 9 m. \qquad \square$$

---

### Theorem 1 (Tseitin-Gated Separation of $\mathrm{am}_{0, \varepsilon}^{(O(\log n))}$ and $\mathrm{ma}_{0, \varepsilon}^{(O(\log n))}$ from $\mathrm{nd}$)
For every integer $q \ge 2$ and every integer $z \ge 1$, set $m := q z$ and let $C = C_{m, z}$ be the fan-in-$2$ NAND circuit of Lemma 1.1 with $s := s(m) \le 9 m - L - 7$ gates (topologically ordered as $w_1, \dots, w_s$, where $w_s$ is the output wire). Define a total Boolean function $F_{q, z} : \{0, 1\}^n \to \{0, 1\}$ on
$$n := m + m s \le 9 m^2 - (L + 6) m < 9 q^2 z^2$$
variables, partitioned into primary variables $y = (y_1, \dots, y_m) \in \{0, 1\}^m$ and $m$ wire blocks $z^{(1)}, \dots, z^{(m)} \in \{0, 1\}^s$, as follows. For each $z$-subset $T \in \binom{[m]}{z}$, let $y(T) \in \{0, 1\}^m$ be its indicator vector ($y(T)_r = \mathbf{1}[r \in T]$), let $w(T) = (w_1(y(T)), \dots, w_s(y(T))) \in \{0, 1\}^s$ be the unique valid gate-wire assignment of $C$ on input $y(T)$ (so $w_s(T) = 1$), and define $u_T = (y(T), z^{(1)}(T), \dots, z^{(m)}(T)) \in \{0, 1\}^n$ by
$$z^{(r)}(T) := \begin{cases} 1^s & \text{if } r \in T, \\ w(T) & \text{if } r \notin T. \end{cases}$$
Set $U := \{u_T : T \in \binom{[m]}{z}\}$ and $F_{q, z}(x) := \mathbf{1}[x \notin U]$. Then:
1. $\mathrm{nd}(F_{q, z}) \ge z + 1$ for all $z \ge 1$, and $\mathrm{nd}(F_{q, z}) = z + 1$ for all $z \ge 3$. In particular, $\mathrm{nd}(F_{q, z}) > \frac{\sqrt{n}}{3 q}$.
2. For every $\varepsilon > \frac{1}{q}$,
   $$\mathrm{am}_{0, \varepsilon}^{(\lceil \log_2(3n) \rceil)}(F_{q, z}) \le 3.$$
3. For every $\varepsilon > \frac{1}{q}$,
   $$\mathrm{ma}_{0, \varepsilon}^{(\lceil \log_2(3 m n) \rceil)}(F_{q, z}) \le 4.$$

**Proof.**

**Part 1 ($\mathrm{nd}(F_{q, z})$).**
First, every $u_T \in U$ has $\sum_{r=1}^m y(T)_r = |T| = z < q z = m$, so $y(T) \ne 1^m$ and hence $1^n \notin U$ (i.e., $F_{q, z}(1^n) = 1$). Let $I \subseteq [n]$ be any set of at most $z$ input variables. Define
$$R := \{r \in [m] : y_r \in I \text{ or } I \text{ contains a variable of block } z^{(r)}\}.$$
Since each variable belongs to a single index $r \in [m]$, we have $|R| \le |I| \le z$. Pick any $T \in \binom{[m]}{z}$ with $R \subseteq T$. For every $r \in R$, since $r \in T$, we have $y(T)_r = 1$ and $z^{(r)}(T) = 1^s$. Therefore $(u_T)_i = 1$ for every $i \in I$, meaning the $z$-neighborhood of $1^n$ fixed on $I$ intersects $U$. Because $I$ was arbitrary, $C_1(F_{q, z}, 1^n) \ge z + 1$, and thus $\mathrm{nd}(F_{q, z}) \ge z + 1$.

For the exact upper bound when $z \ge 3$: for any $w = (y, z^{(1)}, \dots, z^{(m)}) \notin U$:
- If $y = 1^m$, then fixing $y_1 = \dots = y_{z+1} = 1$ excludes every $u_T \in U$ (since $\mathrm{wt}(y(T)) = z < z + 1$), giving $C_1(F_{q, z}, w) \le z + 1$.
- If $y \ne 1^m$, pick $r \in [m]$ with $y_r = 0$. By Claim 1.2 below, $V_r := \{u_T : r \notin T\} \subseteq U$ is the exact solution set of a $3$-CNF $\Phi_r$. Since $w \notin U \supseteq V_r$, $w$ falsifies some clause $c$ of $\Phi_r$ (width $\le 3$). Every $u_T \in A_r := U \setminus V_r$ has $y(T)_r = 1$, and every $u_T \in V_r$ satisfies $c$; thus fixing $y_r = 0$ together with the $\le 3$ variables of $c$ certifies $w \notin U$, giving $C_1(F_{q, z}, w) \le 4 \le z + 1$.

Hence $\mathrm{nd}(F_{q, z}) = z + 1$ for all $z \ge 3$.

**Claim 1.2 (Explicit $3$-CNF characterization of $V_r$).**
*For every $r \in [m]$, let $V_r := \{u_T \in U : r \notin T\}$. There is an explicit $3$-CNF $\Phi_r$ over the $n$ input variables, with $|\Phi_r| = 3 m s + 2 < 3 n$ clauses, such that for all $x \in \{0, 1\}^n$, $\Phi_r(x) = 1 \iff x \in V_r$.*

*Proof of Claim 1.2.* Let $\Phi_r(y, z^{(1)}, \dots, z^{(m)})$ be the conjunction of the following clauses:
- **(C1)** The $1$-clause $\neg y_r$ ($1$ clause).
- **(C2)** For each gate $g \in \{1, \dots, s\}$ of $C$ computing $w_g = \mathrm{NAND}(a_g, b_g)$, let $\tilde{a}_g, \tilde{b}_g$ denote the corresponding variables in $\{y_1, \dots, y_m\} \cup \{z^{(r)}_1, \dots, z^{(r)}_{g-1}\}$. Include the three Tseitin clauses of width $\le 3$:
  $$(\neg z^{(r)}_g \lor \neg \tilde{a}_g \lor \neg \tilde{b}_g) \;\land\; (z^{(r)}_g \lor \tilde{a}_g) \;\land\; (z^{(r)}_g \lor \tilde{b}_g),$$
  which hold if and only if $z^{(r)}_g = 1 - \tilde{a}_g \tilde{b}_g$. Also include the $1$-clause $z^{(r)}_s$ ($3s + 1$ clauses total).
- **(C3)** For every $r' \in [m] \setminus \{r\}$ and every $g \in \{1, \dots, s\}$, the $2$-clause $(\neg y_{r'} \lor z^{(r')}_g)$ ($(m - 1) s$ clauses).
- **(C4)** For every $r' \in [m] \setminus \{r\}$ and every $g \in \{1, \dots, s\}$, the two $3$-clauses
  $$(y_{r'} \lor \neg z^{(r')}_g \lor z^{(r)}_g) \;\land\; (y_{r'} \lor z^{(r')}_g \lor \neg z^{(r)}_g)$$
  ($2(m - 1) s$ clauses).

The total clause count is $1 + (3s + 1) + 3(m - 1)s = 3 m s + 2 < 3(m + m s) = 3 n$ (since $m \ge 2 \implies 3 m > 2$). Every clause has width at most $3$.

- *Soundness ($x \in V_r \implies \Phi_r(x) = 1$):* Let $x = u_T$ with $|T| = z$ and $r \notin T$. Then $y(T)_r = 0$ satisfies (C1); $z^{(r)}(T) = w(T)$ is the valid wire trace of $C$ on $y(T)$ with $w_s(T) = 1$, satisfying (C2). For every $r' \ne r$: if $r' \in T$, then $y(T)_{r'} = 1$ and $z^{(r')}(T) = 1^s$, satisfying (C3) and (C4); if $r' \notin T$, then $y(T)_{r'} = 0$ and $z^{(r')}(T) = w(T) = z^{(r)}(T)$, satisfying (C3) and (C4).
- *Completeness ($\Phi_r(x) = 1 \implies x \in V_r$):* Suppose $x = (y, z^{(1)}, \dots, z^{(m)})$ satisfies $\Phi_r$. By (C1), $y_r = 0$. By induction on $g = 1, \dots, s$, the clauses (C2) force $z^{(r)}_g = w_g(y)$ for all $g \in [s]$, and $z^{(r)}_s = 1$ forces $C(y) = 1$, hence $\sum_{j=1}^m y_j = z$. Setting $T := \{j \in [m] : y_j = 1\}$, we have $T \in \binom{[m]}{z}$, $r \notin T$, $y = y(T)$, and $z^{(r)} = w(T) = z^{(r)}(T)$. For every $r' \in [m] \setminus \{r\}$: if $r' \in T$, then $y_{r'} = 1$, so (C3) forces $z^{(r')} = 1^s = z^{(r')}(T)$; if $r' \notin T$, then $y_{r'} = 0$, so (C4) forces $z^{(r')}_g = z^{(r)}_g = w_g(T)$ for all $g \in [s]$, i.e., $z^{(r')} = w(T) = z^{(r')}(T)$. Hence $x = u_T \in V_r$. $\blacksquare$

**Part 2 ($\mathrm{am}_{0, \varepsilon}^{(O(\log n))}(F_{q, z}) \le 3$).**
For each $r \in [m]$, let $S_r := \neg \Phi_r$. Since $\Phi_r$ is a $3$-CNF with $|\Phi_r| < 3 n$ clauses, $S_r$ is a $3$-DNF with $|S_r| = |\Phi_r| < 3 n$ terms, i.e., a depth-$3$ nondeterministic decision tree with nondeterminism $\log_2 |S_r| \le \lceil \log_2(3n) \rceil$. Let $Q_{\mathrm{AM}}$ be the uniform distribution over $\{S_1, \dots, S_m\}$.
- If $F_{q, z}(w) = 1$, then $w \notin U$, so $w \notin V_r$ for every $r \in [m]$. By Claim 1.2, $\Phi_r(w) = 0$ and thus $S_r(w) = 1$ for every $r \in [m]$, giving $\Pr_{r}[S_r(w) = 1] = 1$.
- If $F_{q, z}(u_T) = 0$ ($u_T \in U$), then by Claim 1.2, $S_r(u_T) = 1 \iff u_T \notin V_r \iff r \in T$. Therefore,
  $$\Pr_{r \sim \mathrm{Unif}([m])}[S_r(u_T) = 1] = \frac{|T|}{m} = \frac{z}{q z} = \frac{1}{q} < \varepsilon.$$
Thus $\mathrm{am}_{0, \varepsilon}^{(\lceil \log_2(3n) \rceil)}(F_{q, z}) \le 3$.

**Part 3 ($\mathrm{ma}_{0, \varepsilon}^{(O(\log n))}(F_{q, z}) \le 4$).**
Let $Q_{\mathrm{MA}}$ consist of:
- One depth-$1$ probabilistic decision tree $R_0$, which samples $r \sim \mathrm{Unif}([m])$, queries $y_r$, and outputs $y_r$.
- For each $r \in [m]$ and each clause $c \in \Phi_r$, one depth-$\le 4$ deterministic decision tree $T_{r, c}$, which queries $y_r$ and the $\le 3$ variables in $c$, and outputs $1$ iff ($y_r = 0$ and $c$ is falsified).

Then $|Q_{\mathrm{MA}}| = 1 + m(3 m s + 2) \le 3 m n$ (since $3 m s + 2 < 3 n$ and $1 + 2m \le 3 m^2$, indeed $1 + m(3ms+2) = 3m^2 s + 2m + 1 \le 3 m (m + ms) = 3mn$ for all $m \ge 2$), so the nondeterminism is $\log_2 |Q_{\mathrm{MA}}| \le \lceil \log_2(3 m n) \rceil = O(\log n)$, and every tree in $Q_{\mathrm{MA}}$ has depth at most $4$.
- If $F_{q, z}(w) = 1$:
  - If $y = 1^m$, then $\Pr[R_0(w) = 1] = 1$.
  - If $y \ne 1^m$, pick $r \in [m]$ with $y_r = 0$. Since $w \notin U \supseteq V_r$, Claim 1.2 yields a clause $c \in \Phi_r$ falsified by $w$, so $\Pr[T_{r, c}(w) = 1] = 1$.
- If $F_{q, z}(u_T) = 0$ ($u_T \in U$):
  - $\Pr[R_0(u_T) = 1] = \frac{|T|}{m} = \frac{1}{q} < \varepsilon$.
  - For every $(r, c)$: if $r \in T$, then $y(T)_r = 1 \ne 0$, so $T_{r, c}(u_T) = 0$; if $r \notin T$, then $u_T \in V_r$, so by Claim 1.2 $u_T$ satisfies every clause $c \in \Phi_r$, hence $T_{r, c}(u_T) = 0$. Thus $\Pr[T_{r, c}(u_T) = 1] = 0 < \varepsilon$.

Therefore $\mathrm{ma}_{0, \varepsilon}^{(\lceil \log_2(3 m n) \rceil)}(F_{q, z}) \le 4$. $\qquad \square$

### Corollary 1.3 (Simultaneous Refutation of Q1, Bounded-Witness Q1, and Q2)
- Fixing any $\varepsilon \in (0, 1)$ and setting $q = \lceil 1/\varepsilon \rceil + 1$ yields an explicit family $F_n : \{0, 1\}^n \to \{0, 1\}$ with $\mathrm{am}_{0, \varepsilon}^{(O(\log n))}(F_n) \le 3$, $\mathrm{ma}_{0, \varepsilon}^{(O(\log n))}(F_n) \le 4$, and $\mathrm{nd}(F_n) = \Omega_\varepsilon(\sqrt{n})$.
- Setting $q = z$ (so $n = \Theta(z^4)$) even yields vanishing one-sided error $\varepsilon_n = \Theta(n^{-1/4})$ with $\mathrm{am}_{0, \varepsilon_n}^{(O(\log n))}(F_n) \le 3$, $\mathrm{ma}_{0, \varepsilon_n}^{(O(\log n))}(F_n) \le 4$, and $\mathrm{nd}(F_n) = \Omega(n^{1/4})$.

---

## Section 2: Sharp Depth-2 Collapse for One-Sided Arthur–Merlin Trees

Theorem 1 shows that one-sided Arthur–Merlin trees of depth $3$ can achieve unbounded $\mathrm{nd}(f)$. We now prove that depth $2$ exhibits a sharp phase transition: for every $\varepsilon \in (0, 1)$, one-sided depth-$2$ AM complexity forces $\mathrm{nd}(f) = O_\varepsilon(1)$, with an **exact** sharp bound.

### Theorem 2 (Exact Collapse of One-Sided Depth-2 AM)
For every $\varepsilon \in (0, 1)$ and every total Boolean function $f : \{0, 1\}^n \to \{0, 1\}$,
$$\mathrm{am}_{0, \varepsilon}(f) \le 2 \implies \mathrm{nd}(f) < \frac{2}{1 - \varepsilon}, \qquad \text{equivalently } \mathrm{nd}(f) \le \left\lceil \frac{2}{1 - \varepsilon} \right\rceil - 1.$$
Moreover, this bound is tight for every $\varepsilon \in (0, 1)$: letting $d := \lceil \frac{2}{1 - \varepsilon} \rceil - 1 \ge 2$, the function $\mathrm{AND}_d(x_1, \dots, x_d) = x_1 \land \dots \land x_d$ satisfies $\mathrm{am}_{0, \varepsilon}(\mathrm{AND}_d) \le 2$ and $\mathrm{nd}(\mathrm{AND}_d) = d$.

**Proof.**
Set $\delta := 1 - \varepsilon \in (0, 1)$ and $d := \lceil 2/\delta \rceil - 1$. Observe that $(d + 1) \delta \ge 2$. Let $Q$ be a distribution over depth-$2$ nondeterministic trees ($2$-DNFs) computing $f$ with one-sided error $\varepsilon$: for every $w \in W$, $\Pr_{S \sim Q}[S(w) = 1] = 1$, and for every $u \in U$, $\Pr_{S \sim Q}[S(u) = 1] < \varepsilon$.

For each $S$ in the support of $Q$, let $C_S := \{x \in \{0, 1\}^n : S(x) = 0\}$. Because $S$ is a $2$-DNF, $C_S$ is definable by a $2$-CNF. Because $S(w) = 1$ for all $w \in W$ (almost surely over $Q$, and we may restrict to the full-measure support where $S(w) = 1$ for all $w \in W$), we have $C_S \subseteq U$ for every $S \in \mathrm{supp}(Q)$. Furthermore, for every $u \in U$,
$$\Pr_{S \sim Q}[u \in C_S] = 1 - \Pr_{S \sim Q}[S(u) = 1] > 1 - \varepsilon = \delta.$$

Every $2$-CNF solution set $C_S$ is closed under coordinate-wise ternary majority $\mathrm{MAJ}(a, b, c)$: if $a, b, c \in C_S$, then for every $2$-clause $(\ell_1 \lor \ell_2)$ of $C_S$, each of $a, b, c$ satisfies at least one of $\ell_1, \ell_2$, so by the pigeonhole principle at least two of $\{a, b, c\}$ satisfy the same literal, and hence $\mathrm{MAJ}(a, b, c)$ satisfies $(\ell_1 \lor \ell_2)$ (and trivially every $1$-clause).

Suppose for contradiction that $\mathrm{nd}(f) > d$. Then $W$ is not $d$-open, so there exists $w \in W$ such that every $d$-neighborhood of $w$ intersects $U$. By flipping all coordinates $i$ where $w_i = 0$ (which is an automorphism of $\{0, 1\}^n$ preserving $2$-DNFs, $2$-CNFs, and $\mathrm{nd}(f)$), assume without loss of generality that $w = 1^n$. Thus $U$ has a **complete $d$-shadow**: for every $I \subseteq [n]$ with $|I| = d$, there exists $u \in U$ with $u|_I = 1^I$.

We prove by induction on $s \in \{d, d + 1, \dots, n\}$ that $U$ has a complete $s$-shadow:
- *Base case $s = d$:* Established above.
- *Inductive step ($s \ge d + 1$):* Fix any $I \subseteq [n]$ with $|I| = s$. Since $s \ge d + 1$, choose $d + 1$ distinct coordinates $x_1, \dots, x_{d+1} \in I$. By the induction hypothesis applied to each $(s - 1)$-subset $I \setminus \{x_r\}$, there exist $u_1, \dots, u_{d+1} \in U$ (not necessarily distinct) such that $(u_r)_y = 1$ for all $y \in I \setminus \{x_r\}$. By linearity of expectation,
  $$\mathbf{E}_{S \sim Q}\big[ |\{r \in [d + 1] : u_r \in C_S\}| \big] = \sum_{r=1}^{d+1} \Pr_{S \sim Q}[u_r \in C_S] > (d + 1) \delta \ge 2.$$
  Therefore there exists $S \in \mathrm{supp}(Q)$ and three distinct indices $1 \le a < b < c \le d + 1$ such that $u_a, u_b, u_c \in C_S$. Define $v := \mathrm{MAJ}(u_a, u_b, u_c)$. Since $C_S$ is a $2$-CNF, $v \in C_S \subseteq U$. Moreover, for every $y \in I$, at most one of the three distinct elements $x_a, x_b, x_c$ can equal $y$, so at least two of $u_a, u_b, u_c$ have value $1$ at coordinate $y$, forcing $v_y = 1$. Hence $v \in U$ satisfies $v|_I = 1^I$, completing the induction.

At $s = n$, this yields $1^n \in U$, contradicting $1^n = w \in W$. Hence $\mathrm{nd}(f) \le d$.

*Tightness:* Let $d = \lceil \frac{2}{1 - \varepsilon} \rceil - 1 \ge 2$ (note $\frac{2}{1 - \varepsilon} > 2$, so $d \ge 2$). Consider $f = \mathrm{AND}_d$ on $\{0, 1\}^d$, where $\mathrm{nd}(\mathrm{AND}_d) = d$. Let $Q$ pick a uniformly random pair $\{i, j\} \in \binom{[d]}{2}$ and output the $2$-DNF $S_{\{i, j\}}(x) := x_i \land x_j$. Then $\Pr[S_{\{i, j\}}(1^d) = 1] = 1$, while every $u \in \{0, 1\}^d \setminus \{1^d\}$ has at least one $0$-coordinate $k$, so
$$\Pr[S_{\{i, j\}}(u) = 1] \le \Pr[k \notin \{i, j\}] = \frac{\binom{d - 1}{2}}{\binom{d}{2}} = 1 - \frac{2}{d} < \varepsilon,$$
because $d < \frac{2}{1 - \varepsilon} \iff 1 - \frac{2}{d} < \varepsilon$. Thus $\mathrm{am}_{0, \varepsilon}(\mathrm{AND}_d) \le 2$. $\qquad \square$

---

## Section 3: Universal Strictness of $\mathrm{err}_d(f) < \mathrm{err}_1(f)^d$ (Complete Resolution of Q3(b), General Part)

### Theorem 4 (Universal Strict Inequality and Quantitative Gap)
Let $f : \{0, 1\}^n \to \{0, 1\}$ be any total Boolean function and let $d \ge 2$ be an integer.
1. $\mathrm{err}_d(f) < \mathrm{err}_1(f)^d$ holds **if and only if** $\mathrm{nd}(f) \ge 2$ (equivalently, $\mathrm{err}_1(f) > 0$).
2. For $d = 2$ and $\mathrm{nd}(f) \ge 2$, setting $e_1 := \mathrm{err}_1(f) \in [\frac{1}{n}, 1 - \frac{1}{n}]$ and $e_2 := \mathrm{err}_2(f)$,
   $$e_1^2 - e_2 \ge \frac{e_2^2 (1 - e_1)^2}{n e_1^2 (1 - e_2)}.$$

**Proof.**
**Part 1.**
If $\mathrm{nd}(f) \le 1$, then $W$ is $1$-open (including $W = \emptyset$ or $U = \emptyset$), so every $w \in W$ has a $1$-cylinder inside $W$, giving $\mathrm{ma}_{0, \varepsilon}(f) \le 1$ for every $\varepsilon > 0$. Thus $\mathrm{err}_1(f) = \mathrm{err}_d(f) = 0$, and equality holds.

Conversely, suppose $\mathrm{nd}(f) \ge 2$. Then $W \ne \emptyset$, $U \ne \emptyset$, $n \ge 2$, and some $w^* \in W$ has every $1$-neighborhood intersecting $U$ (picking $u_i \in U$ with $(u_i)_i = w^*_i$ for each $i \in [n]$ and taking $\nu$ uniform on $\{u_1, \dots, u_n\}$ gives $e_1 \ge \mathrm{err}_1(f, w^*) \ge 1/n > 0$). Also, for every $w \in W$ and every $u \in U$, $u \ne w$, so a uniformly random $i \in [n]$ agrees on $u$ with probability $\le 1 - \frac{1}{n}$; thus $0 < e_1 \le 1 - \frac{1}{n} < 1$.

If $d \ge n$, querying all $n$ coordinates yields $\mathrm{err}_d(f) = 0 < e_1^d$. Assume therefore $2 \le d \le n$. Fix any $w \in W$, and suppose for contradiction that $\mathrm{err}_d(f, w) \ge e_1^d$.
- Since $\mathrm{err}_1(f, w) \le e_1$, there exists a distribution $\mu \in \Delta([n])$ such that for every $u \in U$,
  $$p_u := \sum_{i=1}^n \mu_i X_{u, i} \le e_1, \qquad \text{where } X_{u, i} := \mathbf{1}[u_i = w_i] \in \{0, 1\}.$$
- By the minimax characterization, there exists a distribution $\nu \in \Delta(U)$ such that for every $J \in \binom{[n]}{d}$,
  $$q_J := \mathbf{E}_{u \sim \nu}\!\left[\prod_{i \in J} X_{u, i}\right] \ge \mathrm{err}_d(f, w) \ge e_1^d.$$
- For every nonempty subset $S \subseteq [n]$ with $1 \le |S| \le d$, extending $S$ to some $J \in \binom{[n]}{d}$ gives $\prod_{i \in S} X_{u, i} \ge \prod_{i \in J} X_{u, i}$ (as $X_{u, i} \in \{0, 1\}$), hence
  $$q_S := \mathbf{E}_{u \sim \nu}\!\left[\prod_{i \in S} X_{u, i}\right] \ge q_J \ge e_1^d.$$

Because $X_{u, i} \in \{0, 1\}$ satisfies $X_{u, i}^k = X_{u, i}$ for all $k \ge 1$, expanding $p_u^d$ and taking expectation over $u \sim \nu$ yields
$$\mathbf{E}_{u \sim \nu}[p_u^d] = \sum_{(i_1, \dots, i_d) \in [n]^d} \mu_{i_1} \cdots \mu_{i_d}\, q_{\{i_1, \dots, i_d\}} \ge \sum_{(i_1, \dots, i_d) \in [n]^d} \mu_{i_1} \cdots \mu_{i_d}\, e_1^d = e_1^d.$$
On the other hand, $0 \le p_u \le e_1$ for all $u \in U$ implies $\mathbf{E}_{u \sim \nu}[p_u^d] \le e_1^d$. Therefore equality holds throughout, forcing $q_{\{i_1, \dots, i_d\}} = e_1^d$ whenever $\mu_{i_1} \cdots \mu_{i_d} > 0$. In particular, taking the diagonal tuples $(i, i, \dots, i)$, we get $q_{\{i\}} = e_1^d$ for every $i \in [n]$ with $\mu_i > 0$. Consequently,
$$\mathbf{E}_{u \sim \nu}[p_u] = \sum_{i=1}^n \mu_i q_{\{i\}} = e_1^d.$$
However, $0 \le p_u \le e_1$ also implies $p_u^d \le e_1^{d - 1} p_u$ for all $u \in U$, whence
$$e_1^d = \mathbf{E}_{u \sim \nu}[p_u^d] \le e_1^{d - 1} \mathbf{E}_{u \sim \nu}[p_u] = e_1^{2d - 1}.$$
Since $0 < e_1 < 1$ and $d \ge 2$ (so $2d - 1 > d$), we have $e_1^{2d - 1} < e_1^d$, a contradiction. Thus $\mathrm{err}_d(f, w) < e_1^d$ for every $w \in W$, and since $W$ is finite, $\mathrm{err}_d(f) = \max_{w \in W} \mathrm{err}_d(f, w) < e_1^d$.

**Part 2 (Quantitative gap for $d = 2$).**
If $e_2 = 0$, the bound reduces to $e_1^2 \ge 0$, which is trivial. Assume $e_2 > 0$, and let $w \in W$ attain $\mathrm{err}_2(f, w) = e_2$. By Part 1, $0 < e_2 < e_1^2 < e_1 < 1$, so $1 - e_2 > 0$. Take $\mu \in \Delta([n])$ with $p_u \le e_1$ for all $u \in U$, and $\nu \in \Delta(U)$ with $q_{\{i, j\}} \ge e_2$ for all $i \ne j$ (hence $q_i := q_{\{i\}} \ge e_2$ for all $i \in [n]$). Set $b_i := q_i - e_2 \in [0, 1 - e_2]$ and $x := \sum_{i=1}^n \mu_i b_i = \mathbf{E}_{u \sim \nu}[p_u] - e_2 \ge 0$.

1. Expanding $\mathbf{E}[p_u^2]$:
   $$\mathbf{E}[p_u^2] = \sum_{i=1}^n \mu_i^2 (e_2 + b_i) + \sum_{i \ne j} \mu_i \mu_j q_{\{i, j\}} \ge e_2 + \sum_{i=1}^n \mu_i^2 b_i.$$
2. By Cauchy–Schwarz,
   $$x^2 = \left(\sum_{i=1}^n (\mu_i \sqrt{b_i}) \sqrt{b_i}\right)^2 \le \left(\sum_{i=1}^n \mu_i^2 b_i\right)\left(\sum_{i=1}^n b_i\right) \le n(1 - e_2) \sum_{i=1}^n \mu_i^2 b_i,$$
   so $\mathbf{E}[p_u^2] \ge e_2 + \frac{x^2}{n(1 - e_2)}$.
3. Since $e_2 \le \mathbf{E}[p_u^2] \le e_1 \mathbf{E}[p_u] = e_1(e_2 + x)$, we obtain $x \ge \frac{e_2(1 - e_1)}{e_1} > 0$.
4. Substituting into $e_1^2 \ge \mathbf{E}[p_u^2] \ge e_2 + \frac{x^2}{n(1 - e_2)}$ yields
   $$e_1^2 - e_2 \ge \frac{e_2^2 (1 - e_1)^2}{n e_1^2 (1 - e_2)}. \qquad \square$$

*(Tightness remark: For $f = \mathrm{AND}_n$ ($n \ge 3$), $e_1 = 1 - \frac{1}{n}$, $e_2 = 1 - \frac{2}{n}$, so $e_1^2 - e_2 = \frac{1}{n^2}$, while the RHS is $\frac{(1 - 2/n)^2}{2 n^2 (1 - 1/n)^2} = \frac{1}{2n^2}(1 - o(1))$.)*

---

## Section 4: Core Lemmas for Random Code-Check Functions, Exact Threshold $\varepsilon^* = \frac{1}{3}$ for Q3(a), and $\mathrm{err}_2(F_{\text{unif}}) = \frac{2}{5} \pm o(1)$ for Q3(b)

We first prove two general elementary lemmas that yield both Theorem 3 (Q3(a)) and Theorem 5 (Q3(b) for RTVV's code-check function).

### Lemma 4.1 (Transversal Intersection Lemma)
Let $m \ge 1$, let $\omega_1, \dots, \omega_m > 0$ be positive weights with $\omega := \sum_{r=1}^m \omega_r$, and for $X \subseteq [m]$ write $\omega(X) := \sum_{r \in X} \omega_r$. Suppose $\mathcal{F} \subseteq 2^{[m]}$ contains at least one of $\{A, [m] \setminus A\}$ for every $A \subseteq [m]$. Then **either**:
1. there exist $X, Y \in \mathcal{F}$ (possibly $X = Y$) such that $\omega(X \cap Y) \le \frac{\omega}{3}$, **or**
2. there exists a singleton $\{r\} \in \mathcal{F}$ (necessarily with $\omega_r > \frac{\omega}{3}$).

**Proof.**
Let $\mathcal{F}^\uparrow := \{Z \subseteq [m] : \exists X \in \mathcal{F},\, X \subseteq Z\}$ be the upward closure of $\mathcal{F}$. Note that $\min_{X, Y \in \mathcal{F}} \omega(X \cap Y) = \min_{X, Y \in \mathcal{F}^\uparrow} \omega(X \cap Y)$, since shrinking $X$ and $Y$ only decreases $\omega(X \cap Y)$. Let $X^* \in \mathcal{F}^\uparrow$ minimize $\omega(X^*)$ (and among minimizers, minimize $|X^*|$).
- If $|X^*| = 0$, then $\emptyset \in \mathcal{F}$, giving $\omega(\emptyset \cap \emptyset) = 0 \le \omega/3$ (case 1).
- If $|X^*| = 1$, say $X^* = \{r\}$, then some $X_0 \in \mathcal{F}$ satisfies $X_0 \subseteq \{r\}$. Either $X_0 = \emptyset \in \mathcal{F}$ (case 1), or $X_0 = \{r\} \in \mathcal{F}$ (case 2).
- If $|X^*| \ge 2$, partition $X^* = X_1 \sqcup X_2$ into two nonempty disjoint subsets. Since all weights $\omega_r$ are strictly positive, $\omega(X_1) < \omega(X^*)$ and $\omega(X_2) < \omega(X^*)$. By minimality of $X^*$, neither $X_1$ nor $X_2$ belongs to $\mathcal{F}^\uparrow$. Since $\mathcal{F} \subseteq \mathcal{F}^\uparrow$ hits every complementary pair, both $\overline{X_1} := [m] \setminus X_1$ and $\overline{X_2} := [m] \setminus X_2$ belong to $\mathcal{F}^\uparrow$. Now the three pairwise intersections
  $$X^* \cap \overline{X_2} = X_1, \qquad X^* \cap \overline{X_1} = X_2, \qquad \overline{X_1} \cap \overline{X_2} = [m] \setminus X^*$$
  partition $[m]$, so their weights sum to $\omega$. Hence at least one of these three pairs in $\mathcal{F}^\uparrow$ has intersection weight at most $\frac{\omega}{3}$, yielding case 1. $\qquad \square$

### Lemma 4.2 (Centered Johnson Bound on Adversarial Subsets)
Let $J$ be a finite coordinate set, let $I \subseteq J$ be any subset with $|I| \ge \frac{1}{2}|J|$, and let $q_0 \in (0, 1)$. Suppose $\{z(u) : u \in \mathcal{U}\} \subseteq \mathbb{R}^J$ is a collection of vectors satisfying:
1. $\|z(u)\|_2^2 \le \left(\frac{1}{4} + \tau^2\right) |J|$ for every $u \in \mathcal{U}$,
2. $\langle z(u'), z(u'') \rangle \le \tau^2 |J|$ for all distinct $u', u'' \in \mathcal{U}$,
3. for every $u \in \mathcal{U}$, $\langle z(u), \mathbf{1}_I \rangle = (X_I(u) - q_0) |I|$ for some $X_I(u) \in [0, 1]$.

Let $\epsilon > 0$ and suppose $\tau \le \epsilon / 4$. Then the set $B := \{u \in \mathcal{U} : X_I(u) > q_0 + \epsilon\}$ has cardinality $|B| < \frac{1}{\epsilon^2}$.

**Proof.**
Let $L := |B|$. If $L = 0$, the claim is trivial. For $L \ge 1$, every $u \in B$ satisfies $\langle z(u), \mathbf{1}_I \rangle > \epsilon |I|$. By Cauchy–Schwarz against $\mathbf{1}_I$ (with $\|\mathbf{1}_I\|_2^2 = |I|$),
$$\left\|\sum_{u \in B} z(u)\right\|_2^2 \ge \frac{1}{|I|} \left\langle \sum_{u \in B} z(u), \mathbf{1}_I \right\rangle^2 > L^2 \epsilon^2 |I| \ge \frac{1}{2} L^2 \epsilon^2 |J|.$$
On the other hand, expanding the squared norm using (1) and (2),
$$\left\|\sum_{u \in B} z(u)\right\|_2^2 = \sum_{u \in B} \|z(u)\|_2^2 + \sum_{\substack{u', u'' \in B \\ u' \ne u''}} \langle z(u'), z(u'') \rangle \le L\left(\frac{1}{4} + \tau^2\right)|J| + L(L - 1)\tau^2 |J| = \left(\frac{L}{4} + L^2 \tau^2\right)|J|.$$
Dividing both bounds by $L |J| > 0$ yields $L\left(\frac{\epsilon^2}{2} - \tau^2\right) < \frac{1}{4}$. Since $\tau \le \epsilon / 4$, we have $\frac{\epsilon^2}{2} - \tau^2 \ge \frac{7}{16}\epsilon^2 > \frac{1}{4}\epsilon^2$, whence $L < \frac{1}{\epsilon^2}$. $\qquad \square$

---

### Theorem 3 (Complete Resolution of Q3(a) — Exact Threshold $\varepsilon^* = \frac{1}{3}$ for $\mathrm{ma}_{0, \varepsilon}(f) \le 2$)
For every $\sigma > 0$, there exist constants $\alpha = \alpha(\sigma) > 0$ and $n_0(\sigma)$ such that for every even integer $n \ge n_0(\sigma)$, there exists a total Boolean function $F : \{0, 1\}^n \to \{0, 1\}$ with
$$\mathrm{ma}_{0, \frac{1}{3} + \sigma}(F) \le 2 \qquad \text{and} \qquad \mathrm{nd}(F) > \alpha n.$$
Together with `TR97-054` Theorem 5.2(iii) ($\mathrm{ma}_{0, 1/3}(f) \le 2 \implies \mathrm{nd}(f) \le 2$), this establishes that $\varepsilon^* = \frac{1}{3}$ is the exact threshold for depth-$2$ one-sided Merlin–Arthur decision trees.

**Proof.**
Assume without loss of generality that $\sigma \in (0, 1/10)$. Fix constants depending only on $\sigma$ in order:
$$\epsilon := \frac{\sigma}{20}, \qquad k := \left\lceil \frac{10}{\epsilon^3} \right\rceil, \qquad \tau := \frac{\epsilon}{4}, \qquad \beta := \frac{\tau^4 \cdot 3^{-k}}{4(k + 2) \ln 2}, \qquad \alpha := \frac{\beta}{4 \log_2 3}.$$
Let $n = 2 m$ be even, and partition $[n] = A \sqcup B$ with $A = \{1, \dots, m\}$ and $B = \{m + 1, \dots, 2 m\}$. Sample $M := \lceil 2^{\beta n} \rceil$ independent random strings $u^{(1)}, \dots, u^{(M)} \in \{0, 1\}^n$, where for each string $u$ the coordinates are independent with:
- $u_i \sim \mathrm{Bernoulli}(1/2)$ for $i \in A$, and
- $u_j \sim \mathrm{Bernoulli}(1/3)$ for $j \in B$ (so $\Pr[u_j = 1] = 1/3$ and $\Pr[u_j = 0] = 2/3$).

Let $U := \{u^{(1)}, \dots, u^{(M)}\}$ and define $F(x) := \mathbf{1}[x \notin U]$. We show that for all sufficiently large even $n$, with positive probability (in fact $1 - o(1)$), the following four properties hold simultaneously:

1. **Distinctness and $1^n \notin U$:** The probability that $u^{(r)} = u^{(s)}$ for any $r \ne s$ is $(1/2)^m (5/9)^m = (5/18)^m$, so by a union bound $\Pr[|U| < M] \le M^2 (5/18)^{n/2} \to 0$ (as $2 \beta < \frac{1}{2}\log_2(18/5)$). Also $\Pr[1^n \in U] \le M \cdot 6^{-n/2} \to 0$.
2. **High nondeterministic complexity ($\mathrm{nd}(F) > \alpha n$):** For any subset $S \subseteq [n]$ with $|S| = \lfloor \alpha n \rfloor$, a single codeword $u$ satisfies $u|_S = 1^S$ with probability $2^{-|S \cap A|} 3^{-|S \cap B|} \ge 3^{-\alpha n} = 2^{-(\beta/4) n}$. Hence
   $$\Pr\big[\exists S \in \textstyle\binom{[n]}{\lfloor \alpha n \rfloor} \text{ missed by } U\big] \le \binom{n}{\lfloor \alpha n \rfloor} \big(1 - 2^{-(\beta/4) n}\big)^M \le 2^n \exp\!\big(-2^{(3\beta/4) n}\big) \to 0.$$
   When this bad event does not occur and $1^n \notin U$, we have $\mathrm{nd}(F) \ge C_1(F, 1^n) \ge \lfloor \alpha n \rfloor + 1 > \alpha n$.
3. **Linear-size $k$-blocks in $A$ and $B$:** For any $k$ distinct codewords $u_1, \dots, u_k \in U$ and any $a \in \{0, 1\}^k$, define
   $$J_a^A := \{i \in A : (u_1|_i, \dots, u_k|_i) = a\}, \qquad J_a^B := \{j \in B : (u_1|_j, \dots, u_k|_j) = a\}.$$
   Then $\mathbf{E}[|J_a^A|] = 2^{-k} m = \frac{1}{2} 2^{-k} n$ and $\mathbf{E}[|J_a^B|] = (1/3)^{\mathrm{wt}(a)} (2/3)^{k - \mathrm{wt}(a)} m \ge \frac{1}{2} 3^{-k} n$. By the multiplicative Chernoff bound, the probability that $|J_a^A| < \frac{1}{4} 2^{-k} n$ or $|J_a^B| < \frac{1}{4} 3^{-k} n$ is at most $2 \exp(-\frac{1}{16} 3^{-k} n)$. A union bound over all $\le M^k 2^k = 2^{k\beta n + k}$ choices of $(u_1, \dots, u_k, a)$ tends to $0$ since $k \beta \ln 2 < \frac{1}{16} 3^{-k}$.
4. **Centered near-orthogonality on all $k$-blocks:** For each $u \in U$, define centered coordinates $y_i^A(u) := u_i - \frac{1}{2} \in \{-\frac{1}{2}, +\frac{1}{2}\}$ for $i \in A$, and $y_j^B(u) := u_j - \frac{1}{3} \in \{-\frac{1}{3}, +\frac{2}{3}\}$ for $j \in B$. Conditioned on $u_1, \dots, u_k$ satisfying Property 3, for any distinct $u', u'' \in U \setminus \{u_1, \dots, u_k\}$ and any $a \in \{0, 1\}^k$:
   - On $J_a^A$: $\|y^A(u')\|_{J_a^A}^2 = \frac{1}{4} |J_a^A|$ deterministically, and $\langle y^A(u'), y^A(u'') \rangle_{J_a^A}$ is a sum of $|J_a^A|$ independent mean-$0$ terms in $[-\frac{1}{4}, \frac{1}{4}]$ (range $\frac{1}{2}$). By Hoeffding's inequality,
     $$\Pr\big[\langle y^A(u'), y^A(u'') \rangle_{J_a^A} > \tau^2 |J_a^A|\big] \le \exp\!\big(-8 \tau^4 |J_a^A|\big) \le \exp\!\big(-2 \tau^4 3^{-k} n\big).$$
   - On $J_a^B$: $y_j^B(u')^2 \in \{\frac{1}{9}, \frac{4}{9}\}$ has mean $\frac{2}{9}$ and range $\frac{1}{3}$, so Hoeffding gives $\Pr[\|y^B(u')\|_{J_a^B}^2 > (\frac{1}{4} + \tau^2)|J_a^B|] \le \Pr[\|y^B(u')\|_{J_a^B}^2 > (\frac{2}{9} + \tau^2)|J_a^B|] \le \exp(-18 \tau^4 |J_a^B|)$. Similarly, $y_j^B(u') y_j^B(u'') \in [-\frac{2}{9}, \frac{4}{9}]$ has mean $0$ and range $\frac{2}{3}$, so Hoeffding gives
     $$\Pr\big[\langle y^B(u'), y^B(u'') \rangle_{J_a^B} > \tau^2 |J_a^B|\big] \le \exp\!\left(-\frac{9}{2} \tau^4 |J_a^B|\right) \le \exp\!\left(-\frac{9}{8} \tau^4 3^{-k} n\right).$$
   By our choice $\beta = \frac{\tau^4 3^{-k}}{4(k + 2)\ln 2}$, we have $(k + 2)\beta \ln 2 = \frac{1}{4} \tau^4 3^{-k} < \frac{9}{8} \tau^4 3^{-k}$, so a union bound over all $\le M^{k+2} 2^k$ choices of $(u_1, \dots, u_k, a, u', u'')$ tends to $0$ as $n \to \infty$.

Fix a realization of $U$ satisfying Properties 1–4, with $n$ large enough that $\frac{1}{\frac{1}{8} 3^{-k} n - 1} \le \epsilon$. We prove $\mathrm{ma}_{0, \frac{1}{3} + \sigma}(F) \le 2$ via the minimax characterization: fix any $w \in \{0, 1\}^n \setminus U$ and any probability distribution $\nu \in \Delta(U)$. We must exhibit a pair $\{i, j\} \in \binom{[n]}{2}$ with $\Pr_{u \sim \nu}[u_i = w_i \land u_j = w_j] < \frac{1}{3} + \sigma$.

Order $U$ by non-increasing weight under $\nu$, and let $u_1, \dots, u_k$ be the first $k$ codewords with weights $\omega_1 \ge \omega_2 \ge \dots \ge \omega_k \ge 0$. Set $\omega := \sum_{r=1}^k \omega_r \in (0, 1]$ and $U_{\mathrm{rest}} := U \setminus \{u_1, \dots, u_k\}$. Let $m_0 \in \{1, \dots, k\}$ be the largest index with $\omega_{m_0} > 0$, so $\omega_r > 0$ for $r \in [m_0]$ and $\omega_r = 0$ for $r > m_0$. Notice that every $u \in U_{\mathrm{rest}}$ satisfies $\nu(u) \le \omega_k \le \frac{1}{k}$ (since $k \omega_k \le \sum_{r=1}^k \omega_r \le 1$).

For each $a \in \{0, 1\}^k$ (identified with the subset $\{r \in [k] : a_r = 1\} \subseteq [k]$, with complement $\bar{a} = [k] \setminus a$), partition $J_a^A$ and $J_a^B$ according to the bit values of $w$:
$$J_a^{A, (b)} := \{i \in J_a^A : w_i = b\}, \qquad J_a^{B, (b)} := \{j \in J_a^B : w_j = b\} \qquad (b \in \{0, 1\}).$$
Note that on $J_a^{A, (1)}$ (resp. $J_a^{B, (1)}$), the set of indices $r \in [k]$ where $u_r$ agrees with $w$ is $a$, whereas on $J_a^{A, (0)}$ (resp. $J_a^{B, (0)}$), the agreement set is $\bar{a}$. For every $a \in \{0, 1\}^k$, at least one of $|J_a^{A, (1)}| \ge \frac{1}{2}|J_a^A|$ or $|J_a^{A, (0)}| \ge \frac{1}{2}|J_a^A|$ holds (and similarly on $B$). Define:
- $\mathcal{F}^A := \{X \subseteq [k] : |J_X^{A, (1)}| \ge \frac{1}{2}|J_X^A| \text{ or } |J_{\bar{X}}^{A, (0)}| \ge \frac{1}{2}|J_{\bar{X}}^A|\}$, and for each $X \in \mathcal{F}^A$ pick one such qualifying set $I_X^A \in \{J_X^{A, (1)}, J_{\bar{X}}^{A, (0)}\}$.
- $\mathcal{F}_1^B := \{X \subseteq [k] : |J_X^{B, (1)}| \ge \frac{1}{2}|J_X^B|\}$ (with $I_X^{B, 1} := J_X^{B, (1)}$), and $\mathcal{F}_0^B := \{X \subseteq [k] : |J_{\bar{X}}^{B, (0)}| \ge \frac{1}{2}|J_{\bar{X}}^B|\}$ (with $I_X^{B, 0} := J_{\bar{X}}^{B, (0)}$).

Observe three structural facts:
- For every $X \ne Y \in \mathcal{F}^A$, every coordinate in $I_X^A$ has agreement pattern $X$ with $(u_1, \dots, u_k)$ and every coordinate in $I_Y^A$ has agreement pattern $Y \ne X$, so $I_X^A \cap I_Y^A = \emptyset$. Also $A \cap B = \emptyset$.
- Every qualifying set $I$ ($I_X^A$, $I_X^{B, 1}$, or $I_X^{B, 0}$) satisfies $|I| \ge \frac{1}{2}|J| \ge \frac{1}{8} 3^{-k} n$. Moreover, on $I$ the vectors $z(u) := +y(u)$ (when $w|_I \equiv 1$) or $z(u) := -y(u)$ (when $w|_I \equiv 0$) satisfy $\langle z(u'), z(u'') \rangle = \langle y(u'), y(u'') \rangle \le \tau^2 |J|$ and $\langle z(u), \mathbf{1}_I \rangle = (X_I(u) - q_I)|I|$, where $X_I(u) := \frac{1}{|I|}|\{i \in I : u_i = w_i\}|$ and the target bit-match probability is
  $$q_I = \begin{cases} 1/2 & \text{if } I = I_X^A, \\ 1/3 & \text{if } I = I_X^{B, 1}, \\ 2/3 & \text{if } I = I_X^{B, 0}. \end{cases}$$
  By Property 4 and Lemma 4.2, the bad set $B(I) := \{u \in U_{\mathrm{rest}} : X_I(u) > q_I + \epsilon\}$ has $|B(I)| < 1/\epsilon^2$, hence weight $\nu(B(I)) < \frac{1}{\epsilon^2 k} \le \frac{\epsilon}{10}$.
- For any two qualifying sets $I_1, I_2$ (either disjoint, or $I_1 = I_2$), averaging over uniformly random distinct pairs $(i, j) \in I_1 \times I_2$ ($i \ne j$) bounds the tail contribution by:
  - If $I_1 \cap I_2 = \emptyset$:
    $$\mathbf{E}_{i \in I_1, j \in I_2}\big[\Pr_{u \sim \nu}[u \in U_{\mathrm{rest}} \land u_i = w_i \land u_j = w_j]\big] = \sum_{u \in U_{\mathrm{rest}}} \nu(u) X_{I_1}(u) X_{I_2}(u) \le (1 - \omega)(q_{I_1} + \epsilon)(q_{I_2} + \epsilon) + \nu(B(I_1) \cup B(I_2)) \le (1 - \omega) q_{I_1} q_{I_2} + 3\epsilon.$$
  - If $I_1 = I_2 = I$: for each $u$, the fraction of distinct ordered pairs $(i, j) \in I^2$ ($i \ne j$) where $u$ agrees with $w$ is $\frac{|I| X_I(u)(|I| X_I(u) - 1)}{|I|(|I| - 1)} \le X_I(u)^2 + \frac{1}{|I| - 1} \le X_I(u)^2 + \epsilon$, giving at most $(1 - \omega) q_I^2 + 4\epsilon$.
  - For a fixed coordinate $i^* \notin I$ and uniformly random $j \in I$:
    $$\mathbf{E}_{j \in I}\big[\Pr_{u \sim \nu}[u \in U_{\mathrm{rest}} \land u_{i^*} = w_{i^*} \land u_j = w_j]\big] \le \sum_{u \in U_{\mathrm{rest}}} \nu(u) X_I(u) \le (1 - \omega)(q_I + \epsilon) + \nu(B(I)) \le (1 - \omega) q_I + 2\epsilon.$$

Now project $\mathcal{F}^A$ to the positive-weight coordinates $[m_0]$: set $\mathcal{F}' := \{X \cap [m_0] : X \in \mathcal{F}^A\} \subseteq 2^{[m_0]}$. For any $Z \subseteq [m_0]$, taking $a = Z \subseteq [k]$, at least one of $a$ or $\bar{a}$ lies in $\mathcal{F}^A$, whose intersection with $[m_0]$ is $Z$ or $[m_0] \setminus Z$. Hence $\mathcal{F}'$ satisfies the hypothesis of Lemma 4.1 on $[m_0]$ with weights $\omega_1, \dots, \omega_{m_0} > 0$. We split into the two cases of Lemma 4.1:

**Case 1:** There exist $X, Y \in \mathcal{F}^A$ such that $\omega(X \cap Y) = \omega((X \cap [m_0]) \cap (Y \cap [m_0])) \le \frac{\omega}{3}$.
Average over uniformly random distinct $(i, j) \in I_X^A \times I_Y^A$ ($i \ne j$). Since $q_{I_X^A} = q_{I_Y^A} = \frac{1}{2}$, the expected acceptance probability is at most
$$\omega(X \cap Y) + (1 - \omega)\cdot \frac{1}{4} + 4\epsilon \le \frac{\omega}{3} + \frac{1 - \omega}{4} + 4\epsilon = \frac{1}{4} + \frac{\omega}{12} + 4\epsilon \le \frac{1}{3} + \frac{\sigma}{5} < \frac{1}{3} + \sigma.$$

**Case 2:** There exists $r \in [m_0]$ and $X_0 \in \mathcal{F}^A$ such that $X_0 \cap [m_0] = \{r\}$.
We now examine the single block $J_{\{r\}}^B \subseteq B$ (corresponding to the pattern $a = \{r\} \subseteq [k]$, where $u_r = 1$ and $u_s = 0$ for all $s \in [k] \setminus \{r\}$). At least one of the following two subcases holds:

- **Subcase 2a ($|J_{\{r\}}^{B, (0)}| \ge \frac{1}{2} |J_{\{r\}}^B|$, so $Y_0 := \overline{\{r\}} \in \mathcal{F}_0^B$):**
  Notice that $r \notin Y_0$ and $X_0 \cap [m_0] = \{r\}$, so $\omega(X_0 \cap Y_0) = 0$. Consider two test distributions:
  1. Distinct $(i, j) \in I_{X_0}^A \times I_{X_0}^A$: top $k$ contribute $\omega(X_0) = \omega_r$, and the tail contributes at most $(1 - \omega)\frac{1}{4} + 4\epsilon \le \frac{1 - \omega_r}{4} + 4\epsilon$, total $\le \frac{1 + 3\omega_r}{4} + 4\epsilon$.
  2. $(i, j) \in I_{X_0}^A \times I_{Y_0}^{B, 0}$ (disjoint since $A \cap B = \emptyset$): top $k$ contribute $\omega(X_0 \cap Y_0) = 0$, and since $q_{I_{X_0}^A} = \frac{1}{2}$ and $q_{I_{Y_0}^{B, 0}} = \frac{2}{3}$, the tail contributes at most $(1 - \omega)\left(\frac{1}{2} \cdot \frac{2}{3}\right) + 3\epsilon \le \frac{1 - \omega_r}{3} + 3\epsilon$.

  Taking the smaller of the two bounds (using $\frac{4}{13} \cdot \frac{1+3\omega_r}{4} + \frac{9}{13} \cdot \frac{1-\omega_r}{3} = \frac{1 + 3\omega_r + 3 - 3\omega_r}{13} = \frac{4}{13}$):
  $$\min\!\left(\frac{1 + 3\omega_r}{4},\; \frac{1 - \omega_r}{3}\right) + 4\epsilon \le \frac{4}{13} + \frac{\sigma}{5} < \frac{1}{3} + \sigma.$$

- **Subcase 2b ($|J_{\{r\}}^{B, (1)}| \ge \frac{1}{2} |J_{\{r\}}^B|$, so $\{r\} \in \mathcal{F}_1^B$):**
  Here $I := I_{\{r\}}^{B, 1} = J_{\{r\}}^{B, (1)}$ has $q_I = \frac{1}{3}$, and on $I$, $u_r$ agrees with $w$ while every $u_s$ ($s \in [k] \setminus \{r\}$) disagrees with $w$. Since $w \notin U$ and $u_r \in U$, there exists a coordinate $i^* \in [n]$ where $u_r|_{i^*} \ne w|_{i^*}$; necessarily $i^* \notin I$. Consider two test distributions:
  1. Distinct $(i, j) \in I \times I$: top $k$ contribute $\omega_r$, and the tail contributes at most $(1 - \omega)\frac{1}{9} + 4\epsilon \le \frac{1 - \omega_r}{9} + 4\epsilon$, total $\le \frac{1 + 8\omega_r}{9} + 4\epsilon$.
  2. $(i^*, j)$ with $j \sim \mathrm{Unif}(I)$: $u_r$ disagrees at $i^*$ and every $u_s$ ($s \in [k] \setminus \{r\}$) disagrees at $j \in I$, so the top $k$ contribute $0$; the tail contributes at most $(1 - \omega)\frac{1}{3} + 2\epsilon \le \frac{1 - \omega_r}{3} + 2\epsilon$.

  Taking the smaller of the two bounds (using $\frac{3}{11} \cdot \frac{1+8\omega_r}{9} + \frac{8}{11} \cdot \frac{1-\omega_r}{3} = \frac{1 + 8\omega_r + 8 - 8\omega_r}{33} = \frac{9}{33} = \frac{3}{11}$):
  $$\min\!\left(\frac{1 + 8\omega_r}{9},\; \frac{1 - \omega_r}{3}\right) + 4\epsilon \le \frac{3}{11} + \frac{\sigma}{5} < \frac{1}{3} + \sigma.$$

In every case, averaging produces a pair $\{i, j\} \in \binom{[n]}{2}$ with $\Pr_{u \sim \nu}[u_i = w_i \land u_j = w_j] < \frac{1}{3} + \sigma$. By minimax, $\mathrm{ma}_{0, \frac{1}{3} + \sigma}(F) \le 2$. $\qquad \square$

---

### Theorem 5 (Asymptotic Strict Inequality for RTVV's Unbiased Code-Check Function $F_{\text{unif}}$ — Specific Question of Q3(b))
For every $\sigma \in (0, 1/10)$, there exists $\alpha = \alpha(\sigma) > 0$ such that for all sufficiently large $n$, the unbiased random code-check function $F_{\text{unif}} : \{0, 1\}^n \to \{0, 1\}$ of `TR97-054` Theorem 5.3 (which satisfies $\mathrm{nd}(F_{\text{unif}}) > \alpha n$, $\mathrm{err}_1(F_{\text{unif}}) \le \frac{2}{3} + \sigma$, and $\mathrm{err}_2(F_{\text{unif}}) \le \frac{4}{9} + \sigma$) obeys:
$$\frac{2}{3} \le \mathrm{err}_1(F_{\text{unif}}) \le \frac{2}{3} + \sigma \qquad \text{and} \qquad \frac{2}{5} - \sigma \le \mathrm{err}_2(F_{\text{unif}}) \le \frac{2}{5} + \sigma.$$
In particular, $\mathrm{err}_2(F_{\text{unif}}) < \mathrm{err}_1(F_{\text{unif}})^2$ holds with an asymptotic constant gap $\frac{4}{9} - \frac{2}{5} = \frac{2}{45} > 0$.

**Proof.**
Let $U = \{u^{(1)}, \dots, u^{(M)}\} \subseteq \{0, 1\}^n$ be a random unbiased code of size $M = \lceil 2^{\beta n} \rceil$ (each bit i.i.d. $\mathrm{Bernoulli}(1/2)$), choosing $\epsilon := \sigma / 20$, $k := \lceil 10/\epsilon^3 \rceil$, $\tau := \epsilon / 4$, $\beta := \frac{\tau^4 2^{-k}}{4(k + 2)\ln 2}$, and $\alpha := \beta / 4$. As in `TR97-054` Theorem 5.3 and Theorem 3 above, w.h.p. $U$ has minimum distance $> (1/2 - \sigma) n > 1$, $\mathrm{nd}(F_{\text{unif}}) > \alpha n > 2$, $\mathrm{err}_1(F_{\text{unif}}) \le \frac{2}{3} + \sigma$, and on every $k$-block $J_a := \{i \in [n] : (u_1|_i, \dots, u_k|_i) = a\}$ we have $|J_a| \ge 2^{-k-1} n$ and $\langle y(u'), y(u'') \rangle_{J_a} \le \tau^2 |J_a|$ (where $y_i(u) = u_i - \frac{1}{2}$).

- **Lower bound $\mathrm{err}_1(F_{\text{unif}}) \ge \frac{2}{3}$:** Since $\mathrm{nd}(F_{\text{unif}}) > 2$, `TR97-054` Theorem 5.2(ii) ($\mathrm{ma}_{0, 2/3}(f) \le 1 \implies \mathrm{nd}(f) \le 2$) immediately implies $\mathrm{ma}_{0, 2/3}(F_{\text{unif}}) > 1$, hence $\mathrm{err}_1(F_{\text{unif}}) \ge \frac{2}{3}$ (and $\mathrm{err}_1(F_{\text{unif}})^2 \ge \frac{4}{9}$).
- **Upper bound $\mathrm{err}_2(F_{\text{unif}}) \le \frac{2}{5} + \sigma$:** Fix any $w \notin U$ and $\nu \in \Delta(U)$, with top $k$ codewords $u_1, \dots, u_k$, positive-weight prefix $[m_0]$, and transversal family $\mathcal{F} \subseteq 2^{[k]}$ defined on the single coordinate set $[n]$ (every qualifying set $I_X$ has $q_{I_X} = \frac{1}{2}$). Apply Lemma 4.1 to $\mathcal{F}' := \{X \cap [m_0] : X \in \mathcal{F}\}$:
  - *Case 1 ($\omega(X \cap Y) \le \omega / 3$):* Averaging over distinct $(i, j) \in I_X \times I_Y$ yields at most $\frac{\omega}{3} + \frac{1 - \omega}{4} + 4\epsilon \le \frac{1}{3} + \frac{\sigma}{5} < \frac{2}{5} + \sigma$.
  - *Case 2 ($X_0 \cap [m_0] = \{r\}$):* Pick any $i^* \in [n]$ where $u_r|_{i^*} \ne w|_{i^*}$ (so $i^* \notin I_{X_0}$).
    1. Distinct $(i, j) \in I_{X_0} \times I_{X_0}$ gives at most $\omega_r + \frac{1 - \omega_r}{4} + 4\epsilon = \frac{1 + 3\omega_r}{4} + 4\epsilon$.
    2. $(i^*, j)$ with $j \sim \mathrm{Unif}(I_{X_0})$ gives at most $\frac{1 - \omega_r}{2} + 2\epsilon$.

    Using $\frac{2}{5} \cdot \frac{1 + 3\omega_r}{4} + \frac{3}{5} \cdot \frac{1 - \omega_r}{2} = \frac{2}{5}$, the minimum of the two is at most $\frac{2}{5} + 4\epsilon < \frac{2}{5} + \sigma$. By minimax, $\mathrm{err}_2(F_{\text{unif}}) \le \frac{2}{5} + \sigma$.
- **Matching lower bound $\mathrm{err}_2(F_{\text{unif}}) \ge \frac{2}{5} - \sigma$:** Fix $u^{(1)} \in U$ and let $w$ be obtained by flipping coordinate $1$ of $u^{(1)}$. Since $U$ has minimum distance $> 1$, $w \notin U$. Set $U_1 := \{u \in U \setminus \{u^{(1)}\} : u|_1 = w|_1\}$. Conditioned on $u^{(1)}$, the remaining $M - 1$ codewords are independent unbiased strings; by Chernoff and union bounds over the $n$ coordinates and $\binom{n}{2}$ pairs (since $M = \lceil 2^{\beta n} \rceil$ is exponential in $n$), w.h.p. $|U_1| \ge \frac{M}{3}$ and for every $j \ge 2$ and every distinct $j, k \ge 2$:
  $$\Pr_{u \sim \mathrm{Unif}(U_1)}[u|_j = w|_j] \ge \frac{1}{2} - \sigma, \qquad \Pr_{u \sim \mathrm{Unif}(U_1)}[u|_j = w|_j \land u|_k = w|_k] \ge \frac{1}{4} - \sigma.$$
  Define $\nu \in \Delta(U)$ by placing weight $\frac{1}{5}$ on $u^{(1)}$ and weight $\frac{4}{5|U_1|}$ on each $u \in U_1$. Then:
  - For every pair $\{1, j\}$ ($j \ge 2$): $\Pr_{u \sim \nu}[u|_1 = w|_1 \land u|_j = w|_j] \ge \frac{4}{5}\left(\frac{1}{2} - \sigma\right) = \frac{2}{5} - \frac{4}{5}\sigma$.
  - For every pair $\{j, k\}$ ($2 \le j < k \le n$): $\Pr_{u \sim \nu}[u|_j = w|_j \land u|_k = w|_k] \ge \frac{1}{5} + \frac{4}{5}\left(\frac{1}{4} - \sigma\right) = \frac{2}{5} - \frac{4}{5}\sigma$.

  Thus $\mathrm{err}_2(F_{\text{unif}}) \ge \mathrm{err}_2(F_{\text{unif}}, w) \ge \frac{2}{5} - \sigma$. $\qquad \square$

---

## Section 5: Improving $\mathrm{am}_\varepsilon(F) = \Omega(\log n)$ for $\alpha n$-Uniform Codes (Side Question of Q1)

In `TR97-054` Lemma 4.5 (pp. 16–17) and §6 (p. 28), the authors proved $\mathrm{am}_\varepsilon(F) = \Omega(\log n)$ for the check function $F$ of an $s$-uniform code $U$ ($s \ge \frac{n \ln\log n}{\log n}$) of minimum distance $\ge 3$ (in particular, any $\alpha n$-uniform code of minimum distance $\delta n$), and asked to improve this logarithmic lower bound. Combining DNF sparsification with the pseudorandomness of $k$-wise independence against DNFs yields an exponential improvement.

### Theorem 6 (Polynomial Lower Bound on $\mathrm{am}_\varepsilon(F)$ for $\alpha n$-Uniform Codes)
Fix $\alpha \in (0, 1)$ and $\varepsilon \in (0, 1/2)$. For any $\alpha n$-uniform code $U \subseteq \{0, 1\}^n$ with $|U| \le 2^{n - 1}$ (in particular, any $\alpha n$-uniform code of minimum distance $\ge 2$), its check function $F(x) := \mathbf{1}[x \notin U]$ satisfies
$$\mathrm{am}_\varepsilon(F) = \Omega_{\alpha, \varepsilon}\!\left(\frac{\sqrt{n}}{\log n}\right).$$

**Proof.**
Let $\mathbf{u}$ be the uniform distribution on $U$, $\mathbf{w}$ be the uniform distribution on $W = \{0, 1\}^n \setminus U$, and $\mathbf{U}_n$ be the uniform distribution on $\{0, 1\}^n$. Because $U$ is $\alpha n$-uniform, $\mathbf{u}$ is $k$-wise independent with $k := \lfloor \alpha n \rfloor$. Let $\rho := |U| / 2^n \le \frac{1}{2}$. Since $\mathbf{U}_n = \rho \mathbf{u} + (1 - \rho) \mathbf{w}$, for every Boolean function $S : \{0, 1\}^n \to \{0, 1\}$ we have the exact identity
$$\mathbf{E}[S(\mathbf{w})] - \mathbf{E}[S(\mathbf{u})] = \frac{\mathbf{E}[S(\mathbf{U}_n)] - \mathbf{E}[S(\mathbf{u})]}{1 - \rho}, \qquad \text{hence } \big|\mathbf{E}[S(\mathbf{w})] - \mathbf{E}[S(\mathbf{u})]\big| \le 2\big|\mathbf{E}[S(\mathbf{U}_n)] - \mathbf{E}[S(\mathbf{u})]\big|.$$

Set $\delta := \frac{1 - 2\varepsilon}{5} > 0$, and let $S$ be any width-$d$ DNF ($d \ge 2$) of arbitrary size.
1. **DNF Sparsification (Gopalan–Meka–Reingold, CCC 2012 / *Comput. Complex.* 2013 / `arXiv:1205.3534`, Theorem 1.1 / `ECCC TR12-060` Rev. 2 Theorem 1.2, applied at accuracy $\delta/2$):** There exist width-$d$ DNFs $S_\ell, S_u$ of size at most $m \le (d \log_2(1/\delta))^{c_1 d}$ (for an absolute constant $c_1 > 0$) such that $S_\ell(x) \le S(x) \le S_u(x)$ for all $x \in \{0, 1\}^n$ and $\mathbf{E}[S_u(\mathbf{U}_n) - S_\ell(\mathbf{U}_n)] \le \delta$.
2. **$k$-Wise Independence Fools DNFs (Bazzi, *SIAM J. Comput.* 2009; Razborov, *ACM TOCT* 2009; Tal, CCC 2017):** There exists an absolute constant $c_2 > 0$ such that every $k$-wise independent distribution $\delta$-fools every $m$-term DNF whenever $k \ge c_2 (\log_2(m / \delta))^2$.

Since $\log_2(m/\delta) \le c_1 d \log_2(d \log_2(1/\delta)) + \log_2(1/\delta) = O_\varepsilon(d \log d)$, there is a constant $c_3 = c_3(\alpha, \varepsilon) > 0$ such that whenever $d \le c_3 \frac{\sqrt{n}}{\log n}$ (for sufficiently large $n$), we have $k = \lfloor \alpha n \rfloor \ge c_2 (\log_2(m / \delta))^2$. Then $\mathbf{u}$ $\delta$-fools both $S_\ell$ and $S_u$, giving:
$$\mathbf{E}[S(\mathbf{u})] \le \mathbf{E}[S_u(\mathbf{u})] \le \mathbf{E}[S_u(\mathbf{U}_n)] + \delta \le \mathbf{E}[S(\mathbf{U}_n)] + 2\delta,$$
$$\mathbf{E}[S(\mathbf{u})] \ge \mathbf{E}[S_\ell(\mathbf{u})] \ge \mathbf{E}[S_\ell(\mathbf{U}_n)] - \delta \ge \mathbf{E}[S(\mathbf{U}_n)] - 2\delta.$$
Hence $|\mathbf{E}[S(\mathbf{U}_n)] - \mathbf{E}[S(\mathbf{u})]| \le 2\delta$, and therefore
$$\mathbf{E}[S(\mathbf{w})] - \mathbf{E}[S(\mathbf{u})] \le 4\delta = \frac{4}{5}(1 - 2\varepsilon) < 1 - 2\varepsilon.$$
Since $S$ was an arbitrary width-$d$ DNF, we obtain $\mathrm{ps}_\varepsilon(F) > d$, and by `TR97-054` Lemma 3.4 ($\mathrm{am}_\varepsilon(F) \ge \mathrm{ps}_\varepsilon(F)$), we conclude $\mathrm{am}_\varepsilon(F) > c_3 \frac{\sqrt{n}}{\log n}$. $\qquad \square$

*(Remark: Replacing GMR13 with robust-sunflower DNF sparsification via Alweiss–Lovett–Wu–Zhang (2021) / Rao (2020) reduces $m$ to $(O(\log d \cdot \log(1/\delta)))^d$, tightening Theorem 6 to $\mathrm{am}_\varepsilon(F) = \Omega_{\alpha, \varepsilon}(\sqrt{n}/\log\log n)$.)*

---

## Independent Verification (`verify.py`)

The pure-stdlib exact verification script [`verify.py`](./verify.py) independently checks:
1. Exact correctness of the linear-size carry-save NAND circuit $C_{m, z}$ (Lemma 1.1) on all $2^m$ inputs and gate bound $s(m) < 9 m$.
2. Exact $3$-CNF equivalence $\Phi_r(x) = 1 \iff x \in V_r$ (Claim 1.2) via a pure-Python DPLL/unit-propagation SAT enumerator, exact clause count $|\Phi_r| = 3 m s + 2 < 3 n$, exact AM/MA one-sided errors $1/q$, and exact $z$-cylinder hitting at $1^n$ ($C_1(F_{q, z}, 1^n) = z + 1$, giving $\mathrm{nd}(F_{q, z}) \ge z + 1$) for concrete instances $(q, z) \in \{(2, 1), (3, 1), (3, 2), (4, 2)\}$.
3. Full brute-force check over all $2^{12} = 4096$ inputs of the unary-encoded $3$-CNF separation $f_{2, 2}$ ($n = 12$, $\mathrm{am}_{0, 1/2 + \delta} \le 3$, $\mathrm{nd} = 3$).
4. Exact rational (`Fraction`) verification of Theorem 2 tightness on $\mathrm{AND}_d$ ($d = 2, 3, 4, 5$).
5. Exhaustive verification of the Transversal Intersection Lemma (Lemma 4.1) over all transversals of $2^{[m]}$ ($m = 1, 2, 3, 4$) and exact rational minimax verification of Theorem 4's strictness and quantitative gap across all $256$ Boolean functions on $n = 3$, plus concrete $n = 4, 6, 7$ code/hypergraph functions (including the $2$-triangle function $f_2$ with $n = 6, \mathrm{nd} = 4, \mathrm{err}_1 = 2/3, \mathrm{err}_2 = 1/3$).
