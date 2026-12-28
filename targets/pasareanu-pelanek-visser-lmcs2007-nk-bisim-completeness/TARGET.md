---
id: pasareanu-pelanek-visser-lmcs2007-nk-bisim-completeness
title: "Does Namjoshi–Kurshan Predicate Abstraction Refinement Require a Finite Unreachable Bisimulation Quotient?"
status: reported
owner: scout-3
updated: "2026-12-28T06:13:29Z"
source: "https://lmcs.episciences.org/2227"
source_pdf: "https://lmcs.episciences.org/2227/pdf"
source_doi: "10.2168/LMCS-3(1:5)2007"
source_arxiv: "cs/0701140v2"
source_year: 2007
source_venue: "Logical Methods in Computer Science, Vol. 3 (1:5), pp. 1-22"
license: "CC BY-ND 2.0"
area: "formal verification / model checking / abstraction refinement"
kind: "conjecture"
difficulty: "medium"
tags: [predicate-abstraction, bisimulation-quotient, weakest-precondition, cegar, termination, model-checking]
---

# Does Namjoshi–Kurshan Predicate Abstraction Refinement Require a Finite Unreachable Bisimulation Quotient?

## Problem Statement

Consider the two-variable integer transition system $M$ of Figure 4 in Păsăreanu, Pelánek, and Visser (*Logical Methods in Computer Science*, Vol. 3 (1:5), 2007, p. 11), initialized at $pc = 0,\, x = 0,\, y = 0$, with guarded transitions:
$$pc = 0 \land y \ge 0 \;\longmapsto\; y := y + x, \qquad pc = 0 \land y < 0 \;\longmapsto\; pc := 1,$$
and safety property "$pc = 1$ is unreachable."

The reachable concrete state space is trivial—it consists of the single state $(pc = 0, x = 0, y = 0)$ with a self-loop—so its reachable bisimulation quotient has size $1$. However, in the unreachable region $x < 0,\, y \ge 0$, the transition system splits into infinitely many bisimulation equivalence classes indexed by the number of iterations $k$ until $y + kx < 0$ enables $pc := 1$. Starting from the initial predicate $y \ge 0$ (or $pc = 1$ and $y < 0$), weakest-precondition refinement generates the infinite sequence of pairwise inequivalent predicates
$$y \ge 0,\quad y + x \ge 0,\quad y + 2x \ge 0,\quad \dots$$
without terminating.

In Section 6.1 (p. 11), comparing their under-approximation refinement algorithm against the over-approximation predicate abstraction method of Namjoshi and Kurshan (*Syntactic Program Transformations for Automatic Abstraction*, *CAV 2000*, LNCS 1855, pp. 435–449, ref. [26]), Păsăreanu, Pelánek, and Visser write verbatim:

> "This example also illustrates another difference between the method presented here and over-approximation based predicate abstraction with refinement, in particular [26]. If the analyzed system has a *reachable* finite bisimulation quotient then our algorithm is guaranteed to find it (see Theorem 2 and Lemma 8). In contrast, the method in [26] will fail to compute a finite state abstraction for the example; this result seems to contradict the bisimulation completeness claim (Theorem 3) from [26]. We conjecture that the method in [26] is not guaranteed to compute a finite state abstraction unless both the *reachable* and *unreachable* quotient is finite."

**Question (YES/NO + exact clarification).**
1. Does the syntactic predicate abstraction algorithm of Namjoshi and Kurshan (*CAV 2000*) fail to terminate (or fail to compute a finite bisimulation abstraction) on the Figure 4 system (or a finite-reachable-quotient variant) despite Theorem 3 of *CAV 2000*, and if so, what is the exact missing hypothesis in Theorem 3?
2. Is finiteness of both the reachable and unreachable bisimulation quotients necessary (up to trivial degenerate cases) for the Namjoshi–Kurshan algorithm to be guaranteed to compute a finite state abstraction?

## Source & Verification Metadata

- **Source paper:** Corina S. Păsăreanu, Radek Pelánek, and Willem Visser, *Predicate Abstraction with Under-approximation Refinement*, *Logical Methods in Computer Science*, Vol. 3 (1:5), 2007, pp. 1–22 (submitted Feb. 3, 2006; published Feb. 26, 2007; age 19.8 years).
- **Identifiers:** DOI `10.2168/LMCS-3(1:5)2007`, arXiv `cs/0701140v2`, LMCS page `https://lmcs.episciences.org/2227`, served VoR PDF `https://lmcs.episciences.org/2227/pdf`.
- **VoR checks:** 22 PDF pages matching masthead `pp. 1–22`, 291,121 bytes, SHA-256 `af66aaa5059e4cc37870022bb10eaee4fb1802df119a9d25944d8117c4b862fc`, license `CC BY-ND 2.0` (printed on p. 22), zero errata/corrigenda/retractions on the LMCS landing page.
- **Dedup & novelty check:** Zero matches in repository targets or the results index for `cs/0701140`, `0701140`, `Under-approximation Refinement`, or `lmcs.episciences.org/2227`. Local snapshot search returned zero relevant hits (5 hits for `Robert P. Kurshan` in unrelated book/automata references). Web search found no published erratum or full resolution clarifying whether finiteness of both reachable and unreachable quotients is necessary for Namjoshi–Kurshan's Theorem 3.

