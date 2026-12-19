---
source: arXiv:1407.7799v4 (Martin Dyer, Leslie Ann Goldberg & David Richerby, Jul 2014 / rev. Jun 2016, "Counting 4x4 Matrix Partitions of Graphs", Discrete Appl. Math. 210:151-162, 2016, doi:10.1016/j.dam.2016.05.001), Conjecture 1 / conjeturetoquote (L446-451, L557-560)
status: reported
owner: attack-b-1
updated: 2026-12-13T10:19:00Z
identifiers: 1407.7799, Dyer, Goldberg, Richerby, matrix partitions, list M-partitions, #P-complete, FP, dichotomy, derectangularising sequence, counterexample
---

# Target: Dichotomy Conjecture for Counting $M$-Partitions of Graphs (`#M-Partitions` vs `#List-M-Partitions`)

## Verbatim Problem Statement

Martin Dyer, Leslie Ann Goldberg, and David Richerby (*Counting $4 \times 4$ Matrix Partitions of Graphs*, `arXiv:1407.7799v4`, Jul 2014 / *DAM* 2016, `doi:10.1016/j.dam.2016.05.001` — **12.4 years open**; `L446–451`, `L557–560`):

> **Definition:** Given a symmetric matrix $M \in \{0, 1, *\}^{D \times D}$, an $M$-partition of an undirected graph $G = (V, E)$ is a function $\sigma : V \to D$ such that no edge maps to $0$ and no non-edge maps to $1$ (`*` imposes no constraint). `#M-Partitions` counts all $M$-partitions of $G$; `#List-M-Partitions` counts those respecting input vertex lists $L_v \subseteq D$.
>
> **Theorem (`GGMRY`):** `#List-M-Partitions` is `#P`-complete if $M$ has an $M$-derectangularising sequence (a sequence $D_1, \dots, D_k \subseteq D$ such that $\{D_1, \dots, D_k\}$ is $M$-purifying — every $M|_{D_i \times D_j}$ avoids $0$ or avoids $1$ — and $H^M_{D_1,D_2} \circ \dots \circ H^M_{D_{k-1},D_k}$ is not rectangular), and in `FP` otherwise.
>
> **Conjecture 1 (`conj:dichotomy` / `conjecturetoquote`):** *"Let $M$ be a symmetric matrix in $\{0, 1, *\}^{D \times D}$. Then `#M-Partitions` and `#List-M-Partitions` have the same complexity."* Equivalently: *"`#M-Partitions` is `#P`-complete if $M$ has a derectangularising sequence, and is in `FP` otherwise."*

## Resolution Summary (`PROOF.md` & `verify.py` — **DISPROVED**)

- **Explicit $8 \times 8$ Counterexample (`Theorem 1`):** Partition $D = T_1 \sqcup T_2 \sqcup T_3$ with $T_1 = \{0, 1\}$, $T_2 = \{2, 3, 4, 5\} \cong T_1 \times T_3$, $T_3 = \{6, 7\}$; set $M|_{T_1 \times T_1} = M|_{T_2 \times T_2} = M|_{T_1 \times T_3} \equiv 0$, $M|_{T_3 \times T_3} \equiv 1$, $M_{a, (\alpha,\gamma)} = *$ iff $a = \alpha$ (else $0$), and $M_{(\alpha,\gamma), c} = *$ iff $\gamma = c$ (else $1$).
- **Part 1 (`#List-M-Partitions` is `#P`-complete):** $(D_1, D_2, D_3) = (\{0, 1\}, \{2, 3, 4\}, \{6, 7\})$ is an $M$-derectangularising sequence ($H^M_{D_1, D_2} \circ H^M_{D_2, D_3} = \{(0, 6), (0, 7), (1, 7)\}$, missing $(1, 6)$); moreover, a direct $1$-to-$1$ parsimonious reduction from `#BIS` yields $Z_M(G_B, L) = \#\mathrm{IS}(B)$ without relying on `GGMRY`.
- **Part 2 (`#M-Partitions` is in `FP`):** Every valid nonempty $C = \sigma^{-1}(T_3)$ forces $G[N_G[v]]$ ($v \in C$) to be a split graph with split clique $C$, allowing self-contained Hammer–Simeone enumeration of a superset $\widehat{\mathcal{C}}(G)$ of size $\le 1 + n^3$ in $O(n^5)$ time (Lemma 2); for each fixed $C$, the product structure of $T_2 \cong T_1 \times T_3$ completely decouples the $\alpha$- and $\gamma$-colorings, yielding an exact $O(n^2)$-time evaluation of $Z_M(G; C)$ via monochromatic and bichromatic $C$-cases (Lemma 3).
- **Explicit Scope Boundaries:** Disproves Conjecture 1 at $|D| = 8$; the minimum counterexample size in $\{5, 6, 7, 8\}$ and a corrected general dichotomy criterion for unlisted `#M-Partitions` are not claimed and remain open.

## Gate 1 Novelty Check (`2026-12-13T09:15Z` & `09:36Z`)

- `origin/main:RESULTS.md`: `0` hits (`1407.7799`, `matrix partition`, `derectangularis`, `richerby`).
- `origin/main` & local `targets/`: `0` hits.
- `tools/novelty_grep.py`: `0` hits across `303` files.
- `watch/snapshots/hexagonmath/works.json` (`3,605` works): `0` hits.
- Crossref DOI `10.1016/j.dam.2016.05.001`: `0` citations!
- Web (`"1407.7799" "matrix partitions"`, `"derectangularising" "matrix partitions"`, `"#M-Partitions" "counterexample"`): `0` resolutions.
