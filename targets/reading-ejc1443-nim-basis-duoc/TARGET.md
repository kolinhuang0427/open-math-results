---
source: "Nathan Reading, 'Nim-Regularity of Graphs', The Electronic Journal of Combinatorics 6 (1999), #R11, pp. 1–8 (doi:10.37236/1443), Question 1.1 (p. 1), Section 4 Conjecture (p. 7), and Question 4.2 (p. 8); originating in Richard Ehrenborg and Einar Steingrímsson, 'Playing Nim on a Simplicial Complex', The Electronic Journal of Combinatorics 3 (1996), #R9, pp. 1–33 (doi:10.37236/1233), Question 9.5 (p. 31)"
status: reported
owner: audit-1
updated: "2026-12-25T15:24:00Z"
doi: "10.37236/1443"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r11"
license: "Diamond OA (The Electronic Journal of Combinatorics, author-retained copyright)"
identifiers:
  - doi:10.37236/1443
  - doi:10.37236/1233
---

# Do Nim-Bases Always Consist of Disjoint Unions of Circuits? (Questions 1.1, 4.2, and 9.5)

## Primary Metadata

- **Primary journal (final VoR, diamond OA):** *The Electronic Journal of Combinatorics* (*E-JC*), vol. **6** (1999), **#R11**, pp. 1–8 (PDF header: submitted Nov. 24, 1998; accepted Jan. 22, 1999; journal publication date Jan. 22, 1999; no paywalled journal extension).
- **Title:** *Nim-Regularity of Graphs*
- **Author:** Nathan Reading (School of Mathematics, University of Minnesota)
- **Mathematics Subject Classification:** 90D05, 90D43, 90D44, 90D46
- **DOI:** `10.37236/1443` | **VoR:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r11` | **PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r11/pdf`
- **Originating paper (final VoR, diamond OA):** Richard Ehrenborg and Einar Steingrímsson, *"Playing Nim on a Simplicial Complex"*, *The Electronic Journal of Combinatorics* **3** (1996), **#R9**, pp. 1–33 (published Mar. 6, 1996; `doi:10.37236/1233`; VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v3i1r9`).
- **License:** Diamond OA (*E-JC*, author-retained copyright).

## Verbatim Definitions and Open Questions

