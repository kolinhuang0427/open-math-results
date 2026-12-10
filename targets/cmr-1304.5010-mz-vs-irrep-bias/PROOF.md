# Complete Characterization of Representation-Theoretic vs. Meka–Zuckerman $\varepsilon$-Biased Sets over $G^n$

**Target:** `targets/cmr-1304.5010-mz-vs-irrep-bias`  
**Primary Sources:**
- Sixia Chen, Cristopher Moore, and Alexander Russell, *"Small-Bias Sets for Nonabelian Groups: Derandomizing the Alon-Roichman Theorem"*, `arXiv:1304.5010v4` (April 30, 2013), `eps-biased-groups.tex` §1 (L118–168); conference version *"Small-Bias Sets for Nonabelian Groups"*, in *Approximation, Randomization, and Combinatorial Optimization. Algorithms and Techniques (APPROX/RANDOM 2013)*, LNCS 8096, pp. 436–451, Springer, 2013, `DOI:10.1007/978-3-642-40328-6_31` (`CMR13`).
- Raghu Meka and David Zuckerman, *"Small-Bias Spaces for Group Products"*, in *Approximation, Randomization, and Combinatorial Optimization. Algorithms and Techniques (APPROX/RANDOM 2009)*, LNCS 5687, pp. 658–672, Springer, 2009, `DOI:10.1007/978-3-642-03685-9_49`, Definition 1.1 and Remark p. 2 (`MZ09`).

---

## Executive Summary

Chen, Moore, and Russell (`CMR13`, §1) and Meka and Zuckerman (`MZ09`, §1) both observe that over direct powers $G^n$ of a finite group $G$, there is no obvious general relationship in either direction between:
1. **Representation-theoretic (CMR) $\varepsilon$-bias:**
   $$\beta_{\mathrm{rep}}(\mu) := \max_{\rho \in \widehat{G^n} \setminus \{\mathbf{1}\}} \left\| \mathbb{E}_{\mathbf{g} \sim \mu}[\rho(\mathbf{g})] \right\|_{\mathrm{op}},$$
2. **Meka–Zuckerman (MZ) $\varepsilon$-bias** for ordered group products $\mathbf{g}^{\mathbf{b}} := g_1^{b_1} g_2^{b_2} \cdots g_n^{b_n}$:
   $$\beta_{\mathrm{MZ}}(\mu) := \max_{\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\}} \max_{h \in G} \left| \Pr_{\mathbf{g} \sim \mu}[\mathbf{g}^{\mathbf{b}} = h] - \frac{1}{|G|} \right|.$$

We completely resolve the general relationship between $\beta_{\mathrm{rep}}$ and $\beta_{\mathrm{MZ}}$ in **both directions**, for **every** finite group $G$ and **every** integer $n \ge 1$, giving exact sharp constants and distinguishing duplicate-free subsets $S \subseteq G^n$ (as in `CMR13`), finite multisets/distributions $\mu \in \mathcal{P}(G^n)$ (as in `MZ09`), and small polynomial-size sets of size $O_G(n / \varepsilon^2)$.

### Complete Regime Classification

| Regime | Direction 1: $\beta_{\mathrm{rep}} \implies \beta_{\mathrm{MZ}}$ | Direction 2: $\beta_{\mathrm{MZ}} \implies \beta_{\mathrm{rep}}$ |
|---|---|---|
| $\|G\| = 1$ | Trivial ($\beta_{\mathrm{rep}} = \beta_{\mathrm{MZ}} = 0$) | Trivial ($\beta_{\mathrm{rep}} = \beta_{\mathrm{MZ}} = 0$) |
| $n = 1$, any $\|G\| \ge 2$ | **YES:** $\beta_{\mathrm{MZ}} \le (1 - \frac{1}{\|G\|}) \beta_{\mathrm{rep}}$ (exact max ratio; Prop. 1.2) | **YES:** $\beta_{\mathrm{rep}} \le \min\!\left(2\lfloor \frac{\|G\|}{2}\rfloor,\, \frac{\|G\|}{\sqrt{d_{\min}(G)}}\right)\beta_{\mathrm{MZ}}$ (Prop. 1.2) |
| $G \cong \mathbb{Z}_2$, all $n \ge 1$ | **YES (exact):** $\beta_{\mathrm{MZ}} = \frac{1}{2}\beta_{\mathrm{rep}}$ (Prop. 1.2) | **YES (exact):** $\beta_{\mathrm{rep}} = 2\beta_{\mathrm{MZ}}$ (Prop. 1.2) |
| $G$ abelian, $\|G\| \ge 3$, $n \ge 2$ | **YES (uniform in $n$):** $\beta_{\mathrm{MZ}} \le (1 - \frac{1}{\|G\|})\beta_{\mathrm{rep}}$ (Thm. 2.2) | **NO (fails at $\beta_{\mathrm{MZ}} = 0$):** duplicate-free subset $S \subseteq G^n$ with $\beta_{\mathrm{MZ}}(S) = 0$ and $\beta_{\mathrm{rep}}(S) \ge \frac{1}{\sqrt{2}}$ (Thm. 3.2 & Rem. 3.2) |
| $G$ nonabelian, $n \ge 2$ | **Fixed $n$: YES with exact exponential factor** $\max_{\mu \neq U} \frac{\beta_{\mathrm{MZ}}(\mu)}{\beta_{\mathrm{rep}}(\mu)} = \frac{1}{\|G\|}\sum_{\sigma \neq \mathbf{1}} d_\sigma^{n+1}$ (Thm. 2.2). **Uniform in $n$ (or $\mathrm{poly}(n)$): NO!** Exact limiting supremum $\lim_{\varepsilon \to 0^+} \sup_{n, \beta_{\mathrm{rep}} \le \varepsilon} \beta_{\mathrm{MZ}} = \frac{\|[G,G]\|-1}{\|G\|} > 0$, attained by duplicate-free subset $S_R \subseteq G^n$ with $\beta_{\mathrm{rep}}(S_R) \le d_{\min}^{\mathrm{nonab}}(G)^{-(n-1)} \le 2^{-(n-1)}$ (Thm. 2.3; small subsets of size $O(\frac{n\log\|G\|}{\varepsilon^2})$ in Cor. 2.4). | **NO (fails at $\beta_{\mathrm{MZ}} = 0$ for every $n \ge 2$):** (2A) CFSG-free duplicate-free subset $S^{(n)} \subseteq G^n$ with $\beta_{\mathrm{MZ}}(S^{(n)}) = 0$, $\beta_{\mathrm{rep}}(S^{(n)}) \ge \frac{1}{\|G\|-1}$ (Thm. 3.2; small sets $T = S \times W$ of size $O_G(n/\varepsilon^2)$ in Cor. 3.3); (2B) **any-order** $\beta_{\mathrm{MZ}}^{\mathrm{any}} = 0$ distribution with $\beta_{\mathrm{rep}} \ge \frac{1}{4 d_{\rho_1} d_{\rho_2}}$ (Thm. 3.4); (2C) square-diagonal multiset $w_D$ with $\beta_{\mathrm{MZ}} = 0$ and $\beta_{\mathrm{rep}} \ge \frac{\|G\|(\|\mathrm{Sq}(G)\|-1)}{(3\|G\|-2\|\mathrm{Sq}(G)\|)(\|G\|-1)}$ (Thm. 3.5; e.g., $> \frac{88}{177}$ on $A_5$). |

In particular, **both implications fail completely** in the asymptotic regime ($G$ fixed finite nonabelian, $n \to \infty$):
- **Direction 1 fails exponentially in $n$:** $\beta_{\mathrm{rep}}(S)$ can be as small as $d_{\min}^{\mathrm{nonab}}(G)^{-(n-1)} \le 2^{-(n-1)}$ (on a duplicate-free subset $S_R \subseteq G^n$, and on small subsets $S' \subseteq S_R$ of size $O((n\log |G|)/\varepsilon^2)$) while $\beta_{\mathrm{MZ}}(S) = \frac{|[G,G]| - 1}{|G|}$ stays bounded away from $0$ (achieving the exact universal ceiling $1 - \frac{1}{|G|}$ for every perfect/simple nonabelian group). Direction 1 holds uniformly in $n$ **if and only if** $G$ is abelian.
- **Direction 2 fails already at $\varepsilon = 0$ and $n = 2$:** for every finite group $G$ of order $|G| \ge 3$ and every $n \ge 2$, there exist duplicate-free subsets $S^{(n)} \subseteq G^n$ with **exact** $\beta_{\mathrm{MZ}}(S^{(n)}) = 0$ and $\beta_{\mathrm{rep}}(S^{(n)}) \ge \frac{1}{|G|-1}$ (and distributions with exact **any-order** $\beta_{\mathrm{MZ}}^{\mathrm{any}} = 0$). Direction 2 holds for all $n \ge 1$ **if and only if** $|G| \le 2$.

---

## 1. Definitions, Notation, and Boundary Cases

Let $G$ be a finite group with identity element $1 = 1_G$, commutator subgroup $[G, G] \trianglelefteq G$, and abelianization $G^{\mathrm{ab}} := G / [G, G]$. Let $\widehat{G}$ denote a fixed complete set of pairwise non-isomorphic irreducible unitary representations $\sigma : G \to \mathrm{U}(d_\sigma)$, where $\mathbf{1} \in \widehat{G}$ is the trivial $1$-dimensional representation, $d_\sigma := \dim(\sigma)$, and $\chi_\sigma(g) := \operatorname{tr}(\sigma(g))$ is its character. For $|G| \ge 2$, set
$$d_{\min}(G) := \min_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma, \qquad d_{\max}(G) := \max_{\sigma \in \widehat{G}} d_\sigma,$$
and when $G$ is nonabelian, set
$$d_{\min}^{\mathrm{nonab}}(G) := \min\{ d_\sigma : \sigma \in \widehat{G},\, d_\sigma \ge 2 \} \ge 2.$$
Note that $d_{\min}^{\mathrm{nonab}}(G)$ is well-defined for every nonabelian finite group $G$, since $\sum_{\sigma \in \widehat{G}} d_\sigma^2 = |G| > |G^{\mathrm{ab}}| = \#\{\sigma \in \widehat{G} : d_\sigma = 1\}$.

For an integer $n \ge 1$, the irreducible unitary representations of $G^n$ are precisely the external tensor products $\rho = \rho_1 \otimes \cdots \otimes \rho_n$ with $\rho_i \in \widehat{G}$, acting on $\bigotimes_{i=1}^n \mathbb{C}^{d_{\rho_i}}$ by $\rho(g_1, \dots, g_n) = \rho_1(g_1) \otimes \cdots \otimes \rho_n(g_n)$. Let $\mathcal{P}(G^n)$ denote the simplex of probability distributions on $G^n$, and let $U_{G^n}$ denote the uniform distribution on $G^n$. For any nonempty finite multiset (or duplicate-free subset) $S \subseteq G^n$, we identify $S$ with its uniform distribution $\mu_S \in \mathcal{P}(G^n)$.

**Definition 1.1 (Representation-Theoretic and Meka–Zuckerman Biases).** Let $\mu \in \mathcal{P}(G^n)$.
1. (`CMR13`, §1, L118–121) The **representation-theoretic bias** of $\mu$ is
   $$\beta_{\mathrm{rep}}(\mu) := \max_{\rho \in \widehat{G^n} \setminus \{\mathbf{1}\}} \left\| \mathbb{E}_{\mathbf{g} \sim \mu}[\rho(\mathbf{g})] \right\|_{\mathrm{op}},$$
   where $\|\cdot\|_{\mathrm{op}}$ denotes the spectral (operator) norm on $\mathbb{C}^{d_\rho}$. We say $\mu$ (or $S$) is *representation-theoretic $\varepsilon$-biased* if $\beta_{\mathrm{rep}}(\mu) \le \varepsilon$.
2. (`MZ09`, Def. 1.1; `CMR13`, §1, Eq. (1)) For $\mathbf{g} = (g_1, \dots, g_n) \in G^n$ and $\mathbf{b} = (b_1, \dots, b_n) \in \{0,1\}^n$, define the ordered product $\mathbf{g}^{\mathbf{b}} := g_1^{b_1} g_2^{b_2} \cdots g_n^{b_n} \in G$ (with $g_i^0 = 1_G$, $g_i^1 = g_i$). The **Meka–Zuckerman bias** of $\mu$ is
   $$\beta_{\mathrm{MZ}}(\mu) := \max_{\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\}} \max_{h \in G} \left| \Pr_{\mathbf{g} \sim \mu}[\mathbf{g}^{\mathbf{b}} = h] - \frac{1}{|G|} \right|.$$
   We say $\mu$ (or $S$) is *Meka–Zuckerman $\varepsilon$-biased* if $\beta_{\mathrm{MZ}}(\mu) \le \varepsilon$.
3. (`MZ09`, Remark p. 2) The **any-order Meka–Zuckerman bias** of $\mu$ is
   $$\beta_{\mathrm{MZ}}^{\mathrm{any}}(\mu) := \max_{\pi \in S_n} \max_{\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\}} \max_{h \in G} \left| \Pr_{\mathbf{g} \sim \mu}\!\left[ \prod_{i=1}^n g_{\pi(i)}^{b_{\pi(i)}} = h \right] - \frac{1}{|G|} \right| \ge \beta_{\mathrm{MZ}}(\mu).$$

