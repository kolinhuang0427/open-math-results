# Disproof of Silverberg–Staddon–Walker (2003) Question 11

**Target:** Alice Silverberg, Jessica Staddon, and Judy L. Walker, *"Applications of List Decoding to Tracing Traitors"*, *IEEE Trans. Inf. Theory* **49**(5):1312–1318, May 2003 (`DOI:10.1109/TIT.2003.810630`; earlier version *ASIACRYPT 2001*), **Question 11**:
> *"Is it the case that $d > r - r/c^2$ for all $c$-IPP Reed–Solomon codes of length $r$ and minimum distance $d$?"*

As in SSW03 Theorem 8, a Reed–Solomon code of length $r$ and dimension $k = s + 1$ ($0 \le s < r \le q$) over a finite field $\mathbb{F}_q$ is determined by a subset $T \subseteq \mathbb{F}_q$ of $r$ distinct evaluation points:
$$
\mathrm{RS}_T[r, k, d]_q := \bigl\{ (f(t))_{t \in T} : f \in \mathbb{F}_q[x],\; \deg f \le k - 1 \bigr\}, \qquad d = r - k + 1.
$$
Recall the standard traitor-tracing definitions for a code $C \subseteq \mathbb{F}_q^r$ and integer $c \ge 2$:
- For any nonempty $U \subseteq C$, its **descendant set** is $\operatorname{desc}(U) := \{w \in \mathbb{F}_q^r : \forall i \in [r],\, \exists u \in U,\, w_i = u_i\}$.
- $C$ is **$c$-IPP** (has the $c$-identifiable parent property) if for every $w \in \mathbb{F}_q^r$, whenever $\mathcal{P}_c(w) := \{U \subseteq C : 1 \le |U| \le c,\, w \in \operatorname{desc}(U)\}$ is nonempty, we have $\bigcap_{U \in \mathcal{P}_c(w)} U \neq \emptyset$.
- $C$ is **$(w_1, w_2)$-separating** if for all disjoint $U_1, U_2 \subseteq C$ with $1 \le |U_1| \le w_1$ and $1 \le |U_2| \le w_2$, $\operatorname{desc}(U_1) \cap \operatorname{desc}(U_2) = \emptyset$. ($c$-SEP means $(c, c)$-separating.)
- $C$ is **$c$-TA** ($c$-traceability) if for every $U \subseteq C$ with $1 \le |U| \le c$ and every $w \in \operatorname{desc}(U)$, there exists $u \in U$ such that $|I(u, w)| > |I(z, w)|$ for all $z \in C \setminus U$, where $I(x, w) := \{i \in [r] : x_i = w_i\}$.

---

## Theorem 1 (Counterexample to SSW03 Question 11)

Let $c = 2$, $r = 15$, $k = 5$ ($s = 4$), $d = r - k + 1 = 11$, and let $q = p^m$ be any prime power satisfying $p \notin \{2, 3, 7, 11\}$ and $q > 31{,}531{,}606$ (in particular, the prime $q = 31{,}531{,}627$). Then there exists a $15$-element subset $T \subset \mathbb{F}_q^*$ such that the Reed–Solomon code $C = \mathrm{RS}_T[15, 5, 11]_q$ satisfies:
1. **$C$ is $2$-IPP** (and hence also $(2, 2)$-separating);
2. **$d = 11 < \frac{45}{4} = 11.25 = r - \frac{r}{c^2}$** (equivalently $c^2 = 4 > \frac{15}{4} = \frac{r}{r - d}$);
3. **$C$ is not $2$-TA** (hence also refuting the general-evaluation-set versions of *"all $c$-IPP RS codes are $c$-TA"* and *"all $c$-SEP RS codes are $c$-TA"*).

*(Note: $(r, k, c) = (15, 5, 2)$ is the smallest parameter triple with $3(k-1) + 3 \le r < 4(k-1)$, simultaneously ruling out triangles, providing $|T_4| \ge 3$ equations for the $3$ unknowns $(-\alpha, \beta, \gamma)$, and strictly satisfying $d < r - r/4$; at $k = 4$, $3(k-1) + 3 = 12 = 4(k-1)$ gives equality $d = r - r/4$.)*

