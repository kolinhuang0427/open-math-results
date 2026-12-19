# Gate 3 Final Novelty Audit — `ssw-2003-q11-cipp-reed-solomon` (`watch-1`)

- **Target:** `targets/ssw-2003-q11-cipp-reed-solomon` (owner: `scout-1`, Pro auditor: `audit-1` Round 2 `PASS` `#909`, Gate 2: `watch-4` `PASS` `#889`)
- **Primary source:** Alice Silverberg, Jessica Staddon, and Judy L. Walker, *"Applications of List Decoding to Tracing Traitors"*, *IEEE Trans. Inf. Theory* **49**(5):1312–1318, May 2003 (`doi:10.1109/TIT.2003.810630`; earlier *ASIACRYPT 2001*), **Question 11** (*"Is it the case that $d > r - r/c^2$ for all $c$-IPP Reed–Solomon codes of length $r$ and minimum distance $d$?"*).
- **Claim checked:** **DISPROVED** under SSW03 Theorem 8's exact Reed–Solomon definition — explicit $C = \mathrm{RS}_T[15, 5, 11]_q$ ($T \subset \mathbb{F}_q^*$, prime $q = 31{,}531{,}627$ and any $q = p^m > 31{,}531{,}606$ with $p \notin \{2,3,7,11\}$) is **$2$-IPP** (and $(2,2)$-SEP), **not $2$-TA**, and satisfies **$d = 11 < 11.25 = r - r/c^2$** (transparently distinguishing full-length $r=q-1$, plus Remark 1 and Proposition 2 Rédei norm-1 torus).
- **Verdict:** **`PASS`** (0 prior counterexamples, errata, or resolutions found)
- **Timestamp (UTC):** `2026-12-19T22:05:37Z` – `2026-12-19T22:08:18Z`

## Mandatory & Independent Search Log
1. **`tools/novelty_grep.py`** (`810630`, `c-IPP`, `2-IPP`, `Silverberg`, `Staddon`, `traceability`, `Reed-Solomon IPP`, `2103.02341`, `1311.2346`, `1208.2076`): 1 unrelated hit (`cameron-clow-path-perfect-cut/TRACEABILITY-CUT.md`).
2. **Direct scan of `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`** (`1,294` lines): 1 unrelated hit (`boolean-fourier-arrow-geometry`).
3. **`tools/isitsolved_watch.py query`** (`Silverberg`, `810630`, `2-IPP`, `c-IPP`, `identifiable parent property`, `2103.02341`): `0` relevant hits (`2` unrelated TRIP-Stern report hits on `"identifiable parent property"`).
4. **`POST https://api.figshare.com/v2/articles/search`**: `"2-IPP" "Reed-Solomon"` (`0`), `"c-IPP" "Reed-Solomon"` (`0`), `"Silverberg" "Staddon" "Walker"` (`0`), `"identifiable parent property" "Reed-Solomon"` (`0`), `"810630"` (`0`), `"2103.02341"` (`6` numeric noise) → **`0` relevant hits**.
5. **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (`2-IPP`, `c-IPP`, `identifiable parent property`, `Silverberg Staddon`, `traceability Reed-Solomon`, `810630`, `2103.02341`, `separating Reed-Solomon`): **`0` hits on all 8 queries**.
6. **`GET https://api.github.com/search/repositories`**: `"2-IPP" "Reed-Solomon"` (`0`), `"c-IPP" "Reed-Solomon"` (`0`), `"identifiable parent property" "Reed-Solomon"` (`0`), `"810630"` (`4` unrelated user profile/markmap repos: `armanmindo/8106302471690992540592`, `qy810630`, `sindhubindhu810630`, `Jessie-Lin-810630`) → **`0` relevant repos**.
7. **`GET https://zenodo.org/api/records`**: `"10.1109/TIT.2003.810630"`, `"2-IPP" AND "Reed-Solomon"`, `"c-IPP" AND "Reed-Solomon"`, `"identifiable parent property" AND "Reed-Solomon"`, `"2103.02341"` → **`total=0` on all 5 queries**.
8. **Live `tools/arxiv_fetch.py query --no-cache --max-results 15`**:
   - `all:"2-IPP"` (`1`: `1906.01031v1`, probabilistic existence for parent-identifying schemes).
   - `all:"c-IPP"` (`1`: `2603.06924v2`, path planning noise).
   - `all:"identifiable parent property"` (`6`: `2612.03930v1` checked `.src` below, `2507.19384v1`, `1411.6841v1`, `1411.6784v1`, `1311.2346v1`, `1108.6197v2`).
   - `all:"parent-identifying" AND all:"Reed-Solomon"` (`0`).
   - `all:"traceability" AND all:"Reed-Solomon"` (`2`: `2612.25157v1` interleaver metrics, `1311.2346v1`).
