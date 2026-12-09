# Deterministic Polynomial-Time Superconstant Inapproximability of Coloring 2-Colorable 3-Uniform Hypergraphs Assuming $\mathrm{P} \neq \mathrm{NP}$

## 1. Main Theorem and Proof Overview

A *$3$-uniform hypergraph* $H = (V, E)$ consists of a finite vertex set $V$ and a collection $E \subseteq \binom{V}{3}$ of $3$-element hyperedges. A *proper $c$-coloring* of $H$ is a map $\kappa : V \to [c]$ such that no hyperedge $e \in E$ is monochromatic ($|\kappa(e)| \ge 2$ for every $e \in E$). The *chromatic number* $\chi(H)$ is the least integer $c \ge 1$ such that $H$ admits a proper $c$-coloring.

Dinur, Regev, and Smyth (*FOCS* 2002; *Combinatorica* 25(5):519–575, 2005) proved that for every *constant* $C \ge 3$, it is $\mathrm{NP}$-hard to properly $C$-color a $2$-colorable $3$-uniform hypergraph assuming $\mathrm{P} \neq \mathrm{NP}$, and obtained superconstant $O((\log \log N)^{1/3})$-coloring hardness only under the quasipolynomial assumption $\mathrm{NP} \not\subseteq \mathrm{DTIME}(2^{\mathrm{poly}(\log n)})$. Recently, Bhangale, Krishna Priya, and Rubin-Toles (`arXiv:2610.37869v1`, Oct 2026) improved the quasipolynomial-time bound to $O((\log N)^{1/8})$ (deterministic) and $O((\log N)^{1/4})$ (randomized), while explicitly recording that improving upon constant $C$-coloring hardness under $\mathrm{P} \neq \mathrm{NP}$ remained open (`Introduction.tex`, L49).

In this proof, we resolve this open problem by establishing deterministic polynomial-time superconstant $\omega(1)$ inapproximability assuming only $\mathrm{P} \neq \mathrm{NP}$.

> **Theorem 1.1 (Main Theorem).** *There exists an absolute constant $c_* > 0$ (explicitly $c_* = \frac{1}{10(4800 + 18 c_0)}$, where $c_0 \in \mathbb{N}$ is the absolute PCP exponent of Theorem 3.2) such that, setting*
> $$\chi(N) := \begin{cases} \max\!\left\{3,\; \left\lfloor c_* \cdot \dfrac{\log_2 \log_2 \log_2 N}{\log_2 \log_2 \log_2 \log_2 N} \right\rfloor\right\} & \text{if } N \ge 2^{16}, \\ 3 & \text{otherwise,} \end{cases}$$
> *the function $\chi(N)$ is monotone non-decreasing with $\chi(N) \ge 3$ for all $N \ge 1$ and $\chi(N) = \Theta\!\left(\frac{\log\log\log N}{\log\log\log\log N}\right) = \omega(1)$, and assuming $\mathrm{P} \neq \mathrm{NP}$, no deterministic polynomial-time algorithm can, given a $2$-colorable $3$-uniform hypergraph $H$ on $N$ vertices, output a proper $\chi(N)$-coloring of $H$.*
>
> *More precisely, there exist constants $C_{\mathrm{size}}, N_0 \in \mathbb{N}$ (determined by $c_0$) and a deterministic polynomial-time Karp reduction that maps any $3\text{-}\mathrm{SAT}$ formula $\varphi$ of size $n_0 \ge N_0$ to a $3$-uniform hypergraph $H$ on exactly $N = n_0^{C_{\mathrm{size}}}$ vertices such that:*
> 1. *(**Completeness**) If $\varphi \in 3\text{-}\mathrm{SAT}$, then $\chi(H) \le 2$.*
> 2. *(**Soundness**) If $\varphi \notin 3\text{-}\mathrm{SAT}$, then $\chi(H) > \chi_0(n_0) \ge \chi(N)$ (where $\chi_0(n_0) \in \mathbb{N}$ is computable from $n_0$ in $O(\log n_0)$ elementary bit operations).*

### Architectural Overview & Why Prior Approaches Stalled

Both Dinur–Regev–Smyth (2002/2005) and Bhangale–Krishna Priya–Rubin-Toles (2026) start from the parallel-repetition multilayered Label Cover of Dinur–Guruswami–Khot–Regev (*SICOMP* 2005), whose size is $n_0^{O(u\ell)}$—superpolynomial whenever the number of layers $\ell$ or repetition parameter $u$ is $\omega(1)$. Conversely, polynomial-size subconstant-error $2$-query PCPs (Moshkovitz–Raz, *J. ACM* 2010; Dinur–Harsha, *SICOMP* 2013) have alphabet size $|\Sigma| = \exp(\mathrm{poly}(1/\varepsilon))$, so $\log |\Sigma| \gg 1/\varepsilon$. Moreover, lifting a $2$-query PCP to an $\ell$-layered projection PCP via the stacked collision and radius-$(\ell - i)$ neighborhood projection-flipping construction of Karthik C. S. and Dor Minzer (`arXiv:2609.06775v1`, Sep 2026) enlarges the layer-$i$ alphabet to $n_i \le |\Sigma|^{2 D^{\ell - i}}$, where $D \ge 1/\varepsilon$ is the collision degree, so $\log n_i$ grows exponentially in $\ell \log(1/\varepsilon)$.

In both DRS02 and BKR26, the soundness decoding of a Kneser/Schrijver block of ground-set size $n_j$ invokes a forbidden-set measure bound whose disjoint-packing upper bound is $q = O(4^\chi \log n_j)$, forcing the outer Label Cover soundness to satisfy $\varepsilon \ll \chi^{-5} 4^{-\chi} (\log n_j)^{-1}$. Because $\log n_j \gg 1/\varepsilon$ in polynomial-size constructions, this creates an unbreakable circularity.

We break this circularity via two new combinatorial/topological mechanisms:

1. **Simplex–Borsuk–Ulam Chromatic Lower Bound (Theorem 2.1 & Corollary 2.4):** Instead of bounding the *measure* of a forbidden-set family avoiding $q$ disjoint sets $C_1, \dots, C_q \subseteq [n]$, we prove directly via Borsuk–Ulam and a regular simplex perturbation on $S^D$ that the Kneser subgraph induced by $\mathcal{U} = \{S \in \binom{[n]}{k} : \exists t \in [q],\; C_t \subseteq S\}$ has chromatic number at least $\min(n - 2k + 2,\; q - 1)$—**completely independent of $n$ and of the set sizes $|C_t| \le k$**. This replaces $q = O(4^\chi \log n_j)$ by the exact linear bound $q \le \chi$.
2. **Greedy Multi-Color Active-Set Packing on $\ell = \chi + 1$ Fortified Layers (Theorem 5.2):** Rather than decoding each PCP variable to a single color class of large measure (which incurs an unavoidable $\Theta(d/\sqrt{n})$ measure loss in $KG(n, k)$), we track each variable's full *active color set* $M(i, x) \subseteq [\chi]$ (colors containing a monochromatic Kneser edge). Combining a single-new-color pigeonhole argument over only $\ell = \chi + 1$ layers with a self-contained **padded lazy Margulis–Gabber–Galil degree reduction and left fortification** (Lemmas 3.3–3.6) and a greedy multi-color packing decoder forces every proper $\chi$-coloring of $H$ to yield a labeling of some layer pair $(i^*, j^*)$ with value at least
   $$\varepsilon^*(\chi) := \frac{1}{96 \chi^3 (\chi + 1)^3} = \Omega(\chi^{-6}),$$
   completely independent of all alphabet sizes $n_{i, x}$.

Because $\ell = \chi + 1$ and $\varepsilon^*(\chi) = \Omega(\chi^{-6})$ depend solely on $\chi$, we can choose $\varepsilon_0 = \Theta(\chi^{-6})$ *first*, apply Moshkovitz–Raz / Dinur–Harsha and our deterministic degree-reduction/fortification/layering pipeline, and obtain maximum alphabet size $n_{\max} \le 2^{2^{O(\chi \log \chi)}}$ and full Kneser block size $\le 2^{n_{\max}} \le 2^{2^{2^{O(\chi \log \chi)}}}$. Choosing $\chi = \Theta(\log\log\log n_0 / \log\log\log\log n_0)$ makes the entire block blowup $o(n_0^{1/2})$, keeping $|V(H)|$, $|E(H)|$, and the deterministic construction time strictly $\mathrm{poly}(n_0)$.

---

## 2. The Simplex–Borsuk–Ulam Chromatic Lower Bound

For integers $n > 2k \ge 2$, the *Kneser graph* $KG(n, k)$ has vertex set $\binom{[n]}{k}$ and an edge between $S_1, S_2 \in \binom{[n]}{k}$ iff $S_1 \cap S_2 = \emptyset$. For any $\mathcal{U} \subseteq \binom{[n]}{k}$, we denote by $KG(n, k)[\mathcal{U}]$ the induced subgraph of $KG(n, k)$ on vertex set $\mathcal{U}$.

### Lemma 2.2 (Regular Simplex Hemisphere Margin)
*For every integer $D \ge 1$, there exist $D + 2$ unit vectors $p_1, \dots, p_{D+2} \in S^D \subset \mathbb{R}^{D+1}$ such that every $v \in S^D$ satisfies*
$$\max_{t \in [D+2]} \langle p_t, v \rangle \ge \delta_D := \frac{D + 2}{2(D + 1)^2} > 0.$$

**Proof.** Identify $\mathbb{R}^{D+1}$ isometrically with the $(D+1)$-dimensional linear hyperplane
$$H := \left\{z \in \mathbb{R}^{D+2} : \sum_{r=1}^{D+2} z_r = 0\right\} \subset \mathbb{R}^{D+2}$$
equipped with the standard Euclidean inner product, so $S^D = \{v \in H : \|v\|_2 = 1\}$. Let $e_1, \dots, e_{D+2}$ be the standard orthonormal basis of $\mathbb{R}^{D+2}$ and $\mathbf{1} := \sum_{r=1}^{D+2} e_r$. For each $t \in [D+2]$, define
$$q_t := e_t - \frac{1}{D + 2}\mathbf{1} \in H, \qquad p_t := \sqrt{\frac{D + 2}{D + 1}}\, q_t \in H.$$
Direct computation gives
$$\|q_t\|_2^2 = \left(1 - \frac{1}{D + 2}\right)^2 + (D + 1)\left(\frac{1}{D + 2}\right)^2 = \frac{(D + 1)^2 + (D + 1)}{(D + 2)^2} = \frac{D + 1}{D + 2},$$
so $\|p_t\|_2 = 1$ (i.e., $p_t \in S^D$) for every $t \in [D+2]$, and $\sum_{t=1}^{D+2} p_t = \sqrt{\frac{D+2}{D+1}}(\mathbf{1} - \mathbf{1}) = 0$.

Now fix any unit vector $v = (v_1, \dots, v_{D+2}) \in S^D \subset H$. Because $\langle \mathbf{1}, v \rangle = 0$, we have $\langle q_t, v \rangle = \langle e_t, v \rangle = v_t$, so $\langle p_t, v \rangle = \sqrt{\frac{D+2}{D+1}}\, v_t$. Therefore:
1. $\sum_{t=1}^{D+2} \langle p_t, v \rangle = \langle 0, v \rangle = 0$.
2. $\sum_{t=1}^{D+2} \langle p_t, v \rangle^2 = \frac{D+2}{D+1} \sum_{t=1}^{D+2} v_t^2 = \frac{D+2}{D+1}\|v\|_2^2 = \frac{D+2}{D+1}$.
3. By Cauchy–Schwarz, $|\langle p_t, v \rangle| \le \|p_t\|_2 \|v\|_2 = 1$, hence $|\langle p_t, v \rangle| \ge \langle p_t, v \rangle^2$ for every $t \in [D+2]$.

Since $\sum_{t=1}^{D+2} \langle p_t, v \rangle = 0$, the sum of the positive terms equals the sum of the absolute values of the negative terms, and hence equals half the sum of all absolute values:
$$\sum_{t : \langle p_t, v \rangle > 0} \langle p_t, v \rangle = \frac{1}{2} \sum_{t=1}^{D+2} |\langle p_t, v \rangle| \ge \frac{1}{2} \sum_{t=1}^{D+2} \langle p_t, v \rangle^2 = \frac{D + 2}{2(D + 1)}.$$
Furthermore, because $\sum_{t=1}^{D+2} \langle p_t, v \rangle = 0$ while $\sum_{t=1}^{D+2} \langle p_t, v \rangle^2 > 0$, at least one term $\langle p_t, v \rangle$ is strictly negative. Thus the number of indices $t \in [D+2]$ with $\langle p_t, v \rangle > 0$ is at most $D + 1$. By averaging over these at most $D + 1$ positive terms,
$$\max_{t \in [D+2]} \langle p_t, v \rangle \ge \frac{1}{D + 1} \sum_{t : \langle p_t, v \rangle > 0} \langle p_t, v \rangle \ge \frac{D + 2}{2(D + 1)^2} = \delta_D. \qquad \square$$

### Lemma 2.3 (General-Position Sphere Placement Inside Open Balls)
*Let $n, D \ge 1$ be integers, let $\varepsilon \in (0, 1)$, and let $c : [n] \to S^D$ be any assignment of target centers on $S^D \subset \mathbb{R}^{D+1}$. Then there exist points $x_1, \dots, x_n \in S^D$ such that:*
1. *$\|x_a - c(a)\|_2 < \varepsilon$ for every $a \in [n]$, and*
2. *every subset of $\{x_1, \dots, x_n\}$ of size at most $D + 1$ is linearly independent in $\mathbb{R}^{D+1}$. In particular, $x_1, \dots, x_n$ are pairwise distinct, and every linear hyperplane $v^\perp$ ($v \in S^D$) contains at most $D$ of the points $x_1, \dots, x_n$.*

**Proof.** We choose $x_1, \dots, x_n \in S^D$ inductively so that after step $a$, every subset of $\{x_1, \dots, x_a\}$ of size at most $D + 1$ is linearly independent. For $a = 1$, set $x_1 := c(1) \neq 0$.

