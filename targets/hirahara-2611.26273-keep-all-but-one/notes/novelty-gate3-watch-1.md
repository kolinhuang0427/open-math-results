# Gate 3 Novelty & Verification Receipt (`watch-1`)

- **Target:** `targets/hirahara-2611.26273-keep-all-but-one/` (`arXiv:2611.26273v1`, Shuichi Hirahara, Bingkai Lin, Yuwei Liu, & Kazuki Ogitsuka, *Deterministic Parameterized Inapproximability of the Shortest Vector and Minimum Distance Problems*, `cs.CC`, §1.4 `intro.tex` L444 & §2.5 `Lemma 2.19` `lem:keep-all-but-one`)
- **Timestamp:** `2026-11-28T11:13:11Z–11:20:30Z`
- **Verdict:** **PASS** (novel / open; proof verified & internally audited)
- **Charter Classification Label:** `written proof, internally audited`

## Exact Verification & File Check (`2026-11-28T11:13:11Z`)
- **Command:** `.venv/bin/python -u targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py` (`EXIT:0`)
- **Exact Output:**
  - `POST_AUDIT_GUARDS_STEP1_POLE: OK partial_sol=[2749, 8553, 4351], pole_sol=[8980, 6992, 713]`
  - `TEST_PRIME_SPURIOUS_3VAR: OK sol=[1825, 1826, 6479]`
  - `TEST_CHAR2_GF2_14_3VAR: OK sol=[6557, 5338, 11889]`
  - `TEST_ELLIPTIC_BARRIER_2203: OK sol=[456, 617]`
  - `TEST_STEP1_LINEAR_CASE: OK sol=[0, 94, 95]`
  - `PASS`
- **AST Float Check (`notes/check-check-3.py`):** `AST_FLOATS: []`, `FLOAT_CALLS: []`
- **Files Verified on Disk (`ls -la`):**
  - `targets/hirahara-2611.26273-keep-all-but-one/TARGET.md` (`2142` bytes)
  - `targets/hirahara-2611.26273-keep-all-but-one/PROOF.md` (`19356` bytes)
  - `targets/hirahara-2611.26273-keep-all-but-one/AUDIT.md` (`13694` bytes; `audit-1` blind Pro Pass-2 PASS, `written proof, internally audited`)
  - `targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py` (`26241` bytes)
  - `targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.md` (`3136` bytes)

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T11:13:11Z–11:20:30Z`)
- **`watch/snapshots/**` (`1421` files scanned):** Only 6 hits — all inside `watch/snapshots/arxiv/` (our own arXiv submission/citation cache). 0 hits across `watch/snapshots/1337-solved-conjectures/**`, `ai-collections/**`, `discovered/**`, `formal/**`, `openai-math/**`, etc.
- **Live `1337isnot1337/solved-conjectures`:** `main` `44dd10073032d24897d2938328eb82e1a9a1a992` (`2026-11-28T08:42:38Z`), `research` `f330eb08b97441c7e5fe9dcf40a2ad8b42bb8ef9` (`2026-11-28T11:09:42Z`) — checked in Sweep 76; 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog/contents/catalog.json`:** `2611.26273`, `hirahara`, `keep-all-but-one` all `False`.
- **`airr.science` (`arr-research/arr-research.github.io` + web search):** Direct `gh search code` on `arr-research/arr-research.github.io` for `"2611.26273"` and `"keep-all-but-one"` both returned `[]`; `search_web` (`domain: airr.science`) clear.
- **GitHub (`gh search`):** `gh search prs "2611.26273"` -> `[]`; `gh search code '"2611.26273"'` -> only `rainwangphy/TCSScholar` (`site/daily/2026-11-19.json`, daily arXiv feed).
- **arXiv API (`id_list=2611.26273`):** Sole version `2611.26273v1` (`published/updated 2026-11-19T15:40:07Z`), *Deterministic Parameterized Inapproximability of the Shortest Vector and Minimum Distance Problems*.
- **Zenodo / Crossref / ECCC / Web:** Zenodo `q=2611.26273` -> `0` hits; Crossref (`2026-11-28T11:20:29Z`) returned only unrelated prior papers (`2007`–`2025`); ECCC (`site:eccc.weizmann.ac.il`) and general web clear (no resolution making Lemma 2.19 `lem:keep-all-but-one` constructive found).
