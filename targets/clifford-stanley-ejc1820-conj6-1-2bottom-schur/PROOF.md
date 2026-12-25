# Proof of Clifford–Stanley (2004), Conjecture 6.1

**Theorem.** *For every integer $n \ge 1$, the set of 2-bottom Schur functions*
$$\{\hat{s}^2_\lambda : \lambda \vdash n,\ \ell(\lambda) \le \operatorname{rank}(\lambda) + 1\}$$
*is a $\mathbb{Q}$-basis for $U_n := \operatorname{span}_{\mathbb{Q}}\{\hat{s}^2_\lambda : \lambda \vdash n\}$.*

*(For $n = 0$, the unique partition $\lambda = \emptyset$ satisfies $\ell(\emptyset) = 0 \le 0 + 1$ and $\hat{s}^2_\emptyset = 1$ spans $\mathbb{Q}$, so the statement holds trivially for $n = 0$ as well.)*

---

## 1. Notation and Preliminaries

Fix an integer $n \ge 1$. Let $\Lambda_{\mathbb{Q}} = \bigoplus_{m \ge 0} \Lambda^m_{\mathbb{Q}}$ be the ring of symmetric functions over $\mathbb{Q}$, generated freely by the power sums $p_1, p_2, \dots$, or equivalently by $\tilde{p}_m := p_m / m$ for $m \ge 1$ (with the conventions $\tilde{p}_0 = h_0 = 1$ and $\tilde{p}_m = h_m = 0$ for $m < 0$).

Following Clifford and Stanley [CS04], define the *power-sum degree* $\deg(p_i) = 1$, so that $\deg(p_\nu) = \ell(\nu)$ for every partition $\nu$. For $d \ge 0$, let $V_d \subseteq \Lambda^n_{\mathbb{Q}}$ be the subspace spanned by $\{p_\nu : \nu \vdash n,\ \ell(\nu) = d\}$, so $\Lambda^n_{\mathbb{Q}} = \bigoplus_{d=1}^n V_d$, and let $\operatorname{deg}_{\le d} : \Lambda^n_{\mathbb{Q}} \to \bigoplus_{m \le d} V_m$ be the canonical projection along this direct sum.

Recall that for any partition $\lambda \vdash n$:
1. The Frobenius (Durfee) rank is $k = \operatorname{rank}(\lambda) = \max\{i \ge 1 : \lambda_i \ge i\}$, which satisfies $1 \le k \le \lfloor\sqrt{n}\rfloor$ and $k \le \ell(\lambda)$.
2. In the power-sum expansion $s_\lambda = \sum_{\nu \vdash n} \frac{\chi^\lambda(\nu)}{z_\nu} p_\nu$, we have $\chi^\lambda(\nu) = 0$ whenever $\ell(\nu) < k$. Thus:
   - the bottom Schur function $\hat{s}_\lambda = \sum_{\nu \vdash n,\ \ell(\nu) = k} \frac{\chi^\lambda(\nu)}{z_\nu} p_\nu$ lies in $V_k$;
   - the 2-bottom Schur function $\hat{s}^2_\lambda = \sum_{\nu \vdash n,\ \ell(\nu) \le k+1} \frac{\chi^\lambda(\nu)}{z_\nu} p_\nu$ lies in $V_k \oplus V_{k+1}$.
3. Since $h_m = \sum_{\nu \vdash m} p_\nu / z_\nu$, every $h_m$ with $m \ge 1$ is a linear combination of power-sum monomials of power-sum degree at least $1$, and its degree-$1$ part is $p_m / m = \tilde{p}_m$.
4. In particular, if $\ell(\tau) = \operatorname{rank}(\tau) = k$, then every entry $\tau_i - i + j$ ($1 \le i, j \le k$) of the $k \times k$ Jacobi–Trudi matrix $JT_\tau = (h_{\tau_i - i + j})_{1 \le i, j \le k}$ satisfies $\tau_i - i + j \ge k - k + 1 = 1$. Hence the minimum power-sum degree of $s_\tau = \det(JT_\tau)$ is $k$, and
   $$\hat{s}_\tau = \det\bigl(\tilde{p}_{\tau_i - i + j}\bigr)_{1 \le i, j \le k}. \tag{1}$$

For each $k \in \{1, \dots, \lfloor\sqrt{n}\rfloor\}$, define the disjoint index sets
$$\mathcal{C}_{n,k}^{(0)} := \{\lambda \vdash n : \operatorname{rank}(\lambda) = k,\ \ell(\lambda) = k\}, \qquad \mathcal{C}_{n,k}^{(1)} := \{\lambda \vdash n : \operatorname{rank}(\lambda) = k,\ \ell(\lambda) = k + 1\},$$
and set $\mathcal{C}_n := \bigsqcup_{k=1}^{\lfloor\sqrt{n}\rfloor} (\mathcal{C}_{n,k}^{(0)} \sqcup \mathcal{C}_{n,k}^{(1)}) = \{\lambda \vdash n : \ell(\lambda) \le \operatorname{rank}(\lambda) + 1\}$. Also define the subspaces of $\Lambda^n_{\mathbb{Q}}$:
$$A_k := \operatorname{span}_{\mathbb{Q}}\{\hat{s}^2_\lambda : \lambda \vdash n,\ \operatorname{rank}(\lambda) = k\}, \qquad B_k := \operatorname{span}_{\mathbb{Q}}\{\hat{s}^2_\lambda : \lambda \in \mathcal{C}_{n,k}^{(0)} \sqcup \mathcal{C}_{n,k}^{(1)}\},$$
$$S_k := \operatorname{span}_{\mathbb{Q}}\{\hat{s}_\tau : \tau \in \mathcal{C}_{n,k}^{(0)}\} \subseteq V_k,$$
with the convention $S_k := \{0\}$ for $k > \lfloor\sqrt{n}\rfloor$.

