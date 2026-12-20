# Disproof of Conjecture `conj:details` of Frein, Lévêque, and Sebő (`arXiv:0711.2998v1`)

## Verdict

**DISPROVED (`NO`).** Conjecture 4 (`\label{conj:details}`, inequality `(1)`) of Yannick Frein, Benjamin Lévêque, and András Sebő, *"Optimizing diversity"* (`arXiv:0711.2998v1`, §3, L378–384; **19.1 years old**), is **false**.

Specifically, at the very first case for $k = 2$ beyond the authors' `Theorem~\ref{th:n7}` and `Corollary~\ref{th:n8}` — namely $(n, k, i) = (9, 2, 4)$ — there exists a $(9, 2)$-generator $\mathcal{G}_9$ on $[9] = \{1, \dots, 9\}$ satisfying
$$|\mathcal{G}_9^4| = 6 < 7 = \operatorname{constr}^4(9, 2).$$
Moreover, taking disjoint unions of copies of $\mathcal{G}_9$ with canonical blocks of sizes $4$ and $5$ refutes `conj:details` for **every** integer $k \ge 2$ and **every** integer $n \in \{4k + 1, \dots, 5k - 1\}$ at $i = 4$, achieving an arbitrarily large deficit
$$|\mathcal{G}_{n,k}^4| = \operatorname{constr}^4(n, k) - \min(n - 4k, 5k - n).$$
Because every $(n, k)$-generator is also an $(n, k)$-base (where unions need not be disjoint), the same construction simultaneously disproves the non-disjoint analogue of `conj:details`.

---

## 1. Exact Statement Refuted

In `arXiv:0711.2998v1`:
- For positive integers $n, k$, a family $\mathcal{G} \subseteq \mathcal{P}([n])$ is an **$(n, k)$-generator** if every non-empty subset $X \subseteq [n]$ can be written as a disjoint union of at most $k$ members of $\mathcal{G}$ (L88–97).
- Let $p := p(n, k) := \lceil n/k \rceil$ and $r := r(n, k) \in \{0, \dots, k - 1\}$ with $n = pk - r$. Let $V_1, \dots, V_k$ partition $[n]$ into $r$ sets of size $p - 1$ and $k - r$ sets of size $p$, and set $\operatorname{Constr}(n, k) := (\mathcal{P}(V_1) \cup \dots \cup \mathcal{P}(V_k)) \setminus \{\emptyset\}$ (L186–192).
- For $i \in \{1, \dots, p\}$, define $\mathcal{G}^i := \{g \in \mathcal{G} : |g| \ge i\}$ and $\operatorname{constr}^i(n, k) := |\operatorname{Constr}^i(n, k)| = r \sum_{j=i}^{p-1} \binom{p-1}{j} + (k - r) \sum_{j=i}^{p} \binom{p}{j}$ (L360–362, `prop:formula`).

Conjecture 4 (`\label{conj:details}`, §3, L378–384) asserts:
> For all $n, k \in \mathbb{N}^*$, for every $(n, k)$-generator $\mathcal{G}$, we have $|\mathcal{G}^i| \ge \operatorname{constr}^i(n, k)$ for all $i = 1, \dots, p$.

Note that the quantifier explicitly ranges over **all** (not necessarily optimal) $(n, k)$-generators, matching `Theorem~\ref{th:n7}` (L1293–1294) and `Corollary~\ref{th:n8}` (L1426–1427).

---

## 2. Explicit Counterexample at $(n, k, i) = (9, 2, 4)$

### 2.1 Computation of $\operatorname{constr}^4(9, 2)$

For $n = 9$ and $k = 2$:
- $p(9, 2) = \lceil 9/2 \rceil = 5$, so $i = 4 \in \{1, \dots, 5\}$.
- $r(9, 2) = 5 \cdot 2 - 9 = 1$, so $\operatorname{Constr}(9, 2)$ partitions $[9]$ into one block of size $4$ and one block of size $5$.
- Therefore,
$$\operatorname{constr}^4(9, 2) = 1 \cdot \binom{4}{4} + 1 \cdot \left(\binom{5}{4} + \binom{5}{5}\right) = 1 + (5 + 1) = 7.$$

### 2.2 Construction of $\mathcal{G}_9$