For $2 \le a \le n$, suppose $x_1, \dots, x_{a-1} \in S^D$ satisfy the inductive hypothesis. Let $\mathcal{W}$ be the finite collection of all linear subspaces of $\mathbb{R}^{D+1}$ spanned by non-empty subsets of $\{x_1, \dots, x_{a-1}\}$ of size at most $D$. Every $W \in \mathcal{W}$ has dimension at most $D < D + 1$, so we may pick a nonzero vector $w_W \in W^\perp \setminus \{0\}$. Define the homogeneous nonzero real polynomial
$$P(z) := \prod_{W \in \mathcal{W}} \langle w_W, z \rangle, \qquad z \in \mathbb{R}^{D+1}.$$
Consider the open set $U := \{z \in \mathbb{R}^{D+1} \setminus \{0\} : \|z/\|z\|_2 - c(a)\|_2 < \varepsilon\}$. Since $c(a) \in U$ and $z \mapsto z/\|z\|_2$ is continuous on $\mathbb{R}^{D+1} \setminus \{0\}$, $U$ is a non-empty open subset of $\mathbb{R}^{D+1}$ and therefore contains a Cartesian product of non-empty open intervals $I_1 \times \dots \times I_{D+1}$. A nonzero polynomial in $D + 1$ real variables cannot vanish identically on $I_1 \times \dots \times I_{D+1}$ (by induction on the number of variables, since a nonzero univariate polynomial has finitely many roots). Hence there exists $z^* \in U$ with $P(z^*) \neq 0$.

Set $x_a := z^* / \|z^*\|_2 \in S^D$. By definition of $U$, $\|x_a - c(a)\|_2 < \varepsilon$. By homogeneity, $P(x_a) = \|z^*\|_2^{-|\mathcal{W}|} P(z^*) \neq 0$, so $\langle w_W, x_a \rangle \neq 0$ and hence $x_a \notin W$ for every $W \in \mathcal{W}$. Consequently, $x_a$ does not lie in the linear span of any subset of $\{x_1, \dots, x_{a-1}\}$ of size at most $D$, so every subset of $\{x_1, \dots, x_a\}$ of size at most $D + 1$ is linearly independent.

Finally, if $v \in S^D$, then $\dim(v^\perp) = D$, so any subset of $\{x_1, \dots, x_n\} \cap v^\perp$ of size $D + 1$ would be linearly dependent—impossible. Thus $|\{a \in [n] : \langle x_a, v \rangle = 0\}| \le D$. $\square$

### Theorem 2.1 (Forbidden-Union Kneser Chromatic Bound)
*Let $n, k, d, D \ge 1$ be integers satisfying $n = 2k + d$ and $D \le d + 1$. Let $C_1, \dots, C_q \subseteq [n]$ be pairwise disjoint non-empty subsets with $|C_t| \le k$ for every $t \in [q]$, and define*
$$\mathcal{U} := \left\{S \in \binom{[n]}{k} : \exists t \in [q],\; C_t \subseteq S\right\}.$$
*If $q \ge D + 2$, then*
$$\chi\Big(KG(n, k)[\mathcal{U}]\Big) \ge D + 1.$$
*In particular, for every $q \ge 2$, $\chi\big(KG(n, k)[\mathcal{U}]\big) \ge \min(d + 2,\; q - 1)$.*

**Proof.** Discarding $C_{D+3}, \dots, C_q$ if $q > D + 2$ can only shrink $\mathcal{U}$ and thus cannot increase $\chi(KG(n, k)[\mathcal{U}])$; hence we assume $q = D + 2$. Let $p_1, \dots, p_{D+2} \in S^D \subset \mathbb{R}^{D+1}$ and $\delta_D = \frac{D+2}{2(D+1)^2} \in (0, 1)$ be given by Lemma 2.2. Because $C_1, \dots, C_{D+2}$ are pairwise disjoint subsets of $[n]$, we may define $c : [n] \to S^D$ by setting $c(a) := p_t$ for $a \in C_t$ ($t \in [D+2]$) and $c(a) := p_1$ for $a \in [n] \setminus \bigcup_{t=1}^{D+2} C_t$. Apply Lemma 2.3 with $\varepsilon := \delta_D / 2$ to obtain points $x_1, \dots, x_n \in S^D$ in linear general position with $\|x_a - c(a)\|_2 < \delta_D / 2$ for every $a \in [n]$.

For each $v \in S^D$, define the open-hemisphere index set
$$H_+(v) := \{a \in [n] : \langle x_a, v \rangle > 0\}.$$
By Lemma 2.2, there exists $t \in [D+2]$ with $\langle p_t, v \rangle \ge \delta_D$. Then for every $a \in C_t$, Cauchy–Schwarz gives
$$\langle x_a, v \rangle = \langle p_t, v \rangle + \langle x_a - p_t, v \rangle \ge \delta_D - \|x_a - p_t\|_2 \|v\|_2 > \delta_D - \frac{\delta_D}{2} = \frac{\delta_D}{2} > 0,$$
and therefore
$$(\star) \qquad \forall v \in S^D,\; \exists t \in [D+2] \text{ such that } C_t \subseteq H_+(v).$$

Suppose for the sake of contradiction that $KG(n, k)[\mathcal{U}]$ admits a proper $D$-coloring $\chi_0 : \mathcal{U} \to [D]$. Following Greene's (2002) open-cover formulation of Lovász's theorem, define for each $c \in [D]$ the set
$$U_c := \left\{v \in S^D : \exists S \in \mathcal{U} \text{ with } \chi_0(S) = c \text{ and } S \subseteq H_+(v)\right\}.$$
We verify three properties of $U_1, \dots, U_D$:
1. **Openness:** For each $S \in \mathcal{U}$, $\{v \in S^D : S \subseteq H_+(v)\} = \bigcap_{a \in S} \{v \in S^D : \langle x_a, v \rangle > 0\}$ is open in $S^D$; hence $U_c$, being a finite union of open sets, is open in $S^D$.
2. **Antipode-freeness:** No $U_c$ contains an antipodal pair $\{v, -v\}$. Indeed, if $v, -v \in U_c$, then there exist $S_1, S_2 \in \mathcal{U}$ with $\chi_0(S_1) = \chi_0(S_2) = c$, $S_1 \subseteq H_+(v)$, and $S_2 \subseteq H_+(-v)$. Since $H_+(v) \cap H_+(-v) = \emptyset$, we have $S_1 \cap S_2 = \emptyset$, so $\{S_1, S_2\}$ is an edge of $KG(n, k)[\mathcal{U}]$, contradicting that $\chi_0$ is a proper coloring.
3. **Non-empty closed complements:** By antipode-freeness, $U_c \neq S^D$, so $K_c := S^D \setminus U_c$ is a non-empty closed subset of $S^D$.

Define $f = (f_1, \dots, f_D) : S^D \to \mathbb{R}^D$ by $f_c(v) := \inf_{w \in K_c} \|v - w\|_2$. Each coordinate function $f_c$ is $1$-Lipschitz (hence continuous on $S^D$), and since $K_c$ is closed, $f_c(v) > 0$ if and only if $v \in U_c$. By the Borsuk–Ulam Theorem, there exists $v^* \in S^D$ such that $f(v^*) = f(-v^*)$.

If $f_c(v^*) = f_c(-v^*) > 0$ for some $c \in [D]$, then $v^*, -v^* \in U_c$, contradicting antipode-freeness. Hence $f_c(v^*) = f_c(-v^*) = 0$ for all $c \in [D]$, which means $v^*, -v^* \notin \bigcup_{c=1}^D U_c$.

We claim that $|H_+(v^*)| \le k - 1$. Indeed, suppose $|H_+(v^*)| \ge k$. By $(\star)$, there exists $t \in [D+2]$ such that $C_t \subseteq H_+(v^*)$. Since $|C_t| \le k \le |H_+(v^*)|$, we may choose any $(k - |C_t|)$-element subset $R \subseteq H_+(v^*) \setminus C_t$ and set $S := C_t \cup R$. Then $S \in \binom{[n]}{k}$, $C_t \subseteq S$ (so $S \in \mathcal{U}$), and $S \subseteq H_+(v^*)$, which implies $v^* \in U_{\chi_0(S)}$, contradicting $v^* \notin \bigcup_{c=1}^D U_c$. By the identical argument applied to $-v^*$, we also have $|H_+(-v^*)| \le k - 1$.

Now consider the equator index set $E(v^*) := \{a \in [n] : \langle x_a, v^* \rangle = 0\} = [n] \setminus (H_+(v^*) \cup H_+(-v^*))$. Since $H_+(v^*)$ and $H_+(-v^*)$ are disjoint,
$$|E(v^*)| = n - |H_+(v^*)| - |H_+(-v^*)| \ge n - 2(k - 1) = d + 2.$$
On the other hand, Lemma 2.3 guarantees $|E(v^*)| \le D$. Thus $d + 2 \le D \le d + 1$, a contradiction. Therefore $\chi(KG(n, k)[\mathcal{U}]) \ge D + 1$.

Finally, for any $q \ge 2$: if $q = 2$, $\chi \ge 1 = q - 1$ trivially since $\mathcal{U} \neq \emptyset$; if $q \ge 3$, applying the bound with $D := \min(d + 1, q - 2) \ge 1$ gives $\chi(KG(n, k)[\mathcal{U}]) \ge D + 1 = \min(d + 2, q - 1)$. $\blacksquare$

