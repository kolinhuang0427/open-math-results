# Polynomial-Size s-Linear Resolution Refutations of $\mathrm{Ord}_n$, $\mathrm{GGT}_n$, and $GT'_{n,\rho}$

## Main Results

Using the exact definitions of Buss and Johannsen (*On Linear Resolution*, JSAT 10(1):23–35, 2016/2017, `DOI:10.3233/SAT190112`, Definitions 2, 4, 13, and Section 3) and Alekhnovich, Johannsen, Pitassi, and Urquhart (`AJPU07`, *Theory of Computing* 3(5):81–102, 2007, Definition 3.3 and Theorem 3.10):

- **Theorem 1 ($\mathrm{Ord}_n$).** For every integer $n \ge 4$, the ordering principle $\mathrm{Ord}_n$ has an s-linear resolution refutation of exactly
  $$\frac{4}{3} n^3 - 6 n^2 + \frac{29}{3} n + 1 = O(n^3)$$
  inferences, in which every backarc satisfies the *strict* subsumption condition $C_{i+1} \subsetneq C_i$.
- **Corollary 1 (Tree-like vs. s-linear).** Tree-like resolution does not simulate s-linear resolution (even for refutations; exponential separation via Bonet–Galesi 2001).
- **Theorem 2 ($\mathrm{GGT}_n$).** For every integer $n \ge 5$ and every legal guard assignment $(r, s)$ in Buss and Johannsen's guarded ordering principle $\mathrm{GGT}_n$, there is an s-linear resolution refutation of $\mathrm{GGT}_n$ with at most $4n^3 - 18n^2 + 29n + 3 = O(n^3)$ inferences, with strict subsumption on every backarc.
- **Theorem 3 ($GT'_{n,\rho}$ of `AJPU07`).** For every integer $n \ge 4$ and *every* guard function $\rho : T \to X$ in `AJPU07` Definition 3.3 (using all $n(n-1)$ separate variables $x_{i,j}$ with equivalence axioms $x_{i,j} \leftrightarrow \neg x_{j,i}$, allowing arbitrary overlaps between $\rho(i,j,k)$ and $\{i,j,k\}$), there is an s-linear resolution refutation of $GT'_{n,\rho}$ of size $O(n^3)$ inferences, with strict subsumption on every backarc.
- **Corollary 2 (Regular vs. s-linear).** Regular resolution does not simulate s-linear resolution (even for refutations; exponential separation via `AJPU07` Theorem 3.10, which gives a $2^{n/200}$ regular resolution lower bound for $GT'_{n,\rho}$).

This resolves in the negative the two open questions from Buss and Johannsen (Section 3, p. 10): *"Does tree-like resolution simulate s-linear resolution?"* and *"Does regular resolution simulate s-linear resolution?"* (The converse direction—whether s-linear simulates regular resolution—remains open.)

---

## Proof of Theorem 1 ($\mathrm{Ord}_n$)

We follow Buss and Johannsen's convention (`linres.pdf`, p. 8): only variables $x_{i,j}$ for $1 \le i < j \le n$ exist, and for $j > i$ the notation $x_{j,i}$ abbreviates $\bar{x}_{i,j}$ (so $\bar{x}_{j,i} \equiv x_{i,j}$). Clauses are non-tautological sets of literals. Recall the axioms of $\mathrm{Ord}_n$:
- $M_i^{(n)} := \bigvee_{j \in [n]\setminus\{i\}} x_{i,j}$ for $1 \le i \le n$;
- $T_{i,j,k} := \bar{x}_{i,j} \vee \bar{x}_{j,k} \vee \bar{x}_{k,i} = \bar{x}_{i,j} \vee x_{k,j} \vee x_{i,k}$ for all distinct $i, j, k \in [n]$.

More generally, for $1 \le i \le m \le n$, define
$$M_i^{(m)} := \bigvee_{j \in [m]\setminus\{i\}} x_{i,j}.$$

Recall Definition 2: a sequence $C_0, C_1, \dots, C_L$ of non-tautological clauses is an *s-linear resolution refutation* of $\Gamma$ if $C_0 \in \Gamma$, $C_L = \emptyset$, and for each $0 \le i < L$, either $C_{i+1}$ is the resolvent of $C_i$ with some input clause $D \in \Gamma$ (an *input step*), or $C_{i+1}$ is the resolvent of $C_i$ with some earlier clause $C_k$ ($0 \le k < i$) such that $C_{i+1} \subseteq C_i$ (a *backarc*). Below, whenever we resolve against a clause $M_i^{(m)}$, it is an input step when $m = n$ and a backarc when $m < n$; in both cases we verify strict subsumption $C_{i+1} \subsetneq C_i$ as well as the index requirement $k < i$ when $m < n$.

### Lemma A ($M_m^{(m)} \leadsto M_1^{(m-1)}$)

Let $3 \le m \le n$. Suppose an s-linear derivation from $\mathrm{Ord}_n$ ends at clause $M_m^{(m)}$ (at index $t$), and either $m = n$ or $M_1^{(m)}$ appears at some index $k < t$. Then the derivation can be extended by exactly $m - 1$ s-linear inferences to end at $M_1^{(m-1)}$, using only input clauses $T_{m, j, 1}$ ($2 \le j \le m-1$) and one resolution with $M_1^{(m)}$.

*Proof.* Set $C^{(1)} := M_m^{(m)} = x_{m,1} \vee \bigvee_{j=2}^{m-1} x_{m,j}$. For $j = 2, 3, \dots, m-1$ in order, define
$$C^{(j)} := x_{m,1} \vee \bigvee_{r=2}^{j} x_{1,r} \vee \bigvee_{r=j+1}^{m-1} x_{m,r}.$$
The unordered pairs of vertices in $C^{(j-1)}$ are $\{m,1\}$, $\{1,r\}$ ($2 \le r \le j-1$), and $\{m,r\}$ ($j \le r \le m-1$). The input clause $T_{m,j,1} = \bar{x}_{m,j} \vee x_{1,j} \vee x_{m,1}$ mentions pairs $\{m,j\}$, $\{1,j\}$, and $\{m,1\}$. Thus the unique complementary pair is $(x_{m,j}, \bar{x}_{m,j})$, the literal $x_{m,1}$ merges identically, and $x_{1,j}$ is on a fresh pair. Hence resolving $C^{(j-1)}$ with $T_{m,j,1}$ is a valid non-tautological input step yielding $C^{(j)}$.

After $m - 2$ input steps we reach
$$C^{(m-1)} = x_{m,1} \vee \bigvee_{r=2}^{m-1} x_{1,r} = \bar{x}_{1,m} \vee M_1^{(m-1)}.$$
Resolving $C^{(m-1)}$ with $M_1^{(m)} = x_{1,m} \vee M_1^{(m-1)}$ on pivot $(\bar{x}_{1,m}, x_{1,m})$ merges all literals of $M_1^{(m-1)}$ and yields $M_1^{(m-1)} = C^{(m-1)} \setminus \{\bar{x}_{1,m}\} \subsetneq C^{(m-1)}$. If $m = n$, this is an input step; if $m < n$, $M_1^{(m)}$ sits at index $k < t \le t + m - 2$, so this is a valid strictly subsumed backarc. Total inferences: $(m - 2) + 1 = m - 1$. $\square$

### Lemma B ($M_a^{(m-1)} \leadsto M_b^{(m-1)}$)

Let $4 \le m \le n$ and let $a, b \in [m-1]$ be distinct. Set $S := [m-1] \setminus \{a, b\}$, so $|S| = m - 3 \ge 1$. Suppose an s-linear derivation from $\mathrm{Ord}_n$ ends at $M_a^{(m-1)}$ (at index $t$), and either $m = n$ or both $M_m^{(m)}$ and $M_b^{(m)}$ appear at indices strictly less than $t$. Then the derivation can be extended by exactly $4|S| + 3 = 4m - 9$ s-linear inferences to end at $M_b^{(m-1)}$, using only input transitivity clauses and two resolutions (with $M_m^{(m)}$ and $M_b^{(m)}$).

*Proof.* Write $S = \{s_1, \dots, s_d\}$ with $d = |S| = m - 3 \ge 1$. Start from $M_a^{(m-1)} = x_{a,b} \vee \bigvee_{k \in S} x_{a,k}$.

1. **($d$ input steps)** For $r = 1, \dots, d$, resolve on $x_{a, s_r}$ with $T_{a, s_r, b} = \bar{x}_{a, s_r} \vee x_{b, s_r} \vee x_{a,b}$. At each step, $\{a, s_r\}$ is the unique pivot, $x_{a,b}$ merges identically, and $\{b, s_r\}$ is fresh (no complementary literal appears). Result:
   $$E_1 = x_{a,b} \vee \bigvee_{k \in S} x_{b,k}.$$
2. **(1 input step)** Resolve $E_1$ on $x_{a,b}$ with $T_{a, b, m} = \bar{x}_{a,b} \vee x_{m,b} \vee x_{a,m}$. Pairs $\{m,b\}$ and $\{a,m\}$ are fresh (since $m \notin [m-1]$). Result:
   $$E_2 = x_{a,m} \vee x_{m,b} \vee \bigvee_{k \in S} x_{b,k}.$$
3. **($d$ input steps)** For $r = 1, \dots, d$, resolve on $x_{b, s_r}$ with $T_{b, s_r, a} = \bar{x}_{b, s_r} \vee x_{a, s_r} \vee x_{b,a}$. Since $E_2$ contains no literal on $\{a,b\}$, $x_{b,a}$ is fresh at $r=1$ and merges identically for $r \ge 2$; each $\{a, s_r\}$ is fresh. Since $d \ge 1$, $x_{b,a}$ is present at the end. Result:
   $$E_3 = x_{b,a} \vee x_{a,m} \vee x_{m,b} \vee \bigvee_{k \in S} x_{a,k}.$$
4. **($d$ input steps)** For $r = 1, \dots, d$, resolve on $x_{a, s_r}$ with $T_{a, s_r, m} = \bar{x}_{a, s_r} \vee x_{m, s_r} \vee x_{a,m}$. At each step, $x_{a,m}$ merges identically and $\{m, s_r\}$ is fresh. Result:
   $$E_4 = x_{b,a} \vee x_{a,m} \vee x_{m,b} \vee \bigvee_{k \in S} x_{m,k}.$$
5. **(1 resolution with $M_m^{(m)}$)** Since $M_m^{(m)} = \bar{x}_{a,m} \vee x_{m,b} \vee \bigvee_{k \in S} x_{m,k}$, the unique complementary pair with $E_4$ is $(x_{a,m}, \bar{x}_{a,m})$, and all other literals of $M_m^{(m)}$ already belong to $E_4$. The resolvent is
   $$E_5 = x_{b,a} \vee x_{m,b} \vee \bigvee_{k \in S} x_{m,k} = E_4 \setminus \{x_{a,m}\} \subsetneq E_4.$$
   If $m = n$, this is an input step; if $m < n$, $M_m^{(m)}$ sits at an index $< t \le t + 3d + 1$, so this is a valid strictly subsumed backarc.
6. **($d$ input steps)** For $r = 1, \dots, d$, resolve on $x_{m, s_r}$ with $T_{m, s_r, b} = \bar{x}_{m, s_r} \vee x_{b, s_r} \vee x_{m,b}$. At each step, $x_{m,b}$ merges identically and $\{b, s_r\}$ is fresh. Result:
   $$E_6 = x_{b,a} \vee x_{m,b} \vee \bigvee_{k \in S} x_{b,k}.$$
7. **(1 resolution with $M_b^{(m)}$)** Since $M_b^{(m)} = x_{b,a} \vee \bar{x}_{m,b} \vee \bigvee_{k \in S} x_{b,k}$, the unique complementary pair with $E_6$ is $(x_{m,b}, \bar{x}_{m,b})$, and all other literals of $M_b^{(m)}$ already belong to $E_6$. The resolvent is
   $$E_7 = x_{b,a} \vee \bigvee_{k \in S} x_{b,k} = M_b^{(m-1)} = E_6 \setminus \{x_{m,b}\} \subsetneq E_6.$$
   Again, this is an input step if $m = n$, and a valid strictly subsumed backarc if $m < n$.

Every intermediate clause has pairwise distinct underlying vertex pairs, hence is non-tautological. Total inferences: $4d + 3 = 4(m - 3) + 3 = 4m - 9$. $\square$

### Full Refutation of $\mathrm{Ord}_n$ ($n \ge 4$)

Start with $C_0 := M_n^{(n)} \in \mathrm{Ord}_n$.

- **Stages $m = n, n-1, \dots, 4$ (in descending order):** At the start of stage $m$, the current clause is $M_m^{(m)}$, and either $m = n$ (all $M_i^{(n)}$ are input clauses) or all $M_1^{(m)}, \dots, M_{m-1}^{(m)}$ were derived in stage $m+1$ strictly before $M_m^{(m)}$. Apply Lemma A to derive $M_1^{(m-1)}$ ($m - 1$ steps). Then for $a = 1, 2, \dots, m - 2$, apply Lemma B with $b = a + 1$ to derive $M_{a+1}^{(m-1)}$ ($4m - 9$ steps each). Note that throughout stage $m$, the clauses $M_m^{(m)}$ and $M_b^{(m)}$ sit strictly before the start of stage $m$. At the end of stage $m$, all clauses $M_1^{(m-1)}, \dots, M_{m-1}^{(m-1)}$ have been derived, and the current clause is $M_{m-1}^{(m-1)}$. Each stage $m$ takes $(m - 1) + (m - 2)(4m - 9) = 4m^2 - 16m + 17$ inferences.

- **Finale ($m = 3$, 12 inferences from $M_3^{(3)}$ to $\emptyset$):** At the start of the finale, the current clause is $M_3^{(3)}$, and since $n \ge 4$, the clauses $M_1^{(3)}, M_2^{(3)}$ were derived in stage $4$ (strictly earlier), while $M_3^{(4)}, M_4^{(4)}$ are either input clauses (if $n = 4$) or were derived in stage $5$ (if $n \ge 5$, strictly earlier).
  1. Apply Lemma A at $m = 3$ (2 steps): $M_3^{(3)} \xrightarrow{T_{3,2,1}} x_{1,2} \vee x_{3,1} \xrightarrow{M_1^{(3)}} x_{1,2} = M_1^{(2)}$. Record the index $t_0$ of $M_1^{(2)}$.
  2. $\mathrm{IN}\; T_{1,2,3} = \bar{x}_{1,2} \vee x_{3,2} \vee x_{1,3}$ $\implies$ $x_{1,3} \vee x_{3,2}$ (pivot $x_{1,2}$).
  3. $\mathrm{IN}\; T_{1,3,4} = \bar{x}_{1,3} \vee x_{4,3} \vee x_{1,4}$ $\implies$ $x_{1,4} \vee x_{3,2} \vee x_{4,3}$ (pivot $x_{1,3}$).
  4. $\mathrm{IN}\; T_{3,2,1} = \bar{x}_{3,2} \vee x_{1,2} \vee x_{3,1}$ $\implies$ $x_{1,2} \vee x_{3,1} \vee x_{1,4} \vee x_{4,3}$ (pivot $x_{3,2}$; $x_{3,1} = \bar{x}_{1,3}$ is fresh).
  5. $\mathrm{IN}\; T_{1,2,4} = \bar{x}_{1,2} \vee x_{4,2} \vee x_{1,4}$ $\implies$ $x_{3,1} \vee x_{1,4} \vee x_{4,2} \vee x_{4,3}$ (pivot $x_{1,2}$; $x_{1,4}$ merges).
  6. $\mathrm{IN/BACK}\; M_4^{(4)} = \bar{x}_{1,4} \vee x_{4,2} \vee x_{4,3}$ $\implies$ $x_{3,1} \vee x_{4,2} \vee x_{4,3}$ (pivot $x_{1,4}$; strict subset).
  7. $\mathrm{IN}\; T_{4,2,3} = \bar{x}_{4,2} \vee x_{3,2} \vee x_{4,3}$ $\implies$ $x_{3,1} \vee x_{3,2} \vee x_{4,3}$ (pivot $x_{4,2}$; $x_{4,3}$ merges).
  8. $\mathrm{IN/BACK}\; M_3^{(4)} = x_{3,1} \vee x_{3,2} \vee \bar{x}_{4,3}$ $\implies$ $x_{3,1} \vee x_{3,2}$ (pivot $x_{4,3}$; strict subset).
  9. $\mathrm{IN}\; T_{3,1,2} = \bar{x}_{3,1} \vee x_{2,1} \vee x_{3,2}$ $\implies$ $x_{2,1} \vee x_{3,2}$ (pivot $x_{3,1}$; $x_{3,2}$ merges).
  10. $\mathrm{BACK}\; M_2^{(3)} = x_{2,1} \vee \bar{x}_{3,2}$ $\implies$ $x_{2,1}$ (pivot $x_{3,2}$; strict subset).
  11. $\mathrm{BACK}\; M_1^{(2)} = \bar{x}_{2,1}$ (at index $t_0$, strictly 9 steps earlier) $\implies$ $\emptyset$ (strict subset).

The total number of inferences is
$$\sum_{m=4}^{n} (4m^2 - 16m + 17) + 12 = \frac{4}{3} n^3 - 6 n^2 + \frac{29}{3} n + 1 = O(n^3). \qquad \square$$

**Proof of Corollary 1.** Bonet and Galesi (2001) proved that tree-like resolution refutations of $\mathrm{Ord}_n$ require size $2^{\Omega(n)}$ (cited in `linres.pdf`, p. 8). By Theorem 1, s-linear resolution refutes $\mathrm{Ord}_n$ in $O(n^3)$ inferences (polynomial in $|\mathrm{Ord}_n| = \Theta(n^3)$). Hence tree-like resolution does not simulate s-linear resolution, even for refutations. $\square$

---

## Proof of Theorem 2 ($\mathrm{GGT}_n$)

In Buss and Johannsen's guarded ordering principle $\mathrm{GGT}_n$ ($n \ge 5$), each transitivity axiom $T_{i,j,k}$ is replaced by two input clauses $T_{i,j,k} \vee g$ and $T_{i,j,k} \vee \bar{g}$, where $g = x_{r,s}$ for distinct $r = r(i,j,k), s = s(i,j,k)$ with $\{r,s\} \cap \{i,j,k\} = \emptyset$ and cyclic invariance.

Take the exact s-linear refutation of $\mathrm{Ord}_n$ from Theorem 1 and replace every input step resolving the current clause $C = C' \vee \ell$ (where $\ell$ is the unique pivot against $T_{i,j,k} = \bar{\ell} \vee R$, giving non-tautological resolvent $C' \vee R$) as follows:
- If $g \in C$, resolve $C$ with the input clause $T_{i,j,k} \vee g$ on $\ell$ (1 input step, giving $C' \vee R$).
- If $\bar{g} \in C$, resolve $C$ with the input clause $T_{i,j,k} \vee \bar{g}$ on $\ell$ (1 input step, giving $C' \vee R$).
- Otherwise (neither $g$ nor $\bar{g}$ lies in $C$, and since $\{r,s\} \cap \{i,j,k\} = \emptyset$, neither lies in $T_{i,j,k}$), record the current index $t$ of $C = C' \vee \ell$ and perform the 3-step sequence (as in `linres.pdf`, Figure 2, p. 11):
  1. $\mathrm{IN}$: resolve $C = C' \vee \ell$ with $T_{i,j,k} \vee g$ on $\ell$ $\implies$ $C' \vee R \vee g$ (non-tautological since $C' \vee R$ is non-tautological and $g, \bar{g} \notin C' \cup R$).
  2. $\mathrm{IN}$: resolve $C' \vee R \vee g$ with $T_{i,j,k} \vee \bar{g} = \bar{\ell} \vee R \vee \bar{g}$ on $g$ $\implies$ $C' \vee R \vee \bar{\ell}$ (non-tautological since $\ell \notin C' \cup R$ and $\bar{\ell} \notin C'$ as $C = C' \vee \ell$ is non-tautological).
  3. $\mathrm{BACK}$ (to index $t < t + 2$): resolve $C' \vee R \vee \bar{\ell}$ with $C = C' \vee \ell$ on $\ell$ $\implies$ $C' \vee R$. Since $C' \vee R = (C' \vee R \vee \bar{\ell}) \setminus \{\bar{\ell}\} \subsetneq C' \vee R \vee \bar{\ell}$, this backarc satisfies **strict** subsumption.

All intermediate clauses outside these 3-step gadgets are identical to Theorem 1 (so every clause $M_i^{(m)}$ is still derived at an earlier index and all backarcs remain valid and strictly subsuming). Each inference in Theorem 1 expands to at most $3$ inferences, giving at most $3(\frac{4}{3}n^3 - 6n^2 + \frac{29}{3}n + 1) = 4n^3 - 18n^2 + 29n + 3 = O(n^3)$ inferences. $\square$

---

## Proof of Theorem 3 ($GT'_{n,\rho}$ of `AJPU07`)

In `AJPU07` Definition 3.3 (*Theory of Computing* 3(5):81–102, 2007, p. 85), $GT'_{n,\rho}$ has $n(n-1)$ separate variables $x_{i,j}$ ($i \neq j \in [n]$), with axioms:
1. $x_{i,j} \vee x_{j,i}$ and $\neg x_{i,j} \vee \neg x_{j,i}$ for $1 \le i < j \le n$;
2. $\bigvee_{k \neq j} x_{k,j}$ for $j \in [n]$;
3. For each 3-element cycle $(i_1, i_2, i_3)$ (fixed cyclic representative), the pair $T^{\mathrm{raw}}_{i_1,i_2,i_3} \vee g$ and $T^{\mathrm{raw}}_{i_1,i_2,i_3} \vee \neg g$, where $T^{\mathrm{raw}}_{i_1,i_2,i_3} := \neg x_{i_1,i_2} \vee \neg x_{i_2,i_3} \vee \neg x_{i_3,i_1}$ and $g = \rho(i_1, i_2, i_3) \in X$ is an arbitrary variable $x_{r,s}$ ($r \neq s$). *(If $g$ is complementary to a literal of $T^{\mathrm{raw}}$, the tautological clause is omitted and the other equals $T^{\mathrm{raw}}$ itself.)*

Relabel variables by $y_{i,j} := x_{j,i}$. Then the maximality axiom is $\bigvee_{k \neq i} y_{i,k}$, the transitivity clause is $T^{\mathrm{raw}}_{k,j,i} = \neg y_{i,j} \vee \neg y_{j,k} \vee \neg y_{k,i}$, and the equivalence axioms are $P_{u,v} := y_{u,v} \vee y_{v,u}$ and $N_{u,v} := \neg y_{u,v} \vee \neg y_{v,u}$.

Define the *canonical* representation of any literal on pair $\{u, v\}$ ($u < v$) to use only variable $y_{u,v}$ (rewriting $y_{v,u} \mapsto \neg y_{u,v}$ and $\neg y_{v,u} \mapsto y_{u,v}$). Notice:
- A single literal $y_{v,u}$ in a clause $C$ containing no literal on $y_{u,v}$ is flipped to $\neg y_{u,v}$ in 1 input step via $N_{u,v}$ (if $\neg y_{u,v}$ is already in $C$, it merges cleanly).
- A single literal $\neg y_{v,u}$ in a clause $C$ containing no literal on $y_{u,v}$ is flipped to $y_{u,v}$ in 1 input step via $P_{u,v}$ (if $y_{u,v}$ is already in $C$, it merges cleanly).

We simulate the exact sequence of canonical clauses of Theorem 1 (maintaining that before and after every simulated step, the current clause is in canonical form, so every $M_i^{(m)}$ for $m < n$ is stored in canonical form):

1. **Initialization:** Start at the input maximality axiom $M_n^{\mathrm{raw}} = \bigvee_{k=1}^{n-1} y_{n,k}$ and flip each $y_{n,k}$ to $\neg y_{k,n}$ using $N_{k,n}$ ($n - 1$ input steps) to obtain canonical $M_n^{(n)}$.
2. **Simulating a backarc to $M_i^{(m)}$ ($m < n$):** Both the current clause and the saved $M_i^{(m)}$ are already in canonical form; execute the exact same strictly subsumed backarc (1 step).
3. **Simulating an input resolution with $M_i^{\mathrm{raw}}$ ($m = n$):** Suppose the unique canonical pivot is on pair $\{i, p\}$, so $M_i^{\mathrm{raw}}$ contains $+y_{i,p}$ and the current clause contains either $\neg y_{i,p}$ or $+y_{p,i}$. Flip the pivot to $\neg y_{i,p}$ if needed (at most 1 input step via $N_{i,p}$), resolve with $M_i^{\mathrm{raw}}$ (1 input step), and canonicalize every literal $y_{i,k}$ ($k < i$) newly introduced from $M_i^{\mathrm{raw}}$ via $N_{k,i}$ (at most $n - 1$ input steps). In Theorem 1, $M_i^{(n)}$ is used at most $O(n)$ times (only in Stage $m = n$), contributing $O(n^2)$ total steps.
4. **Simulating an input resolution with $T_{i,j,k}$:** Let $T := T^{\mathrm{raw}}_{k,j,i} = \neg y_{i,j} \vee \neg y_{j,k} \vee \neg y_{k,i}$ with guard $g = y_{q_1, q_2}$. Since the canonical clause $C$ has a unique canonical pivot against the canonicalization of $T$ (on some directed pair $(p_1, p_2)$ with $\neg y_{p_1, p_2} \in T$), flip that pivot in $C$ to $+y_{p_1, p_2}$ if it is currently $\neg y_{p_2, p_1}$ (at most 1 input step via $P_{p_1, p_2}$). Note the resulting clause $C_0 = C' \vee y_{p_1, p_2}$ has at most one literal on each unordered pair (hence is non-tautological and no non-pivot literal in $C'$ is complementary to any literal of $T$ or its canonical alias):
   - If $T$ itself is an axiom (which happens when $g \in \{y_{i,j}, y_{j,k}, y_{k,i}\}$, since then $T \vee g$ is tautological and $T \vee \neg g = T$): resolve $C_0$ with $T$ (1 input step).
   - Else if $\{q_1, q_2\} = \{p_1, p_2\}$: then necessarily $(q_1, q_2) = (p_2, p_1)$ (since $g = y_{p_1, p_2}$ is handled above). Record index $t$ of $C_0$, resolve $C_0$ with $T \vee y_{p_2, p_1}$ on $y_{p_1, p_2}$ (1 input step, giving $C' \vee R \vee y_{p_2, p_1}$, where $R = T \setminus \{\neg y_{p_1, p_2}\}$), resolve with $N_{p_1, p_2} = \neg y_{p_1, p_2} \vee \neg y_{p_2, p_1}$ on $y_{p_2, p_1}$ (1 input step, giving $C' \vee R \vee \neg y_{p_1, p_2}$), and backarc to $C_0$ at index $t$ on $y_{p_1, p_2}$ (giving $C' \vee R$, strictly subsumed).
   - Else if $g \in C_0$ or $\neg g \in C_0$: resolve $C_0$ with $T \vee g$ or $T \vee \neg g$ respectively (1 input step).
   - Else if $\neg y_{q_2, q_1} \in C_0$ or $y_{q_2, q_1} \in C_0$: flip that literal in $C_0$ to $g$ or $\neg g$ via $P_{q_1, q_2}$ or $N_{q_1, q_2}$ (1 input step), then resolve with $T \vee g$ or $T \vee \neg g$ respectively (1 input step). *(Note: if $(q_1, q_2) = (p'_2, p'_1)$ for a non-pivot literal $\neg y_{p'_1, p'_2} \in R$, then $y_{p'_1, p'_2}$ cannot be in $C_0$ since $C' \vee R$ is non-tautological, and $\neg y_{p'_1, p'_2}$ flips to $g = y_{p'_2, p'_1}$, which is a distinct variable from $y_{p'_1, p'_2}$, so no tautology arises and canonicalization merges it back into $\neg y_{p'_1, p'_2}$.)*
   - Otherwise (neither $y_{q_1, q_2}$ nor $y_{q_2, q_1}$ occurs with either sign in $C_0$): record index $t$ of $C_0$, resolve $C_0$ with $T \vee g$ on $y_{p_1, p_2}$ (1 input step, giving $C' \vee R \vee g$—non-tautological since $C_0$ omits $\{q_1, q_2\}$, every literal in $R$ is negated so $g \notin R$, and $\neg g \notin R$ because $g \notin \{y_{i,j}, y_{j,k}, y_{k,i}\}$), resolve with $T \vee \neg g$ on $g$ (1 input step, giving $C' \vee R \vee \neg y_{p_1, p_2}$), and backarc to $C_0$ at index $t$ on $y_{p_1, p_2}$ (giving $C' \vee R$, strictly subsumed).
   Finally, canonicalize the at most $3$ non-canonical literals introduced from $R$ and the possibly flipped $\{q_1, q_2\}$ literal (at most $3$ input steps).

Every step produces a valid non-tautological clause, every backarc is strictly subsumed with index strictly less than the current index, and every one of the $O(n^3)$ inferences in Theorem 1 expands to $O(1)$ inferences (plus $O(n^2)$ total from Stage-$n$ $M_i^{\mathrm{raw}}$ canonicalizations). Total size: $O(n^3)$ inferences. $\square$

**Proof of Corollary 2.** By `AJPU07` Theorem 3.10 (*Theory of Computing* 3(5):81–102, 2007, p. 87), for all sufficiently large $n$ there exists $\rho : T \to X$ such that every regular resolution refutation of $GT'_{n,\rho}$ has size greater than $2^{n/200}$. By Theorem 3, $GT'_{n,\rho}$ has an s-linear resolution refutation of size $O(n^3)$ (polynomial in $|GT'_{n,\rho}| = \Theta(n^3)$). Hence regular resolution does not simulate s-linear resolution, even for refutations. $\square$

---

## Verification

Run `.venv/bin/python -B -W error -u targets/buss-johannsen-2017-s-linear-ord/verify.py`:
- Independently checks Definition 2 (with *strict* subsumption $C_{i+1} \subsetneq C_i$ on every backarc and non-tautology on every clause) on:
  1. Buss–Johannsen $\mathrm{Ord}_n$ for $n = 4, \dots, 18$ (matching $\frac{4}{3}n^3 - 6n^2 + \frac{29}{3}n + 1$ identically).
  2. Buss–Johannsen $\mathrm{GGT}_n$ for $n = 5, \dots, 14$ (deterministic and random cyclic-invariant disjoint guards, $\le 3 \times \mathrm{Ord}_n$).
  3. `AJPU07` $GT'_{n,\rho}$ for $n = 4, \dots, 10$ (separate variables $x_{i,j}, x_{j,i}$ with equivalence axioms; tested on overlapping $\rho(i,j,k) = (i,j)$, $\rho(i,j,k) = (j,i)$, random $\rho$, and disjoint cyclic guards).
- Output: `PASS`.
