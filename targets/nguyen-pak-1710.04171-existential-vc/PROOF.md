# Linear VC-Dimension for Existential Short Presburger Formulas

**Target:** Danny Nguyen and Igor Pak, *"VC-dimension of short Presburger formulas"*, `arXiv:1710.04171v1` (*Combinatorica* 39 (2019), 923–932, `doi:10.1007/s00493-018-4004-x`), Section 3.2 (`main.tex:865–879`).

**Answer:** **YES.** Even purely **existential** short Presburger formulas—with a **single** conjunction of $6$ linear inequalities (a single polyhedron in $\mathbb{R}^5$, no disjunctions, no negations) and singleton object and parameter variables $x, y \in \mathbb{Z}$—achieve **linear** VC-dimension $\mathrm{VC}(F) = \Omega(\phi(F))$ in the bit length $\phi(F)$, and can be constructed deterministically in quadratic bit time $O(d^2)$. (This matches the polynomial-in-$\phi$ upper bound of Theorem 4 up to a constant exponent and improves upon the $\Omega(\phi(F)^{1/2})$ probabilistic and $\Omega(\phi(F)^{1/3})$ deterministic $\exists \forall$ lower bounds of Theorems 2–3.)

---

## 1. Main Theorem

Recall the notation of `arXiv:1710.04171v1` (§1.2–1.3, `main.tex:550–615`): we work in Presburger Arithmetic $\mathrm{PA} = (\mathbb{Z}, <, +)$, where atoms are linear inequalities with integer coefficients and constants encoded in binary. For fixed $k, t \in \mathbb{Z}_{\ge 1}$, $\mathrm{Short\text{-}PA}_{k,t}$ denotes the class of PA-formulas with at most $k$ variables (free and quantified combined) and at most $t$ inequalities, and $\phi(F)$ denotes the total bit length of $F$.

Define the **Pell sequence** $(P_n)_{n \ge 0}$ by
$$P_0 = 0, \qquad P_1 = 1, \qquad P_{n+1} = 2 P_n + P_{n-1} \quad (n \ge 1).$$

**Theorem 1 (Existential short PA with linear VC-dimension).**
For every integer $d \ge 1$, set $p := P_{2d+1}$ and $q := P_{2d+2}$, and define the partitioned existential Presburger formula $F_d(x;\, y)$ (with singleton object variable $x \in \mathbb{Z}$, singleton parameter variable $y \in \mathbb{Z}$, and three existentially quantified variables $u, v, v_0 \in \mathbb{Z}$) by
$$F_d(x;\, y) \;:=\; \exists u, v, v_0 \in \mathbb{Z} \;:\; \begin{cases}
x - u \le 0, \\
-3 x + 2 u \le 0, \\
p x - q v_0 \le 0, \\
-p x + q v_0 \le q - 1, \\
p y - p u - q v \le 0, \\
p x - 2 p y + 2 p u + 2 q v - q v_0 \le 0.
\end{cases}$$
Equivalently, $F_d(x;\, y)$ asserts the existence of $u, v, v_0 \in \mathbb{Z}$ such that
$$x \le u \le \tfrac{3}{2} x, \qquad 0 \le q v_0 - p x \le q - 1, \qquad 0 \le q v - p(y - u) \le \tfrac{1}{2}(q v_0 - p x). \tag{1}$$
Then:
1. $F_d \in \mathrm{Short\text{-}PA}_{5, 6}$ is purely existential, and its matrix defines a single polyhedron $K_d \subseteq \mathbb{R}^5$ with at most $6$ facets (so $\{(x, y) \in \mathbb{Z}^2 : F_d(x; y)\} = \mathrm{proj}_{(x,y)}(K_d \cap \mathbb{Z}^5)$).
2. $\phi(F_d) = O(d)$, and $F_d$ is computable deterministically in $O(d^2)$ bit operations.
3. $\mathrm{VC}(F_d) \ge d$. Explicitly, the $d$-element set
   $$A_d := \{P_2, P_4, \dots, P_{2d}\} \subset \mathbb{Z}_{>0}$$
   is shattered by $\mathcal{S}_{F_d} = \{S_b : b \in \mathbb{Z}\}$ via the parameters
   $$y_S := \sum_{j \in S} P_{2j} \in \mathbb{Z}_{\ge 0} \qquad (S \subseteq \{1, \dots, d\}),$$
   satisfying $F_d(P_{2i};\, y_S) \iff i \in S$ for all $1 \le i \le d$ and all $S \subseteq \{1, \dots, d\}$.

