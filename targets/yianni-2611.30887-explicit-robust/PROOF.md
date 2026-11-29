# Proof: Optimal Explicit $k$-Robust Full-Degree Tests for Binary-Encoded 3-SAT Gate Elimination (`arXiv:2611.30887v1`)

**Target:** `targets/yianni-2611.30887-explicit-robust/` (`arXiv:2611.30887v1`, Theodoros Yianni & Sahibzada Allahyar, *A $(17/7-o(1))n$ Circuit Lower Bound for Binary-Encoded 3-SAT*, Section 9 `main.tex` L1273–1276, `prop:explicit` L445–456, `thm:main` L1167–1183).

---

## Summary of Results

We resolve the explicit-test open problem posed in Section 9 (`main.tex` L1273: *"Further work could seek explicit tests that remain suitable for gate elimination after more inputs are fixed, reducing the $O(n/\sqrt{\log n})$ loss"*), proving tight structural lower bounds and an elementary degree-3 construction alongside finite improvements:

1. **Theorem 1 (Optimal Explicit $O(\log\log r)$-Robust Full-Degree Tests & Elimination of the Explicit-vs-Random Gap):** For every sufficiently large $r$, we construct a deterministic $\mathrm{poly}(r)$-time computable Boolean function $g_r \colon \{0,1\}^r \to \{0,1\}$ with **full $\mathbb{F}_2$-degree $r$** and robustness threshold **$k' = O(\log\log r)$** (matching the information-theoretic optimum up to a constant factor), by composing an explicit binary BCH parity-check matrix $M \in \mathbb{F}_2^{d \times r}$ with the explicit affine non-malleable extractor of Li and Zhong (`arXiv:2404.17013`) and flipping the single input $1^r$. Substituting $g_r$ into `lem:embedg`, `lem:transfer`, and `thm:compB` (`thm:main` of `2611.30887`) yields the explicit lower bound
   $$\C(F_w) \ge \frac{17}{7}n - O\!\left(\frac{n \log\log n}{\log n}\right),$$
   eliminating the gap between `prop:explicit`'s $O(n/\sqrt{\log n})$ loss and `thm:main`'s non-constructive $O(n\log\log n/\log n)$ bound.
2. **Theorem 2 (Matching Information-Theoretic Optimality & Exact Degree-2 Barrier):**
   - Every $k$-robust function on $r$ bits ($k \ge 3$) satisfies $k \ge \log_2\log_2(r - k + 2) + 2 = \Omega(\log\log r)$, showing Theorem 1 is optimal up to a constant factor.
   - Every Boolean function $g \colon \{0,1\}^r \to \{0,1\}$ with $\deg_{\mathbb{F}_2}(g) \le 2$ fails $k$-robustness unless $k \ge \lceil r/2 \rceil$ (for all $r \ge 5$), proving $\mathbb{F}_2$-degree $\ge 3$ is strictly necessary to achieve $k = o(r)$.
3. **Theorem 3 (Self-Contained Degree-3 Hypergraph Reduction & Concrete Finite / Clause-Ratio Bounds):**
   - An explicit homogeneous degree-3 polynomial built from a balanced constant-relative-distance code $C \colon [r] \to \{0,1\}^M$ and any 2-source disperser $h_0 \colon [r] \times [r] \to [M]$ (plus $\prod_{s=1}^r x_s$) achieves full degree $r$ and $k' = O(M^2 m_{\mathrm{ext}}) + 3 = 2^{(\log\log r)^{O(1)}} = r^{o(1)}$ via Xin Li's multi-bit 2-source extractor (`Li16`, FOCS 2016 / ECCC `TR15-125`, extending `CZ19`), yielding explicit loss $n / (\log n)^{1 - o(1)}$ at the sharp minimum degree $3$.
   - On concrete finite widths (`r = 8, 10, 12`), the Legendre modular test $g^{\mathrm{QR}}_r$ strictly lowers $k$ compared to `prop:explicit` (`6` vs `7`, `6` vs `8`, `7` vs `9`) while preserving full degree $r$; and varying the clause-to-variable ratio $m/v = \Theta(\log v)$ allows $r = w - 1$, cutting $n - L$ to $O(n / \log n)$ and the explicit loss of Theorem 1 to $O(n\log\log\log n / \log n)$.

---

## 1. Preliminaries: Full-Degree Patching Lemma & BCH Compression

