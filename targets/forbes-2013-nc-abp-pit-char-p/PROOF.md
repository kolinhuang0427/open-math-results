# Deterministic Polynomial-Time Black-Box Identity Testing for Noncommutative ABPs in Every Prime Characteristic

- **Target:** `forbes-2013-nc-abp-pit-char-p`
- **Primary sources:**
  1. Michael A. Forbes and Amir Shpilka, *"Quasipolynomial-time Identity Testing of Non-Commutative and Read-Once Oblivious Algebraic Branching Programs"*, *FOCS* 2013 / `arXiv:1209.2408v2`, §1.3 (Definition of Hitting Set) & §4 (Corollary 4.7).
  2. Amir Shpilka and Amir Yehudayoff, *"Arithmetic Circuits: A Survey of Recent Results and Open Questions"*, *Foundations and Trends in Theoretical Computer Science* 5(3–4):207–388 (2010), §4.5, Open Problem 22.
  3. Zhipeng Lu, *"Explicit matrix hitting points for noncommutative algebraic branching programs"*, `arXiv:2610.37677v1` (Oct 11, 2026), §1.1 (Theorem 1.1) & §6.1 (characteristic bound $p > \binom{(m+2)S}{2}$ and mod-$2$ failure on $x_1^2$ at $(m,S)=(2,3)$).
- **Status / Label:** Written proof with zero-float exact verification script (`verify.py`); pending independent check, audit, and Gate 2/3 novelty checks.
- **Author:** `attack3-2` (2026-12-18 UTC)

---

## 1. Main Theorem

Recall the matrix black-box model of Forbes–Shpilka (`arXiv:1209.2408v2`, §1.3) and Lu (`arXiv:2610.37677v1`, §1.1): an **$S$-vertex acyclic affine noncommutative algebraic branching program (ncABP)** over a field $\mathbb{F}$ in $m$ noncommuting variables $x_1, \dots, x_m$ is a directed acyclic graph on at most $S$ vertices with a distinguished source $v_{\mathrm{src}}$ and sink $v_{\mathrm{snk}}$, whose edges are labeled by affine linear forms $c_0 + \sum_{i=1}^m c_i x_i$ over $\mathbb{F}$ (with parallel edges merged by summing labels). It computes the polynomial $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ equal to the sum, over all directed paths from $v_{\mathrm{src}}$ to $v_{\mathrm{snk}}$, of the path-ordered product of edge labels (including the empty path of weight $1$ if $v_{\mathrm{src}} = v_{\mathrm{snk}}$, and arbitrary constant-edge paths contributing to the empty-word coefficient $[\emptyset]f$). Every layered width-$r$, depth-$D$ ncABP has at most $S \le r(D-1) + 2$ vertices (for $D \ge 1$; $S = 1$ for $D = 0$), and every noncommutative formula of size $s$ has an $O(s)$-vertex acyclic affine ncABP.

For any field $\mathbb{F}$ of prime characteristic $p > 0$, the prime subfield embeds canonically as $\mathbb{F}_p \hookrightarrow \mathbb{F}$, so every matrix tuple $(T_1, \dots, T_m) \in (\mathrm{Mat}_M(\mathbb{F}_p))^m$ evaluates every $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ inside $\mathrm{Mat}_M(\mathbb{F})$ via the ring homomorphism $\mathbb{F} \to \mathrm{Mat}_M(\mathbb{F})$, $c \mapsto c I_M$.

> **Theorem 1 (Deterministic polynomial-size hitting set in every prime characteristic).**
> Let $p$ be any prime and let $m, S \ge 1$ be integers. Set
> $$B := m\binom{S}{2} + 1, \qquad d_a := \begin{cases} 0 & \text{if } m = 1, \\ \lfloor \log_p(m-1) \rfloor + 1 & \text{if } m \ge 2, \end{cases}$$
> $$D_q := \binom{B - 1}{2} + d_a (B - 1), \qquad M_{\mathrm{bad}} := \binom{B}{2} + D_q + 1, \qquad e := \max\Bigl(1,\; \bigl\lceil \log_p(M_{\mathrm{bad}} + 1) \bigr\rceil\Bigr).$$
> A deterministic algorithm running in $\operatorname{poly}(m, S, \log p)$ bit time constructs:
> 1. An explicit monic irreducible polynomial $E(y) \in \mathbb{F}_p[y]$ of degree $e$ (taking $E(y) = y$ when $e = 1$), defining $\mathbb{E} := \mathbb{F}_p[y]/(E(y)) \cong \mathbb{F}_{p^e}$, and a set $Q_{\mathrm{valid}} \subseteq \mathbb{E}^\times$ of size $D_q + 1 = O(m^2 S^4)$ avoiding all roots of $\Delta_{B-1}(q) := \prod_{j=1}^{B-1}(q^j - 1)$.
> 2. A hitting set $\mathcal{H}_{\mathbb{E}} = \{(\widetilde{T}_1(q_0), \dots, \widetilde{T}_m(q_0)) : q_0 \in Q_{\mathrm{valid}}\} \subseteq (\mathrm{Mat}_B(\mathbb{E}))^m$ of strictly lower-triangular matrices, and its regular-representation image
>    $$\mathcal{H} := \bigl\{(\widehat{T}_1(q_0), \dots, \widehat{T}_m(q_0)) : q_0 \in Q_{\mathrm{valid}}\bigr\} \subseteq \bigl(\mathrm{Mat}_{Be}(\mathbb{F}_p)\bigr)^m$$
>    of strictly lower-triangular matrices over $\mathbb{F}_p$, of cardinality $|\mathcal{H}| = D_q + 1 = O(m^2 S^4)$ and matrix order $Be = O\bigl(m S^2 (\log_p(mS) + 1)\bigr)$.
>
> For **every** field $\mathbb{F}$ of characteristic $p$ (with no field-size restriction) and **every** noncommutative polynomial $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ computable by an $S$-vertex acyclic affine ncABP over $\mathbb{F}$,
> $$f \equiv 0 \quad\Longleftrightarrow\quad \forall (T_1, \dots, T_m) \in \mathcal{H},\;\; f(T_1, \dots, T_m) = 0 \text{ in } \mathrm{Mat}_{Be}(\mathbb{F}).$$
> Moreover, if $\mathbb{F} \subseteq \mathbb{E}$ (in particular $\mathbb{F} = \mathbb{F}_p$), then equivalently $f \equiv 0 \iff f|_{\mathcal{H}_{\mathbb{E}}} \equiv 0$ in $\mathrm{Mat}_B(\mathbb{E})$.

> **Corollary 2 (Single polynomial-order matrix hitting point over $\mathbb{F}_p$).**
> Taking the block-diagonal direct sum $\mathbf{T}_i := \bigoplus_{q_0 \in Q_{\mathrm{valid}}} \widehat{T}_i(q_0) \in \mathrm{Mat}_R(\mathbb{F}_p)$ for $1 \le i \le m$ yields a **single** strictly lower-triangular matrix tuple $(\mathbf{T}_1, \dots, \mathbf{T}_m) \in (\mathrm{Mat}_R(\mathbb{F}_p))^m$ of polynomial order
> $$R = (D_q + 1) B e = O\bigl(m^3 S^6 (\log_p(mS) + 1)\bigr),$$
> constructible in deterministic $\operatorname{poly}(m, S, \log p)$ bit time, such that $f \equiv 0 \iff f(\mathbf{T}_1, \dots, \mathbf{T}_m) = 0$ for every $S$-vertex acyclic affine ncABP $f$ over every field $\mathbb{F}$ of characteristic $p$.

> **Corollary 3 (Layered ncABPs and noncommutative formulas over arbitrary prime characteristic).**
> 1. Every class of $n$-variate noncommutative polynomials computable by width-$r$, depth-$D$ layered affine ncABPs over any field $\mathbb{F}$ of prime characteristic $p > 0$ (even $|\mathbb{F}| = 2$) has a deterministic $\operatorname{poly}(D, n, r, \log p)$-explicit hitting set $\mathcal{H} \subseteq (\mathrm{Mat}_{M}(\mathbb{F}_p))^n$ with $|\mathcal{H}| = O(n^2 r^4 D^4)$ and $M = O(n r^2 D^2 (\log_p(nrD) + 1))$ (improving Forbes–Shpilka Corollary 4.7 from quasipolynomial size and $|\mathbb{F}| \ge \operatorname{poly}(D,n,r)$ to polynomial size over every field of characteristic $p$).
> 2. Noncommutative formulas of size $s$ over any field of prime characteristic $p > 0$ admit a deterministic $\operatorname{poly}(m, s, \log p)$-explicit polynomial-size matrix hitting set over $\mathbb{F}_p$.

---

## 2. Proof Overview

Characteristic-zero derivations $\partial_t$ fail in small prime characteristic $p$ for two fundamental reasons: (i) $\ker(\partial_t)$ contains $\mathbb{F}[[t^p]]$ (so constants are nontrivial and Wronskians of linearly independent series can vanish identically), and (ii) formal integration $\int t^{r-1}\,dt = t^r/r$ divides by $r \equiv 0 \pmod p$.

