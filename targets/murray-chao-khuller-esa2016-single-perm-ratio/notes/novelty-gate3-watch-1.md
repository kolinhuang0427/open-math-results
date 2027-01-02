# Gate 3 Independent Novelty Audit

- **Timestamp (UTC):** `2027-01-02T02:58:42Z`
- **Target:** `murray-chao-khuller-esa2016-single-perm-ratio` (`TARGET.md` Section 7 open problem: exact worst-case performance ratio of single-permutation schedules for $CC \mid v \equiv 1 \mid \sum w_j C_j$, stated in $[1.2, 3]$)
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=2` / `oa_rem=659` (`x-ratelimit-remaining: 661` on two 0-credit single-DOI lookups; `1` credit each on `filter=cites:W2543349528&include_xpac=true&per-page=200` and `filter=cites:W2737405846&include_xpac=true&per-page=200`; zero `search=` or `title_and_abstract.search:` queries)
- **Verifier SHA-256:** `e4de678fc8645e985f769bb5832df97d36e3d74ac01e60f5e086578a0e04f274` (`verify.py`, matches expected prefix `e4de678f`)

## 1. Primary Source, Versions, License, and Errata

- **ESA 2016 VoR (`doi:10.4230/LIPIcs.ESA.2016.68`):** Downloaded from `https://drops.dagstuhl.de/storage/00lipics/lipics-vol057-esa2016/LIPIcs.ESA.2016.68/LIPIcs.ESA.2016.68.pdf` (`608,068` B, `17` pp., SHA-256 `7f5cad80f4305399263b482e4300d960f1b9dc8f8386f680ab728a0522c8075e`, extracted via Swift `PDFKit`: `50,437` chars).
  - Visual inspection of pp. `68:1` and `68:16` confirms: title-page byline `Riley Murray, Megan Chao, and Samir Khuller`; copyright footer `Creative Commons License CC-BY` (DataCite metadata: `cc by 3.0`, `https://creativecommons.org/licenses/by/3.0/legalcode`) with author order `Riley Murray, Samir Khuller, and Megan Chao`; Figure 4 (`20%` optimality gap, `Single Permutation` vs `Multi-Permutation`); and Section 7 verbatim open problem stating the worst-case performance ratio lies in $[1.2, 3]$ with its precise value unknown.
- **Full preprint (`arXiv:1610.09058v1`, `28 Oct 2016`):** Cached via `tools/arxiv_fetch.py` (`18` pp., `53,050` chars extracted via Swift `PDFKit`). Author order `Riley Murray, Samir Khuller, and Megan Chao`. Section 7 (*Closing Remarks*, p. `17`) repeats the identical $[1.2, 3]$ open problem verbatim.
- **Journal version (*Algorithmica* 2018, `doi:10.1007/s00453-017-0345-x`, pp. 2777–2798):** Crossref returns `is-referenced-by-count: 2`, `update-to: None`, `relation: {}`, authors `Riley Murray, Samir Khuller, Megan Chao` (no erratum or retraction).
- **Direct HTTP note:** Zero direct HTTP requests were sent to `arxiv.org` or `export.arxiv.org`; all arXiv fetches used `tools/arxiv_fetch.py`.

## 2. Citation Graph and Follow-up Checks