In particular, $\mathrm{VC}(F_d) = \Omega(\phi(F_d))$ (while $\mathrm{vc}(F_d) \le 1$ for each fixed $d$ by Theorem 1 of Nguyen–Pak).

*(Note: If atoms must be written using strict inequality $<$ exclusively, replacing each $L \le R$ by $L < R + 1$ preserves membership in $\mathrm{Short\text{-}PA}_{5, 6}$ and $\phi(F_d) = O(d)$.)*

---

## 2. Proof of Theorem 1

### Lemma 1 (Elementary Pell identities)
For the Pell sequence $(P_n)_{n \ge 0}$:
1. $0 = P_0 < 1 = P_1 < P_2 < P_3 < \cdots$, with $P_{n+1} \ge 2 P_n$ for all $n \ge 0$ and $P_{n+1} > 2 P_n$ for all $n \ge 2$.
2. $P_{n+2} \ge 5 P_n$ for all $n \ge 0$, and $P_n < 3^n$ for all $n \ge 0$.
3. For every integer $s \ge 1$,
   $$\sum_{j=1}^{s-1} P_{2j} < \frac{1}{4} P_{2s}. \tag{2}$$
4. For every integer $n \ge 1$,
   $$P_{n+1} P_{n-1} - P_n^2 = (-1)^n. \tag{3}$$
5. For all integers $1 \le k \le m - 1$,
   $$P_m P_{k-1} - P_{m-1} P_k = (-1)^k P_{m - k}. \tag{4}$$

**Proof.**
(1) Clearly $P_0 = 0, P_1 = 1, P_2 = 2, P_3 = 5$. By induction, $P_{n+1} = 2 P_n + P_{n-1} > 2 P_n$ whenever $P_{n-1} \ge 1$ (i.e., $n \ge 2$), while $P_1 = 1 > 0 = 2 P_0$ and $P_2 = 2 = 2 P_1$.

(2) For $n \ge 0$, $P_{n+2} = 2 P_{n+1} + P_n \ge 4 P_n + P_n = 5 P_n$ by (1). For the upper bound, $P_0 = 0 < 1 = 3^0$, $P_1 = 1 < 3 = 3^1$, and if $P_k < 3^k$ for all $k \le n$ ($n \ge 1$), then $P_{n+1} = 2 P_n + P_{n-1} < 2 \cdot 3^n + 3^{n-1} < 3^{n+1}$.

(3) Induction on $s \ge 1$. For $s = 1$, the empty sum is $0 < \frac{1}{2} = \frac{1}{4} P_2$. If (2) holds for $s \ge 1$, then by (2) of this lemma,
$$\sum_{j=1}^{s} P_{2j} = \sum_{j=1}^{s-1} P_{2j} + P_{2s} < \frac{5}{4} P_{2s} \le \frac{5}{4} \cdot \frac{1}{5} P_{2s+2} = \frac{1}{4} P_{2s+2}.$$

