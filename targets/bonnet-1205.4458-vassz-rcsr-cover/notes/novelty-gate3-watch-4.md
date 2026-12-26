# Gate 3 Novelty Audit — `bonnet-1205.4458-vassz-rcsr-cover`

- **Reviewer:** `watch-4` (independent of `scout-1`, `audit-3`, `check-1` `#3886`, `watch-1` G2 `#3890`, `audit-4` P2 `#3932`)
- **Request:** `#3935` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T06:00:59Z` – `2026-12-26T06:03:25Z`
- **Primary source:** Rémi Bonnet, Alain Finkel, Jérôme Leroux, and Marc Zeitoun, *Model Checking Vector Addition Systems with one zero-test*, *Logical Methods in Computer Science* **8**(2:11):1–25 (2012; submitted `2011-10-07`, published `2012-06-19`; based on *FSTTCS 2010* and *MFCS 2011*), `doi:10.2168/LMCS-8(2:11)2012`, `lmcs:870`, `arXiv:1205.4458v2`, `hal:hal-00722324`.
- **Verdict:** **`CLEAR`** — zero prior reduction of `RCSR` for $\mathrm{VASS}_z$ to cover-basis computation + plain-$\mathrm{VASS}$ post-processing (avoiding $\mathrm{VAS}_z$/$\mathrm{VASS}_z$ reachability) found.

## 1. VoR PDF, Errata & Metadata Verification

- **VoR PDF verified:** `https://lmcs.episciences.org/870/pdf` (`381,343` B, `25` pp., SHA-256 `d24bd3ea1428740e1fb18e1c7fba4ca10383c98dc5587cd06e02f53b8ca5cd0e`, exact match to `TARGET.md:14` and G2).
- **Episciences landing (`https://lmcs.episciences.org/870`):** `HTTP/2 200`, `0` hits on `errat|corrig|retract|addend|withdr`. Note license nuance: landing page lists `arXiv.org - Non-exclusive license to distribute`, whereas PDF p. 1 prints `© Rémi Bonnet, Alain Finkel, Jérôme Leroux, and Marc Zeitoun / Creative Commons` (no version suffix printed on p. 1; `TARGET.md:15` has `CC BY-ND 2.0`).
- **Visual checks (`page_image`, PDF pp. 1, 3, 20–23):** Confirmed verbatim open problem statements in §1 (p. 3), §7 (p. 20), and §8 (p. 23).
- **No paywalled journal extension or sibling:** *LMCS* **8**(2:11) is the final archival diamond-OA journal version.

## 2. Independent Citation Checks & G2 Residuals Closed

- **`Semantic Scholar` (`HTTP 200` on target, then `429` stopped):**
  - `DOI:10.2168/LMCS-8(2:11)2012/citations`: `11` citers returned (all matched G2's `OpenAlex` `13` set; incl. `hal-02081019`, `tel-01314414`, `1410.1042`, `1503.01068`, `CONCUR 2017.40`, `2204.11799`, `1401.6840`, `FI-2021-2081`, `FI-2014-983`).
  - `DOI:10.4230/LIPIcs.FSTTCS.2010.192/citations`: returned **`HTTP 429`** (stopped immediately, zero retries).
- **`OpenCitations v2` (`HTTP 200`):**
  - `10.2168/LMCS-8(2:11)2012`: `2` citers (`2603088.2603161`, `978-3-662-47666-6_35`).
  - `10.4230/LIPIcs.FSTTCS.2010.192`: `1` citer (`LMCS-8(2:11)2012`).
  - **`10.1007/978-3-642-22993-0_16` (*MFCS 2011*, Bonnet reachability, `Zbl 1343.68160`):** **`13/13` citers** returned; verified the key 2021/2025 ones via `Crossref` (`200`) / `arXiv` abs (`200`):
    - `10.1145/3717823.3718149` (*STOC 2025*): *Reachability in One-Dimensional Pushdown Vector Addition Systems Is Decidable*.
    - `10.1109/lics65433.2025.00050` (*LICS 2025*): *Reachability and Related Problems in Vector Addition Systems with Nested Zero Tests* (`arXiv:2502.07660`, already scanned clean in G2).
    - `arXiv:2104.12695`: *The Reachability Problem for Petri Nets is Not Primitive Recursive* (Czerwiński–Orlikowski, *FOCS 2021* / *JACM*).
    - `arXiv:2110.03654`: *The complexity of bidirected reachability in valence systems*.
- **`zbMATH Open API` (`curl`):** `bonnet+2011+reachability+zero-test` (`200`, `Zbl 1343.68160`), `repeated+control-state+reachability+zero-test` (`404`, `0` hits), `guttenberg+czerwinski+lasota+nested` (`404`, `0` hits), `bonnet+finkel+leroux+zeitoun` (`502`).
- **Rémi Bonnet 2013 PhD thesis hunt (*Theory of Well-Structured Transition Systems and Extended Vector-Addition Systems*, ENS Cachan):** Checked `HAL` (`authFullName_t:"Rémi Bonnet"` returned `3` records: `hal-00722324`, `hal-00948975`, `hal-00925762`; zero `THESE`), `theses.fr` API (`0` hits for `Rémi Bonnet Vector` and `Bonnet Finkel`), in addition to G2's unreachable `lsv.ens-cachan.fr`/`lsv.fr`/`lmf.cnrs.fr`. Disclosed as unreachable residual below.

## 3. All 12 Mandatory Registries + `formal-math-studies` (`148` studies)

- **`tools/novelty_grep.py`:** `10` queries (`1205.4458`, `lmcs-8(2:11)`, `8(2:11)2012`, `lmcs/870`, `bonnet`, `rcsr`, `repeated control-state`, `one zero-test`, `fsttcs.2010.192`, `2502.07660`); `8` unrelated lines.
- **`targets/*/CONTESTED.md` grep:** `0` hits.
- **`tools/isitsolved_watch.py query`:** Live `200`; `0` matches across `bonnet`, `1205.4458`, `zero-test`, `vass`, `rcsr`, `repeated control-state`.
- **`palomar_162.xml`:** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
- **`HAL`:** `4` queries + author search (`200`, only `hal-00722324`, `hal-00948975`, `hal-00925762`).
- **`Zenodo`:** `3` queries (`200`, `0`/`69` noise/`0`).
- **`Figshare` POST:** `3` queries (`200`, `0`/`0`/`10` — all `10` titles checked and unrelated).
- **`DataCite`:** `4` queries (`timeout`/`timeout`/`503`/`503`).
- **`HexagonMath /api/v1/works`:** `6` queries (`200`, `0`/`0`/`10`/`2`/`0`/`10` — top unrelated; `2612.01982v2` already scanned clean in G2).
- **`lefttosolve.com`:** `3` queries (`72`/`21`/`4`, top unrelated).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`53,005` B, `546` locs, `0` hits).
- **`arXiv` API:** `3` queries (`200`, `0` `429`: `0`/`0`/`1` LIGO noise).
- **`GitHub` repos:** `3` queries (`200`, `0`/`0`/`0`).
- **`search_web`:** `4` queries (`Rémi Bonnet thesis 2013`, `Bonnet Finkel Leroux Zeitoun RCSR`, `Guttenberg Czerwiński Lasota 2502.07660`, `repeated control-state reachability one zero-test 2012..2026`); `0` prior resolutions found.

