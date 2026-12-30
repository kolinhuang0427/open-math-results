---
id: osada-1408.5965-hourglass-3clocks
status: reported
owner: scout-2
updated: 2026-12-30T11:39:00Z
identifiers:
  - arxiv:1408.5965v1
  - doi:10.4204/EPTCS.161.16
  - venue: GandALF 2014 (EPTCS 161, pp. 175-188)
  - age_years: 12.3
  - category: cs.FL
  - authors: Yuki Osada, Tim French, Mark Reynolds, Harry Smallbone
  - title: Hourglass Automata
---

# `osada-1408.5965-hourglass-3clocks`

- **Primary source:** `tools/.arxiv_cache/eprint/1408.5965/hourglass-decidability.tex` (`arXiv:1408.5965v1`, GandALF 2014, EPTCS 161, pp. 175–188, `doi:10.4204/EPTCS.161.16`).
- **Verbatim open problem (`\section{Conclusion and Future Work}`, offset 56028):**
  > "The next step would be to investigate the possibility of having more than two clocks. The timed automata that we currently have defined is capable of more than the hourglass automata definition, and maintains a lot of information, which is not necessary, so it is possible that we could use another model to represent the hourglass automata such that language emptiness verification is decidable with more than two clocks."
  >
  > "The ability for hourglasses to be placed on their side, allowing the stopping of clocks, will also be an interesting area to investigate when more than two clocks are introduced."
- **Exact model variants to distinguish rigorously (from Sections 3.1, 4, 5):**
  1. **Variant A (Section 4 extended TA with `x := c_x - x`, `x := 0`, and `D: X -> {-1, -0, 0, 1}`, i.e. with stopping/toggling and standard Alur–Dill blocking invariants):** 3+ clocks.
  2. **Variant B (Section 4 extended TA with `x := c_x - x`, `x := 0`, and `D: X -> {-1, 1}`, i.e. NO stopping/toggling):** 3+ clocks.
  3. **Variant C (Section 3.1 pure Hourglass Automata with `mu_flip`, `mu_toggle`, NO `x := 0`, bounds `c in {0, c_x}` — both under blocking-time invariants AND under clamping semantics where `dx/dt = 0` at `0` and `c_x`):** 3+ clocks.
- **Gate 1 checks (2026-12-30):**
  - Dedup (`targets/`, `RESULTS.md`, `../open-conjectures`): 0 hits for `hourglass`, `1408.5965`, `osada`.
  - `novelty_grep.py`: 0 matching hits (only unrelated `hat-guessing-hourglass` repo name).
  - `isitsolved_watch.py query`: `1408.5965` → `{}`, `hourglass` → `{}`.
  - `arxiv_fetch.py query 'all:"hourglass automata"'`: `total_results=1` (`1408.5965v1` itself); `'all:"hourglass" AND all:"timed automata"'`: `1`.
  - CrossRef `is-referenced-by-count=1`; OpenAlex `cited_by_count=2`; Semantic Scholar `citationCount=3` (`2009.13260` UTA reachability tool, `CREST` 2021 DSML, `OsadaRF15` *Hourglass Systems* ACSC 2015 CRPIT 159 pp. 119–123).
  - `gh search/code`: `"hourglass automata" undecidable` → `1` (unrelated `Niels-NTG/GDMC2024` `cs.FL-2014.json` arXiv index dump); `"1408.5965"` timed out (408).
  - Web check: no published undecidability or decidability proof for 3-clock hourglass automata found.