### Proof

#### Step 1: Determinant Obstruction to $2$-IPP
Let $T \subset \mathbb{F}_q$ be any set of $15$ distinct elements, and let $C = \mathrm{RS}_T[15, 5, 11]_q$. Identify each codeword with its unique polynomial of degree at most $4$ in $\mathbb{F}_q[x]$. For any finite subset $S \subseteq \mathbb{F}_q$, define the monic vanishing polynomial
$$
P_S(x) := \prod_{u \in S} (x - u).
$$
For any ordered $4$-tuple $(T_1, T_2, T_3, T_4)$ of pairwise disjoint subsets partitioning $T$ with $|T_1| = |T_2| = |T_3| = 4$ and $|T_4| = 3$, write $T_4 = \{y_1, y_2, y_3\}$ (in any fixed order) and define the $3 \times 3$ matrix and determinant
$$
M(T_1, T_2, T_3; T_4) := \begin{pmatrix}
P_{T_1}(y_1) & P_{T_2}(y_1) & P_{T_3}(y_1) \\
P_{T_1}(y_2) & P_{T_2}(y_2) & P_{T_3}(y_2) \\
P_{T_1}(y_3) & P_{T_2}(y_3) & P_{T_3}(y_3)
\end{pmatrix},
\qquad
\Delta(T_1, T_2, T_3; T_4) := \det M(T_1, T_2, T_3; T_4).
$$
Observe that permuting $\{T_1, T_2, T_3\}$ or permuting the elements of $T_4$ at most multiplies $\Delta$ by $-1$, and permuting elements within any $T_b$ leaves $P_{T_b}$ unchanged. Thus the condition $\Delta(T_1, T_2, T_3; T_4) \neq 0$ depends only on the unordered partition $\pi = (\{T_1, T_2, T_3\}, T_4)$ of $T$ into three $4$-sets and one $3$-set. Let $\Pi_{15}$ denote the set of all such partitions of $[15]$; then
$$
|\Pi_{15}| = \frac{15!}{(4!)^3 \cdot 3! \cdot 3!} = 2{,}627{,}625.
$$

**Claim 1.** If $\Delta(T_1, T_2, T_3; T_4) \neq 0$ for every partition $\pi = (\{T_1, T_2, T_3\}, T_4)$ of $T$, then $C = \mathrm{RS}_T[15, 5, 11]_q$ is $2$-IPP.

*Proof of Claim 1.* Suppose for contradiction that $C$ is not $2$-IPP. Then there exists a word $w \in \mathbb{F}_q^T$ such that $\mathcal{P}_2(w) = \{U \subseteq C : 1 \le |U| \le 2,\, w \in \operatorname{desc}(U)\}$ is nonempty and $\bigcap_{U \in \mathcal{P}_2(w)} U = \emptyset$.

- **Case 1: Some $U \in \mathcal{P}_2(w)$ has $|U| = 1$, say $U = \{a\}$.** Then $w = (a(t))_{t \in T}$. Since $\bigcap \mathcal{P}_2(w) = \emptyset$, there exists $V \in \mathcal{P}_2(w)$ with $a \notin V$. If $|V| = 1$, say $V = \{b\}$, then $b$ agrees with $a$ on all $15$ points of $T$, forcing $b = a$, impossible. If $|V| = 2$, say $V = \{b, c\}$ with $a \notin \{b, c\}$, then every $t \in T$ satisfies $a(t) = b(t)$ or $a(t) = c(t)$. Since $a - b$ and $a - c$ are nonzero polynomials of degree at most $4$, each has at most $4$ roots in $T$, so $|T| \le 4 + 4 = 8 < 15$, contradiction.