**Set vs. Multiset Convention.** `CMR13` §1 states both definitions for subsets $S \subseteq G^n$, whereas `MZ09` Definition 1.1 states its definition for multisets $S \subseteq G^n$. Every lower bound and separation below is established for **genuine duplicate-free subsets** $S \subseteq G^n$ as well as for finite integer-weighted multisets / probability distributions.

**Lemma 1.1 (Standard Nonabelian Fourier Preliminaries).** For any finite group $G$:
1. For each $\sigma \in \widehat{G}$, the entrywise complex conjugate $\bar{\sigma}(g) := \overline{\sigma(g)}$ is an irreducible unitary representation of $G$ of dimension $d_\sigma$ with $\chi_{\bar{\sigma}}(g) = \overline{\chi_\sigma(g)} = \chi_\sigma(g^{-1})$, and $\sigma \mapsto [\bar{\sigma}]$ is an involution on $\widehat{G}$.
2. (*Schur orthogonality*) For unitary irreps $\rho, \sigma \in \widehat{G}$ and matrix indices $r, s \in [d_\rho]$, $a, b \in [d_\sigma]$:
   $$\mathbb{E}_{g \in G}\!\left[\overline{\rho(g)_{r, s}} \, \sigma(g)_{a, b}\right] = \begin{cases} d_\sigma^{-1} \delta_{r, a} \delta_{s, b} & \text{if } \rho = \sigma, \\ 0 & \text{if } \rho \not\cong \sigma. \end{cases}$$
   Equivalently, replacing $\rho$ by $\bar{\rho}$ (so $\overline{\bar{\rho}(g)_{r,s}} = \rho(g)_{r,s}$): $\mathbb{E}_{g \in G}[\rho(g)_{r,s}\sigma(g)_{a,b}] = 0$ if $\rho \not\cong \bar{\sigma}$, and $\mathbb{E}_{g \in G}[\bar{\sigma}(g)_{r,s}\sigma(g)_{a,b}] = d_\sigma^{-1}\delta_{r,a}\delta_{s,b}$.
3. (*Fourier inversion*) For every $x, h \in G$,
   $$\mathbf{1}_{x = h} = \frac{1}{|G|} \sum_{\sigma \in \widehat{G}} d_\sigma \operatorname{tr}\!\left(\sigma(h)^{-1} \sigma(x)\right) = \frac{1}{|G|} + \frac{1}{|G|} \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma \operatorname{tr}\!\left(\sigma(h)^{-1} \sigma(x)\right).$$
4. (*Plancherel identity*) For any finite group $K$ and $f : K \to \mathbb{C}$ with $\widehat{f}(\rho) := \mathbb{E}_{x \in K}[f(x)\rho(x)]$,
   $$\sum_{\rho \in \widehat{K}} d_\rho \|\widehat{f}(\rho)\|_F^2 = \mathbb{E}_{x \in K}[|f(x)|^2],$$
   where $\|A\|_F := \sqrt{\operatorname{tr}(A^\dagger A)}$ is the Frobenius norm.

**Proposition 1.2 (Boundary Regimes: $|G| \le 2$ and $n = 1$).**
1. If $|G| = 1$, then $\beta_{\mathrm{rep}}(\mu) = \beta_{\mathrm{MZ}}(\mu) = 0$ for all $n \ge 1$ and $\mu \in \mathcal{P}(G^n)$.
2. If $G \cong \mathbb{Z}_2$, then $\beta_{\mathrm{rep}}(\mu) = 2 \beta_{\mathrm{MZ}}(\mu)$ for all $n \ge 1$ and all $\mu \in \mathcal{P}(\mathbb{Z}_2^n)$.
3. If $n = 1$ and $|G| \ge 2$, then for every $\mu \in \mathcal{P}(G)$,
   $$\frac{|G|}{|G| - 1} \beta_{\mathrm{MZ}}(\mu) \le \beta_{\mathrm{rep}}(\mu) \le \min\!\left(2\left\lfloor \frac{|G|}{2} \right\rfloor,\, \frac{|G|}{\sqrt{d_{\min}(G)}}\right) \beta_{\mathrm{MZ}}(\mu).$$

*Proof.*
(1) Vacuous since $\widehat{G^n} \setminus \{\mathbf{1}\} = \emptyset$ and $|G| = 1$.
(2) The nontrivial irreps of $\mathbb{Z}_2^n$ are $\chi_{\mathbf{b}}(\mathbf{g}) = (-1)^{\sum_{i=1}^n b_i g_i}$ for $\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\}$. For each $\mathbf{b}$, writing $p := \Pr_\mu[\sum b_i g_i \equiv 0 \pmod 2]$, we have $|\mathbb{E}_\mu[\chi_{\mathbf{b}}]| = |p - (1-p)| = 2|p - 1/2| = 2\max_{h \in \{0,1\}} |\Pr_\mu[\mathbf{g}^{\mathbf{b}} = h] - 1/2|$. Taking the maximum over $\mathbf{b} \neq \mathbf{0}$ yields $\beta_{\mathrm{rep}}(\mu) = 2\beta_{\mathrm{MZ}}(\mu)$.
(3) For $n = 1$, the lower bound $\beta_{\mathrm{MZ}}(\mu) \le (1 - \frac{1}{|G|})\beta_{\mathrm{rep}}(\mu)$ is the $n=1$ case of Theorem 2.2 below (as $\sum_{\sigma \neq \mathbf{1}} d_\sigma^2 = |G| - 1$). For the upper bound, set $\delta(g) := \mu(g) - \frac{1}{|G|}$; then $\sum_{g \in G} \delta(g) = 0$ and $|\delta(g)| \le \beta_{\mathrm{MZ}}(\mu)$ for all $g \in G$. For any $\sigma \in \widehat{G} \setminus \{\mathbf{1}\}$:
- First, letting $P := \{g \in G : \delta(g) > 0\}$ and $N := \{g \in G : \delta(g) < 0\}$, we have $\sum_{g \in P} \delta(g) = \sum_{g \in N} (-\delta(g)) \le \min(|P|, |N|)\beta_{\mathrm{MZ}}(\mu) \le \lfloor |G|/2 \rfloor \beta_{\mathrm{MZ}}(\mu)$, so $\|\mathbb{E}_\mu[\sigma]\|_{\mathrm{op}} = \|\sum_{g \in G} \delta(g)\sigma(g)\|_{\mathrm{op}} \le \sum_{g \in G} |\delta(g)| \le 2\lfloor |G|/2 \rfloor \beta_{\mathrm{MZ}}(\mu)$.
- Second, applying Plancherel (Lemma 1.1(4)) to $f(g) := |G|\delta(g)$ gives $\widehat{f}(\mathbf{1}) = 0$ and $\widehat{f}(\sigma) = \mathbb{E}_\mu[\sigma]$ for $\sigma \neq \mathbf{1}$, hence
  $$d_\sigma \|\mathbb{E}_\mu[\sigma]\|_{\mathrm{op}}^2 \le d_\sigma \|\mathbb{E}_\mu[\sigma]\|_F^2 \le \sum_{\tau \in \widehat{G} \setminus \{\mathbf{1}\}} d_\tau \|\widehat{f}(\tau)\|_F^2 = |G| \sum_{g \in G} \delta(g)^2 \le |G|^2 \beta_{\mathrm{MZ}}(\mu)^2,$$
  so $\|\mathbb{E}_\mu[\sigma]\|_{\mathrm{op}} \le \frac{|G|}{\sqrt{d_\sigma}}\beta_{\mathrm{MZ}}(\mu) \le \frac{|G|}{\sqrt{d_{\min}(G)}}\beta_{\mathrm{MZ}}(\mu)$. $\square$

---

## 2. Direction 1: Representation-Theoretic Bias $\implies$ Meka–Zuckerman Bias

The core mechanism connecting the two definitions is the exact relationship between the *matrix product* $\sigma(g_{i_1}) \cdots \sigma(g_{i_k})$ and the *tensor product* $\sigma(g_{i_1}) \otimes \cdots \otimes \sigma(g_{i_k})$ via the cyclic-shift operator.

### Lemma 2.1 (Cyclic-Shift Contraction and Character-Product Expectation)

Let $G$ be a finite group and let $\sigma : G \to \mathrm{U}(d)$ be an irreducible unitary representation of dimension $d = d_\sigma$. For any integer $k \ge 1$, define the unitary left cyclic-shift operator $S_{\mathrm{cyc}} : (\mathbb{C}^d)^{\otimes k} \to (\mathbb{C}^d)^{\otimes k}$ on pure tensors by
$$S_{\mathrm{cyc}}(v_1 \otimes v_2 \otimes \cdots \otimes v_k) := v_2 \otimes \cdots \otimes v_k \otimes v_1$$
(with $S_{\mathrm{cyc}} = I_d$ when $k = 1$). Then:
1. For every $h \in G$ and every probability distribution $\nu \in \mathcal{P}(G^k)$,
   $$\operatorname{tr}\!\left( \sigma(h)^{-1} \, \mathbb{E}_{(x_1,\dots,x_k) \sim \nu}[\sigma(x_1) \cdots \sigma(x_k)] \right)
   = \operatorname{Tr}_{(\mathbb{C}^d)^{\otimes k}}\!\left( (\sigma(h)^{-1} \otimes I_d^{\otimes (k-1)}) \, \mathbb{E}_{(x_1,\dots,x_k) \sim \nu}[\sigma^{\otimes k}(x_1,\dots,x_k)] \, S_{\mathrm{cyc}} \right).$$
2. For any $n \ge 1$ and any $\rho = \rho_1 \otimes \cdots \otimes \rho_n \in \widehat{G^n}$,
   $$\mathbb{E}_{\mathbf{g} \in G^n}\!\left[ \chi_\sigma(g_1 \cdots g_n) \, \rho(\mathbf{g}) \right]
   = \begin{cases}
   d_\sigma^{-n} \, U S_{\mathrm{cyc}}^{-1} U^\dagger & \text{if } \rho_i \cong \bar{\sigma} \text{ for all } i \in [n], \\
   0 & \text{otherwise,}
   \end{cases}$$
   where $U = U_1 \otimes \cdots \otimes U_n$ is the unitary matrix with $\rho_i(g) = U_i \bar{\sigma}(g) U_i^\dagger$ for all $g \in G$ and $i \in [n]$. In particular, its operator norm equals $d_\sigma^{-n}$ if $\rho_1 \cong \cdots \cong \rho_n \cong \bar{\sigma}$, and $0$ otherwise.

*Proof.*
(1) By linearity, it suffices to verify the identity for a single tuple $(x_1, \dots, x_k) \in G^k$, i.e., for matrices $X_j := \sigma(x_j)$ ($j = 1, \dots, k$). Let $\{e_1, \dots, e_d\}$ be the standard orthonormal basis of $\mathbb{C}^d$. For each basis tensor $|e_{a_1} \otimes \cdots \otimes e_{a_k}\rangle$ ($a_1, \dots, a_k \in [d]$),
$$S_{\mathrm{cyc}} |e_{a_1} \otimes \cdots \otimes e_{a_k}\rangle = |e_{a_2} \otimes \cdots \otimes e_{a_k} \otimes e_{a_1}\rangle,$$
so the diagonal entry of $(\sigma(h)^{-1} \otimes I_d^{\otimes (k-1)}) (X_1 \otimes \cdots \otimes X_k) S_{\mathrm{cyc}}$ at $|e_{a_1} \otimes \cdots \otimes e_{a_k}\rangle$ is
$$\langle e_{a_1} | \sigma(h)^{-1} X_1 | e_{a_2} \rangle \langle e_{a_2} | X_2 | e_{a_3} \rangle \cdots \langle e_{a_k} | X_k | e_{a_1} \rangle.$$
Summing over all $(a_1, \dots, a_k) \in [d]^k$ yields precisely $\operatorname{tr}(\sigma(h)^{-1} X_1 X_2 \cdots X_k)$.

