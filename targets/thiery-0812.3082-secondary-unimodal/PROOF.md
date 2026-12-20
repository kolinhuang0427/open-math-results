# Disproof of Thiéry `Conjecture 9.3` (Secondary Invariants Unimodality)

**Result:** **FALSE** unconditionally — refuted already at $m = 4$ (Klein four-group $V_4 \le S_4$), at $m = 6$ for a cyclic transitive regular group ($C_6 \le S_6$), at $m = 6$ with **every coefficient strictly positive** ($C_3 \times C_3 \le S_6$), and even for the paper's own flagship graph-invariant group $\mathcal{G}_4 = S_4 \le S_6$ acting on the $6$ edges of $K_4$ ($\mathrm{Inv}_4$) with the elementary symmetric (or power-sum) system of parameters!

Refutes **Conjecture 9.3** of Nicolas M. Thiéry, *"Algebraic invariants of graphs; a study based on computer exploration"*, *ACM SIGSAM Bulletin* **34**(3):9–20 (Sept 2000, `doi:10.1145/377604.377612`), `arXiv:0812.3082v1` (`main.tex` L1431–1436).

---

## 1. Setup and Formula

Let $\mathbb{K}$ be a field of characteristic $0$ (e.g. $\mathbb{Q}$ or $\mathbb{C}$), let $G \le S_m$ be a permutation group acting by permuting the variables $x_1, \dots, x_m$ of $\mathbb{K}[x_1, \dots, x_m]$, and let $I(G) = \mathbb{K}[x_1, \dots, x_m]^G$ be its ring of invariants.

