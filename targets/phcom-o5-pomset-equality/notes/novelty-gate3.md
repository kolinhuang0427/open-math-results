# Gate 3 Novelty Receipt — `targets/phcom-o5-pomset-equality`

- **Checked UTC:** `2026-12-14T18:29Z` – `2026-12-14T18:31Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check, independent of Gate 2 `wch-2b`; blind Pro audit `aud-2` PASS `#628`)
- **Verdict:** **PASS** — no competing proof establishing $\mathsf{\Pi_2^p}$-completeness of **`POMSET LANGUAGE EQUALITY` (`PLE`)** (`phcom.pdf [O5]` p. 29 / `FKL93`, *SIDMA* 6(3):432–442, 1993, `DOI:10.1137/0406035` / *CAV 1991* `DOI:10.1007/3-540-55179-4_33`) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -niE "pomset|phcom-o5|FKL93|0406035|Fleischer.*Kufleitner|Fecher|0205032" RESULTS.md` -> `1` line (`5555`, unrelated `fortnow-2003` receipt mentioning `FFKL93/03`).
   - `ls targets/ | grep -iE "pomset|phcom-o5"` -> only `phcom-o5-pomset-equality`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15`):**
   - `"pomset" "phcom-o5" "10.1137/0406035" "FKL93" "0406035" "POMSET LANGUAGE" "Fecher"` -> `0` competing hits (`ipomset` sheaf topos in `cs_FL.md`, `pomset_ltl_mon` repo tag hits for unrelated LTL repos, and Sweep 8's self-referential query key).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"pomset equality"`, `"pomset language equivalence"`, `"0406035"`, `"phcom O5"` -> `counts={}` on all 4.
4. **Live GitHub Search (`gh search code` & `gh search issues` + Sweep 8 hit inspection):**
   - `gh search code '"pomset" "language equivalence" "Pi_2"' --limit 10` -> `0` hits.
   - `gh search code '"10.1137/0406035"' --limit 10` -> `0` hits.
   - `gh search issues "pomset" --repo 1337isnot1337/solved-conjectures` -> `0` hits.
   - Directly inspected Sweep 8 `code_pomset_ple` hits via raw file fetch (`gh api contents`):
     - `Hesselaer/thesis2025:thesis.tex` -> interface pomsets (`ipomset`) for Higher-Dimensional Automata, orthogonal.
     - `eunomia-bpf/agent-check-restore-safety:docs/paper/sections/appendix-proofs.tex` -> agent checkpoint/restore weak bisimulation, orthogonal.
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `all:"pomset" AND (all:"equivalence" OR all:"equality") AND (all:"Pi_2" OR all:"complexity" OR all:"complete" OR all:"hierarchy")` -> `total=7` (newest `2602.05850v1` dynamic threads; `2403.09297v1` causal consistency; `2303.01719v1` poset block spaces; `2010.09645v1`; `1807.02102v5` weak bi-Kleene algebra; `1705.05896v1` CKA; `1703.10092v6` noncommutative linear logic — all orthogonal).
   - `all:"pomset" AND (all:"linearization" OR all:"linear extension" OR all:"language")` -> `total=29` (top 10 newest 2023–2026 are HDA / interval pomsets / active learning — all orthogonal).
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/` — closing Gate 2's CAV 1991 uncovered item!):**
   - `doi:10.1137/0406035` (*SIDMA 1993*): count still **`8`** (exact same 8 citers resolved at Gate 2; zero new citers).
   - `doi:10.1007/3-540-55179-4_33` (*CAV 1991*): count **`1`** — `doi:10.1007/3-540-48320-9_10` (*Model Checking of Message Sequence Charts*, 1999) — orthogonal.
7. **Live Web Search (`google_search`):**
   - `"pomset language" "equivalence" OR "equality" "Pi_2^p-complete" OR "Pi_2-complete" OR "complete" 2020..2026` -> `0` results.
   - `"POMSET" "linearization" "equivalence" "Pi_2" OR "FKL93" OR "Feijen" OR "Fleischer" OR "Fecher" OR "Kappe"` -> CKA / weak memory concurrency / FSCD 2017 only.

## Uncovered Scope

- `Semantic Scholar` API not re-queried (rate-limited at Gate 2); `OpenAlex` not queried.
- Paywalled / unindexed theses or workshop notes; no live X/Twitter access beyond web search snippets.
- Note: `gmcmduarte/flat-atlas` (`gold.yaml`) and `Iamabhi23/Arxiv` (`file_order.csv`) from Sweep 8's `code_pomset_ple` were not individually fetched (taxonomy/index metadata files).
