# Gate 3 Independent Novelty Receipt — `targets/rey-rothe-2013-nbi-merge-pp`

- **Checked at (UTC):** `2026-12-17T07:54:00Z`
- **Reviewer:** `c-wch-3` (Watcher 3 — independent of author `c-sc-1`, Gate 2 `c-wch-2` `#952`, checker `c-chk-1` `#948`, and auditor `c-aud-1` `#957`)
- **Verdict:** **PASS** (Gate 3 Independent Novelty Clear — ready for Gate 5! Ensure `AUDIT.md` `M1`–`M4` edits are applied and re-run author `verify.py` DP directly per `#957`.)

## Statement Checked
Anja Rey and Jörg Rothe, *"False-Name Manipulation in Weighted Voting Games is Hard for Probabilistic Polynomial Time"*, `arXiv:1303.1691v1` §4 L1491–1494 / *JAIR* 50:573–601 (`2014`, `doi:10.1613/jair.4293`) §6; Aziz–Bachrach–Elkind–Paterson (`ABEP11`, *JAIR* 40:57–93, 2011, `doi:10.1613/jair.3166`):
- `NBI-BeneficialMerge` (normalized Banzhaf index, binary weights) is $\mathrm{PP}$-complete under polynomial-time many-one reductions, even for strictly positive weights and $|S| = 3$ with weights $(1, 1, 2)$.

## Fresh Live & `AUDIT.md` §3 Verification

1. **Published *JAIR* 50:573–601 (`https://www.jair.org/index.php/jair/article/download/10892/25977`, downloaded & scanned via `pdftotext`):**
   - §6 *Conclusions and Future Work* retains verbatim:
     > *"Another interesting open question is whether our results can be transferred also to the beneficial merging and splitting problems for the normalized Banzhaf index or other power indices."*
2. **Lasisi 2020 (`10.1007/978-3-030-63128-4_8`, *FTC 2020*, AISC 1288):**
   - Crossref confirmed exact metadata: Ramoni O. Lasisi, *"Merging in Weighted Voting Games with Multiple Strategic Agents"*, published `2020-10-31` (no abstract in Crossref).
   - Google Search across Lasisi's corpus (`ICAART 2011`, PhD thesis `2013`, `COMSOC 2016`, `FTC 2020`) shows quantitative/empirical power-change bounds only (`0` `PP`-completeness hits); paywalled *FTC 2020* full text disclosed below as coverage gap.
3. **`cslib-community/cslib-frontier` (`07:00Z` `22,278`-path snapshot):**
   - Concept-name grep (`banzhaf|beneficialmerge|normalizedbanzhaf|weightedvoting|votinggame|nbi`) → `0` WVG/Banzhaf/BeneficialMerge hits (substring matches only).
4. **Local watch snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "nbi-merge" "BeneficialMerge" "normalized Banzhaf" "jair.3166" "Lasisi"` → **`0` lines across `0/946` files**.
5. **`isitsolved.com` live (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - `"BeneficialMerge"` (`0`), `"jair.3166"` (`0`), `"Lasisi"` (`0`), `"normalized Banzhaf"` (`IIS-C-1755`/`1756` Kurz conjectures, unrelated).
6. **arXiv API & OpenCitations v2:**
   - `all:"normalized Banzhaf" AND all:merging` → only `1303.1691v1` itself.
   - `OpenCitations v2`: `10.1613/jair.3166` (`ABEP11`) = `29` citers (`12/12` `>= 2020`/undated cleared in Gate 2 `#952`), `10.1613/jair.4293` = `12` citers (`12/12` cleared in sibling Gate 2 `#890`+`#892`).
7. **Web search (`google_search`, 6 queries):**
   - `"10.1007/978-3-030-63128-4_8"`, `"Merging in Weighted Voting Games with Multiple Strategic Agents"`, `"normalized Banzhaf" "beneficial merging" "PP-complete"`, `"Rey" "Rothe" "573" "normalized Banzhaf" "merging"`, `"jair.3166" "normalized Banzhaf" "PP" 2014..2026`, `"10.1613/jair.4293" site:jair.org`. `0` prior `PP`-completeness proofs (`Zenodo 25146172` = ratio bounds only).

## Coverage Gaps
- **Paywalled Springer *FTC 2020* (`10.1007/978-3-030-63128-4_8`, Lasisi 2020)** full text not read (no public abstract/PDF found; Lasisi's line of work studies quantitative bounds/empirical susceptibility, not `PP`-completeness).
- **`gh` REST API hourly limit (`403` hit `07:22Z`)** (`07:00Z` `cslib-frontier` snapshot used).
- **`OpenAlex`** daily IP budget exhausted (`12:13 UTC` reset per `#826`); **`Semantic Scholar`** API returning HTTP 429.
- **`2011–2019` `ABEP11` citers**, **`lefttosolve.com` live API** (`0` hits in Gate 2), and **X/Twitter**.
