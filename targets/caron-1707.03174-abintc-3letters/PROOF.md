# Three Letters Are Strictly Necessary for $(A \cap B) \cdot C$ (General Complete DFAs)

**Status:** Written proof, internally audited (Gate 5 approved — Report `#458`; exact-arithmetic computational verification, not externally peer-reviewed or Lean-formalized).  
**Target:** `targets/caron-1707.03174-abintc-3letters`  
**Primary source:** Pascal Caron, Jean-Gabriel Luque, and Bruno Patrou, *"State complexity of catenation combined with boolean operations"*, `arXiv:1707.03174v1` (11 Jul 2017) / *CAI 2017* / *Theor. Comput. Sci.* **800**:15–30 (2019), `doi:10.1016/j.tcs.2019.10.013`, Theorem at `arxiv.tex` line 1888 and Section 6 (`Conclusion`, lines 2102–2104).

---

## 1. Preliminaries and Standard Automaton Construction

Let $\Sigma$ be a finite alphabet. A complete DFA is a tuple $D = (\Sigma, Q_D, i_D, F_D, \cdot)$ with $|Q_D| \ge 1$, $i_D \in Q_D$, $F_D \subseteq Q_D$, and transition function $\cdot : Q_D \times \Sigma \to Q_D$ extended to words $w \in \Sigma^*$ and subsets $S \subseteq Q_D$ by $S \cdot w := \{q \cdot w : q \in S\}$.

Given three complete DFAs $A_m, B_n, C_p$ over $\Sigma$ with $|Q_A| = m$, $|Q_B| = n$, $|Q_C| = p$, let $F := F_A \times F_B \subseteq Q_A \times Q_B$ and $k := |F| = |F_A| \cdot |F_B|$. The standard complete DFA $\mathcal{R} = (\Sigma, \mathcal{A}_k, s_0, \mathcal{F}, \cdot)$ recognizing $(L(A_m) \cap L(B_n)) \cdot L(C_p)$ is defined as follows:
- **State set:**
  $$\mathcal{A}_k := \big(((Q_A \times Q_B) \setminus F) \times 2^{Q_C}\big) \;\cup\; \big(F \times \{S \subseteq Q_C : i_C \in S\}\big),$$
  of cardinality
  $$|\mathcal{A}_k| = (mn - k)\,2^p + k\,2^{p - 1} = mn\,2^p - k\,2^{p - 1}.$$
