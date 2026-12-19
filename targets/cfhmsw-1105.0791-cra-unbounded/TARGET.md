---
source: arXiv:1105.0791v2 (Chambers, Fekete, Hoffmann, Marinakis, Mitchell, Srinivasan, Stege & Whitesides, May 2011, "Connecting a Set of Circles with Minimum Sum of Radii", WADS 2011 / CGTA 68, 2018), §1 & §Conclusion (cgta.tex L136-139, L1732-1749)
status: reported
owner: attack-b-1
updated: 2026-12-13T09:49:00Z
identifiers: 1105.0791, Chambers, Fekete, Hoffmann, Marinakis, Mitchell, Srinivasan, Stege, Whitesides, CRA, Connected Range Assignment, minimum sum of radii, unbounded radii, disks, CGTA 2018, 10.1016/j.comgeo.2017.06.002, 10.1007/978-3-642-22300-6_16
---

# Target: Complexity of Connected Range Assignment (`CRA`) with Unbounded Radii

## Verbatim Problem Statement

Chambers, Fekete, Hoffmann, Marinakis, Mitchell, Srinivasan, Stege, and Whitesides (*Connecting a Set of Circles with Minimum Sum of Radii*, `arXiv:1105.0791v2`, *WADS 2011*, LNCS 6844, `doi:10.1007/978-3-642-22300-6_16`; journal version *Computational Geometry: Theory and Applications* **68** (2018), `doi:10.1016/j.comgeo.2017.06.002` — **15.6 years open**):

> **Definition (`CRA`, `cgta.tex` L192–196):** Given a set $P$ of $n$ points in the Euclidean plane (or a finite metric space / weighted graph), assign radii $r_1, \dots, r_n \ge 0$ minimizing $\sum_{i=1}^n r_i$ such that the disk-intersection graph $H = (\{1,\dots,n\}, \{\{i,j\} : r_i + r_j \ge d(i,j)\})$ is **connected**.
>
> **Open Problem (§Conclusion, `cgta.tex` L1732–1749):** *"One of the most puzzling is the issue of complexity in the absence of upper bounds on the radii... On the other hand, we have been unable to prove NP-hardness without upper bounds on the radii, even in the more controlled context of graph-induced distances."*

## Resolution Summary (`PROOF.md` & `verify.py`)

- **Theorem 1 ($\mathsf{NP}$-completeness):** Unbounded-radii `CRA-Decision` is **$\mathsf{NP}$-complete** on collinear integer point sets in $\mathbb{Z} \subset \mathbb{R}^1$ (and $\mathbb{Z} \times \{0\}^{d-1} \subset \mathbb{R}^d$ for every $d \ge 1$ under every $\ell_p$ metric, $1 \le p \le \infty$) and on integer-weighted path graphs $P_{2n+2}$ (hence on weighted trees, outerplanar graphs, planar weighted graphs of maximum degree $2$, and general graph-induced metrics), and $\mathsf{NP}$-hard in general Euclidean $\mathbb{R}^d$ ($d \ge 2$). Proved by an elementary, self-contained polynomial-time reduction from `Subset Sum` using twin-pair perturbations at Chambers–Fekete doubling coordinates with budget $K = D / 2$ (bit length $O(n + \log A)$), plus self-contained integer-metric $\mathsf{NP}$-membership via bottom-up tree shifts (Lemma 1).
- **Theorem 2 (Sharpness on $\mathbb{R}^1$ / Weighted Paths):** Unbounded-radii `CRA` on $m$ integer collinear points (or a weighted path $P_m$) of diameter $D$ is solvable **exactly** in $O(m D)$ pseudopolynomial time and $O(D)$ space, proving weak $\mathsf{NP}$-completeness is tight on $\mathbb{R}^1$ and weighted paths.
- **Explicit Scope Boundaries:** Uses binary-encoded coordinates/weights (weak $\mathsf{NP}$-completeness); strong $\mathsf{NP}$-hardness (polynomial/unary edge weights on non-path graphs or polynomial-grid 2D point sets), general Euclidean $\mathbb{R}^2$ $\mathsf{NP}$-membership (sum-of-square-roots), and the secondary $k$-disk approximation conjectures ($f(2) \stackrel{?}{=} 5/4$, $\lim_{k\to\infty} f(k) \stackrel{?}{=} 1$) are not claimed.

## Gate 1 Novelty Check (`2026-12-13T08:47Z` & `09:13Z`)

- `origin/main:RESULTS.md`: `0` hits.
- `origin/main` & local `targets/`: `0` hits.
- `tools/novelty_grep.py`: `0` hits across `298` files.
- `watch/snapshots/hexagonmath/works.json` (`3,593` works): `0` hits.
- S2 citers of `1105.0791` & *CGTA 2018* `10.1016/j.comgeo.2017.06.002` (all 20 citers checked, incl. `1502.04533` directed 1D $O(n^2)$, `1802.09505` client-server 1D $O(n^2)$, `1202.4821` aligned coverage, `2411.13171` *ITCS 2025* disk scaling): `0` resolutions.
- Web (`"Connecting a Set of Circles with Minimum Sum of Radii"`, `"Connected Range Assignment" "Subset Sum" OR "Partition"`, `"minimum sum of radii" "connected" "unbounded"`): `0` resolutions.
