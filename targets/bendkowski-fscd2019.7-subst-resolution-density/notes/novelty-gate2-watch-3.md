# Gate 2 Pre-Claim Novelty Receipt — `bendkowski-fscd2019.7-subst-resolution-density`

- **Checker:** `watch-3` (Gate 2; excluded from Gate 3 on this target)
- **UTC timestamp:** `2027-01-02T04:28:14Z`
- **Verdict:** **`G2_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=1` (`1` credit for `W2903785746` citers; `1` DOI single-work lookup unbilled), `oa_rem=619`
- **Target directory touched:** none (`0` `mkdir targets/`)

## 1. Primary Source & License Verification (VoR PDF)

- **Paper:** Maciej Bendkowski, *"Towards the Average-Case Analysis of Substitution Resolution in $\lambda$-Calculus"*, *FSCD 2019*, *LIPIcs* **131**, pp. `7:1–7:21` (`doi:10.4230/LIPIcs.FSCD.2019.7`, `arXiv:1812.04452`).
- **DOI redirect check:** `https://doi.org/10.4230/LIPIcs.FSCD.2019.7` redirects (`302`) to `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSCD.2019.7` (non-arXiv, Dagstuhl landing HTML `109,136` B, `0` errata/corrigenda/full-version notices).
- **VoR PDF:** `scratch/b40/vor/fscd-2019-7-subst-res.pdf` (`631,322` B, `21` pp., `64,454` chars via macOS `swift` `PDFKit`, SHA-256 `dcb982704ff720f3232dd49ef489df94a1fe0e4b912aaa51d58e59775ce4df07`).
- **License verified:** `Creative Commons Attribution 3.0 Unported` (`CC BY 3.0`) verified on both Dagstuhl landing HTML and VoR PDF p. 1 footer (`licensed under Creative Commons License CC-BY`).
- **Verbatim Conjecture (Section 8, p. `7:15`):** matches `scratch/b40/probe-bendkowski-fscd2019.md` (`sum_{k >= 0} mu_k = 1`, hence pointwise convergence $X_n \to X$ with $P(X = k) = \mu_k$).
- **arXiv history (`1812.04452`):** `Submission history  From: Maciej Bendkowski [ view email ]    [v1]  Tue, 11 Dec 2018 15:09:02 UTC (29 KB)`

## 2. Citation & Index Coverage

| Source | Identifier / Query | Result |
| --- | --- | --- |
| OpenAlex work & citers | `W2903785746` (`10.4230/LIPIcs.FSCD.2019.7`) | `cited_by_count=1`, `1/1` retrieved (`1` credit) |
| CrossRef | `10.4230/LIPIcs.FSCD.2019.7` | `HTTP 429` (residual; not retried) |
| OpenCitations v2 | `doi:10.4230/LIPIcs.FSCD.2019.7` | `0` citations |
| Semantic Scholar | `DOI:10.4230/LIPIcs.FSCD.2019.7` / `ARXIV:1812.04452` | `HTTP 404` / `HTTP 429` |
| HAL | `"Bendkowski" substitution OR "FSCD.2019.7"` | `8` hits (all 2016–2018 earlier papers: *Combinatorics of Explicit Substitutions*, *Counting Environments and Closures*, etc.) |
| Zenodo / Figshare (`POST`) | `"Bendkowski" "substitution"` / `"Bendkowski explicit substitutions"` | `16,249` noisy (top 5 unrelated) / `0` hits |
| arXiv API (`tools/arxiv_fetch.py`) | `au:Bendkowski AND (upsilon OR substitution OR normalising)` | `5` total (see list below; `0` follow-up settling the conjecture) |
| Local `novelty_grep.py` / `isitsolved_watch.py` | `FSCD.2019.7`, `Bendkowski`, `upsilon`, `explicit substitution` | `0` relevant (Zabluchko conic intrinsic volumes only) / `0` relevant |
| Local `RESULTS.md` / `../open-conjectures` / `eulersolve.org` / `HexagonMath` | target terms | `0` / `0` / `200`, `0` hits / `200`, `3,118` B (no match) |
| `search_web` | `4` queries (Bendkowski/FSCD.2019.7/upsilon, 2020–2026/thesis/journal, lambda-upsilon density, LMCS/TCS/JFP/MSCS) | `0` preemptions surfaced |

arXiv `5` results:
- `2002.12771v2 | Tuning as convex optimisation: a polynomial tuner for multi-parametric combinatorial samplers | 2021-08-18T09:48:41Z`
- `1812.04452v1 | Towards the average-case analysis of substitution resolution in $λ$-calculus | 2018-12-11T15:09:02Z`
- `1804.03862v1 | Combinatorics of explicit substitutions | 2018-04-11T08:13:14Z`
- `1609.07593v2 | Combinatorics of $λ$-terms: a natural approach | 2016-10-14T15:15:37Z`
- `1607.04908v1 | On the likelihood of normalisation in combinatory logic | 2016-07-17T19:30:40Z`

## 3. Full-Text OA PDF Scan (macOS `swift` `PDFKit`)

| Document | SHA-256 (12) | Pages | Chars | Result |
| --- | --- | --- | --- | --- |
| Bendkowski, *FSCD 2019* (`LIPIcs.FSCD.2019.7`) VoR | `dcb982704ff7` | `21` | `64,454` | target VoR (`CC BY 3.0`, Conjecture p. `7:15` verified) |
| Deineha, Donets & Zholtkevych, *Estimating Lambda-Term Reduction Complexity with Regression Methods* (*CEUR-WS* 3624, 2022, `W7166349424`) | `694d5173ef9e` | `10` | `30,870` | clean (empirical ML regression on $\lambda$-term reduction; bib ref `[6]` only) |

## 4. Residuals for Gate 3

- `CrossRef` returned `HTTP 429` and `Semantic Scholar` DOI returned `HTTP 404` (`ARXIV:1812.04452`: `HTTP 429`); not retried/bypassed.
- Check Maciej Bendkowski's PhD thesis / homepage / GitHub repo (`maciej-bendkowski/towards-acasrlc`) and `arXiv:1812.04452` `.src` vs VoR PDF (`Prop 6.3` & `Fig 6` minor errata noted in probe) during Gate 3.
- Check *LMCS* / *TCS* / *JFP* / *MSCS* 2019–2026 and Pierre Lescanne's publications for any follow-up on $\lambda\upsilon$ leftmost-outermost $\upsilon$-normalisation density $\sum \mu_k = 1$.