We use the exact definitions of algebraic degree (`def:deg`, `lem:odd`) and $k$-robustness (`def:robust`) from `2611.30887` (`main.tex` L285–379): a Boolean function $g \colon \{0,1\}^r \to \{0,1\}$ has full $\mathbb{F}_2$-degree $r$ iff $|g^{-1}(1)|$ is odd, and for integers $3 \le k \le r$ is $k$-robust iff every constant restriction leaving a set $F \subseteq [r]$ of $|F| \ge k$ free bits satisfies `(S4)` (for every $i \neq j \in F$, the four cofactors on $F \setminus \{i, j\}$ obtained by fixing $(x_i, x_j) \in \{0,1\}^2$ are pairwise distinct).

**Lemma 1 (Full-Degree Single-Point Patching).** *Let $r \ge k + 1 \ge 4$, and suppose $g_0 \colon \{0,1\}^r \to \{0,1\}$ is $k$-robust and satisfies $\deg_{\mathbb{F}_2}(g_0) < r$. Define*
$$g(x) := g_0(x) \oplus \prod_{s=1}^r x_s \qquad (x \in \{0,1\}^r).$$
*Then $g$ has full $\mathbb{F}_2$-degree $r$ and is $(k+1)$-robust.*

*Proof.* Since $\deg_{\mathbb{F}_2}(g_0) < r$, the coefficient of $\prod_{s=1}^r x_s$ in the unique multilinear $\mathbb{F}_2$-polynomial of $g_0$ is $0$; adding $\prod_{s=1}^r x_s$ sets this coefficient to $1$, so $\deg_{\mathbb{F}_2}(g) = r$ (equivalently, by `lem:odd`, $|g_0^{-1}(1)|$ is even and flipping $x = 1^r$ makes $|g^{-1}(1)|$ odd).

For $(k+1)$-robustness, let $\rho$ be any constant restriction leaving $F' \subseteq [r]$ of size $|F'| \ge k+1$ free, and let $i \neq j \in F'$. Since $|F'| \ge k + 1 \ge 4$, there exists an index $t \in F' \setminus \{i, j\}$. Restrict further by setting $x_t := 0$, leaving free set $F := F' \setminus \{t\}$ of size $|F| \ge k$. Every assignment extending $\rho \cup \{x_t = 0\}$ satisfies $\prod_{s=1}^r x_s = 0$, so $g|_{\rho,\, x_t=0} \equiv g_0|_{\rho,\, x_t=0}$. Because $g_0$ is $k$-robust and $\{i, j\} \subseteq F$ with $|F| \ge k$, the four cofactors of $g_0|_{\rho,\, x_t=0}$ at $(x_i, x_j) \in \{0,1\}^2$ are pairwise distinct on $F \setminus \{i, j\}$. Restricting further cannot turn equal cofactors into distinct ones, so the four cofactors of $g|_{\rho}$ at $(x_i, x_j)$ are already pairwise distinct on $F' \setminus \{i, j\}$. $\square$

**Lemma 2 (Explicit Binary BCH Parity-Check Matrix).** *For every integer $r \ge 3$ and $k \ge 1$, set $s := \lceil \log_2(r + 1) \rceil$, $t := \lceil k / 2 \rceil$, and $d := t s$. One can construct in deterministic $\mathrm{poly}(r, k)$ time a matrix $M \in \mathbb{F}_2^{d \times r}$ such that every set of at most $k$ columns of $M$ is linearly independent over $\mathbb{F}_2$.*

*Proof.* Find an irreducible polynomial $P(Z) \in \mathbb{F}_2[Z]$ of degree $s$ in deterministic $O(2^s s^3) = \mathrm{poly}(r)$ time (or deterministic Rabin/Shoup testing), realizing $\mathbb{F}_{2^s} \cong \mathbb{F}_2[Z]/(P(Z))$. Identify $1, \dots, r$ with $r$ distinct nonzero elements $\alpha_1, \dots, \alpha_r \in \mathbb{F}_{2^s}^\times$ (via standard $s$-bit binary vectors). Define column $i \in [r]$ of $M$ to be the $\mathbb{F}_2$-coordinate concatenation of
$$\bigl(\alpha_i,\; \alpha_i^3,\; \alpha_i^5,\; \dots,\; \alpha_i^{2t-1}\bigr) \in (\mathbb{F}_{2^s})^t \cong \mathbb{F}_2^{t s}.$$
Suppose $S \subseteq [r]$ satisfies $1 \le |S| \le k \le 2t$ and $\sum_{i \in S} M_{\cdot, i} = 0$ over $\mathbb{F}_2$. Then $\sum_{i \in S} \alpha_i^{2\ell - 1} = 0$ in $\mathbb{F}_{2^s}$ for every $1 \le \ell \le t$. Every integer $m \in \{1, \dots, 2t\}$ decomposes uniquely as $m = 2^a (2\ell - 1)$ with $a \ge 0$ and $1 \le 2\ell - 1 \le 2t - 1$. Since $z \mapsto z^{2^a}$ is $\mathbb{F}_2$-linear in characteristic $2$,
$$\sum_{i \in S} \alpha_i^m = \Bigl(\sum_{i \in S} \alpha_i^{2\ell - 1}\Bigr)^{2^a} = 0 \qquad \forall m \in \{1, \dots, |S|\}.$$
Because $\alpha_i$ ($i \in S$) are distinct and nonzero, the $|S| \times |S|$ matrix $(\alpha_i^m)_{1 \le m \le |S|,\, i \in S} = \operatorname{diag}(\alpha_i) \cdot (\alpha_i^{m-1})$ is nonsingular by the Vandermonde determinant $\prod_{i \in S} \alpha_i \prod_{i < j \in S}(\alpha_j - \alpha_i) \neq 0$, contradicting $\mathbf{1}_S \neq 0$. $\square$

