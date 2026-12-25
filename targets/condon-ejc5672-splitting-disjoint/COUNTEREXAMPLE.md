# Disproof of the $n$-Set Disjoint-Minimizer Conjecture for Splitters

We disprove the final **Conjecture** of Section 3 (*$n$-splitting families and splittability*, p. 18) of Daniel Condon, Samuel Coskey, Luke Serafin, and Cody Stockdale, *"On generalizations of separating and splitting families"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23**(3) (2016), `#P3.36`, pp. 1–19 (`doi:10.37236/5672`; see [TARGET.md](TARGET.md)), which states:

> "Conjecture. If $B_1, \dots, B_n$ is a collection of subsets of $[k]$, then the number of splitters of $B_1, \dots, B_n$ is minimized when the collection is pairwise disjoint."

Recall (Section 1, p. 2) that a subset $A \subseteq [k] = \{1, \dots, k\}$ is a **splitter** of $B \subseteq [k]$ if $|A \cap B| \in \{\lfloor |B|/2 \rfloor, \lceil |B|/2 \rceil\}$, and $A$ is a splitter of a collection $\mathcal{B} = (B_1, \dots, B_n)$ if $A$ simultaneously splits every $B_i$. Denote by $\operatorname{split}_k(\mathcal{B})$ the number of splitters of $\mathcal{B}$ in $2^{[k]}$.

Because the conjecture is stated as the $n$-set analogue of Theorem 25 (p. 15, *"If $s + t \le k$, then the number of splitters of a pair of sets $S, T$ with sizes $s, t$ respectively is a nondecreasing function of $b = |S \cap T|$"*), we exhibit counterexamples that violate the inequality **even when all of the following extra constraints are enforced simultaneously**:
1. $\mathcal{B}$ is **splittable** ($\operatorname{split}_k(\mathcal{B}) > 0$);
2. the cardinalities $s_i = |B_i|$ are held fixed and satisfy $\sum_{i=1}^n s_i \le k$ (so a pairwise-disjoint collection $\mathcal{D}$ of the same cardinalities fits inside $[k]$);
3. all subsets have the **same size** $s_1 = \dots = s_n = s$ (for every odd $s \ge 3$ and every even $s \ge 4$); and
4. $n$ is **any integer $n \ge 3$**.

Note that the number of splitters of a single set of size $s$ inside $[s]$ is
$$\operatorname{sp}(s) = \begin{cases} \binom{s}{s/2} & \text{if } s \text{ is even,} \\[4pt] \binom{s}{(s-1)/2} + \binom{s}{(s+1)/2} = 2\binom{s}{(s-1)/2} & \text{if } s \text{ is odd.} \end{cases}$$
Thus for any pairwise-disjoint collection $\mathcal{D} = (D_1, \dots, D_n)$ of sizes $(s_1, \dots, s_n)$ in $[k]$ (with $\sum_{i=1}^n s_i \le k$),
$$\operatorname{split}_k(\mathcal{D}) = 2^{k - \sum_{i=1}^n s_i} \prod_{i=1}^n \operatorname{sp}(s_i).$$

All finite counts, minimality checks, and identities are verified by exact pure-integer computation in [verify.py](verify.py).

---

## 1. Minimal Splittable Counterexample (`CE1`: $n = 3$, $k = 7$, sizes $(3, 2, 2)$)

For any integer $k \ge 7$, define subsets of $[k]$ of sizes $(3, 2, 2)$:
$$B_1 = \{1, 2, 4\}, \quad B_2 = \{2, 3\}, \quad B_3 = \{1, 3\},$$
and let $\mathcal{D} = (D_1, D_2, D_3)$ be pairwise disjoint subsets of $[k]$ of sizes $(3, 2, 2)$, e.g. $D_1 = \{1, 2, 3\}$, $D_2 = \{4, 5\}$, $D_3 = \{6, 7\}$.

*Proof that $0 < \operatorname{split}_k(\mathcal{B}) < \operatorname{split}_k(\mathcal{D})$.*
Let $A \subseteq [k]$. To split $B_2 = \{2, 3\}$ and $B_3 = \{1, 3\}$, we need $|A \cap \{2, 3\}| = 1$ and $|A \cap \{1, 3\}| = 1$. Hence membership in $A$ must satisfy:
- if $3 \in A$, then $1, 2 \notin A$, so $|A \cap \{1, 2\}| = 0$, and splitting $B_1 = \{1, 2, 4\}$ ($|A \cap B_1| \in \{1, 2\}$) uniquely forces $4 \in A$;
- if $3 \notin A$, then $1, 2 \in A$, so $|A \cap \{1, 2\}| = 2$, and splitting $B_1 = \{1, 2, 4\}$ uniquely forces $4 \notin A$.

