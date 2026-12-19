# Settlement: `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` Parameterized by Budget per Issue Are in $\mathsf{FPT}$

## Theorem

Under the exact definitions of Binkele-Raible, Erdélyi, Fernau, Goldsmith, Mattei, and Rothe (`arXiv:0906.4431v4`, *ADT 2009* LNCS **5783** / *Discrete Optimization* **11**:1–21, 2014), parameterized by the **budget per issue** $\kappa \in \{\lfloor B/n \rfloor, \lceil B/n \rceil, B/n\}$ (for $n \ge 1$; trivial NO if $n = 0$ since $O > 0$):

1. **`MB-SM-PLP-WIW` (Table 2 / `tab:plpiw`, line 2274)** is in **$\mathsf{FPT}$**, solvable in deterministic log-cost RAM time $O\bigl((\kappa + 1) \cdot n^2 \cdot |I| + |I|^2 \log |I|\bigr)$ (in fact **linear** in $\kappa$ and polynomial in $|I|$).
2. **`MB-AM-PLP-WIW` (Table 2 / `tab:plpiw`, line 2276)** is in **$\mathsf{FPT}$**, solvable in deterministic log-cost RAM time $O\bigl((\kappa + 1) \cdot n \cdot |I|^2\bigr)$ (in fact **linear** in $\kappa$ and polynomial in $|I|$).

*(On a multi-tape Turing machine, replacing each table lookup by a linear scan adds at most a factor of the table size, keeping runtime $O\bigl((\kappa + 1)^2 \cdot \mathrm{poly}(|I|)\bigr)$, hence still in $\mathsf{FPT}$.)*

In particular, both problems are not only in $\mathsf{FPT} = \mathsf{W}[0]$ (settling lines 4170–4183 of `arXiv:0906.4431v4`), their dependence on $\kappa$ is linear rather than exponential.

---

## Proof