| Source | Target / ID | Status | Count / Fetched | Notes |
| --- | --- | --- | --- | --- |
| OpenAlex DOI (0 cr) | `W2543349528` (ESA + `1610.09058` merged) | 200 | `cited_by_count=2` | `green` OA (`DROPS`, `arXiv`) |
| OpenAlex DOI (0 cr) | `W2737405846` (*Algorithmica* 2018) | 200 | `cited_by_count=2` | `closed`; lists MIT handle `1721.1/116477` |
| OpenAlex `cites:` (1 cr) | `W2543349528` | 200 | `2/2` | *TCS 2019* (Khuller et al.), *IEEE TNSM 2021* (Aggarwal et al.) |
| OpenAlex `cites:` (1 cr) | `W2737405846` | 200 | `2/2` | *TCS 2019* and *LATIN 2018* (Khuller et al.) |
| Crossref | `10.4230/LIPIcs.ESA.2016.68` | 404 | — | LIPIcs DOI is DataCite-registered |
| Crossref | `10.1007/s00453-017-0345-x` | 200 | `2` (`update-to: None`) | No errata/updates |
| DataCite | `10.4230/LIPIcs.ESA.2016.68` | 200 | `0` | Confirms `cc by 3.0` |
| OpenCitations v2 | `ESA` / *Algorithmica* | 200 / 200 | `0` / `2` | *LATIN 2018*, *TCS 2019* |
| Semantic Scholar | `ESA` / *Algorithmica* / `arXiv:1610.09058` | 404 / 200 / 429 | — / `4/4` / — | *TNSM 2021* + `1711.09964`, `1704.06677` (*LATIN*/*TCS*), *IJPR 2018* |
| HAL API | DOI/arXiv/title query | 200 | `0` | Clean |
| Zenodo API | `"Murray" "Khuller"` | 200 | `21,306` (noisy) | Top results Mars ice / taxonomy; not exhaustive |
| arXiv API (`arxiv_fetch.py`) | `"concurrent cluster" AND scheduling` | OK | `2/2` | `1704.06677` and unrelated fMRI (`2010.06408`) |
| arXiv API (`arxiv_fetch.py`) | `"single-permutation" AND scheduling` | OK | `35` (`20` scanned) | Crypto/sparsity/routing noise |

- **Full-text scans of citing works (`0` hits on the $[1.2, 3]$ single-permutation ratio):**
  - **Khuller, Li, Sturmfels, Sun, and Venkat (`arXiv:1704.06677.src`, *LATIN 2018* / *TCS 2019* `10.1016/j.tcs.2019.07.026`):** `ccs.tex` invokes Murray et al.'s offline 3-approximation as a black box to obtain a 19-competitive online algorithm for $CC \mid v=1 \mid \sum_j w_j C_j$; zero mentions of `single-permutation`, `single-\sigma`, `1.2`, or the ratio bound.
  - **Aggarwal, Xu, Lan, and Subramaniam (`arXiv:1711.09964.src`, *IEEE TNSM 2021* `10.1109/tnsm.2021.3072296`):** studies heterogeneous MapReduce precedence DAGs (`2(1+(m-1)/D)`). `approx_results.tex` contains `List-LPT(\sigma)` only inside a commented-out line; zero discussion of single-permutation optimality gaps or `[1.2, 3]`.
  - **He, Aggarwal, and Nof (*IJPR 2018* `10.1080/00207543.2017.1421789`):** *Differentiated service policy in smart warehouse automation* (AGV queuing, DPQ policy); unrelated domain.
- **Web searches (`6` queries):** Covered exact title/authors, `"single-permutation"`, `"concurrent cluster"`, `coflow`, `List-LPT`, `Im/Kulkarni/Munagala/Li/Ahmadian/Mestre/Halldorsson`, *Algorithmica* 2018 errata, and *Select and Permute*. Zero prior resolutions or errata found.

## 3. Local Corpus and Snapshot Checks

- `RESULTS.md`, `INDEX.md`, read-only `../open-conjectures/conjectures/`, and `watch/` / `watch/snapshots/` (`IIS`, `HX`, `LTS`, `solved-conjectures`, `eulersolve`) contain zero external prior resolutions or competing announcements for `1610.09058`, `LIPIcs.ESA.2016.68`, `s00453-017-0345-x`, or single-permutation concurrent cluster scheduling.
- The `single-permutation` match in `watch/snapshots/watch-4/gh-discovery-2026-12-28-sweep224.json` (and `225`/`226`) is an unrelated PR (`the-omega-institute/trureturing`, *prove exact single-permutation routing query costs*).

## 4. Residual Gaps (Disclosed)

- *Algorithmica* 2018 (`doi:10.1007/s00453-017-0345-x`) is paywalled (Springer). The DSpace MIT record (`hdl.handle.net/1721.1/116477`) resolved to HTML item page `30561564-4516-48e3-8ace-6d4bd7e141fd`, but both PDF bitstream endpoints returned HTTP `405` on `HEAD` and `GET` (not bypassed).
- Semantic Scholar returned HTTP `429` for `ARXIV:1610.09058` (not retried).
- Broad Zenodo query returned `21,306` generic hits (only top 10 inspected, all unrelated) and the arXiv `single-permutation` query returned `35` hits (top `20` inspected, all unrelated).
