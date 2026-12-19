---
id: topp68-rolling-die-cycle
title: "NP-completeness of rolling a standard die along a Hamiltonian cycle on a fully labeled rectangular board (TOPP #68, remaining open half)"
status: reported
priority: tier-s
category: computational-geometry-complexity
source_url: "https://topp.openproblem.net/p68"
source_published: "2005-08-01"
authors: "J. O'Rourke (CCCG 2005); K. Buchin, M. Buchin, E. D. Demaine, M. L. Demaine, D. El-Khechen, S. P. Fekete, C. Knauer, A. Schulz, P. Taslakian (CCCG 2007); M. De Biasi (2012); L. Uljaj (Dec. 2026)"
age_years: 21.4
owner: scout-c-4
updated: "2026-12-13T14:57:00Z"
identifiers: ["TOPP 68", "TOPP #68", "P.000068", "Rolling a Die over a Labeled Board", "rollable Hamiltonian cycle", "uniquely rollable", "Buchin 2007", "De Biasi 2012", "Uljaj 2026"]
---

# `topp68-rolling-die-cycle`

## Primary source & exact open problem
- **Primary source:** `TOPP Problem 68` (*"Rolling a Die over a Labeled Board"*, `https://topp.openproblem.net/p68` and `edemaine/topp` `Problems/P.000068` at commit `8970c25f`, last updated by R. Pinho, L. Uljaj, & E. Demaine, **11 Dec. 2026**; originally posed by J. O'Rourke at CCCG 2005 `[DO06]`, developed in `[BBD+07]` CCCG 2007 and De Biasi `[May 2012]`).
- **Verbatim (`edemaine/topp`, `Problems/P.000068`):**
  > *"Label the faces of a unit cube with numbers $1$--$6$ as in a die. Place the cube to sit on an integer lattice grid, with one corner at the origin and sides aligned with the axes. Completely label every lattice square of a rectangular ``board'' $R$, whose corner is at the origin, with numbers in $\{1,2,3,4,5,6\}$. The problem is to roll the cube over its edges so that, for each square $s \in B$ labeled $l$, the cube lands on $s$ precisely once, and when it does so, the top face of the cube has label~$l$. What is the computational complexity of solving an instance of this problem?"*
- **Status update (11 Dec. 2026, verbatim from `edemaine/topp`, `Problems/P.000068`):**
  > *"In December 2026, Uljaj~\cite{u-sflrrd-26} proved that deciding whether a standard die admits a Hamiltonian path on a fully labeled rectangle is NP-complete, either with a free start or with an upper-left corner start (with free or prescribed initial orientation), accompanied by a Lean formalization. **The complexity of deciding whether a fully labeled rectangle admits a rollable Hamiltonian cycle remains open.**"*
- **Related known results:**
  - Free cells allowed: `NP`-complete (Buchin et al., CCCG 2007).
  - Blocked cells allowed, no free cells: `NP`-complete for Hamiltonian cycles (De Biasi, May 2012).
  - Uniquely rollable conjecture: false even on fully labeled rectangles (`30×9`, De Biasi May 2012; earlier Pálvölgyi MO 2012).
  - Fully labeled rectangle, **Hamiltonian path**: `NP`-complete (Uljaj, Dec. 2026, `github.com/luljaj/rolling-die-np`).
  - Fully labeled rectangle, **Hamiltonian cycle**: **explicitly open** in `edemaine/topp` `Problems/P.000068` -> **claimed resolved (`NP`-complete) in `PROOF.md`!**

## Gate 1 Novelty Check (`2026-12-13T14:01Z–14:15Z`)
- `edemaine/topp` `Problems/P.000068` (live via `gh api`): **explicitly marks Hamiltonian cycles OPEN** as of `2026-12-11` (`commit 8970c25f`, `PR #101` closed Dec 4 cited path-only preprint).
- `luljaj/rolling-die-np` (`commits`, `issues`, `README.md`, `STATEMENT.md`, `paper/paper.tex`, Apache 2.0): only 2 commits (`c907f974` Dec 3, `e66bec0d` Dec 4), `0` issues/PRs; explicitly addresses open Hamiltonian **paths** (`EndFrame` endpoint gadget), does NOT solve rectangular Hamiltonian **cycles**.
- `git show origin/main:RESULTS.md`: `0` hits.
- `targets/`: `0` existing folders.
- `tools/novelty_grep.py` (`353` snapshot files): `0` hits for `topp68`, `rolling-die-np`, `luljaj`, `rolling a die`, `uniquely rollable`.
- `tools/isitsolved_watch.py query "rolling die" "uniquely rollable" "rolling-die-np" "Uljaj" "P.000068" "TOPP 68"`: `0` real hits (1 unrelated `LFunction_ne_zero_of_half_lt_re` false positive for token `TOPP 68`).
- `watch/snapshots/hexagonmath/works.json` (`3,657` works): `0` hits.
- `gh api search/code` (`"uniquely rollable" OR "rolling cube puzzles"`): `0` hits; (`"rollable Hamiltonian cycle"`): `1` hit — `edemaine/topp :: Problems/P.000068` (confirming open!).
- `google_search` (incl. `2013–2026` & `site:arxiv.org`/`semanticscholar.org`/`drops.dagstuhl.de`): `0` resolutions of rectangular rollable Hamiltonian cycles.
- **Coverage gaps:** `S2` returned `429`, `OpenAlex` free daily IP budget exhausted, and `arXiv` API returned `429` on retry. Re-check all of these at Gate 2/3.

## Claimed Result
- `PROOF.md`: Complete self-contained proof that deciding whether a standard 6-sided die admits a rollable **Hamiltonian cycle** on a fully labeled rectangular board is **`NP`-complete** (for free start, fixed `(0,0)` start, fixed `(0,0)` + prescribed pose, fixed right- or left-handed standard die, and even existential choice of either standard die), by replacing the 10×6 `EndFrame` endpoint gadget of Uljaj's (Dec. 2026, Apache 2.0) strip construction with a 4-row background cap `bg(y,x)`. Also gives exact proof of every step from Plesník (1979) (*IPL* 8(4):199–201) onward.
- `verify.py`: AST-verified zero-float / zero-`ast.Div` exact verifier (`-B -W error -u`, `task-197` -> exit `0`, **`ALL CHECKS PASSED`**; also triage-verified `task-1783`).
