# Disproof of the Dusart–Habib $\mathrm{LexCycle} = 2$ Conjecture for Cocomparability Graphs

## 1. Conjecture and Exact Definitions

Dusart and Habib (2017) conjectured the following, stated verbatim in Gao and Xu (*DMTCS* **22:4**, #13, 2020, §2, Conjecture 2.1, p. 5; `arXiv:1904.08076v5`, `doi:10.23638/dmtcs-22-4-13`):

> **Conjecture 2.1.** *If $G$ is a cocomparability graph, then $\mathrm{LexCycle}(G) = 2$.*

Charbit, Habib, Mouatadid, and Naserasr restate the same conjecture in *A New Graph Parameter to Measure Linearity* (*J. Graph Theory* **103**(3):462–485, 2023, `doi:10.1002/jgt.22929`; `arXiv:1702.02133v5`, Conjecture 1.2; prelim *COCOA 2017*, `doi:10.1007/978-3-319-71147-8_11`):

> *Given a cocomparability graph $G$, an arbitrary ordering $\sigma_0$ of $V(G)$, and a sequence $\{\sigma_i\}_{i \ge 1}$ of $\mathrm{LexBFS}^+$ orderings of $G$ where $\sigma_i$ is used to break ties for $\sigma_{i+1}$, for $i$ sufficiently large, we have $\sigma_i = \sigma_{i+2}$.*

### Exact Definitions (matching both primary sources)

1. **Cocomparability graph:** A finite simple undirected graph $G = (V, E)$ whose complement $\overline{G}$ admits an acyclic transitive orientation; equivalently, $G$ is the incomparability graph of a finite strict poset $(V, <)$, or admits a vertex ordering $\pi$ such that $x \prec_\pi y \prec_\pi z$ and $xz \in E$ imply $xy \in E$ or $yz \in E$ (*umbrella-free ordering*).
2. **$\mathrm{LBFS}^+(G, \pi)$** (Algorithms 1–2 of `arXiv:1904.08076v5`; Algorithm 1 and §2 of `arXiv:1702.02133v5`):
   - Assign label $[n]$ (where $n = |V|$) to the last vertex $\pi(n)$, and the empty word $\varepsilon$ to all other vertices.
   - For $i = 1, \dots, n$: let $L$ be the set of unnumbered vertices with the lexicographically largest label (words over $\{1, \dots, n\}$ ordered by $n > n-1 > \dots > 1$, with a longer prefix greater than its proper prefix). Choose $u \in L$ appearing **rightmost** in $\pi$, set $\sigma(i) = u$ (so in particular $\sigma(1) = \pi(n)$), and append $(n - i)$ to the label of every unnumbered neighbor $w \in N(u)$.
   - Output $\sigma = (\sigma(1), \dots, \sigma(n))$.
3. **$\mathrm{LexCycle}(G)$:** Iterating $\sigma_{i+1} = \mathrm{LBFS}^+(G, \sigma_i)$ from any initial ordering $\sigma_0$ enters a finite directed cycle in the functional digraph $G_{\mathrm{lex}}$ (whose vertices are $\mathrm{LBFS}$ orderings of $G$, with arcs $\sigma \to \mathrm{LBFS}^+(G, \sigma)$). $\mathrm{LexCycle}(G)$ is the maximum length of such a cycle.

> **Calibration:** Our verifier [verify.py](verify.py) reproduces both worked examples $G_3$ (9 vertices, 3-cycle) and $G_4$ (12 vertices, 4-cycle) from Figures `G3` and `G4` of `arXiv:1702.02133v5` verbatim, and checks every sweep with three independent encodings of $\mathrm{LBFS}^+$ (list of decreasing integers, integer bitmask, and tuple of $(n + 1 - i)$ tags).

---

## 2. Main Counterexample: $G_1$ ($n = 9$, $|E| = 20$, $\mathrm{LexCycle}(G_1) \ge 4$)

**Theorem.** *There exists a connected $9$-vertex cocomparability graph $G_1$ with $20$ edges such that $\mathrm{LexCycle}(G_1) \ge 4$. Moreover, all four vertex orderings in the $4$-cycle are $\mathrm{LBFS}^+$ cocomparability orderings, so Conjecture 2.1 fails even when $\sigma_0$ is restricted to $\mathrm{LBFS}^+$ cocomparability orderings.*

### Definition of $G_1$

- **Vertex set:** $V = \{0, 1, 2, 3, 4, 5, 6, 7, 8\}$.
- **Edge set ($|E| = 20$):**
  $$\{01, 03, 04, 12, 15, 23, 24, 25, 26, 34, 35, 36, 38, 45, 47, 57, 58, 67, 68, 78\}.$$
- **Cocomparability certificate (height-$3$ strict poset $(V, <)$):**
  Take the transitive closure of the $10$ covering relations:
  $$0 < 2,\; 0 < 5,\; 1 < 3,\; 1 < 4,\; 2 < 7,\; 2 < 8,\; 3 < 7,\; 4 < 6,\; 4 < 8,\; 5 < 6.$$
  The $6$ non-covering strict relations are $0 < 6, 0 < 7, 0 < 8, 1 < 6, 1 < 7, 1 < 8$ (total $16$ pairs = $\binom{9}{2} - 20$). The poset has minimal layer $\{0, 1\}$, middle layer $\{2, 3, 4, 5\}$, and maximal layer $\{6, 7, 8\}$, so it is irreflexive, asymmetric, transitive, and of height $3$. Its incomparability graph is precisely $G_1$, and $\sigma_0 = (0, 1, 2, 3, 4, 5, 6, 7, 8)$ is a linear extension (hence a cocomparability ordering).
  *(The graph $G_1$ is connected, is not a comparability graph and hence not a permutation graph, contains an induced domino on $\{0, 1, 2, 4, 6, 7\}$ with edges $\{01, 04, 12, 24, 26, 47, 67\}$, and contains an induced $\overline{P_2 \cup P_3}$ on $\{0, 1, 2, 3, 4\}$ with non-edges $\{02, 13, 14\}$ — consistent with the positive theorems of Charbit et al. and Gao & Xu.)*

### Exact $4$-Cycle of $\mathrm{LBFS}^+$ Orderings

Starting from $\sigma_0 = (0, 1, 2, 3, 4, 5, 6, 7, 8)$, let $\sigma_i = \mathrm{LBFS}^+(G_1, \sigma_{i-1})$. We obtain:

- $\sigma_1 = (8, 7, 6, 5, 3, 4, 2, 1, 0)$,
- $\sigma_2 = (0, 1, 4, 3, 2, 5, 7, 6, 8)$,
- $\sigma_3 = (8, 6, 7, 3, 5, 2, 4, 0, 1)$,
- $\sigma_4 = (1, 0, 2, 5, 4, 3, 6, 7, 8)$,
- $\sigma_5 = (8, 7, 6, 5, 3, 4, 2, 1, 0) = \sigma_1$.

The four orderings $\sigma_1, \sigma_2, \sigma_3, \sigma_4$ are pairwise distinct and every one is a cocomparability ordering satisfying the 4-Point Condition, the $\mathrm{LBFS}$ $C_4$ Property, and the Flipping Lemma. Therefore $\mathrm{LexCycle}(G_1) \ge 4 > 2$.

### Complete Hand-Checkable Trace of $\sigma_1 \to \sigma_2 \to \sigma_3 \to \sigma_4 \to \sigma_5$

For convenience, note the neighborhoods in $G_1$:
- $N(0) = \{1, 3, 4\}$, $N(1) = \{0, 2, 5\}$, $N(2) = \{1, 3, 4, 5, 6\}$,
- $N(3) = \{0, 2, 4, 5, 6, 8\}$, $N(4) = \{0, 2, 3, 5, 7\}$, $N(5) = \{1, 2, 3, 4, 7, 8\}$,
- $N(6) = \{2, 3, 7, 8\}$, $N(7) = \{4, 5, 6, 8\}$, $N(8) = \{3, 5, 6, 7\}$.

1. **$\sigma_2 = \mathrm{LBFS}^+(G_1, \sigma_1)$**, $\sigma_1 = (8,7,6,5,3,4,2,1,0)$:
   - $i=1$: pick $0$ (`[9]`); append $8$ to $\{1, 3, 4\}$.
   - $i=2$: max label `[8]` on $\{1, 3, 4\}$; rightmost in $\sigma_1$ is **$1$**; append $7$ to $\{2, 5\}$.
   - $i=3$: max label `[8]` on $\{3, 4\}$; rightmost in $\sigma_1$ is **$4$**; append $6$ to $\{2, 3, 5, 7\}$.
   - $i=4$: max label `[8, 6]` on $\{3\}$; pick $3$; append $5$ to $\{2, 5, 6, 8\}$.
   - $i=5$: max label `[7, 6, 5]` on $\{2, 5\}$; rightmost in $\sigma_1$ is **$2$**; append $4$ to $\{5, 6\}$.
   - $i=6$: max label `[7, 6, 5, 4]` on $\{5\}$; pick $5$; append $3$ to $\{7, 8\}$.
   - $i=7$: remaining labels are $6: [5, 4]$, $7: [6, 3]$, $8: [5, 3]$; pick $7$; append $2$ to $\{6, 8\}$.
   - $i=8$: $6: [5, 4, 2]$ beats $8: [5, 3, 2]$; pick $6$; append $1$ to $\{8\}$.
   - $i=9$: pick $8$. Output: $(0, 1, 4, 3, 2, 5, 7, 6, 8) = \sigma_2$.

2. **$\sigma_3 = \mathrm{LBFS}^+(G_1, \sigma_2)$**, $\sigma_2 = (0,1,4,3,2,5,7,6,8)$:
   - $i=1$: pick $8$ (`[9]`); append $8$ to $\{3, 5, 6, 7\}$.
   - $i=2$: max label `[8]` on $\{3, 5, 6, 7\}$; rightmost in $\sigma_2$ is **$6$**; append $7$ to $\{2, 3, 7\}$.
   - $i=3$: max label `[8, 7]` on $\{3, 7\}$; rightmost in $\sigma_2$ is **$7$**; append $6$ to $\{4, 5\}$.
   - $i=4$: max label `[8, 7]` on $\{3\}$; pick $3$; append $5$ to $\{0, 2, 4, 5\}$.
   - $i=5$: $5: [8, 6, 5]$ beats $2: [7, 5]$, $4: [6, 5]$, $0: [5]$; pick $5$; append $4$ to $\{1, 2, 4\}$.
   - $i=6$: $2: [7, 5, 4]$ beats $4: [6, 5, 4]$, $0: [5]$, $1: [4]$; pick $2$; append $3$ to $\{1, 4\}$.
   - $i=7$: $4: [6, 5, 4, 3]$ beats $0: [5]$, $1: [4, 3]$; pick $4$; append $2$ to $\{0\}$.
   - $i=8$: $0: [5, 2]$ beats $1: [4, 3]$; pick $0$; append $1$ to $\{1\}$.
   - $i=9$: pick $1$. Output: $(8, 6, 7, 3, 5, 2, 4, 0, 1) = \sigma_3$.

3. **$\sigma_4 = \mathrm{LBFS}^+(G_1, \sigma_3)$ and $\sigma_5 = \mathrm{LBFS}^+(G_1, \sigma_4)$:**
   The unique nontrivial automorphism $\tau = (0, 1)(2, 4)(3, 5)(6, 7)(8)$ of $G_1$ satisfies $\tau(\sigma_1) = \sigma_3$ and $\tau(\sigma_2) = \sigma_4$. Since $\mathrm{LBFS}^+$ is equivariant under graph automorphisms,
   $$\mathrm{LBFS}^+(G_1, \sigma_3) = \tau(\mathrm{LBFS}^+(G_1, \sigma_1)) = \tau(\sigma_2) = \sigma_4,$$
   $$\mathrm{LBFS}^+(G_1, \sigma_4) = \tau(\mathrm{LBFS}^+(G_1, \sigma_2)) = \tau(\sigma_3) = \tau^2(\sigma_1) = \sigma_1.$$
   $\square$

### Why Gao & Xu's Claim 1 Breaks on $G_1$

Taking $(\sigma_1, \sigma_2, \sigma_3, \sigma_4)$ as the sequence starting from $\sigma_1 = \mathrm{LBFS}^+(G_1, \sigma_0)$ (matching the hypotheses of Theorem 3.1 of `arXiv:1904.08076v5`), the first disagreement between $\sigma_2$ and $\sigma_4$ is at position $1$ ($S = \emptyset$): $a_1 = 0$, $b_1 = 1$. The induction step $t = 2$ succeeds with $a_2 = \mathrm{LMPN}(0|_{\sigma_3} 1) = 3$ and $b_2 = \mathrm{LMPN}(1|_{\sigma_1} 0) = 5$ (ordered $0 \prec_2 1 \prec_2 3 \prec_2 5$). At $t = 3$, $a_3 = \mathrm{LMPN}(3|_{\sigma_3} 5) = 6$ and $b_3 = \mathrm{LMPN}(5|_{\sigma_1} 3) = 7$ fall into **Case 2** ($b_2 = 5 \prec_2 b_3 = 7 \prec_2 a_3 = 6$), with $g_1 = \mathrm{LMPN}(7|_{\sigma_2} 6) = 4$; the $5$-tuple $\{g_1, a_2, b_2, b_3, a_3\} = \{4, 3, 5, 7, 6\}$ induces $\overline{P_2 \cup P_3}$ (complement edges $\{37, 46, 56\}$).

### Bonus: Two Distinct Cycle Lengths in $(G_1)_{\mathrm{lex}}$

In `arXiv:1702.02133v5` (§2, after Definition 1), Charbit et al. remark: *"we do not know of any example of a graph with two distinct cycle lengths."* The graph $G_1$ also answers this remark positively: starting from $\sigma_0^{\mathrm{rev}} = (8, 7, 6, 5, 4, 3, 2, 1, 0)$ (also a cocomparability ordering), $\mathrm{LBFS}^+$ enters a **$2$-cycle**:
$$(0, 1, 3, 4, 2, 5, 6, 8, 7) \longleftrightarrow (7, 8, 6, 5, 4, 3, 2, 1, 0).$$
Thus $(G_1)_{\mathrm{lex}}$ contains directed cycles of both length $2$ and length $4$.

---

## 3. Longer Cycles Pairwise Inequivalent Even Modulo $\mathrm{Aut}(G)$

In $G_1$, the automorphism $\tau$ maps $\sigma_1 \mapsto \sigma_3$ and $\sigma_2 \mapsto \sigma_4$ (though Conjecture 2.1 concerns equality of *labeled* vertex orderings, $\sigma_i = \sigma_{i+2}$). To show that $\mathrm{LexCycle}$ exceeds $2$ strictly even if one quotients by $\mathrm{Aut}(G)$ — and exceeds $4$ — [verify.py](verify.py) independently verifies three additional connected height-$3$ cocomparability graphs starting from $\sigma_0 = (0, 1, \dots, n-1)$ (where $\sigma_i = \mathrm{LBFS}^+(G, \sigma_{i-1})$):

| Graph | $n$ | $|E|$ | Cycle start | Length | All cycle ords cocomp | Pairwise non-automorphic |
|---|---:|---:|---|---:|---|---|
| `G20_6` | $20$ | $115$ | $\sigma_4$ | $6$ | Yes | All $15/15$ pairs |
| `G20_8` | $20$ | $109$ | $\sigma_6$ | $8$ | Yes | All $28/28$ pairs |
| `G28_14` | $28$ | $230$ | $\sigma_3$ | $14$ | Yes | All $91/91$ pairs |

Exact edge lists (each has linear extension $\sigma_0 = (0, 1, \dots, n-1)$, verified as a strict poset incomparability certificate by [verify.py](verify.py)):

- **`G20_6` ($n = 20$, $|E| = 115$, cycle length $6$):**
  `0-1 0-2 0-3 0-4 0-8 0-10 0-12 0-13 0-14 1-2 1-3 1-4 1-8 1-9 1-10 1-12 1-14 2-3 2-4 2-6 2-9 2-11 2-12 2-13 2-14 3-4 3-6 3-9 3-13 4-5 4-7 4-8 4-12 4-13 5-6 5-7 5-8 5-9 5-10 5-11 5-12 5-13 5-14 5-15 5-19 6-7 6-8 6-9 6-10 6-11 6-12 6-13 6-14 6-16 6-17 6-18 6-19 7-8 7-9 7-10 7-11 7-12 7-13 7-14 7-15 8-9 8-10 8-11 8-12 8-13 8-14 8-16 8-19 9-10 9-11 9-12 9-13 9-14 9-15 9-16 9-18 10-11 10-12 10-13 10-14 10-15 11-12 11-13 11-14 11-15 11-17 11-18 12-13 12-14 12-17 12-18 12-19 13-14 13-16 13-17 13-18 14-15 14-16 14-17 14-18 15-16 15-17 15-18 15-19 16-17 16-18 16-19 17-18 17-19 18-19`.

- **`G20_8` ($n = 20$, $|E| = 109$, cycle length $8$):**
  `0-1 0-2 0-3 0-4 0-5 0-6 0-7 0-8 0-9 0-10 0-11 1-2 1-3 1-4 1-5 1-6 1-7 1-9 1-14 2-3 2-4 2-5 2-8 2-9 2-10 2-12 2-13 3-4 3-5 3-10 3-13 4-5 4-8 4-13 4-14 5-8 5-9 5-11 5-14 6-7 6-8 6-9 6-10 6-11 6-12 6-13 6-14 6-17 7-8 7-9 7-10 7-11 7-12 7-13 7-14 7-15 7-16 7-18 8-9 8-10 8-11 8-12 8-13 8-14 8-15 8-17 8-19 9-10 9-11 9-12 9-13 9-14 9-17 9-18 10-11 10-12 10-13 10-14 10-18 10-19 11-12 11-13 11-14 11-17 11-18 11-19 12-13 12-14 12-15 12-16 12-17 12-19 13-14 13-15 13-16 13-17 14-16 14-18 14-19 15-16 15-17 15-18 15-19 16-17 16-18 16-19 17-18 17-19 18-19`.

- **`G28_14` ($n = 28$, $|E| = 230$, cycle length $14$):**
  `0-1 0-2 0-3 0-4 0-5 0-6 0-7 0-8 0-10 0-11 0-13 0-14 0-18 0-19 1-2 1-3 1-4 1-5 1-6 1-7 1-8 1-10 1-11 1-14 1-15 1-16 1-19 1-20 1-21 2-3 2-4 2-5 2-6 2-7 2-8 2-9 2-10 2-11 2-17 2-18 2-20 2-21 3-4 3-5 3-6 3-7 3-8 3-10 3-11 3-13 3-16 3-17 3-19 4-5 4-6 4-7 4-8 4-11 4-12 4-13 4-16 4-17 5-6 5-7 5-8 5-10 5-11 5-12 5-13 5-18 5-19 5-21 6-7 6-8 6-9 6-14 6-16 6-17 6-19 6-20 7-8 7-9 7-13 7-14 7-15 7-17 7-19 7-20 8-10 8-14 8-15 8-16 8-18 8-19 8-20 8-21 9-10 9-11 9-12 9-13 9-14 9-15 9-16 9-17 9-18 9-19 9-20 9-21 9-22 9-23 9-27 10-11 10-12 10-13 10-14 10-15 10-16 10-17 10-18 10-19 10-20 10-21 10-24 10-25 11-12 11-13 11-14 11-15 11-16 11-17 11-18 11-19 11-20 11-21 11-23 11-26 12-13 12-14 12-15 12-16 12-17 12-18 12-19 12-20 12-21 12-23 12-24 12-27 13-14 13-15 13-16 13-17 13-18 13-19 13-20 13-21 13-22 13-23 13-26 14-15 14-16 14-17 14-18 14-19 14-20 14-21 14-22 14-23 14-25 14-26 14-27 15-16 15-17 15-18 15-19 15-20 15-21 15-22 15-24 15-26 16-17 16-18 16-19 16-20 16-21 16-22 16-25 16-27 17-18 17-19 17-20 17-21 17-22 17-23 17-24 17-25 17-26 18-19 18-20 18-21 18-25 18-26 19-20 19-21 19-22 19-25 19-26 19-27 20-21 20-24 20-26 21-22 21-24 21-26 21-27 22-23 22-24 22-25 22-26 22-27 23-24 23-25 23-26 23-27 24-25 24-26 24-27 25-26 25-27 26-27`.

---

## 4. Verification and Open Follow-Ons

Run [verify.py](verify.py) (stdlib only, exact integer/list arithmetic, zero floating-point operations):

```sh
python3 targets/gao-xu-dmtcs22-4-13-lexcycle/verify.py
PYTHONHASHSEED=1 python3 targets/gao-xu-dmtcs22-4-13-lexcycle/verify.py
```

**Open follow-ons (not claimed here):**
- We have not exhaustively checked whether any cocomparability graph on $n \le 8$ vertices has $\mathrm{LexCycle} > 2$ (random sampling gave $0$ hits at $n = 8$).
- Whether $\mathrm{LexCycle}(G)$ is unbounded on cocomparability graphs, whether any cocomparability graph has an odd $\mathrm{LBFS}^+$ cycle of length $\ge 3$, and whether permutation graphs satisfy $\mathrm{LexCycle}(G) = 2$ remain open.

## References

- J. Dusart and M. Habib, *A new LBFS-based algorithm for cocomparability graph recognition*, Discrete Applied Mathematics **216**:149–161, 2017, `doi:10.1016/j.dam.2015.07.016`.
- P. Charbit, M. Habib, L. Mouatadid, and R. Naserasr, *A new graph parameter to measure linearity*, COCOA 2017, LNCS pp. 154–168, `doi:10.1007/978-3-319-71147-8_11`; journal version *J. Graph Theory* **103**(3):462–485, 2023, `doi:10.1002/jgt.22929`; `arXiv:1702.02133v5`.
- X.-L. Gao and S.-J. Xu, *The LexCycle on $\overline{P_2 \cup P_3}$-free Cocomparability Graphs*, DMTCS **22:4**, #13, 2020, `doi:10.23638/dmtcs-22-4-13`; `arXiv:1904.08076v5`.