Define the 6-set family $\mathcal{G}_9^4 \subseteq \mathcal{P}([9])$ consisting of four $4$-subsets, one $5$-subset, and one $6$-subset:
- $A_1 = \{1, 4, 6, 7\}$ (size $4$),
- $A_2 = \{1, 5, 6, 8\}$ (size $4$),
- $A_3 = \{2, 3, 4, 9\}$ (size $4$),
- $A_4 = \{2, 5, 8, 9\}$ (size $4$),
- $A_5 = \{3, 4, 5, 7, 8\}$ (size $5$),
- $A_6 = \{1, 2, 3, 6, 7, 9\}$ (size $6$).

Set
$$\mathcal{G}_9 := \{S \subseteq [9] : 1 \le |S| \le 3\} \cup \mathcal{G}_9^4.$$
Clearly $\mathcal{G}_9$ contains $\binom{9}{1} + \binom{9}{2} + \binom{9}{3} = 9 + 36 + 84 = 129$ sets of size at most $3$ and $6$ distinct sets of size at least $4$, so $|\mathcal{G}_9| = 135$ and
$$|\mathcal{G}_9^4| = 6 < 7 = \operatorname{constr}^4(9, 2).$$

*(Note: Every member of $\mathcal{G}_9^4$ is irredundant; deleting $A_1, A_2, A_3, A_4, A_5, A_6$ individually leaves $7, 5, 7, 5, 8, 6$ subsets of $[9]$ ungenerable by at most $2$ disjoint sets, respectively. Also, if the empty set is required to be generated, $\emptyset$ is the empty disjoint union of $0 \le 2$ members of $\mathcal{G}_9$; even if $\emptyset$ were added to $\mathcal{G}_9$, $|\mathcal{G}_9^4|$ would remain $6$.)*

### 2.3 Verification That $\mathcal{G}_9$ Is a $(9, 2)$-Generator

Let $X \subseteq [9]$ be any non-empty subset.
- If $1 \le |X| \le 3$, then $X \in \mathcal{G}_9$ (union of $1$ member).
- If $4 \le |X| \le 6$, partition $X$ arbitrarily into two non-empty subsets of sizes $\lfloor |X|/2 \rfloor$ and $\lceil |X|/2 \rceil$; both lie in $\{2, 3\}$, so both belong to $\mathcal{G}_9$ (disjoint union of $2$ members).
- If $7 \le |X| \le 9$, we need $X$ to contain some $A_j \in \mathcal{G}_9^4$ whose complement $X \setminus A_j$ either is empty, has size at most $3$ (hence belongs to $\mathcal{G}_9$), or equals another $A_\ell \in \mathcal{G}_9^4$.
  - **$|X| = 9$:** $[9] = A_6 \sqcup \{4, 5, 8\}$, and $|\{4, 5, 8\}| = 3$, so $\{4, 5, 8\} \in \mathcal{G}_9$.
  - **$|X| = 8$:** Every $8$-subset is $[9] \setminus \{x\}$ for $x \in [9]$. Since $A_1 \cap A_4 = \emptyset$ with $A_1 \cup A_4 = [9] \setminus \{3\}$, and $A_2 \cap A_3 = \emptyset$ with $A_2 \cup A_3 = [9] \setminus \{7\}$:
    - For $x = 3$: $[9] \setminus \{3\} = A_1 \sqcup A_4$.
    - For $x = 7$: $[9] \setminus \{7\} = A_2 \sqcup A_3$.
    - For $x \in \{4, 5, 8\}$: $A_6 \subseteq [9] \setminus \{x\}$ with $|([9] \setminus \{x\}) \setminus A_6| = 2 \le 3$.
    - For $x \in \{1, 2, 6, 9\}$: $A_5 \subseteq [9] \setminus \{x\}$ with $|([9] \setminus \{x\}) \setminus A_5| = 3 \le 3$.
    Thus all $\binom{9}{8} = 9$ subsets of size $8$ are $2$-generated.
  - **$|X| = 7$:** Every $7$-subset is $[9] \setminus \{x, y\}$ for a $2$-subset $\{x, y\} \subseteq [9]$. It is $2$-generated by one set $A_j \in \mathcal{G}_9^4$ and a remaining set of size $7 - |A_j| \le 3$ whenever $A_j \cap \{x, y\} = \emptyset$. Therefore, it suffices to verify that **every $2$-subset $\{x, y\} \subseteq [9]$ is disjoint from at least one of $A_1, \dots, A_6$** — equivalently, no pair $\{x, y\}$ intersects every $A_j$, i.e. $\bigcap_{j=1}^6 \{e \in \binom{[9]}{2} : e \cap A_j \neq \emptyset\} = \emptyset$.
    By exact complementation, the sets $B_j := [9] \setminus A_j$ are:
    - $B_1 = \{2, 3, 5, 8, 9\}$ (covers all $\binom{5}{2} = 10$ pairs inside $\{2, 3, 5, 8, 9\}$),
    - $B_2 = \{2, 3, 4, 7, 9\}$,
    - $B_3 = \{1, 5, 6, 7, 8\}$,
    - $B_4 = \{1, 3, 4, 6, 7\}$,
    - $B_5 = \{1, 2, 6, 9\}$,
    - $B_6 = \{4, 5, 8\}$.
    We verify directly that $\bigcup_{j=1}^6 \binom{B_j}{2} = \binom{[9]}{2}$ (all $36$ pairs) by checking the pairs incident to each vertex in increasing order:
    - $1$ with $\{2, 6, 9\} \subseteq B_5$; with $\{3, 4, 7\} \subseteq B_4$; with $\{5, 8\} \subseteq B_3$. (All $8$ pairs.)
    - $2$ with $\{3, 5, 8, 9\} \subseteq B_1$; with $\{4, 7\} \subseteq B_2$; with $\{6\} \subseteq B_5$. (All $7$ remaining pairs.)
    - $3$ with $\{4, 7, 9\} \subseteq B_2$; with $\{5, 8\} \subseteq B_1$; with $\{6\} \subseteq B_4$. (All $6$ remaining pairs.)
    - $4$ with $\{5, 8\} \subseteq B_6$; with $\{6, 7\} \subseteq B_4$; with $\{9\} \subseteq B_2$. (All $5$ remaining pairs.)
    - $5$ with $\{6, 7, 8\} \subseteq B_3$; with $\{9\} \subseteq B_1$. (All $4$ remaining pairs.)
    - $6$ with $\{7, 8\} \subseteq B_3$; with $\{9\} \subseteq B_5$. (All $3$ remaining pairs.)
    - $7$ with $\{8\} \subseteq B_3$; with $\{9\} \subseteq B_2$. (All $2$ remaining pairs.)
    - $8$ with $\{9\} \subseteq B_1$. (Final $1$ pair.)
    Total: $8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 36 = \binom{9}{2}$ pairs!

