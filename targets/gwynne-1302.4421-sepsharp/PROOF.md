# Proof of Gwynne–Kullmann Conjecture `con:sepsharp` ($\mathcal{WC}_k \not\sim \mathcal{PC}_{k+1}$ for all $k \in \mathbb{N}_0$)

## Theorem

For every $k \in \mathbb{N}_0$, there is a polynomial-time computable sequence $(F_n)_{n \in \mathbb{N}}$ of clause-sets satisfying:
1. $n(F_n) = n$ for all $n \in \mathbb{N}$;
2. $F_n \in \mathcal{PC}_{k+1}$ for all $n \in \mathbb{N}$;
3. $c(F_n) \le (n + 1)^{k+1}$ and $\ell(F_n) \le n^{k+2} + 3k + 2$ for all $n \ge 6(k+1)$ (hence $\ell(F_n) = O(n^{k+2})$, polynomial in $n$, computable in time $O(n^{k+2})$);
4. For every clause-set $F_n'$ equivalent to $F_n$ with $F_n' \in \mathcal{WC}_k$ and every $n \ge 6(k+1)$,
   $$\ell(F_n') \ge c(F_n') \ge 2^{\lfloor n / (3k+3) \rfloor} = 2^{\Omega(n)}.$$

Hence Conjecture `con:sepsharp` holds in both `arXiv:1302.4421` (L1845–1847) and `arXiv:1310.5746v2` (L2885–2887, `def:nosim` L1830–1832).

*(Remark: Combining this with the previously reported targets `gwynne-1310.5746-pc-not-uck` [$\mathcal{PC}_k \not\sim \mathcal{UC}_k$] and `gwynne-1310.5746-uk-not-w2` [$\mathcal{UC}_k \not\sim \mathcal{WC}_2$] also settles `arXiv:1310.5746v2` Conjecture `con:noauxstr` [L1834] in full.)*

---

## 1. Construction

For an integer $m \ge 1$, define the base clause-set $A(m)$ on $3m$ distinct variables $\{v_1, \dots, v_m\} \cup \{z_{i,0}, z_{i,1} : 1 \le i \le m\}$ by:
$$A(m) := \bigl\{ \{v_1, \dots, v_m\} \bigr\} \cup \bigcup_{i=1}^m \bigl\{ \{\bar v_i, z_{i,0}\},\; \{\bar v_i, z_{i,1}\} \bigr\}.$$
For two variable-disjoint clause-sets $A, B \in \mathcal{CLS}$, define their CNF disjunction (clause-product):
$$A \lor B := \{ C \cup D : C \in A,\; D \in B \}.$$
By convention, the empty disjunction is $\{\bot\}$, and $A \lor \top = \top \lor A = \top$ (where $\top = \emptyset$), and $A \lor \{\bot\} = \{\bot\} \lor A = A$. Since $A$ and $B$ are variable-disjoint and complement-free, every $C \cup D \in A \lor B$ is complement-free, and for every total assignment $\alpha$, $\alpha \models A \lor B \iff (\alpha \models A \text{ or } \alpha \models B)$.

For fixed $k \in \mathbb{N}_0$ and any $m \ge 1$, let $A_1, \dots, A_{k+1}$ be $k + 1$ pairwise variable-disjoint copies of $A(m)$, with variables $v^{(j)}_i, z^{(j)}_{i, 0}, z^{(j)}_{i, 1}$ ($1 \le j \le k+1$, $1 \le i \le m$), and set:
$$G_{k, m} := A_1 \lor A_2 \lor \dots \lor A_{k+1}.$$
Finally, for each $n \in \mathbb{N}$:
- If $n < 6(k+1)$, set $F_n := \{\{y_1\}, \dots, \{y_n\}\}$ on $n$ fresh variables (trivially $F_n \in \mathcal{PC}_1 \subseteq \mathcal{PC}_{k+1}$ and $n(F_n) = n$).
- If $n \ge 6(k+1)$, set $m := \lfloor n / (3k+3) \rfloor \ge 2$ and $d := n - 3m(k+1) \in \{0, \dots, 3k+2\}$, and define
  $$F_n := G_{k, m} \cup \{\{y_1\}, \dots, \{y_d\}\},$$
  where $y_1, \dots, y_d$ are fresh variables disjoint from $\mathrm{var}(G_{k, m})$.

