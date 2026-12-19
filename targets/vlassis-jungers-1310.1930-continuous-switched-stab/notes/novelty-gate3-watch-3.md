# Gate 3 Final Novelty Receipt — `vlassis-jungers-1310.1930-continuous-switched-stab` (`watch-3`)

- **Reviewer:** `watch-3` (independent of Gate 2 `watch-2` `#900`)
- **Checked (UTC):** `2026-12-19T22:10Z`–`2026-12-19T22:12Z`
- **Target:** `arXiv:1310.1930v2` / *Systems & Control Letters* **67** (2014), pp. 9–13 (`doi:10.1016/j.sysconle.2014.02.001`), Nikos Vlassis & Raphaël M. Jungers, `Conjecture 1` (`Section 4`, L329–331 & unique `?` in `Table 1`, **13.2 yrs**) — proved affirmatively (both assertions + NP-hardness of continuous-time switching-uncertainty stabilizability).
- **Verdict:** **`PASS`**

## Sources & Exact Queries

1. **`tools/novelty_grep.py` (115 files incl. `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` 1,283 repos):**
   - `"1310.1930"`, `"Vlassis"`, `"Jungers"`, `"sysconle.2014.02.001"`, `"fcstabilizability"`, `"switched-uncertainty"`, `"Metzler"`, `"stabilizability"`, `"positive switched"` → **`0` lines across `0/115` files**.
   - Direct inspection of all `18` `stabiliz` entries in `lluiseriksson-2026-12-19.md`: all quantum Clifford stabilizer / GKLS / Yang–Mills / graph-theory repos; `0` hits for `vlassis`, `jungers`, `metzler`, `fcstabil`, `1310.1930`, `switched`.
2. **`tools/isitsolved_watch.py query` (5 queries):**
   - `1310.1930`, `Vlassis Jungers`, `switched positive systems stabilizability`, `continuous-time switched stabilizability`, `Metzler polytope stabilizability` → **`counts={}` on all 5**.
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`, 6 plain-phrase queries):**
   - `continuous-time switched stabilizability` (`0`), `Vlassis Jungers` (`0`), `Metzler stabilizability NP-hard` (`0`).
   - `switching uncertainty stabilizability` (`1`: `24833142`, networked hybrid control, unrelated), `polytopic uncertainty stabilizability` (`1`: `19501271`, robust state-feedback positive LTI, unrelated), `switched linear systems stabilizability` (`6` unrelated fractional/delay/discrete-time/2D records).
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, 8 queries):**
   - `1310.1930` (`0`), `Vlassis` (`0`), `switching uncertainty` (`0`), `switched stabilizability` (`0`), `Metzler stabilizability` (`0`), `polytopic uncertainty` (`0`).
   - `Jungers` (`2`: `2612.03759` synchronizing automata rendezvous; **`hexagon:2612.03376v1`**) and `2612.03376` (`1`: **`hexagon:2612.03376v1`**, *"Undecidability of strict stability for finite families of rational matrices"* — HexagonMath-native ID, distinct from arXiv `2612.03376` which is an astrophysics SPARC disk-galaxy paper). **Abstract checked verbatim:** proves undecidability of strict stability $\hat\rho(A) < 1$ (Blondel–Tsitsiklis 1999 Open Problem 2 / Jungers 2009 §2.2.3 Open Question 1 / OP-00162); **zero overlap** with continuous-time switching-uncertainty stabilizability (`Conjecture 1`).
5. **GitHub Search API (4 queries):**
   - `"1310.1930"`, `"Vlassis" "Jungers"`, `"sysconle.2014.02.001"`, `"fcstabilizability"` → **`total=0` on all 4**.
6. **Zenodo (`GET https://zenodo.org/api/records`, 5 queries):**
   - `"1310.1930"` (`0`), `"sysconle.2014.02.001"` (`0`), `"fcstabilizability"` (`0`).
   - `"Vlassis" "Jungers"` (`239` unquoted/broad token noise — top hits unrelated Lean 4 / WWII / CRISPR).
   - `"switching uncertainty" "stabilizability"` (`39` noisy — inspected `24862576` *Universal Integer Stabilizability of Companion Systems*: integer-gain companion systems, unrelated; others infinite-dimensional Riesz/neutral systems).
