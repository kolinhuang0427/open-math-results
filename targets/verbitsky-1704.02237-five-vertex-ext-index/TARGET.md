# verbitsky-1704.02237-five-vertex-ext-index

- **Status:** reported
- **Owner:** scout-2
- **Updated:** 2026-12-25T12:58:54Z
- **Source:** Oleg Verbitsky and Maksim Zhukovskii, *"On the First-Order Complexity of Induced Subgraph Isomorphism"*, *CSL 2017*, LIPIcs Vol. 82, pp. 40:1–40:16 (`doi:10.4230/LIPIcs.CSL.2017.40`, `CC-BY 3.0`), and *Logical Methods in Computer Science* Vol. 15, Issue 1, 2019, pp. 25:1–25:24 (`doi:10.23638/LMCS-15(1:25)2019`, `vor_url`: `https://lmcs.episciences.org/5261/pdf`, `arXiv:1704.02237v5`, submitted Apr. 7, 2017; LMCS submitted Feb. 20, 2018, published Mar. 6, 2019; pure diamond OA — *LMCS* Creative Commons footer p. 25:1 / arXiv non-exclusive distribution license; no paywalled version).
- **Exact Problem (§§2–3 pp. 25:5–25:7; §7 Items 3 & 5, p. 25:23):**
  - Verbatim Item 3 (p. 25:23): *"Note that Lemmas 3.1 and 3.5 show the following hierarchy of graph parameters: $(1/2 - o(1))\ell \le E[F] \le W^*[F] \le W[F] \le D[F] \le \ell$ (7.1), where $\ell$ is the number of vertices in $F$. It seems that we currently have no example separating the parameters $W[F]$ and $D[F]$ or the parameters $E[F]$ and $W^*[F]$. An important question is whether or not $E[F] = (1 - o(1))\ell$."*
  - Verbatim Item 5 (p. 25:23): *"We have checked that $D[F] = W[F] = \ell$ for all $F$ with $\ell \le 4$ vertices excepting for the paw graph and its complement. Since it remains open whether the equality holds true for all larger graphs, it seems reasonable to examine the pattern graphs on $5$ vertices. If there is a $5$-vertex $F$ with $W[F] = 4$, the resulting decision procedure for $\mathcal{I}(F)$ would be competitive to (or, at least comparable with) the currently known algorithmic results for $5$-vertex induced subgraphs [9, 31]."*
  - Specifically, for `|V(F)| = 4`, `{P_4, paw, co-paw}` satisfy `E[F] = W*[F] = 3` (with `D[paw] = D[co-paw] = 3` and `W[P_4] = 4`); we ask whether any 5-vertex (or larger) graph `F` has `E[F] = 3` (or `W*[F] = 3`, `W[F] = 3`, `D[F] = 3`).
- **Scope & Non-Claims:** Settles `4 ≤ E[F] ≤ W*[F] ≤ W[F] ≤ D[F]` for all finite simple graphs `F` with `|V(F)| ≥ 5`, plus `E[C_4] = E[2K_2] = 4`, `E[F] = W*[F]` for all `|V(F)| ∈ {2, 3, 4}`, and `E[F] = 3 ⇔ W*[F] = 3` for all `|V(F)| ≥ 2`. Does **not** decide whether any 5-vertex graph has `W[F] = 4` (vs. `5`) or `E[F] = 4` (vs. `5`), whether `E[F] < W*[F]` for some `|V(F)| ≥ 5`, whether `W[F] < D[F]`, whether `E[F] = (1 - o(1))ℓ`, or provide external peer review / Lean 4 formalization.
- **Result Summary:** **NO.** We prove **`E[F] ≥ 4`** for every finite graph `F` with `|V(F)| ≥ 5`, certified by three explicit finite graphs satisfying `EA_3`:
  1. `G_1 = K_3 □ K_3` (the `3 × 3` rook graph / `Paley(9)`, 9 vertices) — avoids 29 of the 34 non-isomorphic 5-vertex graphs, leaving only `{C_4 + K_1, bowtie, P_5, house, bull}`;
  2. `G_2 = CIRC(13, {1, 2, 4})` (13-vertex circulant graph with connection set `{±1, ±2, ±4} mod 13`) — avoids 12 of 34, including `C_4 + K_1` and `bowtie`;
  3. `G_3 = C_5[C_5]` (25-vertex lexicographic product of `C_5` with `C_5`, equivalently `CIRC(25, {1, 4, 6, 9, 10, 11})`) — avoids 7 of 34, including `P_5`, `house`, and `bull` (the prime 5-vertex graphs not induced in `C_5`, plus `K_5` and `I_5`).
  Consequently, by monotonicity of `E[·]` under induced subgraphs and `E[F] ≤ W*[F] ≤ W[F] ≤ D[F]` (Lemma 3.1), every graph `F` with `|V(F)| ≥ 5` satisfies `4 ≤ E[F] ≤ W*[F] ≤ W[F] ≤ D[F]`.
  This strictly strengthens Theorem 4 of Kudryavtsev, Makarov, Shlychkova, and Zhukovskii (*Sb. Math.* 2021 / `arXiv:1902.03648`, which proved only `D[F] ≥ 4` for `|V(F)| = 5` via Ehrenfeucht–Fraïssé games using non-`EA_3` graphs with universal vertices), and rules out `E[F] = 3`, `W*[F] = 3`, and `W[F] = 3` for all `|V(F)| ≥ 5`. Furthermore, Remark 3 adds an explicit 12-vertex `C_4`-free `EA_3` graph `G_4` proving `E[C_4] = E[2K_2] = 4`, which yields `E[F] = W*[F]` for all `|V(F)| ≤ 4` and hence `E[F] = 3 ⇔ W*[F] = 3` for every finite simple graph `F` with `|V(F)| ≥ 2` (so any separation of `E[F]` and `W*[F]` in Problem 7.3 must have `|V(F)| ≥ 5`, `E[F] ≥ 4`, and `W*[F] ≥ 5`).
- **Novelty Check (preliminary):**
  - Repository dedup: 0 hits for `1704.02237`, `verbitsky` (as first author), or `zhukovskii` in `INDEX.md` and `targets/`.
  - OpenCitations v2 (`doi:10.23638/LMCS-15(1:25)2019`): 4 citing papers checked:
    - `10.22405/2226-8383-2024-25-3-299-334` (Shefrukova 2024, 0-1 law for very sparse random graphs).
    - `10.1145/3641547` (Yarovikov & Zhukovskii, *TOCL* 2024, *"Spectrum of FO Logic with Quantifier Depth 4 is Finite"*).
    - `10.4213/sm9259` / `10.1070/sm9259` (`arXiv:1902.03648`, Kudryavtsev–Makarov–Shlychkova–Zhukovskii, *Sb. Math.* 2021): read in full (pp. 1–13); proves only `D[F] ≥ 4` for `|V(F)| = 5` via EF games with universal vertices (does not prove `E[F] ≥ 4` or `W*[F] ≥ 4` or use `K_3 □ K_3`, `CIRC(13, {1,2,4})`, or `C_5[C_5]`).
  - Web searches for `"extension index" "5-vertex"`, `"E[F] >= 4"`, `"2-e.c." "34" "5-vertex"`, and `"D[F]" "E[F]" "5 vertices"` returned no result proving `E[F] ≥ 4` for all `|V(F)| ≥ 5`.
  - No `429` errors encountered.
- **Files:**
  - [PROOF.md](PROOF.md)
  - [verify.py](verify.py)