(2) Expand $\chi_\sigma(g_1 \cdots g_n) = \sum_{a_1, \dots, a_n = 1}^d \prod_{i=1}^n \sigma(g_i)_{a_i, a_{i+1}}$ (with $a_{n+1} := a_1$). Because the coordinates $g_1, \dots, g_n$ are independent and uniform on $G$,
$$\mathbb{E}_{\mathbf{g} \in G^n}\!\left[ \chi_\sigma(g_1 \cdots g_n) \, \rho(\mathbf{g}) \right]
= \sum_{a_1, \dots, a_n = 1}^d \bigotimes_{i=1}^n \mathbb{E}_{g_i \in G}\!\left[ \sigma(g_i)_{a_i, a_{i+1}} \, \rho_i(g_i) \right].$$
If $\rho_i \not\cong \bar{\sigma}$ for some $i \in [n]$, then by Lemma 1.1(2) the $i$-th tensor factor is identically $0$, so the entire sum vanishes. Otherwise, for each $i \in [n]$ there exists a unitary $U_i \in \mathrm{U}(d)$ such that $\rho_i(g) = U_i \bar{\sigma}(g) U_i^\dagger$ for all $g \in G$. Setting $U := U_1 \otimes \cdots \otimes U_n$, it suffices to evaluate $T := \mathbb{E}_{\mathbf{g} \in G^n}[\chi_\sigma(g_1 \cdots g_n) \, \bar{\sigma}^{\otimes n}(\mathbf{g})]$. By Lemma 1.1(2), for all $(r_1, \dots, r_n), (s_1, \dots, s_n) \in [d]^n$,
$$T_{(r_1, \dots, r_n), (s_1, \dots, s_n)}
= \sum_{a_1, \dots, a_n = 1}^d \prod_{i=1}^n \mathbb{E}_{g_i \in G}\!\left[\sigma(g_i)_{a_i, a_{i+1}} \bar{\sigma}(g_i)_{r_i, s_i}\right]
= \sum_{a_1, \dots, a_n = 1}^d \prod_{i=1}^n \left(\frac{1}{d} \delta_{a_i, r_i} \delta_{a_{i+1}, s_i}\right)
= \frac{1}{d^n} \prod_{i=1}^n \delta_{r_{i+1}, s_i},$$
where $r_{n+1} := r_1$. The matrix with entries $\prod_{i=1}^n \delta_{r_{i+1}, s_i}$ maps $|e_{s_1} \otimes \cdots \otimes e_{s_n}\rangle \mapsto |e_{s_n} \otimes e_{s_1} \otimes \cdots \otimes e_{s_{n-1}}\rangle$, which is precisely $S_{\mathrm{cyc}}^{-1}$. Thus $\mathbb{E}_{\mathbf{g} \in G^n}[\chi_\sigma(g_1 \cdots g_n) \rho(\mathbf{g})] = d^{-n} U S_{\mathrm{cyc}}^{-1} U^\dagger$. Since $U$ and $S_{\mathrm{cyc}}^{-1}$ are unitary, its operator norm is $d^{-n}$. $\square$

---

### Theorem 2.2 (Exact Worst-Case Ratio $\beta_{\mathrm{MZ}} / \beta_{\mathrm{rep}}$ for All Finite Groups and All $n \ge 1$)

For every finite group $G$ of order $|G| \ge 2$ and every integer $n \ge 1$,
$$\max_{\mu \in \mathcal{P}(G^n) \setminus \{U_{G^n}\}} \frac{\beta_{\mathrm{MZ}}(\mu)}{\beta_{\mathrm{rep}}(\mu)}
= \frac{1}{|G|} \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma^{n+1}.$$
Moreover, the maximum is attained with equality by an explicit finite integer-weighted multiset $S_n^*$ on $G^n$ satisfying
$$\beta_{\mathrm{rep}}(S_n^*) = \frac{1}{M_n} \le \frac{|G| - 1}{d_{\max}(G)^{n+1}}, \qquad \beta_{\mathrm{MZ}}(S_n^*) = \frac{1}{|G| M_n} \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma^{n+1} \ge \frac{1}{|G|}.$$
In particular:
- If $G$ is **abelian**, then $d_\sigma = 1$ for all $\sigma \in \widehat{G}$, so $\beta_{\mathrm{MZ}}(\mu) \le \left(1 - \frac{1}{|G|}\right)\beta_{\mathrm{rep}}(\mu)$ uniformly for all $n \ge 1$.
- If $G$ is **nonabelian**, then the exact maximum ratio grows exponentially in $n$ as $\Theta_G(d_{\max}(G)^n)$ (bounded above by $(1 - \frac{1}{|G|}) d_{\max}(G)^{n-1}$).

*Proof.*
**Step 1 (Upper bound).** Let $\mu \in \mathcal{P}(G^n)$, $\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\}$, and $h \in G$. Let $I = \{i_1 < \cdots < i_k\} = \{i \in [n] : b_i = 1\}$, so $1 \le k \le n$. By Fourier inversion (Lemma 1.1(3)) and Lemma 2.1(1) applied to the marginal $\nu_I$ of $\mu$ on $I$,
$$\Pr_{\mathbf{g} \sim \mu}[\mathbf{g}^{\mathbf{b}} = h] - \frac{1}{|G|}
= \frac{1}{|G|} \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma \operatorname{Tr}_{(\mathbb{C}^{d_\sigma})^{\otimes k}}\!\left( (\sigma(h)^{-1} \otimes I_{d_\sigma}^{\otimes (k-1)}) \, \mathbb{E}_{\mathbf{g} \sim \mu}[\rho_{\sigma, I}(\mathbf{g})] \, S_{\mathrm{cyc}} \right),$$
where $\rho_{\sigma, I} \in \widehat{G^n} \setminus \{\mathbf{1}\}$ places $\sigma$ on coordinates in $I$ and $\mathbf{1}$ outside $I$. For any $N \times N$ matrix $A$, $|\operatorname{Tr}(A)| = |\sum_{j=1}^N \langle e_j, A e_j \rangle| \le N \|A\|_{\mathrm{op}}$. Since $\sigma(h)^{-1} \otimes I_{d_\sigma}^{\otimes (k-1)}$ and $S_{\mathrm{cyc}}$ are unitary on $(\mathbb{C}^{d_\sigma})^{\otimes k}$ (dimension $d_\sigma^k$),
$$\left| \operatorname{Tr}_{(\mathbb{C}^{d_\sigma})^{\otimes k}}\!\left( (\sigma(h)^{-1} \otimes I_{d_\sigma}^{\otimes (k-1)}) \, \mathbb{E}_{\mathbf{g} \sim \mu}[\rho_{\sigma, I}(\mathbf{g})] \, S_{\mathrm{cyc}} \right) \right|
\le d_\sigma^k \left\| \mathbb{E}_{\mathbf{g} \sim \mu}[\rho_{\sigma, I}(\mathbf{g})] \right\|_{\mathrm{op}}
\le d_\sigma^k \beta_{\mathrm{rep}}(\mu)
\le d_\sigma^n \beta_{\mathrm{rep}}(\mu).$$
Summing over $\sigma \in \widehat{G} \setminus \{\mathbf{1}\}$ yields
$$\left| \Pr_{\mathbf{g} \sim \mu}[\mathbf{g}^{\mathbf{b}} = h] - \frac{1}{|G|} \right|
\le \left( \frac{1}{|G|} \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma^{n+1} \right) \beta_{\mathrm{rep}}(\mu).$$
(Note also that $\sum_{\sigma \neq \mathbf{1}} d_\sigma^{n+1} \le d_{\max}(G)^{n-1} \sum_{\sigma \neq \mathbf{1}} d_\sigma^2 = (|G|-1) d_{\max}(G)^{n-1}$.)

**Step 2 (Exact attainment by $S_n^*$).** Define the class function $F_n : G \to \mathbb{C}$ by
$$F_n(x) := \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma^n \, \chi_\sigma(x) \qquad (x \in G).$$
We first prove that $F_n(x) \in \mathbb{Z}$ for every $x \in G$. Every character value $\chi_\sigma(x)$ is a sum of $|G|$-th roots of unity, hence an algebraic integer in the cyclotomic field $\mathbb{Q}(\zeta_{|G|})$. Every field automorphism $\gamma \in \operatorname{Gal}(\mathbb{Q}(\zeta_{|G|})/\mathbb{Q})$ acts on $\widehat{G}$ by sending a representation $\sigma$ to the Galois-conjugate irreducible representation $\sigma^\gamma$ of the *same* dimension $d_{\sigma^\gamma} = d_\sigma$, fixing $\mathbf{1}$, and hence permuting $\widehat{G} \setminus \{\mathbf{1}\}$ while preserving $d_\sigma^n$. Therefore $\gamma(F_n(x)) = F_n(x)$ for all $\gamma \in \operatorname{Gal}(\mathbb{Q}(\zeta_{|G|})/\mathbb{Q})$, so $F_n(x) \in \mathbb{Q}$. Being an algebraic integer in $\mathbb{Q}$, $F_n(x) \in \mathbb{Z}$.

By character orthogonality, $\sum_{x \in G} F_n(x) = \sum_{\sigma \neq \mathbf{1}} d_\sigma^n \sum_{x \in G} \chi_\sigma(x) = 0$. Since $F_n(1_G) = \sum_{\sigma \neq \mathbf{1}} d_\sigma^{n+1} > 0$, the minimum of $F_n$ over $G$ is strictly negative, so
$$M_n := -\min_{x \in G} F_n(x) \in \mathbb{Z}_{>0}.$$
Moreover, since $\sum_{x \neq 1_G} (-F_n(x)) = F_n(1_G)$ and $|F_n(x)| \le \sum_{\sigma \neq \mathbf{1}} d_\sigma^n |\chi_\sigma(x)| \le F_n(1_G)$ for all $x \in G$, we have
$$\frac{d_{\max}(G)^{n+1}}{|G| - 1} \le \frac{F_n(1_G)}{|G| - 1} \le M_n \le F_n(1_G).$$

Now define the finite multiset $S_n^*$ on $G^n$ by assigning to each $\mathbf{g} = (g_1, \dots, g_n) \in G^n$ the nonnegative integer multiplicity
$$w_n(\mathbf{g}) := M_n + F_n(g_1 g_2 \cdots g_n) \in \mathbb{Z}_{\ge 0}.$$
As $g_n$ varies over $G$ for fixed $(g_1, \dots, g_{n-1})$, the product $g_1 \cdots g_n$ runs bijectively over $G$, so $\sum_{g_n \in G} w_n(\mathbf{g}) = |G| M_n$, and the total multiplicity is $|S_n^*| = |G|^n M_n$. Thus its probability distribution is
$$\mu_{S_n^*}(\mathbf{g}) = \frac{1}{|G|^n} \left( 1 + \frac{1}{M_n} F_n(g_1 \cdots g_n) \right).$$

*Computation of $\beta_{\mathrm{rep}}(S_n^*)$:* Let $\rho = \rho_1 \otimes \cdots \otimes \rho_n \in \widehat{G^n} \setminus \{\mathbf{1}\}$. Because $\mathbb{E}_{G^n}[\rho] = 0$,
$$\mathbb{E}_{\mathbf{g} \in S_n^*}[\rho(\mathbf{g})] = \frac{1}{M_n} \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma^n \, \mathbb{E}_{\mathbf{g} \in G^n}\!\left[ \chi_\sigma(g_1 \cdots g_n) \, \rho(\mathbf{g}) \right].$$
By Lemma 2.1(2):
- If $\rho_1, \dots, \rho_n$ are not all isomorphic to a single nontrivial irrep, every term vanishes and $\mathbb{E}_{S_n^*}[\rho] = 0$.
- If $\rho_1 \cong \cdots \cong \rho_n \cong \tau$ for some $\tau \in \widehat{G} \setminus \{\mathbf{1}\}$, then since $\sigma \mapsto [\bar{\sigma}]$ is a bijection on $\widehat{G} \setminus \{\mathbf{1}\}$, **exactly one** term $\sigma \in \widehat{G} \setminus \{\mathbf{1}\}$ satisfies $\bar{\sigma} \cong \tau$; its contribution has operator norm $\frac{d_\sigma^n}{M_n} \cdot d_\sigma^{-n} = \frac{1}{M_n}$.

Therefore $\beta_{\mathrm{rep}}(S_n^*) = \frac{1}{M_n} \le \frac{|G| - 1}{d_{\max}(G)^{n+1}}$.

*Computation of $\beta_{\mathrm{MZ}}(S_n^*)$:*
- For any $\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}, \mathbf{1}\}$, pick $j \in [n]$ with $b_j = 0$. For every fixed assignment to $(g_i)_{i \neq j}$, as $g_j$ varies over $G$ the product $g_1 \cdots g_n$ ranges bijectively over $G$, so $\sum_{g_j \in G} w_n(\mathbf{g}) = |G| M_n$ is independent of $(g_i)_{i \neq j}$. Hence the marginal of $S_n^*$ on $[n] \setminus \{j\}$ is uniform on $G^{n-1}$ ($S_n^*$ is $(n-1)$-wise independent), so $\mathbf{g}^{\mathbf{b}}$ is exactly uniform on $G$.
- For $\mathbf{b} = \mathbf{1}$ and any $h \in G$, there are $|G|^{n-1}$ tuples $\mathbf{g} \in G^n$ with $g_1 \cdots g_n = h$, each of weight $M_n + F_n(h)$, so
  $$\Pr_{\mathbf{g} \in S_n^*}[g_1 \cdots g_n = h] - \frac{1}{|G|} = \frac{F_n(h)}{|G| M_n}.$$
  Since $|F_n(h)| \le F_n(1_G)$ with equality at $h = 1_G$, we obtain
  $$\beta_{\mathrm{MZ}}(S_n^*) = \frac{F_n(1_G)}{|G| M_n} = \left( \frac{1}{|G|} \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma^{n+1} \right) \beta_{\mathrm{rep}}(S_n^*),$$
  and $\beta_{\mathrm{MZ}}(S_n^*) \ge \frac{1}{|G|}$ since $M_n \le F_n(1_G)$. $\square$

---