Thus on $\{1, 2, 3, 4\}$ there are exactly $2$ valid intersections ($A \cap \{1, 2, 3, 4\} \in \{\{3, 4\}, \{1, 2\}\}$), while the remaining $k - 4$ elements of $[k] \setminus \{1, 2, 3, 4\}$ are unrestricted. Therefore
$$\operatorname{split}_k(\mathcal{B}) = 2 \cdot 2^{k - 4} = 2^{k - 3} > 0.$$
In particular, $\mathcal{B}$ is splittable. For pairwise disjoint $\mathcal{D}$ of sizes $(3, 2, 2)$, since $\operatorname{sp}(3) = 6$ and $\operatorname{sp}(2) = 2$,
$$\operatorname{split}_k(\mathcal{D}) = 2^{k - 7} \cdot 6 \cdot 2 \cdot 2 = 24 \cdot 2^{k - 7} = 3 \cdot 2^{k - 4}.$$
Hence for every $k \ge 7$,
$$0 < \operatorname{split}_k(\mathcal{B}) = 2 \cdot 2^{k - 4} < 3 \cdot 2^{k - 4} = \operatorname{split}_k(\mathcal{D}).$$
At $k = 7$, this gives **$16 < 24$**. $\square$

*(Minimality among all splittable collections with $\sum_{i=1}^n |B_i| \le k$.)* We prove the following general bound: **if $\mathcal{B} = (B_1, \dots, B_n)$ is any splittable collection of subsets of $[k]$ with $|B_i| \le 2$ for all $i$ and $\sum_{i=1}^n |B_i| \le k$, then $\operatorname{split}_k(\mathcal{B}) \ge \operatorname{split}_k(\mathcal{D})$.** Indeed, every set of size $0$ or $1$ is split by every $A \subseteq [k]$ and contributes factor $1$ to $\operatorname{split}_k(\mathcal{D})$ (since $\operatorname{sp}(0) = 1 = 2^0$ and $\operatorname{sp}(1) = 2 = 2^1$), so deleting all sets of size $\le 1$ leaves both $\operatorname{split}_k(\mathcal{B})$ and $\operatorname{split}_k(\mathcal{D})$ unchanged and yields $m \le n$ subsets of size $2$ with $2m \le k$. View these $m$ pairs as edges of a loopless multigraph $G$ on vertex set $[k]$; then $A \subseteq [k]$ splits every pair iff $\mathbf{1}_A : [k] \to \{0, 1\}$ is a proper $2$-coloring of $G$. Since $\mathcal{B}$ is splittable, $G$ is bipartite, so each of its $c(G)$ connected components admits exactly $2$ proper $2$-colorings, giving $\operatorname{split}_k(\mathcal{B}) = 2^{c(G)}$. Starting from $k$ isolated vertices, each of the $m$ edges merges at most two components, so $c(G) \ge k - m$; meanwhile, $m$ pairwise disjoint edges yield $k - m$ components and $\operatorname{split}_k(\mathcal{D}) = 2^{k-m}$. Hence $\operatorname{split}_k(\mathcal{B}) = 2^{c(G)} \ge 2^{k-m} = \operatorname{split}_k(\mathcal{D})$.

Combining this bound with Theorem 25 ($n \le 2$ with $s_1 + s_2 \le k$) shows that `CE1` minimizes $n = 3$, $\max_i |B_i| = 3$, $\sum_i |B_i| = 7$, and $k = 7$ over all splittable collections with $\sum_{i=1}^n |B_i| \le k$.

---

## 2. Minimal Uniform Splittable Counterexample (`CE2`: $n = 3$, $k = 9$, sizes $(3, 3, 3)$)

