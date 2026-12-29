# Eppstein (2016) — Are D3-Reducible Graphs Rectangle Intersection Graphs?

- **Status:** reported
- **Reported (UTC):** 2026-12-29T03:36:52Z
- **Outcome:** proved
- **Age:** `10.5y` (VoR published June 2016; OJS `DC.Date.created/issued` 2016-02-01, `10.9y`; submitted Nov. 2015, `11.1y`; `arXiv:1502.05334v2` 2016-05-30, `10.58y`; `arXiv:1502.05334v1` 2015-02-18, `11.86y`)
- **Source:** David Eppstein, *"Simple Recognition of Halin Graphs and Their Generalizations"*, *Journal of Graph Algorithms and Applications* (*JGAA*) **20**(2):323–346 (Regular paper; communicated by G. Liotta; submitted Nov. 2015; reviewed Apr. 2016; revised May 2016; accepted May 2016; published/final June 2016; OJS landing `DC.Date.modified` 2024-03-16), §7 (*Conclusions and open problems*), p. 343 (PDF p. 21).
- **Owner:** scout-1
- **Updated:** 2026-12-27T19:27:58Z
- **Identifiers:** `doi:10.7155/jgaa.00395`, `jgaa:paper395`, `arXiv:1502.05334v2`, `ISSN 1526-1719`

> **Disclaimer:** The proof in `PROOF.md` is **not externally peer-reviewed** and **not formalized in Lean 4**. The accompanying pure-integer script `verify.py` is a **finite sanity check only**, not a proof of the universal theorem.

## Source Verification & Metadata

- **VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper395/2563` (`24` pp. == printed pp. `323–346`, `798,329` B, `60,243` UTF-8 text B, `59,812` chars, SHA-256 `aeb337fa8e7bb1142bad312f96aa9216b2d709b52352e505054a37a45b8c5051`).
- **Preprint PDF:** `arXiv:1502.05334v2` (`16` pp., `825,568` B, 30 May 2016; `v1` 18 Feb. 2015), SHA-256 `1e88166e4e733041ee605e4572fb9412f545e411e200510a4a2203a995ea7004`; states the same §7 question verbatim.
- **Date & license metadata:** PDF p. 1 lists Submitted: November 2015, Reviewed: April 2016, Revised: May 2016, Accepted: May 2016, Published: June 2016, Final: June 2016, with no copyright or Creative Commons footer on PDF p. 1. The OJS landing page (`https://jgaa.info/index.php/jgaa/article/view/paper395`, `26,701` B) lists `DC.Date.dateSubmitted = 2015-11-01`, `DC.Date.created = DC.Date.issued = 2016-02-01`, `DC.Date.modified = 2024-03-16`, `Copyright (c) 2016 David Eppstein`, and Creative Commons Attribution 4.0 International (`CC BY 4.0`).
- **Errata:** `0` errata, corrigenda, retractions, or withdrawal notices on the OJS landing page.
- **Referenced definition:** Ref. `[11]` is L. S. Chandran, M. C. Francis, and S. Suresh, *"Boxicity of Halin graphs"*, *Discrete Mathematics* **309**(10):3233–3237 (2009), `doi:10.1016/j.disc.2008.09.037` (preprint `arXiv:0711.1417v1`, defining `box(G) <= 2` as intersection graphs of closed axis-aligned rectangles in $\mathbb{R}^2$).

## Verbatim Open Problem

From §7 (*Conclusions and open problems*), p. 343 (PDF p. 21):

> It would be of interest to determine more precisely where the D3-reducible graphs fit within the complicated hierarchy of known graph classes. For instance, as well as being a subclass of the polyhedral graphs (which also include the D3-reducible graphs) and the planar partial 3-trees (which don’t), the Halin graphs are a subclass of the intersection graphs of rectangles [11]. Is this also true of the D3-reducible graphs?

*(Definitions from §2, p. 326, Definition 1: a simple graph is $D3$-reducible if it reduces to $K_4$ via finite applications of **D3a** — collapsing a triangle of three degree-$3$ vertices $p, q, r$ with pairwise distinct neighbors $u, v, w$ outside $\{p, q, r\}$ to a single vertex $t$ adjacent to $u, v, w$ — and **D3b** — given a path $p - q - r$ of three degree-$3$ vertices and a common neighbor $s \notin \{p, q, r\}$, deleting $q$ and adding edge $pr$.)*

## Summary of Proof & Exact Attribution (`PROOF.md`)

**Answer: YES.** Every $D3$-reducible graph is an intersection graph of closed axis-aligned rectangles in $\mathbb{R}^2$ (and also of open, positive-area-overlapping axis-aligned rectangles; moreover, every $D3$-reducible $G \not\cong K_4$ admits a strict $2$-box representation), with exact boxicity $\mathrm{box}(K_4) = 1$ and $\mathrm{box}(G) = 2$ for all $D3$-reducible $G \not\cong K_4$.

### Prior Art Relied On (Explicitly NOT Claimed as New)