**Size and computability.** For $n \ge 6(k+1)$:
- $n(F_n) = 3m(k+1) + d = n$.
- Each $A_j$ has $2m + 1$ distinct nonempty complement-free clauses of length at most $m$ (for $m \ge 2$, lengths are $2$ or $m$). By variable disjointness, distinct tuples $(D_1, \dots, D_{k+1}) \in A_1 \times \dots \times A_{k+1}$ give distinct clauses $D_1 \cup \dots \cup D_{k+1}$ of length $\le m(k+1) \le n/3$.
- Thus $c(G_{k, m}) = (2m + 1)^{k+1}$ and $c(F_n) = (2m+1)^{k+1} + d \le (n+1)^{k+1}$: for $k = 0$, $2m + 1 + d = n - m + 1 \le n + 1$; for $k \ge 1$, $2m + 1 \le \frac{2n}{3(k+1)} + 1 \le \frac{n}{3} + 1 \le n$ (since $n \ge 6(k+1) \ge 12$), and $d \le 3k + 2 < 6(k+1)^2 \le (k+1) n^k \le (n+1)^{k+1} - n^{k+1}$.
- Also $\ell(G_{k, m}) \le m(k+1) \cdot (2m+1)^{k+1} \le n \cdot n^{k+1} = n^{k+2}$, so $\ell(F_n) \le n^{k+2} + 3k + 2 = O(n^{k+2})$.
- Generating $F_n$ explicitly takes time $O(\ell(F_n)) = O(n^{k+2}) = n^{O(1)}$ for fixed $k$.

---

## 2. Basic Properties of $\mathrm{r}_k$ (Self-Contained)

Recall Definition `def:rk` (`arXiv:1204.6529`, L446–448, L623–637): $\mathrm{lit}(F) := \mathrm{var}(F) \cup \overline{\mathrm{var}(F)}$ (all literals of both polarities whose underlying variable occurs in $F$); $\mathrm{r}_0(F) = \{\bot\}$ if $\bot \in F$ else $F$; and for $k \ge 0$, $\mathrm{r}_{k+1}$ repeatedly chooses a literal $x \in \mathrm{lit}(F)$ with $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F) = \{\bot\}$ and replaces $F$ by $\langle x \mapsto 1 \rangle * F$ until no such literal exists.

**Lemma 1 (Basic properties of $\mathrm{r}_k$).** For every $k \in \mathbb{N}_0$, every $F, F_1, F_2 \in \mathcal{CLS}$, and every partial assignment $\varphi \in \mathcal{PASS}$:
1. *(Well-definedness / confluence)* $\mathrm{r}_k(F)$ is independent of the choice of reduction order, and every step applies only forced assignments (so $\mathrm{r}_k(F)$ is sat-equivalent to $F$).
2. *(Empty clause)* $\bot \in F \implies \mathrm{r}_k(F) = \{\bot\}$.
3. *(Level monotonicity)* $\mathrm{r}_k(F) = \{\bot\} \implies \mathrm{r}_{k+1}(F) = \{\bot\}$.
4. *(Subset monotonicity)* $F_1 \subseteq F_2 \land \mathrm{r}_k(F_1) = \{\bot\} \implies \mathrm{r}_k(F_2) = \{\bot\}$.
5. *(Assignment monotonicity)* $\mathrm{r}_k(F) = \{\bot\} \implies \mathrm{r}_k(\varphi * F) = \{\bot\}$.

*Proof.* By induction on $k$. For $k = 0$, all five claims are immediate from $\mathrm{r}_0(F) = \{\bot\} \iff \bot \in F$ (for (3) at $k = 0$, see below).

