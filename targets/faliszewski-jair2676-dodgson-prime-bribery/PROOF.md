# Disproof of Faliszewski–Hemaspaandra–Hemaspaandra (2009) Conjecture on $\mathrm{Dodgson}'$ Bribery

**Target:** P. Faliszewski, E. Hemaspaandra, and L. A. Hemaspaandra, *How Hard Is Bribery in Elections?*, *Journal of Artificial Intelligence Research* **35** (2009), pp. 485–532, §5, p. 526 (`doi:10.1613/jair.2676`, `jair:10614`, `arXiv:cs/0608081`).

**Conjecture (p. 526):**
> "Note that even though computing $\mathrm{Dodgson}'$ winners for a fixed number of candidates is a polynomial-time procedure, this does not immediately imply that the bribery problem is easy for $\mathrm{Dodgson}'$, and we conjecture that it is not."

**Outcome:** **Disproved.** In fact, $\mathrm{Dodgson}'\text{-}\{\text{succinct}\}\text{-bribery}$ (both non-unique and unique winner variants, with multiplicities and budget encoded in binary) is not only in $\mathrm{P}$ for every fixed number of candidates $m = |C|$, it is even fixed-parameter tractable ($\mathrm{FPT}$) parameterized by $m$: solvable in time $H(m) \cdot \mathrm{poly}(\log(S + 1))$ for a computable function $H$, where $S$ is the total number of voters. The proof is completely self-contained, elementary, and uses bounded Cooper quantifier elimination (no reliance on Kannan's Partitioning Theorem, disproved by Nguyen–Pak 2017). An independent fixed-$m$ $\mathrm{P}$ proof via Barvinok–Woods (2003) short rational generating functions is noted in Remark 1, and an elementary $m = 3$ closed form yielding direct Lenstra ILPs is given in Remark 2.

---

## 1. Definitions and Conventions

Fix a candidate set $C = \{1, \dots, m\}$ with $m \ge 1$, and enumerate all $M = m!$ strict linear orders over $C$ as $o_1, \dots, o_M$. Write $a \succ_j b$ if order $o_j$ strictly prefers $a$ to $b$.

An unweighted, unit-price profile is represented succinctly as a vector $N = (N_1, \dots, N_M) \in \mathbb{Z}_{\ge 0}^M$ of binary-encoded multiplicities, with total voter count $S = \sum_{i=1}^M N_i$. (Duplicate input rows with the same preference order are summed in polynomial time; omitted orders receive $N_i = 0$.) An instance of $\mathrm{Dodgson}'\text{-}\{\text{succinct}\}\text{-bribery}$ consists of $(C, N, p, k)$ with preferred candidate $p \in C$ and binary-encoded integer budget $k \in \mathbb{Z}_{\ge 0}$. (In the nonsuccinct variant, voters are listed individually, so $S \le |\text{input}|$.)

A **bribery** chooses a matrix $b = (b_{i,j})_{1 \le i,j \le M} \in \mathbb{Z}_{\ge 0}^{M^2}$ specifying how many voters of type $o_i$ are overwritten to $o_j$, subject to
$$\sum_{j=1}^M b_{i,j} = N_i \quad (\forall i \in [M]), \qquad \sum_{\substack{1 \le i,j \le M \\ i \neq j}} b_{i,j} \le k.$$
The resulting post-bribery profile is $n'(b) = (n'_1(b), \dots, n'_M(b))$ with $n'_j(b) = \sum_{i=1}^M b_{i,j}$ (so $\sum_{j=1}^M n'_j(b) = S$). Notice that allowing $b_{i,j} > 0$ and $b_{j,i} > 0$ simultaneously never creates spurious feasible profiles: any matrix $b$ satisfying the constraints defines a genuine bribery of $\sum_{i \neq j} b_{i,j} \le k$ voters yielding profile $n'(b)$, and conversely every bribery of at most $k$ voters induces such a matrix $b$.

A candidate $c \in C$ is a **Condorcet winner** in a profile $n \in \mathbb{Z}_{\ge 0}^M$ if for every $q \in C \setminus \{c\}$,
$$\sum_{j : c \succ_j q} n_j \;>\; \sum_{j : q \succ_j c} n_j.$$
For a profile $n$ with $S = \sum_{j=1}^M n_j \ge 1$, the **$\mathrm{Dodgson}'$ score** $\mathrm{score}'(c, n)$ (FHH09, p. 525) is the minimum number of voters whose preference lists must be overwritten (each at unit cost) to make $c$ a Condorcet winner. Candidate $p$ is a **non-unique winner** if $\mathrm{score}'(p, n') \le \mathrm{score}'(c, n')$ for all $c \in C \setminus \{p\}$, and a **unique winner** if $\mathrm{score}'(p, n') < \mathrm{score}'(c, n')$ for all $c \in C \setminus \{p\}$. (For $m = 1$, $p$ is trivially the unique winner. For $S = 0$ and $m \ge 2$, all candidates tie identically, so the answer is YES in the non-unique case and NO in the unique case.)