1. **Eppstein (2016), Theorems 2 & 3 (pp. 329–331):** Every $D3$-reducible graph is $3$-vertex-connected, planar, and has every triangle facial in its unique planar embedding.
2. **Thomassen (1986), Theorem 2** (*J. Combin. Theory Ser. B* **40**(1):9–20, cited via Esperet below): A graph has a strict $2$-box representation if and only if it is a proper subgraph of a $4$-connected planar triangulation.
3. **Louis Esperet (2015/2017), Corollary 3** (*"Box representations of embedded graphs"*, `arXiv:1512.02381v1` 8 Dec. 2015 / `v2` 18 Nov. 2016, pp. 4–5; *Discrete & Computational Geometry* **57**(3):590–606, 2017, `doi:10.1007/s00454-016-9837-8`): *Let $G$ be a plane graph such that all the triangles of $G$ are facial. If $G$ is not a triangulation, then $G$ has a strict $2$-box representation.* *(Timing: `v1` appeared in December 2015, after Eppstein's February 2015 `arXiv:1502.05334v1` and November 2015 submission, and before Eppstein's May 2016 `v2` and June 2016 *JGAA* publication. Esperet's Corollary 3 completely subsumes the face-ringing reduction for separating-triangle-free non-triangulations; `PROOF.md` §3 includes a self-contained PTP / Rectangular-Dual reproof for simple $2$-connected plane graphs solely for exposition and alignment with `verify.py`.)*

### Original Contribution

1. **Lemma 1 (Non-triangulation and induced long face):** By examining the first D3a or D3b reduction step of any $D3$-reducible graph $G \not\cong K_4$ to a smaller $D3$-reducible graph $H$ (using Eppstein Theorems 2 & 3, with a self-contained confirmation included), $G$ has at least one face $F$ of length $\ge 4$ (so $G$ is not a triangulation). By $3$-connectivity, $F$ is an induced cycle, so $G$ is not complete and not chordal ($\mathrm{box}(G) \ge 2$).
2. **Theorem 1 (Answer to Eppstein §7):** Combining Eppstein Theorems 2 & 3, Lemma 1, and **Esperet (2015/2017) Corollary 3** immediately yields a strict $2$-box representation — and hence $\mathrm{box}(G) = 2$ — for every $D3$-reducible $G \not\cong K_4$, while $\mathrm{box}(K_4) = 1$ (four coinciding squares $[0,1]^2$ or $(0,1)^2$; note $K_4$ itself does not admit a strict $2$-box representation by Thomassen 1986 Theorem 2). Since $G \not\cong K_4$ is not complete, expanding each closed rectangle by $\delta/3$ (where $\delta > 0$ is the minimum $L_\infty$ gap between non-adjacent rectangles) yields an open, positive-area-overlapping representation. *(Sharpness: the octahedron $K_{2,2,2}$ and the icosahedron are $4$-connected planar triangulations with no separating triangles and boxicity $3$; deleting one edge creates a $4$-face and lowers boxicity to $2$.)*

## Prior-Art Search & Dedup Summary

- **Local dedup:** `0` sibling targets across the local target archive and results table for `1502.05334`, `jgaa.00395`, `paper395`, `D3-reducible`, and `Simple Recognition of Halin`.
- **Keyword hits (`KW_HITS`):** `D3-reducible = 0`, `boxicity = 2` (unrelated: `bruhn-1402.4992-boxicity-treewidth`).
- **Citation & registry coverage:** `OCv2(10.7155/jgaa.00395) = 9`, `S2_DOI = 12` (`10/10` S2 arXiv citers full-text scanned with `0` hits on `d3-reduc`, `boxicit`, `rectangle intersection`, `rectangular dual`, or `separating triangle`), `OCv2(10.1016/j.disc.2008.09.037) = 8`, `HAL = 0`, `DataCite = 3` (self plus two records for `2506.02346`, scanned), `Figshare = 15` (all unrelated), `GitHub = 0`, `lefttosolve = 0`, `hexagonmath = 0`. Cross-terminology web searches (`27` queries across `1983–2026`) surfaced **Esperet (2015/2017) `Corollary 3`** (`arXiv:1512.02381v1/v2`, both full-text inspected) as prior art for the general separating-triangle-free non-triangulation theorem, and `0` prior resolutions of Eppstein's §7 question on $D3$-reducible graphs (neither Esperet nor any scanned citer mentions `D3`-reducible graphs or Halin generalizations).
- **Unretrieved residuals:** Gated *DCG* 2017 VoR of Esperet (`doi:10.1007/s00454-016-9837-8`; both `arXiv:1512.02381v1` and `v2` were read in full), `doi:10.1007/s13226-025-00893-4` (Chandran–Francis–Sahoo boxicity survey, summary only), `doi:10.1016/j.jpdc.2020.03.016` (Flores-Lamas et al. 2020, summary only), `doi:10.1007/s00373-010-0962-5`, `doi:10.1145/1998196.1998250`, `doi:10.3390/sym15010050`, `doi:10.1142/s1793830918500052`, Thomassen (1986) VoR (cited via Esperet), and Felsner (2013) book chapter.

## Finite Sanity Verification (`verify.py`)

- **File:** `verify.py` (`790` L, `31,278` B, SHA-256 `6963932aef36a23af5c8b0571b6726de600ea7451d3d27786574eb07674474cc`).
- **Command:** `/usr/bin/time -p .venv/bin/python -B -W error -u targets/eppstein-jgaa395-d3red-rect-int/verify.py` (exit `0`, pure-integer finite sanity check only):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=6662
JGAA395_PUSH_OK prism_int=16 trunc_tet_ptp_v=43 k222e_rect_ok=1 d3_rel_rect_ok=9 d3_ptp_only_ok=9 max_g_n=20 max_face_len=13 ALL_CHECKS_PASSED
real 0.06
user 0.06
sys 0.00
```