---

## 2. Spanning

**Lemma 1.** *For every $k \in \{1, \dots, \lfloor\sqrt{n}\rfloor\}$, we have $A_k \subseteq B_k + S_{k+1}$.*

*Proof.* Let $\lambda \vdash n$ have $\operatorname{rank}(\lambda) = k$ and $\ell(\lambda) = \ell = k + t$ with $t \ge 0$. If $t \le 1$, then $\lambda \in \mathcal{C}_{n,k}^{(0)} \sqcup \mathcal{C}_{n,k}^{(1)}$ and $\hat{s}^2_\lambda \in B_k$ immediately. Assume $t \ge 2$.

Consider the $\ell \times \ell$ Jacobi–Trudi matrix $JT_\lambda = (h_{\lambda_i - i + j})_{1 \le i, j \le \ell}$, whose determinant is $s_\lambda$:
- For $1 \le i \le k$, we have $\lambda_i \ge k \ge i$, so $\lambda_i - i + j \ge j \ge 1$ for every $1 \le j \le \ell$. Thus rows $1, \dots, k$ contain no $h_0 = 1$ or $0$ entries.
- For $k + 1 \le s \le \ell$, we have $1 \le \lambda_s \le k < s$, so $c_s := s - \lambda_s$ satisfies $1 \le c_s \le s - 1 \le \ell - 1$. Since $\lambda_s$ is weakly decreasing, the indices $c_{k+1} < c_{k+2} < \dots < c_\ell$ are strictly increasing. In row $s$, entry $(s, c_s)$ is $h_0 = 1$, entries with $j < c_s$ are $0$, and entries with $j > c_s$ are $h_{j - c_s}$ with $j - c_s \ge 1$.

In the Leibniz expansion $s_\lambda = \sum_{\pi \in S_\ell} \operatorname{sgn}(\pi) \prod_{i=1}^\ell h_{\lambda_i - i + \pi(i)}$, any permutation $\pi$ yielding a nonzero product contributes terms of power-sum degree at least $\#\{i : \lambda_i - i + \pi(i) \ge 1\} = \ell - \#\{s \in \{k+1, \dots, \ell\} : \pi(s) = c_s\}$. Therefore, a term of power-sum degree at most $k + 1 = \ell - t + 1$ can arise only from permutations $\pi$ fixing $\pi(s) = c_s$ for at least $t - 1$ indices $s \in \{k+1, \dots, \ell\}$.

Set $C_{\mathrm{keep}} := \{1, \dots, \ell\} \setminus \{c_{k+1}, \dots, c_\ell\}$ ($|C_{\mathrm{keep}}| = k$). Let $M^*$ be the $k \times k$ submatrix of $JT_\lambda$ on rows $\{1, \dots, k\}$ and columns $C_{\mathrm{keep}}$ (in ascending order). For each $r \in \{k+1, \dots, \ell\}$, set $S_r := \{k+1, \dots, \ell\} \setminus \{r\}$ and $C^{(r)} := C_{\mathrm{keep}} \cup \{c_r\}$ ($|C^{(r)}| = k + 1$), and let $M^{(r)}$ be the $(k+1) \times (k+1)$ submatrix of $JT_\lambda$ on rows $\{1, \dots, k, r\}$ and columns $C^{(r)}$ (in ascending order).

Let $P_* := \{\pi \in S_\ell : \pi(s) = c_s\ \forall s \in \{k+1, \dots, \ell\}\}$ and $P_r := \{\pi \in S_\ell : \pi(s) = c_s\ \forall s \in S_r\}$. Every permutation meeting the degree bound lies in $\bigcup_{r=k+1}^\ell P_r$, and for distinct $r, r'$ we have $P_r \cap P_{r'} = P_*$. Let $\operatorname{inv}_* := \#\{(c, s) \in C_{\mathrm{keep}} \times \{k+1, \dots, \ell\} : c > c_s\}$ and $\varepsilon_* := (-1)^{\operatorname{inv}_*}$.

- For $\pi \in P_*$, since $c_{k+1} < \dots < c_\ell$ has no inversions inside $\{k+1, \dots, \ell\}$ and every $i \in \{1, \dots, k\}$ precedes every $s \in \{k+1, \dots, \ell\}$, the inversions of $\pi$ not contained in $\{1, \dots, k\}$ total exactly $\operatorname{inv}_*$. Hence $\sum_{\pi \in P_*} \operatorname{sgn}(\pi) \prod_i h_{\lambda_i - i + \pi(i)} = \varepsilon_* \det(M^*)$.
- For $\pi \in P_r$, the inversions inside $S_r$ are zero. Between $i \in \{1, \dots, k, r\}$ and $s \in S_r$, a pair $(i, s)$ forms an inversion if $i < s$ and $\pi(i) > c_s$, or if $s < i = r$ and $\pi(r) < c_s$ (which occurs for $1 - \mathbf{1}_{\pi(r) > c_s}$ of such pairs since $\pi(r) \ne c_s$). Summing over $i \in \{1, \dots, k, r\}$ and $s \in S_r$, the number of cross-inversions is congruent modulo $2$ to
  $$\#\{(c, s) \in C^{(r)} \times S_r : c > c_s\} + \#\{s \in S_r : s < r\}.$$
  Writing $C^{(r)} = C_{\mathrm{keep}} \cup \{c_r\}$ and $\{k+1, \dots, \ell\} = S_r \cup \{r\}$, we obtain
  $$\#\{(c, s) \in C^{(r)} \times S_r : c > c_s\} = \operatorname{inv}_* - \#\{c \in C_{\mathrm{keep}} : c > c_r\} + \#\{s \in S_r : c_r > c_s\}.$$
  Because $c_{k+1} < \dots < c_\ell$, we have $\#\{s \in S_r : c_r > c_s\} = \#\{s \in S_r : s < r\}$, so these two terms cancel modulo $2$. Letting $\operatorname{pos}_r \in \{1, \dots, k+1\}$ denote the position of $c_r$ in the ascending enumeration of $C^{(r)}$, we have $\#\{c \in C_{\mathrm{keep}} : c > c_r\} = k + 1 - \operatorname{pos}_r \equiv k + 1 + \operatorname{pos}_r \pmod 2$. Defining $\varepsilon_r := \varepsilon_* (-1)^{k + 1 + \operatorname{pos}_r}$, it follows that $\sum_{\pi \in P_r} \operatorname{sgn}(\pi) \prod_i h_{\lambda_i - i + \pi(i)} = \varepsilon_r \det(M^{(r)})$.