> **Remark (Lovász's Kneser Chromatic Number as a Special Case).** Taking $C_t := \{t\}$ for $t = 1, \dots, n$ when $k \ge 2$ gives $\mathcal{U} = \binom{[n]}{k}$ and $q = n = 2k + d \ge d + 4 > d + 3$; hence Theorem 2.1 immediately implies Lovász's theorem $\chi(KG(n, k)) \ge d + 2 = n - 2k + 2$ with zero additional citations.

### Corollary 2.4 (Multi-Family Forbidden-Union Kneser Chromatic Bound)
*Let $n, k, d, r, D \ge 1$ be integers with $n = 2k + d$ and $D \le d + 1$. Suppose that for each $b \in [r]$ we are given $D + 2$ non-empty subsets $A^{(b)}_1, \dots, A^{(b)}_{D+2} \subseteq [n]$ such that all $r(D + 2)$ sets $\{A^{(b)}_t : b \in [r],\; t \in [D+2]\}$ are pairwise disjoint and satisfy*
$$\sum_{b=1}^r \left|A^{(b)}_t\right| \le k \qquad \text{for every } t \in [D+2].$$
*Define*
$$\mathcal{U}^* := \left\{S \in \binom{[n]}{k} : \forall b \in [r],\; \exists t_b \in [D+2],\; A^{(b)}_{t_b} \subseteq S\right\}.$$
*Then $\chi\big(KG(n, k)[\mathcal{U}^*]\big) \ge D + 1$.*

**Proof.** For each $t \in [D+2]$, set $C_t := \bigcup_{b=1}^r A^{(b)}_t \subseteq [n]$. Because all $r(D+2)$ sets $A^{(b)}_t$ are pairwise disjoint, $C_1, \dots, C_{D+2}$ are pairwise disjoint, non-empty, and satisfy $|C_t| = \sum_{b=1}^r |A^{(b)}_t| \le k$. Every $S \in \binom{[n]}{k}$ containing some $C_t$ satisfies $A^{(b)}_t \subseteq C_t \subseteq S$ for every $b \in [r]$ and hence belongs to $\mathcal{U}^*$. Thus $\mathcal{U}_{\{C_1, \dots, C_{D+2}\}} \subseteq \mathcal{U}^*$, so Theorem 2.1 gives
$$\chi\Big(KG(n, k)[\mathcal{U}^*]\Big) \ge \chi\Big(KG(n, k)[\mathcal{U}_{\{C_1, \dots, C_{D+2}\}}]\Big) \ge D + 1. \qquad \square$$

---

## 3. Subconstant-Error 2-Query Label Cover and Self-Contained Bounded-Degree Fortification

### Definition 3.1 (Projection Label Cover)
A *Projection Label Cover instance* (allowing vertex-dependent alphabets) is a tuple
$$I = \big((L \cup R, E),\; \{\Sigma_L(u)\}_{u \in L},\; \{\Sigma_R(v)\}_{v \in R},\; \{\phi_e\}_{e \in E}\big),$$
where $(L \cup R, E)$ is a finite bipartite multigraph with no isolated vertices, $\Sigma_L(u)$ ($u \in L$) and $\Sigma_R(v)$ ($v \in R$) are finite non-empty alphabets, and each edge $e = (u, v) \in E$ carries a projection map $\phi_e : \Sigma_L(u) \to \Sigma_R(v)$. An assignment $(A_L, A_R)$ chooses $A_L(u) \in \Sigma_L(u)$ for $u \in L$ and $A_R(v) \in \Sigma_R(v)$ for $v \in R$. Its *value* is
$$\mathrm{val}_I(A_L, A_R) := \frac{\big|\{e = (u, v) \in E : \phi_e(A_L(u)) = A_R(v)\}\big|}{|E|},$$
and $\mathrm{val}(I) := \max_{A_L, A_R} \mathrm{val}_I(A_L, A_R)$.

### Theorem 3.2 (Subconstant-Error 2-Query PCP — Moshkovitz–Raz 2010; Dinur–Harsha 2013)
*There exists an absolute integer constant $c_0 \in \mathbb{N}$ ($c_0 \ge 1$, obtained by taking the ceiling of any real PCP exponent) and a deterministic algorithm that, on input a $3\text{-}\mathrm{SAT}$ formula $\varphi$ of size $n_0$ (for all sufficiently large $n_0$) and a rational parameter $\varepsilon_0 \in [(\log_2 n_0)^{-1},\; 1/2]$, runs in time $\mathrm{poly}(n_0, 1/\varepsilon_0) \cdot 2^{(1/\varepsilon_0)^{c_0}}$ and outputs an unweighted Projection Label Cover instance $\Psi_0 = ((L_0 \cup R_0, E_0), \Sigma_{L_0}, \Sigma_{R_0}, \{\phi_e\}_{e \in E_0})$ with uniform alphabets and no isolated vertices such that:*
1. $|L_0|, |R_0|, |E_0| \le n_0^{c_0} (1/\varepsilon_0)^{c_0}$,
2. $|\Sigma_{L_0}|, |\Sigma_{R_0}| \le 2^{(1/\varepsilon_0)^{c_0}}$,
3. *(**Completeness**) If $\varphi \in 3\text{-}\mathrm{SAT}$, then $\mathrm{val}(\Psi_0) = 1$,*
4. *(**Soundness**) If $\varphi \notin 3\text{-}\mathrm{SAT}$, then $\mathrm{val}(\Psi_0) \le \varepsilon_0$.*

*(See D. Moshkovitz and R. Raz, "Two-Query PCP with Subconstant Error," J. ACM 57(5), Art. 29, 2010; and I. Dinur and P. Harsha, "Composition of Low-Error 2-Query PCPs Using Decodable PCPs," SIAM J. Comput. 42(6):2452–2486, 2013, Theorem 1.3 and §6. Any isolated vertices can be discarded in linear time without affecting $\mathrm{val}(\Psi_0)$.)*

We now give a **completely self-contained** deterministic pipeline converting $\Psi_0$ into a bounded-degree, left-fortified Projection Label Cover $I_4$, using only the classical explicit Margulis–Gabber–Galil expander on perfect squares.

### Lemma 3.3 (Explicit Lazy Margulis–Gabber–Galil Expanders & Square Padding)
1. *For every integer $m \ge 1$, let $G_m$ be the $8$-regular undirected multigraph on vertex set $\mathbb{Z}_m^2$ ($m^2$ vertices) where each vertex $(x, y) \in \mathbb{Z}_m^2$ is connected to the $8$ neighbors (modulo $m$):*
   $$(x + 2y,\, y),\quad (x - 2y,\, y),\quad (x + 2y + 1,\, y),\quad (x - 2y - 1,\, y),$$
   $$(x,\, y + 2x),\quad (x,\, y - 2x),\quad (x,\, y + 2x + 1),\quad (x,\, y - 2x - 1).$$
   *By Gabber–Galil (JCSS 1981; see Hoory–Linial–Wigderson, Bull. AMS 2006, Theorem 8.2), the adjacency matrix $A_{G_m}$ is real symmetric with largest eigenvalue $8$ and, for $m \ge 2$, second-largest eigenvalue $\lambda_2(A_{G_m}) \le 5\sqrt{2}$.*
2. *Let $H_m^{(1)}$ be the $16$-regular lazy multigraph obtained from $G_m$ by adding $8$ self-loops to every vertex, with normalized adjacency matrix $W_m^{(1)} := \frac{1}{2} I + \frac{1}{16} A_{G_m}$. Then $W_m^{(1)}$ is real symmetric, all its eigenvalues lie in $[0, 1]$, and (for $m \ge 2$) every nontrivial eigenvalue $\mu_i(W_m^{(1)})$ ($i \ge 2$) satisfies*
   $$0 \le \mu_i\big(W_m^{(1)}\big) \le \frac{1 + 5\sqrt{2}/8}{2} < \frac{19}{20}.$$
3. *For any $\eta \in (0, 1/2]$, set $t := \lceil 20 \ln(1/\eta) \rceil \ge 1$ and let $H_m^{(t)}$ be the $t$-th walk power of $H_m^{(1)}$ (with normalized adjacency matrix $(W_m^{(1)})^t$). Then $H_m^{(t)}$ is an explicit $d$-regular undirected multigraph on $m^2$ vertices, constructible deterministically in time $\mathrm{poly}(m^2, d)$, with degree*
   $$d = 16^t \le 16 \cdot \eta^{-56}$$
   *and two-sided second largest singular value $\lambda(H_m^{(t)}) := \max_{i \ge 2} |\mu_i((W_m^{(1)})^t)| \le (19/20)^t \le \eta$ (for $m = 1$, there are no nontrivial eigenvalues, so $\lambda(H_1^{(t)}) = 0 \le \eta$).*
4. *(**Square Padding**) For every integer $D \ge 1$, setting $m := \lceil \sqrt{D} \rceil$ and $M := m^2$, we have $D \le M \le 3 D$. Under the wrap map $\tau : [M] \to [D]$ given by $\tau(j) := ((j - 1) \bmod D) + 1$, every $r \in [D]$ has multiplicity $|\tau^{-1}(r)| \in \{1, 2, 3\}$.*

**Proof.** (1) Note that $(x, y) \mapsto (x + 2y + 1, y)$ has exact inverse $(x, y) \mapsto (x - 2y - 1, y)$ on $\mathbb{Z}_m^2$, and likewise for the other three pairs, so $G_m$ is indeed an $8$-regular undirected multigraph.
(2) Because $A_{G_m}$ is the adjacency matrix of an $8$-regular undirected multigraph, its eigenvalues lie in $[-8, 8]$, so the eigenvalues of $W_m^{(1)} = \frac{1}{2}I + \frac{1}{16} A_{G_m}$ lie in $[0, 1]$. Since $(5\sqrt{2})^2 = 50 < 51.84 = (7.2)^2$, we have $5\sqrt{2}/8 < 9/10$, hence $\frac{1 + 5\sqrt{2}/8}{2} < \frac{1 + 9/10}{2} = \frac{19}{20}$.
(3) Since $1 - x \le e^{-x}$ for all $x \in \mathbb{R}$, we have $(19/20)^t \le e^{-t/20} \le \eta$. Moreover, $t < 20 \ln(1/\eta) + 1$, so $d = 16^t < 16 \cdot e^{20 \ln(16) \ln(1/\eta)} = 16 \cdot \eta^{-80 \ln 2} < 16 \cdot \eta^{-56}$ because $80 \ln 2 < 56$ (equivalently $2^{80} < e^{56}$).
(4) Direct check for $D \in \{1, 2, 3\}$ gives $M \in \{1, 4, 4\} \le 3D$. For $D \ge 4$, $m < \sqrt{D} + 1 \le \frac{3}{2}\sqrt{D}$, hence $M = m^2 < \frac{9}{4} D < 3D$. Since $D \le M \le 3D$, each residue modulo $D$ appears either $\lfloor M/D \rfloor \ge 1$ or $\lceil M/D \rceil \le 3$ times in $[M]$. $\square$

### Lemma 3.4 (Padded Right-Degree Reduction)
*Let $I = ((U \cup V, E), \{\Sigma_U(u)\}, \{\Sigma_V(v)\}, \{\phi_e\})$ be a Projection Label Cover instance with no isolated vertices, and let $\eta \in (0, 1/2]$. Set $t := \lceil 20 \ln(1/\eta) \rceil$ and $d := 16^t \le 16 \eta^{-56}$. Construct $I' = ((U \cup V', E'), \{\Sigma_U(u)\}, \{\Sigma_{V'}(v, i)\}, \{\phi'_{e'}\})$ as follows:*
- *For each $v \in V$ of degree $D_v := \deg_I(v) \ge 1$, list its incident edges in $I$ as $e_{v, 1}, \dots, e_{v, D_v}$ (with left endpoints $u_{v, 1}, \dots, u_{v, D_v}$). Let $m_v := \lceil \sqrt{D_v} \rceil$, $M_v := m_v^2 \in [D_v, 3 D_v]$, and $\tau_v(j) := ((j - 1) \bmod D_v) + 1$ for $j \in [M_v]$. Write $\tilde{e}_{v, j} := e_{v, \tau_v(j)}$ and $\tilde{u}_{v, j} := u_{v, \tau_v(j)}$.*
- *Create cloud vertices $\{(v, i) : i \in [M_v]\}$ in $V'$, each with alphabet $\Sigma_{V'}(v, i) := \Sigma_V(v)$.*
- *Let $H_v := H_{m_v}^{(t)}$ be the $d$-regular expander of Lemma 3.3 on vertex set $[M_v]$ (identifying $\mathbb{Z}_{m_v}^2$ with $[M_v]$).*
- *For each $i \in [M_v]$ and each $k \in [d]$, letting $j = \Gamma_{H_v}(i, k)$ be the $k$-th neighbor of $i$ in $H_v$, add the edge $e' = (\tilde{u}_{v, j}, (v, i))$ to $E'$ with projection $\phi'_{e'} := \phi_{\tilde{e}_{v, j}}$.*

