---
source: "N. R. Aravind, R. B. Sandeep, and Naveen Sivadasan, 'On Polynomial Kernelization of H-free Edge Deletion', arXiv:1407.7156v2 [cs.DS] (Nov 18, 2014), §Concluding Remarks (ed.tex L415–417)"
status: reported
owner: attack-b-2
created: 2026-12-13T07:07:00Z
updated: 2026-12-13T11:19:00Z
identifiers:
  - arXiv:1407.7156v2
  - planar-H-free-edge-deletion
  - polynomial-kernelization
---

# Polynomial Kernelization of $\mathcal{H}$-free Edge Deletion on Planar Graphs (`arXiv:1407.7156v2`)

## Exact Primary-Source Statement (`tools/.arxiv_cache/eprint/1407.7156/ed.tex` L415–417)
> "Our results may give some insight towards a dichotomy theorem on incompressibility of $\textsc{$\mathcal{H}$-free Edge Deletion}$ raised as an open problem in \cite{cai2013incompressibility}.
> We conclude with an open problem:
> does $\textsc{$\mathcal{H}$-free Edge Deletion}$ admit polynomial kernel for planar input graphs?"

## Resolution Summary (`PROOF.md`, `verify.py`)
- **Negative answer (unless $\mathsf{NP} \subseteq \mathsf{coNP}/\mathsf{poly}$):** Even for the **singleton** family $\mathcal{H} = \{H\}$ of the single $28$-vertex, $42$-edge connected planar graph $H := (C_{12} \square K_2) \vee_{\{4, 11\}} (K_3, K_3)$, **Planar $H$-free Edge Deletion** parameterized by $k$ admits **no polynomial kernel** (and no polynomial compression).
- **Method:** Polynomial-time planar OR-cross-composition from $\mathrm{Connected Planar Vertex Cover}$ using triangle-free $3$-connected prism cores $H_0^+ = (C_{12} \square K_2) + \{0, 3\}$ (outer $10$-face $(0,3,4,5,6,7,8,9,10,11)$), exact distance-$5$ automorphism-orbit separation between VC endpoints $\{4, 11\}$ and bottom-arc dual-tree tunneling relays $\{5, 10\}$, pre-lens and tunneling isolation `COPY` bricks giving an exact constant per-instance trigger count $3m - 1$ and airtight $2$-cut core localization (Lemma 7), and planar book reinforcement ($K + 1$ pages per reinforced edge), yielding parameter $K = d + (3m - 1) + k = O(n + \log t)$.
- **Scope disclosure:** Resolves `ed.tex` L415–417 negatively via a single connected non-$2$-connected planar graph $H$; leaves open a full dichotomy over all finite planar families $\mathcal{H}$ (in particular $3$-connected planar $H$, small cycles $C_4, C_5$, and paths $P_4, P_5$).

## Gate 1 Novelty Receipt (`2026-12-13T06:55Z`, refreshed `09:51Z`)
- `origin/main` & `git show origin/main:RESULTS.md`: `0` hits (`1407.7156`, `sandeep`, `sivadasan`, `h-free edge deletion`).
- `tools/novelty_grep.py`: `0` relevant hits across `282` files.
- `tools/isitsolved_watch.py query "1407.7156" "wheel-free"`: `counts={}`.
- `watch/snapshots/hexagonmath/works.json`: `0 / 3,593`.
- Web search (`google_search`, refreshed `09:14Z`): `0` resolutions of planar $\mathcal{H}$-free Edge Deletion kernelization (note `arXiv:2510.14674v2` handles $\mathcal{F}$-*subgraph*-free FPT time, not induced $\mathcal{H}$-free polynomial kernelization).

## Screening Notes (`notes/scout-b-6-c7-prism-bricks.md`)
- Initial `scout-b-6` probe identified the $K_{3,3}$ obstruction for gluing $3$ copies of $3$-connected $C_7 \square K_2$ along a single edge; bypassed here via cut-vertex-attached triangles on $H = (C_{12} \square K_2) \vee_{\{4, 11\}} (K_3, K_3)$ (`AND`-fork has all $3$ pairwise vertex-disjoint terminals on the outer face, and edge lenses replace edges of $G_r$ with $V(G_r)$ an independent set!).