We bypass **both** obstructions simultaneously by working over the rational function field $\mathbb{K} := \mathbb{F}(q)$ in a single formal indeterminate $q$ (still of characteristic $p$) and replacing $\partial_t$ by the multiplicative **$q$-shift difference operator** $\delta_q := \sigma_q - I$, where $\sigma_q(g(t)) := g(qt)$:
1. **Trivial fixed field in every characteristic:** Because $q$ is transcendental over $\mathbb{F}$, $q^k - 1 \neq 0$ in $\mathbb{K}$ for all $k \neq 0$, so $\mathbb{K}((t))^{\sigma_q} = \mathbb{K}$ identically (no $t^p$ constants!) and $\delta_q^{-1}\bigl(\sum_{r \ge 1} c_r t^r\bigr) = \sum_{r \ge 1} \frac{c_r}{q^r - 1} t^r$ is defined without ever dividing by $p$.
2. **Orbit-disjoint rational poles:** Choosing $m$ distinct polynomials $a_1(q), \dots, a_m(q) \in \mathbb{F}_p[q]$ with $a_i(0) = 1$ (via base-$p$ digits, of degree $d_a \le \lfloor \log_p(m-1) \rfloor + 1$) puts the poles $a_1^{-1}, \dots, a_m^{-1}$ in pairwise distinct $q$-orbits in $\overline{\mathbb{K}}^\times$. This forces the noncommutative $q$-difference operator $D_q$ to have trivial kernel $\ker D_q = \mathbb{K}$ (Lemma 4) and makes the $q$-iterated-integral map $\Psi : \mathbb{K}(t)\langle x_1, \dots, x_m\rangle \to \mathbb{K}((t))$ injective (Lemma 5).
3. **Casoratian factorization and vanishing-order bound:** For any nonzero $S$-vertex acyclic affine ncABP $f$, its left-derivative space $V_R = \operatorname{span}_{\mathbb{F}}\{\partial_w^{\mathrm{left}} f\}$ has dimension $1 \le r \le S$ and admits a degree-nonincreasing basis yielding strictly upper-triangular transition matrices $N_1, \dots, N_m \in \mathrm{Mat}_r(\mathbb{F})$ (Lemma 7). The $r \times r$ $q$-iterated-integral matrix $Z(t) = \sum_w I_w(t) N_w$ is unitriangular ($\det Z(t) = 1$) and satisfies $\sigma_q(Z(t)) = B(t) Z(t)$, factoring the Casoratian matrix as $\mathcal{C}_q(\Psi(h_1), \dots, \Psi(h_r)) = R(t) Z(t)$. Non-vanishing of the Casoratian (Lemma 6) and the $t$-degree bound $\deg_t P \le m\binom{r}{2} \le m\binom{S}{2}$ force $\Psi(f) \not\equiv 0 \pmod{t^B}$ for $B = m\binom{S}{2} + 1$ (Proposition 8).
4. **Polynomial $q$-degree and deterministic specialization:** Truncating the $q$-integration operators to $\mathbb{K}[t]/(t^B)$ gives strictly lower-triangular $B \times B$ matrices $\widetilde{T}_1(q), \dots, \widetilde{T}_m(q) \in \mathrm{Mat}_B(\mathbb{F}_p(q))$ whose entries after clearing $\Delta_r(q) = \prod_{j=1}^r (q^j - 1)$ have $q$-degree at most $D_q = \binom{B-1}{2} + d_a(B-1)$ (Lemma 9). Evaluating $q$ on $D_q + 1$ points $Q_{\mathrm{valid}} \subseteq \mathbb{F}_{p^e}^\times$ avoiding roots of $\Delta_{B-1}$ and embedding $\mathbb{F}_{p^e} \hookrightarrow \mathrm{Mat}_e(\mathbb{F}_p)$ via the regular representation yields $\mathcal{H} \subseteq (\mathrm{Mat}_{Be}(\mathbb{F}_p))^m$ in deterministic $\operatorname{poly}(m, S, \log p)$ bit time (Lemma 10 & Section 5).

---

## 3. Formal $q$-Difference Algebra Over $\mathbb{K} = \mathbb{F}(q)$

Throughout Sections 3–4, fix a prime $p$, an arbitrary field $\mathbb{F}$ of characteristic $p$, and a formal indeterminate $q$ over $\mathbb{F}$. Set $\mathbb{K} := \mathbb{F}(q)$. Let $\mathbb{K}[[t]]$ denote formal power series and $\mathbb{K}((t))$ formal Laurent series in an indeterminate $t$ over $\mathbb{K}$. Embed $\mathbb{K}(t) \hookrightarrow \mathbb{K}((t))$ via Laurent expansion at $t = 0$.

Define the $\mathbb{K}$-algebra automorphism $\sigma_q : \mathbb{K}((t)) \to \mathbb{K}((t))$ by
$$\sigma_q\left(\sum_{k \ge k_0} c_k t^k\right) := \sum_{k \ge k_0} c_k q^k t^k,$$
so $\sigma_q(g(t)) = g(qt)$ on $\mathbb{K}(t)$. Define $\delta_q := \sigma_q - I$.

### Lemma 3.1 (Trivial fixed field and formal $q$-antiderivative)
1. The fixed field of $\sigma_q$ in $\mathbb{K}((t))$ is $\mathbb{K}((t))^{\sigma_q} = \mathbb{K}$. Consequently, $\mathbb{K}(t)^{\sigma_q} = \mathbb{K}$.
2. On $t\mathbb{K}[[t]]$, the operator $\delta_q$ is bijective with inverse
   $$\delta_q^{-1}\left(\sum_{r \ge 1} c_r t^r\right) := \sum_{r \ge 1} \frac{c_r}{q^r - 1} t^r \in t\mathbb{K}[[t]].$$

**Proof.**
(1) If $g(t) = \sum_{k \ge k_0} c_k t^k \in \mathbb{K}((t))$ satisfies $\sigma_q(g) = g$, then $c_k(q^k - 1) = 0$ in $\mathbb{K} = \mathbb{F}(q)$ for every $k \in \mathbb{Z}$. Because $q$ is transcendental over $\mathbb{F}$, $q^k - 1 \neq 0$ for all $k \neq 0$, forcing $c_k = 0$ for all $k \neq 0$ and hence $g = c_0 \in \mathbb{K}$. Since $\mathbb{K}(t) \hookrightarrow \mathbb{K}((t))$ is $\sigma_q$-equivariant, $\mathbb{K}(t)^{\sigma_q} = \mathbb{K}(t) \cap \mathbb{K} = \mathbb{K}$.
(2) For every $r \ge 1$, $q^r - 1 \neq 0$ in $\mathbb{K}$, so $\delta_q^{-1}$ is well-defined on $t\mathbb{K}[[t]]$ and satisfies $\delta_q(\delta_q^{-1}(h)) = \delta_q^{-1}(\delta_q(h)) = h$ termwise. $\square$

### Base-$p$ Orbit-Disjoint Tags
For each $i \in \{1, \dots, m\}$, write the base-$p$ expansion of $i - 1$ as $i - 1 = \sum_{j=0}^{d_a - 1} d_j(i-1) p^j$ with $d_j(i-1) \in \{0, \dots, p-1\}$ (empty sum when $m = 1$, where $d_a = 0$), and define
$$a_i(q) := 1 + \sum_{j=0}^{d_a - 1} d_j(i-1) q^{j+1} \in \mathbb{F}_p[q] \subseteq \mathbb{F}[q] \subseteq \mathbb{K}.$$

### Lemma 3.2 (Orbit disjointness)
The elements $a_1(q), \dots, a_m(q) \in \mathbb{K}^\times$ satisfy $\deg_q a_i \le d_a$ and
$$\frac{a_i(q)}{a_j(q)} \notin \{q^k : k \in \mathbb{Z}\} \qquad \text{for all } 1 \le i \neq j \le m.$$

**Proof.**
Each $a_i(q)$ has constant term $a_i(0) = 1 \neq 0$ in $\mathbb{F}$, so its $q$-adic valuation in $\mathbb{F}(q)$ is $v_q(a_i) = 0$ (and in particular $a_i \neq 0$). If $a_i(q) = q^k a_{i'}(q)$ for some $k \in \mathbb{Z}$, then $0 = v_q(a_i) = k + v_q(a_{i'}) = k$, giving $a_i(q) = a_{i'}(q)$ in $\mathbb{F}[q]$. Since the coefficients $d_s(i-1) \in \{0, \dots, p-1\}$ inject into $\mathbb{F}_p \subseteq \mathbb{F}$, equality of polynomials in $\mathbb{F}[q]$ forces $d_s(i-1) = d_s(i'-1)$ for all $0 \le s < d_a$, hence $i = i'$. $\square$

---