### Theorem 2.3 (Exact Commutator-Subgroup Ceiling and Duplicate-Free Subset $S_R$)

Let $G$ be any finite nonabelian group, so $N := [G, G]$ satisfies $|N| \ge 2$.
1. (*Universal $n$-independent upper bound*) For every $n \ge 1$ and every $\mu \in \mathcal{P}(G^n)$,
   $$\beta_{\mathrm{MZ}}(\mu) \le \frac{|[G, G]| - 1}{|G|} + \left(1 - \frac{|[G, G]|}{|G|}\right) \beta_{\mathrm{rep}}(\mu).$$
2. (*Exact attainment by a duplicate-free subset*) Let $R \subseteq G$ be any transversal of $G / [G, G]$ (containing exactly one element from each coset of $N$, so $|R| = |G|/|N|$). For every $n \ge 2$, define the duplicate-free subset
   $$S_R := \left\{ (g_1, \dots, g_n) \in G^n : g_1 g_2 \cdots g_n \in R \right\} \subseteq G^n, \qquad |S_R| = \frac{|G|^n}{|[G, G]|}.$$
   Then:
   - $\beta_{\mathrm{MZ}}(S_R) = \frac{|[G, G]| - 1}{|G|} \ge \frac{1}{|G|}$ (with exact uniformity for every $\mathbf{b} \neq \mathbf{1}$, and total variation distance $1 - \frac{1}{|[G, G]|} \ge \frac{1}{2}$ at $\mathbf{b} = \mathbf{1}$).
   - $\beta_{\mathrm{rep}}(S_R) = \max_{\substack{\sigma \in \widehat{G} \\ d_\sigma \ge 2}} \frac{\|\mathbb{E}_{r \in R}[\bar{\sigma}(r)]\|_{\mathrm{op}}}{d_\sigma^{n-1}} \le \frac{1}{d_{\min}^{\mathrm{nonab}}(G)^{n-1}} \le \frac{1}{2^{n-1}}$.
3. (*Exact limiting dichotomy*) For every finite group $G$,
   $$\lim_{\varepsilon \to 0^+} \sup_{n \ge 1} \sup_{\substack{\mu \in \mathcal{P}(G^n) \\ \beta_{\mathrm{rep}}(\mu) \le \varepsilon}} \beta_{\mathrm{MZ}}(\mu) = \frac{|[G, G]| - 1}{|G|}.$$
   In particular, representation-theoretic $\varepsilon$-bias implies Meka–Zuckerman $o_{\varepsilon \to 0}(1)$-bias uniformly in $n$ **if and only if** $G$ is abelian.

*Proof.*
(1) Let $\pi : G \to G^{\mathrm{ab}} = G/N$ be the canonical quotient homomorphism, so $|G^{\mathrm{ab}}| = |G|/|N|$. Fix $\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\}$ and $h \in G$. For every nontrivial character $\chi \in \widehat{G^{\mathrm{ab}}} \setminus \{\mathbf{1}\}$, the pullback $\tilde{\chi} := \chi \circ \pi$ is a nontrivial $1$-dimensional irrep of $G$, and $\chi(\pi(\mathbf{g}^{\mathbf{b}})) = \prod_{i: b_i = 1} \tilde{\chi}(g_i) = (\bigotimes_{i=1}^n \tilde{\chi}^{b_i})(\mathbf{g})$. Since $\mathbf{b} \neq \mathbf{0}$, $\bigotimes_{i=1}^n \tilde{\chi}^{b_i} \in \widehat{G^n} \setminus \{\mathbf{1}\}$, so $|\mathbb{E}_\mu[\chi(\pi(\mathbf{g}^{\mathbf{b}}))]| \le \beta_{\mathrm{rep}}(\mu)$. By Fourier inversion on the abelian group $G^{\mathrm{ab}}$,
$$\Pr_{\mathbf{g} \sim \mu}[\mathbf{g}^{\mathbf{b}} \in hN]
= \frac{1}{|G^{\mathrm{ab}}|} + \frac{1}{|G^{\mathrm{ab}}|} \sum_{\chi \in \widehat{G^{\mathrm{ab}}} \setminus \{\mathbf{1}\}} \overline{\chi(hN)} \, \mathbb{E}_\mu[\chi(\pi(\mathbf{g}^{\mathbf{b}}))]
\le \frac{|N|}{|G|} + \left(1 - \frac{|N|}{|G|}\right)\beta_{\mathrm{rep}}(\mu).$$
Since $\{ \mathbf{g}^{\mathbf{b}} = h \} \subseteq \{ \mathbf{g}^{\mathbf{b}} \in hN \}$, subtracting $\frac{1}{|G|}$ gives the upper-tail bound
$$\Pr_{\mathbf{g} \sim \mu}[\mathbf{g}^{\mathbf{b}} = h] - \frac{1}{|G|} \le \frac{|N| - 1}{|G|} + \left(1 - \frac{|N|}{|G|}\right)\beta_{\mathrm{rep}}(\mu).$$
For the lower tail, since $\Pr_\mu[\mathbf{g}^{\mathbf{b}} = h] \ge 0$ and $|N| \ge 2$, we have $\frac{1}{|G|} - \Pr_\mu[\mathbf{g}^{\mathbf{b}} = h] \le \frac{1}{|G|} \le \frac{|N| - 1}{|G|} \le \frac{|N| - 1}{|G|} + (1 - \frac{|N|}{|G|})\beta_{\mathrm{rep}}(\mu)$. Combining both tails proves (1).

(2) Clearly $S_R \subseteq G^n$ is a duplicate-free subset; for each $(g_1, \dots, g_{n-1}) \in G^{n-1}$ and $r \in R$, there is a unique $g_n = (g_1 \cdots g_{n-1})^{-1} r$ with $g_1 \cdots g_n = r$, so $|S_R| = |R| |G|^{n-1} = |G|^n/|N|$.
- *MZ bias:* For any $\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}, \mathbf{1}\}$, picking $j$ with $b_j = 0$ shows every choice of $(g_i)_{i \neq j} \in G^{n-1}$ has exactly $|R|$ completions $g_j \in G$ lying in $S_R$; thus $S_R$ is $(n-1)$-wise independent and $\mathbf{g}^{\mathbf{b}}$ is uniform on $G$. For $\mathbf{b} = \mathbf{1}$, $\mathbf{g}^{\mathbf{1}}$ is uniform on $R$: every $r \in R$ occurs with probability $\frac{1}{|R|} = \frac{|N|}{|G|}$ (excess $\frac{|N|-1}{|G|}$), and every $h \in G \setminus R$ occurs with probability $0$ (deficit $\frac{1}{|G|} \le \frac{|N|-1}{|G|}$ since $|N| \ge 2$). Hence $\beta_{\mathrm{MZ}}(S_R) = \frac{|N| - 1}{|G|}$ and $d_{\mathrm{TV}}(\mathbf{g}^{\mathbf{1}}, U_G) = 1 - \frac{|R|}{|G|} = 1 - \frac{1}{|N|} \ge \frac{1}{2}$.
- *Representation-theoretic bias:* Partition $S_R = \bigsqcup_{r \in R} S_r$ where $S_r := \{\mathbf{g} \in G^n : g_1 \cdots g_n = r\} = S_{1_G} \cdot (1_G, \dots, 1_G, r)$. Thus for every $\rho = \rho_1 \otimes \cdots \otimes \rho_n \in \widehat{G^n} \setminus \{\mathbf{1}\}$,
  $$\mathbb{E}_{\mathbf{g} \in S_R}[\rho(\mathbf{g})]
  = \mathbb{E}_{\mathbf{g}' \in S_{1_G}}[\rho(\mathbf{g}')] \cdot \left(I_{d_{\rho_1}} \otimes \cdots \otimes I_{d_{\rho_{n-1}}} \otimes \mathbb{E}_{r \in R}[\rho_n(r)]\right).$$
  Using $|S_{1_G}| = |G|^{n-1}$ and $\mathbf{1}_{g_1 \cdots g_n = 1_G} = \frac{1}{|G|} \sum_{\sigma \in \widehat{G}} d_\sigma \chi_\sigma(g_1 \cdots g_n)$ together with Lemma 2.1(2):
  $$\mathbb{E}_{\mathbf{g}' \in S_{1_G}}[\rho(\mathbf{g}')]
  = \sum_{\sigma \in \widehat{G}} d_\sigma \, \mathbb{E}_{\mathbf{g}' \in G^n}\!\left[\chi_\sigma(g_1' \cdots g_n') \, \rho(\mathbf{g}')\right]
  = \begin{cases}
  d_\sigma^{-(n-1)} U S_{\mathrm{cyc}}^{-1} U^\dagger & \text{if } \rho_1 \cong \cdots \cong \rho_n \cong \bar{\sigma} \text{ for some } \sigma \in \widehat{G} \setminus \{\mathbf{1}\}, \\
  0 & \text{otherwise.}
  \end{cases}$$
  We check all three exhaustive cases for $\rho \in \widehat{G^n} \setminus \{\mathbf{1}\}$:
  - *Case (i): Not all $\rho_i$ are isomorphic* (this includes all $\rho$ having some $\rho_i = \mathbf{1}$ and some $\rho_j \neq \mathbf{1}$). Then $\mathbb{E}_{S_{1_G}}[\rho] = 0$, so $\mathbb{E}_{S_R}[\rho] = 0$.
  - *Case (ii): $\rho_1 \cong \cdots \cong \rho_n \cong \chi$ for a nontrivial $1$-dimensional representation $\chi$ ($d_\chi = 1$).* Since $\chi : G \to \mathbb{C}^\times$ is a homomorphism into an abelian group, $N = [G, G] \subseteq \ker(\chi)$, so $\chi = \tilde{\chi} \circ \pi$ for a nontrivial character $\tilde{\chi} \in \widehat{G^{\mathrm{ab}}}$. As $R$ is a transversal of $G/N$, $\mathbb{E}_{r \in R}[\chi(r)] = \mathbb{E}_{\bar{r} \in G^{\mathrm{ab}}}[\tilde{\chi}(\bar{r})] = 0$. Thus $\mathbb{E}_{S_R}[\rho] = 0$.
  - *Case (iii): $\rho_1 \cong \cdots \cong \rho_n \cong \bar{\sigma}$ for some $\sigma \in \widehat{G}$ with $d_\sigma \ge 2$.* Since $U S_{\mathrm{cyc}}^{-1} U^\dagger$ is unitary and $\|I^{\otimes (n-1)} \otimes A\|_{\mathrm{op}} = \|A\|_{\mathrm{op}}$,
    $$\left\| \mathbb{E}_{\mathbf{g} \in S_R}[\rho(\mathbf{g})] \right\|_{\mathrm{op}}
    = \frac{1}{d_\sigma^{n-1}} \left\| \mathbb{E}_{r \in R}[\bar{\sigma}(r)] \right\|_{\mathrm{op}}
    \le \frac{1}{d_\sigma^{n-1}}
    \le \frac{1}{d_{\min}^{\mathrm{nonab}}(G)^{n-1}}
    \le \frac{1}{2^{n-1}},$$
    using unitarity $\|\bar{\sigma}(r)\|_{\mathrm{op}} = 1$ and the triangle inequality.

(3) If $G$ is abelian, $|[G, G]| = 1$ and Theorem 2.2 gives $\beta_{\mathrm{MZ}}(\mu) \le (1 - \frac{1}{|G|})\beta_{\mathrm{rep}}(\mu) \to 0$. If $G$ is nonabelian, part (1) bounds the limit superior from above by $\frac{|[G, G]| - 1}{|G|}$, while part (2) attains $\frac{|[G, G]| - 1}{|G|}$ for every $\varepsilon > 0$ as soon as $d_{\min}^{\mathrm{nonab}}(G)^{-(n-1)} \le \varepsilon$. $\square$

---

### Corollary 2.4 (Small Duplicate-Free Subsets of Size $O((n\log |G|)/\varepsilon^2)$ for Direction 1)

