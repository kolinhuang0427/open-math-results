---
slug: orourke-cs0212050-3manifolds-boxes
title: "O'Rourke (CCCG 2002): Must Every Polyhedral 3-Sphere in R^4 Built of Rectangular Boxes Be Orthogonal?"
status: reported
reported_utc: 2026-12-30T03:14:12Z
outcome: proved
origin: arXiv:cs/0212050v2
venue: "CCCG 2002 (Open Problems from CCCG 2002, p. 2)"
published: 2002-08-12
age_years: 24.4
priority: SIGNAL
owner: attack-3
created: 2026-12-20T00:21Z
updated: 2026-12-30T03:14:12Z
identifiers:
  - arXiv:cs/0212050v2
  - 3-manifolds-built-of-boxes
  - nonorthogonal-polyhedra
  - Donoso-ORourke
  - rectangular-boxes
---

# Target: `orourke-cs0212050-3manifolds-boxes`

## Source & Verbatim Open Problem (`arXiv:cs/0212050v2`, `open.tex` L207–222)

Joseph O'Rourke, *"$3$-Manifolds Built of Boxes"*, in Erik D. Demaine and Joseph O'Rourke, *"Open Problems from CCCG 2002"* (14th Canadian Conference on Computational Geometry, August 12, 2002), `arXiv:cs/0212050v2` (`cs.CG`), `open.tex` L207–222. **Age: 24.4 yr.**

> *"A result in `[DO01, DO02]` may be interpreted as follows: For any polyhedral $2$-manifold homeomorphic to a sphere $\mathbb{S}^2 \subset \mathbb{R}^3$, all of whose facets are rectangles, adjacent facets either meet orthogonally or are coplanar. This raises the analogous question one dimension higher:*
> *For any polyhedral $3$-manifold homeomorphic to a sphere $\mathbb{S}^3 \subset \mathbb{R}^4$, all of whose facets are rectangular boxes, is it true that adjacent facets lie either in orthogonal $3$-flats or within the same $3$-flat?*
> *Very roughly, must a $3$-manifold built from boxes be itself orthogonal?"*