Hence every non-empty subset of $[9]$ is a disjoint union of at most $2$ members of $\mathcal{G}_9$, so $\mathcal{G}_9$ is a $(9, 2)$-generator with $|\mathcal{G}_9^4| = 6 < 7 = \operatorname{constr}^4(9, 2)$. $\square$

---

## 3. Infinite Family With Unbounded Deficit

**Proposition.** For every integer $k \ge 2$ and every integer $n$ satisfying $4k + 1 \le n \le 5k - 1$, let $s := n - 4k \in \{1, \dots, k - 1\}$ and $t := \min(s, k - s) \ge 1$. Then $p(n, k) = 5$, and there exists an $(n, k)$-generator $\mathcal{G}_{n,k}$ such that
$$|\mathcal{G}_{n,k}^4| = \operatorname{constr}^4(n, k) - t.$$

**Proof.** Set $m := s - t$ and $v := k - 2t - m$.
- Since $t = \min(s, k - s)$, we have $t \ge 1$, $m = s - t \ge 0$, and $v = k - t - s = (k - s) - t \ge 0$.
- Moreover, $2t + m + v = k$ and $9t + 5m + 4v = 4(2t + m + v) + (t + m) = 4k + s = n$.
- Since $4k < n < 5k$, we have $p(n, k) = \lceil n/k \rceil = 5$ and $r(n, k) = 5k - n = k - s = t + v$. Thus
  $$\operatorname{constr}^4(n, k) = (k - s) \cdot \binom{4}{4} + s \cdot \left(\binom{5}{4} + \binom{5}{5}\right) = (k - s) + 6s = k + 5s.$$

Partition $[n]$ into pairwise disjoint blocks:
- $t$ blocks $U_1, \dots, U_t$ each of size $9$,
- $m$ blocks $W_1, \dots, W_m$ each of size $5$,
- $v$ blocks $V_1, \dots, V_v$ each of size $4$.

