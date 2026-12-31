# Minimal Surjective Strategies on Finite Wreath Products

## 1. Problem Statement and Main Results

In *Spinning switches on a wreath product* (`arXiv:2210.09408v1`; published in *Journal of Combinatorial Theory, Series A*, article `105795`, `doi:10.1016/j.jcta.2023.105795`), Peter Kagey studies a group-theoretic generalization of the spinning-switches puzzle on a finite wreath product $G \wr_\Omega H$.

Following `spinning_switches.tex` (`arXiv:2210.09408v1`, lines 380–394, 501–518, and 594–598):
- Let $G$ and $H$ be finite groups, let $\Omega$ be a finite left $H$-set, and let $K := \prod_{\omega \in \Omega} G_\omega \cong G^\Omega$ (with $G_\omega \cong G$) be the base group. The left action of $H$ on $K$ is $(h \cdot (g_\omega)_{\omega \in \Omega})_\eta := g_{h^{-1}\eta}$, and the **wreath product** $G \wr_\Omega H = K \rtimes H$ has multiplication
  $$(k, h) \cdot (k', h') := \bigl(k \, (h \cdot k'),\; h h'\bigr).$$
- Let $p : G \wr_\Omega H \to K$, $p(k, h) := k$, be the projection onto the base. A **surjective strategy** for $G \wr_\Omega H$ is a finite sequence $\{k_i \in K\}_{i=1}^N$ ($N \ge 0$) such that for every adversary sequence $\{h_i \in H\}_{i=1}^N$,
  $$p\bigl(\{\mathrm{id}_{G \wr H},\; (k_1, h_1),\; (k_1, h_1)(k_2, h_2),\; \dots,\; (k_1, h_1)\cdots(k_N, h_N)\}\bigr) = K.$$
- Since the set on the left has size at most $N + 1$, every surjective strategy has length $N \ge |K| - 1$. A **minimal surjective strategy** is a surjective strategy of length $N = |K| - 1$. A strategy $\{k_i\}_{i=1}^N$ is **palindromic** if $k_i = k_{N - i + 1}$ for all $1 \le i \le N$.

In Section 6.5 (`spinning_switches.tex`, lines 1429–1432), Kagey conjectures:

> **Conjecture.** *"Whenever $G \wr H$ has a surjective strategy, it also has a minimal surjective strategy $\{k_i \in K\}_{i=1}^{|K| - 1}$."*

We resolve this conjecture affirmatively for **all** finite groups $G, H$ and **all** finite $H$-sets $\Omega$ (including unfaithful, non-transitive, and degenerate actions), by giving a completely self-contained proof of both the solvability classification and the minimal-length construction:

> **Theorem 1 (Classification and Minimal Surjective Strategies).** *Let $G$ and $H$ be finite groups acting on a finite $H$-set $\Omega$, with base $K = G^\Omega$, action kernel $N := \ker(H \to \operatorname{Sym}(\Omega))$, and effective spinning group $\bar{H} := H / N$. Then:*
> 1. *(Solvability Classification)* *$G \wr_\Omega H$ admits a surjective strategy if and only if at least one of the following holds: (i) $|K| = 1$ (i.e., $G = 1$ or $\Omega = \emptyset$), (ii) $\bar{H} = 1$ (i.e., $H$ acts trivially on $\Omega$, which includes $H = 1$ and $|\Omega| \le 1$), or (iii) there exists a prime $p$ such that both $G$ and $\bar{H}$ are finite $p$-groups.*
> 2. *(Minimal Surjective Strategy — Affirmative Resolution of Kagey's Conjecture)* *Whenever $G \wr_\Omega H$ admits a surjective strategy, it admits a **minimal** surjective strategy of length $|K| - 1$.*
> 3. *(Palindromic Minimal Strengthening)* *Whenever $G \wr_\Omega H$ admits a surjective strategy and either $\bar{H} \neq 1$, $|K| = 1$, or $G$ is a $p$-group, it admits a **palindromic minimal** surjective strategy of length $|K| - 1$.*

### Attribution and Literature Note

The solvability classification for nontrivial finite $G, H$ with faithful $H$-action (Kagey's Open Question 31; part 1(iii) above) was established independently by Peter Graham (*HexagonMath* `2611.00865v1` / `doi:10.5281/zenodo.23853843`, October 2026), whose paper explicitly notes (`paper.tex`, line 267) that *"It does not assert an optimal strategy length."* To keep the present proof 100% self-contained without relying on any unrefereed deposit, Section 2 gives a short, elementary, completely self-contained proof of the necessity direction (using only Cauchy's theorem and backward invariance of $q$-subgroups), and Section 3 proves the existence of minimal (and palindromic minimal) surjective strategies across all cases.

*(Note on `thm:involutionGeneratedGroups` in `arXiv:2210.09408v1`: Kagey's Theorem `thm:involutionGeneratedGroups` and Example `ex:TwoSymmetricGroups` for $S_3 \wr C_2$ at `spinning_switches.tex` lines 1060–1152 contain a non-commutativity error at lines 1084–1093: although $g_1(g_2 t)^{-1} = (g_1 t) g_2^{-1}$ holds for a single involution $t$, applying two consecutive steps $\alpha_1 = (t_1, 1), \alpha_2 = (t_2, 1)$ on the second coordinate yields $g_1(g_2 t_1 t_2)^{-1} = g_1 (t_2 t_1) g_2^{-1}$ with reversed product order $t_2 t_1 \neq t_1 t_2$. By Theorem 1(1), $S_3 \wr C_2$ admits no surjective strategy of any length, as also confirmed explicitly in [verify.py](verify.py).)*

---

## 2. Reduction to Effective Actions and Self-Contained Necessity Proof

### Lemma 1 (Reduction to Effective Action $\bar{H} = H / N$)

*Let $N := \ker(H \to \operatorname{Sym}(\Omega)) \trianglelefteq H$ and $\bar{H} := H / N$. A sequence $\{k_i \in K\}_{i=1}^M$ is a (minimal, resp. palindromic) surjective strategy for $G \wr_\Omega H$ if and only if it is one for $G \wr_\Omega \bar{H}$.*

**Proof.** Every $n \in N$ fixes $\Omega$ pointwise and therefore acts trivially on $K = G^\Omega$. Hence $h \cdot k = (h N) \cdot k$ for all $h \in H$ and $k \in K$. Writing $m_i = (x_i, s_i)$ where $s_0 = \mathrm{id}_H$, $s_i = h_1 \cdots h_i$, $x_0 = \mathrm{id}_K$, and $x_i = x_{i-1} \cdot (s_{i-1} \cdot k_i)$ for $1 \le i \le M$, the base sequence $(x_0, x_1, \dots, x_M)$ depends only on the cosets $(\bar{h}_1, \dots, \bar{h}_M) \in \bar{H}^M$. Since $H \to \bar{H}$ is surjective, the set of base sequences realized by $H^M$ equals the set realized by $\bar{H}^M$. $\square$

---

### Lemma 2 (Exact Backward Winning-Set Characterization)

*Let $\{k_i \in K\}_{i=1}^M$ ($M \ge 1$) be a sequence of moves for $G \wr_\Omega H$. Define subsets $F_M, F_{M-1}, \dots, F_1 \subseteq K$ inductively by*
$$F_M := \{\mathrm{id}_K\}, \qquad F_{i-1} := \{\mathrm{id}_K\} \cup \bigcap_{s \in H} F_i \cdot (s \cdot k_i)^{-1} \qquad (i = M, M - 1, \dots, 2).$$
*Then $\{k_i\}_{i=1}^M$ is a surjective strategy for $G \wr_\Omega H$ if and only if $K = \{\mathrm{id}_K\} \cup F_1 \cdot k_1^{-1}$. In particular, any surjective strategy satisfies $|F_1| \ge |K| - 1$.*

**Proof.** For any adversary sequence $(h_1, \dots, h_M) \in H^M$, set $s_0 := \mathrm{id}_H$ and $s_t := h_1 \cdots h_t$ ($1 \le t \le M$). By induction on $t$, $p(m_t) = x_t$ where $x_0 = \mathrm{id}_K$ and $x_t = x_{t-1} (s_{t-1} \cdot k_t)$ ($1 \le t \le M$). As $(h_1, \dots, h_{M-1})$ varies over $H^{M-1}$, $(s_1, \dots, s_{M-1})$ varies bijectively over $H^{M-1}$ (via $h_t = s_{t-1}^{-1} s_t$), while $h_M$ does not affect $x_0, \dots, x_M$.

By definition, $\{k_i\}_{i=1}^M$ is surjective iff for every $z \in K$ and every $(s_1, \dots, s_{M-1}) \in H^{M-1}$, some $t \in \{0, \dots, M\}$ satisfies $x_t = z$. Setting $w := z^{-1} \in K$ and $w_t := w x_t$, we have $w_0 = w$, $w_1 = w k_1$, $w_t = w_{t-1} (s_{t-1} \cdot k_t)$ for $2 \le t \le M$, and $x_t = z \iff w_t = \mathrm{id}_K$.

We claim by backward induction on $i = M, M - 1, \dots, 1$ that $w \in F_i$ iff, starting from $w_i = w$, for every choice of $(s_i, \dots, s_{M-1}) \in H^{M-i}$, the sequence $(w_i, w_{i+1}, \dots, w_M)$ contains $\mathrm{id}_K$. For $i = M$, $(w_M)$ contains $\mathrm{id}_K \iff w = \mathrm{id}_K \iff w \in F_M$. For $2 \le i \le M$, starting at $w_{i-1} = w$, the sequence $(w_{i-1}, w_i, \dots, w_M)$ hits $\mathrm{id}_K$ for all $(s_{i-1}, \dots, s_{M-1}) \in H^{M-i+1}$ iff either $w = \mathrm{id}_K$ or for every $s_{i-1} \in H$ the next state $w_i = w (s_{i-1} \cdot k_i)$ lies in $F_i$, i.e., $w \in \{\mathrm{id}_K\} \cup \bigcap_{s \in H} F_i (s \cdot k_i)^{-1} = F_{i-1}$.

At $i = 1$ (since $s_0 = \mathrm{id}_H$ is fixed), starting at $w_0 = w$ hits $\mathrm{id}_K$ for all $(s_1, \dots, s_{M-1})$ iff either $w = \mathrm{id}_K$ or $w k_1 \in F_1$, i.e., $w \in \{\mathrm{id}_K\} \cup F_1 k_1^{-1}$. Hence $\{k_i\}_{i=1}^M$ is surjective iff $K = \{\mathrm{id}_K\} \cup F_1 k_1^{-1}$, which immediately implies $|K| \le 1 + |F_1 k_1^{-1}| = 1 + |F_1|$. $\square$

---

### Lemma 3 (Backward Invariance of $q$-Subgroups on $G \wr_{C_q} C_q$)

*Let $q$ be a prime and let $G$ be a finite group. Consider $G \wr_{C_q} C_q$ with the regular left action of $C_q = \mathbb{Z}_q$ on $\Omega = \mathbb{Z}_q$, so $(s \cdot (a_r)_{r \in \mathbb{Z}_q})_j = a_{j - s}$ (indices modulo $q$). For any subgroup $P \le G$, define*
$$\Phi(P) := \bigl\{(x_0, \dots, x_{q-1}) \in G^q : x_0 P = x_1 P = \dots = x_{q-1} P\bigr\} = \bigl\{(x_0, \dots, x_{q-1}) \in G^q : \forall i, j \in \mathbb{Z}_q,\; x_i^{-1} x_j \in P\bigr\}.$$
*Then for every $q$-subgroup $P \le G$ and every $k = (a_0, \dots, a_{q-1}) \in G^q$, setting*
$$S := \bigcap_{s \in \mathbb{Z}_q} \Phi(P) \cdot (s \cdot k)^{-1},$$
*there exists a $q$-subgroup $P' \le G$ such that $\{\mathrm{id}_{G^q}\} \cup S \subseteq \Phi(P')$.*

**Proof.** If $S = \emptyset$, take $P' := \{1\}$; clearly $\{\mathrm{id}_{G^q}\} \subseteq \Phi(\{1\})$. Assume now that $S \neq \emptyset$, and fix an element $x = (x_0, \dots, x_{q-1}) \in S$.

For any $y = (y_0, \dots, y_{q-1}) \in G^q$, unwinding the definitions gives
$$y \in S \iff \forall s \in \mathbb{Z}_q,\; y \cdot (s \cdot k) \in \Phi(P) \iff \forall s, i, j \in \mathbb{Z}_q,\; (y_i a_{i - s})^{-1} (y_j a_{j - s}) \in P$$
$$\iff \forall s, i, j \in \mathbb{Z}_q,\; y_i^{-1} y_j \in a_{i - s} P a_{j - s}^{-1}. \tag{$\star$}$$

Define the subgroup
$$R := \bigcap_{t \in \mathbb{Z}_q} a_t P a_t^{-1} \le G.$$
Because each conjugate $a_t P a_t^{-1}$ is a $q$-subgroup of $G$, their intersection $R$ is a $q$-subgroup of $G$. Set $c := x_0^{-1} x_1 \in G$. We verify three facts:

1. **Consecutive ratios lie in $c R$:** Take any $y \in S$ and any $i \in \mathbb{Z}_q$. Applying $(\star)$ with $j = i + 1$ and substituting $t := i - s$ (which ranges over all of $\mathbb{Z}_q$ as $s$ does) yields
   $$\forall t \in \mathbb{Z}_q,\qquad y_i^{-1} y_{i+1} \in a_t P a_{t+1}^{-1}. \tag{1}$$
   In particular, taking $y = x$ and $i = 0$ gives $c \in a_t P a_{t+1}^{-1}$, hence $c^{-1} \in a_{t+1} P a_t^{-1}$, for every $t \in \mathbb{Z}_q$. Multiplying gives
   $$c^{-1} (y_i^{-1} y_{i+1}) \in (a_{t+1} P a_t^{-1})(a_t P a_{t+1}^{-1}) = a_{t+1} P a_{t+1}^{-1}$$
   for all $t \in \mathbb{Z}_q$. Intersecting over $t \in \mathbb{Z}_q$ yields $c^{-1} (y_i^{-1} y_{i+1}) \in R$, i.e., $y_i^{-1} y_{i+1} \in c R$.

2. **$c$ normalizes $R$:** For every $r \in R$ and every $t \in \mathbb{Z}_q$, we have $r \in a_t P a_t^{-1}$ and $c \in a_t P a_{t+1}^{-1}$, so
   $$c^{-1} r c \in (a_{t+1} P a_t^{-1})(a_t P a_t^{-1})(a_t P a_{t+1}^{-1}) = a_{t+1} P a_{t+1}^{-1}.$$
   Intersecting over all $t \in \mathbb{Z}_q$ yields $c^{-1} R c \subseteq R$. Since $R$ is finite, $c^{-1} R c = R$, i.e., $c \in N_G(R)$.

3. **$c^q \in R$:** Applying (1) to $y = x$ for every $i = 0, 1, \dots, q - 1$ gives $x_i^{-1} x_{i+1} \in c R$ (with $x_q := x_0$). Working in the quotient group $N_G(R) / R$,
   $$R = 1 \cdot R = \Bigl(\prod_{i = 0}^{q - 1} x_i^{-1} x_{i+1}\Bigr) R = \prod_{i = 0}^{q - 1} (x_i^{-1} x_{i+1} R) = \prod_{i = 0}^{q - 1} (c R) = c^q R,$$
   so $c^q \in R$.

Now define $P' := \langle R, c \rangle \le G$. Because $c \in N_G(R)$, we have $R \trianglelefteq P'$, and the quotient $P' / R = \langle c R \rangle$ is cyclic of order dividing the prime $q$ (by fact 3), so $|P' / R| \in \{1, q\}$. Since $R$ is a $q$-subgroup, $|P'| = |R| \cdot |P' / R|$ is a power of $q$, so $P'$ is a $q$-subgroup of $G$.

Finally, $\mathrm{id}_{G^q} \in \Phi(P')$ trivially, and for any $y \in S$ and any $m \in \{0, 1, \dots, q - 1\}$,
$$y_0^{-1} y_m = (y_0^{-1} y_1)(y_1^{-1} y_2) \cdots (y_{m-1}^{-1} y_m) \in (c R)^m \subseteq P'$$
(with empty product $1 \in P'$ for $m = 0$). Hence $y_m \in y_0 P'$ for all $m \in \mathbb{Z}_q$, i.e., $y \in \Phi(P')$. Thus $\{\mathrm{id}_{G^q}\} \cup S \subseteq \Phi(P')$. $\square$

---

### Proposition 1 (Necessity: Same-Prime $p$-Groups)

*Let $G$ and $\bar{H}$ be nontrivial finite groups with $\bar{H}$ acting faithfully on a finite set $\Omega$. If $G \wr_\Omega \bar{H}$ admits a surjective strategy, then there exists a prime $p$ such that both $G$ and $\bar{H}$ are finite $p$-groups.*

**Proof.** Fix an arbitrary prime $q \mid |\bar{H}|$. By Cauchy's theorem, choose $h \in \bar{H}$ of order $q$. Since $\bar{H}$ acts faithfully on $\Omega$, $h$ does not act trivially on $\Omega$, so some $\omega_0 \in \Omega$ is moved by $h$. As $q$ is prime, the $\langle h \rangle$-orbit $\mathcal{O} := \{h^r \omega_0 : r \in \mathbb{Z}_q\} \subseteq \Omega$ has size $q$.

Define the coordinate restriction homomorphism $\rho : G^\Omega \to G^q$ by $\rho((g_\omega)_{\omega \in \Omega}) := (g_{h^r \omega_0})_{r \in \mathbb{Z}_q}$. Then $\rho$ is a surjective group homomorphism, and for all $s, r \in \mathbb{Z}_q$ and $k = (g_\omega) \in G^\Omega$,
$$\rho(h^s \cdot k)_r = (h^s \cdot k)_{h^r \omega_0} = g_{h^{-s}(h^r \omega_0)} = g_{h^{r - s} \omega_0} = \rho(k)_{r - s} = (s \cdot \rho(k))_r,$$
where $\mathbb{Z}_q$ acts regularly on the left on $G^q$. Consequently, if $\{k_i\}_{i=1}^M$ is a surjective strategy for $G \wr_\Omega \bar{H}$ (note $M \ge |G|^{|\Omega|} - 1 \ge 1$ since $G \neq 1$ and $|\Omega| \ge q \ge 2$), then restricting the adversary to $\langle h \rangle \cong C_q$ and projecting by $\rho$ shows that $\{\rho(k_i)\}_{i=1}^M$ is a surjective strategy for $G \wr_{C_q} C_q$.

Let $F_M, F_{M-1}, \dots, F_1 \subseteq G^q$ be the backward winning sets of $\{\rho(k_i)\}_{i=1}^M$ from Lemma 2. Since $F_M = \{\mathrm{id}_{G^q}\} \subseteq \Phi(\{1\})$, repeated application of Lemma 3 (using monotonicity $F_i \subseteq \Phi(P_i) \implies \bigcap_s F_i (s \cdot \rho(k_i))^{-1} \subseteq \bigcap_s \Phi(P_i) (s \cdot \rho(k_i))^{-1}$) produces $q$-subgroups $P_M, \dots, P_1 \le G$ with $F_i \subseteq \Phi(P_i)$ for all $i$. At $i = 1$, Lemma 2 gives
$$|G|^q - 1 \le |F_1| \le |\Phi(P_1)| = |G| \cdot |P_1|^{q - 1}.$$
Suppose for contradiction that $G$ is not a $q$-group. Then $|G|$ has a prime divisor $r \neq q$, so $r \mid |G : P_1|$ and hence $|G : P_1| \ge r$:
- If $q = 2$, then $r \ge 3$, so $|G| \ge 3$, $|P_1| \le |G| / 3$, and $|G| \cdot |P_1| \le \frac{1}{3} |G|^2 \le |G|^2 - 6 < |G|^2 - 1$.
- If $q \ge 3$, then $r \ge 2$, so $|G| \ge 2$, $|P_1| \le |G| / 2$, and $|G| \cdot |P_1|^{q - 1} \le \frac{1}{2^{q-1}} |G|^q \le \frac{1}{4} |G|^q \le |G|^q - 6 < |G|^q - 1$.

In both cases $|F_1| < |G|^q - 1$, a contradiction. Thus $G$ is a $q$-group.

Since $G \neq 1$, $|G|$ has a unique prime divisor $p$. Every prime $q \mid |\bar{H}|$ must therefore equal $p$, so both $G$ and $\bar{H}$ are finite $p$-groups for the same prime $p$. $\square$

---

## 3. Constructive Sufficiency: Minimal and Palindromic Minimal Strategies

### Proposition 2 (Palindromic Minimal Strategies for Same-Prime $p$-Groups)

*Let $p$ be a prime, let $G$ be a finite $p$-group, and let $H$ be a finite $p$-group acting on a finite set $\Omega$ (not necessarily faithfully or transitively). Then $G \wr_\Omega H$ admits a **palindromic minimal** surjective strategy of length $|K| - 1$, where $K = G^\Omega$.*

**Proof.** If $|K| = 1$ (i.e., $G = 1$ or $\Omega = \emptyset$), the empty sequence $()$ has length $0 = |K| - 1$, is palindromic, and satisfies $p(\{\mathrm{id}_{G \wr H}\}) = K$. Assume $|K| = p^r$ with $r \ge 1$.

**Step 1 ($H$-invariant central-series refinement of $K$).** We first recall that any finite $p$-group $G$ of order $p^s$ admits a central series $1 = G_0 \triangleleft G_1 \triangleleft \dots \triangleleft G_s = G$ with $G_i / G_{i-1} \cong C_p$ and $G_i / G_{i-1} \le Z(G / G_{i-1})$ for all $1 \le i \le s$: by induction on $s$, when $s \ge 1$ the class equation $|G| = |Z(G)| + \sum |G : C_G(x)|$ gives $p \mid |Z(G)|$, so $Z(G)$ contains a subgroup $G_1$ of order $p$ (Cauchy's theorem), and lifting a central series of $G / G_1$ yields the series for $G$.

Taking direct products over $\Omega$ produces an $H$-invariant normal series
$$1 = G_0^\Omega \triangleleft G_1^\Omega \triangleleft \dots \triangleleft G_s^\Omega = K.$$
For each $1 \le i \le s$, the quotient $V_i := G_i^\Omega / G_{i-1}^\Omega \cong (G_i / G_{i-1})^\Omega \cong \mathbb{F}_p^{|\Omega|}$ is central in $K / G_{i-1}^\Omega \cong (G / G_{i-1})^\Omega$ and is a finite $\mathbb{F}_p[H]$-module under the induced coordinate-permutation action of $H$.

For any nonzero finite $\mathbb{F}_p[H]$-module $W$, the orbit-stabilizer theorem implies that every non-fixed $H$-orbit has size divisible by $p$, so $|W^H| \equiv |W| \equiv 0 \pmod p$. Since $0 \in W^H$, there exists a nonzero fixed vector $v \in W^H \setminus \{0\}$, spanning a $1$-dimensional $H$-invariant subspace $U = \mathbb{F}_p v \le W$ on which $H$ acts trivially. Inducting on $\dim_{\mathbb{F}_p}(W)$ via $W / U$ yields an $H$-invariant flag $0 = W_0 < W_1 < \dots < W_{|\Omega|} = V_i$ in each $V_i$ with $W_t / W_{t-1} \cong \mathbb{F}_p$ and trivial $H$-action on each factor. Lifting these flags to $K$ refines $G_0^\Omega \triangleleft \dots \triangleleft G_s^\Omega$ into a chain of subgroups
$$1 = K_0 \triangleleft K_1 \triangleleft \dots \triangleleft K_r = K \qquad (|K_j| = p^j)$$
such that for every $j \in \{1, \dots, r\}$:
1. $K_j$ is $H$-invariant;
2. $K_j \trianglelefteq K$ (because $G_{i-1}^\Omega \le K_j \le G_i^\Omega$ and $G_i^\Omega / G_{i-1}^\Omega \le Z(K / G_{i-1}^\Omega)$, every intermediate subgroup is central in $K / G_{i-1}^\Omega$, hence normal in $K$);
3. $K_j / K_{j-1} \cong C_p$ and $H$ acts trivially on $K_j / K_{j-1}$, i.e., $(h \cdot x) K_{j-1} = x K_{j-1}$ for all $h \in H$ and $x \in K_j$.

**Step 2 (Recursive palindromic minimal strategy).** For each $j = 1, \dots, r$, choose any $g_j \in K_j \setminus K_{j-1}$. Define $S_0 := ()$ (empty sequence) and inductively for $j = 1, \dots, r$:
$$S_j := \underbrace{S_{j-1} \mathbin{\Vert} (g_j) \mathbin{\Vert} S_{j-1} \mathbin{\Vert} \cdots \mathbin{\Vert} (g_j) \mathbin{\Vert} S_{j-1}}_{p \text{ copies of } S_{j-1},\; p - 1 \text{ copies of } g_j}.$$
By induction on $j$, $|S_j| = p |S_{j-1}| + (p - 1) = p^j - 1$, every entry of $S_j$ lies in $K_j$, and $S_j$ is palindromic.

**Step 3 (Exact surjectivity by induction on $j$).** Observe first that in $G \wr_\Omega H = K \rtimes H$, for any initial element $(x, h_0) \in K \rtimes H$ and any sequence $(k_1, h_1), \dots, (k_t, h_t) \in K \rtimes H$, induction on $t$ gives
$$(x, h_0) (k_1, h_1) \cdots (k_t, h_t) = \Bigl(x \cdot \bigl(h_0 \cdot p((k_1, h_1) \cdots (k_t, h_t))\bigr),\; h_0 h_1 \cdots h_t\Bigr).$$
We prove by induction on $j = 0, 1, \dots, r$ that for **every** initial wreath element $(x, h_0) \in K \rtimes H$ and **every** adversary sequence $(h_1, \dots, h_{p^j - 1}) \in H^{p^j - 1}$, the set of base projections of the $p^j$ prefix products
$$(x, h_0),\; (x, h_0)(k_1, h_1),\; \dots,\; (x, h_0)(k_1, h_1)\cdots(k_{p^j - 1}, h_{p^j - 1})$$
along $S_j = (k_1, \dots, k_{p^j - 1})$ equals the left coset $x K_j$.

- *Base case ($j = 0$):* $S_0 = ()$ has single prefix product $(x, h_0)$ with base projection $\{x\} = x K_0$.
- *Inductive step ($j - 1 \to j$):* Let $\pi : K_j \to K_j / K_{j-1} \cong \mathbb{Z}_p$ be the quotient homomorphism with $\pi(g_j) = 1$. Since $K_{j-1}$ is $H$-invariant and $H$ acts trivially on $K_j / K_{j-1}$, we have $h \cdot K_{j-1} = K_{j-1}$ and $\pi(h \cdot g_j) = 1$ for every $h \in H$.

  Fix $(x, h_0) \in K \rtimes H$ and any adversary sequence in $H^{p^j - 1}$. For each $m \in \{0, 1, \dots, p - 1\}$, let $(x_m, h^{(m)}) \in K \rtimes H$ denote the accumulated wreath product immediately before the $(m + 1)$-th copy of $S_{j-1}$ in $S_j$ (so $(x_0, h^{(0)}) = (x, h_0)$). We verify by induction on $m$ that $x_m \in x K_j$ and $\pi(x^{-1} x_m) = m \pmod p$:
  - For $m = 0$, $x^{-1} x_0 = \mathrm{id}_K \in K_{j-1} = \pi^{-1}(0)$.
  - For $0 \le m \le p - 2$, every entry of $S_{j-1}$ lies in the $H$-invariant subgroup $K_{j-1}$, so the wreath element $(y_m, \tilde{h}^{(m)})$ at the end of the $(m + 1)$-th copy of $S_{j-1}$ satisfies $y_m = x_m u_m$ for some $u_m \in K_{j-1}$. The next step multiplies by $(g_j, h_*)$, giving $x_{m+1} = y_m (\tilde{h}^{(m)} \cdot g_j) = x_m u_m (\tilde{h}^{(m)} \cdot g_j)$. Hence $x^{-1} x_{m+1} = (x^{-1} x_m) u_m (\tilde{h}^{(m)} \cdot g_j) \in K_j$, and
    $$\pi(x^{-1} x_{m+1}) = \pi(x^{-1} x_m) + \pi(u_m) + \pi(\tilde{h}^{(m)} \cdot g_j) = m + 0 + 1 \equiv m + 1 \pmod p.$$

  During the $(m + 1)$-th copy of $S_{j-1}$, the inductive hypothesis applied to $(x_m, h^{(m)})$ shows that the base projections sweep all of $x_m K_{j-1} = x (x^{-1} x_m K_{j-1}) = x \cdot \pi^{-1}(m)$. Taking the union over $m = 0, 1, \dots, p - 1$ covers $\bigcup_{m=0}^{p-1} x \cdot \pi^{-1}(m) = x K_j$.

Applying the $j = r$ case to $(x, h_0) = (\mathrm{id}_K, \mathrm{id}_H)$ proves that $S_r$ is a palindromic minimal surjective strategy of length $p^r - 1 = |K| - 1$ for $G \wr_\Omega H$. $\square$

---

### Proof of Theorem 1

Let $G, H$ be finite groups, $\Omega$ a finite $H$-set, $K = G^\Omega$, $N = \ker(H \to \operatorname{Sym}(\Omega))$, and $\bar{H} = H / N$. By Lemma 1, we may replace $H$ by $\bar{H}$ acting faithfully on $\Omega$.

- **Case 1 ($|K| = 1$, i.e., $G = 1$ or $\Omega = \emptyset$):** The empty sequence $()$ is a palindromic minimal surjective strategy of length $0 = |K| - 1$.
- **Case 2 ($|K| > 1$ and $\bar{H} = 1$, including $H = 1$ and $|\Omega| = 1$):** Here $\bar{H}$ acts trivially on $K$, so $p(m_i) = k_1 k_2 \cdots k_i$ is independent of the adversary. Fix any ordering $g_0 = \mathrm{id}_K, g_1, \dots, g_{|K|-1}$ of $K$ and set $k_i := g_{i-1}^{-1} g_i$ for $1 \le i \le |K| - 1$. Then $p(m_i) = k_1 \cdots k_i = g_i$ for all $0 \le i \le |K| - 1$, yielding a minimal surjective strategy of length $|K| - 1$. Moreover, if $G$ is a $p$-group (for some prime $p$), then Proposition 2 applied to the trivial $p$-group $\bar{H} = 1$ yields a **palindromic** minimal surjective strategy of length $|K| - 1$.
- **Case 3 ($|K| > 1$ and $\bar{H} \neq 1$, so both $G$ and $\bar{H}$ are nontrivial):** By Proposition 1, if $G \wr_\Omega \bar{H}$ admits a surjective strategy then $G$ and $\bar{H}$ are finite $p$-groups for the same prime $p$. Conversely, if $G$ and $\bar{H}$ are finite $p$-groups for the same prime $p$, Proposition 2 constructs a **palindromic minimal** surjective strategy of length $|K| - 1$ for $G \wr_\Omega \bar{H}$ (and hence for $G \wr_\Omega H$ by Lemma 1).

This establishes parts (1), (2), and (3) of Theorem 1 and resolves Kagey's Conjecture affirmatively. $\square$

---

## 4. Independent Machine Verification

The standalone pure-stdlib Python verifier [verify.py](verify.py) (AST-verified for zero floating-point literals, zero `float`/`Decimal`/`Fraction` names, and zero `/` true-division operators; deterministic across `PYTHONHASHSEED`) independently tests every component of Theorem 1:
1. **Sufficiency across 16 finite wreath products:** Explicitly constructs the central-series refinement $1 = K_0 \triangleleft \dots \triangleleft K_r = K$ (verifying $K_j \trianglelefteq K$, $H$-invariance, and trivial $H$-action on $K_j / K_{j-1} \cong C_p$), generates the recursive palindromic minimal strategy $S_r$ (or explicit $k_i = g_{i-1}^{-1} g_i$ when $\bar{H} = 1$), checks length $|K| - 1$ and palindromicity, certifies exact surjectivity via Lemma 2's backward winning-set recurrence $F_0^{\mathrm{exact}} = K$ (and stronger $F_0 = K$), and exhaustively simulates all $|H|^{|S|}$ adversaries on small cases. Covers $C_1 \wr C_1$, $C_1 \wr C_2$, $C_2 \wr_\emptyset C_2$, $S_3 \wr_{\{0\}} C_2$, $S_3 \wr C_1$, $C_2 \wr_{\mathrm{triv}} S_3$, $S_3 \wr_{\mathrm{triv}} C_2$, $C_2 \wr_{\mathrm{sign}} S_3$, $C_2 \wr C_2$, $C_2 \wr C_4$, $C_3 \wr C_3$, $Q_8 \wr C_2$, $D_8 \wr C_2$, $C_2 \wr_{1+2} C_2$, $C_2 \wr_{1+2+2} C_2$, and $C_3 \wr_{1+3} C_3$.
2. **Necessity and Lemma 3 verification:** Exhaustively computes ALL backward-reachable winning sets $F_i$ on $C_3 \wr C_2$ (`4` sets, $\max |F| = 3 < 8$), $C_2 \wr C_3$ (`2` sets, $\max |F| = 2 < 7$), $C_6 \wr C_2$ (`256` sets, $\max |F| = 12 < 35$), and $S_3 \wr C_2$ (`704` sets, $\max |F| = 12 < 35$), confirming every reachable $F_i$ lies inside $\Phi(P)$ for some $q$-subgroup $P \le G$; and directly tests Lemma 3's exact $R$, $c$, $P' = \langle R, c \rangle$ construction across all $12^3 = 1,728$ moves on $A_4 \wr C_3$ (a non-abelian group with no $3'$-quotient) and all $10^2 = 100$ moves on $D_{10} \wr C_2$.
3. **Explicit counterexample to `ex:TwoSymmetricGroups`:** Evaluates Kagey's length-35 sequence $B \circledast A$ for $S_3 \wr C_2$ (`spinning_switches.tex` lines 1137–1152) on a concrete deterministic adversary sequence and verifies it visits strictly fewer than $36$ elements of $S_3^2$.

Running `.venv/bin/python -B -W error -u targets/kagey-2210.09408-minimal-strategy/verify.py` exits with code `0`.

---

## 5. Scope and Primary-Source Disclosure

- **Scope:** Theorem 1 completely settles Kagey's Section 6.5 minimal surjective strategy conjecture (`spinning_switches.tex`, lines 1429–1432) and also resolves Kagey's palindromic surjective strategy conjecture (`spinning_switches.tex`, lines 1251–1254) for every nontrivial effective action $\bar{H} \neq 1$ and every $p$-group $G$ (with minimal length $|K| - 1$). The separate question of whether every non-$p$-group $G$ admits a palindromic (or minimal palindromic) surjective strategy for the trivial wreath product $G \wr \mathbf{1}$ is not claimed here.
- **Primary-source disclosure:** All definitions, theorem references, and verbatim quotations were verified directly against `arXiv:2210.09408v1` (`spinning_switches.tex`, lines 380–394, 501–518, 594–598, 987–1000, 1060–1152, 1251–1257, 1429–1432); the paywalled *Journal of Combinatorial Theory, Series A* (`doi:10.1016/j.jcta.2023.105795`) PDF was not separately opened.