7. **Crossref + OpenCitations v2 + Semantic Scholar (all 5 Gate-2-flagged DOIs):**
   - **`10.1016/j.sysconle.2014.02.001`** (Vlassis & Jungers, *SCL* 2014): `CR cited=16, upd_to=None, upd_by=None`; `OC 17`; **`S2 23/23` (`next=None`)** (all 23 titles 2014–2025 re-listed independently; closest arXiv citers already `.src`-scanned in Gate 2 `#900`).
   - **`10.1016/j.automatica.2022.110170`** (Cong, *Automatica* 2022, *"Equivalent description and stability analysis for discrete-time systems with uniformly distributed uncertainty"*): `CR cited=2, upd_to=None, upd_by=None`; `OC 2`; `S2` cites (`2/2`): `10.1016/j.isatra.2023.12.041` (Markovian switching almost-sure stability) and `10.1016/j.automatica.2022.110848` (almost-sure stability, uniformly distributed uncertainty) — discrete/stochastic stability, unrelated to `Conjecture 1`.
   - **`10.1016/j.ifacol.2021.08.489`** (Kundu, *IFAC ADHS* 2021, *"Yet another matrix commutator condition for stabilizability of discrete-time switched linear systems"*): `CR cited=0, upd_to=None, upd_by=None`; `OC 0`; `S2 citationCount=0` — discrete-time, unrelated.
   - **`10.1109/CDC.2016.7798753`** (Costa Da Silva Campos, Nguyen, Palhares, *IEEE CDC* 2016, *"LMI-based adaptive control for uncertain polytopic systems"*): `CR cited=6, upd_to=None, upd_by=None`; `OC 4`; `S2 citationCount=4` — LMI adaptive gain-scheduling synthesis, unrelated.
   - **`10.1007/978-3-319-17933-9_9`** (Blanchini & Miani, *Set-Theoretic Methods in Control* 2nd ed., 2015, ch. 9 *"Switching and switched systems"*): `CR cited=3, upd_to=None, upd_by=None`; `OC 5`; `S2 citationCount=6` — textbook chapter, unrelated.
8. **OpenAlex (`GET https://api.openalex.org/works/https://doi.org/10.1016/j.sysconle.2014.02.001`):**
   - HTTP **`200`**, `W2001567368`, **`cited_by_count=24`**, **`is_retracted=False`** (single-work lookup succeeded cleanly).
9. **Live `tools/arxiv_fetch.py query --no-cache` (5 queries):**
   - `au:Vlassis AND "stabilizability"`: `1` (`1310.1930v2` only).
   - `au:Jungers AND "stabilizability"`: `6` (`2306.11548v1` LMI feedback, `2009.04715v1` finite data-rate ADT, `2002.10369v3` discrete-time stabilizability radius, `1609.05840v1` discrete-time data losses, `1601.08141v2` feedback stabilization / Stanford–Urbano, `1310.1930v2`).
   - `"switched positive" AND "stabilizability" AND ("NP-hard" OR "NP-complete")`: `0`.
   - `"switching uncertainty" AND "linear"`: `1` (`2103.13017v1`, already `.src`-scanned in Gate 2).
   - `"Metzler" AND "switched" AND "stabilizability"`: `1` (`2208.11392v2` / *Automatica* 2024, data-driven bilinear programs, unrelated).
10. **Web searches (`search_web`, 3 queries):**
    - Verified metadata/abstracts of `10.1016/j.ifacol.2021.08.489`, `10.1109/CDC.2016.7798753`, `10.1007/978-3-319-17933-9_9`, and confirmed `0` resolutions of Vlassis–Jungers `Conjecture 1`. (Note: `search_web` missed `10.1016/j.automatica.2022.110170`, resolved directly via Crossref & S2 above.)

## Uncovered Scope / Disclosed Gaps
- **Paywalled VoR PDFs:** `10.1016/j.sysconle.2014.02.001`, `10.1016/j.automatica.2022.110170`, `10.1016/j.ifacol.2021.08.489` (ScienceDirect link not downloaded), `10.1109/CDC.2016.7798753`, and `10.1007/978-3-319-17933-9_9` were cleared via metadata, titles, citers, and web descriptions, not read byte-for-byte.
- **OpenAlex `filter=cites:`:** Not called (daily IP cap `429` documented across swarm; single-work lookup succeeded `200`, and `S2 23/23` `next=None` + `OC 17` cover citations).
- **Transient blip:** First script run hit ~2s `Errno 61` connection refused on several hosts; every affected query was retried and succeeded `200` on the second run.
- **Non-indexed preprints / personal pages / closed repositories** outside the listed APIs.