Now set
$$b_i(t) := \frac{a_i t}{1 - a_i t} = \sum_{r \ge 1} a_i^r t^r \in \mathbb{K}(t) \cap t\mathbb{K}[[t]] \qquad (1 \le i \le m).$$
Consider the noncommutative polynomial ring $\mathcal{R} := \mathbb{K}(t)\langle x_1, \dots, x_m\rangle$, where the variables $x_1, \dots, x_m$ commute with scalars in $\mathbb{K}(t)$ (and do not commute with one another). Extend $\sigma_q$ and $\delta_q$ coefficientwise to $\mathcal{R}$: $\sigma_q\bigl(\sum_w c_w(t) w\bigr) := \sum_w c_w(qt) w$, $\delta_q := \sigma_q - I$. For each $i \in \{1, \dots, m\}$, define the **left-derivative** $\partial_{x_i} : \mathcal{R} \to \mathcal{R}$ as the $\mathbb{K}(t)$-linear map defined on words by
$$\partial_{x_i}(x_j w) := \begin{cases} w & \text{if } i = j, \\ 0 & \text{if } i \neq j, \end{cases} \qquad \partial_{x_i}(\emptyset) := 0.$$
Define the $\mathbb{K}$-linear operators $S_q, D_q : \mathcal{R} \to \mathcal{R}$ by
$$S_q(h) := \sigma_q(h) + \sum_{i=1}^m b_i(t)\, \partial_{x_i}\bigl(\sigma_q(h)\bigr), \qquad D_q(h) := S_q(h) - h = \delta_q(h) + \sum_{i=1}^m b_i(t)\, \partial_{x_i}\bigl(\sigma_q(h)\bigr).$$

### Lemma 4 (Trivial kernel of $D_q$)
If $h \in \mathbb{K}(t)\langle x_1, \dots, x_m\rangle$ satisfies $D_q(h) = 0$, then $h \in \mathbb{K}$.

**Proof.**
If $h = 0$, the claim is trivial. Assume $h \neq 0$, and let $d := \deg_x(h) \ge 0$ be the maximum length of a word with nonzero coefficient in $h$. Write $h = \sum_w c_w(t) w$ with $c_w(t) \in \mathbb{K}(t)$, and let $h_k := \sum_{|w| = k} c_w(t) w$ be its degree-$k$ homogeneous part.

Suppose for contradiction that $d \ge 1$. Since $\partial_{x_i}$ lowers $x$-degree by $1$, the degree-$d$ part of $D_q(h) = 0$ is
$$0 = \delta_q(h_d) = \sum_{|u| = d} \delta_q(c_u(t))\, u.$$
By Lemma 3.1(1), every $c_u$ with $|u| = d$ belongs to $\mathbb{K}(t)^{\sigma_q} = \mathbb{K}$ (independent of $t$), so $\sigma_q(h_d) = h_d$.

Now consider the degree-$(d-1)$ part of $D_q(h) = 0$. For every word $w$ of length $d - 1$, comparing coefficients of $w$ gives
$$0 = \bigl(c_w(qt) - c_w(t)\bigr) + \sum_{i=1}^m b_i(t) c_{x_i w} \quad\Longrightarrow\quad c_w(t) - c_w(qt) = \sum_{i=1}^m \frac{a_i t}{1 - a_i t} c_{x_i w}.$$
Because $h_d \neq 0$, there exist a word $w$ of length $d - 1$ and an index $i_0 \in \{1, \dots, m\}$ with $c_{x_{i_0} w} \in \mathbb{K}^\times$. Fix such $w$ and $i_0$, and let $R(t) := \sum_{i=1}^m \frac{a_i t}{1 - a_i t} c_{x_i w}$.

Work in an algebraic closure $\overline{\mathbb{K}}$ of $\mathbb{K}$. For every $\alpha \in \overline{\mathbb{K}}$ and nonzero $r(t) \in \overline{\mathbb{K}}(t)$, let $\operatorname{ord}_\alpha(r) \in \mathbb{Z}$ denote the order of vanishing of $r$ at $t = \alpha$ (with $\operatorname{ord}_\alpha(0) = +\infty$, so $\alpha$ is a pole of $r$ iff $\operatorname{ord}_\alpha(r) < 0$). Because $q \neq 0$, the substitution $t \mapsto qt$ maps $t - \alpha$ to $q(t - q^{-1}\alpha)$, hence
$$\operatorname{ord}_\alpha\bigl(r(qt)\bigr) = \operatorname{ord}_{q\alpha}\bigl(r(t)\bigr) \qquad \text{for all } \alpha \in \overline{\mathbb{K}}.$$
Consider the $q$-orbit $O := \{q^k a_{i_0}^{-1} : k \in \mathbb{Z}\} \subseteq \overline{\mathbb{K}}^\times$. Since $q$ has infinite multiplicative order in $\mathbb{K}^\times$, the map $k \mapsto q^k a_{i_0}^{-1}$ is a bijection $\mathbb{Z} \to O$.

By Lemma 3.2, for every $i \neq i_0$, the unique pole $a_i^{-1}$ of $\frac{a_i t}{1 - a_i t}$ does not belong to $O$ (as $a_i^{-1} = q^k a_{i_0}^{-1} \iff a_{i_0}/a_i = q^k$). Meanwhile, for $i = i_0$, the numerator $a_{i_0} t\, c_{x_{i_0} w}$ evaluates at $t = a_{i_0}^{-1}$ to $c_{x_{i_0} w} \neq 0$ while $1 - a_{i_0} t$ has a simple zero at $a_{i_0}^{-1}$. Therefore, the set of poles of $R(t)$ in $O$ is **precisely** the singleton $\{a_{i_0}^{-1}\}$.

On the other hand, let $P := \{k \in \mathbb{Z} : \operatorname{ord}_{q^k a_{i_0}^{-1}}(c_w) < 0\}$. Since $c_w \in \mathbb{K}(t)$ has only finitely many poles in $\overline{\mathbb{K}}$, the set $P$ is finite.
- If $P = \emptyset$, then for every $k \in \mathbb{Z}$ both $\operatorname{ord}_{q^k a_{i_0}^{-1}}(c_w(t)) \ge 0$ and $\operatorname{ord}_{q^k a_{i_0}^{-1}}(c_w(qt)) = \operatorname{ord}_{q^{k+1} a_{i_0}^{-1}}(c_w(t)) \ge 0$, so $c_w(t) - c_w(qt)$ has no pole in $O$, contradicting that $R(t)$ has a pole at $a_{i_0}^{-1} \in O$.
- If $P \neq \emptyset$, set $k_{\min} := \min P$ and $k_{\max} := \max P$.
  - At $\alpha_+ := q^{k_{\max}} a_{i_0}^{-1}$: $\operatorname{ord}_{\alpha_+}(c_w(t)) < 0$, whereas $\operatorname{ord}_{\alpha_+}(c_w(qt)) = \operatorname{ord}_{q^{k_{\max}+1} a_{i_0}^{-1}}(c_w(t)) \ge 0$ since $k_{\max} + 1 \notin P$. By the strict triangle inequality for discrete valuations, $\operatorname{ord}_{\alpha_+}(c_w(t) - c_w(qt)) = \operatorname{ord}_{\alpha_+}(c_w(t)) < 0$.
  - At $\alpha_- := q^{k_{\min}-1} a_{i_0}^{-1}$: $\operatorname{ord}_{\alpha_-}(c_w(t)) \ge 0$ since $k_{\min} - 1 \notin P$, whereas $\operatorname{ord}_{\alpha_-}(c_w(qt)) = \operatorname{ord}_{q^{k_{\min}} a_{i_0}^{-1}}(c_w(t)) < 0$ since $k_{\min} \in P$. Again $\operatorname{ord}_{\alpha_-}(c_w(t) - c_w(qt)) = \operatorname{ord}_{\alpha_-}(c_w(qt)) < 0$.
  - Because $k_{\min} - 1 < k_{\min} \le k_{\max}$ and $k \mapsto q^k a_{i_0}^{-1}$ is injective, $\alpha_-$ and $\alpha_+$ are **two distinct poles** of $c_w(t) - c_w(qt) = R(t)$ in $O$, contradicting that $R(t)$ has only one pole in $O$.

Therefore $d = 0$, meaning $h \in \mathbb{K}(t)$ satisfies $\delta_q(h) = 0$. By Lemma 3.1(1), $h \in \mathbb{K}$. $\square$

---

### Formal $q$-Iterated Integrals and Injectivity

