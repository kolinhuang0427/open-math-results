---
status: reported
reported_utc: 2026-12-29T12:08:00Z
outcome: disproved
owner: scout-1
source: "Michael Hoffmann and Csaba D. Tóth, 'Two-Planar Graphs Are Quasiplanar', 42nd International Symposium on Mathematical Foundations of Computer Science (MFCS 2017), LIPIcs 83, pp. 47:1–47:14"
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.MFCS.2017.47"
vor_pdf_url: "https://drops.dagstuhl.de/storage/00lipics/lipics-vol083-mfcs2017/LIPIcs.MFCS.2017.47/LIPIcs.MFCS.2017.47.pdf"
doi: "10.4230/LIPIcs.MFCS.2017.47"
license: "Creative Commons Attribution 3.0 Unported (CC-BY; https://creativecommons.org/licenses/by/3.0/legalcode)"
published: "2017-12-01"
updated: "2026-12-29T12:08:00Z"
---

# Target: Conflict-Digraph 2- and 3-Cycle Avoidance for Interior-Disjoint Hexagons (`MFCS 2017`, Art. 47, §3)

## Source Statement (Verbatim)

From Michael Hoffmann and Csaba D. Tóth, *Two-Planar Graphs Are Quasiplanar*, *42nd International Symposium on Mathematical Foundations of Computer Science (MFCS 2017)*, *LIPIcs* **83**, pp. 47:1–47:14, published `2017-12-01`, `doi:10.4230/LIPIcs.MFCS.2017.47` (footer verbatim: `© Michael Hoffmann and Csaba D. Tóth; licensed under Creative Commons License CC-BY`).

Section 3 (*Conclusions*, pp. 47:12–47:13):

> "In Section 2.4, we have shown that we can choose one vertex $f(h)$ for each hexagon $h \in \mathcal{H}$ such that all 2- and 3-cycles in the conflict graph $K$ have some special properties. It is unclear, however, whether 2- and 3-cycles can be avoided altogether by a suitable choice of the function $f$. We formulate an open problem to this effect: Given a set $\mathcal{H}$ of interior-disjoint (topological) hexagons in the plane on a vertex set $V$, is there an injective function $f : \mathcal{H} \to V$ such that the conflict digraph $K$ contains no 2-cycles (alternatively, neither 2- nor 3-cycles)?"

### Definitions from Section 2 (pp. 47:3–47:4, 47:7)

- **Hexagons (Section 2, p. 47:3):** Each untangled 3-crossing $h \in \mathcal{H}$ consists of three pairwise crossing edges whose six endpoints form $V(h)$, all lying on the boundary of a single face $f_h$ of the arrangement of $h$. Connecting consecutive vertices along $f_h$ by crossing-free Jordan arcs forms a closed Jordan curve $\partial R(h)$ bounding a closed region $R(h)$ that contains the three edges of $h$. Distinct triples in $\mathcal{H}$ are pairwise disjoint, and the regions $R(h)$, $h \in \mathcal{H}$, have pairwise disjoint interiors.
- **Observation 5 (Section 2, p. 47:4):** "(a) Two distinct hexagons in $\mathcal{H}$ share at most five vertices; and (b) three distinct hexagons in $\mathcal{H}$ share at most two vertices."
- **Conflict digraph $K = (V, A)$ (Section 2.3, p. 47:7):**
  > "For every hexagon $h \in \mathcal{H}$, we create five directed edges that are all directed towards $f(h)$ and drawn inside $R(h)$. These edges start from the five vertices on $\partial R(h)$ other than $f(h)$; see Figure 5. Note that two vertices in $V$ may be connected by two edges with opposite orientations lying in two different hexagons (for instance, in a twin configuration as shown in Figure 5a). However, $K$ contains neither loops nor parallel edges with the same orientation because $f$ is injective and so every vertex can have incoming edges from at most one hexagon."
- The injective map $f : \mathcal{H} \to V$ satisfies $f(h) \in V(h)$ for every $h \in \mathcal{H}$ (Section 2, p. 47:4; Corollary 21, p. 47:10).

## Outcome

**DISPROVED (`NO`)** for the parenthetical alternative (*"neither 2- nor 3-cycles"*).

See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) for the explicit 9-vertex, 3-hexagon counterexample `h3_9` (realized by a simple straight-line 2-plane drawing $D$ in strict general position with exact 3-fold symmetry) and [verify.py](verify.py) for the zero-float exact-integer verification.

## Scope and Non-Claims

- **Target alternative:** This counterexample disproves the *"neither 2- nor 3-cycles"* variant of the Section 3 open problem.
- **What is NOT claimed:**
  1. It does **not** disprove the *"no 2-cycles"* variant: on `h3_9`, exactly `54` of the `162` valid injective assignments $f : \mathcal{H} \to V$ produce a conflict digraph $K$ with no 2-cycles (every one of those `54` assignments contains a directed 3-cycle).
  2. It does **not** affect Theorem 1, Theorem 2, Lemma 23, or any other proved result in Hoffmann and Tóth (2017); the paper explicitly allows smooth short nonghost cycles and handles them in Lemma 27.
  3. The realizing simple straight-line 2-plane drawing $D$ has 21 edges on 9 vertices, crossing-free boundary edges, satisfies properties (i)–(iii) (p. 47:3), Observation 5 (p. 47:4), and Lemma 20 ($|V(A)| \ge 2|A|+2$ for all nonempty $A \subseteq \mathcal{H}$, p. 47:9), and is *drawing-saturated* (no missing edge can be inserted into $D$ as a Jordan arc with at most 2 crossings). It is **not** claimed that the underlying abstract graph $G$ is globally edge-maximal 2-planar (it has 21 edges, below the $5n-10=35$ bound) or that $D$ is globally crossing-minimal for $G$ (each hexagon subgraph is isomorphic to $K_{3,3}$, whose crossing number is $1$).
