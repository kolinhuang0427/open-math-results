# Proof: Polynomial-Time Construction of Reset Words of Length at Most $(n-1)^2$ for Circular Automata

## Theorem

There is a deterministic polynomial-time algorithm that, given a synchronizing circular deterministic finite automaton (DFA) $\mathcal{A} = (X, A, \delta)$ with $n = |X| \ge 1$ states and alphabet size $k = |A| \ge 1$, computes a reset word $w^* \in A^*$ of length $|w^*| \le (n-1)^2$.

More precisely, the algorithm runs in $O(k^2 n^7)$ exact integer arithmetic operations on integers of bit-length $O(n \log n)$ (plus at most $n - 2$ dynamic-programming recovery calls, each using $O(n^4)$ additions of integers of bit-length $O(n)$), hence in time polynomial in $n$ and $k$ in the standard Turing bit-cost model.

---

## 1. Setup and Notation

Write $x \cdot w := \delta(x, w)$ for $x \in X$ and $w \in A^*$, and for $S \subseteq X$, $w \in A^*$, write
$$S \cdot w := \{x \cdot w : x \in S\}, \qquad S \cdot w^{-1} := \{x \in X : x \cdot w \in S\}.$$
Since $\mathcal{A}$ is circular, there is a letter $c \in A$ whose action is a single cycle of length $n$ on $X$. Fix $x_0 \in X$ and order the states as $x_i = x_0 \cdot c^i$ for $i = 0, 1, \dots, n-1$, so $x_i \cdot c = x_{(i+1) \bmod n}$.

Embed $\mathcal{P}(X)$ in the row-vector space $\mathbb{Q}^{1 \times n}$ via the characteristic vector $[S] \in \{0,1\}^{1 \times n}$, where $[S]_i = 1$ iff $x_i \in S$. Write $\langle u, v \rangle := u v^T$ for the standard inner product, so $|S| = \langle [S], [X] \rangle$ where $[X] = (1, 1, \dots, 1)$. Let $[X]^\perp := \{v \in \mathbb{Q}^{1 \times n} : \langle v, [X] \rangle = 0\}$, which has dimension $n - 1$.

For each word $w \in A^*$, let $[w] \in \{0,1\}^{n \times n}$ be the row-monomial transition matrix defined by $[w]_{i,j} = 1$ iff $x_i \cdot w = x_j$. Then $[uv] = [u][v]$ for all $u, v \in A^*$, and $[\varepsilon] = I$. Moreover, $[w][X]^T = [X]^T$, and for all $S \subseteq X$ and $w \in A^*$,
$$[S \cdot w^{-1}] = [S][w]^T, \qquad |S \cdot w^{-1}| = [S][w]^T [X]^T = \langle [S], [X][w] \rangle.$$
For each letter $f \in A$, define the integer row vector
$$u_f := [X]([f] - I) \in \mathbb{Z}^{1 \times n}.$$
Its $j$-th entry is $|x_j \cdot f^{-1}| - 1 \in \{-1, 0, \dots, n-1\}$. Note that for any $f \in A$ and $w \in A^*$,
$$u_f [w] = [X][fw] - [X][w], \qquad \langle [S], u_f [w] \rangle = |S \cdot (fw)^{-1}| - |S \cdot w^{-1}|.$$
Also note the exact $\ell_1$-norm bound: since $[f]$ is row-stochastic and $\sum_{j=0}^{n-1} |x_j f^{-1}| = n$,
$$\|u_f\|_1 = \sum_{j=0}^{n-1} \big||x_j f^{-1}| - 1\big| \le \sum_{j=0}^{n-1} \big(|x_j f^{-1}| + 1\big) = 2n$$
(in fact, at most $2(n-1)$ since $\sum_j (|x_j f^{-1}| - 1) = 0$ and each entry is $\ge -1$). Right-multiplication by any row-monomial $0$-$1$ matrix $[w]$ only sums coordinates into buckets, so $\|u_f [w]\|_1 \le \|u_f\|_1 \le 2(n-1)$ and every entry of $u_f[w]$ is an integer in $[-(n-1),\, n-1]$.

Let $\delta_c(w)$ denote the word obtained from $w \in A^*$ by deleting all occurrences of $c$. Following Dubuc (1998), define for each $f \in A$:
$$L_{-1}(f) := \{0\}, \qquad L_r(f) := \mathrm{span}_{\mathbb{Q}}\{u_f [w] : w \in A^*,\; |\delta_c(w)| \le r\} \quad (r \ge 0).$$

---

## 2. Self-Contained Algebraic Lemmas (Following Dubuc 1998)

We re-prove all needed structural lemmas from L. Dubuc, *Sur les automates circulaires et la conjecture de Černý*, *RAIRO-ITA* **32**(1–3):21–34 (1998), handling all boundary cases ($g_i = c$, $r \ge n$, $p = 0$, $u_f = 0$) explicitly.

### Lemma 1 (Invariant subspaces of $[c]$; cf. Dubuc Lemme 3.1)

The matrix $[c]$ acts on $\mathbb{Q}^{1 \times n}$ as a cyclic coordinate shift with minimal polynomial $x^n - 1$.
1. For any monic factorization $x^n - 1 = P(x) Q(x)$ in $\mathbb{Q}[x]$, we have $\mathbb{Q}^{1 \times n} = \ker P([c]) \oplus \mathrm{im}\,P([c])$, with $\ker P([c]) = \mathrm{im}\,Q([c])$ and $\ker Q([c]) = \mathrm{im}\,P([c])$. (Here linear maps act on the right: $v \mapsto v P([c])$.)
2. Every $[c]$-invariant subspace $F \subseteq \mathbb{Q}^{1 \times n}$ satisfies $F = \ker P([c])$, where $P(x) \in \mathbb{Q}[x]$ is the minimal polynomial of $[c]|_F$. In particular, $\dim F = \deg P$.

