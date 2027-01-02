# Proof: Transitive Cellular Automata Are Not Closed in the Uniform Bernoulli Space (Conjecture 1)

- **Target:** Ville Salo and Ilkka Törmä, *Topology Inspired Problems for Cellular Automata, and a Counterexample in Topology*, AUTOMATA & JAC 2012, EPTCS **90**, pp. 53–68 (2012); `doi:10.4204/EPTCS.90.5`, `arXiv:1208.2783v1`.
- **Scope:** Conjecture 1 only (end of Section 4, *"Topologizing the CA by measuring preimages: the combinatorial approach"*, compiled EPTCS p. 63, PDF p. 11). Question 1 (pointwise continuity of $h_+ : \mathrm{REV} \to \mathbb{Q}$) is **not** addressed here and remains open.
- **Result:** **Affirmative on $\Sigma = \{0, 1\} \times \{0, 1\}$ ($|\Sigma| = 4$).** We construct an explicit sequence $(c_i)_{i \ge 2}$ of $2$-to-$1$ surjective cellular automata that are **topologically mixing** (hence topologically transitive) and converge to a non-transitive surjective cellular automaton $c$ at exact distance $\delta(c_i, c) = 2^{-i} \to 0$ in the uniform Bernoulli space.
- **Related target record:** [TARGET.md](TARGET.md).

---

## 1. Statement and Definitions

Following Sections 2 and 4 of Salo and Törmä (2012):

- Let $\Sigma$ be a finite alphabet with $|\Sigma| > 1$. The **full shift** $\Sigma^{\mathbb{Z}}$ carries the Cantor metric $d_C(x, y) = \sum_{x_k \ne y_k} 2^{-|k|}$ (making it a compact metric space with no isolated points), the **shift map** $\sigma : \Sigma^{\mathbb{Z}} \to \Sigma^{\mathbb{Z}}$ given by $\sigma(x)_k = x_{k+1}$, and **cylinders** $[w]_n = \{x \in \Sigma^{\mathbb{Z}} \mid x_{n+r} = w_r \text{ for } 0 \le r < |w|\}$ for words $w \in \Sigma^*$ and $n \in \mathbb{Z}$ (and similarly for centered words $w \in \Sigma^{N(r)}$ with $N(r) = [-r, r]$).
- A **cellular automaton** (CA) $d \in \mathrm{CA}$ is a continuous shift-commuting map $d : \Sigma^{\mathbb{Z}} \to \Sigma^{\mathbb{Z}}$, equivalently given by a local function $F : \Sigma^{N(r)} \to \Sigma$ via $d(x)_k = F(x_{[k-r, k+r]})$ for some **radius** $r \in \mathbb{N}$. We denote by $\mathrm{SUR} \subset \mathrm{CA}$ the surjective cellular automata.
- By Definition 2 of Section 4, for $c, d \in \mathrm{CA}$ and any common radius $r$ of $c$ and $d$, the **difference set** is
  $$D^c_d = \{w \in \Sigma^{N(r)} \mid c(w)_0 \ne d(w)_0\},$$
  and the **uniform Bernoulli distance** is
  $$\delta(c, d) = \frac{|D^c_d|}{|\Sigma|^{2r+1}}.$$
  The space $\mathrm{CA}$ endowed with $\delta$ is the **uniform Bernoulli space**. (The value $\delta(c, d)$ is independent of the choice of common radius $r$.)
- A CA $d$ is **topologically transitive** if for all non-empty open sets $U, V \subseteq \Sigma^{\mathbb{Z}}$ there exists $T \ge 1$ such that $d^T(U) \cap V \ne \emptyset$. It is **topologically mixing** if for all non-empty open sets $U, V \subseteq \Sigma^{\mathbb{Z}}$ there exists $T_0 \ge 1$ such that $d^T(U) \cap V \ne \emptyset$ for every integer $T \ge T_0$. Clearly topological mixing implies topological transitivity (and, on the compact metric space $\Sigma^{\mathbb{Z}}$ with a countable base and no isolated points, implies existence of a dense forward orbit by Birkhoff transitivity).

