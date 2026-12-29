# Proof: Exact Characterization and Algorithm for $\underline{\mathsf{F}}(L)$

## 1. Preliminaries and Exact Definitions

Let $\Sigma$ be a finite non-empty alphabet equipped with a fixed strict linear order $\prec$. The *quasi-lexicographical order* $\preceq$ on $\Sigma^*$ orders words first by length and then lexicographically:
$$u \prec v \iff |u| < |v| \;\lor\; \bigl(|u| = |v| \land \exists p, s, s' \in \Sigma^*,\, \exists a, b \in \Sigma,\; u = pas \land v = pbs' \land a \prec b\bigr).$$
Note that $(\Sigma^*, \preceq)$ is a well-order (every non-empty subset has a unique minimum).

Following Câmpeanu, Moreira, and Reis [1] (`arXiv:1407.0160v3`, `DLjournal.tex` L1560–1566, L1678–1680; journal version [2]):
- For $x, y \in \Sigma^*$, the *two-sided quotient* of $L \subseteq \Sigma^*$ by $(x, y)$ is $x^{-1} L y^{-1} := \{w \in \Sigma^* \mid xwy \in L\}$.
- The two-sided Myhill–Nerode equivalence relation $\approxeq_L$ on $\Sigma^* \times \Sigma^*$ is defined by
  $$(x, y) \approxeq_L (x', y') \iff x^{-1} L y^{-1} = (x')^{-1} L (y')^{-1}.$$
- For two contexts $(x, y), (x', y') \in \Sigma^* \times \Sigma^*$, their distinguishing word set is
  $$\mathsf{F}_L((x, y), (x', y')) := x^{-1} L y^{-1} \Delta (x')^{-1} L (y')^{-1},$$
  where $A \Delta B := (A \setminus B) \cup (B \setminus A)$. When $(x, y) \not\approxeq_L (x', y')$, this set is non-empty, and we write
  $$\underline{\mathsf{F}}_{(x,y),(x',y')}(L) := \min_{\preceq} \mathsf{F}_L((x, y), (x', y')).$$
- The minimal two-sided distinguishability set is
  $$\underline{\mathsf{F}}(L) := \bigl\{\underline{\mathsf{F}}_{(x,y),(x',y')}(L) \;\big|\; x, y, x', y' \in \Sigma^*,\; (x, y) \not\approxeq_L (x', y')\bigr\}.$$
  *(In [1] L1678, the text writes $x \not\approxeq_L y$ and $\underline{\mathsf{F}}_{x,y}(L)$ as shorthand for pairs of contexts $(x, y) \not\approxeq_L (x', y')$.)*

Let $\mathcal{A} = (Q, \Sigma, \delta, q_0, F)$ be the minimal complete DFA recognizing $L$, with $|Q| = n \ge 1$ and extended transition function $\delta : Q \times \Sigma^* \to Q$. *(Every state $q \in Q$ is reachable from $q_0$.)*

---

## 2. Structural Lemmas

### Lemma 1 (Infix Closure of $\underline{\mathsf{F}}(L)$)
For every regular language $L \subseteq \Sigma^*$, the set $\underline{\mathsf{F}}(L)$ is **infix-closed** (factorial): if $w = u z v \in \underline{\mathsf{F}}(L)$ with $u, z, v \in \Sigma^*$, then $z \in \underline{\mathsf{F}}(L)$.

**Proof.** Let $w = uzv \in \underline{\mathsf{F}}(L)$, so there exist $(x, y), (x', y') \in \Sigma^* \times \Sigma^*$ with $w = \min_{\preceq}(x^{-1} L y^{-1} \Delta (x')^{-1} L (y')^{-1})$. Set $x_1 := xu$, $y_1 := vy$, $x'_1 := x'u$, and $y'_1 := vy'$. Then
$$z \in x_1^{-1} L y_1^{-1} \Delta (x'_1)^{-1} L (y'_1)^{-1} \iff xuzvy \in L \not\Leftrightarrow x'uzvy' \in L \iff w \in x^{-1} L y^{-1} \Delta (x')^{-1} L (y')^{-1},$$
so $z \in \mathsf{F}_L((x_1, y_1), (x'_1, y'_1))$ (in particular $(x_1, y_1) \not\approxeq_L (x'_1, y'_1)$). Let $z^* := \min_{\preceq} \mathsf{F}_L((x_1, y_1), (x'_1, y'_1)) \in \underline{\mathsf{F}}(L)$, so $z^* \preceq z$. Because quasi-lexicographical order is compatible with left and right concatenation (if $|z^*| < |z|$ then $|uz^*v| < |uzv|$; if $|z^*| = |z|$ and $z^* \prec z$ then $uz^*v \prec uzv$), we obtain $uz^*v \preceq uzv = w$. Moreover, $uz^*v \in x^{-1} L y^{-1} \Delta (x')^{-1} L (y')^{-1}$ because $z^* \in x_1^{-1} L y_1^{-1} \Delta (x'_1)^{-1} L (y'_1)^{-1}$. By minimality of $w$, $w \preceq uz^*v$, forcing $uz^*v = uzv$ and thus $z = z^* \in \underline{\mathsf{F}}(L)$. $\square$