For any integer $k \ge 9$, define three $3$-element subsets of $[k]$:
$$B_1 = \{1, 2, 4\}, \quad B_2 = \{2, 3, 5\}, \quad B_3 = \{1, 3, 6\}.$$
Count $A \cap \{1, 2, 3, 4, 5, 6\}$ splitting all three sets (meaning $|A \cap B_i| \in \{1, 2\}$):
- If $|A \cap \{1, 2, 3\}| = 0$ ($1$ choice): we must include $4, 5, 6$ ($1$ choice), giving $1$.
- If $|A \cap \{1, 2, 3\}| = 3$ ($1$ choice): we must exclude $4, 5, 6$ ($1$ choice), giving $1$.
- If $|A \cap \{1, 2, 3\}| = 1$ ($3$ choices): the unique set among $B_1, B_2, B_3$ disjoint from $A \cap \{1, 2, 3\}$ forces its private element into $A$ ($1$ choice), while the other two private elements are free ($2^2 = 4$ choices), giving $3 \cdot 4 = 12$.
- If $|A \cap \{1, 2, 3\}| = 2$ ($3$ choices): symmetrically, the unique set meeting $A \cap \{1, 2, 3\}$ in $2$ elements excludes its private element ($1$ choice) and the other two are free ($4$ choices), giving $3 \cdot 4 = 12$.

Thus there are $1 + 1 + 12 + 12 = 26$ valid intersections on $\{1, \dots, 6\}$, and $k - 6$ unrestricted elements in $[k] \setminus \{1, \dots, 6\}$, yielding
$$\operatorname{split}_k(\mathcal{B}) = 26 \cdot 2^{k - 6} > 0,$$
whereas three pairwise disjoint $3$-element sets $\mathcal{D}$ in $[k]$ have
$$\operatorname{split}_k(\mathcal{D}) = 2^{k - 9} \cdot \operatorname{sp}(3)^3 = 2^{k - 9} \cdot 216 = 27 \cdot 2^{k - 6}.$$
Hence $0 < \operatorname{split}_k(\mathcal{B}) < \operatorname{split}_k(\mathcal{D})$ for all $k \ge 9$; at $k = 9$, this gives **$208 < 216$**.

*(Uniform minimality: Theorem 25 rules out $n \le 2$, and the bipartite-multigraph bound in Section 1 rules out every uniform size $s \le 2$ for **all** $n \ge 1$ — including e.g. $s = 2, n = 4, k = 8$. Hence `CE2` minimizes $n = 3$, $s = 3$, $\sum |B_i| = 9$, and $k = 9$ among all uniform splittable collections with $ns \le k$. Moreover, exhaustive Venn search in [verify.py](verify.py) confirms `CE2` is the unique $(3, 3, 3)$ Venn configuration beating pairwise disjoint.)*

---

## 3. Infinite Uniform Families (Exact Catalan Deficit)

Both odd and even uniform sizes yield infinite splittable counterexample families with a triangle of single-element pairwise intersections. For $p \ge 0$, take six pairwise disjoint sets $P_1, P_2, P_3, \{e_{12}\}, \{e_{13}\}, \{e_{23}\}$ with $|P_1| = |P_2| = |P_3| = p$ (union of size $3p + 3$) inside $[k]$ for any $k \ge 3(p + 2)$, and define
$$B_1 = P_1 \cup \{e_{12}, e_{13}\}, \qquad B_2 = P_2 \cup \{e_{12}, e_{23}\}, \qquad B_3 = P_3 \cup \{e_{13}, e_{23}\}.$$
Each $B_i$ has size $s = p + 2$, and $\sum_{i=1}^3 |B_i| = 3p + 6 \le k$. Let $\mathcal{D}$ be three pairwise disjoint subsets of $[k]$ of size $s$.

### Odd Uniform Family ($s = 2t + 1$, $t \ge 1$, $p = 2t - 1$, $k \ge 6t + 3$)

For $i \in \{1, 2, 3\}$, let $y_i = |A \cap (B_i \setminus P_i)| \in \{0, 1, 2\}$ be the number of triangle elements of $B_i$ chosen by $A$. The number of subsets of $P_i$ making $|A \cap B_i| \in \{t, t + 1\}$ is:
- for $y_i = 1$: $\binom{2t-1}{t-1} + \binom{2t-1}{t} = \binom{2t}{t} =: \alpha$;
- for $y_i = 0$: $\binom{2t-1}{t} + \binom{2t-1}{t+1} = \binom{2t}{t+1} =: \beta$;
- for $y_i = 2$: $\binom{2t-1}{t-2} + \binom{2t-1}{t-1} = \binom{2t}{t-1} = \beta$ (with $\binom{n}{r} = 0$ for $r < 0$ or $r > n$).