For each $a \in \{1, \dots, t\}$, let $\mathcal{H}_a \subseteq \mathcal{P}(U_a)$ be a copy of $\mathcal{G}_9^4$ transported to $U_a$ by a bijection $[9] \to U_a$ (so $|\mathcal{H}_a| = 6$, and $\mathcal{H}_a$ together with all non-empty subsets of $U_a$ of size at most $3$ forms a $(U_a, 2)$-generator). Define
$$\mathcal{G}_{n,k} := \{S \subseteq [n] : 1 \le |S| \le 3\} \;\cup\; \bigcup_{a=1}^{t} \mathcal{H}_a \;\cup\; \bigcup_{\ell=1}^{m} \{S \subseteq W_\ell : |S| \ge 4\} \;\cup\; \{V_1, \dots, V_v\}.$$

1. **$(n, k)$-generation:** Let $X \subseteq [n]$ be any non-empty subset. Intersecting $X$ with the partition blocks writes $X$ as a disjoint union
   $$X = \bigsqcup_{a=1}^{t} (X \cap U_a) \;\sqcup\; \bigsqcup_{\ell=1}^{m} (X \cap W_\ell) \;\sqcup\; \bigsqcup_{j=1}^{v} (X \cap V_j).$$
   - Each non-empty $X \cap U_a$ is a disjoint union of at most $2$ members of $\mathcal{G}_{n,k}$ (using $\mathcal{H}_a$ and subsets of $U_a$ of size $\le 3$).
   - Each non-empty $X \cap W_\ell$ has size in $\{1, 2, 3, 4, 5\}$, hence itself belongs to $\mathcal{G}_{n,k}$ ($1$ member).
   - Each non-empty $X \cap V_j$ has size in $\{1, 2, 3, 4\}$, hence itself belongs to $\mathcal{G}_{n,k}$ ($1$ member).
   Since empty intersections contribute $0$ members, $X$ is a disjoint union of at most $2t + m + v = k$ members of $\mathcal{G}_{n,k}$.

2. **Count of sets of size $\ge 4$:** Every set in $\mathcal{G}_{n,k}^4$ is non-empty and contained in a unique block among $U_1, \dots, U_t, W_1, \dots, W_m, V_1, \dots, V_v$, so the unions are pairwise disjoint. Therefore
   $$|\mathcal{G}_{n,k}^4| = 6t + 6m + v = (2t + m + v) + 5(t + m) - t = k + 5s - t = \operatorname{constr}^4(n, k) - t.$$

In particular, setting $k = 2t$ and $n = 9t$ yields $s = t$, $m = v = 0$, and $|\mathcal{G}_{9t, 2t}^4| = 6t = \operatorname{constr}^4(9t, 2t) - t$, so the deficit can be arbitrarily large. $\square$

---

## 4. Machine Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/frein-0711.2998-details-conjecture/verify.py
```
The script uses pure Python standard library (`ast`, `itertools`, `math`, `sys`) with zero floats, zero complex numbers, zero true division (`ast.Div`), and zero exponentiation (`ast.Pow` / `pow`), enforced by an internal AST self-audit. It verifies:
- `constr_i` against the paper's worked example $\operatorname{constr}(13, 5) = 27$, $\operatorname{constr}^2(13, 5) = 14$, $\operatorname{constr}^3(13, 5) = 3$, and computes $\operatorname{constr}^4(9, 2) = 7$ both by formula and by explicit enumeration of $\operatorname{Constr}(9, 2)$;
- all $2^9 = 512$ subsets of $[9]$ are disjoint unions of at most $2$ members of $\mathcal{G}_9$ (with explicit coverage by subset size), and $|\mathcal{G}_9^4| = 6 < 7$;
- all $36$ pairs in $\binom{[9]}{2}$ are contained in $\bigcup_{j=1}^6 \binom{[9] \setminus A_j}{2}$;
- irredundancy of each $A_1, \dots, A_6$ (exact missed-subset counts `7, 5, 7, 5, 8, 6`);
- the infinite-family identities for all $k \in \{2, \dots, 20\}$ and all $n \in \{4k + 1, \dots, 5k - 1\}$, plus exhaustive brute-force verification of all $2^{13} = 8192$ subsets for $(n, k, i) = (13, 3, 4)$ ($|\mathcal{G}_{13,3}^4| = 7 < 8 = \operatorname{constr}^4(13, 3)$).