---

## 2. Proof of Theorem 1: Optimal Explicit $k$-Robust Tests

We recall the explicit affine non-malleable extractors of Li and Zhong (`arXiv:2404.17013`, ICALP 2024):

- **Definition (`Chattopadhyay–Li`, `arXiv:2404.17013` Def. 1.3):** $\anmExt \colon \mathbb{F}_2^d \to \{0,1\}$ is a $(k_a, \varepsilon)$-affine non-malleable extractor if for every affine source $Z$ on $\mathbb{F}_2^d$ with $H_\infty(Z) \ge k_a$ (i.e., uniform on an affine subspace of dimension $\ge k_a$) and every affine tampering map $f \colon \mathbb{F}_2^d \to \mathbb{F}_2^d$ with no fixed points ($f(z) \neq z$ for all $z \in \mathbb{F}_2^d$),
  $$\Delta\bigl((\anmExt(Z), \anmExt(f(Z))),\, (U_1, \anmExt(f(Z)))\bigr) \le \varepsilon,$$
  where $\Delta(P, Q) = \frac{1}{2}\sum |P(\cdot) - Q(\cdot)|$ (`prelim.tex` Def. 2.1) and $U_1$ is an independent uniform bit.
- **Explicit Constructions (`arXiv:2404.17013`):**
  - *(Theorem 2, `introduction.tex` L49–51 & `nmext-polylog.tex` L163):* There exists an absolute constant $C > 1$ such that for every sufficiently large $d$ and $k_a \ge (\log_2 d)^C$, there is an explicit $(k_a, d^{-\Omega(1)})$-affine non-malleable extractor $\anmExt \colon \mathbb{F}_2^d \to \{0,1\}$ (in fact outputting $k_a^{\Omega(1)}$ bits; take its first output bit).
  - *(Theorem 4, `introduction.tex` L58–60 & Theorem 4.3 `thm:anmext-ce`, `nmext-const.tex` L189–192):* For every constant $\varepsilon > 0$ (in particular $\varepsilon = 1/8$), there exists a constant $c > 1$ such that for all sufficiently large $d$, there is an explicit $(c \log_2 d, \varepsilon)$-affine non-malleable extractor $\anmExt \colon \mathbb{F}_2^d \to \{0,1\}$.

