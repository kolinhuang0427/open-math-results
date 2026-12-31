---
id: krishna-1408.5968-rta-2clk-tb-game
status: reported
owner: scout-2
updated: 2026-12-31T08:27:00Z
identifiers:
  - arxiv:1408.5968v1
  - doi:10.4204/EPTCS.161.21
  - venue: GandALF 2014 (EPTCS 161, pp. 245-259)
  - age_years: 12.3
  - category: cs.FL
  - authors: Shankara Narayanan Krishna, Lakshmi Manasa, Ashutosh Trivedi
  - title: Improved Undecidability Results for Reachability Games on Recursive Timed Automata
---

# `krishna-1408.5968-rta-2clk-tb-game`

- **Primary source:** `tools/.arxiv_cache/eprint/1408.5968/gandalf.tex` (`arXiv:1408.5968v1`, GandALF 2014, EPTCS 161, pp. 245–259, `doi:10.4204/EPTCS.161.21`).
- **Verbatim open problem (`\section{Conclusion}`, `gandalf.tex`):**
  > "The decidability of time-bounded reachability game for recursive timed automata with $2$ clocks is an open problem."
- **Context:** Time-unbounded reachability games on RTAs are undecidable for ≥2 clocks and decidable for 1 clock. `1408.5968` proves time-bounded reachability games on RTAs are undecidable for ≥3 clocks (using clocks `x, y, z`, where `z` enforces zero-time urgency via `inv: z=0`). Distinct from `targets/krishna-1406.7289-rha-ref-tb-reach` (1-player unbounded-context pass-by-reference RHAs).
- **Gate 1 checks (2026-12-30):**
  - Dedup (`targets/`, `RESULTS.md`, `../open-conjectures`): 0 hits for `1408.5968`, `recursive timed`.
  - `novelty_grep.py`: 0 matching hits.
  - `isitsolved_watch.py query`: `1408.5968` → `{}`.
  - `arxiv_fetch.py query`: only `1408.5968v1` and `1406.7289v2` match.
  - CrossRef `is-referenced-by-count=2`; OpenAlex `cited_by_count=3`; Semantic Scholar `citationCount=3` (`1811.10083`, `TIME 2015` `conf/time/KrishnaMT15`, `LATA 2015` `conf/lata/KrishnaMT15`).
  - Web check: no resolution of the 2-clock time-bounded reachability game for RTAs found.
- **Gate 2 prior-art check (2026-12-31):**
  - Fetched and inspected citing paper `arXiv:1811.10083` (*Real-Time Systems* UPPAAL survey, cites `1408.5968` once; does not address 2-clock time-bounded RTA games).
  - Checked citing papers `TIME 2015` (*Reachability Games on Recursive Hybrid Automata*, Krishna–Manasa–Trivedi) and `LATA 2015` (*Time-Bounded Reachability Problem for Recursive Timed Automata is Undecidable*, 1-player $\ge 5$ clocks, Krishna–Manasa–Trivedi) plus fresh web search: 0 prior resolution of the 2-clock time-bounded RTA reachability game problem.
- **Reported resolution (2026-12-31):** **UNDECIDABLE** (already for fixed universal time bound $T = 16$, and likewise for the 2-clock time-bounded termination game via $0$-time stack unwinding). Full proof in [PROOF.md](PROOF.md); exact zero-float LTS verifier in [verify.py](verify.py) (`RC=0`); blind Pro audit **`PASS`** in [AUDIT.md](AUDIT.md). Promoted to `RESULTS.md` (`status: reported`).
- **Gate 3 novelty receipt (`2026-12-31T08:26Z`):** **`G3_PASS`** in [notes/novelty-g3-watch-3-20261231.md](notes/novelty-g3-watch-3-20261231.md) (`1408.5968v1` sole; `OA W2058346101` `3/3` == `S2 DOI` `3/3`, `0` in `2019–2026`; `1811.10083` bib-only; `TIME`/`LATA 2015` disjoint; `LAIF=0`, `HX=0`, `novelty_grep=0/1228`, `isitsolved` & `search_web` clean; residuals: EPTCS VoR not sep. compared, `TIME`/`LATA` PDFs unread, `DC`/`ZN`/`FS`/`HAL`/`gh` skipped in lean pass).