Assume (1), (2), (4), (5) hold for $k$ (and, when $k \ge 1$, that (3) holds for $k-1 \to k$). First we verify (2) and (3) for $k+1$ **for every valid $\mathrm{r}_{k+1}$-reduction sequence** (before invoking confluence of $\mathrm{r}_{k+1}$):
- *(2) for $k+1$:* If $\bot \in F$, any step $F \to \langle x \mapsto 1 \rangle * F$ preserves $\bot$ and strictly reduces $n(F)$, terminating at a clause-set $H$ containing $\bot$. If $H$ contained any literal $y \in \mathrm{lit}(H)$, then $\bot \in \langle y \mapsto 0 \rangle * H$, so by (2) for $k$, $\mathrm{r}_k(\langle y \mapsto 0 \rangle * H) = \{\bot\}$ and $y$ would trigger another step. Hence $\mathrm{lit}(H) = \emptyset$, so $H = \{\bot\}$.
- *(3) for $k \to k+1$:* Suppose $\mathrm{r}_k(F) = \{\bot\}$. We prove by induction on $n(F)$ that every $\mathrm{r}_{k+1}$-reduction sequence from $F$ ends at $\{\bot\}$. If $\bot \in F$, this follows from (2) for $k+1$. Otherwise, $k \ge 1$ (since $\mathrm{r}_0(F) = \{\bot\} \implies \bot \in F$), and because $\mathrm{r}_k(F) = \{\bot\} \neq F$, there exists $x \in \mathrm{lit}(F)$ such that $\mathrm{r}_{k-1}(\langle x \mapsto 0 \rangle * F) = \{\bot\}$. By (3) for $k - 1 \to k$, $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F) = \{\bot\}$, so $F$ admits at least one $\mathrm{r}_{k+1}$-trigger (it cannot terminate at $F$). For **any** trigger $y \in \mathrm{lit}(F)$ of $\mathrm{r}_{k+1}$ on $F$, (5) for $k$ gives $\mathrm{r}_k(\langle y \mapsto 1 \rangle * F) = \{\bot\}$; since $n(\langle y \mapsto 1 \rangle * F) < n(F)$, the inner IH forces every $\mathrm{r}_{k+1}$-sequence from $\langle y \mapsto 1 \rangle * F$ to end at $\{\bot\}$.
- *(1) Confluence of $\mathrm{r}_{k+1}$:* Since $n(F)$ strictly decreases at each step, the transition relation terminates. By Newman's lemma it suffices to check local confluence. Let $x, y \in \mathrm{lit}(F)$ be two triggers with $F_x := \langle x \mapsto 1 \rangle * F$ and $F_y := \langle y \mapsto 1 \rangle * F$, so $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F) = \mathrm{r}_k(\langle y \mapsto 0 \rangle * F) = \{\bot\}$.
  - If $x = y$, then $F_x = F_y$.
  - If $y = \bar x$, then $\mathrm{r}_k(F_x) = \mathrm{r}_k(\langle y \mapsto 0 \rangle * F) = \{\bot\}$ and $\mathrm{r}_k(F_y) = \{\bot\}$; by (3) for $k \to k+1$, both $F_x$ and $F_y$ reduce to $\{\bot\}$.
  - If $\mathrm{var}(x) \neq \mathrm{var}(y)$: note that by (5) for $k$, $\mathrm{r}_k(\langle y \mapsto 0 \rangle * F_x) = \{\bot\}$ and $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F_y) = \{\bot\}$.
    - If $y \in \mathrm{lit}(F_x)$, then $F_x \to \langle y \mapsto 1 \rangle * F_x = \langle x \mapsto 1, y \mapsto 1 \rangle * F$.
    - If $y \notin \mathrm{lit}(F_x)$, then $\mathrm{var}(y) \notin \mathrm{var}(F_x)$, so $\langle y \mapsto 0 \rangle * F_x = F_x = \langle y \mapsto 1 \rangle * F_x$, hence $\mathrm{r}_k(F_x) = \{\bot\}$, and by (3) $F_x$ reduces to $\{\bot\}$.
    Symmetrically for $F_y$ with $x$. If both $y \in \mathrm{lit}(F_x)$ and $x \in \mathrm{lit}(F_y)$, they join at $\langle x \mapsto 1, y \mapsto 1 \rangle * F$. If neither holds, both reduce to $\{\bot\}$. If $y \notin \mathrm{lit}(F_x)$ and $x \in \mathrm{lit}(F_y)$, then $F_y \to \langle x \mapsto 1, y \mapsto 1 \rangle * F = \langle y \mapsto 1 \rangle * F_x = F_x$, which reduces to $\{\bot\}$.
  Soundness holds by induction on $k$: if $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F) = \{\bot\}$, then $\langle x \mapsto 0 \rangle * F$ is unsatisfiable, so $x$ is forced in $F$.
- *(4) for $k+1$:* Assume $F_1 \subseteq F_2$ and $\mathrm{r}_{k+1}(F_1) = \{\bot\}$. Induct on $n(F_1)$. If $\bot \in F_1$, then $\bot \in F_2$ and (2) gives $\mathrm{r}_{k+1}(F_2) = \{\bot\}$. Otherwise, some $x \in \mathrm{lit}(F_1) \subseteq \mathrm{lit}(F_2)$ has $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F_1) = \{\bot\}$ and $\mathrm{r}_{k+1}(\langle x \mapsto 1 \rangle * F_1) = \{\bot\}$. By (4) for $k$, $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F_2) = \{\bot\}$. By confluence, $\mathrm{r}_{k+1}(F_2) = \mathrm{r}_{k+1}(\langle x \mapsto 1 \rangle * F_2)$, which equals $\{\bot\}$ by the inner IH since $\langle x \mapsto 1 \rangle * F_1 \subseteq \langle x \mapsto 1 \rangle * F_2$ and $n(\langle x \mapsto 1 \rangle * F_1) < n(F_1)$.
- *(5) for $k+1$:* Assume $\mathrm{r}_{k+1}(F) = \{\bot\}$; it suffices to prove $\mathrm{r}_{k+1}(\langle y \mapsto 1 \rangle * F) = \{\bot\}$ for a single literal $y$. Induct on $n(F)$. If $\bot \in F$, then $\bot \in \langle y \mapsto 1 \rangle * F$ and (2) applies. Otherwise pick a trigger $x \in \mathrm{lit}(F)$ with $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F) = \{\bot\}$ and $\mathrm{r}_{k+1}(\langle x \mapsto 1 \rangle * F) = \{\bot\}$.
  - If $y = x$, then $\langle y \mapsto 1 \rangle * F = \langle x \mapsto 1 \rangle * F$ already has $\mathrm{r}_{k+1} = \{\bot\}$.
  - If $y = \bar x$, then $\mathrm{r}_k(\langle y \mapsto 1 \rangle * F) = \mathrm{r}_k(\langle x \mapsto 0 \rangle * F) = \{\bot\}$, so (3) gives $\mathrm{r}_{k+1}(\langle y \mapsto 1 \rangle * F) = \{\bot\}$.
  - If $\mathrm{var}(y) \neq \mathrm{var}(x)$, let $F_y := \langle y \mapsto 1 \rangle * F$. By (5) for $k$, $\mathrm{r}_k(\langle x \mapsto 0 \rangle * F_y) = \{\bot\}$. If $x \notin \mathrm{lit}(F_y)$, then $\mathrm{var}(x) \notin \mathrm{var}(F_y)$, so $\langle x \mapsto 0 \rangle * F_y = F_y$, hence $\mathrm{r}_k(F_y) = \{\bot\}$ and (3) applies. If $x \in \mathrm{lit}(F_y)$, then $x$ triggers on $F_y$, giving $\mathrm{r}_{k+1}(F_y) = \mathrm{r}_{k+1}(\langle y \mapsto 1 \rangle * (\langle x \mapsto 1 \rangle * F)) = \{\bot\}$ by inner IH since $n(\langle x \mapsto 1 \rangle * F) < n(F)$. $\square$