Summing over all $8$ subsets $T = A \cap \{e_{12}, e_{13}, e_{23}\}$: $|T| = 0$ gives $(y_1, y_2, y_3) = (0, 0, 0)$ ($\beta^3$); $|T| = 3$ gives $(2, 2, 2)$ ($\beta^3$); each of the $3$ choices with $|T| = 1$ gives a permutation of $(1, 1, 0)$ ($3\alpha^2\beta$); and each of the $3$ choices with $|T| = 2$ gives a permutation of $(2, 1, 1)$ ($3\alpha^2\beta$). Multiplying by $2^{k - 6t}$ for the elements outside $B_1 \cup B_2 \cup B_3$ gives
$$\operatorname{split}_k(\mathcal{B}) = 2^{k - 6t}(2\beta^3 + 6\alpha^2\beta) > 0$$
(since $\beta = \binom{2t}{t+1} \ge 1$ for all $t \ge 1$). Meanwhile, $\operatorname{sp}(2t + 1) = 2\binom{2t+1}{t} = 2\bigl(\binom{2t}{t-1} + \binom{2t}{t}\bigr) = 2(\alpha + \beta)$, so
$$\operatorname{split}_k(\mathcal{D}) = 2^{k - 6t - 3} \cdot \bigl(2(\alpha + \beta)\bigr)^3 = 2^{k - 6t}(\alpha + \beta)^3.$$
Therefore,
$$\operatorname{split}_k(\mathcal{B}) - \operatorname{split}_k(\mathcal{D}) = 2^{k - 6t}\bigl(2\beta^3 + 6\alpha^2\beta - (\alpha^3 + 3\alpha^2\beta + 3\alpha\beta^2 + \beta^3)\bigr) = -2^{k - 6t}(\alpha - \beta)^3 = -2^{k - 6t} C_t^3 < 0,$$
where $C_t = \binom{2t}{t} - \binom{2t}{t+1} = \frac{1}{t+1}\binom{2t}{t} \ge 1$ is the $t$-th Catalan number. For $t = 1$ ($s = 3$, $k = 9$), this recovers `CE2`: $208 - 216 = -8 C_1^3 = -8$.

### Even Uniform Family ($s = 2t$, $t \ge 2$, $p = 2t - 2$, $k \ge 6t$)

For $y_i \in \{0, 1, 2\}$, the number of subsets of $P_i$ making $|A \cap B_i| = t$ is:
- for $y_i = 1$: $\binom{2t-2}{t-1} =: \alpha'$;
- for $y_i = 0$: $\binom{2t-2}{t} =: \beta'$;
- for $y_i = 2$: $\binom{2t-2}{t-2} = \beta'$.

