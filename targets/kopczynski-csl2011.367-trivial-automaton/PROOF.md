# Proof: Exact Depth Dichotomy for Incomplete Tree Consistency with a Trivial Automaton

We resolve the open question in Section 6 of Eryk Kopczyński, *Trees in trees: is the incomplete information about a tree consistent?* (*CSL 2011*, *LIPIcs* 12:367–380, printed p. 379, `doi:10.4230/LIPIcs.CSL.2011.367`).

Immediately after Proposition 6.2 (which shows that Problem 4.2 without fixed $\mathcal{L}$ is $\mathsf{NP}$-complete for a fixed 2-state automaton and depth-2 patterns), Kopczyński asks:

> *"We don't know whether the problem is already NP complete for a trivial automaton."*

Let $A = (\{a\}, \{q_I\}, q_I, \{(a, q_I, q_I, q_I)\})$ be the trivial tree automaton ($|\Sigma| = 1$, $|Q| = 1$, $|\delta| = 1$), which accepts **every** finite binary tree $T : \tau \to \{a\}$ (with $\tau \subset \{0, 1\}^*$ finite and prefix-closed). We completely settle both readings of the question — the **depth-2** reading (inheriting depth 2 from Proposition 6.2) and the **general-depth** reading (Problem 4.2):

- **Theorem 1 (Depth 2 is in $\mathsf{PTIME}$):** For the trivial automaton and depth-2 incomplete tree descriptions $P$ (with edge languages given as NFAs, DFAs, or regular expressions), Problem 4.2 is solvable in **polynomial time** (hence **not** $\mathsf{NP}$-complete assuming $\mathsf{P} \neq \mathsf{NP}$).
- **Theorem 2 (Depth 3 is $\mathsf{NP}$-complete):** For the trivial automaton and depth-3 incomplete tree descriptions $P$ (already when every edge language is a **finite** set of at most $3$ words, with no Kleene stars), Problem 4.2 is **$\mathsf{NP}$-complete**. Consequently, Problem 4.2 with the trivial automaton and arbitrary regular languages (NFAs, DFAs, or regexes) is $\mathsf{NP}$-hard already at depth 3 (and $\mathsf{NP}$-complete on all finite-language instances of any depth).

*(Scope remark on arbitrary cyclic NFAs at depth $\ge 3$: We do not assume or claim an unproved polynomial witness bound for intersecting/avoiding arbitrary cyclic NFAs at general depth; for all explicit/star-free finite languages, witness size is trivially bounded by the input size, giving exact $\mathsf{NP}$-completeness.)*

---

## Proof of Theorem 1 (Depth 2 $\in \mathsf{PTIME}$)

Let $P = (V^P, E^P, p_0, C, L)$ be a depth-2 pattern, consisting of the root $p_0$ and $n \ge 0$ leaf children $p_1, \dots, p_n$ (so $V^P = \{p_0, p_1, \dots, p_n\}$ and $E^P = \{(p_0, p_i) : 1 \le i \le n\}$).

*(Trivial edge cases:)* If $C(p) = \emptyset$ for any $p \in V^P$, return `NO` immediately. If $n = 0$, the 1-node tree $\{(\varepsilon, a)\}$ matches $P$, so return `YES`. Otherwise assume $n \ge 1$ and $C(p) = \{a\}$ for every $p \in V^P$. (The argument applies verbatim if $|\Sigma| > 1$ with $|Q| = 1$ and $\delta = \Sigma \times \{q_I\}^3$, simply requiring each $C(p) \neq \emptyset$.)

**Claim 1.1.** *$P$ is matched by some finite binary tree over $\{a\}$ if and only if there exist pairwise distinct nonempty words $w_1, \dots, w_n \in \{0, 1\}^+$ such that $w_i \in L(p_0, p_i)$ for every $i \in \{1, \dots, n\}$.*