### Lemma 2 (Finite Representation of Two-Sided Quotients)
Define the co-accessible subset family
$$\mathcal{R} := \bigl\{\mathrm{pre}(F, y) : y \in \Sigma^*\bigr\} \subseteq 2^Q, \qquad \text{where } \mathrm{pre}(F, y) := \{q \in Q : \delta(q, y) \in F\}.$$
Then:
1. $\mathcal{R}$ is precisely the set of subsets of $Q$ reachable from $F$ under the deterministic step maps $\mathrm{pre}_a(S) := \{q \in Q : \delta(q, a) \in S\}$ ($a \in \Sigma$), so $\mathcal{R}$ is finite ($1 \le |\mathcal{R}| \le 2^n$) and computable by breadth-first search from $F$. *(Equivalently, $\mathcal{R}$ corresponds bijectively to the right quotients / atoms of $L$.)*
2. For every $q \in Q$ and $S \in \mathcal{R}$, define $L_{q,S} := \{w \in \Sigma^* : \delta(q, w) \in S\}$. Then the set of two-sided quotients of $L$ is **exactly**
   $$\{x^{-1} L y^{-1} : x, y \in \Sigma^*\} = \{L_{q,S} : q \in Q,\; S \in \mathcal{R}\}.$$

**Proof.**
1. Clearly $\mathrm{pre}(F, \varepsilon) = F$, and for all $a \in \Sigma$ and $y \in \Sigma^*$,
   $$\mathrm{pre}(F, ay) = \{q \in Q : \delta(q, ay) \in F\} = \{q \in Q : \delta(\delta(q, a), y) \in F\} = \mathrm{pre}_a(\mathrm{pre}(F, y)).$$
   By induction on $|y|$, $\mathcal{R}$ equals the closure of $\{F\}$ under $\{\mathrm{pre}_a : a \in \Sigma\}$, which BFS from $F$ enumerates exactly. (Note: since $\mathcal{A}$ is minimal, distinct $y_1, y_2$ give $\mathrm{pre}(F, y_1) = \mathrm{pre}(F, y_2) \iff L y_1^{-1} = L y_2^{-1}$, so $|\mathcal{R}| = \mathrm{sc}(L^R) \le 2^n$.)
2. For any $x, y \in \Sigma^*$, put $q := \delta(q_0, x) \in Q$ and $S := \mathrm{pre}(F, y) \in \mathcal{R}$. For every $w \in \Sigma^*$,
   $$w \in x^{-1} L y^{-1} \iff \delta(q_0, xwy) \in F \iff \delta(\delta(q, w), y) \in F \iff \delta(q, w) \in S \iff w \in L_{q,S}.$$
   Conversely, given any $(q, S) \in Q \times \mathcal{R}$, reachability in $\mathcal{A}$ gives $x \in \Sigma^*$ with $\delta(q_0, x) = q$, and definition of $\mathcal{R}$ gives $y \in \Sigma^*$ with $\mathrm{pre}(F, y) = S$; hence $L_{q,S} = x^{-1} L y^{-1}$. $\square$

*(Remark: Distinct pairs $(q_1, S_1) \ne (q_2, S_2)$ in $Q \times \mathcal{R}$ may yield the same language $L_{q_1,S_1} = L_{q_2,S_2}$ — e.g., when $S_1 = S_2 = \emptyset$ or $S_1 = S_2 = Q$ — so the number $M$ of distinct two-sided quotients satisfies $1 \le M \le n |\mathcal{R}| \le n 2^n$.)*

