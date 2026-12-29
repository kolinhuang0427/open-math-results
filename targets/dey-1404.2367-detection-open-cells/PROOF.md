# NP-Completeness of CPM and CPMW for Positional Scoring Rules (arXiv:1404.2367v2, Table 1)

- **Source:** Palash Dey, Neeldhara Misra, and Y. Narahari, *Detecting Possible Manipulators in Elections*, `arXiv:1404.2367v2` (submitted `2014-04-09`, updated `2015-02-15`; *AAMAS 2015*, pp. 1441–1450; also Ch. 3 of `arXiv:1703.08041`), Table 1 (`Scoring Rules` row, both `?` entries: `CPM` and `CPMW` for coalition size $c > 1$). Age: **12.7 yr** (`arXiv:1404.2367v1`) / **11.6 yr** (*AAMAS 2015*).
- **Explicit scope statement (`CHARTER.md` L15):**
  - **Settled completely and unconditionally here (2 of the 3 `?` cells in Table 1):** For the `Scoring Rules` row, **both `CPM` and `CPMW` are $\mathrm{NP}$-complete** — even for a coalition of size $c = 2$, even for a **single fixed, normalized, strict positional scoring rule family** $\vec{\alpha}(m) = (4m - 3, 4m - 8, 4m - 12, \dots, 8, 2, 0)$ ($m \ge 5$) with polynomially bounded integer weights $\alpha_j \le 4m$, and with **strict unique winners** in both the reported and witnessing profiles (hence independent of the tie-breaking rule, holding identically for lexicographic tie-breaking, unique-winner, and co-winner semantics). This complements `1404.2367v2` Theorem `CPMWScr` (which places `CPM` and `CPMW` in $\mathrm{P}$ whenever $\alpha_1 - \alpha_2 \le \alpha_i - \alpha_{i+1}$ for all $i$).
  - **Not settled here:** The third `?` cell in Table 1 (`Maximin CPM`, for $c > 1$) remains open (see `notes/maximin-cpm-wip.md` for our `2-VDP` $\to$ `SKT(k=2)` reduction and the exact remaining obstruction under fixed tie-breaking).

---

## 1. Definitions and Source Problem

