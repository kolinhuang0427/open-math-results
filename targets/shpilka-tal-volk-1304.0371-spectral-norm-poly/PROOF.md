# Disproof of the $\mathrm{poly}(n, A)$ Parity Decision Tree Size Conjecture (`shpilka-tal-volk-1304.0371`)

## Scope and Exact Statement Refuted

From Amir Shpilka, Avishay Tal, and Ben Lee Volk, *"On the Structure of Boolean Functions with Small Spectral Norm"*, `arXiv:1304.0371v2` (*ITCS 2014*; *Comput. Complexity* 2015, `DOI:10.1007/s00037-015-0110-y`), §Conclusions and open problems (`1304.0371.src`, `§\label{sec:open}`):

> *"We do not believe that the bound given in Equation~\eqref{eq:GS} is tight. Perhaps it is even true that one could represent $f$ as a sum of polynomially (in $A$) many characteristic functions of subspaces (note that this is not true for functions over general abelian groups. See \cite{GreenSanders08b}). Similarly, we do not believe that the bounds we obtain in Theorems~\ref{thm:PDT} and \ref{thm:p-PDT} are tight. It seems more reasonable to believe that the true bound should be $\poly(n,A)$."*

- **Refuted (this proof):** The second conjecture — that every Boolean function $f : \mathbb{Z}_p^n \to \{0,1\}$ (or $\{-1,+1\}$) with spectral norm $A = \|\hat{f}\|_1 = \sum_{\alpha \in \mathbb{Z}_p^n} |\hat{f}(\alpha)|$ can be computed by a $\oplus_p$-decision tree ($\oplus_p$-DT, where $\mathrm{size}_{\oplus_p}(f)$ is the minimum number of leaves, matching `1304.0371.src`) of size $\mathrm{poly}(n, A)$ (Theorems~\ref{thm:PDT} and~\ref{thm:p-PDT}). In fact, we disprove $\mathrm{poly}(n, A)$ **unconditionally for every prime $p \ge 2$**, for **both** $\{0,1\}$ and $\{-1,+1\}$ codomains, and for **both** homogeneous and affine $\oplus_p$-decision trees:
  - Setting $r = 2^k$ ($n = k 2^k$, $A < 2^k \le n$, and $A' = \|1 - 2f\|_1 < 2^{k+1} + 1 \le 2n + 1$), we obtain
    $$\mathrm{size}_{\oplus_p}(f_{k,2^k,p}) \ge \left(\frac{2^{k-1}}{k}\right)^k = 2^{k^2 - k - k\log_2 k} = n^{(1 - o(1))\log_2 n} = \omega\big(\mathrm{poly}(n, A')\big).$$
  - Even for **fixed** $k \ge 1$ as $r \to \infty$ ($n = kr$, $A < 2^k = O(1)$, $A' < 2^{k+1} + 1 = O(1)$),
    $$\mathrm{size}_{\oplus_p}(f_{k,r,p}) \ge \frac{(r - k + 1)^k}{k!} = \Omega_k(n^k),$$
    so any bound $C(A) \cdot n^{d(A)}$ must have $d(A) = \Omega(\log A)$ (showing the $n^{\Omega(A)}$ vs. $n^{\Omega(\log A)}$ exponent, not $\mathrm{poly}(n, A)$).
- **Still open (explicitly NOT claimed):** The first conjecture (tightness of Green–Sanders Equation~\eqref{eq:GS}: representing $f : \mathbb{F}_2^n \to \{0,1\}$ with $\|\hat{f}\|_1 \le A$ as $\sum_{i=1}^{\mathrm{poly}(A)} \pm \mathbf{1}_{V_i}$ for affine subspaces $V_i$) is **not** refuted by our family, since $f_{k,r,p}(x^{(1)}, \dots, x^{(k)}) = \prod_{j=1}^k (1 - \mathbf{1}_{\{0^r\}}(x^{(j)})) = \sum_{S \subseteq [k]} (-1)^{|S|} \mathbf{1}_{V_S}$ uses exactly $2^k$ affine subspaces (polynomial in $A = (2 - 2p^{-r})^k$).

*(Note on conventions in `1304.0371.src`: `§Preliminaries` defines $\omega = e^{2\pi i/p}$, $\chi_\alpha(x) = \omega^{\langle \alpha, x \rangle}$, $\hat{f}(\alpha) = \mathbb{E}_x[f(x)\overline{\chi_\alpha(x)}]$, $\|\hat{f}\|_1 = \sum_\alpha |\hat{f}(\alpha)|$, and $\mathrm{size}_\oplus(f)$ as the minimum number of leaves of a $\oplus$-DT computing $f$. Since the number of total nodes exceeds the number of leaves, which is at least the number of $1$-leaves $L_1(T)$, lower-bounding $L_1(T)$ covers both leaf-count and node-count size conventions.)*

---

## Construction: $\mathrm{AND}_k \circ \mathrm{OR}_{r,p}$

Fix a prime $p \ge 2$, an integer $k \ge 0$, and a tuple $\mathbf{r} = (r_1, \dots, r_k) \in \mathbb{Z}_{\ge 0}^k$. Let $D_{\mathbf{r},p} := \mathbb{Z}_p^{r_1} \times \cdots \times \mathbb{Z}_p^{r_k}$ (with $\mathbb{Z}_p^0 := \{0\}$ and $D_{(),p} := \{0\}$). Define $f_{\mathbf{r},p} : D_{\mathbf{r},p} \to \{0,1\}$ by
$$f_{\mathbf{r},p}(x^{(1)}, \dots, x^{(k)}) := \prod_{j=1}^k \mathbf{1}\!\left[x^{(j)} \neq 0^{r_j}\right],$$
where for $r_j = 0$ the single point $0 \in \mathbb{Z}_p^0$ satisfies $\mathbf{1}[0 \neq 0] = 0$, and for $k = 0$ the empty product is the constant function $1$. For uniform block size $r_1 = \cdots = r_k = r$, write $f_{k,r,p} := f_{(r,\dots,r),p}$ (on $n = kr$ variables over $\mathbb{Z}_p$), and write $g_{k,r,p} := 1 - 2 f_{k,r,p} : \mathbb{Z}_p^{kr} \to \{-1,+1\}$.

Notice that $g_{k,r,p}$ has the exact same $\oplus_p$-DT complexity as $f_{k,r,p}$ (relabeling leaves $0 \mapsto +1$ and $1 \mapsto -1$).

---

## Lemma 1 (Exact Spectral Norm Upper Bound)

For every prime $p \ge 2$, every $k \ge 1$, and every $r \ge 1$:
1. $\|\widehat{f_{k,r,p}}\|_1 = \left(2 - \frac{2}{p^r}\right)^k < 2^k$.
2. $\|\widehat{g_{k,r,p}}\|_1 = \left|1 - 2\left(1 - \frac{1}{p^r}\right)^k\right| + 2\left(\left(2 - \frac{2}{p^r}\right)^k - \left(1 - \frac{1}{p^r}\right)^k\right) \le 1 + 2\left(2 - \frac{2}{p^r}\right)^k < 2^{k+1} + 1$.

### Proof

Write $h(u) := \mathbf{1}[u \neq 0^r] = 1 - \mathbf{1}_{\{0^r\}}(u)$ for $u \in \mathbb{Z}_p^r$. For any $\alpha \in \mathbb{Z}_p^r$,
$$\hat{h}(\alpha) = \mathbb{E}_{u \in \mathbb{Z}_p^r}\!\left[\big(1 - \mathbf{1}_{\{0^r\}}(u)\big)\omega^{-\langle \alpha, u \rangle}\right] = \mathbf{1}[\alpha = 0^r] - \frac{1}{p^r},$$
since $\mathbb{E}_u[\omega^{-\langle \alpha, u \rangle}] = \mathbf{1}[\alpha = 0^r]$ and $\omega^{-\langle \alpha, 0^r \rangle} = 1$. Thus:
- $|\hat{h}(0^r)| = 1 - p^{-r}$ (as $p^r \ge 2$), and
- $|\hat{h}(\alpha)| = p^{-r}$ for each of the $p^r - 1$ nonzero $\alpha \in \mathbb{Z}_p^r$.

Hence
$$\|\hat{h}\|_1 = \left(1 - \frac{1}{p^r}\right) + (p^r - 1)\frac{1}{p^r} = 2 - \frac{2}{p^r} < 2.$$
Because $f_{k,r,p}(x^{(1)}, \dots, x^{(k)}) = \prod_{j=1}^k h(x^{(j)})$ splits over disjoint variable blocks and $\omega^{-\langle \alpha, x \rangle} = \prod_{j=1}^k \omega^{-\langle \alpha^{(j)}, x^{(j)} \rangle}$, the Fourier coefficients factorize:
$$\widehat{f_{k,r,p}}(\alpha^{(1)}, \dots, \alpha^{(k)}) = \prod_{j=1}^k \hat{h}(\alpha^{(j)}).$$
Taking absolute values and summing over all $(\alpha^{(1)}, \dots, \alpha^{(k)}) \in (\mathbb{Z}_p^r)^k$ yields
$$\|\widehat{f_{k,r,p}}\|_1 = \prod_{j=1}^k \|\hat{h}\|_1 = \left(2 - \frac{2}{p^r}\right)^k < 2^k.$$
For $g_{k,r,p} = 1 - 2 f_{k,r,p}$, we have $\widehat{g_{k,r,p}}(0) = 1 - 2\widehat{f_{k,r,p}}(0) = 1 - 2(1 - p^{-r})^k$ and $\widehat{g_{k,r,p}}(\alpha) = -2\widehat{f_{k,r,p}}(\alpha)$ for all $\alpha \neq 0$, giving (2) (and the inequality follows from the triangle inequality $\|1 - 2f_{k,r,p}\|_1 \le 1 + 2\|\widehat{f_{k,r,p}}\|_1$). $\square$

---

## Lemma 2 (Affine Pullback Preserves $\oplus_p$-DT Leaf Count)

Let $T$ be an affine $\oplus_p$-DT on $\mathbb{Z}_p^n$ (every internal node queries $\langle w, x \rangle + c \in \mathbb{Z}_p$ for some $w \in \mathbb{Z}_p^n$, $c \in \mathbb{Z}_p$, branching into $p$ children labeled $\lambda \in \mathbb{Z}_p$) computing $f : \mathbb{Z}_p^n \to \{0,1\}$. For any $m \ge 0$ and any affine map $\Psi : \mathbb{Z}_p^m \to \mathbb{Z}_p^n$, $\Psi(u) = v_0 + L(u)$ (where $L$ is $\mathbb{Z}_p$-linear and $v_0 \in \mathbb{Z}_p^n$), there exists a **homogeneous** $\oplus_p$-DT $T'$ on $\mathbb{Z}_p^m$ computing $f \circ \Psi$ with $L_1(T') \le L_1(T)$ and $\mathrm{size}(T') \le \mathrm{size}(T)$, where $L_1(\cdot)$ denotes the number of $1$-leaves and $\mathrm{size}(\cdot)$ the total number of leaves.

### Proof

By structural induction on $T$. If $T$ is a leaf labeled $b \in \{0,1\}$, set $T' := T$; clearly $T'$ computes the constant $b = f(\Psi(u))$ with $L_1(T') = L_1(T)$ and $\mathrm{size}(T') = \mathrm{size}(T) = 1$.

Otherwise, the root of $T$ queries $\langle w, x \rangle + c$ with children $(T_\lambda)_{\lambda \in \mathbb{Z}_p}$. Let $L^\top(w) \in \mathbb{Z}_p^m$ be the unique vector satisfying $\langle w, L(u) \rangle = \langle L^\top(w), u \rangle$ for all $u \in \mathbb{Z}_p^m$ (for $m = 0$, $L^\top(w) = 0$), and let $d := \langle w, v_0 \rangle + c \in \mathbb{Z}_p$. Then $\langle w, \Psi(u) \rangle + c = \langle L^\top(w), u \rangle + d$ for all $u \in \mathbb{Z}_p^m$.
- If $L^\top(w) = 0$, then $f(\Psi(u))$ is computed by $T_d \circ \Psi$; by induction, take $T'$ to be the pullback of $T_d$, satisfying $L_1(T') \le L_1(T_d) \le L_1(T)$ and $\mathrm{size}(T') \le \mathrm{size}(T_d) < \mathrm{size}(T)$.
- If $L^\top(w) \neq 0$, let $T'_\mu$ be the pullback of $T_{\mu + d \bmod p}$ for each $\mu \in \mathbb{Z}_p$, and form $T'$ by querying the homogeneous linear form $\langle L^\top(w), u \rangle$ at the root with child $T'_\mu$ on branch $\mu$. For every $u \in \mathbb{Z}_p^m$, letting $\mu = \langle L^\top(w), u \rangle$, we have $\langle w, \Psi(u) \rangle + c = \mu + d \pmod p$, so $T'(u) = T'_\mu(u) = T_{\mu+d}(\Psi(u)) = f(\Psi(u))$. Moreover, $\mu \mapsto \mu + d \bmod p$ is a bijection on $\mathbb{Z}_p$, so $L_1(T') = \sum_\mu L_1(T'_\mu) \le \sum_\lambda L_1(T_\lambda) = L_1(T)$ and $\mathrm{size}(T') = \sum_\mu \mathrm{size}(T'_\mu) \le \sum_\lambda \mathrm{size}(T_\lambda) = \mathrm{size}(T)$. $\square$

---

## Theorem 1 (Lower Bound on $1$-Leaves of $\oplus_p$-DTs for $f_{\mathbf{r},p}$)

For every prime $p \ge 2$ and every integer $k \ge 0$, define $Q_k : \mathbb{Z}_{\ge 0}^k \to \mathbb{Q}_{\ge 0}$ by
$$Q_0() := 1, \qquad Q_k(r_1, \dots, r_k) := \frac{1}{k!} \prod_{j=1}^k \max(0,\, r_j - k + 1) \quad (k \ge 1).$$
Then for every $\mathbf{r} \in \mathbb{Z}_{\ge 0}^k$ and every (homogeneous or affine) $\oplus_p$-DT $T$ computing $f_{\mathbf{r},p}$ on $D_{\mathbf{r},p}$,
$$L_1(T) \ge Q_k(\mathbf{r}).$$

### Proof

We proceed by induction on the pair $(k, \mathrm{size}(T))$ ordered lexicographically.

- **Case $k = 0$:** $f_{(),p}$ is the constant $1$ on the singleton $D_{(),p} = \{0\}$. Every tree $T$ computing it has at least one $1$-leaf (reachable by $0$), so $L_1(T) \ge 1 = Q_0()$.
- **Case $k \ge 1$ and $\min_{j \in [k]} r_j \le k - 1$:** Then $Q_k(\mathbf{r}) = 0 \le L_1(T)$ trivially.
- **Inductive case ($k \ge 1$ and $r_j \ge k$ for all $j \in [k]$):** In particular $r_j \ge 1$ for every $j$, so $f_{\mathbf{r},p}$ is non-constant ($f_{\mathbf{r},p}(0,\dots,0) = 0$ while $f_{\mathbf{r},p}(e_1,\dots,e_1) = 1$). Hence $T$ cannot be a single leaf. Let the root of $T$ query $\langle a, x \rangle + c$ with children $(T_\lambda)_{\lambda \in \mathbb{Z}_p}$, where $a = (a^{(1)}, \dots, a^{(k)}) \in D_{\mathbf{r},p}$ and $c \in \mathbb{Z}_p$.
  - If $a = 0$, then branch $\lambda = c$ covers all of $D_{\mathbf{r},p}$, so $T_c$ computes $f_{\mathbf{r},p}$ with $\mathrm{size}(T_c) < \mathrm{size}(T)$. By induction on $(k, \mathrm{size}(T_c))$, $L_1(T) \ge L_1(T_c) \ge Q_k(\mathbf{r})$.
  - Suppose $a \neq 0$, and let $A := \{j \in [k] : a^{(j)} \neq 0\} \neq \emptyset$. Relabeling the root branches by $\lambda \mapsto \lambda - c \bmod p$, we may assume without loss of generality that branch $\lambda \in \mathbb{Z}_p$ corresponds to $\langle a, x \rangle = \lambda$.
    For each $j \in [k]$, let $E_j := \{u \in \mathbb{Z}_p^{r_j} : \langle a^{(j)}, u \rangle = 0\}$. Since $\mathbb{Z}_p$ is a field, $E_j$ is a $\mathbb{Z}_p$-linear subspace of dimension $r'_j := r_j - \mathbf{1}_{j \in A}$ (if $j \in A$, the nonzero linear functional $u \mapsto \langle a^{(j)}, u \rangle$ is surjective onto $\mathbb{Z}_p$, so its kernel has dimension $r_j - 1$; if $j \notin A$, $E_j = \mathbb{Z}_p^{r_j}$). Set $\mathbf{r}' := (r'_1, \dots, r'_k) \in \mathbb{Z}_{\ge 0}^k$, and fix $\mathbb{Z}_p$-linear isomorphisms $\phi_j : \mathbb{Z}_p^{r'_j} \xrightarrow{\sim} E_j$.

    1. **Branch $\lambda = 0$:** Consider the linear map $\Phi : D_{\mathbf{r}',p} \to D_{\mathbf{r},p}$ given by $\Phi(u^{(1)}, \dots, u^{(k)}) = (\phi_1(u^{(1)}), \dots, \phi_k(u^{(k)}))$. For all $u \in D_{\mathbf{r}',p}$,
       $$\langle a, \Phi(u) \rangle = \sum_{j=1}^k \langle a^{(j)}, \phi_j(u^{(j)}) \rangle = 0,$$
       so $\Phi(u)$ enters child $T_0$. Because each $\phi_j$ is an injective linear map, $\phi_j(u^{(j)}) = 0 \iff u^{(j)} = 0$, whence $f_{\mathbf{r},p}(\Phi(u)) = f_{\mathbf{r}',p}(u)$. By Lemma~2, pulling back $T_0$ along $\Phi$ yields a $\oplus_p$-DT $T'_0$ computing $f_{\mathbf{r}',p}$ with $L_1(T'_0) \le L_1(T_0)$ and $\mathrm{size}(T'_0) \le \mathrm{size}(T_0) < \mathrm{size}(T)$. By the induction hypothesis on $(k, \mathrm{size}(T'_0))$,
       $$L_1(T_0) \ge L_1(T'_0) \ge Q_k(\mathbf{r}').$$

    2. **Branch $\lambda = 1$:** Choose $i \in A$ minimizing $r_i$. Since $a^{(i)} \neq 0$ and $\mathbb{Z}_p$ is a field, there exists $v_i \in \mathbb{Z}_p^{r_i}$ with $\langle a^{(i)}, v_i \rangle = 1$; in particular $v_i \neq 0^{r_i}$. Let $\mathbf{r}'_{-i} := (r'_j)_{j \in [k] \setminus \{i\}} \in \mathbb{Z}_{\ge 0}^{k-1}$, and define the affine map $\Psi : D_{\mathbf{r}'_{-i},p} \to D_{\mathbf{r},p}$ placing $v_i$ in block $i$ and $\phi_j(u^{(j)})$ in each block $j \neq i$. For all $u \in D_{\mathbf{r}'_{-i},p}$,
       $$\langle a, \Psi(u) \rangle = \langle a^{(i)}, v_i \rangle + \sum_{j \neq i} \langle a^{(j)}, \phi_j(u^{(j)}) \rangle = 1 + 0 = 1,$$
       so $\Psi(u)$ enters child $T_1$, and since $v_i \neq 0^{r_i}$ and each $\phi_j$ is a linear isomorphism onto $E_j$,
       $$f_{\mathbf{r},p}(\Psi(u)) = 1 \cdot \prod_{j \neq i} \mathbf{1}[u^{(j)} \neq 0^{r'_j}] = f_{\mathbf{r}'_{-i},p}(u).$$
       By Lemma~2, pulling back $T_1$ along $\Psi$ yields a $\oplus_p$-DT $T'_1$ computing $f_{\mathbf{r}'_{-i},p}$ with $L_1(T'_1) \le L_1(T_1)$. By the induction hypothesis on $k - 1$,
       $$L_1(T_1) \ge L_1(T'_1) \ge Q_{k-1}(\mathbf{r}'_{-i}).$$

    3. **Combining branches:** Since $T_0$ and $T_1$ are distinct child subtrees of $T$ (and any remaining branches $\lambda \in \{2,\dots,p-1\}$ contribute at least $0$ additional $1$-leaves),
       $$L_1(T) \ge L_1(T_0) + L_1(T_1) \ge Q_k(\mathbf{r}') + Q_{k-1}(\mathbf{r}'_{-i}).$$

    4. **Algebraic inequality $Q_k(\mathbf{r}') + Q_{k-1}(\mathbf{r}'_{-i}) \ge Q_k(\mathbf{r})$:**
       If $k = 1$, then $A = \{1\}$, $r_1 \ge 1$, $r'_1 = r_1 - 1$, and $Q_1(r_1 - 1) + Q_0() = (r_1 - 1) + 1 = r_1 = Q_1(r_1)$.

       Now suppose $k \ge 2$. Set $x_j := r_j - k + 1$ and $y_j := r'_j - k + 1 = x_j - \mathbf{1}_{j \in A}$ for each $j \in [k]$. Since $r_j \ge k$, we have $x_j \ge 1$ and $y_j \ge 0$ for all $j \in [k]$, so
       $$Q_k(\mathbf{r}) = \frac{1}{k!} \prod_{j=1}^k x_j, \qquad Q_k(\mathbf{r}') = \frac{1}{k!} \prod_{j=1}^k y_j.$$
       For every $j \neq i$, we have $r'_j - (k-1) + 1 = y_j + 1 \ge x_j \ge 1$ (equality holds if $j \in A$, and $y_j + 1 = x_j + 1 > x_j$ if $j \notin A$), so
       $$Q_{k-1}(\mathbf{r}'_{-i}) = \frac{1}{(k-1)!} \prod_{j \neq i} (y_j + 1) \ge \frac{1}{(k-1)!} \prod_{j \neq i} x_j.$$
       Enumerate $A = \{j_1, \dots, j_s\}$ ($1 \le s \le k$). For $0 \le m \le s$, let
       $$P_m := \left(\prod_{a=1}^{m} y_{j_a}\right)\left(\prod_{b=m+1}^{s} x_{j_b}\right)\left(\prod_{j \notin A} x_j\right),$$
       so $P_0 = \prod_{j=1}^k x_j$ and $P_s = \prod_{j=1}^k y_j$. Because $x_{j_m} - y_{j_m} = 1$, $0 \le y_{j_a} \le x_{j_a}$, and all $x_j \ge 1$,
       $$P_{m-1} - P_m = (x_{j_m} - y_{j_m})\left(\prod_{a=1}^{m-1} y_{j_a}\right)\left(\prod_{b=m+1}^{s} x_{j_b}\right)\left(\prod_{j \notin A} x_j\right) \le \prod_{j \neq j_m} x_j.$$
       By the choice of $i \in A$ minimizing $r_i$, we have $1 \le x_i \le x_{j_m}$, hence $\prod_{j \neq j_m} x_j \le \prod_{j \neq i} x_j$. Summing over $m = 1, \dots, s$ gives
       $$\prod_{j=1}^k x_j - \prod_{j=1}^k y_j = P_0 - P_s = \sum_{m=1}^s (P_{m-1} - P_m) \le s \prod_{j \neq i} x_j \le k \prod_{j \neq i} x_j.$$
       Dividing by $k!$ yields
       $$Q_k(\mathbf{r}) - Q_k(\mathbf{r}') \le \frac{k}{k!}\prod_{j \neq i} x_j = \frac{1}{(k-1)!}\prod_{j \neq i} x_j \le Q_{k-1}(\mathbf{r}'_{-i}),$$
       so $Q_k(\mathbf{r}') + Q_{k-1}(\mathbf{r}'_{-i}) \ge Q_k(\mathbf{r})$.

This completes the induction. $\square$

---

## Corollary (Disproof of $\mathrm{poly}(n, A)$ PDT Size for Every Prime $p \ge 2$)

For every prime $p \ge 2$ and every integer $k \ge 1$, set $r := 2^k$ and consider $f_{k,2^k,p} : \mathbb{Z}_p^n \to \{0,1\}$ (and $g_{k,2^k,p} = 1 - 2f_{k,2^k,p} : \mathbb{Z}_p^n \to \{-1,+1\}$) on $n = k \cdot 2^k$ variables.

1. By Lemma~1, $A := \|\widehat{f_{k,2^k,p}}\|_1 < 2^k \le n$ and $A' := \|\widehat{g_{k,2^k,p}}\|_1 < 2^{k+1} + 1 \le 3 \cdot 2^k \le 3n$.
2. Note $2^k - k + 1 \ge 2^{k-1}$ for all $k \ge 1$ (since $2^{k-1} \ge k - 1$ for all $k \ge 1$: true for $k = 1, 2$ directly, and by induction $2^k = 2 \cdot 2^{k-1} \ge 2(k-1) \ge k$ for $k \ge 2$), and $k! \le k^k$. By Theorem~1, every (homogeneous or affine) $\oplus_p$-DT computing $f_{k,2^k,p}$ (or $g_{k,2^k,p}$) has size at least
   $$\mathrm{size}_{\oplus_p}(f_{k,2^k,p}) \ge L_1(T) \ge Q_k(2^k, \dots, 2^k) = \frac{(2^k - k + 1)^k}{k!} \ge \left(\frac{2^{k-1}}{k}\right)^k = 2^{k^2 - k - k\log_2 k}.$$
3. On the other hand, for any fixed constants $C > 0$ and $d \ge 1$,
   $$C (n + A')^d \le C (4 k 2^k)^d = C \cdot 2^{dk + d\log_2(4k)}.$$
   Since $k^2 - k - k\log_2 k - \big(dk + d\log_2(4k)\big) \to +\infty$ as $k \to \infty$, we have $\mathrm{size}_{\oplus_p}(f_{k,2^k,p}) > C(n + A')^d$ (and a fortiori $> C(n + A)^d$) for all sufficiently large $k$. Therefore no bound of the form $\mathrm{poly}(n, A)$ (even with constants/degrees allowed to depend arbitrarily on $p$) holds for Theorems~\ref{thm:PDT} or~\ref{thm:p-PDT}.

*(Moreover, since $n = k 2^k$ implies $\log_2 n = k + \log_2 k$, we have $k^2 - k - k\log_2 k = (1 - o(1))(\log_2 n)^2$, so $\mathrm{size}_{\oplus_p}(f_{k,2^k,p}) \ge n^{(1 - o(1))\log_2 n}$ while $A < n$.)*

---

## Verification

Command: `.venv/bin/python -B -W error -u targets/shpilka-tal-volk-1304.0371-spectral-norm-poly/verify.py` (pure Python stdlib, zero floats/complex/`/`/`//`/`%`/`**`/bitwise, AST self-audit):
- Suite 1: Exact rational check of $Q_k(\mathbf{r}) \le Q_k(\mathbf{r}') + Q_{k-1}(\mathbf{r}'_{-i})$ over all $k \in \{1,2,3,4\}$, all $\mathbf{r} \in \{k,\dots,k+2\}^k$, and all nonempty $A \subseteq [k]$.
- Suite 2: Exact algebraic Fourier $\ell_1$-norm verification over $\mathbb{Z}[\omega_p]/(\Phi_p(\omega_p))$ on $(p,k,r) \in \{(2,1,1),(2,1,2),(2,1,3),(2,2,1),(2,2,2),(2,3,1),(3,1,1),(3,1,2),(3,2,1),(5,1,1)\}$, confirming $\|\widehat{f_{k,r,p}}\|_1 = (2 - 2p^{-r})^k < 2^k$ and $\|\widehat{g_{k,r,p}}\|_1 \le 1 + 2(2 - 2p^{-r})^k < 2^{k+1} + 1$.
- Suite 3: Exhaustive verification of the linear/affine embeddings $\Phi, \Psi$ and exact pullback for every nonzero root query $a$ on $(p,\mathbf{r}) \in \{(2,(2,2)), (2,(3,2)), (3,(2,2))\}$, plus exact optimal affine $\oplus_p$-DT $L_1$ search on $(p,k,r) \in \{(2,1,1),(2,1,2),(2,1,3),(2,2,1),(2,2,2),(3,1,1),(3,1,2),(3,2,1)\}$.
- Suite 4: Exact integer crossing-point certificates proving $(2^k - k + 1)^k > C(n + 3 \cdot 2^k)^d \cdot k!$ for $d \in \{1,\dots,20\}$ and $C \in \{1, 10, 1000\}$ (and $2^k - k + 1 \ge 2^{k-1}$ for $k \in \{1,\dots,30\}$).
- Suite 5: Adversarial checks confirming (a) dropping the $-k+1$ shift breaks the telescoping step at $k=2, \mathbf{r}=(2,2), A=\{1,2\}$; (b) $f_{k,r,p}$ does NOT refute Green–Sanders `eq:GS` (exact $2^k$-subspace inclusion-exclusion identity verified for $(p,k,r) \in \{(2,2,2),(3,2,2)\}$).
