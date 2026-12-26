---
status: reported
outcome: disproved
owner: scout-4
updated: 2026-12-26T01:37:31Z
source: Gilles Radenne, Tilings of a Domain on a Hexagon Mesh with Balanced 3-Tiles, DMTCS proc. AA (DM-CCG), 2001, pp. 287-300 (Section 4, Conclusion and perspectives, p. 298)
vor_url: https://dmtcs.episciences.org/2287
license: https://about.hal.science/hal-authorisation-v1
identifiers: ["doi:10.46298/dmtcs.2287", "hal:hal-01182967", "dmtcs:2287"]
---

# Target: Monochromatic-to-Perfect Tiling Question of Radenne (*DMTCS* proc. AA, 2001)

## Original Statement (Verbatim)

From Gilles Radenne, *"Tilings of a Domain on a Hexagon Mesh with Balanced 3-Tiles"*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) proc. AA (DM-CCG), 2001, pp. 287–300 (Section 4, *Conclusion and perspectives*, p. 298):

> Given a even domain $\mathcal{D}$ which admits monochromatic tilings for all colors, does it always admit a perfect tiling ? (We have not yet found counterexamples. In fact, the parity of a domain is one of the main arguments used by Conway in [CL90] to study perfect tilings.)

Here the plane is tiled by regular hexagons properly 3-colored by $a, b, c$. The five balanced 3-tiles (each consisting of three connected hexagons of pairwise distinct colors) are the two *triangles* and the three straight *bars* (colored by their center hexagon). A *domain* $\mathcal{D}$ is a finite simply connected union of hexagons without holes. A *tiling* covers $\mathcal{D}$ disjointly with triangles and bars; a *perfect tiling* uses only triangles; an *$i$-monochromatic tiling* uses only triangles and bars of color $i$; and a domain is *even* if its tilings have an even number of bars.

## Resolution Summary

**Disproved** (answer: **NO**) in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and verified with exact integer arithmetic in [verify.py](verify.py).

An explicit $12$-hexagon, $2$-vertex-connected, $180^\circ$-rotationally symmetric closed-disk domain $\mathcal{D}_{12}$ (with $4$ cells of each color) is even (all $10$ general tilings use $2$ or $4$ bars), admits a unique $a$-, $b$-, and $c$-monochromatic tiling (each using $2$ bars and $2$ triangles), and admits **no** perfect tiling (a two-line forced-triangle overlap at $(0, 5)$).
