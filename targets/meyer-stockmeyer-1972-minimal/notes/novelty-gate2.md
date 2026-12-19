# Gate 2 Novelty Receipt — `targets/meyer-stockmeyer-1972-minimal`

- **Checked UTC:** `2026-12-14T18:18:07Z` – `2026-12-14T18:21:30Z`
- **Checker:** `wch-1b`
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization establishing $\mathsf{\Pi_2^p}$-completeness of `MINIMAL` (Boolean formula minimality, `Meyer & Stockmeyer 1972`; `Schaefer & Umans` `phcom.pdf` `[*O3]`, p. 29) under polynomial-time many-one reductions found across any checked source, even post-`arXiv:2610.34516` (Oct 25, 2026).

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "meyer-stockmeyer|2610\.34516|boolean formula minim|jaakkola|hemaspaandra.*wechsung|\[\*O3\]" RESULTS.md` → `0` hits on `MINIMAL` (only our own `hemaspaandra-1104.2312-mee-conp-classification` citing `2610.34516` for `MEE`, plus unrelated Hemaspaandra et al. and Jaakkola IF-logic entries).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `925` files):**
   - `"2610.34516" "Jaakkola" "Meyer-Stockmeyer" "Hemaspaandra" "Wechsung" "Buchfuhrer" "[*O3]"` → `12` lines across `5` files (all unrelated Hemaspaandra papers / our own `open-math-results` claims).
   - Separate query including bare `"MINIMAL"` hit `10/11` files (all unrelated uses of English word "minimal").
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"2610.34516"`, `"Meyer Stockmeyer"` → `counts={}`.
   - `"formula minimization"` → `counts={'open': 2, 'outclaim': 9, 'report': 110}` (only `IIS-C-2459` `arXiv:1104.2312` Post-lattice `MEE`, rest unrelated).
   - `"MINIMAL"` → `counts={'conjecture': 27, 'open': 188, 'outclaim': 225, 'posit': 1, 'report': 311}` (top 20 unrelated: Even–Mansour, Feistel, minimal primes, MMP, hypersurfaces, transversals, etc.).
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"2610.34516"'` → only our own `kolinhuang0427/open-math-results` (`hemaspaandra-1104.2312-mee-conp-classification`).
   - `gh search code '"MINIMAL" "Pi_2" "formula" complete'`, `'"Meyer-Stockmeyer" "MINIMAL"'`, `gh search issues '"2610.34516"'`, `'"formula minimization" "Pi_2"'` → all `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`, Oct–Dec 2026 & full):**
   - `id-list 2610.34516` → still `2610.34516v1` (`2026-10-25T19:18:36Z`, no `v2`). Extracted `main.tex`: grepped `MINIMAL\b|co-?SSC|\Pi_2|Pi_2|Meyer` → only L94 ("global explanation... minimal size"); proves only `MEE` $\Sigma_2^p$-complete under $\le_m^p$.
   - 3 `cs.CC` / general queries (`formula minimization`, `Jaakkola`, `minimal`/`minimality` + `formula`) → only `2610.34516v1` (`MEE`), `2303.06643` (QBF solver), `2303.01571` (cardinality minimality), `2205.00762v1` (*Superredundancy*, CNF clauses — extracted eprint: no `Pi_2` / `MINIMAL` completeness theorem), `1104.2312v1` (Post lattice `MEE`).
6. **Citation sweeps (OpenCitations + Semantic Scholar + Crossref):**
   - **`arXiv:2610.34516`:** OC `0` citers (S2 HTTP 429; Oct 25–Dec 14, 2026 checked via live web + arXiv + GitHub).
   - **Hemaspaandra & Wechsung 2002 (`10.1137/S0097539799362639`):** OC `11/11` (latest `2023-11-07`), S2 `0` extra.
   - **Buchfuhrer & Umans 2011 (`10.1016/j.jcss.2010.06.011`):** OC `49` citers; all 9 recent 2024–2026 DOIs resolved via Crossref (`10.1088/1742-5468/ae4588`, `10.1101/2025.06.26.661727`, `10.1145/3744557`, `10.1137/22m1481579` [Ilango 2025 *MFSP is (ETH) Hard*, truth-table input], `10.1613/jair.1.17422` [Jaakkola et al. 2025], `10.1007/s10472-024-09955-5`, `10.1016/j.apal.2024.103456`, `10.1145/3654995`, `10.1145/3651605`) — `0` hits on `MINIMAL` $\Pi_2^p$-completeness.
7. **Live Web Search (`google_search`, 4 queries):**
   - `"2610.34516"`, `"MINIMAL" "Boolean formula" "Pi_2" OR "Π2P" OR "Pi2P" complete 2025 OR 2026`, `"Meyer" "Stockmeyer" "MINIMAL" "complete" "Pi_2" OR "many-one"`, `"Jaakkola" "formula minimization" OR "MINIMAL"` → `0` competing proofs (`knowen.org` Dec 11, 2026 page only defines `PH` and mentions `MINIMAL` as an example $\Pi_2^p$ question without claiming completeness).

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) and Semantic Scholar returned HTTP 429 on `ARXIV:2610.34516` (compensated via OC, Crossref, live arXiv, `gh`, and web search).
- `10.1137/S0097539799362639` OC older 10 DOIs (pre-2024) not individually resolved (covered by S2 + web search + `2610.34516` intro stating only `MEE` Turing-completeness prior to Oct 2026).
- Unindexed private preprints / paywalled non-arXiv papers after Oct 2026.
