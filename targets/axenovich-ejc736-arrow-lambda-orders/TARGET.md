---
source: "Maria Axenovich and Ryan Martin, \"Avoiding rainbow induced subgraphs in vertex-colorings\", The Electronic Journal of Combinatorics 15 (2008), #R12, pp. 1–23 (doi:10.37236/736; arXiv:1605.06172), Section 6 Open question (p. 22)"
status: reported
outcome: proved
owner: audit-3
updated: "2026-12-25T22:53:00Z"
doi: "10.37236/736"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r12"
license: "Diamond Open Access (The Electronic Journal of Combinatorics, author-retained copyright; no paywalled journal extension)"
identifiers:
  - doi:10.37236/736
  - arxiv:1605.06172
  - "E-JC 15 (2008) #R12"
---

# Axenovich–Martin (2008) *E-JC* 15 `#R12` — Section 6 Open Question: Orders of Graphs Arrowing $\Lambda = P_3 + K_1$

## Source

- **Paper:** Maria Axenovich and Ryan Martin, *"Avoiding rainbow induced subgraphs in vertex-colorings"*, *The Electronic Journal of Combinatorics*, vol. **15** (2008), `#R12`, pp. 1–23 (`doi:10.37236/736`; retrospective arXiv copy `arXiv:1605.06172`).
- **Landing page / VoR PDF:** [`combinatorics.org/.../v15i1r12`](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r12) / [VoR PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1r12/pdf).
- **Header dates (compiled VoR PDF p. 1):** Submitted: Jun 25, 2007; Accepted: Jan 4, 2008; Published: Jan 14, 2008.
- **External metadata dates:** OJS `citation_date: 2008/01/14`, `DC.Date.created: 2008-01-14`, `DC.Date.issued: 2008-01-01` (year-start placeholder).
- **License:** Diamond Open Access (*The Electronic Journal of Combinatorics*, author-retained copyright; no paywalled journal extension).

## Problem Statement (Verbatim)

From **Section 1 (*Introduction*), p. 2**, and **Section 2 (*Main Result*), pp. 3–4**:

> We call a coloring of vertices, with $k$ nonempty color classes, a $k$-coloring.
>
> **Definition 1** Let $G$ and $H$ be two graphs. We say "$G$ arrows $H$" and write $G \longrightarrow H$ if for any coloring of the vertices of $G$ with exactly $|V(H)|$ colors, there is an induced rainbow subgraph isomorphic to $H$.
>
> Let $H_1 + H_2$ denote the vertex-disjoint union of graphs $H_1$ and $H_2$. We denote $\Lambda = P_3 + K_1$. If $H$ is a graph, let $\overline{H}$ denote its complement. ... Observe (see also [2]) that $G \longrightarrow H$ if and only if $\overline{G} \longrightarrow \overline{H}$. In order to classify all graphs $G$ which arrow $H$, we introduce the following notation
> $$\mathcal{A}rrow(H) = \{G : G \longrightarrow H, G \not\approx H\}.$$

From **Section 6 (*Concluding remarks*), p. 22**:

> **Open question: $H \approx \Lambda$, $H \approx \overline{\Lambda}$**
>
> It is still an open problem to determine $\mathcal{A}rrow(\Lambda)$ and $\mathcal{A}rrow(\overline{\Lambda})$. We see by Lemma 6 that $C_4 + K_1 \longrightarrow \Lambda$; it is shown in [2], that for each $t \ge 1$ there is a graph $G$ on $7t$ vertices such that $G \longrightarrow \Lambda$. A case analysis, which we neglect to include in this paper, gives that for any $G$ of order $6$, $G \not\longrightarrow \Lambda$.
>
> Thus, even the weaker problem of determining $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$ is still open.

## Verdict

