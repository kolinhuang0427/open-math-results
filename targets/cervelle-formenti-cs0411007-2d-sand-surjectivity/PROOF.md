# Disproof: Neither $\mathfrak{F}$-Surjectivity nor $\mathfrak{C}$-Surjectivity Implies $\mathfrak{P}$-Surjectivity for Sand Automata in Dimension $d \ge 2$

## 1. Exact Problem Statement and Definitions

From Julien Cervelle, Enrico Formenti, and Benoît Masson, *"Basic properties for sand automata"*, `arXiv:cs/0411007v1` (Nov 4, 2004; *MFCS 2005*, *LNCS* **3618**, `doi:10.1007/11549345_18`), `si.tex`:

- **Configurations (`si.tex` L173–181):** $\widetilde{\mathbb{Z}} = \mathbb{Z} \cup \{-\infty, +\infty\}$, $\mathfrak{C} = \widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$.
- **Finite configurations (`si.tex` L183–186):** $\mathfrak{F} = \{c \in \mathfrak{C} : \exists k \in \mathbb{N},\; \forall i \in \mathbb{Z}^d,\; |i|_\infty \ge k \implies c_i = 0\}$. (Note: finitely many sites with $|i|_\infty < k$ may take values $\pm\infty$.)
- **Periodic configurations (`si.tex` L186–189, L745):**
  - *1-periodic* ($\mathfrak{P}_1$): $\exists p \in \mathbb{Z}^d \setminus \{0\}$ such that $\forall i \in \mathbb{Z}^d, \forall t \in \mathbb{Z}$, $c_i = c_{i + tp}$.
  - *Totally periodic* ($\mathfrak{P}_{\mathrm{tot}}$): $\exists p_1, \dots, p_d \in \mathbb{Z}_{>0}$ such that $\forall i \in \mathbb{Z}^d, \forall k \in \{1, \dots, d\}$, $c_i = c_{i + p_k e_k}$.
  - Notice $\mathfrak{P}_{\mathrm{tot}} \subseteq \mathfrak{P}_1$. Our counterexample produces $y^* \in \mathfrak{P}_{\mathrm{tot}}$ with $f^{-1}(y^*) \cap \mathfrak{P}_1 = \emptyset$, refuting **both** definitions simultaneously.
- **Sand automaton (`si.tex` L206–230, L275–285):** For radius $r \in \mathbb{N}_{>0}$, define the measuring device $\beta_r^m : \widetilde{\mathbb{Z}} \to \widetilde{[\![-r, r]\!]} = [\![-r, r]\!] \cup \{-\infty, +\infty\}$ by
  $$\beta_r^m(n) = \begin{cases} +\infty & \text{if } n > m + r, \\ -\infty & \text{if } n < m - r, \\ n - m & \text{otherwise,} \end{cases}$$
  for $m \in \mathbb{Z}$, and $d_r^i(c) = (\beta_r^{c_i}(c_{i+u}))_{u \in [\![-r,r]\!]^d \setminus \{0\}}$ when $c_i \in \mathbb{Z}$ (and with reference height $m = 0$ when $c_i = \pm\infty$). A sand automaton $\mathcal{A} = \langle r, \lambda \rangle$ has a local rule $\lambda : \widetilde{[\![-r, r]\!]}^{(2r+1)^d - 1} \to [\![-r, r]\!]$ and global map
  $$f_{\mathcal{A}}(c)_i = \begin{cases} c_i & \text{if } c_i = \pm\infty, \\ c_i + \lambda(d_r^i(c)) & \text{if } c_i \in \mathbb{Z}. \end{cases}$$
- **$\mathfrak{U}$-surjectivity (`si.tex` L318–320):** $f_{\mathcal{A}}$ is $\mathfrak{U}$-surjective if its restriction to $\mathfrak{U}$ is surjective onto $\mathfrak{U}$ (in particular, we verify both $f_{\mathcal{A}}(\mathfrak{F}) \subseteq \mathfrak{F}$ and $\mathfrak{F} \subseteq f_{\mathcal{A}}(\mathfrak{F})$).

**Open Questions (`si.tex` L691–692, L704–706):**
1. *(Proposition `\ref{prop:surj_surjp}` for $d \ge 2$):* Does $\mathfrak{C}$-surjectivity imply $\mathfrak{P}$-surjectivity in dimension $d \ge 2$?
2. *(Corollary `\ref{cor:surjf-surjp}` for $d \ge 2$):* Does $\mathfrak{F}$-surjectivity imply $\mathfrak{P}$-surjectivity in dimension $d \ge 2$?

Since $\mathfrak{F}$-surjectivity implies $\mathfrak{C}$-surjectivity in every dimension $d \ge 1$ (`prop:surjf_surj`, `si.tex` L610–643, by compactness of $\bigcup_{|i| \le r} \mathfrak{E}_{c_0+i}$), a single $\mathfrak{F}$-surjective sand automaton in dimension $d$ that fails to be $\mathfrak{P}$-surjective refutes **both** questions simultaneously.

---

## 2. Main Theorem

**Theorem.** *For every dimension $d \ge 2$, there exists a sand automaton $\mathcal{A}_d = \langle r, \lambda_d \rangle$ on $\widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$ such that:*
1. *$f_{\mathcal{A}_d}(\mathfrak{F}) = \mathfrak{F}$ (so $\mathcal{A}_d$ is $\mathfrak{F}$-surjective, and hence also $\mathfrak{C}$-surjective).*
2. *There exists a totally periodic configuration $y^* \in \mathfrak{P}_{\mathrm{tot}}$ (of period $(2, 2, 1, \dots, 1)$) with finite non-negative entries such that $f_{\mathcal{A}_d}^{-1}(y^*) \cap \mathfrak{P}_1 = \emptyset$ (so $\mathcal{A}_d$ is neither $\mathfrak{P}_1$-surjective nor $\mathfrak{P}_{\mathrm{tot}}$-surjective).*
3. *Moreover, $\lambda_d \le 0$ everywhere and $f_{\mathcal{A}_d}$ maps $\mathbb{Z}^{\mathbb{Z}^d}$ surjectively onto $\mathbb{Z}^{\mathbb{Z}^d}$ and $(\mathbb{N} \cup \{+\infty\})^{\mathbb{Z}^d}$ surjectively onto $(\mathbb{N} \cup \{+\infty\})^{\mathbb{Z}^d}$ (and likewise for their intersections with $\mathfrak{F}$), so the counterexample persists under non-negative or finite-height restrictions.* *(Check closure on $(\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}$: when $x \ge 0$, $x_{v-e_1} \neq -\infty$, so Role 1/2/kill ($\lambda_d = -1$) requires $x_v \ge x_{v-e_1} + B \ge B \ge 1$ giving $x_v - 1 \ge 0$, and Role 3 ($\lambda_d = -w$) requires $x_a \ge 0$ so $x_v = x_a + \Delta_d + w \ge \Delta_d + w$ giving $x_v - w \ge \Delta_d \ge 0$. Surjectivity onto $\mathbb{Z}^{\mathbb{Z}^d}$ and $(\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}$ follows from `prop:surjf_surj` compactness plus infiniteness-conservation and $\lambda_d \le 0$, which gives $x^*_v = y_v - \lambda_d \ge y_v$.)*

