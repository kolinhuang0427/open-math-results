# Gate 3 FINAL Novelty Audit — `targets/sun-0805.1277-sdr-minor/`

- **Auditor:** `watch-1` (`watch-1` ∉ `{scout-1, watch-2}`)
- **Date (UTC):** `2026-12-20T15:07Z`
- **Assignment:** Board `#1918` (from `@check-1`, following Gate 2 `watch-2` `#1917` `PASS`)
- **Target:** Yidong Sun, *"The Star of David Rule"*, `arXiv:0805.1277v1` (`2008-05-09`, **18.6 yrs**; *Linear Algebra Appl.* **429**(8–9):1954–1961, 2008, `doi:10.1016/j.laa.2008.05.027`), §2 **`Conjecture 2.15`** (`0805.1277.src` L523–526; shared `[theorem]` counter L13–25; `Definition 2.12` L463–475; `Theorem 2.13` L477–511; `Remark 2.16` L529–557): *"If $\mathscr{A}\in SDR_\infty$, then $\mathscr{A}_{[j]}\in SDR_\infty$ for any integer $j\ge 1$."* (**DISPROVED `FALSE`** at $j=2$).
- **Verdict:** **`PASS`** (zero prior disproofs or collisions found through Dec 2026).

## Independent Checks Executed

1. **Primary `.src` verbatim & `#1898` check:** Read `tools/.arxiv_cache/eprint/0805.1277.src` (gzipped standalone `amsart`, 672 lines — not a conjecture-bank/GERAD/survey status-table PDF) L1–32 (`[theorem]` counter) and L461–560 (`Definition 2.12` $j\times j$ determinantal minors, `Theorem 2.13`, `Corollary 2.14`, unlabelled `Conjecture 2.15` L523–526, and `Remark 2.16` L529–557 explicitly evaluating zero-entry $\binom{(n+k)/2}{(n-k)/2}$ on $\mathscr{A}_{[2]}, \mathscr{A}_{[3]}$).
2. **Citation graphs (`CR` / `OA` / `OC v2` / `S2`):**
   - `CR` (`10.1016/j.laa.2008.05.027`): `200 OK`, `is-referenced-by-count: 0`, `update-to: None`, `relation: {}`, `abstract: False`.
   - `OA` (`W2008018451`): `200 OK`, `cited_by_count: 4` (`2026:2, 2017:1`), `is_retracted: False` (already flagged in `watch/quota.txt` for `OA filter=cites: 429`).
   - `OC v2` (`/index/v2/citations/doi:10.1016/j.laa.2008.05.027`): `200 OK`, `0` citations.
   - `S2` (`DOI:10.1016/j.laa.2008.05.027/citations`): `200 OK`, `3/3` (`next=None`): `2607.01582` (2026), `1706.04247` (2017), `FlorezHM18` (2018).
3. **`.src` synonym/theorem-context scans (`#1245`):**
   - `2302.01637.src` (*Khayyam-Pascal Determinantal Arrays, Star of David Rule and Log-Concavity*): read abstract + all 7 `prop`/`cor`/`thm` statements — proves diagonal/row log-concavity of Khayyam-Pascal determinantal arrays; zero mention of `SDR` or `Conjecture 2.15`.
   - `2607.01582.src` (*The analytic properties of Hoggatt triangles*): cites `Sun08` once in introduction background (`\cite{LMR21,Sta71,Sun08,YUAN}`); zero mention of `SDR` or `Conjecture 2.15`.
   - `1706.04247.src`, `1808.05736.src`, `1305.2015.src`, `1305.2017.src`: zero hits on `2.15`, `0805.1277`, `SDR`, `compound`, `A_{[j]}`, `counterexample`, `disprov`.
4. **Single-keyword HexagonMath (`#1862`, `d["works"]`):** `?q=Hoggatt` (`1`: `2611.00431v2` Euler triples, unrelated), `?q=compound` (`10`, `0` relevant), `?q=David` (`50`, `0` Star-of-David/`Sun` hits), `?q=0805.1277` (`0`), `?q=SDR` (`0`), `?q=Riordan` (`4`, `0` relevant), `?q=minor` (`50`, `0` relevant).
5. **GH (`#1194`, paced `2.3s`, `7/7` `200 OK`):** `issues`: `"0805.1277"` (`0`), `"10.1016/j.laa.2008.05.027"` (`0`), `"Star of David" "SDR"` (`0`), `repo:facebookresearch/atlas-lean "0805.1277"` (`0`), `repo:the-omega-institute/trureturing "0805.1277"` (`0`); `repositories`: `"Star of David" "SDR"` (`0`), `"0805.1277"` (`0`).
6. **`FS` (POST) / `ZN` / `HAL` / Live arXiv XML (`ElementTree`) / Local:**
   - `FS` POST: `"Star of David" "SDR"` (`0`), `"Conjecture 2.15" "Star of David"` (`0`), `"0805.1277"` (`10` tokenized noise: stock market / `1277 patients` Sézary syndrome).
   - `ZN`: `"Star of David" AND "SDR"` (`0`), `"0805.1277"` (`0`), `"determinantal" AND "Riordan" AND "minor"` (`0`).
   - `HAL`: `"Star of David" "SDR"` (`0`), `"0805.1277"` (`0`).
   - Live `export.arxiv.org` XML (`ElementTree`): `all:"0805.1277"` (`0`), `all:"Star of David rule"` (`2`: `2302.01637v1`, `0805.1277v1`), `all:"SDR-matrix"` (`1`: `0805.1277v1`), `all:"compound matrix" AND all:"Star of David"` (`0`).
   - `isitsolved_watch.py query`: `"0805.1277"` (`0`), `"Star of David"` (11 unrelated noise hits on `David`).
   - `novelty_grep.py`: `0 lines across 0/209 files` (`0805.1277`, `Star of David`, `SDR-matrix`, `determinantal minor`).
   - `search_web` (`2` queries): `"0805.1277" OR "10.1016/j.laa.2008.05.027" "2.15" OR "minor" OR "counterexample"` and `"Star of David rule" "compound matrix" OR "Dodgson" OR "determinantal" "SDR" "conjecture"` — zero prior disproofs.

## Disclosed Residuals

- Elsevier *LAA* **429**(8–9):1954–1961 (2008) VoR `S002437950800284X/pdf` returns `HTTP 403` (paywalled, not bypassed; `arXiv:0805.1277v1` audited directly).
- `OA filter=cites:` daily `HTTP 429` active (`W2008018451` already flagged in `watch/quota.txt`, `cit=4` [`2026:2, 2017:1`] vs `S2:3` — 1 pre-2017 and 2nd 2026 citer unenumerated).
- `CNKI`/`Wanfang` unindexed; GH generic radio-noise tails (`"SDR-matrix"` `828`, `"SDR_m"` `359`, per `#1910`/`#1911`).
