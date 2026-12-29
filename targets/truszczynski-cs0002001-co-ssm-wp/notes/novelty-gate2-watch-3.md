# Gate 2 Novelty Check — `truszczynski-cs0002001-co-ssm-wp` (`watch-3`)

- **Date/time (UTC):** `2026-12-23T18:47Z`
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` is now excluded from Gate 3 on this target)
- **Verdict:** **PASS** (0 prior resolutions found across dedup, registries, `OCv2` citation graphs, `Gottlob–Szeider 2008` OA survey PDF, `arXiv`, and web search; **significant `OCv2` undercount & classic-monograph residuals disclosed for Gate 3 below**)
- **Provenance:** Mirosław Truszczyński, *Computing large and small stable models*, `arXiv:cs/0002001` (Feb 2000; *TPLP* 1(6), 2001, `doi:10.1017/S1471068402001138`), Open Problems (`tplp-revised-2.tex:1353–1359`); follow-up Zbigniew Lonc & Mirosław Truszczyński, *Fixed-parameter complexity of semantics for logic programs*, `ICLP 2001` (`doi:10.1007/3-540-45635-x_21`) and *ACM TOCL* 4(1), 2003 (`arXiv:cs/0107027`, `doi:10.1145/601775.601779`, `single.tex:430, 449–452`). `TARGET.md` proves exact `W[P]`-completeness of both `STM'_<=` (`|M| >= |At(P)| - k`) and `STM'_=` (`|M| = |At(P)| - k`).

## 1. Local & Mandatory Registry Checks (`2026-12-23T18:42–18:46Z`)

| Source | Exact query / endpoint | Status | Hits / Notes |
|---|---|---|---|
| `tools/novelty_grep.py` | `"truszczynski" "0002001" "0107027" "STM'" "co-ssm" "small stable" "large stable"` | OK | 0 prior-art collisions (note: `task-1430` stdout preview truncated top lines, no target hit). |
| `tools/isitsolved_watch.py` | `query "stable model" --no-fail`; `query "Truszczynski" --no-fail`; `query "parameterized" --no-fail` | OK | `stable model`: unrelated fields/matching/semiring/polynomials; `Truszczynski`: `0`; `parameterized`: 0 logic-program/ASP stable-model size hits. |
| `lefttosolve.com` | `GET https://lefttosolve.com/` | HTTP 200 (`270,835B`) | `0` hits (`truszczynski`, `0002001`, `0107027`, `stable model`, `stable-model`). |
| `hexagonmath.org` | `GET https://hexagonmath.org/` | HTTP 200 (`187,793B`) | `0` hits. |
| `mathdiscoveries.org` | `GET https://mathdiscoveries.org/sitemap.xml` | HTTP 200 (`48,080B`) | `0` hits. |
| `arXiv API` | `all:"large stable model"`; `all:"small stable model"`; `all:"0002001" AND all:stable`; `all:"Truszczynski" AND all:"W[P]"` | HTTP 200 | `1` (`cs/0002001v2` itself), `1` (`cs/0002001v2` itself), `0`, `0`. |
| `DataCite` | `"0002001"+truszczynski`; `"0107027"+truszczynski`; `"stable+model"+parameterized+"W[P]"`; `"large+stable+model"` | HTTP 200 | `0`, `0`, `0`, `0`. |
| `Figshare` (`POST /v2/articles/search`) | `"Truszczynski" "stable model"`; `"0002001" "stable model"`; `"0107027"` | HTTP 200 | `0`, `0`, `0`. |
| `Zenodo` | `"cs/0002001"`; `"cs/0107027"`; `"stable model" "W[P]-complete"`; `"small stable model"` | HTTP 200 (`1` timeout) | `0`, `0`, top-3 of unquoted `73` checked (unrelated algebraic geometry / support graphs / Friedrichs systems); `"small stable model"` timed out once. |
| `HAL` | `"stable model" "W[P]"`; `Truszczynski "stable model" parameterized`; `"0002001" Truszczynski`; `"0107027" Truszczynski` | HTTP 200 | `0`, `0`, `0`, `0`. |
| `GitHub Issues` | `"cs/0002001"` (`11`), `"cs/0107027"` (`5`), `"STM'_<=" OR "STM'_=" OR "LargeStableModel"` (`66,697` unquoted STM hits) | HTTP 200 | **All 11/11** `cs/0002001` & **all 5/5** `cs/0107027` PRs/issues inspected — 100% unrelated code/docs collisions. (`GH code search` HTTP 401 — held off.) |

## 2. DOI Verification, Citation Graphs (`OCv2` + `Crossref` / `DataCite` / `arXiv`), and OA PDF Read