By inclusion–exclusion on $\bigcup_{r=k+1}^\ell P_r$ (which double-counts $P_*$ exactly $t - 1$ times), taking $\operatorname{deg}_{\le k+1}$ yields
$$\hat{s}^2_\lambda = \operatorname{deg}_{\le k+1}\!\left(\sum_{r=k+1}^\ell \varepsilon_r \det(M^{(r)}) - (t - 1)\varepsilon_* \det(M^*)\right). \tag{2}$$

We next identify each minor as a skew Schur function. For $M^{(r)}$, write $(r_1, \dots, r_{k+1}) = (1, \dots, k, r)$ and let $d_1 < d_2 < \dots < d_{k+1}$ be the ascending enumeration of $C^{(r)}$. Define
$$\sigma^{(r)}_j := d_{k+1} - d_j - (k + 1 - j), \qquad \mu^{(r)}_i := (\lambda_{r_i} - r_i + d_i) + \sigma^{(r)}_i \qquad (1 \le i, j \le k+1).$$
Direct substitution verifies $\mu^{(r)}_i - \sigma^{(r)}_j - i + j = \lambda_{r_i} - r_i + d_j$ for all $i, j$. Moreover:
1. $\sigma^{(r)}_{k+1} = 0$, and $\sigma^{(r)}_j - \sigma^{(r)}_{j+1} = (d_{j+1} - d_j) - 1 \ge 0$, so $\sigma^{(r)}_1 \ge \dots \ge \sigma^{(r)}_{k+1} = 0$.
2. $\mu^{(r)}_i - \mu^{(r)}_{i+1} = (\lambda_{r_i} - r_i) - (\lambda_{r_{i+1}} - r_{i+1}) + (d_i - d_{i+1}) + (\sigma^{(r)}_i - \sigma^{(r)}_{i+1}) = (\lambda_{r_i} - r_i) - (\lambda_{r_{i+1}} - r_{i+1}) - 1 \ge 0$, since $\lambda_{r_i} \ge \lambda_{r_{i+1}}$ and $r_i \le r_{i+1} - 1$.
3. For $1 \le i \le k$, we have $r_i = i$, $\lambda_i \ge k$, and $d_i \ge i$, so $\mu^{(r)}_i - \sigma^{(r)}_i = \lambda_i - i + d_i \ge k > 0$. For $i = k + 1$, we have $r_{k+1} = r$ and $c_r = r - \lambda_r \in C^{(r)}$, so $d_{k+1} \ge c_r$ and $\mu^{(r)}_{k+1} - \sigma^{(r)}_{k+1} = d_{k+1} - c_r \ge 0$.
4. The total size is
   $$\sum_{i=1}^{k+1}(\mu^{(r)}_i - \sigma^{(r)}_i) = \sum_{i=1}^k (\lambda_i - i) + (\lambda_r - r) + \left(\sum_{j=1}^\ell j - \sum_{s \in S_r}(s - \lambda_s)\right) = \sum_{i=1}^\ell \lambda_i = n.$$

Hence $\mu^{(r)}/\sigma^{(r)}$ is a valid skew shape of size $n$ with $\ell(\mu^{(r)}) \le k + 1$, and by the skew Jacobi–Trudi identity, $\det(M^{(r)}) = s_{\mu^{(r)}/\sigma^{(r)}}$. (If $\mu^{(r)}_{k+1} = \sigma^{(r)}_{k+1} = 0$, the last row of $M^{(r)}$ is $(0, \dots, 0, 1)$, so removing it gives the $k \times k$ Jacobi–Trudi determinant of the same skew shape.) Crucially, since $\lambda_k \ge k$ and $d_1 \ge 1$,
$$\mu^{(r)}_k - \sigma^{(r)}_1 = (\mu^{(r)}_k - \sigma^{(r)}_1 - k + 1) + (k - 1) = (\lambda_k - k + d_1) + (k - 1) = \lambda_k + d_1 - 1 \ge k.$$
Therefore, for every $1 \le i \le k$ and every $b \in \{\sigma^{(r)}_1 + 1, \dots, \sigma^{(r)}_1 + k\}$, we have $\sigma^{(r)}_i \le \sigma^{(r)}_1 < b \le \sigma^{(r)}_1 + k \le \mu^{(r)}_k \le \mu^{(r)}_i$. Thus $\mu^{(r)}/\sigma^{(r)}$ contains a $k \times k$ square $Q$ located in rows $1, \dots, k$.