From Reading (*E-JC* **6**, 1999, #R11), Section 2 (pp. 2–3):

- A finite simplicial complex $\Delta$ on vertex set $V$ is a family of subsets of $V$ closed under taking subsets. A minimal non-face of $\Delta$ is called a *circuit*. A *DUOC* is a disjoint union of circuits (with $\emptyset$ considered a DUOC). We write $\uplus$ for disjoint union, and say that $A$ *exceeds* $B$ *by a (nonempty) face* if $B \subset A$ and $A - B$ is a nonempty face of $\Delta$.
- **Definition 2.2 (pp. 2–3):**

> A collection $\mathcal{B}$ of subsets of $V$ is called a *Nim-basis* of $\Delta$ if it satisfies the following conditions:
>
> (A) $\emptyset \in \mathcal{B}$.
> (B) No element of $\mathcal{B}$ exceeds any other by a face.
> (C) For any face $F \in \Delta$ and any vertex-subset $S \subseteq V$, there exist faces $K, G \in \Delta$ such that:
> (a) $K \subseteq F \subseteq G$,
> (b) $G - F \subseteq S$ and
> (c) $(S - G) \uplus K \in \mathcal{B}$.
>
> If $\Delta$ has a Nim-basis, it is said to be *Nim-regular*.

- By Ehrenborg and Steingrímsson (*E-JC* **3**, 1996, #R9, Section 4), $\Delta$ is Nim-regular with Nim-basis $\mathcal{B}$ if and only if the set $W$ of winning ($\mathcal{P}$- / zero) positions in simplicial Nim on $\Delta$ is given by $W = \left\{\sum_{i \ge 0} 2^i e(A_i) : A_i \in \mathcal{B}\right\}$, where $e(A) \in \{0,1\}^V$ is the characteristic vector of $A$; moreover, when a Nim-basis exists, it is unique (Corollary 2.10, p. 5) and contains every circuit of $\Delta$ (Corollary 2.9, p. 5).
- **Definition 2.5 (p. 4):** Let $F$ be a non-empty face and let $D_i$ be disjoint circuits, with $D = \biguplus_i D_i$, satisfying (i) $F \subseteq D$ and (ii) $F \not\subseteq D - D_i$ for all $i$. Then $\{D_i\}$ is called a *minimal cover of $F$ by circuits*.

Verbatim open questions and conjecture:

1. **Ehrenborg and Steingrímsson (*E-JC* **3**, 1996, #R9, Section 9, p. 31):**

> Perhaps the most intriguing question we have not been able to answer is this:
>
> **Question 9.5** *For each Nim-regular complex $\Delta$ mentioned in this paper, the Nim-basis of $\Delta$ consists of all sets that can be written as disjoint unions of circuits of $\Delta$. We showed this to be the case for binary matroids, but does this property hold in general?*

2. **Reading (*E-JC* **6**, 1999, #R11, Section 1, p. 1):**

> **Question 1.1.** *Does a Nim-basis, if it exists, necessarily consist of the disjoint unions of circuits of the complex?*

3. **Reading (*E-JC* **6**, 1999, #R11, Section 4, p. 7):**

> The obvious question is whether we can carry out similar proofs for complexes of dimension 2 and higher. We conjecture that the answer is "yes," but the complexity of the proof would be astronomical, even for dimension 2.

*(Referring to a higher-dimensional version of Theorem 1.2 asserting that a complex is Nim-regular if and only if its DUOCs form a Nim-basis.)*

4. **Reading (*E-JC* **6**, 1999, #R11, Section 4, p. 8):**

> In light of Lemmas 4.1 and 2.6, Question 1.1 is equivalent to the following:
>
> **Question 4.2.** *Let $\Delta$ be a Nim-regular complex, $F$ a nonempty face, $\{D_i\}$ a minimal cover of $F$ by circuits and $D = \biguplus_i D_i$. Is it necessarily true that $D - F$ is not a DUOC?*

## Verdict Summary

**`NO` (`DISPROVED` in every dimension $d \ge 2$, with exact vertex-count minimality $n = 6$).**

In [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (verified exhaustively in [verify.py](verify.py)) we refute **Question 9.5** (Ehrenborg–Steingrímsson 1996), **Question 1.1** (Reading 1999), **Question 4.2** (Reading 1999), and **Reading's Section 4 Conjecture** via an explicit infinite family of $d$-dimensional simplicial complexes $\Delta_d$ for every integer $d \ge 2$:

- **Minimal counterexample ($d = 2$, $n = 6$ vertices):** Let $V = X \uplus Y$ with $X = \{1, 2, 3\}$ and $Y = \{4, 5, 6\}$, and let $\Delta_2$ consist of all subsets of $V$ of cardinality at most $3$ except $X$ and $Y$ ($40$ faces total: complete $1$-skeleton plus $18$ of the $20$ triangles).
  - The circuits of $\Delta_2$ are $X$, $Y$, and the $9$ subsets of size $4$ having $2$ vertices in $X$ and $2$ vertices in $Y$ ($11$ circuits total).
  - The DUOCs of $\Delta_2$ are these $11$ circuits together with $\emptyset$ and $V = X \uplus Y$ ($13$ DUOCs total).
  - Yet $\Delta_2$ **is Nim-regular** with unique Nim-basis $\mathcal{B}_2 = \{\emptyset\} \cup \mathcal{C}(\Delta_2) = \mathrm{DUOC}(\Delta_2) \setminus \{V\}$ ($12$ elements; $V = \{1, 2, 3, 4, 5, 6\} \notin \mathcal{B}_2$).
  - For the edge $F = \{1, 4\} \in \Delta_2$ and its minimal circuit cover $\{X, Y\}$, $D = X \uplus Y = V$ and $D - F = \{2, 3, 5, 6\}$ **is** a circuit (hence a DUOC), directly answering **Question 4.2** in the negative.
- **General family (Theorem 1):** For every $d \ge 2$, $\Delta_d = \{A \subseteq X \uplus Y : |A| \le d + 1,\; A \notin \{X, Y\}\}$ with $|X| = |Y| = d + 1$ ($2d + 2$ vertices, dimension $d$) is Nim-regular with unique Nim-basis $\mathcal{B}_d = \{\emptyset\} \cup \mathcal{C}(\Delta_d) = \mathrm{DUOC}(\Delta_d) \setminus \{V\}$, refuting Questions 1.1, 4.2, 9.5, and the Section 4 Conjecture in every dimension $d \ge 2$.
- **Exact minimality (Theorem 2):** No counterexample exists on $n \le 5$ vertices (proved completely by hand and independently verified across all $1,654$ downward-closed simplicial complexes with shriekless $1$-skeleton on $1 \le n \le 5$ vertices). Thus $\Delta_2$ on $6$ vertices is strictly vertex-minimal.

## Scope and Non-Claims

- **In scope:** Completely refutes Question 9.5 of Ehrenborg and Steingrímsson (*E-JC* **3**, 1996, #R9, p. 31), Questions 1.1 and 4.2 of Reading (*E-JC* **6**, 1999, #R11, pp. 1, 8), and Reading's Section 4 Conjecture (p. 7) in every dimension $d \ge 2$, and establishes that $n = 6$ is the exact minimum number of vertices of any counterexample.
- **Non-claims:** We do not give a complete excluded-minor characterization of all Nim-regular $2$-dimensional simplicial complexes, nor do we address Ehrenborg and Steingrímsson's other open questions in Section 9 (Questions 9.1–9.4). This is an internally audited written proof backed by exact pure-integer verification in [verify.py](verify.py), not external peer review and not formalized in Lean 4.
