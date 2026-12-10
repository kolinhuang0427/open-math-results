# Unconditional Non-Completeness of the Noncommutative Identity Polynomial $ID$ Under $\le_{abp}$ Reductions

## Verdict

**NO — Unconditional Negative Settlement over Every Field $\mathbb{F}$.**

Over every field $\mathbb{F}$ (arbitrary characteristic, finite or infinite), the noncommutative identity (square-word) polynomial family $ID = (ID_d)_{d \ge 0}$, where
$$ID_d(x_0, x_1) = \sum_{w \in \{x_0, x_1\}^d} w \cdot w \in \mathbb{F}\langle x_0, x_1 \rangle,$$
is **unconditionally not $\mathrm{VNP}_{nc}$-complete** — and in fact **not even $\mathrm{VP}_{nc}$-hard** — under $\le_{abp}$ (matrix-substitution) reductions. This settles the open question posed by V. Arvind, Pushkar S. Joglekar, and S. Raja in `arXiv:1508.00395v1` / `ECCC TR15-124` (and Revision 1, 29 Apr 2016; *ACM Transactions on Computation Theory* 9(1), Art. 3, pp. 3:1–3:29, 2016, `doi:10.1145/2956230`), Section 8, lines 1588–1591.

Specifically, we prove an unconditional exponential lower bound against reducing the explicit $\mathrm{VP}_{nc}$ family $\mathrm{PAL}^2 = (\mathrm{PAL}_m \cdot \mathrm{PAL}_m)_{m \ge 0}$ (or $ID^2 = (ID_m \cdot ID_m)_{m \ge 0}$) to $ID$ via $\le_{abp}$ reductions (even allowing arbitrary constant-degree polynomial entries and arbitrary $\mathbb{F}$-linear combinations of entries of the output matrix). Consequently, $\mathrm{PAL}^2, ID^2, D_2, \mathrm{PER} \not\le_{abp} ID$ unconditionally over every field $\mathbb{F}$. Moreover, assuming the $SOS_k$ conjecture (under which $ID \notin \mathrm{VP}_{nc}$ by Hrubeš–Wigderson–Yehudayoff [HWY10a]), $ID$ is $\mathrm{VNP}_{nc}$-intermediate even with respect to $\le_{abp}$ reductions.

---

## 1. Exact Problem Statement and Verbatim Definitions

All verbatim quotes below are taken from the primary source `tools/.arxiv_cache/eprint/1508.00395/main.tex` (V. Arvind, Pushkar S. Joglekar, and S. Raja, *"Noncommutative Valiant's Classes: Structure and Complete Problems"*, `arXiv:1508.00395v1`, 3 Aug 2015; also `ECCC TR15-124` Rev. 1, 29 Apr 2016, and *ACM ToCT* 9(1):3:1–3:29, 2016, `doi:10.1145/2956230`; for recent context on automata/matrix-substitution techniques and noncommutative circuit complexity, see also Arvind–Joglekar `arXiv:2611.02039v1` / `ECCC TR26-300` and `arXiv:2612.06725v1`).

1. **Polynomial families and Valiant's noncommutative classes** (`main.tex`, §1.1, lines 204–228):
   - A sequence $f = (f_n)$ of polynomials $f_n \in \mathbb{F}\langle X_n \rangle$ in noncommuting variables $X_n$ is a *p-family* if both $|X_n|$ and $\deg(f_n)$ are bounded by $n^c$ for some constant $c > 0$.
   - $\mathrm{VP}_{nc}$ consists of p-families $f = (f_n)$ computed by fan-in-$2$ noncommutative arithmetic circuits (with ordered left/right inputs to $\times$-gates and leaf labels in $X_n \cup \mathbb{F}$) of size at most $n^b$ for some $b > 0$.
   - A p-family $f = (f_n)$ lies in $\mathrm{VNP}_{nc}$ if there exist $g = (g_n) \in \mathrm{VP}_{nc}$ and polynomials $p(n), r(n)$ such that
     $$f_n(x_1, \dots, x_{q(n)}) = \sum_{y_1, \dots, y_{r(n)} \in \{0, 1\}} g_{p(n)}(x_1, \dots, x_{q(n)}, y_1, \dots, y_{r(n)}).$$
   - In particular, $\mathrm{VP}_{nc} \subseteq \mathrm{VNP}_{nc}$ over every field $\mathbb{F}$: for any $f = (f_n) \in \mathrm{VP}_{nc}$, taking $r(n) = 1$ and $g_n(X_n, y_1) = y_1 \cdot f_n(X_n) \in \mathrm{VP}_{nc}$ gives $\sum_{y_1 \in \{0,1\}} g_n(X_n, y_1) = 0 \cdot f_n + 1 \cdot f_n = f_n$.

2. **The polynomials $ID$, $\mathrm{PAL}$, $\mathrm{PAL}^2$, $D_2$, and $\mathrm{PER}$** (`main.tex`, §1 lines 166–169, §2.1 lines 360–385, §6 lines 1169–1170, §7 lines 1482–1484):
   - $ID = (ID_d)_{d \ge 0}$, where $ID_d(x_0, x_1) = \sum_{w \in \{x_0, x_1\}^d} w \cdot w \in \mathbb{F}\langle x_0, x_1 \rangle$ (with $ID_0 = 1$).
   - $\mathrm{PAL} = (\mathrm{PAL}_m)_{m \ge 0}$, where $\mathrm{PAL}_m(x_0, x_1) = \sum_{u \in \{x_0, x_1\}^m} u \cdot u^R \in \mathbb{F}\langle x_0, x_1 \rangle$ ($u^R$ denotes the reversal of $u$, and $\mathrm{PAL}_0 = 1$).
   - $\mathrm{PAL}^2 = (\mathrm{PAL}_m \cdot \mathrm{PAL}_m)_{m \ge 0}$ and $ID^2 = (ID_m \cdot ID_m)_{m \ge 0}$, homogeneous of degree $4m$ in $\{x_0, x_1\}$.
   - $D_2 = (D_{2, n})_{n \ge 0}$ over $\{(_1, )_1, (_2, )_2\}$, the sum of all well-balanced bracket strings of length $2n$ (note: §2.1 L381–385 indexes $D_{2, n}$ by half-length $n$, i.e. degree $2n$, whereas §4 L669–674 indexes by degree $d$; our proof works identically under either indexing).
   - $\mathrm{PER} = (\mathrm{PER}_n)_{n \ge 1}$ over $\{x_{i, j}\}_{1 \le i, j \le n}$, where $\mathrm{PER}_n = \sum_{\sigma \in S_n} x_{1, \sigma(1)} x_{2, \sigma(2)} \cdots x_{n, \sigma(n)}$.

3. **The $\le_{abp}$ reducibility** (`main.tex`, §3, lines 447–452):
   > Formally, let $f_n \in \mathbb{F}\langle X_n \rangle$ and $g_n \in \mathbb{F}\langle Y_n \rangle$ as before. We say $f \le_{abp} g$ if there are polynomials $p(n), q(n)$ and the substitution map $\phi : Y_{p(n)} \to M_{q(n)}(X_n \cup \mathbb{F})$ where $M_{q(n)}(X_n \cup \mathbb{F})$ stands for $q(n) \times q(n)$ matrices with entries from $X_n \cup \mathbb{F}$, with the property that $f(X_n)$ is the $(1, q(n))$-th entry of $g(\phi(Y_{p(n)}))$.

   (Lines 440–442 also mention allowing constant-degree monomial entries; Remark 5 of `TR15-124` Rev. 1 notes that replacing the $(1, q(n))$-entry by any fixed entry, the trace, or the sum of entries yields equivalent definitions. Our main theorem handles all of these simultaneously: entries may be arbitrary polynomials in $\mathbb{F}\langle X_n \rangle$ of total degree at most $\Delta$, and the output may be any entry or any $\mathbb{F}$-linear combination of entries.)