*Proof.*
($\Rightarrow$) If $T$ matches $P$, Definition 4.1 gives, for each $i \in \{1, \dots, n\}$, a nonempty offset $w_i \in L(p_0, p_i) \setminus \{\varepsilon\}$ and a tree $U_i$ matching $P[p_i]$ such that the sets $w_i \mathrm{dom}(U_i)$ are pairwise disjoint. Since $P[p_i]$ has root $p_i$, $\varepsilon \in \mathrm{dom}(U_i)$, so $w_i = w_i \varepsilon \in w_i \mathrm{dom}(U_i)$. Hence $w_1, \dots, w_n$ are pairwise distinct.

($\Leftarrow$) Conversely, given pairwise distinct $w_1, \dots, w_n \in \{0, 1\}^+$ with $w_i \in L(p_0, p_i)$, let $\tau := \{\varepsilon\} \cup \{ u \in \{0, 1\}^* : u \text{ is a prefix of some } w_i \}$ and set $T(u) := a$ for all $u \in \tau$. Then $\tau$ is a finite prefix-closed subset of $\{0, 1\}^*$, so $T$ is accepted by $A$. Taking each $U_i$ to be the 1-node tree $\{(\varepsilon, a)\}$ (which matches the leaf subpattern $P[p_i]$), each $U_i$ is an inner subtree of $T$ at offset $w_i \neq \varepsilon$, and the sets $w_i \mathrm{dom}(U_i) = \{w_i\}$ are pairwise disjoint. Thus $T$ matches $P$. $\square$

*(Note: for depth 2, the injective matching definition of [4] coincides with Definition 4.1 because every $U_i$ is a single node, so the same $\mathsf{PTIME}$ algorithm applies to it as well.)*

**Claim 1.2 (Short-word extraction).** *Let $M$ be an $\varepsilon$-free NFA over $\{0, 1\}$ with $s \ge 1$ states recognizing a language $L' \subseteq \{0, 1\}^+$. Let $S \subseteq L'$ be a finite subset with $|S| = t \ge 0$, and let $K := \max(\{0\} \cup \{|x| : x \in S\})$. If $L' \setminus S \neq \emptyset$, then a shortest word $w \in L' \setminus S$ satisfies $|w| \le K + s$.*

*Proof.* Suppose for contradiction that a shortest word $w \in L' \setminus S$ has $|w| > K + s$. Consider an accepting run $q_0, q_1, \dots, q_{|w|}$ of $M$ on $w$. Because $M$ has only $s$ states, among the first $s + 1$ states $q_0, \dots, q_s$ there exist indices $0 \le r_1 < r_2 \le s$ with $q_{r_1} = q_{r_2}$. Removing the cycle $w[r_1..r_2-1]$ produces a word $w' \in L'$ (accepted by the shortened run) of length
$$|w'| = |w| - (r_2 - r_1).$$
Since $1 \le r_2 - r_1 \le s$, we have $K < |w| - s \le |w'| < |w|$. Because $|w'| > K$, we have $w' \notin S$ (and $|w'| > 0$ since $K \ge 0$), so $w' \in L' \setminus S$ is strictly shorter than $w$, contradiction. $\square$

By induction on $t = 0, 1, \dots, n-1$, the first $n$ distinct shortest words found in $L'$ each have length at most $(t + 1) s \le n s$.

