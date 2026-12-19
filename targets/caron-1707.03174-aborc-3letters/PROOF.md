# Three Letters Are Strictly Necessary for $A \cdot (B \cup C)$ (General Complete DFAs)

**Status:** Written proof, internally audited (Gate 5 approved — Report `#462`; exact-arithmetic computational verification, not externally peer-reviewed or Lean-formalized).  
**Target:** `targets/caron-1707.03174-aborc-3letters`  
**Primary source:** Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (11 Jul 2017) / *CAI 2017* / *Theor. Comput. Sci.* **800**:15–30 (2019), `doi:10.1016/j.tcs.2019.10.013`, Theorem at `arxiv.tex` line 1377 and Section 6 (`Conclusion`, lines 2102–2104).

---

## 1. Preliminaries and Standard Automaton Construction

Let $A_m, B_n, C_p$ be complete DFAs over a finite alphabet $\Sigma$ with $|Q_A| = m$, $|Q_B| = n$, $|Q_C| = p$ ($m, n, p \ge 2$). Set $k := |F_A|$ and let
$$\mathcal{N} := \bigl\{(S_B, S_C) \in 2^{Q_B} \times 2^{Q_C} : (S_B = \emptyset) \iff (S_C = \emptyset)\bigr\},$$
so $|\mathcal{N}| = (2^n - 1)(2^p - 1) + 1$. Define the standard complete DFA $\mathcal{R} = (\Sigma, \mathcal{A}_k, s_0, \mathcal{F}, \cdot)$ recognizing $L(A_m) \cdot (L(B_n) \cup L(C_p))$:
- **State set:**
  $$\mathcal{A}_k := \bigl((Q_A \setminus F_A) \times \mathcal{N}\bigr) \;\cup\; \bigl(F_A \times \{(S_B, S_C) \in \mathcal{N} : i_B \in S_B \text{ and } i_C \in S_C\}\bigr),$$
  of cardinality
  $$|\mathcal{A}_k| = (m - k)\,|\mathcal{N}| + k\,2^{n + p - 2}.$$
- **Initial state:** $s_0 := (i_A, \{i_B\}, \{i_C\})$ if $i_A \in F_A$, and $s_0 := (i_A, \emptyset, \emptyset)$ otherwise.
- **Transitions:** For $(i, S_B, S_C) \in \mathcal{A}_k$ and $\sigma \in \Sigma$, $(i, S_B, S_C) \cdot \sigma := (i \cdot \sigma, S'_B, S'_C)$, where
  $$(S'_B, S'_C) := \begin{cases} ((S_B \cdot \sigma) \cup \{i_B\},\; (S_C \cdot \sigma) \cup \{i_C\}) & \text{if } i \cdot \sigma \in F_A, \\ (S_B \cdot \sigma,\; S_C \cdot \sigma) & \text{otherwise.} \end{cases}$$
- **Final states:** $\mathcal{F} := \{(i, S_B, S_C) \in \mathcal{A}_k : S_B \cap F_B \neq \emptyset \text{ or } S_C \cap F_C \neq \emptyset\}$.

By induction on $|w|$, if $s_0 \cdot w = (i, S_B, S_C)$, then $i = i_A \cdot w$, $S_B = \{i_B \cdot v : w = uv, u \in L(A_m)\}$, and $S_C = \{i_C \cdot v : w = uv, u \in L(A_m)\}$. In particular, $(S_B = \emptyset) \iff (S_C = \emptyset)$ (both hold iff no prefix $u$ of $w$ lies in $L(A_m)$), and $s_0 \cdot w \in \mathcal{F} \iff w \in L(A_m) \cdot (L(B_n) \cup L(C_p))$. Thus $\mathrm{sc}(L(A_m) \cdot (L(B_n) \cup L(C_p))) \le |\mathcal{A}_k|$.

