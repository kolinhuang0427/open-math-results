# Proof: Unsatisfiable Hitting Clause-Sets in $\mathcal{SED}$ with Minimum Variable-Degree $k + 1$

This document settles **Question `que:surpminv`** from Oliver Kullmann and Xishun Zhao, *Bounds for variables with few occurrences in conjunctive normal forms* (`arXiv:1408.0629v5`, Section 8, `L3997–3999`, and Section 12, `L4635`), in the **affirmative** for **every** $k \in \mathbb{N}$.

---

## 1. Preliminaries & Exact Definitions (`arXiv:1408.0629v5`)

Following `arXiv:1408.0629v5` (`L2349–2367, L2410–2417, L2578–2584, L3647–3650`):
- For a finite variable set $V = \{1, \dots, n\}$, a clause $C \subset V \cup (-V)$ is clash-free ($C \cap (-C) = \emptyset$).
- A clause-set $F \in \mathrm{Cls}$ is *hitting* ($F \in \mathcal{HIT}$) if every two distinct clauses $C, D \in F$ satisfy $C \cap (-D) \ne \emptyset$. For $F \in \mathcal{HIT}$, $F \in \mathcal{UHIT}$ (unsatisfiable hitting) iff $\sum_{C \in F} 2^{-|C|} = 1$ (equivalently, the falsifying subcubes $\mathrm{fals}(C) \subseteq \{0, 1\}^n$ partition $\{0, 1\}^n$, where a total assignment $\alpha \in \{0,1\}^n$ falsifies $C$ iff $\alpha(v) = 0$ for all $+v \in C$ and $\alpha(v) = 1$ for all $-v \in C$).
- $\mathrm{surp}(F) = \min_{\emptyset \ne W \subseteq V} \delta(F[W])$, where $\delta(F[W]) = |\{C \in F : \mathrm{var}(C) \cap W \ne \emptyset\}| - |W|$.
- $F \in \mathcal{SED}$ iff $\mathrm{surp}(F) = \delta(F) = |F| - |V|$ (`L3647`). Notice that by `L2591`, $\mathrm{surp}(F) \le \mu\mathrm{vd}(F) - 1$, so $\mu\mathrm{vd}(F) = k + 1$ is the minimum possible value for any $F$ with $\mathrm{surp}(F) = k$.

---

## 2. Inductive Dyadic Partition Lemma (Hall Triangular Decomposition)

**Lemma 1.** *For every integer $r \ge 2$ and every integer $N$ with $r \le N \le 2^r - 2$, there exist integers $0 \le d_0 \le d_1 \le \dots \le d_{r-1}$ such that:*
1. $\sum_{j=0}^{r-1} 2^{d_j} = N$, *and*
2. $d_j \le j$ *for every $j \in \{0, 1, \dots, r-1\}$ (in particular $d_0 = 0$).*

*Proof.* We first construct an (unsorted) sequence $(a_0, \dots, a_{r-1})$ of non-negative integers with $\sum_{j=0}^{r-1} 2^{a_j} = N$ and $a_j \le j$ for all $0 \le j \le r-1$, by induction on $r \ge 2$:
- **Base cases:** For $r = 2$, $N = 2$ and $(0, 0)$ works ($2^0 + 2^0 = 2$). For $r = 3$, $N \in \{3, 4, 5, 6\}$ is realized by $(0,0,0)$, $(0,0,1)$, $(0,1,1)$, and $(0,0,2)$, respectively.
- **Inductive step ($r \to r + 1$ for $r \ge 3$):** Let $r + 1 \le N \le 2^{r+1} - 2$.
  - *Case 1 ($N \le 2^r - 1$):* Then $r \le N - 1 \le 2^r - 2$. By the induction hypothesis on $N - 1$, there exist $(a_0, \dots, a_{r-1})$ with $a_j \le j$ summing to $N - 1$. Setting $(0, a_0, \dots, a_{r-1})$ gives $r + 1$ exponents summing to $N$, with $0 \le 0$ and $a_j \le j < j + 1$ at index $j + 1$.
  - *Case 2 ($N \ge 2^r + r$):* Then $r \le N - 2^r \le 2^r - 2$. Applying the induction hypothesis to $N - 2^r$ and appending $a_r := r \le r$ yields $r + 1$ exponents summing to $N$.
  - *Case 3 ($2^r \le N \le 2^r + r - 1$):* Set $N' := N - 2^{r-1}$. Because $r \ge 3$, we have $2^{r-1} \ge r$ and $r + 1 \le 2^{r-1}$, whence
    $$r \le 2^{r-1} \le N' \le 2^{r-1} + r - 1 \le 2^r - 2.$$
    Applying the induction hypothesis to $N'$ and appending $a_r := r - 1 \le r$ gives $r + 1$ exponents summing to $N$.