- **Case 2: Every $U \in \mathcal{P}_2(w)$ has $|U| = 2$, and all sets in $\mathcal{P}_2(w)$ pairwise intersect.** Since $\mathcal{P}_2(w)$ is nonempty and has empty intersection, pick any $\{a, b\} \in \mathcal{P}_2(w)$. There must exist $V \in \mathcal{P}_2(w)$ with $a \notin V$; since $V$ meets $\{a, b\}$, we have $V = \{b, c\}$ for some $c \notin \{a, b\}$. Similarly, there must exist $W \in \mathcal{P}_2(w)$ with $b \notin W$; since $W$ meets both $\{a, b\}$ and $\{b, c\}$, we must have $W = \{a, c\}$. Now for every $t \in T$, $w_t$ belongs to $\{a(t), b(t)\} \cap \{b(t), c(t)\} \cap \{a(t), c(t)\}$, which implies that at least two of $a(t), b(t), c(t)$ coincide. Hence $T = Z_T(a - b) \cup Z_T(b - c) \cup Z_T(a - c)$, where $Z_T(h) := \{t \in T : h(t) = 0\}$. Since each of the three nonzero polynomials $a - b, b - c, a - c$ has degree at most $4$, we obtain $|T| \le 4 + 4 + 4 = 12 < 15$, contradiction.

- **Case 3: There exist two disjoint pairs $U_1 = \{a, b\}$ and $U_2 = \{c, d\}$ in $\mathcal{P}_2(w)$.** Then $a, b, c, d \in \mathbb{F}_q[x]_{\le 4}$ are four pairwise distinct polynomials. For every $t \in T$, $w_t \in \{a(t), b(t)\} \cap \{c(t), d(t)\}$, so at least one of the four nonzero polynomials
  $$
  h_1 := c - a, \qquad h_2 := d - a, \qquad h_3 := c - b, \qquad h_4 := d - b
  $$
  vanishes at $t$. Set $S_i := Z_T(h_i)$ for $i \in \{1, 2, 3, 4\}$. Then $\bigcup_{i=1}^4 S_i = T$ and $|S_i| \le 4$ for every $i$ (as $\deg h_i \le 4$ and $h_i \neq 0$). Refine $(S_1, S_2, S_3, S_4)$ to a partition $T = T_1 \sqcup T_2 \sqcup T_3 \sqcup T_4$ with $T_i \subseteq S_i$ (assign each $t \in T$ to exactly one index $i$ with $t \in S_i$). Then $\sum_{i=1}^4 |T_i| = 15$ and $|T_i| \le |S_i| \le 4$ for all $i$, so the multiset of sizes $\{|T_1|, |T_2|, |T_3|, |T_4|\}$ is $\{4, 4, 4, 3\}$.

  Swapping $a \leftrightarrow b$ exchanges $(h_1, h_2) \leftrightarrow (h_3, h_4)$, and swapping $c \leftrightarrow d$ exchanges $(h_1, h_3) \leftrightarrow (h_2, h_4)$ (up to sign). Since this Klein $4$-group acts transitively on $\{1, 2, 3, 4\}$, we may relabel $a, b, c, d$ so that $|T_1| = |T_2| = |T_3| = 4$ and $|T_4| = 3$.

  Because each $h_i$ ($i \in \{1, 2, 3\}$) is a nonzero polynomial of degree at most $4$ vanishing on the $4$-element set $T_i$, there exist nonzero scalars $\alpha, \beta, \gamma \in \mathbb{F}_q^*$ such that
  $$
  c - a = \alpha P_{T_1}, \qquad d - a = \beta P_{T_2}, \qquad c - b = \gamma P_{T_3}.
  $$
  Then
  $$
  d - b = (d - a) - (c - a) + (c - b) = -\alpha P_{T_1} + \beta P_{T_2} + \gamma P_{T_3}.
  $$
  Since $d - b$ vanishes at every $y \in T_4$, the nonzero vector $(-\alpha, \beta, \gamma)^{\mathsf{T}} \in \mathbb{F}_q^3$ lies in the kernel of $M(T_1, T_2, T_3; T_4)$. Therefore $\Delta(T_1, T_2, T_3; T_4) = 0$, contradicting the hypothesis. $\square$

