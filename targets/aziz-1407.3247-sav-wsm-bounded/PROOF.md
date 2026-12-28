# Proof: Bounded-Parameter `WSM` for `SAV` Is Polynomial-Time Solvable

**Theorem.** *For Satisfaction Approval Voting (`SAV`), the `Winning Set Manipulation (WSM)` problem (`arXiv:1407.3247v1`, `av1.tex` L593–604, L756–760) is solvable in polynomial time in all three bounded regimes:*
1. ***Bounded winning set size $k$*** *(with arbitrary candidate count $m = |C|$, honest ballot count $n = |\mathcal{A}|$, and manipulator count $j$): in time*
   $$2^{O(k 2^k)} \cdot \mathrm{poly}\bigl(m, \log(n+1), \log(j+1)\bigr)$$
   *(in fact **`FPT` in $k$**, even if $j$ and honest ballot multiplicities are encoded in binary).*
2. ***Bounded number of agents*** *(either bounded manipulators $j$, or bounded total agents $n + j$ since $j \le n + j$; with arbitrary $m, k$): in time*
   $$O\!\left(k^{2j+1} 2^j \cdot j \cdot \mathrm{poly}(m, \log(n+1)) + \mathrm{input\_size}\right)$$
   *(in **`XP` with respect to $j$**, hence polynomial for every constant $j$).*
3. ***Both $j$ and $k$ bounded*** *(with arbitrary $m, n$): in time $O(2^{jk} \cdot \mathrm{poly}(m, \log(n+1)) + \mathrm{input\_size})$ by direct enumeration (and also as a special case of both (1) and (2)).*

*All three results hold uniformly under optimistic (co-winner), pessimistic (unique-winner), and arbitrary fixed linear-order tie-breaking $\succ$ on $C$ (with lexicographic tie-breaking among equal-score $k$-committees), whether empty ballots are allowed or forbidden, and for both the exact winning-set question ($P = W$, `av1.tex` L603) and the subset variant ($P \subseteq W$, cf. `av1.tex` L818).*

*(Note on prior work: for the distinct coalition-manipulation problems `CBCM`/`SBCM`—where manipulators alter existing ballots to obtain a committee dominating the current winner—`arXiv:2302.11291v2` proves `XP` in the number of manipulators and `FPT` in the total number of candidates $m = |C|$. We do not claim `FPT` in $j$; our fixed-$k$ `FPT` algorithm bounds only $k$, not $m$.)*

---

## 1. Reduction to Non-Empty Target Ballots and Thresholds

Given an instance $(C, \mathcal{A}, k, j, P)$ with $m = |C|$ and $n = |\mathcal{A}|$ (empty honest ballots contributing $0$ to every candidate):
- For each $x \in C$, let $s_0(x) := \sum_{A \in \mathcal{A},\, x \in A} \frac{1}{|A|} \in \mathbb{Q}_{\ge 0}$ be the honest `SAV` score of $x$.
- Under `SAV`, $Sat(W) = \sum_{x \in W} s(x)$ where $s(x)$ is the final `SAV` score after the $j$ manipulators vote.
- Handle trivial boundary cases:
  - Under exact `WSM` ($P = W$): if $|P| \neq k$, return `NO`.
  - Under subset `WSM` ($P \subseteq W$): if $|P| > k$, return `NO`; if $P = \emptyset$ (and $k \le m$), return `YES`.
  - If $k = m$ (and $|P| \le m$), return `YES` (all candidates win regardless of ballots).
- Henceforth assume $1 \le p := |P| \le k < m$ (so $C \setminus P \neq \emptyset$ and $p \ge 1$).

### Tie-Breaking Characterization

For any final score vector $s : C \to \mathbb{Q}_{\ge 0}$, let $R(x) = s(x)$ under optimistic/pessimistic tie-breaking, and let $R(x) = (s(x), \mathrm{pos}(x))$ (ordered lexicographically) under a fixed linear tie-breaking order $\succ$ where $\mathrm{pos}(x) \in \{1, \dots, m\}$ is strictly increasing toward the front of $\succ$.