---

## 2. Linear Characterization of $\mathrm{score}'(c, n) \le t$

For each $c \in C$, fix one arbitrary strict linear order $\pi_c^*$ ranking $c$ first.

**Lemma 1 (Monotonicity and Linear Certificate).** Let $S = \sum_{j=1}^M n_j \ge 1$, $c \in C$, and $t \in \mathbb{Z}$. Then $\mathrm{score}'(c, n) \le t$ if and only if there exists $y = (y_1, \dots, y_M) \in \mathbb{Z}^M$ satisfying the system $\mathrm{cert}'(c, n, y, t)$:
$$0 \le y_j \le n_j \quad (\forall j \in [M]), \qquad \sum_{j=1}^M y_j \le t, \qquad 2 \sum_{j : q \succ_j c} (n_j - y_j) \le S - 1 \quad (\forall q \in C \setminus \{c\}).$$
Moreover, $0 \le \mathrm{score}'(c, n) \le S$ for every $c \in C$ and every profile $n$ with $S \ge 1$.

*Proof.* ($\Rightarrow$) Suppose overwriting a multiset of voters with counts $y_j$ of type $o_j$ ($0 \le y_j \le n_j$, $\sum_{j=1}^M y_j \le t$) to arbitrary orders makes $c$ a Condorcet winner. Replacing every overwritten voter's new ballot with $\pi_c^*$ can only increase or preserve the number of voters ranking $c \succ q$ (and decrease or preserve the number ranking $q \succ c$) for every $q \in C \setminus \{c\}$, so $c$ remains a Condorcet winner. In the resulting profile, for each $q \in C \setminus \{c\}$, the number of voters ranking $q \succ c$ is $A_q = \sum_{j : q \succ_j c} (n_j - y_j)$, and since all remaining $S - A_q$ voters rank $c \succ q$, the strict-majority condition $S - A_q > A_q$ is equivalent (for integers $A_q, S$) to $2 A_q \le S - 1$.

($\Leftarrow$) Given $y \in \mathbb{Z}^M$ satisfying $\mathrm{cert}'(c, n, y, t)$, overwrite $y_j$ voters of type $o_j$ to $\pi_c^*$ for each $j \in [M]$. This performs $\sum_{j=1}^M y_j \le t$ overwrites, and for every $q \in C \setminus \{c\}$ the count of voters ranking $q \succ c$ is $A_q = \sum_{j : q \succ_j c} (n_j - y_j) \le (S - 1)/2$, so $S - A_q > A_q$ and $c$ is a Condorcet winner.

Finally, $y = n$ satisfies $\mathrm{cert}'(c, n, n, S)$ because $2 \cdot 0 = 0 \le S - 1$ for $S \ge 1$, giving $0 \le \mathrm{score}'(c, n) \le S$. $\blacksquare$