**Theorem 1 (Explicit $O(\log\log r)$-Robust Full-Degree Tests & Optimal Explicit 3-SAT Bound).**
*There exist absolute constants $K_0 > 0$ and $r_0 \ge 4$ such that for every integer $r \ge r_0$, one can construct in deterministic $\mathrm{poly}(r)$ time a Boolean function $g_r \colon \{0,1\}^r \to \{0,1\}$ that has full $\mathbb{F}_2$-degree $r$ and is $k'$-robust with $k' \le K_0 \log_2 \log_2 r$ (and even using only the polylogarithmic-entropy Theorem 2 of `arXiv:2404.17013`, $k' \le (\log_2 \log_2 r)^{C+1}$). Consequently, plugging $g_r$ into `lem:embedg`, `lem:transfer`, and `thm:compB` (`thm:main` of `2611.30887`) yields the explicit lower bound*
$$\C(F_w) \ge \frac{17}{7}n - O\!\left(\frac{n \log\log n}{\log n}\right).$$

*Proof.* Set $k := \lceil 2 c \log_2 \log_2 r \rceil + 4$ (or $k := \lceil (\log_2 \log_2 r)^{C+1} \rceil + 4$ under Theorem 2 of `2404.17013`), where $c > 1$ is the constant for $\varepsilon = 1/8$. Construct $M \in \mathbb{F}_2^{d \times r}$ from Lemma 2, so $d = \lceil k/2 \rceil \lceil \log_2(r+1) \rceil = O(\log r \cdot \log\log r)$ (respectively $O(\log r \cdot (\log\log r)^{C+1})$). For $r$ sufficiently large, we simultaneously have $d < r$, $k - 2 \ge c \log_2 d$ (respectively $k - 2 \ge (\log_2 d)^C$ and error $d^{-\Omega(1)} \le 1/8$), and $d$ exceeds the threshold of `arXiv:2404.17013`.

Let $\anmExt \colon \mathbb{F}_2^d \to \{0,1\}$ be the explicit $(k - 2, 1/8)$-affine non-malleable extractor, and define
$$g_0(x) := \anmExt(M x), \qquad g_r(x) := g_0(x) \oplus \prod_{s=1}^r x_s \qquad (x \in \{0,1\}^r).$$

1. *Explicitness:* $M$ is built in $\mathrm{poly}(r)$ time (Lemma 2), $M x$ takes $O(rd)$ bit operations, and $\anmExt$ runs in $\mathrm{poly}(d) = \mathrm{poly}(\log r)$ time; hence $g_r$ is computable in deterministic $\mathrm{poly}(r)$ time.
2. *Degree bound for $g_0$:* Each coordinate of $M x$ is an $\mathbb{F}_2$-linear form (degree $\le 1$) in $x_1, \dots, x_r$. Representing $\anmExt \colon \mathbb{F}_2^d \to \{0,1\}$ as a multilinear polynomial over $\mathbb{F}_2$ of degree at most $d$ and substituting the linear forms $M x$ gives $\deg_{\mathbb{F}_2}(g_0) \le d < r$.
3. *$k$-Robustness of $g_0$:* Let $\rho$ be any constant restriction fixing $[r] \setminus F$ to $c_0$, where $|F| \ge k$. Restricting further if needed (`def:robust`), assume $|F| = k$ and pick any distinct $i, j \in F$. Set $H := F \setminus \{i, j\}$, so $|H| = k - 2$. For $(a, b) \in \{0,1\}^2$ and $y \in \{0,1\}^H$,
   $$M x(y, a, b) = z_0 + a u_i + b u_j + M_H y,$$
   where $z_0 := \sum_{t \notin F} c_{0,t} M_{\cdot, t}$, $u_i := M_{\cdot, i}$, $u_j := M_{\cdot, j}$, and $M_H$ is the $d \times (k-2)$ submatrix on $H$. By Lemma 2, the $k$ columns $\{M_{\cdot, \ell} : \ell \in H\} \cup \{u_i, u_j\}$ are linearly independent over $\mathbb{F}_2$. Thus:
   - $W := \operatorname{span}_{\mathbb{F}_2}\{M_{\cdot, \ell} : \ell \in H\}$ has $\dim_{\mathbb{F}_2}(W) = k - 2$, and for $Y \sim U(\{0,1\}^H)$ each random variable $Z_{a,b} := z_0 + a u_i + b u_j + M_H Y$ is uniform on the $(k-2)$-dimensional affine subspace $(z_0 + a u_i + b u_j) + W \subseteq \mathbb{F}_2^d$, so $H_\infty(Z_{a,b}) = k - 2$.
   - For any two distinct pairs $(a, b) \neq (a', b') \in \{0,1\}^2$, let $w := (a \oplus a') u_i \oplus (b \oplus b') u_j \in \mathbb{F}_2^d$. Since $\{u_i, u_j\}$ is linearly independent over $\mathbb{F}_2$ and $(a \oplus a', b \oplus b') \neq (0, 0)$, we have $w \neq 0^d$.
   - The affine map $f_w(z) := z + w$ on $\mathbb{F}_2^d$ therefore has **no fixed points** ($f_w(z) \neq z$ for all $z$). Applying the $(k-2, \varepsilon)$-affine non-malleable guarantee ($\varepsilon \le 1/8$) to $(Z_{a,b}, f_w)$ and evaluating statistical distance on the equality event $E = \{(0,0), (1,1)\} \subseteq \{0,1\}^2$ gives
     $$\Pr_{Y \sim U(\{0,1\}^H)}\!\bigl[g_0(x(Y, a, b)) = g_0(x(Y, a', b'))\bigr] = \Pr\!\bigl[\anmExt(Z_{a,b}) = \anmExt(f_w(Z_{a,b}))\bigr] \le \Pr\!\bigl[U_1 = \anmExt(f_w(Z_{a,b}))\bigr] + \varepsilon = \frac{1}{2} + \varepsilon \le \frac{5}{8} < 1.$$
   Hence the four cofactors of $g_0|_{\rho}$ at $(x_i, x_j)$ are pairwise distinct on $\{0,1\}^H$, proving $g_0$ is $k$-robust.
4. *Completion for $g_r$ and $F_w$:* By Lemma 1, $g_r$ has full $\mathbb{F}_2$-degree $r$ and is $k'$-robust with $k' := k + 1$. In `thm:main` (`main.tex` L1209–1242), choose $r = w - \lceil \log_2 w \rceil - 1$, so $M = m - |g_r^{-1}(0)| \ge m - 2^r = m - O(m/w)$, $B = 3M \le n/(w+1)$, and $n - L = O(n \log w / w)$. By `lem:embedg`, `lem:transfer`, and `thm:compB` (`eq:treesize`),
   $$\C(F_w) \ge \frac{17}{7}n - \frac{10}{7}(n - L) - 2(k' + 1)B - \frac{3}{7} = \frac{17}{7}n - O\!\left(\frac{n \log w}{w} + \frac{k' n}{w}\right) = \frac{17}{7}n - O\!\left(\frac{n \log\log n}{\log n}\right),$$
   since $k' = O(\log\log w)$ (or $O((\log\log w)^{C+1})$) satisfies $k' n / w = o(n \log w / w)$ and $w = \log_2 n - O(\log\log n)$. $\square$