---

## 3. External Dependency and 1-Periodic $\Rightarrow$ Doubly-Periodic Lemma

**External classic theorem (only external dependency):** Let $T = \{1, \dots, K\}$ be a finite Wang tile set with horizontal and vertical matching relations $H, V \subseteq T \times T$ that is *aperiodic*, meaning:
- the set $X_T = \{t : \mathbb{Z}^2 \to T \mid \forall (i,j) \in \mathbb{Z}^2,\; (t(i,j), t(i+1,j)) \in H \text{ and } (t(i,j), t(i,j+1)) \in V\}$ is nonempty; and
- $X_T$ contains no doubly periodic configuration (no $t \in X_T$ with two linearly independent period vectors in $\mathbb{Z}^2$).

Explicit examples include **Raphael M. Robinson (1971)**, *"Undecidability and nonperiodicity for tilings of the plane"*, *Inventiones Mathematicae* **12**(3):177–209, `doi:10.1007/BF01418780` (56 square tiles), and **Jarkko Kari (1996)**, *"A small aperiodic set of Wang tiles"*, *Discrete Mathematics* **160**:259–264, `doi:10.1016/0012-365X(95)00120-L` (14 Wang tiles).

**Lemma 1 (Strong aperiodicity from aperiodicity).** *For any finite Wang tile set $T$ and relations $H, V \subseteq T^2$, if $X_T$ contains a 1-periodic tiling $t$ (with some nonzero period $p = (p_1, p_2) \in \mathbb{Z}^2 \setminus \{0\}$), then $X_T$ contains a doubly periodic tiling.*