- `OpenAlex` & `Semantic Scholar`: held off (`HTTP 429`; OA until `~2026-12-24T04:40Z`).
- **DOIs verified via Crossref:**
  - `10.1017/S1471068402001138`: Truszczyński (2001), *TPLP*, *Computing large and small stable models* (`CR cites=3`, **undercount**).
  - `10.1145/601775.601779`: Lonc & Truszczyński (2003), *ACM TOCL*, *Fixed-parameter complexity of semantics for logic programs* (`CR cites=3`, **undercount**).
  - `10.1007/3-540-45635-x_21`: Lonc & Truszczyński (2001), *ICLP 2001* (`CR cites=0`, **undercount**).
  - `10.1017/s1471068421000399` (*flagged by `scout-2`*): **Besin, Hecher & Woltran (Sept 2021)**, *TPLP* 21(5):575–592, *Utilizing Treewidth for Quantitative Reasoning on Epistemic Logic Programs* (`CR cites=3`, `OCv2=2`: `Fichte–Gaggl–Hecher–Rusovac 2024` *IASCAR* `10.1017/s1471068424000036` and `Hecher 2022` *AIJ* `10.1016/j.artint.2021.103651` — treewidth/quantitative epistemic LP, unrelated to `|M| >= |At(P)| - k`).
- **`OCv2` citers checked:**
  - `TPLP 2001` (`10.1017/S1471068402001138`): `3/3` resolved (`TOCL 2003`, `ICLP 2001`, `Gottlob–Scarcello–Sideri 1999`).
  - `TOCL 2003` (`10.1145/601775.601779`): `3/3` resolved (`Besin–Hecher–Woltran 2021`, `Fichte–Kronegger–Woltran 2019` `10.1007/s10472-019-09633-x`, `Eiter–Makino 2007` `10.1145/1284320.1284323`).
  - `ICLP 2001` (`10.1007/3-540-45635-x_21`): `0/0`.
  - `TPLP 2001 WFS` (`10.1017/s1471068401001053`): `3/3` resolved (`Paschke 2011`, `Shen–You–Yuan 2004`, `Denecker–Vennekens`).
  - `FKW19` (`10.1007/s10472-019-09633-x`): `5/5` resolved (`Fichte–Meier–Schindler 2024` *Strong Backdoors for Default Logic* `10.1145/3655024`, `Hecher 2022`, `Besin–Hecher–Woltran 2021`, `Fichte–Hecher–Morak–Woltran` `IPEC'17`/`Algorithms'21` *DynASP2.5*, `Hecher–Morak–Woltran 2020` *ELP decompositions*).
  - `GSS99` (`10.1007/3-540-46767-x_1`): `8` total (latest `10.1080/19349637.2025.2454427` = unrelated spiritual AI paper).
  - `GSS 2002 AIJ` (`10.1016/s0004-3702(02)00182-0`, `CR cites=49`, `OCv2=70`): **25/25 post-2015/undated resolved** (incl. `Gaspers–Szeider 2026` *Backdoors to satisfaction continued* `10.1016/j.cosrev.2025.100868`, `Meier–Schindler–Schmidt 2015` *On the parameterized complexity of non-monotonic logics* `10.1007/s00153-015-0435-x`, `Fichte–Szeider 2015` `10.1016/j.artint.2014.12.001`, `arXiv:2306.04423` tree ensembles, `arXiv:2208.12543` binary CSP; none settle `STM'_<=`/`STM'_=`).
- **OA PDF directly read:** **Gottlob & Szeider (2008)**, *Fixed-Parameter Algorithms for Artificial Intelligence, Constraint Satisfaction, and Database Problems* (`https://ac.tuwien.ac.at/files/pub/GottlobSzeider08.pdf`, 23 pp., pp. 1–20 read verbatim). Section 4.2 (p. 14) reports `SmallStableModel` (`|M| <= k`) = `W[2]-complete` (Thm 4.1) and `LargeStableModel` (`|M| >= |P| - k`) = `FPT` (Thm 4.2), and makes **zero** mention of `|M| >= |At(P)| - k` (`STM'_<=`/`STM'_=`).
- **PDF downloads attempted (failed):** `https://www.cs.uni-potsdam.de/wv/publications/DBLP_conf/lpnmr/FichteKW17.pdf` (`HTTP 000` / network fail), `https://direct.mit.edu/books/edited-volume/chapter-pdf/2303613/9780262291118_cap.pdf` (`HTTP 403`).

## 3. Web Search Queries (`14` queries)

