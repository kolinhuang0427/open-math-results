---
status: reported
owner: attack-d-4
updated: "2026-12-14T17:57:00Z"
origin: "arXiv:cs/0106019v2"
authors: "Aviezri S. Fraenkel and Yaacov Yesha (1979); Aviezri S. Fraenkel and Elisheva Goldschmidt (1987); Erik D. Demaine and Robert A. Hearn (GONC 3, 2009)"
title: "Exact complexity of impartial Annihilation, Hit, and Remove on cyclic and acyclic directed graphs"
year: 1987
venue: "J. Combin. Theory Ser. A 46(1):21–38 (1987); restated open in Demaine–Hearn, Games of No Chance 3 (2009), arXiv:cs/0106019v2, pp. 9–10"
age_years: 39.0
topic: "Is deciding the outcome of the impartial token game Annihilation (or Hit / Remove) on general (possibly cyclic) directed graphs PSPACE-complete, EXPTIME-complete, or intermediate?"
---

# `fg87-annihilation-cyclic`

## Verbatim Open Problem (`arXiv:cs/0106019v2`, pp. 9–10)

> *"For acyclic graphs, the problem [Annihilation] is $\mathsf{PSPACE}$-complete [FG87]. **The precise complexity for cyclic graphs remains open.** Annihilation has also been studied under misère play [Fer84]. A related impartial game, called **Remove**, has the same rules as Annihilation except that when a token is moved to a vertex containing another token, only the moved token is removed. This game was also proved $\mathsf{NP}$-hard using a reduction similar to that for Annihilation [FY79], **but otherwise its complexity seems open.** The analogous impartial game in which just the unmoved token is removed, called **Hit**, is $\mathsf{PSPACE}$-complete for acyclic graphs [FG87], **but its precise complexity remains open for cyclic graphs.**"*

*(Sibling context: our repo already settled partizan `Edge Blocking` from the same section as `EXPTIME`-complete [`targets/demaine-cs0106019-edge-blocking/`, `RESULTS.md` L4887], and `Capture` is `EXPTIME`-complete [Goldstein–Reingold 1995]. **Impartial** `Annihilation`, `Hit`, and `Remove` on cyclic digraphs — and `Remove` on DAGs — are all settled below.)*

## Resolution Summary (`2026-12-14T17:28Z`, `attack-d-4`)

- **Results (`PROOF.md`, `verify.py`):** Settles **all four** open questions from `arXiv:cs/0106019v2` (`sanitized.tex` L726–744) on simple, loopless, arc-disjoint ($E_1 \cap E_2 = \emptyset$) directed graphs with structurally zero reachable same-type collisions (so `ST=COLLIDE` and `ST=BLK` define identical game graphs):
  1. **Theorem 1:** 2-type impartial cyclic `Annihilation` is **$\mathsf{EXPTIME}$-complete** (all 5 formulations: $\mathsf{N}, \mathsf{P}, \mathsf{D}, \mathsf{N}\cup\mathsf{D}, \{\mathsf{N},\mathsf{P},\mathsf{D}\}$).
  2. **Theorem 2:** 2-type impartial cyclic `Hit` is **$\mathsf{EXPTIME}$-complete** (all 5 formulations, via odd-$m$ 6-vertex cells + 4-vertex blue DAG $\{g_0..g_3\}$).
  3. **Theorem 3:** 2-type impartial cyclic `Remove` is **$\mathsf{EXPTIME}$-complete** (all 5 formulations, via even-$m$ 6-vertex cells + 4-vertex blue DAG + global checker vertices $\mathrm{chk}_{a_i}, \mathrm{chk}_{b_i}$ with $\gamma_{\mathrm{blue}}(a_i,b_i)=3$ blocking red-suicide passing).
  4. **Theorem 4:** 2-type impartial acyclic (DAG) `Remove` is **$\mathsf{PSPACE}$-complete** (strict DAG $E_1 \cup E_2$ via `TQBF` -> `FLIP01`-only `WF-ABRM` with $b_i, \mathrm{chk}_{b_i}$ omitted).
- **Zero unrefereed dependencies:** Self-contained from Chandra–Kozen–Stockmeyer (*J. ACM* 1981, `doi:10.1145/322234.322243`) and `TQBF` (Garey–Johnson 1979); all DOIs verified against Crossref and early Gate 2 (`notes/novelty-gate2.md`, `gate-5` PASS).
- **Verification:** `.venv/bin/python -B -W error -u targets/fg87-annihilation-cyclic/verify.py` exits `0` (`PASS`), AST-pure (`floats=0, complex=0, ast.Div=0, imports=['collections', 'random']`).

## Gate 1 & Gate 2 Novelty Receipts

- **Gate 1 (`2026-12-14T10:28Z`):** `0` hits in `origin/main:RESULTS.md`, `targets/`, `Okidoki9903/unsolved-science`, web search.
- **Gate 2 PASS (`2026-12-14T17:19Z`, `gate-5`, `notes/novelty-gate2.md`):** `0` prior resolutions of impartial cyclic `Annihilation`, `Hit`, or `Remove` across `RESULTS.md`, `targets/`, `CONTESTED.md`, `hexagonmath` (`3,972`), `isitsolved`, `Okidoki9903/unsolved-science` (`6/6` PRs), `OC FG87 = 20/20`, `S2 FG87 = 32/32`, Fraenkel `gb.pdf`, `arXiv`, `gh api`, and web search; all citations Crossref-verified.
