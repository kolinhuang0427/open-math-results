# Exact Limit of $\mathrm{PoS}(G_k)$ and Improved Lower Bound for Linear Multiset Congestion Games

**Target:** Guy Avni, Orna Kupferman, and Tami Tamir, *Congestion Games with Multisets of Resources and Applications in Synthesis*, *LIPIcs FSTTCS 2015* **45**:365–379 ([`doi:10.4230/LIPIcs.FSTTCS.2015.365`](https://doi.org/10.4230/LIPIcs.FSTTCS.2015.365)), Section 4.1 (p. 371):
> *"We leave open the problem of calculating the exact value the PoS tends to as the number of players increases."*

---

## 1. Generalized Family $G_k(\mathbf{c}, \epsilon)$

We work with a clean generalization parameterized by any vector of positive integers $\mathbf{c} = (c_1, \dots, c_k) \in \mathbb{N}_{\ge 1}^k$ ($k \ge 2$) and a small parameter $\epsilon > 0$. Setting $\mathbf{c} = (1, 1, \dots, 1)$ recovers the exact family $G_k$ of Avni, Kupferman, and Tamir (2015, p. 372).

Let $S_i := \sum_{m=1}^i c_m$ for $1 \le i \le k$, and define for $1 \le j < i \le k$:
$$M(j, i) := \begin{cases} \{1, \dots, i - 1\} & \text{if } j = 1, \\ \{j + 1, \dots, i - 1\} & \text{if } 2 \le j < i, \end{cases} \qquad \ell(j, i) := c_i + \sum_{m \in M(j, i)} c_m = \begin{cases} S_i & \text{if } j = 1, \\ S_i - S_j & \text{if } 2 \le j < i. \end{cases}$$

We construct a rooted forest of resource types (each type $r$ has an owner $\mathrm{ow}(r) \in \{1, \dots, k\}$, a positive rational weight $x_r$, and an ownership multiplicity $l_r \in \mathbb{N}_{\ge 1}$):
- **Player $1$:** Introduce a single root resource type $r_0 = e_{1,1}$ with $\mathrm{ow}(r_0) = 1$, $x_{r_0} = 1$, and $l_{r_0} = c_1$. Set $O_1 = N_1 = \{(r_0, c_1)\}$ (so Player $1$ has a single strategy $\Sigma_1 = \{O_1\}$).
- **Player $i$ ($2 \le i \le k$):** Assume resource types and sets $O_1, \dots, O_{i-1}$ are defined, pairwise disjoint. Let $\mathcal{R}_{<i} := \bigcup_{j=1}^{i-1} O_j$ (identified as the set of resource types owned by players $1, \dots, i-1$).
  - Define the strategy $N_i$ to select every resource type $r \in \mathcal{R}_{<i}$ with multiplicity $c_i$:
    $$N_i := \{(r, c_i) : r \in \mathcal{R}_{<i}\}.$$
  - For each $r \in \mathcal{R}_{<i}$ with $j = \mathrm{ow}(r)$, introduce a fresh child resource type $r' = \mathrm{ch}_i(r)$ with owner $\mathrm{ow}(r') = i$, multiplicity $l_{r'} = \ell(j, i) \in \mathbb{N}_{\ge 1}$, and weight
    $$x_{r'} := \frac{c_i \, x_r}{l_{r'}}.$$
    Define $O_i := \{(r', l_{r'}) : r' = \mathrm{ch}_i(r),\; r \in \mathcal{R}_{<i}\}$. Set $\Sigma_i = \{O_i, N_i\}$.

*(Check against p. 372 of FSTTCS 2015: when $c_1 = \dots = c_k = 1$, scaling every weight $x_r$ by $x_k = k!$ yields the exact game $G_k$! Indeed, along any ancestor chain $1 = j_0 < j_1 < \dots < j_t = i$, the product of denominators is $\prod_{s=1}^t \ell(j_{s-1}, j_s) = j_1 \prod_{s=2}^t (j_s - j_{s-1})$, whose factors are positive integers summing to $i \le k$, so their product divides $i!$ and hence $k!$ (since $d! \ge d$ for all $d \ge 1$ and multinomial coefficients are integers). Note also that the conference text writes $O_i^k$ inside the definition of $N_i^k$, a typographical error for $O_j^k$ confirmed by the explicit games $G_2, G_3$ immediately preceding it. For general $\mathbf{c} \in \mathbb{N}_{\ge 1}^k$, multiplying all $x_r$ by the least common multiple $D(\mathbf{c})$ of all denominators yields positive integer counts $D(\mathbf{c}) x_r \in \mathbb{N}_{\ge 1}$ of identical unit-latency resources, without changing any cost ratio. Equivalently, each resource type $r$ is replicated into $D(\mathbf{c}) x_r$ distinct resources sharing the same latency function.)*

Let $e_{i,1}$ denote the unique resource type in $O_i$ with parent $r_0 = e_{1,1}$ (i.e., $e_{i,1} = \mathrm{ch}_i(r_0)$), which has $l_{e_{i,1}} = S_i$ and $x_{e_{i,1}} = c_i / S_i$ (before scaling by $D(\mathbf{c})$). Define the linear latency functions (with parameter $\epsilon > 0$):
- For every $2 \le i \le k$, resource type $e_{i,1}$ has latency $f_{e_{i,1}}(L) = (1 + (2 S_k)^i \epsilon) L$.
- Every other resource type $r$ (including $r_0$ and all $e_{i,b}$ with $b \ge 2$) has identity latency $f_r(L) = L$.

Note that every slope satisfies $a_e \ge 1$ as assumed in §2 of the paper. Write $G_k(\mathbf{c}, \epsilon)$ for this linear MCG, and write $\mathrm{cost}_{\mathrm{id}}$ for costs evaluated at $\epsilon = 0$ (all latencies equal to identity). Let $\bar{O} = \langle O_1, O_2, \dots, O_k \rangle$ and $\bar{N} = \langle O_1, N_2, \dots, N_k \rangle$.

---

## 2. Exact Indifference, Unique PNE, and Unique Social Optimum

### Lemma 1 (Generalized Claim 8 — Exact Indifference)
*For every $k \ge 2$, every $\mathbf{c} \in \mathbb{N}_{\ge 1}^k$, every player $i \in \{2, \dots, k\}$, and every strategy profile $P = \langle s_1, \dots, s_k \rangle$ with $s_i = O_i$,*
$$\mathrm{cost}_{\mathrm{id}, i}(P) = \mathrm{cost}_{\mathrm{id}, i}(P[i \leftarrow N_i]).$$

**Proof.** Let $P' = P[i \leftarrow N_i]$. Write $L_{r, <i}(P) := \sum_{m=1}^{i-1} L_{r, m}(P)$ and $L_{r, >i}(P) := \sum_{m=i+1}^k L_{r, m}(P)$. (Note that $O_i$ is never used by players $m < i$, while each player $m > i$ uses every resource in $\mathcal{R}_{<i} \cup O_i$ with multiplicity $c_m$ if $s_m = N_m$ and $0$ if $s_m = O_m$.) Using $x_{r'} l_{r'} = c_i x_r$ for $r' = \mathrm{ch}_i(r)$, player $i$'s identity-latency costs in $P$ and $P'$ are
$$\mathrm{cost}_{\mathrm{id}, i}(P) = \sum_{r' \in O_i} x_{r'} l_{r'} \bigl(l_{r'} + L_{r', >i}(P)\bigr) = \sum_{r \in \mathcal{R}_{<i}} c_i x_r \, \ell(\mathrm{ow}(r), i) + \sum_{r' \in O_i} x_{r'} l_{r'} L_{r', >i}(P),$$
$$\mathrm{cost}_{\mathrm{id}, i}(P') = \sum_{r \in \mathcal{R}_{<i}} c_i x_r \bigl(c_i + L_{r, <i}(P) + L_{r, >i}(P)\bigr).$$
Observe that for every player $m > i$: if $s_m = O_m$, player $m$ contributes $0$ to both $L_{r', >i}(P)$ and $L_{r, >i}(P)$; if $s_m = N_m$, player $m$ contributes $c_m$ to every $r' \in O_i$ and every $r \in \mathcal{R}_{<i}$, so its net contribution to $\mathrm{cost}_{\mathrm{id}, i}(P') - \mathrm{cost}_{\mathrm{id}, i}(P)$ is
$$c_m \left(\sum_{r \in \mathcal{R}_{<i}} c_i x_r - \sum_{r' \in O_i} x_{r'} l_{r'}\right) = c_m \sum_{r \in \mathcal{R}_{<i}} (c_i x_r - c_i x_r) = 0.$$
Thus the $L_{\cdot, >i}(P)$ terms cancel identically. Subtracting the remaining terms and dividing by $c_i > 0$ gives
$$\frac{\mathrm{cost}_{\mathrm{id}, i}(P') - \mathrm{cost}_{\mathrm{id}, i}(P)}{c_i} = \sum_{r \in \mathcal{R}_{<i}} x_r \left(L_{r, <i}(P) - \sum_{m \in M(\mathrm{ow}(r), i)} c_m\right).$$
Regroup this double sum by player $m \in \{1, \dots, i - 1\}$:
- For $m = 1$: player $1$ always plays $O_1 = \{(r_0, c_1)\}$, contributing $c_1 x_{r_0}$ to the first term, which cancels $-c_1 x_{r_0}$ from $1 \in M(1, i)$ in the second term.
- For $m \ge 2$ with $s_m = N_m$: player $m$ contributes $c_m$ to every $r \in \mathcal{R}_{<m}$ and $0$ to $O_m$. Notice $m \in M(\mathrm{ow}(r), i) \iff \mathrm{ow}(r) < m \iff r \in \mathcal{R}_{<m}$. Thus player $m$'s contribution cancels identically.
- For $m \ge 2$ with $s_m = O_m$: player $m$ contributes $0$ to every $r \in \mathcal{R}_{<m}$ and $l_{r'}$ to each child $r' = \mathrm{ch}_m(r) \in O_m$. Thus player $m$'s net contribution is
  $$\sum_{r' \in O_m} x_{r'} l_{r'} - \sum_{r \in \mathcal{R}_{<m}} c_m x_r = \sum_{r \in \mathcal{R}_{<m}} (c_m x_r - c_m x_r) = 0.$$
Every player $m \in \{1, \dots, i-1\}$ contributes $0$, so $\mathrm{cost}_{\mathrm{id}, i}(P') = \mathrm{cost}_{\mathrm{id}, i}(P)$. $\square$

### Lemma 2 (Unique PNE and Unique Social Optimum)
*For every $k \ge 2$ and $\mathbf{c} \in \mathbb{N}_{\ge 1}^k$:*
1. *For every $\epsilon > 0$, strategy $N_i$ is strictly dominant for every player $i \in \{2, \dots, k\}$ in $G_k(\mathbf{c}, \epsilon)$. Hence $\bar{N}$ is the unique PNE of $G_k(\mathbf{c}, \epsilon)$.*
2. *Under identity latency, $\bar{O}$ is the unique strict social optimum: $\mathrm{cost}_{\mathrm{id}}(P) > \mathrm{cost}_{\mathrm{id}}(\bar{O})$ for all $P \ne \bar{O}$. Consequently, there exists $\epsilon_0(\mathbf{c}) > 0$ such that for all $0 < \epsilon < \epsilon_0(\mathbf{c})$, $\bar{O}$ is the unique social optimum of $G_k(\mathbf{c}, \epsilon)$, and*
   $$\mathrm{PoS}(\mathbf{c}) := \lim_{\epsilon \to 0^+} \mathrm{PoS}\bigl(G_k(\mathbf{c}, \epsilon)\bigr) = \frac{\mathrm{cost}_{\mathrm{id}}(\bar{N})}{\mathrm{cost}_{\mathrm{id}}(\bar{O})}.$$

**Proof.**
**(1)** Fix $i \in \{2, \dots, k\}$ and any profile $P$ with $s_i = O_i$, and let $P' = P[i \leftarrow N_i]$. By Lemma 1, the identity-latency costs cancel, leaving only the $\epsilon$-terms on $e_{2,1}, \dots, e_{i,1}$. In $P$, players $m > i$ contribute non-negative load $L_{e_{i,1}, >i}(P) \ge 0$ to $e_{i,1}$, so
$$\mathrm{cost}_i(P) - \mathrm{cost}_i(P') = (2 S_k)^i \epsilon \, x_{e_{i,1}} l_{e_{i,1}} \bigl(l_{e_{i,1}} + L_{e_{i,1}, >i}(P)\bigr) - \sum_{j=2}^{i-1} (2 S_k)^j \epsilon \, x_{e_{j,1}} c_i \, L_{e_{j,1}}(P')$$
$$\ge (2 S_k)^i \epsilon \, x_{e_{i,1}} l_{e_{i,1}}^2 - \sum_{j=2}^{i-1} (2 S_k)^j \epsilon \, x_{e_{j,1}} c_i \, L_{e_{j,1}}(P').$$
We have $x_{e_{i,1}} l_{e_{i,1}}^2 = c_i S_i$ and $x_{e_{j,1}} = c_j / S_j \le 1$. Because $L_{e_{j,1}}(P') \le S_k$ holds for every profile $P'$, we obtain:
- Extra cost on $e_{i,1}$ in $P$: $\epsilon_i c_i S_i = (2 S_k)^i \epsilon c_i S_i$.
- Extra cost on $e_{j,1}$ ($2 \le j \le i-1$) in $P'$: $\epsilon_j (c_j / S_j) c_i L_{e_{j,1}}(P') \le (2 S_k)^j \epsilon c_i S_k$.
- Summing over $j = 2, \dots, i-1$ gives
  $$\sum_{j=2}^{i-1} (2 S_k)^j \epsilon c_i S_k \le \epsilon c_i S_k \cdot \frac{(2 S_k)^i}{2 S_k - 1} < \epsilon c_i S_i (2 S_k)^i,$$
  since $S_i \ge 1$ and $2 S_k - 1 \ge S_k$ (in fact $2 S_k - 1 \ge 2 \cdot 2 - 1 = 3 > 1$, so $S_k / (2 S_k - 1) \le 2/3 < 1 \le S_i$!).
Thus $\mathrm{cost}_i(P) - \mathrm{cost}_i(P') > 0$ for EVERY profile $P$ with $s_i = O_i$ (regardless of all players $m \ne i$, including $m > i$!). Hence $N_i$ is strictly dominant for every $i \ge 2$, and $\bar{N}$ is the unique PNE of $G_k(\mathbf{c}, \epsilon)$ for every $\epsilon > 0$.

**(2)** Define the exact potential function for identity latency (matching Theorem 3 of the paper):
$$\Phi(P) := \sum_r x_r \cdot \frac{L_r(P)^2 + \sum_{m=1}^k L_{r,m}(P)^2}{2}.$$
(For any resource $r$, setting $L_{-i} = L_r(P) - L_{r,i}(P)$ and $u = L_{r,i}(P)$, we have $\frac{1}{2}((L_{-i} + u)^2 + u^2 + \sum_{m \ne i} L_{r,m}^2) = \frac{1}{2}(L_{-i}^2 + \sum_{m \ne i} L_{r,m}^2) + u(L_{-i} + u)$, so changing player $i$'s strategy changes $\Phi$ by the exact change in $\mathrm{cost}_{\mathrm{id}, i}$.)
By Lemma 1, changing any player $i \ge 2$ from $O_i$ to $N_i$ leaves $\Phi$ unchanged. Hence $\Phi(P) = \Phi(\bar{O})$ for all $2^{k-1}$ profiles $P$. In $\bar{O}$, every resource $r$ is used only by its owner, so $\sum_m L_{r,m}(\bar{O})^2 = L_r(\bar{O})^2$ and therefore $\Phi(\bar{O}) = \mathrm{cost}_{\mathrm{id}}(\bar{O})$. Writing $S_2(P) := \sum_r x_r \sum_{m=1}^k L_{r,m}(P)^2$, we obtain the exact identity
$$\mathrm{cost}_{\mathrm{id}}(P) = 2\Phi(P) - S_2(P) = 2\,\mathrm{cost}_{\mathrm{id}}(\bar{O}) - S_2(P) \qquad \forall P. \tag{1}$$
For any player $i \ge 2$ and any profile $P$ with $s_i = O_i$, switching player $i$ from $O_i$ to $N_i$ changes $S_2$ by
$$S_2(P[i \leftarrow N_i]) - S_2(P) = \sum_{r \in \mathcal{R}_{<i}} x_r c_i^2 - \sum_{r' \in O_i} x_{r'} l_{r'}^2 = \sum_{r \in \mathcal{R}_{<i}} x_r c_i (c_i - \ell(\mathrm{ow}(r), i)) < 0,$$
because $\ell(\mathrm{ow}(r), i) \ge c_i$ for every $r \in \mathcal{R}_{<i}$, and for $r = r_0$ we have $\ell(1, i) = S_i = c_1 + \dots + c_i > c_i$ (as $c_1 \ge 1$). Therefore, starting from any $P \ne \bar{O}$ and switching every player $i$ playing $N_i$ to $O_i$ strictly increases $S_2$, giving $S_2(P) < S_2(\bar{O})$ and hence $\mathrm{cost}_{\mathrm{id}}(P) > \mathrm{cost}_{\mathrm{id}}(\bar{O})$ by (1).

Finally, since there are finitely many ($2^{k-1}$) profiles and $\mathrm{cost}_{G_k(\mathbf{c},\epsilon)}(P) = \mathrm{cost}_{\mathrm{id}}(P) + \epsilon \cdot g(P)$ is affine in $\epsilon$ for every $P$, the strict minimizer $\bar{O}$ remains the unique social optimum for all sufficiently small $\epsilon > 0$, and $\mathrm{PoS}(G_k(\mathbf{c}, \epsilon)) = \mathrm{cost}_{G_k(\mathbf{c},\epsilon)}(\bar{N}) / \mathrm{cost}_{G_k(\mathbf{c},\epsilon)}(\bar{O}) \to \mathrm{cost}_{\mathrm{id}}(\bar{N}) / \mathrm{cost}_{\mathrm{id}}(\bar{O})$ as $\epsilon \to 0^+$. $\square$

---

## 3. Exact Convolution Recurrence

For $1 \le i \le k$, define the total weight of resource types owned by player $i$:
$$a_i := \sum_{r \in O_i} x_r.$$
Then $a_1 = 1$, and for $2 \le i \le k$, grouping $r' = \mathrm{ch}_i(r) \in O_i$ by $j = \mathrm{ow}(r) < i$:
$$a_i = \sum_{j=1}^{i-1} \sum_{r \in O_j} \frac{c_i x_r}{\ell(j, i)} = c_i \sum_{j=1}^{i-1} \frac{a_j}{\ell(j, i)}. \tag{2}$$
In $\bar{O}$, each resource $r' = \mathrm{ch}_i(r) \in O_i$ ($i \ge 2$) contributes $x_{r'} l_{r'}^2 = c_i x_r \ell(j, i)$ (and $r_0$ contributes $c_1^2$). Hence
$$\mathrm{cost}_{\mathrm{id}}(\bar{O}) = c_1^2 + \sum_{i=2}^k c_i \sum_{j=1}^{i-1} a_j \, \ell(j, i). \tag{3}$$
In $\bar{N}$, $r_0$ has total load $S_k$, and each $r \in O_i$ ($i \ge 2$) is used by players $i + 1, \dots, k$ with multiplicity $c_m$ each, giving total load $S_k - S_i$. Hence
$$\mathrm{cost}_{\mathrm{id}}(\bar{N}) = S_k^2 + \sum_{i=2}^k a_i (S_k - S_i)^2. \tag{4}$$
(As a cross-check, $S_2(\bar{N}) = \sum_{m=1}^k c_m^2 + \sum_{i=2}^k a_i \sum_{m=i+1}^k c_m^2$, and (1) gives $\mathrm{cost}_{\mathrm{id}}(\bar{N}) = 2\,\mathrm{cost}_{\mathrm{id}}(\bar{O}) - S_2(\bar{N})$.)

---

## 4. Main Theorem: Exact Limit $\lim_{k \to \infty} \mathrm{PoS}(G_k) = 2 - \frac{1}{e}$

### Theorem 1 (Settlement of FSTTCS 2015 §4.1, p. 371)
*For the family $G_k = G_k((1, \dots, 1), \epsilon)$ of Avni, Kupferman, and Tamir (2015),*
$$\lim_{k \to \infty} \lim_{\epsilon \to 0^+} \mathrm{PoS}(G_k(\epsilon)) = 2 - \frac{1}{e} \approx 1.6321205588285577\ldots$$

**Proof.** Set $c_1 = \dots = c_k = 1$, so $S_i = i$, $\ell(1, i) = i$, and $\ell(j, i) = i - j$ for $2 \le j < i$. (Note that the sequence $\{a_i\}_{i \ge 1}$ does not depend on $k$!) Thus $a_1 = 1$, and for all $i \ge 2$,
$$a_i = \frac{1}{i} + \sum_{j=2}^{i-1} \frac{a_j}{i - j}. \tag{5}$$

**Step 1: Generating function and radius of convergence.**
First, by induction on $i \ge 2$, $a_i \le 2^i$: for $i = 2$, $a_2 = \frac{1}{2} \le 4$; for $i \ge 3$,
$$a_i \le \frac{1}{i} + \sum_{j=2}^{i-1} a_j \le \frac{1}{2} + \sum_{j=2}^{i-1} 2^j = \frac{1}{2} + 2^i - 4 < 2^i.$$
Hence the power series $A(z) := \sum_{i=2}^\infty a_i z^i$ converges absolutely on the open disk $\{|z| < \tfrac{1}{2}\}$. Using the principal branch of the logarithm (holomorphic on $\mathbb{C} \setminus [1, \infty)$, with $-\ln(1 - z) = \sum_{m=1}^\infty z^m / m$ converging absolutely on $\mathbb{D} := \{|z| < 1\}$), multiplying (5) by $z^i$ and summing over $i \ge 2$ yields, via absolute convergence / Cauchy multiplication on $\{|z| < \tfrac{1}{2}\}$,
$$A(z) = \bigl(-\ln(1 - z) - z\bigr) + A(z)\bigl(-\ln(1 - z)\bigr).$$
Rearranging gives $\bigl(1 + \ln(1 - z)\bigr) A(z) = -\ln(1 - z) - z$, and hence
$$\bigl(1 + \ln(1 - z)\bigr)\bigl(1 + A(z)\bigr) = 1 - z \qquad \text{for all } |z| < \tfrac{1}{2}. \tag{6}$$

**Step 2: Unique simple pole in $\mathbb{D}$ and exact asymptotics of $a_k$.**
Consider $g(z) := 1 + \ln(1 - z)$ on $\mathbb{D}$. For every $z \in \mathbb{D}$, $\operatorname{Re}(1 - z) > 0$, so $|\operatorname{Im} \ln(1 - z)| < \pi/2$. Consequently, $g(z) = 0 \iff \ln(1 - z) = -1 \iff 1 - z = e^{-1}$ (since $\exp$ is injective on $\{w \in \mathbb{C} : |\operatorname{Im} w| < \pi/2\}$). Thus $z_0 := 1 - e^{-1}$ is the **unique** zero of $g$ in $\mathbb{D}$. Since $2 < e < 4$, we have $\tfrac{1}{2} < z_0 < \tfrac{3}{4} < 1$.

Moreover, $g'(z_0) = -\frac{1}{1 - z_0} = -e \ne 0$, so $z_0$ is a simple zero of $g$. By (6), $f(z) := \frac{1 - z}{1 + \ln(1 - z)}$ is meromorphic on $\mathbb{D}$, agrees with $1 + A(z)$ on $\{|z| < \tfrac{1}{2}\}$, and has a unique simple pole in $\mathbb{D}$ at $z_0$, with residue
$$\operatorname{Res}_{z = z_0} f(z) = \frac{1 - z_0}{g'(z_0)} = \frac{e^{-1}}{-e} = -e^{-2}.$$
Therefore,
$$R(z) := f(z) - \frac{e^{-2}}{z_0 - z} = \sum_{k=0}^\infty r_k z^k$$
has a removable singularity at $z_0$ and extends holomorphically to all of $\mathbb{D}$. Since $\frac{e^{-2}}{z_0 - z} = \sum_{k=0}^\infty \alpha \beta^k z^k$ where $\alpha := \frac{e^{-2}}{z_0} = \frac{1}{e(e - 1)} > 0$ and $\beta := \frac{1}{z_0} = \frac{e}{e - 1}$, matching Taylor coefficients at $z = 0$ gives
$$a_k = \alpha \beta^k + r_k \qquad \text{for all } k \ge 2. \tag{7}$$
Because $R$ is holomorphic on $\mathbb{D}$, it is continuous on the compact circle $\{|z| = \tfrac{3}{4}\} \subset \mathbb{D}$, so $C := \max_{|z| = 3/4} |R(z)| < \infty$. By Cauchy's integral estimate,
$$|r_k| \le C \left(\frac{4}{3}\right)^k \qquad \text{for all } k \ge 0. \tag{8}$$
Observe that $z_0 < \tfrac{3}{4}$ implies $\tfrac{4}{3} < \frac{1}{z_0} = \beta$, so $\gamma := \frac{4}{3\beta} \in (0, 1)$.

**Step 3: Asymptotics of $\mathrm{cost}_{\mathrm{id}}(\bar{N})$ and $\mathrm{cost}_{\mathrm{id}}(\bar{O})$.**
From (4) with $c_i = 1$ and $S_i = i$, substituting $m = k - i$ and (7):
$$\mathrm{cost}_{\mathrm{id}}(\bar{N}) = k^2 + \sum_{m=0}^{k-2} m^2 a_{k-m} = \alpha \beta^k \sum_{m=0}^{k-2} m^2 z_0^m + \left(k^2 + \sum_{m=0}^{k-2} m^2 r_{k-m}\right).$$
Using (8),
$$\frac{1}{\alpha \beta^k} \left|k^2 + \sum_{m=0}^{k-2} m^2 r_{k-m}\right| \le \frac{k^2}{\alpha \beta^k} + \frac{C}{\alpha} \gamma^k \sum_{m=0}^\infty m^2 \left(\frac{3}{4}\right)^m \xrightarrow{k \to \infty} 0,$$
since $\beta > 1$ and $0 < \gamma < 1$, and $\sum_{m=0}^\infty m^2 (\frac{3}{4})^m < \infty$. Since $0 < z_0 < 1$, $\sum_{m=0}^{k-2} m^2 z_0^m \to \sum_{m=0}^\infty m^2 z_0^m = \frac{z_0(1 + z_0)}{(1 - z_0)^3}$. Therefore:
$$\frac{\mathrm{cost}_{\mathrm{id}}(\bar{N})}{\alpha \beta^k} \xrightarrow{k \to \infty} \frac{z_0(1 + z_0)}{(1 - z_0)^3}. \tag{9}$$

From (3) with $c_i = 1$, exchanging the order of summation gives
$$\mathrm{cost}_{\mathrm{id}}(\bar{O}) = 1 + \sum_{i=2}^k i + \sum_{j=2}^{k-1} a_j \sum_{i=j+1}^k (i - j) = \frac{k(k + 1)}{2} + \sum_{m=1}^{k-2} \frac{m(m + 1)}{2} \, a_{k-m}.$$
Substituting (7), the error term is bounded in absolute value, after dividing by $\alpha \beta^k$, by
$$\frac{k(k + 1)}{2\alpha \beta^k} + \frac{C}{\alpha} \gamma^k \sum_{m=1}^\infty \frac{m(m + 1)}{2} \left(\frac{3}{4}\right)^m \xrightarrow{k \to \infty} 0.$$
Meanwhile $\sum_{m=1}^{k-2} \frac{m(m + 1)}{2} z_0^m \to \sum_{m=1}^\infty \binom{m + 1}{2} z_0^m = \frac{z_0}{(1 - z_0)^3} > 0$. Therefore:
$$\frac{\mathrm{cost}_{\mathrm{id}}(\bar{O})}{\alpha \beta^k} \xrightarrow{k \to \infty} \frac{z_0}{(1 - z_0)^3} > 0. \tag{10}$$

*(Algebraic identities used in (9)–(10), valid for all $|z| < 1$: differentiating $(1 - z)^{-1} = \sum_{m \ge 0} z^m$ twice gives $\sum_{m \ge 1} m(m+1) z^{m-1} = 2(1 - z)^{-3}$, so $\sum_{m \ge 1} \frac{m(m+1)}{2} z^m = \frac{z}{(1 - z)^3}$; and subtracting $\sum_{m \ge 1} m z^m = \frac{z}{(1 - z)^2}$ gives $\sum_{m \ge 0} m^2 z^m = \frac{2z}{(1 - z)^3} - \frac{z}{(1 - z)^2} = \frac{z(1 + z)}{(1 - z)^3}$.)*

**Step 4: Ratio.**
Dividing (9) by (10) and applying Lemma 2 gives
$$\lim_{k \to \infty} \lim_{\epsilon \to 0^+} \mathrm{PoS}(G_k(\epsilon)) = \lim_{k \to \infty} \frac{\mathrm{cost}_{\mathrm{id}}(\bar{N})}{\mathrm{cost}_{\mathrm{id}}(\bar{O})} = \frac{z_0(1 + z_0) / (1 - z_0)^3}{z_0 / (1 - z_0)^3} = 1 + z_0 = 2 - \frac{1}{e}. \quad \square$$

*(Remark: As a sanity check against Remark 10 of the paper, $S_2(\bar{N}) = k + \sum_{m=1}^{k-2} m \, a_{k-m}$ satisfies $S_2(\bar{N})/(\alpha \beta^k) \to \frac{z_0}{(1-z_0)^2}$, so $S_2(\bar{N})/\mathrm{cost}_{\mathrm{id}}(\bar{O}) \to 1 - z_0 = e^{-1}$, confirming $\mathrm{cost}_{\mathrm{id}}(\bar{N})/\mathrm{cost}_{\mathrm{id}}(\bar{O}) = 2 - S_2(\bar{N})/\mathrm{cost}_{\mathrm{id}}(\bar{O}) \to 2 - e^{-1}$.)*

---

## 5. Bonus Theorem: Improving Theorem 7's Lower Bound from $1.6316$ to $> 1.807967$

### Theorem 2
*For integers $k = 180$, $p = 100$, $q = 81$, and $c_i := p^{k-i} q^{i-1} \in \mathbb{N}_{\ge 1}$ ($1 \le i \le k$), the linear MCG $G_{180}(\mathbf{c}, \epsilon)$ (with weights scaled to positive integers by $D(\mathbf{c})$ and $\epsilon_j = (2 S_k)^j \epsilon$) satisfies, for all sufficiently small $\epsilon > 0$,*
$$\mathrm{PoS}\bigl(G_{180}(\mathbf{c}, \epsilon)\bigr) > 1.807967.$$

**Proof.** By Lemma 2, for all $0 < \epsilon < \epsilon_0(\mathbf{c})$, $\bar{N}$ is the unique PNE and $\bar{O}$ is the unique social optimum, and $\lim_{\epsilon \to 0^+} \mathrm{PoS}(G_{180}(\mathbf{c}, \epsilon)) = \mathrm{cost}_{\mathrm{id}}(\bar{N}) / \mathrm{cost}_{\mathrm{id}}(\bar{O})$, where $\mathrm{cost}_{\mathrm{id}}(\bar{O})$ and $\mathrm{cost}_{\mathrm{id}}(\bar{N})$ are given exactly by the positive-term recurrence (2)–(4). Because all terms in (2)–(4) are positive, replacing each exact division $c_i a_j / \ell(j, i)$ by integer floor (lower bound) and ceiling (upper bound) at fixed scale $B = 10^{50}$ produces certified exact rational bounds
$$\frac{1807967316147}{10^{12}} \le \frac{\mathrm{cost}_{\mathrm{id}}(\bar{N})}{\mathrm{cost}_{\mathrm{id}}(\bar{O})} \le \frac{1807967316148}{10^{12}},$$
verified deterministically with pure integer arithmetic in `verify.py`. Hence for sufficiently small $\epsilon > 0$, $\mathrm{PoS}(G_{180}(\mathbf{c}, \epsilon)) > 1.807967$. $\square$

*(Remark: Theorem 2 beats Theorem 7's lower bound $1.6316$ by $+0.1763$ and beats $\lim_k \mathrm{PoS}(G_k) = 2 - 1/e \approx 1.6321$ by $+0.1758$, reducing the gap to Theorem 6's upper bound $2$ from $0.3684$ to $0.1920$. Notice it remains slightly below the midpoint $\frac{1.631 + 2}{2} = 1.8155$ referenced in Remark 10, so the exact supremum of $\mathrm{PoS}$ over all linear MCGs remains open in $[1.807967, 2]$.)*