Let $I = (P, C_P, \vec{W}, O, B, t)$ be an instance of `MB-Y-PLP-WIW` ($\mathrm{Y} \in \{\mathrm{SM}, \mathrm{AM}\}$), with $m$ voters, $n$ issues, discretization level $k \in \mathbb{N}$ (denominator $k + 1$), normalized cost matrix $C_P$ of size $(m \cdot n) \times (k + 2)$, issue weights $\vec{W} = (w_1, \dots, w_n) \in \mathbb{N}_{>0}^n$, objective $O \in \mathbb{N}_{>0}$, budget $B \in \mathbb{N}$, and threshold $t = a_t / b_t \in \mathbb{Q}_{[0,1[}$ ($a_t \in \mathbb{N}$, $b_t \in \mathbb{N}_{>0}$).

### Step 0: Boundary Cases and Upper Bound on $B$

- If $n = 0$, the total weight of passed issues is $0 < O$ (since $O \in \mathbb{N}_{>0}$); return **NO**.
- If $m = 0$, no issue can achieve strict or average majority; return **NO**.
- Otherwise $n \ge 1$ and $m \ge 1$. Under every standard convention for the parameter "budget per issue" (`arXiv:0906.4431v4`, lines 2491, 2628, 2714, 2868):
  - if $\kappa = B/n \in \mathbb{Q}_{\ge 0}$, then $B = \kappa n < (\kappa + 1) n$;
  - if $\kappa = \lfloor B/n \rfloor \in \mathbb{N}$, then $B \le (\kappa + 1) n - 1 < (\kappa + 1) n$;
  - if $\kappa = \lceil B/n \rceil \in \mathbb{N}$, then $B \le \kappa n < (\kappa + 1) n$.
  In all three cases,
  $$B \le (\kappa + 1) \cdot n,$$
  and because $B$ is part of the input $I$ in binary, $\log_2(B + 2) = O(|I|)$ as well. We also have $m n (k + 2) \le |I|$ (from the explicit cost matrix $C_P$), $|a_t| + |b_t| \le |I|$, $|O| \le |I|$, and $\sum_{j=1}^n |w_j| \le |I|$ (so $\log_2(\sum_{j=1}^n w_j) \le |I|$).

  Precompute once the two exact integer thresholds
  $$L^* := \left\lfloor \frac{(k + 1) a_t}{b_t} \right\rfloor \in \{0, \dots, k\}, \qquad S^* := \left\lfloor \frac{m (k + 1) a_t}{b_t} \right\rfloor \in \{0, \dots, m(k + 1) - 1\}$$
  in $O(|I|^2)$ bit operations via schoolbook multiplication and division (since $m, k + 1 \le |I|$ and $|a_t|, |b_t| \le |I|$). For any integer $z$, $z \cdot b_t > (k+1) a_t \iff z > L^*$ and $z \cdot b_t > m(k+1) a_t \iff z > S^*$.

*(This immediately also follows from Theorem 5.6 / `thm-issueweighted-FPT`, lines 3133–3136, where the authors note an $O(n \cdot 2^{|B|}) = O(n \cdot B)$ dynamic program for `0/1 Knapsack` without substituting $B \le (\kappa + 1) n$. Below we give the complete self-contained algorithm and bit-complexity bound for both `SM` and `AM`.)*

### Step 1: Decoupling Issues and Computing Minimum Per-Issue Costs $d_j$

Because sequential microbribery donations to the same voter-issue pair $(i, j)$ simply subtract their sum from every numeric entry of $c_{i,j}$ (lines 881–889), a valid microbribery strategy is specified without loss of generality by a matrix $(d_{i,j}) \in \mathbb{N}^{m \times n}$ with $\sum_{j=1}^n \sum_{i=1}^m d_{i,j} \le B$. Writing $p_{i,j}^{\mathrm{num}}(d) := \max\{\ell \in \{0, \dots, k+1\} \mid c_{i,j}[\ell] = \text{--} \text{ or } c_{i,j}[\ell] \le d\}$, the acceptance condition for issue $j$ depends **solely** on column $j$'s payments $(d_{1,j}, \dots, d_{m,j})$.

Therefore, letting $d_j \in \{0, \dots, B\} \cup \{\infty\}$ be the minimum total cost $\sum_{i=1}^m d_{i,j}$ (at most $B$) needed to make issue $j$ pass (or $\infty$ if no such vector within budget $B$ exists), there exists a valid microbribery passing a set of issues of total weight $\ge O$ **if and only if** there exists a subset $J \subseteq \{1, \dots, n\}$ such that
$$\sum_{j \in J} d_j \le B \qquad \text{and} \qquad \sum_{j \in J} w_j \ge O.$$
*(Proof: ($\Rightarrow$) Given a valid $(d_{i,j})$ passing $J$, by definition $d_j \le \sum_{i=1}^m d_{i,j}$ for each $j \in J$, so $\sum_{j \in J} d_j \le \sum_{j \in J} \sum_{i=1}^m d_{i,j} \le B$. ($\Leftarrow$) Given $J$ with $\sum_{j \in J} d_j \le B$, each $d_j$ is finite, so concatenate an optimal payment vector for each $j \in J$ and set $d_{i,j} = 0$ for all $j \notin J$; total cost is $\sum_{j \in J} d_j \le B$ and every $j \in J$ passes.)*

We compute $d_j$ for each $j \in \{1, \dots, n\}$ independently in deterministic time polynomial in $|I|$ and $\kappa$:

- **Case 1 (`SM`):** For each voter $i \in [m]$, a payment $d \in \mathbb{N}$ achieves $p'_{i,j} > t$ iff $p_{i,j}^{\mathrm{num}}(d) > L^*$. Since $p_{i,j}^{\mathrm{num}}(d)$ is nondecreasing in $d$ and changes only at entries $c_{i,j}[\ell]$, the minimum cost $b_{i,j}$ (capped at $\infty$ if exceeding $B$) to push voter $i$ strictly above $t$ on issue $j$ is:
  $$b_{i,j} := \min\bigl(\{c_{i,j}[\ell] : \ell > L^*,\; c_{i,j}[\ell] \in \mathbb{N},\; c_{i,j}[\ell] \le B\} \cup \{\infty\}\bigr),$$
  where if $p_{i,j} > t$ (i.e., $\ell_0(i,j) > L^*$), then $c_{i,j}[\ell_0(i,j)] = 0$ gives $b_{i,j} = 0$. Sort $b_{1,j}, \dots, b_{m,j}$ into nondecreasing order $b_{(1),j} \le \dots \le b_{(m),j}$ and let $q := \lfloor m/2 \rfloor + 1 = \lceil (m+1)/2 \rceil$ (the minimum strict majority of $m$ voters). Let $s_j := \sum_{h=1}^q b_{(h),j}$; set $d_j := s_j$ if $s_j \le B$, else $d_j := \infty$.
  - *Exactness:* Passing issue $j$ requires at least $q$ voters strictly above $t$, costing at least the sum of the $q$ smallest costs $b_{(h),j}$; conversely, paying $b_{(h),j}$ to those $q$ voters and $0$ to the rest achieves strict majority at cost $s_j$.
  - *Time (log-cost RAM):* Scanning all $mn(k+2) \le |I|$ entries to test $\ell > L^*$ and $c_{i,j}[\ell] \le B$ takes $O(|I|^2)$ bit operations (since $\log(k+2), |c_{i,j}[\ell]|, \log(B+2) = O(|I|)$). Sorting $m$ integers of bit-length $O(\log(B+2)) = O(|I|)$ across $n$ issues takes $O(n m \log m \cdot |I|) \le O(|I|^2 \log |I|)$ bit operations, and summing the smallest $q$ entries and comparing to $B$ takes $O(n m \cdot |I|) \le O(|I|^2)$. Total: $O(|I|^2 \log |I|)$. *(Note: Theorem 4.1 / `thm:B1C1PLP` of `arXiv:0906.4431v4` gives the same algorithm.)*

- **Case 2 (`AM`):** Issue $j$ passes iff $\sum_{i=1}^m p_{i,j}^{\mathrm{num}}(d_{i,j}) > S^*$. Observe that for any $d \in \{0, \dots, B\}$, replacing $d$ by the largest cost entry $d' \in D_{i,j} := \{0\} \cup \{c_{i,j}[\ell] : \ell_0(i,j) < \ell \le k+1,\; c_{i,j}[\ell] \le B\}$ with $d' \le d$ preserves $p_{i,j}^{\mathrm{num}}(d') = p_{i,j}^{\mathrm{num}}(d)$ while not increasing cost (since every numeric $c_{i,j}[\ell] \le d \le B$ lies in $D_{i,j}$). Note $|D_{i,j}| \le k + 2$, and we record the associated $p_{i,j}^{\mathrm{num}}(x)$ for each $x \in D_{i,j}$ during the initial $O(|I|^2)$ scan over $C_P$ (retaining the maximum $\ell$ attaining each distinct $x \le B$).
  Compute by dynamic programming, for $i = 0, 1, \dots, m$ and $d = 0, 1, \dots, B$, the maximum achievable numerator sum $F_j[i][d]$ on issue $j$ spending total cost at most $d$ across voters $1, \dots, i$:
  - $F_j[0][d] := 0$ for all $d \in \{0, \dots, B\}$;
  - For $i = 1, \dots, m$ and $d = 0, \dots, B$:
    $$F_j[i][d] := \max_{\substack{x \in D_{i,j} \\ x \le d}} \Bigl(F_j[i - 1][d - x] + p_{i,j}^{\mathrm{num}}(x)\Bigr).$$
  Set $d_j := \min\{d \in \{0, \dots, B\} : F_j[m][d] > S^*\}$ (or $\infty$ if the set is empty).
  - *Exactness:* Immediate by induction on $i$ since every optimal payment vector with total cost $d \le B$ can be reduced entrywise to $d_{i,j} \in D_{i,j}$ without lowering any voter's probability or raising total cost, and $0 \in D_{i,j}$ allows spending less than $d$.
  - *Time (log-cost RAM):* Across all $n$ issues, the total number of transitions is $\sum_{j=1}^n \sum_{i=1}^m (B + 1) |D_{i,j}| \le n m (k + 2)(B + 1) \le |I| (B + 1)$. Each transition tests $x \le d$, computes $d - x$, indexes $F_j[i - 1][d - x]$, adds $p_{i,j}^{\mathrm{num}}(x)$, and compares integers — every value and index has bit-length $O(\log(B + 2) + \log(m(k + 2))) = O(|I|)$. Final scans testing $F_j[m][d] > S^*$ perform $n(B + 1)$ comparisons of bit-length $O(\log(m(k + 2))) = O(|I|)$. Using $B \le (\kappa + 1) n$ (and adding $O(|I|^2)$ preprocessing), total time is $O\bigl((\kappa + 1) \cdot n \cdot |I|^2\bigr)$ — linear in $\kappa$ and polynomial in $|I|$. *(Alternatively, Theorem 4.4 / `thm:plp12-is-in-p` computes $d_j$ in time purely polynomial in $|I|$, independent of $\kappa$.)*

### Step 2: `0/1 Knapsack` Dynamic Program over Budget $0, \dots, B$

Define for $j = 0, 1, \dots, n$ and $d = 0, 1, \dots, B$ the maximum total weight of issues in $\{1, \dots, j\}$ winnable with total cost at most $d$:
- $K[0][d] := 0$ for all $d \in \{0, \dots, B\}$;
- For $j = 1, \dots, n$ and $d = 0, \dots, B$:
  $$K[j][d] := \begin{cases} K[j - 1][d] & \text{if } d_j > d, \\ \max\bigl(K[j - 1][d],\; K[j - 1][d - d_j] + w_j\bigr) & \text{if } d_j \le d. \end{cases}$$

Return **YES** if and only if $K[n][B] \ge O$.

- **Exactness:** By induction on $j$, $K[j][d] = \max\bigl\{\sum_{r \in J} w_r : J \subseteq \{1, \dots, j\},\; \sum_{r \in J} d_r \le d\bigr\}$ (with convention $\sum_{r \in J} d_r = \infty$ if any $d_r = \infty$). Indeed, any optimal subset $J \subseteq \{1, \dots, j\}$ either excludes $j$ (achieving $K[j-1][d]$) or includes $j$ (possible iff $d_j \le d$, achieving $w_j + K[j-1][d - d_j]$). At $j = n, d = B$, $K[n][B] \ge O$ iff there exists $J \subseteq \{1, \dots, n\}$ with $\sum_{r \in J} d_r \le B$ and $\sum_{r \in J} w_r \ge O$.
- **Bit-complexity and FPT runtime (log-cost RAM):** There are $(n + 1)(B + 1)$ table entries. Every entry $K[j][d]$ is an integer in $\bigl\{0, \dots, \sum_{r=1}^n w_r\bigr\}$, whose binary length is bounded by $|I|$ (even when $w_j$ and $O$ are encoded in binary), and every index and cost $d, d_j \le B$ has bit-length $O(\log(B + 2)) = O(|I|)$. Each transition performs at most one lookup, subtraction, addition, and comparison of bit-length $O(|I|)$, plus a single final comparison $K[n][B] \ge O$ of bit-length $O(|I|)$. Using $B \le (\kappa + 1) n$, Step 2 runs in deterministic log-cost RAM time
  $$O\bigl(n (B + 1) \cdot |I|\bigr) = O\bigl((\kappa + 1) \cdot n^2 \cdot |I|\bigr).$$

Combining Steps 0–2 (and noting $n \le |I|$ so $(\kappa + 1) n^2 |I| \le (\kappa + 1) n |I|^2$), both `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` parameterized by budget per issue $\kappa$ are decided within the stated log-cost RAM bounds (linear in $\kappa$ and polynomial in $|I|$), hence belong to **$\mathsf{FPT}$**. $\square$

*(Remark: This does not conflict with the $\mathsf{NP}$-completeness of `MB-SM-PLP-WIW` and `MB-AM-PLP-WIW` proved in Theorem 4.6 / `thm:plpiw-11-12-21-22-is-np-hard`: that reduction encodes an arbitrary binary Knapsack capacity $W$ as $B = W$ with $n$ items, making $B/n = W/n$ exponential in the input length. In contrast to `VB-*-PLP`, which is strongly $\mathsf{NP}$-hard (`arXiv:0906.4431v4`, lines 4184–4189), `MB-*-PLP-WIW` is only weakly $\mathsf{NP}$-hard, so bounding $B \le (\kappa + 1) n$ collapses it directly to $\mathsf{FPT}$.)*
