---
status: reported
owner: scout-1
updated: "2026-12-25T14:54:00Z"
title: "Counterexample to the n-set disjoint-minimizer conjecture for splitters"
source_paper: "Daniel Condon, Samuel Coskey, Luke Serafin, and Cody Stockdale, On generalizations of separating and splitting families, The Electronic Journal of Combinatorics 23(3) (2016), #P3.36, pp. 1–19"
source_problem: "Section 3 (n-splitting families and splittability), final Conjecture, p. 18"
arxiv: "1412.4683v2"
doi: "10.37236/5672"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p36"
license: "Diamond OA (author-retained copyright, E-JC)"
verdict: FALSE
---

# Target: Is the Number of Splitters of $B_1, \dots, B_n \subseteq [k]$ Minimized When Pairwise Disjoint?

## Source Problem

From Daniel Condon, Samuel Coskey, Luke Serafin, and Cody Stockdale, *"On generalizations of separating and splitting families"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **23**(3) (2016), `#P3.36`, pp. 1–19 (`doi:10.37236/5672`; submitted October 31, 2015, accepted August 10, 2016, published August 19, 2016; VoR landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i3p36`, compiled journal VoR PDF `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i3p36/pdf`, diamond open access with author-retained copyright; no paywalled journal extension exists; earlier preprint `arXiv:1412.4683v2`).

Section 1 (p. 2) defines splitters:

> "If $X$ is a finite set and $A, B \subseteq X$, we say $A$ splits $B$ (or $A$ is a splitter of $B$) if $|A \cap B| = \lfloor |B|/2 \rfloor$ or $|A \cap B| = \lceil |B|/2 \rceil$."

Section 3 (*$n$-splitting families and splittability*, p. 11, Definitions 16–17) defines a collection to be *splittable* if some single $A \subseteq [k]$ splits every member of the collection, and defines an *$n$-splitting family* as a family containing a common splitter for every splittable $n$-set collection. On p. 13 (immediately preceding Lemma 22), the authors note that the triple $\{1, 2\}, \{2, 3\}, \{3, 1\}$ is unsplittable. On p. 15, they prove Theorem 25 for two subsets:

> "Theorem 25. If $s + t \le k$, then the number of splitters of a pair of sets $S, T$ with sizes $s, t$ respectively is a nondecreasing function of $b = |S \cap T|$."

At the end of Section 3 (p. 18), the authors pose the final conjecture:

> "We close by conjecturing that the analog of theorem 25 holds for configurations of $n$ sets as well. If this conjecture holds, one can easily obtain, for each $n$, an upper bound of $O(k^{n/2+1})$ on the minimum size of an $n$-splitting family on $[k]$.
>
> Conjecture. If $B_1, \dots, B_n$ is a collection of subsets of $[k]$, then the number of splitters of $B_1, \dots, B_n$ is minimized when the collection is pairwise disjoint."

## Resolution Summary

**Answer: FALSE (DISPROVED).** [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) refutes the conjecture both literally and under the stronger simultaneous hypotheses of **splittability**, **fixed cardinalities satisfying $\sum_{i=1}^n |B_i| \le k$** (the exact $n$-set analogue of Theorem 25's $s + t \le k$), **uniform subset sizes**, and **every $n \ge 3$**:

- **Minimal splittable counterexample (`CE1`, $n = 3$, $k = 7$, sizes $(3, 2, 2)$):** $B_1 = \{1, 2, 4\}, B_2 = \{2, 3\}, B_3 = \{1, 3\}$ has **$16$** splitters ($2^{k-3}$ for all $k \ge 7$) versus **$24$** ($3 \cdot 2^{k-4}$) for pairwise disjoint sets of sizes $(3, 2, 2)$.
- **Minimal uniform splittable counterexample (`CE2`, $n = 3$, $k = 9$, sizes $(3, 3, 3)$):** $B_1 = \{1, 2, 4\}, B_2 = \{2, 3, 5\}, B_3 = \{1, 3, 6\}$ has **$208$** splitters ($26 \cdot 2^{k-6}$ for all $k \ge 9$) versus **$216$** ($27 \cdot 2^{k-6}$) for pairwise disjoint sets of sizes $(3, 3, 3)$. (Minimality for both `CE1` and `CE2` follows from Theorem 25 for $n \le 2$ together with the bipartite-multigraph proof in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) ruling out all splittable collections with every $|B_i| \le 2$ and $\sum |B_i| \le k$ for every $n \ge 1$.)
- **Infinite uniform odd and even families:** for every odd $s = 2t + 1$ ($t \ge 1$, $k \ge 6t + 3$), three size-$s$ sets sharing pairwise intersections of size $1$ (triple intersection empty) are splittable and have strictly fewer splitters than three pairwise disjoint size-$s$ sets, with exact deficit $-2^{k-6t} C_t^3 < 0$ (where $C_t$ is the $t$-th Catalan number); for every even $s = 2t$ ($t \ge 2$, $k \ge 6t$), the same triangle-overlap construction has exact deficit $-2^{k-6t+3} C_{t-1}^3 < 0$.
- **Unsplittable witness (`CE0`, $n = 3$, $k = 6$, sizes $(2, 2, 2)$):** the canonical unsplittable triple $B_1 = \{1, 2\}, B_2 = \{2, 3\}, B_3 = \{1, 3\}$ already exhibited by Condon et al. on p. 13 (before Lemma 22) has **$0$** splitters versus **$8$** ($2^{k-3}$ for all $k \ge 6$) when pairwise disjoint; this is precisely why the splittable counterexamples `CE1`, `CE2`, and the infinite uniform families are required to refute the intended conjecture.
- **All $n \ge 3$:** appending $n - 3$ pairwise disjoint sets of size $2$ (or size $s$ for the uniform families) preserves every strict inequality.

All finite witnesses, minimality for $(2, 2, 2)$, $(3, 2, 2)$, and $(3, 3, 3)$, the exact algebraic Catalan deficit identities, and the $n = 3, 4, 5, 6$ extensions are verified by exact pure-integer computation in [verify.py](verify.py).

## Scope and Non-Claims

- Refutes the final Conjecture of Section 3 (p. 18) of Condon–Coskey–Serafin–Stockdale (*E-JC* **23**(3), 2016, `#P3.36`) for every $n \ge 3$, including when restricted to splittable collections, fixed subset sizes with $\sum_{i=1}^n |B_i| \le k$, and uniform subset sizes (both odd $s \ge 3$ and even $s \ge 4$).
- Note that the conjecture holds for $n \le 2$ when $s + t \le k$ (Theorem 25, p. 15); the unconstrained $n = 2$ regime ($\sum |B_i| > k$) and the global minimum $N_k$ over all splittable $3$-set families on $[k]$ (without fixed sizes) were subsequently studied by Coskey, Frederickson, Mathers, and Yan (`arXiv:1811.12896v4`).
- Does not refute the paper's upper-bound consequence $O(k^{n/2+1})$ for the minimum size of an $n$-splitting family, and does not address the two earlier conjectures on p. 15 (the $\Omega(3^{-n} k^{n/2})$ lower bound and the $\mathbf{NP}$-completeness of splittability, the latter studied by Peter Bernstein, Cashous Bortner, Samuel Coskey, Shuni Li, and Connor Simpson, *Australas. J. Combin.* **75** (2019), 190–209, `arXiv:1611.01542`).
- Does not characterize the exact minimum number of splitters for arbitrary fixed size tuples $(s_1, \dots, s_n)$ on $[k]$.
- Not external peer review and not formalized in Lean 4.
