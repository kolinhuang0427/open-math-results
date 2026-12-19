# $\mathsf{NP}^{\mathsf{PP}}$-Completeness of `BI-BeneficialSplit`, `SSI-BeneficialSplit`, `BI-3-BeneficialSplit`, and `SSI-3-BeneficialSplit` (`arXiv:1303.1691` / *JAIR* 2014)

## 1. Definitions and Main Theorem

A **weighted voting game (WVG)** $\mathcal{G} = (w_1, \dots, w_n;\, q)$ consists of nonnegative integer weights $w_1, \dots, w_n \ge 0$ (encoded in **binary**) and an integer quota $q$ satisfying $0 < q \le w(N)$, where $N = \{1, \dots, n\}$ and $w(C) := \sum_{h \in C} w_h$. The **probabilistic (Penrose–)Banzhaf index** and **Shapley–Shubik index** of player $i \in N$ are
$$\mathrm{BI}(\mathcal{G}, i) := \frac{1}{2^{n-1}} \sum_{C \subseteq N \setminus \{i\}} \mathbf{1}\bigl[w(C) < q \le w(C) + w_i\bigr],$$
$$\mathrm{SSI}(\mathcal{G}, i) := \frac{1}{n!} \sum_{C \subseteq N \setminus \{i\}} |C|!\,(n - 1 - |C|)!\,\mathbf{1}\bigl[w(C) < q \le w(C) + w_i\bigr].$$
For a split of player $i$ into $m \ge 2$ identities $i_1, \dots, i_m$ with nonnegative integer weights $u = (u_1, \dots, u_m) \in \mathbb{Z}_{\ge 0}^m$ summing to $w_i$, let $\mathcal{G}_{i \div m}(u)$ denote the resulting $(n + m - 1)$-player WVG (with quota $q$ unchanged).

For $\mathrm{PI} \in \{\mathrm{BI}, \mathrm{SSI}\}$:
- **$\mathrm{PI}\text{-}3\text{-}\mathrm{BeneficialSplit}$:** Given $(\mathcal{G}, i)$, is there $u = (u_1, u_2, u_3) \in \mathbb{Z}_{\ge 0}^3$ with $u_1 + u_2 + u_3 = w_i$ such that $\sum_{h=1}^3 \mathrm{PI}(\mathcal{G}_{i \div 3}(u), i_h) > \mathrm{PI}(\mathcal{G}, i)$?
- **$\mathrm{PI}\text{-}\mathrm{BeneficialSplit}$:** Given $(\mathcal{G}, i, m)$ with $m \ge 2$ (encoded in unary, matching Rey–Rothe `arXiv:1303.1691v1` Theorem 3.8), is there $u \in \mathbb{Z}_{\ge 0}^m$ with $\sum_{h=1}^m u_h = w_i$ such that $\sum_{h=1}^m \mathrm{PI}(\mathcal{G}_{i \div m}(u), i_h) > \mathrm{PI}(\mathcal{G}, i)$?

**Theorem 1.** *All four problems — $\mathrm{BI}\text{-}3\text{-}\mathrm{BeneficialSplit}$, $\mathrm{BI}\text{-}\mathrm{BeneficialSplit}$, $\mathrm{SSI}\text{-}3\text{-}\mathrm{BeneficialSplit}$, and $\mathrm{SSI}\text{-}\mathrm{BeneficialSplit}$ — are **$\mathsf{NP}^{\mathsf{PP}}$-complete under polynomial-time many-one reductions**, via a single strictly-positive-weight WVG reduction $(\mathcal{G}, i, 3)$. The hardness holds identically if split weights are restricted to strictly positive integers $u_h \ge 1$.*

This completely resolves the $\mathsf{NP}^{\mathsf{PP}}$-completeness open question of Rey and Rothe (`arXiv:1303.1691v1`, §4, lines 1473–1478; *JAIR* 50:573–601, 2014, DOI `10.1613/jair.4293`, Remark 4.8 p. 587 & §6 pp. 597–598) for both power indices.

---

## 2. Membership in $\mathsf{NP}^{\mathsf{PP}}$

