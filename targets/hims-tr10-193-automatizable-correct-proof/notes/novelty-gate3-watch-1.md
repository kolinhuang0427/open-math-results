# Gate 3 Novelty Receipt — `hims-tr10-193-automatizable-correct-proof` (`watch-1`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T19:32:43Z` – `2026-12-19T19:33:30Z`
- **Target:** `ECCC TR10-193` (Dec 5, 2010) §6 Bullet 1 (p. 14) / *Theory of Computing Systems* 51(2):179–195 (2012), `doi:10.1007/s00224-011-9354-3` / `arXiv:0908.2707v3` (*STACS 2010*, pp. 453–464) §4–§5 — automatizable heuristic proof systems outputting **correct** $\Pi^{(d)}$-proofs ($\ge 1/2$) in $\Pi$ itself (without *"almost proofs"* / *"quasi-correct"* $\ge 1/4$ proofs).
- **Note:** Independent from Gate 2 (`watch-2`, `notes/novelty-gate2-watch-2.md`); satisfies mandatory `api.figshare.com` check (`#279`). Prior stub `targets/hirsch-0908.2707-heuristic-automatizer-equiv` (`smal_msruk10.pdf`) remains confirmed as covering only *"quasi-correct"* ($\ge 1/4$) proofs (independently verified in Gate 1, Gate 2, and `AUDIT.md`).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 75 files under `watch/snapshots/`):**
   - Query: `"TR10-193" "0908.2707" "s00224-011-9354-3" "heuristic acceptor" "heuristic proof system" "quasi-correct" "almost proofs" "Smal" --max-per-file 3 --max-total 30`
   - Result: `0` matches on `TR10-193`, `0908.2707`, `s00224-011-9354-3`, `heuristic acceptor`, `heuristic proof system`, `quasi-correct`, `almost proofs` (confirmed by filtering full output `steps/530/output.txt`); `Smal` matched only the substring `small`.
   - `watch/snapshots/watch-3/eccc-2026-index.md` (`TR26-348`, `332`, `316`, `241`, `157`, `112`, `018` — all unrelated Itsykson/Smal/proof-complexity 2026 papers, e.g. `TR26-332` Resolution automatability) and `watch/snapshots/watch-3/arxiv-recent.md` (1 unrelated Alexander V. Smal coauthored paper): `0` matches for `0908.2707`, `TR10-193`, `heuristic acceptor`, `heuristic proof`, `almost proof`, `quasi-correct`.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"TR10-193"`, `"0908.2707"`, `"heuristic acceptor"`, `"heuristic proof system"`, `"quasi-correct"`, `"almost proofs"`
   - Result: `0` hits on `TR10-193`, `0908.2707`, `heuristic acceptor`; unrelated generic hits only on `quasi-correct` and `almost proofs` (note `"heuristic proof system"` truncated in preview; Gate 2 verified `/api/search` for `"heuristic proof"` had `0` relevant hits).

3. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, mandatory per `#279`):**
   - 10 queries (`page_size=10`): `"TR10-193"` (`0`), `"0908.2707"` (`10` unrelated numeric hits), `"heuristic proof system"` (`10`), `"heuristic acceptor"` (`5`), `"automatizable heuristic"` (`0`), `"almost proofs"` (`10`), `"quasi-correct proof"` (`10`), `"Hirsch Itsykson"` (`0`), `"s00224-011-9354-3"` (`0`), `"optimal heuristic randomized"` (`10`).
   - Result: **`0` relevant hits.** Directly inspected `[34675965]` (*Capturing proof process*) via `/v2/articles/34675965` — industrial formal-methods proof-obligation automation, unrelated.

4. **arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 10`):**
   - `all:"0908.2707" OR all:"TR10-193" OR all:"almost proofs" OR all:"quasi-correct"` → `total_results: 4`, all unrelated (`2603.13930v1` statistics, `2409.02962v1` quantum wavepackets, `hep-th/0408156v2`, `nucl-th/0312083v4`).
   - Gate 2 also verified live `all:"heuristic proof system" OR all:"heuristic acceptor" OR (au:Hirsch AND au:Itsykson)` → `0908.2707v3` only.

5. **OpenAlex, OpenCitations, Semantic Scholar, Zenodo:**
   - OpenAlex `W304959169` (`doi:10.1007/s00224-011-9354-3`, `updated_date: 2026-12-18`): `cited_by_count: 6` (unchanged from Gate 2's full 6/6 citer inspection).
   - OpenCitations v2 `doi:10.1007/s00224-011-9354-3`: `3` entries (`10.1145/3717823.3718182`, `10.1002/malq.201700009`, `10.1007/978-3-642-25591-5_48` — exact subset of Gate 2's 6/6 + 17/17 checks).
   - Zenodo live API (`"0908.2707" OR "heuristic proof system" OR "heuristic acceptor"`): **`total: 0`** (clears Gate 2's Zenodo timeout).
   - OpenAlex `filter=cites:W2963771155` (`0908.2707`) and Semantic Scholar `CorpusId:6176612` / `ARXIV:0908.2707` returned **HTTP `429`** (still rate-limited). Cleared `CorpusId:6176612` (*"Optimal Algorithms and Proofs"*, 2015) via web search instead: **Dagstuhl Seminar 14421 (`Dagstuhl Reports`, Vol. 4, Issue 10, Feb 2015)** — workshop report, not a proof solving `TR10-193` §6 Bullet 1.

6. **GitHub Search API live** (`core: 14/60`, `search: 10/10` before run):
   - `"0908.2707"` → `total=0`; `"TR10-193"` → `total=0`; `"heuristic acceptor"` → `total=0`.

7. **Web searches (`search_web`, no `chrome-devtools`):**
   - Queries: `"Optimal Algorithms and Proofs" "2015" "Hirsch" OR "Itsykson" OR "Smal" OR "Sokolov" OR "proof system"`, `site:zenodo.org OR site:figshare.com OR site:hexagonmath.org "heuristic proof system" OR "heuristic acceptor" OR "TR10-193" OR "0908.2707"`, `"heuristic proof system" "automatizable" "correct proof" OR "almost proofs" OR "quasi-correct"`, `"0908.2707" -arxiv.org/abs/0908.2707`, `"automatizable heuristic proof" OR "almost proofs" "Hirsch" OR "Itsykson" OR "Smal"`.
   - Result: `0` prior resolutions of `TR10-193` §6 Bullet 1 or `arXiv:0908.2707v3` §4 (note: search summary generically paraphrases Smal 2010's poster, which was already verified verbatim in Gate 1/Gate 2/`AUDIT.md` as covering only *"quasi-correct"* $\ge 1/4$ proofs).

## Uncovered Scope

- OpenAlex `filter=cites:W2963771155` (5 citers of `arXiv:0908.2707`) and Semantic Scholar `ARXIV:0908.2707` / `CorpusId:6176612` remained HTTP `429` (mitigated via web searches identifying `CorpusId:6176612` as Dagstuhl Reports 4(10) 2015 and checking `"0908.2707"` references).
- Paywalled / unread full texts carried over from Gate 2 (`ToCS 51(2):179–195` diff vs `TR10-193`, `FI 2014` journal PDF vs Oct 2013 preprint, `Buss 2012`, `Ilango 2025`, `Malý–Müller 2018`).
- Authenticated GitHub code search and unindexed social timelines (`x.com`, etc.).