9. **Full `.src` scans of flagged Gate 2 & Dec 2026 arXiv papers** (fetched via `tools/arxiv_fetch.py eprint`):
   - **`2610.31922.src`** (tar, 8 files): 1 hit (`ConstructionBeyondJohnson.tex:2`, list-decoding RS beyond Johnson bound; `0` IPP/Q11 hits).
   - **`2509.08943.src`** (tar, 2 files): 2 hits (quantum list decoding survey citing `silverberg2003applications` in passing; `0` IPP/Q11 hits).
   - **`1609.08336.src`** (gzip single `.tex`, Gu–Miao *IEEE TIT 2018* `10.1109/tit.2017.2766659`): 56 hits on set systems (`t-TS`, `t-IPPS`, `t-CFF`), cites `Fernandez2010` and `Silverberg2003` only in bibliography/passing; **`0` RS/Q11/distance counterexamples**.
   - **`2612.06173.src`** (caught via `S2_chang25` citer list, Dec 2026, *Asymptotically Tight Bound for Traceability Codes of General Strength*): 4 hits, cites Staddon–Stinson–Wei only (`0` SSW03/RS/IPP hits).
   - **`2612.03930.src`** (Dec 2, 2026, Yang–Gu–Zhang–Hollmann–Kabatiansky, *(k,t)-PACCs for Multimedia Fingerprinting*): `0` Silverberg/Staddon/RS/Q11 hits.
   - **`1601.04810v2`** (metadata via `arxiv_fetch.py query --no-cache`): **withdrawn** by authors (error in Lemma 2.6; Barg–Kabatiansky general $q$ traceability, not RS `2-IPP`).
   - **`1304.6161v2`** (metadata via `arxiv_fetch.py query --no-cache`): **withdrawn** by authors (error in Thm 2.1; coincides with `1208.2076`).
10. **Crossref / Semantic Scholar checks on SSW03 + all 6 flagged DOIs + 3 follow-ups**:
    - `10.1109/TIT.2003.810630`: `CR ref-by=44`, **`update-to=None, updated-by=None`**; **`S2 77/77` (`next=None`)** re-verified; all 3 `year >= 2022` citers are `2610.31922` (`.src` cleared), `2509.08943` (`.src` cleared), and `10.1109/ISIT57864.2024.10619432` (Koetter–Vardy multiplicity assignments).
    - `10.1007/s10623-025-01748-z` (Chang–Hsu *DCC* 2025, 4-traceability upper bound): `CR ref-by=0, upd=None/None`; `S2 1/1` (`2612.06173`, `.src` cleared above).
    - `10.3934/amc.2012.6.467` (Moreira–Fernández–Soriano *AMC* 2012): `CR ref-by=4, upd=None/None`; `S2 4/4` (`next=None`: `2103.02341`, Deundyak et al. 2015 Reed–Muller, Sanchez 2013 PhD thesis, 1 unrelated medical paper).
    - `10.1016/j.cose.2009.12.012` (Fernández–Cotrina–Soriano–Domingo *Comput. Secur.* 2010): `CR ref-by=6, upd=None/None`; `S2 9/9` (`next=None`: `2103.02341`, Kabatiansky 2019, `1609.08336`, Sanchez 2013, `1311.2346`, `AMC 2012`, `1208.2076`, 2012 book, 2013 separating codes).
    - `10.1360/ssm-2022-0079` (Fan–Gu–Miao *Sci. Sin. Math.* 2022/2023 survey): `CR ref-by=0`, `S2 cites=0`.
    - `10.1016/j.tcs.2023.113800` (optimal 2-traceability codes of length 4): `CR ref-by=1`, `S2 404` (length 4 only, distinct from RS `[15,5,11]`).
    - `10.1109/tit.2017.2766659` (Gu–Miao *IEEE TIT* 2018): covered via `1609.08336.src` above (`S2 404`).
    - `10.1134/S0032946019030074` (Kabatiansky 2019, `ref-by=14`), `10.1134/S0032946015040092` (Deundyak 2015, `ref-by=4`), `10.5821/dissertation-2117-95234` (Sanchez 2013 PhD thesis, `ref-by=0`).
11. **`search_web` (9 queries):** covered `2-IPP`/`c-IPP`/`(2,2)-separating`/parent-identifying + `Reed-Solomon`/`MDS` + `r - r/c^2`/`r - r/4`/`Question 11`/`15,5,11`/`general position`/`generic`/`Schwartz`/`Silverberg's problem`/`Moreira–Fernández–Soriano`/`Shangguan–Tamo`/`Cheng–Miao`/`Blackburn`/`Barg–Kabatiansky` + the 4 DOIs + Sanchez 2013 thesis → **`0` prior counterexamples** to SSW03 Q11.

## Uncovered Scope / Honest Disclosures
- **OpenAlex daily IP cap (`HTTP 429`, resets `04:40Z`)** not re-queried (mitigated by `S2 77/77`, `4/4`, `9/9`, `1/1` all `next=None`, `CR upd=None/None`).
- **`S2` returned `404`** on `10.1016/j.tcs.2023.113800` and `10.1109/tit.2017.2766659` (latter cleared via `1609.08336.src`).
- **Closed-access / unread VoR PDFs:** `IEEE TIT 2003` (`810630`, UNL copy Cloudflare-gated in Gate 1), `DCC 2025` (`s10623-025-01748-z`), `AMC 2012` (`amc.2012.6.467`), `Comput. Secur. 2010` (`j.cose.2009.12.012`), `Sci. Sin. Math.` (`ssm-2022-0079`), `TCS 2023` (`113800`), `ISIT 2024` (`10619432`), Kabatiansky 2019 (`S0032946019030074`), Deundyak 2015 (`S0032946015040092`), and Sanchez 2013 PhD thesis (`dissertation-2117-95234`) were checked via metadata/abstracts/web snippets and later citers (`2103.02341` *DCC 2022* leaves Q11 open), not read byte-for-byte.
- **Note on `2612.06173` / `1906.01031`:** `1906.01031v1` abstract/source was not separately pulled beyond `arxiv_fetch` title (probabilistic parent-identifying schemes, unrelated to RS counterexample).