### Lemma 3 (Partition-Refinement Characterization)
For each $w \in \Sigma^*$, define the equivalence relation $\equiv_{\prec w}$ (resp. $\equiv_{\preceq w}$) on $Q \times \mathcal{R}$ by
$$(q_1, S_1) \equiv_{\prec w} (q_2, S_2) \iff \forall u \prec w,\; \bigl(\delta(q_1, u) \in S_1 \iff \delta(q_2, u) \in S_2\bigr),$$
and similarly with $u \preceq w$, denoting the induced partitions of $Q \times \mathcal{R}$ by $\Pi_{\prec w}$ and $\Pi_{\preceq w}$. Then for every $w \in \Sigma^*$:
$$w \in \underline{\mathsf{F}}(L) \iff \Pi_{\preceq w} \ne \Pi_{\prec w}.$$

**Proof.** Note that $\Pi_{\preceq w}$ refines $\Pi_{\prec w}$ by splitting each block $B \in \Pi_{\prec w}$ into $B^+_w := \{(q, S) \in B : \delta(q, w) \in S\}$ and $B^-_w := B \setminus B^+_w$. Hence $\Pi_{\preceq w} \ne \Pi_{\prec w}$ iff there exist $(q_1, S_1), (q_2, S_2) \in Q \times \mathcal{R}$ that belong to the same block of $\Pi_{\prec w}$ (i.e., $u \notin L_{q_1,S_1} \Delta L_{q_2,S_2}$ for all $u \prec w$) and are separated by $w$ (i.e., $w \in L_{q_1,S_1} \Delta L_{q_2,S_2}$). By Lemma 2, this holds iff there exist $(x, y), (x', y') \in \Sigma^* \times \Sigma^*$ with $w = \min_{\preceq}(x^{-1} L y^{-1} \Delta (x')^{-1} L (y')^{-1})$, i.e., iff $w \in \underline{\mathsf{F}}(L)$. $\square$

---

## 3. Main Theorem: Exact Algorithm for $\underline{\mathsf{F}}(L)$

### Algorithm `ComputeFmin`($\mathcal{A}, \prec$)
Input: minimal complete DFA $\mathcal{A} = (Q, \Sigma, \delta, q_0, F)$ with $|Q| = n \ge 1$ and strict linear order $\prec$ on $\Sigma$ (list $\Sigma = (a_1, \dots, a_k)$ with $a_1 \prec \dots \prec a_k$).