4. **Verbatim Open Question** (`main.tex`, §8, lines 1588–1591):
   > In Theorem~\ref{thm:notcomplete} we saw that $ID$ is not $\mathrm{VNP}_{nc}$-complete w.r.t.\ $\le_{iproj}$ reductions. However, we do not know if $ID$ is $\mathrm{VNP}_{nc}$-complete w.r.t.\ $\le_{abp}$ reductions.

---

## 2. Main Theorem and Corollaries

For an integer $m \ge 1$, set $N := 4m$ and partition the $4m$ positions $[4m] = \{1, 2, \dots, 4m\}$ into two equal-sized sets of size $2m$:
$$R := [1, m] \cup [2m + 1, 3m], \qquad C := [m + 1, 2m] \cup [3m + 1, 4m].$$
For any homogeneous degree-$4m$ noncommutative polynomial $P \in \mathbb{F}\langle x_0, x_1 \rangle$, define its $(R, C)$-coefficient matrix $H_{R, C}(P) \in \mathbb{F}^{\{x_0, x_1\}^R \times \{x_0, x_1\}^C}$ (of size $2^{2m} \times 2^{2m}$) by
$$\big(H_{R, C}(P)\big)_{z_R, \, z_C} := [z]\, P,$$
where $z = z_1 z_2 \cdots z_{4m} \in \{x_0, x_1\}^{4m}$ is the unique word whose restriction to positions in $R$ is $z_R$ and whose restriction to positions in $C$ is $z_C$, and $[z]\, P \in \mathbb{F}$ denotes the coefficient of $z$ in $P$.

For a polynomial $F \in \mathbb{F}\langle x_0, x_1 \rangle$, let $F_{[4m]}$ denote its homogeneous component of degree $4m$.

> **Theorem 1 (Exponential Lower Bound for Matrix Substitutions into $ID_d$).**
> Let $\mathbb{F}$ be an arbitrary field, and let $m, q, \Delta \ge 1$ and $d \ge 0$ be integers. Let $M_0, M_1 \in M_q(\mathbb{F}\langle x_0, x_1 \rangle)$ be $q \times q$ matrices whose entries are noncommutative polynomials of total degree at most $\Delta$, and let $F := (ID_d(M_0, M_1))_{i_0, j_0}$ for any fixed indices $i_0, j_0 \in \{1, \dots, q\}$.
>
> Set $M := \lceil m/2 \rceil - \lfloor \Delta/2 \rfloor$. If $M \ge 1$ (equivalently $m \ge 2\lfloor \Delta/2 \rfloor + 1$; in particular, for all $m \ge 1$ when $\Delta = 1$), then:
> $$\mathrm{rank}_{\mathbb{F}}\!\big(H_{R, C}(F_{[4m]})\big) \le \binom{4m + 3}{3} \max(d - 1, 0) \, q^3 \, 2^{2m - M}.$$
> In particular, if $F_{[4m]}$ equals $\mathrm{PAL}_m^2$ or $ID_m^2$ (or any homogeneous degree-$4m$ polynomial with $\mathrm{rank}_{\mathbb{F}}(H_{R, C}(F_{[4m]})) = 2^{2m}$), then $d \ge 2$ and
> $$\binom{4m + 3}{3} (d - 1) \, q^3 \ge 2^{\lceil m/2 \rceil - \lfloor \Delta/2 \rfloor}.$$
> More generally, if $F = \sum_{i, j = 1}^q \lambda_{i, j} (ID_d(M_0, M_1))_{i, j}$ is any $\mathbb{F}$-linear combination of entries of $ID_d(M_0, M_1)$ (such as its trace or the sum of all entries) with $\mathrm{rank}_{\mathbb{F}}(H_{R, C}(F_{[4m]})) = 2^{2m}$ and $M \ge 1$, then $d \ge 2$ and
> $$\binom{4m + 3}{3} (d - 1) \, q^5 \ge 2^{\lceil m/2 \rceil - \lfloor \Delta/2 \rfloor}$$
> (and $\binom{4m+3}{3}(d-1)q^4 \ge 2^{\lceil m/2 \rceil - \lfloor \Delta/2 \rfloor}$ for the trace $\mathrm{tr}(ID_d(M_0, M_1))$).

From Theorem 1 we obtain the unconditional negative settlement of the open question in `arXiv:1508.00395v1` §8:

> **Corollary 1 ($\mathrm{PAL}^2, ID^2 \not\le_{abp} ID$).**
> Over every field $\mathbb{F}$, $\mathrm{PAL}^2 \not\le_{abp} ID$ and $ID^2 \not\le_{abp} ID$. This remains true even if $\le_{abp}$ is generalized to allow matrices whose entries are arbitrary polynomials of degree at most any $\Delta(m) \le m/2$ (in particular any fixed constant $\Delta$ or $\Delta(m) = o(m)$), and regardless of whether the output is a single entry, the trace, or any $\mathbb{F}$-linear combination of entries of $ID_{p(m)}(M_0, M_1)$.

> **Corollary 2 ($ID$ is Neither $\mathrm{VP}_{nc}$-Hard Nor $\mathrm{VNP}_{nc}$-Complete Under $\le_{abp}$).**
> Over every field $\mathbb{F}$, $\mathrm{PAL}^2 \in \mathrm{VP}_{nc} \subseteq \mathrm{VNP}_{nc}$. Consequently, the p-family $ID$ is unconditionally **not $\mathrm{VP}_{nc}$-hard** and **not $\mathrm{VNP}_{nc}$-complete** under $\le_{abp}$ reductions.

> **Corollary 3 ($D_2, \mathrm{PER} \not\le_{abp} ID$).**
> Over every field $\mathbb{F}$, $\mathrm{PAL}^2 \le_{abp} D_2$ and $\mathrm{PAL}^2 \le_{proj} \mathrm{PER}$. By transitivity of $\le_{abp}$, neither $D_2$ nor $\mathrm{PER}$ is $\le_{abp}$-reducible to $ID$.

> **Corollary 4 ($\mathrm{VNP}_{nc}$-Intermediacy Under $\le_{abp}$).**
> Assuming the $SOS_k$ conjecture (under which $ID \notin \mathrm{VP}_{nc}$ by [HWY10a]), $ID$ lies in $\mathrm{VNP}_{nc} \setminus \mathrm{VP}_{nc}$ and is not $\mathrm{VNP}_{nc}$-complete even with respect to $\le_{abp}$ reductions, strengthening the $\le_{iproj}$ intermediacy result of `arXiv:1508.00395v1` §6 (`thm:notcomplete`).

---

## 3. Proof of Theorem 1

The proof combines two elementary, completely self-contained lemmas:
1. **Double-Tent Fréchet Imbalance Lemma (Lemma 1):** Every monotone lattice walk representing how the two copies of $M_w$ in $M_w \cdot M_w$ accumulate degree must pass through a time step $t$ where the resulting prefix set $A$ has $(R, C)$-imbalance at least $M = \lceil m/2 \rceil - \lfloor \Delta/2 \rfloor$.
2. **First-Hitting Tensor Decomposition Lemma (Lemma 2):** Cutting every pair of degree profiles at its unique first hitting time $t^* \in \{1, \dots, d-1\}$ decouples the prefix $w' \in \{0, 1\}^{t^*}$ from the suffix $w'' \in \{0, 1\}^{d - t^*}$, decomposing $H_{R, C}(F_{[4m]})$ into at most $\binom{4m+3}{3}(d-1)q^3$ Kronecker-product matrices, each of rank at most $2^{2m - M}$.

### 3.1. The Double-Tent Potential and Lemma 1