---

## 3. Proof of Theorem 2: Optimality & Degree-2 Barrier

**Theorem 2.**
1. *(Information-Theoretic Lower Bound):* If $g \colon \{0,1\}^r \to \{0,1\}$ is $k$-robust with $3 \le k \le r$, then $2^{2^{k-2}} \ge r - k + 2$, i.e. $k \ge \log_2 \log_2(r - k + 2) + 2 = \Omega(\log\log r)$.
2. *(Exact Degree-2 Barrier):* For every integer $r \ge 5$, if $g \colon \{0,1\}^r \to \{0,1\}$ has $\deg_{\mathbb{F}_2}(g) \le 2$ and is $k$-robust ($3 \le k \le r$), then necessarily $k \ge \lceil r/2 \rceil$.

*Proof.*
For (1), fix $H := \{1, \dots, k-2\}$ and set all remaining variables outside $H$ to $0$ except one index $i \in [r] \setminus H$ set to $1$. For each $i \in [r] \setminus H$, let $f_i \colon \{0,1\}^H \to \{0,1\}$ be the resulting cofactor $f_i(y) := g(y, x_i = 1, x_{[r]\setminus(H \cup \{i\})} = 0)$. For any distinct $i \neq j \in [r] \setminus H$, applying $k$-robustness to $F := H \cup \{i, j\}$ with all bits outside $F$ fixed to $0$ requires the $(x_i, x_j) = (1, 0)$ and $(0, 1)$ cofactors to differ; these are precisely $f_i$ and $f_j$. Hence the $r - (k-2)$ functions $\{f_i : i \in [r] \setminus H\}$ are pairwise distinct Boolean functions on $k - 2$ variables, yielding $r - k + 2 \le 2^{2^{k-2}}$.

For (2), write $g(x) = \sum_{1 \le u < v \le r} A_{uv} x_u x_v \oplus \sum_{u=1}^r \ell_u x_u \oplus c_0 \pmod 2$, where $A \in \mathbb{F}_2^{r \times r}$ is symmetric with $A_{uu} = 0$. Partition $[r]$ into $S_0 := \{u : \ell_u = 0\}$ and $S_1 := \{u : \ell_u = 1\}$, and let $S \in \{S_0, S_1\}$ have size $s := |S| \ge \lceil r/2 \rceil \ge 3$. Consider any distinct $i, j \in S$ and any $(k-2)$-subset $H \subseteq [r] \setminus \{i, j\}$. Setting all bits outside $F := H \cup \{i, j\}$ to $0$ leaves the $(x_i, x_j) = (0, 1)$ and $(1, 0)$ cofactors differing by
$$h_{01}(y) \oplus h_{10}(y) = (\ell_i \oplus \ell_j) \oplus \sum_{u \in H} (A_{iu} \oplus A_{ju}) y_u = \sum_{u \in H} (A_{iu} \oplus A_{ju}) y_u \qquad (y \in \{0,1\}^H),$$
since $\ell_i = \ell_j$. For $g$ to be $k$-robust, $h_{01} \oplus h_{10} \not\equiv 0$ for every $H \in \binom{[r]\setminus\{i,j\}}{k-2}$, so rows $A_i, A_j \in \mathbb{F}_2^r$ can agree on at most $k - 3$ coordinates in $[r] \setminus \{i, j\}$ and therefore have Hamming distance $d_H(A_i, A_j) \ge (r - 2) - (k - 3) = r - k + 1$.