#### Step 2: Existence of $T \subset \mathbb{F}_q^*$ via Schwartz–Zippel
Introduce $15$ indeterminates $\mathbf{x} = (x_1, \dots, x_{15})$. For each partition $\pi = (\{I_1, I_2, I_3\}, I_4) \in \Pi_{15}$ of $[15]$ (with an arbitrary fixed ordering of $I_1, I_2, I_3$ and of $I_4$), let
$$
\Delta_\pi(\mathbf{x}) := \det \bigl[ \textstyle\prod_{j \in I_b} (x_a - x_j) \bigr]_{a \in I_4,\; b \in \{1, 2, 3\}} \in \mathbb{Z}[\mathbf{x}].
$$
Each matrix entry $\prod_{j \in I_b} (x_a - x_j)$ is homogeneous of total degree $4$ in $\mathbf{x}$, so $\Delta_\pi(\mathbf{x})$ is homogeneous of total degree at most $3 \cdot 4 = 12$ (in fact, exactly $12$, since its specialization below is nonzero).

To verify that $\Delta_\pi(\mathbf{x}) \bmod p$ is not the zero polynomial in $\mathbb{F}_q[\mathbf{x}]$, specialize $\mathbf{x}$ by any bijection $[15] \to \{0, 1, \dots, 14\}$ mapping $I_1 \mapsto \{0,1,2,3\}$, $I_2 \mapsto \{4,5,6,7\}$, $I_3 \mapsto \{8,9,10,11\}$, and $I_4 \mapsto \{12,13,14\}$. Direct integer computation gives
$$
M = \begin{pmatrix}
11880 & 1680 & 24 \\
17160 & 3024 & 120 \\
24024 & 5040 & 360
\end{pmatrix},
\qquad
\det M = 544{,}997{,}376 = 2^{18} \cdot 3^3 \cdot 7 \cdot 11.
$$
Since $p = \operatorname{char}(\mathbb{F}_q) \notin \{2, 3, 7, 11\}$, we have $\det M \not\equiv 0 \pmod p$, so $\Delta_\pi(\mathbf{x})$ is a nonzero polynomial in $\mathbb{F}_q[\mathbf{x}]$ of total degree $12$ for every $\pi \in \Pi_{15}$.

Define
$$
F(\mathbf{x}) := \prod_{1 \le i < j \le 15} (x_i - x_j) \cdot \prod_{\pi \in \Pi_{15}} \Delta_\pi(\mathbf{x}) \in \mathbb{F}_q[\mathbf{x}].
$$
Because $\mathbb{F}_q[\mathbf{x}]$ is an integral domain and every factor is nonzero, $F$ is a nonzero polynomial of total degree
$$
\deg F = \binom{15}{2} + 12 \cdot |\Pi_{15}| = 105 + 12 \cdot 2{,}627{,}625 = 31{,}531{,}605.
$$
By the Schwartz–Zippel lemma applied to the set $S = \mathbb{F}_q^*$ of cardinality $q - 1 \ge 31{,}531{,}606 > \deg F$, the number of zeros of $F$ in $(\mathbb{F}_q^*)^{15}$ is at most $(\deg F)(q - 1)^{14} < (q - 1)^{15}$. Hence there exists a tuple $(t_1, \dots, t_{15}) \in (\mathbb{F}_q^*)^{15}$ with $F(t_1, \dots, t_{15}) \neq 0$.

Then $T := \{t_1, \dots, t_{15}\} \subset \mathbb{F}_q^*$ consists of $15$ distinct nonzero elements and satisfies $\Delta(T_1, T_2, T_3; T_4) \neq 0$ for every partition of $T$ into three $4$-sets and one $3$-set. By Claim 1, $C = \mathrm{RS}_T[15, 5, 11]_q$ is **$2$-IPP** (and hence $(2,2)$-separating). Its minimum distance is $d = 15 - 5 + 1 = 11$, which satisfies $d = 11 < \frac{45}{4} = 15 - \frac{15}{2^2} = r - \frac{r}{c^2}$.

