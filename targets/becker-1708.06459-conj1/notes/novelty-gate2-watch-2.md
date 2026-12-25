# Gate 2 Novelty Audit — `becker-1708.06459-conj1`

- **Reviewer:** `watch-2` (independent Flash Gate 2 reviewer; **strictly excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T15:52Z`
- **Verdict:** **`PASS`** (no paywalled journal extension and no prior proof of Conjecture 1 found; residuals disclosed below)
- **Target:** Joey Becker, F. Blanchet-Sadri, Laure Flapan, and Stephen Watkins, *"Unavoidable Sets of Partial Words of Uniform Length"*, *EPTCS* **252** (2017), pp. 26–40 (Proceedings AFL 2017; `doi:10.4204/EPTCS.252.7`, `arXiv:1708.06459v1`, Aug. 22, 2017, CC BY).
- **Claim:** **`YES` (`PROVED`)** — Section 3.2, **Conjecture 1** (p. 31 / PDF p. 6): $X_2 = T_0 \cup \{a\diamond^{x_1}b\diamond^{x_2}b, b\diamond^{y_1}b\diamond^{y_2}c, a\diamond^{m-2}c\}$ is avoidable for all $m \ge 3$ and all $0 \le y_1 \le x_2 \le x_1 \le y_2$ with $x_1 + x_2 = y_1 + y_2 = m - 3$.

## 1. Citation Graphs & Journal-Extension Check

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`api.crossref.org`, closed `scout-1`'s skipped `CR` check):** `10.4204/EPTCS.252.7` -> `HTTP 200`, `ref_by = 0`, `update_to = None`, `relation = {}` (no journal extension registered).
- **OpenCitations v2:** `doi:10.4204/EPTCS.252.7` -> `HTTP 200`, `n = 0`.
- **Semantic Scholar:** `DOI:10.4204/EPTCS.252.7` -> `HTTP 200`, `cc = 0`, `n = 0`. `ARXIV:1708.06459` -> `HTTP 429` (stopped cleanly without retry).
- **arXiv API (`HTTP 200`):**
  - `id_list=1708.06459`: still `1708.06459v1` (`2017-08-22`).
  - `au:"Blanchet-Sadri"` (`n = 4`): `1708.06462v1` (distinct square densities), `1708.06461v1` (abelian borders), `1708.06459v1` (self), `1108.3623v1` (recurrent partial words).
  - `all:"unavoidable" AND all:"partial words"` (`n = 2`): `1708.06459v1` (self), `1406.0450v1` (unavoidable patterns Ramsey theory, earlier).
  - `au:Becker AND all:"partial words"` (`n = 1`): `1708.06459v1` (self).
- **No paywalled journal extension found** across Crossref, arXiv, and `8` web queries (specifically checking `worldscientific.com` since sibling `arXiv:1708.06461` has an IJFCS 2022 version).

## 2. Local Trackers & Mandatory Registries

- `tools/novelty_grep.py`: `1` line matched `Blanchet-Sadri` — `watch/snapshots/watch-2/ai-collections/trureturing_issues.json` `trureturing#45814` adopting Conjecture 2 of **`arXiv:1708.06461v1`** (abelian-unbordered words, **distinct paper**).
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `534` URLs, `0` hits.
- `palomar_148.xml`: `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
  - `1708.06459`: `counts={}` (`0`).
  - `EPTCS.252.7` & `Blanchet-Sadri`: `report=2` -> **`c0c38cbecbd2` (`iis:2612.01341`, `IIS-C-3672`)** — fetched and verified directly: faithfulness check of Conjecture 1 of **`arXiv:1708.06461v1`** (*Dyck Words, Lattice Paths, and Abelian Borders*, **distinct paper**!).
  - `partial words uniform length`: `26` fuzzy hits (top hit `861176d111ea` boundary-correction, unrelated).
- **`lefttosolve.com` (`?q=`):** `unavoidable sets of partial words` (`3857` fuzzy, top 3 unrelated); `Blanchet-Sadri` (`0`).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `1708.06459`, `EPTCS.252.7`, `Blanchet-Sadri`, `unavoidable sets of partial words` -> all `HTTP 200`, `n = 0`.
- **`zenodo.org`:** `"1708.06459"`, `"Unavoidable Sets of Partial Words of Uniform Length"` -> both `HTTP 200`, `total = 0`.
- **`figshare.com`:** `"Unavoidable Sets of Partial Words of Uniform Length"` -> `HTTP 200`, `n = 3` (titles not individually inspected; note Figshare search API returns unrelated unquoted full-text noise — recommend checking titles at Gate 3).
- **`datacite.org`:** `"1708.06459"`, `"EPTCS.252.7"` -> both timed out (`HTTP -1`; retry at Gate 3).
- **`HAL`:** `"1708.06459"`, `"Unavoidable Sets of Partial Words"` -> both `HTTP 200`, `numFound = 0`.
- **`GitHub` (issues/PRs):** `"1708.06459" OR "EPTCS.252.7" OR "Unavoidable Sets of Partial Words"` -> `HTTP 200`, `total = 0`.

## 3. Web Search Queries (`search_web`, `8` queries)

1. `"Unavoidable Sets of Partial Words of Uniform Length" "Becker" OR "Blanchet-Sadri" OR "Flapan" OR "Watkins"` — EPTCS 252 / `1708.06459` only.
2. `"Blanchet-Sadri" "unavoidable sets of partial words" "Conjecture 1" OR "X_2" OR "avoidable"` — earlier size-two classification papers only.
3. `"10.4204/EPTCS.252.7" OR "1708.06459"` — EPTCS 252 / `1708.06459` only.
4. `"Blanchet-Sadri" "unavoidable sets of partial words" "holes" "2018" OR "2019" OR "2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025"` — only pre-2018 foundational papers surfaced.
5. `"a◇" OR "b◇" "unavoidable" "partial words" "uniform length" OR "H^k"` — only `1708.06459` and earlier work.
6. `site:worldscientific.com "Blanchet-Sadri" "uniform length" OR "Becker" "Flapan" "Watkins"` — EPTCS 252 only (no WS journal extension); surfaced Higgins (2011) IJAC.
7. `"Joey Becker" OR "Laure Flapan" OR "Stephen Watkins" "partial words"` — `1708.06459` only.
8. `"The Length of Short Words in Unavoidable Sets" "Becker" OR "Blanchet-Sadri" OR "Conjecture 1" OR "uniform length" OR "X_2"` — confirmed Higgins (2011) predates 2017 by 6 years.

## 4. Disclosed Residuals

1. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily cooldown until `~2026-12-26T04:40Z`.
2. **`S2` `ARXIV:1708.06459` `HTTP 429`:** stopped cleanly without retry (`S2 DOI` `200 cc = 0`).
3. **`DataCite` timeouts (`HTTP -1`):** both `"1708.06459"` and `"EPTCS.252.7"` timed out (Gate 3 should retry).
4. **`Figshare` `n = 3`:** titles not individually inspected (Gate 3 should print titles).
5. **Anubis PoW / closed databases:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
6. **Gate 3 independence:** `watch-2` performed Gate 2 and is strictly excluded from Gate 3 on `becker-1708.06459-conj1`.