Fix $m \ge 1$ and $N = 4m$. Define the sign sequence $\chi : [4m] \to \{+1, -1\}$ of $(R, C)$ by
$$\chi(j) := \begin{cases} +1 & \text{if } j \in R = [1, m] \cup [2m + 1, 3m], \\ -1 & \text{if } j \in C = [m + 1, 2m] \cup [3m + 1, 4m], \end{cases}$$
and its prefix sum $S : \{0, 1, \dots, 4m\} \to \{0, 1, \dots, m\}$ by $S(0) := 0$ and $S(x) := \sum_{j=1}^x \chi(j)$ for $1 \le x \le 4m$. Explicitly:
$$S(x) = \begin{cases} x & \text{if } 0 \le x \le m, \\ 2m - x & \text{if } m \le x \le 2m, \\ x - 2m & \text{if } 2m \le x \le 3m, \\ 4m - x & \text{if } 3m \le x \le 4m. \end{cases}$$
We record four immediate properties of $S$:
- **(P1) Boundary values:** $S(0) = S(2m) = S(4m) = 0$ and $S(m) = S(3m) = m$.
- **(P2) $1$-Lipschitzness:** $|S(x) - S(y)| \le |x - y|$ for all $x, y \in \{0, \dots, 4m\}$ (since $|S(t) - S(t-1)| = |\chi(t)| = 1$).
- **(P3) Palindromic symmetry:** $S(4m - x) = S(x)$ for all $x \in \{0, \dots, 4m\}$ (direct check on each of the four intervals $[0, m], [m, 2m], [2m, 3m], [3m, 4m]$).
- **(P4) Unimodality on $[0, 2m]$:** For any $0 \le a_1 \le a_2 \le r \le 2m$, we have $S(a_2) \ge \min(S(a_1), S(r))$. Indeed, if $a_2 \le m$ then $a_1 \le a_2 \le m$ gives $S(a_2) = a_2 \ge a_1 = S(a_1)$; if $a_2 > m$ then $m < a_2 \le r \le 2m$ gives $S(a_2) = 2m - a_2 \ge 2m - r = S(r)$.

For any split point $r \in \{0, 1, \dots, 4m\}$ and any $a \in \{0, \dots, r\}$, $c \in \{0, \dots, 4m - r\}$, let
$$A(r; a, c) := [1, a] \cup [r + 1, r + c] \subseteq [4m]$$
(with $[1, 0] = \emptyset$ and $[r+1, r] = \emptyset$). Since $a \le r < r + 1$, the two intervals $[1, a]$ and $[r + 1, r + c]$ are disjoint, so the $(R, C)$-imbalance of $A(r; a, c)$ is
$$\Delta_r(a, c) := |A(r; a, c) \cap R| - |A(r; a, c) \cap C| = \sum_{j=1}^a \chi(j) + \sum_{j=r+1}^{r+c} \chi(j) = S(a) + S(r + c) - S(r).$$
Notice that $\Delta_r(0, 0) = S(0) + S(r) - S(r) = 0$ and $\Delta_r(r, 4m - r) = S(r) + S(4m) - S(r) = 0$.

> **Lemma 1 (Double-Tent Fréchet Imbalance).**
> Let $m, \Delta \ge 1$, $d \ge 0$, and $r \in \{0, 1, \dots, 4m\}$. Let $(a_t, c_t)_{t=0}^d$ be any sequence in $\{0, \dots, r\} \times \{0, \dots, 4m - r\}$ such that $(a_0, c_0) = (0, 0)$, $(a_d, c_d) = (r, 4m - r)$, and $0 \le a_t - a_{t-1} \le \Delta$ and $0 \le c_t - c_{t-1} \le \Delta$ for all $t \in \{1, \dots, d\}$. Then
> $$D := \max_{0 \le t \le d} |\Delta_r(a_t, c_t)| \ge \left\lceil \frac{m}{2} \right\rceil - \left\lfloor \frac{\Delta}{2} \right\rfloor.$$

*Proof.* Set $M := \lceil m/2 \rceil - \lfloor \Delta/2 \rfloor$. If $M \le 0$, the inequality $D \ge 0 \ge M$ is trivial. Assume henceforth that $M \ge 1$. Then $\lceil m/2 \rceil \ge \lfloor \Delta/2 \rfloor + 1$, so $m \ge 2\lfloor \Delta/2 \rfloor + 1 \ge \Delta$. (Also $4m \ge 4\Delta$, and since $a_d + c_d = 4m$ while each step increases $a_t + c_t$ by at most $2\Delta$, we automatically have $d \ge 2$.)

**Case 1: $0 \le r \le 2m$.**
Write $\Delta_r(a, c) = f_r(a) - g_r(c)$, where $f_r(a) := S(a)$ for $a \in [0, r]$ and $g_r(c) := S(r) - S(r + c)$ for $c \in [0, 4m - r]$.
Consider the two target indices
$$c^*_2 := 2m - r, \qquad c^*_3 := 3m - r.$$
Since $0 \le r \le 2m$ and $m \ge 1$, we have $0 \le c^*_2 < c^*_3 < 4m - r = c_d$ and $c^*_3 - c^*_2 = m \ge \Delta$.

Let $j \in \{0, \dots, d\}$ be the largest index with $c_j \le c^*_2$, and let $k \in \{0, \dots, d\}$ be the largest index with $c_k \le c^*_3$. Since $c^*_2 < c^*_3 < c_d$, both $j$ and $k$ are well-defined and satisfy $j \le k < d$. Moreover, $j \ne k$: if $j = k$, then $c_j \le c^*_2 < c^*_3 < c_{j+1}$ (by maximality of $k = j$), whence $c_{j+1} - c_j > c^*_3 - c^*_2 = m \ge \Delta$, contradicting $c_{j+1} - c_j \le \Delta$. Thus $j + 1 \le k$.

Now choose $t_2 \in \{j, j + 1\}$ minimizing $|c_{t_2} - c^*_2|$, and choose $t_3 \in \{k, k + 1\}$ minimizing $|c_{t_3} - c^*_3|$. Then:
1. $t_2 \le j + 1 \le k \le t_3$, so $t_2 \le t_3$ and hence $0 \le a_{t_2} \le a_{t_3} \le r \le 2m$.
2. $|c_{t_2} - c^*_2| \le \lfloor \Delta/2 \rfloor$: if $c_j = c^*_2$ the distance is $0$; otherwise $c_j < c^*_2 < c_{j+1}$ with $(c^*_2 - c_j) + (c_{j+1} - c^*_2) = c_{j+1} - c_j \le \Delta$, so the smaller of these two positive integers is at most $\lfloor \Delta/2 \rfloor$. By the identical argument, $|c_{t_3} - c^*_3| \le \lfloor \Delta/2 \rfloor$.

Using (P1) and (P2) ($S(2m) = 0$, $S(3m) = m$, and $1$-Lipschitzness of $S$):
- $S(r + c_{t_2}) = |S(r + c_{t_2}) - S(2m)| \le |(r + c_{t_2}) - 2m| = |c_{t_2} - c^*_2| \le \lfloor \Delta/2 \rfloor$, so
  $$g_r(c_{t_2}) = S(r) - S(r + c_{t_2}) \ge S(r) - \lfloor \Delta/2 \rfloor.$$
- $m - S(r + c_{t_3}) = |S(3m) - S(r + c_{t_3})| \le |3m - (r + c_{t_3})| = |c_{t_3} - c^*_3| \le \lfloor \Delta/2 \rfloor$, so $S(r + c_{t_3}) \ge m - \lfloor \Delta/2 \rfloor$ and hence
  $$g_r(c_{t_3}) = S(r) - S(r + c_{t_3}) \le S(r) - m + \lfloor \Delta/2 \rfloor.$$