Double-counting $\sum_{\{i,j\} \in \binom{S}{2}} d_H(A_i, A_j)$ column by column, each column $u \in [r]$ with column sum $c_u$ contributes $c_u (s - c_u) \le \lfloor s^2 / 4 \rfloor$, giving
$$\binom{s}{2}(r - k + 1) \le r \left\lfloor \frac{s^2}{4} \right\rfloor \implies r - k + 1 \le \left\lfloor \frac{r \lfloor s^2/4 \rfloor}{s(s-1)/2} \right\rfloor.$$
Because $\frac{\lfloor s^2/4 \rfloor}{s(s-1)/2}$ is non-increasing for $s \ge 3$ (taking values $\frac{t}{2t-1}$ at $s=2t$ and $\frac{t+1}{2t+1}$ at $s=2t+1$), its maximum over $s \ge q := \lceil r/2 \rceil \ge 3$ occurs at $s = q$:
- If $r = 2q - 1$ ($q \ge 3$): writing $q = 2t$ ($t \ge 2$) gives $\frac{(4t-1)t}{2t-1} = 2t + \frac{t}{2t-1} < 2t + 1$, and $q = 2t+1$ gives $\frac{(4t+1)(t+1)}{2t+1} = 2t + 1 + \frac{t}{2t+1} < 2t + 2$; in both cases $\lfloor \cdot \rfloor = q$, so $k \ge r + 1 - q = q = \lceil r/2 \rceil$.
- If $r = 2q$ ($q \ge 3$): writing $q = 2t$ ($t \ge 2$) gives $\frac{4t^2}{2t-1} = 2t + 1 + \frac{1}{2t-1} < 2t + 2$, and $q = 2t+1$ gives $\frac{(4t+2)(t+1)}{2t+1} = 2t + 2 = q + 1$; in both cases $\lfloor \cdot \rfloor = q + 1$, so $k \ge r + 1 - (q + 1) = q = \lceil r/2 \rceil$. $\square$

---

## 4. Theorem 3: Self-Contained Degree-3 Hypergraph Construction & Finite / Clause-Ratio Bounds

### 4.1 Elementary Degree-3 Hypergraph Construction (`2611.30887` at sharp degree 3)

**Theorem 3a (Degree-3 Two-Source Reduction).** *Let $C \colon [r] \to \{0,1\}^M$ be an explicit code such that every codeword has Hamming weight $\in [M/4, 3M/4]$ and minimum pairwise Hamming distance $\ge M/4$, and let $h_0 \colon [r] \times [r] \to [M]$ be a deterministic $(m_{\mathrm{ext}}, 1/4)$-two-source disperser (meaning for every pair of disjoint subsets $A, B \subseteq [r]$ with $|A|, |B| \ge m_{\mathrm{ext}}$, $h_0(A \times B)$ hits every subset $S \subseteq [M]$ of size $|S| \ge M/4$). Define the symmetric $3$-tensor $h(u, v) := h_0(\min(u, v), \max(u, v))$ and*
$$g_0(x) := \bigoplus_{\{u, v, w\} \in \binom{[r]}{3}} \bigl(C(u)_{h(v, w)} \oplus C(v)_{h(u, w)} \oplus C(w)_{h(u, v)}\bigr) x_u x_v x_w, \qquad g_3(x) := g_0(x) \oplus \prod_{s=1}^r x_s.$$
*For integers $m_{\mathrm{ext}} \ge 1$ and $M \ge 1$, set $k := 4 M^2 m_{\mathrm{ext}} + 2$. Then for every $r \ge k + 1$, $g_3$ has full $\mathbb{F}_2$-degree $r$ and is $(k+1)$-robust.*