(4)–(5) Let $M := \begin{pmatrix} 2 & 1 \\ 1 & 0 \end{pmatrix}$. By a direct induction on $n \ge 0$ (with the convention $P_{-1} := 1$, or for $n \ge 1$ directly from $M^1 = \begin{pmatrix} P_2 & P_1 \\ P_1 & P_0 \end{pmatrix}$ and the recurrence $P_{n+2} = 2 P_{n+1} + P_n$), we have
$$M^n = \begin{pmatrix} P_{n+1} & P_n \\ P_n & P_{n-1} \end{pmatrix} \qquad (n \ge 1).$$
Taking determinants gives $P_{n+1} P_{n-1} - P_n^2 = \det(M)^n = (-1)^n$, proving (4). Hence, for every $1 \le k \le m - 1$,
$$(M^k)^{-1} = (-1)^k \begin{pmatrix} P_{k-1} & -P_k \\ -P_k & P_{k+1} \end{pmatrix},$$
and multiplying $M^{m-1} (M^k)^{-1} = M^{m - 1 - k}$ (valid also when $k = m - 1$, since $M^0 = I_2$ has $(1,1)$-entry $1 = P_1 = P_{m - (m-1)}$) and comparing the $(1,1)$-entries yields
$$(-1)^k (P_m P_{k-1} - P_{m-1} P_k) = P_{m - k},$$
which is (5). $\square$

---

### Verification of Parts (1)–(3) of Theorem 1

**Equivalence with (1), Part (1), and Part (2).**
The six displayed inequalities in $F_d(x; y)$ are literal rearrangements of the three double inequalities in (1), after clearing the denominators $2$ by multiplying through by $2$. There are $5$ variables ($x, y, u, v, v_0$) and $6$ linear inequalities connected by conjunction alone, so $F_d \in \mathrm{Short\text{-}PA}_{5, 6}$ defines the projection onto $(x, y)$ of the integer points of a single polyhedron $K_d \subseteq \mathbb{R}^5$ with at most $6$ facets. By Lemma 1(2), $1 \le p = P_{2d+1} < q = P_{2d+2} < 3^{2d+2}$, so every coefficient and constant in $F_d$ (drawn from $\{0, \pm 1, \pm 2, -3, \pm p, \pm 2p, \pm q, 2q, q - 1\}$) has binary length at most $\lceil (2d + 2) \log_2 3 \rceil + 2 = O(d)$. Since $F_d$ has $O(1)$ symbols and coefficients, $\phi(F_d) = O(d)$. Computing $P_0, \dots, P_{2d+2}$ via the recurrence performs $2d + 1$ bit-shifts and additions on $O(d)$-bit integers, taking $O(d^2)$ bit operations deterministically.

**Proof of Part (3) (shattering $A_d$).**
By Lemma 1(1), $0 < P_2 < P_4 < \dots < P_{2d}$, so $|A_d| = d$. Define the linear map $L : \mathbb{Z}^2 \to \mathbb{Z}$ by
$$L(a, b) := q b - p a.$$
For each $i \in \{1, \dots, d\}$, set
$$\mathbf{e}_i := (P_{2i},\, P_{2i-1}) \in \mathbb{Z}^2, \qquad \mathbf{f}_i := (P_{2i-1},\, P_{2i-2}) \in \mathbb{Z}^2.$$
By Lemma 1(4) with $n = 2i - 1$ (odd),
$$\det \begin{pmatrix} P_{2i} & P_{2i-1} \\ P_{2i-1} & P_{2i-2} \end{pmatrix} = P_{2i} P_{2i-2} - P_{2i-1}^2 = -1,$$
so $\{\mathbf{e}_i, \mathbf{f}_i\}$ is a $\mathbb{Z}$-basis of $\mathbb{Z}^2$. Applying Lemma 1(5) with $m = 2d + 2$ to $k = 2i$ and $k = 2i - 1$ (both in $\{1, \dots, 2d\}$) yields
$$r_i := L(\mathbf{e}_i) = q P_{2i-1} - p P_{2i} = P_{2(d + 1 - i)},$$
$$s_i := -L(\mathbf{f}_i) = -(q P_{2i-2} - p P_{2i-1}) = P_{2(d + 1 - i) + 1}.$$
Because $1 \le d + 1 - i \le d$, we have $2(d + 1 - i) \ge 2$ and $2(d + 1 - i) \le 2d < 2d + 2$. Hence Lemma 1(1) gives
$$0 < r_i \le q - 1 \qquad \text{and} \qquad s_i > 2 r_i \qquad (1 \le i \le d). \tag{5}$$