Recall from `1404.2367v2` §2–3:
- A **positional scoring rule** on $m$ candidates $\mathcal{C}$ is given by a vector $\vec{\alpha} = (\alpha_1, \dots, \alpha_m) \in \mathbb{R}^m$ with $\alpha_1 \ge \alpha_2 \ge \dots \ge \alpha_m$ and $\alpha_1 > \alpha_m$; it is **strict** if $\alpha_1 > \alpha_2 > \dots > \alpha_m$. Each vote $\succ_i \in \mathcal{L}(\mathcal{C})$ awards $\alpha_p$ points to the candidate at position $p$ ($1$-indexed), and a candidate's total score is the sum over all votes.
- **($r$-CPMW):** Given a profile $(\succ_i)_{i \in \mathcal{V}}$ with winner $x = r(\succ)$, a suspect coalition $M \subset \mathcal{V}$ ($|M| = c$), and a candidate $y \in \mathcal{C} \setminus \{x\}$, decide whether there exists $(\succ'_j)_{j \in M} \in \mathcal{L}(\mathcal{C})^c$ such that $x \succ'_j y$ for all $j \in M$ and $r((\succ_i)_{i \in \mathcal{V} \setminus M}, (\succ'_j)_{j \in M}) = y$.
- **($r$-CPM):** Given $(\succ_i)_{i \in \mathcal{V}}$ with winner $x = r(\succ)$ and $M \subset \mathcal{V}$, decide whether there exists *some* $y \in \mathcal{C} \setminus \{x\}$ such that $(\mathcal{C}, (\succ_i)_{i \in \mathcal{V}}, M, y)$ is a YES-instance of $r$-CPMW.

We reduce from the strongly $\mathrm{NP}$-complete problem **Permutation Sums** (Yu, Hoogeveen, and Lenstra, *J. Scheduling* **7**(5):333–348, 2004; also used in Betzler, Niedermeier, and Woeginger, *IJCAI 2011*, and Davies et al., *AAAI 2011*):
- **Input:** An integer $r \ge 1$ and positive integers $a_1, \dots, a_r$ satisfying $\sum_{i=1}^r a_i = r(r+1)$ (and w.l.o.g. $2 \le a_i \le 2r$ for all $i$, since otherwise the instance is trivially NO).
- **Question:** Do there exist two permutations $\pi_1, \pi_2 \in S_r$ (bijections $\{1, \dots, r\} \to \{1, \dots, r\}$) such that $\pi_1(i) + \pi_2(i) = a_i$ for every $i \in \{1, \dots, r\}$?

---

## 2. The Scoring Rule Family and Main Theorem

For every $m \ge 5$, define the positional scoring rule $\vec{\alpha}(m) = (\alpha_1, \dots, \alpha_m) \in \mathbb{Z}_{\ge 0}^m$ by
$$\alpha_1 = 4m - 3, \qquad \alpha_j = 4(m - j) \;\;\text{for } 2 \le j \le m - 2, \qquad \alpha_{m-1} = 2, \qquad \alpha_m = 0.$$
Writing $r = m - 3 \ge 2$, this vector is
$$\vec{\alpha}(r+3) = \bigl(\underbrace{4r + 9}_{1},\; \underbrace{4r + 4}_{2},\; \underbrace{4r}_{3},\; \dots,\; \underbrace{8}_{r+1},\; \underbrace{2}_{r+2},\; \underbrace{0}_{r+3}\bigr).$$
Observe the exact properties of $\vec{\alpha}(m)$ for all $m \ge 5$:
1. **Strict and normalized:** $\alpha_1 > \alpha_2 > \dots > \alpha_m = 0$, with $\alpha_1 = 4m - 3 = O(m)$.
2. **Consecutive gaps:**
   $$\alpha_j - \alpha_{j+1} = \begin{cases} 5 & \text{if } j = 1, \\ 4 & \text{if } 2 \le j \le m - 3, \\ 6 & \text{if } j = m - 2, \\ 2 & \text{if } j = m - 1. \end{cases}$$
   In particular, $\alpha_1 - \alpha_2 = 5 > 2 = \alpha_{m-1} - \alpha_m$ (so `1404.2367v2` Theorem `CPMWScr` does not apply), every pair of positions $p < q$ satisfies $\alpha_p - \alpha_q \ge 2$, and $\alpha_p - \alpha_q = 2$ holds **if and only if** $(p, q) = (m - 1, m) = (r + 2, r + 3)$.
3. **Total score per vote:** $T := \sum_{j=1}^m \alpha_j = (4r + 9) + \sum_{s=2}^{r+1} 4s + 2 = 2r^2 + 10r + 11$.

**Theorem 1.** *For the fixed strict positional scoring rule family $\vec{\alpha}(m)$ defined above, both $\vec{\alpha}$-$\mathrm{CPMW}$ and $\vec{\alpha}$-$\mathrm{CPM}$ are $\mathrm{NP}$-complete, even for coalition size $c = 2$ and regardless of the tie-breaking rule (all winners in both reported and witnessing profiles are strict unique winners).*

*(Corollary: If the scoring vector $\vec{\alpha}$ is given as part of the input, both $\mathrm{CPMW}$ and $\mathrm{CPM}$ for positional scoring rules are $\mathrm{NP}$-complete even for $c = 2$ and unary-encoded strictly decreasing integer weights.)*

---

## 3. Proof of Theorem 1

**Membership in $\mathrm{NP}$.** Given an instance of $\vec{\alpha}$-$\mathrm{CPMW}$ (or $\vec{\alpha}$-$\mathrm{CPM}$), nondeterministically guess the candidate $y \in \mathcal{C} \setminus \{x\}$ (for $\mathrm{CPM}$; fixed for $\mathrm{CPMW}$) and the $c$ linear orders $(\succ'_j)_{j \in M} \in \mathcal{L}(\mathcal{C})^c$, and verify in polynomial time that $x \succ'_j y$ for all $j \in M$ and that $y$ wins the election $((\succ_i)_{i \in \mathcal{V} \setminus M}, (\succ'_j)_{j \in M})$ under $\vec{\alpha}$.

**Polynomial-time reduction from Permutation Sums.**
Let $(a_1, \dots, a_r)$ be an instance of Permutation Sums with $\sum_{i=1}^r a_i = r(r+1)$ and $2 \le a_i \le 2r$ for all $i$. If $r = 1$, decide directly in $O(1)$ time (YES iff $a_1 = 2$); assume now $r \ge 2$ and set $m = r + 3 \ge 5$, with scoring vector $\vec{\alpha} = \vec{\alpha}(m)$.

*Candidates and coalition.* Define the $m$-element candidate set
$$\mathcal{C} := \{x, y, d, c_1, \dots, c_r\},$$
and a suspect coalition $M = \{m_1, m_2\}$ of size $c = 2$. (For $\mathrm{CPMW}$, designate target actual winner $y$.)

*Target non-manipulator score offsets.* Define integers $t_v$ for $v \in \mathcal{C}$ by:
$$t_x := 8r + 4, \qquad t_y := 8r + 9, \qquad t_{c_i} := 8r - 4a_i \;\;(1 \le i \le r), \qquad t_d := -\!\left(t_x + t_y + \sum_{i=1}^r t_{c_i}\right).$$
Since $a_i \le 2r$, we have $t_{c_i} \ge 0$ for all $i$; since $a_i \ge 2$, we have $t_{c_i} \le 8r - 8 < t_x < t_y$. Moreover, using $\sum_{i=1}^r a_i = r(r+1)$,
$$N_g := t_x + t_y + \sum_{i=1}^r t_{c_i} = (8r + 4) + (8r + 9) + 8r^2 - 4r(r+1) = 4r^2 + 12r + 13 > 0,$$
so $t_d = -N_g = -(4r^2 + 12r + 13) < 0$ and $\sum_{v \in \mathcal{C}} t_v = 0$.

*Explicit $O(r^3)$-vote construction of $\mathcal{V} \setminus M$.* For any ordered pair of distinct candidates $(u, v)$, fix an arbitrary ordering $w_1, \dots, w_{m-2}$ of $\mathcal{C} \setminus \{u, v\}$ and define two vote multisets of size $m$ each:
- $A(u, v)$: the vote $(w_1, \dots, w_{m-2}, u, v)$ together with the $m - 1$ non-identity cyclic shifts of $(w_1, \dots, w_{m-2}, v, u)$. Since a ranking and its $m - 1$ non-identity cyclic shifts award every candidate exactly $T = \sum_{j=1}^m \alpha_j$ points, $A(u, v)$ awards $T + (\alpha_{m-1} - \alpha_m) = T + 2$ points to $u$, $T - 2$ points to $v$, and $T$ points to every $w_s$.
- $B(u, v)$: the vote $(u, v, w_1, \dots, w_{m-2})$ together with the $m - 1$ non-identity cyclic shifts of $(v, u, w_1, \dots, w_{m-2})$. By the same cancellation, $B(u, v)$ awards $T + (\alpha_1 - \alpha_2) = T + 5$ points to $u$, $T - 5$ points to $v$, and $T$ points to every $w_s$.

Define the $3m$-vote gadget $G(u, v) := B(u, v) \uplus A(v, u) \uplus A(v, u)$. Its exact point contribution is:
- $u$: $3T + 5 + 2(-2) = 3T + 1$;
- $v$: $3T - 5 + 2(+2) = 3T - 1$;
- every $w \in \mathcal{C} \setminus \{u, v\}$: $3T$.

Let $\mathcal{V} \setminus M$ consist of $t_u$ copies of $G(u, d)$ for every $u \in \mathcal{C} \setminus \{d\}$. Then $|\mathcal{V} \setminus M| = 3m N_g = 3(r+3)(4r^2 + 12r + 13) = O(r^3)$ (strictly polynomial in $r$ and computable in $O(r^4)$ time), and setting $S_0 := 3 N_g T$, the exact score received by every candidate $v \in \mathcal{C}$ from $\mathcal{V} \setminus M$ is
$$s_0(v) = S_0 + t_v.$$
(Indeed, for $u \neq d$, $u$ receives $3T \cdot N_g + t_u$; and $d$ receives $3T \cdot N_g - \sum_{u \neq d} t_u = S_0 + t_d$.)

*Reported votes of $M$.* Both voters $m_1, m_2 \in M$ report the linear order $x \succ y \succ c_1 \succ \dots \succ c_r \succ d$. Then the reported total scores are:
- $s_{\mathrm{rep}}(x) = S_0 + (8r + 4) + 2(4r + 9) = S_0 + 16r + 22$;
- $s_{\mathrm{rep}}(y) = S_0 + (8r + 9) + 2(4r + 4) = S_0 + 16r + 17 < s_{\mathrm{rep}}(x)$;
- $s_{\mathrm{rep}}(c_i) \le S_0 + (8r - 8) + 2(4r) = S_0 + 16r - 8 < s_{\mathrm{rep}}(x)$ for all $1 \le i \le r$;
- $s_{\mathrm{rep}}(d) = S_0 - (4r^2 + 12r + 13) + 0 < s_{\mathrm{rep}}(x)$.

Hence **$x$ is the strict unique current winner**, independent of tie-breaking.

---

**Claim (No candidate other than $y$ can win in $\vec{\alpha}$-$\mathrm{CPM}$).**
Let $u \in \mathcal{C} \setminus \{x, y\} = \{c_1, \dots, c_r, d\}$, and let $(\succ'_1, \succ'_2) \in \mathcal{L}(\mathcal{C})^2$ satisfy $x \succ'_1 u$ and $x \succ'_2 u$. Because $\alpha_p - \alpha_q \ge 2$ for every $1 \le p < q \le m$, each vote gives $u$ at least $2$ fewer points than $x$. Therefore, writing $s(v)$ for the total score in $((\succ_i)_{i \in \mathcal{V} \setminus M}, \succ'_1, \succ'_2)$,
$$s(u) - s(x) \le (t_u - t_x) - 4.$$
- If $u = c_i$: $t_{c_i} - t_x - 4 = (8r - 4a_i) - (8r + 4) - 4 = -4a_i - 8 \le -16 < 0$.
- If $u = d$: $t_d - t_x - 4 = -(4r^2 + 12r + 13) - (8r + 4) - 4 < 0$.

Thus $s(u) < s(x)$, so $u$ cannot win under any tie-breaking rule (even co-winner). Consequently, our instance is a YES-instance of $\vec{\alpha}$-$\mathrm{CPM}$ **if and only if** it is a YES-instance of $\vec{\alpha}$-$\mathrm{CPMW}$ with target winner $y$.

---

**Equivalence with Permutation Sums.**
Let $s_j(v)$ denote the score awarded to $v$ by vote $\succ'_j$ ($j \in \{1, 2\}$), so $s(v) = S_0 + t_v + s_1(v) + s_2(v)$.

*($\Rightarrow$) Correctness of the forward direction.* Suppose there exist $\pi_1, \pi_2 \in S_r$ such that $\pi_1(i) + \pi_2(i) = a_i$ for all $1 \le i \le r$. For each $j \in \{1, 2\}$, define $\succ'_j$ by placing:
- $d$ at position $1$ (score $\alpha_1 = 4r + 9$);
- each $c_i$ ($1 \le i \le r$) at position $r + 2 - \pi_j(i) \in \{2, \dots, r + 1\}$ (score $\alpha_{r + 2 - \pi_j(i)} = 4(\pi_j(i) + 1) = 4\pi_j(i) + 4$);
- $x$ at position $r + 2$ (score $\alpha_{r+2} = 2$);
- $y$ at position $r + 3$ (score $\alpha_{r+3} = 0$).

Since $\pi_j$ is a bijection on $\{1, \dots, r\}$, $\succ'_j$ is a valid linear order satisfying $x \succ'_j y$. The resulting total scores are:
- $s(y) = S_0 + (8r + 9) + 0 + 0 = S_0 + 8r + 9$;
- $s(x) = S_0 + (8r + 4) + 2 + 2 = S_0 + 8r + 8 < s(y)$;
- $s(c_i) = S_0 + (8r - 4a_i) + (4\pi_1(i) + 4) + (4\pi_2(i) + 4) = S_0 + 8r + 8 + 4(\pi_1(i) + \pi_2(i) - a_i) = S_0 + 8r + 8 < s(y)$ for all $1 \le i \le r$;
- $s(d) = S_0 - (4r^2 + 12r + 13) + 2(4r + 9) = S_0 - 4r^2 - 4r + 5 < S_0 + 8r + 9 = s(y)$ (since $4r^2 + 12r + 4 > 0$).

Hence $y$ is the **strict unique winner** (under every tie-breaking rule), witnessing YES for both $\vec{\alpha}$-$\mathrm{CPMW}$ and $\vec{\alpha}$-$\mathrm{CPM}$.

*($\Leftarrow$) Correctness of the converse direction.* Suppose $(\succ'_1, \succ'_2) \in \mathcal{L}(\mathcal{C})^2$ satisfies $x \succ'_j y$ for $j \in \{1, 2\}$ and makes $y$ a winner (even a co-winner, so $s(y) \ge s(v)$ for all $v \in \mathcal{C}$).
1. *Pinning $(x, y)$ to $(r+2, r+3)$:* From $s(y) \ge s(x)$, we have
   $$(s_1(x) - s_1(y)) + (s_2(x) - s_2(y)) \le t_y - t_x = 5.$$
   Since $x \succ'_j y$ implies $s_j(x) - s_j(y) \ge 2$ for each $j \in \{1, 2\}$, and every pair of positions $(p, q) \neq (r+2, r+3)$ with $p < q$ satisfies $\alpha_p - \alpha_q \ge 4$ (so if either vote violated $(r+2, r+3)$, the sum would be at least $4 + 2 = 6 > 5$), **both** votes $\succ'_1, \succ'_2$ must place $x$ at position $r + 2$ ($s_j(x) = 2$) and $y$ at position $r + 3$ ($s_j(y) = 0$).
   Consequently, $s(y) = S_0 + 8r + 9$.
2. *Recovering $\pi_1, \pi_2 \in S_r$:* For each $j \in \{1, 2\}$, the $r + 1$ candidates $U := \{d, c_1, \dots, c_r\}$ bijectively occupy positions $\{1, \dots, r + 1\}$ in $\succ'_j$. Let $\sigma_j : U \to \{1, \dots, r + 1\}$ denote the bijection sending a candidate at position $p \in \{1, \dots, r + 1\}$ to $r + 2 - p$. Then
   $$s_j(u) = 4\sigma_j(u) + 4 + \mathbf{1}[\sigma_j(u) = r + 1] \qquad (u \in U,\; j \in \{1, 2\}).$$
   For every $i \in \{1, \dots, r\}$, the condition $s(c_i) \le s(y)$ reads
   $$S_0 + 8r - 4a_i + 4\bigl(\sigma_1(c_i) + \sigma_2(c_i)\bigr) + 8 + b_i \le S_0 + 8r + 9,$$
   where $b_i := \mathbf{1}[\sigma_1(c_i) = r + 1] + \mathbf{1}[\sigma_2(c_i) = r + 1] \in \{0, 1, 2\}$. Simplifying gives
   $$4\bigl(\sigma_1(c_i) + \sigma_2(c_i) - a_i\bigr) + b_i \le 1.$$
   Since $b_i \ge 0$ and the first term is a multiple of $4$, we must have $\sigma_1(c_i) + \sigma_2(c_i) \le a_i$ for every $i \in \{1, \dots, r\}$. Summing over $i = 1, \dots, r$ yields
   $$\sum_{i=1}^r \bigl(\sigma_1(c_i) + \sigma_2(c_i)\bigr) \le \sum_{i=1}^r a_i = r(r+1).$$
   On the other hand, for each $j \in \{1, 2\}$,
   $$\sum_{i=1}^r \sigma_j(c_i) = \frac{(r+1)(r+2)}{2} - \sigma_j(d) \ge \frac{(r+1)(r+2)}{2} - (r+1) = \frac{r(r+1)}{2},$$
   with equality if and only if $\sigma_j(d) = r + 1$. Therefore equality holds throughout: $\sigma_1(d) = \sigma_2(d) = r + 1$ and $\sigma_1(c_i) + \sigma_2(c_i) = a_i$ for every $i \in \{1, \dots, r\}$. Restricting $\sigma_1, \sigma_2$ to $\{c_1, \dots, c_r\}$ gives two permutations $\pi_1, \pi_2 \in S_r$ satisfying $\pi_1(i) + \pi_2(i) = a_i$ for all $1 \le i \le r$. $\square$

---

## 4. Verification Summary

`verify.py` (pure Python stdlib, zero floats, zero division, zero modulo, zero bit-ops, AST-self-audited) independently verifies:
1. Scoring-vector properties ($\alpha_1 > \dots > \alpha_m = 0$, exact consecutive gaps $\{5, 4, 6, 2\}$, unique gap-$2$ pair $(m-1, m)$, exact $T = 2r^2 + 10r + 11$) for all $r \in \{2, \dots, 40\}$.
2. Exact score delta of the explicit $3m$-vote gadget $G(u, v) = B(u, v) \uplus 2 A(v, u)$ and full realized non-manipulator profile $\mathcal{V} \setminus M$ (checking $s_0(v) = S_0 + t_v$, $|\mathcal{V} \setminus M| = 3(r+3)(4r^2 + 12r + 13)$, and strict unique current winner $x$) for $r \in \{2, 3, 4, 5\}$.
3. Full exhaustive enumeration over all $(m!)^2$ pairs of manipulator rankings $(\succ'_1, \succ'_2)$ for $r = 2$ ($m = 5$, $120^2 = 14400$ pairs) and $r = 3$ ($m = 6$, $720^2 = 518400$ pairs) — verifying `PS_yes == CPM_yes == CPMW_y_yes`, strict uniqueness of $y$ in every witnessing profile, and impossibility of every $u \in \mathcal{C} \setminus \{x, y\}$.
4. Both YES and NO instances at $r = 4$ ($m = 7$, including NO instances `[2, 2, 8, 8]` and `[2, 3, 7, 8]` and YES instance `[2, 4, 6, 8]`, checking the forward/converse algebraic pinning and verifying no pair with $(x, y)$ outside $(r+2, r+3)$ can make $y$ beat $x$, nor can any $u \neq y$ beat $x$).
