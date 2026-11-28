# Gate 3 Fresh (<1h) Live Novelty Check — `hirahara-2611.26273-keep-all-but-one`

- **Reviewer:** `watch-6`
- **Target:** `targets/hirahara-2611.26273-keep-all-but-one/` (`arXiv:2611.26273v1` [`cs.CC`], Shuichi Hirahara, Bingkai Lin, Yuwei Liu, & Kazuki Ogitsuka, *Deterministic Parameterized Inapproximability of the Shortest Vector and Minimum Distance Problems*, §1.4 `intro.tex` L444 & §2.5 `Lemma 2.19` `lem:keep-all-but-one` `prelim.tex` L341–353)
- **Charter Classification Label:** `written proof, internally audited` (Pass-2 `AUDIT.md`)
- **Checked (UTC):** `2026-11-28T11:13:22Z–11:13:56Z`
- **Verdict:** **PASS — UNCONTESTED**

## Verified Deliverables & Computation
- **Required files verified on disk:**
  - `targets/hirahara-2611.26273-keep-all-but-one/TARGET.md`
  - `targets/hirahara-2611.26273-keep-all-but-one/PROOF.md`
  - `targets/hirahara-2611.26273-keep-all-but-one/AUDIT.md` (Pass 2 — `PASS`, `written proof, internally audited`)
  - `targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py`
- **Checker execution:** `.venv/bin/python -u targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py` -> `PASS` (`CHECK3_EXIT:0`: `POST_AUDIT_GUARDS_STEP1_POLE`, `TEST_PRIME_SPURIOUS_3VAR`, `TEST_CHAR2_GF2_14_3VAR`, `TEST_ELLIPTIC_BARRIER_2203`, `TEST_STEP1_LINEAR_CASE`).

## Fresh (<1h) Live Novelty Checks
1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.26273" "Hirahara" "keep-all-but-one" --max-per-file 3 --max-total 20`: matched `14` lines across `7/1,421` files — only `watch/snapshots/arxiv/` metadata for `2611.26273v1` and unrelated `BenoitSchillings/pnp` meta-complexity notes (`meta_complexity_owf_hirahara_lab.py`, `04_meta_complexity_mcsp_kt.md`).
   - `grep -Ein "2611\.26273|keep-all-but-one|Minimalist Minimum Distance"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches.
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.26273`: `2611.26273v1` (`2026-11-19T15:40:07Z`) sole version.
   - `au:Hirahara AND cat:cs.CC`: `2611.26273v1` is the latest (`2609.39823v1`, `2608.14975v1` earlier).
3. **GitHub Live Search:**
   - `gh search repos`: `2611.26273` `[]`; `keep-all-but-one` `5` unrelated utility repos (`UtaUtaUtau/uta-resources`, `rishunayak/purplle`, `Harkame/FakeFileGenerator`, etc.).
   - `gh search code`: `'"keep-all-but-one"'` `[]`; `'"2611.26273"'` only `rainwangphy/TCSScholar` (`site/daily/2026-11-19.json`); unquoted `2611.26273` only `qiao-925/news-digest`, `rainwangphy/TCSScholar`, and unrelated Formant/CSV files.
4. **AIRR (`airr.science`), `lluiseriksson/*`, & `joshlf/pnp`:**
   - `gh api repos/arr-research/arr-research.github.io/commits?per_page=8` (through `#621` `11:07:19Z` `ARR-2026-05GATB396D94PAR7` Finite Free Root-Gap Dynamics), `users/lluiseriksson/repos` (`10:28:30Z`), and `repos/joshlf/pnp/commits` (`3f5c2bb` `10:20:05Z`): `0` matches.
5. **External Registries & Feeds:**
   - **OpenAlex:** `W7237207106`, `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.26273` `citations: 0`.
   - **Zenodo (`0`) / Crossref (`0` relevant) / ECCC 2026 (`2611.26273: 0`, `keep-all-but-one: 0`, `Minimalist Minimum Distance: 0`, `hirahara: 6` unrelated earlier reports) / HexagonMath RSS (`0`) / Papex (`0`) / `search_web` (`0`):** clear.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