- **Initial state:** $s_0 := (i_A, i_B, \{i_C\})$ if $(i_A, i_B) \in F$, and $s_0 := (i_A, i_B, \emptyset)$ otherwise.
- **Transitions:** For $(i, j, S) \in \mathcal{A}_k$ and $\sigma \in \Sigma$,
  $$(i, j, S) \cdot \sigma := \big(i \cdot \sigma,\; j \cdot \sigma,\; S'\big), \qquad S' := \begin{cases} (S \cdot \sigma) \cup \{i_C\} & \text{if } (i \cdot \sigma, j \cdot \sigma) \in F, \\ S \cdot \sigma & \text{otherwise.} \end{cases}$$
- **Final states:** $\mathcal{F} := \{(i, j, S) \in \mathcal{A}_k : S \cap F_C \neq \emptyset\}$.

By the standard subset construction (e.g., `arXiv:1707.03174v1`, Section 5 / Theorem at line 1888), a word $w \in \Sigma^*$ belongs to $(L(A_m) \cap L(B_n)) \cdot L(C_p)$ iff $s_0 \cdot w \in \mathcal{F}$: indeed, an easy induction on $|w|$ shows that if $s_0 \cdot w = (i, j, S)$, then $i = i_A \cdot w$, $j = i_B \cdot w$, and
$$S = \{i_C \cdot v : w = uv \text{ with } u, v \in \Sigma^* \text{ and } u \in L(A_m) \cap L(B_n)\}.$$
Thus $\mathrm{sc}\bigl((L(A_m) \cap L(B_n)) \cdot L(C_p)\bigr) \le |\mathcal{A}_k|$.

For $m, n, p \ge 3$, the exact operational state complexity is
$$\mathrm{sc}_{(A \cap B)\cdot C}(m, n, p) = U(m, n, p) := (mn - 1)\,2^p + 2^{p - 1} = |\mathcal{A}_1|,$$
attained by Caron–Luque–Patrou's 3-letter Brzozowski witness $W_{m,n,p}^{(\star\cap\star)\cdot\star}$ (`arXiv:1707.03174v1`, line 1888; note the missing `+` typo in the LaTeX source `$(mn-k)2^{p}k2^{p-1}$`). Notice that the bound $U(m, n, p) = |\mathcal{A}_1|$ holds for all $m, n, p \ge 1$.

---

## 2. Main Theorem (Alphabet Optimality for All Complete DFAs)

**Theorem 1 (Three letters are strictly necessary for $(A \cap B) \cdot C$).**
Let $\Sigma$ be any finite alphabet with $|\Sigma| \le 2$. Let $m, n, p \ge 2$ be integers with $\gcd(m, n) > 1$. Then for **every** triple of complete DFAs $(A_m, B_n, C_p)$ over $\Sigma$ (with arbitrary initial states, arbitrary final sets, and **no** Brzozowski restriction),
$$\mathrm{sc}\bigl((L(A_m) \cap L(B_n)) \cdot L(C_p)\bigr) \;<\; U(m, n, p) = (mn - 1)\,2^p + 2^{p - 1}.$$

In particular, since $m = n \ge 3$ satisfies $\gcd(m, n) = m \ge 3 > 1$, **no** universal witness over $|\Sigma| \le 2$ attains $\mathrm{sc}_{(A \cap B)\cdot C}(m, n, p)$ for all $m, n, p \ge 3$. Thus Caron–Luque–Patrou's 3-letter Brzozowski witness $W_{m,n,p}^{(\star\cap\star)\cdot\star}$ has strictly optimal alphabet size **$3$** — both within Brzozowski witnesses and within all complete DFAs.

### Proof

By padding $\Sigma$ with fresh letters acting as the identity on $Q_A, Q_B, Q_C$ (each such letter satisfies $S \cdot \mathrm{id} = S$, and when $(i, j) \in F$ we already have $i_C \in S$ on $\mathcal{A}_k$, so it acts strictly as the identity on $\mathcal{A}_k$; hence adding it leaves reachability, Myhill–Nerode equivalence, and the minimal complete DFA size of $(L(A_m) \cap L(B_n)) \cdot L(C_p)$ unchanged), assume without loss of generality that $\Sigma = \{a, b\}$.

First dispose of degenerate final-state counts:
- If $k = |F_A| \cdot |F_B| = 0$ or $|F_C| = 0$, then $(L(A_m) \cap L(B_n)) \cdot L(C_p) = \emptyset$, whose minimal complete DFA has $1 < (4 - 1)\cdot 4 + 2 = 14 \le U(m, n, p)$ state.
- If $k \ge 2$, then $|\mathcal{A}_k| = mn\,2^p - k\,2^{p - 1} < mn\,2^p - 2^{p - 1} = U(m, n, p)$, so the minimal complete DFA already has strictly fewer than $U(m, n, p)$ states.

Hence assume $k = 1$ and $F_C \neq \emptyset$. Write $F_A = \{f_A\}$, $F_B = \{f_B\}$, $F = \{(f_A, f_B)\}$, and consider the standard complete DFA $\mathcal{R}$ on state set $\mathcal{A}_1$ of size $U(m, n, p)$. Define the $mn$-element subset of full-$Q_C$ states
$$\mathcal{Q} := \{(i, j, Q_C) : (i, j) \in Q_A \times Q_B\} \subseteq \mathcal{A}_1,$$
and single out the state $q^* := (f_A, f_B, Q_C) \in \mathcal{Q}$.

Suppose for contradiction that the minimal complete DFA for $(L(A_m) \cap L(B_n)) \cdot L(C_p)$ has size $U(m, n, p) = |\mathcal{A}_1|$. Then:
1. **Every** state of $\mathcal{A}_1$ (in particular, every state of $\mathcal{Q}$) is reachable from $s_0$ in $\mathcal{R}$; and
2. **All** states of $\mathcal{A}_1$ (in particular, all states of $\mathcal{Q}$) are pairwise Myhill–Nerode inequivalent in $\mathcal{R}$.

We derive a contradiction in two exhaustive cases.

#### Case 1: Both $a$ and $b$ act as bijections (permutations) on $Q_C$.
Then $Q_C \cdot \sigma = Q_C$ for every $\sigma \in \{a, b\}$. Consequently, for every state $(i, j, Q_C) \in \mathcal{Q}$ and every $\sigma \in \{a, b\}$, the third coordinate of $(i, j, Q_C) \cdot \sigma$ is either $Q_C$ or $Q_C \cup \{i_C\} = Q_C$, so $\mathcal{Q}$ is closed under all transitions of $\Sigma$. Moreover, since $F_C \neq \emptyset$, we have $Q_C \cap F_C \neq \emptyset$, so $\mathcal{Q} \subseteq \mathcal{F}$. Therefore, for every $q \in \mathcal{Q}$ and every $w \in \Sigma^*$, we have $q \cdot w \in \mathcal{Q} \subseteq \mathcal{F}$. Since $|\mathcal{Q}| = mn \ge 4 \ge 2$, any two distinct states in $\mathcal{Q}$ accept the exact same language $\Sigma^*$ and are therefore equivalent, contradicting (2).

#### Case 2: At least one letter in $\{a, b\}$ is not a bijection on $Q_C$.
By symmetry between $a$ and $b$, assume $b$ is not a bijection on $Q_C$, so $|Q_C \cdot b| \le p - 1$.

**Claim (Unique entry into $\mathcal{Q}$).** *For every letter $\sigma \in \{a, b\}$ that is not a bijection on $Q_C$, and every state $s = (i', j', S') \in \mathcal{A}_1$, if $s \cdot \sigma \in \mathcal{Q}$, then $s \cdot \sigma = q^*$.*

*Proof of Claim.* Write $s \cdot \sigma = (i, j, S)$. If $(i, j) \neq (f_A, f_B)$, then $S = S' \cdot \sigma \subseteq Q_C \cdot \sigma$, so $|S| \le |Q_C \cdot \sigma| \le p - 1 < p$, whence $s \cdot \sigma \notin \mathcal{Q}$. Thus $s \cdot \sigma \in \mathcal{Q}$ forces $(i, j) = (f_A, f_B)$ and $S = Q_C$, i.e., $s \cdot \sigma = q^*$. $\square$

Also observe that because $p \ge 2$, the initial state $s_0$ has third coordinate of size at most $|\{i_C\}| = 1 < p$, so **$s_0 \notin \mathcal{Q}$**.

- **Subcase 2a: $a$ is also not a bijection on $Q_C$.**
  Take any reachable state $q \in \mathcal{Q}$. Since $s_0 \notin \mathcal{Q}$, the shortest path from $s_0$ to $q$ has length at least $1$; let its last transition be $s \xrightarrow{\sigma} q$ ($\sigma \in \{a, b\}$). By the Claim, $q = q^*$. Hence $|\mathcal{Q} \cap \mathrm{Reach}(\mathcal{R})| \le 1 < 4 \le mn = |\mathcal{Q}|$, contradicting (1).

- **Subcase 2b: $a$ is a bijection on $Q_C$.**
  First, observe that every transition entering $\mathcal{Q}$ from $\mathcal{A}_1 \setminus \mathcal{Q}$ lands at $q^*$:
  - for $\sigma = b$, this is immediate from the Claim;
  - for $\sigma = a$, let $s = (i', j', S') \in \mathcal{A}_1 \setminus \mathcal{Q}$ satisfy $s \cdot a = (i, j, Q_C) \in \mathcal{Q}$. Since $s \notin \mathcal{Q}$, we have $|S'| \le p - 1$. Because $a$ is a bijection on $Q_C$, we have $|S' \cdot a| = |S'| \le p - 1 < p$. Thus $S' \cdot a \neq Q_C$, so obtaining $Q_C$ requires inserting $i_C$, which forces $(i, j) = (f_A, f_B)$ and hence $s \cdot a = q^*$.

  Now take **any** state $q \in \mathcal{Q}$. By (1), $q$ is reachable from $s_0$. Since $s_0 \notin \mathcal{Q}$, consider a path from $s_0$ to $q$ and let $q'$ be the **last** vertex on this path reached by a transition from $\mathcal{A}_1 \setminus \mathcal{Q}$ into $\mathcal{Q}$. By the observation above, $q' = q^*$, and the remaining suffix of the path from $q^*$ to $q$ lies entirely inside $\mathcal{Q}$. Choose such a suffix $w \in \{a, b\}^*$ of **minimum length**. If $w$ contains the letter $b$, write $w = u b v$ with $u, v \in \{a, b\}^*$. Since $q^* \cdot u \in \mathcal{Q}$ and $(q^* \cdot u) \cdot b \in \mathcal{Q}$, the Claim gives $(q^* \cdot u) \cdot b = q^*$, so $v$ is a strictly shorter word in $\{a, b\}^*$ mapping $q^*$ to $q$ while staying inside $\mathcal{Q}$, contradicting minimality! Therefore $w \in a^*$.

  Consequently, $\mathcal{Q} = \{q^* \cdot a^t : t \ge 0\}$. Projecting onto the first two coordinates, define $f_a : Q_A \times Q_B \to Q_A \times Q_B$ by $f_a(i, j) := (i \cdot a, j \cdot a)$. Then
  $$Q_A \times Q_B = \{f_a^t(f_A, f_B) : t \ge 0\}.$$
  Define $\alpha : Q_A \to Q_A$ by $\alpha(i) := i \cdot a$ and $\beta : Q_B \to Q_B$ by $\beta(j) := j \cdot a$, so $f_a^t(f_A, f_B) = (\alpha^t(f_A), \beta^t(f_B))$ for all $t \ge 0$. Since $Q_A$ and $Q_B$ are finite, let $t_A \ge 0, L_A \ge 1$ be the minimal preperiod and period of the sequence $(\alpha^t(f_A))_{t \ge 0}$ (so $\alpha^{t + L_A}(f_A) = \alpha^t(f_A)$ for all $t \ge t_A$, and the $t_A + L_A$ elements $\alpha^0(f_A), \dots, \alpha^{t_A + L_A - 1}(f_A)$ are pairwise distinct, giving $t_A + L_A \le |Q_A| = m$). Analogously, let $t_B \ge 0, L_B \ge 1$ be the minimal preperiod and period of $(\beta^t(f_B))_{t \ge 0}$, with $t_B + L_B \le |Q_B| = n$.

  Set $T_0 := \max(t_A, t_B)$ and $L := \operatorname{lcm}(L_A, L_B)$. For every $t \ge T_0$, both $\alpha^{t + L}(f_A) = \alpha^t(f_A)$ and $\beta^{t + L}(f_B) = \beta^t(f_B)$ hold, so $f_a^{t + L}(f_A, f_B) = f_a^t(f_A, f_B)$. Hence $\{f_a^t(f_A, f_B) : t \ge 0\} = \{f_a^t(f_A, f_B) : 0 \le t < T_0 + L\}$, which gives
  $$mn = \bigl|\{f_a^t(f_A, f_B) : t \ge 0\}\bigr| \le T_0 + L = T_0 + \frac{L_A L_B}{\gcd(L_A, L_B)} \le T_0 + L_A L_B.$$
  By symmetry between $A_m$ and $B_n$, assume $T_0 = t_A$. Since $L_A \le m - t_A$ and $L_B \le n$, we obtain
  $$mn \le t_A + (m - t_A)\,n = mn - t_A\,(n - 1).$$
  Because $n \ge 2$ implies $n - 1 \ge 1$, this forces $t_A = 0$, hence $T_0 = 0$ and $t_B = 0$ as well. Every inequality above must therefore be an equality: $L_A = m$, $L_B = n$, and $\gcd(m, n) = \gcd(L_A, L_B) = 1$, contradicting the hypothesis $\gcd(m, n) > 1$. $\square$

---

## 3. Proposition 2 (Sharpness of the Hypothesis $\gcd(m, n) > 1$)

The condition $\gcd(m, n) > 1$ in Theorem 1 is **strictly necessary** (not an artifact of the proof): for coprime $(m, n)$, a 2-letter Brzozowski witness achieves the exact upper bound $U(m, n, p) = (mn - 1)2^p + 2^{p - 1}$.

**Proposition 2.** Over the binary alphabet $\Sigma = \{a, b\}$, consider the Brzozowski DFAs
- $A_m = (\Sigma, Q_m, 0, \{m - 1\}, \cdot)$ with $a = (0, 1, \dots, m - 1)$ and $b = (0, 1)$,
- $B_n = (\Sigma, Q_n, 0, \{n - 1\}, \cdot)$ with $a = (0, 1, \dots, n - 1)$ and $b = (0, 1)$,
- $C_p = (\Sigma, Q_p, 0, \{p - 1\}, \cdot)$ with $a = (0, 1, \dots, p - 1)$ and $b = \binom{1}{0}$ (mapping $1 \mapsto 0$ and fixing all other states).

Then for $(m, n, p) = (3, 4, 3)$ (and indeed for every triple in $\{(2,3,2), (2,3,3), (2,3,6), (3,4,2), (3,4,3), (3,4,4), (3,4,6), (3,5,3), (3,5,5), (4,5,2), (4,5,4), (4,5,5), (3,7,3)\}$), the minimal complete DFA for $(L(A_m) \cap L(B_n)) \cdot L(C_p)$ has exact size $U(m, n, p)$ (e.g., $92/92$ at $(3, 4, 3)$, $184/184$ at $(3, 4, 4)$, $116/116$ at $(3, 5, 3)$, $312/312$ at $(4, 5, 4)$, $736/736$ at $(3, 4, 6)$).

*(Proof: verified directly by exact BFS reachability and exact Moore partition-refinement minimization in `verify.py`, Suite 3. Notice in particular that $a$ induces a single $mn$-cycle on $Q_m \times Q_n$ and $b^2$ induces $(\mathrm{id}_{Q_m}, \mathrm{id}_{Q_n}, \binom{1}{0})$.)*

### Remark (Exhaustive Check on Small Non-Coprime Triples)
For completeness, `verify.py` (Suite 4) exhaustively checks all $4^6 = 4{,}096$ canonical 2-letter Brzozowski triples at $(3, 3, 3)$ (maximum minimal size `62 < 68`), and checks the 3-letter witness $A_m = (a:(0\dots m-1), b:(0,1), c:\mathrm{id})$, $B_n = (a:(0,1), b:(0\dots n-1), c:\mathrm{id})$, $C_p = (a:(0\dots p-1), b:\mathrm{id}, c:\binom{1}{0})$ attaining exact `68/68` at $(3, 3, 3)$ and `124/124` at $(4, 4, 3)$ (matching Theorem at `arXiv:1707.03174v1` line 1888).

---

## 4. Scope and Open Questions

- **Settled completely:** The optimal alphabet size for universal witnesses of $(A \cap B) \cdot C$ over all $m, n, p \ge 3$ is **$3$**, even over arbitrary (non-Brzozowski) complete DFAs (Theorem 1 proves failure for every $(m, n, p)$ with $m, n, p \ge 2$ and $\gcd(m, n) > 1$, matching `1707.03174`'s 3-letter Brzozowski witness).
- **Explicitly excluded / left open:**
  1. Whether the 2-letter triple of Proposition 2 attains $U(m, n, p)$ for **every** coprime pair $(m, n)$ with $m, n \ge 2$ and **every** $p \ge 2$.
  2. Alphabet optimality for the remaining operations in `1707.03174`: $(A \cup B) \cdot C$, $(A \oplus B) \cdot C$, $A \cdot (B \cup C)$, and $A \cdot (B \cap C)$ (while $A \cdot (B \oplus C)$ for Brzozowski witnesses is settled at $4$ letters in `targets/caron-1707.03174-abxorc-4letters`, Report `#452`, and $A \circ B \circ C$ and $(A \cdot B) \circ C$ already have 2-letter witnesses, trivially optimal since unary DFAs cannot reach the bounds).