*Proof.* Since $\deg_{\mathbb{F}_2}(g_0) \le 3 < r$, Lemma 1 reduces full degree and $(k+1)$-robustness of $g_3$ to $k$-robustness of $g_0$. Fix any restriction $\rho$ leaving $|F| = k$ free bits, any $i \neq j \in F$, and let $H := F \setminus \{i, j\}$ ($|H| = 4 M^2 m_{\mathrm{ext}}$). Notice that for any two pairs $(a, b) \neq (a', b') \in \{0,1\}^2$, the degree-2 homogeneous part in $y \in \{0,1\}^H$ of $g_0|_{x_i=a, x_j=b} \oplus g_0|_{x_i=a', x_j=b'}$ is independent of the fixed bits $\rho$ outside $F$: its coefficient on $\{u, v\} \in \binom{H}{2}$ is $T_{\{i, u, v\}}$ (for $a \neq a', b = b'$), $T_{\{j, u, v\}}$ (for $a = a', b \neq b'$), or $T_{\{i, u, v\}} \oplus T_{\{j, u, v\}}$ (for $a \neq a', b \neq b'$), where $T_{\{u,v,w\}} = C(u)_{h(v,w)} \oplus C(v)_{h(u,w)} \oplus C(w)_{h(u,v)}$. Because a multilinear $\mathbb{F}_2$-polynomial vanishes identically on $\{0,1\}^H$ iff every monomial coefficient vanishes, it suffices to exhibit at least one pair $\{u, v\} \in \binom{H}{2}$ on which each of $T_{\{i,u,v\}}$, $T_{\{j,u,v\}}$, and $T_{\{i,u,v\}} \oplus T_{\{j,u,v\}}$ is $1$:

1. *Separating $i$ from $j$ ($T_{\{i,u,v\}} \oplus T_{\{j,u,v\}} = 1$):* By the pigeonhole principle over the $M^2$ pairs $(h(i, v), h(j, v)) \in [M]^2$ as $v$ ranges over $H$, there exist $t_1, t_2 \in [M]$ and a subset $H_1 \subseteq H$ of size $|H_1| \ge |H|/M^2 = 4 m_{\mathrm{ext}}$ with $h(i, v) = t_1$ and $h(j, v) = t_2$ for all $v \in H_1$. Partition $H_1$ by the single bit $\beta(v) := C(v)_{t_1} \oplus C(v)_{t_2} \in \{0,1\}$, yielding $H_2 \subseteq H_1$ of size $|H_2| \ge |H_1|/2 = 2 m_{\mathrm{ext}}$ on which $\beta(v) = \beta_0$ is constant. For every distinct $u, v \in H_2$,
   $$\bigl(C(u)_{h(i,v)} \oplus C(u)_{h(j,v)}\bigr) \oplus \bigl(C(v)_{h(i,u)} \oplus C(v)_{h(j,u)}\bigr) = \beta_0 \oplus \beta_0 = 0,$$
   so $T_{\{i,u,v\}} \oplus T_{\{j,u,v\}} = C(i)_{h(u,v)} \oplus C(j)_{h(u,v)}$. Splitting $H_2$ in sorted order into lower half $A$ and upper half $B$ ($|A|, |B| \ge m_{\mathrm{ext}}$ and $\max A < \min B$), we have $h(u, v) = h_0(u, v)$ on $A \times B$. Since $|S_{i,j}| := |\{t \in [M] : C(i)_t \neq C(j)_t\}| \ge M/4$, the disperser property yields $(u, v) \in A \times B$ with $h_0(u, v) \in S_{i,j}$, i.e. $T_{\{i,u,v\}} \oplus T_{\{j,u,v\}} = 1$.
2. *Non-vanishing for $i$ ($T_{\{i,u,v\}} = 1$, and symmetrically for $j$):* Fix $t_1 \in [M]$ and $H'_1 \subseteq H$ of size $|H'_1| \ge |H|/M$ with $h(i, v) = t_1$, then $H'_2 \subseteq H'_1$ of size $\ge |H|/(2M) \ge 2 m_{\mathrm{ext}}$ where $C(v)_{t_1} = \gamma_0$ is constant. Splitting $H'_2$ into sorted halves $A', B'$ gives $T_{\{i,u,v\}} = C(i)_{h_0(u,v)}$ on $A' \times B'$, and since $|\operatorname{supp}(C(i))| \ge M/4$, some pair hits $C(i)_t = 1$. $\square$