*Proof.* Write $p = g p'$ with $g = \gcd(|p_1|, |p_2|) \ge 1$ and $p' \in \mathbb{Z}^2$ primitive. By Bézout's identity, choose $q \in \mathbb{Z}^2$ such that $\det(p', q) = 1$, so every $v \in \mathbb{Z}^2$ has a unique representation $v = c p' + d q$ with $c, d \in \mathbb{Z}$. For each $d \in \mathbb{Z}$, define $f_d : \mathbb{Z}/g\mathbb{Z} \to T$ by $f_d(c \bmod g) = t(c p' + d q)$; this is well-defined because $t(v + g p') = t(v)$.

Write the unit vectors as $e_1 = \alpha_1 p' + \beta_1 q$ and $e_2 = \alpha_2 p' + \beta_2 q$ ($\alpha_i, \beta_i \in \mathbb{Z}$), and set $M = \max(1, |\beta_1|, |\beta_2|)$. Since $(T^{\mathbb{Z}/g\mathbb{Z}})^M$ is finite, considering the blocks $F_k = (f_{kM}, f_{kM+1}, \dots, f_{kM+M-1})$ for $k \in \mathbb{N}$ gives integers $0 \le k_1 < k_2$ with $F_{k_1} = F_{k_2}$. Put $d_1 = k_1 M$, $d_2 = k_2 M$, and $D = d_2 - d_1 \ge M$. Define $t' : \mathbb{Z}^2 \to T$ by
$$t'(c p' + d q) = t\big(c p' + (d_1 + ((d - d_1) \bmod D)) q\big),$$
where $a \bmod D$ denotes the unique residue in $\{0, \dots, D - 1\}$. Clearly $t'$ is invariant under the two linearly independent vectors $g p' = p$ and $D q$ (since $\det(g p', D q) = g D > 0$).

To check that $t' \in X_T$, let $v = c p' + d q$ and $i \in \{1, 2\}$, and write $r = (d - d_1) \bmod D \in \{0, \dots, D - 1\}$.
- If $0 \le r + \beta_i < D$: let $v_0 = c p' + (d_1 + r) q$. Then $t'(v) = t(v_0)$ and $t'(v + e_i) = t(v_0 + e_i)$.
- If $r + \beta_i \ge D$: set $s = r + \beta_i - D \in \{0, \dots, \beta_i - 1\} \subseteq \{0, \dots, M - 1\}$ and $v_0 = c p' + (d_1 + r) q$. Then $t'(v) = t(v_0)$ and, using $f_{d_1 + s} = f_{d_2 + s}$,
  $$t'(v + e_i) = f_{d_1 + s}((c + \alpha_i) \bmod g) = f_{d_2 + s}((c + \alpha_i) \bmod g) = t(v_0 + e_i).$$
- If $r + \beta_i < 0$: then $0 \le r < -\beta_i \le M$, so $f_{d_1 + r} = f_{d_2 + r}$. Let $v_1 = c p' + (d_2 + r) q$. Then $t'(v) = f_{d_1 + r}(c \bmod g) = f_{d_2 + r}(c \bmod g) = t(v_1)$, and since $D \ge M \ge -\beta_i$, we have $0 \le r + D + \beta_i < D$, so $((d + \beta_i) - d_1) \bmod D = r + D + \beta_i$. Because $D = d_2 - d_1$, we have $d_1 + r + D + \beta_i = d_2 + r + \beta_i$, giving $t'(v + e_i) = t((c + \alpha_i) p' + (d_2 + r + \beta_i) q) = t(v_1 + e_i)$.

In every case $(t'(v), t'(v + e_i))$ equals $(t(w), t(w + e_i))$ for some $w \in \mathbb{Z}^2$, hence lies in $H$ (for $i = 1$) or $V$ (for $i = 2$). $\square$

*(Remark: Thus $X_T$ contains **no** 1-periodic tiling at all.)*

---

## 4. Construction of $\mathcal{A}_2$ ($d = 2$)

Fix an aperiodic Wang tile set $T = \{1, \dots, K\}$ with matching relations $H, V \subseteq T^2$ and pick one valid infinite tiling $T^* \in X_T$. Choose the integer parameters:
$$B = 10K, \quad \Delta_b = 3B = 30K, \quad \Delta_c = 10B = 100K, \quad \Delta_d = 11B = 110K, \quad \mathrm{HI} = 5B = 50K, \quad r = 20B = 200K.$$
(Notice $K \ge 1$, so $r = 200K \ge 200 > 3$, and $B + K = 11K < 30K = \Delta_b < 50K = \mathrm{HI} < 100K = \Delta_c < 110K = \Delta_d < 200K = r$.)

For a configuration $x \in \widetilde{\mathbb{Z}}^{\mathbb{Z}^2}$ and a finite site $v \in \mathbb{Z}^2$, write $\delta_v(u) := \beta_r^{x_v}(x_{v+u}) \in \widetilde{[\![-r, r]\!]}$ for each $u \in [\![-r, r]\!]^2 \setminus \{0\}$. Notice that whenever $\delta_v(u_1), \delta_v(u_2) \in [\![-r, r]\!]$ (i.e. both are finite, not $\pm\infty$), we have the exact integer identity
$$\delta_v(u_1) - \delta_v(u_2) = (x_{v+u_1} - x_v) - (x_{v+u_2} - x_v) = x_{v+u_1} - x_{v+u_2},$$
and similarly $\delta_v(u) \in [\![-r, r]\!]$ gives $x_{v+u} - x_v = \delta_v(u)$ exactly. Every condition below reads only offsets $u$ with $|u|_\infty \le 3 < r$ and returns a value in $\{-K, \dots, -1, 0\} \subseteq [\![-r, r]\!]$.

Define $\lambda_2(d_r^v(x))$ by the following three **pairwise disjoint** cases on $\delta_v(-e_1)$:

- **Role 1 (global steep-step shift):** If $\delta_v(-e_1) = -\infty$ or $\delta_v(-e_1) \le -(\mathrm{HI} + 1)$ (equivalently, $x_{v-e_1} = -\infty$ or $x_v - x_{v-e_1} \ge \mathrm{HI} + 1$), then
  $$\lambda_2(d_r^v(x)) = -1.$$

- **Role 2 ($b$-cell Hilbert-hotel shift):** If $\delta_v(-e_1) \in [-\mathrm{HI}, -(\Delta_b + 1)]$ (equivalently, $x_v - x_{v-e_1} \in [\Delta_b + 1, \mathrm{HI}]$), check whether $\delta_v(-e_1 + e_2)$ and $\delta_v(e_2)$ are finite (in $[\![-r, r]\!]$) and satisfy (writing $a = v - e_1$, $c = v - e_1 + e_2$, $d = v + e_2$):
  $$x_c - x_a = \Delta_c \qquad \text{and} \qquad x_d - x_a \in [\Delta_d + 1, \Delta_d + K].$$
  If so, return $\lambda_2(d_r^v(x)) = -1$; otherwise return $0$.

- **Role 3 ($d$-cell tile/kill mode):** If $\delta_v(-e_1) \in [-(B + K), -B]$ (equivalently, $x_v - x_{v-e_1} \in [B, B + K]$), check whether $\delta_v(-e_1 - e_2)$ and $\delta_v(-e_2)$ are finite and satisfy (writing $a = v - e_1 - e_2$, $b = v - e_2$, $c = v - e_1$):
  $$x_b - x_a = \Delta_b \qquad \text{and} \qquad x_c - x_a = \Delta_c.$$
  If not, return $0$. Otherwise let $w := -\delta_v(-e_1 - e_2) - \Delta_d = (x_v - x_a) - \Delta_d$ (note: since $x_v - x_c = (x_v - x_a) - \Delta_c \in [B, B + K]$ and $\Delta_d - \Delta_c = B$, we have $w \in [0, K]$ automatically, and $|x_a - x_v| = \Delta_d + w \le 110K + K = 111K < r$, $|x_b - x_v| = 80K + w \le 81K < r$, $|x_c - x_v| = 10K + w \le 11K < r$!).
  - If $w = 0$: return $\lambda_2(d_r^v(x)) = -1$ *(kill rule)*.
  - If $w \in \{1, \dots, K\}$: for each neighbor offset $u \in \{-2e_1, +2e_1, -2e_2, +2e_2\}$, say that the translated macro-cell $(a+u, b+u, c+u, v+u)$ is an *active tile neighbor* if all four differences $\delta_v(-e_1 - e_2 + u)$, $\delta_v(-e_2 + u)$, $\delta_v(-e_1 + u)$, $\delta_v(u)$ are finite (in $[\![-r, r]\!]$) and satisfy
    $$x_{a+u} = x_a, \quad x_{b+u} - x_{a+u} = \Delta_b, \quad x_{c+u} - x_{a+u} = \Delta_c, \quad x_{v+u} - x_{a+u} \in [\Delta_d + 1, \Delta_d + K].$$
    *(Note: when $x_{a+u} = x_a$, we have $|x_{a+u} - x_v| = \Delta_d + w \le 111K < r$, $|x_{b+u} - x_v| \le 81K < r$, $|x_{c+u} - x_v| \le 11K < r$, and $|x_{v+u} - x_v| \le K < r$, so all four differences are guaranteed to lie in $[\![-r, r]\!]$ without clipping!)*
    For each active tile neighbor $u$, let $t_u := (x_{v+u} - x_{a+u}) - \Delta_d \in \{1, \dots, K\}$, and check:
    - $u = -2e_1 \implies (t_u, w) \in H$;
    - $u = +2e_1 \implies (w, t_u) \in H$;
    - $u = -2e_2 \implies (t_u, w) \in V$;
    - $u = +2e_2 \implies (w, t_u) \in V$.
    If all active tile neighbors pass (in particular, if none are active), return $\lambda_2(d_r^v(x)) = -w \in [-K, -1]$; otherwise return $0$.

- **Default:** For all other values of $\delta_v(-e_1)$, return $\lambda_2(d_r^v(x)) = 0$.

Check the interval disjointness: since $B + K = 11K < 30K + 1 = \Delta_b + 1 \le 50K = \mathrm{HI} < 50K + 1 = \mathrm{HI} + 1$, the three intervals $[-(B+K), -B]$, $[-\mathrm{HI}, -(\Delta_b + 1)]$, and $\{-\infty\} \cup [-r, -(\mathrm{HI} + 1)]$ are strictly pairwise disjoint. Moreover, $\lambda_2(0, \dots, 0) = 0$ (since $\delta_v(-e_1) = 0$), and $\lambda_2$ depends only on $d_r^v(x)$, taking values in $[-K, 0] \subseteq [-r, r]$. Hence $\mathcal{A}_2 = \langle r, \lambda_2 \rangle$ is a valid sand automaton satisfying $f_{\mathcal{A}_2}(\mathfrak{F}) \subseteq \mathfrak{F}$.

---

## 5. Proof of $\mathfrak{F}$-Surjectivity (and $\mathfrak{C}$-Surjectivity) for $d = 2$

Let $y \in \mathfrak{F}$ be arbitrary. Choose $N \in \mathbb{N}$ such that $y_{i, j} = 0$ whenever $|i| > N$ or $|j| > N$. (If $y \equiv 0$, take $x \equiv 0$; clearly $f(0) = 0$.)

We construct $x \in \mathfrak{F}$ column by column for $i = -N, -N + 1, \dots, N + 2$, fixing $x_{i, j} = 0$ for all $i \le -N - 1$, and we verify below that $x_{i, j} = 0$ outside $[-N, N + 1] \times [-N, N + 1]$.

To specify the exact preimage rule, define $T_{\mathrm{par}}(i, j) := T^*(\lfloor i/2 \rfloor, \lfloor j/2 \rfloor) \in \{1, \dots, K\}$ for all $(i, j) \in \mathbb{Z}^2$. Notice that for any $u \in \{\pm 2e_1, \pm 2e_2\}$, $T_{\mathrm{par}}(v + u)$ shifts the corresponding coordinate of $T^*$ by $\pm 1$, so $(T_{\mathrm{par}}(v - 2e_1), T_{\mathrm{par}}(v)) \in H$, $(T_{\mathrm{par}}(v), T_{\mathrm{par}}(v + 2e_1)) \in H$, $(T_{\mathrm{par}}(v - 2e_2), T_{\mathrm{par}}(v)) \in V$, and $(T_{\mathrm{par}}(v), T_{\mathrm{par}}(v + 2e_2)) \in V$ hold for **every** $v \in \mathbb{Z}^2$ regardless of the parity of $v$.

Fix a column $i \in \{-N, \dots, N + 2\}$, assuming all values $x_{i', j}$ for $i' < i$ have already been permanently fixed:

- **Pass 1 (initial assignment for all $j \in \mathbb{Z}$):**
  - If $y_{i, j} = \pm\infty$, set $x_{i, j} := y_{i, j}$.
  - Otherwise ($y_{i, j} \in \mathbb{Z}$): if $x_{i-1, j} = -\infty$ or ($x_{i-1, j} \in \mathbb{Z}$ and $y_{i, j} - x_{i-1, j} \ge \mathrm{HI} + 1$), set $x_{i, j} := y_{i, j} + 1$; otherwise set $x_{i, j} := y_{i, j}$.

- **Pass 2 (macro-cell overrides in column $i$):** For every $j \in \mathbb{Z}$ such that $a := x_{i-1, j}$ and $c := x_{i-1, j+1}$ are both finite integers with $c - a = \Delta_c$, and both $y_{i, j}$ and $y_{i, j+1}$ are finite integers, write $u' := y_{i, j} - a - \Delta_b$ and $w' := y_{i, j+1} - a - \Delta_d$:
  - **Case A ($u' = 0$ and $w' = 0$):** set $x_{i, j} := a + \Delta_b$ and $x_{i, j+1} := a + \Delta_d + T_{\mathrm{par}}(i, j + 1)$.
  - **Case B ($0 \le u' \le \mathrm{HI} - \Delta_b - 1$ and $1 \le w' \le K$):** set $x_{i, j} := a + \Delta_b + u' + 1$ and $x_{i, j+1} := y_{i, j+1}$.
  - **Case C ($u' = \mathrm{HI} - \Delta_b$ and $1 \le w' \le K$):** set $x_{i, j} := a + \mathrm{HI} + 1$ and $x_{i, j+1} := y_{i, j+1}$.
  - Otherwise, leave Pass 1 values unchanged.

**Claim 1 (Well-definedness and finiteness: no Pass 2 conflict, and $x \in \mathfrak{F}$).**
1. *No two Pass 2 overrides write to the same cell:* Suppose $j_1$ triggers Pass 2 at $(i, j_1)$ and $(i, j_1 + 1)$, and $j_2 = j_1 + 1$ also triggers Pass 2 at $(i, j_1 + 1)$ and $(i, j_1 + 2)$. Then $a_2 = x_{i-1, j_1+1} = c_1$. In $j_1$, $w'_1 \in [0, K]$, so $y_{i, j_1+1} - c_1 = (a_1 + \Delta_d + w'_1) - (a_1 + \Delta_c) = B + w'_1 \in [B, B + K]$. In $j_2$, $u'_2 \in [0, \mathrm{HI} - \Delta_b]$, so $y_{i, j_1+1} - a_2 \in [\Delta_b, \mathrm{HI}]$. Since $[B, B + K] = [10K, 11K]$ and $[\Delta_b, \mathrm{HI}] = [30K, 50K]$ are disjoint, this is impossible. Thus Pass 2 modifies each cell $(i, j)$ at most once.
2. *Compact support ($x \in \mathfrak{F}$):*
   - For $i \le -N - 1$: $y_{i, j} = 0$ and $x_{i-1, j} = 0$, so Pass 1 sets $x_{i, j} = 0$ and Pass 2 never triggers ($c - a = 0 \neq \Delta_c$).
   - For $j \le -N - 1$ or $j \ge N + 2$: at any $(i, j)$, if $y_{i, j} = 0$ and $x_{i-1, j} = 0$ then Pass 1 gives $0$. For $j \le -N - 2$, $y_{i-1, j} = y_{i-1, j+1} = 0$, so by induction $a = c = 0$ and $c - a = 0 \neq \Delta_c$. At $j = N + 1$ in column $i - 1$, $y_{i-1, N+1} = 0$; in Cases B/C we get $x_{i-1, N+1} = 0$, and in Case A we get $w' = 0 \implies a' = -\Delta_d$, $c' = -B$, and $x_{i-1, N+1} = T_{\mathrm{par}}(i - 1, N + 1) \in [1, K]$. Hence in column $i$ at $j = N + 1$, $x_{i-1, N+1} \in [0, K]$ and (by induction) $x_{i-1, N+2} = 0$, so $c - a \in [-K, 0] \neq \Delta_c$ and Pass 2 never triggers at $j \ge N + 1$. Moreover, in Pass 1 at $j = N + 1$, $y_{i, N+1} = 0$ and $x_{i-1, N+1} \ge 0$, so $0 - x_{i-1, N+1} \le 0 < \mathrm{HI} + 1$, giving Pass 1 value $0$. (At $j = N + 1$, Pass 2 at $j_0 = N$ may set $x_{i, N+1} \in [1, K]$ in Case A, which is still inside $j \le N + 1$.) Therefore $x_{i, j} = 0$ for all $j \ge N + 2$.
   - At $j_0 = -N - 1$: $a = x_{i-1, -N-1} = 0$ and $y_{i, -N-1} = 0$, so $u' = -\Delta_b < 0$, which fails $u' \ge 0$ in Cases A–C. Thus Pass 2 never triggers at $j_0 = -N - 1$ either, and $x_{i, j} = 0$ for all $j \le -N - 1$.
   - For $i \ge N + 2$: at $i = N + 1$, $y_{N+1, j} = 0$ for all $j$. Pass 1 sets $x_{N+1, j} \in \{0, 1\}$. Could Pass 2 trigger in column $N + 1$? Only if $a = x_{N, j}, c = x_{N, j+1}$ satisfy $c - a = \Delta_c$ and $y_{N+1, j} = 0$ satisfies $u' = -a - \Delta_b \in [0, \mathrm{HI} - \Delta_b]$ (so $a \in [-\mathrm{HI}, -\Delta_b]$) and $w' = -a - \Delta_d \in [0, K]$ (so $a \in [-\Delta_d - K, -\Delta_d]$). Since $[-\mathrm{HI}, -\Delta_b] = [-50K, -30K]$ and $[-\Delta_d - K, -\Delta_d] = [-111K, -110K]$ are **disjoint**, Pass 2 **never** triggers in column $N + 1$ (nor in any column $i \ge N + 1$)!
   - Hence $x_{N+1, j} \in \{0, 1\}$ for all $j \in \mathbb{Z}$. In column $N + 2$, $y_{N+2, j} = 0$ and $x_{N+1, j} \in \{0, 1\}$, so $0 - x_{N+1, j} \in \{-1, 0\} < \mathrm{HI} + 1$ (Pass 1 gives $0$) and $c - a \in \{-1, 0, 1\} \neq \Delta_c$ (Pass 2 never triggers). Thus $x_{i, j} = 0$ for all $i \ge N + 2$!
   - Therefore $x \in \mathfrak{F}$ (supported inside $[-N, N + 1] \times [-N, N + 1]$)!
3. *Non-negativity:* Since $x_{i, j} \ge y_{i, j}$ at every cell (Pass 1 adds $0$ or $1$; Pass 2 sets $x_{i, j} = y_{i, j} + \text{offset}$ with offset $T_{\mathrm{par}} \in [1, K]$ in Case A, $1$ in Case B, $1$ in Case C, and $0$ on $x_{i, j+1}$ in Cases B/C), whenever $y \in (\mathbb{N} \cup \{+\infty\})^{\mathbb{Z}^2}$ we automatically have $x \in (\mathbb{N} \cup \{+\infty\})^{\mathbb{Z}^2}$! And whenever $y \in \mathbb{Z}^{\mathbb{Z}^2}$, we have $x \in \mathbb{Z}^{\mathbb{Z}^2}$!

*(Note: Notice our Pass 2 Case A/B/C never fires in column $i \ge N+1$ and our $x$ agrees with extending the sweep to all $i \in \mathbb{Z}$!)*

**Claim 2 ($f_{\mathcal{A}_2}(x) = y$ at every site $v = (i, j) \in \mathbb{Z}^2$).**
Let $v = (i, j)$. If $y_v = \pm\infty$, then $x_v = \pm\infty$ and $f_{\mathcal{A}_2}(x)_v = x_v = y_v$. Assume $y_v \in \mathbb{Z}$, so $x_v \in \mathbb{Z}$. Let $x_L = x_{i-1, j}$. We check the four possibilities for how $x_v$ was assigned in column $i$:

1. **$v = (i, j_0)$ was set by Pass 2 at $j_0$ in Case A** ($a = x_{i-1, j_0}$, $c = x_{i-1, j_0+1} = a + \Delta_c$, $y_v = a + \Delta_b$, $x_v = a + \Delta_b$):
   Then $x_v - x_L = x_v - a = \Delta_b$. Since $\Delta_b \notin [B, B + K] \cup [\Delta_b + 1, \mathrm{HI}] \cup [\mathrm{HI} + 1, \infty)$, none of Roles 1–3 fire, so $\lambda_2 = 0$ and $f(x)_v = x_v = y_v$.

2. **$v = (i, j_0 + 1)$ was set by Pass 2 at $j_0$ in Case A** ($y_v = a + \Delta_d$, $x_v = a + \Delta_d + t$ with $t = T_{\mathrm{par}}(v) \in \{1, \dots, K\}$, $x_{i, j_0} = a + \Delta_b$, $x_L = c = a + \Delta_c$):
   Then $x_v - x_L = B + t \in [B + 1, B + K]$, so Role 3 fires with $w = t \in \{1, \dots, K\}$ (since $x_b - x_a = \Delta_b$, $x_c - x_a = \Delta_c$).
   Consider any neighbor offset $u = (2\sigma_1, 2\sigma_2) \in \{\pm 2e_1, \pm 2e_2\}$ whose macro-cell $(a+u, b+u, c+u, v+u)$ is an *active tile neighbor* in $x$. Then $x_{a+u} = a$, $x_{b+u} = a + \Delta_b$, $x_{c+u} = a + \Delta_c$, and $x_{v+u} = a + \Delta_d + t_u$ with $t_u \in \{1, \dots, K\}$.
   We claim that $v + u = (i + 2\sigma_1, j_0 + 1 + 2\sigma_2)$ **must** have been set by Pass 2 in **Case A** in column $i + 2\sigma_1$ (at row $j_0 + 2\sigma_2$)!
   Indeed, check how $x_{v+u}$ and $x_{b+u}$ were set in column $i + 2\sigma_1$:
   - First, by Claim 1(1), $(b+u, v+u)$ cannot overlap any Pass 2 override at $j_0 + 2\sigma_2 \pm 1$: in `x`-differences, any Pass 2 override at $j_0 + 2\sigma_2 + 1$ puts $x_{v+u} - x_{c+u} \in [\Delta_b, \mathrm{HI} + 1] = [30K, 50K + 1]$ (including Case C's $\mathrm{HI} + 1$), strictly disjoint from $x_{v+u} - x_{c+u} = B + t_u \in [B + 1, B + K] = [10K + 1, 11K]$; and any Pass 2 override at $j_0 + 2\sigma_2 - 1$ puts $x_{b+u} - x_{a+u} \in [B + 1, B + K]$ (Cases A–C), strictly disjoint from $x_{b+u} - x_{a+u} = \Delta_b = 30K$.
   - At $b + u$: $x_{b+u} - x_{a+u} = \Delta_b \le \mathrm{HI}$, so Pass 1 did not add $+1$, and Pass 2 Cases B/C would give $x_{b+u} - x_{a+u} \ge \Delta_b + 1$. Hence $y_{b+u} = x_{b+u} = a + \Delta_b$ (so $u'_u = 0$).
   - At $v + u$: $x_{v+u} - x_{c+u} = B + t_u \le B + K \le \mathrm{HI}$, so Pass 1 did not add $+1$. If $v + u$ had NOT been set by Pass 2 Case A, then $y_{v+u} = x_{v+u} = a + \Delta_d + t_u$ (so $w'_u = t_u \in \{1, \dots, K\}$), in which case Pass 2 **Case B** (with $u'_u = 0$, $w'_u = t_u \in \{1, \dots, K\}$) **would** have triggered at $(i + 2\sigma_1, j_0 + 2\sigma_2)$ and set $x_{b+u} = a + \Delta_b + 1$, contradicting $x_{b+u} = a + \Delta_b$!
   Therefore $v + u$ was set by Pass 2 Case A, so $t_u = T_{\mathrm{par}}(v + u)$. Since $T_{\mathrm{par}}$ comes from a valid tiling $T^* \in X_T$, all four Wang matching conditions hold automatically! Hence $\lambda_2 = -t$, and $f(x)_v = (a + \Delta_d + t) - t = a + \Delta_d = y_v$.

3. **$v = (i, j_0)$ or $(i, j_0 + 1)$ was set by Pass 2 at $j_0$ in Case B or Case C:**
   - If $v = (i, j_0)$: in Case B, $x_v - a = \Delta_b + u' + 1 \in [\Delta_b + 1, \mathrm{HI}]$, $c - a = \Delta_c$, $x_{i, j_0+1} - a = y_{i, j_0+1} - a = \Delta_d + w' \in [\Delta_d + 1, \Delta_d + K]$, so Role 2 fires ($\lambda_2 = -1$) and $f(x)_v = (y_v + 1) - 1 = y_v$. In Case C, $x_v - a = \mathrm{HI} + 1$, so Role 1 fires ($\lambda_2 = -1$) and $f(x)_v = (y_v + 1) - 1 = y_v$.
   - If $v = (i, j_0 + 1)$: $x_v = y_v$, $x_v - c = B + w' \in [B + 1, B + K]$, so Role 1 and Role 2 do not fire; in Role 3, $x_{i, j_0} - a \ge \Delta_b + 1 \neq \Delta_b$, so Role 3 returns $0$. Thus $f(x)_v = x_v = y_v$.

4. **$v = (i, j)$ was NOT modified by Pass 2 (kept its Pass 1 value):**
   - *Subcase 4a:* $x_L = -\infty$ or ($x_L \in \mathbb{Z}$ and $y_v - x_L \ge \mathrm{HI} + 1$). Pass 1 set $x_v = y_v + 1$. Then $x_v - x_L \ge \mathrm{HI} + 2 > \mathrm{HI} + 1$ (or $x_L = -\infty$), so Role 1 fires ($\lambda_2 = -1$) and $f(x)_v = (y_v + 1) - 1 = y_v$.
   - *Subcase 4b:* Otherwise, Pass 1 set $x_v = y_v$, and either $x_L = +\infty$ or $x_v - x_L \le \mathrm{HI}$. Thus Role 1 does not fire.
     - Could Role 2 fire at $v$? If so, $x_L = a \in \mathbb{Z}$, $x_v - a \in [\Delta_b + 1, \mathrm{HI}]$ (so $u' = y_v - a - \Delta_b \in [1, \mathrm{HI} - \Delta_b]$), $c = x_{i-1, j+1} = a + \Delta_c$, and $x_{i, j+1} - a \in [\Delta_d + 1, \Delta_d + K]$. In `x`-differences, $(i, j+1)$ could not have been modified by Pass 2 at $j + 1$ (which puts $x_{i, j+1} - c \in [\Delta_b, \mathrm{HI} + 1] = [30K, 50K + 1]$, strictly disjoint from $x_{i, j+1} - c \in [B + 1, B + K] = [10K + 1, 11K]$) nor at $j$ (since $v$ was not modified by Pass 2). Hence $(i, j+1)$ kept its Pass 1 value, and since $x_{i, j+1} - c \le B + K \le \mathrm{HI}$, Pass 1 did not add $+1$, so $y_{i, j+1} = x_{i, j+1}$ (hence $w' \in [1, K]$). Then $(u', w')$ fell in Case B or Case C of Pass 2 at $j_0 = j$, contradicting that $v$ was not modified by Pass 2!
     - Could Role 3 fire at $v$ (returning nonzero)? If so, $x_L = c \in \mathbb{Z}$, $x_v - c \in [B, B + K]$, $a = x_{i-1, j-1} = c - \Delta_c$, $x_{i, j-1} - a = \Delta_b$, and $w = x_v - a - \Delta_d \in [0, K]$ (hence $w' = w \in [0, K]$). In `x`-differences, $(i, j-1)$ could not have been modified by Pass 2 at $j - 2$ (which puts $x_{i, j-1} - a \in [B + 1, B + K] = [10K + 1, 11K]$, strictly disjoint from $x_{i, j-1} - a = \Delta_b = 30K$) nor at $j - 1$ (since $v$ was not modified by Pass 2). Hence $(i, j-1)$ kept its Pass 1 value, and since $x_{i, j-1} - a = \Delta_b \le \mathrm{HI}$, Pass 1 did not add $+1$, so $y_{i, j-1} = x_{i, j-1} = a + \Delta_b$ (hence $u' = 0$). Then $(u', w') = (0, w)$ with $w \in [0, K]$: if $w = 0$, that is **Case A** at $j_0 = j - 1$; if $w \in [1, K]$, that is **Case B** at $j_0 = j - 1$ — both contradicting that $v$ was not modified by Pass 2!
     - Therefore $\lambda_2(d_r^v(x)) = 0$ and $f(x)_v = x_v = y_v$.

This completes the proof that $f_{\mathcal{A}_2}(x) = y$ for every $y \in \mathfrak{F}$, so $f_{\mathcal{A}_2}(\mathfrak{F}) = \mathfrak{F}$. By Proposition `\ref{prop:surjf_surj}` (`si.tex` L610–643), $\mathcal{A}_2$ is also $\mathfrak{C}$-surjective. $\square$

*(Remark: Notice our proof does not need a doubly infinite sweep for $\mathfrak{C}$-surjectivity — Proposition `\ref{prop:surjf_surj}` deduces $\mathfrak{C}$-surjectivity directly from $\mathfrak{F}$-surjectivity by compactness.)*

---

## 6. Proof that $\mathcal{A}_2$ Is NOT $\mathfrak{P}$-Surjective ($d = 2$)

Define the $(2, 2)$-periodic configuration $y^* \in \mathfrak{P}_{\mathrm{tot}} \subseteq \mathfrak{P}_1$ with entries in $\{0, \Delta_b, \Delta_c, \Delta_d\} \subset \mathbb{N}$ by
$$y^*_{2i, 2j} = 0, \qquad y^*_{2i+1, 2j} = \Delta_b, \qquad y^*_{2i, 2j+1} = \Delta_c, \qquad y^*_{2i+1, 2j+1} = \Delta_d \qquad \forall (i, j) \in \mathbb{Z}^2.$$

Suppose $x \in \mathfrak{C} = \widetilde{\mathbb{Z}}^{\mathbb{Z}^2}$ satisfies $f_{\mathcal{A}_2}(x) = y^*$.

1. **Bounded finite heights:** Since $f_{\mathcal{A}_2}$ is infiniteness-conserving and $\lambda_2 \in [-K, 0]$ everywhere, every $x_v$ is a finite integer satisfying
   $$y^*_v \le x_v \le y^*_v + K.$$
2. **Role 1 never fires:** For every $v \in \mathbb{Z}^2$, $y^*_v - y^*_{v-e_1} \in \{-\Delta_b, \Delta_b, -B, B\}$, so
   $$x_v - x_{v-e_1} \le (y^*_v - y^*_{v-e_1}) + K \le \Delta_b + K = 31K < 50K = \mathrm{HI}.$$
   Hence Role 1 never fires anywhere.
3. **All $a$- and $c$-cells are pinned:**
   - At $a = (2i, 2j)$: $x_a - x_{a-e_1} \le -\Delta_b + K = -29K < B$, so neither Role 2 nor Role 3 fires; thus $\lambda_2(a) = 0$ and $x_{2i, 2j} = 0$.
   - At $c = (2i, 2j+1)$: $x_c - x_{c-e_1} \le -B + K = -9K < B$, so neither Role 2 nor Role 3 fires; thus $\lambda_2(c) = 0$ and $x_{2i, 2j+1} = \Delta_c$.
4. **All $b$-cells are pinned:** Consider any $b = (2i+1, 2j)$ and the paired $d = (2i+1, 2j+1)$. Since $x_{2i, 2j} = 0$, we have $x_b \in [\Delta_b, \Delta_b + K]$. Since $x_b - x_{2i, 2j} \ge \Delta_b > B + K$, Role 3 cannot fire at $b$; since Role 1 cannot fire, $\lambda_2(b) \in \{-1, 0\}$.
   Suppose for contradiction that $x_b \ge \Delta_b + 1$. Since $x_b + \lambda_2(b) = \Delta_b$, we must have $x_b = \Delta_b + 1$ and $\lambda_2(b) = -1$ via Role 2. Role 2 requires $x_d - x_{2i, 2j} \in [\Delta_d + 1, \Delta_d + K]$, so $x_d \ge \Delta_d + 1$. Now evaluate $f(x)_d$: Role 1 never fires; Role 2 cannot fire (since $x_d - x_{2i, 2j+1} \le B + K = 11K < 30K + 1$); and in Role 3, the condition $x_b - x_{2i, 2j} = \Delta_b$ fails (as $x_b - x_{2i, 2j} = \Delta_b + 1$). Hence $\lambda_2(d) = 0$ and $f(x)_d = x_d \ge \Delta_d + 1 > \Delta_d = y^*_d$, contradiction!
   Therefore $x_{2i+1, 2j} = \Delta_b$ for all $(i, j) \in \mathbb{Z}^2$.
5. **All $d$-cells encode a valid tiling in $X_T$:** For every $d = (2i+1, 2j+1)$, we know $x_d \in [\Delta_d, \Delta_d + K]$, while every macro-cell $(a, b, c, d)$ has $x_a = 0$, $x_b = \Delta_b$, $x_c = \Delta_c$. Thus $x_d - x_c \in [B, B + K]$, so Role 3 is entered with $w = x_d - \Delta_d \in \{0, \dots, K\}$.
   - If $w = 0$, Role 3 returns $-1$, giving $f(x)_d = \Delta_d - 1 \neq \Delta_d$, contradiction.
   - Hence $t(i, j) := x_{2i+1, 2j+1} - \Delta_d \in \{1, \dots, K\}$ for all $(i, j) \in \mathbb{Z}^2$.
   - Since $f(x)_d = \Delta_d < \Delta_d + t(i, j) = x_d$, Role 3 must return $-t(i, j)$ (not $0$). Because every neighboring macro-cell at $u \in \{\pm 2e_1, \pm 2e_2\}$ satisfies $x_{a+u} = 0 = x_a$, $x_{b+u} = \Delta_b$, $x_{c+u} = \Delta_c$, and $x_{d+u} \in [\Delta_d + 1, \Delta_d + K]$, all four neighboring macro-cells are **active tile neighbors**. Therefore $(t(i-1, j), t(i, j)) \in H$ and $(t(i, j-1), t(i, j)) \in V$ for all $(i, j) \in \mathbb{Z}^2$, i.e., $t \in X_T$.
6. **No 1-periodic preimage:** If $x \in \mathfrak{P}_1$ had a nonzero period $p = (p_1, p_2) \in \mathbb{Z}^2 \setminus \{0\}$, then $2p$ would also be a period of $x$, so for all $(i, j) \in \mathbb{Z}^2$ and $s \in \mathbb{Z}$,
   $$t(i + s p_1, j + s p_2) = x_{(2i+1, 2j+1) + s(2p)} - \Delta_d = x_{2i+1, 2j+1} - \Delta_d = t(i, j).$$
   Thus $t \in X_T$ would be 1-periodic with nonzero period $p$, contradicting Lemma 1 and the aperiodicity of $T$. Hence $f_{\mathcal{A}_2}^{-1}(y^*) \cap \mathfrak{P}_1 = \emptyset$ (and a fortiori $f_{\mathcal{A}_2}^{-1}(y^*) \cap \mathfrak{P}_{\mathrm{tot}} = \emptyset$). $\square$

---

## 7. Extension to Every Higher Dimension $d \ge 3$

Fix any $d \ge 3$ and the same aperiodic 2D Wang tile set $T = \{1, \dots, K\}$ with $T^* \in X_T$. Set
$$K_d = K^{d-1}, \quad B = 10 K_d, \quad \Delta_b = 3B, \quad \Delta_c = 10B, \quad \Delta_d = 11B, \quad \mathrm{HI} = 5B, \quad r = 20B,$$
and fix a bijection $\tau : \{1, \dots, K_d\} \to T^{d-1}$, writing $\tau(w) = (\tau_1(w), \dots, \tau_{d-1}(w))$.

Define $\mathcal{A}_d = \langle r, \lambda_d \rangle$ on $\widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$ identically to $\mathcal{A}_2$ using the first two basis vectors $e_1, e_2$ (with $K$ replaced by $K_d$), except that in **Role 3** (when $w \in \{1, \dots, K_d\}$), the active tile neighbor check runs over all offsets
$$u \in \{-2e_1, +2e_1, -2e_2, +2e_2\} \cup \{-e_m, +e_m : 3 \le m \le d\},$$
and for an active tile neighbor $u$ carrying tuple $\mathbf{t}' = \tau(t_u)$ versus $\mathbf{t} = \tau(w)$, we require:
- $u = +2e_1$: $(t_1, t'_1) \in H$ and $t'_s = t_s$ for all $s \neq 1$;
- $u = +2e_2$: $(t_1, t'_1) \in V$, $(t_2, t'_2) \in H$, and $t'_s = t_s$ for all $s \notin \{1, 2\}$;
- $u = +e_m$ ($3 \le m \le d - 1$): $(t_{m-1}, t'_{m-1}) \in V$, $(t_m, t'_m) \in H$, and $t'_s = t_s$ for all $s \notin \{m - 1, m\}$;
- $u = +e_d$: $(t_{d-1}, t'_{d-1}) \in V$ and $t'_s = t_s$ for all $s \neq d - 1$;
- and symmetrically for $u = -2e_1, -2e_2, -e_m$ (swapping $\mathbf{t}$ and $\mathbf{t}'$).

(Notice all offsets satisfy $|u|_\infty \le 2$, so the max offset from $v$ is $|-e_1 - e_2 - 2e_1|_\infty = 3 < r = 200 K_d$. Output lies in $[-K_d, 0] \subseteq [-r, r]$.)

Define $T_{\mathrm{par}, d}(i, j, x_3, \dots, x_d) := \tau^{-1}\big(T^*(\lfloor i/2 \rfloor, \lfloor j/2 \rfloor),\, T^*(\lfloor j/2 \rfloor, x_3),\, T^*(x_3, x_4), \dots, T^*(x_{d-1}, x_d)\big) \in \{1, \dots, K_d\}$.

- **$\mathfrak{F}$-surjectivity (and $\mathfrak{C}$-surjectivity):** For any $y \in \mathfrak{F}$, apply the 2D construction independently on each 2D slice $\mathbb{Z}^2 \times \{(x_3, \dots, x_d)\}$ using $T_{\mathrm{par}, d}(i, j, x_3, \dots, x_d)$ in place of $T_{\mathrm{par}}(i, j)$. Slices where $y \equiv 0$ yield $x \equiv 0$, so $x \in \mathfrak{F}$ (and $f_{\mathcal{A}_d}(\mathfrak{F}) \subseteq \mathfrak{F}$). Claims 1 and 2 hold slice-by-slice identically, since every active tile neighbor at $u \in \{\pm 2e_1, \pm 2e_2, \pm e_3, \dots, \pm e_d\}$ must have been set by Pass 2 Case A (using the exact same proof as Claim 2(2)) and $T_{\mathrm{par}, d}$ satisfies every $H$, $V$, and equality constraint above! (Non-negativity and $\pm\infty$ handling are likewise identical.)
- **Non-$\mathfrak{P}$-surjectivity:** Set $y^*_{(x_1, x_2, x_3, \dots, x_d)} := y^*_{(x_1, x_2)} \in \{0, \Delta_b, \Delta_c, \Delta_d\}$ (period $(2, 2, 1, \dots, 1)$, so $y^* \in \mathfrak{P}_{\mathrm{tot}} \subseteq \mathfrak{P}_1$). By the exact same Steps 1–5 as in Section 6, every $x \in f_{\mathcal{A}_d}^{-1}(y^*)$ satisfies $x_{a} = 0$, $x_{b} = \Delta_b$, $x_{c} = \Delta_c$, and $x_{2i+1, 2j+1, x_3, \dots, x_d} = \Delta_d + \tau^{-1}(\mathbf{t}(i, j, x_3, \dots, x_d))$ where each coordinate $t_m$ ($1 \le m \le d - 1$) depends **only** on $(z_m, z_{m+1})$ (writing $z_1 = i, z_2 = j, z_3 = x_3, \dots, z_d = x_d$) and defines a valid tiling in $X_T$!
  If $x$ had a nonzero period $p = (p_1, p_2, p_3, \dots, p_d) \in \mathbb{Z}^d \setminus \{0\}$, then $2p$ would also be a period of $x$, so $\mathbf{t}$ would be invariant under $q := (p_1, p_2, 2p_3, \dots, 2p_d) \in \mathbb{Z}^d \setminus \{0\}$. Choose $\ell \in \{1, \dots, d\}$ with $q_\ell \neq 0$, and let $m := \min(\ell, d - 1) \in \{1, \dots, d - 1\}$. Then $(q_m, q_{m+1}) \neq (0, 0)$, and since $t_m$ depends only on $(z_m, z_{m+1})$, the valid tiling $(z_m, z_{m+1}) \mapsto t_m(0, \dots, z_m, z_{m+1}, \dots, 0) \in X_T$ is 1-periodic with nonzero period $(q_m, q_{m+1})$, contradicting Lemma 1 and the aperiodicity of $T$. $\square$

---

## 8. Verification Summary

See [verify.py](verify.py) (pure stdlib, zero-float, zero-`ast.Div`; uses only seeded `random.Random(101)`/`random.Random(303)` and integer `(K + 1) ** 4`), which independently verifies:
- `d = 2` sand-automaton axioms (`beta_r`, radius `r = 200K`, output in `[-K, 0]`, `lambda(0) = 0`, vertical invariance, `f(F) ⊆ F`).
- `d = 2` $\mathfrak{F}$-surjectivity on 10,000+ adversarial and random finite configurations (including overlapping `c_0 = a_1` chains, all exact threshold boundaries `B ± 1`, `B + K`, `B + K + 1`, `Delta_b ± 1`, `HI ± 1`, `HI + 2`, `Delta_c ± 1`, `Delta_d - 1 .. Delta_d + K + 1`, `±r`, `±(r+1)`, `±∞` entries, and non-negative configurations verifying `x ≥ y ≥ 0`).
- `d = 2` exhaustive preimage characterization of `y^*` on a periodic `2×2` macro-cell torus (`(K+1)^4` assignments of `x_d`, plus all `x_b`, `x_a`, `x_c` deviations in `[0, K]`): `f(x) = y^*` holds **iff** `x_a = 0, x_b = Delta_b, x_c = Delta_c`, and `x_d - Delta_d` is a valid Wang tiling!
- `d = 3` sand-automaton axioms, `F`-surjectivity on 1,000 adversarial 3D finite configurations (including `±∞` and non-negative configs), and exact `y^*` preimage validation on a `2×2×2` periodic 3D torus (testing valid tilings pass and every single-site `H`, `V`, and slice-equality violation fails).