Now fix any $i \in \{1, \dots, d\}$ and any $S \subseteq \{1, \dots, d\}$, and evaluate $F_d(x_i;\, y_S)$ where $x_i = P_{2i}$ and $y_S = \sum_{j \in S} P_{2j}$.

*Step 1: Uniqueness of $v_0$.* Since $q \ge P_4 = 12 > 0$, any two distinct integers $v_0 \neq v'_0$ produce values of $q v_0 - p x_i$ differing by a nonzero multiple of $q$, so at most one integer $v_0$ satisfies $0 \le q v_0 - p x_i \le q - 1$. By (5), $v_0 = P_{2i-1}$ satisfies $q P_{2i-1} - p P_{2i} = L(\mathbf{e}_i) = r_i \in \{1, \dots, q - 1\}$. Therefore $v_0 = P_{2i-1}$ is the unique valid choice, and $F_d(x_i;\, y_S)$ holds if and only if there exist $u, v \in \mathbb{Z}$ with
$$P_{2i} \le u \le \tfrac{3}{2} P_{2i} \qquad \text{and} \qquad 0 \le L(y_S - u,\, v) \le \tfrac{1}{2} r_i. \tag{6}$$

*Step 2: Sufficiency ($i \in S \implies F_d(x_i;\, y_S)$).* Suppose $i \in S$, and choose
$$u := \sum_{\substack{j \in S \\ j \le i}} P_{2j} = P_{2i} + \sum_{\substack{j \in S \\ j < i}} P_{2j}, \qquad v := \sum_{\substack{j \in S \\ j > i}} P_{2j-1}, \qquad v_0 := P_{2i-1}.$$
(Clearly $u, v, v_0 \in \mathbb{Z}_{\ge 0}$.) Since every $P_{2j} > 0$ for $j \ge 1$, Lemma 1(3) (with $s = i$) gives
$$P_{2i} \le u \le P_{2i} + \sum_{j=1}^{i-1} P_{2j} < \frac{5}{4} P_{2i} < \frac{3}{2} P_{2i}.$$
Moreover, $(y_S - u,\, v) = \sum_{j \in S,\, j > i} (P_{2j}, P_{2j-1}) = \sum_{j \in S,\, j > i} \mathbf{e}_j$. By linearity of $L$ and Lemma 1(3) (with $s = d + 1 - i \ge 1$, substituting $t = d + 1 - j \in \{1, \dots, d - i\}$),
$$0 \le L(y_S - u,\, v) = \sum_{\substack{j \in S \\ j > i}} r_j = \sum_{\substack{j \in S \\ j > i}} P_{2(d + 1 - j)} \le \sum_{t=1}^{d - i} P_{2t} < \frac{1}{4} P_{2(d + 1 - i)} = \frac{1}{4} r_i < \frac{1}{2} r_i.$$
Thus $(u, v, v_0)$ satisfies (6) (hence (1)), so $F_d(x_i;\, y_S)$ is true.

