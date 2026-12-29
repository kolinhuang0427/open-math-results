# Exact Complexity of `Rankable` in Optimality Theory: `coNP`-Complete

**Target:** `eisner-cs0102019-ot-rankable-conp`
**Source:** Jason Eisner, *Easy and Hard Constraint Ranking in Optimality Theory: Algorithms and Complexity*, in *Finite-State Phonology: Proc. of the 5th Workshop of the ACL Special Interest Group in Computational Phonology (SIGPHON)*, pp. 22–33, Aug 2000; `arXiv:cs/0102019v1 [cs.CL]` (22 Feb 2001, 25.8 yrs), §7 (p. 31) and §9 (p. 33).
**Status:** Proved (`Rankable` is **`coNP`-complete**, collapsing Eisner's `Δ_2^p` upper bound to match his `coNP` lower bound).

---

## 1. Exact Problem Statement and Standing Assumptions

From `cs/0102019v1`, §2 (pp. 22–23), §4.1 (pp. 25–26), §6.3 (pp. 29–30), §7 (p. 31), and §9 (p. 33):

- An Optimality Theory (OT) grammar consists of underlying forms $L \subseteq \Sigma^*$, a generator $\mathrm{Gen}$ mapping each $u \in L$ to a candidate set $\mathrm{Gen}(u) \subseteq \Sigma^*$, and a finite set $C = \{C_1, \dots, C_n\}$ of constraints $C_j : \Sigma^* \to \mathbb{N}$.
- A *ranking* of $C$ is a strict total ordering (permutation) $\vec{C} = \langle C_{\pi(1)}, \dots, C_{\pi(n)} \rangle$ of $C$. For any candidate $y$, write $\vec{C}(y) := \langle C_{\pi(1)}(y), \dots, C_{\pi(n)}(y) \rangle \in \mathbb{N}^n$.
- For any (partial or total) sequence $\vec{B} = \langle B_1, \dots, B_r \rangle$ of distinct constraints in $C$ and any $u \in L$, define
  $$\mathrm{Opt}(\vec{B}, u) := \{x \in \mathrm{Gen}(u) : \forall y \in \mathrm{Gen}(u),\; \vec{B}(x) \le_{\mathrm{lex}} \vec{B}(y)\},$$
  where $\le_{\mathrm{lex}}$ is standard lexicographic order on $\mathbb{N}^r$.
- Given attested forms $X = \{x_1, \dots, x_m\}$ (each $x_i$ determines its underlying form $u_i := u_{x_i}$ with $x_i \in \mathrm{Gen}(u_i)$), $\mathrm{Check}(\vec{C}, x_i)$ holds iff $x_i \in \mathrm{Opt}(\vec{C}, u_i)$.
- **Problem `Rankable(C, {x_1, ..., x_m})` (§7, p. 31):** Return *yes* iff there exists a ranking $\vec{C}$ of $C$ such that $\mathrm{Check}(\vec{C}, x_i)$ holds for all $i \in \{1, \dots, m\}$.
- **Standing computational assumptions (§6.3, p. 30):** For each problem instance $I$, we can compute $C_j(y)$ and test membership $y \in \mathrm{Gen}(u)$ in time polynomial in $|I| + |y|$, and there is a fixed polynomial $p$ such that $\mathrm{Gen}(u_i)$ contains only candidates of length $\le p(|I|)$ — or more weakly, for every total ranking $\vec{C}$ and every $i$, $\mathrm{Opt}(\vec{C}, u_i)$ contains at least one candidate of length $\le p(|I|)$. (Here $C_j(y)$ takes values in $\mathbb{N}$, encoded in binary or unary; note even comparing $C_j(y)$ with $C_j(x_i)$ in polynomial time only requires polytime evaluation of $C_j$.)

**Open Problem (`cs/0102019v1`, §7 p. 31 & §9 p. 33):**
> *"We do not have an exact classification of `Rankable` at this time."* (§7, p. 31)
> *"This paper leaves some theoretical questions open. Most important is the exact classification of `Rankable`."* (§9, p. 33)

Eisner showed that `Rankable` is `coNP`-hard (even for $m = 1$, $\{0, 1\}$-valued finite-state constraints) and in $P^{\mathrm{coNP}} = P^{\mathrm{NP}} = \Delta_2^p$ (via `RcdAll`).

---

## 2. Main Theorem

**Theorem.** *Under the standing assumptions of §6.3, `Rankable` is **`coNP`-complete** (for arbitrary $m$ and arbitrary $\mathbb{N}$-valued polytime constraints; hardness holds even for $m = 1$ and $\{0, 1\}$-valued finite-state DFA constraints under bounded violations).*

---

## 3. Proof

### 3.1 Exact Blocking-Subset Characterization

**Lemma (Blocking-Subset Characterization).** *Let $C = \{C_1, \dots, C_n\}$ be a finite set of constraints $C_j : \Sigma^* \to \mathbb{N}$ and let $x_1, \dots, x_m$ be attested forms with $x_i \in \mathrm{Gen}(u_i)$ for all $i \in \{1, \dots, m\}$. The following are equivalent:*
1. *`Rankable(C, {x_1, ..., x_m})` is **false** (no ranking $\vec{C}$ of $C$ makes every $x_i$ optimal in $\mathrm{Gen}(u_i)$).*
2. *There exist a nonempty subset $U \subseteq C$ and, for each $c \in U$, an index $i_c \in \{1, \dots, m\}$ and a competitor $y_c \in \mathrm{Gen}(u_{i_c})$ such that:*
   - *(a) $C_c(y_c) < C_c(x_{i_c})$, and*
   - *(b) for every $w \in C \setminus U$, $C_w(y_c) \le C_w(x_{i_c})$.*

*Moreover, in (1) $\Rightarrow$ (2), for each $c \in U$ one may choose $y_c$ to belong to $\mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ for some total ranking $\vec{C}^{(c)}$ of $C$, and to satisfy equality $C_w(y_c) = C_w(x_{i_c})$ for all $w \in C \setminus U$.*

*Proof.*
**(1) $\Rightarrow$ (2):** Assume `Rankable(C, {x_1, ..., x_m})` is false. Note that for the empty sequence $\vec{B}_0 := \langle\rangle$, we have $x_i \in \mathrm{Opt}(\vec{B}_0, u_i)$ for all $i \in \{1, \dots, m\}$ since $x_i \in \mathrm{Gen}(u_i)$ and all candidates share the empty violation vector.

Among all sequences $\vec{B} = \langle c_1, \dots, c_r \rangle$ of distinct constraints in $C$ ($0 \le r \le n$) satisfying
$$\forall i \in \{1, \dots, m\},\quad x_i \in \mathrm{Opt}(\vec{B}, u_i),$$
choose one of maximum length $r$ (this mirrors the halting state of `RcdAll`). Write $S := \{c_1, \dots, c_r\}$ and $U := C \setminus S$.

If $r = n$, then $\vec{B}$ is a full ranking of $C$ making every $x_i$ optimal, contradicting (1). Hence $r < n$, so $U \neq \emptyset$.

Fix any $c \in U$. Since $c \notin S$, the extended sequence $\langle \vec{B}, c \rangle$ consists of $r + 1$ distinct constraints in $C$. By maximality of $r$, there exists some index $i_c \in \{1, \dots, m\}$ such that
$$x_{i_c} \notin \mathrm{Opt}(\langle \vec{B}, c \rangle, u_{i_c}).$$
Extend $\langle \vec{B}, c \rangle$ arbitrarily to a total ranking $\vec{C}^{(c)}$ of $C$ (putting the remaining constraints of $U \setminus \{c\}$ after $c$ in any order). Note that $\mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ is nonempty (if we assume candidates are finite, or by the §6.3 assumption that $\mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ contains at least one candidate of length $\le p(|I|)$). Pick any $y_c \in \mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ (with $|y_c| \le p(|I|)$ under §6.3).

We verify (a) and (b) for $(i_c, y_c)$:
- Because $\vec{C}^{(c)}$ has prefix $\langle \vec{B}, c \rangle$, any candidate minimizing $\vec{C}^{(c)}(\cdot)$ lexicographically over $\mathrm{Gen}(u_{i_c})$ also minimizes $\langle \vec{B}, c \rangle(\cdot)$ lexicographically over $\mathrm{Gen}(u_{i_c})$. Thus $y_c \in \mathrm{Opt}(\langle \vec{B}, c \rangle, u_{i_c})$.
- Since $x_{i_c} \in \mathrm{Gen}(u_{i_c}) \setminus \mathrm{Opt}(\langle \vec{B}, c \rangle, u_{i_c})$, we must have
  $$\langle \vec{B}, c \rangle(y_c) <_{\mathrm{lex}} \langle \vec{B}, c \rangle(x_{i_c}).$$
- On the other hand, since $x_{i_c} \in \mathrm{Opt}(\vec{B}, u_{i_c})$ and $y_c \in \mathrm{Gen}(u_{i_c})$, we must have
  $$\vec{B}(x_{i_c}) \le_{\mathrm{lex}} \vec{B}(y_c).$$
- Combining the two inequalities forces $\vec{B}(y_c) = \vec{B}(x_{i_c})$ and $C_c(y_c) < C_c(x_{i_c})$. Since the entries of $\vec{B}$ are precisely $S = C \setminus U$, we have $C_w(y_c) = C_w(x_{i_c})$ (hence in particular $C_w(y_c) \le C_w(x_{i_c})$) for every $w \in C \setminus U$, establishing both (a) and (b) and the "Moreover" clause.

**(2) $\Rightarrow$ (1):** Suppose $U \subseteq C$ is nonempty and pairs $(i_c, y_c)_{c \in U}$ satisfy (a) and (b). Suppose for contradiction that some ranking $\vec{C} = \langle C_{\pi(1)}, \dots, C_{\pi(n)} \rangle$ of $C$ satisfies $x_i \in \mathrm{Opt}(\vec{C}, u_i)$ for all $i \in \{1, \dots, m\}$.

Because $U$ is finite and nonempty, let $c^* \in U$ be the element of $U$ appearing earliest in $\vec{C}$, i.e., minimizing $t^* := \pi^{-1}(c^*)$. Set $i := i_{c^*}$ and $y := y_{c^*} \in \mathrm{Gen}(u_i)$. Consider the first $t^*$ coordinates of $\vec{C}(y)$ and $\vec{C}(x_i)$:
- For every $t \in \{1, \dots, t^* - 1\}$, by minimality of $t^*$, the constraint $w := C_{\pi(t)}$ belongs to $C \setminus U$, so $C_w(y) \le C_w(x_i)$ by (b).
- At coordinate $t^*$, we have $C_{\pi(t^*)} = c^*$, so $C_{c^*}(y) < C_{c^*}(x_i)$ by (a).

Let $t_0 \in \{1, \dots, t^*\}$ be the smallest index where $C_{\pi(t_0)}(y) \neq C_{\pi(t_0)}(x_i)$ (such $t_0$ exists since they differ at $t^*$). Then $C_{\pi(t)}(y) = C_{\pi(t)}(x_i)$ for all $1 \le t < t_0$ and $C_{\pi(t_0)}(y) < C_{\pi(t_0)}(x_i)$. Hence $\vec{C}(y) <_{\mathrm{lex}} \vec{C}(x_i)$, contradicting $x_i \in \mathrm{Opt}(\vec{C}, u_i)$. $\square$

*(Remark on edge cases: If $n = 0$, every ranking is empty, every $x_i \in \mathrm{Gen}(u_i)$ is optimal, and no nonempty $U \subseteq C$ exists, so both (1) and (2) are false. If $m = 0$, `Rankable` is vacuously true, and no pair $(i_c, y_c)$ exists, so both (1) and (2) are false. Note also that the proof handles arbitrary $\mathbb{N}$-valued constraints and ties without restriction.)*

### 3.2 Membership in `coNP`

We give a polynomial-time nondeterministic Turing machine $N$ deciding the complement $\neg\mathrm{Rankable}$:
1. Given an instance $I = (C, \{x_1, \dots, x_m\})$ with $|C| = n$, first check in polynomial time whether $x_i \in \mathrm{Gen}(u_i)$ for all $i \in \{1, \dots, m\}$. If some $x_i \notin \mathrm{Gen}(u_i)$, accept immediately (no ranking can make $x_i \in \mathrm{Opt}(\vec{C}, u_i) \subseteq \mathrm{Gen}(u_i)$).
2. If $n = 0$ or $m = 0$, reject.
3. Nondeterministically guess:
   - a nonempty subset $U \subseteq C$ (encoded as $n$ bits), and
   - for each $c \in U$, an index $i_c \in \{1, \dots, m\}$ and a candidate string $y_c \in \Sigma^*$ of length $|y_c| \le p(|I|)$.
4. Deterministically verify that for every $c \in U$:
   - $y_c \in \mathrm{Gen}(u_{i_c})$,
   - $C_c(y_c) < C_c(x_{i_c})$, and
   - $C_w(y_c) \le C_w(x_{i_c})$ for every $w \in C \setminus U$.
   Accept iff all checks succeed.

**Correctness and polynomial time:**
- If $I \in \neg\mathrm{Rankable}$ (with $x_i \in \mathrm{Gen}(u_i)$ for all $i$), the Lemma guarantees a nonempty $U \subseteq C$ and, for each $c \in U$, a pair $(i_c, y_c)$ with $y_c \in \mathrm{Opt}(\vec{C}^{(c)}, u_{i_c})$ satisfying (a) and (b). By the standing assumption of §6.3, each $y_c$ can be chosen with $|y_c| \le p(|I|)$, so $N$ has an accepting branch.
- Conversely, if $N$ accepts in Step 4, the guessed $U$ and $(i_c, y_c)_{c \in U}$ satisfy condition (2) of the Lemma, so $I \in \neg\mathrm{Rankable}$.
- The total guess size is at most $n + n(\lceil \log_2(m+1) \rceil + p(|I|))$ (polynomial in $|I|$). Step 4 performs at most $n$ membership checks in $\mathrm{Gen}(u_i)$ and at most $n(n + 1)$ evaluations of constraints $C_j$ on strings of length $\le \max(p(|I|), |x_i|)$ (note we can even pre-evaluate $C_j(x_i)$ once for each pair $(j, i)$), all in time polynomial in $|I|$.

Thus $\neg\mathrm{Rankable} \in \mathrm{NP}$, so **`Rankable` $\in \mathrm{coNP}$**. $\square$

### 3.3 `coNP`-Hardness (Self-Contained, Following Eisner §6.3 & §7)

We reduce `¬CNF-Sat` to `Rankable` (with $m = 1$ attested form and $\{0, 1\}$-valued finite-state DFA constraints):
- Given a CNF formula $\varphi = \bigwedge_{j=1}^q D_j$ on variables $v_1, \dots, v_r$ (if $q = 0$, $\varphi$ is trivially satisfiable, so output the fixed NO-instance $C = \{C_1\}$, $\mathrm{Gen}(\epsilon) = \{\epsilon, 0\}$, $x_1 = \epsilon$, $C_1(\epsilon) = 1$, $C_1(0) = 0$; if $r = 0$ and $q \ge 1$ with an empty clause, $\varphi$ is UNSAT, so output the fixed YES-instance $C = \emptyset$, $\mathrm{Gen}(\epsilon) = \{\epsilon\}$, $x_1 = \epsilon$):
- Set $\Sigma = \{0, 1\}$, $L = \{\epsilon\}$, $\mathrm{Gen}(\epsilon) = \{0, 1\}^r \cup \{\epsilon\}$, $x_1 = \epsilon$, and $C = \{C_{D_1}, \dots, C_{D_q}\}$, where each $C_{D_j}$ is $\{0, 1\}$-valued:
  - for $b = b_1 \cdots b_r \in \{0, 1\}^r$, $C_{D_j}(b) = 0$ if $b$ satisfies clause $D_j$, and $C_{D_j}(b) = 1$ otherwise;
  - for $\epsilon$, $C_{D_j}(\epsilon) = 0$ for $1 \le j < q$, and $C_{D_q}(\epsilon) = 1$.
- Each $C_{D_j}$ is computable by an unweighted DFA of at most $2r + 2$ states (tracking position $t \in \{0, \dots, r\}$ and a bit recording whether some literal of $D_j$ has been satisfied; the start state is accepting iff $j < q$, and transitions follow the literals of $D_j$), and $\mathrm{Gen}(\epsilon)$ is accepted by a DFA of $r + 2$ states. (Candidates all have length $\le r$, so the §6.3 length bound holds strictly.)
- **If $\varphi$ is satisfiable** by $b \in \{0, 1\}^r$: then $C_{D_j}(b) = 0 \le C_{D_j}(\epsilon)$ for all $j < q$ and $C_{D_q}(b) = 0 < 1 = C_{D_q}(\epsilon)$. Thus $U = \{C_{D_q}\}$ with $(1, b)$ satisfies Lemma condition (2), so `Rankable` is **false**.
- **If $\varphi$ is unsatisfiable:** consider the ranking $\vec{C} = \langle C_{D_1}, \dots, C_{D_q} \rangle$. Every $b \in \{0, 1\}^r$ falsifies at least one clause $D_j$; let $j_0 \in \{1, \dots, q\}$ be minimal such that $b \not\models D_{j_0}$. For all $j < j_0$, $C_{D_j}(b) = 0 = C_{D_j}(\epsilon)$. If $j_0 < q$, then $C_{D_{j_0}}(b) = 1 > 0 = C_{D_{j_0}}(\epsilon)$, so $\vec{C}(\epsilon) <_{\mathrm{lex}} \vec{C}(b)$. If $j_0 = q$, then $C_{D_q}(b) = 1 = C_{D_q}(\epsilon)$, so $\vec{C}(\epsilon) = \vec{C}(b)$. Thus $\epsilon \in \mathrm{Opt}(\vec{C}, \epsilon)$, and `Rankable` is **true**.

Hence `Rankable` is **`coNP`-hard** and **`coNP`-complete**. $\square$

---

## 4. Remarks

1. **Why this collapses $\Delta_2^p$ to `coNP`:** Eisner's `RcdAll` computes the maximal valid prefix $\vec{B}$ iteratively using $O(n^2 m)$ adaptive calls to `Check` $\in \mathrm{coNP}$, yielding a $\Delta_2^p = P^{\mathrm{coNP}}$ upper bound. Our Lemma eliminates the adaptive loop altogether by noticing that the *final stuck remainder* $U = C \setminus S$ of `RcdAll` can be guessed directly together with one blocking competitor $y_c$ per constraint $c \in U$ — turning `¬Rankable` into a single `∃` over $U$ and $(i_c, y_c)_{c \in U}$ with purely polynomial-time verification.
2. **Contrast with `RankableSSet`:** For partially observed attested sets $\{X_1, \dots, X_m\}$, one must first existentially guess which $x_i \in X_i$ is attested before applying the blocking-subset criterion to $\{x_1, \dots, x_m\}$, yielding $\exists \{x_i\} \forall U \exists c \forall (i, y) \in \dots$, which remains $\Sigma_2^p$-complete as Eisner proved (§7, pp. 31–32).

---

## 5. Verification

`verify.py` (strict zero-float, zero-bitwise, pure-integer AST-audited, `imports == {'ast', 'sys'}`, only `+`, `-`, `*` in `ast.BinOp`) independently verifies:
1. Exact equivalence between brute-force `Rankable` (testing all $n!$ permutations), `RcdAll`, the inequality blocking-subset condition (2), AND the stronger equality blocking-subset condition:
   - Boundary cases ($n = 0$, $m = 0$, single-candidate sets, all-tied vectors).
   - **Exhaustive** $n = 2$ (all $2^5 = 32$ subsets of the $5$ non-trivial $\{0, 1\}$-ERCs!).
   - **Exhaustive** $n = 3$ up to size $3$ (all $1 + 19 + 171 + 969 = 1160$ subsets of the $19$ non-trivial $\{0, 1\}$-ERCs!).
   - 500 deterministic LCG pseudo-random multi-form ($m \in \{1, 2, 3, 4\}$) $\mathbb{N}$-valued ($\{0, 1, 2, 3\}$) OT instances with $n \in \{2, 3, 4, 5\}$ constraints and $|\mathrm{Gen}(u_i)| \in \{2, 3, 4\}$ candidates (including ties and non-trivial `RcdAll` cascades).
2. The `¬CNF-Sat` $\le_p$ `Rankable` reduction across 9 representative satisfiable and unsatisfiable 0-, 1-, 2-, and 3-variable CNF formulas (including edge cases $q=0$ and empty clause), verifying the $(2r+2)$-state DFA simulator of $C_{D_j}$ against direct clause evaluation on every $b \in \{0, 1\}^r$, brute-force `Rankable`, and explicit blocking-subset certificates.
