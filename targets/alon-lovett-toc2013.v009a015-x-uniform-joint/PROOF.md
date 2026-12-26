# Proof: Joint Proximity and Support Containment for Almost $(X \times X)$-Uniform Distributions

This resolves the first open problem in Section 6 (*Summary and open problems*, p. 574 / PDF p. 16) of Noga Alon and Shachar Lovett, *Almost $k$-Wise vs. $k$-Wise Independent Permutations, and Uniformity for General Group Actions*, *Theory of Computing* **9**(15), pp. 559–577 (`doi:10.4086/toc.2013.v009a015`, published May 30, 2013; `CC BY 3.0`), in the almost $(X \times X)$-uniform regime of Theorem 1.6 — while simultaneously strengthening Theorem 1.6's error threshold from $\frac{1}{2}|X|^{-7}$ to $\frac{1}{2}|X|^{-4}$ and achieving distance $4\varepsilon |X|^4$ (matching Theorem 1.4's $3\varepsilon |X|^4$ up to a factor of $4/3$).

---

## Main Theorem

> **Theorem.** Let $G$ be a finite group acting on a finite nonempty set $X$. Let $\mu$ be a probability distribution on $G$ that is almost $(X \times X)$-uniform with error $\varepsilon$, where $0 \le \varepsilon < \frac{1}{2}|X|^{-4}$. Then there exists a single $X$-uniform probability distribution $\mu'$ on $G$ such that:
> 1. $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$ (in fact, $(1 - 2\varepsilon |X|^4)\,\mu'(g) \le \mu(g)$ for every $g \in G$), and
> 2. $\mathrm{dist}(\mu, \mu') = \sum_{g \in G} |\mu(g) - \mu'(g)| \le 4\varepsilon |X|^4$.

*(For $X = \emptyset$, every distribution is $X$-uniform, so $\mu' = \mu$ satisfies both conclusions trivially.)*

**Corollary (Permutations).** Let $G = S_n$ act on $X = [n]_k$ (sequences of $k$ distinct elements of $[n]$, $1 \le k \le n$, $|X| = (n)_k \le n^k$).
1. If $\mu$ on $S_n$ is almost $([n]_k \times [n]_k)$-uniform with error $\varepsilon < \frac{1}{2}(n)_k^{-4}$ (in particular $\varepsilon < \frac{1}{2}n^{-4k}$), then there exists a $k$-wise independent distribution $\mu'$ on $S_n$ with $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$ and $\mathrm{dist}(\mu, \mu') \le 4\varepsilon (n)_k^4 \le 4\varepsilon n^{4k}$.
2. Under the weaker hypothesis that $\mu$ is $\varepsilon$-almost $2k$-wise independent (constraining only $2k$-tuples of distinct elements, $2k \le n$), for every $1 \le r \le 2k$ summing over $2k - r$ extra coordinates yields error at most $(n - r)_{2k - r}\varepsilon \le n^{2k-1}\varepsilon$ on $r$-tuples; hence if $\varepsilon < \frac{1}{2}n^{-(6k-1)}$, there exists a $k$-wise independent distribution $\mu'$ on $S_n$ with $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$ and $\mathrm{dist}(\mu, \mu') \le 4\varepsilon n^{6k-1}$.

---

## Proof of the Main Theorem

All notation follows Alon–Lovett (2013): $R_X(g)_{x,y} = \mathbf{1}[g(x) = y]$ is the real permutation representation of $G$ on $\mathbb{C}^X$, $U_G$ is the uniform distribution on $G$, $p_{x,y} := \Pr_{h \in G}[h(x) = y] = R_X(U_G)_{x,y}$, $R(\mu) := \sum_{g \in G} \mu(g) R(g)$, $\mathrm{dist}(\mu, \mu') := \sum_{g \in G} |\mu(g) - \mu'(g)|$, $\|A\|_{\mathrm{Fr}} := (\sum |a_{i,j}|^2)^{1/2}$, and $u_+ := \max(0, u)$.

By Maschke's theorem and Fact 2.3 of Alon–Lovett, fix a unitary matrix $U \in \mathrm{U}(|X|)$ such that
$$U^{-1} R_X(g) U = e_0 \mathbf{1}(g) \oplus \bigoplus_{i=1}^t e_i R_i(g) \qquad (\forall g \in G),$$
where $\mathbf{1}$ is the trivial representation, $R_1, \dots, R_t$ are pairwise nonequivalent nontrivial unitary irreducible representations of $G$ of dimensions $d_i := \dim(R_i) \ge 1$, and $e_i \ge 1$ ($i = 1, \dots, t$). Because $X \ne \emptyset$ and every permutation matrix $R_X(g)$ fixes the nonzero all-ones vector $\mathbf{1}_X \in \mathbb{C}^X$, we have $e_0 \ge 1$. Consequently,
$$\sum_{i=1}^t d_i \le \sum_{i=1}^t e_i d_i = |X| - e_0 \le |X| - 1 < |X|,$$
and in particular $d_i < |X|$ for every $i \in [t]$.

If $t = 0$, then $R_X(g) = I_{|X|}$ for every $g \in G$, so every distribution on $G$ is $X$-uniform; setting $\mu' := \mu$ gives $\operatorname{supp}(\mu') = \operatorname{supp}(\mu)$, $(1 - 2\varepsilon |X|^4)\mu' \le \mu$, and $\mathrm{dist}(\mu, \mu') = 0 \le 4\varepsilon |X|^4$. Assume from now on that $t \ge 1$.