Similarly, as in Clifford–Stanley [CS04, Section 3 and Lemma 3.2], $\det(M^*) = s_{\mu/\sigma}$ for a skew shape $\mu/\sigma$ of size $n$ with $\ell(\mu) \le k$ containing a $k \times k$ square in its $k$ rows $1, \dots, k$.

Now let $\alpha/\beta$ be any skew shape of size $n$ with $\ell(\alpha) \le k + 1$ that contains a $k \times k$ square $Q$ in rows $1, \dots, k$, and expand $s_{\alpha/\beta} = \sum_{\nu \vdash n} c^\alpha_{\beta\nu} s_\nu$. Suppose $c^\alpha_{\beta\nu} \ne 0$:
- By the jeu de taquin form of the Littlewood–Richardson rule [CS04, Theorem 4.1], there is an SYT of shape $\alpha/\beta$ jeu de taquin equivalent to a fixed SYT of straight shape $\nu$. Since jeu de taquin slides from a straight shape can only weakly increase the number of rows, $\ell(\nu) \le \ell(\alpha) \le k + 1$.
- By the lattice-permutation form of the Littlewood–Richardson rule [CS04, Theorem 4.2], there is an SSYT $T$ of shape $\alpha/\beta$ and type $\nu$ whose reverse reading word (rows read right-to-left, from top to bottom) is a lattice permutation. We claim every entry of $T$ in row $i$ ($1 \le i \le k$) is at most $i$. Indeed, for $i = 1$, row $1$ is read first, so the lattice-permutation condition forbids any entry $\ge 2$. Inductively, suppose rows $1, \dots, i - 1$ contain only entries $\le i - 1$, and suppose row $i$ contained an entry $\ge i + 1$. Let $m \ge i + 1$ be the rightmost (first-read) entry in row $i$ exceeding $i$. Since row $i$ is weakly decreasing from right to left, at the moment $m$ is read the letter $m - 1 \ge i$ has not yet appeared anywhere in rows $1, \dots, i - 1$ nor earlier in row $i$, contradicting the lattice-permutation condition. On the other hand, columns of $T$ are strictly increasing, so every box in row $i$ of the $k \times k$ square $Q$ (which occupies rows $1, \dots, k$) contains an entry $\ge i$. Hence all $k$ boxes in row $k$ of $Q$ have label exactly $k$, which gives $\nu_k \ge k$, i.e., $\operatorname{rank}(\nu) \ge k$.

Combining both bounds, $k \le \operatorname{rank}(\nu) \le \ell(\nu) \le k + 1$. Therefore:
- if $\operatorname{rank}(\nu) = k$, then $\ell(\nu) \le k + 1$, so $\operatorname{deg}_{\le k+1}(s_\nu) = \hat{s}^2_\nu \in B_k$;
- if $\operatorname{rank}(\nu) = k + 1$, then $\ell(\nu) = k + 1$, so $\operatorname{deg}_{\le k+1}(s_\nu) = \hat{s}_\nu \in S_{k+1}$.

Applying $\operatorname{deg}_{\le k+1}$ to the Littlewood–Richardson expansions of $s_{\mu^{(r)}/\sigma^{(r)}}$ and $s_{\mu/\sigma}$ in (2) gives $\hat{s}^2_\lambda \in B_k + S_{k+1}$. $\square$

**Lemma 2 (Spanning).** *We have $U_n = \operatorname{span}_{\mathbb{Q}}\{\hat{s}^2_\lambda : \lambda \in \mathcal{C}_n\}$.*

