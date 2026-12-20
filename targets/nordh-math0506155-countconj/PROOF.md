# Proof of Conjecture `countconj` (`arXiv:math/0506155v1`, Section 3, `perfskolrevised.tex` L542–545)

## Statement

Conjecture 4 (`\label{countconj}`) of Gustav Nordh (*"Perfect Skolem sets"*, `arXiv:math/0506155v1`, Section 3, `perfskolrevised.tex` L542–545) states:

> The number of perfect Skolem-type sequences of order $n$ is always of the form $4k + 1$.

A *perfect Skolem-type sequence of order $n$* (for ordinary sets, not multisets) corresponds bijectively to a partition of $[2n] := \{1, 2, \dots, 2n\}$ into $n$ unordered pairs $\{i, j\}$ whose positive differences $\mathrm{diff}(\{i, j\}) := |j - i|$ are pairwise distinct (placing the value $|j - i|$ in positions $i$ and $j$).

**Answer: `TRUE`** for every integer $n \ge 1$ (and trivially for $n = 0$, where the empty sequence gives $1 = 4 \cdot 0 + 1$). The proof is completely self-contained.

---

## Lemma 1 (Möbius Function of the Partition Lattice $\Pi_k$)

For any finite set $K$ of size $k \ge 1$, let $\Pi(K)$ denote the set of all set partitions of $K$, ordered by refinement: $\pi \le \tau$ if every block of $\pi$ is a subset of some block of $\tau$. Let $\hat{0} = \{\{x\} : x \in K\}$ be the finest partition. Define
$$\mu(\pi) := \prod_{C \in \pi} (-1)^{|C| - 1} (|C| - 1)!.$$
Then for every $\tau \in \Pi(K)$,
$$\sum_{\substack{\pi \in \Pi(K) \\ \pi \le \tau}} \mu(\pi) = \begin{cases} 1 & \text{if } \tau = \hat{0}, \\ 0 & \text{if } \tau \neq \hat{0}. \end{cases}$$

