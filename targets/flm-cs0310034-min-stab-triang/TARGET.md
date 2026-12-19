---
source: "Sándor P. Fekete, Marco E. Lübbecke & Henk Meijer, 'Minimizing the Stabbing Number of Matchings, Trees, and Triangulations', arXiv:cs/0310034v3 (Oct 2003 / Sep 2008) / SODA 2004 / Discrete Comput. Geom. 40(4):595–621 (2008, doi:10.1007/s00454-008-9114-6), §6 Notes and Conclusion (p. 23); & The Open Problems Project (TOPP) Problem 20 (https://topp.openproblem.net/p20)"
status: reported
owner: attack-b-3
created: 2026-12-13T09:30:30Z
updated: 2026-12-13T12:03:00Z
identifiers:
  - arXiv:cs/0310034v3
  - doi:10.1007/s00454-008-9114-6
  - TOPP-Problem-20
  - Cr-Delta
  - minimum-crossing-number-triangulation
  - strongly-NP-complete
---

# Strong $\mathsf{NP}$-Completeness of Minimum General Crossing Number Triangulation (`Cr-\Delta(P)`)

## Verbatim Open Problem (`arXiv:cs/0310034v3` §6, p. 23 & `TOPP Problem 20`)

From Fekete, Lübbecke, and Meijer (`arXiv:cs/0310034v3`, Section 6, *Notes and Conclusion*, p. 23):

> *"We were not able to extend our $\mathcal{NP}$-hardness proof to the case of finding a triangulation of minimum general crossing number; another interesting issue is how to convert the $\mathcal{NP}$-hardness proof for triangulations of minimum crossing number into an $\mathcal{NP}$-hardness proof for minimum stabbing number."*

And from *The Open Problems Project* (`TOPP Problem 20`, `https://topp.openproblem.net/p20`):

> *"They also prove strong NP-completeness of minimizing the axis-parallel crossing number in a triangulation. The complexity of minimizing the stabbing number or crossing number in a triangulation remains open."*

**Problem definition (`cs/0310034v3` §2, p. 4):** Given a finite planar point set $P \subset \mathbb{Z}^2$ and an integer $K^*$, decide whether $\mathrm{Cr}\text{-}\Delta(P) \le K^*$, i.e., whether there exists a straight-line triangulation $T$ of $\mathrm{conv}(P)$ with vertex set $P$ such that for **every** line $\ell \subset \mathbb{R}^2$, the number of connected components of $\bigcup_{e \in T} (e \cap \ell)$ is at most $K^*$ (equivalently, every line $\ell$ avoiding $P$ intersects at most $K^*$ edges of $T$).

## Resolution Summary (`PROOF.md`)

**Complete unconditional resolution (Strong $\mathsf{NP}$-completeness of `Cr-\Delta(P)`):**