*(Note: if $t < 0$, then $y_j \ge 0$ and $\sum_j y_j \le t$ are unsatisfiable, matching $\mathrm{score}'(c, n) \ge 0$.)*

---

## 3. Self-Contained Bounded Cooper Quantifier Elimination

We work with quantifier-free formulas in extended Presburger arithmetic over integer variables $x_1, \dots, x_r \in \mathbb{Z}$ built using only $\land$ and $\lor$ from three kinds of **literals**:
- **(I)** linear inequalities $\sum_{i=1}^r a_i x_i \le c$,
- **(C+)** positive congruences $\sum_{i=1}^r a_i x_i \equiv c \pmod{p}$,
- **(C−)** negated congruences $\neg\bigl(\sum_{i=1}^r a_i x_i \equiv c \pmod{p}\bigr)$,

with $a_i, c \in \mathbb{Z}$ and $p \in \mathbb{Z}_{\ge 1}$. Call such a formula **clean**. Notice that pushing $\neg$ to the leaves via De Morgan's laws and replacing each negated inequality $\neg(a \cdot x \le c)$ with $-a \cdot x \le -c - 1$ (and swapping (C+) $\leftrightarrow$ (C−)) produces an equivalent clean formula $\mathrm{NNF}_{\le}(\neg \Phi)$ with the same literal count, the same coefficient/modulus bound, and constants increased in absolute value by at most $1$.

For a clean formula $\Phi$, let $L(\Phi)$ be its number of literal occurrences, $\alpha(\Phi) \ge 1$ be an upper bound on all $|a_i|$ and all moduli $p$, and $\beta(\Phi) \ge 1$ be an upper bound on all $|c|$.

**Lemma 2 (Bounded Cooper Elimination).** Let $n \ge 0$, let $B_1, \dots, B_n \in \mathbb{Z}_{\ge 0}$, let $Q_1, \dots, Q_n \in \{\exists, \forall\}$, and let $\Phi(x_1, \dots, x_n)$ be a clean formula with $L(\Phi) \le L_0$, $\alpha(\Phi) \le \alpha_0$, $\beta(\Phi) \le \beta_0$, and $B_r \le \beta_0$ for all $r$. There is an explicit computable function $H(n, L_0, \alpha_0)$ such that the sentence
$$\Psi \;\equiv\; Q_1 x_1 \in [0, B_1]\;\cdots\;Q_n x_n \in [0, B_n]\; \Phi(x_1, \dots, x_n)$$
can be decided in time $H(n, L_0, \alpha_0) \cdot \mathrm{poly}(\log(\beta_0 + 1))$.

*Proof.* We eliminate the innermost quantifier $Q_n x_n \in [0, B_n]$ and induct on $n$. In the base case $n = 0$, $\Phi$ is a Boolean combination of at most $L_0$ ground atoms $(0 \le c)$ and $(0 \equiv c \pmod{p})$ (and negated congruences) with $1 \le p \le \alpha_0$ and $|c| \le \beta_0$; evaluating all atoms and the Boolean tree takes time $O(L_0 \cdot \mathrm{poly}(\log \alpha_0, \log(\beta_0 + 1)))$.

For $n \ge 1$, put $\Phi' = \Phi$ if $Q_n = \exists$ and $\Phi' = \mathrm{NNF}_{\le}(\neg \Phi)$ if $Q_n = \forall$, and let
$$\theta(x_1, \dots, x_n) \;\equiv\; (0 \le x_n) \land (x_n \le B_n) \land \Phi'(x_1, \dots, x_n).$$
Then $\theta$ is clean with $L_1 \le L_0 + 2$, $\alpha_1 \le \alpha_0$, $\beta_1 \le \beta_0 + 1$, and $Q_n x_n \in [0, B_n]\,\Phi$ is equivalent to $\exists x_n \in \mathbb{Z}\,\theta$ (when $Q_n = \exists$) or $\neg \exists x_n \in \mathbb{Z}\,\theta$ (when $Q_n = \forall$).

*Step 1 (Unit coefficients on $x_n$).* Let $A$ be the set of $|a_n| \neq 0$ appearing as coefficients of $x_n$ in literals of $\theta$. Since $(0 \le x_n)$ appears in $\theta$, $A$ is nonempty, $|A| \le L_1$, and every element lies in $\{1, \dots, \alpha_1\}$. Let $\mu = \operatorname{lcm}(A)$, so $1 \le \mu \le \alpha_1^{L_1}$. Transform each literal of $\theta$ with $a_n \neq 0$ by setting $q = \mu / |a_n| \in \{1, \dots, \mu\}$:
- Multiply an inequality $a_n x_n + t \le c$ by the positive integer $q$, yielding $\operatorname{sgn}(a_n)(\mu x_n) + q t \le q c$.
- Multiply a congruence $a_n x_n + t \equiv c \pmod{p}$ (or its negation) by $q > 0$, yielding $\operatorname{sgn}(a_n)(\mu x_n) + q t \equiv q c \pmod{qp}$ (note $u \equiv v \pmod p \iff qu \equiv qv \pmod{qp}$), and if $\operatorname{sgn}(a_n) = -1$ negate both sides to obtain $(\mu x_n) - qt \equiv -qc \pmod{qp}$.

Literals with $a_n = 0$ are unchanged. Replace $\mu x_n$ by a fresh variable $x'_n$ and conjoin $(x'_n \equiv 0 \pmod{\mu})$ to obtain a clean formula $\theta_3(x_1, \dots, x_{n-1}, x'_n)$. Because $x_n \mapsto \mu x_n$ is a bijection from $\mathbb{Z}$ to $\mu \mathbb{Z}$,
$$\exists x_n \in \mathbb{Z}\;\theta(x_1, \dots, x_n) \;\iff\; \exists x'_n \in \mathbb{Z}\;\theta_3(x_1, \dots, x_{n-1}, x'_n).$$
Moreover, $\theta_3$ contains the top-level conjunct $(-x'_n \le 0)$, i.e., $0 \le x'_n$, and satisfies
$$L_3 \le L_1 + 1, \qquad \alpha_3 \le \mu \alpha_1 \le \alpha_1^{L_1 + 1}, \qquad \beta_3 \le \mu \beta_1 \le \alpha_1^{L_1}(\beta_0 + 1).$$

*Step 2 (Finite Cooper substitution).* Every literal of $\theta_3$ mentioning $x'_n$ has one of four forms (where $t_i$ is a linear form in $x_1, \dots, x_{n-1}$ with $|a_r| \le \alpha_3$ and $|c_i| \le \beta_3$):
- **(U)** $x'_n + t_1 \le c_1$ (i.e., $x'_n \le c_1 - t_1$),
- **(L)** $-x'_n + t_2 \le c_2$ (i.e., $t_2 - c_2 - 1 < x'_n$),
- **(C+)** $x'_n + t_3 \equiv c_3 \pmod{p}$,
- **(C−)** $\neg(x'_n + t_3 \equiv c_3 \pmod{p})$.

Let $\mathcal{B} = \{t_2 - c_2 - 1 : (-x'_n + t_2 \le c_2) \text{ is a type-(L) literal of } \theta_3\}$ (nonempty since $0 \le x'_n$ contributes $-1 \in \mathcal{B}$, with $|\mathcal{B}| \le L_3$), and let $\mathcal{D}$ be the set of moduli $p$ occurring in type-(C+) and type-(C−) literals (nonempty since $\mu \in \mathcal{D}$). Put $\Delta = \operatorname{lcm}(\mathcal{D})$, so $1 \le \Delta \le \alpha_3^{L_3}$.

We claim that for all $(x_1, \dots, x_{n-1}) \in \mathbb{Z}^{n-1}$,
$$\exists x'_n \in \mathbb{Z}\;\theta_3(x_1, \dots, x_{n-1}, x'_n) \;\iff\; \bigvee_{b \in \mathcal{B}}\;\bigvee_{j=1}^{\Delta} \theta_3(x_1, \dots, x_{n-1}, b + j).$$
The ($\Leftarrow$) direction is immediate because $b + j \in \mathbb{Z}$. For ($\Rightarrow$), let $W = \{w \in \mathbb{Z} : \theta_3(x_1, \dots, x_{n-1}, w)\}$ be nonempty. Since $(0 \le x'_n)$ is a top-level conjunct of $\theta_3$, every $w \in W$ satisfies $w \ge 0$, so $W$ has a least element $w^* \in W$. Thus $w^* - \Delta \notin W$ (as $\Delta \ge 1$). At $w^* - \Delta$ compared to $w^*$:
- literals not mentioning $x'_n$ are unchanged;
- type-(C+) and type-(C−) literals are unchanged because every $p \in \mathcal{D}$ divides $\Delta$;
- every type-(U) literal true at $w^*$ remains true at $w^* - \Delta < w^*$.

Because $\theta_3$ is built from literals using only the monotone connectives $\land$ and $\lor$, at least one type-(L) literal $b < x'_n$ (with $b \in \mathcal{B}$) must be true at $w^*$ and false at $w^* - \Delta$. Thus $w^* - \Delta \le b < w^*$, i.e., $w^* = b + j$ for some $j \in \{1, \dots, \Delta\}$.

Let $\theta_4 = \bigvee_{b \in \mathcal{B}} \bigvee_{j=1}^{\Delta} \theta_3(x_1, \dots, x_{n-1}, b + j)$, and set $\Phi_{\mathrm{new}} = \theta_4$ if $Q_n = \exists$, or $\Phi_{\mathrm{new}} = \mathrm{NNF}_{\le}(\neg \theta_4)$ if $Q_n = \forall$. Substituting $x'_n = t_2 - c_2 - 1 + j$ into any literal of $\theta_3$ yields a clean literal in $x_1, \dots, x_{n-1}$ with variable coefficients bounded by $2\alpha_3$, moduli unchanged ($\le \alpha_3$), and constants bounded by $\beta_3 + (\beta_3 + 1) + \Delta = 2\beta_3 + \Delta + 1$. Thus:
$$L_{\mathrm{new}} \le |\mathcal{B}| \cdot \Delta \cdot L_3 \le L_3^2 \alpha_3^{L_3}, \qquad \alpha_{\mathrm{new}} \le 2\alpha_3, \qquad \beta_{\mathrm{new}} \le 2\beta_3 + \Delta + 2.$$
Crucially, $L_{\mathrm{new}}$ and $\alpha_{\mathrm{new}}$ are bounded by computable functions of $(L_0, \alpha_0)$ alone (independent of $\beta_0$), while
$$\beta_{\mathrm{new}} \le 2\alpha_1^{L_1}(\beta_0 + 1) + \alpha_3^{L_3} + 2 \le M(L_0, \alpha_0) \cdot \beta_0$$
for an explicit computable function $M(L_0, \alpha_0)$ (using $\beta_0 \ge 1$). Thus $\log_2 \beta_{\mathrm{new}} \le \log_2 \beta_0 + \log_2 M(L_0, \alpha_0)$. Computing $\mu, \Delta$ takes time bounded by a function of $(L_0, \alpha_0)$, and building $\Phi_{\mathrm{new}}$ requires $O(L_{\mathrm{new}} \cdot n)$ integer operations on numbers of bit-length $O(\log M(L_0, \alpha_0) + \log(\beta_0 + 1))$. Repeating $n$ times keeps $\log \beta$ additive in $O_n(\log(\beta_0 + 1))$ and keeps $L, \alpha$ bounded purely by computable functions of $(n, L_0, \alpha_0)$, giving total runtime $H(n, L_0, \alpha_0) \cdot \mathrm{poly}(\log(\beta_0 + 1))$. $\blacksquare$

*(Note: Koutecký and Talmon, AAAI 2021, Theorem 2.2, prove a closely related $\mathrm{FPT}(L, \alpha)$ bound for Cooper's algorithm, though their Lemma 2.3 omits the $\mathrm{poly}(\log \beta)$ bit-complexity factor for arithmetic on binary constants; Lemma 2 above is completely self-contained and includes that factor explicitly.)*

---

## 4. Main Theorem

**Theorem 1.** *There is a computable function $H(m)$ such that $\mathrm{Dodgson}'\text{-}\{\text{succinct}\}\text{-bribery}$ (both non-unique and unique winner variants) is solvable in time $H(m) \cdot \mathrm{poly}(\log(S + 1))$, where $m = |C|$ and $S$ is the total number of voters. In particular, it is in $\mathrm{FPT}$ parameterized by $m$, and in $\mathrm{P}$ for every fixed $m$, disproving the conjecture of Faliszewski, Hemaspaandra, and Hemaspaandra (2009, p. 526).*

*Proof.* First handle degenerate inputs in $O(1)$ time: if $m = 1$, return YES; if $S = 0$ and $m \ge 2$, return YES (non-unique) or NO (unique). Replace $k$ by $\min(k, S)$ (since at most $S$ voters exist). Assume now $m \ge 2$, $S \ge 1$, and $0 \le k \le S$.

Let $\delta = 1$ for the non-unique winner problem and $\delta = 0$ for the unique winner problem. Write $n'(b) = (n'_1(b), \dots, n'_M(b))$ with $n'_j(b) = \sum_{i=1}^M b_{i,j}$, and let $\mathrm{valid}(b)$ be the conjunction of $\sum_{j=1}^M b_{i,j} = N_i$ (written as two inequalities for each $i \in [M]$) and $\sum_{i \neq j} b_{i,j} \le k$.

By Lemma 1, there is a valid bribery $b$ making $p$ a winner (resp., unique winner) if and only if there exist $b \in [0, S]^{M^2}$ and $t \in [0, S]$ such that $\mathrm{valid}(b)$, $\mathrm{score}'(p, n'(b)) \le t$, and $\mathrm{score}'(c, n'(b)) \ge t + 1 - \delta$ (i.e., $\neg(\mathrm{score}'(c, n'(b)) \le t - \delta)$) for every $c \in C \setminus \{p\}$.

