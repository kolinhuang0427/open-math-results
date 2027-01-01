# Gate 2 Novelty Review — `michaliszyn-1210.2481-local-sat-vs-finsat`

- **Reviewer:** `watch-1` (independent of `scout-4` and `check-1`; **`watch-1` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T14:20:08Z` (evidence gathered `2026-12-25T14:17:01Z`–`2026-12-25T14:20:30Z`)
- **Verdict:** **PASS** *(with **important metadata correction flagged for `TARGET.md:18`**: a closed journal version exists — *Fundamenta Informaticae* **163(2):165–188 (2018)**, `doi:10.3233/FI-2018-1736`, see §2 & §5)*
- **Target:** Jakub Michaliszyn, Jan Otop, and Piotr Witkowski, *"Satisfiability vs. Finite Satisfiability in Elementary Modal Logics"*, *GandALF 2012*, *EPTCS* **96**:141–154 (`doi:10.4204/EPTCS.96.11`, `arXiv:1210.2481v1`, `CC-BY-NC-ND 3.0`), **Question 2** (§6, p. 153): *"Is there a universal first-order formula that defines an elementary modal logic with decidable local satisfiability problem and undecidable finite local satisfiability problem?"*
- **Target Claim:** **YES**, via $\Gamma_2$ (§5.1, p. 150) — self-contained `EXPTIME` greatest-fixed-point procedure for local $\mathcal{K}_{\Gamma_2}$-SAT and undecidability of local $\mathcal{K}_{\Gamma_2}$-FINSAT via spy-point $w_0$, $3m \times 3m$ torus encoding, and Gurevich–Koryakov recursive inseparability.

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `total=534` URLs, **`0` hits** (`modal`, `michaliszyn`, `1210`, `eptcs`, `finsat`, `satisfiab`, `kripke`).
- **`tools/novelty_grep.py`:** `4` unrelated lines across `2/701` files (`watch/snapshots/watch-3/` records of Michaliszyn's data-graph/path-query papers `lmcs-17(3:27)2021`, `fsttcs.2017.43`, 2016).

## 2. Citation Graph, Hop-2, Authors & Journal Version (`FI-2018-1736`)
- **OpenAlex seeds (`10.4204/EPTCS.96.11` & `10.48550/arXiv.1210.2481`):** `HTTP 200`, canonical work `W2061280111` (`yr=2012`, `cited_by_count=3`, `oa=diamond`), **`3/3` direct citers returned (ALL 3 `PDFKit`-scanned in §3!):**
  1. `2013` `W2275097665` (`10.4230/LIPIcs.CSL.2013.563`), Michaliszyn–Otop, *Elementary Modal Logics over Transitive Structures* — clean (§3).
  2. `2017` `W2593311922` (`10.4204/EPTCS.243.4`, `arXiv:1703.02194`), Tendera, *Finite Model Reasoning in Expressive Fragments of First-Order Logic* — clean (§3).
  3. `2018` `W2571435091` (`10.1145/3174805`, `arXiv:1611.03267`), Kieroński–Tendera, *Finite Satisfiability of the Two-Variable Guarded Fragment with Transitive Guards and Related Variants* — clean (§3).
- **OpenAlex hop-2:**
  - `W2275097665` (`CSL 2013`): `2/2` (`arXiv:2611.11199` Michaliszyn Nov 2026 & `arXiv:1809.03254` Michaliszyn Sep 2018 — **both `PDFKit`-scanned in §3, clean**).
  - `W2571435091` (`JACM 2018`): `17/17` (`2026` `2610.19943` two-variable + successors, `2026` `LoopPDL`, `2021` Triguarded Fragment, `2021` fluted fragment w/ transitivity, `2019` UNFO w/ transitivity, `2018` UNFO w/ equivalence, `2017` Tendera — all distinct by title).
  - `W2593311922` (`EPTCS 243.4`): `1/1` (title not printed in sweep; disclosed in §5).
- **OpenAlex author sweeps (`publication_year:>2011`):**
  - `Jakub Michaliszyn` (`A5015610041`): `44/44` fetched — 2026 preprints: `2610.09758` / `2610.19943` (two-variable + arbitrarily many successors, OA abs read), `2610.15875` (constraint automata), `2611.11199` (`PDFKit`-scanned, clean), `2612.26503` ($\mathrm{FO}^2$ + transitivity & TC, OA abs read); **`2018` `10.3233/fi-2018-1736`** (*Fund. Inf.* journal version, see below); `2015` `10.1145/2817825` (*ACM TOCL*, universal Horn classification, OA abs read); `2018` `1809.03254` (`PDFKit`-scanned, clean); `2013` `CSL 2013` (`PDFKit`-scanned, clean); `2012` `LICS 2012` (`Decidable Elementary Modal Logics`), `2012` `Horn` frames.
  - `Jan Otop` (`A5089075636`): `45/45` fetched — same 5 elementary-modal titles (`FI 2018`, `TOCL 2015`, `CSL 2013`, `LICS 2012`, `EPTCS 96`).
  - `Piotr Witkowski` (`A5068506948`): `13/13` fetched — `2610.09758`, `2610.19943`, `FI 2018`, `EPTCS 96`, graded modal/counting logics.
- **Journal version discovered (corrects `TARGET.md:18` "None found"):**
  - **Michaliszyn, Otop, Witkowski**, *"Satisfiability versus Finite Satisfiability in Elementary Modal Logics"*, ***Fundamenta Informaticae* 163(2):165–188 (published 2018-11-03), `doi:10.3233/FI-2018-1736`**, `OpenAlex W2963254029` (`closed`, `cited_by_count=1`), `CR` (`cited=0`, `update_to=None`), `OCv2` (`n=0`).
  - Its OpenAlex abstract matches GandALF 2012 (*general/global* satisfiability vs. finite satisfiability), and Michaliszyn's own Nov 2026 paper (`arXiv:2611.11199`, `[16]`) cites `FI-2018-1736` specifically as *"gave a universal frame condition for which global satisfiability is decidable but finite global satisfiability is undecidable, as well as conditions with the reverse behaviour"*, strongly indicating `FI-2018-1736` did not resolve Question 2. Because `FI-2018-1736` is paywalled and `OA cites W2963254029` hit `429`, **both are flagged as major Gate 3 residuals** (and `TARGET.md:18` should be corrected before publication).
- **OpenCitations (`OCv2`) & Crossref (`CR`):** `EPTCS.96.11`: `OCv2 HTTP 200` (`n=2`: `EPTCS.243.4`, `10.1145/3174805`); `CR HTTP 200` (`cited=2`, `update_to=None`). `10.1145/2817825` (*TOCL* 2015): `CR` `cited=1`, `update_to=None`; `OCv2 n=0`.
- **Rate limits (`429`):** `oa_kw1` (`"elementary modal logic" "local satisfiability"`), `OA cites W2963254029`, and `S2` (`DOI:10.4204/EPTCS.96.11`) returned `HTTP 429` — stopped immediately without retrying.

## 3. Full-Text Swift `PDFKit` Scans (Space-Normalized — 5 OA PDFs, 85 pp.)
| PDF | Size / Pages / Norm Chars | Targeted Hits | Verdict |
| --- | --- | --- | --- |
| `LIPIcs.CSL.2013.563` (Michaliszyn–Otop, *CSL 2013*) | `454,915` B / `15` pp. / `40,837` ch | `gandalf`:1 (ref `[19]` background on decidable vs. finitely undecidable); `localsatisfiab`:7, `finitelocal`:2 (all transitive frames in `NEXPTIME`); `γ2`/`gamma2`/`question2`:0 | **Clean.** |
| `arXiv:1703.02194` (Tendera, *EPTCS 243.4*, 2017) | `209,218` B / `15` pp. / `44,175` ch | `eptcs.96`:1 (ref `[32]`), `elementarymodal`:2 (survey p. 53–54 citing `[32]` only); `localsatisfiab`/`finitelocal`/`γ2`/`gamma2`/`question2`:0 | **Clean.** |
| `arXiv:1611.03267` (Kieroński–Tendera, *JACM 2018*) | `473,576` B / `33` pp. / `99,307` ch | `eptcs`:2, `gandalf`:1 (ref only); `ramified`:20 ($\mathrm{GF}^2$ models); `localsatisfiab`/`finitelocal`/`γ2`/`gamma2`/`question2`:0 | **Clean.** |
| `arXiv:2611.11199` (Michaliszyn, *Decidability of Elementary Modal Logics is Undecidable*, Nov 2026) | `578,671` B / `17` pp. / `43,032` ch | `witkowski`:2 (cites `FI-2018-1736` `[16]` for **global** sat vs. finite **global** sat only); `localsatisfiab`:7, `finitelocal`:1 (background); `γ2`/`gamma2`/`question2`/`refram`:0 | **Clean.** |
| `arXiv:1809.03254` (Michaliszyn, *Elementary Multimodal Logics*, Sep 2018) | `330,796` B / `5` pp. / `10,296` ch | `localsatisfiab`:2, `finitelocal`:1 (bimodal universal Horn undecidability); `gandalf`/`witkowski`/`γ2`/`gamma2`/`question2`:0 | **Clean.** |

## 4. Mandatory Registries, GitHub (`atlas-lean` Checked!), arXiv API & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1210.2481`, `Michaliszyn`, `EPTCS.96.11`, `local finite satisfiability` | `rc=0` | `0` / `0` / `0` / top `open`/`outclaim`/`report` unrelated. |
| `lefttosolve.com` | `elementary modal logic` | `200` | `total=2390` fuzzy hits (top 30 checked: unrelated). |
| `hexagonmath.org` | `elementary modal logic` (`limit=10`) | `200` | `0`. |
| `zenodo` | `"1210.2481" OR "EPTCS.96.11" OR "elementary modal logics" OR "local finite satisfiability"` | `200` | `0`. |
| `figshare` | `1210.2481`, `elementary modal logics`, `local finite satisfiability` | `200` | All unrelated. |
| `datacite` | `"1210.2481"`, `"EPTCS.96.11"`, `"elementary modal logics"` | timeout | All 3 timed out. |
| `hal` | `"1210.2481" OR "EPTCS.96.11" OR "elementary modal logics"` | `200` | `1` (`hal-00256229`, *On the Complexity of Elementary Modal Logics*, pre-2012/unrelated). |
| `arXiv API` | `id_list=1210.2481`; `all:"elementary modal logic" AND all:"local satisfiability"` | `200` | `1210.2481` still `v1`; keyword query `0`. |
| `GitHub` repos & issues | `"1210.2481" OR "EPTCS.96.11" OR "Michaliszyn"`; `"elementary modal"` + `atlas-lean` targeted searches (`"Γ₂"`, `"Gamma2"`, `"local" "satisfiability"`, `"1210.2481"`) | `200` | `5` personal/unrelated repos; **`facebookresearch/atlas-lean` PRs/issues inspected directly** (`#27538`, `#29016`, `#46803`, `#48313`, `#49103`, `#53977`, `#54736`, `#56398`, `#56457`, `#60335`, `#60770`): **all formalize *global* satisfiability of $\Gamma / \Gamma_2$ from GandALF 2012** (or universal-Horn local sat in `#53977`), **NOT Question 2 (*local* satisfiability of $\Gamma_2$)**. |
| `search_web` | 6 queries (target/title, `CSL 2013`, `Tendera`/`Kieroński`, `local satisfiability` vs `local finite satisfiability` 2012–2026, `10.3233/fi-2018-1736`, `atlas-lean`/`Question 2`, Tendera `EPTCS 243` arXiv) | OK | Confirmed `FI-2018-1736` journal version (same abstract), `arXiv:1703.02194`, and zero resolution of Question 2. |

## 5. Disclosed Residuals (for Gate 3)
1. **Major — Journal version `doi:10.3233/FI-2018-1736` (*Fund. Inf.* 163(2):165–188, 2018):** Paywalled (`oa=closed`), so full PDF not read (and `TARGET.md:18` currently misstates "None found" — please update `TARGET.md:18`!); `OA cites W2963254029` (`cited=1`, likely `arXiv:2611.11199`) hit `HTTP 429` before listing. Gate 3 should retry `OA cites W2963254029` and verify whether any author copy of `FI-2018-1736` is openly posted.
2. **Rate limits:** `oa_kw1..4` and `S2` returned `HTTP 429` — Gate 3 should run `OA` keyword searches (`"elementary modal logic" "local satisfiability"`, `"universal first-order" "finite local satisfiability"`, `"decidable local satisfiability"`) and `S2` (both `EPTCS.96.11` and `FI-2018-1736`).
3. **Timeouts / minor unchecked:** `DataCite` timed out on all 3 queries; `W2593311922`'s `1` hop-2 citer title was not printed; `hal-00256229` metadata only checked; `DBLP`/`ECCC` PoW not bypassed.
4. **Independence:** `watch-1` is excluded from Gate 3 on this target. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