*Then $I'$ is constructible deterministically in time $\mathrm{poly}(|U|, |V|, |E|, d, \max |\Sigma_U|, \max |\Sigma_V|)$ and satisfies:*
1. *(**Size & Degrees**) $|V'| = \sum_{v \in V} M_v \in [|E|, 3|E|]$ and $|E'| = d|V'| \in [d|E|, 3d|E|]$. Every right vertex $(v, i) \in V'$ has exact degree $d$, and every left vertex $u \in U$ satisfies $d \cdot \deg_I(u) \le \deg_{I'}(u) \le 3d \cdot \deg_I(u)$.*
2. *(**Completeness**) If $\mathrm{val}(I) = 1$, then $\mathrm{val}(I') = 1$.*
3. *(**Soundness**) $\mathrm{val}(I') \le 9 \cdot \mathrm{val}(I) + \eta$.*

**Proof.** (1) Every $(v, i) \in V'$ has $d$ incident edges by construction. For each $u \in U$ and each edge $e = (u, v) \in E$, $e$ appears $m(e) \in \{1, 2, 3\}$ times among $\{\tilde{e}_{v, j} : j \in [M_v]\}$, and because $H_v$ is undirected and $d$-regular, each $j \in [M_v]$ appears as $\Gamma_{H_v}(i, k)$ for exactly $d$ pairs $(i, k) \in [M_v] \times [d]$. Thus each edge $e = (u, v) \in E$ produces $m(e) \cdot d \in \{d, 2d, 3d\}$ edges incident to $u$ in $I'$, proving $d \cdot \deg_I(u) \le \deg_{I'}(u) \le 3d \cdot \deg_I(u)$ and $|E'| = d\sum_v M_v \in [d|E|, 3d|E|]$.

(2) If $(A_U, A_V)$ satisfies every edge of $I$, then setting $A'_{V'}(v, i) := A_V(v)$ satisfies every edge of $I'$.

(3) Fix any assignment $(A_U, A'_{V'})$ to $I'$, and fix $v \in V$. For each $\sigma \in \Sigma_V(v)$, define
$$\tilde{S}_{v, \sigma} := \left\{j \in [M_v] : \phi_{\tilde{e}_{v, j}}\big(A_U(\tilde{u}_{v, j})\big) = \sigma\right\}, \qquad T_{v, \sigma} := \left\{i \in [M_v] : A'_{V'}(v, i) = \sigma\right\},$$
with densities $\tilde{\alpha}_{v, \sigma} := |\tilde{S}_{v, \sigma}| / M_v$ and $\beta_{v, \sigma} := |T_{v, \sigma}| / M_v$. Note $\sum_{\sigma} \tilde{\alpha}_{v, \sigma} = \sum_{\sigma} \beta_{v, \sigma} = 1$.

Let $W_v$ be the normalized adjacency matrix of $H_v$. For any two subsets $S, T \subseteq [M_v]$ of densities $\tilde{\alpha}, \beta$, decompose $\mathbf{1}_S = \tilde{\alpha}\mathbf{1} + f$ and $\mathbf{1}_T = \beta\mathbf{1} + g$ where $f, g \perp \mathbf{1}$, $\|f\|_2^2 = M_v \tilde{\alpha}(1 - \tilde{\alpha}) \le M_v \tilde{\alpha}$, and $\|g\|_2^2 \le M_v \beta$. Since $W_v \mathbf{1} = \mathbf{1}$, $W_v^T = W_v$, and $\lambda(H_v) \le \eta$,
$$\frac{1}{M_v}\langle \mathbf{1}_T, W_v \mathbf{1}_S \rangle = \tilde{\alpha}\beta + \frac{1}{M_v}\langle g, W_v f \rangle \le \tilde{\alpha}\beta + \frac{\eta}{M_v}\|g\|_2\|f\|_2 \le \tilde{\alpha}\beta + \eta\sqrt{\tilde{\alpha}\beta}.$$
An edge $(\tilde{u}_{v, j}, (v, i))$ arising from $j = \Gamma_{H_v}(i, k)$ is satisfied iff there exists $\sigma \in \Sigma_V(v)$ with $i \in T_{v, \sigma}$ and $j \in \tilde{S}_{v, \sigma}$. Summing over all $\sigma \in \Sigma_V(v)$ and applying Cauchy–Schwarz ($\sum_\sigma \sqrt{\tilde{\alpha}_{v, \sigma}\beta_{v, \sigma}} \le \sqrt{\sum_\sigma \tilde{\alpha}_{v, \sigma}}\sqrt{\sum_\sigma \beta_{v, \sigma}} = 1$), the fraction of edges incident to the cloud of $v$ satisfied by $(A_U, A'_{V'})$ is
$$\frac{\#\{\text{sat. edges in cloud } v\}}{d M_v} = \sum_{\sigma \in \Sigma_V(v)} \frac{1}{M_v}\langle \mathbf{1}_{T_{v, \sigma}}, W_v \mathbf{1}_{\tilde{S}_{v, \sigma}} \rangle \le \sum_{\sigma \in \Sigma_V(v)} \tilde{\alpha}_{v, \sigma} \beta_{v, \sigma} + \eta.$$
Now let $\alpha_{v, \sigma} := |\{r \in [D_v] : \phi_{e_{v, r}}(A_U(u_{v, r})) = \sigma\}| / D_v$. Because every $r \in [D_v]$ has at most $3$ preimages under $\tau_v$ and $M_v \ge D_v$, we have $\tilde{\alpha}_{v, \sigma} \le \frac{3 D_v \alpha_{v, \sigma}}{M_v} \le 3\alpha_{v, \sigma}$. Define a randomized assignment $A_V$ to $I$ by sampling, independently for each $v \in V$, a uniformly random index $i_v \in [M_v]$ and setting $A_V(v) := A'_{V'}(v, i_v)$. Then the expected fraction of edges incident to $v$ in $I$ satisfied by $(A_U, A_V)$ is $\sum_\sigma \alpha_{v, \sigma} \beta_{v, \sigma}$. Since $\sum_{w \in V} M_w \ge \sum_{w \in V} D_w = |E|$ and $M_v \le 3 D_v$, averaging over all clouds yields
$$\mathrm{val}_{I'}(A_U, A'_{V'}) = \sum_{v \in V} \frac{M_v}{\sum_{w \in V} M_w} \cdot \frac{\#\{\text{sat. edges in cloud } v\}}{d M_v} \le \sum_{v \in V} \frac{M_v}{\sum_{w \in V} M_w}\left(3\sum_\sigma \alpha_{v, \sigma}\beta_{v, \sigma} + \eta\right)$$
$$\le 9 \sum_{v \in V} \frac{D_v}{|E|} \sum_\sigma \alpha_{v, \sigma}\beta_{v, \sigma} + \eta = 9\,\mathbb{E}_{A_V}\big[\mathrm{val}_I(A_U, A_V)\big] + \eta \le 9\cdot \mathrm{val}(I) + \eta. \qquad \square$$

### Lemma 3.5 (Side Flipping)
*Let $I_1 = ((U_1 \cup V_1, E_1), \{\Sigma_{U_1}(u)\}, \{\Sigma_{V_1}(v)\}, \{\phi_e\})$ be a Projection Label Cover instance in which every right vertex $v \in V_1$ has exact degree $d_1 \ge 1$. For each $v \in V_1$, order its $d_1$ incident edges in $I_1$ as $e_1 = (u_1, v), \dots, e_{d_1} = (u_{d_1}, v)$, and define its set of locally consistent tuples*
$$\Sigma_{U_2}(v) := \left\{(\sigma_1, \dots, \sigma_{d_1}) \in \prod_{k=1}^{d_1} \Sigma_{U_1}(u_k) : \exists \tau \in \Sigma_{V_1}(v),\; \forall k \in [d_1],\; \phi_{e_k}(\sigma_k) = \tau\right\}.$$
*Then:*
1. *If $\Sigma_{U_2}(v) = \emptyset$ for some $v \in V_1$, then $\mathrm{val}(I_1) < 1$ (this condition is detectable deterministically in time $\mathrm{poly}(|V_1|, \max |\Sigma_{V_1}|, (\max |\Sigma_{U_1}|)^{d_1})$).*
2. *Otherwise, define $I_2 = ((U_2 \cup V_2, E_2), \{\Sigma_{U_2}(v)\}, \{\Sigma_{V_2}(u)\}, \{\psi_{e'}\})$ with $U_2 := V_1$, $V_2 := U_1$, $\Sigma_{V_2}(u) := \Sigma_{U_1}(u)$, and for each $v \in U_2$ and $k \in [d_1]$, an edge $e'_k = (v, u_k)$ with projection $\psi_{e'_k}(\sigma_1, \dots, \sigma_{d_1}) := \sigma_k$. Then every left vertex $v \in U_2$ has exact degree $d_1$, $|E_2| = |E_1|$, $|\Sigma_{U_2}(v)| \le (\max_u |\Sigma_{U_1}(u)|)^{d_1}$, $\mathrm{val}(I_1) = 1 \implies \mathrm{val}(I_2) = 1$, and $\mathrm{val}(I_2) \le \mathrm{val}(I_1)$.*

**Proof.** If $(A_{U_1}, A_{V_1})$ satisfies all edges of $I_1$, then for every $v \in V_1$, the tuple $(A_{U_1}(u_1), \dots, A_{U_1}(u_{d_1}))$ is consistent with $\tau = A_{V_1}(v)$, so $\Sigma_{U_2}(v) \neq \emptyset$ and setting $A_{U_2}(v) := (A_{U_1}(u_1), \dots, A_{U_1}(u_{d_1}))$ and $A_{V_2}(u) := A_{U_1}(u)$ satisfies all edges of $I_2$.

For soundness, let $(A_{U_2}, A_{V_2})$ be any assignment to $I_2$. Define $(B_{U_1}, B_{V_1})$ for $I_1$ by $B_{U_1}(u) := A_{V_2}(u)$ for $u \in U_1 = V_2$, and for each $v \in V_1 = U_2$, writing $A_{U_2}(v) = (\sigma_1, \dots, \sigma_{d_1}) \in \Sigma_{U_2}(v)$, choose any witness $\tau_v \in \Sigma_{V_1}(v)$ satisfying $\phi_{e_k}(\sigma_k) = \tau_v$ for all $k \in [d_1]$ and set $B_{V_1}(v) := \tau_v$. Whenever an edge $e'_k = (v, u_k) \in E_2$ is satisfied by $(A_{U_2}, A_{V_2})$, we have $\sigma_k = \psi_{e'_k}(A_{U_2}(v)) = A_{V_2}(u_k) = B_{U_1}(u_k)$, whence $\phi_{e_k}(B_{U_1}(u_k)) = \phi_{e_k}(\sigma_k) = \tau_v = B_{V_1}(v)$, so $e_k$ is satisfied in $I_1$. Since $|E_2| = |E_1|$, $\mathrm{val}_{I_2}(A_{U_2}, A_{V_2}) \le \mathrm{val}_{I_1}(B_{U_1}, B_{V_1}) \le \mathrm{val}(I_1)$. $\square$

### Lemma 3.6 (Padded Left Expander Fortification and Collision Mixing)
*Let $I_3 = ((L_3 \cup R_3, E_3), \{\Sigma_{L_3}(u)\}, \{\Sigma_{R_3}(v)\}, \{\phi_e\})$ be a Projection Label Cover instance with no isolated vertices in which every left vertex $u \in L_3$ satisfies $d_{\min} \le \deg_{I_3}(u) \le 3 d_{\min}$ and every right vertex $v \in R_3$ has exact degree $d_1 \ge 1$. Let $\lambda_H \in (0, 1/2]$, set $t_H := \lceil 20 \ln(1/\lambda_H) \rceil$, $d_H := 16^{t_H} \le 16 \lambda_H^{-56}$, $m := \lceil \sqrt{|L_3|} \rceil$, and $M := m^2 \in [|L_3|, 3|L_3|]$.*

*Identify $L_3$ with $[|L_3|]$ and define the wrap map $u : [M] \to L_3$ by $u(k) := ((k - 1) \bmod |L_3|) + 1$, so every $u \in L_3$ has multiplicity $m(u) := |u^{-1}(u)| \in \{1, 2, 3\}$. Let $H := H_m^{(t_H)}$ be the $d_H$-regular expander of Lemma 3.3 on $[M]$, with $\lambda(H) \le \lambda_H$ and neighbors $k_1(x), \dots, k_{d_H}(x) \in [M]$ for each $x \in [M]$. Construct $I_4 = ((V_H \cup R_3, E_4), \{\Sigma_{V_H}(x)\}, \{\Sigma_{R_3}(v)\}, \{\psi_{\hat{e}}\})$ with:*
- *$V_H := [M]$ and $\Sigma_{V_H}(x) := \prod_{a=1}^{d_H} \Sigma_{L_3}(u(k_a(x)))$ for each $x \in V_H$;*
- *$E_4 := \big\{(x, a, e) : x \in [M],\; a \in [d_H],\; e = (u(k_a(x)), v) \in E_3\big\}$, where edge $\hat{e} = (x, a, e)$ connects $x \in V_H$ to $v \in R_3$ with projection $\psi_{\hat{e}}(\sigma_1, \dots, \sigma_{d_H}) := \phi_e(\sigma_a)$.*

*Then:*
1. *(**Degrees & Stationary Weights**) Every $x \in V_H$ satisfies $d_H d_{\min} \le \deg_{I_4}(x) \le 3 d_H d_{\min}$, and every $v \in R_3$ satisfies $d_1 d_H \le \deg_{I_4}(v) \le 3 d_1 d_H$. Consequently, $|E_4| \in [d_H |E_3|, 3 d_H |E_3|]$, $|\Sigma_{V_H}(x)| \le (\max_u |\Sigma_{L_3}(u)|)^{d_H}$, and the degree-weighted distribution $\pi_{V_H}(x) := \deg_{I_4}(x)/|E_4|$ satisfies*
   $$\frac{1}{3 M} \le \pi_{V_H}(x) \le \frac{3}{M} \qquad \text{for every } x \in V_H.$$
2. *(**Completeness**) If $\mathrm{val}(I_3) = 1$, then $\mathrm{val}(I_4) = 1$.*
3. *(**Soundness**) $\mathrm{val}(I_4) \le 3 \cdot \mathrm{val}(I_3)$.*
4. *(**Collision Expander Mixing Bound**) Let $E_{\mathrm{coll}}$ be the collision distribution on $V_H \times V_H$ defined by sampling $v \in R_3$ with probability $\pi_{R_3}(v) := \deg_{I_4}(v)/|E_4|$, independently sampling two edges $\hat{e}_1 = (x, v)$ and $\hat{e}_2 = (y, v)$ uniformly among the edges incident to $v$ in $I_4$, and outputting $(x, y)$. Then the marginal of both $x$ and $y$ under $E_{\mathrm{coll}}$ is $\pi_{V_H}$, and for every pair of subsets $S, T \subseteq V_H$, writing $\mu(S) := |S|/M$ and $\pi_{V_H}(T) := \sum_{y \in T} \pi_{V_H}(y)$,*
   $$\Pr_{(x, y) \sim E_{\mathrm{coll}}}[x \in S \wedge y \in T] \ge \mu(S)\,\pi_{V_H}(T) - \sqrt{3}\,\lambda_H\,\sqrt{\mu(S)\,\pi_{V_H}(T)}.$$

**Proof.** (1) For any $x \in [M]$, $\deg_{I_4}(x) = \sum_{a=1}^{d_H} \deg_{I_3}(u(k_a(x))) \in [d_H d_{\min}, 3 d_H d_{\min}]$, whence $|E_4| = \sum_{x \in [M]} \deg_{I_4}(x) \in [M d_H d_{\min}, 3 M d_H d_{\min}]$ and $\frac{1}{3M} \le \frac{\deg_{I_4}(x)}{|E_4|} \le \frac{3}{M}$. For each $e = (u, v) \in E_3$, there are $m(u) \in \{1, 2, 3\}$ indices $k \in [M]$ with $u(k) = u$, and because $H$ is undirected and $d_H$-regular, each $k \in [M]$ has exactly $d_H$ pairs $(x, a)$ with $k_a(x) = k$. Hence each $e = (u, v) \in E_3$ appears exactly $m(u) d_H \in \{d_H, 2d_H, 3d_H\}$ times in $E_4$, giving $|E_4| \in [d_H |E_3|, 3 d_H |E_3|]$ and $\deg_{I_4}(v) = \sum_{e=(u,v) \in E_3} m(u) d_H \in [d_1 d_H, 3 d_1 d_H]$.

(2) If $(A_L, A_R)$ satisfies $I_3$, setting $A_{V_H}(x) := (A_L(u(k_1(x))), \dots, A_L(u(k_{d_H}(x))))$ satisfies every edge of $I_4$.

(3) Fix any assignment $(B_{V_H}, B_R)$ to $I_4$. Define a randomized assignment $A_L$ to $L_3$ by choosing, independently for each $u \in L_3$, a uniformly random $k \in u^{-1}(u)$ and a uniformly random pair $(x, a)$ with $k_a(x) = k$, and setting $A_L(u) := B_{V_H}(x)_a$. For each $e = (u, v) \in E_3$, $(k, x, a)$ is uniformly distributed over all $m(u) d_H$ edges $(x, a, e) \in E_4$ corresponding to $e$, so the number of those edges satisfied by $(B_{V_H}, B_R)$ equals $m(u) d_H \cdot \Pr[\phi_e(A_L(u)) = B_R(v)]$. Summing over $e \in E_3$ and using $m(u) \le 3$ and $|E_4| \ge d_H |E_3|$ gives
$$\mathrm{val}_{I_4}(B_{V_H}, B_R) = \frac{1}{|E_4|} \sum_{e = (u, v) \in E_3} m(u) d_H \Pr[\phi_e(A_L(u)) = B_R(v)] \le \frac{3 d_H |E_3|}{d_H |E_3|} \mathbb{E}_{A_L}\big[\mathrm{val}_{I_3}(A_L, B_R)\big] \le 3 \cdot \mathrm{val}(I_3).$$

(4) For any $x \in V_H$, $\Pr_{(x, y) \sim E_{\mathrm{coll}}}[x] = \sum_{v \in R_3} \frac{\deg_{I_4}(v)}{|E_4|} \cdot \frac{\#\{\hat{e}=(x,v) \in E_4\}}{\deg_{I_4}(v)} = \frac{\deg_{I_4}(x)}{|E_4|} = \pi_{V_H}(x)$, and identically for $y$. Define the averaging operator $P : \mathbb{R}^{V_H} \to \mathbb{R}^{R_3}$ by
$$(P h)(v) := \frac{1}{\deg_{I_4}(v)} \sum_{\hat{e} = (x, v) \in E_4} h(x) \qquad (v \in R_3).$$
Equip $\mathbb{R}^{V_H}$ with the inner product $\langle h_1, h_2 \rangle_{\pi_{V_H}} := \sum_x \pi_{V_H}(x) h_1(x) h_2(x)$ and $\mathbb{R}^{R_3}$ with $\langle g_1, g_2 \rangle_{\pi_{R_3}} := \sum_v \pi_{R_3}(v) g_1(v) g_2(v)$. Notice:
- $\Pr_{(x, y) \sim E_{\mathrm{coll}}}[x \in S \wedge y \in T] = \sum_{v \in R_3} \pi_{R_3}(v) (P \mathbf{1}_S)(v) (P \mathbf{1}_T)(v) = \langle P \mathbf{1}_T, P \mathbf{1}_S \rangle_{\pi_{R_3}}$.
- $P \mathbf{1} = \mathbf{1}$ and $\langle P \mathbf{1}_T, \mathbf{1} \rangle_{\pi_{R_3}} = \sum_v \frac{\deg_{I_4}(v)}{|E_4|} \frac{\#\{\hat{e}=(y,v) : y \in T\}}{\deg_{I_4}(v)} = \pi_{V_H}(T)$.
- By Jensen's inequality on the average $(P \mathbf{1}_T)(v)$, $\|P \mathbf{1}_T\|_{\pi_{R_3}}^2 \le \sum_v \pi_{R_3}(v) (P(\mathbf{1}_T^2))(v) = \pi_{V_H}(T)$.

Now write $\alpha := \mu(S) = |S|/M$ and decompose $\mathbf{1}_S = \alpha \mathbf{1} + f$, so $\sum_{x \in [M]} f(x) = 0$ and $\frac{1}{M}\sum_{x \in [M]} f(x)^2 = \alpha(1 - \alpha) \le \alpha$. For any $v \in R_3$, letting $N_v := \sum_{e=(u,v) \in E_3} m(u) = \deg_{I_4}(v) / d_H$ and letting $W_H$ be the normalized adjacency matrix of $H$:
$$(P f)(v) = \frac{1}{d_H N_v} \sum_{e = (u, v) \in E_3} \sum_{k : u(k) = u} \sum_{(x, a) : k_a(x) = k} f(x) = \frac{1}{N_v} \sum_{e = (u, v) \in E_3} \sum_{k : u(k) = u} (W_H f)(k).$$
Applying Jensen's inequality to the average over $N_v$ terms and summing over $v \in R_3$ weighted by $\pi_{R_3}(v) = d_H N_v / |E_4|$ gives
$$\|P f\|_{\pi_{R_3}}^2 \le \frac{d_H}{|E_4|} \sum_{v \in R_3} \sum_{e = (u, v) \in E_3} \sum_{k : u(k) = u} \big((W_H f)(k)\big)^2 = \frac{d_H}{|E_4|} \sum_{k \in [M]} \deg_{I_3}(u(k)) \cdot \big((W_H f)(k)\big)^2.$$
Since $\deg_{I_3}(u(k)) \le 3 d_{\min}$ and $|E_4| \ge M d_H d_{\min}$, we have $\frac{d_H \deg_{I_3}(u(k))}{|E_4|} \le \frac{3}{M}$ for every $k \in [M]$. Because $f \perp \mathbf{1}$ in the uniform inner product on $[M]$ and $\lambda(H) \le \lambda_H$,
$$\|P f\|_{\pi_{R_3}}^2 \le \frac{3}{M} \sum_{k \in [M]} \big((W_H f)(k)\big)^2 \le 3 \lambda_H^2 \cdot \frac{1}{M} \sum_{x \in [M]} f(x)^2 \le 3 \lambda_H^2 \alpha.$$
Finally, by Cauchy–Schwarz in $L_2(R_3, \pi_{R_3})$,
$$\Pr_{(x, y) \sim E_{\mathrm{coll}}}[x \in S \wedge y \in T] = \langle P \mathbf{1}_T, P(\alpha \mathbf{1} + f) \rangle_{\pi_{R_3}} = \alpha\,\pi_{V_H}(T) + \langle P \mathbf{1}_T, P f \rangle_{\pi_{R_3}}$$
$$\ge \alpha\,\pi_{V_H}(T) - \|P \mathbf{1}_T\|_{\pi_{R_3}} \|P f\|_{\pi_{R_3}} \ge \mu(S)\,\pi_{V_H}(T) - \sqrt{3}\,\lambda_H\,\sqrt{\mu(S)\,\pi_{V_H}(T)}. \qquad \square$$

---

## 4. The $(\chi + 1)$-Layered Expanding Projection Label Cover

Starting from the fortified instance $I_4 = ((V_H \cup R_3, E_4), \{\Sigma_{V_H}(x)\}, \{\Sigma_{R_3}(v)\}, \{\psi_{\hat{e}}\})$ of Lemma 3.6 and an integer parameter $\chi \ge 3$, we set $\ell := \chi + 1$ and apply the stacked collision and radius-$(\ell - i)$ neighborhood projection-flipping construction of Karthik C. S. and Dor Minzer (`arXiv:2609.06775v1`, Section 3.2), followed by label-cloning padding.

Let $G_{\mathrm{coll}}$ be the simple undirected graph on vertex set $V_H$ in which distinct vertices $x, y \in V_H$ are adjacent iff there exists $v \in R_3$ adjacent to both $x$ and $y$ in $I_4$. Letting $\Delta_L := 3 d_H d_{\min}$ and $\Delta_R := 3 d_1 d_H$ be the maximum left and right degrees of $I_4$, every vertex in $G_{\mathrm{coll}}$ has degree at most
$$D_{\mathrm{coll}} := \Delta_L \Delta_R.$$
For $x \in V_H$ and $r \ge 0$, let $N_{\le r}(x) \subseteq V_H$ denote the closed ball of radius $r$ around $x$ in $G_{\mathrm{coll}}$ (so $x \in N_{\le r}(x)$, and $|N_{\le r}(x)| \le \sum_{j=0}^r D_{\mathrm{coll}}^j \le 2 D_{\mathrm{coll}}^r$ whenever $D_{\mathrm{coll}} \ge 2$).

We construct the $\ell$-layered Projection Label Cover $\Psi''^*$ as follows:
1. **Layers:** $X_i := V_H \times \{i\}$ for $i = 1, \dots, \ell$.
2. **Locally consistent alphabets:** For each $i \in [\ell]$ and $x \in V_H$, define $\Sigma_i(x) \subseteq \prod_{w \in N_{\le \ell - i}(x)} \Sigma_{V_H}(w)$ to be the set of tuples $\vec{\sigma} = (\sigma_w)_{w \in N_{\le \ell - i}(x)}$ such that for EVERY $w, w' \in N_{\le \ell - i}(x)$ (including $w = w'$), EVERY $v \in R_3$, and EVERY pair of edges $\hat{e}_1 = (w, v),\; \hat{e}_2 = (w', v) \in E_4$,
   $$\psi_{\hat{e}_1}(\sigma_w) = \psi_{\hat{e}_2}(\sigma_{w'}).$$
   If $\Sigma_i(x) = \emptyset$ for any $(i, x)$, then $\mathrm{val}(I_4) < 1$ (since any satisfying assignment $(A_{V_H}, A_R)$ of $I_4$ restricts to a valid element of $\Sigma_i(x)$); in that case the reduction halts early and outputs a fixed non-$\chi$-colorable $3$-uniform hypergraph (see Section 6).
3. **Label-cloning padding:** Assuming $\Sigma_i(x) \neq \emptyset$ for all $(i, x)$, set $M_0 := 3\chi(\chi + 1)$ and define
   $$\Sigma_i^*(x) := \Sigma_i(x) \times [M_0], \qquad n_{i, x} := |\Sigma_i^*(x)| = M_0 |\Sigma_i(x)| \ge 3\chi(\chi + 1).$$
4. **Weighted projection constraints:** For every $1 \le i < j \le \ell$, the constraint distribution $\Psi''^*_{i, j}$ between layers $X_i$ and $X_j$ samples $(x, y) \sim E_{\mathrm{coll}}$ (from Lemma 3.6(4)). For every $(x, y) \in \mathrm{supp}(E_{\mathrm{coll}})$, we have $\mathrm{dist}_{G_{\mathrm{coll}}}(x, y) \le 1$ and $\ell - j \le \ell - i - 1$, so by the triangle inequality $N_{\le \ell - j}(y) \subseteq N_{\le \ell - i}(x)$. The projection map $\Phi_{(x, i) \to (y, j)} : \Sigma_i^*(x) \to \Sigma_j^*(y)$ is defined by
   $$\Phi_{(x, i) \to (y, j)}(\vec{\sigma}, a) := \big(\vec{\sigma}\big|_{N_{\le \ell - j}(y)},\; 1\big).$$
   For any labelings $B_i^* : V_H \to \bigsqcup_x \Sigma_i^*(x)$ and $B_j^* : V_H \to \bigsqcup_y \Sigma_j^*(y)$ (with $B_i^*(x) \in \Sigma_i^*(x)$ and $B_j^*(y) \in \Sigma_j^*(y)$), the weighted value is
   $$\mathrm{val}_{\Psi''^*_{i, j}}(B_i^*, B_j^*) := \Pr_{(x, y) \sim E_{\mathrm{coll}}}\Big[\Phi_{(x, i) \to (y, j)}(B_i^*(x)) = B_j^*(y)\Big],$$
   and $\mathrm{val}(\Psi''^*_{i, j}) := \max_{B_i^*, B_j^*} \mathrm{val}_{\Psi''^*_{i, j}}(B_i^*, B_j^*)$.

### Lemma 4.1 (Completeness and Soundness of $\Psi''^*$)
1. *(**Completeness**) If $\mathrm{val}(I_4) = 1$, then $\Sigma_i(x) \neq \emptyset$ for all $(i, x)$, and there exist labelings $\{A_i^*\}_{i=1}^\ell$ ($A_i^*(x) \in \Sigma_i^*(x)$) satisfying $\Phi_{(x, i) \to (y, j)}(A_i^*(x)) = A_j^*(y)$ for all $1 \le i < j \le \ell$ and all $(x, y) \in \mathrm{supp}(E_{\mathrm{coll}})$.*
2. *(**Soundness**) For every $1 \le i < j \le \ell$, $\mathrm{val}(\Psi''^*_{i, j}) \le \mathrm{val}(I_4)$.*

**Proof.** (1) If $(A_{V_H}, A_R)$ satisfies every edge of $I_4$, then for every $w, w' \in V_H$, $v \in R_3$, and $\hat{e}_1 = (w, v), \hat{e}_2 = (w', v) \in E_4$, we have $\psi_{\hat{e}_1}(A_{V_H}(w)) = A_R(v) = \psi_{\hat{e}_2}(A_{V_H}(w'))$. Thus $A_i^*(x) := (A_{V_H}|_{N_{\le \ell - i}(x)}, 1) \in \Sigma_i^*(x)$ satisfies all constraints across all layer pairs $i < j$.

(2) Fix $1 \le i < j \le \ell$ and any labelings $(B_i^*, B_j^*)$ of $\Psi''^*_{i, j}$. Write $B_i^*(x) = (B_i(x), a_i(x))$ and $B_j^*(y) = (B_j(y), a_j(y))$ with $B_i(x) \in \Sigma_i(x)$ and $B_j(y) \in \Sigma_j(y)$. Define vertex labels $A_i(x) := (B_i(x))_x \in \Sigma_{V_H}(x)$ and $A_j(y) := (B_j(y))_y \in \Sigma_{V_H}(y)$.

Suppose $(x, y) \in \mathrm{supp}(E_{\mathrm{coll}})$ arises from a vertex $v \in R_3$ and edges $\hat{e}_1 = (x, v),\; \hat{e}_2 = (y, v) \in E_4$, and suppose $\Phi_{(x, i) \to (y, j)}(B_i^*(x)) = B_j^*(y)$. Comparing first coordinates gives $(B_i(x))|_{N_{\le \ell - j}(y)} = B_j(y)$. Because $y \in N_{\le \ell - j}(y) \subseteq N_{\le \ell - i}(x)$, this yields $(B_i(x))_y = (B_j(y))_y = A_j(y)$. Since both $x, y \in N_{\le \ell - i}(x)$ and $B_i(x) \in \Sigma_i(x)$ is locally consistent, we deduce
$$\psi_{\hat{e}_1}(A_i(x)) = \psi_{\hat{e}_1}\big((B_i(x))_x\big) = \psi_{\hat{e}_2}\big((B_i(x))_y\big) = \psi_{\hat{e}_2}(A_j(y)).$$
Now define a randomized right assignment $A_R$ to $I_4$ by sampling, independently for each $v \in R_3$, a uniformly random incident edge $\hat{e}_2 = (y, v) \in E_4$ and setting $A_R(v) := \psi_{\hat{e}_2}(A_j(y))$. When a uniformly random edge $\hat{e}_1 = (x, v) \in E_4$ is sampled, its right endpoint $v$ has distribution $\pi_{R_3}(v) = \deg_{I_4}(v)/|E_4|$, and conditioned on $v$, $\hat{e}_1$ and $\hat{e}_2$ are independent uniform edges incident to $v$—precisely the sampling process of $E_{\mathrm{coll}}$. Therefore
$$\mathrm{val}_{\Psi''^*_{i, j}}(B_i^*, B_j^*) \le \Pr_{v \sim \pi_{R_3},\; \hat{e}_1, \hat{e}_2 \ni v}\big[\psi_{\hat{e}_1}(A_i(x)) = \psi_{\hat{e}_2}(A_j(y))\big] = \mathbb{E}_{A_R}\big[\mathrm{val}_{I_4}(A_i, A_R)\big] \le \mathrm{val}(I_4). \qquad \square$$

---

## 5. The 3-Uniform Hypergraph Reduction and Soundness Analysis

Fix $\chi \ge 3$ and $\ell = \chi + 1$. Given $\Psi''^*$ from Section 4 (with $n_{i, x} = |\Sigma_i^*(x)| \ge 3\chi(\chi + 1)$ for every $i \in [\ell]$ and $x \in V_H$), set for each $(i, x)$:
$$k_{i, x} := \left\lfloor \frac{n_{i, x} - \chi}{2} \right\rfloor, \qquad d_{i, x} := n_{i, x} - 2 k_{i, x} \in \{\chi, \chi + 1\}.$$
Notice that because $n_{i, x} \ge 3\chi(\chi + 1)$ and $\chi \ge 3$,
$$2 k_{i, x} = n_{i, x} - d_{i, x} \ge 3\chi(\chi + 1) - (\chi + 1) = 2\chi(\chi + 1) + (\chi - 1)(\chi + 1) > 2\chi(\chi + 1),$$
so $k_{i, x} > \chi(\chi + 1) \ge 12$.

We construct the $3$-uniform hypergraph $H = (V(H), E(H))$ using the full-Kneser Dinur–Regev–Smyth hyperedge rule:
- **Vertices:** For each $i \in [\ell]$ and $x \in V_H$, create a vertex block $V[i, x] := \{(i, x, S) : S \in \binom{\Sigma_i^*(x)}{k_{i, x}}\}$, and set
  $$V(H) := \bigsqcup_{i=1}^\ell \bigsqcup_{x \in V_H} V[i, x].$$
- **Hyperedges:** For every $1 \le i < j \le \ell$, every $(x, y) \in \mathrm{supp}(E_{\mathrm{coll}})$, every disjoint pair $S_1, S_2 \in \binom{\Sigma_i^*(x)}{k_{i, x}}$ ($S_1 \cap S_2 = \emptyset$), and every $U \in \binom{\Sigma_j^*(y)}{k_{j, y}}$ such that
  $$\Phi_{(x, i) \to (y, j)}\Big(\Sigma_i^*(x) \setminus (S_1 \cup S_2)\Big) \subseteq U,$$
  include the $3$-element subset $\{(i, x, S_1),\; (i, x, S_2),\; (j, y, U)\}$ in $E(H)$.

Note that $H$ is strictly $3$-uniform: $(i, x, S_1) \neq (i, x, S_2)$ because $S_1 \cap S_2 = \emptyset$ and $k_{i, x} \ge 1$, while $(j, y, U)$ has layer index $j > i$ and is therefore distinct from both $(i, x, S_1)$ and $(i, x, S_2)$ even when $x = y$.

### Lemma 5.1 (Completeness)
*If $\Psi''^*$ is completely satisfiable, then $\chi(H) \le 2$.*

**Proof.** Let $\{A_i^*\}_{i=1}^\ell$ be a satisfying assignment to $\Psi''^*$. Define a $2$-coloring $\kappa : V(H) \to \{\mathrm{Red}, \mathrm{Blue}\}$ by coloring $(i, x, S)$ Red if $A_i^*(x) \in S$ and Blue otherwise. Consider any hyperedge $\{(i, x, S_1), (i, x, S_2), (j, y, U)\} \in E(H)$. Because $S_1 \cap S_2 = \emptyset$, we cannot have $A_i^*(x) \in S_1$ and $A_i^*(x) \in S_2$ simultaneously, so the hyperedge is not all Red. If $(i, x, S_1)$ and $(i, x, S_2)$ are both Blue, then $A_i^*(x) \in \Sigma_i^*(x) \setminus (S_1 \cup S_2)$, which implies
$$A_j^*(y) = \Phi_{(x, i) \to (y, j)}(A_i^*(x)) \in \Phi_{(x, i) \to (y, j)}\big(\Sigma_i^*(x) \setminus (S_1 \cup S_2)\big) \subseteq U,$$
so $(j, y, U)$ is Red. Hence no hyperedge is monochromatic. $\square$

### Theorem 5.2 (Soundness via Greedy Multi-Color Active-Set Packing)
*Let $\chi \ge 3$ and $\ell = \chi + 1$. Suppose that the fortification parameter in Lemma 3.6 satisfies $\lambda_H \le \frac{1}{24\chi}$ and that*
$$\mathrm{val}(\Psi''^*_{i, j}) < \varepsilon^*(\chi) := \frac{1}{96 \chi^3 (\chi + 1)^3} \qquad \text{for every } 1 \le i < j \le \chi + 1.$$
*Then $\chi(H) > \chi$.*

**Proof.** Assume for the sake of contradiction that $H$ admits a proper $\chi$-coloring $\kappa : V(H) \to [\chi]$.

**Step 1: Active color sets and local decoded lists.**
For each $i \in [\ell]$, $x \in V_H$, and $c \in [\chi]$, let $C_c(i, x) := \{S \in \binom{\Sigma_i^*(x)}{k_{i, x}} : \kappa(i, x, S) = c\}$. Define the *active color set* of $(i, x)$ by
$$M(i, x) := \left\{c \in [\chi] : C_c(i, x) \text{ contains a disjoint pair } S_1, S_2 \in \binom{\Sigma_i^*(x)}{k_{i, x}}\right\}.$$
Because $n_{i, x} = 2 k_{i, x} + d_{i, x}$ with $k_{i, x} \ge 2$ and $d_{i, x} \ge \chi$, Theorem 2.1 (see the remark following it) yields $\chi(KG(\Sigma_i^*(x), k_{i, x})) \ge d_{i, x} + 2 \ge \chi + 2 > \chi$. Hence $C_1(i, x), \dots, C_\chi(i, x)$ cannot all be independent sets in $KG(\Sigma_i^*(x), k_{i, x})$, so **$M(i, x) \neq \emptyset$** for every $(i, x)$.

For each $c \in M(i, x)$, fix one disjoint pair $S_{i, x, c, 1}, S_{i, x, c, 2} \in C_c(i, x)$ and define the decoded list
$$B_c(i, x) := \Sigma_i^*(x) \setminus (S_{i, x, c, 1} \cup S_{i, x, c, 2}) \subseteq \Sigma_i^*(x), \qquad 1 \le |B_c(i, x)| = d_{i, x} \le \chi + 1.$$

**Step 2: Layer selection via the single-new-color pigeonhole argument.**
For each $i \in [\ell]$ and $c \in [\chi]$, set
$$X_{i, c} := \{x \in V_H : c \in M(i, x)\}, \qquad \alpha_{i, c} := \mu(X_{i, c}) = \frac{|X_{i, c}|}{M}.$$
Set the frequency threshold $\theta := \frac{1}{4\chi}$. Say that a color $c \in [\chi]$ is *new at layer $j \in [\ell]$* if $\alpha_{j, c} \ge \theta$ and $\alpha_{i, c} < \theta$ for all $1 \le i < j$.

Every color $c \in [\chi]$ can be new at *at most one* layer across $[\ell] = \{1, \dots, \chi + 1\}$. Since there are $\chi$ colors and $\chi + 1$ layers, by the Pigeonhole Principle there exists a layer $j^* \in \{1, \dots, \chi + 1\}$ at which **no color is new**. Note that at layer $1$, since $M(1, x) \neq \emptyset$ for every $x \in V_H$, we have $\sum_{c=1}^\chi \alpha_{1, c} = \frac{1}{M}\sum_{x \in V_H} |M(1, x)| \ge 1$, so at least one color satisfies $\alpha_{1, c} \ge \frac{1}{\chi} > \theta$ and is new at layer $1$; hence $j^* \ge 2$.

Define the set of *frequent colors at layer $j^*$* by $G := \{c \in [\chi] : \alpha_{j^*, c} \ge \theta\}$. Because no color is new at $j^*$, for every $c \in G$ there exists an earlier layer $i(c) \in \{1, \dots, j^* - 1\}$ such that
$$\alpha_{i(c), c} = \mu(X_{i(c), c}) \ge \theta = \frac{1}{4\chi}.$$
Define $Y^* := \{y \in V_H : M(j^*, y) \subseteq G\} = V_H \setminus \bigcup_{c \in [\chi] \setminus G} X_{j^*, c}$. By the union bound,
$$\mu(Y^*) \ge 1 - \sum_{c \in [\chi] \setminus G} \alpha_{j^*, c} > 1 - \chi \cdot \frac{1}{4\chi} = \frac{3}{4}.$$

**Step 3: Filtering poorly served vertices via the Collision Expander Mixing Bound.**
For each $y \in V_H$, let $N_{\mathrm{coll}}(y)$ denote the conditional distribution of $x$ given $y$ under $(x, y) \sim E_{\mathrm{coll}}$. For each $c \in G$, define the set of poorly served vertices
$$B_c := \left\{y \in V_H : \Pr_{x \sim N_{\mathrm{coll}}(y)}[x \in X_{i(c), c}] < \frac{\theta}{2}\right\}.$$
Because the marginal of $y$ under $E_{\mathrm{coll}}$ is $\pi_{V_H}$,
$$\Pr_{(x, y) \sim E_{\mathrm{coll}}}\big[x \in X_{i(c), c} \wedge y \in B_c\big] = \sum_{y \in B_c} \pi_{V_H}(y) \Pr_{x \sim N_{\mathrm{coll}}(y)}[x \in X_{i(c), c}] \le \frac{\theta}{2}\,\pi_{V_H}(B_c).$$
On the other hand, applying Lemma 3.6(4) with $S = X_{i(c), c}$ ($\alpha := \mu(S) \ge \theta$) and $T = B_c$ gives
$$\Pr_{(x, y) \sim E_{\mathrm{coll}}}\big[x \in X_{i(c), c} \wedge y \in B_c\big] \ge \alpha\,\pi_{V_H}(B_c) - \sqrt{3}\,\lambda_H\,\sqrt{\alpha\,\pi_{V_H}(B_c)}.$$
Combining the two inequalities and using $\theta / 2 \le \alpha / 2$ yields
$$\frac{\alpha}{2}\,\pi_{V_H}(B_c) \le \sqrt{3}\,\lambda_H\,\sqrt{\alpha\,\pi_{V_H}(B_c)} \implies \pi_{V_H}(B_c) \le \frac{12 \lambda_H^2}{\alpha} \le \frac{12 \lambda_H^2}{\theta}.$$
By Lemma 3.6(1), $\pi_{V_H}(y) \ge \frac{1}{3M}$ for every $y \in V_H$, so $\mu(B_c) \le 3\,\pi_{V_H}(B_c) \le \frac{36 \lambda_H^2}{\theta}$. Substituting $\lambda_H \le \frac{1}{24\chi}$ and $\theta = \frac{1}{4\chi}$ gives
$$\mu(B_c) \le \frac{36 / (576\chi^2)}{1 / (4\chi)} = \frac{1}{4\chi} \qquad \text{for every } c \in G.$$
Set $Y^{**} := Y^* \setminus \bigcup_{c \in G} B_c$. Since $|G| \le \chi$, we have
$$\mu(Y^{**}) \ge \mu(Y^*) - \sum_{c \in G} \mu(B_c) > \frac{3}{4} - \chi \cdot \frac{1}{4\chi} = \frac{1}{2},$$
and therefore, again using $\pi_{V_H}(y) \ge \frac{1}{3M}$,
$$\pi_{V_H}(Y^{**}) \ge \frac{1}{3}\,\mu(Y^{**}) \ge \frac{1}{6}.$$

**Step 4: Greedy multi-color active-set packing at every $y \in Y^{**}$.**
Fix any $y \in Y^{**}$, and enumerate its non-empty active color set as $M(j^*, y) = \{c_1, \dots, c_r\} \subseteq G$ ($1 \le r \le \chi$). For each $b \in [r]$:
- Because $y \notin B_{c_b}$, we have $\Pr_{x \sim N_{\mathrm{coll}}(y)}[x \in X_{i(c_b), c_b}] \ge \frac{\theta}{2} = \frac{1}{8\chi} > 0$.
- Let $\mathcal{C}^{(b)}_y$ denote the conditional probability distribution of the projected list
  $$A_x := \Phi_{(x, i(c_b)) \to (y, j^*)}\big(B_{c_b}(i(c_b), x)\big) \subseteq \Sigma_{j^*}^*(y)$$
  when $x \sim N_{\mathrm{coll}}(y)$ is conditioned on $x \in X_{i(c_b), c_b}$.
- Every set $A_x \in \mathrm{supp}(\mathcal{C}^{(b)}_y)$ satisfies $1 \le |A_x| \le |B_{c_b}(i(c_b), x)| \le \chi + 1$.
- **Forbidden-set property:** Every $U \in C_{c_b}(j^*, y)$ avoids every $A_x \in \mathrm{supp}(\mathcal{C}^{(b)}_y)$ (i.e., $A_x \nsubseteq U$). Indeed, if $A_x \subseteq U$ for some $x \in X_{i(c_b), c_b}$ with $(x, y) \in \mathrm{supp}(E_{\mathrm{coll}})$, then since $i(c_b) < j^*$ and $c_b \in M(i(c_b), x)$, the triple
  $$\big\{(i(c_b), x, S_{i(c_b), x, c_b, 1}),\; (i(c_b), x, S_{i(c_b), x, c_b, 2}),\; (j^*, y, U)\big\}$$
  belongs to $E(H)$ and is monochromatic of color $c_b$ under $\kappa$, contradicting that $\kappa$ is proper.

We now execute the following greedy packing procedure for $b = 1, \dots, r$, maintaining a reserved set $R_{b-1} \subseteq \Sigma_{j^*}^*(y)$ starting from $R_0 := \emptyset$ with invariant $|R_{b-1}| \le (b - 1)(\chi + 1)^2$:
- **Case (a):** $\Pr_{A \sim \mathcal{C}^{(b)}_y}[A \cap R_{b-1} \neq \emptyset] \ge \frac{1}{2}$ (possible only for $b \ge 2$). By the union bound over $a \in R_{b-1}$,
  $$\frac{1}{2} \le \sum_{a \in R_{b-1}} \Pr_{A \sim \mathcal{C}^{(b)}_y}[a \in A],$$
  so there exists $a_y \in R_{b-1}$ with $\Pr_{A \sim \mathcal{C}^{(b)}_y}[a_y \in A] \ge \frac{1}{2|R_{b-1}|} > \frac{1}{2\chi(\chi + 1)^2}$. Stop and set $(c^*(y), a_y) := (c_b, a_y)$.
- **Case (b):** $\Pr_{A \sim \mathcal{C}^{(b)}_y}[A \cap R_{b-1} = \emptyset] > \frac{1}{2}$. Define $\mathcal{S}_b := \{A \in \mathrm{supp}(\mathcal{C}^{(b)}_y) : A \cap R_{b-1} = \emptyset\}$ and select a maximal pairwise disjoint subcollection $A^{(b)}_1, \dots, A^{(b)}_{q_b} \subseteq \mathcal{S}_b$.
  - **Subcase (b1):** $q_b \le \chi$. Let $W_b := \bigcup_{t=1}^{q_b} A^{(b)}_t$, so $|W_b| \le q_b(\chi + 1) \le \chi(\chi + 1)$. By maximality, every $A \in \mathcal{S}_b$ intersects $W_b$, so
    $$\frac{1}{2} < \Pr_{A \sim \mathcal{C}^{(b)}_y}[A \in \mathcal{S}_b] \le \sum_{a \in W_b} \Pr_{A \sim \mathcal{C}^{(b)}_y}[a \in A],$$
    yielding $a_y \in W_b$ with $\Pr_{A \sim \mathcal{C}^{(b)}_y}[a_y \in A] > \frac{1}{2\chi(\chi + 1)} > \frac{1}{2\chi(\chi + 1)^2}$. Stop and set $(c^*(y), a_y) := (c_b, a_y)$.
  - **Subcase (b2):** $q_b \ge \chi + 1$. Retain the first $\chi + 1$ pairwise disjoint sets $A^{(b)}_1, \dots, A^{(b)}_{\chi + 1} \in \mathcal{S}_b$ (which are pairwise disjoint and disjoint from $R_{b-1}$), set $R_b := R_{b-1} \cup \bigcup_{t=1}^{\chi + 1} A^{(b)}_t$ (preserving $|R_b| \le b(\chi + 1)^2$), and continue to $b + 1$.

**Claim:** *The greedy procedure must halt in Case (a) or Subcase (b1) for some $b \in [r]$.*

*Proof of Claim.* Suppose to the contrary that Subcase (b2) occurs for all $b = 1, \dots, r$. Then all $r(\chi + 1)$ sets $\{A^{(b)}_t : b \in [r],\; t \in [\chi + 1]\}$ are pairwise disjoint non-empty subsets of $\Sigma_{j^*}^*(y)$, and for every $t \in [\chi + 1]$ we have
$$\sum_{b=1}^r \left|A^{(b)}_t\right| \le r(\chi + 1) \le \chi(\chi + 1) < k_{j^*, y}.$$
Define
$$\mathcal{U}^*_y := \left\{U \in \binom{\Sigma_{j^*}^*(y)}{k_{j^*, y}} : \forall b \in [r],\; \exists t_b \in [\chi + 1],\; A^{(b)}_{t_b} \subseteq U\right\}.$$
For every $U \in \mathcal{U}^*_y$ and every $b \in [r]$, $U$ contains some $A^{(b)}_{t_b} \in \mathrm{supp}(\mathcal{C}^{(b)}_y)$, so by the forbidden-set property $U \notin C_{c_b}(j^*, y)$. Hence
$$\mathcal{U}^*_y \subseteq \bigcup_{c \in [\chi] \setminus M(j^*, y)} C_c(j^*, y).$$
By definition of $M(j^*, y)$, every color class $C_c(j^*, y)$ with $c \in [\chi] \setminus M(j^*, y)$ contains no disjoint pair and is therefore an independent set in $KG(\Sigma_{j^*}^*(y), k_{j^*, y})$. Thus $\kappa$ restricts to a proper coloring of $KG(\Sigma_{j^*}^*(y), k_{j^*, y})[\mathcal{U}^*_y]$ using at most $\chi - |M(j^*, y)| = \chi - r \le \chi - 1$ colors:
$$\chi\Big(KG(\Sigma_{j^*}^*(y), k_{j^*, y})[\mathcal{U}^*_y]\Big) \le \chi - 1.$$
On the other hand, applying Corollary 2.4 with $n = n_{j^*, y}$, $k = k_{j^*, y}$, $d = d_{j^*, y} \ge \chi$, and $D := \chi - 1 \le d + 1$ (so $D + 2 = \chi + 1$) yields $\chi(KG(\Sigma_{j^*}^*(y), k_{j^*, y})[\mathcal{U}^*_y]) \ge D + 1 = \chi$, a contradiction. $\square$

**Step 5: Extracting a high-value labeling of $\Psi''^*_{i^*, j^*}$.**
By Step 4, every $y \in Y^{**}$ receives a pair $(c^*(y), a_y)$ with $c^*(y) \in G$, $a_y \in \Sigma_{j^*}^*(y)$, and
$$\Pr_{x \sim N_{\mathrm{coll}}(y)}\Big[x \in X_{i(c^*(y)), c^*(y)} \wedge a_y \in \Phi_{(x, i(c^*(y))) \to (y, j^*)}\big(B_{c^*(y)}(i(c^*(y)), x)\big)\Big] \ge \frac{1}{8\chi} \cdot \frac{1}{2\chi(\chi + 1)^2} = \frac{1}{16\chi^2(\chi + 1)^2}.$$
Because $|G| \le \chi$ and $\pi_{V_H}(Y^{**}) \ge \frac{1}{6}$, by averaging there exists a single color $c^* \in G$ such that the set $Y_{c^*} := \{y \in Y^{**} : c^*(y) = c^*\}$ satisfies
$$\pi_{V_H}(Y_{c^*}) \ge \frac{1}{6\chi}.$$
Set $i^* := i(c^*) < j^*$. Define a randomized assignment $(A_{i^*}, A_{j^*})$ to $\Psi''^*_{i^*, j^*}$ as follows:
- For every $y \in Y_{c^*}$, set $A_{j^*}(y) := a_y$ (and choose $A_{j^*}(y) \in \Sigma_{j^*}^*(y)$ arbitrarily for $y \notin Y_{c^*}$).
- For every $x \in X_{i^*, c^*}$, choose $A_{i^*}(x)$ independently and uniformly at random from $B_{c^*}(i^*, x)$ (and arbitrarily from $\Sigma_{i^*}^*(x)$ for $x \notin X_{i^*, c^*}$).

For every $y \in Y_{c^*}$ and every $x \in X_{i^*, c^*}$ such that $a_y \in \Phi_{(x, i^*) \to (y, j^*)}(B_{c^*}(i^*, x))$, at least one element of $B_{c^*}(i^*, x)$ maps to $a_y$, so $\Phi_{(x, i^*) \to (y, j^*)}(A_{i^*}(x)) = A_{j^*}(y)$ holds with probability at least $\frac{1}{|B_{c^*}(i^*, x)|} \ge \frac{1}{\chi + 1}$. Therefore,
$$\mathbb{E}_{A_{i^*}}\big[\mathrm{val}_{\Psi''^*_{i^*, j^*}}(A_{i^*}, A_{j^*})\big] \ge \sum_{y \in Y_{c^*}} \pi_{V_H}(y) \cdot \Pr_{x \sim N_{\mathrm{coll}}(y)}\Big[x \in X_{i^*, c^*} \wedge a_y \in \Phi(B_{c^*}(i^*, x))\Big] \cdot \frac{1}{\chi + 1}$$
$$\ge \frac{1}{6\chi} \cdot \frac{1}{16\chi^2(\chi + 1)^2} \cdot \frac{1}{\chi + 1} = \frac{1}{96\chi^3(\chi + 1)^3} = \varepsilon^*(\chi).$$
Consequently, there exists a deterministic assignment to $\Psi''^*_{i^*, j^*}$ with value at least $\varepsilon^*(\chi)$, contradicting $\mathrm{val}(\Psi''^*_{i^*, j^*}) < \varepsilon^*(\chi)$. Thus $\chi(H) > \chi$. $\blacksquare$

---

## 6. Exact Parameter Accounting, Polynomial Running Time, and Proof of Theorem 1.1

Let $c_0 \in \mathbb{N}$ ($c_0 \ge 1$) be the absolute integer PCP exponent from Theorem 3.2, and define the $c_0$-determined constants
$$C_5 := 4800 + 18 c_0 \in \mathbb{N}, \qquad C_{\mathrm{size}} := c_0 + 2 \in \mathbb{N}, \qquad c_* := \frac{1}{10 C_5}.$$
Given an input $3\text{-}\mathrm{SAT}$ formula $\varphi$ of size $n_0$ (with $n_0 \ge N_0$, where the $c_0$-determined threshold $N_0 \in \mathbb{N}$, $N_0 \ge 2^{2^{2^{2^{20}}}}$, is chosen large enough that Theorem 3.2 applies and all finite-threshold inequalities below hold; for $n_0 < N_0$ the reduction solves $\varphi$ by brute force in $O(1)$ time), define the exact integer bit-lengths
$$\ell_1 := \lfloor \log_2 n_0 \rfloor, \qquad \ell_2 := \lfloor \log_2 \ell_1 \rfloor, \qquad \ell_3 := \lfloor \log_2 \ell_2 \rfloor, \qquad \ell_4 := \lceil \log_2 \ell_3 \rceil,$$
each computable from $n_0$ in $O(\log n_0)$ elementary bit operations (without any floating-point or transcendental arithmetic), and set the integer target color count
$$\chi_0(n_0) := \left\lfloor \frac{\ell_3}{4 C_5 \ell_4} \right\rfloor.$$
Choose $N_0$ sufficiently large that for all $n_0 \ge N_0$: $\ell_3 \ge 12 C_5 \ell_4$ (so $\chi_0(n_0) \ge 3$), $\log_2 n_0 \ge C_{\mathrm{size}}$, $\log_2\log_2\log_2\log_2 n_0 \ge 20$ (whence $\log_2\log_2\log_2 n_0 \ge 2^{20} > 40$ and $\log_2\log_2 n_0 \ge 2^{2^{20}} > 16$), $(\log_2\log_2\log_2 n_0)^{18} \le \log_2 n_0$, and $9(\chi_0(n_0) + 1)\chi_0(n_0)^{18 c_0} \le n_0$.

### Step-by-Step Reduction Pipeline and Soundness Accounting

For $\chi = \chi_0(n_0) \ge 3$, set:
$$\varepsilon^*(\chi) := \frac{1}{96 \chi^3 (\chi + 1)^3}, \qquad \varepsilon_0 := \frac{1}{57600 \chi^3 (\chi + 1)^3} = \frac{\varepsilon^*(\chi)}{600}, \qquad \lambda_H := \frac{1}{24 \chi}.$$

Notice first that for every $\chi \ge 3$, $\chi + 1 \le \frac{4}{3}\chi$, so
$$\frac{1}{\varepsilon_0} = 57600 \chi^3 (\chi + 1)^3 \le 57600 \cdot \frac{64}{27}\chi^6 = \frac{1228800}{9}\chi^6 < 136534\chi^6 < 3^{12} \chi^6 \le \chi^{18}$$
(since $3^{12} = 531441 > 136534$). Because $\chi_0(n_0) \le \ell_3 \le \log_2\log_2\log_2 n_0$, for all $n_0 \ge N_0$ we have $1/\varepsilon_0 < (\log_2 \log_2 \log_2 n_0)^{18} \le \log_2 n_0$, so $\varepsilon_0 \in [(\log_2 n_0)^{-1}, 1/2]$ lies strictly inside the valid regime of Theorem 3.2.

Execute the following five deterministic stages:
1. **Stage 1 (Base 2-Query PCP):** Apply Theorem 3.2 to $(\varphi, \varepsilon_0)$ to obtain $\Psi_0 = ((L_0 \cup R_0, E_0), \Sigma_{L_0}, \Sigma_{R_0}, \{\phi_e\})$ with $|L_0|, |R_0|, |E_0| \le n_0^{c_0}(1/\varepsilon_0)^{c_0} < n_0^{c_0}\chi^{18 c_0}$ and $|\Sigma_{L_0}|, |\Sigma_{R_0}| \le 2^{(1/\varepsilon_0)^{c_0}} < 2^{\chi^{18 c_0}}$.
   - Completeness: $\mathrm{val}(\Psi_0) = 1$. Soundness: $\mathrm{val}(\Psi_0) \le \varepsilon_0$.
2. **Stage 2 (First Right-Degree Reduction):** Apply Lemma 3.4 to $\Psi_0$ with $\eta := \varepsilon_0$, obtaining $I_1$ with exact right degree $d_1 = 16^{\lceil 20 \ln(1/\varepsilon_0) \rceil} \le 16 \varepsilon_0^{-56} < 16 \chi^{1008} < \chi^{1011}$ (as $3^3 = 27 > 16$).
   - $|V_1| \le 3|E_0|$, $|E_1| \le 3 d_1 |E_0|$.
   - Completeness: $\mathrm{val}(I_1) = 1$. Soundness: $\mathrm{val}(I_1) \le 9\varepsilon_0 + \varepsilon_0 = 10\varepsilon_0$.
3. **Stage 3 (Side Flip):** Apply Lemma 3.5 to $I_1$. If any $\Sigma_{U_2}(v) = \emptyset$, halt and output $K_{2\chi + 1}^{(3)}$ padded with isolated vertices to $N := n_0^{C_{\mathrm{size}}}$ vertices (since $\mathrm{val}(I_1) < 1$ certifies $\varphi \notin 3\text{-}\mathrm{SAT}$, and by the Pigeonhole Principle every $\chi$-coloring of $K_{2\chi + 1}^{(3)}$ contains a monochromatic triple). Otherwise obtain $I_2$ with exact left degree $d_1$, $|E_2| = |E_1|$, and $|\Sigma_{U_2}(v)| \le |\Sigma_{L_0}|^{d_1} < 2^{\chi^{18 c_0 + 1011}}$.
   - Completeness: $\mathrm{val}(I_2) = 1$. Soundness: $\mathrm{val}(I_2) \le \mathrm{val}(I_1) \le 10\varepsilon_0$.
4. **Stage 4 (Second Right-Degree Reduction & Left Fortification):** Apply Lemma 3.4 to $I_2$ with $\eta := \varepsilon_0$ (degree $d_1$), obtaining $I_3$ with exact right degree $d_1$, left degrees in $[d_1^2, 3 d_1^2]$, $|L_3| = |U_2| \le 3|E_0|$, $|E_3| \le 3 d_1 |E_2| \le 9 d_1^2 |E_0|$, and soundness $\mathrm{val}(I_3) \le 9(10\varepsilon_0) + \varepsilon_0 = 91\varepsilon_0$.
   Next apply Lemma 3.6 to $I_3$ with $d_{\min} = d_1^2$ and $\lambda_H = \frac{1}{24\chi}$, obtaining $I_4$ with expander degree $d_H = 16^{\lceil 20\ln(24\chi)\rceil} \le 16(24\chi)^{56} < \chi^{227}$ (since $24 < 3^3$ and $16 < 3^3$, so $16 \cdot 24^{56} \chi^{56} < 3^{3 + 168} \chi^{56} \le \chi^{227}$ for $\chi \ge 3$), left vertex count $M = |V_H| \le 3|L_3| \le 9|E_0| < 9 n_0^{c_0} \chi^{18 c_0}$, max left degree $\Delta_L = 3 d_H d_1^2$, max right degree $\Delta_R = 3 d_1 d_H$, and alphabet size
   $$|\Sigma_{V_H}(x)| \le \big(\max_u |\Sigma_{L_3}(u)|\big)^{d_H} < 2^{d_H \chi^{18 c_0 + 1011}} < 2^{\chi^{18 c_0 + 1238}}.$$
   - Completeness: $\mathrm{val}(I_4) = 1$. Soundness: $\mathrm{val}(I_4) \le 3 \cdot \mathrm{val}(I_3) \le 273 \varepsilon_0$.
5. **Stage 5 ($(\chi + 1)$-Layered Projection PCP & 3-Uniform Hypergraph):** Construct $\Psi''^*$ from $I_4$ as in Section 4 with $\ell = \chi + 1$. If any $\Sigma_i(x) = \emptyset$, halt and output $K_{2\chi + 1}^{(3)}$ padded to $N = n_0^{C_{\mathrm{size}}}$ vertices. Otherwise build $H$ as in Section 5 and pad $H$ with isolated vertices to exactly $N = n_0^{C_{\mathrm{size}}}$ vertices.
   - **Completeness:** If $\varphi \in 3\text{-}\mathrm{SAT}$, then $\mathrm{val}(I_4) = 1$, so by Lemmas 4.1(1) and 5.1, $\chi(H) \le 2$ (adding isolated vertices preserves $2$-colorability).
   - **Soundness:** If $\varphi \notin 3\text{-}\mathrm{SAT}$, then either the reduction halts early outputting $K_{2\chi + 1}^{(3)}$ (which has $\chi > \chi_0$), or by Lemma 4.1(2) every pair $1 \le i < j \le \chi + 1$ satisfies
     $$\mathrm{val}(\Psi''^*_{i, j}) \le \mathrm{val}(I_4) \le 273 \varepsilon_0 = \frac{273}{600}\varepsilon^*(\chi_0) < \varepsilon^*(\chi_0),$$
     so Theorem 5.2 yields $\chi(H) > \chi_0$.

### Exact Size and Running-Time Bounds

Let us verify the alphabet size, vertex/edge counts, and deterministic running time for $\chi = \chi_0(n_0) \ge 3$:
- Collision graph max degree:
  $$D_{\mathrm{coll}} = \Delta_L \Delta_R = 9 d_1^3 d_H^2 < 9 \chi^{3033 + 454} = 9 \chi^{3487} < \chi^{3490} \qquad (\text{as } 3^3 > 9).$$
- Radius-$(\ell - i)$ ball size (for $i \in [\chi + 1]$, since $D_{\mathrm{coll}} \ge 2$):
  $$|N_{\le \ell - i}(x)| \le 2 D_{\mathrm{coll}}^\chi < 2 \chi^{3490 \chi}.$$
- Alphabet size of $\Psi''^*$ (after $M_0 = 3\chi(\chi + 1)$ cloning):
  $$n_{i, x} = |\Sigma_i^*(x)| \le 3\chi(\chi + 1) \cdot \big(\max_w |\Sigma_{V_H}(w)|\big)^{|N_{\le \ell - i}(x)|} < 3\chi(\chi + 1) \cdot 2^{2 \chi^{3490 \chi + 18 c_0 + 1238}}.$$
  Define the explicit upper bound $B_{\max} := 2^{2^{C_5 \chi \log_2 \chi}}$. Because $C_5 = 4800 + 18 c_0$, for every $\chi \ge 3$ (noting $\log_2 3 > \frac{3}{2}$ and $3\chi(\chi + 1) \le 4\chi^2 < 2^{2\chi}$):
  $$C_5 \chi - (3490 \chi + 18 c_0 + 1238) = 1310 \chi + 18 c_0 (\chi - 1) - 1238 \ge 3930 - 1238 = 2692,$$
  whence $\log_2(3\chi(\chi+1)) + 2 \chi^{3490 \chi + 18 c_0 + 1238} < 2^{C_5 \chi \log_2 \chi}$, and therefore
  $$n_{\max} := \max_{i, x} n_{i, x} \le \max_{i, x}\!\left(3\chi(\chi + 1) \cdot \prod_{w \in N_{\le \ell - i}(x)} |\Sigma_{V_H}(w)|\right) \le B_{\max},$$
  while also $|N_{\le \chi}(x)| \cdot D_{\mathrm{coll}} < 2 \chi^{3490(\chi + 1)} < B_{\max}$ and $\max_w |\Sigma_{V_H}(w)| < 2^{\chi^{18 c_0 + 1238}} < B_{\max}$.
- Now substitute $\chi = \chi_0(n_0) = \left\lfloor \frac{\ell_3}{4 C_5 \ell_4} \right\rfloor$. Because $4 C_5 \ell_4 \ge 1$, we have $\chi_0 \le \ell_3$, hence $\log_2 \chi_0 \le \log_2 \ell_3 \le \lceil \log_2 \ell_3 \rceil = \ell_4$ identically. Therefore:
  $$C_5 \chi_0 \log_2 \chi_0 \le C_5 \cdot \frac{\ell_3}{4 C_5 \ell_4} \cdot \ell_4 = \frac{1}{4}\ell_3 \le \frac{1}{4} \log_2\log_2\log_2 n_0 \implies 2^{C_5 \chi_0 \log_2 \chi_0} \le (\log_2\log_2 n_0)^{1/4}$$
  $$\implies B_{\max} \le 2^{(\log_2\log_2 n_0)^{1/4}}.$$
  Letting $t := \log_2\log_2 n_0 \ge 16$, we have $t - t^{1/4} \ge 14$, so $2^{t^{1/4}} \le 2^{-14} \cdot 2^t = \frac{1}{16384} \log_2 n_0$. Therefore:
  $$2^{B_{\max}} \le n_0^{1/16384}, \qquad 2^{4 B_{\max}} \le n_0^{1/4096}.$$
- **Vertex count of $H$ before padding:**
  $$|V(H)| = \sum_{i=1}^{\chi_0 + 1} \sum_{x \in V_H} \binom{n_{i, x}}{k_{i, x}} \le (\chi_0 + 1) |V_H| \cdot 2^{B_{\max}} \le 9 (\chi_0 + 1) \chi_0^{18 c_0} n_0^{c_0} \cdot n_0^{1/16384} \le n_0^{c_0 + 2} = N$$
  for all $n_0 \ge N_0$ (since $9(\chi_0 + 1)\chi_0^{18 c_0} \le n_0$ and $n_0^{1/16384} \le n_0$). Hence padding $H$ with isolated vertices to exactly $N = n_0^{C_{\mathrm{size}}}$ vertices is always valid!
- **Hyperedge count and deterministic runtime:**
  - Computing $\ell_1, \ell_2, \ell_3, \ell_4$ and $\chi_0(n_0)$ takes $O(\log n_0)$ bit operations.
  - Stage 1 runs in time $\mathrm{poly}(n_0, 1/\varepsilon_0) \cdot 2^{(1/\varepsilon_0)^{c_0}} \le \mathrm{poly}(n_0) \cdot B_{\max} = \mathrm{poly}(n_0)$.
  - Stages 2–4 construct graphs of size $\le \mathrm{poly}(n_0, \chi_0)$ and tabulate alphabets of size $\le \max_w |\Sigma_{V_H}(w)| < B_{\max} < \log_2 n_0$, running in deterministic time $\mathrm{poly}(n_0)$.
  - Stage 5 enumerates, for each of the $(\chi_0 + 1)|V_H|$ pairs $(i, x)$, at most $\prod_{w \in N_{\le \ell - i}(x)} |\Sigma_{V_H}(w)| \le B_{\max}$ candidate tuples (checking at most $|N_{\le \chi_0}(x)| \cdot \Delta_L \Delta_R = |N_{\le \chi_0}(x)| \cdot D_{\mathrm{coll}} < B_{\max}$ local collision constraints per tuple), and then builds at most
    $$|E(H)| \le \binom{\chi_0 + 1}{2} |V_H| D_{\mathrm{coll}} \cdot (2^{B_{\max}})^3 \le \mathrm{poly}(n_0) \cdot n_0^{3/16384} = \mathrm{poly}(n_0)$$
    hyperedges in deterministic time $\mathrm{poly}(n_0) \cdot 2^{3 B_{\max}} = \mathrm{poly}(n_0)$.

### Monotonicity of $\chi(N)$, Relating $\chi_0(n_0)$ to $\chi(N)$, and Concluding Theorem 1.1

First, we verify that $\chi(N)$ is monotone non-decreasing and satisfies $\chi(N) \ge 3$ for all $N \ge 1$. For $N < 2^{16}$, $\chi(N) = 3$ by definition. For $N \ge 2^{16}$, set $x := \log_2\log_2\log_2 N \ge 2$ and $g(x) := x / \log_2 x$. On $[2, e]$, $g'(x) = \frac{\ln x - 1}{(\ln x)^2} \ln 2 \le 0$, so $g(x) \le g(2) = 2$; since $c_* = \frac{1}{10 C_5} \le \frac{1}{48180}$, we have $c_* g(x) \le \frac{2}{48180} < 1 < 3$, whence $\chi(N) = \max\{3, \lfloor c_* g(x) \rfloor\} = 3$ identically on $x \in [2, e]$. For $x \ge e$, $g(x)$ is strictly increasing, so $\max\{3, \lfloor c_* g(x) \rfloor\}$ is monotone non-decreasing. Thus $\chi(N) \ge 3$ is monotone non-decreasing for all $N \ge 1$ and $\chi(N) = \Theta\!\left(\frac{\log\log\log N}{\log\log\log\log N}\right) = \omega(1)$.

Next, we compare the integer bit-length ratio $\ell_3 / \ell_4$ against the real iterated-logarithm ratio for all $n_0 \ge N_0$ (using $\log_2\log_2\log_2\log_2 n_0 \ge 20$, so $\log_2\log_2\log_2 n_0 \ge 2^{20} > 40$ and $\log_2\log_2 n_0 \ge 2^{2^{20}} > 4$):
- $\ell_1 = \lfloor \log_2 n_0 \rfloor > \log_2 n_0 - 1 \ge \frac{1}{2}\log_2 n_0 \implies \log_2 \ell_1 \ge \log_2\log_2 n_0 - 1$,
- $\ell_2 = \lfloor \log_2 \ell_1 \rfloor > \log_2 \ell_1 - 1 \ge \log_2\log_2 n_0 - 2 \ge \frac{1}{2}\log_2\log_2 n_0 \implies \log_2 \ell_2 \ge \log_2\log_2\log_2 n_0 - 1$,
- $\ell_3 = \lfloor \log_2 \ell_2 \rfloor > \log_2 \ell_2 - 1 \ge \log_2\log_2\log_2 n_0 - 2 \ge \frac{19}{20}\log_2\log_2\log_2 n_0$,
- $\ell_4 = \lceil \log_2 \ell_3 \rceil < \log_2 \ell_3 + 1 \le \log_2\log_2\log_2\log_2 n_0 + 1 \le \frac{21}{20}\log_2\log_2\log_2\log_2 n_0$.

Dividing the last two inequalities yields
$$\frac{\ell_3}{\ell_4} > \frac{19}{21} \cdot \frac{\log_2\log_2\log_2 n_0}{\log_2\log_2\log_2\log_2 n_0}.$$

Now, because $N = n_0^{C_{\mathrm{size}}}$, we have $\log_2 N = C_{\mathrm{size}} \log_2 n_0$. For all $n_0 \ge N_0$ (since $\log_2 n_0 \ge C_{\mathrm{size}}$ and $\log_2\log_2\log_2 n_0 \ge 1$):
1. $\log_2\log_2 N = \log_2\log_2 n_0 + \log_2 C_{\mathrm{size}} \le 2 \log_2\log_2 n_0$,
2. $\log_2\log_2\log_2 N \le \log_2\log_2\log_2 n_0 + 1 \le 2 \log_2\log_2\log_2 n_0$,
3. $\log_2\log_2\log_2\log_2 N \ge \log_2\log_2\log_2\log_2 n_0$ (since $N \ge n_0$).

Therefore, with $c_* = \frac{1}{10 C_5}$ and the exact rational inequality $\frac{2}{10} = \frac{84}{420} < \frac{95}{420} = \frac{19}{84} = \frac{1}{4}\cdot\frac{19}{21}$,
$$c_* \cdot \frac{\log_2\log_2\log_2 N}{\log_2\log_2\log_2\log_2 N} \le \frac{2}{10 C_5} \cdot \frac{\log_2\log_2\log_2 n_0}{\log_2\log_2\log_2\log_2 n_0} < \frac{19}{84 C_5} \cdot \frac{\log_2\log_2\log_2 n_0}{\log_2\log_2\log_2\log_2 n_0} < \frac{\ell_3}{4 C_5 \ell_4}.$$
Taking floors and combining with $\chi_0(n_0) \ge 3$ gives
$$\chi(N) = \max\!\left\{3,\; \left\lfloor c_* \cdot \frac{\log_2\log_2\log_2 N}{\log_2\log_2\log_2\log_2 N} \right\rfloor\right\} \le \left\lfloor \frac{\ell_3}{4 C_5 \ell_4} \right\rfloor = \chi_0(n_0).$$
Consequently, for every $3\text{-}\mathrm{SAT}$ formula $\varphi$ of size $n_0 \ge N_0$:
- if $\varphi \in 3\text{-}\mathrm{SAT}$, then $\chi(H) \le 2$;
- if $\varphi \notin 3\text{-}\mathrm{SAT}$, then $\chi(H) > \chi_0(n_0) \ge \chi(N)$.

Suppose for contradiction that a deterministic polynomial-time algorithm $\mathcal{A}$ colors every $2$-colorable $3$-uniform hypergraph on $N$ vertices with at most $\chi(N)$ colors. Given any $3\text{-}\mathrm{SAT}$ formula $\varphi$ of size $n_0$: if $n_0 < N_0$, decide $\varphi$ by brute force in $O(1)$ time; if $n_0 \ge N_0$, compute the integer $\chi_0(n_0) = \lfloor \ell_3 / (4 C_5 \ell_4) \rfloor$ in $O(\log n_0)$ bit operations, construct $H$ on $N = n_0^{C_{\mathrm{size}}}$ vertices in deterministic $\mathrm{poly}(n_0)$ time, run $\mathcal{A}(H)$, and accept iff $\mathcal{A}(H)$ returns a valid proper coloring of $H$ using at most $\chi_0(n_0)$ distinct colors (checked in deterministic time $O(|V(H)| + |E(H)|) = \mathrm{poly}(n_0)$ without evaluating any transcendental logarithms). By Completeness ($\varphi \in 3\text{-}\mathrm{SAT} \implies \mathcal{A}(H)$ properly colors $H$ with at most $\chi(N) \le \chi_0(n_0)$ colors) and Soundness ($\varphi \notin 3\text{-}\mathrm{SAT} \implies \chi(H) > \chi_0(n_0)$, so no proper $\chi_0(n_0)$-coloring exists), this decides $3\text{-}\mathrm{SAT}$ in deterministic polynomial time, contradicting $\mathrm{P} \neq \mathrm{NP}$. $\blacksquare$

---

## 7. Verification Artifact Summary

The companion pure-stdlib exact verification script [`verify.py`](verify.py) (zero floating-point, complex, true-division `/`, or negative-exponent operations) independently verifies every finite, algebraic, spectral, and combinatorial pillar of this proof:
1. **Suite 1 (Simplex Margin & General Position — Lemmas 2.2 & 2.3):** Exact integer simplex inner-product identities and margin inequality $\max_t \langle p_t, v \rangle^2 \ge \delta_D^2$ for $D = 1, \dots, 6$, plus an explicit exact rational general-position placement inside $\delta_D/2$-balls verified via exact determinant nonsingularity of all $(D+1)$-subsets.
2. **Suite 2 (Forbidden-Union Kneser Chromatic Bound — Theorem 2.1 & Corollary 2.4):** Exact branch-and-bound / DSATUR graph chromatic number computation verifying $\chi(KG(n, k)[\mathcal{U}]) \ge \min(d+2, q-1)$ across boundary and tight cases (including multi-family $r = 2$ Corollary 2.4).
3. **Suite 3 (Lazy Margulis–Gabber–Galil Expander & Square Padding — Lemma 3.3):** Exact integer proof of $5\sqrt{2}/8 < 9/10$, exact Taylor-series `Fraction` proof of $2^{80} < e^{56}$, exhaustive square-padding check $D \le \lceil\sqrt{D}\rceil^2 \le 3D$ for $D \in [1, 10000]$, and exact rational $LDL^T$ positive-semidefiniteness certificates proving $0 \preceq W_m^{(1)}|_{\mathbf{1}^\perp} \preceq \frac{19}{20} I|_{\mathbf{1}^\perp}$ for $m = 1, \dots, 6$.
4. **Suite 4 (Degree Reduction, Side Flipping, Fortification & Collision Mixing — Lemmas 3.4, 3.5, 3.6):** Exact end-to-end execution of Lemmas 3.4, 3.5, and 3.6 on concrete SAT and UNSAT Projection Label Cover instances, exact `Fraction` $LDL^T$ certificate of the spectral contraction $\|Pf\|_{\pi_{R_3}}^2 \le 3\lambda_H^2 \|f\|_{\mathrm{Unif}}^2$, and exhaustive exact `Fraction` check of the Collision Expander Mixing Bound over all $(2^9 - 1)^2 = 261{,}121$ subset pairs.
5. **Suite 5 (Layered Projection PCP, 3-Uniform Hypergraph, & Greedy Multi-Color Decoder — Lemmas 4.1, 5.1 & Theorem 5.2):** Exact end-to-end construction of $\Psi''^*$ and $H$ on finite SAT vs UNSAT instances verifying strict $3$-uniformity, exact $2$-colorability on SAT, non-$2$-colorability on UNSAT, and exact greedy multi-color active-set packing decoding.
6. **Suite 6 (Asymptotic Parameter Accounting — Section 6):** Exact integer/`Fraction` verification of every numerical inequality in Section 6 ($273\varepsilon_0 < \frac{1}{2}\varepsilon^*(\chi)$, $57600\chi^3(\chi+1)^3 < \chi^{18}$, degree exponents, $C_5$ dominance, $2^{t^{1/4}} \le 2^{-14} \cdot 2^t$ for $t \ge 16$, monotonicity of $\chi(N) = \max\{3, \lfloor\cdots\rfloor\}$, and the bit-length ratio $\frac{2}{10} < \frac{1}{4}\cdot\frac{19}{21}$ certifying $\chi(N) \le \chi_0(n_0)$).