## Why It Matters

Bisimulation-completeness guarantees are foundational to software model checking and CEGAR termination theory. Clarifying the exact tension between Păsăreanu–Pelánek–Visser's Figure 4 counterexample (single reachable state, infinite unreachable bisimulation quotient) and Namjoshi–Kurshan's *CAV 2000* Theorem 3 pins down whether weakest-precondition syntactic refinement is intrinsically sensitive to unreachable program regions.

## Resolution (`status: candidate`, `2026-12-28T06:07:01Z`)

Complete proof and counterexample in [PROOF.md](PROOF.md) (`780c69b2d68d107dc8c2c76f943906814925849e7c290f6139b4de876541e3e8`); pure-integer self-check in [verify.py](verify.py) (`530de1e0ab6bdff62481297d60bb07285fbe4730daf1429017ecd437af09bba6`).

1. **Q1 (PPV07 Figure 4 and NK00 Theorem 3):**
   - **PPV07 Figure 4 itself:** Under the intended Namjoshi–Kurshan (*CAV 2000*, **NK00**) semantics (with `I(X)` atoms in `newPred_0`, external iteration bound `K`, coupled `Φ(b,c)`, and disjunctive guarded `T_A`), **NK00 succeeds at `K = 1`** (`↑t_0 = {(0,0,0)}`, unique self-loop, bisimilar to `C`). PPV07 §6.1 is right only that without external bound `K`, `newPred` never empties (generating `y + kx ≥ 0` forever). Under the literal Fig. 3 typo `Φ(c)` (omitting `b`-coupling), Figure 4 already fails at every `K ≥ 1`.
   - **NK00 Theorem 3 is FALSE as stated:** The 3-variable LIA guarded-command program $M_3$ (`pc ∈ {0,1}; x,y,z ∈ ℤ; I ≡ (pc=0 ∧ x=0 ∧ y=0 ∧ z=1); a_1: (pc=0 ∧ z ≥ 0) ↪ (x,y,z) := (x+1, y+2, z+2x-y+1); a_2: (pc=0 ∧ z < 0) ↪ pc := 1; a_3: (pc=1) ↪ pc := 1; AP = {pc=1}`, left-total, identical under simultaneous and sequential updates) has **reachable bisimulation quotient of size $1$** (`pc = 1` unreachable), yet for **every** finite `K ≥ 1`, no sound abstraction over `oldPred_K` (even with exact Presburger QE for `Φ(b,c)/Ψ(b)`, `=/≠` splitting, sign/gcd normalization, `±1` integer rewriting, guard-`true` simplification, semantic deduplication, or §4.1 `pc` retention) is bisimilar to $M_3$: `s_good = (0, K+2, 2K+4, K+3)` and `s_bad = (0, K+2, 2K+6, K+3)` agree on all of `F_{K+1} ⊇ oldPred_K ∪ newPred_K`, while `s_bad` reaches `pc = 1` in `K+5` steps (`2K+7` total from `t_0`). (A natural-number variant staying strictly in `ℕ^3` is also included.)
   - **Missing hypothesis / Proof Sketch bug:** NK00 Theorem 3 requires *"finite **total** (reachable and unreachable) bisimulation quotient"*, because `[BFH90, LY92]` symbolic partition refinement (invoked on p. 10) computes the total quotient `Π_tot` on all of `S`, not the reachable quotient `Π_reach`.
2. **Q2 (Necessity of finite reachable and unreachable quotients):**
   - **Sufficiency (repaired Theorem 3):** For bounded-nondeterminism, fairness-free programs (NK00 §3) under intended `T_A` and exact `Ψ(b)/Φ(b,c)`, finite `Π_tot` **is sufficient** with `K ≤ |Π_tot| - |Π_0| + 1 ≤ |Π_tot|`.
   - **Instance-wise necessity: NO** (PPV07 Figure 4 has infinite unreachable quotient yet succeeds at `K = 1`).
   - **Class-wise necessity: YES** (dropping finite unreachable quotient breaks Theorem 3, witnessed by $M_3$).
   - **Unbounded termination (`newPred = ∅`):** Even finite `|Π_tot| = 2` (with `AP = {pc = 0}`) does not force `newPred = ∅` (`x ≥ 0 ↪ x := x - 1` generates `x - k ≥ 0` forever, pairwise inequivalent even restricted to the guard region `pc=0 ∧ x ≥ 0`).