*Step 3: Necessity ($i \notin S \implies \neg F_d(x_i;\, y_S)$).* Suppose $i \notin S$, and assume for a contradiction that $u, v \in \mathbb{Z}$ satisfy (6). Define
$$y_{\mathrm{lo}} := \sum_{\substack{j \in S \\ j < i}} P_{2j}, \qquad y_{\mathrm{hi}} := \sum_{\substack{j \in S \\ j > i}} P_{2j}, \qquad v_{\mathrm{hi}} := \sum_{\substack{j \in S \\ j > i}} P_{2j-1}.$$
Because $i \notin S$, we have $y_S = y_{\mathrm{lo}} + y_{\mathrm{hi}}$. Set the integer vector
$$\mathbf{w} = (\delta, w_2) := (u - y_{\mathrm{lo}},\, v_{\mathrm{hi}} - v) = (y_{\mathrm{hi}},\, v_{\mathrm{hi}}) - (y_S - u,\, v) \in \mathbb{Z}^2.$$
By Lemma 1(3), $0 \le y_{\mathrm{lo}} \le \sum_{j=1}^{i-1} P_{2j} < \frac{1}{4} P_{2i}$. Combining this with $P_{2i} \le u \le \frac{3}{2} P_{2i}$ yields
$$\frac{3}{4} P_{2i} < \delta \le \frac{3}{2} P_{2i}. \tag{7}$$
Similarly, since $(y_{\mathrm{hi}}, v_{\mathrm{hi}}) = \sum_{j \in S,\, j > i} \mathbf{e}_j$, the exact same estimate as in Step 2 gives $0 \le L(y_{\mathrm{hi}}, v_{\mathrm{hi}}) < \frac{1}{4} r_i$. Subtracting $0 \le L(y_S - u, v) \le \frac{1}{2} r_i$ gives
$$-\frac{1}{2} r_i \le L(\mathbf{w}) < \frac{1}{4} r_i. \tag{8}$$

Since $\{\mathbf{e}_i, \mathbf{f}_i\}$ is a $\mathbb{Z}$-basis of $\mathbb{Z}^2$, write $\mathbf{w} = k \mathbf{e}_i + \ell \mathbf{f}_i$ with integers $k, \ell \in \mathbb{Z}$. Then
$$\delta = k P_{2i} + \ell P_{2i-1}, \qquad L(\mathbf{w}) = k r_i - \ell s_i.$$
We rule out all values of $\ell \in \mathbb{Z}$:
- **If $\ell \ge 1$:** By (8) and $s_i > 2 r_i$ from (5),
  $$k r_i = L(\mathbf{w}) + \ell s_i > -\frac{1}{2} r_i + 2 \ell r_i \ge \frac{3}{2} r_i.$$
  Since $r_i > 0$ and $k \in \mathbb{Z}$, we obtain $k \ge 2$. As $P_{2i-1} \ge 1 > 0$, this forces
  $$\delta = k P_{2i} + \ell P_{2i-1} > 2 P_{2i} > \frac{3}{2} P_{2i},$$
  contradicting (7).
- **If $\ell \le -1$:** By (8) and $s_i > 2 r_i$ from (5),
  $$k r_i = L(\mathbf{w}) + \ell s_i < \frac{1}{4} r_i + 2 \ell r_i \le -\frac{7}{4} r_i.$$
  Since $r_i > 0$ and $k \in \mathbb{Z}$, we obtain $k \le -2$. As $\ell \le -1$ and $P_{2i-1} > 0$, this forces
  $$\delta = k P_{2i} + \ell P_{2i-1} < -2 P_{2i} < 0,$$
  contradicting (7).
- **If $\ell = 0$:** Then (8) becomes $-\frac{1}{2} r_i \le k r_i < \frac{1}{4} r_i$. Since $r_i > 0$ and $k \in \mathbb{Z}$, this forces $k = 0$, hence $\delta = 0$, contradicting $\delta > \frac{3}{4} P_{2i} > 0$ in (7).

Therefore no such $(u, v)$ exists, and $F_d(x_i;\, y_S)$ is false. This proves $A_d$ is shattered by $\mathcal{S}_{F_d}$, so $\mathrm{VC}(F_d) \ge d$. $\blacksquare$

---

## 3. Corollaries & Remarks