#### Step 3: $C$ Is Not $2$-TA
Partition $T = A_0 \sqcup A_1 \sqcup B_0 \sqcup B_1$ with $|A_0| = |A_1| = |B_0| = 4$ and $|B_1| = 3$. Since $A_0 \cap B_0 = \emptyset$ and $B_0 \cap (A_1 \cup B_1) = \emptyset$, both $P_{A_0}(t)$ and $P_{B_0}(t)$ are nonzero for every $t \in A_1 \cup B_1$. Because $|A_1 \cup B_1| = 7 < q - 1$, pick $\lambda \in \mathbb{F}_q^*$ such that $\lambda \neq -P_{A_0}(t)/P_{B_0}(t)$ for all $t \in A_1 \cup B_1$. Define three polynomials of degree at most $4$:
$$
a := 0, \qquad z := P_{A_0}, \qquad b := P_{A_0} + \lambda P_{B_0}.
$$
They are pairwise distinct ($z \neq a$ since $P_{A_0} \neq 0$; $b \neq z$ since $\lambda P_{B_0} \neq 0$; $b \neq a$ since $b(t) = P_{A_0}(t) \neq 0$ for $t \in B_0$). Let $w \in \operatorname{desc}(\{a, b\})$ be defined by $w_t = a(t) = 0$ for $t \in A_0 \cup A_1$ and $w_t = b(t)$ for $t \in B_0 \cup B_1$. Observe:
- $b(t) = \lambda P_{B_0}(t) \neq 0$ for $t \in A_0$ (as $\lambda \neq 0$ and $A_0 \cap B_0 = \emptyset$), and $b(t) \neq 0$ for $t \in A_1$ (by choice of $\lambda$), while $b(t) \neq 0$ for $t \in B_0$ (as $t \notin A_0$) and for $t \in B_1$ (by choice of $\lambda$). Thus $|I(a, w)| = |A_0 \cup A_1| = 8$ and $|I(b, w)| = |B_0 \cup B_1| = 7$.
- $z(t) = P_{A_0}(t) \neq 0$ for $t \in A_1$ and $b(t) - z(t) = \lambda P_{B_0}(t) \neq 0$ for $t \in B_1$, while $z(t) = 0 = w_t$ on $A_0$ and $z(t) = P_{A_0}(t) = b(t) = w_t$ on $B_0$. Thus $|I(z, w)| = |A_0 \cup B_0| = 8$.

Since neither $a$ nor $b$ satisfies $|I(x, w)| > 8 = |I(z, w)|$, the code $C$ is **not $2$-TA**. This refutes SSW03 Question 11 (and shows that for general Reed–Solomon codes, neither $2$-IPP nor $(2,2)$-separating implies $2$-TA). $\blacksquare$

*(Explicit check of $q = 31{,}531{,}627$: it is prime, satisfies $q - 1 = 31{,}531{,}626 > 31{,}531{,}605 = \deg F$, and does not divide $544{,}997{,}376 = 2^{18} \cdot 3^3 \cdot 7 \cdot 11$.)*

---

## Remarks and Related Results

