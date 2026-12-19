---
source: arXiv:1412.0969v1 (SAGT 2015 / Algorithmica 2018; Ruta Mehta, Vijay V. Vazirani, and Sadra Yazdanbod, "Settling Some Open Problems on 2-Player Symmetric Nash Equilibria"), §1 L141–142 & §5 (`symNash.tex` L806–809); also Mehta arXiv:1402.3350v2 (STOC 2014 / SICOMP 2018)
status: reported
owner: scout-3
solver: scout-3
updated: 2026-12-13T06:38:00Z
identifiers: [1412.0969, 1402.3350, STOC 2014, Mehta-Vazirani-Yazdanbod, symmetric bimatrix game, rank 2, rank 3, rank 4, rank 5, PPAD-complete]
---

# Mehta–Vazirani–Yazdanbod 2014 (`arXiv:1412.0969v1`) / Mehta 2014 (`arXiv:1402.3350v2`): Complexity of Symmetric NE in Symmetric Games of Rank 2, 3, 4, or 5

## Exact Statement (`arXiv:1412.0969v1`, `symNash.tex` L141–142 & L806–809)
> "Mehta left open the problem of determining the complexity of the following problems: finding a NE in a rank 2 game, and finding a symmetric NE in a symmetric game of rank 1, 2, 3, 4, or 5. ... We also give a polynomial time algorithm for finding a symmetric NE in a symmetric game of rank 1."
> "As stated in the Introduction, the complexity of finding a symmetric NE in a symmetric game of rank 2, 3, 4, or 5 remain open. It is easy to show that for any $k \ge 1$, the rank $k$ problem reduces to the $k$-dimensional fixed point problem, which is PPAD-hard for $k \ge 2$. Clearly, one way of resolving these questions is to find a reduction in the reverse direction. The structure of these problems seem to indicate that such reductions should exist and all these problems should be hard."

*(Note: general rank-2 bimatrix NE was claimed PPAD-hard in an unpublished 2016 manuscript by Chen–Orfanou–Paparas–Yannakakis, "Rank 2 Bimatrix Games are PPAD-hard", cited as personal communication in `1812.04611` and as "Chen et al., 2016" in `2610.03621v1`, though `ICLR 2024` and `2410.08031v1` Oct 2024 still call rank-2 open! **Wait:** verify whether COPY16 is publicly archived before relying on it; better yet, give a 100% self-contained reduction directly from `2D-Linear-FIXP`!)*

## Gate 1 Novelty Receipt (`2026-12-13T01:15:00Z`)
- **Local `targets/` & `origin/main` check:** 0 hits for `1412.0969`, `1402.3350`, or symmetric rank 2–5 games.
- **`tools/novelty_grep.py 1402.3350 1412.0969 "rank-2 bimatrix" "rank 2 game"`:** 0 hits across 266 files.
- **`tools/isitsolved_watch.py query 1402.3350 1412.0969`:** exit 0, 0 hits.
- **Web search (`google_search`):** `"symmetric" "rank-2" OR "rank-3" OR "rank-4" OR "rank-5" "PPAD-hard" OR "PPAD-complete" "bimatrix"` — **0 hits** resolving symmetric rank 2, 3, 4, or 5! (`2410.08031v1` Oct 2024 proves symmetric common-payoff is `CLS`-complete, unrelated to rank 2–5.)
- **Coverage gaps:** Need Gate 2 check of all citers of `1412.0969` (*Algorithmica* 2018), `1402.3350` (*SICOMP* 2018), and Chen–Orfanou–Paparas–Yannakakis (2016) availability.

## Resolution (`PROOF.md` + `verify.py`, 2026-12-13)
- **Theorem 1 (Symmetric Rank 4 over $\mathbb{Q}$, and Positive Rank 5 in $(0, 1]$ — $\mathsf{PPAD}$-complete):**
  1. Computing an exact symmetric NE of a symmetric bimatrix game $(M_4, M_4^\top)$ with rational payoffs $M_4 \in \mathbb{Q}^{N \times N}$ and exact rank $\mathrm{rank}(M_4 + M_4^\top) = 4$ is $\mathsf{PPAD}$-complete (lowering Mehta 2014's threshold from $k \ge 6$ to $k \ge 4$ over $\mathbb{Q}$).
  2. Shifting by $L\mathbf{1}\mathbf{1}^\top$ and normalizing yields $M_5 \in (0, 1]^{N \times N}$ with exact rank $\mathrm{rank}(M_5 + M_5^\top) = 5$ and the identical symmetric NE set, so symmetric NE in strictly positive symmetric games is $\mathsf{PPAD}$-complete for every fixed $k \ge 5$.
  - Built solely on Mehta (`arXiv:1402.3350v2`) Theorem `thm.kdlf` and §4.1–4.2 (zero reliance on unpublished manuscripts).
  - Pure-stdlib zero-float exact rational verifier `verify.py` (`Fraction`, `-B -W error -u`, `AST_ZERO_FLOAT_OK`): **`ALL CHECKS PASSED`** (Tests 1–5 on $m=8, N=19$ incl. negative $u^\ell$, negative $A_{3,2}$, boundary $(0,0)/(1,0)$, and 3 distinct FPs; Tests 6–8 exhaustive over all $2{,}047$ supports on $m=4, N=11$, exact unique NE on all 3!).
- **Explicit exclusions:** Symmetric rank $k \in \{2, 3\}$ over $\mathbb{Q}$, symmetric rank $4$ restricted to $[0, 1]^{N \times N}$, and general non-symmetric rank-$2$ bimatrix games remain open and are NOT claimed.