- `"10.1017/s1471068421000399" OR "10.1017/S1471068421000399"`
- `"W[P]-complete" "stable model" OR "stable models" "At(P)" OR "large stable" OR "at least"`
- `"Truszczynski" "W[P]" "stable model" ("exact" OR "complete" OR "small" OR "large" OR "co-SSM")`
- `"Fichte" OR "Szeider" OR "Dvořák" OR "Meier" "stable model" "W[P]" OR "W[1]" OR "W[2]" "size"`
- `"SmallStableModel" "LargeStableModel" "W[P]" OR "W[3]" OR "W[2]" OR "complete"`
- `"A Multiparametric View on Answer Set Programming" "Large" "W[P]" OR "size" OR "At(P)"`
- `"Fixed-parameter complexity of semantics for logic programs" "W[P]" OR "LSM" OR "STM'"`
- `"Downey" "Fellows" "stable model" "W[P]" OR "LSM" OR "STM"`
- `"LargeStableModel" OR "Large Stable Model" "W[3]" OR "W[2]" OR "W[P]" OR "complete" OR "hard"`
- `"Fichte" "Truszczynski" OR "Lonc" "stable model" "size" OR "At(P)" OR "LSM"`
- `"Computing large and small stable models" "W[P]" OR "W[3]" OR "W[2]" -0002001`
- `"Fixed-parameter complexity" "stable model" "at least" "k" "normal logic program"`
- `"STM'" "Lonc" "Truszczynski" OR "Truszczyński"`, `"W[3]-hard" "stable model" OR "stable models" "at least"`, `"W[P]-complete" "normal logic program" OR "answer set" OR "logic program" "size"`, `"|At(P)| - k" OR "|U(P)| - k" OR "at least n - k" "stable model"`, `"Flum" "Grohe" "stable model" "W[P]" OR "W[3]" OR "W[2]"`, `"Fundamentals of Parameterized Complexity" "stable model" OR "Truszczynski" OR "Lonc"`, `"parameterized complexity" "answer set" "at least" "n - k" OR "|At(P)|" OR "dual" "stable model"`, `"Eiter" "Faber" "Fink" "parameterized" "stable model" "size" OR "W[P]" OR "W[3]"`, `"Downey" "Fellows" "W[3]" "stable" OR "logic program"`, `"Hecher" "Fichte" "Truszczynski" "stable model" "W[P]" OR "cardinality" OR "size"`, `"On the parameterized complexity of non-monotonic logics" "Meier" "stable model" "W[P]" OR "size"`, `"Backdoors to satisfaction continued" "Gaspers" "Szeider" OR "10.1016/j.cosrev.2025.100868"`.

Note: Zero web hits report `W[P]`-completeness (or any `W[t]` membership) for `|M| >= |At(P)| - k` or `|M| = |At(P)| - k`. (Search summaries citing `cs/0002001` / `cs/0107027` only echo the `W[3]`-hardness lower bound; note `Gottlob–Szeider 2008` and `cs/0107027` confirm `SSM` = `W[2]-c`, `LSM(|P|-k)` = `FPT`, distinct from `|At(P)| - k`.)

## 4. Disclosed Residuals for Gate 3 (High Priority!)

1. **Severe `OCv2`/`CR` undercount:** `10.1017/S1471068402001138` (*TPLP* 2001), `10.1145/601775.601779` (*ACM TOCL* 2003), and `10.1007/3-540-45635-x_21` (*ICLP* 2001) show only `3`, `3`, and `0` citers in `CR`/`OCv2` despite being foundational ASP parameterized-complexity papers! **Gate 3 MUST re-run `OpenAlex` / `Semantic Scholar` citing lists once `429` clears (`~2026-12-24T04:40Z`)!**
2. **Classic monographs & Compendium not inspected in full:** **Downey & Fellows (1999 / 2013)** *Fundamentals of Parameterized Complexity* (+ online *W-hierarchy Compendium*), **Flum & Grohe (2006)** *Parameterized Complexity Theory*, **Niedermeier (2006)**, **Cygan et al. (2015)**, and **MIT Press volume** `9780262291118` (`HTTP 403`).
3. **Uninspected related papers:** **Fichte, Kronegger & Woltran (LPNMR 2017 / *AMAI* 2019, `10.1007/s10472-019-09633-x`)** (`FichteKW17.pdf` download failed `HTTP 000`), **Fichte & Szeider (2015, `arXiv:1110.6387`)**, **Besin–Hecher–Woltran (2021, `10.1017/s1471068421000399`)**, **Hecher (2022, `10.1016/j.artint.2021.103651`)**, **Meier–Schindler–Schmidt–Thomas–Vollmer (2015, `10.1007/s00153-015-0435-x`)**, and **Gaspers–Szeider (2026, `10.1016/j.cosrev.2025.100868`)**.
4. **Published VoRs paywalled:** diff `TPLP` 2001 (`10.1017/S1471068402001138`) vs `cs/0002001` and `TOCL` 2003 (`10.1145/601775.601779`) vs `cs/0107027` (`single.tex:430, 449–452`) if accessible.
5. **API gaps:** `OpenAlex`/`S2` (`429`), `DBLP` (PoW), `GH code search` (`401`), `Zenodo` 1× timeout (`"small stable model"`).