**Verbatim target (Conjecture 1, Section 4):**

> Transitive CA are not closed in the uniform Bernoulli space.

---

## 2. Construction

Set $\Sigma = \{0, 1\} \times \{0, 1\}$ ($|\Sigma| = 4$), which is the same alphabet used in Examples 8 and 9 of Section 4 of the paper. Write each configuration $x \in \Sigma^{\mathbb{Z}}$ as a pair of binary tracks $x = (a, b) \in \{0, 1\}^{\mathbb{Z}} \times \{0, 1\}^{\mathbb{Z}}$, with coordinate projections $\pi_1(x) = a$ and $\pi_2(x) = b$. Let $\oplus$ denote addition modulo $2$ (XOR), and write $a_{[j, j']} = a_j a_{j+1} \cdots a_{j'}$.

For each integer $i \ge 2$, define $c_i : \Sigma^{\mathbb{Z}} \to \Sigma^{\mathbb{Z}}$ by
$$c_i(a, b)_j := \bigl(a_j \oplus a_{j+1},\; b_j \oplus \mathbf{1}[a_{[j, j+i-1]} = 1^i]\bigr) \qquad (j \in \mathbb{Z}),$$
and define $c : \Sigma^{\mathbb{Z}} \to \Sigma^{\mathbb{Z}}$ by
$$c(a, b)_j := (a_j \oplus a_{j+1},\; b_j) \qquad (j \in \mathbb{Z}).$$

Here $\mathbf{1}[a_{[j, j+i-1]} = 1^i]$ equals $1$ if $a_j = a_{j+1} = \cdots = a_{j+i-1} = 1$, and $0$ otherwise.

**Theorem.** For the maps defined above on $\Sigma = \{0, 1\} \times \{0, 1\}$:
1. $c_i, c \in \mathrm{SUR} \subset \mathrm{CA}$ for all $i \ge 2$ (every configuration has exactly $2$ preimages);
2. $\delta(c_i, c) = 2^{-i} \to 0$ as $i \to \infty$;
3. $c$ is not topologically transitive (under any standard definition: $T > 0$, $T \ge 0$, or dense forward orbit);
4. every $c_i$ ($i \ge 2$) is topologically mixing, hence topologically transitive.

Consequently, the set of transitive CA is not closed (nor sequentially closed) in the uniform Bernoulli space over $\Sigma = \{0, 1\} \times \{0, 1\}$.

---

## 3. Proof

### 3.1. Membership in $\mathrm{SUR} \subset \mathrm{CA}$ and radii

For every $i \ge 2$, the coordinate $c_i(a, b)_j$ depends only on $(a, b)_{[j, j+i-1]}$. Since $[j, j+i-1] \subseteq [j-(i-1), j+(i-1)]$, $c_i$ is a cellular automaton with valid radius $r = i - 1 \ge 1$. Similarly, $c(a, b)_j$ depends only on $(a, b)_{[j, j+1]} \subseteq [j-1, j+1]$, so $c \in \mathrm{CA}$ has valid radius $1 \le i - 1$.

To verify surjectivity of $c_i$, take any $(a', b') \in \Sigma^{\mathbb{Z}}$. Choosing either bit $a_0 \in \{0, 1\}$ uniquely forces $a_{j+1} = a_j \oplus a'_j$ for all $j \ge 0$ and $a_j = a_{j+1} \oplus a'_j$ for all $j < 0$, and then uniquely forces $b_j = b'_j \oplus \mathbf{1}[a_{[j, j+i-1]} = 1^i]$ for all $j \in \mathbb{Z}$. Conversely, each of the two resulting pairs $(a, b)$ maps to $(a', b')$ under $c_i$. Hence every configuration has exactly $2$ preimages under $c_i$, so $c_i \in \mathrm{SUR}$. The same argument (omitting the indicator term) shows $c \in \mathrm{SUR}$.

### 3.2. Convergence in the uniform Bernoulli space

Fix $i \ge 2$ and take the common radius $r = i - 1$, so $N(r) = [-(i-1), i-1]$ has cardinality $2i - 1$. For a centered word $w \in \Sigma^{N(r)}$, we have $c_i(w)_0 \ne c(w)_0$ if and only if $\pi_1(w)_{[0, i-1]} = 1^i$. This fixes $i$ coordinates on the first track and leaves the second track $\pi_2(w)_{[0, i-1]}$ ($2^i$ choices) and the remaining coordinates $w_{[-(i-1), -1]}$ ($4^{i-1}$ choices) completely free. Therefore $|D^{c_i}_c| = 2^i \cdot 4^{i-1} = 2^{3i-2}$, while $|\Sigma|^{2r+1} = 4^{2i-1} = 2^{4i-2}$, yielding
$$\delta(c_i, c) = \frac{2^{3i-2}}{2^{4i-2}} = 2^{-i} \xrightarrow[i \to \infty]{} 0.$$

### 3.3. Non-transitivity of $c$

Consider the non-empty open cylinders $U = \{(a, b) \in \Sigma^{\mathbb{Z}} \mid b_0 = 0\}$ and $V = \{(a, b) \in \Sigma^{\mathbb{Z}} \mid b_0 = 1\}$. Because $c$ fixes the second track coordinatewise, $c^T(U) \subseteq U$ for every integer $T \ge 0$, so $c^T(U) \cap V = \emptyset$ for all $T \ge 0$. Thus $c$ is not topologically transitive (and has no dense forward orbit, since no orbit starting in $U$ enters $V$).

### 3.4. Topological mixing (hence transitivity) of $c_i$ for every $i \ge 2$

Fix $i \ge 2$. We first establish the following finite-window reachability lemma.

**Lemma (Finite-window reachability).** *Let $m \ge 1$ be an integer, choose any integer $K$ such that $2^{K-2} \ge m + i$, and set $L := 2^K$. (Since $m + i \ge 3$, automatically $K \ge 4$ and $L \ge 16$.) Then for all words $u, w, u', w' \in \{0, 1\}^m$ and every integer $T \ge (m + 2)L$, there exists $(a, b) \in \Sigma^{\mathbb{Z}}$ such that $(a, b)_{[0, m-1]} = (u, w)$ and $c_i^T(a, b)_{[0, m-1]} = (u', w')$.*

*Proof of Lemma.* Write $(a^{(s)}, b^{(s)}) := c_i^s(a, b)$ for each integer $s \ge 0$, and put $f(v) := \mathbf{1}[v = 1^i]$ for $v \in \{0, 1\}^i$. Then the first track satisfies $a^{(s)}_k = a^{(s-1)}_k \oplus a^{(s-1)}_{k+1}$ for all $s \ge 1$ and $k \in \mathbb{Z}$, while the second track satisfies
$$b^{(T)}_j = b_j \oplus \bigoplus_{s=0}^{T-1} f\bigl(a^{(s)}_{[j, j+i-1]}\bigr) \qquad (j \in \mathbb{Z}).$$

**Step 1 (Binomial expansion and Lucas's theorem).** By induction on $s \ge 0$, for every $k \in \mathbb{Z}$,
$$a^{(s)}_k = \bigoplus_{\ell=0}^{s} \binom{s}{\ell} a^{(0)}_{k+\ell},$$
where binomial coefficients are taken modulo $2$: the base case $s = 0$ is immediate, and for $s \ge 1$,
$$a^{(s)}_k = \bigoplus_{\ell=0}^{s-1} \binom{s-1}{\ell} a^{(0)}_{k+\ell} \oplus \bigoplus_{\ell=0}^{s-1} \binom{s-1}{\ell} a^{(0)}_{k+\ell+1} = \bigoplus_{\ell=0}^{s} \binom{s}{\ell} a^{(0)}_{k+\ell}$$
by Pascal's identity $\binom{s-1}{\ell} + \binom{s-1}{\ell-1} = \binom{s}{\ell}$.

For non-negative integers $s, \ell$ with binary expansions $s = \sum_{e \ge 0} s_e 2^e$ and $\ell = \sum_{e \ge 0} \ell_e 2^e$ ($s_e, \ell_e \in \{0, 1\}$), Lucas's theorem modulo $2$ gives
$$\binom{s}{\ell} \equiv \prod_{e \ge 0} \binom{s_e}{\ell_e} \pmod{2}.$$
Hence $\binom{s}{\ell} \equiv 1 \pmod 2$ if and only if $\ell_e \le s_e$ for every $e \ge 0$ (written $\ell \preceq s$, which automatically implies $0 \le \ell \le s$). In particular, for $s = L = 2^K$, the only $\ell \preceq L$ are $\ell = 0$ and $\ell = L$, so applying the formula to $a^{(rL)}$ yields
$$a^{((r+1)L)}_k = a^{(rL)}_k \oplus a^{(rL)}_{k+L} \qquad \text{for all } r \ge 0,\; k \in \mathbb{Z}.$$

**Step 2 (Block-sequence realization).** Given any integer $N \ge 1$ and any sequence of blocks $v_0, v_1, \dots, v_N \in \{0, 1\}^L$, define blocks $B[r][c] \in \{0, 1\}^L$ for $r, c \ge 0$ with $r + c \le N$ by setting $B[r][0] := v_r$ ($0 \le r \le N$) and recursively
$$B[r][c] := B[r][c-1] \oplus B[r+1][c-1] \qquad (1 \le c \le N,\; 0 \le r \le N - c),$$
where $\oplus$ acts coordinatewise. Define the first track $a \in \{0, 1\}^{\mathbb{Z}}$ by setting $a_{[cL, (c+1)L-1]} := B[0][c]$ for $0 \le c \le N$, and $a_k := 0$ for all $k < 0$ and all $k \ge (N + 1)L$.

We claim that $a^{(rL)}_{[cL, (c+1)L-1]} = B[r][c]$ for all $r, c \ge 0$ with $r + c \le N$. Proceed by induction on $r$. The base case $r = 0$ holds by definition of $a$. If the claim holds for $r$ and $r + 1 + c \le N$, then both $(r, c)$ and $(r, c + 1)$ satisfy the induction hypothesis, so by Step 1,
$$a^{((r+1)L)}_{[cL, (c+1)L-1]} = a^{(rL)}_{[cL, (c+1)L-1]} \oplus a^{(rL)}_{[(c+1)L, (c+2)L-1]} = B[r][c] \oplus B[r][c+1] = B[r][c] \oplus \bigl(B[r][c] \oplus B[r+1][c]\bigr) = B[r+1][c].$$
In particular,
$$a^{(rL)}_{[0, L-1]} = v_r \quad (0 \le r \le N) \qquad \text{and} \qquad a^{(rL)}_{[L, 2L-1]} = v_r \oplus v_{r+1} \quad (0 \le r \le N - 1).$$

*(Note that because $a^{(s)}_k$ reads only coordinates $\ge k$, the zero entries $a_k = 0$ for $k < 0$ never affect any coordinate $j \ge 0$, and the zero entries for $k \ge (N + 1)L$ are never read when computing $a^{(rL+t)}_j$ for $0 \le j \le m - 1$ and $rL + t \le T$ below.)*

**Step 3 (Block decomposition and parameter bounds).** Write $T = RL + q$ with integers $R \ge m + 2$ and $0 \le q \le L - 1$. Put $N := R + 1$ and $H := 2^{K-1} = L/2$. Since $m \ge 1$, $i \ge 2$, and $2^{K-2} \ge m + i$, we have $H \ge 8$ and the strict bounds:
$$0 \le m + i - 3 < m + i - 2 < 2^{K-2} < H, \qquad H + m - 1 < 3 \cdot 2^{K-2} < L,$$
$$m + q - 1 < 2L, \qquad m + q + i - 3 < 2L.$$

For each $0 \le r \le R - 1$, define the block toggle vector $\Delta^{(r)} \in \{0, 1\}^m$ by
$$\Delta^{(r)}_j := \bigoplus_{t=0}^{L-1} f\bigl(a^{(rL+t)}_{[j, j+i-1]}\bigr) \qquad (0 \le j \le m - 1).$$
For $0 \le j \le m - 1$, $0 \le \ell \le i - 1$, and $0 \le t \le L - 1$, the bit $a^{(rL+t)}_{j+\ell}$ depends only on coordinates of $a^{(rL)}$ in $[j + \ell, j + \ell + t] \subseteq [0, L + m + i - 3]$. By Step 2, $a^{(rL)}_{[0, L+m+i-3]}$ is the concatenation of $v_r$ and $(v_r \oplus v_{r+1})_{[0, m+i-3]}$. Hence $\Delta^{(r)}$ is completely determined by $v_r$ and $(v_r \oplus v_{r+1})_{[0, m+i-3]}$.

**Step 4 (Final $q$ steps).** Define $u_{\mathrm{pre}} \in \{0, 1\}^{2L}$ by setting $(u_{\mathrm{pre}})_k := 0$ for all $m \le k \le 2L - 1$, and solving recursively backwards for $j = m - 1, m - 2, \dots, 0$:
$$(u_{\mathrm{pre}})_j := u'_j \oplus \bigoplus_{\ell=1}^{\min(q, m-1-j)} \binom{q}{\ell} (u_{\mathrm{pre}})_{j+\ell}$$
(with an empty sum interpreted as $0$). Whenever $a^{(RL)}_{[0, 2L-1]} = u_{\mathrm{pre}}$, Step 1 and the bound $m + q - 1 < 2L$ give, for every $0 \le j \le m - 1$,
$$a^{(RL+q)}_j = \bigoplus_{\ell=0}^{q} \binom{q}{\ell} (u_{\mathrm{pre}})_{j+\ell} = (u_{\mathrm{pre}})_j \oplus \bigoplus_{\ell=1}^{\min(q, m-1-j)} \binom{q}{\ell} (u_{\mathrm{pre}})_{j+\ell} = u'_j,$$
since $\binom{q}{0} = 1$ and $(u_{\mathrm{pre}})_k = 0$ for $k \ge m$. Likewise, since $m + q + i - 3 < 2L$, the tail toggle vector
$$\Delta^{\mathrm{tail}}_j := \bigoplus_{t=0}^{q-1} f\bigl(a^{(RL+t)}_{[j, j+i-1]}\bigr) \qquad (0 \le j \le m - 1)$$
depends only on $u_{\mathrm{pre}}$, hence only on $q$ and $u'$. In particular, when $q = 0$, we have $(u_{\mathrm{pre}})_j = u'_j$ for all $0 \le j \le m - 1$ and $\Delta^{\mathrm{tail}} = 0^m$ (empty XOR sum).

**Step 5 (Block isolation — zero nonlinear interference).** For each $0 \le j_0 \le m - 1$, let $e_{H + j_0} \in \{0, 1\}^L$ denote the block having $1$ at coordinate $H + j_0$ and $0$ elsewhere. Assign the blocks $v_0, \dots, v_{R+1} \in \{0, 1\}^L$ as follows:
- $v_0 := u\,0^{L-m}$,
- $v_{R-1} := 0^L$,
- $v_R := (u_{\mathrm{pre}})_{[0, L-1]}$,
- $v_{R+1} := v_R \oplus (u_{\mathrm{pre}})_{[L, 2L-1]}$ (which forces $a^{(RL)}_{[0, 2L-1]} = v_R \cdot (v_R \oplus v_{R+1}) = u_{\mathrm{pre}}$ by Step 2),
- for each $1 \le r \le R - 2$, choose $v_r \in \{0^L\} \cup \{e_{H + j_0} \mid 0 \le j_0 \le m - 1\}$ (specified in Step 7 below).

Because $0 \le m + i - 3 < H \le H + j_0 < L$, **every** block $v_r$ with $1 \le r \le R - 1$ vanishes identically on $[0, m + i - 3]$. By Step 3, this completely decouples the blocks:
- $\Delta^{(0)}$ depends only on $v_0$ and $(v_0 \oplus v_1)_{[0, m+i-3]} = (v_0)_{[0, m+i-3]}$, so $\Delta^{(0)}$ is independent of $v_1, \dots, v_{R-2}$;
- $\Delta^{(R-1)}$ depends only on $v_{R-1} = 0^L$ and $(v_{R-1} \oplus v_R)_{[0, m+i-3]} = (v_R)_{[0, m+i-3]}$, so $\Delta^{(R-1)}$ is independent of $v_1, \dots, v_{R-2}$;
- for each $1 \le r \le R - 2$, $(v_r \oplus v_{r+1})_{[0, m+i-3]} = 0^{m+i-2}$. Hence if $v_r = 0^L$, then $a^{(rL)}_{[0, L+m+i-3]}$ is all zero, so $a^{(rL+t)}_{[j, j+i-1]} = 0^i \ne 1^i$ (as $i \ge 2$) for all $t, j$, giving $\Delta^{(r)} = 0^m$; and if $v_r = e_{H + j_0}$, then $a^{(rL)}_{[0, L+m+i-3]}$ has a unique $1$ at index $p := H + j_0$ and is $0$ everywhere else on $[0, L + m + i - 3]$.

**Step 6 (Unit lower-triangular basis).** For each $0 \le j_0 \le m - 1$, let $\delta^{(j_0)} \in \{0, 1\}^m$ be the toggle vector $\Delta^{(r)}$ produced by $v_r = e_{H + j_0}$ with zero tail on $[L, L + m + i - 3]$. We show that
$$\delta^{(j_0)}_{j_0} = 1 \qquad \text{and} \qquad \delta^{(j_0)}_j = 0 \text{ for all } j_0 < j \le m - 1.$$

Put $p := H + j_0 = 2^{K-1} + j_0$. For every $0 \le j \le m - 1$, $0 \le \ell \le i - 1$, and $0 \le t \le L - 1$, since $j + \ell + t \le L + m + i - 3$, Step 1 gives $a^{(rL+t)}_{j+\ell} = \binom{t}{p - j - \ell} \bmod 2$. Moreover,
$$p - j - \ell \ge 2^{K-1} - (m - 1) - (i - 1) = 2^{K-1} - (m + i) + 2 \ge 2^{K-2} + 2 > 0,$$
and $p - j - \ell \le p \le H + m - 1 < L = 2^K$, so $p - j - \ell \in [1, 2^K - 1]$. By Lucas's theorem (Step 1), for $t \in [0, 2^K - 1]$, we have $a^{(rL+t)}_{[j, j+i-1]} = 1^i$ if and only if $(p - j - \ell) \preceq t$ for every $0 \le \ell \le i - 1$. Defining the bitwise OR
$$O(j, j_0) := \bigvee_{\ell=0}^{i-1} (p - j - \ell) \in [1, 2^K - 1],$$
this condition holds if and only if $O(j, j_0) \preceq t$. Let $\mathrm{wt}(O(j, j_0))$ be the number of $1$-bits in the $K$-bit binary expansion of $O(j, j_0)$. Choosing the remaining $K - \mathrm{wt}(O(j, j_0))$ bits of $t \in [0, 2^K - 1]$ freely gives exactly $2^{K - \mathrm{wt}(O(j, j_0))}$ matching values of $t$. This count is odd if and only if $\mathrm{wt}(O(j, j_0)) = K$, i.e., $O(j, j_0) = 2^K - 1$.

- If $j > j_0$, then every $p - j - \ell \le p - j = 2^{K-1} - (j - j_0) \le 2^{K-1} - 1$, so bit $K - 1$ of $O(j, j_0)$ is $0$. Thus $O(j, j_0) \ne 2^K - 1$, hence $\delta^{(j_0)}_j = 0$.
- If $j = j_0$, then the term $\ell = 0$ gives $p - j_0 = 2^{K-1}$ (which has bit $K - 1$ equal to $1$) and, since $i \ge 2$, the term $\ell = 1$ gives $p - j_0 - 1 = 2^{K-1} - 1$ (which has bits $0, \dots, K - 2$ all equal to $1$). Thus $O(j_0, j_0) = 2^{K-1} \vee (2^{K-1} - 1) = 2^K - 1$, hence $\delta^{(j_0)}_{j_0} = 1$.

*(In fact, the exact entry formula is $\delta^{(j_0)}_j = 1 \iff 0 \le j_0 - j \le i - 2$; the unit lower-triangular property above already suffices.)*

**Step 7 (Greedy elimination and completion).** Using the fixed vectors $\Delta^{(0)}, \Delta^{(R-1)}, \Delta^{\mathrm{tail}}$ determined in Steps 4–5, set
$$z := w \oplus w' \oplus \Delta^{(0)} \oplus \Delta^{(R-1)} \oplus \Delta^{\mathrm{tail}} \in \{0, 1\}^m.$$
Scan $j_0 = m - 1, m - 2, \dots, 0$ in decreasing order, maintaining a residual vector $y \in \{0, 1\}^m$ (initialized to $y := z$) and a subset $S \subseteq \{0, \dots, m - 1\}$ (initialized to $S := \emptyset$): if $y_{j_0} = 1$, add $j_0$ to $S$ and replace $y$ by $y \oplus \delta^{(j_0)}$. By Step 6, adding $j_0$ sets $y_{j_0}$ to $0$ without altering any coordinate $j > j_0$. After processing $j_0 = 0$, we obtain $y = 0^m$, i.e., $\bigoplus_{j_0 \in S} \delta^{(j_0)} = z$.

Since $|S| \le m \le R - 2$, write $S = \{j_1, \dots, j_s\}$ ($s = |S|$), set $v_r := e_{H + j_r}$ for $1 \le r \le s$, and set $v_r := 0^L$ for $s + 1 \le r \le R - 2$. Define $a \in \{0, 1\}^{\mathbb{Z}}$ via Step 2, and define $b \in \{0, 1\}^{\mathbb{Z}}$ by $b_j := w_j$ for $0 \le j \le m - 1$ and $b_j := 0$ otherwise. Then:
- $a_{[0, m-1]} = (v_0)_{[0, m-1]} = u$ and $b_{[0, m-1]} = w$;
- $a^{(T)}_{[0, m-1]} = a^{(RL+q)}_{[0, m-1]} = u'$ by Step 4;
- by Steps 4–6,
  $$b^{(T)}_{[0, m-1]} = w \oplus \Bigl(\bigoplus_{r=0}^{R-1} \Delta^{(r)}\Bigr) \oplus \Delta^{\mathrm{tail}} = w \oplus \Delta^{(0)} \oplus \Bigl(\bigoplus_{j_0 \in S} \delta^{(j_0)}\Bigr) \oplus \Delta^{(R-1)} \oplus \Delta^{\mathrm{tail}} = w \oplus z \oplus (w \oplus w' \oplus z) = w'.$$

This proves the Lemma. $\square$

**Deduction of topological mixing (and transitivity).** Let $U, V \subseteq \Sigma^{\mathbb{Z}}$ be any two non-empty open sets. Because cylinders form a basis for the topology of $\Sigma^{\mathbb{Z}}$, choose non-empty words $(u_1, w_1) \in \Sigma^{|u_1|}$ and $(u_2, w_2) \in \Sigma^{|u_2|}$ with $|u_1|, |u_2| \ge 1$ and integers $n_1, n_2 \in \mathbb{Z}$ such that $[(u_1, w_1)]_{n_1} \subseteq U$ and $[(u_2, w_2)]_{n_2} \subseteq V$. (If an initial cylinder is $\Sigma^{\mathbb{Z}}$, shrink it to $[((0, 0))]_0$.)

Set $M_1 := \min(n_1, n_2)$, $M_2 := \max(n_1 + |u_1|, n_2 + |u_2|)$, and $m := M_2 - M_1 \ge 1$. Extend $(u_1, w_1)$ and $(u_2, w_2)$ arbitrarily (e.g. with $(0, 0)$ elsewhere) to words $(u, w), (u', w') \in \{0, 1\}^m \times \{0, 1\}^m$ such that $(u, w)_{[n_1 - M_1, n_1 - M_1 + |u_1| - 1]} = (u_1, w_1)$ and $(u', w')_{[n_2 - M_1, n_2 - M_1 + |u_2| - 1]} = (u_2, w_2)$. Pick $K$ with $2^{K-2} \ge m + i$ and set $L := 2^K$ and $T_0 := (m + 2)L$.

For every integer $T \ge T_0$, the Lemma yields $(a, b) \in [(u, w)]_0$ with $c_i^T(a, b) \in [(u', w')]_0$. Put $x := \sigma^{-M_1}(a, b)$. Since $\sigma(y)_k = y_{k+1}$, we have $x_k = (a, b)_{k - M_1}$ for all $k \in \mathbb{Z}$, so for $0 \le r < |u_1|$,
$$x_{n_1 + r} = (a, b)_{n_1 - M_1 + r} = (u, w)_{n_1 - M_1 + r} = (u_1, w_1)_r,$$
giving $x \in [(u_1, w_1)]_{n_1} \subseteq U$. Because $c_i$ commutes with $\sigma$, we likewise have $c_i^T(x) = \sigma^{-M_1}(c_i^T(a, b)) \in [(u_2, w_2)]_{n_2} \subseteq V$. Therefore $c_i^T(U) \cap V \ne \emptyset$ for all $T \ge T_0$. Thus every $c_i$ ($i \ge 2$) is topologically mixing, hence topologically transitive. $\blacksquare$

*(Remark: because $c_i$ depends only on coordinates $\ge j$, the same proof shows that the one-sided restrictions of $c_i$ on $\Sigma^{\mathbb{N}}$ are also topologically mixing and converge in the uniform Bernoulli distance to the non-transitive one-sided map $c$.)*

---

## 4. What Is Not Established

1. **Other alphabet sizes and $\mathrm{REV}$:** The construction above establishes Conjecture 1 on $\Sigma = \{0, 1\} \times \{0, 1\}$ ($|\Sigma| = 4$, matching Examples 8 and 9 of Section 4 of the paper). It does not address $|\Sigma| \in \{2, 3\}$, general $|\Sigma| \ge 5$ (not divisible by $4$), or whether transitive **reversible** CA ($\mathrm{REV}$) fail to be closed in the uniform Bernoulli space (each $c_i$ above is $2$-to-$1$ surjective, not injective).
2. **Question 1:** Pointwise continuity of $h_+ : \mathrm{REV} \to \mathbb{Q}$ (Section 4, immediately preceding Conjecture 1) is not addressed here and remains open.
3. **Formalization and external review:** A companion pure-integer script [verify.py](verify.py) (SHA-256 prefix `1942d308`, `853` lines, `30315` B, `6532` AST nodes, `1` exact `//` op at line `439`, `RC=0`, `DET=True`) performs finite-instance exact checks only. This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review.
4. **External literature verification:** Exhaustive external literature and citation checks are tracked separately from this proof document.