*(Necessity: set $t = \mathrm{score}'(p, n'(b)) \in [0, S]$; then $\mathrm{score}'(c, n'(b)) \ge t$ for non-unique ($\delta = 1$) and $\ge t + 1$ for unique ($\delta = 0$). Sufficiency: $\mathrm{score}'(p, n'(b)) \le t \le \mathrm{score}'(c, n'(b)) + \delta - 1$ gives $\mathrm{score}'(p, n'(b)) \le \mathrm{score}'(c, n'(b))$ when $\delta = 1$ and $\mathrm{score}'(p, n'(b)) < \mathrm{score}'(c, n'(b))$ when $\delta = 0$.)*

Expanding $\mathrm{score}'(p, n'(b)) \le t$ and $\neg(\mathrm{score}'(c, n'(b)) \le t - \delta)$ via Lemma 1 (noting that for $b \in [0, S]^{M^2}$, any $y$ satisfying $0 \le y_j \le n'_j(b)$ automatically satisfies $y_j \le S$), the instance is a YES-instance if and only if the following sentence holds:
$$\exists b \in [0, S]^{M^2}\;\exists y^{(p)} \in [0, S]^M\;\exists t \in [0, S]\;\forall y \in [0, S]^M\;\Bigl[\mathrm{valid}(b) \;\land\; \mathrm{cert}'(p, n'(b), y^{(p)}, t) \;\land\; \bigwedge_{c \in C \setminus \{p\}} \neg \mathrm{cert}'(c, n'(b), y, t - \delta)\Bigr].$$
*(Here the single universally quantified tuple $y \in [0, S]^M$ suffices for all rivals $c \neq p$ because $\forall y$ distributes over conjunction and $[0, S]^M \neq \emptyset$. Note also that introducing the single existential variable $t$ avoids the naive three-quantifier form $\exists b\,\forall c\,\forall y_c\,\exists y_p$.)*