By definition of $D$, at time $t_2$ we have
$$f_r(a_{t_2}) \ge g_r(c_{t_2}) - D \ge S(r) - \lfloor \Delta/2 \rfloor - D.$$
Since $0 \le a_{t_2} \le a_{t_3} \le r \le 2m$ and $\lfloor \Delta/2 \rfloor + D \ge 0$, property (P4) yields
$$f_r(a_{t_3}) = S(a_{t_3}) \ge \min\!\big(S(a_{t_2}), \, S(r)\big) \ge \min\!\big(S(r) - \lfloor \Delta/2 \rfloor - D, \, S(r)\big) = S(r) - \lfloor \Delta/2 \rfloor - D.$$
Therefore, at time $t_3$,
$$D \ge f_r(a_{t_3}) - g_r(c_{t_3}) \ge \big(S(r) - \lfloor \Delta/2 \rfloor - D\big) - \big(S(r) - m + \lfloor \Delta/2 \rfloor\big) = m - 2\lfloor \Delta/2 \rfloor - D.$$
Rearranging gives $2D \ge m - 2\lfloor \Delta/2 \rfloor$. Since $D$ is an integer, $D \ge \lceil m/2 \rceil - \lfloor \Delta/2 \rfloor = M$.

**Case 2: $2m < r \le 4m$.**
Set $r' := 4m - r \in \{0, 1, \dots, 2m - 1\}$ and define the reversed, swapped sequence
$$a'_t := (4m - r) - c_{d - t}, \qquad c'_t := r - a_{d - t} \qquad (0 \le t \le d).$$
Then $(a'_0, c'_0) = (0, 0)$, $(a'_d, c'_d) = (r', 4m - r')$, and for every $t \in \{1, \dots, d\}$,
$$a'_t - a'_{t-1} = c_{d-t+1} - c_{d-t} \in \{0, \dots, \Delta\}, \qquad c'_t - c'_{t-1} = a_{d-t+1} - a_{d-t} \in \{0, \dots, \Delta\}.$$
By palindromic symmetry (P3), for every $t \in \{0, \dots, d\}$,
$$\Delta_{r'}(a'_t, c'_t) = S(4m - r - c_{d-t}) + S(4m - a_{d-t}) - S(4m - r) = S(r + c_{d-t}) + S(a_{d-t}) - S(r) = \Delta_r(a_{d-t}, c_{d-t}).$$
Applying Case 1 to $(a'_t, c'_t)_{t=0}^d$ with split $r' \in [0, 2m]$ gives $D = \max_t |\Delta_{r'}(a'_t, c'_t)| \ge M$. $\square$

---

### 3.2. First-Hitting Tensor Decomposition and Lemma 2

Write $M_b = \sum_{e=0}^{\Delta} M_b^{(e)}$ for $b \in \{0, 1\}$, where each entry of $M_b^{(e)} \in M_q(\mathbb{F}\langle x_0, x_1 \rangle)$ is homogeneous of degree $e$. For any length-$\ell$ bitstring $u = u_1 \cdots u_\ell \in \{0, 1\}^\ell$ and degree profile $\mathbf{e} = (e_1, \dots, e_\ell) \in \{0, \dots, \Delta\}^\ell$, define
$$M_u^{(\mathbf{e})} := M_{u_1}^{(e_1)} M_{u_2}^{(e_2)} \cdots M_{u_\ell}^{(e_\ell)} \in M_q(\mathbb{F}\langle x_0, x_1 \rangle)$$
(with $M_\varepsilon^{()} = I_q$ when $\ell = 0$). Every entry of $M_u^{(\mathbf{e})}$ is homogeneous of degree $|\mathbf{e}| := \sum_{t=1}^\ell e_t$.

> **Lemma 2 (First-Hitting Kronecker Decomposition).**
> Under the hypotheses of Theorem 1 with $M = \lceil m/2 \rceil - \lfloor \Delta/2 \rfloor \ge 1$, the matrix $H_{R, C}(F_{[4m]})$ satisfies
> $$\mathrm{rank}_{\mathbb{F}}\!\big(H_{R, C}(F_{[4m]})\big) \le \binom{4m + 3}{3} \max(d - 1, 0) \, q^3 \, 2^{2m - M}.$$

*Proof.* Set $N := 4m$. First, if $d = 0$, then $ID_0(M_0, M_1) = I_q$, whose entries have degree $0$, so $F_{[N]} = 0$ and $\mathrm{rank}_{\mathbb{F}}(H_{R, C}(F_{[N]})) = 0$. If $d = 1$, then $ID_1(M_0, M_1) = M_0^2 + M_1^2$ has degree at most $2\Delta$; since $M \ge 1$ implies $m \ge \Delta$, we have $N = 4m \ge 4\Delta > 2\Delta$, so again $F_{[N]} = 0$ and the rank is $0$. Thus the bound holds trivially for $d \le 1$.

Assume now that $d \ge 2$. Expanding $M_w = \sum_{\mathbf{e} \in \{0, \dots, \Delta\}^d} M_w^{(\mathbf{e})}$ in $F = \sum_{k=1}^q \sum_{w \in \{0,1\}^d} (M_w)_{i_0, k} (M_w)_{k, j_0}$ and taking the homogeneous degree-$N$ part yields
$$F_{[N]} = \sum_{r=0}^{N} \sum_{k=1}^{q} \sum_{(\mathbf{e}, \mathbf{f}) \in \mathcal{E}_r} \sum_{w \in \{0, 1\}^d} \big(M_w^{(\mathbf{e})}\big)_{i_0, k} \cdot \big(M_w^{(\mathbf{f})}\big)_{k, j_0},$$
where $\mathcal{E}_r := \{ (\mathbf{e}, \mathbf{f}) \in \{0, \dots, \Delta\}^d \times \{0, \dots, \Delta\}^d : |\mathbf{e}| = r, \; |\mathbf{f}| = N - r \}$.

Fix $r \in \{0, \dots, N\}$. For any $(\mathbf{e}, \mathbf{f}) \in \mathcal{E}_r$, consider its cumulative degree sequence $a_t(\mathbf{e}) := \sum_{i=1}^t e_i \in \{0, \dots, r\}$ and $c_t(\mathbf{f}) := \sum_{i=1}^t f_i \in \{0, \dots, N - r\}$ for $0 \le t \le d$. By Lemma 1, there exists at least one $t \in \{0, \dots, d\}$ with $|\Delta_r(a_t(\mathbf{e}), c_t(\mathbf{f}))| \ge M \ge 1$. Since $\Delta_r(a_0, c_0) = \Delta_r(0, 0) = 0$ and $\Delta_r(a_d, c_d) = \Delta_r(r, N - r) = 0$, the **unique smallest** index $t^*(\mathbf{e}, \mathbf{f})$ satisfying $|\Delta_r(a_t(\mathbf{e}), c_t(\mathbf{f}))| \ge M$ lies in $\{1, \dots, d - 1\}$.