The exponential failure of Direction 1 is not an artifact of $|S_R|$ being large. Let $G$ be any finite nonabelian group, let $0 < \varepsilon \le 1$, and let $n \ge 2$ satisfy $d_{\min}^{\mathrm{nonab}}(G)^{-(n-1)} \le \varepsilon / 2$. Set $m := \lceil \frac{32}{3\varepsilon^2} (n \ln |G| + \ln 4) \rceil$. Then:
1. There exists a multiset $S' \subseteq S_R$ of size $m = O\!\left(\frac{n \log |G|}{\varepsilon^2}\right)$ with $\beta_{\mathrm{rep}}(S') \le \varepsilon$ and $\beta_{\mathrm{MZ}}(S') \ge \frac{|[G, G]| - 1}{|G|}$.
2. Whenever $m^2 < |S_R|/2 = |G|^n / (2|[G, G]|)$ (which holds for all $n \ge C_G \log(2/\varepsilon)$), $S'$ can be chosen to be a **duplicate-free subset** of $S_R \subseteq G^n$ of size $m$.

*Proof.*
Draw $X_1, \dots, X_m$ i.i.d. uniformly from $S_R$. Form the block-diagonal representation $\Psi(\mathbf{g}) := \bigoplus_{\rho \in \widehat{G^n} \setminus \{\mathbf{1}\}} \rho(\mathbf{g})$ of dimension $D := \sum_{\rho \neq \mathbf{1}} d_\rho < \sum_{\rho \in \widehat{G^n}} d_\rho^2 = |G|^n$, and set $\mu_\Psi := \mathbb{E}_{\mathbf{g} \in S_R}[\Psi(\mathbf{g})]$, so $\|\mu_\Psi\|_{\mathrm{op}} = \beta_{\mathrm{rep}}(S_R) \le \varepsilon/2$ by Theorem 2.3(2). Let $Z_k := \Psi(X_k) - \mu_\Psi$ ($k = 1, \dots, m$). Then $Z_1, \dots, Z_m$ are independent $D \times D$ random matrices with $\mathbb{E}[Z_k] = 0$, $\|Z_k\|_{\mathrm{op}} \le \|\Psi(X_k)\|_{\mathrm{op}} + \|\mu_\Psi\|_{\mathrm{op}} \le 2 =: R$, and (since $\Psi(X_k)$ is unitary)
$$\mathbb{E}[Z_k Z_k^\dagger] = \mathbb{E}[\Psi(X_k)\Psi(X_k)^\dagger] - \mu_\Psi \mu_\Psi^\dagger = I_D - \mu_\Psi \mu_\Psi^\dagger \preceq I_D, \qquad \mathbb{E}[Z_k^\dagger Z_k] = I_D - \mu_\Psi^\dagger \mu_\Psi \preceq I_D,$$
so $\sigma^2 := \max(\|\sum_{k=1}^m \mathbb{E}[Z_k Z_k^\dagger]\|_{\mathrm{op}}, \|\sum_{k=1}^m \mathbb{E}[Z_k^\dagger Z_k]\|_{\mathrm{op}}) \le m$. Applying Tropp's Rectangular Matrix Bernstein Inequality ([Tropp 2012], Theorem 1.6) with $t := m \varepsilon / 2$ (noting $\sigma^2 + R t / 3 \le m(1 + \varepsilon/3) \le \frac{4}{3} m$ since $\varepsilon \le 1$):
$$\Pr\!\left[ \left\| \frac{1}{m} \sum_{k=1}^m \Psi(X_k) - \mu_\Psi \right\|_{\mathrm{op}} \ge \frac{\varepsilon}{2} \right]
\le 2 D \exp\!\left( -\frac{m^2 \varepsilon^2 / 8}{(4/3) m} \right)
< 2 |G|^n \exp\!\left( -\frac{3 m \varepsilon^2}{32} \right) \le \frac{1}{2}.$$
By the triangle inequality, with probability $> 1/2$, the sample $S' = \{X_1, \dots, X_m\}$ satisfies $\beta_{\mathrm{rep}}(S') \le \|\mu_\Psi\|_{\mathrm{op}} + \varepsilon/2 \le \varepsilon$. Meanwhile, because **every** $X_k$ lies in $S_R$, the product $X_k^{\mathbf{1}} \in R$ always; by the pigeonhole principle, there exists $r \in R$ with $\Pr_{\mathbf{g} \in S'}[\mathbf{g}^{\mathbf{1}} = r] \ge \frac{1}{|R|} = \frac{|[G, G]|}{|G|}$, so $\beta_{\mathrm{MZ}}(S') \ge \frac{|[G, G]| - 1}{|G|}$ deterministically for every outcome. Finally, the probability that $X_1, \dots, X_m$ contains a duplicate is at most $\binom{m}{2} / |S_R| < m^2 / (2 |S_R|)$, which is $< 1/4$ whenever $m^2 < |S_R|/2$, so by a union bound a duplicate-free subset $S' \subseteq S_R$ exists with probability $> 1/4$. $\square$

---

## 3. Direction 2: Meka–Zuckerman Bias $\implies$ Representation-Theoretic Bias

We now prove that Direction 2 fails completely — even at **exact zero** Meka–Zuckerman bias — for **every** finite group $G$ of order $|G| \ge 3$ and **every** $n \ge 2$.

### Proposition 3.1 (Spectral Invisibility of Inhomogeneous Representations)

Let $G$ be any finite group and $n \ge 2$. Let $V_{\mathrm{MZ}}^{\mathrm{any}} := \operatorname{span}\{ \mathbf{1}_{\prod_{i=1}^n g_{\pi(i)}^{b_{\pi(i)}} = h} : \pi \in S_n,\, \mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\},\, h \in G \} \subseteq L^2(G^n)$ be the linear span of all (any-order) Meka–Zuckerman test functions. Then under the Peter–Weyl decomposition $L^2(G^n) = \bigoplus_{\rho \in \widehat{G^n}} \mathcal{M}_\rho$ (where $\mathcal{M}_\rho := \operatorname{span}\{\rho(\cdot)_{r,s}\}$),
$$V_{\mathrm{MZ}}^{\mathrm{any}} \subseteq \mathcal{M}_{\mathbf{1}^{\otimes n}} \oplus \bigoplus_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} \bigoplus_{\emptyset \neq I \subseteq [n]} \mathcal{M}_{\rho_{\sigma, I}},$$
where $\rho_{\sigma, I} \in \widehat{G^n}$ equals $\sigma$ on $I$ and $\mathbf{1}$ outside $I$. Consequently, every *inhomogeneous* irreducible representation $\rho = \rho_1 \otimes \cdots \otimes \rho_n \in \widehat{G^n}$ possessing two non-isomorphic nontrivial factors ($\rho_i \not\cong \rho_j$, $\rho_i, \rho_j \neq \mathbf{1}$) is identically orthogonal to $V_{\mathrm{MZ}}^{\mathrm{any}}$.

*Proof.* For any $\pi \in S_n$, $\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\}$ with support $I = \{i \in [n] : b_i = 1\}$, and $h \in G$, Fourier inversion (Lemma 1.1(3)) gives
$$\mathbf{1}_{\prod_{j=1}^n g_{\pi(j)}^{b_{\pi(j)}} = h} = \frac{1}{|G|} \sum_{\sigma \in \widehat{G}} d_\sigma \operatorname{tr}\!\left(\sigma(h)^{-1} \prod_{j : b_{\pi(j)} = 1} \sigma(g_{\pi(j)})\right).$$
For each $\sigma \in \widehat{G}$, expanding the matrix product trace expresses $\operatorname{tr}(\sigma(h)^{-1} \prod_{j : b_{\pi(j)} = 1} \sigma(g_{\pi(j)}))$ as a linear combination of products of matrix entries of $\sigma(g_i)$ for $i \in I$, hence an element of $\mathcal{M}_{\rho_{\sigma, I}}$. Since distinct irreps $\rho \in \widehat{G^n}$ have mutually orthogonal matrix-coefficient spaces $\mathcal{M}_\rho$ in $L^2(G^n)$, every $\rho \notin \{\rho_{\sigma, I}\}$ is orthogonal to $V_{\mathrm{MZ}}^{\mathrm{any}}$. $\square$

---

### Theorem 3.2 (Construction 2A: Elementary Duplicate-Free Subset with $\beta_{\mathrm{MZ}} = 0$ for Every $|G| \ge 3$ and $n \ge 2$)

Let $G$ be **any** finite group of order $|G| \ge 3$ (abelian or nonabelian), and let $n \ge 2$. Then there exists an explicit **duplicate-free subset** $S^{(n)} \subseteq G^n$ of density $|S^{(n)}| / |G|^n \le \frac{1}{2}$ such that:
$$\beta_{\mathrm{MZ}}(S^{(n)}) = 0 \qquad \text{and} \qquad \beta_{\mathrm{rep}}(S^{(n)}) \ge \frac{1}{|G| - 1}.$$
(The proof is entirely elementary and independent of the Classification of Finite Simple Groups.)

*Proof.*
**Step 1 (Minimal base subgroup $H \le G$ and base subset $S_H \subseteq H^2$).**
We first show that every finite group $G$ of order $|G| \ge 3$ contains a subgroup $H \le G$ possessing a duplicate-free subset $S_H \subseteq H^2$ with $|S_H| \le \frac{1}{2}|H|^2$ and $\beta_{\mathrm{MZ}}(S_H) = 0$ on $H^2$:
- *Type (a): $|G|$ has an odd prime divisor $p \ge 3$.* By Cauchy's theorem, $G$ has an element of order $p$, generating a subgroup $H \cong \mathbb{Z}_p$. Define $S_H := \{(h, h) : h \in H\} \subseteq H^2$. Then $|S_H| = p = \frac{1}{p}|H|^2 \le \frac{1}{3}|H|^2$. Both coordinates $h_1 = h$ and $h_2 = h$ are uniform on $H$, and since $p$ is odd, $h \mapsto h^2$ is a bijection on $H$ (inverse $x \mapsto x^{(p+1)/2}$), so $h_1 h_2 = h^2$ is uniform on $H$. Thus $\beta_{\mathrm{MZ}}(S_H) = 0$.
- *Type (b): $|G| = 2^k$ ($k \ge 2$) and every non-identity element of $G$ has order $2$.* Then $G$ is abelian (for all $x, y \in G$, $xy = (xy)^{-1} = y^{-1} x^{-1} = yx$). Picking any two distinct non-identity elements $a, b \in G$, the subgroup $H := \{1, a, b, ab\} \cong \mathbb{Z}_2^2$ has order $4$. Define
  $$S_H := \{(1, 1),\, (a, b),\, (b, ab),\, (ab, a)\} \subseteq H^2.$$
  Then $|S_H| = 4 = \frac{1}{4}|H|^2$, the first coordinates are $(1, a, b, ab)$, the second coordinates are $(1, b, ab, a)$, and the products $h_1 h_2$ are $(1, ab, a, b)$ — each enumerating $H$ bijectively. Thus $\beta_{\mathrm{MZ}}(S_H) = 0$.
- *Type (c): $|G| = 2^k$ ($k \ge 2$) and $G$ has an element of order $\ge 4$.* A suitable power of that element has order $4$, generating $H = \langle a \rangle \cong \mathbb{Z}_4$. Writing elements of $H$ as $a^0, a^1, a^2, a^3$, define the $8$-element duplicate-free subset
  $$S_H := \{(a^0, a^0),\, (a^2, a^2),\, (a^1, a^1),\, (a^3, a^3),\, (a^0, a^1),\, (a^2, a^3),\, (a^1, a^2),\, (a^3, a^0)\} \subseteq H^2.$$
  Then $|S_H| = 8 = \frac{1}{2}|H|^2$. Directly inspecting the multisets of exponents modulo $4$:
  - First coordinate: $\{0, 2, 1, 3, 0, 2, 1, 3\}$ (each element of $\mathbb{Z}_4$ appears exactly twice);
  - Second coordinate: $\{0, 2, 1, 3, 1, 3, 2, 0\}$ (each element of $\mathbb{Z}_4$ appears exactly twice);
  - Product $h_1 h_2$: $\{0, 0, 2, 2, 1, 1, 3, 3\}$ (each element of $\mathbb{Z}_4$ appears exactly twice).
  Thus $\beta_{\mathrm{MZ}}(S_H) = 0$.

Clearly Types (a)–(c) exhaust all finite groups of order $|G| \ge 3$.

**Step 2 (Subgroup lifting from $H^2$ to $G^2$).**
Choose any left transversal $T_L$ of $H$ in $G$ (so $G = \bigsqcup_{x \in T_L} x H$) and any right transversal $T_R$ of $H$ in $G$ (so $G = \bigsqcup_{y \in T_R} H y$; e.g., $T_R = T_L^{-1}$), with $|T_L| = |T_R| = [G : H]$. Define
$$S := \left\{ (x h_1,\, h_2 y) : x \in T_L,\, y \in T_R,\, (h_1, h_2) \in S_H \right\} \subseteq G^2.$$
- *Duplicate-freeness and size:* If $(x h_1, h_2 y) = (x' h_1', h_2' y')$, then $x H = x' H \implies x = x'$ and $h_1 = h_1'$, while $H y = H y' \implies y = y'$ and $h_2 = h_2'$. Hence all elements are distinct and $|S| = [G : H]^2 |S_H| = |G|^2 \frac{|S_H|}{|H|^2} \le \frac{1}{2}|G|^2$.
- *Exact $\beta_{\mathrm{MZ}}(S) = 0$:* Let $g \in G$ be arbitrary.
  1. Write $g = x h_1$ uniquely ($x \in T_L, h_1 \in H$). The number of tuples $(x', y', h_1', h_2') \in T_L \times T_R \times S_H$ with $x' h_1' = g$ is $|T_R| \cdot \#\{h_2' \in H : (h_1, h_2') \in S_H\} = [G : H] \cdot \frac{|S_H|}{|H|} = \frac{|S|}{|G|}$ (since the first coordinate of $S_H$ is uniform on $H$).
  2. Symmetrically, writing $g = h_2 y$ uniquely ($h_2 \in H, y \in T_R$), exactly $|T_L| \cdot \frac{|S_H|}{|H|} = \frac{|S|}{|G|}$ elements of $S$ have second coordinate $g$.
  3. Count elements of $S$ with $g_1 g_2 = g$, i.e., $(x, y, h_1, h_2) \in T_L \times T_R \times S_H$ satisfying $x h_1 h_2 y = g \iff h_1 h_2 = x^{-1} g y^{-1}$. For each fixed $(x, y) \in T_L \times T_R$:
     - if $x^{-1} g y^{-1} \notin H$, there are $0$ solutions $(h_1, h_2) \in S_H$;
     - if $x^{-1} g y^{-1} \in H$, there are **exactly** $\frac{|S_H|}{|H|}$ solutions $(h_1, h_2) \in S_H$ (since $h_1 h_2$ is uniform on $H$ over $S_H$).
     Now, for each fixed $y \in T_R$, the element $g y^{-1} \in G$ belongs to a **unique** left coset $x H$ ($x \in T_L$), meaning $x^{-1} g y^{-1} \in H$ holds for **exactly one** $x \in T_L$. Thus there are exactly $|T_R| = [G : H]$ pairs $(x, y)$ with $x^{-1} g y^{-1} \in H$, yielding $[G : H] \cdot \frac{|S_H|}{|H|} = \frac{|S|}{|G|}$ solutions in $S$.

  Hence $g_1$, $g_2$, and $g_1 g_2$ are all exactly uniform on $G$, i.e., $\beta_{\mathrm{MZ}}(S) = 0$.