---

## 3. Proof That $F_n \in \mathcal{PC}_{k+1}$

**Lemma 2 (Base gadget in $\mathcal{PC}_1$).** For every $m \ge 1$, $A(m) \in \mathcal{PC}_1$.

*Proof.* Let $\varphi \in \mathcal{PASS}$ be arbitrary and set $B := \mathrm{r}_1(\varphi * A(m))$. If $B = \{\bot\}$ or $B = \top$, then $B$ has no forced literals in $\mathrm{lit}(B)$. Otherwise, $B$ contains neither $\bot$ nor any unit clause. Every clause of $B$ is a reduced clause from $A(m)$:
- possibly one hub clause $S \subseteq \{v_1, \dots, v_m\}$ with $|S| \ge 2$ (if $S$ were empty or singleton, $\bot \in B$ or $S$ would be a unit clause);
- for each $i \in [m]$ and $b \in \{0, 1\}$, either $\{\bar v_i, z_{i, b}\}$ was satisfied by $\varphi$ or $\mathrm{r}_1$, or it remains in $B$ as the 2-clause $\{\bar v_i, z_{i, b}\}$ (if $z_{i, b}$ had been set to $0$, then $\{\bar v_i\}$ would be a unit clause and $\mathrm{r}_1$ would have assigned $v_i \mapsto 0$; if $v_i$ had been set to $1$, then $\{z_{i, b}\}$ would be a unit clause and $\mathrm{r}_1$ would have assigned $z_{i, b} \mapsto 1$).

In particular, for every variable $v_i$ appearing in $B$, $v_i$ is unassigned, and every remaining literal $z_{i, b}$ appearing in $B$ is unassigned. We show that for **every** literal $x \in \mathrm{lit}(B)$, $\langle x \mapsto 0 \rangle * B$ is satisfiable (so $x$ is not forced in $B$):
- Build a total assignment $\alpha$ on $\mathrm{var}(B)$ starting with $\alpha(x) = 0$.
- Set every remaining unassigned $z_{i, b}$ (i.e., with $z_{i, b} \neq \mathrm{var}(x)$) to $1$.
- If $x = z_{i, b}$ or $x = v_i$, set $\alpha(v_i) = 0$ (if $x = \bar v_i$, $\alpha(v_i) = 1$ is already forced by $\alpha(x) = 0$).
- If $S$ is present in $B$ and is not already satisfied (i.e., we do not already have $x = \bar v_i$ with $v_i \in S$): since $|S| \ge 2$, at least one variable $v_j \in S$ differs from the single possibly-zeroed variable $v_i$ above; set $\alpha(v_j) = 1$.
- Set every remaining unassigned $v_r$ to $0$.

Check every clause of $B$ under $\alpha$:
- If $S$ is present, some $v_j \in S$ has $\alpha(v_j) = 1$, satisfying $S$.
- For each remaining 2-clause $\{\bar v_r, z_{r, c}\} \in B$:
  - If $\alpha(v_r) = 0$, then $\bar v_r$ is true and satisfies $\{\bar v_r, z_{r, c}\}$.
  - If $\alpha(v_r) = 1$, then $x \notin \{v_r, z_{r, 0}, z_{r, 1}\}$ (since whenever $x = v_i$ or $x = z_{i, b}$, we set $\alpha(v_i) = 0$ and never subsequently changed it, so $r \neq i$). Hence $x \neq z_{r, c}$, so our assignment set $\alpha(z_{r, c}) = 1$ (from $\alpha(x) = 0$ if $x = \bar z_{r, c}$, and from the second step otherwise), satisfying $\{\bar v_r, z_{r, c}\}$.

Thus every clause of $B$ is satisfied by $\alpha$. Since $x \in \mathrm{lit}(B)$ was arbitrary, $B$ has no forced literals. By Remark 4 of `def:phardness` (`1310.5746v2` L2057), $A(m) \in \mathcal{PC}_1$. $\square$

---

**Lemma 3 (Refutation of disjunctions of $\mathcal{UC}_1$ formulas).** Let $t \ge 1$ and let $B_1, \dots, B_t \in \mathcal{USAT}$ be pairwise variable-disjoint clause-sets with $\mathrm{r}_1(B_r) = \{\bot\}$ for all $r \in \{1, \dots, t\}$. Then
$$\mathrm{r}_t(B_1 \lor \dots \lor B_t) = \{\bot\}.$$

