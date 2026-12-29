# Proof: Unweighted STV `Frugal-bribery` is `NP`-Complete

## Target

From Palash Dey, Neeldhara Misra, and Y. Narahari, *"Frugal Bribery in Voting"*, `arXiv:1504.08248v3` (Apr. 2015; *AAAI 2016*, `doi:10.1609/aaai.v30i1.10128`; *Theoretical Computer Science* **676**:32–49, May 2017, `doi:10.1016/j.tcs.2017.02.031`), Table 1 (`tbl:frugal_summary`, `introduction.tex:L93`) and `conclusions.tex:L9`:

- **Row `STV`, column `Unweighted / Frugal-bribery`: `?`.**

Using the exact definitions from `1504.08248v3/prelims.tex:L33, L48–L61`:

- In **Single Transferable Vote (STV)** over candidate set $\mathcal{C}$ ($|\mathcal{C}| = M_{\mathrm{c}}$), there are $M_{\mathrm{c}} - 1$ rounds. In each round, every vote is credited to its highest-ranked surviving candidate (its current plurality score); a surviving candidate with minimum plurality score is eliminated (using the rule's tie-breaking order if tied). The sole surviving candidate wins.
- A vote $\succ_i$ is **$p$-vulnerable** if $p \succ_i r(E)$.
- Given $(\mathcal{C}, E, p)$, **`STV-Frugal-bribery`** asks whether one can replace only $p$-vulnerable votes of $E$ with arbitrary linear orders in $\mathcal{L}(\mathcal{C})$ to obtain a profile $E'$ in which $p$ wins.

---

## Main Theorem

**Theorem 1.** *Unweighted `STV-Frugal-bribery` is `NP`-complete. This holds simultaneously under:*
1. ***every** fixed tie-breaking rule (including every lexicographic tie-breaking order $\succ_t \in \mathcal{L}(\mathcal{C})$ and arbitrary deterministic/adversarial tie-breaking),*
2. *the **unique-winner** convention, and*
3. *the **co-winner** convention (whether co-winners mean simultaneous elimination branches or any tie-breaking rule resolving in favor of $p$).*

*(Membership in `NP` is immediate: given a bribed profile $E'$ modifying only $p$-vulnerable votes of $E$, simulating the $M_{\mathrm{c}} - 1$ STV rounds takes polynomial time.)*

---

## Proof of `NP`-Hardness

We give a completely self-contained polynomial-time many-one reduction from **`3-SAT`** (Cook 1971; Karp 1972): given $n$ Boolean variables $x_1, \dots, x_n$ and $m$ clauses $C_1, \dots, C_m$, each a disjunction of $3$ distinct literals from $L := \{x_1, \bar{x}_1, \dots, x_n, \bar{x}_n\}$, decide whether there exists a truth assignment satisfying all clauses.

If $n < 2$ or $m < 2$, decide satisfiability directly in $O(1)$ time and output a fixed YES-instance ($\mathcal{C} = \{p, a\}$, one vote $p \succ a$) or NO-instance ($\mathcal{C} = \{p, a\}$, one vote $a \succ p$). Assume henceforth that $n \ge 2$ and $m \ge 2$. (Remove any tautological clause containing both $x_i$ and $\bar{x}_i$; if no clauses remain, output the fixed YES-instance; if $m = 1$ remains, it is trivially satisfiable, so output the fixed YES-instance.) Thus every clause $C_j$ has $3$ distinct literals, and for each literal $\lambda \in L$, let $\deg(\lambda) := |\{j \in [m] : \lambda \in C_j\}| \le m$, and write $\bar{\lambda}$ for its complementary literal.

### Step 1: Parameters

Define the positive integers:
$$\ell := n + 11, \qquad H := \ell + 1 = n + 12.$$
Let $t \ge 1$ be the smallest integer such that
$$7 \cdot 2^t \ge 2m(H + 1) + 20\ell + 20,$$
and set
$$A := 7 \cdot 2^t + 10\ell, \qquad S_c := A + 10\ell, \qquad S_k := S_c + H = A + 11\ell + 1.$$

We record the immediate inequalities (all strict, using $m \ge 2$ and $H = \ell + 1$):
1. $A \ge 2m(H + 1) + 30\ell + 20 \ge 34\ell + 28 > 32\ell$, and $A > 13\ell + 6$.
2. $7 \cdot 2^t = A - 10\ell$ and $7 \cdot 2^{t+1} = 2A - 20\ell$.
3. $S_c + \ell = A + 11\ell < A + 11\ell + 1 = S_k$, while $S_c + (H + 1) = A + 11\ell + 2 > S_k$.
4. $A - m(H + 1) \ge m(H + 1) + 30\ell + 20 > 12\ell + 1 = (S_k + \ell) - A$, so
   $$2A - m(H + 1) > S_k + \ell.$$
5. $S_c + 3(H + 1) = A + 13\ell + 6 < 2A$ (by (1)).
6. $S_k + S_c = 2A + 21\ell + 1 > 2A - 19\ell + 1$ and $S_k + S_c > 2A + \ell$.
7. $2A - 20\ell + 12 > S_k$ (since $A > 31\ell$) and
   $$(2A - 20\ell + 12) + S_k = 3A - 9\ell + 13 > 2A + \ell$$
   (since $A > 10\ell$).
8. $7 \cdot 2^t < 4m(H + 1) + 40\ell + 40 = O(mn)$ by minimality of $t$ (since $m \ge 2$ ensures $7 \cdot 2^1 = 14 < 2m(H + 1) + 20\ell + 20$), so $A, S_c, S_k = O(mn)$ and $t = O(\log(mn))$.

---

### Step 2: Candidates and vote profile

Define the candidate set
$$\mathcal{C} := L \cup \{c_1, \dots, c_m\} \cup \{u_1, \dots, u_t\} \cup \{w, z, k, p\},$$
of size $|\mathcal{C}| = 2n + m + t + 4 = O(n + m)$, with distinguished candidate $p$.

In every ballot specification below, any candidates not explicitly listed are appended at the bottom in an arbitrary fixed order.

**Non-vulnerable subprofile $T$:**
- **Initial winner $w$ ($8$ votes):** $8$ copies of $(w \succ p \succ \cdots)$.
- **Trigger $z$ ($7$ votes):** $7$ copies of $(z \succ w \succ p \succ \cdots)$.
- **Doubling chain $u_1, \dots, u_t$:** for each $r \in [t]$, add $7 \cdot 2^r$ copies of $(u_r \succ w \succ p \succ \cdots)$.
- **Blocker $k$ ($S_k$ votes):** $S_k$ copies of $(k \succ w \succ p \succ \cdots)$.
- **Clause candidates $c_1, \dots, c_m$:** for each $j \in [m]$, add $S_c$ copies of $(c_j \succ w \succ k \succ p \succ \cdots)$.
- **Literal candidates $\lambda \in L$ ($A$ votes each):**
  - for each clause $C_j$ containing $\lambda$, add $H + 1$ copies of $(\lambda \succ w \succ c_j \succ k \succ p \succ \cdots)$;
  - add $A - \deg(\lambda)(H + 1)$ copies of $(\lambda \succ w \succ \bar{\lambda} \succ k \succ p \succ \cdots)$.
  (Note $A - \deg(\lambda)(H + 1) \ge A - m(H + 1) > 0$ by inequality (1), so each literal $\lambda$ heads exactly $A$ votes in $T$.)

Notice that **every vote in $T$ satisfies $w \succ p$**.

**Vulnerable subprofile $M$ ($|M| = \ell = n + 11$):**
- $1$ copy of $(p \succ w \succ k \succ \cdots)$;
- $\ell - 1 = n + 10$ copies of $(k \succ p \succ w \succ \cdots)$.

Notice that **every vote in $M$ satisfies $p \succ w$**.

Output the unweighted election $E := T \cup M$ and distinguished candidate $p$. The total number of votes is
$$|T| + |M| = 8 + 7 + 7(2^{t+1} - 2) + S_k + m S_c + 2nA + \ell = O(m^2 n + m n^2),$$
so $E$ is constructed in strictly polynomial time.

---

### Step 3: Truthful winner and exact $p$-vulnerable votes

Trace STV on $E = T \cup M$:
- **Round 1:** The plurality scores are $p \mapsto 1$, $z \mapsto 7$, $w \mapsto 8$, $u_r \mapsto 7 \cdot 2^r$ ($r \in [t]$), $\lambda \mapsto A$ ($\lambda \in L$), $c_j \mapsto S_c$ ($j \in [m]$), and $k \mapsto S_k + \ell - 1$. Since $1 < 7 < 8 < 14 < \cdots < 7 \cdot 2^t < A < S_c < S_k + \ell - 1$, $p$ is the **strict unique minimum** and is eliminated. Its $1$ vote transfers to $w$, raising $w$ to $9$.
- **Round 2:** $z$ has score $7$, strictly less than $w$ ($9$) and every other survivor ($\ge 14$). So $z$ is eliminated; its $7$ votes transfer to $w$, raising $w$ to $16$.
- **Rounds $2 + r$ ($r = 1, \dots, t$):** By induction, at the start of round $2 + r$, $w$ has score $2 + 7 \cdot 2^r$, while $u_r$ has score $7 \cdot 2^r$ (strictly below $w$, $u_{r+1}, \dots, u_t$, and all of $L \cup \{c_1, \dots, c_m, k\}$). Thus $u_r$ is uniquely eliminated and transfers its $7 \cdot 2^r$ votes to $w$, raising $w$ to $2 + 7 \cdot 2^{r+1}$.
- **After Round $2 + t$:** $w$ has score $2 + 7 \cdot 2^{t+1} = 2A - 20\ell + 2 > A + 12\ell = S_k + \ell - 1$ (since $A > 32\ell$). Every surviving candidate belongs to $L \cup \{c_1, \dots, c_m, k\}$, and every vote of $T$ initially heading one of those candidates ranks $w$ immediately second. (The $\ell - 1$ votes of $M$ on $k$ also rank $w$ right after the already-eliminated $p$.) Therefore, as the remaining candidates are eliminated one by one (in any order), **all** of their votes transfer immediately to $w$, so $w$'s score only increases and $w$ never drops below any competitor.

Hence **$w$ is the strict unique STV winner of $E$** under every tie-breaking rule (no tie ever involves $w$ or changes the winner). Consequently, the $p$-vulnerable votes of $E$ are **precisely $M$** (the $\ell$ votes with $p \succ w$), and the valid bribed profiles are precisely $E' = T \cup M'$ for arbitrary $M' \in \mathcal{L}(\mathcal{C})^\ell$.

---

### Step 4: Correctness

#### ($\Longrightarrow$) Satisfying assignment implies YES-instance

Suppose $\tau : \{x_1, \dots, x_n\} \to \{\mathrm{T}, \mathrm{F}\}$ satisfies every clause $C_j$. For each $i \in [n]$, let $e_i \in \{x_i, \bar{x}_i\}$ be the literal set to $\mathrm{T}$ by $\tau$, and let $s_i := \bar{e}_i$ be the literal set to $\mathrm{F}$. Construct $M'$ ($\ell = n + 11$ votes) as follows:
- $2$ copies of $(z \succ p \succ \cdots)$;
- $9$ copies of $(p \succ \cdots)$;
- for each $i \in [n]$, $1$ copy of $(s_i \succ p \succ \cdots)$.

Trace STV on $E' = T \cup M'$:
- **Round 1:** $w$ has score $8$; $z$ and $p$ have score $9$; $u_1$ has score $14$; all other survivors have score $\ge 28$. Thus $w$ is uniquely eliminated; its $8$ votes transfer to $p$, raising $p$ to $17$.
- **Round 2:** $z$ has score $9$; $u_1$ has score $14$; $p$ has score $17$; all other survivors have score $\ge 28$. Thus $z$ is uniquely eliminated; its $7$ votes from $T$ (with $w$ already gone) and its $2$ votes from $M'$ all transfer to $p$, raising $p$ to $26 = 12 + 7 \cdot 2^1$.
- **Rounds $2 + r$ ($r = 1, \dots, t$):** By induction, at the start of round $2 + r$, $p$ has score $12 + 7 \cdot 2^r$, strictly exceeding $u_r$ ($7 \cdot 2^r$), while $u_r$ is strictly below $u_{r+1}, \dots, u_t$ and every candidate in $L \cup \{c_1, \dots, c_m, k\}$ (all $\ge A$). Thus $u_r$ is uniquely eliminated and transfers its $7 \cdot 2^r$ votes to $p$, raising $p$ to $12 + 7 \cdot 2^{r+1}$.
- **After Round $2 + t$:** $p$ has score $12 + 7 \cdot 2^{t+1} = 2A - 20\ell + 12 > S_k$ (inequality (7)); each $e_i$ has score $A$; each $s_i$ has score $A + 1$; each $c_j$ has score $S_c = A + 10\ell$; and $k$ has score $S_k = A + 11\ell + 1$.
- **Rounds $t + 3, \dots, t + 2 + n$:** While any $e_i$ remains, all remaining $e_{i'}$ have score $A$, strictly below every uneliminated $s_{i'}$ ($A + 1$), every already-boosted $s_{i''}$ (score $\ge A + 1 + A - m(H + 1) > S_k$ by inequality (4)), every $c_j$ ($\ge S_c > A$), $k$ ($S_k > A$), and $p$ ($> S_k$). Thus the next $n$ eliminations remove **precisely** $e_1, \dots, e_n$ (in any tie-breaking order). Each eliminated $e_i$ (with $w$ already gone) transfers:
  - $H + 1$ votes to each clause $C_j$ containing $e_i$, and
  - $A - \deg(e_i)(H + 1)$ votes to $s_i$.
- **After Round $t + 2 + n$:** The survivors are $\{s_1, \dots, s_n\} \cup \{c_1, \dots, c_m\} \cup \{k, p\}$, with scores:
  - $k$: $S_k$;
  - each $c_j$: since $\tau$ satisfies $C_j$, at least one literal of $C_j$ lies in $\{e_1, \dots, e_n\}$, so $c_j$ has score at least $S_c + (H + 1) = S_k + 1 > S_k$ (and at most $S_c + 3(H + 1) < 2A$ by inequality (5));
  - each $s_i$: at least $A + 1 + (A - m(H + 1)) > S_k$ (inequality (4)), and at most $A + 1 + A = 2A + 1$;
  - $p$: $2A - 20\ell + 12 > S_k$ (inequality (7)).
- **Round $t + 3 + n$:** $k$ is the **strict unique minimum** and is eliminated; its $S_k$ votes (with $w$ already gone) transfer to $p$, raising $p$ to
  $$(2A - 20\ell + 12) + S_k = 3A - 9\ell + 13 > 2A + 1$$
  (inequality (7)). Every other survivor ($c_j$ or $s_i$) initially has score at most $2A + 1$. As remaining candidates are eliminated, every vote on $c_j$ (original or transferred from literals) transfers straight to $p$ (since $w, k$ are already eliminated), while every vote on $s_i$ transfers either straight to $p$ (since $w, e_i, k$ are eliminated) or to some surviving clause candidate $c_j$. Since each clause $C_j$ contains only $3$ literals total, even after receiving transfers from both $e_i$'s and $s_i$'s, no $c_j$ can ever exceed $S_c + 3(H + 1) = A + 13\ell + 6 < 2A < 3A - 9\ell + 13$ (inequalities (5) and (7)), and no $s_i$ receives any further transfers. Thus $p$ stays strictly above every remaining survivor in every round (and strictly increases whenever a $c_j$ or $s_i$-non-clause vote transfers).

Therefore **$p$ is the strict unique STV winner of $E'$** under every tie-breaking rule.

*(Note: in Rounds $t+3$ through $t+2+n$, ties among $e_1, \dots, e_n$ can be broken in any order without changing the set $\{e_1, \dots, e_n\}$ eliminated or the scores after Round $t+2+n$, so even simultaneous co-winner branching eliminates all of $e_1, \dots, e_n$ and produces $p$ as the unique winner on every branch.)*

---

#### ($\Longleftarrow$) YES-instance implies satisfying assignment

Conversely, suppose there exists $M' \in \mathcal{L}(\mathcal{C})^\ell$ such that $p$ wins $E' = T \cup M'$ (under some tie-breaking execution ending with $p$ as the sole survivor). Fix that execution order.

**Claim 1.** *$w$ is eliminated strictly before every candidate in $L \cup \{c_1, \dots, c_m, k\}$.*

*Proof.* Every vote in $T$ initially heading a candidate in $\{z, u_1, \dots, u_t, k\} \cup L \cup \{c_1, \dots, c_m\}$ ranks $w$ immediately second. While $w$ remains alive, **no** vote of $T$ can ever transfer to $p$, so $p$ receives at most $\ell$ votes (all from $M'$). Meanwhile, every candidate in $L \cup \{c_1, \dots, c_m, k\}$ holds at least $A > \ell$ votes of $T$. Hence $p$ would be eliminated strictly before any candidate in $L \cup \{c_1, \dots, c_m, k\}$ if $w$ were still alive. Since $p$ survives to the end, $w$ must be eliminated strictly before all of $L \cup \{c_1, \dots, c_m, k\}$. $\square$

**Claim 2.** *$k$ is eliminated strictly before $p$. Moreover, while $k$ remains alive, $p$'s score is at most $2A - 19\ell + 1$.*

*Proof.* Every vote in $T$ initially heading any candidate in $L \cup \{c_1, \dots, c_m\}$ ranks $k$ strictly ahead of $p$. Therefore, while $k$ remains alive, $p$ can only receive votes from $M'$ (at most $\ell$ votes) and from $T$-votes initially heading $\{w, z, u_1, \dots, u_t\}$ (a total of $8 + 7 + 7(2^{t+1} - 2) = 1 + 7 \cdot 2^{t+1} = 2A - 20\ell + 1$ votes). Hence $\mathrm{score}(p) \le 2A - 19\ell + 1$ as long as $k$ is alive. Since $p$ wins, $k$ must be eliminated strictly before $p$. $\square$

**Claim 3.** *No clause candidate $c_j$ ($j \in [m]$) is eliminated before $k$.*

*Proof.* Suppose for contradiction that some $c_j$ is eliminated before $k$. By Claim 1, $w$ is already eliminated, so all $S_c$ votes of $T$ initially heading $c_j$ ($c_j \succ w \succ k \succ p$) transfer immediately to $k$. From that point until $k$ is eliminated,
$$\mathrm{score}(k) \ge S_k + S_c = 2A + 21\ell + 1 > 2A - 19\ell + 1 \ge \mathrm{score}(p)$$
(by inequality (6) and Claim 2). Thus $k$ can never be eliminated while $p$ is still alive, contradicting Claim 2. $\square$

**Claim 4.** *For each $i \in [n]$, at most one literal in $\{x_i, \bar{x}_i\}$ is eliminated before $k$.*

*Proof.* Suppose for contradiction that for some variable, both literals are eliminated before $k$. Consider the **first** round (before $k$ is eliminated) in which a second literal $s$ of some pair $\{e, s\} = \{x_i, \bar{x}_i\}$ is eliminated, after $e$ was already eliminated in an earlier round.

When $e$ was eliminated, $w$ was already gone (Claim 1), so $e$ transferred all $A - \deg(e)(H + 1) \ge A - m(H + 1)$ votes of $(e \succ w \succ s \succ k \succ p)$ straight to $s$. Hence, when $s$ is eliminated,
$$\mathrm{score}(s) \ge A + (A - m(H + 1)) = 2A - m(H + 1).$$
On the other hand, at that same round, **no** clause candidate $c_j$ has been eliminated (Claim 3), and **no** literal whose mate was previously eliminated has been eliminated yet (by minimality of this round). Every vote of $T$ initially heading a literal $e'$ whose mate $s'$ is still alive transfers only to $c_j$ or $s'$, never to $k$. Thus $k$ holds zero votes from $T \setminus T_k$ and at most $\ell$ votes from $M'$, giving
$$\mathrm{score}(k) \le S_k + \ell < 2A - m(H + 1) \le \mathrm{score}(s)$$
(by inequality (4)). This contradicts the elimination of $s$. $\square$

**Claim 5.** *For each $i \in [n]$, exactly one literal in $\{x_i, \bar{x}_i\}$ is eliminated before $k$.*

*Proof.* By Claim 4, at most one is eliminated. Suppose neither $x_i$ nor $\bar{x}_i$ is eliminated before $k$. At the round when $k$ is eliminated, $x_i$ has received zero votes from $T$ (its only possible $T$-transfers come from $\bar{x}_i$, which is still alive) and at most $\ell$ votes from $M'$. Hence
$$\mathrm{score}(x_i) \le A + \ell < A + 11\ell + 1 = S_k \le \mathrm{score}(k),$$
contradicting the elimination of $k$. $\square$

Now define the truth assignment $\tau : \{x_1, \dots, x_n\} \to \{\mathrm{T}, \mathrm{F}\}$ by setting, for each $i \in [n]$, $\tau(x_i) := \mathrm{T}$ if $x_i$ is eliminated before $k$, and $\tau(x_i) := \mathrm{F}$ if $\bar{x}_i$ is eliminated before $k$ (well-defined by Claim 5).

**Claim 6.** *$\tau$ satisfies every clause $C_j$ ($j \in [m]$).*

*Proof.* Fix any $j \in [m]$, and suppose for contradiction that $\tau$ falsifies $C_j$. Then none of the $3$ literals of $C_j$ is eliminated before $k$. Since the only votes of $T$ outside $c_j$ that list $c_j$ ahead of $k$ belong to literals of $C_j$, at the round when $k$ is eliminated, $c_j$ has received zero votes from $T$ outside its own $S_c$ votes, and at most $\ell$ votes from $M'$. Therefore
$$\mathrm{score}(c_j) \le S_c + \ell = A + 11\ell < A + 11\ell + 1 = S_k \le \mathrm{score}(k),$$
so $c_j$ could not survive until $k$ is eliminated — contradicting Claim 3. $\square$

Thus $\varphi$ is satisfiable, completing the proof of Theorem 1. $\square$