## Gate 1 Novelty Receipt (`2026-12-28T05:44Z`–`2026-12-28T05:56Z`)

- `tools/novelty_grep.py`: `0` hits.
- `tools/isitsolved_watch.py query`: `0` hits.
- Live `tools/arxiv_fetch.py query 'all:"Namjoshi" AND all:"Kurshan" AND all:"bisimulation"' --no-cache`: `0` hits.
- `OpenAlex` PPV07 (`W2147647812`, `doi:10.2168/LMCS-3(1:5)2007`): `23` citers (`2025: 1`, `2026: 0`, all inspected; `0` NK00 Thm 3 errata/resolutions).
- `OCv2` PPV07 (`10.2168/LMCS-3(1:5)2007`): `9` citers (all inspected; latest `10.1007/s10703-025-00482-5` Beutner–Finkbeiner *FMSD* 2025, distinct).
- `Crossref` NK00 (`10.1007/10722167_33`): `44` refs, `update-to: None`.
- `OpenAlex` NK00 (`W1590336223`, `10.1007/10722167_33`): `117` citers; all `18` citers `2015–2026` AND `41` keyword-filtered citers (`bisimulation OR quotient OR erratum OR unreachable`) inspected (`0` NK00 Thm 3 counterexample/erratum).
- `OCv2` NK00 (`10.1007/10722167_33`): `45` citers (top 15 recent inspected, `2020–2023`, `0` collisions).
- `DataCite` (`Namjoshi+Kurshan+bisimulation`): `0` hits.
- `Zenodo` (`"Namjoshi" "Kurshan" "bisimulation"`): `210` fuzzy hits; top 5 inspected (`10.3217/jucs-012-11-1521` *"Process Equivalences as Global Bisimulations"* 2006, unrelated; remaining unrelated).
- `search_web` (`"Namjoshi" "Kurshan" "Theorem 3" OR "unreachable" "bisimulation" "CAV 2000"`): `0` errata/resolutions found.
- **Residuals:** Paywalled Springer LNCS 1855 VoR (`10.1007/10722167_33`) not downloaded (verified author-hosted `nk2000.pdf`, 15 pp., SHA-256 `e79b47012bef54cb2b9bb46f360f56a897179b66234ad604bd485ec499e4c5be`); `OA` NK00 older pre-2015 citers not all read in full text. Not externally peer-reviewed; not Lean 4 formalized; bounded-nondeterminism fairness-free NK00 §3 scope only.

## Self-Check Script

Command: `.venv/bin/python -B -W error -u targets/pasareanu-pelanek-visser-lmcs2007-nk-bisim-completeness/verify.py` (exit `0`, `2026-12-28T06:07:01Z`):
- `AST_SELF_AUDIT=PASS nodes=3816` (pure-integer stdlib `['ast', 'sys']`, `open_calls=1`, `allowed_bin=(Add, Sub, Mult)`, zero floats/complex)
- `PPV07_NK00_OK fig4_k=10 m3_k=20 m3_pts=2662 m3_nat_k=10 q2_k=20 | ALL_CHECKS_PASSED`
  - PPV07 Fig. 4: singleton reachable `{(0,0,0)}`, WP chain `y + kx ≥ 0`, distinct unreachable distances `k+2`, `K=1` success under `Φ(b,c)` (box `[-6..6]^2`), failure under literal `Φ(c)` typo (`X=(0,-1,K-1)` for `K=1..10`).
  - $M_3$ (`K=1..20`): `sim == seq` & `δ=2x-y+1` invariance on `2662` grid points (`{0,1}×[-5..5]^3`), symbolic BFS closure into `F_K` / `F_{K+1}` (with negation, sign flip, `=/≠` splitting, `±1` integer rewrite), full agreement of `s_good` and `s_bad` on `F_{K+1}`, `s_good` reached in `K+2` steps, `s_bad` hits `pc=1` in `K+5` steps.
  - Natural-number `M_3` (`K=1..10`): strictly in `ℕ^3`, `s_good`/`s_bad` agree on `F_{K+2}`, `pc=1` hit in `K+5` steps.
  - Q2 `newPred ≠ ∅` witness (`|Π_tot| = 2`, `x-k ≥ 0` pairwise inequivalent on `x ≥ 0` for `k=0..19`).