Finally, let $(d_0, \dots, d_{r-1})$ be $(a_0, \dots, a_{r-1})$ sorted in non-decreasing order. For every $t \in \{0, \dots, r-1\}$, each $j \in \{0, \dots, t\}$ satisfies $a_j \le j \le t$, so at least $t + 1$ entries of $(a_0, \dots, a_{r-1})$ are $\le t$; hence the $(t + 1)$-st smallest entry satisfies $d_t \le t$. $\quad \blacksquare$

---

## 3. Main Theorem (Affirmative Settlement of `Question que:surpminv`)

**Theorem 2.** *For every integer $k \in \mathbb{N}$, there exists $F_k \in \mathcal{UHIT} \cap \mathcal{SED}$ such that $\mathrm{surp}(F_k) = \delta(F_k) = k$ and $\mu\mathrm{vd}(F_k) = k + 1$.*

### Construction

- **For $k = 1$:** Take $F_1 := A_1 = \{\{1\}, \{-1\}\}$. Here $n(F_1) = 1$, $c(F_1) = 2$, $\delta(F_1) = \mathrm{surp}(F_1) = 1$, $F_1 \in \mathcal{UHIT} \cap \mathcal{SED}$, and $\mu\mathrm{vd}(F_1) = 2 = k + 1$.

