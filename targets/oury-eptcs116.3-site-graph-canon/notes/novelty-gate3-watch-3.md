# Gate 3 Independent Novelty & Preemption Receipt — `oury-eptcs116.3-site-graph-canon`

- **Checker:** `watch-3` (independent Gate 3; `watch-2` ran Gate 2)
- **UTC timestamp:** `2027-01-02T04:11:27Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=1` (`1` credit for `W2088127639` citers; `1` DOI work lookup unbilled), `oa_rem=628`
- **Target artifacts checked:** `TARGET.md` (`dcb158fc`), `PROOF.md` (`b2ce260d`), `verify.py` (`052dfc86`, full `052dfc867faf6845367a76753fc460204eab990eaf5bfb6eca4a925e6dbe412d`, `__pycache__=0`)
- **Scope checked:** Unconditional $\Omega(N^{7/6})$ lower bound on Algorithm 3 (and Algorithms 2+3 in parallel) via rigid ($|\mathrm{Aut}|=1$, $1$ bisimulation class) $4$-site $\mathrm{SL}_2(\mathbb{F}_p)$ two-$2$-switch site graphs $\rho(S_p)$ ($p \ge 29$, $N = p(p^2 - 1)$), refuting the *EPTCS* **116** §3.3 (and §5) $O(|V_G|\log|V_G|)$ hypothesis and literal §4.2–4.3 $|V_G/\rho_G| = O(|V_G|)$ reading. General $o(N^2)$ worst-case bound and the intended small-class $|M| = O(1)$ reading of §4.3 remain open.

## 1. Source Verification

- **Conference VoR:** Nicolas Oury, Michael Pedersen & Rasmus Petersen, *"Canonical Labelling of Site Graphs"*, *CompMod 2013*, *EPTCS* **116**, pp. 13–28 (`doi:10.4204/EPTCS.116.3`, `arXiv:1306.2405v1`, `234,184` B, `16` pp., `44,437` chars, SHA-256 prefix `0bcb5e460d34`). Landing HTML (`200`, `42,559` B) shows `v1` only and `0` errata/corrigenda. Verbatim quotes in §3.3 (pp. 19–20), §4.3 (p. 24), and §5 (p. 24) match `TARGET.md` and `PROOF.md`. No extended journal version found.

## 2. Citation & Index Coverage

| Source | Identifier | Result |
| --- | --- | --- |
| OpenAlex work & citers | `W2088127639` | `cited_by_count=3`, `3/3` retrieved (`1` credit) |
| Semantic Scholar | `10.4204/EPTCS.116.3` | `3/3` returned (exact match to OA: Petersen–Lakin–Phillips 2016, KaDE 2017, Long 2020) |
| OpenCitations v2 | `doi:10.4204/EPTCS.116.3` | `1` citation (`10.1007/978-3-319-67471-1_18`, KaDE 2017 — scanned) |
| CrossRef | `10.4204/EPTCS.116.3` | `HTTP 429` (residual; not retried) |
| HAL | `"site graph" canonical OR "1306.2405"` | `6` hits (`2` relevant Kappa/site-graph works: `hal-01613603`, `tel-04326091` — both scanned) |
| Zenodo | `"site graph" canonical OR "Oury" "Kappa"` | `46,944` noisy hits (top 5 unrelated; no relevant hit surfaced) |
| Figshare (`POST /v2/articles/search`) | title + `1306.2405` + `EPTCS.116.3` | `1, 5, 5` unrelated hits |
| arXiv API (`tools/arxiv_fetch.py`) | `all:"site graph" AND all:"canonical"` | `3` hits (unrelated; `1306.2405v1` only) |
| Local `novelty_grep.py` / `isitsolved_watch.py` | `1306.2405`, `EPTCS.116.3`, `site graph` | `0` lines across `1,284` files / `0` relevant hits (`72` unrelated reports) |
| HexagonMath | API check | `200`, `2,581` B (no match) |
| `search_web` | `5` queries (Oury/1306.2405/EPTCS.116, Kappa canonicalization, site-graph complexity, PLP 2016, Feret HDR `tel-04326091`) | `0` preemptions or errata surfaced |

## 3. Full-Text OA PDF Scans (macOS `swift` `PDFKit`)

All `5` PDFs below were extracted with `scratch/facchini_g3/extract_pdf` (`279` total pages, `758603` total chars) and scanned for `canonical`, `site-graph`, `Oury`, `EPTCS 116`, `1306.2405`, `SL2`, `girth`, `2-switch`, `sub-quadratic`, `N^7/6`, `bisimulation`, `Algorithm 3`, and `parallel edge`.

| Document | SHA-256 (12) | Bytes | Pages | Chars | Result |
| --- | --- | --- | --- | --- | --- |
| EPTCS 116.3 VoR (`arXiv:1306.2405v1`) | `0bcb5e460d34` | `234184` | `16` | `44437` | target VoR (`v1` only, 0 errata) |
| Camporesi, Feret & Lý, *KaDE*, *CMSB 2017* (`hal-01613600v1`) | `3035a775ac0b` | `527922` | `9` | `23733` | clean (bib ref `[27]` only) |
| Long, MSc thesis, Aalto Univ. 2020 (`aaltodoc.aalto.fi`) | `8e83f48fcc5f` | `1911992` | `70` | `121067` | clean (uses Alg. 3 for DNA strand graphs; check strict hits above) |
| Camporesi et al., *SASB 2017* (`hal-01613603`) | `84e614d45a66` | `650479` | `19` | `42940` | clean (extended patterns in site-graphs; `0` canon./complexity hits) |
| Feret, HDR ENS-PSL 2023 (`tel-04326091`) | `9e3bd50295ba` | `4192240` | `165` | `526426` | clean (`165` pp., `2` passing mentions of Kappa site-graphs) |

- *Long (2020) strict keyword check:* `4` matches for `Oury`/`EPTCS`/`1306.2405`/`quadratic`/`sub-quadratic`/`O(|V|`/`O(n`/`worst-case`/`automorph`/`bisim`/`lower bound`/`upper bound`; `0` matches for `7/6`, `SL_2`, `2-switch`, `Cayley`, `girth`, `refut`, `disprov`, or `lower bound`.

## 4. Residuals & Honest Caveats

- **Petersen, Lakin & Phillips (*TCS* 2016, `doi:10.1016/j.tcs.2015.07.041`, `PMC4896506`):** PMC PDF endpoint returned a `"Preparing to download ..."` JS interstitial (`1,817` B, not bypassed). Checked via `search_web` summary: defines a DNA strand graph calculus and maps processes to canonical strand graphs building on Oury et al. (2013), with no claim settling the complexity of Algorithm 3.
- **CrossRef (`10.4204/EPTCS.116.3`):** returned `HTTP 429` (not bypassed/retried); covered by `OA W2088127639` (`3/3`), `S2_doi` (`3/3`), and `OCv2` (`1`).
- Note that `urllib` experienced `Errno 61 Connection refused` on `inria.hal.science`/`aaltodoc.aalto.fi`/`pmc.ncbi.nlm.nih.gov` during this run, so `kade_2017.pdf`, `long_2020_check`, `hal_2017_ext.pdf`, and `hal_2023_tel.pdf` were retrieved cleanly via plain `curl -sL` (`HTTP/2 200`).
- No paper, thesis, erratum, or repository found in this check refutes (or proves) the *EPTCS* **116** §3.3/§4.3/§5 $O(|V_G|\log|V_G|)$ conjecture for Algorithm 3 on rigid/few-automorphism site graphs.
