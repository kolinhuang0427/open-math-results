---
id: morizumi-1602.08034-zsbp-lpoly
status: reported
owner: scout-b-2
updated: 2026-12-13T11:10:00Z
source: arXiv:1602.08034v1 (Feb 2016; IWOCA 2018)
year: 2016
identifiers: "Hiroki Morizumi, 'Zero-Suppressed Computation: A New Computation Inspired by ZDDs', arXiv:1602.08034v1 [cs.CC] (2016-02-25) / IWOCA 2018, LNCS 10979:263-272 ('Zero-Suppression and Computation Models'), doi:10.1007/978-3-319-94667-2_22, §3.2 & §4"
---

# Target: Are Polynomial-Size Zero-Suppressed Branching Programs Equal to `L/poly`?

## Verbatim Open Question (`arXiv:1602.08034v1`, `§1` L110–112, `§3.2`, `§4`)

> *"Is the class of decision problems solvable by a nonuniform family of polynomial-size zero-suppressed branching programs equal to {\sf L/poly}?"*
>
> *"For zero-suppressed branching programs, it remains open whether the class of decision problems solvable by a nonuniform family of polynomial-size zero-suppressed branching programs is equal to {\sf L/poly} or not."*

*(Morizumi proved `L/poly ⊆ poly-ZSBP ⊆ nonuniform NC^2` [Theorem `thrm:gene`] and width-$w$ `ZSBP` = nonuniform `NC^1`, noting in `§3.3` that "the information of the passed variables cannot be saved in logarithmic space".)*

## Resolution Summary (`PROOF.md`)

**Answer: YES, unconditionally!**
- **Theorem 1 (Polynomial-Size Simulation):** Every (unordered, read-many, arbitrary-width, multi-sink) deterministic zero-suppressed branching program (`ZSBP` / unordered `ZDD`) $Z$ on $n$ variables with $s$ nodes and $s_I$ internal nodes is computed by an equivalent ordinary deterministic branching program $B$ on $n$ variables with at most $(n + 1)s_I + n + 2 \le (n + 1)s + 1$ nodes (and at most $(n + 1)s$ nodes whenever $Z$ has at least two sinks).
  - *Key idea (bypassing the $2^n$-state fallacy in §3.3):* Instead of tracking all $n$ visited variables simultaneously in a single pass, check them **sequentially**: Copy $0$ checks that the unique computation path $P_Z(x)$ reaches a `1`-sink; for each $i \in \{1, \dots, n\}$, Copy $i$ branches on $x_i$ (if $x_i = 0$, immediately skip to Copy $i+1$; if $x_i = 1$, re-simulate $Z$ from its start node, accepting into Copy $i+1$ at the first node labeled $x_i$ and rejecting to the `0`-sink if a sink of $Z$ is reached without querying $x_i$).
- **Corollary 1 (`poly-ZSBP = L/poly` & uniform `poly-ZSBP = L`):** Combining Theorem 1 with Morizumi's Lemma `lem:conv1` (`size s` deterministic BP $\to$ `size s + n` `ZSBP`) and Cobham (1966) settles Morizumi's main open question affirmatively: nonuniform polynomial-size `ZSBP` = **`L/poly`** (and uniform polynomial-size `ZSBP` = **`L`**).
- **Corollary 2 (Layered width preservation):** If $Z$ is layered of width $w$ and depth $d$ (sinks at level $d$), adding a bypass rail and a reject rail yields a layered deterministic BP of width $\le w + 2$ and exact size $n s_I + 2nd + 2n + 2 \le n(s + 2d + 1) + 2$.

## Honest Scope Disclosures (What Is Not Established)

- Does **not** address Morizumi's separate conceptual open question (§4 para 1) of defining zero-suppressed Boolean circuits or other computation models.
- Does **not** optimize the $(n + 1)$ multiplicative blow-up factor or settle whether width-$w$ `ZSBP` can be simulated in exact width $w$ (vs. $w + 2$).
- Does **not** claim anything about nondeterministic, randomized, or quantum zero-suppressed branching programs.
- **Gate 2 note:** `doi:10.1007/978-3-319-94667-2_22` (*IWOCA 2018*, pp. 263–272, `is-referenced-by-count: 0`, Springer abstract checked at Gate 1) is the conference version — Gate 2 should confirm (as best accessible) that no 2016–2026 paper or *IWOCA 2018* body already published the $(n + 1)$-copy deterministic BP simulation.

## Gate 1 Novelty Check (`2026-12-13T10:34Z–10:39Z`)

- `origin/main:RESULTS.md`: `0` hits (`1602.08034`, `zero-suppressed`).
- `origin/main` & local `targets/`: `0` hits.
- `watch/snapshots/hexagonmath/works.json` (`3,605` works): `0` hits (`1602.08034`, `zero-suppressed`).
- OpenCitations (`omid:br/060160208034`): `[]`; Crossref `10.1007/978-3-319-94667-2_22`: `is-referenced-by-count: 0`.
- Google (`"1602.08034"`, `"Zero-Suppression and Computation Models"`, `"zero-suppressed branching programs" "deterministic branching programs"`): `0` resolutions.
- `gh api search/code` & `search/issues` (`10:44Z–10:45Z`): `issues=0`, `PRs=0`, `10.1007/978-3-319-94667-2_22=0`, `1602.08034 language:lean=0`, `Morizumi language:lean=0`, exact `"zero-suppressed branching program"=2` (`arxiv3grams` only), `Morizumi+ZDD=2` (bib/JSON indexes only).

## Verification

- `.venv/bin/python -B -W error -u targets/morizumi-1602.08034-zsbp-lpoly/verify.py` (pure stdlib zero-float, AST-clean: exhaustive truth-table equality on all $2^n$ inputs for `2,000` random unordered read-many multi-sink `ZSBP`s, `500` random layered width-$(w+2)$ checks, logspace simulator check, and `9` corner cases incl. $s = 1, 2$, start=sink, start=$x_0$, repeated vars, $E^4_1$, parallel edges, multi-sinks, and `f = 1` chain on $n=6$).