- **For $k \ge 2$:** Set
  $$m := \left\lfloor \frac{k}{2} \right\rfloor + 1 \ge 2.$$
  Let $n \ge 3$ be the least integer such that $N := 2^{n-1} - m \ge n - 1$, and set $r := n - 1 \ge 2$.
  Since $m \ge 2$, we have $r \le N = 2^r - m \le 2^r - 2$. By Lemma 1, fix $0 = d_0 \le d_1 \le \dots \le d_{r-1}$ with $d_j \le j$ and $\sum_{j=0}^{r-1} 2^{d_j} = N$.

  Identify each integer $y \in \{0, 1, \dots, 2^r - 1\}$ with its $r$-bit assignment on $\{2, \dots, n\}$ where bit $b \in \{0, \dots, r-1\}$ gives the value of variable $b + 2$ (let $\beta(y)$ denote the unique full clause over $\{2, \dots, n\}$ falsified by $y$, i.e., $+(b+2)$ if bit $b$ of $y$ is $0$, and $-(b+2)$ if bit $b$ of $y$ is $1$).
  1. **Uncovered complement $F_0$ (not mentioning variable $1$):**
     Process $j = r - 1, r - 2, \dots, 0$ (in non-increasing order of $d_j$), maintaining a cursor initialized at $c_{r} := 2^r$ and setting $c_j := c_{j+1} - 2^{d_j}$. Because $d_{r-1} \ge \dots \ge d_0$ and $c_r = 2^r$, each $c_j$ is a multiple of $2^{d_j}$, so the interval $I_j := [c_j, c_j + 2^{d_j})$ is a dyadic subcube of $\{0, 1\}^r$ fixing variables $\{d_j + 2, \dots, n\}$ (omitting $\{2, \dots, d_j + 1\}$). Let $C_j^{(0)} \in \mathrm{Cl}(\{2, \dots, n\})$ be the clause falsified precisely by $I_j$, and set
     $$F_0 := \big\{ C_0^{(0)}, \dots, C_{r-1}^{(0)} \big\}.$$
     Notice $c_0 = 2^r - \sum_{j=0}^{r-1} 2^{d_j} = 2^r - N = m$, so the intervals $I_0, \dots, I_{r-1}$ partition $\{m, m + 1, \dots, 2^r - 1\}$ into $r = n - 1$ disjoint dyadic subcubes, leaving exactly $S := \{0, 1, \dots, m - 1\}$ uncovered.
  2. **The $x_1 = 1$ branch $F_{-1}$:** Set
     $$F_{-1} := \big\{ \{-1\} \cup \beta(y) : y \in \{0, 1, \dots, m - 1\} \big\} \qquad (|F_{-1}| = m).$$
  3. **The $x_1 = 0$ branch $F_{+1}$:**
     - If $k = 2m - 1$ is **odd**, set
       $$F_{+1} := \big\{ \{1\} \cup \beta(y) : y \in \{0, 1, \dots, m - 1\} \big\} \qquad (|F_{+1}| = m).$$
     - If $k = 2m - 2$ is **even**, note $m \ge 2$, so $0, 1 \in S$ differ solely in bit $0$ (variable $2$). Merge them into the single clause $P := \{1\} \cup (\beta(0) \setminus \{2\})$ of length $n - 1$ (missing only variable $2$), and set
       $$F_{+1} := \{P\} \cup \big\{ \{1\} \cup \beta(y) : y \in \{2, \dots, m - 1\} \big\} \qquad (|F_{+1}| = m - 1).$$
  Finally define
  $$F_k := F_0 \cup F_{-1} \cup F_{+1}.$$

### Proof of All Required Properties

1. **Variables, size, and deficiency ($\delta(F_k) = k$):**
   Every clause in $F_0, F_{-1}, F_{+1}$ is clash-free, and the three parts are disjoint (`F_0` omits variable `1`, `F_{-1}` contains `-1`, `F_{+1}` contains `+1`). Since $m \ge 2$ and $d_0 = 0$, all variables $\{1, \dots, n\}$ occur in $F_k$, so $n(F_k) = n$. Moreover $|F_0| = n - 1$, and $|F_{-1}| + |F_{+1}| = 2m = k + 1$ (for odd $k = 2m-1$) or $(m) + (m-1) = 2m - 1 = k + 1$ (for even $k = 2m-2$). Thus
   $$c(F_k) = (n - 1) + (k + 1) = n + k, \qquad \delta(F_k) = (n + k) - n = k.$$

2. **Membership in $\mathcal{UHIT}$:**
   An assignment $(\alpha_1, y) \in \{0, 1\} \times \{0, \dots, 2^{n-1}-1\}$ is falsified by:
   - a unique clause $C_j^{(0)} \in F_0$ iff $y \in I_j$ (for both $\alpha_1 = 0$ and $\alpha_1 = 1$), since $I_0, \dots, I_{n-2}$ partition $\{m, \dots, 2^{n-1}-1\}$;
   - a unique clause in $F_{-1}$ iff $\alpha_1 = 1$ and $y \in \{0, \dots, m-1\}$;
   - a unique clause in $F_{+1}$ iff $\alpha_1 = 0$ and $y \in \{0, \dots, m-1\}$ (since $\mathrm{fals}(P) = \{0\} \times \{0, 1\}$ when $k$ is even).
   Therefore every assignment falsifies **at least one** clause (so $F_k \in \mathrm{Usat}$) and **at most one** clause (so any two distinct clauses have disjoint falsifying sets, hence clash, i.e., $F_k \in \mathcal{HIT}$). Thus $F_k \in \mathcal{UHIT}$.