For each $i \in \{1, \dots, m\}$, define the $\mathbb{K}$-linear operator $T_i : \mathbb{K}[[t]] \to t\mathbb{K}[[t]]$ by
$$(T_i g)(t) := \delta_q^{-1}\bigl(b_i(t) g(t)\bigr) = \sum_{r \ge 1} \frac{[t^r]\bigl(b_i(t) g(t)\bigr)}{q^r - 1} t^r.$$
Explicitly, on the monomial basis $t^k$ ($k \ge 0$), since $b_i(t) t^k = \sum_{r \ge k+1} a_i^{r-k} t^r$,
$$T_i(t^k) = \sum_{r = k + 1}^\infty \frac{a_i^{r-k}}{q^r - 1} t^r \in t^{k+1}\mathbb{K}[[t]]. \tag{1}$$
For every word $w \in [m]^*$, define $I_w(t) \in \mathbb{K}[[t]]$ recursively by
$$I_\emptyset(t) := 1, \qquad I_{x_i w}(t) := T_i\bigl(I_w(t)\bigr) = \delta_q^{-1}\bigl(b_i(t) I_w(t)\bigr).$$
Thus for any word $w = x_{i_1} \cdots x_{i_k}$, $I_w(t) = (T_{i_1} \cdots T_{i_k})(1)$. Define the $\mathbb{K}(t)$-linear map $\Psi : \mathbb{K}(t)\langle x_1, \dots, x_m\rangle \to \mathbb{K}((t))$ by
$$\Psi\left(\sum_w c_w(t)\, w\right) := \sum_w c_w(t)\, I_w(t).$$

### Lemma 5 (Intertwining and injectivity of $\Psi$)
1. For every $h \in \mathbb{K}(t)\langle x_1, \dots, x_m\rangle$, $\sigma_q(\Psi(h)) = \Psi(S_q h)$ and $\delta_q(\Psi(h)) = \Psi(D_q h)$.
2. The map $\Psi : \mathbb{K}(t)\langle x_1, \dots, x_m\rangle \to \mathbb{K}((t))$ is injective.

**Proof.**
(1) By definition of $I_w$, $\sigma_q(I_\emptyset) = 1 = I_\emptyset$ and $\sigma_q(I_{x_i w}) = I_{x_i w} + \delta_q(I_{x_i w}) = I_{x_i w} + b_i(t) I_w$. Therefore, for any $h = \sum_u c_u(t)\, u \in \mathcal{R}$,
$$\begin{aligned}
\sigma_q(\Psi(h)) &= c_\emptyset(qt) I_\emptyset + \sum_{i=1}^m \sum_{w \in [m]^*} c_{x_i w}(qt)\bigl(I_{x_i w} + b_i(t) I_w\bigr) \\
&= \sum_{u \in [m]^*} c_u(qt) I_u + \sum_{i=1}^m b_i(t) \sum_{w \in [m]^*} c_{x_i w}(qt) I_w \\
&= \Psi\left(\sigma_q(h) + \sum_{i=1}^m b_i(t) \partial_{x_i}(\sigma_q(h))\right) = \Psi(S_q h).
\end{aligned}$$
Subtracting $\Psi(h)$ yields $\delta_q(\Psi(h)) = \Psi(D_q h)$.

(2) Suppose for contradiction that $\ker \Psi \neq 0$. Choose $0 \neq f \in \ker \Psi$ minimizing first $d := \deg_x(f)$, and second the number $k \ge 1$ of words of length $d$ with nonzero coefficient in $f$. Pick a word $w_0$ of length $d$ with $c_{w_0}(t) \neq 0$, and replace $f$ by $c_{w_0}(t)^{-1} f$. Since $\Psi$ is $\mathbb{K}(t)$-linear, this new $f$ still lies in $\ker \Psi$ with the same $(d, k)$, and satisfies $c_{w_0}(t) = 1$.

By part (1), $\Psi(D_q f) = \delta_q(\Psi(f)) = 0$, so $D_q f \in \ker \Psi$. In $D_q f = \delta_q(f) + \sum_{i=1}^m b_i(t) \partial_{x_i}(\sigma_q(f))$, the second sum has $x$-degree at most $d - 1$, while for every word $w$ of length $d$, the coefficient of $w$ in $\delta_q(f)$ is $\delta_q(c_w(t))$, which vanishes whenever $c_w(t) = 0$ and also vanishes at $w = w_0$ because $\delta_q(1) = 0$. Hence $D_q f$ either has $x$-degree $< d$ or has strictly fewer than $k$ words of length $d$. By minimality of $f$, $D_q f = 0$. By Lemma 4, $f \in \mathbb{K}$, so $0 = \Psi(f) = f \cdot 1 = f$, contradicting $f \neq 0$. $\square$

---

### Lemma 6 (Casoratian non-vanishing over $\mathbb{K}((t))$)
For any $g_1, \dots, g_r \in \mathbb{K}((t))$, define their Casoratian matrix
$$\mathcal{C}_q(g_1, \dots, g_r) := \bigl(\sigma_q^{a}(g_b)\bigr)_{0 \le a \le r-1,\; 1 \le b \le r} \in \mathrm{Mat}_r\bigl(\mathbb{K}((t))\bigr).$$
If $g_1, \dots, g_r$ are linearly independent over $\mathbb{K}$, then $\det \mathcal{C}_q(g_1, \dots, g_r) \neq 0$.

**Proof.**
Suppose for contradiction that $\det \mathcal{C}_q(g_1, \dots, g_r) = 0$. Let $s \in \{1, \dots, r\}$ be the smallest integer such that some $s$-element subset of $\{g_1, \dots, g_r\}$ has vanishing Casoratian determinant; after relabeling, assume $\det \mathcal{C}_q(g_1, \dots, g_s) = 0$. Clearly $s \ge 2$ (otherwise $g_1 = 0$, contradicting $\mathbb{K}$-linear independence).

