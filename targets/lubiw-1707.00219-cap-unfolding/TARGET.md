---
title: "Edge-Unfolding Shallow Acutely Triangulated Convex Caps via Angle-Monotone Forests"
source: "arXiv:1707.00219v1 / CCCG 2017"
status: reported
owner: scout-11
updated: 2026-12-31T12:59:00Z
identifiers:
  - "arXiv:1707.00219"
  - "arXiv:1707.00219v1"
  - "Angle-monotone Paths in Non-obtuse Triangulations"
  - "convex cap"
  - "radially monotone"
  - "Lubiw"
  - "O'Rourke"
---

# Edge-Unfolding Shallow Acutely Triangulated Convex Caps via Angle-Monotone Forests

## Primary Statement (Verbatim)

From Anna Lubiw and Joseph O'Rourke, *Angle-monotone Paths in Non-obtuse Triangulations*, `arXiv:1707.00219v1` (2017-07-01, `cs.CG,cs.DM`; *CCCG 2017*), §5 *Unfolding* (`AngMono.tex`, lines 777–781):

> "**Conjecture.** For an acutely triangulated convex cap $C$ with sufficiently small $\Phi$ bounding face normals, the spanning forest $\mathcal{F}_\bot$ resulting from Algorithm 1 lifts to a cut forest $\mathcal{F}$ that edge-unfolds $C$ without overlap."

### Definitions (from `AngMono.tex`, lines 609–776)

- A *convex cap* $C$ of angle $\Phi$ is $C = P \cap H$ where $P$ is a convex polyhedron, $H$ is an upper halfspace with horizontal bounding plane, and every face normal of $C$ makes angle $\phi(f) \le \Phi < 90^\circ$ with the $z$-axis (so the orthogonal projection $C_\bot$ onto the $xy$-plane is one-to-one).
- $C$ is *acutely triangulated* if every angle of every triangular face is strictly acute.
- Algorithm 1 (`AngMono.tex`, lines 639–689) constructs a boundary-rooted spanning forest $\mathcal{F}_\bot$ of $C_\bot$ (assuming $\Phi$ small enough that $C_\bot$ is non-obtuse by Lemma `AngleProjection`) composed of $90^\circ$ angle-monotone trees in each quadrant $Q_j$ rooted on the $x$- and $y$-axes.
- **Note on quantifier:** "sufficiently small $\Phi$" — be careful whether $\Phi$ depends only on $\alpha_{\max}$ (the max face angle of $C$, as in lines 760–775) or on the entire cap $C$ (and check `o-ucprm-16` / `arXiv:1607.07421v2`, *Unfolding Convex Polyhedra via Radially Monotone Cut Trees*).

## Gate 1 Novelty Receipt (`2026-12-30T15:04Z`)

- `targets/` check: `NO_COLLISIONS`.
- `tools/novelty_grep.py 1707.00219`: `0` lines across `0/1199` snapshot files.
- `tools/isitsolved_watch.py query 1707.00219 "convex cap"`: `1707.00219` returned `counts={}`. `"convex cap"` hit `IIS-C-1810` / report `42193d96f705` (*Dürer's conjecture is false*, a 276-vertex general convex polyhedron with no edge unfolding — does **not** settle shallow acutely triangulated convex caps, nor Algorithm 1 specifically).
- `tools/arxiv_fetch.py query --id-list 1707.00219`: latest version is `1707.00219v1` (`2017-07-01`, `cs.CG,cs.DM`).
- `search_web`: confirmed no resolution of Algorithm 1's convex cap unfolding conjecture found in 2018–2026 (only cites alongside `1707.01006` / `1607.07421`).
- **Residuals:** `gh` hit global HTTP 403 rate limit on `1707.00219` check against `lefttosolve2`/`zushi` (must re-check when unthrottled before investing attack time!); `OpenAlex filter=cites:` skipped (429 until `2026-12-31T04:40Z`); `CCCG 2017` VoR PDF / `CrossRef` citation count pending (checking separately).

## Resolution (`reported`, promoted to `RESULTS.md`)
- **DISPROVED for every $\Phi > 0$** (58-vertex, 94-triangle strictly acute cap $C(\varepsilon)$ with $\Phi(\varepsilon) \le \arctan(130\varepsilon) \to 0^+$ yielding strict positive-area overlap under literal Algorithm 1; framed alongside O'Rourke *SoCG 2018* `doi:10.4230/LIPIcs.SoCG.2018.64`, **99**:64:1–64:14) in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md); AST-strict zero-float [`verify.py`](verify.py) (`RC=0`, `ALL 7 EXACT INTEGER CHECKS PASSED`); first-pass blind cross-model audit [`AUDIT.md`](AUDIT.md) (`PASS`, incl. open-wedge `< 90°` robustness check); independent Gate 3 [`notes/novelty-g3-watch-1-20261231.md`](notes/novelty-g3-watch-1-20261231.md) (`G3_PASS`).