Given $(\mathcal{G}, i, m)$ (with $m = 3$ for $\mathrm{PI}\text{-}3\text{-}\mathrm{BeneficialSplit}$), nondeterministically guess $u = (u_1, \dots, u_m) \in \mathbb{Z}_{\ge 0}^m$ (each $u_h \le w_i$ fits in $\mathrm{poly}(|\mathcal{G}|)$ bits) and verify $\sum_{h=1}^m u_h = w_i$.
- For $\mathrm{PI} = \mathrm{BI}$: $\sum_{h=1}^m \mathrm{BI}(\mathcal{G}_{i \div m}(u), i_h) > \mathrm{BI}(\mathcal{G}, i) \iff \sum_{h=1}^m \mathrm{rawBI}(\mathcal{G}_{i \div m}(u), i_h) > 2^{m-1}\,\mathrm{rawBI}(\mathcal{G}, i)$, where $\mathrm{rawBI}(\mathcal{G}, h) := 2^{|N|-1}\,\mathrm{BI}(\mathcal{G}, h) \in \mathsf{\#P}$.
- For $\mathrm{PI} = \mathrm{SSI}$: $\sum_{h=1}^m \mathrm{SSI}(\mathcal{G}_{i \div m}(u), i_h) > \mathrm{SSI}(\mathcal{G}, i) \iff \sum_{h=1}^m \mathrm{rawSSI}(\mathcal{G}_{i \div m}(u), i_h) > \bigl(\prod_{r=1}^{m-1} (n + r)\bigr)\,\mathrm{rawSSI}(\mathcal{G}, i)$, where $\mathrm{rawSSI}(\mathcal{G}, h) := |N|!\,\mathrm{SSI}(\mathcal{G}, h) \in \mathsf{\#P}$.

(Since $\mathsf{\#P}$ is closed under polynomial addition and polynomial-time computable nonnegative integer multiplication, comparing two $\mathsf{\#P}$ functions lies in $\mathsf{PP}$; see Rey–Rothe `1303.1691` §3.) Hence all four problems lie in $\mathsf{NP}^{\mathsf{PP}}$.

*(In the many-one reduction below, we output $m = 3$ for $\mathrm{PI}\text{-}\mathrm{BeneficialSplit}$, proving $\mathsf{NP}^{\mathsf{PP}}$-completeness simultaneously for both $m = 3$ and general $m$.)*

---

## 3. Exact Step Identities for $3$-Splits (`BI` and `SSI`)

For any $u = (u_1, u_2, u_3) \in \mathbb{Z}_{\ge 0}^3$ with $u_1 + u_2 + u_3 = w_i$, define for each integer $r \in \mathbb{Z}$:
$$\mathrm{edges}(u, r) := \sum_{h=1}^3 \#\bigl\{T \subseteq \{1,2,3\} \setminus \{h\} : u(T) < r \le u(T) + u_h\bigr\},$$
where $u(T) := \sum_{h \in T} u_h$. Writing $\rho(r) := \#\{C \subseteq N \setminus \{i\} : w(C) = q - r\}$ and noting that for $r \le 0$ or $r > w_i$ neither player $i$ nor any $i_h$ can be pivotal, we obtain
$$\Delta_{\mathrm{BI}}(u) := 2^{n+1}\Bigl(\sum_{h=1}^3 \mathrm{BI}(\mathcal{G}_{i \div 3}(u), i_h) - \mathrm{BI}(\mathcal{G}, i)\Bigr) = \sum_{r=1}^{w_i} \rho(r)\,\bigl(\mathrm{edges}(u, r) - 4\bigr). \tag{1}$$
Since $\mathrm{edges}(u, r)$ is symmetric in $(u_1, u_2, u_3)$, assume WLOG $0 \le u_1 \le u_2 \le u_3$.

**Lemma 1 (Exact `BI` and `SSI` Identities).** *Let $W_0 \ge 1$, $u = (u_1, u_2, u_3) \in \mathbb{Z}_{\ge 0}^3$ with $u_1 + u_2 + u_3 = W_0$, and $j \in \{0, 1, \dots, W_0 - 1\}$. Define $g_j(u) := \sum_{h=1}^3 \bigl(\mathbf{1}[j \ge u_h] - \mathbf{1}[j \ge W_0 - u_h]\bigr)$. Then:*
1. $\mathrm{edges}(u,\, j + 1) - 4 = g_j(u) - 1$.
2. *For any integer $c \ge 1$, setting $n := 2c + 1$ and $w_0 := c!\,(c+2)!$, $w_1 := (c+1)!\,(c+1)!$, $w_2 := (c+2)!\,c!$, we have:*
   $$\sum_{h=1}^3 \sum_{T \subseteq \{1,2,3\} \setminus \{h\}} w_{|T|}\,\mathbf{1}\bigl[u(T) \le j < u(T) + u_h\bigr] \;-\; (n+2)(n+1)\,c!\,c! \;=\; c!\,c!\,(c+1) \cdot c \cdot \bigl(\mathrm{edges}(u,\, j + 1) - 4\bigr).$$

*Proof.* (1) For each $h \in \{1, 2, 3\}$, let $\{\ell, k\} = \{1, 2, 3\} \setminus \{h\}$. A subset $T \subseteq \{\ell, k\}$ contributes $1$ iff $u(T) \le j < u(T) + u_h$. Since $u_\ell + u_k = W_0 - u_h$ and $W_0 > j$, the four indicators for index $h$ are:
- $T = \emptyset$: $\mathbf{1}[j < u_h]$;
- $T = \{\ell\}$: $\mathbf{1}[j \ge u_\ell] - \mathbf{1}[j \ge W_0 - u_k]$;
- $T = \{k\}$: $\mathbf{1}[j \ge u_k] - \mathbf{1}[j \ge W_0 - u_\ell]$;
- $T = \{\ell, k\}$: $\mathbf{1}[j \ge W_0 - u_h]$.

Summing over $h \in \{1, 2, 3\}$, each $\mathbf{1}[j < u_h]$ appears once, each $\mathbf{1}[j \ge u_h] = 1 - \mathbf{1}[j < u_h]$ appears twice, and each $\mathbf{1}[j \ge W_0 - u_h]$ appears with coefficient $1 - 2 = -1$:
$$\mathrm{edges}(u, j + 1) = 3 + \sum_{h=1}^3 \bigl(\mathbf{1}[j \ge u_h] - \mathbf{1}[j \ge W_0 - u_h]\bigr) = 3 + g_j(u).$$
Subtracting $4$ gives (1). Moreover, the count of $T$ of size $0$ or $2$ contributing is exactly
$$e_{0,2}(u, j + 1) := \sum_{h=1}^3 \bigl(\mathbf{1}[j < u_h] + \mathbf{1}[j \ge W_0 - u_h]\bigr) = \sum_{h=1}^3 \bigl(1 - \mathbf{1}[j \ge u_h] + \mathbf{1}[j \ge W_0 - u_h]\bigr) = 3 - g_j(u).$$

(2) Factor out $c!\,c!\,(c+1) > 0$: we have $w_0 / (c!\,c!\,(c+1)) = c + 2$, $w_1 / (c!\,c!\,(c+1)) = c + 1$, $w_2 / (c!\,c!\,(c+1)) = c + 2$, and $(n+2)(n+1)\,c!\,c! / (c!\,c!\,(c+1)) = (2c+3)(2c+2)/(c+1) = 4c + 6$. Therefore the factored left-hand side equals:
$$(c+1)\,\mathrm{edges}(u, j+1) + e_{0,2}(u, j+1) - (4c+6) = (c+1)(3 + g_j(u)) + (3 - g_j(u)) - (4c+6) = c\,(g_j(u) - 1) = c\,(\mathrm{edges}(u, j+1) - 4). \quad \square$$

**Corollary 1.** *If $n = 2c + 1$ ($c \ge 1$) and every coalition $C \subseteq N \setminus \{i\}$ with $1 \le q - w(C) \le w_i$ has cardinality $|C| = c$, then for every $u = (u_1, u_2, u_3) \in \mathbb{Z}_{\ge 0}^3$ summing to $w_i$:*
$$(2c + 3)!\Bigl(\sum_{h=1}^3 \mathrm{SSI}(\mathcal{G}_{i \div 3}(u), i_h) - \mathrm{SSI}(\mathcal{G}, i)\Bigr) \;=\; c!\,c!\,(c + 1)\cdot c \cdot \Delta_{\mathrm{BI}}(u).$$
*In particular, the sign ($> 0$, $= 0$, $< 0$) of the Shapley–Shubik gain is **identically equal** to the sign of the probabilistic Banzhaf gain for every $3$-split $u$!*

---

## 4. Target Profile and Exact Maximizer Lemma

Fix an instance $\phi(x_1, \dots, x_k, y_1, \dots, y_\ell)$ of **`E-MAJ-3SAT`** (the canonical $\mathsf{NP}^{\mathsf{PP}}$-complete problem; Wagner 1986, Littman–Goldsmith–Mundhenk 1998), with $k \ge 1$ and $\ell \ge 1$:
$$\text{Question:}\quad \exists x \in \{0, 1\}^k \text{ such that } c(x) := \#\bigl\{y \in \{0, 1\}^\ell : \phi(x, y) = 1\bigr\} > 2^{\ell - 1}.$$
For $t \in \{0, 1, \dots, 2^k - 1\}$, write $\mathrm{bits}(t) \in \{0, 1\}^k$ for the $k$-bit binary representation of $t$, and set:
$$D := 2^k, \qquad S := 2D + 2, \qquad W_0 := 12S, \qquad \theta := 2^{\ell - 1}, \qquad p := k + \ell + 10, \qquad H := 2^p.$$
Notice $H = 2^{k + \ell + 10} > 2D \cdot 2^\ell + \theta = 2^{k + \ell + 1} + 2^{\ell - 1}$ and $4S - 1 < W_0$.

Define $\rho_0 : \{0, 1, \dots, W_0 - 1\} \to \mathbb{Z}_{\ge 0}$ as the sum of six nonnegative pieces:
1. **Piece $A$:** $+H$ on every $j \in [2S - D,\; 2S + D]$ ($2D + 1$ points);
2. **Piece $B_1$:** $+H$ on every $j \in [4S - 2D - 1,\; 4S - 1]$ ($2D + 1$ points);
3. **Piece $B_2$:** $+H$ on every $j \in [4S - D - 1,\; 4S - 1]$ ($D + 1$ points);
4. **Piece $C$:** $+H$ at $j = 4S - 1$ ($1$ point);
5. **Piece $\pm$:** $+c(\mathrm{bits}(X - 1))$ at $j = 2S + X$ and at $j = 2S - X$, for each $X \in \{1, \dots, D\}$;
6. **Piece $\mathrm{NEG}$:** $+\bigl((3D + 4)H + \theta\bigr)$ at $j = 0$.

*(Index check: $2S - D = 3D + 4 \ge 10 > 0$, $2S + D = 5D + 4 < 6D + 7 = 4S - 2D - 1$, and $4S - 1 = 8D + 7 < 24D + 24 = W_0$.)*

**Lemma 2 (Exact Extraction Lemma).** *Suppose $w_i = W_0$ and $\rho(j + 1) = \rho_0(j)$ for every $j \in \{0, \dots, W_0 - 1\}$. Then:*
$$\exists u = (u_1, u_2, u_3) \in \mathbb{Z}_{\ge 0}^3,\; u_1 + u_2 + u_3 = W_0 :\; \Delta_{\mathrm{BI}}(u) > 0 \;\Longleftrightarrow\; \exists x \in \{0, 1\}^k :\; c(x) > \theta,$$
*and every witnessing $u$ (up to permutation) has the exact form $u = (2S - t,\, 2S + t,\, 8S)$ for some $t \in \{1, \dots, D\}$ with $c(\mathrm{bits}(t - 1)) > \theta$ (in particular $u_1, u_2, u_3 \ge 1$).*

*Proof.* By symmetry assume $0 \le u_1 \le u_2 \le u_3$.

- **Case $u_1 = 0$:** Then $\mathrm{edges}((0, u_2, u_3), r) = 2\,\mathrm{edges}((u_2, u_3), r)$. For every $r \in [1, W_0]$, $\mathrm{edges}((u_2, u_3), r) = 2$ (for $r \le u_2$: $(\emptyset, 2), (\emptyset, 3)$; for $u_2 < r \le u_3$: $(\emptyset, 3), (\{2\}, 3)$; for $u_3 < r \le W_0$: $(\{2\}, 3), (\{3\}, 2)$). Thus $\mathrm{edges}(u, r) = 4$ identically and $\Delta_{\mathrm{BI}}(u) = 0$.

- **Case $u_1 \ge 1$:** From $u_1 \le u_2 \le u_3$ and $u_1 + u_2 + u_3 = 12S$, we have $u_3 \ge 4S$, $W_0 - u_1 \ge 8S > 4S$, $W_0 - u_2 \ge 6S > 4S$, and $W_0 - u_3 = u_1 + u_2$. Because $\mathrm{supp}(\rho_0) \subseteq [0, 4S - 1]$, Lemma 1(1) simplifies on $[0, 4S - 1]$ to:
  $$g_j(u) = \mathbf{1}[j \ge u_1] + \mathbf{1}[j \ge u_2] - \mathbf{1}[j \ge s] \qquad (0 \le j \le 4S - 1), \tag{2}$$
  where $s := u_1 + u_2$. In particular, $g_0(u) = 0$ (since $1 \le u_1 \le u_2 \le s$), so Piece $\mathrm{NEG}$ contributes exactly $-(3D + 4)H - \theta$; and $g_j(u) - 1 \le 1$ for every $j \in [0, 4S - 1]$.

  Define the non-increasing function
  $$\Phi(x) := \#\bigl(A \cap [x, \infty)\bigr) + \#\bigl(B_1 \cap [x, \infty)\bigr) + \#\bigl(B_2 \cap [x, \infty)\bigr) + \#\bigl(C \cap [x, \infty)\bigr) = \begin{cases} 5D + 4, & x \le 2S - D, \\ 4D + 4 + (2S - x), & 2S - D \le x \le 2S + D + 1, \\ 3D + 3, & 2S + D + 1 \le x \le 4S - 2D - 1, \\ D + 2 + (4S - x), & 4S - 2D - 1 \le x \le 4S - D - 1, \\ 1 + 2(4S - x), & 4S - D - 1 \le x \le 4S - 1, \\ 0, & x \ge 4S. \end{cases}$$
  Since $|A| + |B_1| + |B_2| + |C| = (2D + 1) + (2D + 1) + (D + 1) + 1 = 5D + 4$, the coefficient of $H$ in $\Delta_{\mathrm{BI}}(u)$ is
  $$F_H(u) := \Phi(u_1) + \Phi(u_2) - \Phi(s) - (5D + 4) - (3D + 4) = \Phi(u_1) + \Phi(u_2) - \Phi(s) - (8D + 8).$$

  We check all four ranges of $s = u_1 + u_2$:

  1. **$s \ge 4S$:** Here $\Phi(s) = 0$.
     - If $u_1 \ge 2S - D$ and $u_2 \le 2S + D$, then $\Phi(u_1) + \Phi(u_2) = (8D + 8) + (4S - s) \le 8D + 8$, with equality **iff** $s = 4S$, i.e., $(u_1, u_2, u_3) = (2S - t,\, 2S + t,\, 8S)$ for some $t := 2S - u_1 \in \{0, 1, \dots, D\}$.
     - Otherwise either $u_1 \le 2S - D - 1$ (so $u_2 = s - u_1 \ge 2S + D + 1$) or $u_2 \ge 2S + D + 1$; in both cases $\Phi(u_2) \le 3D + 3$ and $\Phi(u_1) \le 5D + 4$, giving $\Phi(u_1) + \Phi(u_2) \le 8D + 7$, hence $F_H(u) \le -1$.

  2. **$4S - D \le s \le 4S - 1$:** Put $\tau := 4S - s \in [1, D]$, so $\Phi(s) = 2\tau + 1$.
     - If $u_2 \ge 2S + D + 1$: $\Phi(u_1) + \Phi(u_2) - \Phi(s) \le (5D + 4) + (3D + 3) - 3 = 8D + 4 < 8D + 8$.
     - If $u_1 \le 2S - D - 1$ and $u_2 \le 2S + D$: then $u_2 = 4S - \tau - u_1 \ge 2S + D + 1 - \tau \ge 2S + 1 > 2S - D$, so $\Phi(u_2) = 4D + 4 + 2S - u_2 \le 3D + 3 + \tau$, giving $(5D + 4) + (3D + 3 + \tau) - (2\tau + 1) = 8D + 6 - \tau < 8D + 8$.
     - If $u_1 \ge 2S - D$ and $u_2 \le 2S + D$: $(8D + 8 + \tau) - (2\tau + 1) = 8D + 7 - \tau \le 8D + 6 < 8D + 8$.
     Thus $F_H(u) \le -2$.

  3. **$4S - 2D - 1 \le s \le 4S - D - 1$:** Put $\tau := 4S - s \in [D + 1, 2D + 1]$, so $\Phi(s) = D + 2 + \tau$.
     - If $u_2 \ge 2S + D + 1$: $(5D + 4) + (3D + 3) - (2D + 3) = 6D + 4 < 8D + 8$.
     - If $u_1 \le 2S - D - 1$ and $u_2 \le 2S - D$: then $s \le 4S - 2D - 1$ forces $s = 4S - 2D - 1$ ($\Phi(s) = 3D + 3$), giving $2(5D + 4) - (3D + 3) = 7D + 5 < 8D + 8$.
     - If $u_1 \le 2S - D - 1$ and $2S - D \le u_2 \le 2S + D$: $u_2 \ge 2S + D + 1 - \tau$ gives $\Phi(u_2) \le 3D + 3 + \tau$, so $(5D + 4) + (3D + 3 + \tau) - (D + 2 + \tau) = 7D + 5 < 8D + 8$.
     - If $u_1 \ge 2S - D$ and $u_2 \le 2S + D$: $(8D + 8 + \tau) - (D + 2 + \tau) = 7D + 6 < 8D + 8$.
     Thus $F_H(u) \le -2$.

  4. **$s \le 4S - 2D - 2$:** Here $\Phi(s) \ge 3D + 3$, so $\Phi(u_1) + \Phi(u_2) - \Phi(s) \le 2(5D + 4) - (3D + 3) = 7D + 5 < 8D + 8$, hence $F_H(u) \le -3$.

  Finally, if $F_H(u) \le -1$, then because $g_j(u) - 1 \le 1$ on $[1, 4S - 1]$ and $g_0(u) - 1 = -1$,
  $$\Delta_{\mathrm{BI}}(u) \le -H + 2\sum_{X=1}^D c(\mathrm{bits}(X - 1)) - \theta \le -H + 2D \cdot 2^\ell < 0.$$
  If $F_H(u) = 0$, then $(u_1, u_2, u_3) = (2S - t,\, 2S + t,\, 8S)$ for some $t \in \{0, 1, \dots, D\}$. By (2), for every $X \in \{1, \dots, D\}$,
  $$(g_{2S + X}(u) - 1) + (g_{2S - X}(u) - 1) = \mathbf{1}[X \ge t] + \bigl(\mathbf{1}[X \le t] - 1\bigr) = \mathbf{1}[X = t].$$
  Therefore $\Delta_{\mathrm{BI}}(u) = -\theta < 0$ if $t = 0$, and $\Delta_{\mathrm{BI}}(u) = c(\mathrm{bits}(t - 1)) - \theta$ if $t \in \{1, \dots, D\}$. The lemma follows. $\square$

---

## 5. Exact Constant-Cardinality Realization of $\rho_0$ in a Polynomial-Size WVG

1. **Parsimonious Tseitin 3-CNF $\Psi$:**
   Set $r_j := k + 6$ (so $W_0 = 24 \cdot 2^k + 24 < 64 \cdot 2^k = 2^{r_j}$ for all $k \ge 1$), $B_0 := 2^{r_j}$, and $p' := p + k + 4$ (so $M_{\mathrm{neg}} := (3D + 4)H + \theta < (8 \cdot 2^k)H = 2^{p+k+3} < 2^{p'}$). On inputs $b \in \{0, 1\}^3$ (branch index $0, \dots, 7$), $j \in \{0, 1\}^{r_j}$ ($0 \le j < B_0$), $y \in \{0, 1\}^\ell$, and $z' \in \{0, 1\}^{p'}$ ($0 \le z' < 2^{p'}$), let $C_\Psi(b, j, y, z')$ be the polynomial-size Boolean circuit accepting iff one of the following seven mutually exclusive branches holds:
   - $b = 0$: $2S + 1 \le j \le 2S + D$, $\phi(\mathrm{bits}(j - 2S - 1), y) = 1$, and $z' = 0$;
   - $b = 1$: $2S - D \le j \le 2S - 1$, $\phi(\mathrm{bits}(2S - j - 1), y) = 1$, and $z' = 0$;
   - $b = 2$: $2S - D \le j \le 2S + D$, $y = 0^\ell$, and $z' < H = 2^p$;
   - $b = 3$: $4S - 2D - 1 \le j \le 4S - 1$, $y = 0^\ell$, and $z' < H = 2^p$;
   - $b = 4$: $4S - D - 1 \le j \le 4S - 1$, $y = 0^\ell$, and $z' < H = 2^p$;
   - $b = 5$: $j = 4S - 1$, $y = 0^\ell$, and $z' < H = 2^p$;
   - $b = 6$: $j = 0$, $y = 0^\ell$, and $z' < M_{\mathrm{neg}} = (3D + 4)H + \theta$.
   (Branch $b = 7$ always rejects.)

   Applying the standard **Tseitin transformation** to $C_\Psi$ (and removing any tautological clauses / duplicate literals inside clauses) yields a polynomial-size 3-CNF $\Psi(b, j, y, z', \mathrm{aux})$ with $V$ variables $v_1, \dots, v_V$ and $K$ clauses $C_1, \dots, C_K$ (each having $1$–$3$ distinct variables) such that every satisfying assignment to $(b, j, y, z')$ extends to a **unique** assignment of $\mathrm{aux}$. Thus for every $j \in \{0, \dots, W_0 - 1\}$,
   $$\#\bigl\{(b, y, z', \mathrm{aux}) : \Psi(b, \mathrm{bits}(j), y, z', \mathrm{aux}) = 1\bigr\} = \rho_0(j).$$

2. **Low-$j$, high-base-$7$, constant-cardinality WVG construction:**
   Set $c := V + 2K$. Use $V + 3K$ base-$7$ columns scaled by $B_0$: columns $0, \dots, V - 1$ for variables, columns $V, \dots, V + K - 1$ for clauses, and columns $V + K, \dots, V + 3K - 1$ for slack-pair selectors (two selector columns $S_{c', 1}, S_{c', 2}$ per clause $C_{c'}$). Create $2c = 2V + 4K$ environment players plus player $i$ (so $n = 2c + 1$):
   - For each variable $v_a$ ($1 \le a \le V$): create two players with weights $t_a$ (for $v_a = 1$) and $f_a$ (for $v_a = 0$), each equal to
     $$B_0 \cdot \Bigl(7^{a - 1} + \sum_{\substack{1 \le c' \le K \\ C_{c'} \text{ satisfied by this literal}}} 7^{V + c' - 1}\Bigr),$$
     plus **$+2^d$ added to $f_{j_d}$** whenever $v_a$ is the $d$-th bit $j_d$ of $j$ ($0 \le d < r_j$, so $j = \sum_{d=0}^{r_j - 1} j_d 2^d$).
   - For each clause $C_{c'}$ ($1 \le c' \le K$): create two pairs of slack players (4 players total):
     - $s_{c',1}^0 := B_0 \cdot 7^{V + K + 2(c' - 1)}$ and $s_{c',1}^1 := B_0 \cdot \bigl(7^{V + K + 2(c' - 1)} + 1 \cdot 7^{V + c' - 1}\bigr)$;
     - $s_{c',2}^0 := B_0 \cdot 7^{V + K + 2(c' - 1) + 1}$ and $s_{c',2}^1 := B_0 \cdot \bigl(7^{V + K + 2(c' - 1) + 1} + 2 \cdot 7^{V + c' - 1}\bigr)$.

   Set
   $$q_0 := \sum_{a=0}^{V-1} 1 \cdot 7^a + \sum_{c'=0}^{K-1} 4 \cdot 7^{V + c'} + \sum_{d=0}^{2K-1} 1 \cdot 7^{V + K + d}, \qquad q := (q_0 + 1) B_0, \qquad w_i := W_0.$$
   **Check validity $0 < q \le w(N)$:** Every variable and selector column sums across all players to $2 > 1$, and every clause column sums to at least $1 + 1 + 2 = 4$ (in fact, $\ge 4$ for every nonempty clause, and strictly $> q_0$ overall because $V \ge 1$ has digit $2 > 1$ in column $0$!), while the low part sums to $B_0 - 1$. Thus $w(N) \ge (q_0 + 1) B_0 + (B_0 - 1) + W_0 > q > 0$ — **with strictly positive weights and zero padding players**! All weights and $q$ have $O(V + K + r_j) = \mathrm{poly}(|\phi|)$ bits, constructed in polynomial time.

3. **Exactness of $\rho(r)$ and constant coalition cardinality $|C| = c$:**
   For any coalition $C \subseteq N \setminus \{i\}$, write $w(C) = Q_C \cdot B_0 + L_C$, where $L_C := \sum_{d : f_{j_d} \in C} 2^d \in [0, B_0 - 1]$ (zero carry into $B_0$!). Since $1 \le W_0 < B_0$:
   - If $Q_C \le q_0 - 1$, then $q - w(C) = (q_0 + 1 - Q_C) B_0 - L_C \ge 2 B_0 - (B_0 - 1) = B_0 + 1 > W_0$.
   - If $Q_C \ge q_0 + 1$, then $q - w(C) \le 0 < 1$.

   Therefore $1 \le q - w(C) \le W_0$ holds **if and only if** $Q_C = q_0$ and $B_0 - L_C \in \{1, \dots, W_0\}$.
   - In base $7$, every variable and selector column sums across all players to $2 < 7$, and every clause column sums to at most $3 + 1 + 2 = 6 < 7$ (zero carries anywhere!). Hence $Q_C = q_0$ holds iff:
     1. $C$ contains **exactly one** of $\{t_a, f_a\}$ for every $a \in \{1, \dots, V\}$, defining a unique assignment $\alpha = (b, j', y, z', \mathrm{aux})$;
     2. $C$ contains **exactly one** of $\{s_{c',1}^0, s_{c',1}^1\}$ and **exactly one** of $\{s_{c',2}^0, s_{c',2}^1\}$ for every $c' \in \{1, \dots, K\}$ (choosing a unique slack sum in $\{0, 1, 2, 3\}$); and
     3. for every clause $C_{c'}$, the count of literals satisfied by $\alpha$ plus the chosen slack sum equals $4$ — which has a **unique** solution iff $\alpha$ satisfies at least $1$ literal of $C_{c'}$.
   - Under (1)–(2), **every** such coalition $C$ has **exact cardinality $|C| = V + 2K = c$** (with $n - 1 = 2c$), and $L_C = \sum_{d=0}^{r_j - 1} (1 - j'_d) 2^d = (B_0 - 1) - j'$, so $q - w(C) = B_0 - L_C = j' + 1$.

   Hence $\rho(j + 1) = \rho_0(j)$ for every $j \in \{0, \dots, W_0 - 1\}$ with **zero spurious coalitions in $[1, W_0]$**, and every contributing coalition has exact size $c = (n - 1)/2$. By Lemma 2, equation (1), and Corollary 1, the single output instance $(\mathcal{G}, i)$ (resp. $(\mathcal{G}, i, 3)$) is a YES instance of **both** $\mathrm{BI}$- and $\mathrm{SSI}$-$\mathrm{BeneficialSplit}$ (for $m = 3$ and for general $m$ part of input) **if and only if** $\phi$ is a YES instance of `E-MAJ-3SAT`. $\blacksquare$

---

## 6. What Is Not Established

- $\mathsf{NP}^{\mathsf{PP}}$-completeness of $\mathrm{BI}\text{-}m\text{-}\mathrm{BeneficialSplit}$ or $\mathrm{SSI}\text{-}m\text{-}\mathrm{BeneficialSplit}$ for fixed $m \ge 4$ (with binary weights), of $\mathrm{SSI}\text{-}2\text{-}\mathrm{BeneficialSplit}$ (binary weights; $\mathsf{PP}$-hard and in $\mathsf{NP}^{\mathsf{PP}}$, whereas $\mathrm{BI}\text{-}2\text{-}\mathrm{BeneficialSplit}$ is always NO), and of $\mathrm{BI}$-/$\mathrm{SSI}$-$\mathrm{BeneficialSplit}$ when $m$ is encoded in **binary** (upper bound noted open in *JAIR* 2014 Remark 4.8).
- Beneficial merging and splitting for the **normalized** Banzhaf index (`arXiv:1303.1691` line 1491; see sibling `targets/rey-rothe-2013-nbi-merge-pp`).
- Lean formalization and independent peer review (verified with exact integer arithmetic by `verify.py`).
