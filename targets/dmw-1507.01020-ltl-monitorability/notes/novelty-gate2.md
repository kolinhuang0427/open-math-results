# Gate 2 Novelty Receipt — `targets/dmw-1507.01020-ltl-monitorability`

- **Checked UTC:** `2026-12-14T18:25:01Z` – `2026-12-14T18:26:21Z`
- **Checker:** `wch-1b`
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization settling the exact complexity of deciding monitorability of `LTL[X, U]` formulas (`Diekert–Muscholl–Walukiewicz`, *ICTAC 2015* / `arXiv:1507.01020v1`, `doi:10.1007/978-3-319-25150-9_3`) as $\mathsf{PSPACE}$-complete found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "1507\.01020|monitorability|diekert.*muscholl|1006\.3638|ictac.*2015" RESULTS.md` → `0` hits.
2. **Local snapshot corpus (`tools/novelty_grep.py`, `925` files):**
   - `"1507.01020" "1006.3638" "monitorability" "Diekert" "Muscholl"` → `4` lines across `2` files (only `sweep6_report.json` search queries and unrelated `ambertrace-alignment` LLM-reward file).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1507.01020"`, `"LTL monitorability"`, `"monitorability PSPACE"`, `"Diekert Muscholl"` → `counts={}` on all 4 queries.
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"1507.01020"'`, `'"LTL" "monitorability" "PSPACE-complete"'`, `gh search issues '"monitorability" LTL PSPACE'` → all `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `id-list 1507.01020` → still `1507.01020v1` (`2015-07-03T20:25:36Z`, no revision).
   - `id-list 1006.3638` → `1006.3638v1` (`2010-06-18`, Bauer *Monitorability of $\omega$-regular languages*, cited for its two flaws in `PROOF.md`).
   - 2 queries (`monitorability` + `LTL`/`PSPACE`/`EXPSPACE`): closest recent preprints checked directly:
     - `2611.25276v1` (*On the monitorability of linear-time timed logics*, Nov 18, 2026) — full eprint grepped: `0` hits for `PSPACE`, `EXPSPACE`, `Diekert`, `Muscholl`, `1507.01020` (syntactic timed logic monitorability, undecidable validity).
     - `2504.10008v3` (*Time for Timed Monitorability*, Oct 1, 2025) — full eprint grepped: only cites `diekert2015note` for untimed NBA monitorability being `PSPACE`-complete (`neutralmain.tex` L416–417, L1131), no LTL monitorability result.
     - `2608.23096v1` (*The Infinite, in Finite Time*, Aug 24, 2026) — abstract checked: inductive LTL prefix semantics, not monitorability decision complexity.
     - `2101.07847v1` (*The Complexity of Monitoring Hyperproperties*) — abstract checked: Kripke-structure trace-log model checking, not LTL monitorability.
6. **Citation sweeps (OpenCitations + Semantic Scholar for `10.1007/978-3-319-25150-9_3`):**
   - **OC `8/8` citing works** (`10.1145/3704838`, `10.1142/s0129054121500283`, `10.1145/3290365`, `10.1007/978-3-030-32079-9_15`, `10.1007/s10009-021-00625-z`, `10.1007/s10703-017-0277-8`, `10.1007/978-3-319-75632-5_1`, `10.1007/978-3-319-75632-5_6`).
   - **S2 `20/20` citing works** (2017–2026, incl. `10.1145/3849378`, `2608.28391`, `2607.13981`, `2605.15390`, `2504.10008`, `2310.02393`, `10.1145/3290365`, `EPTCS.276.2`, `10.1007/978-3-319-75632-5_1`) — `0` papers resolving LTL monitorability complexity.
7. **Live Web Search (`google_search`, 4 queries):**
   - `"LTL" "monitorability" "PSPACE-complete" OR "EXPSPACE-complete"`, `"A Note on Monitors and Büchi automata" "monitorability" "PSPACE" OR "EXPSPACE" OR "complexity"`, `"Finkbeiner" "Monitoring hyperproperties" "PSpace-complete" monitorability`, `"eventual liveness" OR "factor universality" "LTL" "PSPACE-complete" OR "EXPSPACE"`.
   - **Near miss confirmed:** Finkbeiner–Hahn–Stenger–Tentrup (`Monitoring hyperproperties`, `1807.00758v1` / *FMSD* 2019) casually writes *"is PSpace-complete [5]"* for LTL monitorability, misattributing Bauer–Leucker–Schallhart (`10.1145/2000799.2000800`, 2011 — which proves only `2EXPTIME`/non-tight algorithm, not `PSPACE`, and is distinct from `PSPACE`-complete HyperLTL alternation-free monitorability proved in that paper).

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via OC `8/8` + S2 `20/20`.
- Bauer–Leucker–Schallhart (`10.1145/2000799.2000800`, 726 citations) not exhaustively scanned (covered via DMW15 2015–2026 citers + arXiv + web).
- Paywalled full texts not directly inspected: `10.1007/978-3-319-25150-9_3` VoR (checked via `arXiv:1507.01020v1` and `dmw15ictac.pdf`), `10.1145/3290365` (POPL 2019, branch/linear monitorability), `10.1145/3849378` (2026 symbolic derivatives).