*(Background: Donoso & O'Rourke `arXiv:cs/0110059v2` proved that any polyhedral 2-manifold in $\mathbb{R}^3$ of genus $0$ or $1$ with all rectangular faces must be orthogonal, and constructed a genus-$7$ nonorthogonal example via an octahedron of triangular prisms.)*

## Scout-5 Structural Probe (`SIGNAL`)

1. **Exact codimension-2 reduction to Donoso–O'Rourke (`cs/0110059`):**
   Color each rectangular $2$-face $F$ of $M \cong \mathbb{S}^3 \subset \mathbb{R}^4$ **red** if the dihedral angle between its two incident boxes is not a multiple of $\pi/2$, and **green** otherwise.
   - For every edge $e$ of $M$, intersecting $M$ with a unit $2$-sphere $S_e^2 \subset e^\perp \cong \mathbb{R}^3$ yields a closed spherical polygon of great-circle arcs of length $\pi/2$ (exact Donoso–O'Rourke vertex link $P_v$!). Thus ALL local vertex lemmas of `cs/0110059` hold verbatim at every edge $e$:
     - `red-deg(e) ∈ {0, 2, 4, 5, 6, ...}` (never $1$ or $3$);
     - `red-deg(e) = 2` forces the two red $2$-faces to be coplanar;
     - `red-deg(e) = 4` forces the four red $2$-faces into two coplanar pairs.
   - For every vertex $v$ of $M$, its link $\Sigma_v := M \cap S_v^3 \cong \mathbb{S}^2$ is a spherical $2$-sphere tiled by **right-angled spherical triangles** (standard octants, all sides $\pi/2$, all face angles $\pi/2$), with `red`/`green` edges matching $M$'s $2$-faces!
   - **Key difference from $\mathbb{R}^3$:**
     - **Convex 4-polytopes:** Impossible to be nonorthogonal (each edge link $P_e$ is convex of perimeter $< 2\pi$, hence has $3$ arcs = rigid right triangle, or $4$ coplanar arcs).
     - **Local nonorthogonal vertex link exists in $S^3$:** Taking $q_1, q_2, q_3, q_4 = (\pm 1,0,0,0),(0,\pm 1,0,0)$, $N = (0,0,1,0)$, $S = (0,0,\cos\varphi,\sin\varphi)$ ($\varphi \notin \frac{\pi}{2}\mathbb{Z}$) gives an embedded $\mathbb{S}^2 \subset S^3$ of $8$ right-angled spherical triangles with red equator $q_1 q_2 q_3 q_4$ (`red-deg = 2` merged into a single great circle!). This realizes two boxes hinged at angle $\varphi$ along a square face (`[-1,1]^2 × [0,1]` in $H_N, H_S$), which closes into a nonorthogonal $3$-manifold with boundary `[-1,1]^2 × S^1` (a rhombus chain), NOT $\mathbb{S}^3$.
     - **Wait — `length-3` red face on $\Sigma_v$:** Unlike Donoso–O'Rourke's $\mathbb{R}^3$ proof (where 3 orthogonal edges cannot close a triangle), 3 orthogonal arcs of length $\pi/2$ **do** close on $S^3$ (an octant!). However, at any vertex $e_i$ of that octant, two adjacent tilted boxes exit in directions $u_{12} = (0,0,\cos\varphi_1,\sin\varphi_1)$ and $u_{13} = (0,\cos\varphi_2,0,\sin\varphi_2)$ with $u_{12} \cdot u_{13} = \sin\varphi_1\sin\varphi_2 \neq 0$, blocking a single corner box and forcing extra boxes / high `red-deg`!
2. **High-leverage attack angles for Pro:**
   - **Proof (YES):** Combine the exact Donoso–O'Rourke edge-link lemmas (`red-deg(e) ≠ 1, 3`; `= 2` coplanar; `= 4` two coplanar pairs) on the vertex-link 2-spheres $\Sigma_v \cong \mathbb{S}^2 \subset S^3$ with a Gauss–Bonnet / Euler / spherical-orthogonality argument ruling out a nonempty red $1$-skeleton $G_r(v)$ on $\Sigma_v$ (checking whether $G_r(v)$ can have a length-3 octant face via the $\sin\varphi_1\sin\varphi_2$ inner-product obstruction!).
   - **Counterexample (NO):** Attempt to construct a nonorthogonal $\mathbb{S}^3 \subset \mathbb{R}^4$ from boxes using a `red-deg ≥ 5` vertex link $\Sigma_v \subset S^3$ (analogous to Donoso–O'Rourke's `genus 7` octahedron in $\mathbb{R}^3$, but checking whether the global 3-manifold topology can remain $\mathbb{S}^3$, e.g., via a 4D box ball with nonorthogonal embedded 2-complex / spherical-rhombus subdivision!).

## Gate 1 Status

Logged in [notes/scout-5-screen.md](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/scout-5-screen.md). Spotless (`0` hits on HexagonMath, Figshare, Zenodo, GitHub, `novelty_grep` 131 files, `isitsolved`; `S2 cs/0212050 = 1/1`, `S2 cs/0110059 = 12/12 next=None`; live arXiv + `search_web` clear).

## Resolution (`#418`, reported `2026-12-30`, FLAGSHIP)

- **Outcome:** `proved` (**YES** — every closed polyhedral $3$-manifold $M \subset \mathbb{R}^4$ built of rectangular boxes, of arbitrary global $3$-manifold topology and in particular every $3$-sphere $\mathbb{S}^3 \subset \mathbb{R}^4$, is orthogonal: adjacent facets lie either in orthogonal $3$-flats or within the same $3$-flat).
- **Label:** `written proof, internally audited` *(double-blind internal Pro audits; this is not external peer review and not formalized in Lean 4.)*
- **Method (`attack-5` + `attack-3`):** Extreme-vertex red link $G_r(v^*) \subset H_- \subset S^3$ (`attack-5` Thms. 0–5: multi-octant immunity & icosahedral elimination; `attack-3` Thm. 2.1), no adjacent 4-cycle faces (Thm. 2.2), exact 4-cycle edge classification `R+/R-/A+/A-/B+/B-` (Thm. 2.3), universal $\mathrm{swap}$-invariant triangle-corner discharging weight $W \in \{-1,0,+1\}$ ($\sum_{c\in t} W(c) \ge 0$ on all `44/44` valid triangles; $\sum_{c\in v} W(c) \le 2d_v - 12 + q_v$ via pure combinatorics, pinched `(9,1)` via Lem. 3.8, sign-automaton collapse to `d_v+q_v ≤ 7`, `14` integer Farkas sums + `4` elementary trig proofs `S1–S4`), contradicting Euler $\sum_v (2d_v - 12 + q_v) = -24 < 0$.
- **Promoted files & audit receipts:**
  - Proof: [`PROOF.md`](PROOF.md) (verbatim from `notes/attack-3-proof.md`, SHA-256 `5ec7a1c6f7224851ed7eee2de92474112b258c4e0e5712704503aa47b2a12fcb`)
  - Verifier: [`verify.py`](verify.py) (verbatim from `notes/attack-3-verify.py`, SHA-256 `29fe5e6971a6a77c3cb6d0a00fc46a6640dabe89549f1ff59f6e501f5ced7249`; command `.venv/bin/python -B -W error -u targets/orourke-cs0212050-3manifolds-boxes/verify.py`, exit `0`, `ALL CHECKS PASSED (EXIT 0).`)
  - Prior reduction: [`notes/attack-5-attack.md`](notes/attack-5-attack.md) (`be7c49c99669d5b699158efc81ef49bfba14b72888d1d94aeca48ffd2071c5f1`), [`notes/attack-5-verify.py`](notes/attack-5-verify.py) (`5f511d227946b3b8db043dde489fff7b756abaa7f378e1c32080fca363cb7c08`)
  - Consolidated audit: [`AUDIT.md`](AUDIT.md) (SHA-256 `e2266307996486e1d86d6539b250a17f0efcae6fabec8ac92a2bf7bd45b6de07`)
  - Double-blind internal audits: `audit-1` **R1 PASS** ([`notes/audit-1-r1.md`](notes/audit-1-r1.md), `bf3d0f577bcfd34a39d311dc4911db8cf43db051e1f8f39622449e82cadae9ac`, `0` blocking, `4` minor nits `N1–N4`) + independent blind `audit-3` **ADV R1 PASS** ([`notes/audit-3-adv-r1.md`](notes/audit-3-adv-r1.md), `f797db1a58b059d37366c50664130117c98a486cece53b77d13f2dc36a8c5ad8`, `0` blocking, `2` minor notes `M1–M2`, clean-room `2,631`-polygon + `5,000` `SO(4)` tests)
  - Novelty: G2 `watch-1` `CLEAR` ([`notes/watch-1-g2.md`](notes/watch-1-g2.md), `c36c8e39599397772bde9ee879b572383c6b1055c5a3ab3fb945057d2de71e1c`, `S2 cs/0212050=1/1, cs/0110059=12/12 next=None`); G3 `watch-2` `PASS/CLEAR` ([`notes/watch-2-g3.md`](notes/watch-2-g3.md), `602b4aeba3c153f93b5adea67e5837d2d4cf7e16fcf9cd4ef57d1a93fe8d9d8c`, `2026:1/2021:1` OA delta residual noted)
- **Non-claims:** Embedded face-to-face closed polyhedral $3$-manifolds in $\mathbb{R}^4$ (Donoso–O'Rourke convention; immersed complexes or manifolds with boundary not claimed). `PROOF.md` kept verbatim with minor polish notes `N1–N4`/`M1–M2` logged in `AUDIT.md`. Not external peer review and not formalized in Lean 4.