Define
$$U_\cup(m, n, p) := |\mathcal{A}_1| = (m - 1)\bigl((2^n - 1)(2^p - 1) + 1\bigr) + 2^{n + p - 2}.$$
*(Note: `arXiv:1707.03174v1` line 352–354 gives the exact bound $(m - 1)((2^n - 1)(2^p - 1) + 1) + 2^{n - 1}2^{p - 1} = U_\cup(m, n, p)$, whereas the summary theorem at line 1377 has an internal typo writing $(m - 1)2^{n+p} + 2^{n+p-2}$, omitting the exclusion of pairs with exactly one empty coordinate ($S_B = \emptyset \iff S_C = \emptyset$); e.g. $116$ rather than $144$ at $(3,3,3)$. A 3-letter witness for $A \cdot (B \cup C)$ was already given by `CGKY11` (cited at line 89) as well as $W_{m,n,p}^{\star\cdot(\star\circ\star)}$ at line 762. Theorem 1 rules out $|\Sigma| \le 2$ against the exact bound $U_\cup(m, n, p)$ and a fortiori against line 1377's written formula, establishing optimal alphabet size $3$ for all $m, n, p \ge 3$.)*

---

## 2. Main Theorem

**Theorem 1 (Three letters are strictly necessary for $A \cdot (B \cup C)$).**
Let $\Sigma$ be any finite alphabet with $|\Sigma| \le 2$, and let $m, n, p \ge 2$ be integers. For **every** triple of complete DFAs $(A_m, B_n, C_p)$ over $\Sigma$ (arbitrary initial states, arbitrary final sets, no Brzozowski restriction),
$$\mathrm{sc}\bigl(L(A_m) \cdot (L(B_n) \cup L(C_p))\bigr) \;<\; U_\cup(m, n, p).$$

### Proof

By padding $\Sigma$ with fresh letters acting as the identity on $Q_A, Q_B, Q_C$ (each acts strictly as $\mathrm{id}$ on $\mathcal{A}_k$, leaving reachability, Myhill–Nerode equivalence, and the minimal complete DFA size unchanged), assume without loss of generality that $\Sigma = \{a, b\}$.

First handle degenerate final-state counts:
- If $k = |F_A| = 0$ or $F_B = F_C = \emptyset$, then $L(A_m) \cdot (L(B_n) \cup L(C_p)) = \emptyset$, whose minimal complete DFA has $1 < 10 + 4 = 14 \le U_\cup(m, n, p)$ state.
- For all $n, p \ge 2$, we have $2^n \le 2^{n + p - 2}$ and $2^p \le 2^{n + p - 2}$, so
  $$|\mathcal{N}| = 2^{n + p} - 2^n - 2^p + 2 \ge 2 \cdot 2^{n + p - 2} + 2 > 2^{n + p - 2}.$$
  Hence if $k \ge 2$, then $|\mathcal{A}_k| = U_\cup(m, n, p) - (k - 1)(|\mathcal{N}| - 2^{n + p - 2}) < U_\cup(m, n, p)$.

Assume therefore that $k = 1$ (write $F_A = \{f_A\}$) and $F_B \cup F_C \neq \emptyset$. Set
$$\mathcal{Q} := \{(i, Q_B, Q_C) : i \in Q_A\} \subseteq \mathcal{A}_1, \qquad q^* := (f_A, Q_B, Q_C) \in \mathcal{Q}.$$
Suppose for contradiction that the minimal complete DFA has size $U_\cup(m, n, p) = |\mathcal{A}_1|$, so (1) every state of $\mathcal{A}_1$ is reachable from $s_0$ in $\mathcal{R}$, and (2) all states of $\mathcal{A}_1$ are pairwise Myhill–Nerode inequivalent in $\mathcal{R}$.

#### Case 1: Both $a$ and $b$ act as bijections on $Q_B$ and on $Q_C$.
Then $(Q_B \cdot \sigma, Q_C \cdot \sigma) = (Q_B, Q_C)$ for every $\sigma \in \{a, b\}$, so $\mathcal{Q}$ is closed under $\Sigma$. Since $F_B \cup F_C \neq \emptyset$, we have $\mathcal{Q} \subseteq \mathcal{F}$. Thus every state in $\mathcal{Q}$ accepts $\Sigma^*$. Since $|\mathcal{Q}| = m \ge 2$, two distinct states in $\mathcal{Q}$ are equivalent, contradicting (2).

#### Case 2: At least one letter in $\{a, b\}$ fails to be a bijection on $Q_B$ or on $Q_C$.
By symmetry between $a, b$ and between $B_n, C_p$, assume $b$ is not a bijection on $Q_B$, so $|Q_B \cdot b| \le n - 1$.

**Claim.** *If $\sigma \in \{a, b\}$ fails to be a bijection on $Q_B$ or on $Q_C$, and $s \in \mathcal{A}_1$ satisfies $s \cdot \sigma \in \mathcal{Q}$, then $s \cdot \sigma = q^*$.*

*Proof.* Write $s \cdot \sigma = (i, S_B, S_C)$. If $i \neq f_A$, then either $|S_B| \le |Q_B \cdot \sigma| \le n - 1 < n$ or $|S_C| \le |Q_C \cdot \sigma| \le p - 1 < p$, so $s \cdot \sigma \notin \mathcal{Q}$. Thus $s \cdot \sigma = q^*$. $\square$

Since $n \ge 2$, we have $|S_B(s_0)| \le 1 < n$, so $s_0 \notin \mathcal{Q}$.

- **Subcase 2a: $a$ also fails to be a bijection on $Q_B$ or on $Q_C$.**
  By the Claim, the last step of any path from $s_0 \notin \mathcal{Q}$ to a state in $\mathcal{Q}$ lands at $q^*$. Thus $|\mathcal{Q} \cap \mathrm{Reach}(\mathcal{R})| \le 1 < 2 \le m = |\mathcal{Q}|$, contradicting (1).

- **Subcase 2b: $a$ is a bijection on both $Q_B$ and $Q_C$.**
  Every transition entering $\mathcal{Q}$ from $\mathcal{A}_1 \setminus \mathcal{Q}$ lands at $q^*$: for $b$ this follows from the Claim; for $a$, if $s = (i', S'_B, S'_C) \in \mathcal{A}_1 \setminus \mathcal{Q}$ then $|S'_B| < n$ or $|S'_C| < p$, and since $a$ preserves both sizes, reaching $(Q_B, Q_C)$ requires inserting $(i_B, i_C)$, forcing $i' \cdot a = f_A$ and $s \cdot a = q^*$.

  For any $q \in \mathcal{Q}$, take a path from $s_0 \notin \mathcal{Q}$ to $q$ and keep the suffix starting at its last entry into $\mathcal{Q}$ (which is $q^*$). Among all words $w \in \{a, b\}^*$ sending $q^*$ to $q$ while staying inside $\mathcal{Q}$, choose one of minimum length. If $w = u b v$, then $(q^* \cdot u) \cdot b = q^*$ by the Claim, contradicting minimality. Hence $w \in a^*$, so $\mathcal{Q} = \{q^* \cdot a^t : t \ge 0\}$.

  Projecting onto $Q_A$ and setting $\alpha(i) := i \cdot a$, we have $Q_A = \{\alpha^t(f_A) : t \ge 0\}$. Let $t_A \ge 0, L_A \ge 1$ be the minimal preperiod and period of the sequence $(\alpha^t(f_A))_{t \ge 0}$, so $\alpha^0(f_A), \dots, \alpha^{t_A + L_A - 1}(f_A)$ are pairwise distinct and exhaust $Q_A$, whence $t_A + L_A = m$.

  - **If $t_A = 0$:** then $L_A = m$, so $\alpha$ is a single $m$-cycle on $Q_A$. Setting $i_1 := \alpha(f_A) = f_A \cdot a$, we have $i_1 \neq f_A$ (as $m \ge 2$), and $f_A$ is the **unique** $a$-preimage of $i_1$ in $Q_A$. Consider
    $$v := \bigl(i_1,\; Q_B,\; Q_C \setminus \{i_C \cdot a\}\bigr) \in \mathcal{A}_1$$
    (valid since $i_1 \neq f_A$, $|Q_B| = n \ge 2$, and $|Q_C \setminus \{i_C \cdot a\}| = p - 1 \ge 1$ as $p \ge 2$). Then:
    1. $v \neq s_0$, because $|S_B(s_0)| \le 1 < n = |Q_B|$;
    2. no $b$-transition enters $v$, because $i_1 \neq f_A$ forces the $B$-coordinate of any $b$-successor at $i_1$ to lie in $Q_B \cdot b$, of size at most $n - 1 < n$;
    3. no $a$-transition enters $v$, because the unique $a$-preimage of $i_1$ is $f_A$, every state $(f_A, S'_B, S'_C) \in \mathcal{A}_1$ satisfies $i_C \in S'_C$, and thus its $a$-successor has $C$-coordinate $S'_C \cdot a \ni i_C \cdot a \notin Q_C \setminus \{i_C \cdot a\}$.
    Hence $v$ is unreachable in $\mathcal{R}$, contradicting (1).

  - **If $t_A \ge 1$:** then $f_A = \alpha^0(f_A)$ has **no** $a$-preimage in $Q_A$. Since $s_0 \notin \mathcal{Q}$ and $q^* = (f_A, Q_B, Q_C)$ is reachable by (1), some $b$-transition $s = (i', S'_B, S'_C) \xrightarrow{b} q^*$ must exist. Thus $(S'_B \cdot b) \cup \{i_B\} = Q_B$ and $(S'_C \cdot b) \cup \{i_C\} = Q_C$. Because $|Q_B \cdot b| \le n - 1$, this forces $Q_B \cdot b = Q_B \setminus \{i_B\}$, and in particular **$i_B \notin Q_B \cdot b$**. (No restriction on $Q_C \cdot b$ is even needed!) Now consider
    $$u := \bigl(f_A,\; \{i_B\},\; Q_C\bigr) \in \mathcal{A}_1$$
    (valid since $i_B \in \{i_B\}$ and $i_C \in Q_C$). Then:
    1. $u \neq s_0$, because $|S_C(s_0)| \le 1 < p = |Q_C|$ (as $p \ge 2$);
    2. no $a$-transition enters $u$, because $f_A$ has no $a$-preimage in $Q_A$;
    3. no $b$-transition enters $u$: if $s' = (i'', S''_B, S''_C) \in \mathcal{A}_1$ satisfies $s' \cdot b = (f_A, \{i_B\}, Q_C)$, then $(S''_B \cdot b) \cup \{i_B\} = \{i_B\}$ together with $i_B \notin Q_B \cdot b$ forces $S''_B \cdot b = \emptyset$, hence $S''_B = \emptyset$. Since $s' \in \mathcal{A}_1$, this implies $S''_C = \emptyset$, so the $C$-coordinate of $s' \cdot b$ is $(S''_C \cdot b) \cup \{i_C\} = \{i_C\}$, of size $1 < p = |Q_C|$, contradiction!
    Hence $u$ is unreachable in $\mathcal{R}$, contradicting (1). $\square$

---

## 3. Exactness Check and Scope

- **Small 3-letter attainment check (`verify.py`, Suite 3):** The simplified 3-letter Brzozowski triple $A_m = (a:\text{cyc}, b:(0,1), c:\mathrm{id})$, $B_n = (a:\text{cyc}, b:\mathrm{id}, c:\binom{1}{0})$, $C_p = (a:\mathrm{id}, b:\text{cyc}, c:\binom{1}{0})$ (with $i = 0, F = \{\text{last}\}$; a simplified variant of $W_{m,n,p}^{\star\cdot(\star\circ\star)}$ at `arxiv.tex` L762, both hitting `116/116` at $(3,3,3)$) attains exact $U_\cup(3, 3, 3) = 116$ (`116/116` reachable and minimal; Suite 2 checks all $4{,}096 + 4{,}096$ arbitrary 2-letter DFAs at $(2,2,2)$ strictly `< 14`, and Suite 3 checks all $4{,}096$ canonical 2-letter Brzozowski triples at $(3,3,3)$, max `87 < 116`).
- **Note on `arXiv:1707.03174v1` L352–354 vs L1377:** Lines 352–354 state the exact bound $U_\cup(m, n, p)$; the summary theorem at line 1377 contains a typo writing $(m - 1)2^{n+p} + 2^{n+p-2}$ (omitting $S_B = \emptyset \iff S_C = \emptyset$). Theorem 1 rules out $|\Sigma| \le 2$ against $U_\cup(m, n, p)$ and a fortiori against line 1377.
- **Excluded / open:** Does not claim a self-contained proof that 3 letters attain $U_\cup(m, n, p)$ for *all* $m, n, p \ge 3$ (citing `CGKY11` / `1707.03174` and verifying `(3,3,3)`), nor attainment when $\min(m, n, p) = 2$; does not settle incomplete DFAs, $(A \cup B) \cdot C$, or $(A \oplus B) \cdot C$.