Convert the bracketed matrix to a clean formula $\Phi$ via $\mathrm{NNF}_{\le}$ (each $\neg \mathrm{cert}'(c, n'(b), y, t - \delta)$ becomes a disjunction of negated linear inequalities rewritten as positive inequalities). Check the parameters:
- Number of variables: $n = M^2 + 2M + 1 = (m!)^2 + 2(m!) + 1$.
- Number of literals: $\mathrm{valid}(b)$ has $2M + 1$ literals, and each $\mathrm{cert}'$ has $2M + 1 + (m - 1) = 2M + m$ literals; thus $L(\Phi) \le 2M + 1 + m(2M + m)$, a function of $m$ alone.
- Variable coefficients: in every constraint (after substituting $n'_j(b) = \sum_{i=1}^M b_{i,j}$, where each $b_{i,j}$ appears at most once per constraint), every coefficient lies in $\{-2, -1, 0, 1, 2\}$, so $\alpha_0 = 2$.
- Constants and box bounds: all $N_i, k, S, S - 1, \delta$ (plus $+1$ from $\mathrm{NNF}_{\le}$) lie in $[-S - 2, S + 2]$, so $\beta_0 = S + 2$ (and $B_r = S \le \beta_0$).

Applying Lemma 2 decides $\Psi$ in time $H(m) \cdot \mathrm{poly}(\log(S + 1))$. Since the binary input encoding has bit-length $\Omega(\max_i \log(N_i + 1)) = \Omega(\log(S + 1) - \log M)$, this is $H'(m) \cdot \mathrm{poly}(|\text{input}|)$, proving $\mathrm{FPT}$ in $m$ and $\mathrm{P}$ for every fixed $m$. $\blacksquare$

---

## 5. Corollary: Succinct $\mathrm{Dodgson}$ and $\mathrm{Young}$ Bribery

**Corollary 1.** *Both $\mathrm{Dodgson}\text{-}\{\text{succinct}\}\text{-bribery}$ and $\mathrm{Young}\text{-}\{\text{succinct}\}\text{-bribery}$ (non-unique and unique winner variants) are solvable in $\mathrm{FPT}$ parameterized by $m = |C|$, and hence in $\mathrm{P}$ for every fixed $m$.*

*Proof.* Handle $m = 1$ and $S = 0$ identically, replace $k \leftarrow \min(k, S)$, and reuse $\mathrm{valid}(b)$ and the exact same quantifier structure with $n'(b)_j = \sum_{i=1}^M b_{i,j}$.

- **$\mathrm{Dodgson}$:** Let $\mathrm{switches}_{i,j} \in \{0, \dots, \binom{m}{2}\}$ be the minimum number of adjacent swaps transforming $o_i$ into $o_j$, and $\mathrm{who}(c, q, j) = +1$ if $c \succ_j q$ else $-1$ (FHH09, Theorem 5.4). For $s = (s_{i,j}) \in [0, S]^{M^2}$ and $t \in [0, \binom{m}{2} S]$, let $\mathrm{cert}_D(c, n', s, t)$ assert $\sum_{j=1}^M s_{i,j} = n'_i$ ($\forall i$), $\sum_{i,j} \mathrm{switches}_{i,j} \cdot s_{i,j} \le t$, and $\sum_{i,j} \mathrm{who}(c, q, j) \cdot s_{i,j} \ge 1$ ($\forall q \neq c$). Since $0 \le \mathrm{score}_D(c, n') \le \binom{m}{2} S$ for $S \ge 1$ (swap every voter to $\pi_c^*$), the instance is a YES-instance iff
  $$\exists b \in [0, S]^{M^2}\;\exists s^{(p)} \in [0, S]^{M^2}\;\exists t \in [0, \tbinom{m}{2} S]\;\forall s \in [0, S]^{M^2}\;\Bigl[\mathrm{valid}(b) \land \mathrm{cert}_D(p, n'(b), s^{(p)}, t) \land \bigwedge_{c \neq p} \neg\mathrm{cert}_D(c, n'(b), s, t - \delta)\Bigr].$$
  Here $n = 3M^2 + 1$, $L_0 = \mathrm{poly}(M)$, $\alpha_0 = \max(2, \binom{m}{2})$, and $\beta_0 = \binom{m}{2} S + 2$. Lemma 2 decides this in time $H_D(m) \cdot \mathrm{poly}(\log(S + 1))$.

- **$\mathrm{Young}$:** For $r = (r_1, \dots, r_M) \in [0, S]^M$ and $t \in [0, S - 1]$, let $\mathrm{cert}_Y(c, n', r, t)$ assert $r_j \le n'_j$ ($\forall j$), $\sum_{j=1}^M r_j \le t$, and $\sum_{j=1}^M \mathrm{who}(c, q, j) (n'_j - r_j) \ge 1$ ($\forall q \neq c$) (FHH09, Theorem 5.5). Note that removing all $S$ voters makes the pairwise sum $0 \not\ge 1$, so strict inequality forbids the empty election automatically; thus $\mathrm{score}_Y(c, n') \in \{0, \dots, S - 1\} \cup \{\infty\}$ (or $S$ if unachievable candidates are assigned score $S$, which yields the exact same comparison). For unique winner ($\delta = 0$):
  $$\exists b \in [0, S]^{M^2}\;\exists r^{(p)} \in [0, S]^M\;\exists t \in [0, S - 1]\;\forall r \in [0, S]^M\;\Bigl[\mathrm{valid}(b) \land \mathrm{cert}_Y(p, n'(b), r^{(p)}, t) \land \bigwedge_{c \neq p} \neg\mathrm{cert}_Y(c, n'(b), r, t)\Bigr].$$
  For non-unique winner ($\delta = 1$), take the disjunction of the analogous sentence (with $t - 1$ inside $\neg\mathrm{cert}_Y$) and $\exists b \in [0, S]^{M^2}\;\forall r \in [0, S]^M\;\bigl[\mathrm{valid}(b) \land \bigwedge_{c \in C} \neg\mathrm{cert}_Y(c, n'(b), r, S - 1)\bigr]$ (covering ties when all candidates have score $\infty$ / $S$; drop this second disjunct if such candidates are ineligible to win). Here $n = M^2 + 2M + 1$, $L_0 = \mathrm{poly}(M)$, $\alpha_0 = 2$, and $\beta_0 = S + 2$. Lemma 2 decides both disjuncts in time $H_Y(m) \cdot \mathrm{poly}(\log(S + 1))$. $\blacksquare$

---

## 6. Remarks

**Remark 1 (Independent fixed-$m$ $\mathrm{P}$ proof via Barvinok–Woods 2003).** For every fixed $m$, Theorem 1 also follows immediately from the short rational generating function framework of Barvinok and Woods (*J. Amer. Math. Soc.* **16**(4), 2003, pp. 957–979, `arXiv:math/0211146`), which does not use Kannan's Partitioning Theorem (as also confirmed by Nguyen and Pak, *FOCS 2017*, `arXiv:1708.08179v3`):
1. Let $d_1 = M^2 + M + 1$, and let $Q \subset [0, S]^{d_1}$ be the bounded rational polytope of $x = (b, y^{(p)}, t)$ satisfying $\mathrm{valid}(b)$, $0 \le t \le S$, and $\mathrm{cert}'(p, n'(b), y^{(p)}, t)$. Compute the short rational generating function $f(Q \cap \mathbb{Z}^{d_1}; z)$ (at most $d_1$ binomials per denominator) in polynomial time by Barvinok–Woods Theorem 3.1.
2. For each $c \in C \setminus \{p\}$, let $P_c \subset [0, S]^{d_1 + M}$ be the bounded rational polytope of $(x, y)$ with $x \in Q$ and $\mathrm{cert}'(c, n'(b), y, t - \delta)$. Let $T(x, y) = x$ and $S_c = T(P_c \cap \mathbb{Z}^{d_1 + M}) \subseteq Q \cap \mathbb{Z}^{d_1}$. Compute $f(S_c; z)$ (at most $s = s(d_1 + M)$ binomials per denominator) in polynomial time by Barvinok–Woods Theorem 1.7 (Projection Theorem).
3. Pad denominators up to $s' = \max(d_1, s)$ (constant factor $2^{s'}$; Barvinok–Woods §2, p. 6), and compute $h(z) = f\bigl((Q \cap \mathbb{Z}^{d_1}) \setminus \bigcup_{c \neq p} S_c;\, z\bigr)$ in polynomial time via Barvinok–Woods Corollary 3.7 (Boolean combination of the fixed number $m$ of finite sets, built on Theorem 3.6 Hadamard product).
4. Since $(Q \cap \mathbb{Z}^{d_1}) \setminus \bigcup_{c \neq p} S_c$ is finite, $h(z)$ is a Laurent polynomial, so $\mathbf{1} = (1, \dots, 1)$ is a regular point. Evaluate $h(\mathbf{1}) = \bigl|(Q \cap \mathbb{Z}^{d_1}) \setminus \bigcup_{c \neq p} S_c\bigr|$ in polynomial time via Barvinok–Woods Theorem 2.6 (and its Remark at $\mathbf{1}$), and return YES iff $h(\mathbf{1}) \ge 1$.

**Remark 2 (Elementary closed form for $m = 3$).** When $m = 3$ with $C = \{c, a, b\}$ and $S \ge 1$, let $w(c, q) = \sum_{j : c \succ_j q} n_j$, let $d_q = \max\bigl(0, \lceil \frac{S+1}{2} \rceil - w(c, q)\bigr)$ for $q \in \{a, b\}$, and let $B_c = n_{a \succ b \succ c} + n_{b \succ a \succ c}$ be the number of voters ranking $c$ strictly last. Then
$$\mathrm{score}'(c, n) = \max(d_a, d_b, d_a + d_b - B_c).$$
*Proof.* Overwriting a voter to $c \succ a \succ b$ increases both $w(c, a)$ and $w(c, b)$ by $1$ if the voter is in $B_c$, increases only $w(c, a)$ if the voter is $a \succ c \succ b$ (count $n_{acb}$), increases only $w(c, b)$ if the voter is $b \succ c \succ a$ (count $n_{bca}$), and increases neither otherwise. Thus any $y$ voters reducing deficits by at least $(d_a, d_b)$ must satisfy $y \ge d_a$, $y \ge d_b$, and $2y - (y - u) \ge d_a + d_b \implies y \ge d_a + d_b - u \ge d_a + d_b - B_c$ (where $u \le B_c$ is the count of overwritten $B_c$-voters). Conversely, since $S - w(c, q) = B_c + n_{q c \bar{q}} \ge S - \lceil \frac{S+1}{2} \rceil + d_q \ge d_q$ for $S \ge 1$:
- if $d_b = 0$ (symmetrically $d_a = 0$), overwrite $d_a$ voters ranking $a \succ c$ (total $d_a$);
- if $d_a, d_b \ge 1$ and $B_c \ge \min(d_a, d_b)$ (say $d_a \ge d_b$), overwrite $d_b$ voters from $B_c$ and $d_a - d_b$ remaining voters ranking $a \succ c$ (possible since $B_c - d_b + n_{acb} = S - w(c, a) - d_b \ge d_a - d_b$; total $d_a$);
- if $d_a, d_b \ge 1$ and $B_c < \min(d_a, d_b)$, overwrite all $B_c$ voters from $B_c$, $d_a - B_c$ from $n_{acb}$ (possible since $n_{acb} = S - w(c, a) - B_c \ge d_a - B_c$), and $d_b - B_c$ from $n_{bca}$ (disjoint; total $d_a + d_b - B_c$). $\blacksquare$

This gives a direct proof of fixed-$m = 3$ $\mathrm{Dodgson}'\text{-}\{\text{succinct}\}\text{-bribery} \in \mathrm{P}$ via a constant number of Lenstra ILPs (expanding each $\max$ into a finite disjunction of linear systems).