3. **Hall matching in $F_0$ and minimum variable-degree ($\mu\mathrm{vd}(F_k) = k + 1$):**
   For each $j \in \{0, \dots, n-2\}$, clause $C_j^{(0)} \in F_0$ contains every variable in $\{d_j + 2, \dots, n\}$. Since $d_j \le j$ by Lemma 1, we have $j + 2 \ge d_j + 2$, so variable $j + 2$ belongs to $C_j^{(0)}$. Thus $v \mapsto C_{v-2}^{(0)}$ is a bijection from $\{2, \dots, n\}$ onto $F_0$ such that every variable $v \in \{2, \dots, n\}$ belongs to $C_{v-2}^{(0)}$. Moreover, $d_0 = 0$ implies that $C_0^{(0)}$ contains **all** of $\{2, \dots, n\}$, in particular variable $2$.
   Checking variable degrees:
   - Variable $1$ appears only in $F_{-1} \cup F_{+1}$, so $\mathrm{vd}_{F_k}(1) = |F_{-1}| + |F_{+1}| = k + 1$.
   - Variable $2$ appears in $C_0^{(0)} \in F_0$ and in at least $k$ clauses of $F_{-1} \cup F_{+1}$ (all $k+1$ when $k$ is odd, and all except $P$ when $k$ is even), so $\mathrm{vd}_{F_k}(2) \ge 1 + k = k + 1$.
   - Every variable $v \in \{3, \dots, n\}$ appears in all $k + 1$ clauses of $F_{-1} \cup F_{+1}$ plus $C_{v-2}^{(0)} \in F_0$, so $\mathrm{vd}_{F_k}(v) \ge k + 2$.
   Hence $\mu\mathrm{vd}(F_k) = k + 1$.

4. **Membership in $\mathcal{SED}$ ($\mathrm{surp}(F_k) = \delta(F_k) = k$):**
   Let $\emptyset \ne W \subseteq \{1, \dots, n\}$ be arbitrary. We verify $\delta(F_k[W]) \ge k$:
   - If $W = \{1\}$, $W$ touches $F_{-1} \cup F_{+1}$ ($k+1$ clauses), so $\delta(F_k[\{1\}]) = (k + 1) - 1 = k$.
   - If $W = \{2\}$, $\delta(F_k[\{2\}]) = \mathrm{vd}_{F_k}(2) - 1 \ge (k + 1) - 1 = k$.
   - If $W = \{1, 2\}$, $W$ touches all $k+1$ clauses of $F_{-1} \cup F_{+1}$ (via $1$) and $C_0^{(0)} \in F_0$ (via $2$), so $\delta(F_k[\{1, 2\}]) \ge (k + 2) - 2 = k$.
   - Otherwise, let $R := W \cap \{2, \dots, n\}$. Since $W \ne \{1\}$, we have $|R| \ge 1$; since $W \notin \{\{2\}, \{1, 2\}\}$, $W$ contains $1$ or some $v \ge 3$, so $W$ touches **all** $k + 1$ clauses of $F_{-1} \cup F_{+1}$. In addition, by the bijection $v \mapsto C_{v-2}^{(0)}$ from $\{2, \dots, n\}$ to $F_0$, the variables in $R$ touch at least $|R|$ distinct clauses of $F_0$. Therefore:
     - If $1 \in W$, $|W| = |R| + 1$ and $\delta(F_k[W]) \ge (k + 1 + |R|) - (|R| + 1) = k$.
     - If $1 \notin W$, $|W| = |R|$ and $\delta(F_k[W]) \ge (k + 1 + |R|) - |R| = k + 1 > k$.
   With equality at $W = \{1, \dots, n\}$ (and at $W = \{1\}$), $\mathrm{surp}(F_k) = k = \delta(F_k)$, so $F_k \in \mathcal{UHIT} \cap \mathcal{SED}$ with $\mu\mathrm{vd}(F_k) = k + 1$. $\quad \blacksquare$