1. **Compute $\mathcal{R}$:** Run BFS on $2^Q$ starting from $F$ using the maps $\mathrm{pre}_{a_i}(S) = \{q \in Q : \delta(q, a_i) \in S\}$ ($i = 1, \dots, k$) to obtain the complete set $\mathcal{R}$.
2. **Initialize partition:** Set $\Pi := \{Q \times \mathcal{R}\}$, `out := {}`, and let `queue` be an empty FIFO queue.
3. **Test $w = \varepsilon$:** Define $\mathrm{img}_\varepsilon(q) := q$ for all $q \in Q$. Split every block $B \in \Pi$ into $B^+ = \{(q, S) \in B : q \in S\}$ and $B^- = B \setminus B^+$ (retaining non-empty pieces). If at least one block strictly splits, update $\Pi$ to the refined partition, add $\varepsilon$ to `out`, and enqueue $(\varepsilon, \mathrm{img}_\varepsilon)$.
4. **Infix-pruned quasi-lex BFS:** While `queue` is non-empty:
   - Dequeue $(w, \mathrm{img}_w)$.
   - For $i = 1, \dots, k$ (in strictly increasing order $a_1 \prec \dots \prec a_k$):
     - Form $w' := w a_i$ and compute $\mathrm{img}_{w'}(q) := \delta(\mathrm{img}_w(q), a_i)$ for all $q \in Q$.
     - Try splitting every block $B \in \Pi$ into $B^+ = \{(q, S) \in B : \mathrm{img}_{w'}(q) \in S\}$ and $B^- = B \setminus B^+$ (keeping non-empty pieces).
     - If at least one block strictly splits: replace $\Pi$ by the refined partition, add $w'$ to `out`, and enqueue $(w', \mathrm{img}_{w'})$.
5. Return `out`.

### Theorem 1 (Correctness, Termination, and Complexity)
For every regular language $L \subseteq \Sigma^*$ given by its minimal complete DFA $\mathcal{A}$ ($|Q| = n$, $|\Sigma| = k$), Algorithm `ComputeFmin` terminates and outputs **exactly** $\underline{\mathsf{F}}(L)$, in worst-case time
$$O\bigl(n |\mathcal{R}| \cdot (1 + |\underline{\mathsf{F}}(L)| \cdot k)\bigr) \subseteq O\bigl(n^2 k \cdot 4^n\bigr)$$
(and when $L \in \{\emptyset, \Sigma^*\}$, returns $\emptyset$ in $O(k)$ time).

**Proof.**
First, **termination and complexity:** Every word enqueued strictly increases the number of blocks $|\Pi|$. Initially $|\Pi| = 1$, and elements $(q_1, S_1), (q_2, S_2)$ with $L_{q_1,S_1} = L_{q_2,S_2}$ can never be separated by any word, so $|\Pi| \le M \le n |\mathcal{R}|$ throughout. Thus at most $M - 1$ words are ever enqueued (in fact, once correctness shows `out` $= \underline{\mathsf{F}}(L)$, **exact** count $|\underline{\mathsf{F}}(L)|$ words are enqueued!). Hence the inner loop tests at most $1 + |\underline{\mathsf{F}}(L)| \cdot k$ words. Each step of (1) visits at most $|\mathcal{R}|$ subsets and computes $\mathrm{pre}_{a_i}(S)$ in $O(nk)$ time per subset, taking $O(nk |\mathcal{R}|)$ total (representing subsets as bitmasks/arrays of length $n$). In (3)–(4), computing $\mathrm{img}_{w'}$ takes $O(n)$ time and scanning all blocks of $\Pi$ (whose sizes sum to $|Q \times \mathcal{R}| = n |\mathcal{R}|$) takes $O(n |\mathcal{R}|)$ time (testing membership in $S$ in $O(1)$ using precomputed bit/boolean tables). Total runtime is therefore $O\bigl(n |\mathcal{R}| \cdot (1 + |\underline{\mathsf{F}}(L)| \cdot k)\bigr)$. Since $|\underline{\mathsf{F}}(L)| \le M - 1 < n |\mathcal{R}|$ and $|\mathcal{R}| \le 2^n$, this is at most $O(n^2 k \cdot 4^n)$. (Notice also the algorithm works identically for any finite non-minimal complete DFA after removing unreachable states!)

Second, **queue order:** We verify that words are enqueued in strictly increasing quasi-lex order $\prec$. Clearly $\varepsilon$ is enqueued first (if at all). Suppose words have been enqueued in strictly increasing $\prec$-order so far, and we dequeue $(w, \mathrm{img}_w)$ and test $w a_1, \dots, w a_k$ in order. Let $u$ be the last word previously enqueued. Either $|u| = |w|$ (so $u$ came from a word strictly before $w$ in the queue, or is $w$ itself; in either case $|w a_i| = |w| + 1 > |u|$, so $u \prec w a_i$), or $|u| = |w| + 1$ (so $u = v a_j$ with either $v \prec w$ and $|v| = |w|$, giving $u \prec w a_i$, or $v = w$ and $j < i$, giving $u \prec w a_i$). Hence every newly enqueued word is strictly $\prec$-greater than all previously enqueued words.

Third, **exactness (`out` $= \underline{\mathsf{F}}(L)$):** For any $w \in \Sigma^*$ tested by the algorithm, notice by induction on $|w|$ that $\mathrm{img}_w(q) = \delta(q, w)$ for all $q \in Q$. We prove by well-founded induction on $(u, \preceq)$ that for every $u \in \Sigma^*$:
- (a) if $u \in \underline{\mathsf{F}}(L)$, then $u$ is tested, splits $\Pi$, is added to `out`, and is enqueued;
- (b) if $u \notin \underline{\mathsf{F}}(L)$, then $u$ is not added to `out` and (if tested) leaves $\Pi$ unchanged;
- (c) after processing all words $\preceq u$, the partition $\Pi$ equals $\Pi_{\preceq u}$.

*Base ($u = \varepsilon$):* Step 3 tests $\varepsilon$ against $\Pi = \{Q \times \mathcal{R}\} = \Pi_{\prec \varepsilon}$, producing $\Pi_{\preceq \varepsilon}$. By Lemma 3, $\varepsilon$ splits $\Pi$ iff $\varepsilon \in \underline{\mathsf{F}}(L)$, establishing (a)–(c).

*Inductive step ($u = w a_i$, $|u| \ge 1$):* By the queue-order invariant, every word $v \prec u$ that was ever enqueued has already been processed (if $v = w a_j$ with $j < i$, it was tested immediately before $u$ in the same loop; if $|v| < |u|$, its parent has length $|v|-1 < |w|$ and was dequeued before $w$; if $|v| = |u|$ and $v = w' a_j$ with $w' \prec w$, then $w'$ was dequeued before $w$). Hence, immediately before $u$ would be tested, the set of words already added to `out` is precisely $\{v \in \underline{\mathsf{F}}(L) : v \prec u\}$, and by IH(c) applied to the immediate $\prec$-predecessor $u^-$ of $u$, the current partition is $\Pi = \Pi_{\preceq u^-} = \Pi_{\prec u}$.
- If $u \in \underline{\mathsf{F}}(L)$, then by Lemma 1 (infix closure), $w \in \underline{\mathsf{F}}(L)$. Since $w \prec u$, IH(a) guarantees that $w$ was enqueued, so $w$ is dequeued and Step 4 **does** test $u = w a_i$ against $\Pi = \Pi_{\prec u}$. By Lemma 3, $u$ strictly splits $\Pi$, producing $\Pi_{\preceq u}$, and is added to `out` and enqueued.
- If $u \notin \underline{\mathsf{F}}(L)$, then either $u$ is never tested (leaving $\Pi = \Pi_{\prec u}$), or $u$ is tested against $\Pi = \Pi_{\prec u}$ and by Lemma 3 produces $\Pi_{\preceq u} = \Pi_{\prec u}$ (no split, not added to `out`). In both cases $\Pi_{\preceq u} = \Pi_{\prec u}$, so after $u$ the partition equals $\Pi_{\preceq u}$.

This completes the induction. Since the algorithm terminates after testing all extensions of enqueued words, no word $u \in \underline{\mathsf{F}}(L)$ can remain untested, so `out` $= \underline{\mathsf{F}}(L)$ exactly. $\square$

*(Alternative single-DFA viewpoint & product-BFS equivalence: Define the deterministic transition system $\mathcal{B} = (Q \times \mathcal{R}, \Sigma, \delta_{\mathcal{B}}, \mathcal{F}_{\mathcal{B}})$ with $\delta_{\mathcal{B}}((q, S), a) := (\delta(q, a), S)$ and $\mathcal{F}_{\mathcal{B}} := \{(q, S) : q \in S\}$. Then $L_{\mathcal{B}}((q, S)) = L_{q,S}$, so $\underline{\mathsf{F}}(L)$ is precisely the set of quasi-lex-minimal words separating inequivalent states of $\mathcal{B}$; equivalently, for each ordered pair $(q_1, q_2) \in Q \times Q$, the first word $w$ in a $\prec$-ordered BFS on the product graph $Q \times Q$ from $(q_1, q_2)$ reaching a pair $(p_1, p_2)$ with $\mathbf{1}_{p_1 \in S_1} \ne \mathbf{1}_{p_2 \in S_2}$ equals $\underline{\mathsf{F}}_{(q_1, S_1), (q_2, S_2)}(L)$, yielding a second independent algorithm in $O(n^4 (|\Sigma| + |\mathcal{R}|^2))$ time.)*

---

## 4. Exact Structural Bounds and Comparison with $\underline{\mathsf{D}}(L)$ and $\underline{\mathsf{E}}(L)$

### Theorem 2 (Cardinality, Word Length, and Separation from $n - 1$)
Let $L \subseteq \Sigma^*$ be recognized by a minimal complete DFA $\mathcal{A}$ with $n \ge 2$ states, and let $M := |\{L_{q,S} : q \in Q, S \in \mathcal{R}\}|$ be the number of distinct two-sided quotients of $L$. Then:
1. $|\underline{\mathsf{F}}(L)| \le M - 1 \le n |\mathcal{R}| - 1 \le n 2^n - 1$.
2. Every word $w \in \underline{\mathsf{F}}(L)$ satisfies $|w| \le n^2 - 1$.
3. Unlike $|\underline{\mathsf{D}}(L)| \le n - 1$, $|\underline{\mathsf{F}}(L)|$ is **not** bounded by $n - 1$: e.g., for the 4-state binary minimal DFA $\mathcal{A}_4$ with transitions $\delta(0) = (1, 0), \delta(1) = (2, 0), \delta(2) = (3, 1), \delta(3) = (0, 2)$ and $F = \{3\}$ (over $a \prec b$), we have $|\mathcal{R}| = 14$, $M = 50$, and $|\underline{\mathsf{F}}(L(\mathcal{A}_4))| = 13 > 3 = n - 1$.

**Proof.**
1. By Theorem 1, every word in $\underline{\mathsf{F}}(L)$ strictly increases the number of blocks of $\Pi$, starting from $1$ and bounded above by $M$; hence $|\underline{\mathsf{F}}(L)| \le M - 1$.
2. If $w = \min_{\preceq}(L_{q_1,S_1} \Delta L_{q_2,S_2})$, the sequence of pairs $(\delta(q_1, u), \delta(q_2, u)) \in Q \times Q$ as $u$ ranges over all prefixes of $w$ must contain no repeated pair (otherwise excising the cycle yields a strictly shorter word $w'$ with $|w'| < |w|$, hence $w' \prec w$, reaching the same final pair $(\delta(q_1, w), \delta(q_2, w))$ and thus belonging to $L_{q_1,S_1} \Delta L_{q_2,S_2}$). Since $|Q \times Q| = n^2$, $w$ has at most $n^2$ prefixes, so $|w| \le n^2 - 1$.
3. Direct exact computation (verified in [`verify.py`](verify.py)) gives $\underline{\mathsf{F}}(L(\mathcal{A}_4)) = \{\varepsilon, a, b, aa, ab, ba, bb, aaa, aab, aba, abb, baa, bba\}$ of size $13$. (Similarly, on Brzozowski's universal witness $U_n$, $|\underline{\mathsf{F}}(U_n)| = 3, 6, 11, 18, 27$ for $n = 2, \dots, 6$.) $\square$

*(Remark on $\underline{\mathsf{E}}(L)$ in [1] L1554: On Brzozowski's $2$-state witness $U_2$ with $\delta(0)=(1,1,0)$, $\delta(1)=(0,0,0)$, $F=\{1\}$, all $4$ subsets $\emptyset, \{0\}, \{1\}, \{0,1\}$ belong to $\mathcal{R}$, with $x_{\mathcal{A}}(0) = \varepsilon$ and $x_{\mathcal{A}}(1) = a$; comparing $\{0\}$ vs $\emptyset$ gives $\varepsilon$ and $\{1\}$ vs $\emptyset$ gives $a$, so $|\underline{\mathsf{E}}(U_2)| = 2 = n > n - 1$, showing the sharp upper bound is $n$ rather than $n - 1$ whenever $\emptyset$ is an atom.)*

---

## 5. Verification Summary

The exact zero-float script [`verify.py`](verify.py) (zero floating-point, complex, division, exponentiation, modulo, or eval/exec AST nodes) verifies:
- **`suite_0_ast_audit`**: clean AST check (`AST_BAD: []`).
- **`suite_1_algorithm_vs_bruteforce_and_product`**: checks exact equality `ComputeFmin == ProductBFS == BruteForceWordScan` (checking all words up to length $n^2 - 1$ on small DFAs, and `ComputeFmin == ProductBFS` on 250 random minimal DFAs for $n = 2..5$, $|\Sigma| = 2, 3$, plus trivial $n = 1$ cases $\emptyset$ and $\Sigma^*$, and verifies exact infix closure, $|\underline{\mathsf{F}}(L)| \le M - 1$, and $|w| \le n^2 - 1$).
- **`suite_2_curated_witnesses_and_bounds`**: verifies $\mathcal{A}_4$ ($n = 4, |\mathcal{R}| = 14, M = 50, |\underline{\mathsf{F}}| = 13$), Brzozowski witnesses $U_2..U_6$ ($|\underline{\mathsf{F}}| = 3, 6, 11, 18, 27$), `cyc_swap_4` ($|\underline{\mathsf{F}}| = 9$, max length $4$), and the $\underline{\mathsf{E}}(U_2) = \{\varepsilon, a\}$ remark ($|\underline{\mathsf{E}}| = 2 = n$).
- **`suite_3_alternative_alphabet_order`**: verifies that changing the alphabet order $\prec$ on $\Sigma$ updates $\underline{\mathsf{F}}(L)$ accurately and preserves exact `ComputeFmin == ProductBFS` equality and infix closure.

## References

1. C. Câmpeanu, N. Moreira, and R. Reis, *Distinguishability Operations and Closures on Regular Languages*, `arXiv:1407.0160v3`, Dec. 10, 2014.
2. C. Câmpeanu, N. Moreira, and R. Reis, *Distinguishability Operations and Closures*, *Fundamenta Informaticae* **148**(3–4):243–266, 2016, `doi:10.3233/FI-2016-1434`.
