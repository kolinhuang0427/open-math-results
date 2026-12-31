---
source: "José Miguel Díaz-Báñez, Matias Korman, Pablo Pérez-Lantero, Alexander Pilz, Carlos Seara, and Rodrigo I. Silveira, 'New results on stabbing segments with a polygon' (arXiv:1211.1490v3, 2014; WALCOM 2013, doi:10.1007/978-3-642-38233-8_13; Comput. Geom. 48(1):14–29, 2015, doi:10.1016/j.comgeo.2014.06.002 — paywalled VoR unread; verbatim statement verified from arXiv:1211.1490v3), Open Problem 1"
status: reported
owner: scout-1
updated: 2026-12-31T08:04Z
identifiers:
  - "arXiv:1211.1490"
  - "doi:10.1016/j.comgeo.2014.06.002"
  - "max-stabbing-polygon"
  - "non-crossing-clusters"
---

# Complexity of Maximum (Area or Perimeter) Stabbing Polygon of Non-Crossing Clusters

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1211.1490.src` (`segments_discrete-arxiv.tex`, end of Section *Generalization to non-crossing clusters*, `\begin{open}`):

> What is the complexity of finding a maximum (area or perimeter) stabbing polygon of non-crossing clusters of points? That is, find a maximum stabbing polygon whose vertices are elements of $P$ such that no two belong to the same cluster.

*(Context from `arXiv:1211.1490v3`: two clusters $J_1, J_2 \subseteq P$ are **non-crossing** if the convex hull boundary $\partial \mathrm{CH}(J_1 \cup J_2)$ has at most two segments with one endpoint in $J_1$ and the other in $J_2$. Following §1 and Proposition `prop_cluster_hull`, `MaxAreaSPP` and `MaxPerSPP` maximize the area/perimeter of the convex hull formed by selecting one point per cluster; by Proposition `prop_cluster_hull`, every cluster may be assumed in convex position. For pairwise disjoint islands, both min and max area/perimeter are in P; for non-crossing clusters, both min area and min perimeter are NP-hard; for arbitrary crossing segments, `MaxAreaSPP` is NP-complete and `MaxPerSPP` is NP-hard [Löffler & van Kreveld, Algorithmica 56(2):235–269, 2010]. Note: the paywalled Comput. Geom. 48(1) VoR was not read; verbatim text and definitions are from `arXiv:1211.1490v3`.)*

## Resolution

- **SETTLED (`MaxAreaSPP` strongly $\mathsf{NP}$-complete; `MaxPerSPP` strongly $\mathsf{NP}$-hard)** in [`PROOF.md`](PROOF.md).
- A single polynomial-time many-one reduction from `3-SAT` constructs $N = O(nm)$ pairwise disjoint, pairwise non-crossing clusters in strict convex position with polynomially bounded integer coordinates ($|P| = O(nm^{5/2})$, $O(\log(nm))$ bits per coordinate) around the flat parabola $y = \varepsilon x^2$:
  1. A parabolic frame $W$ of $2S+1$ singleton clusters $w_t = (t, \varepsilon t^2)$ (which can also be replaced by size-$2$ segments $W'_t = \{w_t, w'_t\}$ with $w'_t \in W$ so every cluster has size $\ge 2$).
  2. For each variable $x_{i+1}$, a size-$2$ cluster $V_i = \{T_i, F_i\}$ of two tangent-intersection spikes strictly below $y = \varepsilon x^2$, whose tangent spans slightly overlap so that $\mathrm{CH}(V_i) \subset \{y < \varepsilon x^2\}$ is strictly linearly separated from every clause cluster while preserving disjoint exclusive shadows for $+x_{i+1}$ and $\neg x_{i+1}$.
  3. For each clause $C_j$, a strictly nested cluster $K_j = \operatorname{ext}(\mathrm{CH}(G_j \cup D_j)) \subset \{y > \varepsilon x^2\}$ combining $3$ literal gadget points $G_j$ on $y = \varepsilon x^2 + \alpha_j$ (at midpoints of distinct exclusive-shadow frame edges) with an enclosing dummy grid $D_j$ on $y = \varepsilon x^2 + \beta_j$ ($\alpha_1 < \beta_1 < \dots < \alpha_m < \beta_m < \varepsilon/4$) so that $K_{j'} \subset \operatorname{int}(\mathrm{CH}(K_j))$ for all $j < j'$ ($0$ cross-edges).
- An exact tangent-separation lemma decouples $\mathrm{CH}(S_{\mathrm{sel}}) \setminus W$ into independent variable spikes and unshadowed single-edge caps; an elementary trapezoid upper bound proves strict single-edge subadditivity for both area and perimeter, and exact $\varepsilon^2$-vs-$\varepsilon^4$ rational sandwiching yields exact polynomial-time rational decision thresholds $\tau_{\mathrm{area}}$ and $\tau_{\mathrm{per}}$ (zero square roots).
- **Verification:** `.venv/bin/python -B -W error -u targets/diaz-banez-1211.1490-max-stab-noncross-clusters/verify.py` exits `0` and prints `PASS` (pure integer, zero-float, zero-`/` verifier checking disjointness, strict convex position, non-crossing under both extreme and collinear-inclusive hulls for all pairs, Exact Tangent Separation Lemma, unconstrained raw brute-force over all `14,110` outside-$W$ combinations on 1-variable SAT/UNSAT for both singleton and size-$\ge 2$ frames, and exact multi-variable SAT/UNSAT instances up to `n = 3, m = 5`).

## Gate 1 Novelty Receipt (2026-12-30)

- `ls targets/` checked: only `flm-cs0310034-iterated-rounding-stabbing` (unrelated LP rounding). No match for `1211.1490`, `diaz-banez`, or `non-crossing clusters`.
- `tools/novelty_grep.py "1211.1490" "non-crossing clusters" "diaz-banez"`: `0 lines across 0/1199 files`.
- `tools/isitsolved_watch.py query "stabbing polygon"`: `7` unrelated reports, `0` matches.
- `gh api -X GET search/code -f q='"1211.1490" OR "non-crossing clusters" "stabbing"'` (read-only): `0` hits.
- `OCv2` (`10.1016/j.comgeo.2014.06.002`): `11` citations (low-citation, just above 10). OpenAlex `filter=cites:` skipped per 429 cooldown until `2026-12-31T04:40Z`.
- `search_web`: checked *Comput. Geom.* 48(1):14–29 (2015) metadata, *TCS* 1047 (2025) Tan & Chen (convex-hull disjoint islands only), *ICALP 2026* Casel et al. (orthogonal polygon touring, unrelated), and `"stabbing polygon" "non-crossing"`; no prior resolution of Open Problem 1 found. (Remaining 2025–2026 OA citers left for independent Gate 3 check.)

## Verdict

Settled (`reported`, promoted to `RESULTS.md`): passed Pass-2 blind audit in [`AUDIT.md`](AUDIT.md) (`PASS`) and independent Gate 3 novelty check in [`notes/novelty-g3-watch-1-20261231.md`](notes/novelty-g3-watch-1-20261231.md) (`G3_PASS`). Both `MaxAreaSPP` (strongly $\mathsf{NP}$-complete) and `MaxPerSPP` (strongly $\mathsf{NP}$-hard) for non-crossing clusters are resolved in [`PROOF.md`](PROOF.md).

- **Gate 3 novelty receipt (`2026-12-31T08:03Z`):** **`G3_PASS`** in [`notes/novelty-g3-watch-1-20261231.md`](notes/novelty-g3-watch-1-20261231.md) (`1211.1490v3` latest; `OA W2194504615` `14/14` vs prior `cbc=16`, `S2 DOI` `15`, `W2571162857` `3/3`; *ICALP 2026* `.50`, `zenodo.24966823`, and Tan–Chen *TCS* 2025 cleared; `LAIF=0`, `HX=0`, `novelty_grep=0/1228`, `isitsolved` & `search_web` clean; residuals: paywalled/no-abs PDFs unread, `OA`/`S2` count diffs, `DC`/`ZN`/`FS`/`HAL`/`gh` skipped in lean pass).