### Step 1: Primal–Dual LP Formulation

Let
$$V_X^0 := \left\{ g \mapsto \sum_{x, y \in X} c_{x, y}\big(R_X(g)_{x, y} - p_{x, y}\big) : c_{x, y} \in \mathbb{R} \right\}$$
be the real vector space of zero-mean functions spanned by the entries of $R_X(\cdot) - R_X(U_G)$. Consider the finite-dimensional linear program (primal) in variables $t \in \mathbb{R}$ and $(\nu(g))_{g \in G}$:
$$\begin{aligned}
\text{maximize} \quad & t \\
\text{subject to} \quad & 0 \le \nu(g) \le \mu(g) && (\forall g \in G), \\
& \sum_{g \in G} \nu(g) - t = 0, \\
& \sum_{g \in G} \nu(g)\big(R_X(g)_{x, y} - p_{x, y}\big) = 0 && (\forall x, y \in X).
\end{aligned}$$

The primal is feasible at $(t, \nu) = (0, 0)$ and bounded above by $t = \sum_{g \in G} \nu(g) \le \sum_{g \in G} \mu(g) = 1$. Hence it attains a finite maximum $t^* \in [0, 1]$ at some feasible $(t^*, \nu^*)$.

We write the dual LP with variables $y(g) \ge 0$ ($g \in G$), $s \in \mathbb{R}$, and $c_{x, y} \in \mathbb{R}$ ($x, y \in X$), defining $L(g) := \sum_{x, y \in X} c_{x, y}(R_X(g)_{x, y} - p_{x, y}) \in V_X^0$:
$$\begin{aligned}
\text{minimize} \quad & \sum_{g \in G} \mu(g)\, y(g) \\
\text{subject to} \quad & s \ge 1, \quad y(g) \ge 0, \quad y(g) \ge s + L(g) && (\forall g \in G).
\end{aligned}$$

*(Check weak duality: for any primal-feasible $(t, \nu)$ and dual-feasible $(y, s, c)$, since $0 \le \nu(g) \le \mu(g)$ and $y(g) \ge 0$, we have $\sum_g \mu(g) y(g) \ge \sum_g \nu(g) y(g) \ge \sum_g \nu(g)(s + L(g)) = s t + 0 \ge t$. Check Lagrangian: writing $\max_{t, \nu \ge 0} \min_{y \ge 0, s, c} \big[t + \sum_g y(g)(\mu(g) - \nu(g)) + s(\sum_g \nu(g) - t) + \sum_g \nu(g) L(g)\big]$, the coefficient of $t$ is $1 - s \le 0$ giving $s \ge 1$, and the coefficient of $\nu(g) \ge 0$ is $s + L(g) - y(g) \le 0$ giving $y(g) \ge s + L(g)$.)*