By minimality of $s$, the leading $(s-1) \times (s-1)$ principal minor $\det \mathcal{C}_q(g_1, \dots, g_{s-1})$ is nonzero. Since $\det \mathcal{C}_q(g_1, \dots, g_s) = 0$, the last column of $\mathcal{C}_q(g_1, \dots, g_s)$ is a unique $\mathbb{K}((t))$-linear combination of the first $s - 1$ columns: there exist $\lambda_1, \dots, \lambda_{s-1} \in \mathbb{K}((t))$ such that
$$\sigma_q^a(g_s) = \sum_{b=1}^{s-1} \lambda_b \, \sigma_q^a(g_b) \qquad (0 \le a \le s - 1). \tag{2}$$
Apply the field automorphism $\sigma_q$ to (2) for $0 \le a \le s - 2$:
$$\sigma_q^{a+1}(g_s) = \sum_{b=1}^{s-1} \sigma_q(\lambda_b)\, \sigma_q^{a+1}(g_b) \qquad (0 \le a \le s - 2).$$
Subtracting these $s - 1$ equations from (2) for indices $a' = a + 1 \in \{1, \dots, s - 1\}$ yields
$$\sum_{b=1}^{s-1} \bigl(\sigma_q(\lambda_b) - \lambda_b\bigr)\, \sigma_q^{a'}(g_b) = 0 \qquad (1 \le a' \le s - 1).$$
The $(s-1) \times (s-1)$ coefficient matrix $\bigl(\sigma_q^{a'}(g_b)\bigr)_{1 \le a' \le s-1,\; 1 \le b \le s-1}$ equals $\sigma_q\bigl(\mathcal{C}_q(g_1, \dots, g_{s-1})\bigr)$, whose determinant is $\sigma_q\bigl(\det \mathcal{C}_q(g_1, \dots, g_{s-1})\bigr) \neq 0$ because $\sigma_q$ is a field automorphism. Hence $\sigma_q(\lambda_b) = \lambda_b$ for all $1 \le b \le s - 1$. By Lemma 3.1(1), every $\lambda_b \in \mathbb{K}$. Setting $a = 0$ in (2) then gives $g_s = \sum_{b=1}^{s-1} \lambda_b g_b$, contradicting $\mathbb{K}$-linear independence of $g_1, \dots, g_r$. $\square$

---

## 4. Vanishing-Order Bound for $S$-Vertex Affine ncABPs

### Lemma 7 (Unitriangular minimal left-derivative realization)
Let $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ be a nonzero polynomial computed by an $S$-vertex acyclic affine ncABP over $\mathbb{F}$. Define its left-derivative space
$$V_R := \operatorname{span}_{\mathbb{F}}\bigl\{\partial_w^{\mathrm{left}} f : w \in [m]^*\bigr\} \subseteq \mathbb{F}\langle x_1, \dots, x_m\rangle,$$
where $\partial_\emptyset^{\mathrm{left}} := \mathrm{id}$ and $\partial_{x_i u}^{\mathrm{left}} := \partial_u^{\mathrm{left}} \circ \partial_{x_i}$ (so $[v](\partial_w^{\mathrm{left}} f) = [wv]f$). Then:
1. $1 \le r := \dim_{\mathbb{F}} V_R \le S$.
2. There exist a basis $g_1, \dots, g_r$ of $V_R$ with $g_1 = f$, **strictly upper-triangular** matrices $N_1, \dots, N_m \in \mathrm{Mat}_r(\mathbb{F})$, and a vector $c = (c_1, \dots, c_r)^{\mathsf{T}} \in \mathbb{F}^r \setminus \{0\}$ such that:
   - $\partial_{x_i} g_a = \sum_{b=1}^r (N_i)_{a,b} g_b$ for all $1 \le i \le m$, $1 \le a \le r$;
   - the polynomials $h_b := \sum_{w \in [m]^*} (N_w)_{1,b}\, w \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ ($1 \le b \le r$, where $N_{i_1 \cdots i_k} := N_{i_1} \cdots N_{i_k}$, $N_\emptyset := I_r$) are **linearly independent over $\mathbb{F}$** (hence over $\mathbb{K} = \mathbb{F}(q)$); and
   - $f = \sum_{b=1}^r c_b h_b$.

**Proof.**
(1) Topologically order the $S$ vertices of the acyclic ABP so every directed edge $(u, v)$ satisfies $u < v$. After merging parallel edges, let $B_0, B_1, \dots, B_m \in \mathrm{Mat}_S(\mathbb{F})$ be the strictly upper-triangular coefficient matrices of the edge labels ($B_0$ for constants, $B_i$ for $x_i$). Because every product of $S$ strictly upper-triangular $S \times S$ matrices vanishes, $Q_0 := (I_S - B_0)^{-1} = \sum_{k=0}^{S-1} B_0^k$ is unitriangular, and each $A_i := Q_0 B_i$ is strictly upper triangular. Setting $\alpha := e_{\mathrm{src}}$ and $\beta := Q_0 e_{\mathrm{snk}}$, the path-sum matrix identity
$$\Bigl(I_S - B_0 - \sum_{i=1}^m x_i B_i\Bigr)^{-1} = \Bigl(I_S - \sum_{i=1}^m x_i A_i\Bigr)^{-1} Q_0 = \sum_{w \in [m]^*} A_w Q_0 \cdot w$$
yields $[w]f = \alpha^{\mathsf{T}} A_w \beta$ for all $w \in [m]^*$ (with $A_w = 0$ for $|w| \ge S$). Consequently, for every $w \in [m]^*$,
$$\partial_w^{\mathrm{left}} f = \sum_{u \in [m]^*} (\alpha^{\mathsf{T}} A_w A_u \beta)\, u = \Lambda(A_w^{\mathsf{T}} \alpha),$$
where $\Lambda : \mathbb{F}^S \to \mathbb{F}\langle x_1, \dots, x_m\rangle$ is the linear map $\Lambda(v) := \sum_{u \in [m]^*} (v^{\mathsf{T}} A_u \beta)\, u$. Thus $V_R \subseteq \operatorname{im}(\Lambda)$, giving $r = \dim_{\mathbb{F}} V_R \le S$. Since $0 \neq f \in V_R$, we have $r \ge 1$.

(2) Let $D := \deg(f) \ge 0$ and define the degree filtration $V_R^{(k)} := \{g \in V_R : \deg(g) \le k\}$ for $-1 \le k \le D$ (with $\deg(0) := -1$). Every nonempty word $w$ satisfies $\deg(\partial_w^{\mathrm{left}} f) \le D - |w| \le D - 1$, so $V_R = \mathbb{F} f \oplus V_R^{(D-1)}$. Construct a basis adapted to the flag $0 = V_R^{(-1)} \subseteq V_R^{(0)} \subseteq \cdots \subseteq V_R^{(D-1)} \subsetneq V_R^{(D)} = V_R$ ending with $f$, and reverse its order to obtain a basis $g_1, \dots, g_r$ of $V_R$ with $g_1 = f$ and $\deg(g_1) \ge \deg(g_2) \ge \cdots \ge \deg(g_r)$.

For every $i \in [m]$ and $1 \le a \le r$, since $\partial_{x_i} g_a \in V_R$ has $\deg(\partial_{x_i} g_a) < \deg(g_a)$, we have $\partial_{x_i} g_a \in V_R^{(\deg(g_a) - 1)} \subseteq \operatorname{span}_{\mathbb{F}}\{g_b : b > a\}$. Hence the matrices $N_i \in \mathrm{Mat}_r(\mathbb{F})$ defined by $\partial_{x_i} g_a = \sum_{b=1}^r (N_i)_{a,b} g_b$ are **strictly upper triangular**. In particular $N_w = 0$ for $|w| \ge r$, so each $h_b = \sum_w (N_w)_{1,b}\, w$ is a polynomial of degree $< r$.

By induction on $|w|$, for every word $w = x_{i_1} \cdots x_{i_k}$,
$$\partial_w^{\mathrm{left}} g_a = \sum_{b=1}^r (N_w)_{a,b} g_b. \tag{3}$$
Indeed, the base case $w = \emptyset$ is $N_\emptyset = I_r$, and for $w = x_i u$,
$$\partial_{x_i u}^{\mathrm{left}} g_a = \partial_u^{\mathrm{left}}(\partial_{x_i} g_a) = \sum_{c=1}^r (N_i)_{a,c} \partial_u^{\mathrm{left}} g_c = \sum_{c,b=1}^r (N_i)_{a,c} (N_u)_{c,b} g_b = \sum_{b=1}^r (N_i N_u)_{a,b} g_b.$$
Setting $c_b := [\emptyset] g_b \in \mathbb{F}$ and taking the empty-word coefficient of (3) at $a = 1$ gives
$$[w] f = [\emptyset](\partial_w^{\mathrm{left}} g_1) = \sum_{b=1}^r (N_w)_{1,b} c_b = [w]\left(\sum_{b=1}^r c_b h_b\right) \qquad \forall w \in [m]^*,$$
so $f = \sum_{b=1}^r c_b h_b$ (and $c \neq 0$ because $f \neq 0$).

Finally, suppose $\sum_{b=1}^r \mu_b h_b = 0$ for some $\mu_1, \dots, \mu_r \in \mathbb{F}$. Then for every word $w \in [m]^*$, $\sum_{b=1}^r (N_w)_{1,b} \mu_b = 0$. By (3) with $a = 1$, the row vector $\bigl((N_w)_{1,1}, \dots, (N_w)_{1,r}\bigr)$ is the coordinate vector of $\partial_w^{\mathrm{left}} f$ in the basis $g_1, \dots, g_r$ of $V_R$. Because $\{\partial_w^{\mathrm{left}} f : w \in [m]^*\}$ spans $V_R$, these row vectors span all of $\mathbb{F}^r$, forcing $\mu_1 = \cdots = \mu_r = 0$. Thus $h_1, \dots, h_r$ are linearly independent over $\mathbb{F}$ (and therefore over $\mathbb{K} = \mathbb{F}(q)$ in $\mathbb{K}\langle x_1, \dots, x_m\rangle = \mathbb{F}\langle x_1, \dots, x_m\rangle \otimes_{\mathbb{F}} \mathbb{K}$). $\square$

---

### Proposition 8 (Order-of-vanishing bound for $\Psi(f)$)
For every nonzero polynomial $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ computed by an $S$-vertex acyclic affine ncABP over $\mathbb{F}$,
$$\Psi(f) \not\equiv 0 \pmod{t^B} \quad \text{in } \mathbb{K}[[t]], \qquad \text{where } B = m\binom{S}{2} + 1.$$

**Proof.**
Let $r \le S$, $N_1, \dots, N_m \in \mathrm{Mat}_r(\mathbb{F})$, $c \in \mathbb{F}^r \setminus \{0\}$, and $h_1, \dots, h_r \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ be given by Lemma 7. Define the $r \times r$ power-series matrix
$$Z(t) := \sum_{w \in [m]^*} I_w(t)\, N_w \in \mathrm{Mat}_r(\mathbb{K}[[t]]).$$
Because each $N_i$ is strictly upper triangular, $N_w$ is strictly upper triangular for every nonempty word $w$ while $N_\emptyset = I_r$ and $I_\emptyset(t) = 1$. Hence $Z(t)$ is upper triangular with all diagonal entries equal to $1$, so $\det Z(t) = 1$. Its first row is
$$e_1^{\mathsf{T}} Z(t) = \bigl(\Psi(h_1),\, \Psi(h_2),\, \dots,\, \Psi(h_r)\bigr).$$
Using $\sigma_q(I_\emptyset) = 1$ and $\sigma_q(I_{x_i w}) = I_{x_i w} + b_i(t) I_w$, we compute
$$\begin{aligned}
\sigma_q\bigl(Z(t)\bigr)
&= I_r + \sum_{i=1}^m \sum_{w \in [m]^*} \bigl(I_{x_i w}(t) + b_i(t) I_w(t)\bigr) N_i N_w \\
&= Z(t) + \left(\sum_{i=1}^m b_i(t) N_i\right) Z(t) = B(t) Z(t),
\end{aligned}$$
where
$$B(t) := I_r + \sum_{i=1}^m b_i(t) N_i = I_r + \sum_{i=1}^m \frac{a_i t}{1 - a_i t} N_i \in \mathrm{Mat}_r(\mathbb{K}(t)).$$
By induction on $k \ge 0$, setting $R_0(t) := e_1^{\mathsf{T}}$ and $R_{k+1}(t) := R_k(qt)\, B(t)$, we have $\sigma_q^k(e_1^{\mathsf{T}} Z(t)) = R_k(t) Z(t)$:
- Base case $k = 0$: $e_1^{\mathsf{T}} Z(t) = R_0(t) Z(t)$.
- Inductive step: $\sigma_q^{k+1}(e_1^{\mathsf{T}} Z(t)) = \sigma_q(R_k(t) Z(t)) = R_k(qt) \sigma_q(Z(t)) = R_k(qt) B(t) Z(t) = R_{k+1}(t) Z(t)$.

Stacking the row vectors $R_0(t), \dots, R_{r-1}(t)$ into the $r \times r$ rational matrix $R(t) \in \mathrm{Mat}_r(\mathbb{K}(t))$ gives the Casoratian factorization
$$\mathcal{C}_q\bigl(\Psi(h_1), \dots, \Psi(h_r)\bigr) = R(t) \cdot Z(t).$$
Taking determinants and using $\det Z(t) = 1$,
$$\det \mathcal{C}_q\bigl(\Psi(h_1), \dots, \Psi(h_r)\bigr) = \det R(t).$$

Let $Q(t) := \prod_{i=1}^m (1 - a_i t) \in \mathbb{K}[t]$, so $\deg_t Q = m$ and $Q(0) = 1$. Then $B(t) = \widetilde{B}(t) / Q(t)$, where
$$\widetilde{B}(t) := Q(t) I_r + \sum_{i=1}^m a_i t \left(\prod_{j \neq i} (1 - a_j t)\right) N_i \in \mathrm{Mat}_r(\mathbb{K}[t])$$
has $\deg_t \widetilde{B} \le m$. Since $R_k(t) = e_1^{\mathsf{T}} B(q^{k-1} t) \cdots B(q t) B(t)$, row $k$ of $R(t)$ ($0 \le k \le r - 1$) satisfies
$$R_k(t) = \frac{\widetilde{R}_k(t)}{D_k(t)}, \qquad \widetilde{R}_k(t) := e_1^{\mathsf{T}} \widetilde{B}(q^{k-1} t) \cdots \widetilde{B}(t) \in \mathbb{K}[t]^{1 \times r}, \qquad D_k(t) := \prod_{j=0}^{k-1} Q(q^j t) \in \mathbb{K}[t],$$
with $\deg_t \widetilde{R}_k \le k m$ and $D_k(0) = 1$. Factoring $D_k(t)^{-1}$ out of row $k$ for each $0 \le k \le r - 1$ gives
$$\det R(t) = \frac{P(t)}{D(t)},$$
where $D(t) := \prod_{k=0}^{r-1} D_k(t) \in \mathbb{K}[t]$ satisfies $D(0) = 1$ (so $D(t)$ is a unit in $\mathbb{K}[[t]]$), and $P(t) := \det(\widetilde{R}_0, \dots, \widetilde{R}_{r-1}) \in \mathbb{K}[t]$ satisfies
$$\deg_t P(t) \le \sum_{k=0}^{r-1} k m = m\binom{r}{2} \le m\binom{S}{2} = B - 1.$$

By Lemma 7(2), $h_1, \dots, h_r$ are linearly independent over $\mathbb{K}$; by Lemma 5(2), $\Psi(h_1), \dots, \Psi(h_r)$ are linearly independent over $\mathbb{K}$; hence by Lemma 6, $\det R(t) = \det \mathcal{C}_q(\Psi(h_1), \dots, \Psi(h_r)) \neq 0$, so $P(t) \neq 0$.

Now suppose for contradiction that $\Psi(f) \equiv 0 \pmod{t^B}$ in $\mathbb{K}[[t]]$. Because $\sigma_q(t^k) = q^k t^k$, $\sigma_q^k(\Psi(f)) \in t^B \mathbb{K}[[t]]$ for every $k \ge 0$. Recall from Lemma 7(2) that $f = \sum_{b=1}^r c_b h_b$ with some $c_{b^*} \neq 0$ in $\mathbb{F} \subseteq \mathbb{K}$. Replacing column $b^*$ of $\mathcal{C}_q(\Psi(h_1), \dots, \Psi(h_r))$ by $\sum_{b=1}^r c_b (\text{column } b)$ multiplies the determinant by $c_{b^*}$, and turns column $b^*$ into $\bigl(\Psi(f), \sigma_q(\Psi(f)), \dots, \sigma_q^{r-1}(\Psi(f))\bigr)^{\mathsf{T}}$, every entry of which lies in $t^B \mathbb{K}[[t]]$. Since all other entries of $\mathcal{C}_q(\Psi(h_1), \dots, \Psi(h_r))$ lie in $\mathbb{K}[[t]]$, we obtain
$$c_{b^*} \frac{P(t)}{D(t)} \in t^B \mathbb{K}[[t]].$$
Multiplying by $c_{b^*}^{-1} D(t) \in \mathbb{K}[[t]]$ gives $P(t) \in t^B \mathbb{K}[[t]] \cap \mathbb{K}[t] = t^B \mathbb{K}[t]$. Since $P(t) \neq 0$, this forces $\deg_t P(t) \ge B$, contradicting $\deg_t P(t) \le B - 1$. $\square$

---

## 5. Matrix Truncation, $q$-Degree Bound, and Deterministic Specialization

### Truncated $q$-Integration Matrices
For $B = m\binom{S}{2} + 1$, define the $B \times B$ strictly lower-triangular matrices $\widetilde{T}_1(q), \dots, \widetilde{T}_m(q) \in \mathrm{Mat}_B(\mathbb{F}_p(q))$ (with indices $0 \le r, k \le B - 1$) by
$$\bigl(\widetilde{T}_i(q)\bigr)_{r, k} := \begin{cases} \dfrac{a_i(q)^{r - k}}{q^r - 1} & \text{if } 0 \le k < r \le B - 1, \\[8pt] 0 & \text{otherwise.} \end{cases} \tag{4}$$
By (1), $\widetilde{T}_i(q)$ is the matrix of $T_i$ truncated to the quotient $\mathbb{K}[[t]] / (t^B)$ in the basis $(1, t, \dots, t^{B-1})$. Since $T_i(t^B \mathbb{K}[[t]]) \subseteq t^{B+1}\mathbb{K}[[t]] \subseteq t^B \mathbb{K}[[t]]$, truncation modulo $t^B$ commutes with $T_i$. By induction on word length, for every word $w = x_{i_1} \cdots x_{i_k}$,
$$\bigl(\widetilde{T}_{i_1}(q) \cdots \widetilde{T}_{i_k}(q) e_0\bigr)_r = [t^r] I_w(t) \qquad (0 \le r \le B - 1),$$
where $e_0 = (1, 0, \dots, 0)^{\mathsf{T}} \in \mathbb{K}^B$. By linearity, for every $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$,
$$\bigl(f(\widetilde{T}_1(q), \dots, \widetilde{T}_m(q))\, e_0\bigr)_r = [t^r]\Psi(f) \qquad (0 \le r \le B - 1). \tag{5}$$

### Lemma 9 (Exact $q$-degree bound)
Set $\Delta_r(q) := \prod_{j=1}^r (q^j - 1) \in \mathbb{F}_p[q]$ for $0 \le r \le B - 1$ (empty product $\Delta_0(q) = 1$). For every $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ and every $0 \le r \le B - 1$,
$$N_r(q) := \Delta_r(q) \cdot \bigl(f(\widetilde{T}_1(q), \dots, \widetilde{T}_m(q))\, e_0\bigr)_r \in \mathbb{F}[q]$$
is a polynomial in $q$ over $\mathbb{F}$ of degree at most
$$\deg_q N_r(q) \le \binom{r}{2} + d_a r \le \binom{B - 1}{2} + d_a (B - 1) = D_q.$$

**Proof.**
By linearity over $\mathbb{F}$, it suffices to verify the claim for a single word $w = x_{i_1} \cdots x_{i_k}$.
- If $k = 0$ ($w = \emptyset$): $(I_B e_0)_r$ is $1$ for $r = 0$ (degree $0 = \binom{0}{2} + d_a \cdot 0$) and $0$ for $r \ge 1$.
- If $k \ge 1$: expanding the matrix product (4) along strictly decreasing index chains $r = r_0 > r_1 > \cdots > r_{k-1} > r_k = 0$ gives
  $$\bigl(\widetilde{T}_{i_1}(q) \cdots \widetilde{T}_{i_k}(q) e_0\bigr)_r = \sum_{0 = r_k < r_{k-1} < \cdots < r_1 < r_0 = r} \prod_{s=1}^k \frac{a_{i_s}(q)^{r_{s-1} - r_s}}{q^{r_{s-1}} - 1}.$$
  Because $r_0, r_1, \dots, r_{k-1}$ are pairwise distinct integers in $\{1, \dots, r\}$ with $r_0 = r$, multiplying each summand by $\Delta_r(q) = \prod_{\ell=1}^r (q^\ell - 1)$ cancels all denominators and produces the polynomial
  $$\left(\prod_{s=1}^k a_{i_s}(q)^{r_{s-1} - r_s}\right) \cdot \left(\prod_{\substack{1 \le \ell \le r \\ \ell \notin \{r_0, \dots, r_{k-1}\}}} (q^\ell - 1)\right) \in \mathbb{F}_p[q].$$
  The first factor has $q$-degree at most $\sum_{s=1}^k (r_{s-1} - r_s) d_a = (r_0 - r_k) d_a = d_a r$. Because $r_0 = r$ is always excluded from the second product, the second factor has $q$-degree at most $\sum_{\ell=1}^{r-1} \ell = \binom{r}{2}$. Thus every summand has $q$-degree at most $\binom{r}{2} + d_a r \le D_q$. $\square$

---

### Regular-Representation Transfer to Arbitrary Fields of Characteristic $p$

Let $E(y) \in \mathbb{F}_p[y]$ be a monic irreducible polynomial of degree $e \ge 1$ and $\mathbb{E} := \mathbb{F}_p[y]/(E(y)) \cong \mathbb{F}_{p^e}$. Let $\rho : \mathbb{E} \hookrightarrow \mathrm{Mat}_e(\mathbb{F}_p)$ be the left regular representation in the basis $(1, y, \dots, y^{e-1})$: for $\alpha \in \mathbb{E}$, the $k$-th column of $\rho(\alpha)$ ($0 \le k \le e - 1$) holds the coordinates of $\alpha y^k \bmod E(y)$, so
$$\alpha y^k = \sum_{j=0}^{e-1} \rho(\alpha)_{j, k} y^j \quad \text{in } \mathbb{E}. \tag{6}$$
Extend $\rho$ entrywise to $\rho : \mathrm{Mat}_B(\mathbb{E}) \hookrightarrow \mathrm{Mat}_{Be}(\mathbb{F}_p)$ (an $\mathbb{F}_p$-algebra homomorphism). Note that if $M \in \mathrm{Mat}_B(\mathbb{E})$ is strictly lower triangular, then $\rho(M) \in \mathrm{Mat}_{Be}(\mathbb{F}_p)$ is strictly block-lower-triangular with $e \times e$ zero diagonal blocks, hence strictly lower triangular.

### Lemma 10 (Field-independent non-vanishing under regular representation)
Let $\mathbb{F}$ be **any** field of characteristic $p$, let $\overline{\mathbb{F}}$ be an algebraic closure of $\mathbb{F}$, and let $\phi : \mathbb{E} \hookrightarrow \overline{\mathbb{F}}$ be an $\mathbb{F}_p$-embedding of fields (which always exists because $E(y) \in \mathbb{F}_p[y] \subseteq \overline{\mathbb{F}}[y]$ has a root in $\overline{\mathbb{F}}$). For any $M_1, \dots, M_m \in \mathrm{Mat}_B(\mathbb{E})$ and any $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$,
$$f\bigl(\phi(M_1), \dots, \phi(M_m)\bigr) \neq 0 \text{ in } \mathrm{Mat}_B(\overline{\mathbb{F}}) \quad\Longrightarrow\quad f\bigl(\rho(M_1), \dots, \rho(M_m)\bigr) \neq 0 \text{ in } \mathrm{Mat}_{Be}(\mathbb{F}).$$

**Proof.**
Define the column vector $v_\phi := \bigl(1, \phi(y), \phi(y)^2, \dots, \phi(y)^{e-1}\bigr)^{\mathsf{T}} \in \overline{\mathbb{F}}^e$. Applying the ring homomorphism $\phi$ to (6) gives, for every $\alpha \in \mathbb{E}$ and $0 \le k \le e - 1$,
$$\phi(\alpha) \phi(y)^k = \sum_{j=0}^{e-1} \rho(\alpha)_{j,k} \phi(y)^j = \bigl(v_\phi^{\mathsf{T}} \rho(\alpha)\bigr)_k,$$
that is, $v_\phi^{\mathsf{T}} \rho(\alpha) = \phi(\alpha) v_\phi^{\mathsf{T}}$. Defining the $B \times Be$ matrix $V_\phi := I_B \otimes v_\phi^{\mathsf{T}}$ over $\overline{\mathbb{F}}$, blockwise multiplication gives
$$V_\phi \cdot \rho(M) = \phi(M) \cdot V_\phi \qquad \text{for every } M \in \mathrm{Mat}_B(\mathbb{E}).$$
Because $V_\phi$ also commutes with scalar matrices $c I$ ($c \in \mathbb{F} \subseteq \overline{\mathbb{F}}$), induction on word length and linearity over $\mathbb{F}$ yield
$$V_\phi \cdot f\bigl(\rho(M_1), \dots, \rho(M_m)\bigr) = f\bigl(\phi(M_1), \dots, \phi(M_m)\bigr) \cdot V_\phi \qquad \text{in } \mathrm{Mat}_{B \times Be}(\overline{\mathbb{F}}).$$
Since the first entry of $v_\phi$ is $1$, we have $v_\phi^{\mathsf{T}} e_0^{(e)} = 1$, where $e_0^{(e)} = (1, 0, \dots, 0)^{\mathsf{T}} \in \overline{\mathbb{F}}^e$, and hence $V_\phi \cdot (I_B \otimes e_0^{(e)}) = I_B$. Right-multiplying the identity above by $I_B \otimes e_0^{(e)}$ gives
$$V_\phi \cdot f\bigl(\rho(M_1), \dots, \rho(M_m)\bigr) \cdot \bigl(I_B \otimes e_0^{(e)}\bigr) = f\bigl(\phi(M_1), \dots, \phi(M_m)\bigr).$$
Therefore $f(\rho(M_1), \dots, \rho(M_m)) = 0$ implies $f(\phi(M_1), \dots, \phi(M_m)) = 0$. $\square$

---

### Proof of Theorem 1 and Deterministic Complexity Analysis

**Proof of correctness.**
Fix prime $p$ and integers $m, S \ge 1$, with $B, d_a, D_q, M_{\mathrm{bad}}, e$ as in Theorem 1. By definition of $e$, $|\mathbb{E}| = p^e \ge M_{\mathrm{bad}} + 1 = \binom{B}{2} + D_q + 2$, so $|\mathbb{E}^\times| = p^e - 1 \ge \binom{B}{2} + D_q + 1$. Since $\Delta_{B-1}(q) = \prod_{j=1}^{B-1}(q^j - 1)$ is a nonzero polynomial of degree $\binom{B}{2}$ over $\mathbb{F}_p$, it has at most $\binom{B}{2}$ roots in $\mathbb{E}^\times$. Hence $\mathbb{E}^\times$ contains at least $D_q + 1$ elements $q_0$ with $\Delta_{B-1}(q_0) \neq 0$, so a subset $Q_{\mathrm{valid}} \subseteq \mathbb{E}^\times$ of size $D_q + 1$ exists.

For every $q_0 \in Q_{\mathrm{valid}}$, every factor $q_0^r - 1$ ($1 \le r \le B - 1$) is nonzero in $\mathbb{E}$, so the matrices $\widetilde{T}_i(q_0) \in \mathrm{Mat}_B(\mathbb{E})$ in (4) and $\widehat{T}_i(q_0) := \rho(\widetilde{T}_i(q_0)) \in \mathrm{Mat}_{Be}(\mathbb{F}_p)$ are well-defined and strictly lower triangular.

Let $\mathbb{F}$ be any field of characteristic $p$ and $f \in \mathbb{F}\langle x_1, \dots, x_m\rangle$ be computed by an $S$-vertex acyclic affine ncABP over $\mathbb{F}$. If $f \equiv 0$, then trivially $f|_{\mathcal{H}} \equiv 0$. Conversely, suppose $f \not\equiv 0$. By Proposition 8 and (5), there exists $r \in \{0, \dots, B - 1\}$ such that $(f(\widetilde{T}_1(q), \dots, \widetilde{T}_m(q)) e_0)_r \neq 0$ in $\mathbb{F}(q)$. By Lemma 9, the corresponding numerator $N_r(q) \in \mathbb{F}[q]$ is a **nonzero** polynomial of degree at most $D_q$.

Choose an $\mathbb{F}_p$-embedding $\phi : \mathbb{E} \hookrightarrow \overline{\mathbb{F}}$ into an algebraic closure $\overline{\mathbb{F}}$ of $\mathbb{F}$. Because $\phi$ is injective, $\phi(Q_{\mathrm{valid}}) \subseteq \overline{\mathbb{F}}$ consists of $D_q + 1$ pairwise distinct elements of $\overline{\mathbb{F}}$, and $\Delta_r(\phi(q_0)) = \phi(\Delta_r(q_0)) \neq 0$ for every $q_0 \in Q_{\mathrm{valid}}$. Since $\deg_q N_r(q) \le D_q < |\phi(Q_{\mathrm{valid}})|$, there exists $q_0 \in Q_{\mathrm{valid}}$ such that $N_r(\phi(q_0)) \neq 0$ in $\overline{\mathbb{F}}$. Because specialization $q \mapsto \phi(q_0)$ is a ring homomorphism on the subring of $\mathbb{F}(q)$ with denominators coprime to $q - \phi(q_0)$ (and $\Delta_{B-1}(\phi(q_0)) \neq 0$), we have
$$\Bigl(f\bigl(\phi(\widetilde{T}_1(q_0)), \dots, \phi(\widetilde{T}_m(q_0))\bigr)\, e_0\Bigr)_r = \frac{N_r(\phi(q_0))}{\Delta_r(\phi(q_0))} \neq 0 \quad \text{in } \overline{\mathbb{F}},$$
so $f(\phi(\widetilde{T}_1(q_0)), \dots, \phi(\widetilde{T}_m(q_0))) \neq 0$ in $\mathrm{Mat}_B(\overline{\mathbb{F}})$. By Lemma 10, $f(\widehat{T}_1(q_0), \dots, \widehat{T}_m(q_0)) \neq 0$ in $\mathrm{Mat}_{Be}(\mathbb{F})$. (If $\mathbb{F} \subseteq \mathbb{E}$, taking $\phi = \mathrm{id}_{\mathbb{E}}$ directly gives $f(\widetilde{T}_1(q_0), \dots, \widetilde{T}_m(q_0)) \neq 0$ in $\mathrm{Mat}_B(\mathbb{E})$.)

**Deterministic $\operatorname{poly}(m, S, \log p)$ construction time.**
Note $B = O(m S^2)$, $d_a \le \lfloor \log_2 m \rfloor + 1$, $D_q = O(m^2 S^4)$, $M_{\mathrm{bad}} = O(m^2 S^4)$, and $e = O(\log_p(mS) + 1)$. We split into the two regimes determined by $e$:
- **Case 1: $e = 1$ (equivalently $p \ge M_{\mathrm{bad}} + 1$).**
  Take $E(y) = y$, $\mathbb{E} = \mathbb{F}_p$, and $\rho = \mathrm{id}$. Scan $c = 1, 2, \dots, M_{\mathrm{bad}} \in \mathbb{F}_p^\times$; for each $c$, compute $c^1, c^2, \dots, c^{B-1} \bmod p$ in $O(B (\log p)^2)$ bit operations and add $c$ to $Q_{\mathrm{valid}}$ if none equals $1 \bmod p$, stopping once $|Q_{\mathrm{valid}}| = D_q + 1$ (guaranteed because at most $\binom{B}{2}$ values fail and $M_{\mathrm{bad}} - \binom{B}{2} = D_q + 1$). Total time to find $Q_{\mathrm{valid}}$ is $O(M_{\mathrm{bad}} B (\log p)^2) = O(m^3 S^6 (\log p)^2)$. Forming the $(D_q + 1) m$ matrices of order $B$ over $\mathbb{F}_p$ (using extended Euclidean inversion for $(q_0^r - 1)^{-1} \bmod p$) takes $O(D_q m B^2 (\log p)^2) = O(m^5 S^8 (\log p)^2)$ bit operations.
- **Case 2: $e \ge 2$ (equivalently $p \le M_{\mathrm{bad}}$).**
  Then $p \le M_{\mathrm{bad}} = O(m^2 S^4)$ and $p^{e-1} \le M_{\mathrm{bad}}$, hence
  $$p^e \le p \cdot M_{\mathrm{bad}} \le M_{\mathrm{bad}}^2 = O(m^4 S^8) = \operatorname{poly}(m, S).$$
  To construct $E(y) \in \mathbb{F}_p[y]$ deterministically, scan all monic polynomials $E(y) = y^e + c_{e-1} y^{e-1} + \cdots + c_0 \in \mathbb{F}_p[y]$ in lexicographic order (at most $p^e = O(m^4 S^8)$ candidates) and apply **Rabin's deterministic irreducibility test**: $E$ is irreducible of degree $e$ over $\mathbb{F}_p$ if and only if $y^{p^e} \equiv y \pmod{E(y)}$ and $\gcd(y^{p^{e/\ell}} - y \bmod E(y), E(y)) = 1$ for every prime divisor $\ell \mid e$. (This follows from the identity $y^{p^e} - y = \prod_{d \mid e} \prod_{\substack{P \text{ monic irred.} \\ \deg P = d}} P(y)$; existence of a monic irreducible of degree $e$ is guaranteed as the minimal polynomial of any generator of the cyclic group $\mathbb{F}_{p^e}^\times$.) Each Rabin test computes $y^{p^k} \bmod E$ by repeated $p$-th powering in $O(e^3 (\log p)^3)$ bit operations, so finding $E(y)$ takes $O(p^e e^3 (\log p)^3) = \widetilde{O}(m^4 S^8)$ bit operations. Next, scan the $p^e - 1$ elements of $\mathbb{E}^\times$ in lexicographic order, testing $q_0^r \neq 1$ for $1 \le r \le B - 1$ in $O(B e^2 (\log p)^2)$ bit operations each, until $D_q + 1$ valid points form $Q_{\mathrm{valid}}$ (time $\widetilde{O}(m^5 S^{10})$). Finally, constructing $\widetilde{T}_i(q_0) \in \mathrm{Mat}_B(\mathbb{E})$ and their regular representations $\widehat{T}_i(q_0) \in \mathrm{Mat}_{Be}(\mathbb{F}_p)$ for all $q_0 \in Q_{\mathrm{valid}}$ and $1 \le i \le m$ takes $O(D_q m B^2 e^2 (\log p)^2) = \widetilde{O}(m^5 S^8)$ bit operations.

In both regimes, the entire hitting set $\mathcal{H}$ (and hence also the single block-diagonal tuple $\mathbf{T}$ of Corollary 2) is constructed in deterministic $\operatorname{poly}(m, S, \log p)$ bit time. $\square$

*(Remark on Corollary 3: A layered width-$r$, depth-$D$ ncABP has at most $S \le r(D-1) + 2$ vertices for $D \ge 1$ and $S = 1$ for $D = 0$. A noncommutative formula of size $s$ with $+, \times$ gates and affine leaves converts by standard series-parallel composition into an acyclic affine ncABP with at most $O(s)$ vertices. Applying Theorem 1 immediately yields Corollary 3.)*

---

## 6. Exact Verification Summary (`verify.py`)

The companion zero-float script [`verify.py`](verify.py) (exact `GF(p)` / `GF(p)(q)` / `GF(p^e)` arithmetic only; no floating-point operations) independently verifies:
1. **Symbolic $\mathbb{F}_p(q)$ lemmas (Lemmas 4, 5, 6, 7, Proposition 8, Lemma 9)** on concrete ABPs in characteristics $p = 2, 3$: minimal left-derivative basis and strictly upper-triangular $N_i$, exact power-series identities $e_1^{\mathsf{T}} Z(t) c = \Psi(f) \bmod t^B$, $Z(qt) = B(t) Z(t) \bmod t^B$, Casoratian factorization $\mathcal{C}_q(\Psi(h_1), \dots, \Psi(h_r)) = R(t) Z(t) \bmod t^B$, non-vanishing $\Psi(f) \not\equiv 0 \pmod{t^B}$, and exact numerator degree bound $\deg_q N_r(q) \le \binom{r}{2} + d_a r$.
2. **Lemma 10 regular-representation intertwining** $V_\phi \rho(M) = \phi(M) V_\phi$ directly over extension fields.
3. **End-to-end hitting set $\mathcal{H} \subseteq (\mathrm{Mat}_{Be}(\mathbb{F}_p))^m$ and single block-diagonal tuple $\mathbf{T} \in (\mathrm{Mat}_R(\mathbb{F}_p))^m$:**
   - Directly resolves Lu (`arXiv:2610.37677v1` §6.1)'s explicit mod-$2$ failure $f = x_1^2$ at $(m, S) = (2, 3)$ with $B = 7$, $e = 6$, matrix order $42$ over $\mathbb{F}_2$ (single-point block-diagonal order $924$).
   - Detects $[x_1, x_2]$ over $\mathbb{F}_2$ and $\mathbb{F}_3$, 3-variable ABPs over $\mathbb{F}_2$, non-homogeneous affine ABPs over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$, and returns identically $0$ on identically zero ABPs.
   - Detects an $\mathbb{F}_8$-coefficient ncABP ($[\mathbb{F}_8 : \mathbb{F}_2] = 3 \nmid e = 8$, linearly disjoint from $\mathbb{F}_{2^8}$ over $\mathbb{F}_2$) using the **prime-field $\mathbb{F}_2$-matrix** hitting set $\mathcal{H} \subseteq (\mathrm{Mat}_{104}(\mathbb{F}_2))^2$.
   - Verifies $100\%$ exact agreement between $f \equiv 0$ and $f|_{\mathcal{H}} \equiv 0$ across $200$ random $(m=2, S=3)$ affine ABPs over $\mathbb{F}_2$, as well as the large-prime regime $p = 47$ ($e = 1$, no field extension).

*(Note: This write-up and its exact verification script are not formal peer review.)*