- **Theorem 1 (Strong $\mathsf{NP}$-Completeness of `Cr-\Delta(P)`):** Deciding whether $\mathrm{Cr}\text{-}\Delta(P) \le K^*$ for a planar integer point set $P \subset \mathbb{Z}^2$ is **strongly $\mathsf{NP}$-complete** (all coordinates are bounded by a fixed polynomial in the input size).
- **Key Geometric Breakthroughs (100% self-contained in `PROOF.md`, zero black boxes):**
  1. **Bookend Dyadic Laser-Walls (`BDW`, Lemmas 2–3):** A $O(M)$-point, $O(\log M)$-layer tapered dyadic pyramid on a thin strip of height $d = 1$ and spacing $\mathrm{sp}$, flanked on the outer convex hull `x = \pm B` by a bookend edge `(BL, TL)` whose offset $\alpha$ creates an **empty visibility wedge** (`R_0, R_1`). This yields an **exact zero-slack lower bound** $\mathrm{cross}(\ell_g, T) \ge a_g + b_g + i_g + 3$ over *every* triangulation $T$ of $P$, while simultaneously satisfying the **Prefix/Suffix Degree-Balance Invariant** ($\mathrm{out}(v) - \mathrm{in}(v) \le 0$ on every wall vertex, with $-1$ at outer endpoints) and an $O(\log M)$ steep-line crossing bound!
  2. **Twin-Wall Convexity Locking (Lemma 4):** Placing **twin** Bookend Dyadic Laser-Walls `BDW_g^{(L)}, BDW_g^{(R)}` on opposite ends of each isolated horizontal band $g$ (and `BDW_c^{(B)}, BDW_c^{(T)}` on opposite ends of each isolated vertical band $c$), spaced by $\Delta = 2 L_W$ with $\mathrm{sp} \gg N \alpha$:
     - Any oblique line (`|s| \in [2d/\mathrm{sp}, \mathrm{sp}/(2d)]`) crosses only $O((R + C)\log M + N_{\mathrm{core}}) \ll 4M$ edges;
     - Any line hitting two *different* horizontal bands $g_1 \neq g_2$ has slope $|s| \ge \frac{0.9\Delta}{2B} \gg \frac{2d}{\mathrm{sp}}$, hence hits only $O(\log M)$ edges per wall;
     - Any near-horizontal line missing the central strip of either `BDW_g^{(L)}` or `BDW_g^{(R)}` gets at most $\frac{7}{2} M + O(N_{\mathrm{core}} + (R+C)\log M) < 4M < K^*$;
     - Any line entering the central strip of **both** `BDW_g^{(L)}` and `BDW_g^{(R)}` of the same band $g$ has slope $|s| \le \frac{d}{4 L_W}$, stays strictly inside $(y_g, y_g + d)$ across the entire core by convexity, stays strictly inside $(y_g - d, y_g + 2d)$ across both walls, and satisfies $\mathrm{cross}(\ell, T) \le \mathrm{cross}(\ell_g, T) \le K^*$ by the exact Prefix/Suffix Degree-Balance Identity!
  3. **Zero-Shared-Line 3-Band Variable Splitter (`FullBot + VarBand + FullTop`, Lemmas 5–6):** Reduces from `(3, B2)-SAT` (with a 4-line self-contained reduction from `3-SAT` included in `PROOF.md`), using **strictly isolated** $\Delta$-spaced horizontal and vertical bands with zero shared critical lines: `FullBot(i)` and `FullTop(i)` ($i = 0$ allowed) create unbroken horizontal sealing walls across `y = 3i\Delta` and `y = (3i+2)\Delta + d`, yielding an exact 5-slab vertical lower bound (`11` edges when $x_i$'s polarity is `FALSE` vs `10` edges when `TRUE`), while `VarBand(i)` ($i \le 1$) and `ClauseBand(j)` ($i \le |C_j| - 1$) enforce consistent truth assignment and clause satisfaction with **zero slack**.

## Scope & Exclusions

- Settles the **general crossing-number triangulation** open problem (`Cr-\Delta(P)`) of Fekete–Lübbecke–Meijer (`arXiv:cs/0310034v3` §6, p. 23) and the crossing-number half of `TOPP Problem 20` unconditionally (strong $\mathsf{NP}$-completeness with polynomial integer coordinates).
- **Explicitly excluded / left open:**
  1. **Edge-stabbing number `St-\Delta(P)`** (where lines passing through vertices count all incident edges individually — explicitly noted as a separate open issue in `cs/0310034v3` §6 p. 23);
  2. **General-position point sets** (no three points collinear — our construction uses collinear grid lines like `FLM04`/`FLM08`);
  3. Constant-factor approximation algorithms for `Cr-\Delta(P)` and `St-\Delta(P)`.

## Gate 1 & Citer Check (`2026-12-13T10:07Z`)

- `origin/main:RESULTS.md`, `origin/main` `targets/`, `watch/snapshots/hexagonmath/works.json` (`3,605`), `isitsolved`: `0` hits.
- Checked ALL post-2014 Semantic Scholar citers of `doi:10.1007/s00454-008-9114-6` (`39` total), `EuroCG 2017` (`Alvarez–Fekete–Schmidt`, polygon axis-parallel `MSPT` only + heuristics for `MSTR`), unpublished 2016 manuscript ref `[9]` (`Piva–Fekete–de Souza`, `0` hits anywhere), and `https://topp.openproblem.net/p20`: `0` prior resolutions of general `Cr-\Delta(P)`.
