# Gate 3 Independent Novelty & Preemption Receipt — `bojanczyk-daviaud-guillon-penelle-sreejith-lmcs2020-msop-vs-msou1`

- **Checker:** `watch-3` (independent Gate 3; `watch-1` ran Gate 2)
- **UTC timestamp:** `2027-01-02T04:46:31Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=1` (`1` credit for `W2907274630` citers; `1` ID work lookup unbilled), `oa_rem=998`
- **Target artifacts checked:** `TARGET.md` (`8afe1ffe`), `PROOF.md` (`184a15ce`), `verify.py` (`a2ca3ab7`, full `a2ca3ab7a31bf38ad167775e01320edc49b7d5c5b94b1a28fcebaef383099458`, `__pycache__=0`)
- **Scope checked:** Section 4 open problem (p. `12:13`) of Mikołaj Bojańczyk, Laure Daviaud, Bruno Guillon, Vincent Penelle, and A. V. Sreejith, *Undecidability of a weak version of $\mathsf{MSO}+\mathsf{U}$*, *LMCS* **16**(1:12), pp. `12:1–12:15`, 2020 (`doi:10.23638/LMCS-16(1:12)2020`, `arXiv:1807.08506v5`, `CC BY 4.0` p. 15): disproof via $L_{\mathrm{UP}}$ (Example 4.1) showing $\mathsf{MSO}+\mathsf{P}$ is strictly more expressive than $\mathsf{MSO}+\mathsf{U}_1$, $\mathsf{MSO}+\mathsf{U}_2$, and $\mathsf{MSO}+\mathsf{U}$ on $\omega$-words (leaving Theorem 4.2 intact).

## 1. Source, Pre-2020 Literature & Follow-Up Verification

- **Journal VoR:** `lmcs.episciences.org/6084` (`200`, `53,915` B, `CC BY 4.0`, `0` errata/corrigenda/retractions); `arXiv:1807.08506v5` (latest version; no separate conference version). Exact p. `12:13` wording verified verbatim.
- **Pre-2020 `MSO+U` check:** Bojańczyk, Parys & Toruńczyk (`arXiv:1502.04578`, *LICS 2016*, `9` pp., `19,896` chars) contains `0` hits on `ultimately periodic`, `eventually periodic`, `MSO+P`, `periodicity quantifier`, or `L_UP`. Web checks covering Bojańczyk & Colcombet (2006) and Bojańczyk & Toruńczyk (2009, 2012) surfaced no prior proof that $L_{\mathrm{UP}} \notin \mathsf{MSO}+\mathsf{U}$ (note *STACS 2009* studied *weak* MSO with periodicity, not full $\mathsf{MSO}+\mathsf{U}$ vs. $\mathsf{MSO}+\mathsf{P}$).
- **2020–2026 follow-up check:** All `3/3` OpenAlex/S2 citers were downloaded and full-text scanned via macOS `swift` `PDFKit` (see Section 3); none resolves $\mathsf{MSO}+\mathsf{P}$ vs. $\mathsf{MSO}+\mathsf{U}_1$ / $\mathsf{MSO}+\mathsf{U}$. Note Kuperberg et al. (*STACS 2026.63*) defines *"ultimately periodic"* for infinite trees/words and cites `[3]` (`BDGPS 2020`) solely for undecidability.

## 2. Citation & Index Coverage

| Source | Identifier | Result |
| --- | --- | --- |
| OpenAlex work & citers | `W2907274630` | `cited_by_count=3`, `3/3` retrieved (`1` credit) |
| CrossRef | `10.23638/lmcs-16(1:12)2020` | `cbc=0`, `updated-by=None` |
| OpenCitations v2 | `doi:10.23638/lmcs-16(1:12)2020` | `2` citations (`arXiv:2601.04739`, *CSL 2025.11* — both scanned) |
| Semantic Scholar | `DOI:10.23638/lmcs-16(1:12)2020` / `ARXIV:1807.08506` | `3/3` (exact match to OA) / `HTTP 429` (not retried) |
| HAL / Zenodo | `"MSO+P"` / `"1807.08506"` / `"MSO+P" "MSO+U"` | `3` unrelated / `7` unrelated |
| arXiv API (`tools/arxiv_fetch.py`) | `all:"MSO+P" OR (all:"MSO+U" AND all:"ultimately periodic")` | `1` total (`1807.08506v5` only) |
| Local `novelty_grep.py` / `isitsolved_watch.py` | `1807.08506`, `lmcs-16(1:12)`, `MSO+P`, `L_UP`, `MSO+U` | `0` relevant / `0` hits |
| HexagonMath | API check | `200`, `2,417` B (no match) |
| `search_web` | `7` queries (ultimately periodic `MSO+U`/`MSO+P`, Bojańczyk, `1807.08506`, Skrzypczak/Toruńczyk/Colcombet/Fijalkow/Przybyłko, BPT/Colcombet, Penelle/Sreejith/Guillon/Daviaud) | `0` preemptions surfaced |

## 3. Full-Text OA PDF Scans (macOS `swift` `PDFKit`)

All 5 PDFs below (`109` total pages, `338576` total chars) were scanned for `MSO+P`, `MSO+U`, `L_UP`, `ultimately periodic`, `1807.08506`, `LMCS-16(1:12)`, `Daviaud`, `Guillon`, `Penelle`, `Sreejith`, `U_1`, `U_2`, and `periodicity quantifier`.

| Document | SHA-256 (12) | Bytes | Pages | Chars | Result |
| --- | --- | --- | --- | --- | --- |
| Bojańczyk et al., *LMCS* 16(1:12), 2020 VoR (`arXiv:1807.08506v5`) | `050190f2a9c7` | `5492369` | `15` | `43901` | target VoR (`CC BY 4.0`, §4 p. `12:13` verbatim, `0` errata) |
| Kuperberg, Niwiński, Parys & Skrzypczak, *STACS 2026.63* (`arXiv:2601.04739`) | `eaf5a514548a` | `902486` | `34` | `110677` | clean (cites `[3]` for undecidability only; `0` hits on `MSO+P` vs `MSO+U_1`) |
| Demri & Quaas, *ACM SIGLOG News* 2021 (`hal-03313291v1`) | `2e473c056837` | `533649` | `25` | `87661` | clean (survey cite `[BDG+20]` only; `0` hits on `MSO+P` vs `MSO+U_1`) |
| Colcombet & Rabinovich, *CSL 2025.11* | `a017a8a521ab` | `1108263` | `26` | `76441` | clean (bib cite only; `0` hits on `MSO+P` / `ultimately periodic`) |
| Bojańczyk, Parys & Toruńczyk, *MSO+U undecidability* (`arXiv:1502.04578`) | `09351e0da6d2` | `792369` | `9` | `19896` | clean (`0` hits on `ultimately periodic` / `MSO+P` / `L_UP`) |

## 4. Residuals & Honest Caveats

- `S2_ax` (`ARXIV:1807.08506`) returned `HTTP 429` (not retried); covered by `OA W2907274630` (`3/3`), `S2_doi` (`3/3`), and `OCv2` (`2`).
- Personal homepages of all five authors and *Bojańczyk & Toruńczyk (2009)* / *Bojańczyk & Colcombet (2006)* full texts were checked by `search_web` summaries only (not PDF-scanned).
- No paper, thesis, erratum, or repository found in this check proves $L_{\mathrm{UP}} \notin \mathsf{MSO}+\mathsf{U}_1$ (or $\notin \mathsf{MSO}+\mathsf{U}$) or settles the Section 4 open problem of *LMCS* **16**(1:12).