**Fact 1.** *Let $s : C \to \mathbb{Q}_{\ge 0}$ and let $1 \le p \le k < m$.*
- *(Optimistic / co-winner)* $P$ is contained in some winning $k$-committee (for $p = k$: $P$ is a winning $k$-committee) iff for every $c \in P$, at least $m - k$ candidates $d \in C \setminus P$ satisfy $s(c) \ge s(d)$, i.e., iff $s(c) \ge s(d_{k-p+1})$ where $d_1, \dots, d_{m-p}$ sorts $C \setminus P$ by non-increasing $s$.
- *(Pessimistic / unique-winner)* $P$ is contained in every winning $k$-committee (for $p = k$: $P$ is the unique winning $k$-committee) iff for every $c \in P$, $s(c) > s(d_{k-p+1})$.
- *(Fixed linear order $\succ$)* $P$ is contained in the unique lexicographically first winning $k$-committee under $\succ$ (for $p = k$: $P$ is that committee) iff for every $c \in P$, $(s(c), \mathrm{pos}(c)) > (s(d_{k-p+1}), \mathrm{pos}(d_{k-p+1}))$, where $d_1, \dots, d_{m-p}$ sorts $C \setminus P$ by decreasing $(s(d), \mathrm{pos}(d))$.

*Proof of Fact 1.* For optimistic: $W \supseteq P$ achieves maximum sum $\sum_{x \in W} s(x)$ iff the $k - p$ smallest-to-be-dropped candidates—equivalently, the top $k - p$ candidates of $C \setminus P$, namely $d_1, \dots, d_{k-p}$—together with $P$ beat every replacement of a $c \in P$ by any $d \in \{d_{k-p+1}, \dots, d_{m-p}\}$, i.e., $s(c) \ge s(d_{k-p+1})$ for all $c \in P$. (If some $d_i$ with $i \le k-p$ has $s(d_i) > s(c)$, it is simply included in $W$ alongside $P$.) For pessimistic: every winning $k$-committee contains $P$ iff no $c \in P$ can be tied or beaten by $d_{k-p+1}$ (if $s(c) = s(d_{k-p+1})$, then replacing $c$ by $d_{k-p+1}$ in a winning committee yields a winning committee avoiding $c$; conversely if $s(c) > s(d_{k-p+1})$ for all $c \in P$, any $k$-committee missing $c \in P$ must include some $d_r$ with $r \ge k-p+1$ and swapping $d_r$ for $c$ strictly increases $Sat$). For fixed linear order $\succ$: a $k$-committee $W$ is the unique lexicographically first maximizer of $\sum_{x \in W} s(x)$ iff $(s(x), \mathrm{pos}(x)) > (s(y), \mathrm{pos}(y))$ for all $x \in W, y \notin W$ (in any tie $Sat(W') = Sat(W)$ with $W' \neq W$, every $x \in W \setminus W'$ and $y \in W' \setminus W$ share the same score, so the $\succ$-earliest element of $W \triangle W'$ belongs to $W \setminus W'$ iff $x \succ y$ for all such pairs). Hence $W \supseteq P$ holds iff $(s(c), \mathrm{pos}(c)) > (s(d_{k-p+1}), \mathrm{pos}(d_{k-p+1}))$ for all $c \in P$. $\square$

### Normalization Lemma

Let $d^* := d_{k-p+1} \in C \setminus P$ be the $(k-p+1)$-th candidate of $C \setminus P$ when sorted by non-increasing $s_0(d)$ (or by decreasing $(s_0(d), \mathrm{pos}(d))$ under $\succ$). For each $c \in P$, set
$$\delta_c := s_0(d^*) - s_0(c) \in \mathbb{Q},$$
and let $\triangleright_c$ be:
- `>=` under optimistic tie-breaking,
- `>` under pessimistic/unique-winner tie-breaking,
- `>=` if $c \succ d^*$ and `>` if $d^* \succ c$ under fixed linear order $\succ$.

**Lemma 1.** *Assume $1 \le p = |P| \le k < m$. The `WSM` instance $(C, \mathcal{A}, k, j, P)$ is a `YES`-instance (under the chosen tie-breaking rule, and whether empty ballots are allowed or forbidden) if and only if there exist $j$ **non-empty** ballots $B_1, \dots, B_j \subseteq P$ such that for every $c \in P$,*
$$\sum_{r=1}^j \frac{\mathbf{1}[c \in B_r]}{|B_r|} \;\triangleright_c\; \delta_c. \tag{1}$$

*Proof.* ($\Leftarrow$) Submit $B_1, \dots, B_j$. Every $d \in C \setminus P$ receives $0$ from the manipulators, so $s(d) = s_0(d)$ and $d^*$ remains the $(k-p+1)$-th candidate of $C \setminus P$. Every $c \in P$ receives $s(c) = s_0(c) + \sum_{r=1}^j \mathbf{1}[c \in B_r]/|B_r|$, so (1) gives $s(c) \triangleright_c s_0(d^*)$ for all $c \in P$. By Fact 1, the winning condition holds.

($\Rightarrow$) Suppose ballots $B'_1, \dots, B'_j \subseteq C$ achieve the winning condition with final scores $s'$. Since $p \ge 1$, fix an arbitrary $c_1 \in P$ and define for each $r \in [j]$:
$$B_r := \begin{cases} B'_r \cap P & \text{if } B'_r \cap P \neq \emptyset, \\ \{c_1\} & \text{if } B'_r \cap P = \emptyset. \end{cases}$$
Then each $B_r$ is a non-empty subset of $P$. Let $s$ be the final scores under $(B_1, \dots, B_j)$. For every $c \in P$ and $r \in [j]$: if $c \in B'_r$, then $|B_r| = |B'_r \cap P| \le |B'_r|$, so $1/|B_r| \ge 1/|B'_r|$; if $c \notin B'_r$, then voter $r$ contributes $\ge 0$ under $B_r$ versus $0$ under $B'_r$. Hence $s(c) \ge s'(c)$ for all $c \in P$. For every $d \in C \setminus P$, $s(d) = s_0(d) \le s'(d)$. By Fact 1 applied to $s'$, at most $k - p$ candidates $d \in C \setminus P$ fail the condition relative to some $c \in P$ under $s'$ (i.e., fail $s'(c) \ge s'(d)$, fail $s'(c) > s'(d)$, or fail $(s'(c), \mathrm{pos}(c)) > (s'(d), \mathrm{pos}(d))$). Because $s(c) \ge s'(c)$ and $s_0(d) \le s'(d)$, every candidate $d \in C \setminus P$ that passed relative to all $c \in P$ under $s'$ still passes relative to all $c \in P$ under $(s, s_0)$: indeed, $s(c) \ge s'(c) > s'(d) \ge s_0(d)$ strictly, and if $s(c) = s_0(d)$ then $s(c) = s'(c) = s'(d) = s_0(d)$, which is permitted precisely when $\ge$ holds (optimistic, or $c \succ d$ under $\succ$). Thus at most $k - p$ candidates of $C \setminus P$ fail relative to some $c \in P$ under $s_0$. Since $d_1, \dots, d_{k-p}$ precede $d^* = d_{k-p+1}$ in the descending sort of $C \setminus P$, if $d^*$ failed relative to some $c \in P$, then all $k - p + 1$ candidates $d_1, \dots, d_{k-p+1}$ would fail relative to $c$, a contradiction. Therefore $s(c) \triangleright_c s_0(d^*)$ for all $c \in P$, which is (1). $\square$

*(Remark: if $j = 0$, condition (1) simply checks $0 \triangleright_c \delta_c$ for all $c \in P$ in polynomial time.)*

---

## 2. Exact Rational Bit-Length Bound

Let $M_{\mathrm{hon}} := \mathrm{lcm}(1, 2, \dots, m)$. Since every honest ballot has size in $\{1, \dots, m\}$ (ignoring empty ballots), each $s_0(x)$ is an integer multiple of $1 / M_{\mathrm{hon}}$. Since $M_{\mathrm{hon}} \le m! \le m^m$, we have $\log_2(M_{\mathrm{hon}}) \le m \log_2 m = O(m \log m)$ bits. Hence:
- Every $s_0(x)$ is computed in exact integer arithmetic over denominator $M_{\mathrm{hon}}$ in time $\mathrm{poly}(m, \log(n+1))$ per distinct ballot (or $\mathrm{poly}(n, m)$ if ballots are listed individually).
- Each reduced difference $\delta_c = p_c / q_c$ ($\gcd(|p_c|, q_c) = 1$, $q_c > 0$) satisfies $q_c \mid M_{\mathrm{hon}}$ and $|p_c| \le n \cdot q_c$, so both $|p_c|$ and $q_c$ have bit-length $O(m \log m + \log(n+1))$.

---

## 3. Proof of (1): Bounded Winning Set Size $k$ (`FPT` in $k$)

Assume $1 \le p = |P| \le k < m$ and $j \ge 1$. For each non-empty subset $B \subseteq P$, introduce an integer variable $x_B \in \mathbb{Z}_{\ge 0}$ representing the number of manipulators who submit ballot $B$. There are
$$d := 2^p - 1 \le 2^k - 1$$
variables. By Lemma 1, the instance is `YES` if and only if there exists $x = (x_B)_{\emptyset \neq B \subseteq P} \in \mathbb{Z}^d$ satisfying:
1. $x_B \ge 0$ for all $\emptyset \neq B \subseteq P$;
2. $\sum_{\emptyset \neq B \subseteq P} x_B = j$ (written as two linear inequalities $\le j$ and $\ge j$);
3. For each $c \in P$, letting $L_c := \mathrm{lcm}(1, 2, \dots, p) \cdot q_c \in \mathbb{Z}_{>0}$,
   $$\sum_{\substack{\emptyset \neq B \subseteq P \\ c \in B}} \frac{L_c}{|B|} \, x_B \;\ge\; b_c,$$
   where
   $$b_c := \begin{cases} \mathrm{lcm}(1, 2, \dots, p) \cdot p_c & \text{if } \triangleright_c \text{ is } \ge, \\ \mathrm{lcm}(1, 2, \dots, p) \cdot p_c + 1 & \text{if } \triangleright_c \text{ is } >. \end{cases}$$

**Correctness of denominator clearing and strict shift:** For every non-empty $B \subseteq P$, $|B| \in \{1, \dots, p\}$ divides $\mathrm{lcm}(1, \dots, p)$ and hence divides $L_c$, so $L_c / |B| \in \mathbb{Z}_{>0}$. Dividing the $c$-th inequality by $L_c > 0$ yields $\sum_{B \ni c} x_B / |B| \ge p_c / q_c = \delta_c$ when $\triangleright_c$ is $\ge$. When $\triangleright_c$ is $>$, both $\sum_{B \ni c} (L_c / |B|) x_B$ and $\mathrm{lcm}(1, \dots, p) \cdot p_c$ are integers, so strict inequality is exactly equivalent to exceeding the RHS by at least $1$. Finally, mapping $x$ to a multiset of $j$ non-empty ballots containing $x_B$ copies of each $B \subseteq P$ gives an exact bijection with solutions to (1).

**Bit-length and runtime:** The ILP has $d = 2^p - 1 \le 2^k - 1$ integer variables and $d + 2 + p \le 2^k + k + 1$ linear inequalities. Since $L_c \le p! \cdot m! \le k! \cdot m!$ and $|p_c| \le n \cdot q_c$, every coefficient and right-hand side is an integer of bit-length
$$O\bigl(k \log k + m \log m + \log(n+1) + \log(j+1)\bigr) = O\bigl(m \log m + \log(n+1) + \log(j+1)\bigr)$$
(since $k < m$). Let $\mathcal{L}$ be the total binary encoding length of this ILP; then $\mathcal{L} = 2^{O(k)} \cdot \mathrm{poly}(m, \log(n+1), \log(j+1))$.

By Lenstra's theorem (H. W. Lenstra Jr., *Math. Oper. Res.* 8(4):538–548, 1983, `doi:10.1287/moor.8.4.538`) and Kannan's improvement (R. Kannan, *Math. Oper. Res.* 12(3):415–440, 1987, `doi:10.1287/moor.12.3.415`), integer linear programming feasibility with $d$ variables and input encoding length $\mathcal{L}$ is solvable in time $d^{O(d)} \cdot \mathrm{poly}(\mathcal{L})$. Substituting $d \le 2^k - 1$ gives total time
$$(2^k)^{O(2^k)} \cdot \mathrm{poly}\bigl(m, \log(n+1), \log(j+1)\bigr) = 2^{O(k 2^k)} \cdot \mathrm{poly}\bigl(m, \log(n+1), \log(j+1)\bigr),$$
which is polynomial time for every fixed $k$ (and `FPT` in $k$). (Even when the honest ballots are given explicitly rather than with binary multiplicities, computing $s_0$ takes $\mathrm{poly}(\text{input\_size})$ time.)

---

## 4. Proof of (2): Bounded Number of Agents (`XP` in $j$)

Assume $1 \le p = |P| \le k < m$ and $j \ge 1$. (If the total number of agents $n + j$ is bounded by a constant $B$, then automatically $j \le B$, so the algorithm below applies verbatim.)

By symmetry of the $j$ manipulators, any tuple of non-empty ballots $B_1, \dots, B_j \subseteq P$ can be reordered so that their sizes $m_r := |B_r|$ satisfy
$$1 \le m_1 \le m_2 \le \dots \le m_j \le p.$$
The number of such non-decreasing $j$-tuples is $\binom{p + j - 1}{j} \le p^j \le k^j$ (polynomial for every fixed $j$).

Fix a tuple $(m_1, \dots, m_j)$. Order $P = \{c_1, \dots, c_p\}$. For each $i \in \{1, \dots, p\}$ and each subset $S \subseteq \{1, \dots, j\}$, define the Boolean predicate
$$\mathrm{ok}(i, S) \iff \sum_{r \in S} \frac{1}{m_r} \;\triangleright_{c_i}\; \delta_{c_i}.$$
(With the empty sum equal to $0$.) Each $\mathrm{ok}(i, S)$ is decided exactly in integer arithmetic by multiplying both sides by $\mathrm{lcm}(\{m_r : r \in S\}) \cdot q_{c_i}$ (with $\mathrm{lcm}(\emptyset) = 1$), using integers of bit-length $O(m \log m + \log(n+1) + j \log k)$. Precomputing all $p \cdot 2^j$ Booleans takes time $O(p \cdot 2^j \cdot \mathrm{poly}(m, \log(n+1), j))$.

Now fill a Boolean dynamic-programming table $\mathrm{DP}[i, u_1, \dots, u_j]$ for $0 \le i \le p$ and $0 \le u_r \le m_r$ ($1 \le r \le j$), representing whether there exist subsets $S_1, \dots, S_i \subseteq [j]$ such that:
1. $\mathrm{ok}(\ell, S_\ell)$ holds for every $1 \le \ell \le i$, and
2. $\sum_{\ell=1}^i \mathbf{1}[r \in S_\ell] = u_r$ for every $1 \le r \le j$.

- **Base case:** $\mathrm{DP}[0, (0, \dots, 0)] = \mathrm{True}$, and $\mathrm{DP}[0, u] = \mathrm{False}$ for all $u \neq (0, \dots, 0)$.
- **Recurrence ($1 \le i \le p$):** $\mathrm{DP}[i, u] = \mathrm{True}$ iff there exists $S \subseteq [j]$ with $\mathrm{ok}(i, S) = \mathrm{True}$, $u_r \ge \mathbf{1}[r \in S]$ for all $r \in [j]$, and $\mathrm{DP}[i - 1, u - \mathbf{1}_S] = \mathrm{True}$.
- **Acceptance:** The tuple $(m_1, \dots, m_j)$ succeeds iff $\mathrm{DP}[p, (m_1, \dots, m_j)] = \mathrm{True}$.

The algorithm returns `YES` iff at least one non-decreasing tuple $(m_1, \dots, m_j)$ succeeds.

**Correctness:**
- If (1) has a solution $(B_1, \dots, B_j)$ with $|B_r| = m_r$ ($1 \le m_1 \le \dots \le m_j \le p$), let $S_i := \{r \in [j] : c_i \in B_r\}$ for $i = 1, \dots, p$. Then $\mathrm{ok}(i, S_i)$ holds by (1), and $\sum_{i=1}^p \mathbf{1}[r \in S_i] = |B_r| = m_r$ for all $r \in [j]$. By induction on $i$, $\mathrm{DP}[i, \sum_{\ell=1}^i \mathbf{1}_{S_\ell}] = \mathrm{True}$, so $\mathrm{DP}[p, (m_1, \dots, m_j)] = \mathrm{True}$.
- Conversely, if $\mathrm{DP}[p, (m_1, \dots, m_j)] = \mathrm{True}$, backtracking recovers $S_1, \dots, S_p \subseteq [j]$ with $\mathrm{ok}(i, S_i)$ for all $i$ and $\sum_{i=1}^p \mathbf{1}[r \in S_i] = m_r$ for all $r$. Setting $B_r := \{c_i : r \in S_i\} \subseteq P$ yields $|B_r| = m_r \ge 1$ (non-empty!) and manipulator score $\sum_{r \in S_i} 1/m_r \triangleright_{c_i} \delta_{c_i}$ for every $c_i \in P$, satisfying (1).

**Runtime:** For each of the $\binom{p+j-1}{j} \le k^j$ tuples, there are $(p+1) \prod_{r=1}^j (m_r + 1) \le (k+1)^{j+1}$ DP entries, each checking at most $2^j$ subsets $S \subseteq [j]$ in $O(j)$ time. Total runtime is
$$O\!\left(\mathrm{poly}(m, \log(n+1)) \cdot k^j \cdot (k+1)^{j+1} \cdot j \cdot 2^j + \mathrm{input\_size}\right) = O\!\left(k^{2j+1} 2^j \cdot j \cdot \mathrm{poly}(m, \log(n+1)) + \mathrm{input\_size}\right),$$
which is strictly polynomial for every fixed $j$ (even when $m, k, n$ are all unbounded).

---

## 5. Proof of (3): Both $j$ and $k$ Bounded

Immediately follows from either (1) or (2); moreover, by Lemma 1, directly enumerating all $(2^p - 1)^j \le 2^{jk}$ tuples $(B_1, \dots, B_j)$ of non-empty subsets of $P$ and checking (1) in exact integer arithmetic solves the problem in time $O(2^{jk} \cdot \mathrm{poly}(m, \log(n+1)) + \mathrm{input\_size})$ without invoking Lenstra's theorem. $\square$

---

## Verification Summary (`verify.py`)

Exact zero-float pure-integer stdlib Python verifier (`.venv/bin/python -B -W error -u targets/aziz-1407.3247-sav-wsm-bounded/verify.py`):
- **Suite 1 (Lemma 1 + DP + ILP vs Brute Force over all $2^m$ subsets):** Tests diverse instances (including `av1.tex` L649–653, `2302.11291` Example 1, `|P| < k` subset variant, `j in {0,1,2,3,4}`, `opt`/`uniq`/`lex` with both `c > d*` and `d* > c`, empty ballots allowed and forbidden), verifying full agreement across brute force on $2^C$, brute force on nonempty $2^P$, exact DP, and exact integer ILP feasibility + witness check against `is_winning_exact`.
- **Suite 2 (Scale & Exact Integer ILP Bit-Length):** Tests `k = 4, m = 20, j = 10` (verifying integer ILP `A, b`, `d = 15`, exact bit-length bound `max_bits=25<=71`, and non-identical witness ballots) plus `j = 3, k = 6, m = 20` YES (requiring 3 distinct ballot sizes `(2, 3, 4)`) and `j = 3, k = 5` (`m = 8`) `opt=YES/uniq=NO`.
- **Suite 3 (Tie-breaking Fact 1 Equivalence):** Exhaustively verifies `lex` tie-breaking equivalence between lexicographic ordering of equal-score $k$-committees and pairwise `(s(c), pos(c)) > (s(d), pos(d))`.
- **Suite 4 (AST Audit):** Confirms `AST_BAD: []` (zero float/division/power/math/fractions imports).
