# Complete Proof of Conjecture 1 in Stankova (2007), *E-JC* 14(1) #R56

- **Target:** Zvezdelina Stankova, *"Shape-Wilf-Ordering on Permutations of Length 3"*, *The Electronic Journal of Combinatorics* **14**(1) (2007), `#R56`, pp. 1–44 (`doi:10.37236/974`, `arXiv:math/0609644v1`), Section 6.3, p. 28, **Conjecture 1**.
- **Outcome:** **PROVED** (for every $n \ge 1$, every proper Young diagram $Y$ of size $n$, and every transversal $T \in S_Y$).
- **Disclaimer:** This proof is an internal mathematical write-up backed by exhaustive exact integer checking for all proper Young diagrams of size $1 \le n \le 6$; it is **not externally peer-reviewed and not formalized in Lean 4**.

---

## 1. Setup and Conventions

Following Definition 2 (p. 2), Definition 5 (p. 3), and Subsection 3.5 (pp. 14–15) of the VoR:

- We coordinatize the $n \times n$ grid $[n] \times [n]$ from the **bottom-left corner**, writing cell $(c, r)$ for column $c$ (left to right, $1 \le c \le n$) and row $r$ (bottom to top, $1 \le r \le n$).
- A **proper Young diagram** $Y = Y(a_1, a_2, \dots, a_n)$ has $n$ rows and $n$ columns, with row lengths $n = a_1 \ge a_2 \ge \cdots \ge a_n \ge 1$ ordered from top to bottom and satisfying $a_t \ge n + 1 - t$ (so $Y$ contains the SW–NE diagonal). Thus $(c, r) \in Y \iff c \le a_{n+1-r}$.
- **NW-closedness:** If $(c, r) \in Y$, $c' \in [n]$ with $c' \le c$, and $r' \in [n]$ with $r' \ge r$, then $n + 1 - r' \le n + 1 - r$, hence $c' \le c \le a_{n+1-r} \le a_{n+1-r'}$, so $(c', r') \in Y$.
- A **transversal** $T \in S_Y$ is a bijection $T : [n] \to [n]$ such that $(i, T(i)) \in Y$ for every $i \in [n]$.
- A triple of indices $1 \le i < j < k \le n$ forms a **$(213)$-pattern landing in $Y$** in $T$ if
  $$T(j) < T(i) < T(k) \quad \text{and} \quad (k, T(j)) \in Y.$$
  (By NW-closedness, $(k, T(j)) \in Y$ is necessary and sufficient for all $9$ cells of $\{i, j, k\} \times \{T(j), T(i), T(k)\}$ to lie in $Y$.)
- A **$(213) \to (123)$ move** $m = (i, j, k)$ on $T$ (written $T \xrightarrow{m} T'$) is defined whenever $(i, j, k)$ is a $(213)$-pattern landing in $Y$ in $T$, and sets $T' := T \circ (i, j)$, i.e., $T'(i) = T(j)$, $T'(j) = T(i)$, and $T'(u) = T(u)$ for all $u \notin \{i, j\}$.
- Let $\to^*$ denote the reflexive-transitive closure of the move relation $\to$ on $S_Y$.
- A transversal $T' \in S_Y$ is a **normal form** (no move applies to $T'$) if and only if no $(213)$-pattern in $T'$ lands in $Y$, i.e., $T' \in S_Y(213)$.
- Define the inversion count $\operatorname{inv}(T) := |\{(u, v) : 1 \le u < v \le n,\, T(u) > T(v)\}|$.

---

## 2. Termination and Newman's Lemma

**Lemma 1 (Validity and Strict Termination).** If $T \in S_Y$ and $T \xrightarrow{(i, j, k)} T'$, then $T' \in S_Y$ and $\operatorname{inv}(T') \le \operatorname{inv}(T) - 1$. Consequently, every sequence of $(213) \to (123)$ moves from any $T \in S_Y$ terminates in some $T' \in S_Y(213)$.

*Proof.* Since $i < j < k$, $T(j) < T(i) < T(k)$, and $(k, T(j)) \in Y$, NW-closedness yields $(i, T(j)) \in Y$ and $(j, T(i)) \in Y$; all other entries $(u, T'(u)) = (u, T(u))$ remain in $Y$. Since $T'$ is a composition of bijections, $T' \in S_Y$.

Write $a = T(i) > b = T(j)$. Comparing pairs in $T$ and $T'$:
- Pairs $\{u, v\}$ disjoint from $\{i, j\}$ are unchanged.
- For $u < i$ (or $v > j$), the relative orders of $T(u)$ (or $T(v)$) with $\{a, b\}$ are identical as an unordered pair, so the number of inversions involving $u$ (or $v$) and $\{i, j\}$ is unchanged.
- The pair $(i, j)$ changes from an inversion ($a > b$) to a non-inversion ($b < a$), reducing $\operatorname{inv}$ by $1$.
- For each $m$ with $i < m < j$: if $T(m) > a$ or $T(m) < b$, exactly one of $(i, m), (m, j)$ is an inversion both before and after the swap; if $b < T(m) < a$, both $(i, m)$ and $(m, j)$ are inversions in $T$ and neither is an inversion in $T'$, reducing $\operatorname{inv}$ by $2$.

Hence $\operatorname{inv}(T') = \operatorname{inv}(T) - 1 - 2|\{m : i < m < j,\, b < T(m) < a\}| \le \operatorname{inv}(T) - 1$. Since $\operatorname{inv}(T) \ge 0$, every move sequence terminates at a normal form in $S_Y(213)$. $\square$

**Lemma 2 (Newman's Lemma, Specialized).** If for every $T \in S_Y$ and every pair of moves $T \to T_1$ and $T \to T_2$ there exists $W \in S_Y$ with $T_1 \to^* W$ and $T_2 \to^* W$, then for every $T \in S_Y$ all terminating move sequences from $T$ end in the same normal form in $S_Y(213)$.

*Proof.* We induct strongly on $\operatorname{inv}(T)$. If $T \in S_Y(213)$, the unique move sequence is empty and ends at $T$. Otherwise, suppose two terminating sequences start with $T \to T_1 \to^* U_1$ and $T \to T_2 \to^* U_2$, with $U_1, U_2 \in S_Y(213)$. By hypothesis, choose $W \in S_Y$ with $T_1 \to^* W$ and $T_2 \to^* W$. By Lemma 1, extend $W$ to some normal form $U \in S_Y(213)$ via $W \to^* U$. By Lemma 1, $\operatorname{inv}(T_1) < \operatorname{inv}(T)$ and $\operatorname{inv}(T_2) < \operatorname{inv}(T)$. Applying the inductive hypothesis to $T_1$ (with paths $T_1 \to^* U_1$ and $T_1 \to^* W \to^* U$) gives $U_1 = U$; applying it to $T_2$ (with paths $T_2 \to^* U_2$ and $T_2 \to^* W \to^* U$) gives $U_2 = U$. Thus $U_1 = U_2$. $\square$

---

## 3. Local Confluence (Main Lemma)

**Lemma 3 (Local Confluence).** Let $T \in S_Y$ and suppose $m_1 = (i_1, j_1, k_1)$ and $m_2 = (i_2, j_2, k_2)$ are valid $(213) \to (123)$ moves on $T$, yielding $T_1 = T \circ (i_1, j_1)$ and $T_2 = T \circ (i_2, j_2)$. Then there exists $W \in S_Y$ with $T_1 \to^* W$ and $T_2 \to^* W$.

*Proof.* If $\{i_1, j_1\} = \{i_2, j_2\}$, then $(i_1, j_1) = (i_2, j_2)$ (since $i_1 < j_1$ and $i_2 < j_2$), so $T_1 = T_2$ and we take $W = T_1$ (`same`).

Henceforth assume $\{i_1, j_1\} \neq \{i_2, j_2\}$. Because $i_1 < j_1$ and $i_2 < j_2$, there are exactly four mutually exclusive cases (up to swapping the labels $1 \leftrightarrow 2$):

1. **Pattern 1 (Disjoint pairs):** $\{i_1, j_1\} \cap \{i_2, j_2\} = \emptyset$.
2. **Pattern 2 (Shared left index):** $i_1 = i_2$ and $j_1 \neq j_2$.
3. **Pattern 3 (Shared right index):** $j_1 = j_2$ and $i_1 \neq i_2$.
4. **Pattern 4 (Chained index):** $j_1 = i_2$ (or $j_2 = i_1$, handled by relabeling $1 \leftrightarrow 2$).

We verify each case directly using only the validity hypotheses:
- $i_1 < j_1 < k_1$, $T(j_1) < T(i_1) < T(k_1)$, $(k_1, T(j_1)) \in Y$;
- $i_2 < j_2 < k_2$, $T(j_2) < T(i_2) < T(k_2)$, $(k_2, T(j_2)) \in Y$;
- NW-closedness of $Y$ and injectivity of $T$.

For readability, in Patterns 2–4 we list the values of a transversal at the three ordered columns in question (all other columns are unaffected by every move listed).

### Case 1: Disjoint pairs ($\{i_1, j_1\} \cap \{i_2, j_2\} = \emptyset$)

Note that $k_2 \in \{i_1, j_1\}$ and $k_1 \in \{i_2, j_2\}$ cannot hold simultaneously: if $k_2 \in \{i_1, j_1\}$, then $i_2 < j_2 < k_2 \le j_1 < k_1$, so $k_1 \notin \{i_2, j_2\}$. By relabeling $1 \leftrightarrow 2$ if needed, assume $k_1 \notin \{i_2, j_2\}$. Then $T_2$ agrees with $T$ on $\{i_1, j_1, k_1\}$, so $m_1 = (i_1, j_1, k_1)$ is always a valid move on $T_2$, giving $T_2 \xrightarrow{m_1} T_{12} := T \circ (i_1, j_1) \circ (i_2, j_2)$.

- **Subcase `P1_none` ($k_2 \notin \{i_1, j_1\}$):** Then $T_1$ agrees with $T$ on $\{i_2, j_2, k_2\}$, so $T_1 \xrightarrow{m_2} T_{12}$. Join at $W = T_{12}$.
- **Subcase `P1_k2=j1` ($k_2 = j_1$):** Then $i_2 < j_2 < j_1$, $T_1(i_2) = T(i_2)$, $T_1(j_2) = T(j_2)$, and $T_1(j_1) = T(i_1) > T(j_1) = T(k_2) > T(i_2) > T(j_2)$, with $(j_1, T(j_2)) = (k_2, T(j_2)) \in Y$. Thus $T_1 \xrightarrow{(i_2, j_2, j_1)} T_{12}$. Join at $W = T_{12}$.
- **Subcase $k_2 = i_1$:** Here $i_2 < j_2 < i_1 < j_1 < k_1$. Write $a_2 = T(i_2)$, $b_2 = T(j_2)$, $a_1 = T(i_1)$, $b_1 = T(j_1)$, $c_1 = T(k_1)$. From $m_2$ we have $b_2 < a_2 < T(k_2) = a_1$ and $(i_1, b_2) \in Y$; from $m_1$ we have $b_1 < a_1 < c_1$ and $(k_1, b_1) \in Y$. Since $b_1$ is distinct from $b_2$ and $a_2$, exactly three subcases arise:
  - **`P1a` ($b_1 > a_2$):** In $T_1$, $(i_2, j_2, i_1)$ has values $(a_2, b_2, b_1)$ with $b_2 < a_2 < b_1$ and $(i_1, b_2) \in Y$. Hence $T_1 \xrightarrow{(i_2, j_2, i_1)} T_{12}$. Join at $W = T_{12}$.
  - **`P1c` ($b_1 < b_2$):** In $T_1$, $(i_2, j_2, j_1)$ has values $(a_2, b_2, a_1)$ with $b_2 < a_2 < a_1$. Since $(k_1, b_1) \in Y$, $j_1 < k_1$, and $b_2 > b_1$, NW-closedness gives $(j_1, b_2) \in Y$. Hence $T_1 \xrightarrow{(i_2, j_2, j_1)} T_{12}$. Join at $W = T_{12}$.
  - **`P1b` ($b_2 < b_1 < a_2$):** Note that $(j_1, b_1) \in Y$ by NW-closedness (from $(k_1, b_1) \in Y$ and $j_1 < k_1$). Listing values at the five ordered columns $(i_2, j_2, i_1, j_1, k_1)$:
    - From $T_1 = (a_2, b_2, b_1, a_1, c_1)$:
      1. Move $(i_2, i_1, j_1)$ is valid ($b_1 < a_2 < a_1$, $(j_1, b_1) \in Y$), giving $(b_1, b_2, a_2, a_1, c_1)$.
      2. Move $(i_2, j_2, i_1)$ is valid ($b_2 < b_1 < a_2$, $(i_1, b_2) \in Y$), giving $W := (b_2, b_1, a_2, a_1, c_1)$.
    - From $T_{12} = (b_2, a_2, b_1, a_1, c_1)$ (reached via $T_2 \xrightarrow{m_1} T_{12}$):
      1. Move $(j_2, i_1, j_1)$ is valid ($b_1 < a_2 < a_1$, $(j_1, b_1) \in Y$), giving $W = (b_2, b_1, a_2, a_1, c_1)$.

    All other columns are unchanged in both branches, so $T_1 \to^* W$ and $T_2 \to^* W$.

### Case 2: Shared left index ($i_1 = i_2 =: i$)

By relabeling $1 \leftrightarrow 2$ if needed, assume $i < j_1 < j_2$. Write $a = T(i)$, $b_1 = T(j_1)$, $b_2 = T(j_2)$, so $b_1 < a$ and $b_2 < a$. Note $k_2 > j_2 > j_1 > i$, so $k_2 \notin \{i, j_1, j_2\}$. Also $k_1 > j_1 > i$, and $k_1 \neq j_2$ because $T(k_1) > a > b_2 = T(j_2)$; thus $k_1 \notin \{i, j_1, j_2\}$. Hence $T_1, T_2$ agree with $T$ at $k_1$ and $k_2$. At columns $(i, j_1, j_2)$ we have $T_1 = (b_1, a, b_2)$ and $T_2 = (b_2, b_1, a)$.

- **Subcase `P2a` ($b_1 < b_2 < a$):**
  - On $T_1$: move $(j_1, j_2, k_2)$ is valid ($j_1 < j_2 < k_2$, $b_2 < a < T(k_2)$, $(k_2, b_2) \in Y$), giving $(b_1, b_2, a)$.
  - On $T_2$: move $(i, j_1, k_1)$ is valid ($i < j_1 < k_1$, $b_1 < b_2 < a < T(k_1)$, $(k_1, b_1) \in Y$), giving $(b_1, b_2, a)$.
  - Join at $W$ with $(b_1, b_2, a)$ at $(i, j_1, j_2)$.
- **Subcase `P2b` ($b_2 < b_1 < a$):**
  - On $T_1$: move $(j_1, j_2, k_2)$ is valid ($b_2 < a < T(k_2)$, $(k_2, b_2) \in Y$), giving $(b_1, b_2, a)$.
  - Then move $(i, j_1, j_2)$ is valid ($i < j_1 < j_2$, $b_2 < b_1 < a$, and $(j_2, b_2) \in Y$ by NW-closedness from $(k_2, b_2) \in Y$ and $j_2 < k_2$), giving $(b_2, b_1, a) = T_2$.
  - Join at $W = T_2$ ($0$ steps from $T_2$).

### Case 3: Shared right index ($j_1 = j_2 =: j$)

By relabeling $1 \leftrightarrow 2$ if needed, assume $i_1 < i_2 < j$. Write $a_1 = T(i_1)$, $a_2 = T(i_2)$, $b = T(j)$, so $b < a_1$ and $b < a_2$. Since $k_1, k_2 > j > i_2 > i_1$, we have $\{k_1, k_2\} \cap \{i_1, i_2, j\} = \emptyset$, so $T_1, T_2$ agree with $T$ at $k_1, k_2$. At columns $(i_1, i_2, j)$ we have $T_1 = (b, a_2, a_1)$ and $T_2 = (a_1, b, a_2)$.

- **Subcase `P3a` ($b < a_1 < a_2$):**
  - On $T_1$: move $(i_2, j, k_2)$ is valid ($i_2 < j < k_2$, $a_1 < a_2 < T(k_2)$, and $(k_2, a_1) \in Y$ by NW-closedness from $(k_2, b) \in Y$ and $a_1 > b$), giving $(b, a_1, a_2)$.
  - On $T_2$: move $(i_1, i_2, j)$ is valid ($i_1 < i_2 < j$, $b < a_1 < a_2$, and $(j, b) \in Y$ by NW-closedness from $(k_1, b) \in Y$ and $j < k_1$), giving $(b, a_1, a_2)$.
  - Join at $W$ with $(b, a_1, a_2)$ at $(i_1, i_2, j)$.
- **Subcase `P3b` ($b < a_2 < a_1$):**
  - On $T_2$: move $(i_1, i_2, k_1)$ is valid ($i_1 < i_2 < k_1$, $b < a_1 < T(k_1)$, $(k_1, b) \in Y$), giving $(b, a_1, a_2)$.
  - Then move $(i_2, j, k_1)$ is valid ($i_2 < j < k_1$, $a_2 < a_1 < T(k_1)$, and $(k_1, a_2) \in Y$ by NW-closedness from $(k_1, b) \in Y$ and $a_2 > b$), giving $(b, a_2, a_1) = T_1$.
  - Join at $W = T_1$ ($0$ steps from $T_1$).

### Case 4: Chained index ($j_1 = i_2$)

Write $x = i_1 < y = j_1 = i_2 < z = j_2$, and $a = T(x)$, $b = T(y)$, $c = T(z)$. From $m_1$ and $m_2$, we have $a > b > c$, $k_1 > y$, $T(k_1) > a$, $(k_1, b) \in Y$, and $k_2 > z$, $T(k_2) > b$, $(k_2, c) \in Y$. Notice $k_2 \notin \{x, y, z\}$ since $k_2 > z > y > x$, and $k_1 \notin \{x, y, z\}$ since $k_1 > y > x$ and $T(k_1) > a > c = T(z)$. Also $T(k_2) \neq a$ since $k_2 \neq x$. At columns $(x, y, z)$ we have $T_1 = (b, a, c)$ and $T_2 = (a, c, b)$.

- **Subcase `P4a` ($T(k_2) > a$):**
  - On $T_1 = (b, a, c)$: move $(y, z, k_2)$ is valid ($y < z < k_2$, $c < a < T(k_2)$, $(k_2, c) \in Y$), giving $(b, c, a)$; then move $(x, y, z)$ is valid ($x < y < z$, $c < b < a$, and $(z, c) \in Y$ by NW-closedness from $(k_2, c) \in Y$ and $z < k_2$), giving $(c, b, a)$.
  - On $T_2 = (a, c, b)$: move $(x, y, k_2)$ is valid ($x < y < k_2$, $c < a < T(k_2)$, $(k_2, c) \in Y$), giving $(c, a, b)$; then move $(y, z, k_2)$ is valid ($y < z < k_2$, $b < a < T(k_2)$, and $(k_2, b) \in Y$ by NW-closedness from $(k_2, c) \in Y$ and $b > c$), giving $(c, b, a)$.
  - Join at $W$ with $(c, b, a)$ at $(x, y, z)$.
- **Subcase `P4b` ($b < T(k_2) < a$):**
  - On $T_1 = (b, a, c)$: move $(x, z, k_2)$ is valid ($x < z < k_2$, $c < b < T(k_2)$, $(k_2, c) \in Y$), giving $U := (c, a, b)$.
  - Since $k_1 > y$ and $k_1 \neq z$, either $y < k_1 < z$ or $k_1 > z$:
    - **`P4b_in` ($y < k_1 < z$):** On $T_2 = (a, c, b)$, move $(x, y, k_1)$ is valid ($x < y < k_1$, $c < a < T(k_1)$, and $(k_1, c) \in Y$ by NW-closedness from $(k_2, c) \in Y$ and $k_1 < z < k_2$), giving $(c, a, b) = U$. Join at $W = U$.
    - **`P4b_out` ($k_1 > z$):** Note $k_1 \neq k_2$ because $T(k_1) > a > T(k_2)$, so $T(k_1)$ and $T(k_2)$ remain unchanged throughout.
      - From $U = (c, a, b)$ (reached from $T_1$): move $(y, z, k_1)$ is valid ($y < z < k_1$, $b < a < T(k_1)$, $(k_1, b) \in Y$), giving $(c, b, a)$.
      - From $T_2 = (a, c, b)$: move $(x, z, k_1)$ is valid ($x < z < k_1$, $b < a < T(k_1)$, $(k_1, b) \in Y$), giving $(b, c, a)$; then move $(x, y, k_2)$ is valid ($x < y < k_2$, $c < b < T(k_2)$, $(k_2, c) \in Y$), giving $(c, b, a)$.
      - Join at $W$ with $(c, b, a)$ at $(x, y, z)$.

Every case is exhausted and yields $W \in S_Y$ with $T_1 \to^* W$ and $T_2 \to^* W$. $\square$

---

## 4. Main Theorem and Corollary

**Theorem 1 (Stankova 2007, Conjecture 1).** For every integer $n \ge 1$, every proper Young diagram $Y$ of size $n$, and every transversal $T \in S_Y$, all sequences of $(213) \to (123)$ moves starting from $T$ terminate in the same transversal $T' \in S_Y(213)$.

*Proof.* Immediate from Lemmas 1, 2, and 3. (For $n \le 2$, $S_Y(213) = S_Y$ and no moves exist.) $\square$

**Corollary (Canonical Surjection $\xi : S_Y(123) \to S_Y(213)$).** Let $\xi : S_Y \to S_Y(213)$ send each $T \in S_Y$ to the unique terminal transversal of $(213) \to (123)$ moves starting from $T$ (well-defined by Theorem 1). Then the restriction $\xi|_{S_Y(123)} : S_Y(123) \to S_Y(213)$ is surjective, and hence $|S_Y(123)| \ge |S_Y(213)|$ for every proper Young diagram $Y$.

*Proof.* Each $(123) \to (213)$ move on a $(123)$-pattern $(i, j, k)$ landing in $Y$ ($i < j < k$, $T(i) < T(j) < T(k)$, $(k, T(i)) \in Y$) swaps columns $i$ and $j$; by NW-closedness from $(k, T(i)) \in Y$, both $(i, T(j))$ and $(j, T(i))$ lie in $Y$, so the move preserves $S_Y$. Being the inverse of a $(213) \to (123)$ move, it strictly increases $\operatorname{inv}$ (Lemma 1), which is bounded above by $\binom{n}{2}$. Hence any sequence of $(123) \to (213)$ moves starting from a given $T' \in S_Y(213)$ terminates at some $T \in S_Y(123)$. Reversing that sequence gives a valid sequence of $(213) \to (123)$ moves from $T$ to $T' \in S_Y(213)$. By Theorem 1, $\xi(T) = T'$. $\square$

*(Remark on non-confluence of $(312) \to (321)$:* By contrast, Stankova's example $Q = (3, 1, 5, 2, 4)$ in $Y(5, 5, 5, 5, 4)$ admits two terminating $(312) \to (321)$ sequences ending at distinct transversals $(3, 1, 5, 4, 2)$ and $(3, 2, 5, 1, 4)$ in $S_Y(312)$: the remaining $(312)$-subsequences — $(3, 1, 2)$ in $(3, 1, 5, 4, 2)$, and $(3, 1, 4)$ and $(5, 1, 4)$ in $(3, 2, 5, 1, 4)$ — all have bottom-right corner $(5, 1) \notin Y(5, 5, 5, 5, 4)$, confirming both lie in $S_Y(312)$. The asymmetry of NW-closedness makes Conjecture 1 genuinely non-trivial.)

*(Non-claims:* Stankova's §9.3 generalized Stanley–Wilf limit questions are not claimed or addressed.)

---

## 5. Exact Finite Verification (`verify.py`)

- **Script:** `targets/stankova-ejc-v14i1r56-213-123-conj1/verify.py` (`480` L, `13,968` B, SHA-256 `cc0e1c24e497978883b3670d0e6f2a34a1f61035eb412d31c3036e380c1f4ab5`).
- **Command:** `/usr/bin/time -p .venv/bin/python -B -W error -u targets/stankova-ejc-v14i1r56-213-123-conj1/verify.py` (exit `0`, `real 0.15`, `user 0.14`, `sys 0.00`).
- **Scope checked (finite exact verification only; general theorem proved analytically in §§2–4):** Exhaustively verifies every proper Young diagram $Y$ for $1 \le n \le 6$ (`1 + 2 + 5 + 14 + 42 + 132 = 196` shapes), every transversal $T \in S_Y$ (`11,464`), every single $(213) \to (123)$ move (`14,519`: preserves $S_Y$, strictly decreases $\operatorname{inv}$, preserves normal form), every critical pair `(m_1, m_2)` (`16,606`, hitting all `13` proof branches via exact constructive `proof_join` sequences), exact surjectivity of $\xi : S_Y(123) \to S_Y(213)$ on all `196` shapes (`4,989` targets), Stankova's Figure 1a example, explicit `P1b` and `P4b_out` witnesses, and the `(312) -> (321)` non-confluence contrast on $Y(5,5,5,5,4)$.
- **Static keyword disclosure:** `float`: 2, `complex`: 2, `Decimal`: 1, `Fraction`: 1, `eval`: 1, `exec`: 1, `__import__`: 1, `round`: 1, `open`: 2 — all appear strictly as string literals in `ast_self_audit`'s denylist or the single `open` call reading `__file__`.
- **Exact stdout:**
```text
AST_SELF_AUDIT=PASS imports=['ast'] binops=['Add', 'Mult'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=3557
EJC_V14I1R56_PUSH_OK shapes=196 trans=11464 moves=14519 crit_pairs=16606 branches=13 xi_shapes=196 xi_surj_total=4989 p312_nfs=2 ALL_CHECKS_PASSED
```