**Proof.**
Since $[c]^i$ moves $e_0$ to $e_i$ for $0 \le i < n$ and $[c]^n = I$, the minimal polynomial of $[c]$ is $x^n - 1$.
1. Over $\mathbb{C}$, $x^n - 1$ splits into $n$ distinct linear factors, so $P$ and $Q$ share no complex root and are therefore coprime in $\mathbb{Q}[x]$. By Bézout's identity, there exist $G_1, G_2 \in \mathbb{Q}[x]$ with $P G_1 + Q G_2 = 1$. Evaluating at $[c]$ gives $I = P([c]) G_1([c]) + Q([c]) G_2([c])$. Every $v \in \mathbb{Q}^{1 \times n}$ decomposes as $v = v G_1([c]) P([c]) + v G_2([c]) Q([c]) \in \mathrm{im}\,P([c]) + \mathrm{im}\,Q([c])$, and if $v \in \ker P([c]) \cap \ker Q([c])$ then $v = v P([c]) G_1([c]) + v Q([c]) G_2([c]) = 0$. Since $PQ = QP = x^n - 1$ annihilates $\mathbb{Q}^{1 \times n}$, we have $\mathrm{im}\,Q([c]) \subseteq \ker P([c])$ and $\mathrm{im}\,P([c]) \subseteq \ker Q([c])$. Combined with $\mathbb{Q}^{1 \times n} = \mathrm{im}\,P([c]) + \mathrm{im}\,Q([c])$ and $\ker P([c]) \cap \ker Q([c]) = \{0\}$, both inclusions are equalities and the sum is direct.
2. Since $P([c])$ vanishes on $F$, we have $F \subseteq \ker P([c])$ and $P(x) \mid (x^n - 1)$. Write $x^n - 1 = P(x) Q(x)$. Because $P$ is the minimal polynomial of $[c]|_F$ and $F \subseteq \ker P([c])$, $P$ is also the minimal polynomial of $[c]|_{\ker P([c])}$. For any linear operator $T$ on a finite-dimensional space $V$, its minimal polynomial divides its characteristic polynomial (of degree $\dim V$), so $\deg P \le \dim F \le \dim \ker P([c])$. By (1), $\ker Q([c]) = \mathrm{im}\,P([c])$, and $Q$ is the minimal polynomial of $[c]|_{\ker Q([c])}$ (if a proper divisor $Q_1 \mid Q$ annihilated $\ker Q([c])$, then $P Q_1$ would annihilate $\ker P([c]) \oplus \ker Q([c]) = \mathbb{Q}^{1 \times n}$, contradicting that the minimal polynomial of $[c]$ is $x^n - 1$). Thus $\deg Q \le \dim \ker Q([c])$, and
$$n = \deg P + \deg Q \le \dim \ker P([c]) + \dim \ker Q([c]) = n,$$
forcing $\dim \ker P([c]) = \deg P$. Together with $\deg P \le \dim F \le \dim \ker P([c])$ and $F \subseteq \ker P([c])$, we conclude $F = \ker P([c])$ and $\dim F = \deg P$. $\square$

---

### Lemma 2 (Incremental Short-Word Bases of $L_r(f)$; cf. Dubuc Lemme 4.3)

Fix $f \in A$.
1. $L_r(f) \subseteq [X]^\perp$ for all $r \ge -1$, so $\dim L_r(f) \le n - 1$.
2. For each $r \ge -1$, $L_r(f)$ is $[c]$-invariant, and $L_{-1}(f) \subseteq L_0(f) \subseteq L_1(f) \subseteq \cdots$.
3. For each $r \ge 0$, $L_r(f) = \mathrm{span}_{\mathbb{Q}}\big(L_{r-1}(f) \cup \{v[gc^h] : v \in B_{r-1}(f),\, g \in A \setminus \{c\},\, h \in \{0, \dots, n-1\}\}\big)$ for any spanning set $B_{r-1}(f)$ of $L_{r-1}(f)$ (for $r = 0$, $L_0(f) = \mathrm{span}_{\mathbb{Q}}\{u_f[c^h] : h \in \{0, \dots, n-1\}\}$).
4. Let $p_r(x)$ be the minimal polynomial of $[c]|_{L_r(f)}$ (with $p_{-1} = 1$). Then $p_{r-1} \mid p_r \mid (x^n - 1)$ and $d_r := \deg(p_r / p_{r-1}) = \dim L_r(f) - \dim L_{r-1}(f)$. For $r = 0$, $B_0(f) := \{u_f[c^h] : 0 \le h \le d_0 - 1\}$ is a basis of $L_0(f)$ (empty if $u_f = 0$). For $r \ge 1$, given any basis $B_{r-1}(f)$ of $L_{r-1}(f)$,
   $$L_r(f) = \mathrm{span}_{\mathbb{Q}}\Big(L_{r-1}(f) \cup \{v[gc^h] : v \in B_{r-1}(f),\; g \in A \setminus \{c\},\; 0 \le h \le d_r - 1\}\Big).$$
5. If we construct $B_r(f)$ inductively by starting from $B_0(f)$ and, for each $r \ge 1$, extending $B_{r-1}(f)$ to a basis $B_r(f)$ of $L_r(f)$ using elements of $\{u_f[wgc^h] : u_f[w] \in B_{r-1}(f),\, g \in A \setminus \{c\},\, 0 \le h \le d_r - 1\}$, then:
   - Every basis vector $u_f[w] \in B_r(f)$ satisfies $|\delta_c(w)| \le r$ and $|w| \le \dim L_r(f) - 1 \le n - 2$.
   - Every newly added basis vector $u_f[w] \in B_r(f) \setminus B_{r-1}(f)$ satisfies $|\delta_c(w)| = r$ and $|w| \le n - 2$ (hence, writing $w = c^{t_0} g_1 c^{t_1} \cdots g_r c^{t_r}$ with $g_i \in A \setminus \{c\}$ and $t_i \in \mathbb{N}$, we have $\sum_{i=0}^r t_i = |w| - r \le n - 2 - r < n - 1 - r$).
6. If $d_r = 0$ for some $r \ge 0$, then $L_j(f) = L_{r-1}(f)$ for all $j \ge r$. Consequently, for all $f \in A$ (assuming $n \ge 2$), $L_{n-2}(f) = L_j(f)$ for all $j \ge n - 2$.

