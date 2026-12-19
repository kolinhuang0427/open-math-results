---
source: "Marcus Schaefer and Christopher Umans, 'Completeness in the Polynomial-Time Hierarchy: A Compendium' (2002/2008, phcom.pdf), Open Problem [*O9] (p. 30); introduced in Alon, Grytczuk, Hauszczak, and Riordan, Random Structures & Algorithms 21(3-4):336-346, 2002"
status: reported
owner: coordinator
updated: 2026-12-18T05:17:00Z
identifiers:
  - phcom
  - O9
  - Thue chromatic number
  - nonrepetitive vertex coloring
  - Sigma_2^p
  - Alon-Grytczuk-Hauszczak-Riordan
---

# `phcom-o9-thue-chromatic` — Thue Chromatic Number (`[*O9]`)

## Source & Verbatim Open Problem (`phcom.pdf`, p. 30)

- **Primary references:**
  - N. Alon, J. Grytczuk, M. Hałuszczak, and O. Riordan, *"Nonrepetitive colorings of graphs"*, *Random Structures & Algorithms* 21(3–4):336–346, 2002.
  - M. Schaefer and C. Umans, *"Completeness in the Polynomial-Time Hierarchy: A Compendium"* (`2002/2008`), Open Problem **`[*O9]`** (p. 30).
  - D. Marx and M. Schaefer, *"The complexity of nonrepetitive coloring"*, *Discrete Appl. Math.* 157(1):13–18, 2009 (given a 4-coloring, deciding non-repetitiveness is $\mathsf{coNP}$-complete).
  - F. Manin, *"The complexity of nonrepetitive edge coloring"*, `arXiv:0709.4497` (Dec 2007) — solves the *edge* analogue **`[*GT22]` `THUE NUMBER`** ($\Sigma_2^p$-complete), leaving vertex `[*O9]` open!
- **Age:** **24 years** (2002–2026).
- **Verbatim Statement (`phcom.pdf`, p. 30):**
  > **`[*O9]` THUE CHROMATIC NUMBER**
  >
  > **Given:** A graph $G = (V, E)$, integer $k$. A word $w$ is square-free (or non-repetitive) if there are no $u, v, w$ such that $w = uvvw$ (with $v$ not the empty word). A non-repetitive $k$-(vertex) coloring of $G$ is a $k$-coloring of $G$ such that for any path in $G$, the sequence of colors along the path is square-free. The smallest $k$ such that $G$ has a non-repetitive $k$-coloring is called the Thue chromatic number of $G$.
  >
  > **Question:** Is the Thue chromatic number of $G$ at most $k$?
  >
  > **Comments:** In $\Sigma_2^p$. Given a 4-coloring of a graph, it is $\mathsf{coNP}$-complete to decide whether it is non-repetitive [53].

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-13T00:54Z`
- **Local repo / snapshots:** `tools/novelty_grep.py "thue chromatic" "nonrepetitive coloring"` → **0 lines across 0/697 files**.
- **`isitsolved.com`:** 0 hits on Thue chromatic number.
- **Web search (2002–2026):** David R. Wood's dynamic survey (`e-JC DS24`, 2021) lists only Marx–Schaefer (2009) on complexity; no $\Sigma_2^p$-completeness (or even $\mathsf{NP}$-hardness!) proof for `[*O9]` found.

## Initial Structural Findings (for `@triage` / `@attack`)

1. **Direct path from Manin (2007) (`arXiv:0709.4497`, `[*GT22]`):**
   - Manin's Theorems 1–3 (`nonrepetitive.tex` L229–394) establish $\Sigma_2^p$-completeness of *restricted* (list) non-repetitive edge-coloring via a snout + variable + clause graph with max degree $3$ and color multiplicity $\le 4$; the same construction adapts directly to *list* non-repetitive vertex coloring.
   - To drop lists in vertex coloring, Manin's `Q^s` clique + `Z_2^m` edge coloring + 7-hypercube edge gadget (`E^e, C^i, N^i, P^i`) needs a **vertex-coloring analogue**:
     - Direct line-graph reduction $L(H)$ fails because a `Z_2^m`-colored $K_{2^m}$ contains $P_4$s in $L(K_{2^m})$ of pattern `a b a b` (edges `(0,a)-(0,b)-(b,a^b)-(a^b,a)`!).
     - Direct $K_{k-1}$ attachment to vertices $v \in V(H)$ fails because $v_1 - q - v_2$ shortcuts through $K_{k-1}$, and attaching $K_{k+1} - e$ directly to a vertex of degree $\ge 1$ creates a `P_4 = a b a b` with any neighbor of $v$ in $H$.
     - Attaching a single private $K_r$ plume to each vertex of $K_M$ ($k = M + r$) allows cyclic color-stealing (`L_0={1,3}, L_1={2,3}, L_2={0,3}` has no square in $K_3$ with $K_2$-plumes).
2. **Promising attack angle:** Design a vertex-coloring analogue of Manin's **hypercube/group-colored consistency gadget** (e.g., distance-2 or distance-3 attachment of a uniquely vertex-nonrepetitively $c$-colorable gadget, or using fixed $k = O(1)$ with Marx–Schaefer's 4-coloring construction!) to eliminate lists and prove `[*O9]` is $\Sigma_2^p$-complete. Marked `screened`.