Partition $\mathcal{E}_r$ according to the triple $(t^*, a, c) := (t^*(\mathbf{e}, \mathbf{f}), \, a_{t^*}(\mathbf{e}), \, c_{t^*}(\mathbf{f}))$. Let $\mathcal{T}_r$ be the set of triples $(t^*, a, c)$ with $1 \le t^* \le d - 1$, $0 \le a \le r$, $0 \le c \le N - r$, and $|\Delta_r(a, c)| \ge M$. For each $(t^*, a, c) \in \mathcal{T}_r$, define
$$\mathcal{P}_{r, t^*, a, c} := \Big\{ (\mathbf{e}', \mathbf{f}') \in \big(\{0, \dots, \Delta\}^{t^*}\big)^2 : |\mathbf{e}'| = a,\; |\mathbf{f}'| = c,\; \forall t \in \{1, \dots, t^*-1\},\; |\Delta_r(a_t(\mathbf{e}'), c_t(\mathbf{f}'))| < M \Big\},$$
$$\mathcal{S}_{r, t^*, a, c} := \Big\{ (\mathbf{e}'', \mathbf{f}'') \in \big(\{0, \dots, \Delta\}^{d - t^*}\big)^2 : |\mathbf{e}''| = r - a,\; |\mathbf{f}''| = N - r - c \Big\}.$$
Splitting $\mathbf{e} = (\mathbf{e}', \mathbf{e}'')$ and $\mathbf{f} = (\mathbf{f}', \mathbf{f}'')$ at position $t^*$ gives an exact bijection between the fiber of $\mathcal{E}_r$ over $(t^*, a, c)$ and the Cartesian product $\mathcal{P}_{r, t^*, a, c} \times \mathcal{S}_{r, t^*, a, c}$:
- $(\Rightarrow)$: If $t^*(\mathbf{e}, \mathbf{f}) = t^*$, $a_{t^*}(\mathbf{e}) = a$, $c_{t^*}(\mathbf{f}) = c$, then $(\mathbf{e}', \mathbf{f}') \in \mathcal{P}_{r, t^*, a, c}$ by minimality of $t^*$, and $|\mathbf{e}''| = |\mathbf{e}| - |\mathbf{e}'| = r - a$, $|\mathbf{f}''| = |\mathbf{f}| - |\mathbf{f}'| = N - r - c$, so $(\mathbf{e}'', \mathbf{f}'') \in \mathcal{S}_{r, t^*, a, c}$.
- $(\Leftarrow)$: Conversely, if $(\mathbf{e}', \mathbf{f}') \in \mathcal{P}_{r, t^*, a, c}$ and $(\mathbf{e}'', \mathbf{f}'') \in \mathcal{S}_{r, t^*, a, c}$, then $|\mathbf{e}| = r$, $|\mathbf{f}| = N - r$, $|\Delta_r(a_t, c_t)| < M$ for all $t < t^*$, and $|\Delta_r(a_{t^*}, c_{t^*})| = |\Delta_r(a, c)| \ge M$, so $t^*(\mathbf{e}, \mathbf{f}) = t^*$, $a_{t^*}(\mathbf{e}) = a$, and $c_{t^*}(\mathbf{f}) = c$.