**Proof.**
1. For any $w \in A^*$, $\langle u_f[w], [X] \rangle = [X]([f] - I)[w][X]^T = [X]([f] - I)[X]^T = [X][X]^T - [X][X]^T = 0$.
2. Right-multiplying a generator $u_f[w]$ with $|\delta_c(w)| \le r$ by $[c]$ yields $u_f[wc]$ with $|\delta_c(wc)| = |\delta_c(w)| \le r$. Inclusion is immediate.
3. For $r = 0$, the words $w$ with $|\delta_c(w)| = 0$ are $c^h$ ($h \ge 0$), and $[c]^n = I$. For $r \ge 1$, any word $w$ with $|\delta_c(w)| = r$ factors uniquely as $w = w' g c^h$ with $|\delta_c(w')| = r - 1$, $g \in A \setminus \{c\}$, and $h \ge 0$. Thus $u_f[w] = u_f[w'][g c^{h \bmod n}]$, and $u_f[w'] \in L_{r-1}(f) = \mathrm{span}(B_{r-1}(f))$.
4. Divisibility $p_{r-1} \mid p_r \mid (x^n - 1)$ holds because $L_{r-1}(f) \subseteq L_r(f)$ are $[c]$-invariant, and $d_r = \dim L_r(f) - \dim L_{r-1}(f)$ follows from Lemma 1(2).
   - For $r = 0$: if $u_f = 0$, then $L_0(f) = \{0\}$ and $d_0 = 0$. Otherwise $d_0 = \dim L_0(f) \ge 1$. Since $p_0([c])$ annihilates $u_f$ and is monic of degree $d_0$, induction on $h \ge d_0$ shows $u_f[c^h] \in \mathrm{span}(B_0(f))$. Thus $B_0(f)$ spans $L_0(f)$; since $|B_0(f)| = d_0 = \dim L_0(f)$, it is a basis.
   - For $r \ge 1$: if $d_r = 0$, then $L_r(f) = L_{r-1}(f)$ and the claim is trivial. Suppose $d_r \ge 1$, and write $Q(x) := p_r(x) / p_{r-1}(x)$, a monic polynomial of degree $d_r$. For any $v \in B_{r-1}(f)$ and $g \in A \setminus \{c\}$, we have $v[g] \in L_r(f) = \ker p_r([c])$ (by Lemma 1(2)), so
     $$\big(v[g] Q([c])\big) p_{r-1}([c]) = v[g] p_r([c]) = 0,$$
     giving $v[g] Q([c]) \in \ker p_{r-1}([c]) = L_{r-1}(f)$. Because $Q$ is monic of degree $d_r$, this expresses $v[g c^{d_r}]$ as a linear combination of $L_{r-1}(f)$ and $\{v[gc^h] : 0 \le h \le d_r - 1\}$. By induction on $h \ge d_r$ (multiplying by $[c]$ and using $[c]$-invariance of $L_{r-1}(f)$), every $v[gc^h]$ ($h \ge 0$) belongs to $\mathrm{span}\big(L_{r-1}(f) \cup \{v[gc^j] : 0 \le j \le d_r - 1\}\big)$. The claim follows from (3).
5. We prove $|w| \le \dim L_r(f) - 1$ by induction on $r$. For $r = 0$, every $u_f[c^h] \in B_0(f)$ has $|c^h| = h \le d_0 - 1 = \dim L_0(f) - 1$. For $r \ge 1$, any newly added vector $u_f[wgc^h] \in B_r(f) \setminus B_{r-1}(f)$ has $u_f[w] \in B_{r-1}(f)$ (so $|w| \le \dim L_{r-1}(f) - 1$ and $|\delta_c(w)| \le r - 1$), $g \in A \setminus \{c\}$, and $0 \le h \le d_r - 1$, hence
   $$|wgc^h| = |w| + 1 + h \le (\dim L_{r-1}(f) - 1) + 1 + (\dim L_r(f) - \dim L_{r-1}(f) - 1) = \dim L_r(f) - 1 \le n - 2$$
   using (1). Moreover, $|\delta_c(wgc^h)| = |\delta_c(w)| + 1 \le r$; it cannot be $\le r - 1$, for then $u_f[wgc^h] \in L_{r-1}(f) = \mathrm{span}(B_{r-1}(f))$, contradicting that it was added to form a linearly independent basis extension of $B_{r-1}(f)$. Hence $|\delta_c(wgc^h)| = r$.
6. If $d_r = 0$, then $L_r(f) = L_{r-1}(f)$, so (3) implies $L_{r+1}(f) = L_r(f)$ and by induction $L_j(f) = L_{r-1}(f)$ for all $j \ge r$. For $n \ge 2$: if $u_f = 0$, $d_0 = 0$ and $L_0(f) = \{0\}$ stabilizes at $r = 0 \le n - 2$; if $u_f \neq 0$, then $\dim L_0(f) \ge 1$, so before stabilizing $\dim L_r(f)$ increases by at least $1$ at each step $r = 1, 2, \dots$. Since $\dim L_r(f) \le n - 1$, stabilization occurs at some $r \le n - 1$, meaning $L_{n-2}(f) = L_{n-1}(f) = \cdots$. $\square$

---

### Lemma 3 (Zero-Sum Simplex Identity; cf. Dubuc Lemme 4.4)

For all integers $r, p, k, l \ge 0$, letters $f, g_1, \dots, g_r \in A$, and words $w \in A^*$ with $|\delta_c(w)| = p$, define
$$T_{r+1} := \left\{(t_0, \dots, t_r) \in \mathbb{N}^{r+1} : \sum_{i=0}^r t_i \le n - 1 - r\right\}.$$
Then
$$\sum_{t \in T_{r+1}} u_f\big[w c^{t_0 + k} (g_1 c^{t_1}) \cdots (g_{r-1} c^{t_{r-1}}) g_r c^{t_r + l}\big] \in L_{p + r - 1}(f).$$
In particular, taking $w = \varepsilon$ ($p = 0$) and $k = l = 0$, for all $r \ge 0$ and $f, g_1, \dots, g_r \in A$,
$$\sum_{t \in T_{r+1}} u_f\big[c^{t_0} g_1 c^{t_1} \cdots g_r c^{t_r}\big] \in L_{r - 1}(f).$$

**Proof.**
If $r \ge n$, then $T_{r+1} = \emptyset$ and the sum is $0 \in L_{p+r-1}(f)$. Otherwise proceed by induction on $r \ge 0$.