**Proof.** First let $S(s) := \sum_{\pi \in \Pi([s])} \mu(\pi)$ for $s \ge 1$, and set $S(0) := 1$. We prove $S(1) = 1$ and $S(s) = 0$ for all $s \ge 2$ by strong induction on $s$.
- For $s = 1$, $\Pi([1]) = \{\{\{1\}\}\}$, so $S(1) = (-1)^0 0! = 1$.
- For $s = 2$, $\Pi([2]) = \{\{\{1\},\{2\}\}, \{\{1,2\}\}\}$, so $S(2) = 1 \cdot 1 + (-1)^1 1! = 0$.
- For $s \ge 3$, group partitions $\pi \in \Pi([s])$ by the unique block $R \in \pi$ containing $1$. Writing $\pi = \{R\} \cup \pi'$ with $\pi' \in \Pi([s] \setminus R)$ (and $\pi' = \emptyset$ when $R = [s]$) gives
  $$S(s) = \sum_{\substack{R \subseteq [s] \\ 1 \in R}} (-1)^{|R| - 1} (|R| - 1)!\, S(s - |R|).$$
  By the induction hypothesis, $S(s - |R|) = 0$ whenever $s - |R| \ge 2$. The only remaining subsets $R \ni 1$ are $R = [s]$ (with $S(0) = 1$) and the $s - 1$ subsets of size $s - 1$ obtained by omitting one element of $\{2, \dots, s\}$ (each with $S(1) = 1$). Thus
  $$S(s) = (-1)^{s - 1} (s - 1)! + (s - 1)(-1)^{s - 2}(s - 2)! = 0.$$

Now let $\tau = \{B_1, \dots, B_q\} \in \Pi(K)$ be arbitrary. Every refinement $\pi \le \tau$ decomposes uniquely as $\pi = \pi_1 \cup \dots \cup \pi_q$ with $\pi_j \in \Pi(B_j)$, and $\mu(\pi) = \prod_{j=1}^q \mu(\pi_j)$. Therefore
$$\sum_{\pi \le \tau} \mu(\pi) = \prod_{j=1}^q S(|B_j|),$$
which equals $1$ if $|B_j| = 1$ for all $j$ (i.e., $\tau = \hat{0}$), and $0$ if some $|B_j| \ge 2$ (i.e., $\tau \neq \hat{0}$). $\square$

---

## Lemma 2 (Modulo-2 Factorization for Disjoint-Set Distance Bijections)

Let $A, B \subset \mathbb{Z}$ be **disjoint** finite sets with $|A| = |B| = k \ge 0$, and set $m := \lfloor k / 2 \rfloor$. Let $c_{\mathrm{abs}}(A, B)$ be the number of bijections $\sigma : A \to B$ such that the $k$ integers $|a - \sigma(a)|$ ($a \in A$) are pairwise distinct. For any finite set $X \subset \mathbb{Z}$ and any finite set $D \subset \mathbb{Z}_{>0}$ of size $m$, let $M(X, D)$ denote the number of partial matchings $P$ of $X$ consisting of $m$ pairwise disjoint $2$-element subsets of $X$ whose differences $\{\mathrm{diff}(e) : e \in P\}$ form the exact set $D$ (with $M(X, \emptyset) = 1$ for $m = 0$). Then
$$c_{\mathrm{abs}}(A, B) \equiv \sum_{D \in \binom{\mathbb{Z}_{>0}}{m}} M(A, D)\, M(B, D) \pmod{2}.$$

**Proof.** If $k \in \{0, 1\}$, then $m = 0$, $c_{\mathrm{abs}}(A, B) = 1$, and the right-hand side consists of the single term $D = \emptyset$, yielding $M(A, \emptyset) M(B, \emptyset) = 1$.

Assume now $k \ge 2$. For each bijection $\sigma : A \to B$, let $\ker_\sigma \in \Pi(A)$ be the partition of $A$ into equivalence classes under $a \sim a' \iff |a - \sigma(a)| = |a' - \sigma(a')|$. Then $\sigma$ has pairwise distinct distances $|a - \sigma(a)|$ if and only if $\ker_\sigma = \hat{0}$. By Lemma 1,
$$c_{\mathrm{abs}}(A, B) = \sum_{\sigma} \sum_{\substack{\pi \in \Pi(A) \\ \pi \le \ker_\sigma}} \mu(\pi) = \sum_{\pi \in \Pi(A)} \mu(\pi)\, N(\pi),$$
where $N(\pi)$ is the number of bijections $\sigma : A \to B$ such that $|a - \sigma(a)|$ is constant on each block of $\pi$.

We reduce this sum modulo $2$:
1. If $\pi$ has any block $C$ with $|C| \ge 3$, then $(|C| - 1)!$ is even, so $\mu(\pi) \equiv 0 \pmod{2}$.
2. Otherwise every block of $\pi$ has size $1$ or $2$. If $\pi$ has $t$ blocks of size $2$ and $s = k - 2t$ singleton blocks, then $\mu(\pi) = (-1)^t \equiv 1 \pmod{2}$. Because the singletons impose no constraint on $|a - \sigma(a)|$, any valid assignment of $\sigma$ on the $t$ blocks of size $2$ extends to the $s$ singletons in exactly $s!$ ways. Thus $s! \mid N(\pi)$, so $N(\pi) \equiv 0 \pmod{2}$ whenever $s \ge 2$.
3. Therefore only partitions $\pi$ with $s \in \{0, 1\}$, i.e., $t = \lfloor k/2 \rfloor = m$, contribute modulo $2$.

Such partitions $\pi$ correspond bijectively to $m$-edge partial matchings $P = \{p_1, \dots, p_m\}$ of $A$ (the $2$-blocks of $\pi$, with one leftover singleton if $k$ is odd). Fix $P$ and fix an ordering $(p_1, \dots, p_m)$ of its edges. Group the bijections $\sigma$ counted by $N(\pi)$ according to the ordered $m$-tuple $(q_1, \dots, q_m)$ of pairwise disjoint $2$-element subsets $q_j := \sigma(p_j) \subseteq B$. For a fixed $(q_1, \dots, q_m)$, the singleton (if $k$ is odd) maps uniquely to the single element of $B \setminus \bigcup_{j=1}^m q_j$, while on each block $j \in \{1, \dots, m\}$ we independently choose a bijection $\sigma_j : p_j \to q_j$ satisfying $|a_1 - \sigma_j(a_1)| = |a_2 - \sigma_j(a_2)|$, where $p_j = \{a_1 < a_2\}$ and $q_j = \{b_1 < b_2\}$. Examine the two possible bijections:
- $(a_1, a_2) \mapsto (b_1, b_2)$ satisfies $|a_1 - b_1| = |a_2 - b_2| \iff (a_1 - b_1 = a_2 - b_2) \text{ or } (a_1 - b_1 = b_2 - a_2) \iff (a_2 - a_1 = b_2 - b_1) \text{ or } (a_1 + a_2 = b_1 + b_2)$.
- $(a_1, a_2) \mapsto (b_2, b_1)$ satisfies $|a_1 - b_2| = |a_2 - b_1| \iff (a_1 - b_2 = a_2 - b_1) \text{ or } (a_1 - b_2 = b_1 - a_2) \iff (a_2 - a_1 = b_1 - b_2) \text{ or } (a_1 + a_2 = b_1 + b_2)$. Since $a_2 - a_1 > 0 > b_1 - b_2$, this simplifies to $a_1 + a_2 = b_1 + b_2$.

The two conditions $a_2 - a_1 = b_2 - b_1$ and $a_1 + a_2 = b_1 + b_2$ are mutually exclusive: adding them yields $2a_2 = 2b_2$, hence $a_2 = b_2$, contradicting $A \cap B = \emptyset$. Therefore the number of valid bijections $\sigma_j : p_j \to q_j$ is:
- $2$ if $a_1 + a_2 = b_1 + b_2$,
- $1$ if $a_2 - a_1 = b_2 - b_1$ (i.e., $\mathrm{diff}(p_j) = \mathrm{diff}(q_j)$), and
- $0$ otherwise.

Multiplying over $j = 1, \dots, m$, the contribution of $(P, (q_1, \dots, q_m))$ modulo $2$ is $1$ if $\mathrm{diff}(p_j) = \mathrm{diff}(q_j)$ for every $j \in \{1, \dots, m\}$, and $0$ otherwise.

Finally, group the tuples $(q_1, \dots, q_m)$ by their underlying unordered $m$-edge partial matching $Q = \{q_1, \dots, q_m\}$ of $B$. Let $D_P$ and $D_Q$ be the multisets of edge differences of $P$ and $Q$, respectively. If $D_P \neq D_Q$, then no ordering of $Q$ matches $\mathrm{diff}(p_j)$ for all $j$. If $D_P = D_Q = D$, then the number of orderings $(q_1, \dots, q_m)$ of $Q$ satisfying $\mathrm{diff}(q_j) = \mathrm{diff}(p_j)$ for all $j$ is $\prod_d (\mathrm{mult}_D(d))!$, which is $1 \pmod 2$ if all $m$ elements of $D$ are distinct (i.e., $D \in \binom{\mathbb{Z}_{>0}}{m}$), and $0 \pmod 2$ if any element repeats. Summing over all $m$-edge partial matchings $P$ of $A$ and $Q$ of $B$ yields
$$c_{\mathrm{abs}}(A, B) \equiv \sum_{D \in \binom{\mathbb{Z}_{>0}}{m}} M(A, D)\, M(B, D) \pmod{2}. \qquad \square$$

---

## Lemma 3 (Reflection Parity of Disjoint Partial Matchings of $[n]$)

For any integer $n \ge 1$, set
$$S_n := \{n + 1 - 2a : 1 \le a \le \lfloor n / 2 \rfloor\}$$
(so $S_n = \{1, 3, \dots, n - 1\}$ if $n$ is even, $S_n = \{2, 4, \dots, n - 1\}$ if $n$ is odd, and $|S_n| = \lfloor n / 2 \rfloor$). For any integers $r, m \ge 0$ with $r + m = \lfloor n / 2 \rfloor$ and any sets $U \in \binom{\mathbb{Z}_{>0}}{r}$, $W \in \binom{\mathbb{Z}_{>0}}{m}$ (not required to be disjoint), let $V_n(U, W)$ be the number of ordered pairs $(P_1, P_2)$ of vertex-disjoint partial matchings of $[n]$ such that $P_1$ consists of $r$ edges with exact difference set $U$ and $P_2$ consists of $m$ edges with exact difference set $W$. Then
$$V_n(U, W) \equiv \begin{cases} 1 \pmod{2} & \text{if } U \cap W = \emptyset \text{ and } U \cup W = S_n, \\ 0 \pmod{2} & \text{otherwise.} \end{cases}$$

**Proof.** Let $\rho : [n] \to [n]$ be the reflection $\rho(x) = n + 1 - x$. For every $2$-element subset $e = \{x, y\} \subseteq [n]$, we have $\mathrm{diff}(\rho(e)) = |(n + 1 - x) - (n + 1 - y)| = |y - x| = \mathrm{diff}(e)$. Thus $(P_1, P_2) \mapsto (\rho(P_1), \rho(P_2))$ is an involution on the set of pairs counted by $V_n(U, W)$, preserving edge counts, vertex-disjointness, and both difference sets $U$ and $W$. Non-fixed points cancel in pairs modulo $2$, so $V_n(U, W)$ has the same parity as the number of fixed pairs satisfying $\rho(P_1) = P_1$ and $\rho(P_2) = P_2$.

In any fixed pair $(P_1, P_2)$, each edge $e \in P_1$ satisfies $\rho(e) \in P_1$ and $\mathrm{diff}(\rho(e)) = \mathrm{diff}(e)$. Since the $r$ edges of $P_1$ have pairwise distinct differences, this forces $\rho(e) = e$. The same argument forces $\rho(e) = e$ for every edge $e \in P_2$. A $2$-element subset $e \subseteq [n]$ satisfies $\rho(e) = e$ if and only if $e \in C_n := \{\{a, n + 1 - a\} : 1 \le a \le \lfloor n / 2 \rfloor\}$. Because $P_1$ and $P_2$ are vertex-disjoint, their edge sets are disjoint subsets of $C_n$; because $|P_1| + |P_2| = r + m = \lfloor n / 2 \rfloor = |C_n|$, we must have $P_1 \sqcup P_2 = C_n$.

Finally, $e = \{a, n + 1 - a\} \mapsto n + 1 - 2a$ is a bijection from $C_n$ to $S_n$. Therefore a fixed pair $(P_1, P_2)$ with difference sets $(U, W)$ exists if and only if $U \cap W = \emptyset$ and $U \cup W = S_n$, and when it exists it is unique ($P_1$ consists of the chords in $C_n$ with differences in $U$, and $P_2$ of those with differences in $W$). $\square$

---

## Theorem 1 (Nordh's Conjecture `countconj`)

For every integer $n \ge 1$, the number $|\mathcal{S}_n|$ of perfect Skolem-type sequences of order $n$ satisfies $|\mathcal{S}_n| \equiv 1 \pmod{4}$.

**Proof.** Partition $[2n]$ into its even and odd elements:
$$E := \{2, 4, \dots, 2n\}, \qquad O := \{1, 3, \dots, 2n - 1\},$$
each of cardinality $n$. For any $S \in \mathcal{S}_n$ (viewed as a partition of $[2n]$ into $n$ pairs with pairwise distinct differences):
- A pair has an **even** difference if and only if both elements lie in $E$ (an `EE` pair) or both lie in $O$ (an `OO` pair).
- A pair has an **odd** difference if and only if one element lies in $E$ and one in $O$ (an `EO` pair).

Write $P_E, P_O, P_{EO}$ for the sets of `EE`, `OO`, and `EO` pairs in $S$, and let $D_E, D_O \subseteq \{2, 4, \dots, 2n - 2\}$ be the difference sets of $P_E$ and $P_O$. Then $D_E \cap D_O = \emptyset$, and counting vertices in $E$ and $O$ gives $2|P_E| + |P_{EO}| = n = 2|P_O| + |P_{EO}|$, so $|D_E| = |P_E| = |P_O| = |D_O| =: r$ with $0 \le r \le \lfloor n / 2 \rfloor$.

Partition $\mathcal{S}_n$ into classes $\mathcal{S}_n(D_E, D_O)$ indexed by ordered pairs $(D_E, D_O)$ of disjoint equal-size subsets of $\{2, 4, \dots, 2n - 2\}$ (of size $0 \le r \le \lfloor n / 2 \rfloor$), and set $f_n(D_E, D_O) := |\mathcal{S}_n(D_E, D_O)|$.

### Case 1: $r = 0$ ($D_E = D_O = \emptyset$)

Every pair in $S \in \mathcal{S}_n(\emptyset, \emptyset)$ has an odd difference in $\{1, 3, \dots, 2n - 1\}$. Since there are $n$ pairs and only $n$ odd integers in $\{1, \dots, 2n - 1\}$, the difference set of $S$ must be exactly $\{1, 3, \dots, 2n - 1\}$. We show by induction on $n \ge 1$ that the unique partition of $[2n]$ with difference set $\{1, 3, \dots, 2n - 1\}$ is $\{\{a, 2n + 1 - a\} : 1 \le a \le n\}$:
- For $n = 1$, the unique partition of $\{1, 2\}$ is $\{\{1, 2\}\}$ (difference $1$).
- For $n \ge 2$, the difference $2n - 1$ can only be realized by the pair $\{1, 2n\}$. Removing $1$ and $2n$ leaves $\{2, \dots, 2n - 1\}$, which shifts by $-1$ to $[2(n - 1)]$ and must be partitioned with difference set $\{1, 3, \dots, 2n - 3\}$. By the induction hypothesis, this has the unique solution $\{\{a, 2n + 1 - a\} : 2 \le a \le n\}$.

(This partition realizes all differences $2n + 1 - 2a$ for $1 \le a \le n$, which are indeed $\{1, 3, \dots, 2n - 1\}$.) Hence
$$f_n(\emptyset, \emptyset) = 1.$$

### Case 2: $r \ge 1$ ($D_E, D_O$ disjoint and nonempty)

We show two properties: (a) $f_n(D_E, D_O)$ is even, and (b) $f_n(D_E, D_O) = f_n(D_O, D_E)$.

**(a) Parity.** Every difference between an element of $E$ and an element of $O$ is odd, while every element of $D_E \cup D_O$ is even, so no `EO` difference can ever collide with an `EE` or `OO` difference. Therefore, for any choice of an $r$-edge partial matching $P_E$ of $E$ with difference set $D_E$ and an $r$-edge partial matching $P_O$ of $O$ with difference set $D_O$, the valid completions $P_{EO}$ are precisely the bijections $\sigma : E \setminus V(P_E) \to O \setminus V(P_O)$ whose distances $|a - \sigma(a)|$ are pairwise distinct. Here $E \setminus V(P_E)$ and $O \setminus V(P_O)$ are disjoint sets of size $k = n - 2r \ge 0$. Set $m := \lfloor k / 2 \rfloor = \lfloor n / 2 \rfloor - r$. Applying Lemma 2 gives
$$\begin{aligned}
f_n(D_E, D_O)
&= \sum_{P_E,\, P_O} c_{\mathrm{abs}}\big(E \setminus V(P_E),\, O \setminus V(P_O)\big) \\
&\equiv \sum_{D \in \binom{2\mathbb{Z}_{>0}}{m}} \left(\sum_{P_E} M(E \setminus V(P_E), D)\right) \left(\sum_{P_O} M(O \setminus V(P_O), D)\right) \pmod{2}.
\end{aligned}$$
(Note that every difference inside $E$ or inside $O$ is a positive even integer, so only $D \subset 2\mathbb{Z}_{>0}$ can have nonzero terms.)

The bijections $\phi_E : [n] \to E$, $j \mapsto 2j$, and $\phi_O : [n] \to O$, $j \mapsto 2j - 1$, both divide every pairwise distance by exactly $2$. Setting $\widetilde{D}_E := \{d/2 : d \in D_E\}$, $\widetilde{D}_O := \{d/2 : d \in D_O\}$, and $\widetilde{D} := \{d/2 : d \in D\}$, each inner sum counts precisely the ordered pairs $(P_1, P_2)$ of vertex-disjoint partial matchings of $[n]$ with difference sets $(\widetilde{D}_E, \widetilde{D})$ (resp. $(\widetilde{D}_O, \widetilde{D})$). Hence
$$f_n(D_E, D_O) \equiv \sum_{\widetilde{D} \in \binom{\mathbb{Z}_{>0}}{m}} V_n(\widetilde{D}_E, \widetilde{D})\, V_n(\widetilde{D}_O, \widetilde{D}) \pmod{2}.$$
By Lemma 3, a term $\widetilde{D}$ is congruent to $1 \pmod 2$ if and only if both $\widetilde{D}_E \sqcup \widetilde{D} = S_n$ and $\widetilde{D}_O \sqcup \widetilde{D} = S_n$ hold (with disjoint unions). This implies $\widetilde{D}_E = S_n \setminus \widetilde{D} = \widetilde{D}_O$, hence $D_E = D_O$, contradicting $D_E \cap D_O = \emptyset$ and $|D_E| = r \ge 1$. Therefore every term vanishes modulo $2$, and
$$f_n(D_E, D_O) \equiv 0 \pmod{2}.$$

**(b) Reversal symmetry.** Sequence reversal $i \mapsto 2n + 1 - i$ on $[2n]$ preserves every pair's difference, swaps $E$ and $O$ (mapping `EE` pairs to `OO` pairs and vice versa), and therefore yields a bijection $\mathcal{S}_n(D_E, D_O) \xrightarrow{\sim} \mathcal{S}_n(D_O, D_E)$. Hence $f_n(D_E, D_O) = f_n(D_O, D_E)$. Since $D_E \cap D_O = \emptyset$ and $|D_E| = r \ge 1$, we have $D_E \neq D_O$, so the ordered pairs $(D_E, D_O)$ and $(D_O, D_E)$ are distinct and together contribute
$$f_n(D_E, D_O) + f_n(D_O, D_E) = 2 f_n(D_E, D_O) \equiv 0 \pmod{4}.$$

### Conclusion

Summing Case 1 ($f_n(\emptyset, \emptyset) = 1$) and all unordered pairs $\{D_E, D_O\}$ in Case 2 (each contributing $0 \pmod 4$) yields
$$|\mathcal{S}_n| = 1 + \sum_{\{D_E, D_O\}} 2 f_n(D_E, D_O) \equiv 1 \pmod{4}$$
for every integer $n \ge 1$. $\square$

*(For $n = 0$, the empty sequence is unique, giving $|\mathcal{S}_0| = 1 \equiv 1 \pmod 4$ as well.)*