**Step 3 (Extension to $G^n$ and Plancherel lower bound on $\beta_{\mathrm{rep}}$).**
For any $n \ge 2$, define the duplicate-free subset $S^{(n)} := S \times G^{n-2} \subseteq G^n$ (density $\frac{|S_H|}{|H|^2} \le \frac{1}{2}$). For any $\mathbf{b} = (b_1, b_2, \dots, b_n) \in \{0,1\}^n \setminus \{\mathbf{0}\}$:
- If $(b_1, b_2) = (0, 0)$, then $\mathbf{g}^{\mathbf{b}}$ is a nonempty product of independent uniform elements of $G$, hence uniform on $G$.
- If $(b_1, b_2) \neq (0, 0)$, then $g_1^{b_1} g_2^{b_2}$ is uniform on $G$ (as $\beta_{\mathrm{MZ}}(S) = 0$) and independent of $(g_3, \dots, g_n)$, so $\mathbf{g}^{\mathbf{b}} = (g_1^{b_1} g_2^{b_2}) \prod_{i=3}^n g_i^{b_i}$ is uniform on $G$.
Thus $\beta_{\mathrm{MZ}}(S^{(n)}) = 0$.

To lower-bound $\beta_{\mathrm{rep}}(S^{(n)}) \ge \beta_{\mathrm{rep}}(S)$ (by considering irreps $\rho_1 \otimes \rho_2 \otimes \mathbf{1}^{\otimes (n-2)}$), apply Plancherel's identity (Lemma 1.1(4)) on $K = G^2$ to the normalized density $p := \frac{|G|^2}{|S|} \mathbf{1}_S$:
$$\sum_{\rho \in \widehat{G^2} \setminus \{\mathbf{1}\}} d_\rho \|\mathbb{E}_S[\rho]\|_F^2
= \frac{|G|^2}{|S|} - 1
= \frac{|H|^2}{|S_H|} - 1 \ge 1.$$
Because both marginals of $S$ are uniform on $G$, $\mathbb{E}_S[\rho_1 \otimes \mathbf{1}] = 0$ and $\mathbb{E}_S[\mathbf{1} \otimes \rho_2] = 0$ for all nontrivial $\rho_1, \rho_2 \in \widehat{G}$. Hence only pairs $(\rho_1, \rho_2)$ with both $\rho_1, \rho_2 \neq \mathbf{1}$ contribute. Using $\|A\|_F^2 \le d_\rho \|A\|_{\mathrm{op}}^2 \le d_\rho \beta_{\mathrm{rep}}(S)^2$ and $\sum_{\rho_1, \rho_2 \neq \mathbf{1}} d_{\rho_1}^2 d_{\rho_2}^2 = (|G| - 1)^2$,
$$1 \le \frac{|H|^2}{|S_H|} - 1
= \sum_{\rho_1, \rho_2 \in \widehat{G} \setminus \{\mathbf{1}\}} d_{\rho_1} d_{\rho_2} \|\mathbb{E}_S[\rho_1 \otimes \rho_2]\|_F^2
\le \beta_{\mathrm{rep}}(S)^2 (|G| - 1)^2,$$
so $\beta_{\mathrm{rep}}(S^{(n)}) \ge \beta_{\mathrm{rep}}(S) \ge \frac{\sqrt{|H|^2 / |S_H| - 1}}{|G| - 1} \ge \frac{1}{|G| - 1}$. $\square$