1. **Two existential variables, $4$ inequalities ($\mathrm{Short\text{-}PA}_{5, 4}$):** Passing $(x_1, x_2) = (P_{2i}, P_{2(d+1-i)})$ directly drops $v_0$ and yields the $4$-inequality formula
   $$F'_d(x_1, x_2;\, y) := \exists u, v \in \mathbb{Z} : x_1 \le u \land 2u \le 3x_1 \land 0 \le qv - p(y - u) \land 2(qv - p(y - u)) \le x_2,$$
   which shatters $\{(P_{2i}, P_{2(d+1-i)}) : 1 \le i \le d\}$ via the same parameters $y_S$ with $\phi(F'_d) = O(d)$.

2. **Bounded polytope and non-negative-integer ($\mathbb{Z}_{\ge 0}$) versions:**
   - Adding the three inequalities $x \le q$, $0 \le y$, and $y \le q$ to $F_d(x; y)$ produces $F_d^{\mathrm{bdd}}(x; y) \in \mathrm{Short\text{-}PA}_{5, 9}$ whose underlying real feasible region is a **compact polytope** in $\mathbb{R}^5$ (since $x \le u \le \frac{3}{2} x$ already gives $x \ge 0$, so $x, y \in [0, q]$, $u \in [0, \frac{3}{2} q]$, $v_0 \in [0, p + 1)$, and $v \in [-\frac{3}{2} p, p + \frac{1}{2})$), so both $\Gamma$ and $\mathrm{proj}(\Gamma)$ are finite sets. Because $0 < P_{2i} < q$ and $0 \le y_S \le \sum_{j=1}^d P_{2j} < \frac{1}{4} P_{2d+2} < q$, $F_d^{\mathrm{bdd}}$ still shatters $A_d$.
   - Adding $v \ge 0$ restricts all witnesses $(x, y, u, v, v_0)$ to $\mathbb{Z}_{\ge 0}^5$ (since $x > 0$ already forces $u \ge x > 0$ and $q v_0 \ge p x > 0 \implies v_0 \ge 1$, and all witnesses in Step 2 have $v \ge 0$), so the same bound holds over $(\mathbb{N}, <, +)$.

3. **Single 1D existential set under pure integer translations:** Define the finite set $T_d \subseteq \mathbb{Z}_{\ge 0}$ by
   $$G_d(t) := \exists w, u, v, v_0 \in \mathbb{Z} : 0 \le t - q w \le q - 1 \;\land\; 0 \le w \le q \;\land\; F_d^{\text{inner}}(t - q w,\, w,\, u,\, v,\, v_0),$$
   where $F_d^{\text{inner}}$ is the $6$-inequality matrix of $F_d$ (explicitly, $8$ linear inequalities without $0 \le w \le q$, or $10$ with it; the largest coefficient has size $pq + 2p = O(9^{2d})$, still $O(d)$ bits). For any $i \in \{1, \dots, d\}$ and $S \subseteq \{1, \dots, d\}$, setting $b_S := q y_S$, the unique $w \in \mathbb{Z}$ with $0 \le (P_{2i} + b_S) - q w \le q - 1$ is $w = y_S \in [0, q)$, leaving $t - q w = P_{2i}$. Hence the pure-translation formula $\tilde{F}_d(x;\, b) := G_d(x + b)$ lies in $\mathrm{Short\text{-}PA}_{6, 10}$ (or $\mathrm{Short\text{-}PA}_{6, 8}$ without $0 \le w \le q$) with $\phi(\tilde{F}_d) = O(d)$ and shatters $A_d$ via $\{b_S : S \subseteq \{1, \dots, d\}\}$ (and $G_d(x + q y)$ likewise matches the $G_T(x + M y)$ template of `arXiv:1710.04171v1` §2).

4. **Comparison with Barvinok–Woods:** Although $\mathrm{proj}(K_d \cap \mathbb{Z}^5)$ admits a short rational generating function and polynomial-time counting by Barvinok–Woods [BW], this is fully compatible with $\mathrm{VC}(F_d) = \Omega(\phi(F_d))$: a set with VC-dimension $d$ need not encode a `#P`-hard union of exponentially many overlapping APs (indeed, Nguyen–Pak's own $T$ in §2 is a disjoint union of $d$ shifts of products of two APs, which also has an $O(d)$-term rational generating function).
