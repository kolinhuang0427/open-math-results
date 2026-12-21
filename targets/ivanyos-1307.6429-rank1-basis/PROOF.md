# Proof of NP-Hardness of Finding Rank-One Bases of $\mathbf{R}_1$ Matrix Spaces (`arXiv:1307.6429v2`, Open Question A)

- **Target:** `targets/ivanyos-1307.6429-rank1-basis/` (`status: candidate`, `owner: scout-4`; promoted from `scout-1` with explicit scope on **Open Question A**).
- **Primary Source:** Gábor Ivanyos, Marek Karpinski, Youming Qiao, and Miklos Santha, *"Generalized Wong sequences and their applications to Edmonds' problems"*, `arXiv:1307.6429v2` (`rkone_journal_24062014.tex`, *STACS 2014* LIPIcs 25:397–408, `doi:10.4230/LIPIcs.STACS.2014.397`; *JCSS* 81(7):1373–1386, 2015, `doi:10.1016/j.jcss.2015.04.006`).
- **Open Question A (`§6`, L2572–2575; cf. §1 L352–356):**
  > *"The deterministic or randomized complexity of finding rank one matrices spanning a rank-one generated space is another question which is open to our knowledge. We believe that the problem is hard."*
  (Definition `§1`, L309–314: $\mathcal{B} \le M(N, \mathbb{F})$ is in $\mathbf{R}_1$ if $\mathcal{B}$ has a basis consisting of rank-$1$ matrices over some extension field $\mathbb{F}'/\mathbb{F}$.)
- **Answer:** **Hard over every field $\mathbb{F}$ (matching the authors' belief):** no deterministic polynomial-time algorithm unless $\mathsf{P} = \mathsf{NP}$, and no randomized polynomial-time algorithm unless $\mathsf{NP} = \mathsf{RP}$ (even for nonsingular spaces with $\{-1,0,1\}$-entry basis matrices of rank $\ge 2k+2 \ge 4$, and even allowing the output rank-$1$ spanning set to lie over any extension field $\mathbb{F}'/\mathbb{F}$ with polynomial-size field arithmetic).
- **Disclosure on Open Question B (`§6`, L2566–2570):** **Already resolved externally (`resolved-elsewhere`)** by Ivanyos–Qiao–Subrahmanyam (`arXiv:1512.03531` / *Comput. Complexity* 2018, `witness_accepted.tex`, `\label{thm:main}`, L529–543): for every matrix space $\mathcal{B} \le M(n, \mathbb{Q})$ of non-commutative rank $r < n$ (which includes every singular $\mathcal{B} \in \mathbf{UT}$ by the Edmonds–Rado property, `1307.6429v2` L622), their deterministic algorithm uses $n^{O(1)}$ arithmetic operations and polynomial bit size over $\mathbb{Q}$ to output both a rank-$rd$ blow-up matrix ($d \le r+1$) and an $(n-r)$-shrunk subspace (a singularity witness). This settlement scopes strictly to **Open Question A**.

---

## Main Theorem

**Theorem 1.** *Let $\mathbb{F}$ be any field (arbitrary characteristic, finite or infinite, including $\mathbb{F}_2$, $\mathbb{F}_q$, $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$). Given a basis $(B'_1, \dots, B'_m)$ of a nonsingular $N \times N$ matrix space $\mathcal{B} \le M(N, \mathbb{F})$ with entries in $\{-1, 0, 1\}$ (and every basis matrix $B'_j$ of rank $\ge 2k+2 \ge 4$, or $\ge 8$ for $k \ge 3$) that is promised to lie in $\mathbf{R}_1(\mathbb{F})$, the promise search problem of outputting a rank-$1$ spanning set (in particular, a rank-$1$ basis) of $\mathcal{B}$ — even allowing the output matrices to lie over any extension field $\mathbb{F}'/\mathbb{F}$ with explicitly represented polynomial-size field arithmetic — satisfies:*
1. *If it admits a deterministic polynomial-time algorithm, then $\mathsf{P} = \mathsf{NP}$.*
2. *If it admits a randomized polynomial-time algorithm (with success probability $\ge 1/\mathrm{poly}(N, m)$), then $\mathsf{NP} = \mathsf{RP}$ (hence $\mathsf{NP} \subseteq \mathsf{BPP}$ and $\mathsf{PH} = \Sigma_2^p$).*
3. *Moreover, the decision problem of testing $\mathcal{B} \in \mathbf{R}_1(\mathbb{F})$ (or $\mathcal{B} \in \mathbf{R}_1(\overline{\mathbb{F}})$) is $\mathsf{NP}$-hard over every field $\mathbb{F}$ (and $\mathsf{NP}$-complete over every finite field $\mathbb{F}_q$, and in $\exists\mathbb{R}$ over $\mathbb{R}$).*

*(Remark on basis obfuscation: The reduction works for the explicit basis $(B'_1, \dots, B'_m)$ below, and also under any reducer-chosen invertible equivalence $B''_r = \sum_{s=1}^m W_{rs} L B'_s R$ with $W \in \mathrm{GL}_m(\mathbb{F})$ and $L, R \in \mathrm{GL}_N(\mathbb{F})$, since the reducer applies $L^{-1}(\cdot)R^{-1}$ before reading off the witness.)*

---

## Proof

We give a deterministic logspace (polynomial-size, $\{-1,0,1\}$-entry) reduction from **Positive 1-in-3-SAT** (Schaefer 1978; Garey–Johnson `[LO4]`): given $k \ge 1$ Boolean variables $z_0, \dots, z_{k-1}$ and $s \ge 1$ clauses $C_r = (a_r, b_r, c_r)$ ($0 \le r < s$) with $a_r, b_r, c_r$ pairwise distinct in $\{0, \dots, k-1\}$, decide whether there exists $z \in \{0, 1\}^k$ such that for every $r$, exactly one of $z_{a_r}, z_{b_r}, z_{c_r}$ equals $1$. (Instances with $k < 3$ or $s = 0$ are trivial.)

### 1. Construction of $\mathcal{B}_\phi \le M(N, \mathbb{F})$

Set $T = \{0, 1, \dots, 2k-1\}$ (identifying $2i$ with literal $i^+$ and $2i+1$ with literal $i^-$), $P = k + s$, and $Q = k$. Define the index sets:
- $A_i = \{2i, 2i+1\}$ for $0 \le i < k$, and $A_{k+r} = \{2a_r, 2b_r, 2c_r\}$ for $0 \le r < s$.
- $B_i = \{2i, 2i+1\}$ for $0 \le i < k$.

Set $N = 2 + 5k + s$, and label both rows and columns of $M(N, \mathbb{F})$ with disjoint index blocks of sizes summing to $N$:
- **Rows ($N$):** $\{r_0\} \sqcup \{r_C\} \sqcup \{r_T[t]\}_{t \in T} \sqcup \{\bar{r}_T[t]\}_{t \in T} \sqcup \{\tilde{r}_p\}_{0 \le p < P}$.
- **Columns ($N$):** $\{c_0\} \sqcup \{c_C\} \sqcup \{c_T[t]\}_{t \in T} \sqcup \{c_{T2}[t]\}_{t \in T} \sqcup \{\hat{c}_q\}_{0 \le q < Q} \sqcup \{d_j\}_{0 \le j < s}$.

Define the forbidden entry set $\mathcal{F} \subseteq [N] \times [N]$ as the union of:
1. $\{(r_0, c_0), (r_0, c_C), (r_C, c_0), (r_C, c_C)\}$,
2. $\{(\tilde{r}_p, c_C), (\tilde{r}_p, c_0) : 0 \le p < P\}$,
3. $\{(r_C, \hat{c}_q), (r_0, \hat{c}_q) : 0 \le q < Q\}$,
4. $\{(r_0, c_T[t]), (r_0, c_{T2}[t]), (r_T[t], c_0), (\bar{r}_T[t], c_0), (r_T[t], c_T[t]), (\bar{r}_T[t], c_{T2}[t]) : t \in T\}$,
5. $\{(\bar{r}_T[2a_r], c_{T2}[2b_r+1]), (\bar{r}_T[2a_r], c_{T2}[2c_r+1]), (\bar{r}_T[2b_r], c_{T2}[2c_r+1]) : 0 \le r < s\}$.

Let $e_u$ denote the standard basis vector indexed by $u$, and $E_{u,v} = e_u e_v^T$. Define:
- **Anchor matrix $M_0 \in M(N, \mathbb{F})$:**
  $$M_0 := E_{r_0, c_0} + E_{r_0, c_C} + E_{r_C, c_0} + E_{r_C, c_C} + \sum_{p=0}^{P-1} E_{\tilde{r}_p, c_C} + \sum_{q=0}^{Q-1} E_{r_C, \hat{c}_q} - \sum_{t \in T} E_{r_T[t], c_T[t]}.$$
- **Rank-$1$ generators of the hyperplane $\mathcal{H} \le M(N, \mathbb{F})$:**
  1. For each $t \in T$:
     $$R_t := \Big(e_{r_T[t]} + e_{\bar{r}_T[t]} + \sum_{p : t \in A_p} e_{\tilde{r}_p}\Big)\big(e_{c_0} + e_{c_T[t]}\big)^T.$$
  2. For each $t \in T$:
     $$S_t := \big(e_{r_0} + e_{r_T[t]}\big)\Big(e_{c_T[t]} + e_{c_{T2}[t]} + \sum_{q : t \in B_q} e_{\hat{c}_q}\Big)^T.$$
  3. For each $(u, v) \in ([N] \times [N]) \setminus \mathcal{F}$: the standard matrix unit $E_{u, v}$.

Define $\mathcal{H} := \mathrm{span}_{\mathbb{F}}\{R_t, S_t, E_{u,v}\}$ and $\mathcal{B}_\phi := \mathrm{span}_{\mathbb{F}}(\{M_0\} \cup \{R_t, S_t, E_{u,v}\})$, with $m := 1 + 4k + (N^2 - |\mathcal{F}|) \le N^2$.

**Shifted non-rank-1 input basis.** Enumerate the generators above as $(B_1, B_2, \dots, B_m) = (M_0, R_0, \dots, R_{2k-1}, S_0, \dots, S_{2k-1}, E_{u,v}, \dots)$ and define $B'_1 := M_0$ and $B'_j := M_0 + B_j$ for $2 \le j \le m$. This is a unimodular basis transformation over $\mathbb{Z}$, so $\mathrm{span}_{\mathbb{F}}(B'_1, \dots, B'_m) = \mathcal{B}_\phi$ over every field $\mathbb{F}$. Moreover:
- **Entries in $\{-1, 0, 1\}$:** Every nonzero entry of $M_0$ lies in $\mathcal{F}$, and on the support of $M_0$ the generators $R_t, S_t$ are nonzero only at $(r_T[t], c_T[t])$ (where $M_0$ has $-1$ and $R_t, S_t$ have $+1$, summing to $0$), while every $E_{u,v}$ is supported outside $\mathcal{F}$. Hence every $B'_j$ has entries in $\{-1, 0, 1\}$.
- **High rank:** The $(2k+3)\times(2k+3)$ submatrix of $M_0$ on rows $\{r_0, r_C, \tilde{r}_0\} \sqcup \{r_T[t]\}$ and columns $\{c_0, c_C, \hat{c}_0\} \sqcup \{c_T[t]\}$ is block-diagonal between $\begin{pmatrix}1&1&0\\1&1&1\\0&1&0\end{pmatrix}$ (determinant $-1$) and $-I_{2k}$ (determinant $(-1)^{2k} = 1$), so its determinant is $-1$ over $\mathbb{Z}$. Thus $\mathrm{rk}(M_0) = 2k + 3$ over every field $\mathbb{F}$ (since all other rows/columns of $M_0$ repeat row $\tilde{r}_0$ or column $\hat{c}_0$ or vanish), and adding a rank-$1$ matrix $B_j$ yields $\mathrm{rk}(B'_j) \ge 2k + 2 \ge 4$ (and $\ge 8$ for $k \ge 3$).

### 2. Linear Independence, Exact Coordinates, and Nonsingularity

**Linear independence over every field $\mathbb{F}$.** Pair the ordered generators $(B_1, \dots, B_m) = (M_0, R_0, \dots, R_{2k-1}, S_0, \dots, S_{2k-1}, E_{u,v}, \dots)$ with the distinct matrix entries:
- $M_0 \leftrightarrow (r_0, c_0)$,
- $R_t \leftrightarrow (r_T[t], c_0)$,
- $S_t \leftrightarrow (r_0, c_T[t])$,
- $E_{u,v} \leftrightarrow (u, v)$.

Each generator has entry $1$ at its paired cell, and every *later* generator in the list has entry $0$ at that cell:
- $R_t, S_{t'}, E_{u,v}$ all vanish at $(r_0, c_0)$;
- $R_{t'}$ ($t' \ne t$), $S_{t'}$, and $E_{u,v}$ all vanish at $(r_T[t], c_0)$ (since $(r_T[t], c_0) \in \mathcal{F}$);
- $S_{t'}$ ($t' \ne t$) and $E_{u,v}$ all vanish at $(r_0, c_T[t])$ (since $(r_0, c_T[t]) \in \mathcal{F}$);
- $E_{u',v'}$ ($(u',v') \ne (u,v)$) vanishes at $(u, v)$.

Hence the $m \times m$ restriction matrix is lower-triangular with all diagonal entries equal to $1$ over $\mathbb{Z}$, so $\dim_{\mathbb{F}}(\mathcal{B}_\phi) = m$ and $\dim_{\mathbb{F}}(\mathcal{H}) = m - 1$ over every field $\mathbb{F}$ (and $\mathcal{H} = \{M \in \mathcal{B}_\phi : M_{r_0, c_0} = 0\}$). Since $(B'_1, \dots, B'_m)$ is obtained by adding $B_1$ to $B_2, \dots, B_m$, it is also a basis of $\mathcal{B}_\phi$ over every field $\mathbb{F}$.

**Exact entries on $\mathcal{F}$.** For any scalars $c, x_t, y_t, \alpha_{u,v}$ in any extension field $\mathbb{F}'/\mathbb{F}$, write $M = c M_0 + \sum_{t\in T} x_t R_t + \sum_{t\in T} y_t S_t + \sum_{(u,v)\notin \mathcal{F}} \alpha_{u,v} E_{u,v}$. Note that $R_t$ vanishes on row $r_0$, row $r_C$, columns $c_{T2}[\cdot]$, columns $\hat{c}_q$, and column $c_C$, while $S_t$ vanishes on row $\bar{r}_T[\cdot]$, row $r_C$, rows $\tilde{r}_p$, column $c_0$, and column $c_C$. Direct inspection gives every entry of $M$ on $\mathcal{F}$:

| Entry $(u, v) \in \mathcal{F}$ | Value of $M_{u,v}$ |
|---|---|
| $(r_0, c_0),\ (r_0, c_C),\ (r_C, c_0),\ (r_C, c_C)$ | $c$ |
| $(\tilde{r}_p, c_C)$ ($0 \le p < P$) | $c$ |
| $(\tilde{r}_p, c_0)$ ($0 \le p < P$) | $\sum_{t \in A_p} x_t$ |
| $(r_C, \hat{c}_q)$ ($0 \le q < Q$) | $c$ |
| $(r_0, \hat{c}_q)$ ($0 \le q < Q$) | $\sum_{t \in B_q} y_t$ |
| $(r_T[t], c_0),\ (\bar{r}_T[t], c_0)$ ($t \in T$) | $x_t$ |
| $(r_0, c_T[t]),\ (r_0, c_{T2}[t])$ ($t \in T$) | $y_t$ |
| $(r_T[t], c_T[t])$ ($t \in T$) | $x_t + y_t - c$ |
| $(\bar{r}_T[t], c_{T2}[t])$ ($t \in T$) | $0$ |
| $(\bar{r}_T[2a_r], c_{T2}[2b_r+1]),\ (\bar{r}_T[2a_r], c_{T2}[2c_r+1]),\ (\bar{r}_T[2b_r], c_{T2}[2c_r+1])$ | $0$ |

**Nonsingularity over every field $\mathbb{F}$.** Consider the matrix $M_{\mathrm{inv}} \in \mathcal{B}_\phi$ obtained by taking $c = 1$, $x_t = y_t = 0$, and $\alpha_{u,v} = 1$ on the matching
$$\mathcal{M} = \{(r_T[t], c_{T2}[t]),\ (\bar{r}_T[t], c_T[t]) : t \in T\} \cup \{(\tilde{r}_p, \hat{c}_p) : 1 \le p < k\} \cup \{(\tilde{r}_0, d_0)\} \cup \{(\tilde{r}_{k+j}, d_{j+1}) : 0 \le j < s - 1\}$$
(none of which lies in $\mathcal{F}$), and $\alpha_{u,v} = 0$ elsewhere. Let $U_3 = \{r_T[t], \bar{r}_T[t] : t\in T\}$, $V_3 = \{c_T[t], c_{T2}[t] : t\in T\}$, $U_1 = \{r_0, r_C, \tilde{r}_{k+s-1}\}$, $V_1 = \{c_0, c_C, \hat{c}_0\}$, and $U_2, V_2$ their complements ($|U_2| = |V_2| = k + s - 1$). Then $M_{\mathrm{inv}}$ is block-diagonal between $U_3 \times V_3$ and $(U_1 \cup U_2) \times (V_1 \cup V_2)$:
- On $U_3 \times V_3$, it decomposes into $2k$ diagonal $2\times 2$ blocks $\begin{pmatrix} -1 & 1 \\ 1 & 0 \end{pmatrix}$ of determinant $-1$, giving total determinant $(-1)^{2k} = +1$.
- On $(U_1 \cup U_2) \times (V_1 \cup V_2)$, row $\tilde{r}_{k+s-1}$ has a unique nonzero entry $1$ at $c_C$; expanding along it deletes column $c_C$. Next, row $r_0$ has a unique nonzero entry $1$ at $c_0$; expanding along it deletes column $c_0$. In the remaining submatrix, every row in $U_2$ has a unique nonzero entry $1$ at its distinct matched partner in $V_2$ (from $\mathcal{M}$); expanding along all rows of $U_2$ deletes all columns of $V_2$, leaving the single entry $(M_{\mathrm{inv}})_{r_C, \hat{c}_0} = 1$. Thus this block has determinant $\pm 1$.

Therefore $\det(M_{\mathrm{inv}}) = \pm 1$ over $\mathbb{Z}$, so $\mathcal{B}_\phi$ is **always nonsingular** over every field $\mathbb{F}$ (even for $\mathrm{UNSAT}$ instances and over $\mathbb{F}_2$).

### 3. Main Equivalence: Rank-$1$ Matrices in $\mathcal{B}_\phi \setminus \mathcal{H}$ Biject with Solutions of $\phi$

**Claim.** *For any extension field $\mathbb{F}'/\mathbb{F}$, a rank-$1$ matrix $M \in \mathcal{B}_\phi(\mathbb{F}') \setminus \mathcal{H}(\mathbb{F}')$ exists if and only if $\phi$ is satisfiable. Moreover, from any rank-$1$ matrix $M \in \mathcal{B}_\phi(\mathbb{F}') \setminus \mathcal{H}(\mathbb{F}')$, the vector $z_i := M_{r_T[2i], c_0} / M_{r_0, c_0}$ ($0 \le i < k$) lies in $\{0, 1\}^k$ and satisfies $\phi$.*

*Proof of ($\Leftarrow$).* Suppose $z \in \{0, 1\}^k$ satisfies $\phi$. Define $x_{2i} = z_i$, $x_{2i+1} = 1 - z_i$, $y_{2i} = 1 - z_i$, $y_{2i+1} = z_i$ for $0 \le i < k$. Define vectors $u, v \in \{0, 1\}^N \subseteq \mathbb{F}^N$ by:
- $u_{r_0} = u_{r_C} = 1$, $u_{r_T[t]} = u_{\bar{r}_T[t]} = x_t$, $u_{\tilde{r}_p} = \sum_{t \in A_p} x_t$ ($= 1$ for all $p$ since $x_{2i}+x_{2i+1}=1$ and $z$ satisfies every clause $C_r$);
- $v_{c_0} = v_{c_C} = 1$, $v_{c_T[t]} = v_{c_{T2}[t]} = y_t$, $v_{\hat{c}_q} = \sum_{t \in B_q} y_t$ ($= 1$ for all $q$), and $v_{d_j} = 0$ ($0 \le j < s$).

Set $M^* := u v^T$. Clearly $\mathrm{rk}(M^*) = 1$, $M^*$ has entries in $\{0, 1\} \subseteq \mathbb{F}$, and $M^*_{r_0, c_0} = 1$. Every entry of $M^* - M_0 - \sum_t x_t R_t - \sum_t y_t S_t$ on $\mathcal{F}$ vanishes identically:
- $(r_0, c_0), (r_0, c_C), (r_C, c_0), (r_C, c_C)$: $1 - 1 = 0$;
- $(\tilde{r}_p, c_C)$: $u_{\tilde{r}_p}\cdot 1 - 1 = 0$; $(\tilde{r}_p, c_0)$: $u_{\tilde{r}_p} - \sum_{t\in A_p} x_t = 0$;
- $(r_C, \hat{c}_q)$: $1\cdot v_{\hat{c}_q} - 1 = 0$; $(r_0, \hat{c}_q)$: $v_{\hat{c}_q} - \sum_{t\in B_q} y_t = 0$;
- $(r_T[t], c_0), (\bar{r}_T[t], c_0)$: $x_t - x_t = 0$; $(r_0, c_T[t]), (r_0, c_{T2}[t])$: $y_t - y_t = 0$;
- $(r_T[t], c_T[t])$: $x_t y_t - (x_t + y_t - 1) = (x_t - 1)(y_t - 1) = 0$ since $\{x_t, y_t\} = \{0, 1\}$;
- $(\bar{r}_T[t], c_{T2}[t])$: $x_t y_t = 0$ since $\{x_t, y_t\} = \{0, 1\}$;
- $(\bar{r}_T[2a_r], c_{T2}[2b_r+1])$: $x_{2a_r} y_{2b_r+1} = z_{a_r} z_{b_r} = 0$ (and similarly for $(a_r, c_r), (b_r, c_r)$) since at most one of $z_{a_r}, z_{b_r}, z_{c_r}$ is $1$.

Since all matrices $E_{u,v}$ with $(u,v) \notin \mathcal{F}$ lie in $\mathcal{H}$, we have $M^* \in M_0 + \mathcal{H}$, and therefore $\{M^*\} \cup \{R_t, S_t, E_{u,v}\}$ is a rank-$1$ basis of $\mathcal{B}_\phi$ over $\mathbb{F}$ (hence $\mathcal{B}_\phi \in \mathbf{R}_1(\mathbb{F}) \subseteq \mathbf{R}_1(\mathbb{F}')$).

*Proof of ($\Rightarrow$).* Suppose $M \in \mathcal{B}_\phi(\mathbb{F}') \setminus \mathcal{H}(\mathbb{F}')$ has rank $1$ over an extension field $\mathbb{F}'/\mathbb{F}$. Then $c = M_{r_0, c_0} \ne 0$. Rescaling $M \leftarrow c^{-1} M$ preserves rank $1$, membership in $\mathcal{B}_\phi(\mathbb{F}')$, and the ratios $M_{r_T[2i], c_0}/M_{r_0, c_0}$, so we may assume $c = 1$. Factor $M = u v^T$ with $u, v \in (\mathbb{F}')^N$. Since $u_{r_0} v_{c_0} = M_{r_0, c_0} = 1$, rescaling $(u, v) \leftarrow (u_{r_0}^{-1} u, u_{r_0} v)$ gives $u_{r_0} = v_{c_0} = 1$. Reading row $r_0$ and column $c_0$ from the table above yields:
$$u_{r_C} = 1, \quad v_{c_C} = 1, \quad u_{r_T[t]} = u_{\bar{r}_T[t]} = x_t, \quad v_{c_T[t]} = v_{c_{T2}[t]} = y_t, \quad u_{\tilde{r}_p} = \sum_{t\in A_p} x_t, \quad v_{\hat{c}_q} = \sum_{t\in B_q} y_t.$$
Now the remaining entries of $\mathcal{F}$ impose the following equations in the field $\mathbb{F}'$:
1. $M_{\tilde{r}_p, c_C} = 1 \implies \sum_{t \in A_p} x_t = 1$ for all $0 \le p < P$.
2. $M_{r_C, \hat{c}_q} = 1 \implies \sum_{t \in B_q} y_t = 1$ for all $0 \le q < Q$.
3. $M_{r_T[t], c_T[t]} = x_t + y_t - 1 \implies x_t y_t = x_t + y_t - 1 \implies (x_t - 1)(y_t - 1) = 0$ for all $t \in T$.
4. $M_{\bar{r}_T[t], c_{T2}[t]} = 0 \implies x_t y_t = 0$ for all $t \in T$.
5. For each clause $C_r = (a_r, b_r, c_r)$: $x_{2a_r} y_{2b_r+1} = x_{2a_r} y_{2c_r+1} = x_{2b_r} y_{2c_r+1} = 0$.

For each $0 \le i < k$, equations (3) and (4) hold in the field $\mathbb{F}'$:
- If $x_{2i} = 1$, then (4) gives $y_{2i} = 0$; (2) gives $y_{2i+1} = 1$; (4) gives $x_{2i+1} = 0$. Thus $(x_{2i}, x_{2i+1}, y_{2i}, y_{2i+1}) = (1, 0, 0, 1)$.
- If $x_{2i} \ne 1$, then (3) gives $y_{2i} = 1$; (4) gives $x_{2i} = 0$; (1) gives $x_{2i+1} = 1$; (4) gives $y_{2i+1} = 0$. Thus $(x_{2i}, x_{2i+1}, y_{2i}, y_{2i+1}) = (0, 1, 1, 0)$.

In both cases, $z_i := x_{2i} = M_{r_T[2i], c_0} \in \{0, 1\} \subseteq \mathbb{F}'$ and $y_{2i+1} = z_i$. For each clause $C_r = (a_r, b_r, c_r)$, equations (5) give $z_{a_r} z_{b_r} = z_{a_r} z_{c_r} = z_{b_r} z_{c_r} = 0$, so at most one of $z_{a_r}, z_{b_r}, z_{c_r}$ equals $1$; equation (1) gives $z_{a_r} + z_{b_r} + z_{c_r} = 1$ in $\mathbb{F}'$, and since $1 \ne 0$ in every field, at least one equals $1$. Therefore $z$ satisfies $\phi$ (valid in every characteristic, including $\mathrm{char}(\mathbb{F}) \in \{2, 3\}$). $\square$

### 4. Completing Theorem 1

- **Part 3 ($\mathbf{R}_1$ membership):** Since $\mathcal{H} \in \mathbf{R}_1(\mathbb{F})$ is a hyperplane of $\mathcal{B}_\phi$, we have $\mathcal{B}_\phi \in \mathbf{R}_1(\mathbb{F}')$ iff $\mathcal{B}_\phi(\mathbb{F}') \setminus \mathcal{H}(\mathbb{F}')$ contains a rank-$1$ matrix. By the Claim, $\phi \in \mathrm{Pos\text{-}1\text{-}IN\text{-}3\text{-}SAT} \iff \mathcal{B}_\phi \in \mathbf{R}_1(\mathbb{F}) \iff \mathcal{B}_\phi \in \mathbf{R}_1(\overline{\mathbb{F}})$. Over any finite field $\mathbb{F}_q$, a rank-$1$ basis serves as an $\mathsf{NP}$ certificate for $\mathbf{R}_1(\mathbb{F}_q)$, giving $\mathsf{NP}$-completeness; over $\mathbb{R}$, $\mathbf{R}_1(\mathbb{R}) \in \exists\mathbb{R}$.
- **Parts 1 & 2 (Promise Search Hardness):** Suppose algorithm $\mathcal{A}$ solves Open Question A in time $T(N, m)$ (deterministically, or randomly with success probability $\ge 1/q(N,m)$). Given $\phi$, construct the basis $(B'_1, \dots, B'_m)$ of $\mathcal{B}_\phi$ in polynomial time (logspace). Run $\mathcal{A}$ on $(B'_1, \dots, B'_m)$ with time cutoff $T(N, m)$. Check whether any matrix $Q$ in $\mathcal{A}$'s output satisfies $Q_{r_0, c_0} \ne 0$, verify $Q \in \mathcal{B}_\phi(\mathbb{F}')$ and $\mathrm{rk}(Q) = 1$, set $z_i := Q_{r_T[2i], c_0} / Q_{r_0, c_0}$ (checking $z_i \in \{0, 1\} \subseteq \mathbb{F}'$), and accept iff $z$ satisfies every clause of $\phi$.
  - If $\phi$ is satisfiable, then $\mathcal{B}_\phi \in \mathbf{R}_1(\mathbb{F})$ is a valid nonsingular input satisfying the promise; any rank-$1$ spanning set returned by $\mathcal{A}$ must contain a matrix $Q$ with $Q_{r_0, c_0} \ne 0$ (since $M_0 \in \mathcal{B}_\phi$ has $(M_0)_{r_0, c_0} = 1$), and by the Claim its extracted $z$ lies in $\{0, 1\}^k$ and satisfies $\phi$. Thus the algorithm accepts always (deterministic) or with probability $\ge 1/q(N,m)$ (randomized; boost to $\ge 1/2$ by $q(N,m)$ independent trials).
  - If $\phi$ is unsatisfiable, no satisfying assignment $z \in \{0, 1\}^k$ exists, so the final check rejects with probability $1$ regardless of $\mathcal{A}$'s behavior off the promise.
  Hence $\mathsf{P} = \mathsf{NP}$ (deterministic) or $\mathsf{NP} = \mathsf{RP}$ (randomized; implying $\mathsf{NP} \subseteq \mathsf{BPP}$ and $\mathsf{PH} = \Sigma_2^p$). $\blacksquare$

---

## Verification & Novelty Residuals
- **Exact verifier:** [`verify.py`](verify.py) (zero-float, zero-complex, zero-`ast.Div`, zero-`ast.Pow`; checks forbidden-cell symbolic table, rank-1 generators, strict lower-triangular independence over $\mathbb{Z}$, $\det(M_{\mathrm{inv}}) = \pm 1$, exact `rk(M_0) = 2k+3` minor, `B'_j` entries in `{-1, 0, 1}`, SAT witness membership & rescaled extraction, and exhaustive $\mathbb{F}_2$ ($2^{12}$) + $\mathbb{F}_p$ ($p \in \{2,3,5,7,11,13\}$) reverse-direction checks).
- **Gate 1 novelty check (`2026-12-21T05:57Z`):** `novelty_grep.py` `0/286`, `isitsolved_watch.py`, and `search_web` clear for Open Question A (`2612.04044v1` Hexagon treats rank-$1$ *membership* in arbitrary matrix spaces, not $\mathbf{R}_1$-promised basis search). OpenAlex `W2200115418` confirmed `cited_by_count=41` for both STACS & JCSS DOIs, while `filter=cites:W2200115418` returned `HTTP 429` (residual for Gate 2/3 via S2/OCv2/CR).