**Remark 3.2 (Stronger Bounds via Quotient Subgroups and Complete Mappings).**
1. *Exact $\beta_{\mathrm{rep}} = 1$ via quotient automorphisms:* Whenever $G$ admits a nontrivial quotient $Q = G/K$ with an automorphism $\phi \in \operatorname{Aut}(Q)$ such that $x \mapsto x \phi(x)$ is bijective on $Q$ (this includes every odd-order group with $\phi = \mathrm{id}$, every group with an odd-order quotient such as $A_4$, and every group with a $\mathbb{Z}_2^2$ quotient such as $D_4$ and $Q_8$ using an order-$3$ automorphism of $\mathbb{Z}_2^2$), the subgroup $H := \{(g_1, g_2) \in G^2 : \pi(g_2) = \phi(\pi(g_1))\} \times G^{n-2} \le G^n$ satisfies $\beta_{\mathrm{MZ}}(H) = 0$ and $\beta_{\mathrm{rep}}(H) = 1$ (witnessed by $\sigma \otimes (\bar{\sigma} \circ \phi^{-1})$ on the maximally entangled unit vector $|\Phi_\sigma\rangle$ for any $\sigma \in \widehat{Q} \setminus \{\mathbf{1}\}$). For abelian groups of order $|G| \ge 3$, every group either has an odd-order or $\mathbb{Z}_2^2$ quotient (giving $\beta_{\mathrm{rep}} = 1$) or is a cyclic $2$-group $\mathbb{Z}_{2^k}$ ($k \ge 2$), where pulling back the $8$-element subset of $\mathbb{Z}_4^2$ gives $\beta_{\mathrm{MZ}} = 0$ and $\beta_{\mathrm{rep}} = 1/\sqrt{2}$.
2. *Complete mappings and Hall–Paige:* A duplicate-free subset $S_{\mathrm{CM}} = \{(g, \phi(g)) : g \in G\} \subseteq G^2$ of size $|G|$ has $\beta_{\mathrm{MZ}}(S_{\mathrm{CM}}) = 0$ if and only if $\phi : G \to G$ is a *complete mapping* (both $\phi$ and $g \mapsto g\phi(g)$ are bijections). By the Hall–Paige theorem ([Hall–Paige 1955]; [Wilcox 2009]; [Evans 2009] with Bray's check of $J_4$), $G$ admits a complete mapping if and only if its Sylow $2$-subgroups are trivial or non-cyclic (in particular, all odd-order groups and all nonabelian simple groups; note $S_3$ and $\mathbb{Z}_4$ have cyclic Sylow $2$-subgroups and do *not* admit complete mappings). Whenever $S_{\mathrm{CM}}$ exists, Plancherel yields $\beta_{\mathrm{rep}}(S_{\mathrm{CM}}) \ge \frac{1}{\sqrt{|G| - 1}}$. Our Theorem 3.2 avoids complete mappings entirely (using larger-density subsets $S_H$ and subgroup lifting), thereby covering all $|G| \ge 3$ without CFSG.

---

### Corollary 3.3 (Small Polynomial-Size Sets for Direction 2)

Let $G$ be any finite group of order $|G| \ge 3$, $n \ge 3$, and $\varepsilon > 0$. Let $S \subseteq G^2$ be the duplicate-free $\beta_{\mathrm{MZ}}(S) = 0$ subset of Theorem 3.2 (with $|S| \le \frac{1}{2}|G|^2$), and let $W \subseteq G^{n-2}$ be *any* Meka–Zuckerman $\varepsilon$-biased set (for example, $|W| = O(|G| n / \varepsilon^2)$ by the probabilistic method [`MZ09`, §1], or explicit $|W| = \mathrm{poly}(n, 1/\varepsilon)$ for any solvable $G$ by [`MZ09`, Theorem 1.3]). Then the Cartesian product $T := S \times W \subseteq G^n$ satisfies:
1. $|T| = |S| \cdot |W| \le \frac{1}{2} |G|^2 |W| = O_G(n / \varepsilon^2)$ (and $T$ is duplicate-free whenever $W$ is);
2. $\beta_{\mathrm{MZ}}(T) = \beta_{\mathrm{MZ}}(W) \le \varepsilon$;
3. $\beta_{\mathrm{rep}}(T) \ge \beta_{\mathrm{rep}}(S) \ge \frac{1}{|G| - 1}$ (independent of $n$ and $\varepsilon$).

*Proof.* For $\mathbf{b} = (b_1, b_2, \mathbf{b}') \in \{0,1\}^n \setminus \{\mathbf{0}\}$: if $(b_1, b_2) \neq (0, 0)$, then $g_1^{b_1} g_2^{b_2}$ is exactly uniform on $G$ and independent of $(g_3, \dots, g_n) \in W$, so $\mathbf{g}^{\mathbf{b}}$ has bias $0$; if $(b_1, b_2) = (0, 0)$, then $\mathbf{b}' \neq \mathbf{0}$ and $\mathbf{g}^{\mathbf{b}}$ has bias $\le \beta_{\mathrm{MZ}}(W)$ (attaining $\beta_{\mathrm{MZ}}(W)$ over $\mathbf{b}' \neq \mathbf{0}$). Finally, restricting $\rho \in \widehat{G^n} \setminus \{\mathbf{1}\}$ to $\rho_1 \otimes \rho_2 \otimes \mathbf{1}^{\otimes(n-2)}$ gives $\mathbb{E}_T[\rho] = \mathbb{E}_S[\rho_1 \otimes \rho_2]$, so $\beta_{\mathrm{rep}}(T) \ge \beta_{\mathrm{rep}}(S)$. $\square$

---

### Theorem 3.4 (Construction 2B: Exact Any-Order $\beta_{\mathrm{MZ}}^{\mathrm{any}} = 0$ Distribution for Every $|G| \ge 4$ and $n \ge 2$)

Let $G$ be any finite group of order $|G| \ge 4$ (in particular, every finite nonabelian group) and let $n \ge 2$. Then there exist nontrivial irreducible representations $\rho_1, \rho_2 \in \widehat{G} \setminus \{\mathbf{1}\}$ with $\{\rho_1, \bar{\rho}_1\} \cap \{\rho_2, \bar{\rho}_2\} = \emptyset$, and an explicit probability distribution $\mu^{(n)} \in \mathcal{P}(G^n)$ satisfying:
$$\beta_{\mathrm{MZ}}^{\mathrm{any}}(\mu^{(n)}) = 0 \qquad \text{and} \qquad \beta_{\mathrm{rep}}(\mu^{(n)}) \ge \frac{1}{4 d_{\rho_1} d_{\rho_2}}.$$

*Proof.*
**Step 1 (Existence of conjugation-disjoint nontrivial irreps).** Suppose for contradiction that $\widehat{G} \setminus \{\mathbf{1}\}$ consists of a single complex-conjugation orbit $\{\rho, \bar{\rho}\}$.
- If $\rho \cong \bar{\rho}$, then $|\widehat{G}| = 2$, so $G$ has exactly $2$ conjugacy classes $\{1_G\}$ and $G \setminus \{1_G\}$. By the orbit-stabilizer theorem, $(|G| - 1) \mid |G|$, forcing $|G| = 2$.
- If $\rho \not\cong \bar{\rho}$, then $|\widehat{G}| = 3$, so $G$ has $3$ conjugacy classes $\{1_G\}, C_1, C_2$. Because $\chi_\rho$ is non-real, some conjugacy class $C_1$ is not inverse-closed ($C_1^{-1} \neq C_1$), forcing $C_2 = C_1^{-1}$ and $|C_1| = |C_2| =: c$. Then $|G| = 1 + 2c$, and orbit-stabilizer gives $c \mid (1 + 2c) \implies c \mid 1 \implies c = 1 \implies |G| = 3$.

In both cases $|G| \le 3$, contradicting $|G| \ge 4$. Hence there exist $\rho_1, \rho_2 \in \widehat{G} \setminus \{\mathbf{1}\}$ with $\{\rho_1, \bar{\rho}_1\} \cap \{\rho_2, \bar{\rho}_2\} = \emptyset$.

**Step 2 (Disjoint-support matrix-entry functions).** For each $i \in \{1, 2\}$, let $z_i(g) := \rho_i(g)_{1,1}$. Since $\rho_i(g)$ is unitary, $|z_i(g)| \le 1$, and by Schur orthogonality (Lemma 1.1(2)),
$$\mathbb{E}_{g \in G}[(\operatorname{Re} z_i(g))^2] + \mathbb{E}_{g \in G}[(\operatorname{Im} z_i(g))^2] = \mathbb{E}_{g \in G}[|z_i(g)|^2] = \frac{1}{d_{\rho_i}}.$$
Choose $f_i \in \{\operatorname{Re} z_i, \operatorname{Im} z_i\}$ so that $\mathbb{E}_{g \in G}[f_i(g)^2] \ge \frac{1}{2 d_{\rho_i}}$. Then $f_i : G \to [-1, 1]$ is real-valued and has the form $f_i(g) = c_i \rho_i(g)_{1,1} + \overline{c_i} \bar{\rho}_i(g)_{1,1}$ (with $c_i = \frac{1}{2}$ or $\frac{1}{2i}$), whence $\mathbb{E}_G[f_i] = 0$.

Define $\mu \in \mathcal{P}(G^2)$ by $\mu(g_1, g_2) := \frac{1}{|G|^2}(1 + f_1(g_1) f_2(g_2))$ (nonnegative since $|f_1 f_2| \le 1$) and $\mu^{(n)} := \mu \times U_{G^{n-2}} \in \mathcal{P}(G^n)$.

**Step 3 (Exact any-order $\beta_{\mathrm{MZ}}^{\mathrm{any}}(\mu^{(n)}) = 0$).**
First check both convolutions $f_1 * f_2$ and $f_2 * f_1$ on $G$: for any $\alpha \in \{\rho_1, \bar{\rho}_1\}$, $\beta \in \{\rho_2, \bar{\rho}_2\}$, and $h \in G$, unitarity gives $\beta(g^{-1} h)_{1,1} = \sum_{k=1}^{d_\beta} \overline{\beta(g)_{k,1}} \beta(h)_{k,1}$, so by Lemma 1.1(2) and $\alpha \not\cong \beta$,
$$\mathbb{E}_{g \in G}[\alpha(g)_{1,1} \beta(g^{-1} h)_{1,1}] = \sum_{k=1}^{d_\beta} \mathbb{E}_{g \in G}[\alpha(g)_{1,1} \overline{\beta(g)_{k,1}}] \beta(h)_{k,1} = 0.$$
By linearity, $(f_1 * f_2)(h) = \mathbb{E}_{g \in G}[f_1(g) f_2(g^{-1} h)] = 0$, and symmetrically $(f_2 * f_1)(h) = 0$ for all $h \in G$. Because $\mathbb{E}_G[f_1] = \mathbb{E}_G[f_2] = 0$, all four distributions $g_1$, $g_2$, $g_1 g_2$, and $g_2 g_1$ under $\mu$ are exactly uniform on $G$.

Now let $\pi \in S_n$ and $\mathbf{b} \in \{0,1\}^n \setminus \{\mathbf{0}\}$ be arbitrary, and consider $P := \prod_{j=1}^n g_{\pi(j)}^{b_{\pi(j)}}$.
- If at most one of $b_1, b_2$ equals $1$, then $P$ is a nonempty product of independent uniform elements of $G$, hence uniform on $G$.
- If $b_1 = b_2 = 1$, write $P = u \cdot g_1 \cdot v \cdot g_2 \cdot w$ (or $u \cdot g_2 \cdot v \cdot g_1 \cdot w$), where $u, v, w$ are products over disjoint subsets of $\{3, \dots, n\}$ (independent of $(g_1, g_2)$). If $v$ is a nonempty product, then $v \sim U_G$ independently of $(u, g_1, g_2, w)$, so $P \sim U_G$. If $v$ is the empty product, then $g_1$ and $g_2$ are adjacent ($g_1 g_2$ or $g_2 g_1$), which is uniform on $G$ and independent of $(u, w)$, so $P \sim U_G$.

Thus $\beta_{\mathrm{MZ}}^{\mathrm{any}}(\mu^{(n)}) = 0$.

**Step 4 (Lower bound on $\beta_{\mathrm{rep}}(\mu^{(n)})$).**
Consider $\rho := \bar{\rho}_1 \otimes \bar{\rho}_2 \otimes \mathbf{1}^{\otimes(n-2)} \in \widehat{G^n} \setminus \{\mathbf{1}\}$. Because $\mathbb{E}_G[\bar{\rho}_i] = 0$,
$$\mathbb{E}_{\mu^{(n)}}[\rho] = A_1 \otimes A_2, \qquad \text{where } A_i := \mathbb{E}_{g \in G}[f_i(g) \bar{\rho}_i(g)].$$
For each $i \in \{1, 2\}$, since $\bar{\rho}_i(g)_{1,1} = \overline{z_i(g)}$:
- if $f_i = \operatorname{Re} z_i$, then $\operatorname{Re}((A_i)_{1,1}) = \mathbb{E}_G[(\operatorname{Re} z_i)^2] = \mathbb{E}_G[f_i^2] \ge \frac{1}{2 d_{\rho_i}}$;
- if $f_i = \operatorname{Im} z_i$, then $-\operatorname{Im}((A_i)_{1,1}) = \mathbb{E}_G[(\operatorname{Im} z_i)^2] = \mathbb{E}_G[f_i^2] \ge \frac{1}{2 d_{\rho_i}}$.

Hence $\|A_i\|_{\mathrm{op}} \ge |(A_i)_{1,1}| \ge \frac{1}{2 d_{\rho_i}}$, and therefore $\beta_{\mathrm{rep}}(\mu^{(n)}) \ge \|A_1 \otimes A_2\|_{\mathrm{op}} = \|A_1\|_{\mathrm{op}}\|A_2\|_{\mathrm{op}} \ge \frac{1}{4 d_{\rho_1} d_{\rho_2}}$. $\square$

---

### Theorem 3.5 (Construction 2C: High-Bias Square-Diagonal Multiset $w_D$ via Partial Transversals)

For any finite group $G$, let $\mathrm{Sq}(G) := \{g^2 : g \in G\}$ and $m := |\mathrm{Sq}(G)|$. For every nonabelian group $G$, $m \ge 2$ (otherwise $g^2 = 1_G$ for all $g \in G$, making $G$ abelian).

**Lemma 3.5a (Diagonal Representation Bound).** For every $\mu \in \mathcal{P}(G^2)$ and every $x \in G$,
$$\left| \Pr_{(g_1, g_2) \sim \mu}[g_1 g_2^{-1} = x] - \frac{1}{|G|} \right| \le \left(1 - \frac{1}{|G|}\right) \beta_{\mathrm{rep}}(\mu).$$

*Proof.* By Fourier inversion (Lemma 1.1(3)),
$$\Pr_\mu[g_1 g_2^{-1} = x] - \frac{1}{|G|} = \frac{1}{|G|} \sum_{\sigma \in \widehat{G} \setminus \{\mathbf{1}\}} d_\sigma \, \mathbb{E}_\mu\!\left[\operatorname{tr}\!\left(\sigma(x)^{-1} \sigma(g_1) \sigma(g_2)^\dagger\right)\right].$$
For each $\sigma \in \widehat{G} \setminus \{\mathbf{1}\}$, define the unit vectors $|\Phi_\sigma\rangle := d_\sigma^{-1/2} \sum_{a=1}^{d_\sigma} e_a \otimes e_a$ and $|\Psi_{\sigma, x}\rangle := (\sigma(x) \otimes I_{d_\sigma})|\Phi_\sigma\rangle$ in $\mathbb{C}^{d_\sigma} \otimes \mathbb{C}^{d_\sigma}$. Direct expansion yields
$$\langle \Psi_{\sigma, x} | (\sigma(g_1) \otimes \bar{\sigma}(g_2)) | \Phi_\sigma \rangle
= \frac{1}{d_\sigma} \sum_{a, b = 1}^{d_\sigma} (\sigma(x)^{-1} \sigma(g_1))_{a, b} \, \overline{\sigma(g_2)_{a, b}}
= \frac{1}{d_\sigma} \operatorname{tr}\!\left(\sigma(x)^{-1} \sigma(g_1) \sigma(g_2)^\dagger\right).$$
Taking expectations gives $|\mathbb{E}_\mu[\operatorname{tr}(\sigma(x)^{-1}\sigma(g_1)\sigma(g_2)^\dagger)]| = d_\sigma |\langle \Psi_{\sigma, x} | \mathbb{E}_\mu[\sigma \otimes \bar{\sigma}] | \Phi_\sigma \rangle| \le d_\sigma \beta_{\mathrm{rep}}(\mu)$. Summing over $\sigma \neq \mathbf{1}$ using $\sum_{\sigma \neq \mathbf{1}} d_\sigma^2 = |G| - 1$ proves the lemma. $\square$

**Theorem 3.5.** Let $G$ be any finite group with $m := |\mathrm{Sq}(G)| \ge 2$ (in particular, any finite nonabelian group). For each $s \in \mathrm{Sq}(G)$, choose one element $g_s \in G$ with $g_s^2 = s$; set $A := \{g_s : s \in \mathrm{Sq}(G)\}$, $B := \mathrm{Sq}(G)$, and $D := \{(g_s, g_s) : s \in \mathrm{Sq}(G)\} \subseteq G^2$ (each of size $m$). Define the finite integer-weighted multiset $w_D$ on $G^2$ by
$$w_D(g_1, g_2) := 3 - \mathbf{1}_{g_1 \in A} - \mathbf{1}_{g_2 \in A} - \mathbf{1}_{g_1 g_2 \in B} + |G| \, \mathbf{1}_{(g_1, g_2) \in D} \in \mathbb{Z}_{\ge 0},$$
and extend to $G^n$ ($n \ge 2$) by $\mu_D^{(n)} := \mu_{w_D} \times U_{G^{n-2}}$. Then:
1. $w_D(g_1, g_2) \ge 0$ for all $(g_1, g_2) \in G^2$, with total weight $|G|(3|G| - 2m) > 0$;
2. $\beta_{\mathrm{MZ}}(\mu_D^{(n)}) = 0$;
3. $\Pr_{(g_1, g_2) \sim \mu_{w_D}}[g_1 = g_2] - \frac{1}{|G|} = \frac{m - 1}{3|G| - 2m}$, and consequently
   $$\beta_{\mathrm{rep}}(\mu_D^{(n)}) \ge \beta_{\mathrm{rep}}(\mu_{w_D}) \ge \frac{|G| (|\mathrm{Sq}(G)| - 1)}{(3|G| - 2|\mathrm{Sq}(G)|)(|G| - 1)}.$$

In particular: for any odd-order group ($m = |G|$), $w_D$ gives $\beta_{\mathrm{rep}} = 1$; for the nonabelian simple group $A_5$ ($|A_5| = 60$, $m = 45$: the identity, twenty $3$-cycles, and twenty-four $5$-cycles), $|w_D| = 5400$, $\beta_{\mathrm{MZ}}(\mu_D^{(n)}) = 0$, and $\beta_{\mathrm{rep}}(\mu_D^{(n)}) \ge \frac{60 \cdot 44}{90 \cdot 59} = \frac{88}{177} > 0.4971$.

*Proof.*
(1) Since $\mathbf{1}_{g_1 \in A} + \mathbf{1}_{g_2 \in A} + \mathbf{1}_{g_1 g_2 \in B} \le 3$ and $|G|\mathbf{1}_D \ge 0$, every weight $w_D(g_1, g_2) \ge 0$. Also $3|G| - 2m \ge |G| > 0$.
(2) Check all three MZ marginals of $w_D$ on $G^2$:
- For fixed $g_1 \in G$: $\sum_{g_2 \in G} w_D(g_1, g_2) = 3|G| - |G|\mathbf{1}_{g_1 \in A} - m - m + |G|\mathbf{1}_{g_1 \in A} = 3|G| - 2m$.
- For fixed $g_2 \in G$: $\sum_{g_1 \in G} w_D(g_1, g_2) = 3|G| - m - |G|\mathbf{1}_{g_2 \in A} - m + |G|\mathbf{1}_{g_2 \in A} = 3|G| - 2m$.
- For fixed $h \in G$, summing over $g_1 g_2 = h$: because $D$ contains a unique pair with $g_1 g_2 = h$ if $h \in B$ and none if $h \notin B$, $\sum_{g_1 g_2 = h} w_D(g_1, g_2) = 3|G| - m - m - |G|\mathbf{1}_{h \in B} + |G|\mathbf{1}_{h \in B} = 3|G| - 2m$.

Hence the total weight is $|G|(3|G| - 2m)$, every marginal $g_1, g_2, g_1 g_2$ is exactly uniform on $G$, and the extension $\mu_D^{(n)} = \mu_{w_D} \times U_{G^{n-2}}$ satisfies $\beta_{\mathrm{MZ}}(\mu_D^{(n)}) = 0$ identically as in Theorem 3.2.

(3) Summing $w_D(g, g)$ over all $g \in G$ — noting that $g^2 \in B = \mathrm{Sq}(G)$ for *every* $g \in G$, so $\sum_{g \in G} \mathbf{1}_{g^2 \in B} = |G|$ — gives
$$\sum_{g \in G} w_D(g, g) = 3|G| - m - m - |G| + |G| m = 2|G| + m(|G| - 2).$$
Therefore
$$\Pr_{(g_1, g_2) \sim \mu_{w_D}}[g_1 = g_2] - \frac{1}{|G|}
= \frac{2|G| + m|G| - 2m - (3|G| - 2m)}{|G|(3|G| - 2m)}
= \frac{m - 1}{3|G| - 2m}.$$
Applying Lemma 3.5a at $x = 1_G$ gives $\beta_{\mathrm{rep}}(\mu_D^{(n)}) \ge \beta_{\mathrm{rep}}(\mu_{w_D}) \ge \frac{|G|}{|G| - 1} \cdot \frac{m - 1}{3|G| - 2m}$. $\square$

---

## 4. Concrete Verified Benchmarks & Exact Rational Verification (`verify.py`)

All constructions and exact identities are independently certified in pure exact rational arithmetic (`int` and `fractions.Fraction`, with zero floating-point, complex, division-operator `/`, or exponentiation `**` operations) by `targets/cmr-1304.5010-mz-vs-irrep-bias/verify.py`.

### Exact Rational Certification Method

For every benchmark group ($\mathbb{Z}_2, \mathbb{Z}_3, \mathbb{Z}_2^2, \mathbb{Z}_4, S_3, D_4, Q_8, A_4, A_5$), all irreducible unitary representations are realized (either directly or as real/Galois-conjugate direct sums with identical spectral norm) as **exact integer matrix representations** $\rho : G \to \mathrm{GL}_d(\mathbb{Z})$ preserving an explicit symmetric positive-definite integer Gram matrix $P \in \mathrm{GL}_d(\mathbb{Z})$ ($\rho(g)^T P \rho(g) = P$ for all $g \in G$):
- For $Q_8$, the unique $2$-dimensional irrep $\rho_2$ is realized via left multiplication on $\mathbb{H} \cong \mathbb{R}^4$ as the $4 \times 4$ integer orthogonal representation $\rho_2 \oplus \rho_2$ ($P = I_4$), which preserves the operator norm of every tensor product exactly.
- For the nonabelian simple group $A_5$, the two $\mathbb{Q}(\sqrt{5})$-valued $3$-dimensional irreps $\rho_{3a}, \rho_{3b}$ are realized jointly via the odd (antipodal-antisymmetric) $6$-dimensional subspace of $\operatorname{Ind}_{C_5}^{A_5}(\mathbf{1}) = (\mathbf{1} \oplus \rho_5) \oplus (\rho_{3a} \oplus \rho_{3b})$ as exact $6 \times 6$ signed permutation matrices ($P = I_6$), while $\rho_4$ and $\rho_5$ are exact integer representations with $P_k = I_k + J_k$; checking all $15$ nontrivial blocks of $\{\mathbf{1}, \rho_6, \rho_4, \rho_5\}^{\otimes 2}$ certifies $\beta_{\mathrm{rep}}(\mu)$ **simultaneously and exactly over all $24$ nontrivial irreps of $A_5^2$**.
- For any rational threshold $\lambda_0 \in \mathbb{Q}_{\ge 0}$, $\|\mathbb{E}_\mu[\bar{\rho}]\|_{\mathrm{op},\bar{P}}^2 \le \lambda_0 \iff \lambda_0 \bar{P} - M^T \bar{P} M \succeq 0$ is decided exactly over $\mathbb{Q}$ via complete-diagonal-pivoting $\mathrm{LDL}^T$ factorization, and exact equality is certified by exhibiting a nonzero rational kernel vector $v \in \ker(\lambda_0 \bar{P} - M^T \bar{P} M)$ with $v^T \bar{P} v > 0$.

### Verified Exact Table

| Group $G$ | $n$ | Construction | Type | $\beta_{\mathrm{MZ}}$ (exact) | $\beta_{\mathrm{rep}}^2$ (exact) | Ratio / Bound Verified |
|---|---:|---|---|---:|---:|---|
| $\mathbb{Z}_2$ | $2, 3$ | Test weights | Multiset | $\frac{1}{6}, \frac{3}{8}$ | $\frac{1}{9}, \frac{9}{16}$ | $\beta_{\mathrm{rep}} = 2\beta_{\mathrm{MZ}}$ (Prop. 1.2) |
| $S_3$ | $1$ | $w(e)=3, w(g)=1$ | Multiset | $\frac{5}{24}$ | $\frac{1}{16}$ | $\beta_{\mathrm{rep}} = \frac{6}{5}\beta_{\mathrm{MZ}} \le 6\beta_{\mathrm{MZ}}$ |
| $\mathbb{Z}_3$ | $2$ | $S_{\mathbb{Z}_3}$ ($\|S\|=3$) | Subset | $0$ | $1$ | Type (a) base (Thm. 3.2) |
| $\mathbb{Z}_2^2$ | $2$ | $S_{V_4}$ ($\|S\|=4$) | Subset | $0$ | $1$ | Type (b) base (Thm. 3.2) |
| $\mathbb{Z}_4$ | $2$ | $S_{\mathbb{Z}_4}$ ($\|S\|=8$) | Subset | $0$ | $\frac{1}{2}$ | Type (c) base (Thm. 3.2) |
| $S_3$ | $2$ | Dir 1 $S_R$ ($\|S\|=12$) | Subset | $\frac{1}{3}$ | $\frac{1}{4}$ | $\beta_{\mathrm{MZ}} = \frac{\|[S_3,S_3]\|-1}{6}$, $\beta_{\mathrm{rep}} = 2^{-1}$ |
| $S_3$ | $3$ | Dir 1 $S_R$ ($\|S\|=72$) | Subset | $\frac{1}{3}$ | $\frac{1}{16}$ | $\beta_{\mathrm{MZ}} = \frac{1}{3}$, $\beta_{\mathrm{rep}} = 2^{-2}$ |
| $S_3$ | $2, 3$ | Dir 1 $S_n^*$ ($M_n=3, 7$) | Multiset | $\frac{1}{2}, \frac{17}{42}$ | $\frac{1}{9}, \frac{1}{49}$ | Exact max ratio $\frac{3}{2}, \frac{17}{6}$ (Thm. 2.2) |
| $S_3$ | $2, 3$ | Dir 2A $A_3 \uparrow S_3$ ($\|S\|=12, 72$) | Subset | $0$ | $\frac{1}{4}$ | Exact $\beta_{\mathrm{MZ}} = 0$, $\beta_{\mathrm{rep}} = \frac{1}{2}$ |
| $S_3$ | $3$ | Dir 2 Cor. 3.3 $S \times W$ ($\|T\|=60$) | Subset | $\frac{1}{6}$ | $\frac{1}{4}$ | $\beta_{\mathrm{MZ}}(T) = \beta_{\mathrm{MZ}}(W)$, $\beta_{\mathrm{rep}} = \frac{1}{2}$ |
| $S_3$ | $2$ | Dir 2B spectral $\mu_{\mathrm{sgn},\tau}$ | Multiset | $0$ (any-order) | $\frac{1}{3}$ | $\beta_{\mathrm{MZ}}^{\mathrm{any}} = 0$, $\beta_{\mathrm{rep}} = 1/\sqrt{3}$ |
| $D_4$ | $2$ | Dir 1 $S_R$ / $S_2^*$ ($M_2=5$) | Sub. / Multi. | $\frac{1}{8}$ / $\frac{11}{40}$ | $\frac{1}{8}$ / $\frac{1}{25}$ | Ceiling $\frac{1}{8}$; exact max ratio $\frac{11}{8}$ |
| $D_4$ | $2$ | Dir 2 $H_{D_4}$ / 2A lift ($V_4 \uparrow D_4$) | Subset | $0$ / $0$ | $1$ / $\frac{1}{2}$ | Both duplicate-free ($\|S\|=16$) |
| $Q_8$ | $2$ | Dir 1 $S_R$ / $S_2^*$ ($M_2=5$) | Sub. / Multi. | $\frac{1}{8}$ / $\frac{11}{40}$ | $\frac{1}{16}$ / $\frac{1}{25}$ | Ceiling $\frac{1}{8}$; exact max ratio $\frac{11}{8}$ |
| $Q_8$ | $2$ | Dir 2 $H_{Q_8}$ / 2A lift ($\mathbb{Z}_4 \uparrow Q_8$) | Subset | $0$ / $0$ | $1$ / $\frac{1}{8}$ | Both duplicate-free ($\|S\|=16, 32$) |
| $A_4$ | $2$ | Dir 1 $S_R$ / $S_2^*$ ($M_2=7$) | Sub. / Multi. | $\frac{1}{4}$ / $\frac{29}{84}$ | $\frac{1}{9}$ / $\frac{1}{49}$ | Ceiling $\frac{1}{4}$; exact max ratio $\frac{29}{12}$ |
| $A_4$ | $2$ | Dir 2 $H_{A_4}$ ($\|H\|=48$) | Subset | $0$ | $1$ | Exact $\beta_{\mathrm{MZ}} = 0$, $\beta_{\mathrm{rep}} = 1$ |
| $A_5$ | $2$ | Dir 1 $S_1$ ($\|S\|=60$) | Subset | $\frac{59}{60}$ | $\frac{1}{9}$ | Simple group: $\beta_{\mathrm{MZ}} = 1 - \frac{1}{60}$, $\beta_{\mathrm{rep}} = \frac{1}{3}$ |
| $A_5$ | $2$ | Dir 1 $S_2^*$ ($M_2=9$) | Multiset | $\frac{9}{20}$ | $\frac{1}{81}$ | Exact max ratio $\frac{81}{20}$ (Thm. 2.2) |
| $A_5$ | $2$ | Dir 2 $D_5 \uparrow A_5$ ($\|S\|=720$) | Subset | $0$ | $\frac{1}{16}$ | Simple group duplicate-free: $\beta_{\mathrm{rep}} = \frac{1}{4}$ |
| $A_5$ | $2$ | Dir 2A $C_5 \uparrow A_5$ ($\|S\|=720$) | Subset | $0$ | $> \frac{4}{3481}$ | Minimal subgroup lift: $\beta_{\mathrm{rep}} > \frac{2}{59}$ |
| $A_5$ | $2$ | Dir 2B spectral $\mu_{\rho_4, \rho_5}$ | Multiset | $0$ (any-order) | $\frac{1}{160000}$ | $\beta_{\mathrm{MZ}}^{\mathrm{any}} = 0$, $\beta_{\mathrm{rep}} = \frac{1}{400}$ |
| $A_5$ | $2$ | Dir 2C square-diag $w_D$ ($\|w_D\|=5400$) | Multiset | $0$ | $> \frac{7744}{31329}$ | $\Pr[g_1=g_2]-\frac{1}{60} = \frac{22}{45}$, $\beta_{\mathrm{rep}} > \frac{88}{177}$ |

Command to reproduce:
```bash
.venv/bin/python -B -W error -u targets/cmr-1304.5010-mz-vs-irrep-bias/verify.py
```

---

## 5. References

1. Sixia Chen, Cristopher Moore, and Alexander Russell, *"Small-Bias Sets for Nonabelian Groups"*, in *Approximation, Randomization, and Combinatorial Optimization. Algorithms and Techniques (APPROX/RANDOM 2013)*, LNCS 8096, pp. 436–451, Springer, 2013 (`DOI:10.1007/978-3-642-40328-6_31`); full version *"Small-Bias Sets for Nonabelian Groups: Derandomizing the Alon-Roichman Theorem"*, `arXiv:1304.5010v4` (April 30, 2013).
2. Raghu Meka and David Zuckerman, *"Small-Bias Spaces for Group Products"*, in *Approximation, Randomization, and Combinatorial Optimization. Algorithms and Techniques (APPROX/RANDOM 2009)*, LNCS 5687, pp. 658–672, Springer, 2009 (`DOI:10.1007/978-3-642-03685-9_49`).
3. Noga Alon and Yuval Roichman, *"Random Cayley Graphs and Expanders"*, *Random Structures & Algorithms* 5(2):271–284, 1994 (`DOI:10.1002/rsa.3240050203`).
4. Joseph Naor and Moni Naor, *"Small-Bias Probability Spaces: Efficient Constructions and Applications"*, *SIAM Journal on Computing* 22(4):838–856, 1993 (`DOI:10.1137/0222053`).
5. Yossi Azar, Rajeev Motwani, and Joseph Naor, *"Approximating Probability Distributions Using Small Sample Spaces"*, *Combinatorica* 18(2):151–171, 1998 (`DOI:10.1007/PL00009813`).
6. Joel A. Tropp, *"User-Friendly Tail Bounds for Sums of Random Matrices"*, *Foundations of Computational Mathematics* 12(4):389–434, 2012 (online 2011; `DOI:10.1007/s10208-011-9099-z`, `arXiv:1004.4389v7`).
7. Marshall Hall and Lowell J. Paige, *"Complete Mappings of Finite Groups"*, *Pacific Journal of Mathematics* 5(4):541–549, 1955 (`DOI:10.2140/pjm.1955.5.541`).
8. Stewart Wilcox, *"Reduction of the Hall–Paige Conjecture to Sporadic Simple Groups"*, *Journal of Algebra* 321(5):1407–1428, 2009 (`DOI:10.1016/j.jalgebra.2008.11.033`).
9. Anthony B. Evans, *"The Admissibility of Sporadic Simple Groups"*, *Journal of Algebra* 321(1):105–116, 2009 (`DOI:10.1016/j.jalgebra.2008.09.028`).