## 4. Full-Text `PDFKit` Scans (`6` Newly Scanned G2 Residual OA PDFs — All Clean)

| File | Bytes | Pages | Chars | UTF-8 B | Keyword Hits | Result |
|---|---:|---:|---:|---:|---:|---|
| `1410.1042.pdf` (*Separability by PTL*, same work as G2's `dmtcs_4131.pdf`) | 304,699 | 28 | 88,899 | 91,219 | 2 | Clean (place-boundedness / def only) |
| `hal_00780462.pdf` | 538,501 | 22 | 88,975 | 94,978 | 0 | Clean |
| `hal_01275972.pdf` | 636,034 | 18 | 58,570 | 59,811 | 0 | Clean |
| `hal_02081019.pdf` (*Recursive Petri Nets*) | 618,463 | 29 | 68,291 | 71,165 | 1 | Clean (bib only) |
| `tel_01314414.pdf` (Reichert 2015 PhD thesis) | 1,950,456 | 130 | 277,600 | 600,726 | 0 | Clean |
| `tel_04054017.pdf` (PhD thesis) | 4,633,594 | 275 | 513,636 | 529,546 | 2 | Clean (bib only) |
| **G3 Total (excl. VoR)** | **8,681,747** | **502** | **1,095,971** | **1,447,445** | — | **All clean** |

Combined with G2 (`watch-1`, `7` OA PDFs / `145` pp. / `550,076` chars / `567,870` UTF-8 B; noting `1410.1042.pdf` = `dmtcs_4131.pdf` are two versions of the same paper): **`13` OA PDF files (`12` distinct works), `647` pp., `1,646,047` chars, `2,015,315` UTF-8 B** — all clean.

## 5. Disclosed Residuals

- `OpenAlex` skipped (daily `HTTP 429`); `S2` `FSTTCS.2010.192` returned `HTTP 429` (stopped immediately).
- `DataCite` `2` timeouts + `2` `503`s; `zbMATH` `1` `502`.
- Rémi Bonnet's 2013 PhD thesis (`bonnet-phd13.pdf`) unreachable (`lsv.ens-cachan.fr`/`lsv.fr`/`lmf.cnrs.fr` in G2; absent from `HAL` and `theses.fr`).
- Closed-access/unscanned citers: `FI 2014` (`10.3233/fi-2014-983`), `FI 2021` (`10.3233/FI-2021-2081`), `diva-173568`, `S2 CorpusId 238863103` (*Ideal-based algorithms for VASSes*), older `MFCS 2011` LNCS/EPTCS citers (`2013–2016`), `DBLP` (Anubis PoW), `ECCC`, MathSciNet, Google Scholar.