*Base case $r = 0$:* Since $\sum_{t_0=0}^{n-1} [c]^{t_0} = [X]^T [X]$ and $u_f[wc^k] \in [X]^\perp$ (Lemma 2(1)),
$$\sum_{t_0=0}^{n-1} u_f[wc^{t_0+k+l}] = u_f[wc^{k+l}] \sum_{t_0=0}^{n-1} [c]^{t_0} = \langle u_f[wc^{k+l}], [X] \rangle [X] = 0 \in L_{p-1}(f).$$

*Inductive step ($r - 1 \to r$, with $r \ge 1$):* Fix $p, w, f, g_1, \dots, g_r$. Set
$$U_{r+1} := \left\{(t_0, \dots, t_r) \in \mathbb{N}^{r+1} : \sum_{i=0}^r t_i \le n - r\right\},$$
and for any $k, l \ge 0$ and $t \in \mathbb{N}^{r+1}$, put $\mathrm{mot}_{k,l}(t) := u_f[w c^{t_0+k} (g_1 c^{t_1}) \cdots g_r c^{t_r+l}]$. Partitioning $U_{r+1}$ by whether $t_0 = 0$ and whether $t_r = 0$ gives the exact identity
$$\sum_{\substack{t \in U_{r+1} \\ t_r \neq 0}} \mathrm{mot}_{k,l}(t) - \sum_{\substack{t \in U_{r+1} \\ t_0 \neq 0}} \mathrm{mot}_{k,l}(t) = \sum_{\substack{t \in U_{r+1} \\ t_0 = 0}} \mathrm{mot}_{k,l}(t) - \sum_{\substack{t \in U_{r+1} \\ t_r = 0}} \mathrm{mot}_{k,l}(t).$$
- For the $t_r = 0$ sum, $(t_0, \dots, t_{r-1})$ ranges over $T_r$, so
  $$\sum_{\substack{t \in U_{r+1} \\ t_r = 0}} \mathrm{mot}_{k,l}(t) = \left(\sum_{(t_0,\dots,t_{r-1}) \in T_r} u_f[w c^{t_0+k}(g_1 c^{t_1}) \cdots g_{r-1} c^{t_{r-1}}]\right)[g_r c^l] \in L_{p+r-2}(f)[g_r c^l] \subseteq L_{p+r-1}(f)$$
  by the inductive hypothesis.