*Proof.* Let $k \in \{1, \dots, \lfloor\sqrt{n}\rfloor\}$ and $\tau \in \mathcal{C}_{n,k}^{(0)}$. Its conjugate partition $\tau'$ has the same Frobenius rank $k$. Using $\chi^{\tau'}(\nu) = (-1)^{n - \ell(\nu)} \chi^\tau(\nu)$ for all $\nu \vdash n$, we compute
$$\hat{s}^2_\tau + (-1)^{n - k}\hat{s}^2_{\tau'} = \sum_{\ell(\nu)=k}\bigl(1 + (-1)^{2(n-k)}\bigr)\frac{\chi^\tau(\nu)}{z_\nu}\,p_\nu + \sum_{\ell(\nu)=k+1}\bigl(1 + (-1)^{2(n-k)-1}\bigr)\frac{\chi^\tau(\nu)}{z_\nu}\,p_\nu = 2\hat{s}_\tau.$$
Thus $\hat{s}_\tau = \frac{1}{2}(\hat{s}^2_\tau + (-1)^{n-k}\hat{s}^2_{\tau'}) \in A_k$. Consequently, by Lemma 1,
$$S_k \subseteq A_k \subseteq B_k + S_{k+1} \qquad (1 \le k \le \lfloor\sqrt{n}\rfloor).$$
By downward induction on $k$ from $\lfloor\sqrt{n}\rfloor$ to $1$ (with $S_{\lfloor\sqrt{n}\rfloor + 1} = \{0\}$), we obtain $S_k \subseteq \sum_{j=k}^{\lfloor\sqrt{n}\rfloor} B_j$, and hence $A_k \subseteq B_k + S_{k+1} \subseteq \sum_{j=k}^{\lfloor\sqrt{n}\rfloor} B_j$ for all $k$. Summing over $k$ yields
$$U_n = \sum_{k=1}^{\lfloor\sqrt{n}\rfloor} A_k \subseteq \sum_{k=1}^{\lfloor\sqrt{n}\rfloor} B_k = \operatorname{span}_{\mathbb{Q}}\{\hat{s}^2_\lambda : \lambda \in \mathcal{C}_n\} \subseteq U_n. \qquad \square$$

---

## 3. Linear Independence

**Lemma 3 (Pieri difference).** *Let $k \in \{1, \dots, \lfloor\sqrt{n}\rfloor\}$ and $\lambda = (\beta_1, \dots, \beta_k, r) \in \mathcal{C}_{n,k}^{(1)}$, so $\beta = (\beta_1, \dots, \beta_k)$ satisfies $\beta_k \ge k$, $1 \le r \le k$, and $|\beta| + r = n$. Let $\mathcal{V}(\beta, r)$ be the set of partitions $\tau$ of length $k$ obtained from $\beta$ by adding a vertical strip of size $r$ (i.e., $\tau_i - \beta_i \in \{0, 1\}$, $\sum_{i=1}^k (\tau_i - \beta_i) = r$, and $\tau_1 \ge \dots \ge \tau_k$). Then $\mathcal{V}(\beta, r) \subseteq \mathcal{C}_{n,k}^{(0)}$, and the element*
$$w_\lambda := \hat{s}^2_\lambda - (-1)^r \sum_{\tau \in \mathcal{V}(\beta, r)} \hat{s}^2_\tau \in B_k$$
*lies in $V_{k+1}$ and equals*
$$w_\lambda = \sum_{s=1}^{r} (-1)^{r - s}\,\tilde{p}_s \det\bigl(\tilde{p}_{\beta_i - i + j}\bigr)_{\substack{1 \le i \le k \\ j \in [k+1] \setminus \{c + s\}}}, \tag{3}$$
*where $c := k + 1 - r$ and $[k+1] := \{1, \dots, k+1\}$.*

*Proof.* Every $\tau \in \mathcal{V}(\beta, r)$ satisfies $|\tau| = |\beta| + r = n$, $\ell(\tau) = k$, and $\tau_k \ge \beta_k \ge k$, so $\tau \in \mathcal{C}_{n,k}^{(0)}$.

In the $(k+1) \times (k+1)$ Jacobi–Trudi matrix $JT_\lambda = (h_{\lambda_i - i + j})_{1 \le i, j \le k+1}$, row $k + 1$ has entries $0$ for $j < c$, $h_0 = 1$ at $j = c$, and $h_s$ at $j = c + s$ for $1 \le s \le r$. Expanding $\det(JT_\lambda)$ along row $k + 1$ and noting that $(-1)^{k + 1 + c} = (-1)^{2k + 2 - r} = (-1)^r$ and $(-1)^{k + 1 + c + s} = (-1)^{r - s}$ gives
$$s_\lambda = (-1)^r \det(M_c) + \sum_{s=1}^{r} (-1)^{r - s}\, h_s \det(M_{c+s}),$$
where $M_d = (h_{\beta_i - i + j})_{1 \le i \le k,\ j \in [k+1]\setminus\{d\}}$. For $M_c$, the ascending column list is $(d_1, \dots, d_k) = (1, \dots, c - 1, c + 1, \dots, k + 1)$. Since $r \ge 1$, we have $c \le k$ and $d_k = k + 1$. Setting $\sigma_j := (k + 1) - d_j - (k - j) = j + 1 - d_j$ gives $\sigma = (1^{k-r})$ (i.e., $k - r$ ones followed by $r$ zeros), and $\mu_i := (\beta_i - i + d_i) + \sigma_i = \beta_i + 1$ for all $1 \le i \le k$. Thus $\det(M_c) = s_{\mu/(1^{k-r})}$ where $\mu = (\beta_1 + 1, \dots, \beta_k + 1)$.

By the dual Pieri rule (and self-adjointness of the Hall inner product), the coefficient of $s_\tau$ in $s_{\mu/(1^{k-r})}$ equals $\langle s_\mu, e_{k-r} s_\tau \rangle$, which is $1$ if $\mu/\tau$ is a vertical strip of size $k - r$ and $0$ otherwise. Since $\mu$ has $k$ rows, $\mu/\tau$ is a vertical strip of size $k - r$ if and only if $\ell(\tau) \le k$, $\mu_i - \tau_i \in \{0, 1\}$ for all $1 \le i \le k$, and $\sum_{i=1}^k (\mu_i - \tau_i) = k - r$. Writing $\tau_i - \beta_i = 1 - (\mu_i - \tau_i)$, this holds if and only if $\tau \in \mathcal{V}(\beta, r)$. Hence $\det(M_c) = \sum_{\tau \in \mathcal{V}(\beta, r)} s_\tau$, so
$$s_\lambda - (-1)^r \sum_{\tau \in \mathcal{V}(\beta, r)} s_\tau = \sum_{s=1}^{r} (-1)^{r - s}\, h_s \det(M_{c+s}).$$
Since $\beta_i \ge k \ge i$ and $j \ge 1$, every subscript $\beta_i - i + j$ in $M_{c+s}$ is at least $1$, so $\det(M_{c+s})$ has minimum power-sum degree $k$ with degree-$k$ part $\det(\tilde{p}_{\beta_i - i + j})_{1 \le i \le k,\ j \in [k+1]\setminus\{c+s\}}$. Each $h_s$ ($s \ge 1$) has minimum power-sum degree $1$ with degree-$1$ part $\tilde{p}_s$. Applying $\operatorname{deg}_{\le k+1}$ therefore cancels the degree-$k$ part completely and yields (3). $\square$

For each integer $k \ge 1$, let $c_1, \dots, c_k, t_1, \dots, t_k$ be commuting indeterminates, and let
$$\psi_k : \Lambda_{\mathbb{Q}} \longrightarrow \mathbb{Q}[c_1, \dots, c_k, t_1, \dots, t_k]$$
be the unique $\mathbb{Q}$-algebra homomorphism defined on the algebraically independent generators $\tilde{p}_m$ ($m \ge 1$) by $\psi_k(\tilde{p}_m) := \sum_{u=1}^k c_u t_u^m$. Define the $\mathbb{Q}$-linear map $\Phi_k : \Lambda_{\mathbb{Q}} \to \mathbb{Q}[t_1, \dots, t_k]$ by extracting the coefficient of $c_1^2 c_2 \cdots c_k$:
$$\Phi_k(f) := [c_1^2 c_2 \cdots c_k]\,\psi_k(f).$$
(When $k = 1$, $\psi_1(\tilde{p}_m) = c_1 t_1^m$ and $\Phi_1(f) = [c_1^2]\,\psi_1(f)$.)

Let $\Delta(t_1, \dots, t_k) := \prod_{1 \le u < v \le k} (t_u - t_v) = \det(t_u^{k-v})_{1 \le u, v \le k}$ (with $\Delta(t_1) = 1$).

**Lemma 4 (Properties of $\Phi_k$).** *For every $k \in \{1, \dots, \lfloor\sqrt{n}\rfloor\}$:*
1. *$\Phi_k(S_{k+1}) = \{0\}$.*
2. *For every $\lambda = (\beta_1, \dots, \beta_k, r) \in \mathcal{C}_{n,k}^{(1)}$,*
   $$\Phi_k(w_\lambda) = (-1)^{\binom{k}{2} + r - 1}\, t_1^2 t_2 \cdots t_k\, \Delta(t_1, \dots, t_k)^2\, e_{r-1}(t_2, \dots, t_k)\, s_{\beta - (k^k)}(t_1, \dots, t_k), \tag{4}$$
   *where $\beta - (k^k) := (\beta_1 - k, \dots, \beta_k - k)$, and $e_0(\emptyset) := 1$ when $k = 1$.*
3. *The family $\{\Phi_k(w_\lambda) : \lambda \in \mathcal{C}_{n,k}^{(1)}\}$ is linearly independent over $\mathbb{Q}$.*

*Proof.*
1. If $k = \lfloor\sqrt{n}\rfloor$, then $S_{k+1} = \{0\}$. Otherwise let $\tau \in \mathcal{C}_{n, k+1}^{(0)}$. By (1), $\psi_k(\hat{s}_\tau) = \det\!\bigl(\sum_{u=1}^k c_u t_u^{\tau_i - i + j}\bigr)_{1 \le i, j \le k+1} = \det(PQ)$, where $P$ is $(k+1) \times k$ with $P_{i, u} = c_u t_u^{\tau_i - i}$ and $Q$ is $k \times (k+1)$ with $Q_{u, j} = t_u^j$. Since $\operatorname{rank}(PQ) \le k < k + 1$, we have $\psi_k(\hat{s}_\tau) = 0$, hence $\Phi_k(\hat{s}_\tau) = 0$.

2. Let $\lambda = (\beta, r) \in \mathcal{C}_{n,k}^{(1)}$ and $c = k + 1 - r$. Applying $\psi_k$ to (3) gives
   $$\psi_k(w_\lambda) = \sum_{s=1}^{r} (-1)^{r - s} \left(\sum_{v=1}^{k} c_v t_v^s\right) \det\!\bigl(A \cdot \operatorname{diag}(c_1, \dots, c_k) \cdot B^{(c+s)}\bigr),$$
   where $A$ is $k \times k$ with $A_{i, u} = t_u^{\beta_i - i}$ ($1 \le i, u \le k$), and for each $d \in \{2, \dots, k+1\}$, $B^{(d)}$ is $k \times k$ with $B^{(d)}_{u, j} = t_u^j$ ($1 \le u \le k$, $j \in [k+1] \setminus \{d\}$ in ascending order). Thus
   $$\det\!\bigl(A \cdot \operatorname{diag}(c_1, \dots, c_k) \cdot B^{(c+s)}\bigr) = c_1 c_2 \cdots c_k \det(A) \det(B^{(c+s)}).$$
   Extracting $[c_1^2 c_2 \cdots c_k]$ selects exclusively the $v = 1$ term, yielding
   $$\Phi_k(w_\lambda) = \det(A) \sum_{s=1}^{r} (-1)^{r - s}\, t_1^s \det(B^{(c+s)}).$$
   Set $\gamma := \beta - (k^k)$, which is a partition of $n - k^2 - r$ with $\ell(\gamma) \le k$. Since $\beta_i - i = \gamma_i + k - i$, the bialternant definition of Schur polynomials gives
   $$\det(A) = \det(A^T) = \det\bigl(t_u^{\gamma_v + k - v}\bigr)_{1 \le u, v \le k} = \Delta(t_1, \dots, t_k)\, s_\gamma(t_1, \dots, t_k).$$
   For $d = c + s = k + 1 - m$ with $m := r - s \in \{0, \dots, r - 1\}$, reversing the $k$ columns of $B^{(d)}$ introduces the sign $(-1)^{\binom{k}{2}}$ and lists the exponents in strictly decreasing order $(k+1, \dots, k+2-m, k-m, \dots, 1) = \bigl(1 + \mathbf{1}_{v \le m} + k - v\bigr)_{1 \le v \le k}$. Factoring $t_1 \cdots t_k$ from the rows and applying the bialternant formula to the single-column partition $(1^m)$ gives
   $$\det(B^{(c+s)}) = (-1)^{\binom{k}{2}}\, t_1 \cdots t_k\, \Delta(t_1, \dots, t_k)\, e_m(t_1, \dots, t_k).$$
   Write $e'_m := e_m(t_2, \dots, t_k)$ (with $e'_0 = 1$ and $e'_{-1} = 0$; for $k = 1$, $e'_m = 0$ for all $m \ge 1$). Using $e_m(t_1, \dots, t_k) = e'_m + t_1 e'_{m-1}$, the sum telescopes:
   $$\sum_{s=1}^{r} (-1)^{r - s}\, t_1^s\, e_{r - s}(t_1, \dots, t_k) = \sum_{m=0}^{r-1} (-1)^m t_1^{r-m} e'_m + \sum_{m=0}^{r-1} (-1)^m t_1^{r-m+1} e'_{m-1} = (-1)^{r-1}\, t_1\, e'_{r-1}.$$
   Multiplying the factors yields (4).

3. Suppose $\sum_{\lambda \in \mathcal{C}_{n,k}^{(1)}} b_\lambda \Phi_k(w_\lambda) = 0$ in the integral domain $\mathbb{Q}[t_1, \dots, t_k]$. Dividing out the nonzero factor $t_1^2 t_2 \cdots t_k\, \Delta(t_1, \dots, t_k)^2$ gives
   $$\sum_{r=1}^{k} e_{r-1}(t_2, \dots, t_k)\, f_r(t_1, \dots, t_k) = 0, \qquad f_r := (-1)^{\binom{k}{2}+r-1} \sum_{\beta : (\beta, r) \in \mathcal{C}_{n,k}^{(1)}} b_{(\beta, r)}\, s_{\beta - (k^k)}(t_1, \dots, t_k).$$
   Each $f_r$ is symmetric in $(t_1, \dots, t_k)$. By induction on $m$ using $e_m(t_2, \dots, t_k) = e_m(t_1, \dots, t_k) - t_1 e_{m-1}(t_2, \dots, t_k)$, we have
   $$e_m(t_2, \dots, t_k) = \sum_{j=0}^{m} (-1)^j\, t_1^j\, e_{m-j}(t_1, \dots, t_k) \qquad (0 \le m \le k - 1).$$
   Substituting this identity and collecting powers of $t_1$ yields $\sum_{j=0}^{k-1} t_1^j g_j = 0$, where
   $$g_j := (-1)^j \sum_{m=j}^{k-1} e_{m-j}(t_1, \dots, t_k)\, f_{m+1} \qquad (0 \le j \le k - 1)$$
   is symmetric in $(t_1, \dots, t_k)$. For each $u \in \{1, \dots, k\}$, swapping $t_1$ and $t_u$ preserves every $g_j$, so $\sum_{j=0}^{k-1} t_u^j g_j = 0$. Since the $k \times k$ Vandermonde matrix $(t_u^j)_{1 \le u \le k,\ 0 \le j \le k-1}$ has nonzero determinant $(-1)^{\binom{k}{2}} \Delta(t_1, \dots, t_k)$ in $\mathbb{Q}[t_1, \dots, t_k]$, we deduce $g_j = 0$ for all $0 \le j \le k - 1$. Because $e_0 = 1$, downward induction on $j = k - 1, k - 2, \dots, 0$ immediately gives $f_{j+1} = 0$, i.e., $f_r = 0$ for all $1 \le r \le k$. Finally, for each fixed $r$, the partitions $\gamma = \beta - (k^k)$ are distinct partitions of $n - k^2 - r$ with at most $k$ parts, so the Schur polynomials $s_\gamma(t_1, \dots, t_k)$ are linearly independent over $\mathbb{Q}$. Hence $b_{(\beta, r)} = 0$ for all $(\beta, r) \in \mathcal{C}_{n,k}^{(1)}$. $\square$

---

## 4. Proof of the Theorem

By Lemma 2, $\{\hat{s}^2_\lambda : \lambda \in \mathcal{C}_n\}$ spans $U_n$. For each $k \in \{1, \dots, \lfloor\sqrt{n}\rfloor\}$, the set $\{\hat{s}^2_\tau : \tau \in \mathcal{C}_{n,k}^{(0)}\} \cup \{w_\lambda : \lambda \in \mathcal{C}_{n,k}^{(1)}\}$ is related to $\{\hat{s}^2_\lambda : \lambda \in \mathcal{C}_{n,k}^{(0)} \sqcup \mathcal{C}_{n,k}^{(1)}\}$ by an invertible unitriangular transformation (each $w_\lambda$ differs from $\hat{s}^2_\lambda$ by a linear combination of $\hat{s}^2_\tau$ with $\tau \in \mathcal{C}_{n,k}^{(0)}$). Thus it suffices to show that
$$\bigcup_{k=1}^{\lfloor\sqrt{n}\rfloor} \Bigl(\{\hat{s}^2_\tau : \tau \in \mathcal{C}_{n,k}^{(0)}\} \cup \{w_\lambda : \lambda \in \mathcal{C}_{n,k}^{(1)}\}\Bigr)$$
is linearly independent over $\mathbb{Q}$.

Suppose
$$\sum_{k=1}^{\lfloor\sqrt{n}\rfloor} \left(\sum_{\tau \in \mathcal{C}_{n,k}^{(0)}} a_\tau\, \hat{s}^2_\tau + \sum_{\lambda \in \mathcal{C}_{n,k}^{(1)}} b_\lambda\, w_\lambda\right) = 0. \tag{5}$$
We prove by upward induction on $k = 1, \dots, \lfloor\sqrt{n}\rfloor$ that $a_\tau = 0$ for all $\tau \in \mathcal{C}_{n,k}^{(0)}$ and $b_\lambda = 0$ for all $\lambda \in \mathcal{C}_{n,k}^{(1)}$. Fix $k$ and assume all coefficients for ranks strictly smaller than $k$ are $0$.

1. Since $\hat{s}^2_\tau \in V_j \oplus V_{j+1}$ for $\tau \in \mathcal{C}_{n,j}^{(0)}$ and $w_\lambda \in V_{j+1}$ for $\lambda \in \mathcal{C}_{n,j}^{(1)}$, projecting (5) onto $V_k$ leaves only the degree-$k$ parts of terms with $\tau \in \mathcal{C}_{n,k}^{(0)}$:
   $$\sum_{\tau \in \mathcal{C}_{n,k}^{(0)}} a_\tau\, \hat{s}_\tau = 0.$$
   By Clifford–Stanley [CS04, Theorem 4.3], the set $\{\hat{s}_\tau : \tau \in \mathcal{C}_{n,k}^{(0)}\}$ is linearly independent over $\mathbb{Q}$. Hence $a_\tau = 0$ for all $\tau \in \mathcal{C}_{n,k}^{(0)}$.

2. With those terms removed, projecting (5) onto $V_{k+1}$ yields
   $$\sum_{\lambda \in \mathcal{C}_{n,k}^{(1)}} b_\lambda\, w_\lambda + \sum_{\tau \in \mathcal{C}_{n,k+1}^{(0)}} a_\tau\, \hat{s}_\tau = 0,$$
   where the second sum is empty if $k = \lfloor\sqrt{n}\rfloor$ and otherwise lies in $S_{k+1}$. Applying $\Phi_k$ and using Lemma 4(1) yields $\sum_{\lambda \in \mathcal{C}_{n,k}^{(1)}} b_\lambda\, \Phi_k(w_\lambda) = 0$. By Lemma 4(3), $b_\lambda = 0$ for all $\lambda \in \mathcal{C}_{n,k}^{(1)}$.

By induction, every coefficient in (5) vanishes. Therefore $\{\hat{s}^2_\lambda : \lambda \in \mathcal{C}_n\}$ is a $\mathbb{Q}$-basis for $U_n$. $\square$

---

## 5. Worked Small Cases

- **$n = 1$:** $\mathcal{C}_1 = \{(1)\}$, $\hat{s}^2_{(1)} = p_1$, basis of size $1$.
- **$n = 2$:** $\mathcal{C}_2 = \{(2), (1,1)\}$, with $\hat{s}^2_{(2)} = \frac{1}{2}p_2 + \frac{1}{2}p_1^2$ and $\hat{s}^2_{(1,1)} = -\frac{1}{2}p_2 + \frac{1}{2}p_1^2$. Here $w_{(1,1)} = \hat{s}^2_{(1,1)} + \hat{s}^2_{(2)} = p_1^2 = \tilde{p}_1^2$ and $\Phi_1(w_{(1,1)}) = t_1^2$.
- **$n = 4$:** $\mathcal{C}_4 = \{(4), (3,1), (2,2)\}$. In the $\tilde{p}_\nu$ basis, $\hat{s}^2_{(4)} = \tilde{p}_4 + \tilde{p}_3\tilde{p}_1 + \frac{1}{2}\tilde{p}_2^2$, $\hat{s}^2_{(3,1)} = -\tilde{p}_4 - \frac{1}{2}\tilde{p}_2^2$, and $\hat{s}^2_{(2,2)} = -\tilde{p}_3\tilde{p}_1 + \tilde{p}_2^2$. We have $w_{(3,1)} = \hat{s}^2_{(3,1)} + \hat{s}^2_{(4)} = \tilde{p}_3\tilde{p}_1$, with $\Phi_1(w_{(3,1)}) = t_1^4 \ne 0$ and $\Phi_1(\hat{s}_{(2,2)}) = 0$. The remaining two partitions lie in $\operatorname{span}_{\mathbb{Q}}(\mathcal{C}_4)$: $\hat{s}^2_{(2,1,1)} = \tilde{p}_4 - \frac{1}{2}\tilde{p}_2^2 = -\hat{s}^2_{(4)} - 2\hat{s}^2_{(3,1)} - \hat{s}^2_{(2,2)}$ (from Lemma 1) and $\hat{s}^2_{(1,1,1,1)} = -\tilde{p}_4 + \tilde{p}_3\tilde{p}_1 + \frac{1}{2}\tilde{p}_2^2 = 2\hat{s}^2_{(4)} + 3\hat{s}^2_{(3,1)} + \hat{s}^2_{(2,2)}$.

## 6. Pure-Integer Verification

[verify.py](verify.py) independently checks every lemma and identity using exact pure-integer arithmetic (zero floating-point operations, zero `Fraction`/`Decimal`/`math` imports, strict AST self-audit):
- Lemma 1 skew-shape validity, size, and $k \times k$ square in rows $1, \dots, k$ for all $n \le 12$, plus exact equality (2) for all $n \le 8$;
- Lemma 2 conjugation identity for all $n \le 11$;
- Lemma 3 $V_k$-cancellation and formula (3) for all $n \le 10$;
- Lemma 4(1) annihilation of $S_{k+1}$ and Lemma 4(2) multivariate polynomial identity (4) for $k = 1..4$;
- Direct rank confirmation $\dim U_n = \dim \operatorname{span}(\mathcal{C}_n) = |\mathcal{C}_n|$ modulo $p = 1000000007$ for $n = 1..14$.

## Reference

- [CS04] Peter Clifford and Richard P. Stanley, *Bottom Schur Functions*, *The Electronic Journal of Combinatorics* **11** (2004), `#R67`, 16 pp., `doi:10.37236/1820` (`arXiv:math/0311382`).