1. **Valid homogeneous system of parameters (HSOP).** Let $\theta_k = e_k(x_1, \dots, x_m)$ ($1 \le k \le m$) be the $k$-th elementary symmetric polynomial (equivalently, the first $m$ symmetric power sums $p_k = \sum_{i=1}^m x_i^k$, which generate the same ring $\mathbb{K}[e_1, \dots, e_m] = \mathbb{K}[p_1, \dots, p_m]$ in characteristic $0$ by Newton's identities). Because every $x_i$ satisfies the monic polynomial $\prod_{j=1}^m (T - x_j) = T^m + \sum_{k=1}^m (-1)^k e_k T^{m-k} = 0$, the ring $\mathbb{K}[x_1, \dots, x_m]$ is integral (hence finitely generated as a module) over the Noetherian ring $\mathbb{K}[e_1, \dots, e_m]$; thus its submodule $I(G)$ is also finitely generated over $\mathbb{K}[e_1, \dots, e_m]$. Moreover, $e_1, \dots, e_m \in I(S_m) \subseteq I(G)$ are algebraically independent homogeneous invariants of degrees $(d_1, \dots, d_m) = (1, 2, \dots, m)$. (This is also stated explicitly in `main.tex` L766–767.)

2. **Secondary invariants generating series.** By Hochster–Eagon (cited in `main.tex` L720–721), $I(G)$ is Cohen–Macaulay over $\mathbb{K}[e_1, \dots, e_m]$, and by `main.tex` L743–746 (`\label{eq:degres_secondaires}`), the degree generating polynomial of the secondary invariants is
   $$S_G(z) = \sum_{j=1}^t z^{e_j} = \left(\prod_{k=1}^m (1 - z^k)\right) H(I(G), z) = \sum_{d=0}^{e_t} s_d z^d.$$

3. **Molien's theorem.** Since each permutation $\sigma \in G$ acts as a permutation matrix whose characteristic polynomial factorizes over its cycle lengths $\mathrm{cyc}(\sigma)$ as $\det(I - z\sigma) = \prod_{c \in \mathrm{cyc}(\sigma)} (1 - z^c)$, Molien's theorem gives
   $$H(I(G), z) = \frac{1}{|G|} \sum_{\sigma \in G} \prod_{c \in \mathrm{cyc}(\sigma)} \frac{1}{1 - z^c},$$
   and hence
   $$S_G(z) = \frac{1}{|G|} \sum_{\sigma \in G} \frac{\prod_{k=1}^m (1 - z^k)}{\prod_{c \in \mathrm{cyc}(\sigma)} (1 - z^c)}.$$
   (As an independent cross-check without Molien's theorem, `verify.py` also directly enumerates all $G$-orbits of monomials of degree $d$ for every $0 \le d \le e_t$ to obtain $\dim_{\mathbb{K}} I(G)_d$, multiplies the resulting truncated Hilbert series by $\prod_{k=1}^m (1 - z^k)$, and confirms identical coefficients $s_d$!)

4. **Negation of unimodality (except $d = 0$ and possibly $d = e_t$).** Conjecture 9.3 asserts that the sequence $(s_1, s_2, \dots, s_{e_t - 1})$ (and possibly also including $s_{e_t}$) is unimodal, i.e., there exists an index $r$ such that $s_1 \le \dots \le s_r \ge \dots \ge s_{e_t - 1}$. In particular, any triple of indices $1 \le a < b < c \le e_t - 1$ with $s_a > s_b < s_c$ unconditionally refutes Conjecture 9.3 (regardless of whether $d = e_t$ is excluded).

---

## 2. Four Explicit Counterexamples (All with HSOP $(e_1, \dots, e_m)$ or $(p_1, \dots, p_m)$)

All four sequences below are verified both by Molien's theorem and by direct $G$-orbit monomial counting in `verify.py`.

### Counterexample A (Smallest order & degree: $V_4 \le S_4$, transitive, regular, Gorenstein)
Let $G = V_4 = \{\mathrm{id},\ (12)(34),\ (13)(24),\ (14)(23)\} \le S_4$ ($m = 4$, $|G| = 4$, cycle-type counts: $1 \times (1^4)$, $3 \times (2^2)$). By Molien's theorem,
$$\begin{aligned}
S_{V_4}(z) &= \frac{1}{4}\left[\frac{(1-z)(1-z^2)(1-z^3)(1-z^4)}{(1-z)^4} + 3\,\frac{(1-z)(1-z^2)(1-z^3)(1-z^4)}{(1-z^2)^2}\right]\\
&= \frac{1}{4}\Big[(1+z)(1+z+z^2)(1+z+z^2+z^3) + 3(1-z)(1-z^3)(1+z^2)\Big]\\
&= \frac{1}{4}\Big[(1+3z+5z^2+6z^3+5z^4+3z^5+z^6) + (3-3z+3z^2-6z^3+3z^4-3z^5+3z^6)\Big]\\
&= 1 + 0z + 2z^2 + 0z^3 + 2z^4 + 0z^5 + z^6.
\end{aligned}$$
Here $t = 4!/4 = 6$, $e_t = 6$, and for $1 \le d \le 5$ the coefficient sequence is $(0, 2, 0, 2, 0)$, which violates unimodality at $(a, b, c) = (2, 3, 4)$:
$$s_2 = 2 > s_3 = 0 < s_4 = 2.$$
*(Even the restriction to even degrees wouldn't help the next three examples, which have no parity zeros.)*

### Counterexample B (Cyclic, transitive, regular, positive on $[2, 14]$: $C_6 \le S_6$)
Let $G = C_6 = \langle (1\,2\,3\,4\,5\,6) \rangle \le S_6$ ($m = 6$, $|G| = 6$, cycle-type counts: $1 \times (1^6)$, $1 \times (2^3)$, $2 \times (3^2)$, $2 \times (6)$). Then $t = 6!/6 = 120$, $e_t = 14$ ($\mu = 1$ since $\det(123456) = -1$ and $x_1 - x_2 + x_3 - x_4 + x_5 - x_6$ is a degree-$1$ anti-invariant), and
$$(s_0, \dots, s_{14}) = (1,\ 0,\ 2,\ 5,\ 8,\ 11,\ \mathbf{17,\ 16,\ 17},\ 15,\ 12,\ 7,\ 6,\ 2,\ 1).$$
At $(a, b, c) = (6, 7, 8) \subset [1, 13]$, we have
$$s_6 = 17 > s_7 = 16 < s_8 = 17.$$
Notice every coefficient $s_d$ for $2 \le d \le 14$ is strictly positive.

### Counterexample C (Strictly positive at ALL degrees $0 \le d \le 15$, Gorenstein: $C_3 \times C_3 \le S_6$)
Let $G = C_3 \times C_3 = \langle (1\,2\,3),\ (4\,5\,6) \rangle \le S_6$ ($m = 6$, $|G| = 9$, cycle-type counts: $1 \times (1^6)$, $4 \times (1^3, 3)$, $4 \times (3^2)$). Then $t = 6!/9 = 80$, $e_t = 15$ (every element is even, so $\mu = 0$ and $S_G(z)$ is palindromic), and
$$(s_0, \dots, s_{15}) = (1,\ 1,\ 2,\ 5,\ 5,\ 7,\ \mathbf{10,\ 9,\ 9,\ 10},\ 7,\ 5,\ 5,\ 2,\ 1,\ 1).$$
Every single coefficient $s_d \ge 1$ for all $0 \le d \le 15$ (zero internal zeros anywhere!), and at $(a, b, c) = (6, 7, 9) \subset [1, 14]$ we have
$$s_6 = 10 > s_7 = 9 < s_9 = 10.$$

### Counterexample D (The paper's own graph-invariant group $\mathcal{G}_4 = S_4 \le S_6$ acting on $E(K_4)$, Gorenstein!)
Let $G = \mathcal{G}_4 \cong S_4$ acting faithfully on the $m = \binom{4}{2} = 6$ edges of $K_4$ (literally the group of $\mathcal{I}_4 = \mathrm{Inv}_4$ in `main.tex` L316–323 and Proposition `\ref{prop.bounds_symmetric}` L769–783!), with the elementary symmetric polynomials $(e_1, \dots, e_6)$ (or power sums $(p_1, \dots, p_6)$) as system of parameters. The cycle-type counts of $\mathcal{G}_4$ on $E(K_4)$ are $1 \times (1^6)$, $6 \times (1^2, 2^2)$, $3 \times (1^2, 2^2)$ (i.e. $9 \times (1^2, 2^2)$ total from transpositions and double transpositions), $8 \times (3^2)$, and $6 \times (2, 4)$. Then $t = 6!/24 = 30$, $e_t = 15$ ($\mu_4 = 0$, Gorenstein/palindromic), and
$$(s_0, \dots, s_{15}) = (1,\ 0,\ 1,\ 2,\ 2,\ 2,\ \mathbf{4,\ 3,\ 3,\ 4},\ 2,\ 2,\ 2,\ 1,\ 0,\ 1).$$
At $(a, b, c) = (6, 7, 9) \subset [1, 14]$, we have
$$s_6 = 4 > s_7 = 3 < s_9 = 4.$$
*(In particular, Conjecture 9.3 fails even if restricted to the graph-invariant rings $\mathcal{I}_n$ with the standard symmetric system of parameters of Proposition `\ref{prop.bounds_symmetric}` and Figure `\ref{fig.secondaries}`(a)!)*

---

## 3. Conclusion

Every one of Counterexamples A–D unconditionally refutes **Conjecture 9.3** of `arXiv:0812.3082v1` (*ACM SIGSAM Bulletin* **34**(3):9–20, 2000). $\square$

---

## 4. Honest Non-Claims

- We do **not** refute Conjecture 4.1 (`conj.degrees_parameters`), Conjecture 4.2 (`conj.primaries`), Conjecture 5.2 ($\beta(\mathcal{I}_n) = \binom{n}{2} - 1$), or Conjecture 9.1 ($\mathrm{MGSGS}(\mathcal{I}_n, z)$ unimodality).
- We do **not** prove whether there exists *some* special system of parameters for every permutation group $G$ whose secondary series is unimodal (Conjecture 9.3 states the claim for an *arbitrary* system of parameters $(\theta_1, \dots, \theta_m)$ of $I(G)$).
- All four counterexamples assume characteristic $0$ (e.g. $\mathbb{Q}$ or $\mathbb{C}$), matching `main.tex` L720–721, L743–746, and L758–759.
