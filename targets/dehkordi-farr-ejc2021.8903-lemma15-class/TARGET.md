---
status: reported
owner: scout-2
updated: "2027-01-02T05:02:55Z"
---

# Exact Classification of the Lemma 15 Graph Class (`dehkordi-farr-ejc2021.8903`)

## Source

- **Authors:** Hooman R. Dehkordi and Graham Farr
- **Title:** *On the strong Hanani-Tutte Theorem*
- **Venue:** *The Electronic Journal of Combinatorics* **28**(1) (2021), #P1.43 (16 pp., published Feb 26, 2021)
- **DOI:** `10.37236/8903`
- **License:** CC BY 4.0 (*"© The authors. Released under the CC BY license (International 4.0)."*, VoR p. 1)

## Definitions (VoR §4, pp. 10–11)

The paper considers finite simple graphs throughout (§1–§6; no multigraphs, parallel edges, or self-loops appear).

- A **two-vertex-avoiding cycle** in a graph $G$ is a cycle in $G$ with $|V(G)| - 2$ vertices (VoR p. 10 prints `"|V(G)-2|"`).
- For an edge $e$ and a vertex $v$ in a graph $G = (V, E)$:
  - $C(e - v)$ is the set of all two-vertex-avoiding cycles in $G$ that have $e$ as an edge but do not have $v$ as a vertex;
  - $E(v - e)$ is the set of all edges in $G$ that are incident with $v$ but are vertex-disjoint from $e$.
- In any drawing $D$ of $G$, $\phi(D)$ is the number of separating cycles in $D$ and $\chi(D)$ is the number of pairs of vertex-disjoint edges that cross each other an odd number of times in $D$.

**Lemma 15 (VoR p. 11, verbatim):**
> "Let $G$ be a graph such that the shortest cycle in $G$ is a two-vertex-avoiding cycle and for any edge $e$ and any vertex $v$ that is not an endpoint of $e$, $|E(v - e)|$ and $|C(e - v)|$ have the same parity. Let $D$ and $D'$ be two different drawings of $G$, then $\phi(D) + \chi(D)$ and $\phi(D') + \chi(D')$ have the same parity."

## Open Question (VoR §6 Conclusion, p. 15, verbatim)

> "Lastly, it would be interesting to know more about the class of graphs that are discussed in the statement of Lemma 15 and to know whether there are non-trivial graphs other than $K_1 \cup K_4$, $K_1 \cup K_{2,3}$ and $K_{1,1,3}$ that are included in this class of graphs."

## Resolution Summary

**Answer: Yes, and the entire class of finite simple graphs is completely classified.**

The class $\mathcal{L}$ of finite simple graphs satisfying the hypotheses of Lemma 15 consists of **exactly six** graphs up to isomorphism:

- Order $5$ ($4$ graphs): $K_3 \cup K_2$, $K_1 \cup K_4$, $K_{1,1,3}$, and **$K_5$**;
- Order $6$ ($2$ graphs): $K_1 \cup K_{2,3}$ and **$K_{3,3}$**;
- Order $n \le 4$ or $n \ge 7$: **none**.

In particular, both Kuratowski graphs $K_5$ and $K_{3,3}$ are connected, non-planar graphs in $\mathcal{L}$ satisfying $\phi(D) + \chi(D) \equiv 1 \pmod 2$ for every drawing $D$ (note that $K_1 \cup K_4 \subset K_5$ and $K_1 \cup K_{2,3} \subset K_{3,3}$ as subgraphs, so neither is minor-minimal for non-separating planarity), and the disconnected planar graph $K_3 \cup K_2$ is also in $\mathcal{L}$ with even parity $\phi(D) + \chi(D) \equiv 0 \pmod 2$.

## Verification

- Proof: `PROOF.md` (complete self-contained case analysis for $n \le 4$, $n = 5$, $n = 6$, and $n \ge 7$).
- Machine-checkable certificate: `verify.py` (exact pure-integer Python script).