1. **Consecutive-power truncated RS codes behave differently at $(r, k) = (15, 5)$.** If $T = \{1, \alpha, \dots, \alpha^{14}\}$ for any $\alpha \in \mathbb{F}_q^*$ with $\operatorname{ord}(\alpha) \ge 15$, then taking $T_1, T_2, T_3$ to be three disjoint unions of two pairs from $\{\{i, 13-i\} : 0 \le i \le 6\}$ and $T_4$ to be the remaining pair $\{j, 13-j\}$ together with $\{14\}$ forces $P_{T_b}(\alpha^{13-j}) = \alpha^{4(13-j) - 26} P_{T_b}(\alpha^j)$ for all $b \in \{1,2,3\}$ (since each $T_b$ has sum $26$), making two rows of $M$ proportional and hence $\Delta = 0$ identically! Thus the freedom to choose a generic evaluation set $T$ is essential at $(15, 5)$.
2. **Full-length ($r = q - 1$) and extended ($r = q$) Reed–Solomon codes (Proposition 2, Rédei norm-1 torus).** Sin–Kim (`arXiv:1311.2346v1`) and Kim–Sin–Song (`arXiv:1208.2076v2`) study full-length $\mathrm{RS}_k(q)$ evaluated on all of $\mathbb{F}_q^*$; Theorem 1 does not refute that restricted version. For completeness, we note the following clean negative result complementary to the multiplicative ($k - 1 \mid q - 1$) and additive ($w_1 w_2 \mid q$) theorems of `[fcsd]`, `[mfs]`, and `1208.2076`:
   > **Proposition 2.** Let $q$ be an odd prime power, $w_1, w_2 \ge 2$, and suppose $r' \mid q + 1$ with $2 \le r' \le w_1 w_2$ and $s := (q + 1)/r' \ge 3$ (or $r'$ odd and $s \ge 2$). Let $d_0 \in \mathbb{F}_q$ be a non-square and let $\mu_{q+1} = \{z \in \mathbb{F}_{q^2}^* : z^{q+1} = 1\} = \langle g \rangle$, with $\zeta = g^s$ of order $r'$. Choose $a = \min(w_1, r')$, $b = \lceil r'/a \rceil \le w_2$, and $\beta \in \mu_{q+1}$ such that $\omega_i + \tau_j \neq 0$ for all $0 \le i < a$, $0 \le j < b$, where $\omega_i = \zeta^i$ and $\tau_j = \beta^{-2} \zeta^{a j}$. (Such $\beta$ always exists for $r'$ odd with $\beta = 1$, and for $r' = 4, s \ge 3$ with $\beta = g$.) Then the polynomials of degree $\le s$
   > $$u_i(x) := \operatorname{Im}\bigl(\omega_i \beta (x + \sqrt{d_0})^s\bigr), \qquad v_j(x) := -\operatorname{Im}\bigl(\tau_j \beta (x + \sqrt{d_0})^s\bigr)$$
   > form disjoint sets $U, V$ of sizes $a \le w_1, b \le w_2$ satisfying $\operatorname{desc}(U) \cap \operatorname{desc}(V) \neq \emptyset$ over **all of $\mathbb{F}_q$** (and hence over $\mathbb{F}_q^*$). In particular, for $c = 2$ and every prime power $q \equiv 3 \pmod 4$ with $q \ge 11$, both extended $\mathrm{RS}_k^{\mathrm{ext}}(q)$ ($r = q$, $d \le \frac{3}{4}q$) and full-length $\mathrm{RS}_k(q)$ ($r = q - 1$, $d \le \frac{3}{4}(q-1)$) fail to be $2$-SEP (and hence fail to be $2$-IPP).

   *Proof sketch.* Write $Z(x) = (x + \sqrt{d_0})^s$. For any $x \in \mathbb{F}_q$, $(x + \sqrt{d_0})^{1-q} \in \mu_{q+1}$, so $Z(x)/\overline{Z(x)} \in \langle \zeta \rangle = C_{r'}$ (as $\overline{Z(x)} = Z(x)^q$). Also $u_i(x) - v_j(x) = \operatorname{Im}((\omega_i + \tau_j) \beta Z(x)) = 0 \iff \beta^2 Z(x)/\overline{Z(x)} = (\omega_i + \tau_j)^{-1} \overline{(\omega_i + \tau_j)} = (\omega_i \tau_j)^{-1} = \beta^2 \zeta^{-(i + aj)} \iff Z(x)/\overline{Z(x)} = \zeta^{-(i + aj)}$. Since $\{i + aj : 0 \le i < a,\, 0 \le j < b\}$ covers $\mathbb{Z}_{r'}$, every $x \in \mathbb{F}_q$ satisfies $u_i(x) = v_j(x)$ for some $(i, j)$. Distinctness and disjointness follow from $\omega_i + \tau_j \neq 0$, $a \le r'$ and $b = \lceil r'/a \rceil \implies a(b - 1) < r'$ (so all $\omega_i$ are distinct and all $\tau_j$ are distinct), linear independence of the real and imaginary parts $f_s(x), g_s(x)$ of $(x + \sqrt{d_0})^s = f_s(x) + g_s(x)\sqrt{d_0}$ over $\mathbb{F}_q$ (since $s \mid q + 1$ implies $\gcd(s, q) = 1$, so $\deg f_s = s$ and $\deg g_s = s - 1$), and $s = (q+1)/r' < q - 1$ (so evaluation on $\mathbb{F}_q$ and on $\mathbb{F}_q^*$ is injective on $\mathbb{F}_q[x]_{\le s}$). For $r'$ odd and $\beta = 1$, $-1 \notin C_{r'}$ gives $\omega_i + \tau_j \neq 0$; for $r' = 4, s \ge 3$ and $\beta = g$, $\beta^{-2} = g^{-2} \notin C_4 = \langle g^s \rangle$ since $s \nmid 2$, so $\omega_i + \tau_j \neq 0$ automatically. $\square$