*Proof.* By induction on $t$. For $t = 1$, $\mathrm{r}_1(B_1) = \{\bot\}$ holds by hypothesis.

Now let $t \ge 2$ and put $B' := B_2 \lor \dots \lor B_t$. By the outer induction hypothesis, $\mathrm{r}_{t-1}(B') = \{\bot\}$. We prove $\mathrm{r}_t(B_1 \lor B') = \{\bot\}$ by inner induction on $n(B_1)$:
- If $\bot \in B_1$, then for every $D \in B'$ we have $D = \bot \cup D \in B_1 \lor B'$, so $B' \subseteq B_1 \lor B'$. By Lemma 1(3)–(4), $\mathrm{r}_t(B') = \{\bot\}$ and hence $\mathrm{r}_t(B_1 \lor B') = \{\bot\}$.
- If $\bot \notin B_1$, then since $\mathrm{r}_1(B_1) = \{\bot\} \neq B_1$, there exists a literal $x \in \mathrm{lit}(B_1)$ with $\mathrm{r}_0(\langle x \mapsto 0 \rangle * B_1) = \{\bot\}$, i.e., $\{x\} \in B_1$. Since $B'$ is unsatisfiable, $B' \neq \emptyset$; picking any $D \in B'$, we have $\{x\} \cup D \in B_1 \lor B'$ (complement-free by variable disjointness), so $x \in \mathrm{lit}(B_1 \lor B')$. Moreover, for every $D \in B'$, applying $\langle x \mapsto 0 \rangle$ to $\{x\} \cup D \in B_1 \lor B'$ yields $D$, so $B' \subseteq \langle x \mapsto 0 \rangle * (B_1 \lor B')$. By Lemma 1(4) and the outer IH, $\mathrm{r}_{t-1}(\langle x \mapsto 0 \rangle * (B_1 \lor B')) = \{\bot\}$. Hence $x$ is an $\mathrm{r}_t$-trigger on $B_1 \lor B'$, and by Lemma 1(1) and variable disjointness,
  $$\mathrm{r}_t(B_1 \lor B') = \mathrm{r}_t\bigl(\langle x \mapsto 1 \rangle * (B_1 \lor B')\bigr) = \mathrm{r}_t\bigl((\langle x \mapsto 1 \rangle * B_1) \lor B'\bigr).$$
  By Lemma 1(5), $\mathrm{r}_1(\langle x \mapsto 1 \rangle * B_1) = \{\bot\}$, and $n(\langle x \mapsto 1 \rangle * B_1) < n(B_1)$. By the inner IH, the right-hand side equals $\{\bot\}$. $\square$

---

**Lemma 4 (Disjunction closure $\mathcal{PC}_1^{\lor (k+1)} \subseteq \mathcal{PC}_{k+1}$).** Let $k \in \mathbb{N}_0$, and let $A_1, \dots, A_{k+1} \in \mathcal{PC}_1$ be pairwise variable-disjoint clause-sets. Then $G := A_1 \lor \dots \lor A_{k+1} \in \mathcal{PC}_{k+1}$.

*Proof.* Let $\varphi \in \mathcal{PASS}$ be arbitrary, and set $B_r := \varphi * A_r$ for $r \in \{1, \dots, k+1\}$. By variable disjointness, $\varphi * G = B_1 \lor \dots \lor B_{k+1}$. (Any variable of $\varphi$ outside $\mathrm{var}(G)$ acts trivially.) If some $B_r = \top = \emptyset$, then $\varphi * G = \top$ and $\mathrm{r}_{k+1}(\top) = \top$ has no forced literals. So assume $B_r \neq \emptyset$ for all $r$.

- **Case 1: Every $B_r$ is unsatisfiable.** Since $A_r \in \mathcal{PC}_1 \subseteq \mathcal{UC}_1$, we have $\mathrm{r}_1(B_r) = \{\bot\}$ for all $r$. By Lemma 3 ($t = k+1$), $\mathrm{r}_{k+1}(\varphi * G) = \{\bot\}$, which has no forced literals in $\mathrm{lit}(\{\bot\}) = \emptyset$.
- **Case 2: At least two distinct factors $B_{r_1}, B_{r_2}$ are satisfiable.** Let $\alpha_1$ satisfy $B_{r_1}$ and $\alpha_2$ satisfy $B_{r_2}$. For any literal $x \in \mathrm{lit}(\varphi * G)$, at least one of $r_1, r_2$ satisfies $\mathrm{var}(x) \notin \mathrm{var}(B_{r_i})$ (by variable disjointness), so $\langle x \mapsto 0 \rangle * (\varphi * G)$ remains satisfied by $\alpha_i$. Thus $\varphi * G$ has no forced literals at all, so $\mathrm{r}_{k+1}(\varphi * G) = \varphi * G$ has no forced literals.
- **Case 3: Exactly one factor $B_j$ is satisfiable, and all $k$ remaining factors $B_r$ ($r \neq j$) are unsatisfiable.** Let $H := \mathrm{r}_{k+1}(\varphi * G)$. Since $\mathrm{r}_{k+1}$ applies only forced assignments (Lemma 1(1)), $H = \psi * (\varphi * G) = (\psi * B_j) \lor (\psi * B')$ for some partial assignment $\psi$ disjoint from $\varphi$, where $B' := \bigvee_{r \neq j} B_r$ (with $B' := \{\bot\}$ if $k = 0$). Also $H$ is satisfiable (since $\varphi * G$ is satisfiable). Because each $\psi * B_r$ ($r \neq j$) remains unsatisfiable, $\psi * B_j$ must be satisfiable. If $\psi * B_j = \top$, then $H = \top$ has no forced literals. Otherwise $\psi * B_j \neq \emptyset$.

  Suppose for contradiction that some literal $x \in \mathrm{lit}(H)$ is forced for $H$ (i.e., $\langle x \mapsto 0 \rangle * H$ is unsatisfiable). Since $\psi * B_j$ is satisfiable, we must have $\mathrm{var}(x) \in \mathrm{var}(\psi * B_j)$, and since $\psi * B'$ is unsatisfiable, $\langle x \mapsto 0 \rangle * (\psi * B_j)$ must be unsatisfiable. Thus $x \in \mathrm{lit}(\psi * B_j)$ is forced for $\psi * B_j = (\psi \cup \varphi) * A_j$. Because $A_j \in \mathcal{PC}_1$, $\mathrm{r}_1(\psi * B_j)$ has no forced literals in $\mathrm{lit}(\mathrm{r}_1(\psi * B_j))$, so $\mathrm{r}_1(\psi * B_j) \neq \psi * B_j$. Hence there exists $y \in \mathrm{lit}(\psi * B_j)$ with $\mathrm{r}_0(\langle y \mapsto 0 \rangle * (\psi * B_j)) = \{\bot\}$; since $\psi * B_j$ is satisfiable, $\bot \notin \psi * B_j$, so $\{y\} \in \psi * B_j$.

  Therefore $\{y\} \lor (\psi * B') \subseteq H$. Because $\psi * B'$ is unsatisfiable, $\psi * B' \neq \emptyset$, so $y \in \mathrm{lit}(H)$ (by variable disjointness, $\{y\} \cup D$ is complement-free for any $D \in \psi * B'$). Moreover, $\psi * B' \subseteq \langle y \mapsto 0 \rangle * H$.
  - If $k = 0$, then $\psi * B' = \{\bot\}$, so $\bot \in \langle y \mapsto 0 \rangle * H$ and $\mathrm{r}_0(\langle y \mapsto 0 \rangle * H) = \{\bot\}$.
  - If $k \ge 1$, then each $\psi * B_r = (\psi \cup \varphi) * A_r$ ($r \neq j$) is unsatisfiable with $A_r \in \mathcal{PC}_1 \subseteq \mathcal{UC}_1$, so $\mathrm{r}_1(\psi * B_r) = \{\bot\}$. By Lemma 3 ($t = k$), $\mathrm{r}_k(\psi * B') = \{\bot\}$, and by Lemma 1(4), $\mathrm{r}_k(\langle y \mapsto 0 \rangle * H) = \{\bot\}$.

  In both cases, $y \in \mathrm{lit}(H)$ triggers $\mathrm{r}_{k+1}$ on $H$, contradicting that $H = \mathrm{r}_{k+1}(\varphi * G)$ is a fixed point of $\mathrm{r}_{k+1}$.

Hence $G \in \mathcal{PC}_{k+1}$. $\square$

**Corollary 1.** For every $k \in \mathbb{N}_0$ and $n \in \mathbb{N}$, $F_n \in \mathcal{PC}_{k+1}$.

*Proof.* For $n < 6(k+1)$, $F_n = \{\{y_1\}, \dots, \{y_n\}\}$ satisfies $\mathrm{r}_1(\varphi * F_n) \in \{\top, \{\bot\}\}$ for all $\varphi$, so $F_n \in \mathcal{PC}_1 \subseteq \mathcal{PC}_{k+1}$. For $n \ge 6(k+1)$, Lemmas 2 and 4 give $G_{k, m} \in \mathcal{PC}_{k+1}$. For $F_n = G_{k, m} \cup \{\{y_1\}, \dots, \{y_d\}\}$ and any $\varphi \in \mathcal{PASS}$: if $\varphi$ sets some $y_r \mapsto 0$, then $\bot \in \varphi * F_n$ and $\mathrm{r}_{k+1}(\varphi * F_n) = \{\bot\}$; otherwise, $\mathrm{r}_{k+1}$ sets every unassigned $y_r \mapsto 1$ (since $\bot \in \langle y_r \mapsto 0 \rangle * (\varphi * F_n)$), reducing $\varphi * F_n$ to $\varphi' * G_{k, m}$ (where $\varphi'$ is $\varphi$ restricted to $\mathrm{var}(G_{k, m})$), so $\mathrm{r}_{k+1}(\varphi * F_n) = \mathrm{r}_{k+1}(\varphi' * G_{k, m})$ has no forced literals. $\square$

---

## 4. Exponential Lower Bound for Equivalent $\mathcal{WC}_k$ Clause-Sets

**Lemma 5 (Prime implicates of $A(m)$).** For every $m \ge 1$ and every $b = (b_1, \dots, b_m) \in \{0, 1\}^m$, the clause
$$C(b) := \{z_{1, b_1}, \dots, z_{m, b_m}\}$$
is a prime implicate of $A(m)$.

*Proof.* *Implicate:* Start from $\{v_1, \dots, v_m\} \in A(m)$ and resolve successively with $\{\bar v_i, z_{i, b_i}\} \in A(m)$ on $v_i$ for $i = 1, \dots, m$; the result is $C(b)$.

*Primality (minimality):* Fix any $r \in \{1, \dots, m\}$ and consider the total assignment $\alpha$ defined by:
$$\alpha(v_r) = 1, \quad \alpha(z_{r, b_r}) = 1, \quad \alpha(z_{r, 1 - b_r}) = 1,$$
and for all $i \neq r$:
$$\alpha(v_i) = 0, \quad \alpha(z_{i, b_i}) = 0, \quad \alpha(z_{i, 1 - b_i}) = 1.$$
Check $A(m)$ under $\alpha$: $\{v_1, \dots, v_m\}$ is satisfied by $v_r = 1$; $\{\bar v_r, z_{r, 0}\}$ and $\{\bar v_r, z_{r, 1}\}$ are satisfied by $z_{r, 0} = z_{r, 1} = 1$; and for every $i \neq r$, $\{\bar v_i, z_{i, 0}\}$ and $\{\bar v_i, z_{i, 1}\}$ are satisfied by $v_i = 0$. Meanwhile, $\alpha$ sets $z_{r, b_r} = 1$ and $z_{i, b_i} = 0$ for all $i \neq r$, so $\alpha$ falsifies $C(b) \setminus \{z_{r, b_r}\}$. Hence no proper subset of $C(b)$ is an implicate of $A(m)$. $\square$

---

**Lemma 6 ($\mathcal{WC}_k$ lower bound on $G_{k, m}$).** Let $k \in \mathbb{N}_0$, $m \ge 1$, and let $G' \in \mathcal{CLS}$ be any clause-set equivalent to $G_{k, m}$ with $G' \in \mathcal{WC}_k$. Then $c(G') \ge 2^m$.

*Proof.* For each $j \in \{1, \dots, k+1\}$ and $b \in \{0, 1\}^m$, let $C_j(b) := \{z^{(j)}_{1, b_1}, \dots, z^{(j)}_{m, b_m}\}$, which is a prime implicate of $A_j$ by Lemma 5.

**Claim.** For every clause $D \in G'$ and every $j \in \{1, \dots, k+1\}$, the restriction $D_j := D \cap \mathrm{lit}(A_j)$ is an implicate of $A_j$.

*Proof of Claim.* Since $G'$ is equivalent to $G_{k, m}$, $D$ is an implicate of $G_{k, m} = A_1 \lor \dots \lor A_{k+1}$. Suppose for contradiction that $D_j$ is not an implicate of $A_j$. Then there exists a total assignment $\alpha_j$ on $\mathrm{var}(A_j)$ that satisfies $A_j$ and falsifies $D_j$. For every other literal $x \in D \setminus D_j$, set $x \mapsto 0$ (possible since $D$ is complement-free and all variables in $D \setminus D_j$ are disjoint from $\mathrm{var}(A_j)$), and assign any remaining variables arbitrarily. The resulting total assignment $\alpha$ satisfies $A_j$, hence satisfies $G_{k, m} = A_1 \lor \dots \lor A_{k+1}$, yet falsifies $D$, a contradiction. $\square$

Now suppose for contradiction that $c(G') < 2^m$. For each $j \in \{1, \dots, k+1\}$, each clause $D \in G'$ has a unique subset $D_j = D \cap \mathrm{lit}(A_j)$, so $D_j$ can equal $C_j(b)$ for at most one $b \in \{0, 1\}^m$. Hence
$$\bigl|\{b \in \{0, 1\}^m : \exists D \in G' \text{ with } D \cap \mathrm{lit}(A_j) = C_j(b)\}\bigr| \le c(G') < 2^m.$$
Therefore, for each $j \in \{1, \dots, k+1\}$, we may choose a vector $b^{(j)} \in \{0, 1\}^m$ such that
$$D \cap \mathrm{lit}(A_j) \neq C_j(b^{(j)}) \qquad \text{for all } D \in G'. \tag{$\star$}$$
Put $C := \bigcup_{j=1}^{k+1} C_j(b^{(j)})$, and let $\varphi \in \mathcal{PASS}$ be the partial assignment setting every literal in $C$ to $0$.

1. **$\varphi * G'$ is unsatisfiable:** Since each $C_j(b^{(j)})$ is an implicate of $A_j$, any total assignment satisfying $G_{k, m} = A_1 \lor \dots \lor A_{k+1}$ satisfies some $A_j$, hence satisfies $C_j(b^{(j)}) \subseteq C$. Thus $C$ is an implicate of $G_{k, m}$ and hence of $G'$, so $\varphi * G' \in \mathcal{USAT}$.
2. **Every clause in $\varphi * G'$ has length at least $k + 1$:** Let $D \in G'$ be any clause not satisfied by $\varphi$, so its residual clause in $\varphi * G'$ is $D \setminus C$. Suppose for contradiction that $|D \setminus C| \le k$. Because the sets $D_j \setminus C_j(b^{(j)})$ ($1 \le j \le k+1$) are pairwise disjoint subsets of $D \setminus C$, we have
   $$\sum_{j=1}^{k+1} \bigl|D_j \setminus C_j(b^{(j)})\bigr| \le |D \setminus C| \le k.$$
   By the pigeonhole principle, there exists $j \in \{1, \dots, k+1\}$ such that $|D_j \setminus C_j(b^{(j)})| = 0$, i.e., $D_j \subseteq C_j(b^{(j)})$. By the Claim, $D_j$ is an implicate of $A_j$; by Lemma 5, $C_j(b^{(j)})$ is a prime (minimal) implicate of $A_j$. Hence $D_j = C_j(b^{(j)})$, contradicting $(\star)$.
3. **$\mathrm{whd}(\varphi * G') \ge k + 1$:** Every clause of $\varphi * G'$ has length at least $k + 1 \ge 1$, so $\bot \notin \varphi * G'$. Therefore any resolution refutation of $\varphi * G'$ contains at least one resolution step, and its very first step resolves two clauses from $\varphi * G'$, both of length at least $k + 1$. This is impossible in $k$-resolution (which requires at least one premise of length at most $k$ at every step). Thus $\mathrm{whd}(G') \ge \mathrm{whd}(\varphi * G') \ge k + 1$, contradicting $G' \in \mathcal{WC}_k$.

Hence $c(G') \ge 2^m$. $\square$

**Corollary 2.** For every $k \in \mathbb{N}_0$, every $n \ge 6(k+1)$, and every $F_n' \in \mathcal{WC}_k$ equivalent to $F_n$,
$$\ell(F_n') \ge c(F_n') \ge 2^{\lfloor n / (3k+3) \rfloor}.$$

*Proof.* Let $d = n - 3m(k+1)$ where $m = \lfloor n / (3k+3) \rfloor$, and let $\psi_0 := \{y_1 \mapsto 1, \dots, y_d \mapsto 1\}$. Put $G' := \psi_0 * F_n'$.
- *Equivalence:* Every total assignment $\alpha$ on $\mathrm{var}(G') \cup \mathrm{var}(G_{k,m})$ (note $\mathrm{var}(G') \cap \{y_1, \dots, y_d\} = \emptyset$) extends uniquely to $\alpha \cup \psi_0$, which satisfies $F_n'$ iff it satisfies $F_n = G_{k,m} \cup \{\{y_1\}, \dots, \{y_d\}\}$ iff $\alpha$ satisfies $G_{k,m}$. Hence $G' \equiv G_{k,m}$.
- *Membership $G' \in \mathcal{WC}_k$:* For any $\varphi \in \mathcal{PASS}$ with $\varphi * G' \in \mathcal{USAT}$, restricting $\varphi$ to $\varphi' := \varphi|_{\mathrm{var}(G')}$ leaves $\varphi' * G' = \varphi * G' \in \mathcal{USAT}$, and $\mathrm{var}(\varphi') \cap \{y_1, \dots, y_d\} = \emptyset$. Thus $(\varphi' \cup \psi_0) * F_n' = \varphi' * G' \in \mathcal{USAT}$, so $\mathrm{whd}(\varphi * G') = \mathrm{whd}((\varphi' \cup \psi_0) * F_n') \le \mathrm{whd}(F_n') \le k$.
- *Size:* Since $\psi_0$ only removes or shortens clauses, $c(F_n') \ge c(G')$. By Lemma 6, $c(G') \ge 2^m$. Finally, since $G_{k,m}$ is satisfiable and not $\top$, every clause of $G'$ is nonempty, so $\ell(F_n') \ge \ell(G') \ge c(G') \ge 2^m$. (Indeed, even more simply, for every clause $D \in F_n'$ not satisfied by $\psi_0$, $|D| \ge |D \setminus \{\bar y_1, \dots, \bar y_d\}| \ge 1$, because $\bot \notin G'$ as $G_{k,m}$ is satisfiable.)

Since $2^{\lfloor n / (3k+3) \rfloor}$ grows faster than every polynomial in $n$ for fixed $k \in \mathbb{N}_0$, no sequence $(F_n')$ with $F_n' \in \mathcal{WC}_k$ and $F_n' \equiv F_n$ has polynomially bounded $\ell(F_n')$. This completes the proof of `con:sepsharp` for all $k \in \mathbb{N}_0$. $\square$