Summing over all $8$ subsets of $\{e_{12}, e_{13}, e_{23}\}$ and multiplying by $2^{k - (6t - 3)}$ gives
$$\operatorname{split}_k(\mathcal{B}) = 2^{k - 6t + 3}(2\beta'^3 + 6\alpha'^2\beta') > 0$$
(since $t \ge 2$ implies $\beta' = \binom{2t-2}{t} \ge 1$). Meanwhile, $\operatorname{sp}(2t) = \binom{2t}{t} = \binom{2t-2}{t-2} + 2\binom{2t-2}{t-1} + \binom{2t-2}{t} = 2(\alpha' + \beta')$, so
$$\operatorname{split}_k(\mathcal{D}) = 2^{k - 6t} \cdot \bigl(2(\alpha' + \beta')\bigr)^3 = 2^{k - 6t + 3}(\alpha' + \beta')^3.$$
Therefore,
$$\operatorname{split}_k(\mathcal{B}) - \operatorname{split}_k(\mathcal{D}) = -2^{k - 6t + 3}(\alpha' - \beta')^3 = -2^{k - 6t + 3} C_{t-1}^3 < 0.$$
For $t = 2$ ($s = 4$, $k = 12$), this gives $208 - 216 = -8 C_1^3 = -8$.

---

## 4. Unsplittable Witness and Extension to All $n \ge 3$

**Unsplittable witness (`CE0`, $n = 3$, $k \ge 6$, sizes $(2, 2, 2)$):** Taking $p = 0$ gives $B_1 = \{1, 2\}, B_2 = \{2, 3\}, B_3 = \{1, 3\} \subseteq [k]$, which is the canonical unsplittable triple already given by Condon et al. on p. 13 (before Lemma 22). Any splitter $A$ would satisfy $|A \cap B_1| = |A \cap B_2| = |A \cap B_3| = 1$, forcing $2|A \cap \{1, 2, 3\}| = 3$, impossible. Thus $\operatorname{split}_k(\mathcal{B}) = 0 < 2^{k - 3} = \operatorname{split}_k(\mathcal{D})$ (at $k = 6$, **$0 < 8$**). Under the paper's intended splittable context (Definitions 16–17, p. 11), `CE0` is excluded, which is why the splittable witnesses `CE1`, `CE2`, and the infinite uniform families are essential.

**Extension to every $n \ge 3$:** Given any counterexample $(\mathcal{B}, \mathcal{D})$ of $3$ sets on $[k_0]$ (with $\sum_{i=1}^3 |B_i| \le k_0$) and any integer $n \ge 3$ and $r \ge 1$ (e.g., $r = 2$, or $r = s$ to preserve uniformity), append $n - 3$ pairwise disjoint $r$-element sets disjoint from $[k_0]$ to both $\mathcal{B}$ and $\mathcal{D}$, inside $[k]$ for any $k \ge k_0 + r(n - 3)$. Because the appended sets are pairwise disjoint from each other and from the original sets, both splitter counts multiply by the exact same positive factor $2^{k - k_0 - r(n-3)} \operatorname{sp}(r)^{n-3}$, preserving both splittability (whenever $\mathcal{B}$ is splittable) and the strict inequality $\operatorname{split}_k(\mathcal{B}') < \operatorname{split}_k(\mathcal{D}')$.

---

## 5. Computational Verification

[verify.py](verify.py) runs with pure-integer exact arithmetic (no `float`, `complex`, `Decimal`, `Fraction`, `/`, `//`, or `**`) and passes a strict AST self-audit (`AST_SELF_AUDIT=PASS`):
1. `CHECK_CE0_UNSPLITTABLE=PASS` — exhaustive subset enumeration for $k = 6$ ($0 < 8$) and $k = 7$ ($0 < 16$).
2. `CHECK_CE1_MIN_SPLITTABLE=PASS` — exhaustive subset enumeration for $k = 7$ ($16 < 24$) and $k = 8$ ($32 < 48$).
3. `CHECK_CE2_UNIF3_SPLITTABLE=PASS` — exhaustive subset enumeration for $k = 9$ ($208 < 216$) and $k = 10$ ($416 < 432$).
4. `CHECK_MINIMALITY_N3_222_322_333=PASS` — exhaustive Venn-region check for all size-$(2, 2, 2)$ triples ($0$ splittable counterexamples; unique unsplittable `CE0`), all size-$(3, 2, 2)$ triples (unique counterexample `CE1`, $16 < 24$), and all size-$(3, 3, 3)$ triples (unique counterexample `CE2`, $208 < 216$).
5. `CHECK_UNIFORM_ODD_FAMILY=PASS` — exact Venn DP and Catalan identity $-8 C_t^3$ for $t = 1, \dots, 8$ ($s = 3, 5, \dots, 17$; direct exhaustive subset enumeration for $t = 1$, i.e. `CE2`, is performed in item 3).
6. `CHECK_UNIFORM_EVEN_FAMILY=PASS` — exact Venn DP and Catalan identity $-8 C_{t-1}^3$ for $t = 2, \dots, 8$ ($s = 4, 6, \dots, 16$), plus direct exhaustive enumeration over all $2^{12} = 4{,}096$ subsets for $t = 2$ ($s = 4$, $208 < 216$).
7. `CHECK_EXT_N3_TO_6=PASS` — exhaustive subset enumeration for the $n = 3, 4, 5, 6$ extensions of `CE1` ($16 < 24$, $32 < 48$, $64 < 96$, $128 < 192$).

---

## Scope and Non-Claims

- Disproves the final Conjecture of Section 3 (p. 18) of Condon–Coskey–Serafin–Stockdale (*E-JC* **23**(3), 2016, `#P3.36`) for all $n \ge 3$, even restricted to splittable families, fixed subset sizes with $\sum_{i=1}^n |B_i| \le k$, and uniform subset sizes (all odd $s \ge 3$ and all even $s \ge 4$).
- Does not contradict Theorem 25 (the $n = 2$ case with $s + t \le k$), does not refute the $O(k^{n/2+1})$ upper bound for $n$-splitting families, and leaves the two earlier conjectures on p. 15 out of scope.
- Not external peer review and not formalized in Lean 4.