**Polynomial-time algorithm.**
1. For each $i \in \{1, \dots, n\}$, represent $L(p_0, p_i)$ as an $\varepsilon$-free NFA $M_i$ with $s_i$ states (a regex of size $r_i$ converts to an $\varepsilon$-free NFA with $O(r_i)$ states in polynomial time; a DFA of size $s_i$ is already an $\varepsilon$-free NFA). Intersect $M_i$ with a 2-state DFA for $\{0, 1\}^+$ to obtain an $\varepsilon$-free NFA $M'_i$ with $s'_i \le 2 s_i$ states recognizing $L'_i := L(p_0, p_i) \setminus \{\varepsilon\}$.
2. Initialize $T_i := \emptyset$. Repeat up to $n$ times:
   - Build a DFA $D(T_i)$ recognizing $\{0, 1\}^* \setminus T_i$: take the trie of all words in $T_i$ (marking nodes corresponding to words in $T_i$ as rejecting and all other trie nodes as accepting), and add one accepting sink state for every transition leaving the trie. By Claim 1.2, every word in $T_i$ has length at most $|T_i| \cdot s'_i < n s'_i$, so $D(T_i)$ has at most $2 + \sum_{x \in T_i} |x| \le 2 + n^2 s'_i$ states.
   - Form the product NFA $M'_i \times D(T_i)$ (at most $s'_i (2 + n^2 s'_i)$ states) and run BFS from its start state(s) to find a shortest word $w \in L'_i \setminus T_i$. If none exists, stop (then $T_i = L'_i$); otherwise add $w$ to $T_i$.
3. Form the bipartite graph $H = (\{1, \dots, n\},\, W)$ where $W := \bigcup_{i=1}^n T_i$ (so $|W| \le n^2$, and each word has length at most $n \max_i s'_i$), with an edge $(i, w)$ iff $w \in T_i$.
4. Compute a maximum-cardinality matching in $H$ in polynomial time (e.g., Hopcroft–Karp or augmenting paths) and return `YES` iff the matching has size $n$.

**Correctness of Step 3–4.** By construction, for each $i$, either $T_i = L'_i$ or ($T_i \subseteq L'_i$ and $|T_i| = n$). We claim there exist pairwise distinct $w_1 \in L'_1, \dots, w_n \in L'_n$ iff there exist pairwise distinct $w_1 \in T_1, \dots, w_n \in T_n$:
- ($\Leftarrow$) Immediate from $T_i \subseteq L'_i$.
- ($\Rightarrow$) Among all tuples $(w_1, \dots, w_n)$ of pairwise distinct words with $w_i \in L'_i$, choose one maximizing $|\{i : w_i \in T_i\}|$. If some index $i$ has $w_i \notin T_i$, then $T_i \subsetneq L'_i$, so $|T_i| = n$. Since there are only $n - 1$ other words $\{w_j : j \neq i\}$, by the pigeonhole principle some $w' \in T_i$ differs from all $w_j$ ($j \neq i$). Replacing $w_i$ by $w'$ keeps all words pairwise distinct and strictly increases $|\{i : w_i \in T_i\}|$, contradiction.

Together with Claim 1.1, the algorithm is exact and runs in time polynomial in $n$ and $\sum_i s_i$. $\square$

---

## Proof of Theorem 2 (Depth 3 Is $\mathsf{NP}$-Complete)

We prove $\mathsf{NP}$-completeness for Problem 4.2 restricted to the trivial automaton $A = (\{a\}, \{q_I\}, q_I, \{(a, q_I, q_I, q_I)\})$ and depth-3 incomplete tree descriptions with finite edge languages (each of cardinality at most $3$).

**Membership in $\mathsf{NP}$.** Given any pattern $P = (V^P, E^P, p_0, C, L)$ whose edge languages are finite (say given as explicit word lists, Kleene-star-free regular expressions using only union, concatenation, and letters, or acyclic NFAs/DFAs), a certificate consists of a word $w_p \in L(q, p) \setminus \{\varepsilon\}$ for every non-root vertex $p \in V^P \setminus \{p_0\}$ (with parent $q$). From these, compute the absolute offset $v_p \in \{0, 1\}^*$ of each $p \in V^P$ ($v_{p_0} := \varepsilon$, $v_p := v_q w_p$). The verifier checks in polynomial time that:
1. $C(p) \neq \emptyset$ for every $p \in V^P$ (for trivial $A$, $a \in C(p)$);
2. $w_p \in L(q, p) \setminus \{\varepsilon\}$ for every edge $(q, p) \in E^P$; and
3. for every $q \in V^P$ and every pair of distinct children $p, p' \in q E^P$, the minimal subtree domains $S_p := \bigcup_{r \in V(P[p])} \{u : v_p \preceq u \preceq v_r\}$ and $S_{p'} := \bigcup_{r' \in V(P[p'])} \{u : v_{p'} \preceq u \preceq v_{r'}\}$ are disjoint.