- For the $t_0 = 0$ sum, $(t_1, \dots, t_r)$ ranges over $T_r$. Setting $w' := w c^k g_1$, we have $p' := |\delta_c(w')| \le p + 1$ (equal to $p+1$ if $g_1 \neq c$, and $p$ if $g_1 = c$), so by the inductive hypothesis,
  $$\sum_{\substack{t \in U_{r+1} \\ t_0 = 0}} \mathrm{mot}_{k,l}(t) = \sum_{(t_1,\dots,t_r) \in T_r} u_f[w' c^{t_1}(g_2 c^{t_2}) \cdots g_r c^{t_r+l}] \in L_{p'+r-2}(f) \subseteq L_{p+r-1}(f).$$

Now set $X(k, l) := \sum_{t \in T_{r+1}} \mathrm{mot}_{k,l}(t)$. Re-indexing $t_r' = t_r - 1$ in the $t_r \neq 0$ sum and $t_0' = t_0 - 1$ in the $t_0 \neq 0$ sum maps both index sets bijectively to $T_{r+1}$, yielding
$$X(k, l + 1) - X(k + 1, l) \in L_{p + r - 1}(f) \qquad \forall k, l \ge 0.$$
By telescoping over $j = 0, \dots, m-1$, for every integer $m \ge 0$,
$$X(0, m) - X(m, 0) = \sum_{j=0}^{m-1} \big(X(j, m - j) - X(j + 1, m - j - 1)\big) \in L_{p + r - 1}(f).$$
Let $P(x) = \sum_{m=0}^d \alpha_m x^m \in \mathbb{Q}[x]$ be the minimal polynomial of $[c]|_{L_{p+r-1}(f)}$. Note that $X(0, m) = X(0, 0)[c]^m$ and $X(m, 0) = \sum_{t \in T_{r+1}} u_f[wc^{t_0}][c]^m[(g_1 c^{t_1})\cdots g_r c^{t_r}]$. Taking the linear combination with coefficients $\alpha_m$ yields
$$X(0, 0) P([c]) - \sum_{t \in T_{r+1}} u_f[wc^{t_0}] P([c])[(g_1 c^{t_1})\cdots g_r c^{t_r}] \in L_{p + r - 1}(f).$$
Since $r \ge 1$, every $u_f[wc^{t_0}]$ lies in $L_p(f) \subseteq L_{p+r-1}(f) = \ker P([c])$ (by Lemma 1(2)), so the second term vanishes identically. Hence $X(0, 0) P([c]) \in L_{p+r-1}(f) = \ker P([c])$. By Lemma 1(1), $\ker P([c]) \cap \mathrm{im}\,P([c]) = \{0\}$, so $X(0, 0) P([c]) = 0$, and therefore $X(0, 0) \in \ker P([c]) = L_{p+r-1}(f)$. Finally, for arbitrary $k, l \ge 0$, telescoping gives $X(k, l) - X(0, k + l) = \sum_{j=0}^{k-1} \big(X(j + 1, k + l - j - 1) - X(j, k + l - j)\big) \in L_{p+r-1}(f)$, while $X(0, k + l) = X(0, 0)[c]^{k+l} \in L_{p+r-1}(f)$ by $[c]$-invariance (Lemma 2(2)); hence $X(k, l) \in L_{p+r-1}(f)$ for all $k, l \ge 0$, completing the induction. $\square$

---

### Lemma 4 (Orthogonality Invariance; cf. Dubuc Lemme 4.5)

For every $r \ge 0$ and every $S \subseteq X$, if $[S] \in \big(\bigcup_{f \in A} L_{r-1}(f)\big)^\perp$, then
$$\forall w \in A^*,\quad |\delta_c(w)| \le r \implies |S \cdot w^{-1}| = |S|.$$
Consequently, for every $f \in A$ and every $w \in A^*$ with $|\delta_c(w)| \le r$,
$$|S \cdot (fw)^{-1}| - |S| = \langle [S], u_f[w] \rangle.$$

**Proof.**
By induction on $r \ge 0$. For $r = 0$, $|\delta_c(w)| = 0$ implies $w = c^i$, and since $c$ is a permutation, $|S \cdot (c^i)^{-1}| = |S|$. For $r \ge 1$, assume the claim holds for $r - 1$ and suppose $[S] \in (\bigcup_{f \in A} L_{r-1}(f))^\perp$. Since $L_{r-2}(f) \subseteq L_{r-1}(f)$, the inductive hypothesis gives $|S \cdot w^{-1}| = |S|$ whenever $|\delta_c(w)| \le r - 1$. Now let $w' \in A^*$ satisfy $|\delta_c(w')| = r$, and factor $w' = c^i f w$ with $i \ge 0$, $f \in A \setminus \{c\}$, and $|\delta_c(w)| = r - 1$. Since $u_f[w] \in L_{r-1}(f)$, we have $\langle [S], u_f[w] \rangle = 0$, so
$$|S \cdot (fw)^{-1}| = |S \cdot w^{-1}| + \langle [S], u_f[w] \rangle = |S \cdot w^{-1}| = |S|.$$
Finally, since $c^i$ is a permutation, $|S \cdot (w')^{-1}| = |S \cdot (fw)^{-1} \cdot (c^i)^{-1}| = |S \cdot (fw)^{-1}| = |S|$. The final equality follows from $\langle [S], u_f[w] \rangle = |S \cdot (fw)^{-1}| - |S \cdot w^{-1}|$. $\square$

---

## 3. The Polynomial-Time Algorithm

### 3.1 Main Driver: `CircularReset(A)`

Input: a synchronizing circular DFA $\mathcal{A} = (X, A, \delta)$ with $n = |X| \ge 1$ and $k = |A| \ge 1$.

1. If $n = 1$, return $\varepsilon$ (length $0 = (1-1)^2$).
2. Find a letter $c \in A$ whose transition graph is a single $n$-cycle (scan all $k$ letters in $O(kn)$ time).
3. Find a non-permutation letter $f_0 \in A$ and a state $q \in X$ with $|q \cdot f_0^{-1}| \ge 2$ (exists since $\mathcal{A}$ is synchronizing and $n \ge 2$). Set $S \leftarrow q \cdot f_0^{-1}$ and $w_{\mathrm{res}} \leftarrow f_0$. (If $n = 2$, $|S| = 2$ and we return $f_0$ of length $1 = (2-1)^2$.)
4. While $|S| < n$:
   - Call $v \leftarrow \mathrm{FindExtendingWord}(\mathcal{A}, c, S)$, which returns $v \in A^*$ with $|v| \le n$ and $|S \cdot v^{-1}| > |S|$.
   - Set $S \leftarrow S \cdot v^{-1}$ and $w_{\mathrm{res}} \leftarrow v w_{\mathrm{res}}$.
5. Return $w_{\mathrm{res}}$.

### 3.2 Subroutine: `FindExtendingWord(A, c, S)`

Given a proper non-empty subset $S \subsetneq X$ ($1 \le |S| < n$):

1. Compute $u_f = [X]([f] - I) \in \mathbb{Z}^{1 \times n}$ for each $f \in A$. Initialize $B_{-1}(f) \leftarrow \emptyset$ and $\mathrm{stab}[f] \leftarrow \mathrm{false}$ for each $f \in A$.
2. For $r = 0, 1, \dots, n - 2$:
   - For each $f \in A$ with $\mathrm{stab}[f] = \mathrm{false}$:
     - **Case $r = 0$:** If $u_f = 0$, set $\mathrm{stab}[f] \leftarrow \mathrm{true}$ and continue. Otherwise, starting from $B_0(f) = \emptyset$, test $h = 0, 1, \dots, n - 1$ sequentially: while $u_f[c^h]$ is linearly independent of $B_0(f)$ over $\mathbb{Q}$, append $(\varepsilon c^h, u_f[c^h])$ to $B_0(f)$ (stop at the first dependence). Let $\Delta_f := B_0(f)$.
     - **Case $r \ge 1$:** Compute $d_r := \dim \mathrm{span}_{\mathbb{Q}}\big(B_{r-1}(f) \cup \{v[gc^h] : (\cdot, v) \in B_{r-1}(f),\, g \in A \setminus \{c\},\, 0 \le h \le n-1\}\big) - |B_{r-1}(f)|$. If $d_r = 0$, set $\mathrm{stab}[f] \leftarrow \mathrm{true}$ and continue. Otherwise, initialize $B_r(f) \leftarrow B_{r-1}(f)$ and $\Delta_f \leftarrow \emptyset$. Loop over $(w, v) \in B_{r-1}(f)$, $g \in A \setminus \{c\}$, and $h \in \{0, \dots, d_r - 1\}$: if $v[gc^h]$ is linearly independent of $B_r(f)$ over $\mathbb{Q}$, append $(wgc^h, v[gc^h])$ to both $B_r(f)$ and $\Delta_f$.
     - **Test inner products on $\Delta_f$:** For each $(w, v) \in \Delta_f$:
       - If $\langle [S], v \rangle > 0$: return $fw$.
       - If $\langle [S], v \rangle < 0$: return $\mathrm{RecoverPositiveWord}(\mathcal{A}, c, f, r, w, S)$.
3. (Unreachable for synchronizing $\mathcal{A}$ — see proof of correctness.)

*(Every linear-independence test of a vector $v$ against a set $B$ of $m \le n - 1$ integer vectors is performed deterministically by comparing $\mathrm{rank}_{\mathbb{Q}}(B \cup \{v\})$ with $|B|$ using Bareiss's fraction-free Gaussian elimination on the $(m+1) \times n$ integer matrix with entries in $[-(n-1),\, n-1]$.)*

### 3.3 Subroutine: `RecoverPositiveWord(A, c, f, r, w, S)`

Precondition: $[S] \in \big(\bigcup_{g \in A} L_{r-1}(g)\big)^\perp$, $0 \le r \le n - 2$, $w \in A^*$ has $|\delta_c(w)| = r$ and $|w| \le n - 2$, and $\langle [S], u_f[w] \rangle < 0$.

1. **Case $r = 0$:** Scan $h_0 = 0, 1, \dots, n - 1$; return $f c^{h_0}$ for the first $h_0$ with $\langle [S], u_f[c^{h_0}] \rangle > 0$.
2. **Case $r \ge 1$:** Factor $w$ uniquely as $w = c^{t_0} g_1 c^{t_1} \cdots g_r c^{t_r}$ with $g_1, \dots, g_r \in A \setminus \{c\}$ and $t_0, \dots, t_r \in \mathbb{N}$. Put $B_r := n - 1 - r$ (so $\sum_{i=0}^r t_i = |w| - r \le n - 2 - r < B_r$).
3. **Exact integer dynamic program:** For $j = 0, 1, \dots, r - 1$ and $B = 0, 1, \dots, B_r$, compute the row vector
   $$V_j(B) := \sum_{\substack{h_0, \dots, h_j \in \mathbb{N} \\ h_0 + \cdots + h_j \le B}} u_f[c^{h_0} g_1 c^{h_1} \cdots g_j c^{h_j}] \in \mathbb{Z}^{1 \times n}$$
   using the exact recurrences:
   - $V_0(0) = u_f$, and $V_0(B) = V_0(B - 1) + u_f[c^B]$ for $1 \le B \le B_r$.
   - For $1 \le j \le r - 1$ and $0 \le B \le B_r$: initialize $z \leftarrow V_{j-1}(0)[g_j]$; for $m = 1, \dots, B$, update $z \leftarrow z[c] + V_{j-1}(m)[g_j]$; set $V_j(B) \leftarrow z$.
4. **Deterministic backward selection (conditional expectations):** Initialize $q \leftarrow [S]^T \in \{0,1\}^{n \times 1}$, $B_{\mathrm{cur}} \leftarrow B_r$, and $\mathrm{mode} \leftarrow \mathrm{zero}$. For $j = r, r - 1, \dots, 0$:
   - For each $h \in \{0, 1, \dots, B_{\mathrm{cur}}\}$, compute the integer
     $$A_j(h) := \begin{cases} \big(V_{j-1}(B_{\mathrm{cur}} - h)[g_j c^h]\big) q & \text{if } j \ge 1, \\ (u_f[c^h]) q & \text{if } j = 0. \end{cases}$$
   - If there exists $h \in \{0, \dots, B_{\mathrm{cur}}\}$ with $A_j(h) > 0$: choose the smallest such $h$, set $h_j^* \leftarrow h$, and set $\mathrm{mode} \leftarrow \mathrm{pos}$.
   - Otherwise (when $\mathrm{mode} = \mathrm{zero}$ and $A_j(h) = 0$ for all $h$, forcing $j \ge 1$): set $h_j^* \leftarrow t_j$.
   - Update $B_{\mathrm{cur}} \leftarrow B_{\mathrm{cur}} - h_j^*$, and if $j \ge 1$, update $q \leftarrow [g_j c^{h_j^*}] q$.
5. Return $f c^{h_0^*} g_1 c^{h_1^*} \cdots g_r c^{h_r^*}$.

---

## 4. Proof of Correctness

### 4.1 Correctness of `RecoverPositiveWord`

Assume the precondition holds: $[S] \in (\bigcup_{g \in A} L_{r-1}(g))^\perp$, $0 \le r \le n - 2$, $|\delta_c(w)| = r$, $|w| \le n - 2$, and $\phi(t_0, \dots, t_r) := \langle [S], u_f[w] \rangle < 0$.

- **Case $r = 0$:** Here $w = c^{t_0}$ with $0 \le t_0 \le n - 2 < n$. By Lemma 3 ($r = 0$), $\sum_{h_0=0}^{n-1} u_f[c^{h_0}] = 0$, so $\sum_{h_0=0}^{n-1} \langle [S], u_f[c^{h_0}] \rangle = 0$. Since the $t_0$-term is strictly negative, some $h_0^* \in \{0, \dots, n - 1\}$ satisfies $\langle [S], u_f[c^{h_0^*}] \rangle > 0$. By Lemma 4, $|S(fc^{h_0^*})^{-1}| = |S| + \langle [S], u_f[c^{h_0^*}] \rangle > |S|$, and $|fc^{h_0^*}| = 1 + h_0^* \le n$.

- **Case $r \ge 1$:** First verify the DP recurrence: at the end of the inner loop for $m = 0, \dots, B$,
  $$z = \sum_{m=0}^B V_{j-1}(m)[g_j][c]^{B-m} = \sum_{h_j=0}^B V_{j-1}(B - h_j)[g_j c^{h_j}] = \sum_{\substack{h_0, \dots, h_j \ge 0 \\ h_0 + \cdots + h_j \le B}} u_f[c^{h_0} g_1 \cdots g_j c^{h_j}] = V_j(B).$$
  Second, by backward induction on $j = r, r - 1, \dots, 0$, let $s_j := g_{j+1} c^{h_{j+1}^*} \cdots g_r c^{h_r^*}$ (with $s_r = \varepsilon$). Then at iteration $j$, $q = [s_j][S]^T$ and $B_{\mathrm{cur}} = B_r - \sum_{i=j+1}^r h_i^*$. Consequently, for every $h \in \{0, \dots, B_{\mathrm{cur}}\}$:
  - If $j \ge 1$,
    $$A_j(h) = \sum_{\substack{h_0, \dots, h_{j-1} \ge 0 \\ h_0 + \cdots + h_{j-1} \le B_{\mathrm{cur}} - h}} \langle [S], u_f[c^{h_0} g_1 \cdots g_{j-1} c^{h_{j-1}} g_j c^h s_j] \rangle.$$
  - If $j = 0$, $A_0(h) = \langle [S], u_f[c^h s_0] \rangle$.

  Note the telescoping sum identities:
  - At $j = r$: $\sum_{h=0}^{B_r} A_r(h) = \langle [S], \sum_{h \in T_{r+1}} u_f[c^{h_0} g_1 \cdots g_r c^{h_r}] \rangle = 0$, because the vector sum lies in $L_{r-1}(f)$ by Lemma 3 and $[S] \in L_{r-1}(f)^\perp$.
  - For $1 \le j \le r$, after choosing $h_j^*$ and updating $B_{\mathrm{cur}}' = B_{\mathrm{cur}} - h_j^*$ and $s_{j-1} = g_j c^{h_j^*} s_j$, we have $\sum_{h=0}^{B_{\mathrm{cur}}'} A_{j-1}(h) = A_j(h_j^*)$.

  We maintain the following loop invariant at the start of iteration $j$:
  - If $\mathrm{mode} = \mathrm{pos}$, then $\sum_{h=0}^{B_{\mathrm{cur}}} A_j(h) > 0$.
  - If $\mathrm{mode} = \mathrm{zero}$, then $\sum_{h=0}^{B_{\mathrm{cur}}} A_j(h) = 0$ and $h_i^* = t_i$ for all $i \in \{j + 1, \dots, r\}$ (so $t_0 + \cdots + t_j \le B_{\mathrm{cur}}$, and setting $h_0 = t_0, \dots, h_j = t_j$ yields $\langle [S], u_f[w] \rangle < 0$).

  The invariant holds initially at $j = r$ with $\mathrm{mode} = \mathrm{zero}$. At iteration $j$:
  - If some $h \in \{0, \dots, B_{\mathrm{cur}}\}$ has $A_j(h) > 0$, choosing $h_j^* = h$ makes $A_j(h_j^*) > 0$ and sets $\mathrm{mode} = \mathrm{pos}$, preserving the invariant for $j - 1$ (and if $j = 0$, yielding $A_0(h_0^*) > 0$).
  - Otherwise $A_j(h) \le 0$ for all $h \in \{0, \dots, B_{\mathrm{cur}}\}$. This cannot happen when $\mathrm{mode} = \mathrm{pos}$ (since a strictly positive sum must contain a strictly positive term). Hence $\mathrm{mode} = \mathrm{zero}$, and since $\sum_h A_j(h) = 0$, we must have $A_j(h) = 0$ for all $h \in \{0, \dots, B_{\mathrm{cur}}\}$. Moreover, $j$ cannot be $0$: if $j = 0$, then $t_0 \in \{0, \dots, B_{\mathrm{cur}}\}$ and $h_i^* = t_i$ for all $i \ge 1$, so $A_0(t_0) = \langle [S], u_f[w] \rangle < 0$, contradicting $A_0(t_0) = 0$. Therefore $j \ge 1$, $t_j \in \{0, \dots, B_{\mathrm{cur}}\}$, $A_j(t_j) = 0$, and setting $h_j^* = t_j$ preserves the invariant with $\mathrm{mode} = \mathrm{zero}$ for $j - 1$.

  Upon finishing iteration $j = 0$, we must have exited in the positive branch, obtaining $h_0^*, \dots, h_r^* \in \mathbb{N}$ with $\sum_{i=0}^r h_i^* \le B_r = n - 1 - r$ and
  $$\langle [S], u_f[c^{h_0^*} g_1 c^{h_1^*} \cdots g_r c^{h_r^*}] \rangle = A_0(h_0^*) > 0.$$
  Let $w^* := c^{h_0^*} g_1 c^{h_1^*} \cdots g_r c^{h_r^*}$. Then $|\delta_c(w^*)| = r$, $|fw^*| = 1 + r + \sum_{i=0}^r h_i^* \le 1 + r + (n - 1 - r) = n$, and by Lemma 4,
  $$|S \cdot (fw^*)^{-1}| = |S| + \langle [S], u_f[w^*] \rangle > |S|.$$

### 4.2 Correctness and Termination of `FindExtendingWord`

By induction on $r = 0, 1, \dots, n - 2$ and Lemma 2(4)–(6), at the start of iteration $r$ (if the algorithm has not yet returned):
- $[S] \in L_{r-1}(f)^\perp$ for all $f \in A$, and
- for every $f \in A$, $B_{r-1}(f)$ is a basis of $L_{r-1}(f)$ (when $\mathrm{stab}[f] = \mathrm{true}$, $L_r(f) = L_{r-1}(f)$ already, so $[S] \in L_r(f)^\perp$ automatically).

During iteration $r$, for every non-stabilized $f \in A$, Lemma 2(3)–(5) guarantees that $B_r(f) = B_{r-1}(f) \cup \Delta_f$ is a basis of $L_r(f)$ and every $(w, u_f[w]) \in \Delta_f$ satisfies $|\delta_c(w)| = r$ and $|w| \le n - 2$. (Notice in Case $r = 0$, the loop stops at the first $h$ where $u_f[c^h] \in \mathrm{span}(u_f, \dots, u_f[c^{h-1}])$, which equals $d_0 = \dim L_0(f)$ because $[c]$-invariance then forces all subsequent $u_f[c^{h'}]$ into the same span.)
- If $\langle [S], u_f[w] \rangle > 0$ for some $(w, u_f[w]) \in \Delta_f$, then Lemma 4 gives $|S \cdot (fw)^{-1}| = |S| + \langle [S], u_f[w] \rangle > |S|$, and $|fw| = 1 + |w| \le n - 1 < n$.
- If $\langle [S], u_f[w] \rangle < 0$ for some $(w, u_f[w]) \in \Delta_f$, all preconditions of `RecoverPositiveWord` hold, so by Section 4.1 it returns $v$ with $|v| \le n$ and $|S \cdot v^{-1}| > |S|$.
- If $\langle [S], u_f[w] \rangle = 0$ for all $(w, u_f[w]) \in \Delta_f$ and all non-stabilized $f \in A$, then since $B_r(f) = B_{r-1}(f) \cup \Delta_f$ spans $L_r(f)$ and $[S] \in L_{r-1}(f)^\perp$, we have $[S] \in L_r(f)^\perp$ for all $f \in A$, preserving the invariant for $r + 1$.

If the loop finished all $r = 0, \dots, n - 2$ without returning, we would have $[S] \in L_{n-2}(f)^\perp$ for all $f \in A$. By Lemma 2(6), $L_j(f) = L_{n-2}(f)$ for all $j \ge n - 2$, so $[S] \in (\bigcup_{j \ge 0} L_j(f))^\perp$ for all $f \in A$. By Lemma 4 applied to every $r \ge 0$, $|S \cdot w^{-1}| = |S|$ for every word $w \in A^*$. However, since $\mathcal{A}$ is synchronizing and $S \neq \emptyset$, pick a reset word $z \in A^*$ mapping $X$ to some state $s_0$, and pick $i \ge 0$ with $s_0 \cdot c^i \in S$; then $S \cdot (z c^i)^{-1} = X$, so $|S \cdot (z c^i)^{-1}| = n > |S|$, a contradiction. Thus `FindExtendingWord` always terminates and returns $v$ with $|v| \le n$ and $|S \cdot v^{-1}| > |S|$.

### 4.3 Correctness and Length Bound of `CircularReset`

For $n = 1$, $\varepsilon$ has length $0 = (1-1)^2$ and resets $\mathcal{A}$. For $n = 2$, $\mathcal{A}$ is synchronizing, so some letter $f_0$ has rank $1$ and resets $\mathcal{A}$ with length $1 = (2-1)^2$. For $n \ge 3$, $\mathcal{A}$ is synchronizing, so not all letters are permutations; hence some $f_0 \in A$ and $q \in X$ satisfy $|q \cdot f_0^{-1}| \ge 2$. Starting from $S_1 = q \cdot f_0^{-1}$ ($|S_1| \ge 2$) and $w_1 = f_0$ ($|w_1| = 1$), each iteration produces $v_i$ with $|v_i| \le n$ and $|S_{i+1}| = |S_i \cdot v_i^{-1}| \ge |S_i| + 1$. Thus there are $m \le n - 2$ iterations, terminating at $S_{m+1} = X$. By induction, $X \cdot (v_m \cdots v_1 f_0) = \{q\}$, and
$$|v_m \cdots v_1 f_0| = 1 + \sum_{i=1}^m |v_i| \le 1 + (n - 2)n = (n - 1)^2. \qquad \square$$

---

## 5. Polynomial-Time Bit-Complexity Analysis

- **Finding $c$ and $f_0$:** $O(kn)$ operations.
- **Exact linear-independence tests (Bareiss algorithm):** Every vector $u_f[w]$ has integer entries in $[-(n-1),\, n-1]$. Given $m + 1 \le n$ such vectors forming an $(m+1) \times n$ integer matrix $M$, Bareiss's fraction-free Gaussian elimination computes $\mathrm{rank}_{\mathbb{Q}}(M)$ in $O(n^3)$ exact integer additions, multiplications, and exact divisions, and every intermediate entry equals a minor of $M$ of order at most $n$. By Hadamard's inequality, each minor has absolute value at most $(\sqrt{n}(n-1))^n \le n^{3n/2}$, i.e., bit-length $O(n \log n)$. Hence each rank test runs in time polynomial in $n$ (specifically $O(n^3)$ operations on $O(n \log n)$-bit integers).
- **Cost of `FindExtendingWord` (excluding recovery):** For each of the $k$ letters $f \in A$:
  - $r = 0$ runs at most $n$ rank tests.
  - Each round $r \ge 1$ with $d_r = 0$ ends the loop for $f$; otherwise it computes $d_r$ using $|B_{r-1}(f)|(k-1)n \le (n-1)kn$ rank tests, and then builds $B_r(f)$ using at most $|B_{r-1}(f)|(k-1)d_r \le (n-1)kn$ rank tests. Across at most $n - 1$ rounds $r$ per letter $f$ (at most $n - 2$ with $d_r \ge 1$, plus at most $1$ with $d_r = 0$), each letter performs at most $O(kn^3)$ rank tests per call, so all $k$ letters perform $O(k^2 n^3)$ rank tests per call.
  - At $O(n^3)$ exact integer operations per rank test, one call to `FindExtendingWord` takes $O(k^2 n^6)$ arithmetic operations on $O(n \log n)$-bit integers. Across at most $n - 2$ calls, this totals $O(k^2 n^7)$ exact integer arithmetic operations on $O(n \log n)$-bit integers.
  - Inner products $\langle [S], v \rangle$ cost $O(n)$ each on $O(\log n)$-bit integers, negligible compared to rank tests.
- **Cost of `RecoverPositiveWord`:**
  - Case $r = 0$: $n$ evaluations of $u_f[c^{h_0}]$, $O(n^2)$ ops on $O(\log n)$-bit integers.
  - Case $r \ge 1$: There are $r \le n - 2$ levels and $B_r + 1 = n - r \le n - 1$ budgets.
    - Bit-size bound: $V_j(B)$ sums $\binom{B + j + 1}{j + 1} \le \binom{n}{j+1} \le 2^n$ vectors, each with entries in $[-(n-1),\, n-1]$. Hence every entry of $V_j(B)$ has absolute value at most $(n-1) \cdot 2^n$, i.e., bit-length at most $n + \lceil \log_2 n \rceil = O(n)$.
    - DP table computation: for each $j \in \{1, \dots, r-1\}$ and $B \in \{0, \dots, B_r\}$, the inner loop performs $B \le n - 1$ cyclic shifts (each $O(n)$), applications of $[g_j]$ (each $O(n)$), and vector additions (each $O(n)$), totaling $O(r B_r^2 n) = O(n^4)$ additions of $O(n)$-bit integers ($O(n^5)$ bit operations).
    - Backward selection: for each $j \in \{r, \dots, 0\}$ and $h \in \{0, \dots, B_{\mathrm{cur}}\}$, applying $[g_j c^h]$ and dotting with $q \in \{0,1\}^n$ takes $O(n)$ additions of $O(n)$-bit integers (applying $[c]^h$ is a single cyclic index shift `(i + h) mod n`), totaling $O(r B_r n) = O(n^3)$ additions of $O(n)$-bit integers ($O(n^4)$ bit operations). Updating $q$ takes $O(n)$ per $j$.
- **Overall:** Across at most $n - 2$ calls to `FindExtendingWord` (each triggering `RecoverPositiveWord` at most once), the total cost is $O(k^2 n^7)$ exact arithmetic operations on $O(n \log n)$-bit integers plus $O(n^5)$ additions of $O(n)$-bit integers, which is strictly polynomial in $n$ and $k$ (and in the input size $\Theta(kn \log n)$).

*(Remark: Computing $S \cdot v^{-1}$ and concatenating $w_{\mathrm{res}} \leftarrow v w_{\mathrm{res}}$ takes $O(n^2)$ per iteration, $O(n^3)$ total. We also note that the algorithm requires no external oracle or promise beyond synchronizability: if a non-synchronizing circular DFA were supplied, it would either find no non-permutation letter in Step 3 or exhaust $r = n - 2$ in `FindExtendingWord`, cleanly certifying non-synchronizability.)*
