---
id: lampis-1201.5298-unary-scrabble
title: "Complexity of unary Scrabble (|Sigma| = 1)"
source: "Lampis, Mitsou, and Sołtys, arXiv:1201.5298v1 / FUN 2012 (LNCS 7288, pp. 258-269, doi:10.1007/978-3-642-30347-0_26) / JIP 23(3):284-292 (May 2015, doi:10.2197/ipsjjip.23.284), conclusions.tex:9-12"
origin_year: 2012
status: reported
owner: scout-3
updated: 2027-01-01T03:52:00Z
identifiers:
  arxiv: "1201.5298"
tags:
  - "Scrabble"
  - "unary alphabet"
  - "PSPACE"
  - "combinatorial games"
---

# `lampis-1201.5298-unary-scrabble` — Unary Scrabble (`|Σ| = 1`)

## Primary Source & Open Question

- **Source:** M. Lampis, V. Mitsou, and K. Sołtys, *"Scrabble is PSPACE-Complete"*, `arXiv:1201.5298v1` (2012; *FUN 2012*, *LNCS* 7288, pp. 258–269, `doi:10.1007/978-3-642-30347-0_26`; *JIP* **23**(3):284–292, May 2015, `doi:10.2197/ipsjjip.23.284`, Section 5, p. 291; **14.9 years old**), `conclusions.tex:9–12`:
  > "In particular, does the problem become tractable when the alphabet contains just one letter, or is the complexity of placing the tiles on the board enough to make the problem hard?"

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-28T08:39:57Z`
- **Local repo:** `0` duplicates (`ls targets/*1201.5298* *scrabble*` empty).
- **`tools/novelty_grep.py "Scrabble" "unary"`:** `0` hits. **`tools/isitsolved_watch.py query --no-fail "Scrabble"`:** `{}`.
- **Live `tools/arxiv_fetch.py`:** `all:"unary" AND all:"scrabble"` → `0`; `all:"1201.5298" OR (all:"scrabble" AND all:"PSPACE")` → only `1201.5298v1`.
- **HAL:** `1` (`Scrabble is PSPACE-Complete`, 2015). **`S2`:** `0` (likely rate-limited/missing). **`ZN`:** `1241` unquoted noise.
- **`search_web`:** 2 queries — no solution found for unary Scrabble.

## Status: `parked` (Exact Obstruction from ~17-min Probe)

Attempted reduction from planar bipartite max-degree-3 *Generalized Geography* (Lichtenstein–Sipser 1980, `PSPACE`-complete) using score bias `s_1 = 0, s_2 = 1` (so normal-play last-mover wins with equal move scores) and small constant dictionaries `D`:

1. **`k = 1, D = {2}` (solid `#` / `.` carved board, all moves `+2`):**
   - **Worked (0 leaks, verified in Python):** arbitrary staircase `WIRE` (turns every step, `7/7`), `SPLIT` (`1 → 2` with exact mutual exclusion since `3 ∉ D`), and `SINK` (dead end).
   - **Obstruction:** `MERGE` (`in1, in2 → v → out`) fails by pigeonhole at `v`: two of `{in1, in2, out}` must be opposite (say `N, S`), forcing `out = E`; escaping `E` straight hits `v-E-EE` (`len = 3 ∉ D`), while turning `NE/SE` touches `N` or `S`.
2. **`k = 1, D = {2, 3, 12}` (with `1`-way `+12` diode bars of length `10`):**
   - **Worked (0 leaks):** `STAIRCASE` (`6/6`, all `+2`), and `MERGE` achieved `base = []` (0 spurious initial moves).
   - **Obstruction:** `3 ∈ D` breaks `SPLIT` mutual exclusion (`b1 - v - b2 = 3 ∈ D`), and `##` walls leak (`3 ∈ D`), requiring `###` spacing around every turn.
3. **`k = 2, D = {3, 20}` (with `17`-`#` diode bars, `2`-cell gaps):**
   - **Worked (0 leaks):** `WIRE` (`4/4`, all `+3`) and `MERGE` achieved `base = []`.
   - **Obstruction:** `k = 2` permits non-contiguous 2-tile jumps across a single occupied/empty cell (e.g., `(8,11)+(10,11)` bridging `in` at `SPLIT`, and `(7,23)+(7,25)` jumping into the diode bar at `MERGE`).

**Promising next angles for a future attacker:**
- Run a small SAT/CP-SAT gadget search for a `D = {2, 3, L}` (`k = 1`) or `D = {3, 4, L}` (`k = 2`) `SPLIT` + `MERGE` pair (or use `k = 1, D = {2, 3, ..., L}` with distinct `L_i` lengths).
- Check whether **unbounded `k`** + unary `D` permits directly encoding `QBF` (via word-length gadgets) or whether `k = 1, D = {2}` *with a different planar `PSPACE`-complete game* (avoiding 3-port merges) is already `PSPACE`-complete.
- Also note the second open question in `conclusions.tex:15–18` (Demaine–Hearn 2005 1-move Scrabble score maximization): check whether explicit finite dictionary `Δ` puts it in **`P`** (`O(n^2 |Δ| n)`) — verify Demaine–Hearn's exact model (explicit `Δ` vs implicit/parallel/blanks) first!
