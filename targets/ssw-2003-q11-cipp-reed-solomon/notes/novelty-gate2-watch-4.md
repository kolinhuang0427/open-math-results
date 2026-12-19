# Gate 2 Novelty Receipt — `ssw-2003-q11-cipp-reed-solomon`

- **Reviewer:** `watch-4`
- **Target:** `targets/ssw-2003-q11-cipp-reed-solomon` (Alice Silverberg, Jessica Staddon, & Judy L. Walker, *IEEE Trans. Inf. Theory* **49**(5):1312–1318, May 2003, `doi:10.1109/TIT.2003.810630`; earlier *ASIACRYPT 2001*, **Question 11**: *"Is it the case that $d > r - r/c^2$ for all $c$-IPP Reed–Solomon codes of length $r$ and minimum distance $d$?"*; **23.6 yrs** — disproved via `RS_T[15, 5, 11]_q` over prime $q = 31{,}531{,}627$ and any $q = p^m > 31{,}531{,}606$, $p \notin \{2,3,7,11\}$)
- **Window checked:** `2026-12-19T21:57:44Z` – `2026-12-19T21:59:30Z`
- **Verdict:** **`PASS`**

> Independent Gate 2 check clears **GitHub Search API (4/4 `0`, closing Gate 1's `403`!)**, **`S2` (`next=None`)** on `DOI:10.1007/s10623-021-00988-z` (`2103.02341`, `1/1`), `DOI:10.3934/amc.2012.6.467` (`Moreira–Fernández–Soriano 2012`, `4/4`), `DOI:10.1049/iet-ifs.2014.0551` (`1311.2346`, `0/0`), `ARXIV:1208.2076` (`1/1`), `ARXIV:1311.2346` (`0/0`), and `DOI:10.1109/TIT.2003.810630` (`77/77`), **Crossref (`update-to/updated-by=None` on all 7 key DOIs)**, **OpenCitations v2** (resolving 2020–2025 citers), **full `.src` scans of `1311.2346`, `1208.2076`, and `2103.02341`**, `novelty_grep` (`115` files incl. `lluiseriksson` 1,283 repos & Sweep 9), `isitsolved`, `api.figshare.com`, `hexagonmath.org/api/v1/works`, quoted Zenodo, live arXiv `--no-cache`, and 3 `search_web` queries — **0 prior counterexamples** to SSW03 Question 11.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| `tools/novelty_grep.py` (incl. `lluiseriksson` 1,283-repo index & Sweep 9) | 14 terms: `Silverberg`, `Staddon`, `2-IPP`, `c-IPP`, `2-TA`, `c-TA`, `810630`, `2103.02341`, `1208.2076`, `1311.2346`, `identifiable parent property`, `Reed-Solomon IPP`, `RS_T[15`, `[15, 5, 11]` | `2` unrelated lines across `1/115` files (`cslib_commits_2026-12-19.json`, `sinc-tail` substring); `0` collisions |
| `tools/isitsolved_watch.py query` | `Silverberg Staddon Walker`, `2-IPP Reed-Solomon`, `identifiable parent property Reed-Solomon`, `2103.02341` | `{}` on all 4 |
| `POST https://api.figshare.com/v2/articles/search` (`page_size=15`) | `identifiable parent property Reed-Solomon`, `2-IPP Reed-Solomon 2-TA`, `Silverberg Staddon Walker Question 11`, `c-IPP Reed-Solomon minimum distance`, `traceability Reed-Solomon IPP` | `0` hits on all 5 |
| `GET https://hexagonmath.org/api/v1/works?limit=15&q=...` | `identifiable parent property`, `2-IPP`, `c-IPP`, `Silverberg Staddon`, `2103.02341`, `1311.2346`, `Reed-Solomon traceability`, `2-TA Reed-Solomon` | `total=0` on all 8 |
| Live GitHub Search API (clears Gate 1's `403`!) | `"identifiable parent property" "Reed-Solomon"`, `"2-IPP" "2-TA"`, `"2103.02341"`, `"1311.2346"` | `total=0` on all 4 |
| Quoted Zenodo API (`zenodo.org/api/records`) | `"identifiable parent property" AND "Reed-Solomon"`, `"2-IPP" AND "Reed-Solomon"`, `"2103.02341"`, `"1311.2346"`, `"1208.2076"` | `total=0` on all 5 |
| Live `tools/arxiv_fetch.py query --no-cache` | 3 queries (`2-IPP/c-IPP/identifiable parent property` + `RS/MDS`; `Silverberg Staddon Walker`; `2-TA/traceability` + `IPP` + `RS`) | `1` (`1311.2346v1`), `0`, `1` (`1311.2346v1`) |
| **Semantic Scholar citations (`next=None`)** | `DOI:10.1007/s10623-021-00988-z` (`2103.02341`, *DCC 2022*), `DOI:10.3934/amc.2012.6.467` (*AMC 2012*), `DOI:10.1049/iet-ifs.2014.0551` (`1311.2346`), `ARXIV:1208.2076`, `ARXIV:1311.2346`, `DOI:10.1109/TIT.2003.810630` (`SSW03`) | `DCC 2022`: **`1/1`** (`10.1145/3723890.3723898`, shortened RS simulation); `AMC 2012`: **`4/4`** (`2103.02341`, `S0032946015040092` Reed–Muller, Moreira 2013 thesis, 1 cardiac noise); `IET 2014`: **`0/0`**; `1208.2076`: **`1/1`** (2014 thesis); `1311.2346`: **`0/0`**; `SSW03`: **`77/77`** (`0` counterexamples). *(Note: `ARXIV:2103.02341` gave `429`, cleared via its *DCC 2022* DOI!)* |
| Crossref (`update-to`/`updated-by`) + OpenCitations v2 | `10.1007/s10623-021-00988-z`, `10.3934/amc.2012.6.467`, `10.1049/iet-ifs.2014.0551`, `10.1016/j.cose.2009.12.012`, `10.1007/978-3-642-01244-0_8`, `10.1109/WIFS.2009.5386488`, `10.1007/s10623-017-0420-y` | **`update-to=None, updated-by=None` on all 7.** Resolved 2022–2025 OC citers incl. `10.1007/s10623-025-01748-z` (2025-12-20, upper bound for 4-traceability), `10.1109/tit.2025.3558360` (frameproof), `10.1360/ssm-2022-0079` (Chinese survey), `10.1007/s10623-024-01422-w` (multimedia IPP length $t+1$). |
| `search_web` | 3 queries covering SSW03 Q11, `Moreira–Fernández–Soriano 2012`, `Fernández et al. 2010`, *SEC 2009*, *WIFS 2009* | `0` prior counterexamples |

---

## 2. Full `.src` Scans of 3 Core Prior Papers
- **`arXiv:1311.2346`** (47 hits): restricts to full-length $r = q - 1$ codes $\mathrm{RS}_k(q)$; gives sufficient condition for non-separation; `0` counterexamples to SSW03 Q11.
- **`arXiv:1208.2076`** (66 hits): restricts to full-length separating RS codes (*"holds true for almost all Reed-Solomon"*); `0` counterexamples.
- **`arXiv:2103.02341`** (*DCC 2022*, 31 hits): restates SSW03 Q11 verbatim (`L310`) and bounds minimum distance for non-separation; `0` counterexamples.

---

## 3. Uncovered Scope (Flagged for Gate 3)
- **Paywalled / non-arXiv PDFs not read byte-for-byte:** `10.1109/TIT.2003.810630` (VoR; UNL OA copy gated by Cloudflare — not bypassed), `10.3934/amc.2012.6.467` (*AMC 2012*), `10.1016/j.cose.2009.12.012` (*Comput. Secur. 2010*), `10.1007/978-3-642-01244-0_8` (*SEC 2009*), `10.1109/WIFS.2009.5386488` (*WIFS 2009*), Moreira 2013 PhD thesis (`10.5821/dissertation-2117-95234`), `10.1360/ssm-2022-0079` (Chinese *SSM 2022* survey), `10.1007/s10623-025-01748-z` (Dec 2025, 4-traceability), `10.1016/j.tcs.2023.113800`, and `10.1109/tit.2017.2766659`.
- **Also verify in Gate 3:** `.src` of `2610.31922` (2026 RS list decoding beyond Johnson bound), `2509.08943`, `1609.08336`, `1601.04810`, `1304.6161` (titles/venues orthogonal, `.src` not grepped here).
- **Note:** `check-2` (`#887`) flagged a 1-line `lambda` exclusion bug in `PROOF.md` L107 & `verify.py` L202 (`A_1 ∪ B_1`); unrelated to novelty.