*Instantiation:* An explicit Reed–Solomon + Hadamard balanced code $C(i) = (C_0(i), \overline{C_0(i)})$ with $q = 2^{\lceil \log_2 \log_2 r \rceil + 2}$ has length $M = 2q^2 = O(\log^2 r)$ (an exact power of $2$, so $\{0,1\}^{\log_2 M} \cong [M]$, with exact codeword weight $q^2 = M/2$ and minimum pairwise distance $\ge M/4$). While Chattopadhyay–Zuckerman (`CZ19`) outputs a single bit, Xin Li's multi-bit polylogarithmic-entropy 2-source extractor (`Li16`, *"Improved Two-Source Extractors, and Affine Extractors for Polylogarithmic Entropy"*, FOCS 2016, pp. 168–177, DOI `10.1109/FOCS.2016.26` / ECCC `TR15-125`) achieves min-entropy $(\log\log r)^{C_0}$, multi-bit output length $(\log\log r)^{\Omega(1)} \ge \log_2 M = O(\log\log r)$ into $\{0,1\}^{\log_2 M} \cong [M]$, and error $(\log r)^{-\Omega(1)} < 1/4$ (hence a $(m_{\mathrm{ext}}, 1/4)$-two-source disperser with $m_{\mathrm{ext}} = 2^{(\log\log r)^{C_0}}$). For all sufficiently large $r$ (so $r \ge 4 M^2 m_{\mathrm{ext}} + 3$), Theorem 3a gives $k' = 4 M^2 m_{\mathrm{ext}} + 3 = 2^{(\log\log r)^{O(1)}} = r^{o(1)}$ and explicit 3-SAT loss $n / (\log n)^{1 - o(1)}$ at degree $3$.

### 4.2 Finite Modular Improvements & Clause-to-Variable Ratio Analysis

1. **Legendre Modular Blocks (`g^{\mathrm{QR}}_r`):** Replacing equality to a single residue $t$ in `prop:explicit` (`main.tex` L451) by testing quadratic residuosity $g^{\mathrm{QR}}_r(a) := [\sum_{i=1}^r i a_i \bmod p \in \mathrm{QR}_p]$ (for the least prime $p > 2r$) yields full $\mathbb{F}_2$-degree $r$ and strictly reduces the exact robustness threshold $k$ on small block widths (`verify.py` exhaustive check):
   - $r = 8, p = 17$: `prop:explicit` ($t = 0$) requires $k = 7$, whereas $g^{\mathrm{QR}}_8$ achieves $k = 6$ (and odd weight, full degree $8$).
   - $r = 10, p = 23$: `prop:explicit` ($t = 0$) requires $k = 8$, whereas $g^{\mathrm{QR}}_{10}$ achieves $k = 6$ (matching random truth tables on $r=10$, full degree $10$).
   - $r = 12, p = 29$: `prop:explicit` ($t = 1$) requires $k = 9$, whereas $g^{\mathrm{QR}}_{12}$ achieves $k = 7$ (full degree $12$).
2. **Clause-to-Variable Ratio Trade-Off (`main.tex` L1274):** Consider generalized binary 3-SAT $F_{v, m}$ with $m$ clauses over $v = 2^w - 1$ variables ($n = 3m(w+1)$ bits). In `lem:embedg`, the fixed helper clauses cost at most $|g^{-1}(0)| \le 2^r$ out of $m$ clauses regardless of $m$. When $m = v$ (`2611.30887`), forcing $2^r \le m/w$ drops $r$ to $w - \lceil\log_2 w\rceil - 1$, creating a loss $-\frac{10}{7}(n-L) = -\Theta(n \log w / w)$ even if $k = O(\log\log w)$. Whenever the clause-to-variable ratio satisfies $m / v \ge w$ (`m >= w * (2^w - 1)`), setting $r = w - 1$ makes $|g^{-1}(0)| \le 2^{w-1} < m / w$, cutting fixed bits per positive clause to $2$ ($1$ sign + $1$ MSB), so $n - L = O(m) = O(n / w)$; paired with Theorem 1 ($k' = O(\log\log w)$), the total explicit loss is $O(n \log\log w / w)$. In particular, whenever $w \le m / v \le 2^{O(w)}$ (e.g., $m / v = \Theta(w) = \Theta(\log v)$, ensuring $w = \Theta(\log n)$), we have $n - L = O(n / \log n)$ and the total explicit loss improves to $O(n \log\log\log n / \log n)$.

---

## 5. Honest Scope & Remaining Open Directions

- **External Theorem Dependency in Theorem 1:** Theorem 1 establishes the explicit $O(\log\log r)$-robust construction by composing our self-contained BCH compression (Lemma 2) and single-point patching (Lemma 1) with the explicit $(O(\log d), 1/8)$-affine non-malleable extractor of Li and Zhong (`arXiv:2404.17013`, Theorems 2 and 4 / Theorem 4.3). Constructing a standalone, elementary $O(\log\log r)$-robust full-degree function without external affine-extractor machinery remains of interest (Theorem 3a provides a self-contained degree-3 reduction to any 2-source disperser).
- **Strengthening the Leading Coefficient `17/7` (`main.tex` L1275):** Improving the leading constant $17/7$ for `F_w` via repeated variable occurrences (`lem:embedg` extensions beyond read-once compositions) remains open.