*(Check: if $S_p \cap S_{p'} \neq \emptyset$, pick $u \in S_p \cap S_{p'}$. Then $v_p \preceq u$ and $v_{p'} \preceq u$, so w.l.o.g. $v_p \preceq v_{p'} \preceq u \preceq v_r$ for some $r \in V(P[p])$, meaning $v_{p'}$ is a prefix of some $v_r$ with $r \in V(P[p])$ and has $v_p$ as a prefix! Thus $S_p \cap S_{p'} = \emptyset$ holds iff no $v_{p'}$ lies on any path between $v_p$ and $v_r$ ($r \in V(P[p])$), and symmetrically — a polynomial-time check! Conversely, if all sibling sets $S_p$ are pairwise disjoint, setting $\tau := \{\varepsilon\} \cup \bigcup_{p \in V^P} \{u : u \preceq v_p\}$ and $T(u) := a$ yields a finite tree accepted by $A$ matching $P$ with $U_p$ having domain $\{t : v_p t \in S_p\}$; and in any matching tree $T$, every $U_p$ must contain $v_r$ for all $r \in V(P[p])$ and hence by prefix-closure contains all of $S_p$!)*

Since each word $w_p$ in a finite language has length bounded by the size of $L(q, p)$ (at most $|P|$), the certificate has polynomial size and verifies in polynomial time.

**$\mathsf{NP}$-hardness (reduction from `3-SAT`).** Let $\varphi = c_1 \land \dots \land c_m$ be a `3-SAT` instance over variables $x_1, \dots, x_k$ ($k, m \ge 1$), where each clause $c_j$ is a disjunction of up to $3$ literals over $\{x_i, \neg x_i : 1 \le i \le k\}$.

Construct a depth-3 pattern $P_\varphi = (V^P, E^P, p_0, C, L)$ (with $C(p) := \{a\}$ for every $p \in V^P$) as follows:
- Root $p_0$.
- For each variable $i \in \{1, \dots, k\}$:
  - add a child $v_i$ of $p_0$ with edge language
    $$L(p_0, v_i) := \{ 0^i 1 0,\; 0^i 1 1 \};$$
  - add $m$ leaf children $v_{i, 1}, \dots, v_{i, m}$ of $v_i$, with edge languages
    $$L(v_i, v_{i, j}) := \{ 0^j 1 \} \qquad (1 \le j \le m).$$
- For each clause $j \in \{1, \dots, m\}$:
  - add a leaf child $c_j$ of $p_0$ with edge language
    $$L(p_0, c_j) := \{ w_j(\ell) : \ell \text{ is a literal in } c_j \},$$
    where for each $i \in \{1, \dots, k\}$:
    $$w_j(x_i) := 0^i 1 1 0^j 1, \qquad w_j(\neg x_i) := 0^i 1 0 0^j 1.$$

*(Notice: every language in $\mathcal{L}$ is a finite set of at most $3$ nonempty words over $\{0, 1\}$, of length at most $k + m + 4$. The pattern $P_\varphi$ has $1 + k + km + m$ vertices and total encoding size $O(km^2 + k^2 + m^2) = O((k + m)^3)$ — whether each edge language is represented as an explicit list, Kleene-star-free regular expression, NFA, or DFA — so $P_\varphi$ is computable in polynomial time!)*

**Correctness of the reduction.** We prove $\varphi$ is satisfiable iff there exists a finite binary tree $T$ over $\{a\}$ matching $P_\varphi$.

Write $D_m := \{0^r : 0 \le r \le m\} \cup \{0^j 1 : 1 \le j \le m\} \subset \{0, 1\}^*$. Note $D_m$ is the smallest prefix-closed subset of $\{0, 1\}^*$ containing $\{\varepsilon\} \cup \{0^j 1 : 1 \le j \le m\}$, and every word in $L(p_0, v_i), L(v_i, v_{i, j}), L(p_0, c_j)$ is nonempty.

For any choice of $w_{v_i} = 0^i 1 b_i \in L(p_0, v_i)$ ($b_i \in \{0, 1\}$, $1 \le i \le k$) and $w_{c_j} \in L(p_0, c_j)$ ($1 \le j \le m$), consider the family of sets $\{w_{v_i} D_m : 1 \le i \le k\} \cup \{\{w_{c_j}\} : 1 \le j \le m\}$:
1. **Variable–variable disjointness (always holds):** Every word in $w_{v_i} D_m$ begins with $0^i 1$. Since $\{0^i 1 : 1 \le i \le k\}$ is prefix-free (for $i < i'$, $0^i 1$ has `1` at position $i$ while $0^{i'} 1$ has `0` at position $i$), the sets $w_{v_i} D_m$ and $w_{v_{i'}} D_m$ are disjoint for all $i \neq i'$.
2. **Clause–clause disjointness (always holds):** Every word in $L(p_0, c_j)$ has the form $0^i 1 b 0^j 1$ ($b \in \{0, 1\}$), in which the first `1` occurs at position $i$, followed by one bit $b$, followed by the unique suffix $0^j 1$. Thus the suffix after position $i + 1$ determines $j$ uniquely, so $w_{c_j} \neq w_{c_{j'}}$ for all $j \neq j'$.
3. **Variable–clause disjointness:** Write $w_{c_j} = 0^i 1 b 0^j 1$ ($b \in \{0, 1\}$). For any $i' \neq i$, $w_{c_j}$ begins with $0^i 1$ while every word in $w_{v_{i'}} D_m$ begins with $0^{i'} 1$, so $w_{c_j} \notin w_{v_{i'}} D_m$. For $i' = i$, since $w_{v_i} = 0^i 1 b_i$:
   - if $b \neq b_i$, then $w_{c_j}$ and every word in $w_{v_i} D_m$ differ at position $i + 1$, so $w_{c_j} \notin w_{v_i} D_m$;
   - if $b = b_i$, then $w_{c_j} = 0^i 1 b_i 0^j 1 = w_{v_i} 0^j 1 \in w_{v_i} D_m$ (since $0^j 1 \in D_m$).

*(If a clause $c_j$ is a tautology containing both $x_i$ and $\neg x_i$, both $0^i 1 1 0^j 1$ and $0^i 1 0 0^j 1$ belong to $L(p_0, c_j)$, so choosing $b = 1 - b_i$ always succeeds. Duplicate literals in $c_j$ simply collapse in the set $L(p_0, c_j)$. An empty clause gives $L(p_0, c_j) = \emptyset$, so no $w_{c_j}$ exists.)*

Now check both directions:
- ($\Rightarrow$) Suppose $\tau : \{x_1, \dots, x_k\} \to \{\mathrm{False}, \mathrm{True}\}$ satisfies $\varphi$. For each $i \in \{1, \dots, k\}$, set $b_i := 0$ if $\tau(x_i) = \mathrm{True}$ and $b_i := 1$ if $\tau(x_i) = \mathrm{False}$, and set $w_{v_i} := 0^i 1 b_i \in L(p_0, v_i)$. For each $j \in \{1, \dots, m\}$, pick a literal $\ell_j \in c_j$ satisfied by $\tau$, and set $w_{c_j} := w_j(\ell_j) \in L(p_0, c_j)$. Write $w_{c_j} = 0^i 1 b 0^j 1$:
  - if $\ell_j = x_i$, then $\tau(x_i) = \mathrm{True}$, so $b_i = 0 \neq 1 = b$;
  - if $\ell_j = \neg x_i$, then $\tau(x_i) = \mathrm{False}$, so $b_i = 1 \neq 0 = b$.
  By (1)–(3), the sets $w_{v_i} D_m$ and $\{w_{c_j}\}$ are pairwise disjoint. Let $\tau_T$ be the prefix closure of $\bigcup_{i=1}^k w_{v_i} D_m \cup \{w_{c_j} : 1 \le j \le m\}$ and set $T(u) := a$ for all $u \in \tau_T$. Then $T$ is accepted by $A$, $T(\varepsilon) = a \in C(p_0)$, each $U_{v_i}$ (with domain $D_m$, containing the disjoint singleton inner subtrees at the distinct nonempty offsets $0^1 1, \dots, 0^m 1$) matches $P_\varphi[v_i]$, each singleton $U_{c_j} = \{(\varepsilon, a)\}$ matches $P_\varphi[c_j]$, and all these subtrees are pairwise disjoint inner subtrees of $T$ at nonempty offsets. Thus $T$ matches $P_\varphi$.

- ($\Leftarrow$) Conversely, suppose $T$ matches $P_\varphi$. By Definition 4.1, there exist offsets $w_{v_i} = 0^i 1 b_i \in L(p_0, v_i)$ ($b_i \in \{0, 1\}$), offsets $w_{c_j} \in L(p_0, c_j)$, and trees $U_{v_i}$ matching $P_\varphi[v_i]$ and $U_{c_j}$ matching $P_\varphi[c_j]$ such that the sets $w_{v_i} \mathrm{dom}(U_{v_i})$ and $w_{c_j} \mathrm{dom}(U_{c_j})$ are pairwise disjoint. For each $i$, since $U_{v_i}$ matches $P_\varphi[v_i]$, we have $\varepsilon \in \mathrm{dom}(U_{v_i})$ and $0^j 1 \in \mathrm{dom}(U_{v_i})$ for every $j \in \{1, \dots, m\}$, so $D_m \subseteq \mathrm{dom}(U_{v_i})$ (by prefix-closure). Also $\varepsilon \in \mathrm{dom}(U_{c_j})$, so $w_{c_j} \in w_{c_j} \mathrm{dom}(U_{c_j})$. Hence $w_{c_j} \notin w_{v_i} D_m$ for all $i, j$.
  Define $\tau(x_i) := \mathrm{True}$ if $b_i = 0$ and $\tau(x_i) := \mathrm{False}$ if $b_i = 1$. For every clause $j \in \{1, \dots, m\}$, let $\ell_j \in c_j$ be the literal with $w_{c_j} = w_j(\ell_j) = 0^i 1 b 0^j 1$. By (3), since $w_{c_j} \notin w_{v_i} D_m$, we must have $b \neq b_i$:
  - if $\ell_j = x_i$, then $b = 1$, so $b_i = 0$, hence $\tau(x_i) = \mathrm{True}$ satisfies $c_j$;
  - if $\ell_j = \neg x_i$, then $b = 0$, so $b_i = 1$, hence $\tau(x_i) = \mathrm{False}$ satisfies $c_j$.
  Therefore $\tau$ satisfies $\varphi$. $\square$

---

## Verification Summary

Run `.venv/bin/python -B -W error -u targets/kopczynski-csl2011.367-trivial-automaton/verify.py`:
- Implements Theorem 1's exact depth-2 $\mathsf{PTIME}$ algorithm (complement-trie DFA, product NFA, BFS shortest word, augmenting-path bipartite matching) and cross-checks exact agreement with exhaustive search on adversarial and 25 random depth-2 instances (including $\varepsilon \in L_i$, cyclic NFAs `0(0^2)^*` / `0(0^3)^*`, and tight $|L_i| < n$ vs. $|L_i| \ge n$ instances).
- Verifies Claim 1.2's short-word bound $|w| \le K + s'$ on cyclic unary NFAs.
- Implements Theorem 2's exact depth-3 `3-SAT -> Problem 4.2` reduction and cross-checks exact `IFF` agreement (with explicit binary-tree domain construction and full pairwise disjointness checks on `w_p · dom(U_p)`) against brute-force `3-SAT` solving on edge-case formulas (tautological clause, duplicate literals, empty clause, sat/unsat flip pair) and 30 random `3-SAT` formulas.
- Self-audits AST for zero float literals, zero `float` identifiers, and zero `/` (`ast.Div`).
