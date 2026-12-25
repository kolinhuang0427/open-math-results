---
status: reported
owner: scout-3
outcome: proved
source: "Chris Worman and Boting Yang, 'On the tileability of polygons with colored dominoes', Discrete Mathematics and Theoretical Computer Science (DMTCS) 9:1 (2007), pp. 107-126"
identifiers:
  - "doi:10.46298/dmtcs.388"
  - "hal-00966510"
doi: "10.46298/dmtcs.388"
vor_url: "https://dmtcs.episciences.org/388"
vor_pdf_url: "https://dmtcs.episciences.org/388/pdf"
license: "HAL Authorisation v1 / © 2007 DMTCS (Diamond Open Access)"
updated: "2026-12-25T22:29:30Z"
---

# Open Problem — Layout Polygons Requiring at Most Three Colors (`dmtcs.388`, §6)

## Primary Source Statement (Verbatim)

From Worman & Yang, *On the tileability of polygons with colored dominoes*, *Discrete Mathematics and Theoretical Computer Science* **9:1** (2007), pp. 107–126 (received September 12th, 2006; accepted February 21st, 2007; `doi:10.46298/dmtcs.388`, `hal-00966510v1`), **§6 Open Problems**, p. 124 (PDF p. 18):

> "We have characterized the so-called chromatic number, denote $\chi(P)$, of layout polygons, which is the minimum number of colors needed in a colored domino tiling. We showed that for each $k$-tileable simple layout polygon $P$, $\chi(P) = 2$, for $k \ge 2$. For each $k$-tileable non-simple layout polygon $P$, we showed that $\chi(P) \le 4$, for $k \ge 2$. We also showed that this bound is tight in the sense that there exists a non-simple layout polygon $P$ such that $\chi(P) = 4$. We are interested in characterizing those layout polygons that require at most three colors in any $k$-tiling for $k \ge 2$. Also, we are interested in the computational complexity of tiling such layout polygons."

## Definitions (from §2–§3, pp. 108–111)

- A **layout polygon** $P$ is a finite orthogonal polygon with integer coordinates, represented by the adjacency list of its unit grid squares $\rho(P)$. Two squares are adjacent if they share a unit edge.
- A **colored domino** is a rotatable $2 \times 1$ rectangle of two colored unit squares (*faces*). A **twin** is a monochromatic domino. For $k \ge 2$, $D_k$ is the set of $\binom{k}{2}$ non-twin dominoes over $k$ colors.
- A **$k$-tiling** of $P$ is a covering of $\rho(P)$ by non-overlapping dominoes from $D_k$ such that adjacent faces of dominoes share the same color. $P$ is **$k$-tileable** if it admits a $k$-tiling; **`TWINLESS TILING`** asks whether $P$ is $k$-tileable for some $k \ge 2$.
- For a $k$-tileable polygon $P$, $\chi(P) := \min\{k \ge 2 : P \text{ is } k\text{-tileable}\} \in \{2, 3, 4\}$ (Theorem 3.7).
- Let $\mathcal{C}_{\le 3}^{\forall}$ be the class of layout polygons $P$ such that **every** twin-free perfect matching $M$ of $\rho(P)$ admits a $3$-coloring (i.e., every $k$-tiling of $P$, for any $k \ge 2$, can be recolored using at most $3$ colors). Let $\mathcal{C}_{\le 3}^{\exists}$ be the class of layout polygons $P$ satisfying ($P$ is $k$-tileable $\Rightarrow \chi(P) \le 3$). Clearly $\mathcal{C}_{\le 3}^{\forall} \subseteq \mathcal{C}_{\le 3}^{\exists}$.

## Main Results ([PROOF.md](PROOF.md))

1. **Theorem 1 (Complexity of Tiling — Exact Resolution of Question 2):** `TWINLESS TILING` is **`NP`-complete** even when restricted to connected non-simple layout polygons $P \in \mathcal{C}_{\le 3}^{\forall}$ (and hence also on $\mathcal{C}_{\le 3}^{\exists}$). Moreover, the same holds if every YES-instance is required to have $\chi(P) = 3$ strictly (by attaching a single constant-size `CLAUSE(a, a, H_FORCED)` witness tapped from an edge wire `a` so the polygon stays connected, yielding `(H,H,H)` or `(V,V,H)`).
2. **Theorem 2 (Complexity of Recognizing $\chi(P) \le 3$ — Negative Resolution of Question 1):** Given a connected non-simple layout polygon $P$ **guaranteed to be $4$-tileable** (so $\chi(P) \in \{2, 3, 4\}$), deciding whether $\chi(P) \le 3$ (equivalently, whether $P$ admits a $3$-tiling) is **`NP`-complete**, and deciding whether $\chi(P) = 4$ is **`coNP`-complete**. Consequently, no polynomial-time characterization of layout polygons with $\chi(P) \le 3$ exists unless `P = NP`.

## Scope and Non-Claims

- Both theorems are completely self-contained and verified against explicit finite grid coordinate sets via [verify.py](verify.py) (pure integer arithmetic, zero external figures relied upon).
- **Regarding Question 1's wording ("characterizing those layout polygons that require at most three colors in any $k$-tiling for $k \ge 2$"):** Theorem 2 rules out a polynomial-time characterization (assuming `P ≠ NP`) for the chromatic-number class $\{P \text{ } k\text{-tileable} : \chi(P) \le 3\}$. We do **not** give a structural forbidden-configuration list (none can be poly-time recognizable if `P ≠ NP`), and we do **not** settle whether the literal universal-quantifier membership problem "$P \in \mathcal{C}_{\le 3}^{\forall}$?" is `coNP`-complete or `Π_2^p`-complete (it sits in `Π_2^p` and our construction uses `K_4` triggers only on `χ(P) ≤ 3`).
- For Question 2 ("the computational complexity of tiling such layout polygons"), Theorem 1 establishes exact `NP`-completeness of `TWINLESS TILING` under **both** quantifier readings ($\mathcal{C}_{\le 3}^{\forall}$ and $\mathcal{C}_{\le 3}^{\exists}$), and Theorem 2 establishes exact `NP`-completeness of finding/deciding a $3$-tiling even on promised $4$-tileable polygons. We do not address the `TFNP` search complexity of producing a $3$-tiling when promised that $P$ is $3$-tileable.
- Standard `PLANAR 3,4SAT` (Jansen–Müller 1995; Lichtenstein 1982, cited as [12], [15] in `dmtcs.388`) and linear-time $O(n) \times O(n)$ planar orthogonal grid drawings (Biedl–Kant 1998, cited as [6] in `dmtcs.388`) are invoked as standard black boxes.