For any dual-feasible $(y, s, c)$, replacing $L$ by $L/s \in V_X^0$ gives $(1 + L(g)/s)_+ = \frac{1}{s}(s + L(g))_+ \le (s + L(g))_+ \le y(g)$ (since $s \ge 1$). Therefore, by strong linear programming duality,
$$t^* = \min_{L \in V_X^0} \mathbb{E}_{g \sim \mu}\!\big[(1 + L(g))_+\big].$$

Note that if $t^* > 0$, setting $\mu'(g) := \nu^*(g)/t^*$ yields a probability distribution on $G$ that is $X$-uniform ($\sum_g \mu'(g) R_X(g)_{x,y} = p_{x,y}$ for all $x, y \in X$), satisfies $t^* \mu'(g) = \nu^*(g) \le \mu(g)$ for every $g \in G$ (hence $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$), and satisfies
$$\mathrm{dist}(\mu, \mu') = \sum_{g \in G} \big|(\mu(g) - \nu^*(g)) - (\mu'(g) - \nu^*(g))\big| \le \sum_{g \in G} (\mu(g) - \nu^*(g)) + \sum_{g \in G} (\mu'(g) - \nu^*(g)) = 2(1 - t^*),$$
since both $\mu(g) - \nu^*(g) \ge 0$ and $\mu'(g) - \nu^*(g) = (1 - t^*)\mu'(g) \ge 0$ sum to $1 - t^*$.

It therefore suffices to prove that for every $L \in V_X^0$,
$$\mathbb{E}_{g \sim \mu}\!\big[(1 + L(g))_+\big] \ge 1 - 2\varepsilon |X|^4.$$

### Step 2: Sharpened Sup-Norm and Moment Bounds

Fix any $L \in V_X^0$. If $L \equiv 0$, then $\mathbb{E}_\mu[(1 + L)_+] = 1 \ge 1 - 2\varepsilon |X|^4$. Otherwise, $\mathbb{E}_{g \in G}[L(g)^2] > 0$; write $L = \sigma L_0$ with $\sigma := (\mathbb{E}_{g \in G}[L(g)^2])^{1/2} > 0$ and $L_0 \in V_X^0$ satisfying $\mathbb{E}_{g \in G}[L_0(g)^2] = 1$.

Conjugating $R_X(g)$ by $U$ expresses $L_0(g)$ as a $\mathbb{C}$-linear combination of $\mathbf{1}(g)$ and the matrix entries $R_i(g)_{j, k}$ ($i \in [t]$, $j, k \in [d_i]$). Because $\mathbb{E}_{g \in G}[L_0(g)] = 0$ and $\mathbb{E}_{g \in G}[R_i(g)_{j, k}] = 0$ for every nontrivial $R_i$ by Schur's lemma, the coefficient of $\mathbf{1}(g)$ vanishes. Hence there exist complex coefficients $\lambda_{i, j, k} \in \mathbb{C}$ such that
$$L_0(g) = \sum_{i=1}^t \sum_{j, k \in [d_i]} \lambda_{i, j, k}\, R_i(g)_{j, k} \qquad (\forall g \in G).$$

Since $L_0$ is real-valued, Schur's lemma gives
$$1 = \mathbb{E}_{g \in G}\!\big[L_0(g)^2\big] = \mathbb{E}_{g \in G}\!\big[L_0(g)\overline{L_0(g)}\big] = \sum_{i=1}^t \sum_{j, k \in [d_i]} \frac{|\lambda_{i, j, k}|^2}{d_i}. \tag{1}$$

1. **Sup-norm bound ($\|L_0\|_\infty < |X|^{1.5}$).** Since each $R_i(g)$ is unitary, $|R_i(g)_{j, k}| \le 1$. By Cauchy–Schwarz and (1), for every $g \in G$,
   $$|L_0(g)| \le \sum_{i=1}^t \sum_{j, k \in [d_i]} \frac{|\lambda_{i, j, k}|}{\sqrt{d_i}} \cdot \sqrt{d_i} \le \left(\sum_{i=1}^t \sum_{j, k \in [d_i]} \frac{|\lambda_{i, j, k}|^2}{d_i}\right)^{1/2} \left(\sum_{i=1}^t d_i^3\right)^{1/2} = \left(\sum_{i=1}^t d_i^3\right)^{1/2}.$$
   Since $d_i \ge 1$ and $\sum_{i=1}^t d_i < |X|$, we have $\sum_{i=1}^t d_i^3 \le (\sum_{i=1}^t d_i)^3 < |X|^3$, so $\|L_0\|_\infty < |X|^{1.5}$.

2. **Frobenius decomposition of $R_{X \times X}(\mu - U_G)$.** Let $M := R_{X \times X}(\mu) - R_{X \times X}(U_G)$. Since $\mu$ is almost $(X \times X)$-uniform with error $\varepsilon$, every one of the $|X|^4$ entries of $M$ has magnitude at most $\varepsilon$, so $\|M\|_{\mathrm{Fr}}^2 \le \varepsilon^2 |X|^4$. Because $R_X(g)$ is real, $R_{X \times X}(g) = R_X(g) \otimes R_X(g) = R_X(g) \otimes \overline{R_X(g)}$. Conjugating by the unitary matrix $U \otimes \overline{U}$ yields the block-diagonal representation
   $$e_0^2 \mathbf{1} \oplus \bigoplus_{i=1}^t e_0 e_i (R_i \oplus \overline{R_i}) \oplus \bigoplus_{i, i' = 1}^t e_i e_{i'} (R_i \otimes \overline{R_{i'}}).$$
   Applying this to $\mu - U_G \in \mathbb{R}[G]$ (noting $\mathbf{1}(\mu - U_G) = 0$ and $R_i(U_G) = \overline{R_i}(U_G) = 0$ by Schur's lemma) and using unitary invariance of $\|\cdot\|_{\mathrm{Fr}}$, we obtain
   $$\sum_{i=1}^t e_0 e_i \big(\|R_i(\mu)\|_{\mathrm{Fr}}^2 + \|\overline{R_i}(\mu)\|_{\mathrm{Fr}}^2\big) + \sum_{i, i' = 1}^t e_i e_{i'} \|E^{(i, i')}\|_{\mathrm{Fr}}^2 = \|M\|_{\mathrm{Fr}}^2 \le \varepsilon^2 |X|^4, \tag{2}$$
   where $E^{(i, i')} := (R_i \otimes \overline{R_{i'}})(\mu - U_G)$. Since $e_0, e_1, \dots, e_t \ge 1$ and $\mu$ is real (so $\overline{R_i}(\mu) = \overline{R_i(\mu)}$ and $\|\overline{R_i}(\mu)\|_{\mathrm{Fr}} = \|R_i(\mu)\|_{\mathrm{Fr}}$), (2) implies
   $$2 \sum_{i=1}^t \|R_i(\mu)\|_{\mathrm{Fr}}^2 \le \varepsilon^2 |X|^4 \qquad \text{and} \qquad \sum_{i, i' = 1}^t \|E^{(i, i')}\|_{\mathrm{Fr}}^2 \le \varepsilon^2 |X|^4. \tag{3}$$

3. **First-moment bound ($|\mathbb{E}_\mu[L_0]| \le \varepsilon |X|^{2.5}$).** By Cauchy–Schwarz, (1), $d_i < |X|$, and (3),
   $$|\mathbb{E}_\mu[L_0]| = \left|\sum_{i=1}^t \sum_{j, k \in [d_i]} \lambda_{i, j, k}\, R_i(\mu)_{j, k}\right| \le \left(\sum_{i, j, k} \frac{|\lambda_{i, j, k}|^2}{d_i}\right)^{1/2} \left(\sum_{i=1}^t d_i \|R_i(\mu)\|_{\mathrm{Fr}}^2\right)^{1/2} \le \left(|X| \cdot \frac{\varepsilon^2 |X|^4}{2}\right)^{1/2} \le \varepsilon |X|^{2.5}.$$

4. **Second-moment bound ($|\mathbb{E}_\mu[L_0^2] - 1| \le \varepsilon |X|^3$).** Because $L_0$ is real,
   $$L_0(g)^2 = L_0(g)\overline{L_0(g)} = \sum_{i, i' = 1}^t \sum_{j, k \in [d_i]} \sum_{j', k' \in [d_{i'}]} \lambda_{i, j, k}\overline{\lambda_{i', j', k'}}\, (R_i \otimes \overline{R_{i'}})(g)_{(j, j'), (k, k')}.$$
   Subtracting $\mathbb{E}_{g \in G}[L_0(g)^2] = 1$ and applying Cauchy–Schwarz with (1), $d_i d_{i'} < |X|^2$, and (3),
   $$|\mathbb{E}_\mu[L_0^2] - 1| \le \left(\sum_{i, i', j, k, j', k'} \frac{|\lambda_{i, j, k}|^2 |\lambda_{i', j', k'}|^2}{d_i d_{i'}}\right)^{1/2} \left(\sum_{i, i' = 1}^t d_i d_{i'} \|E^{(i, i')}\|_{\mathrm{Fr}}^2\right)^{1/2} \le 1 \cdot \left(|X|^2 \cdot \varepsilon^2 |X|^4\right)^{1/2} = \varepsilon |X|^3.$$

### Step 3: Two-Case Lower Bound on $\mathbb{E}_\mu[(1 + \sigma L_0)_+]$

Let $\varepsilon \in [0, \frac{1}{2}|X|^{-4})$ and consider any $\sigma > 0$. Since $|X| \ge 1$, we have $\varepsilon |X|^3 \le \varepsilon |X|^4 < \frac{1}{2}$.

- **Case 1 ($0 < \sigma \le 2|X|^{1.5}$).** Using the pointwise inequality $(1 + u)_+ \ge 1 + u$ ($\forall u \in \mathbb{R}$) and the first-moment bound,
  $$\mathbb{E}_\mu[(1 + \sigma L_0)_+] \ge 1 + \sigma \mathbb{E}_\mu[L_0] \ge 1 - \sigma \cdot \varepsilon |X|^{2.5} \ge 1 - 2\varepsilon |X|^4.$$

- **Case 2 ($\sigma > 2|X|^{1.5}$).** Using $(1 + u)_+ \ge u_+ = \frac{|u| + u}{2}$ ($\forall u \in \mathbb{R}$) and $|L_0(g)| \ge L_0(g)^2 / |X|^{1.5}$ (which holds for all $g \in G$ since $|L_0(g)| < |X|^{1.5}$), we obtain
  $$\mathbb{E}_\mu[(L_0)_+] = \frac{\mathbb{E}_\mu[|L_0|] + \mathbb{E}_\mu[L_0]}{2} \ge \frac{(1 - \varepsilon |X|^3)/|X|^{1.5} - \varepsilon |X|^{2.5}}{2} = \frac{1 - \varepsilon |X|^3 - \varepsilon |X|^4}{2|X|^{1.5}} \ge \frac{1 - 2\varepsilon |X|^4}{2|X|^{1.5}} > 0.$$
  Multiplying by $\sigma > 2|X|^{1.5}$ yields
  $$\mathbb{E}_\mu[(1 + \sigma L_0)_+] \ge \sigma\,\mathbb{E}_\mu[(L_0)_+] > 2|X|^{1.5} \cdot \frac{1 - 2\varepsilon |X|^4}{2|X|^{1.5}} = 1 - 2\varepsilon |X|^4.$$

In both cases (and for $L \equiv 0$), $\mathbb{E}_\mu[(1 + L)_+] \ge 1 - 2\varepsilon |X|^4 > 0$. By Step 1, $t^* \ge 1 - 2\varepsilon |X|^4 > 0$, so $\mu' := \nu^*/t^*$ is an $X$-uniform distribution on $G$ satisfying $(1 - 2\varepsilon |X|^4)\mu' \le \mu$, $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$, and $\mathrm{dist}(\mu, \mu') \le 2(1 - t^*) \le 4\varepsilon |X|^4$. $\square$

---

## Proof of Corollary (Permutations)

For $G = S_n$ and $X = [n]_k$, $|X| = (n)_k \le n^k$, so (1) is an immediate specialization of the Main Theorem. For (2), let $((x_1, x_2), (y_1, y_2)) \in (X \times X)^2$, and let $r \in \{1, \dots, 2k\}$ be the number of distinct elements occurring in the concatenated $2k$-tuple $(x_1, x_2)$. If $(y_1, y_2)$ does not have the exact same equality pattern as $(x_1, x_2)$, then $\Pr_{\pi \sim \mu}[\pi(x_1, x_2) = (y_1, y_2)] = 0 = \Pr_{\pi \in S_n}[\pi(x_1, x_2) = (y_1, y_2)]$. Otherwise, fixing any $2k - r$ distinct elements of $[n]$ outside the support of $(x_1, x_2)$ and summing over all $(n - r)_{2k - r}$ valid distinct images in $[n]$ outside the support of $(y_1, y_2)$ shows that
$$\big|\Pr_{\pi \sim \mu}[\pi(x_1, x_2) = (y_1, y_2)] - \Pr_{\pi \in S_n}[\pi(x_1, x_2) = (y_1, y_2)]\big| \le (n - r)_{2k - r}\,\varepsilon \le n^{2k - 1}\varepsilon$$
(since $r \ge 1$ gives $(n - r)_{2k - r} \le (n - 1)_{2k - 1} \le n^{2k - 1}$). Thus $\mu$ is almost $(X \times X)$-uniform with error at most $n^{2k - 1}\varepsilon < \frac{1}{2}n^{-4k} \le \frac{1}{2}|X|^{-4}$, and the Main Theorem yields a $k$-wise independent $\mu'$ with $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$ and $\mathrm{dist}(\mu, \mu') \le 4 (n^{2k - 1}\varepsilon) |X|^4 \le 4\varepsilon n^{6k - 1}$. $\square$

---

## Remark on Almost $X$-Uniform Alone

The $(X \times X)$-uniformity hypothesis cannot be dropped to almost $X$-uniformity with $\varepsilon = O(1/|X|)$: for $G = \mathbb{F}_2^n$ (even $n$) acting on $X = [n] \times \mathbb{F}_2$ ($|X| = 2n$, so $X$-uniform = $1$-wise independent bits), the uniform distribution on strings of Hamming weight $\frac{n}{2} + 1$ has $X$-uniformity error $\varepsilon = \frac{1}{n} = \frac{2}{|X|}$, yet supports **no** $1$-wise independent distribution (since every element in its support satisfies $\sum_{i=1}^n (-1)^{g_i} = -2 \ne 0$). More generally, Alon–Lovett's Theorem 1.6 itself requires almost $(X \times X)$-uniformity (not merely almost $X$-uniformity), and our theorem resolves the joint problem $\mu' = \mu''$ under an even strictly weaker hypothesis ($\varepsilon < \frac{1}{2}|X|^{-4}$ vs. $\varepsilon < \frac{1}{2}|X|^{-7}$).