Now split each $w \in \{0, 1\}^d$ as $w = w' w''$ with $w' \in \{0, 1\}^{t^*}$ and $w'' \in \{0, 1\}^{d - t^*}$. By associativity of matrix multiplication over the noncommutative ring $\mathbb{F}\langle x_0, x_1 \rangle$,
$$\big(M_{w' w''}^{(\mathbf{e}', \mathbf{e}'')}\big)_{i_0, k} = \sum_{p=1}^q \big(M_{w'}^{(\mathbf{e}')}\big)_{i_0, p} \cdot \big(M_{w''}^{(\mathbf{e}'')}\big)_{p, k}, \qquad \big(M_{w' w''}^{(\mathbf{f}', \mathbf{f}'')}\big)_{k, j_0} = \sum_{s=1}^q \big(M_{w'}^{(\mathbf{f}')}\big)_{k, s} \cdot \big(M_{w''}^{(\mathbf{f}'')}\big)_{s, j_0}.$$
Let $\Theta := \{ (r, t^*, a, c, k, p, s) : 0 \le r \le N,\; (t^*, a, c) \in \mathcal{T}_r,\; 1 \le k, p, s \le q \}$. Substituting the product bijection into $F_{[N]}$ gives
$$F_{[N]} = \sum_{\theta \in \Theta} \sum_{\substack{(\mathbf{e}', \mathbf{f}') \in \mathcal{P}_{r, t^*, a, c} \\ w' \in \{0, 1\}^{t^*}}} \sum_{\substack{(\mathbf{e}'', \mathbf{f}'') \in \mathcal{S}_{r, t^*, a, c} \\ w'' \in \{0, 1\}^{d - t^*}}} \big(M_{w'}^{(\mathbf{e}')}\big)_{i_0, p} \cdot \big(M_{w''}^{(\mathbf{e}'')}\big)_{p, k} \cdot \big(M_{w'}^{(\mathbf{f}')}\big)_{k, s} \cdot \big(M_{w''}^{(\mathbf{f}'')}\big)_{s, j_0}.$$

In each summand indexed by $\theta = (r, t^*, a, c, k, p, s) \in \Theta$, the four factors in the product are homogeneous of degrees $a$, $r - a$, $c$, and $N - r - c$, respectively, which sum to $N$. Therefore, for any word $z = z_1 \cdots z_N \in \{x_0, x_1\}^N$, the coefficient of $z$ in a product $P_1 Q_1 P_2 Q_2$ of polynomials homogeneous of degrees $a, r-a, c, N-r-c$ is the product in $\mathbb{F}$ of the four scalar coefficients:
$$[z](P_1 Q_1 P_2 Q_2) = \big([z_{[1, a]}] P_1\big) \big([z_{[a+1, r]}] Q_1\big) \big([z_{[r+1, r+c]}] P_2\big) \big([z_{[r+c+1, N]}] Q_2\big),$$
where $z_{[u, v]} := z_u z_{u+1} \cdots z_v$ (the empty word when $u > v$). Because scalars in $\mathbb{F}$ commute, we can regroup the factors depending on $(\mathbf{e}', \mathbf{f}', w')$ separately from those depending on $(\mathbf{e}'', \mathbf{f}'', w'')$. Set
$$A_\theta := A(r; a, c) = [1, a] \cup [r + 1, r + c], \qquad B_\theta := [N] \setminus A_\theta = [a + 1, r] \cup [r + c + 1, N],$$
and define functions $U_\theta : \{x_0, x_1\}^{A_\theta} \to \mathbb{F}$ and $W_\theta : \{x_0, x_1\}^{B_\theta} \to \mathbb{F}$ by
$$U_\theta(z_{A_\theta}) := \sum_{(\mathbf{e}', \mathbf{f}') \in \mathcal{P}_{r, t^*, a, c}} \sum_{w' \in \{0, 1\}^{t^*}} \Big([z_{[1, a]}]\big(M_{w'}^{(\mathbf{e}')}\big)_{i_0, p}\Big) \Big([z_{[r+1, r+c]}]\big(M_{w'}^{(\mathbf{f}')}\big)_{k, s}\Big),$$
$$W_\theta(z_{B_\theta}) := \sum_{(\mathbf{e}'', \mathbf{f}'') \in \mathcal{S}_{r, t^*, a, c}} \sum_{w'' \in \{0, 1\}^{d - t^*}} \Big([z_{[a+1, r]}]\big(M_{w''}^{(\mathbf{e}'')}\big)_{p, k}\Big) \Big([z_{[r+c+1, N]}]\big(M_{w''}^{(\mathbf{f}'')}\big)_{s, j_0}\Big).$$
Then for every word $z \in \{x_0, x_1\}^N$,
$$[z]\, F_{[N]} = \sum_{\theta \in \Theta} U_\theta(z_{A_\theta}) \cdot W_\theta(z_{B_\theta}).$$

Equivalently, defining $H_\theta \in \mathbb{F}^{\{x_0, x_1\}^R \times \{x_0, x_1\}^C}$ by $(H_\theta)_{z_R, z_C} := U_\theta(z_{A_\theta}) W_\theta(z_{B_\theta})$, we have the exact matrix identity
$$H_{R, C}(F_{[N]}) = \sum_{\theta \in \Theta} H_\theta.$$
For each fixed $\theta \in \Theta$, since $R = (R \cap A_\theta) \sqcup (R \cap B_\theta)$ and $C = (C \cap A_\theta) \sqcup (C \cap B_\theta)$, up to row and column permutations the matrix $H_\theta$ is the Kronecker product $\widehat{U}_\theta \otimes \widehat{W}_\theta$, where $\widehat{U}_\theta$ has dimensions $2^{|R \cap A_\theta|} \times 2^{|C \cap A_\theta|}$ and $\widehat{W}_\theta$ has dimensions $2^{|R \cap B_\theta|} \times 2^{|C \cap B_\theta|}$. Let $\alpha := |R \cap A_\theta|$ and $\beta := |C \cap A_\theta|$. Then:
- $\alpha - \beta = |R \cap A_\theta| - |C \cap A_\theta| = \Delta_r(a, c)$, so $|\alpha - \beta| \ge M$;
- $|R \cap B_\theta| = |R| - \alpha = 2m - \alpha$ and $|C \cap B_\theta| = |C| - \beta = 2m - \beta$.

Therefore, over any field $\mathbb{F}$,
$$\mathrm{rank}_{\mathbb{F}}(H_\theta) = \mathrm{rank}_{\mathbb{F}}(\widehat{U}_\theta) \cdot \mathrm{rank}_{\mathbb{F}}(\widehat{W}_\theta) \le 2^{\min(\alpha, \beta)} \cdot 2^{\min(2m - \alpha, \, 2m - \beta)} = 2^{\min(\alpha, \beta) + 2m - \max(\alpha, \beta)} = 2^{2m - |\alpha - \beta|} \le 2^{2m - M}.$$

Finally, we bound $|\Theta|$. The number of triples $(r, a, c)$ with $0 \le r \le 4m$, $0 \le a \le r$, and $0 \le c \le 4m - r$ equals $\binom{4m + 3}{3}$ via the bijection $(r, a, c) \leftrightarrow \{a, \, r + 1, \, r + c + 2\} \in \binom{\{0, 1, \dots, 4m + 2\}}{3}$. Since $t^* \in \{1, \dots, d - 1\}$ has $d - 1$ choices and $(k, p, s) \in [q]^3$ has $q^3$ choices,
$$|\Theta| \le \binom{4m + 3}{3} (d - 1) q^3.$$
By subadditivity of matrix rank over $\mathbb{F}$,
$$\mathrm{rank}_{\mathbb{F}}\!\big(H_{R, C}(F_{[4m]})\big) \le \sum_{\theta \in \Theta} \mathrm{rank}_{\mathbb{F}}(H_\theta) \le \binom{4m + 3}{3} (d - 1) q^3 \, 2^{2m - M}. \qquad \square$$

### 3.3. Completion of the Proof of Theorem 1

For $\mathrm{PAL}_m^2 = \sum_{u, v \in \{x_0, x_1\}^m} u \, u^R \, v \, v^R$:
- Each row index $z_R \in \{x_0, x_1\}^R$ encodes a pair $(u, v) \in \{x_0, x_1\}^m \times \{x_0, x_1\}^m$ (with $u = z_{[1, m]}$ and $v = z_{[2m+1, 3m]}$).
- Each column index $z_C \in \{x_0, x_1\}^C$ encodes a pair $(u', v') \in \{x_0, x_1\}^m \times \{x_0, x_1\}^m$ (with $u' = z_{[m+1, 2m]}$ and $v' = z_{[3m+1, 4m]}$).
- The corresponding word is $z = u \, u' \, v \, v'$, so
  $$\big(H_{R, C}(\mathrm{PAL}_m^2)\big)_{(u, v), (u', v')} = \begin{cases} 1 & \text{if } u' = u^R \text{ and } v' = v^R, \\ 0 & \text{otherwise.} \end{cases}$$
Since $(u, v) \mapsto (u^R, v^R)$ is a bijection on $\{x_0, x_1\}^m \times \{x_0, x_1\}^m$, $H_{R, C}(\mathrm{PAL}_m^2)$ is a $2^{2m} \times 2^{2m}$ permutation matrix, hence has rank $2^{2m}$ over every field $\mathbb{F}$. By the same calculation, $H_{R, C}(ID_m^2) = I_{2^{2m}}$ is the $2^{2m} \times 2^{2m}$ identity matrix, which also has rank $2^{2m}$ over every field $\mathbb{F}$.

Combining $\mathrm{rank}_{\mathbb{F}}(H_{R, C}(F_{[4m]})) = 2^{2m}$ with Lemma 2 immediately gives
$$2^{2m} \le \binom{4m + 3}{3} \max(d - 1, 0) \, q^3 \, 2^{2m - M},$$
forcing $d \ge 2$ and $\binom{4m + 3}{3} (d - 1) q^3 \ge 2^M = 2^{\lceil m/2 \rceil - \lfloor \Delta/2 \rfloor}$.

Finally, if $F = \sum_{i, j = 1}^q \lambda_{i, j} (ID_d(M_0, M_1))_{i, j}$ is any $\mathbb{F}$-linear combination of entries of $ID_d(M_0, M_1)$, then $H_{R, C}(F_{[4m]}) = \sum_{i, j = 1}^q \lambda_{i, j} H_{R, C}((ID_d(M_0, M_1))_{i, j, [4m]})$. Applying Lemma 2 to each of the $q^2$ pairs $(i, j)$ (or the $q$ diagonal pairs $(i, i)$ for the trace) and subadditivity of rank gives
$$\binom{4m + 3}{3}(d - 1) q^5 \ge 2^M$$
(and $\binom{4m+3}{3}(d-1)q^4 \ge 2^M$ for the trace). This completes the proof of Theorem 1. $\square$

---

## 4. Proofs of Corollaries 1–4

### Proof of Corollary 1 ($\mathrm{PAL}^2, ID^2 \not\le_{abp} ID$)
Suppose for contradiction that $\mathrm{PAL}^2$ (or $ID^2$) reduces to $ID$ via a family of $q(m) \times q(m)$ matrix substitutions into $ID_{p(m)}$ whose entries have degree at most $\Delta(m)$, where $\Delta(m) \le m/2$ for all sufficiently large $m$ (replacing $\Delta(m)$ by $\max(\Delta(m), 1) \ge 1$ if $\Delta(m) = 0$; in particular, this covers any fixed constant $\Delta$ or any $\Delta(m) = o(m)$), and where $p(m), q(m)$ are bounded by polynomials in $m$. Choose integers $C \ge 1$ and $e \ge 1$ such that $p(m) \le C m^e$ and $q(m) \le C m^e$ for all $m \ge 1$, and pick $m_1 \ge 4$ such that $\max(\Delta(m), 1) \le m/2$ for all $m \ge m_1$. Set $K := 6e + 3$ (covering even the $q^5$ linear-combination bound). For every $m \ge m_1$, writing $\widetilde{\Delta}(m) := \max(\Delta(m), 1) \ge 1$, we have $\lfloor \widetilde{\Delta}(m)/2 \rfloor \le \lfloor m/4 \rfloor$, and hence
$$M(m) := \left\lceil \frac{m}{2} \right\rceil - \left\lfloor \frac{\widetilde{\Delta}(m)}{2} \right\rfloor \ge \left\lceil \frac{m}{2} \right\rceil - \left\lfloor \frac{m}{4} \right\rfloor \ge \left\lfloor \frac{m}{4} \right\rfloor \ge 1$$
(verifiable immediately for each residue of $m \bmod 4$). Applying Theorem 1 and $\binom{4m+3}{3} \le (7m)^3 = 343 m^3$ gives
$$2^{\lfloor m/4 \rfloor} \le 2^{M(m)} \le \binom{4m + 3}{3} p(m) q(m)^5 \le 343 C^6 m^K.$$
However, letting $t := \lfloor m/4 \rfloor$, for every $m \ge 8(K + 1)$ we have $t \ge 2(K + 1)$ and $m \le 4t + 3 \le 5t$, so $t - K > t/2 \ge m/10$ and the binomial theorem gives
$$2^t = (1 + 1)^t > \binom{t}{K + 1} = \frac{t(t-1)\cdots(t-K)}{(K+1)!} \ge \frac{(t/2)^{K+1}}{(K+1)!} \ge \frac{m^{K+1}}{10^{K+1}(K+1)!}.$$
Thus for all $m \ge \max\!\big(m_1, \, 8(K+1), \, 343 C^6 10^{K+1} (K+1)! + 1\big)$, we obtain $2^{\lfloor m/4 \rfloor} > 343 C^6 m^K$, a contradiction. $\square$

### Proof of Corollary 2 ($ID$ is Neither $\mathrm{VP}_{nc}$-Hard Nor $\mathrm{VNP}_{nc}$-Complete Under $\le_{abp}$)
For every $m \ge 0$, $\mathrm{PAL}_m \in \mathbb{F}\langle x_0, x_1 \rangle$ satisfies the recurrence
$$\mathrm{PAL}_0 = 1, \qquad \mathrm{PAL}_j = x_0 \mathrm{PAL}_{j-1} x_0 + x_1 \mathrm{PAL}_{j-1} x_1 \quad (1 \le j \le m).$$
Each inductive step uses $4$ multiplication gates and $1$ addition gate, so $\mathrm{PAL}_m$ is computed by a noncommutative (skew) arithmetic circuit of size $O(m)$ over any field $\mathbb{F}$, and $\mathrm{PAL}_m^2 = \mathrm{PAL}_m \cdot \mathrm{PAL}_m$ adds one multiplication gate (total size $O(m)$, degree $4m$, $2$ variables). Thus $\mathrm{PAL}^2 \in \mathrm{VP}_{nc}$. Since $\mathrm{PAL}_m^2(x_0, x_1) = \sum_{y_1 \in \{0, 1\}} y_1 \cdot \mathrm{PAL}_m^2(x_0, x_1)$ holds over every field $\mathbb{F}$ with $g_m(x_0, x_1, y_1) := y_1 \cdot \mathrm{PAL}_m^2(x_0, x_1) \in \mathrm{VP}_{nc}$, we have $\mathrm{PAL}^2 \in \mathrm{VP}_{nc} \subseteq \mathrm{VNP}_{nc}$. By Corollary 1, $\mathrm{PAL}^2 \not\le_{abp} ID$, so $ID$ is neither $\mathrm{VP}_{nc}$-hard nor $\mathrm{VNP}_{nc}$-complete under $\le_{abp}$ reductions over any field $\mathbb{F}$. $\square$

### Proof of Corollary 3 ($D_2, \mathrm{PER} \not\le_{abp} ID$)
We verify three elementary, self-contained facts over every field $\mathbb{F}$:

1. **Transitivity of $\le_{abp}$** (Proposition `transitive-abp` of `1508.00395v1`): Suppose $f \le_{abp} g$ via $\phi_1 : Y_{p_1(n)} \to M_{q_1(n)}(X_n \cup \mathbb{F})$ and $g \le_{abp} h$ via $\phi_2 : Z_{p_2(m)} \to M_{q_2(m)}(Y_m \cup \mathbb{F})$. For $m = p_1(n)$ and $z \in Z_{p_2(m)}$, form the $(q_2 q_1) \times (q_2 q_1)$ block matrix $\psi(z) \in M_{q_2}(M_{q_1}(X_n \cup \mathbb{F}))$ by replacing every variable entry $y \in Y_m$ of $\phi_2(z)$ by $\phi_1(y)$ and every scalar entry $\alpha \in \mathbb{F}$ by $\alpha I_{q_1}$. Because entrywise application of the unital ring homomorphism $\tilde{\phi}_1 : \mathbb{F}\langle Y_m \rangle \to M_{q_1}(\mathbb{F}\langle X_n \rangle)$ ($y \mapsto \phi_1(y)$, $\alpha \mapsto \alpha I_{q_1}$) is a unital ring homomorphism $M_{q_2}(\mathbb{F}\langle Y_m \rangle) \to M_{q_2}(M_{q_1}(\mathbb{F}\langle X_n \rangle))$, the $(1, q_2)$-block of $h_{p_2(m)}(\psi(Z_{p_2(m)}))$ equals $\tilde{\phi}_1((h_{p_2(m)}(\phi_2(Z_{p_2(m)})))_{1, q_2}) = g_m(\phi_1(Y_m))$. Under lexicographic indexing $(u, a) \mapsto (u-1)q_1 + a$, the $(1, q_1)$-entry of block $(1, q_2)$ is the $(1, q_2 q_1)$-entry of $h_{p_2(m)}(\psi(Z_{p_2(m)}))$, which equals $f_n(X_n)$. Every entry of $\psi(z)$ lies in $X_n \cup \mathbb{F}$, so $f \le_{abp} h$.

2. **$\mathrm{PAL}^2 \le_{abp} D_2$ over every field $\mathbb{F}$:** For $m = 0$, $\mathrm{PAL}_0^2 = 1 = (D_{2, 0})_{1, 1}$. For $m \ge 1$, let $D_{2, 2m}$ denote the degree-$4m$ Dyck polynomial over $\{ (, ), [, ] \}$ (indexed by half-length $2m$ as in §2.1, or $D_{2, 4m}$ under §4 degree indexing). Define four $(4m + 1) \times (4m + 1)$ matrices $M_{(}, M_{[}, M_{)}, M_{]} \in M_{4m+1}(\{x_0, x_1, 0\})$ (1-indexed) whose only nonzero entries are:
   - $M_{(}[i, i+1] = x_0$ and $M_{[}[i, i+1] = x_1$ for $i \in \{1, \dots, m\} \cup \{2m+1, \dots, 3m\}$;
   - $M_{)}[i, i+1] = x_0$ and $M_{]}[i, i+1] = x_1$ for $i \in \{m+1, \dots, 2m\} \cup \{3m+1, \dots, 4m\}$.
   A length-$4m$ string $w = u_1 v_1 u_2 v_2$ ($|u_1|=|v_1|=|u_2|=|v_2|=m$) contributes a nonzero $(1, 4m+1)$-entry iff $u_1, u_2 \in \{(, [\}^m$ and $v_1, v_2 \in \{), ]\}^m$. Such a string is well-balanced in $D_{2, 2m}$ iff $v_1$ matches $u_1^R$ and $v_2$ matches $u_2^R$ (since reading $u_1$ pushes $m$ opens and reading $v_1$ pops all $m$ opens, emptying the stack at position $2m$, and identically for $u_2 v_2$). Each surviving monomial substitutes `(` and `)` by $x_0$, and `[` and `]` by $x_1$, yielding $(D_{2, 2m}(M_{(}, M_{)}, M_{[}, M_{]}))_{1, 4m+1} = \mathrm{PAL}_m^2(x_0, x_1)$.

3. **$\mathrm{PAL}^2 \le_{proj} \mathrm{PER}$ (hence $\mathrm{PAL}^2 \le_{abp} \mathrm{PER}$) over every field $\mathbb{F}$:** For $m \ge 1$, define the $2m \times 2m$ matrix $A \in M_{2m}(\{x_0, x_1, 0\})$ whose only nonzero entries are, for each $i \in \{1, \dots, m\}$:
   $$A_{i, 2i-1} = x_0, \qquad A_{i, 2i} = x_1, \qquad A_{2m+1-i, 2i-1} = x_1, \qquad A_{2m+1-i, 2i} = x_0.$$
   For each $i \in [m]$, the two rows $\{i, 2m+1-i\}$ have nonzero entries exclusively in columns $\{2i-1, 2i\}$, so a permutation $\sigma \in S_{2m}$ contributes a nonzero monomial to $\mathrm{PER}_{2m}(A)$ iff $\{\sigma(i), \sigma(2m+1-i)\} = \{2i-1, 2i\}$ for every $i \in [m]$. The two bijections between $\{i, 2m+1-i\}$ and $\{2i-1, 2i\}$ assign both positions $i$ and $2m+1-i$ to $x_0$, or both to $x_1$. Hence $\mathrm{PER}_{2m}(A) = \sum_{u \in \{x_0, x_1\}^m} u u^R = \mathrm{PAL}_m(x_0, x_1)$, and $\mathrm{PER}_{4m}(\mathrm{diag}(A, A)) = \mathrm{PAL}_m^2(x_0, x_1)$ for all $m \ge 1$. Uniformly for all $m \ge 0$ with the single polynomial $p(m) = 4m + 1$, substituting the $(4m + 1) \times (4m + 1)$ block-diagonal matrix $\mathrm{diag}(A, A, 1) \in M_{4m+1}(\{x_0, x_1, 0, 1\})$ (equal to $(1)$ at $m = 0$) into $\mathrm{PER}_{4m+1}$ gives
   $$\mathrm{PER}_{4m+1}\!\big(\mathrm{diag}(A, A, 1)\big) = \mathrm{PER}_{2m}(A) \cdot \mathrm{PER}_{2m}(A) \cdot 1 = \mathrm{PAL}_m^2(x_0, x_1).$$
   Thus $\mathrm{PAL}^2 \le_{proj} \mathrm{PER}$, and hence $\mathrm{PAL}^2 \le_{abp} \mathrm{PER}$.

If $D_2 \le_{abp} ID$ or $\mathrm{PER} \le_{abp} ID$, then transitivity gives $\mathrm{PAL}^2 \le_{abp} ID$, contradicting Corollary 1. $\square$

### Proof of Corollary 4 ($\mathrm{VNP}_{nc}$-Intermediacy Under $\le_{abp}$)
Clearly $ID \in \mathrm{VNP}_{nc}$ (`1508.00395v1` §6, L1142; explicitly $ID_d(x_0, x_1) = \sum_{y_1, \dots, y_d \in \{0, 1\}} \prod_{i=1}^d ((1 - y_i) x_0 + y_i x_1) \cdot \prod_{i=1}^d ((1 - y_i) x_0 + y_i x_1)$). Assuming the $SOS_k$ conjecture, Hrubeš–Wigderson–Yehudayoff [HWY10a] proved $ID \notin \mathrm{VP}_{nc}$. Combined with Corollary 2, $ID \in \mathrm{VNP}_{nc} \setminus \mathrm{VP}_{nc}$ and $ID$ is not $\mathrm{VNP}_{nc}$-complete under $\le_{abp}$ reductions. $\square$

---

## 5. Verification

The companion pure-stdlib exact-arithmetic verification script [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/arvind-1508.00395-id-vnpnc-abp-complete/verify.py) runs under `.venv/bin/python -B -W error -u targets/arvind-1508.00395-id-vnpnc-abp-complete/verify.py` (using zero `float`, zero `complex`, zero `ast.Div`, and zero negative `ast.Pow`) and independently checks:
1. **Lemma 1 (Exact Double-Tent Fréchet Imbalance):** Exact properties (P1)–(P4) of $S$ and exact DP minimax over all monotone paths for all $1 \le m \le 10$, $1 \le \Delta \le 5$, and all $0 \le r \le 4m$, confirming $\min_{\text{path}} \max_t |\Delta_r(a_t, c_t)| \ge \lceil m/2 \rceil - \lfloor \Delta/2 \rfloor$ with exact sharpness at $\Delta = 1$.
2. **Combinatorial Count Identity & Asymptotic Bounds:** Exact verification of $\sum_{r=0}^{4m}(r+1)(4m-r+1) = \binom{4m+3}{3}$ and the bijection $(r, a, c) \leftrightarrow \{a, r+1, r+c+2\}$ for $1 \le m \le 25$, plus the elementary binomial-theorem threshold of Corollary 1.
3. **Lemma 2 (Exact First-Hitting Decomposition & Matrix Rank Bound):** Direct evaluation of $F_{[4m]} = (ID_d(M_0, M_1))_{i_0, j_0, [4m]}$ versus the decomposed sum $\sum_{\theta \in \Theta} U_\theta(z_{A_\theta}) W_\theta(z_{B_\theta})$ across random matrices $M_0, M_1$ over $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$, and $\mathbb{F}_5$ (including arbitrary $(i_0, j_0)$, $q=1$, $d=0, 1$, $\Delta = 1, 2$), with explicit per-$\theta$ Gaussian-elimination verification of $\mathrm{rank}(H_\theta) \le 2^{2m - M}$ on all $m \le 2, \Delta = 1$ cases (and exact polynomial identity $F_{\mathrm{direct}} = F_{\mathrm{decomp}}$ + $|\Theta|$ count at $m = 3, \Delta = 2$ over $\mathbb{Q}, \mathbb{F}_2$), plus trace and linear-combination rank tests over $\mathbb{Q}, \mathbb{F}_2, \mathbb{F}_3$.
4. **Full Rank of $H_{R, C}(\mathrm{PAL}_m^2)$ and $H_{R, C}(ID_m^2)$:** Exact verification over $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$, and $\mathbb{F}_5$ for $m = 1, 2, 3$ ($4 \times 4$, $16 \times 16$, $64 \times 64$ matrices).
5. **Corollary 2–3 Constructions:** Exact symbolic verification of the $\mathrm{VP}_{nc}$ recurrence for $\mathrm{PAL}_m^2$, the $(4m+1) \times (4m+1)$ $\le_{abp}$-reduction $\mathrm{PAL}_m^2 \le_{abp} D_{2, 2m}$ for $m = 1, 2$, the $4m \times 4m$ $\le_{proj}$-reduction $\mathrm{PAL}_m^2 \le_{proj} \mathrm{PER}_{4m}$ for $m = 1, 2$ (and $\mathrm{PAL}_3 = \mathrm{PER}_6(A)$), and block-matrix transitivity of $\le_{abp}$.
6. **Self-AST Purity Audit:** Verifies zero forbidden nodes (`float`, `complex`, `eval`, `exec`, `ast.Div`, negative `ast.Pow`) and pure standard-library imports.

---

## 6. Novelty and Scope Note

- **Novelty:** Cleared Gate 1 (`2026-12-09T20:51Z`), Gate 2 (`2026-12-09T20:55:34Z`, `watch-k`), and Deep Gate 2.5 + Gate 3 (`2026-12-10T07:22:58Z`, `watch-l`, `PASS — 100% NOVEL`; receipts in `notes/novelty-gate2.5.md` and `notes/novelty-gate3.md`).
- **Distinctness from related literature:** The published journal version of the source paper (*ACM ToCT* 9(1):3:1–3:29, 2016, `doi:10.1145/2956230`) and `ECCC TR15-124` Rev. 1 (29 Apr 2016) leave the $\le_{abp}$-completeness of $ID$ unresolved (noting only that the reverse direction $ID \not\le_{abp} D_2$ would yield superpolynomial circuit lower bounds). Subsequent citing and nearby works address distinct questions: Chatterjee (`CCC 2021`, `doi:10.4230/LIPIcs.CCC.2021.7`) studies abecedarian formulas versus ABPs; Arvind–Joglekar (`arXiv:2611.02039v1` / `ECCC TR26-300`, Nov 2026) proves factor closure of $\mathrm{VP}_{nc}$ and $\mathrm{VNP}_{nc}$ using NFA-based matrix substitutions; and `arXiv:2612.06725v1` (Dec 2026) addresses noncommutative circuit lower bounds without considering $\le_{abp}$-reducibility to $ID$.
- **Status label:** `written proof, internally audited` — Gate 1 independent verifier `notes/check-71-verify.py` PASS, blind Pro Pass-2 adversarial audit `AUDIT.md` PASS, Gate 3 novelty `PASS — 100% NOVEL`. (Internal audit and exact finite verification are not external peer review or a formal Lean proof.)
- **What is not established:** We do not establish $ID \notin \mathrm{VP}_{nc}$ unconditionally (i.e. $ID \not\le_{abp} D_2$, the reverse direction), nor do we decide $\mathrm{PAL} \le_{abp} ID$ (a single palindrome $\mathrm{PAL}_m$ has a single tent, for which the Fréchet distance vanishes at $r = m$).
