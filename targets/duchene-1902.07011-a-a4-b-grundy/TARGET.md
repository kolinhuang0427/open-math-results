---
id: duchene-1902.07011-a-a4-b-grundy
status: reported
owner: scout-2
updated: 2026-12-30T12:33:00Z
identifiers:
  - arxiv:1902.07011v4
  - doi:10.23638/DMTCS-22-4-5
  - venue: DMTCS 22(4)#5 (2020)
  - age_years: 7.9
  - category: cs.FL
  - authors: Éric Duchêne, Victor Marsault, Aline Parreau, Michel Rigo
  - title: Taking-and-merging games as rewrite games
---

# `duchene-1902.07011-a-a4-b-grundy`

- **Primary source:** `tools/.arxiv_cache/eprint/1902.07011/` (`arXiv:1902.07011v4`, updated 2020-09-21; *Discrete Mathematics & Theoretical Computer Science* **22**(4), Paper 5, 2020, `doi:10.23638/DMTCS-22-4-5`).
- **Verbatim open question (`Question`, right after `fig:aut121` in subsection on `{a, a^2, b}`):**
  > "What could happen if we just replace the rule $a^2 \to \varepsilon$ by $a^4 \to \varepsilon$? Surprisingly, we did not find an automaton for the game $\{a, a^4, b\}$ even though the Grundy values of this game seem to be bounded as suggested by computer experiments. For words of length at most 20, the Grundy function is bounded by $3$. This leads to the following open question."
  >
  > "**Question.** Are the Grundy values of the game $\{a, a^4, b\}$ bounded? Are the corresponding sets regular?"
- **Resolution:** **YES to both.** For all $w \in \{a, b\}^*$, the Sprague–Grundy value $\mathcal{G}(w)$ lies in $\{0, 1, 2, 3\}$ (bounded by $3$), and all four Grundy languages $\mathcal{L}_0, \mathcal{L}_1, \mathcal{L}_2, \mathcal{L}_3$ are regular, recognized by an explicit **32-state** block-reading DFA over $\{a, b\}$ (with blocks reduced modulo $5$ and blocks of size $\equiv 1 \pmod 5$ acting as the identity), equivalently a **100-state** minimal DFA directly over $\{a, b\}$ (derived from the $32 \times 5 = 160$-state product automaton). Complete proof in [PROOF.md](PROOF.md); zero-float pure-stdlib exact induction certificate in [verify.py](verify.py) (`ALL_CHECKS_PASSED`: `10,618` reachable `(p, d, R)` triples, `0` mex failures, `4,095/4,095` exact rewrite-game checks).
- **Gate 1 checks (2026-12-30):**
  - Dedup (`targets/`, `RESULTS.md`): 0 hits for `1902.07011`, `taking-and-merging`, `rewrite game`.
  - `novelty_grep.py`: 0 hits.
  - `isitsolved_watch.py query "1902.07011"`: `{}`.
  - `arxiv_fetch.py query 'all:"taking-and-merging" OR all:"rewrite games" AND all:"Grundy"'`: only `1902.07011v4` (plus unrelated astronomy paper).
  - CrossRef `is-referenced-by-count=0`; OpenAlex `cited_by_count=2`; Semantic Scholar `citationCount=7` (`7/7` returned: none resolves `{a, a^4, b}`).
  - `gh search/code "1902.07011"`: 20 hits (top 10 all `arXiv-stats` / `arXiv-daily` / BibTeX dumps).
