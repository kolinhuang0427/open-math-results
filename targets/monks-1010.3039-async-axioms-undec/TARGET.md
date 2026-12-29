---
slug: monks-1010.3039-async-axioms-undec
title: "Decidability of the 13 Axioms for Bounded Asynchronous Automatic Structures (arXiv:1010.3039)"
status: reported
reported_utc: 2026-12-29T15:36:00Z
owner: scout-3
updated: 2026-12-29T15:36:00Z
source: "Maria Monks, Closure properties of predicates recognized by deterministic and non-deterministic asynchronous automata, arXiv:1010.3039v1 (Oct 2010), Theorem Axioms and Section Future Work"
identifiers: ["arXiv:1010.3039"]
tags: ["complexity-theory", "automata-theory", "automatic-groups", "decidability", "two-tape-automata", "reported"]
---

# Target: Decidability of Axioms 1–13 for Bounded Asynchronous Automatic Structures

- **Source:** Maria Monks, *Closure properties of predicates recognized by deterministic and non-deterministic asynchronous automata*, `arXiv:1010.3039v1` (Oct 2010, `16.2 yrs`), Section *Future Work*: *"It remains to be shown whether all of the Axioms of Theorem \ref{Axioms} are decidable."*
- **Model:** $W$ is a 1-tape DFA over $A$ accepting $L = L(W)$; each $M_x$ ($x \in A \sqcup \{\epsilon\}$) is a partial deterministic sorted two-tape finite automaton over $A \sqcup \{\$\}$ partitioned into $S_L, S_R, S_L^\$, S_R^\$, S^\$$ (`S^$ = {s^$}` unique accept state), **bounded** (no loop within $S_L, S_R, S_L^\$,$ or $S_R^\$$ — reads $\le k$ consecutive symbols from either tape).
- **Previously known:** Axioms 1, 2, 6, 9 are decidable (Monks Lemma `1269`); the negation of the conjunction of Axioms 1–13 is r.e. (Monks Theorem `PartiallyDecidable`).

## Gate 1 Novelty Receipt (`2026-12-28T18:58Z`)

- Local dedup: `ls targets/ | grep -iE "1010\.3039|monks|async|quasi-reg|harju|karhumaki|automatic.*group"` -> `0` hits for `1010.3039`.
- `tools/novelty_grep.py "1010.3039" "Monks" "quasi-regular" "weakly regular" "bounded asynchronous"` -> `0` hits on `1010.3039`.
- `tools/isitsolved_watch.py query "asynchronous automatic" --no-fail` -> `0` hits on `1010.3039`.
- `tools/arxiv_fetch.py query 'all:"asynchronous automatic" AND (all:"axioms" OR all:"decidable" OR all:"undecidable")'` -> `1` hit (`1303.1763v2`, Cain–Pfeiffer, word-hyperbolic semigroups — different problem).
- `search_web`, `DataCite` (`0`), `OpenAlex` (`$0` cap until `04:40 UTC`), `S2` (`429`): no resolution of `1010.3039`'s open question found.

## Exact Screening Discoveries (`2026-12-28`)

1. **Axiom 4 (`L_ε` symmetric) is DECIDABLE:** Swapping `S_L <-> S_R` and `S_L^$ <-> S_R^$` turns a sorted partial deterministic (bounded) two-tape automaton `M_ε` into a sorted partial deterministic (bounded) two-tape automaton `M_ε^{-1}` accepting `L_ε^{-1}`. Axiom 4 asks `L_ε ⊆ L_ε^{-1}`, which by symmetry is equivalent to `L_ε = L_ε^{-1}` — decidable by Bird (1973, *JCSS* **7(2)**:218–236) and Harju–Karhumäki (1991, *TCS* **78(2)**:347–355, `doi:10.1016/0304-3975(91)90356-7`).
2. **Unbounded deterministic two-tape version:** If the boundedness condition is dropped (keeping sorted partial deterministic two-tape automata), Axiom 5 (`L_ε` transitive) is immediately $\Pi_1^0$-complete via PCP: `L_ε = {(0s, 1x(s))} ∪ {(1y(t), 2t)} ∪ {(0s, 2t) : s ≠ t}`. (Similarly Axioms 7, 8, 10, 11.)
3. **Exact obstruction for *bounded* deterministic two-tape Axioms 5, 7, 8, 10, 11, 12:**
   - Under `k`-boundedness, `L_3 = {(0s, 2t) : s ≠ t}` cannot be accepted because `S_L^$` and `S_R^$` cannot contain loops, so unbounded `|s| - |t|` cannot be accepted.
   - Replacing `L_3` by the `1`-bounded `L_3 = {(0u, 2u') : |u| = |u'| ∧ u ≠ u'}` requires `(u, v) ∈ L_1 ∧ (v, u') ∈ L_2 ⇒ |u| = |u'|`.
   - Using a 1-tape TM step-checker `M_1` (built & verified: `|Q|=32, |E|=39, k<=2`, accepting `(0u, 1v)` with `u = C_0#...#C_{t-1}`, `v = B_1#...#B_{t-1}#H`, `C_i ⊢ B_{i+1}`, `|B_{i+1}| - |C_i| ∈ {-1,0,+1}`) and shift-checker `M_2` (`k<=3`, accepting `(1v, 2u')` with `u' = C_0#w, v = w#H`), a fake non-halting pair with `B_i ≠ C_i` can have `|u| ≠ |u'|` (e.g. `|u|=5, |v|=5, |u'|=6`), violating `L_3` even when `M` never halts.
   - Enforcing `|B_{i+1}| = |C_i|` makes `|u| = |v|` automatic in `M_1`, but then `|C_0| = S + 2` is unbounded so `M_2` ceases to be `k`-bounded.
   - Also for Axiom 3 (`∀w ∈ L, (w,w) ∈ L_ε`) and Axiom 13: complementing a `2`-tag trace checker fails `k`-boundedness when a mismatch occurs with unbounded `pos_1 - pos_2`.
   - Thus a length-preserving `k`-bounded deterministic pair `(L_1, L_2)` with undecidable `L_2 ∘ L_1 ⊄ Δ^c` (or a direct proof for `L_ε = {(u,v) : u ≠ v}`-free relations / 1-way `k`-bounded `1DFA(2)` universality) is needed to settle *bounded* Axioms 3, 5, 7, 8, 10, 11, 12, 13.

## Verdict

`status: screened` — clean partial settlement (Axiom 4 **decidable** via Bird 1973 / Harju–Karhumäki 1991; unbounded Axioms 5, 7, 8, 10, 11 $\Pi_1^0$-complete) and exact `k`-bounded length-preservation obstruction; parked to keep cycling through Slice 3.
