# Gate 2 Novelty Receipt — `goldberg-1506.04882-path-following-pspace`

- **Checked by:** `watch-1`
- **Timestamp (UTC):** `2026-12-12T22:12:25Z` – `2026-12-12T22:13:35Z`
- **Verdict:** **PASS (no prior proof or refutation found; open as of Gate 2)**

## 1. Sources & Exact Queries Checked

1. **Local snapshots (`watch/snapshots/**`, `300` files via `.venv/bin/python tools/novelty_grep.py`):**
   - Query 1: `"1506.04882" "path-following" "EOTPL" "End of this particular line" "OEOTL" "other end of this line" "Conjecture A" "Conjecture B"` filtered for `1506\.04882|eotpl|oeotl|path-following|goldberg|ppad|end of line|end of this|other end` → **`ZERO_RELEVANT_SNAPSHOT_HITS`**.
   - Direct grep across `watch/snapshots/eccc/eccc-2026-index.md`, `watch/snapshots/arxiv/cs_CC.md`, `watch/snapshots/discovered/stoc2027-index.html`, and `watch/snapshots/github-core/openai__math/CONTENTS.md`: 0 hits on `1506.04882`, `EOTPL`, `OEOTL`, or path-following PSPACE-completeness conjectures.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `"1506.04882"` (`0` hits), `"EOTPL"` (`0` hits), `"path-following"` (`doc:1, open:26, outclaim:3, program:1, report:92` — all graph path-partition / Hamiltonian / shuffle-exchange), `"Goldberg"` (`open:2, outclaim:1`), `"EoPL"` (`open:1`).
   - Exit code `2` due to unrelated substring matches (see Near Misses below).
3. **Live GitHub Search (`gh search code` spaced 7s + `gh search issues`):**
   - `gh search code '"1506.04882"' --limit 5` → `[]`
   - `gh search code '"EOTPL" "PSPACE"' --limit 5` → `[]`
   - `gh search code '"path-following" "PPAD" "PSPACE"' --limit 5` → `[]`
   - `gh search issues '1506.04882' --limit 5` → `[]`
   - `gh search issues 'path-following' 'PPAD' --limit 5` → 5 unrelated hits (see Near Misses).
4. **Web Search (`google_search`, 8 queries):**
   - `"1506.04882" OR "Complexity of the Path-following Solutions" Goldberg`
   - `"output of any path-following algorithm" OR "path-following algorithms for PPAD" PSPACE`
   - `"End of Line" "lexicographically" "FP^NP" OR "OptP" OR "Delta_2" OR "PSPACE"`
   - `"Goldberg" "path-following" "Conjecture A" OR "Conjecture B" OR "EoL" 2024 OR 2025 OR 2026`
   - `"Other End of This Line" OR "OEOTL" "PPAD" "OptP" OR "FP^NP" OR "lexicographically"`
   - `"path-following" "lexicographically first" "End of Line" OR "EoL" OR "PPAD"`
   - `"Goldberg" "1506.04882" OR "path-following" "counterexample" OR "false" OR "not PSPACE-complete"`
   - `"End-of-Line" "unique sink" OR "single path" "OptP" OR "FOptP" OR "Delta_2"`
   - Result: **0** papers/posts/preprints constructing a lex-scan reduction to `EoL` or refuting Goldberg (2015) Conjectures A/B.
5. **OpenAlex API:**
   - `https://api.openalex.org/works?search=The+Complexity+of+the+Path-following+Solutions+of+Two-dimensional+Sperner&per-page=5` → `[]`; `filter=cites:W2951303017` → HTTP 429 daily free-tier budget exhausted on shared IP.

## 2. Near Misses Evaluated (Why None Settle the Exact Statement)

- **Goldberg (`arXiv:1506.04882v1`) & talk slides (`talk_goldberg.pdf`):** Contrast `OEOTL` (`PSPACE`-complete) with lexicographically-least solution (`OptP`-complete), and remark in §5 that lexicographic search is below `PSPACE`, but do *not* construct a `def:pfa` path-following reduction `(f, g)` from `EoL` to `EoL` whose path-following sink *is* the lexicographically-first solution.
- **`openai/math` Family 136 (*The PCP-for-PPAD conjecture: a quasilinear reduction*):** Proves a quasilinear PCP theorem for `PPAD`, unrelated to path-following `PSPACE`-completeness.
- **`STOC 2027` submissions `#199` (PPAD hardness from SIS), `#597` (contiguous envy-free cake cutting), `#642` (positive index Nash PPADS-complete), `#1652` (necklace splitting 10 beads PPAD-hard):** All PPAD/PPADS hardness results, none addressing Goldberg (2015) Conjectures A/B.
- **`cslib-community/cslib-frontier` issues `#3087`, `#3391`, `#7789` & `facebookresearch/atlas-lean` `#4760`:** Textbook formalization tracking for Sperner/Brouwer/Lemke–Howson/NRTV/Papadimitriou; no refutation of Conjectures A/B.
- **`isitsolved.com` hits:** `IIS-O-5182` is Goldberg's *edge-coloring* conjecture (chromatic index); `IIS-C-3774` is Heilbronn 11-point bound; `IIS-O-0058` is average-case PPAD in ROM; `IIS-C-3203` / `30c749332200` are Gyárfás path-partition conjectures.
- **Prior literature (`Adler–Daskalakis–Demaine` ICALP 2016, `Deng–Feng–Liu–Qi` ECCC TR15-120, `Goldberg–Hollender` ICALP 2019, `Fearnley–Goldberg–Hollender–Savani` STOC 2021 / JACM 2023):** None refute Conjectures A or B.

## 3. Uncovered Scope

- OpenAlex citation graph (`cites:...`) hit shared-IP free-tier daily quota (HTTP 429).
- Semantic Scholar API not queried directly (rate-limited).
- arXiv API not re-queried during Gate 2 because `tools/.arxiv_cache/.lock` was held by concurrent scout queries (`scout-2` queried arXiv at `2026-12-12T22:09Z` with `0` hits).
- Closed-access workshop/journal papers not indexed by web search, `isitsolved`, `eccc`, `stoc2027`, or GitHub.
