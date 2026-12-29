# Settlement: Parameterized Control Complexity in Fallback Voting (Erdélyi & Fellows, arXiv:1004.3659 §4)

## Problem Statement (Verbatim from `1004.3659v1`, `main.tex`, §4 Conclusions and Open Questions)

In fallback voting (FV, Brams–Sanver 2009; Definition 2.1 of `1004.3659v1`), an election is $(C, V)$ where each voter $v \in V$ submits an approved subset $S_v \subseteq C$ together with a strict linear ordering $\succ_v$ of $S_v$ (and disapproves $C \setminus S_v$, unranked). For $c \in C$ and $i \ge 1$, $\mathrm{score}_{(C,V)}^i(c)$ is the number of voters $v \in V$ with $c \in S_v$ ranked in position $1, \dots, i$ (writing $\mathrm{pos}_v(c) \in \{1, \dots, |S_v|\}$ if $c \in S_v$, and $+\infty$ otherwise), and $\mathrm{score}_{(C,V)}(c) = |\{v \in V : c \in S_v\}|$.

Winner determination (unique-winner model, as specified in `1004.3659v1` §2.1):
1. At levels $i = 1, 2, \dots, |C|$ in order, if at least one candidate satisfies $\mathrm{score}_{(C,V)}^i(c) > |V|/2$ (i.e., $2\,\mathrm{score}_{(C,V)}^i(c) \ge |V| + 1$), the procedure stops and the level-$i$ FV winners are the candidates achieving the maximum level-$i$ score among those exceeding $|V|/2$ (equivalently, among all of $C$).
2. If no level $i \le |C|$ has such a candidate (the *approval fallback* step, "Step 4"), the FV winners are all candidates maximizing $\mathrm{score}_{(C,V)}(c)$.

Note: When $|V| = 0$ and $|C| \ge 1$, all candidates tie with score $0$, so $c \in C$ is the unique winner iff $|C| = 1$.

The paper asks two open questions in §4 (p. 11–12):
- **Q1 (Candidate control by $(k, n)$):** *"We have shown that all four problems of constructive and destructive control by adding or deleting candidates are hard for $\mathrm{W}[2]$. What is the complexity when the parameter is both the amount of action and the number of voters?"* (Here $k$ is the budget on added/deleted candidates, $n = |V|$ is the number of voters, and we write FV-CCAC, FV-DCAC, FV-CCDC, FV-DCDC in the unique-winner model, where the designated candidate $c \in C$ cannot be deleted in CCDC/DCDC and $C \cap D = \emptyset$ in CCAC/DCAC.)
- **Q2 (Voter control by $(k, m)$):** *"We have also shown that both constructive control by adding and deleting voters are hard for $\mathrm{W}[2]$, and that both destructive control by adding and deleting voters are in FPT. What is the complexity of constructive control parameterized by both the amount of action and the number of candidates?"* (Here $k$ is the budget on added/deleted voters and $m = |C|$ is the number of candidates: FV-CCAV, FV-CCDV.)

## Complete Resolution