**`SETTLED` (`PROVED`)** — the exact set of orders of graphs arrowing $\Lambda = P_3 + K_1$ (and identically for $\overline{\Lambda}$) is completely determined; see [PROOF.md](PROOF.md) and [verify.py](verify.py):
$$\bigl\{\, n \in \mathbb{N} : \exists\, G \text{ with } |V(G)| = n \text{ and } G \longrightarrow \Lambda \,\bigr\} \;=\; \{4, 5\} \cup \{n \in \mathbb{Z} : n \ge 7\} \;=\; \mathbb{Z}_{\ge 4} \setminus \{6\}.$$

The proof has two self-contained parts:
1. **Small orders ($n \le 6$):** Trivially $n \ge 4$, $\Lambda \longrightarrow \Lambda$ ($n = 4$), and $C_4 + K_1 \longrightarrow \Lambda$ ($n = 5$). For $n = 6$ (whose case analysis Axenovich and Martin omitted), we give a short, self-contained proof that every graph $G$ of order $6$ admits a surjective $4$-coloring avoiding rainbow induced $\Lambda$ (handling triangles, the three non-bipartite triangle-free $6$-vertex graphs via a single unified $4$-coloring, and all bipartite $6$-vertex graphs including the $K_{a,b} + t K_1$ degeneracies).
2. **All orders $n \ge 7$ (Twin-Doubling Theorem):** We prove via Hall's Marriage Theorem that if $G$ ($|V(G)| \ge 4$) satisfies $G \longrightarrow \Lambda$ together with three local non-degeneracy conditions — (H1) connectedness of the bipartite non-adjacency graph $B_G(v)$ between $N_G(v)$ and $V(G) \setminus N_G[v]$ for every $v$, (H2) no dominating edge, and (H3) no nested neighborhoods among non-adjacent vertices — then **every $\{1, 2\}$-blow-up** $G(\mathbf{s})$ (replacing each vertex by an independent set of size $1$ or $2$) satisfies $G(\mathbf{s}) \longrightarrow \Lambda$. We give a self-contained proof that Axenovich's $2m$-regular graph $G(m)$ of order $7m$ ($m \ge 1$) satisfies $G(m) \longrightarrow \Lambda$ as well as (H1)–(H3). Writing any $n \ge 7$ as $n = 7m + r$ with $m \ge 1$ and $0 \le r \le 6$, doubling any $r$ vertices of $G(m)$ produces an explicit graph of order $n$ arrowing $\Lambda$. By complementation ($G \longrightarrow \Lambda \iff \overline{G} \longrightarrow \overline{\Lambda}$), the identical order spectrum $\{4, 5\} \cup \mathbb{Z}_{\ge 7}$ holds for $\overline{\Lambda}$.

## Scope and Non-Claims

- Completely resolves the explicit open problem in **Section 6 (p. 22)** of Axenovich and Martin (*E-JC* **15**, 2008, `#R12`): determining $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$ (and simultaneously $\{n : |V(G)| = n \text{ and } G \longrightarrow \overline{\Lambda}\}$), and supplies a complete self-contained proof of the omitted $n = 6$ non-existence claim as well as of $G(m) \longrightarrow \Lambda$.
- Strictly enlarges the known infinite family inside $\mathcal{A}rrow(\Lambda)$ from $\mathcal{L} = \{G(m) : m \ge 1\}$ to all $\{1, 2\}$-blow-ups of every $G(m)$ ($m \ge 1$).
- Does **not** classify the full graph class $\mathcal{A}rrow(\Lambda)$ or $\mathcal{A}rrow(\overline{\Lambda})$ (in particular, $\mathcal{A}rrow(\Lambda)$ also contains non-blow-up graphs such as $G(2) - v$ of order $13$), and does **not** address the concluding generalization $\mathcal{A}rrow(\mathcal{H})$ for sets $\mathcal{H}$ of $k$-vertex graphs.
- Written proof and pure-integer computational verification in [verify.py](verify.py) are not external peer review or a Lean 4 formalization.
