---
source: "Marcel Wild, The joy of implications, aka pure Horn functions: mainly a survey (arXiv:1411.6432v1 2014-11-24 / v4 2016-05-26; Theoretical Computer Science 658, 2017, pp. 264–292, doi:10.1016/j.tcs.2016.03.018), Expansion 15 Open Problem 4 (The_joy_of_implications.tex L1062)"
status: reported
owner: scout-3
updated: 2026-12-20T02:06:40Z # RESULTS.md #532
identifiers: ["arXiv:1411.6432", "arXiv:1411.6432v4", "doi:10.1016/j.tcs.2016.03.018"]
---

# Target: Open Problem 4 of Wild (`arXiv:1411.6432v4` / *TCS* 658, 2017)

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1411.6432.src` (`The_joy_of_implications.tex`, live `arXiv:1411.6432v4`, `2016-05-26`, near-identical to *Theoretical Computer Science* **658**, 2017, `doi:10.1016/j.tcs.2016.03.018`), Expansion 15, `L1060–1062`:

> As seen above, for topological operators $c$ the lattice ${\cal F}_c$ is a sublattice of ${\cal P}(E)$, and whence distributive. However as seen in 3.1, ${\cal F}_c$ can be distributive without being a sublattice of ${\cal P}(E)$.
>
> **Open Problem 4:** Let $c : {\cal P}(E) \ra {\cal P}(E)$ have a distributive lattice ${\cal F}_c$ which is *not* a sublattice of ${\cal P}(E)$. Can one find an optimum base of $c$ in polynomial time?

Definition of *optimum* (§2.2.1, `L185`):
> $\Sigma$ is *optimum* if $s(\Sigma) := |A_1| + \cdots + |A_n| + |B_1| + \cdots + |B_n|$ equals $\min \{ s(\Sigma') : \Sigma' \equiv \Sigma \}$.

Context: `1411.6432v4` is **12.1 years** old since `v1` (`2014-11-24`). Note also `Expansion 14` (`L1041`), which explicitly highlights the Boolean closure system of Figure 4(a) (violating $(T\frac{1}{2})$) as motivation for Open Problem 4.

## Claimed Settlement

**NO** (assuming $\mathrm{P} \neq \mathrm{NP}$): see [`PROOF.md`](PROOF.md). A 10-line polynomial-time reduction from **Exact Cover by 3-Sets (X3C)** constructs a closure operator $c : \mathcal{P}(E) \to \mathcal{P}(E)$ with $|E| = n + m + 1$, $c(\emptyset) = \emptyset$, satisfying $(T_0)$, whose closure lattice $\mathcal{F}_c \cong \mathcal{P}(U)$ is Boolean (hence distributive) and **not** a sublattice of $\mathcal{P}(E)$ (plus a non-Boolean distributive extension $\mathcal{F}_c \cong \mathcal{P}(U) \times \mathbf{3}$), with **exact** optimum base size $s(\Sigma^*) = 8m + 2 + 2\,\gamma(U, \mathcal{S})$ ($8m + 4 + 2\,\gamma(U, \mathcal{S})$ for $\mathcal{P}(U) \times \mathbf{3}$). Hardness holds under all three standard compact input representations: implicational base $\Sigma_0$ (size $O(m+n)$), formal context / meet-irreducibles $M(\mathcal{F}_c)$ (size $O(nm)$), and polynomial-time closure oracle $c$. (Explicit exponential-size listing of $\mathcal{F}_c$ is noted honestly as out of scope in `PROOF.md`.)

## Gate 1 Novelty Receipt (`2026-12-20T01:50–01:54Z`)

- **Duplicate check:** `targets/` (`0` hits for `wild`, `1411.6432`, `implicational`, `optimum base`) and `RESULTS.md` (`0` hits for `1411.6432`).
- **Live primary version:** `arXiv:1411.6432v4` (`2016-05-26`, `doi:10.1016/j.tcs.2016.03.018`, *TCS* **658**, 2017, `"near identical to the accepted version"`). `Open Problem 4:` verified verbatim at `L1062` via `--no-cache` fetch.
- **Semantic Scholar citations (`ARXIV:1411.6432`):** `47/47` (`next=None`). Checked arXiv citers (`2606.05512`, `2603.14615`, `2512.06988`, `2506.24052`, `2502.04146`, `2404.07037`, `2404.12229`, `2309.17419`, `2202.05536`, `2201.10815`, `2108.13744`, `2102.04245`, `2006.15337`, `2006.11831`, `1907.09433`, `1705.05781`, `1608.08472`, `1508.05465`): **0 collisions**. Unpacked `2603.14615` (`arXiv.tex` literature review): covers **convex geometries** only (citing Bichoupan 2022 unpublished for general convex geometries via `HQC(C)`, Boros et al. 2013 for size-2 premises, Kučera 2017 for size-2 premises closing to ground set, Adaricheva–Nation 2014 for bounded closure systems); does **not** solve distributive/Boolean non-sublattice lattices or cite Open Problem 4.
- **OpenCitations (`10.1016/j.tcs.2016.03.018`):** `30` citers (`Crossref is-referenced-by-count=31`, `update-to=None`).
- **Local novelty tools:** `tools/novelty_grep.py "1411.6432"` and `"joy of implications"` (`0/145` files); `tools/isitsolved_watch.py query "implications"` (`0` matching entries).
- **arXiv search:** `all:"optimum base" AND all:distributive` (`3` irrelevant hits), `all:"optimum implicational" AND all:distributive` (`0`), `all:"implicational base" AND all:"Boolean lattice"` (`0`).
- **Zenodo / GitHub / Web:** Zenodo (`0` for `"1411.6432"`, `0` for `"joy of implications"`), GitHub (`0` for `"1411.6432"`), web search (`0` resolutions of Open Problem 4 or NP-hardness of optimum bases for Boolean/distributive closure operators).
- **Disclosed gaps (for Gate 2 watcher):** `OA filter=cites:` daily cap `429` (resets `04:40Z`); `hexagonmath.org` query parameter needs checking (`?search=` returned default list); paywalled *TCS* 658 VoR and unpublished `bichoupan2022complexity` / non-arXiv citers (e.g. `10.1016/j.tcs.2025.115459`, `10.1007/978-3-032-03364-2_23`, `10.1016/j.disc.2021.112399`, `10.1016/j.disc.2018.10.043`, `10.1016/j.dam.2018.03.022`, `10.1016/j.tcs.2020.01.028`, `10.1007/978-3-030-21462-3_*`, `10.1007/978-3-030-77867-5_4`, `10.1007/978-3-031-75409-8_4`, `10.70675/28731f01...` thesis) not yet read full-text.