| Problem | Parameter | Complexity | Method |
|---|---|---|---|
| **FV-CCAC** | $(k, n)$ | **$\mathrm{W}[1]$-complete** | Hardness: FPT-reduction from $k$-Multicolored Clique ($k' = \binom{k+1}{2}$, $n = k^2 + 9k - 7$). Membership: FPT many-one reduction to $k$-Multicolored Clique. |
| **FV-DCAC** | $(k, n)$ | **$\mathrm{FPT}$** (in fact $\mathrm{FPT}(n)$) | Guess $(i, b)$, classify $D$ into $\le 3^n$ types w.r.t. $(c, b)$; bounded enumeration ($\mathrm{FPT}(k,n)$) or ILP via Lenstra ($\mathrm{FPT}(n)$). |
| **FV-CCDC** | $(k, n)$ | **$\mathrm{FPT}$** | Mandatory deletion loop + boundary set $B$ of size $\le (2k+1)n$ + $\le 2^n$ signatures outside $B$. |
| **FV-DCDC** | $(k, n)$ | **$\mathrm{FPT}$** (in fact $\mathrm{FPT}(n)$) | Guess $(i, b)$, classify $C \setminus \{c,b\}$ into $\le 3^n$ types w.r.t. $(c, b)$; bounded enumeration ($\mathrm{FPT}(k,n)$) or ILP via Lenstra ($\mathrm{FPT}(n)$). |
| **FV-CCAV** | $(k, m)$ | **$\mathrm{FPT}$** (in fact $\mathrm{FPT}(m)$) | Ballot-type ILP with $T(m) = \sum_{t=0}^m \frac{m!}{(m-t)!} \le 3\,m!$ variables, solved by Lenstra (1983). |
| **FV-CCDV** | $(k, m)$ | **$\mathrm{FPT}$** (in fact $\mathrm{FPT}(m)$) | Ballot-type ILP with $T(m) \le 3\,m!$ variables, solved by Lenstra (1983). |

Note that since we establish $\mathrm{W}[1]$-completeness for FV-CCAC and $\mathrm{FPT}$ for the other five problems, **both** open questions are completely answered for all six problems. (In fact, for FV-CCAC the joint parameter $(k', n)$ is bounded by a quadratic function of $k$, so FV-CCAC is $\mathrm{W}[1]$-complete parameterized by $k + n$ as well; note also that FV-CCAC is in $\mathrm{XP}(n)$ by guessing thresholds $T_1, \dots, T_n \in D \cup \{-\infty\}$.)

---

## Proof of Part 1: FV-CCAC$(k, n)$ is $\mathrm{W}[1]$-Complete

### Lemma 1.1 (Exact Level-$i$ Characterization)
Let $(C, V)$ be an FV election with $n = |V| \ge 1$ and $c \in C$. Candidate $c$ is the unique FV winner of $(C, V)$ if and only if either:
- **(Level $i$)** There exists $i \in \{1, \dots, |C|\}$ such that:
  1. $2\,\mathrm{score}^{i-1}_{(C,V)}(x) \le n$ for every $x \in C$ (with $\mathrm{score}^0 := 0$),
  2. $2\,\mathrm{score}^i_{(C,V)}(c) \ge n + 1$, and
  3. $\mathrm{score}^i_{(C,V)}(x) \le \mathrm{score}^i_{(C,V)}(c) - 1$ for every $x \in C \setminus \{c\}$; or
- **(Step 4)** $2\,\mathrm{score}_{(C,V)}(x) \le n$ for every $x \in C$, and $\mathrm{score}_{(C,V)}(x) \le \mathrm{score}_{(C,V)}(c) - 1$ for every $x \in C \setminus \{c\}$.

*Proof.* Because $\mathrm{score}^\ell_{(C,V)}(x)$ is non-decreasing in $\ell$ and equals $\mathrm{score}_{(C,V)}(x)$ for $\ell = |C|$, condition (1) holds iff no candidate achieves strict majority at any level $\ell \in \{1, \dots, i-1\}$. Condition (2) then says $i$ is the stopping level and $c$ achieves strict majority at level $i$. At stopping level $i$, if $c$ is the only candidate with $> n/2$, every $x \ne c$ has $\mathrm{score}^i(x) \le n/2 < \mathrm{score}^i(c)$, so (3) holds; if multiple candidates have $> n/2$, $c$ is the unique winner iff $c$ has strictly highest level-$i$ score, which is (3). Conversely, (3) rules out ties and higher scores from all $x \ne c$. The Step 4 equivalence is immediate since no level $\ell \le |C|$ triggers iff $2\,\mathrm{score}(x) \le n$ for all $x \in C$. $\square$

### Theorem 1.2 ($\mathrm{W}[1]$-Hardness of FV-CCAC parameterized by $(k, n)$)
We give a polynomial-time parameterized reduction from **$k$-Multicolored Clique** (which is $\mathrm{W}[1]$-complete parameterized by $k$; Pietrzak 2003, Fellows–Hermelin–Rosamond–Vialette 2009).

**Input:** An integer $k \ge 2$ and a $k$-partite simple undirected graph $G = (V_1 \sqcup \dots \sqcup V_k, E)$ with no edges inside any part $V_a$. (If $k = 1$, solve trivially in polynomial time.) We ask whether there exist $v_1 \in V_1, \dots, v_k \in V_k$ such that $v_a v_b \in E$ for all $1 \le a < b \le k$.

For each $a \in \{1, \dots, k\}$, assign distinct integer labels $\mathrm{lbl}(u) \in \{1, \dots, |V_a|\}$ to the vertices $u \in V_a$. For each $1 \le a < b \le k$, let $E_{a,b} = \{(u, w) : u \in V_a, w \in V_b, uw \in E\}$.

**Parameters and candidate sets:**
- $k' = k + \binom{k}{2} = \frac{k(k+1)}{2}$ (budget of added candidates). Note $k' \ge 3$ for $k \ge 2$.
- $A = k' + 4(k - 1)$, $n = 2A + 1 = k^2 + 9k - 7$ (number of voters; strict majority is $A + 1$). Note $A \ge 7$ for all $k \ge 2$.
- $i = 2k' + 1$ (target winning level).
- **Partition of spoiler set $D$:** Let $X_1, \dots, X_{k'}$ enumerate the $k'$ disjoint sets $V_1, \dots, V_k$ and $E_{a,b}$ ($1 \le a < b \le k$), with $X_r = V_r$ for $r = 1, \dots, k$. Set $D = \bigsqcup_{r=1}^{k'} X_r$. We write $E_{\mathrm{all}} = \bigsqcup_{1 \le a < b \le k} E_{a,b}$.
- **Qualified candidate set $C$:** Contains the designated candidate $c$, $k'$ enforcement candidates $e_1, \dots, e_{k'}$, and fresh dummy candidates $g$ (each dummy appears in exactly one voter's approved list, so $\mathrm{score}(g) = 1 \le A$).

**Voters ($2A + 1$ total):**
1. **Anchor voters $u_1, \dots, u_{A-1}$** ($A - 1$ voters): approve $c \succ e_1 \succ \dots \succ e_{k'} \succ E_{\mathrm{all}}$ (arbitrary fixed order on $E_{\mathrm{all}}$), disapprove all $V_a$ and all dummies.
2. **Anchor voter $u_A$** ($1$ voter): approves $c \succ e_1 \succ \dots \succ e_{k'}$, disapproves all of $D$ and all dummies.
3. **Target voter $w_c$** ($1$ voter): approves $(i - 1 \text{ fresh dummies}) \succ c$, disapproves all other candidates.
4. **Group-enforcement voters $q_1, \dots, q_{k'}$** ($k'$ voters): for each $r \in \{1, \dots, k'\}$, $q_r$ approves $(i - 1 \text{ fresh dummies}) \succ X_r \succ e_r$ (arbitrary fixed order on $X_r$), disapproves all other candidates.
5. **First-endpoint consistency voters $\alpha_a, \beta_a$** ($2(k - 1)$ voters, for $a \in \{1, \dots, k - 1\}$): let $G_a = V_a \cup \bigcup_{b = a+1}^k E_{a,b}$. Define the first endpoint $\mathrm{fst}(x) = u$ for $x = u \in V_a$ and $\mathrm{fst}(x) = u$ for $x = (u, w) \in E_{a,b}$.
   - $\alpha_a$ approves $(i - 1 \text{ fresh dummies}) \succ G_a$, ordering $G_a$ by $\mathrm{lbl}(\mathrm{fst}(x))$ **ascending**, breaking ties by placing $V_a$ strictly **before** all $E_{a,b}$ (and arbitrarily among $E_{a,b}$ with the same $\mathrm{fst}$).
   - $\beta_a$ approves $(i - 1 \text{ fresh dummies}) \succ G_a$, ordering $G_a$ by $\mathrm{lbl}(\mathrm{fst}(x))$ **descending**, breaking ties by placing $V_a$ strictly **before** all $E_{a,b}$ (and arbitrarily among $E_{a,b}$ with the same $\mathrm{fst}$).
6. **Second-endpoint consistency voters $\gamma_b, \delta_b$** ($2(k - 1)$ voters, for $b \in \{2, \dots, k\}$): let $H_b = V_b \cup \bigcup_{a = 1}^{b-1} E_{a,b}$. Define the second endpoint $\mathrm{snd}(x) = w$ for $x = w \in V_b$ and $\mathrm{snd}(x) = w$ for $x = (u, w) \in E_{a,b}$.
   - $\gamma_b$ approves $(i - 1 \text{ fresh dummies}) \succ H_b$, ordering $H_b$ by $\mathrm{lbl}(\mathrm{snd}(x))$ **ascending**, breaking ties by placing $V_b$ strictly **before** all $E_{a,b}$.
   - $\delta_b$ approves $(i - 1 \text{ fresh dummies}) \succ H_b$, ordering $H_b$ by $\mathrm{lbl}(\mathrm{snd}(x))$ **descending**, breaking ties by placing $V_b$ strictly **before** all $E_{a,b}$.

Total voter count: $(A - 1) + 1 + 1 + k' + 2(k - 1) + 2(k - 1) = A + 1 + A = 2A + 1 = n$. Clearly $C \cap D = \emptyset$, $c \in C$, $k' \ge 1$, the joint parameter $(k', n) = (\frac{k(k+1)}{2}, k^2 + 9k - 7)$ depends only on $k$, and the construction runs in time polynomial in $|V(G)| + |E(G)| + k$.

**($\Rightarrow$) Forward direction:**
Suppose $\{v_1, \dots, v_k\}$ ($v_a \in V_a$) is a $k$-clique in $G$. Set $D' = \{v_1, \dots, v_k\} \cup \{(v_a, v_b) : 1 \le a < b \le k\} \subseteq D$. Then $|D'| = k'$, $|D' \cap X_r| = 1$ for every $r \in \{1, \dots, k'\}$, and $|D' \cap E_{\mathrm{all}}| = \binom{k}{2} \le k'$. We verify Lemma 1.1 at level $i = 2k' + 1$ in $(C \cup D', V)$:
- **Candidate $c$:** appears at position $1$ in $u_1, \dots, u_A$ ($A$ voters), at position $i$ in $w_c$ ($1$ voter), and is disapproved elsewhere. Thus $\mathrm{score}^{i-1}(c) = A$ and $\mathrm{score}^i(c) = A + 1$.
- **Dummies $g$:** each appears in only $1$ voter, so $\mathrm{score}^{i-1}(g) \le \mathrm{score}^i(g) \le 1 < A$.
- **Enforcement candidates $e_r$ ($r = 1, \dots, k'$):** appear at position $\le k' + 1 < i - 1$ in $u_1, \dots, u_A$ ($A$ voters), at position $i + |D' \cap X_r| = i + 1 > i$ in $q_r$, and are disapproved elsewhere. Thus $\mathrm{score}^{i-1}(e_r) = \mathrm{score}^i(e_r) = A$.
- **Vertex spoilers $v_a \in D'$:** appear in at most $5$ voters total ($q_a$, possibly $\alpha_a, \beta_a$, possibly $\gamma_a, \delta_a$). Since $A \ge 7$, $\mathrm{score}^{i-1}(v_a) \le \mathrm{score}^i(v_a) \le 5 < A$.
- **Edge spoilers $e_{a,b} = (v_a, v_b) \in D'$:**
  - In $u_1, \dots, u_{A-1}$ ($A - 1$ voters): exactly $k' + 1$ candidates from $C$ ($c, e_1, \dots, e_{k'}$) and at most $k' - 1$ other elements of $D' \cap E_{\mathrm{all}}$ precede $e_{a,b}$, so $\mathrm{pos}_{u_t}(e_{a,b}) \le (k' + 1) + (k' - 1) = 2k' = i - 1$. Thus these $A - 1$ voters give $e_{a,b}$ score $A - 1$ at both levels $i - 1$ and $i$.
  - In $q_r$ (where $X_r = E_{a,b}$): $e_{a,b}$ is the unique element of $D' \cap X_r$, so $\mathrm{pos}_{q_r}(e_{a,b}) = i$ (score $0$ at level $i - 1$, score $1$ at level $i$).
  - In $\alpha_a, \beta_a$: $D' \cap G_a = \{v_a\} \cup \{(v_a, v_{b'}) : b' > a\}$. Every element of $D' \cap G_a$ has the same $\mathrm{fst} = v_a$, and the tie-break places $v_a$ strictly first in both $\alpha_a$ and $\beta_a$. Hence $\mathrm{pos}_{\alpha_a}(e_{a,b}) \ge i + 1$ and $\mathrm{pos}_{\beta_a}(e_{a,b}) \ge i + 1$ (score $0$ at level $i$).
  - In $\gamma_b, \delta_b$: symmetrically, every element of $D' \cap H_b$ has $\mathrm{snd} = v_b$, and $v_b$ is strictly first in both $\gamma_b$ and $\delta_b$, so $\mathrm{pos}_{\gamma_b}(e_{a,b}) \ge i + 1$ and $\mathrm{pos}_{\delta_b}(e_{a,b}) \ge i + 1$ (score $0$ at level $i$).
  - Disapproved in all other voters. Thus $\mathrm{score}^{i-1}(e_{a,b}) = A - 1 \le A$ and $\mathrm{score}^i(e_{a,b}) = A$.

Hence $2\,\mathrm{score}^{i-1}(x) \le 2A < n$ for all $x \in C \cup D'$, $\mathrm{score}^i(c) = A + 1 > n/2$, and $\mathrm{score}^i(x) \le A = \mathrm{score}^i(c) - 1$ for all $x \ne c$. By Lemma 1.1, $c$ is the unique FV winner of $(C \cup D', V)$.

**($\Leftarrow$) Backward direction:**
Suppose $D' \subseteq D$ with $|D'| \le k'$ makes $c$ the unique FV winner of $(C \cup D', V)$.
1. Since $c$ is approved by $A + 1$ voters ($u_1, \dots, u_A, w_c$), $\mathrm{score}(c) = A + 1 > n/2$, so Step 4 cannot trigger; $c$ must win uniquely at some level $\ell^* \le |C \cup D'|$.
2. In $w_c$, $c$ is preceded by exactly $i - 1$ dummies (and no candidates of $D$), so $\mathrm{pos}_{w_c}(c) = i$ unconditionally. In all other voters except $u_1, \dots, u_A$, $c$ is disapproved. Thus $\mathrm{score}^{i-1}(c) = A < n/2$, which forces $\ell^* \ge i$ and $\mathrm{score}^{\ell^*}(c) = A + 1$.
3. By Lemma 1.1(3), every $e_r$ ($r = 1, \dots, k'$) must satisfy $\mathrm{score}^{\ell^*}(e_r) \le A$. In $u_1, \dots, u_A$, $e_r$ appears at position $r + 1 \le k' + 1 < i \le \ell^*$ (no candidates of $D$ precede $e_r$ in $u_1, \dots, u_A$), contributing $A$ points at level $\ell^*$. Therefore $e_r$ must NOT appear in the top $\ell^*$ positions of $q_r$. In $q_r$, $e_r$ is preceded by $i - 1$ dummies and $D' \cap X_r$, so $\mathrm{pos}_{q_r}(e_r) = i + |D' \cap X_r| > \ell^*$, i.e., $|D' \cap X_r| \ge \ell^* - i + 1$ for every $r \in \{1, \dots, k'\}$.
4. Summing over all $r \in \{1, \dots, k'\}$ (since $X_1, \dots, X_{k'}$ partition $D$):
   $$k' \ge |D'| = \sum_{r=1}^{k'} |D' \cap X_r| \ge k'(\ell^* - i + 1) \ge k'$$
   (using $\ell^* \ge i$). Therefore equality holds throughout: $\ell^* = i$ and $|D' \cap X_r| = 1$ for every $r \in \{1, \dots, k'\}$.
5. Write $D' \cap V_a = \{v_a\}$ for $a \in \{1, \dots, k\}$ and $D' \cap E_{a,b} = \{e_{a,b}\}$ with $e_{a,b} = (u_{a,b}, w_{a,b}) \in E_{a,b}$ for $1 \le a < b \le k$.
6. Fix any $a \in \{1, \dots, k - 1\}$. In $u_1, \dots, u_{A-1}$, every $e_{a,b} \in D' \cap E_{\mathrm{all}}$ sits at position $\le (k' + 1) + (k' - 1) = 2k' = i - 1 < i$, contributing $A - 1$ points at level $i$. In $q_r$ (where $X_r = E_{a,b}$), $e_{a,b}$ is the unique element of $D' \cap X_r$, sitting at position $i$, contributing $+1$ point at level $i$. Thus every $e_{a,b}$ already has level-$i$ score at least $A$ from $\{u_1, \dots, u_{A-1}, q_r\}$.
   In voter $\alpha_a$, $D' \cap G_a = \{v_a\} \cup \{e_{a,b} : b > a\}$ is nonempty and sits immediately after $i - 1$ dummies, so its unique first element $x^*$ in $\alpha_a$ sits at position $i$ and receives $+1$ point from $\alpha_a$ at level $i$. If $x^* = e_{a,b}$ for some $b > a$, then $\mathrm{score}^i(e_{a,b}) \ge A + 1 = \mathrm{score}^i(c)$, contradicting Lemma 1.1(3). Hence $x^* = v_a$, so by definition of $\alpha_a$ (ascending $\mathrm{lbl}(\mathrm{fst})$, with $V_a$ before $E_{a,b}$), $\mathrm{lbl}(v_a) \le \mathrm{lbl}(u_{a,b})$ for all $b > a$.
   Applying the same argument to $\beta_a$ (descending $\mathrm{lbl}(\mathrm{fst})$) yields $\mathrm{lbl}(v_a) \ge \mathrm{lbl}(u_{a,b})$ for all $b > a$. Since labels on $V_a$ are injective, $u_{a,b} = v_a$ for all $1 \le a < b \le k$.
7. Symmetrically, for each $b \in \{2, \dots, k\}$, voters $\gamma_b$ and $\delta_b$ force $v_b$ to be the unique first element of $D' \cap H_b$ in both $\gamma_b$ and $\delta_b$, giving $\mathrm{lbl}(v_b) \le \mathrm{lbl}(w_{a,b})$ and $\mathrm{lbl}(v_b) \ge \mathrm{lbl}(w_{a,b})$, hence $w_{a,b} = v_b$ for all $1 \le a < b \le k$.
8. Therefore $(v_a, v_b) = e_{a,b} \in E_{a,b}$ (i.e., $v_a v_b \in E$) for all $1 \le a < b \le k$, so $\{v_1, \dots, v_k\}$ is a $k$-clique in $G$. $\square$

### Theorem 1.3 ($\mathrm{W}[1]$-Membership of FV-CCAC parameterized by $(k, n)$)
We give an FPT many-one reduction from FV-CCAC$(k, n)$ to $k$-Multicolored Clique.
Given $(C \cup D, V, c, k)$ with $n = |V|$:
- If $n = 0$: answer YES iff $|C| = 1$ (output a trivial YES/NO instance of $k$-Multicolored Clique; handle $k \le 1$ directly in polynomial time by testing all $\le |D| + 1$ subsets).
- Assume $n \ge 1$ and $k \ge 2$. First test Step 4 directly: adding spoilers never alters $\mathrm{score}(x)$ for any $x \in C$, so Step 4 succeeds with some $D' \subseteq D$ iff it already succeeds with $D' = \emptyset$ (check in $O(n(|C|))$ time; if YES, output $K_k$).
- Now iterate over all $k' \in \{0, 1, \dots, \min(k, |D|)\}$ (testing $k' \in \{0, 1\}$ directly in polynomial time; for $k' \ge 2$ proceed below) and all $i \in \{1, \dots, |C| + k'\}$.
  1. Let $\mathrm{pos}_j(x)$ be the position of $x$ in voter $j$'s approved list restricted to $C$ for $x \in C$, and for $d \in D$ set $\mathrm{pos}_j(d) = 1 + |\{x \in C : x \succ_j d\}|$ if $d \in S_j$ (and $+\infty$ otherwise). Notice that for any $x \in C$ and $d \in D$ with $x, d \in S_j$: $d \succ_j x \iff \mathrm{pos}_j(d) \le \mathrm{pos}_j(x)$.
  2. Define the boundary set $P = \{b \in C \setminus \{c\} : \exists j \in [n],\; i - k' \le \mathrm{pos}_j(b) \le i\}$. Then $|P| \le (k' + 1)n$. Every $b \in C \setminus (P \cup \{c\})$ satisfies, in every voter $j$, either $\mathrm{pos}_j(b) < i - k'$ (so after adding any $k'$ spoilers, $\mathrm{pos}'_j(b) \le i - 1$, contributing $+1$ to both $\mathrm{score}^{i-1}$ and $\mathrm{score}^i$) or $\mathrm{pos}_j(b) > i$ (contributing $0$ to both). Thus if any $b \in C \setminus (P \cup \{c\})$ has $2\,|\{j : \mathrm{pos}_j(b) < i - k'\}| > n$, discard this $(i, k')$. Otherwise, no $b \in C \setminus (P \cup \{c\})$ can exceed $n/2$ at level $i - 1$ or reach $\mathrm{score}^i(c) > n/2$ at level $i$.
  3. For each $d \in D$, define its bucket signature $\sigma(d) \in \{0, 1, \dots, k' + 2\}^n$ by:
     $$\sigma(d)_j = \begin{cases} 0 & \text{if } d \notin S_j \text{ or } \mathrm{pos}_j(d) > i, \\ k' + 2 & \text{if } \mathrm{pos}_j(d) < i - k', \\ i + 1 - \mathrm{pos}_j(d) & \text{if } i - k' \le \mathrm{pos}_j(d) \le i. \end{cases}$$
     Notice that for any $x \in C$ with $i - k' \le \mathrm{pos}_j(x) \le i$, $d \succ_j x \iff \sigma(d)_j \ge i + 1 - \mathrm{pos}_j(x)$, and for $d_1, d_2 \in D$ with $\sigma(d_1)_j > \sigma(d_2)_j \ge 1$, $d_1 \succ_j d_2$.
  4. Enumerate all tuples $\alpha = (i, k', \sigma_1, \dots, \sigma_{k'}, \pi_1, \dots, \pi_n)$ where $\sigma_t \in \{0, \dots, k' + 2\}^n$ and $\pi_j \in S_{k'}$ is a bijection $\{1, \dots, k'\} \to \{1, \dots, k'\}$ such that for every $j \in [n]$ and $t_1, t_2 \in [k']$, $\sigma_{t_1}(j) > \sigma_{t_2}(j) \implies \pi_j(t_1) < \pi_j(t_2)$.
     From $\alpha$ alone, the exact positions $\mathrm{pos}'_j(x)$ (capped to $\{< i, i, > i\}$) are completely determined for every $x \in \{c\} \cup P \cup \{d_1, \dots, d_{k'}\}$:
     - For $x \in \{c\} \cup P$: if $\mathrm{pos}_j(x) < i - k'$, always $\le i - 1$; if $\mathrm{pos}_j(x) > i$, always $> i$; otherwise $\mathrm{pos}'_j(x) = \mathrm{pos}_j(x) + |\{t : \sigma_t(j) \ge i + 1 - \mathrm{pos}_j(x)\}|$.
     - For $d_t$: if $\sigma_t(j) = 0$, always $> i$; if $\sigma_t(j) = k' + 2$, then $\mathrm{pos}'_j(d_t) \le (i - k' - 1) + (k' - 1) = i - 2 \le i - 1$; otherwise $\sigma_t(j) \in \{1, \dots, k' + 1\}$, and $\mathrm{pos}'_j(d_t) = (i + 1 - \sigma_t(j)) + |\{t' \ne t : \pi_j(t') < \pi_j(t)\}|$ (exact because consistency of $\pi_j$ with $\sigma_t(j)$ guarantees every $t'$ with $\sigma_{t'}(j) > \sigma_t(j)$ has $\pi_j(t') < \pi_j(t)$ and every $t'$ with $\sigma_{t'}(j) = 0$ has $\pi_j(t') > \pi_j(t)$).
     Keep $\alpha$ iff these exact scores satisfy Lemma 1.1(1)–(3) for level $i$.
  5. For each surviving $\alpha$, construct a $k'$-partite graph $H^{(\alpha)} = (U_1^{(\alpha)} \sqcup \dots \sqcup U_{k'}^{(\alpha)}, F^{(\alpha)})$ where $U_t^{(\alpha)} = \{(\alpha, t, d) : d \in D, \sigma(d) = \sigma_t\}$, with an edge between $(\alpha, t_1, d_1)$ and $(\alpha, t_2, d_2)$ ($t_1 \ne t_2$) iff $d_1 \ne d_2$ and for every $j \in [n]$ with $1 \le \sigma_{t_1}(j) = \sigma_{t_2}(j) \le k' + 1$, ($\pi_j(t_1) < \pi_j(t_2) \implies d_1 \succ_j d_2$) and ($\pi_j(t_2) < \pi_j(t_1) \implies d_2 \succ_j d_1$).
  6. Note that if $H^{(\alpha)}$ has a $k'$-clique $\{(\alpha, t, d_t)\}_{t=1}^{k'}$, then $d_1, \dots, d_{k'} \in D$ are distinct, realize $\sigma_t$ and (by consistency of $\pi_j$ with $\sigma_t$ and the edge condition on ties) realize the exact relative order $\pi_j$ on all elements with $1 \le \sigma_t(j) \le k' + 1$, so $D' = \{d_1, \dots, d_{k'}\}$ makes $c$ the unique winner at level $i$. Conversely, any valid $D'$ of size $k'$ induces a unique winning level $i$ (since Step 4 failed), an arbitrary numbering $d_1, \dots, d_{k'}$, signatures $\sigma_t = \sigma(d_t)$, and permutations $\pi_j$ sorting $D'$ by $\succ_j$ (breaking ties among $\sigma_t(j) = 0$ and among $\sigma_t(j) = k'+2$ arbitrarily), yielding a surviving $\alpha$ and a $k'$-clique in $H^{(\alpha)}$.
- Form the disjoint union $H = \bigsqcup_\alpha H^{(\alpha)}$ with $k$ color classes $W_1, \dots, W_k$: for each $\alpha$ with $k' \le k$, place $U_t^{(\alpha)}$ in $W_t$ ($t = 1, \dots, k'$), and if $k' < k$, add $k - k'$ fresh apex vertices $z_{\alpha, k'+1} \in W_{k'+1}, \dots, z_{\alpha, k} \in W_k$ adjacent to each other and to all vertices of $H^{(\alpha)}$ (with NO edges between distinct $\alpha \ne \alpha'$). Since $k' \ge 2$ and no edges cross between distinct $\alpha \ne \alpha'$, any $k$-clique in $H$ lies inside a single augmented $H^{(\alpha)}$ (if no surviving $\alpha$ exists, output $k$ empty parts). Total size is at most $(|C| + k) \cdot k \cdot (k + 3)^{kn} \cdot (k!)^n \cdot \mathrm{poly}(|C| + |D| + n)$, an FPT many-one reduction. $\square$

*(Remark: This also implies FV-CCAC$(k, n) \in \mathrm{XP}(n)$ via guessing the exact cutoff element $T_j \in D \cup \{-\infty\}$ in each voter $j$.)*

---

## Proof of Part 2: FV-CCDC$(k, n)$, FV-DCDC$(k, n)$, and FV-DCAC$(k, n)$ are in $\mathrm{FPT}$

Assume $n = |V| \ge 1$ (if $n = 0$, answer YES iff $|C| - 1 \le k$ for CCDC, $|C| \ge 2$ for DCDC, and $|C| \ge 2$ or ($k \ge 1$ and $|D| \ge 1$) for DCAC).

### Theorem 2.1 (FV-CCDC parameterized by $(k, n)$ is in $\mathrm{FPT}$)
Given $(C, V, c, k)$:
1. **Step 4:** Deleting candidates never changes $\mathrm{score}(x)$ for any surviving $x$. Let $M_4 = \{x \in C \setminus \{c\} : \mathrm{score}(x) \ge \mathrm{score}(c)\}$. Return YES if $2\,\mathrm{score}(c) \le n$, $|M_4| \le k$, and $2\,\mathrm{score}(x) \le n$ for every $x \in C \setminus M_4$ (since deleting $M_4$ leaves $c$ as unique Step 4 winner, and deleting any additional candidate only preserves both inequalities). Conversely, any solution achieving Step 4 must delete all of $M_4$, so $2\,\mathrm{score}(c) \le n$, $|M_4| \le k$, and every $x \in C \setminus M_4$ must satisfy $2\,\mathrm{score}(x) \le n$ (or else be deleted; in fact if some $x \in C \setminus M_4$ has $2\,\mathrm{score}(x) > n$, it has $\mathrm{score}(x) > n/2 \ge \mathrm{score}(c)$, contradicting $x \notin M_4$). So this check is an exact iff in $O(n|C|)$ time!
2. **Level $i \in \{1, \dots, |C|\}$:**
   - **Mandatory deletion loop:** Given current $(C_{\mathrm{cur}}, k_{\mathrm{cur}})$, recompute $\mathrm{pos}_j$ restricted to $C_{\mathrm{cur}}$, set $B = \{x \in C_{\mathrm{cur}} \setminus \{c\} : \exists j \in [n],\; i - k_{\mathrm{cur}} \le \mathrm{pos}_j(x) \le i + k_{\mathrm{cur}}\}$, and let $M = \{x \in C_{\mathrm{cur}} \setminus (B \cup \{c\}) : 2\,|\{j : \mathrm{pos}_j(x) < i - k_{\mathrm{cur}}\}| > n\}$. Any valid deletion set $D' \subseteq C_{\mathrm{cur}} \setminus \{c\}$ with $|D'| \le k_{\mathrm{cur}}$ achieving level $i$ must contain every $x \in M$, because deleting at most $k_{\mathrm{cur}}$ candidates can only decrease $\mathrm{pos}_j(x)$, keeping $\mathrm{pos}'_j(x) < i - k_{\mathrm{cur}} \le i - 1$ in $> n/2$ voters and violating Lemma 1.1(1). If $|M| > k_{\mathrm{cur}}$, reject this $i$; otherwise replace $(C_{\mathrm{cur}}, k_{\mathrm{cur}}) \leftarrow (C_{\mathrm{cur}} \setminus M, k_{\mathrm{cur}} - |M|)$ and repeat (at most $k$ iterations).
   - Once $M = \emptyset$, we have $|B| \le (2k_{\mathrm{cur}} + 1)n \le (2k + 1)n$. For every $x \in C_{\mathrm{cur}} \setminus (B \cup \{c\})$ and every $j \in [n]$, either $\mathrm{pos}_j(x) < i - k_{\mathrm{cur}}$ (so $\mathrm{pos}'_j(x) \le i - 1$ unconditionally) or $\mathrm{pos}_j(x) > i + k_{\mathrm{cur}}$ (so $\mathrm{pos}'_j(x) > i$ unconditionally); and since $M = \emptyset$, $2\,\mathrm{score}^i(x) \le n$ unconditionally (so $x$ neither violates Lemma 1.1(1) nor ties/beats $c$ once $\mathrm{score}^i(c) > n/2$).
   - Branch over all subsets $D_B \subseteq B$ with $|D_B| \le k_{\mathrm{cur}}$ (at most $\sum_{t=0}^{k} \binom{(2k+1)n}{t} \le ((2k+1)n + 1)^k$ choices).
   - Classify each $d \in C_{\mathrm{cur}} \setminus (B \cup \{c\})$ by its binary signature $s(d) \in \{0, 1\}^n$ where $s(d)_j = 1 \iff \mathrm{pos}_j(d) < i - k_{\mathrm{cur}}$. Let $\mathrm{cnt}(s)$ be the number of such candidates with signature $s$.
   - Enumerate all integer vectors $(x_s)_{s \in \{0,1\}^n}$ with $0 \le x_s \le \mathrm{cnt}(s)$ and $\sum_s x_s \le k_{\mathrm{cur}} - |D_B|$ (at most $(k + 1)^{2^n}$ vectors). For each vector, set $\mathrm{sh}_j = \sum_{s : s_j = 1} x_s$. For every $y \in \{c\} \cup (B \setminus D_B)$ and voter $j \in [n]$:
     - if $\mathrm{pos}_j(y) < i - k_{\mathrm{cur}}$, then $\mathrm{pos}'_j(y) \le i - 1$;
     - if $\mathrm{pos}_j(y) > i + k_{\mathrm{cur}}$, then $\mathrm{pos}'_j(y) > i$;
     - otherwise $\mathrm{pos}'_j(y) = \mathrm{pos}_j(y) - |\{d \in D_B : d \succ_j y\}| - \mathrm{sh}_j$ (exact because every $d \in C_{\mathrm{cur}} \setminus (B \cup \{c\})$ with $d \succ_j y$ satisfies $\mathrm{pos}_j(d) < \mathrm{pos}_j(y) \le i + k_{\mathrm{cur}}$, hence $\mathrm{pos}_j(d) < i - k_{\mathrm{cur}}$, i.e., $s(d)_j = 1$, and conversely every $d$ with $s(d)_j = 1$ satisfies $\mathrm{pos}_j(d) < i - k_{\mathrm{cur}} \le \mathrm{pos}_j(y)$, hence $d \succ_j y$).
   - Return YES iff Lemma 1.1(1)–(3) hold for $\{c\} \cup (B \setminus D_B)$ at level $i$.

Running time is $O\bigl(|C| \cdot ((2k+1)n + 1)^k \cdot (k+1)^{2^n} \cdot \mathrm{poly}(|C|, n)\bigr) = \mathrm{FPT}(k, n)$. *(Remark: if a winning level $i$ exceeds $|C \setminus D'|$, then $\mathrm{score}^{i-1}(x) = \mathrm{score}^i(x) = \mathrm{score}(x)$, so Lemma 1.1(1)–(2) cannot hold simultaneously for $c$; hence $i \le |C \setminus D'|$ is automatic.)* $\square$

### Lemma 2.2 (Exact Destructive Characterization)
Let $(C, V)$ be an FV election with $n = |V| \ge 1$ and $c \in C$. Candidate $c$ is **not** the unique FV winner of $(C, V)$ iff either:
- **(Level $i$)** There exist $i \in \{1, \dots, |C|\}$ and $b \in C \setminus \{c\}$ such that:
  1. $2\,\mathrm{score}^{i-1}_{(C,V)}(c) \le n$,
  2. $2\,\mathrm{score}^i_{(C,V)}(b) \ge n + 1$, and
  3. $\mathrm{score}^i_{(C,V)}(b) \ge \mathrm{score}^i_{(C,V)}(c)$; or
- **(Step 4)** $2\,\mathrm{score}_{(C,V)}(x) \le n$ for all $x \in C$, and there exists $b \in C \setminus \{c\}$ with $\mathrm{score}_{(C,V)}(b) \ge \mathrm{score}_{(C,V)}(c)$.

*Proof.* ($\Rightarrow$) If $c$ loses in Step 4, the Step 4 clause holds. Otherwise some stopping level $i^* \le |C|$ triggers. Since $c$ is not the unique winner at $i^*$, either $2\,\mathrm{score}^{i^*}(c) \le n$ (pick any $b$ achieving $> n/2$ at $i^*$; then (1)–(3) hold at $i = i^*$) or $2\,\mathrm{score}^{i^*}(c) \ge n + 1$ and some $b \ne c$ satisfies $\mathrm{score}^{i^*}(b) \ge \mathrm{score}^{i^*}(c)$ (then (1)–(3) hold at $i = i^*$, since no candidate exceeded $n/2$ at $i^* - 1$).
($\Leftarrow$) Step 4 clearly prevents $c$ from uniquely winning. If (1)–(3) hold for $(i, b)$, then by (2) the actual stopping level $i^*$ satisfies $i^* \le i$. If $i^* < i$, then $2\,\mathrm{score}^{i^*}(c) \le 2\,\mathrm{score}^{i-1}(c) \le n$ by (1), so $c$ cannot win at $i^*$. If $i^* = i$, then by (2)–(3) $b$ achieves $> n/2$ and at least ties $c$ at level $i$, so $c$ is not the unique winner. $\square$

### Theorem 2.3 (FV-DCDC and FV-DCAC parameterized by $(k, n)$ are in $\mathrm{FPT}$, indeed $\mathrm{FPT}(n)$)
- **FV-DCDC$(C, V, c, k)$:**
  - Step 4: let $M_4 = \{x \in C : 2\,\mathrm{score}(x) > n\}$. Step 4 succeeds iff $c \notin M_4$, $|M_4| \le k$, and there exists $b \in C \setminus (M_4 \cup \{c\})$ with $\mathrm{score}(b) \ge \mathrm{score}(c)$ ($O(n|C|)$ time; if some such $b$ exists, deleting $M_4$ achieves Step 4, and conversely any solution must delete all of $M_4$ and leave some $b \ne c$ with $\mathrm{score}(b) \ge \mathrm{score}(c)$).
  - Level $i \in \{1, \dots, |C|\}$ and $b \in C \setminus \{c\}$: classify each $d \in C \setminus \{c, b\}$ by its signature $s(d) \in \{0, 1\}^n \times \{0, 1\}^n$ where $s(d)_j = (\mathbf{1}[d \succ_j c],\; \mathbf{1}[d \succ_j b])$ (since $\succ_j$ is a linear order on $S_j$, at most $3$ pairs occur in each voter $j$, so at most $3^n$ distinct signatures exist).
  - Enumerate $(x_s)$ with $0 \le x_s \le \mathrm{cnt}(s)$ and $\sum_s x_s \le k$ (at most $(k+1)^{3^n}$ vectors) and check Lemma 2.2(1)–(3) using $\mathrm{pos}'_j(c) = \mathrm{pos}_j(c) - \sum_{s : s_{j,1}=1} x_s$ and $\mathrm{pos}'_j(b) = \mathrm{pos}_j(b) - \sum_{s : s_{j,2}=1} x_s$. Running time is $O(|C|^2 (k+1)^{3^n} \mathrm{poly}(|C|, n)) = \mathrm{FPT}(k, n)$.
  - *(Even $\mathrm{FPT}(n)$ without $k$: guess for each voter $j \in [n]$ which of the $3$ states $\mathrm{pos}'_j(c) \le i-1$, $= i$, $> i$ and $2$ states $\mathrm{pos}'_j(b) \le i$, $> i$ hold — at most $6^n$ choices — reducing Lemma 2.2(1)–(3) to a linear integer feasibility program in $\le 3^n$ variables, solvable in $O((3^n)^{O(3^n)} \mathrm{poly})$ time by Lenstra 1983.)*

- **FV-DCAC$(C \cup D, V, c, k)$:**
  - Step 4: check that $2\,\mathrm{score}(x) \le n$ for all $x \in C$; if so, return YES iff either some $b \in C \setminus \{c\}$ has $\mathrm{score}(b) \ge \mathrm{score}(c)$, or ($k \ge 1$ and some $b \in D$ has $\mathrm{score}(b) \ge \mathrm{score}(c)$ and $2\,\mathrm{score}(b) \le n$). ($O(n(|C| + |D|))$ time.)
  - Level $i$: the winning challenger $b$ belongs either to $C \setminus \{c\}$ (set $C_0 = C, D_0 = D, k_0 = k$), or to $D' \subseteq D$ (require $k \ge 1$; branch over all $b \in D$ and set $C_0 = C \cup \{b\}, D_0 = D \setminus \{b\}, k_0 = k - 1$).
  - Now $b, c \in C_0$ and we choose $D_0' \subseteq D_0$ of size $\le k_0$. For each $d \in D_0$, define $s(d)_j = (\mathbf{1}[d \succ_j c],\; \mathbf{1}[d \succ_j b])$ (at most $3$ values per voter, $\le 3^n$ signatures total; $\mathrm{pos}_j$ computed in $C_0$). Enumerate $(x_s)$ with $0 \le x_s \le \mathrm{cnt}(s)$ and $\sum_s x_s \le k_0$ (at most $(k+1)^{3^n}$ vectors), iterate $i \in \{1, \dots, |C_0| + k_0\}$, and check Lemma 2.2(1)–(3) using $\mathrm{pos}'_j(c) = \mathrm{pos}_j(c) + \sum_{s : s_{j,1}=1} x_s$ and $\mathrm{pos}'_j(b) = \mathrm{pos}_j(b) + \sum_{s : s_{j,2}=1} x_s$. Running time is $O((|C|+|D|)^2 (k+1)^{3^n} \mathrm{poly}(|C|+|D|, n)) = \mathrm{FPT}(k, n)$ (and again $\mathrm{FPT}(n)$ via guessing the $6^n$ voter-level states and solving an ILP in $\le 3^n$ variables by Lenstra 1983). $\square$

*(Remark: In both DCDC and DCAC, `d \succ_j c` means $d, c \in S_j$ and $d$ is ranked strictly above $c$ in voter $j$; if $c \notin S_j$, the first coordinate is $0$ regardless of $d$, and similarly for $b$.)*

---

## Proof of Part 3: FV-CCAV$(k, m)$ and FV-CCDV$(k, m)$ are in $\mathrm{FPT}$ (indeed $\mathrm{FPT}(m)$)

### Theorem 3.1 (FV-CCAV and FV-CCDV parameterized by $m = |C|$, hence by $(k, m)$, are in $\mathrm{FPT}$)
Let $m = |C|$. A fallback ballot over $C$ is an ordered list of distinct candidates from $C$ (its approved set $S_v$ in strict preference order). The total number of distinct ballot types is
$$T(m) = \sum_{t=0}^{m} \frac{m!}{(m - t)!} \le \lfloor e \cdot m! \rfloor \le 3\,m! \quad (m \ge 1).$$
Let $\mathcal{T}$ be the set of all $T(m)$ ballot types. For each type $\tau \in \mathcal{T}$, candidate $x \in C$, and level $\ell \in \{1, \dots, m\}$, let $a(\tau, x, \ell) \in \{0, 1\}$ indicate whether $x$ appears in the first $\ell$ positions of $\tau$.

For each $\tau \in \mathcal{T}$, let $n_\tau \in \mathbb{N}$ be the number of registered voters in $V$ casting ballot $\tau$, and (for CCAV) let $u_\tau \in \mathbb{N}$ be the number of unregistered voters in $W$ casting ballot $\tau$.

- **FV-CCAV$(C, V, W, c, k)$:** Introduce $p = T(m)$ integer variables $x_\tau$ ($\tau \in \mathcal{T}$) representing how many unregistered voters of type $\tau$ are added.
  - Domain and budget constraints: $0 \le x_\tau \le u_\tau$ for all $\tau \in \mathcal{T}$, and $\sum_{\tau \in \mathcal{T}} x_\tau \le k$.
  - Total voters expression (linear): $N' = |V| + \sum_{\tau \in \mathcal{T}} x_\tau$.
  - Score expression (linear): $S^\ell(x) = \sum_{\tau \in \mathcal{T}} a(\tau, x, \ell)(n_\tau + x_\tau)$ for $x \in C, \ell \in \{1, \dots, m\}$.
  - Handle $N' = 0$ directly (possible iff $|V| = 0$; then choosing $x = 0$ succeeds iff $m = 1$).
  - For $N' \ge 1$ (add the constraint $N' \ge 1$), iterate over the $m$ levels $i \in \{1, \dots, m\}$ and Step 4:
    - For level $i$: add $2\,S^\ell(x) \le N'$ for all $\ell \in \{1, \dots, i-1\}, x \in C$; $2\,S^i(c) \ge N' + 1$; and $S^i(x) \le S^i(c) - 1$ for all $x \in C \setminus \{c\}$ (exact by Lemma 1.1).
    - For Step 4: add $2\,S^m(x) \le N'$ for all $x \in C$; and $S^m(x) \le S^m(c) - 1$ for all $x \in C \setminus \{c\}$ (exact by Lemma 1.1, since $S^\ell(x) \le S^m(x)$).
  - Return YES iff at least one of these $m + 1$ ILPs (or the $N' = 0$ check) is feasible.

- **FV-CCDV$(C, V, c, k)$:** Identical, with $0 \le x_\tau \le n_\tau$ (number of registered voters of type $\tau$ deleted), $\sum_{\tau \in \mathcal{T}} x_\tau \le k$, $N' = |V| - \sum_{\tau \in \mathcal{T}} x_\tau$, and $S^\ell(x) = \sum_{\tau \in \mathcal{T}} a(\tau, x, \ell)(n_\tau - x_\tau)$ (handling $N' = 0$, possible iff $|V| \le k$, directly: YES iff $m = 1$, and adding $N' \ge 1$ to the $m + 1$ ILPs).

In every ILP instance, the number of integer variables is $p = T(m) \le 3\,m!$, the number of linear inequalities is $q = O(m^2 + T(m))$, and all coefficients lie in $\{-2, -1, 0, 1, 2\}$ with right-hand sides bounded by $|V| + |W| + k$. By Lenstra's theorem (1983; Kannan 1987), each ILP feasibility instance is decided in time $p^{O(p)} \cdot \mathrm{poly}(q, \log(|V| + |W| + k + 2))$, so FV-CCAV and FV-CCDV are both in $\mathrm{FPT}(m) \subseteq \mathrm{FPT}(k, m)$. $\square$

*(Prior-art context for Q2: Yongjie Yang, *Election Attacks with Few Candidates*, ECAI 2014, pp. 1131–1132, `arXiv:1405.6562v1`, established $\mathrm{FPT}(m)$ via $m!$-variable ILPs and Lenstra's theorem for all 22 standard control problems including CCAV/CCDV under **Bucklin** and generalized scoring rules, though not under fallback voting with truncated approval ballots.)*

---

## Verification Summary

`verify.py` (pure Python stdlib, zero floats, zero division, zero modulo, zero bit-ops, AST-self-audited) independently verifies:
1. Parameter bounds for FV-CCAC$(k, n)$ for all $k \in \{2, \dots, 50\}$ ($k' = \frac{k(k+1)}{2}$, $A \ge 7 > 5$, $n = 2A + 1 = k^2 + 9k - 7$, $i = 2k' + 1$).
2. Exhaustive brute-force verification of the FV-CCAC $\mathrm{W}[1]$-hardness reduction from $k$-Multicolored Clique on 8 instances ($k = 2$ and $k = 3$, covering YES, NO, missing-edge, empty-part, empty-edge-set, and asymmetric-size graphs).
3. Differential verification of the FV-CCAC $\mathrm{W}[1]$-membership reduction to $k$-Multicolored Clique (including Step 4, $k' \in \{0, 1, 2\}$, ties, boundary $\mathrm{pos}_j(d) < i - k'$ and $= i - k'$, and disapproved candidates) against exact brute force on 40 seeded random elections.
4. Differential verification of the FV-CCDC, FV-DCDC, and FV-DCAC $\mathrm{FPT}(k, n)$ algorithms (including mandatory deletion loop, Step 4, $b \in D$, empty ballots, $n = 0$ edge case) against exact brute force on 100 seeded random elections.
5. Exact $T(m) = \sum_{t=0}^m \frac{m!}{(m-t)!} \le 3\,m!$ verification for $m = 1, \dots, 10$, plus differential verification of the FV-CCAV and FV-CCDV vote-type ILP constraint sets against exact brute-force voter-subset enumeration on 60 seeded random elections (including $|V| = 0$, $|V| \le k$, Step 4, and ties).
