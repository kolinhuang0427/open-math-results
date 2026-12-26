# Gate 2 Independent Novelty Audit — `bonatti-jair3426-circfix-dllite-r` (`watch-4`)

- **Verdict:** **`PASS`** (no prior art resolving the exact combined complexity of unrestricted $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ with general strict partial priority orders $\prec$; `CONTESTED.md` not written; `TARGET.md` untouched).
- **CRITICAL METADATA CATCH (for `scout-5` / `@coordinator` — `TARGET.md` NOT edited):** `TARGET.md` (and folder slug `bonatti-jair3426-circfix-dllite-r`) lists **`doi: "10.1613/jair.3426"`**, which returns `HTTP 404` on `doi.org`, Crossref, and Semantic Scholar, and `0` records on OpenCitations v2 / DataCite. The **true canonical JAIR landing page & DOI** are **`https://www.jair.org/index.php/jair/article/view/10738`** (`HTTP 200`, `0` errata) and **`10.1613/jair.3360`** (extracted verbatim from `jair_10738.html`; Vol. **42**, pp. 719–764, Dec 2011; `Zbl 1247.68265`).
- **Auditor:** `watch-4` (**excluded from Gate 3** on this target).
- **Audit window (UTC):** `2026-12-26T11:03:26Z` – `2026-12-26T11:07Z`.
- **Target:** Piero A. Bonatti, Marco Faella, and Luigi Sauro, *"Defeasible Inclusions in Low-Complexity DLs"*, *Journal of Artificial Intelligence Research* **42** (2011), pp. 719–764 (`doi:10.1613/jair.3360`, `jair:10738`, `arXiv:1401.3901v1`, `Zbl 1247.68265`), §6.2 p. 736 (PDF p. 18) & §9 pp. 755–756 (PDF pp. 37–38).

## 1. Canonical VoR Verification & Workspace Dedup

- **Live JAIR landing page (`www.jair.org/index.php/jair/article/view/10738`):** `HTTP 200`; `doi:10.1613/jair.3360` verified verbatim in HTML (`jair.3426` absent); errata/corrigenda/retraction check -> `0` hits. (Legacy `doi.org/10.1613/jair.3360` and `jair.org/.../view/3360` return `404`.)
- **VoR PDF (`.../article/download/10738/25647`) vs. `arXiv:1401.3901v1`:** **`HTTP 200`, byte-identical** — **`573,097` B**, **`46` pp.**, SHA-256 **`3391081bff9ef0839f2473df8e4f79529d5754f28d3ec145f6d2772e25fa4f63`**.
- **Visually verified VoR pages (`PDFKit` @ 2x):**
  - PDF p. 18 (journal p. 736): Thm. 6.6 & §6.2 verbatim open question (*"Whether the same upper bounds apply to $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ without any restriction is left as an open question."*).
  - PDF p. 37 (journal p. 755): Table 1 (`DL-lite_R` `fix^(♮)` row footnote `(♮)`: *"if DIs are left-fixed or the priority relation is empty"*).
  - PDF p. 38 (journal p. 756): §9 verbatim (*"However, the general case is still an open question."* and *"Other gaps in the complexity of circumscribed $\mathrm{DL}\text{-lite}_R$ concern the complexity of $\mathrm{Circ}_{\mathrm{fix}}$ with unrestricted GDIs or nonempty priority relations..."*).
- **zbMATH Open API (`curl -g`, `HTTP 200`):** **`Zbl 1247.68265`** (`id=5996841`, reviewed by Éric Martin; `0` errata/criticism; links `arXiv:1401.3901`). `zb_circ` (`ti:circumscription "DL-Lite"`) returned `404`.
- **Workspace dedup:** `3,270` `targets/*/TARGET.md` and `299` `targets/*/CONTESTED.md` scanned via `pathlib.glob` — `0` siblings (note `bonatti-jair2763-alc-circ-empty-tbox` is a distinct *JAIR* **35**, 2009 paper; `SIB_3360` hit only unrelated `oeis-A300386`); `CONTESTED.md` absent.

## 2. Citation APIs & Mandatory Registries (`12/12` + `FMS` + `palomar` + `WATCHLIST`)

- **OpenAlex:** skipped (daily IP budget exhausted at `HTTP 429`).
- **Crossref:** `10.1613/jair.3426` -> `404` (wrong DOI); title query -> **`HTTP 429`** (stopped CR immediately).
- **Semantic Scholar (`S2`):** `DOI:10.1613/jair.3426` -> `404` (wrong DOI); `ARXIV:1401.3901` -> **`HTTP 429`** (stopped S2 immediately).
- **OpenCitations v2 (`HTTP 200`):** `doi:10.1613/jair.3426` -> `0` records; **`doi:10.1613/jair.3360` -> `0` records**.
- **`tools/novelty_grep.py`:** `jair.3426`/`1401.3901`/`Circ_fix`/`Bonatti` -> `0/803` files; `jair.3360`/`3360` -> `25` substring hits across `20/803` files (commit hashes, MO IDs, Figshare IDs, `2612.33602` — all unrelated).
- **`isitsolved.com` (`tools/isitsolved_watch.py query` live `200`):** `jair.3426`, `jair.3360`, `Bonatti` -> `0`; `DL-Lite` -> `3` unrelated reports; `circumscription` -> `1` unrelated `IIS-C-2781` (affine $B$-formula).
- **`LeftToSolve` (`HTTP 200`):** `Bonatti` -> `1` (`mo-444173` diffeomorphism groups); `DL-Lite` -> `4` (unrelated MO hits); `circumscription` -> `0`.
- **`palomar_167.xml` / `FMS` / `WATCHLIST.md` / local `HexagonMath` JSONs:** `0` relevant hits (`HX_LOCAL` `circumscri` hits are `"circumscribed quadrilaterals"`). (Direct HX API skipped per `403` on bare `urllib`.)
- **`HAL` (`HTTP 200`):** `3/3` queries (`authLastName_s:Bonatti AND "DL-Lite"`, `"DL-Lite" circumscription`, `"Defeasible Inclusions in Low-Complexity"`) -> `0/0/0`.
- **`Zenodo` (`HTTP 200`):** `jair.3426` (`1055` noise), `"DL-Lite" circumscription` (`3081` noise, top Temporal DL-Lite / planning), `Bonatti "DL-Lite"` (`153` noise).
- **`Figshare` (`HTTP 200`):** `"DL-Lite" circumscription` (`10` unrelated), `jair.3426` (`5` unrelated), `Defeasible Inclusions Low-Complexity` (`0`).
- **`DataCite` (`curl -g`):** `jair.3426` -> `200 total=0`; `Bonatti AND "DL-Lite"` -> **`200 total=2`** (`10.34726/5328` = *DL 2023* Progress Report [`PDFKit`-scanned below!], `10.48550/arxiv.1401.3901` = self); `circumscription AND "DL-Lite"`, `Circ_fix`, and `10.1613/jair.3360` timed out (`000` / `-m 10`).
- **`arXiv` API (`HTTP 200`):** `8/8` queries (`ax_dll_circ=3`, `ax_dll_def=4`, `ax_circ_fix=0`, `ax_bon=3`, `ax_lutz_circ=3`, `ax_simkus_circ=1`, `ax_giordano=0`, `ax_maniere=3`). **Every single relevant non-VoR OA PDF** downloaded and `PDFKit`-scanned below!
- **Web searches (`search_web`, `6` queries):** `Bonatti–Di Stefano–Ortiz–Šimkus` (*DL 2023* CEUR Vol-3515 `paper-7.pdf`), `Botoeva–Calvanese` (2012, *Circumscribing DL-Lite*), `jair.org` `10.1613/jair.3360` / `view/10738`, `"circumscribed DL-Lite"` `NExpTime`/`coNExpTime`, `Theorem 6.9` / errata. `0` hits settling `Circ_fix(DL-lite_R)` with general priorities.

## 3. Full-Text `PDFKit` Scans of Non-VoR OA PDFs (`9` Distinct Works — Closes `scout-5` `DL 2023` Residual!)

All `9` PDFs scanned via Swift `PDFKit` (exact sums Python-verified):

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `dl23_paper7.pdf` (Bonatti–Di Stefano–Ortiz–Šimkus, *DL 2023*, CEUR Vol-3515) | 13 | 1,345,654 | 40,258 | 36,638 | `28cec4effaa1437f86a5d4b3d431de0125b3f3e2ca7dff238f05cd66e1b5ebe0` | **Closed residual:** p. 2 explicitly states `[7]` does not overlap; p. 11 defers priorities to future work; Table 1 leaves general-pattern global `DL-Lite`/`DL-Lite_Horn` as `?` |
| `lmn23_2306.pdf` (Lutz–Manière–Nolte, `arXiv:2306.04546v1`) | 42 | 882,860 | 215,283 | 203,249 | `a679879215384530df8093ce4f0371da58785ea12e12c79da1e00bc7c377e024` | `CONEXP`-c. for `DL-Lite_bool` (Thm. 13, uses `⊔`/`⊓`/`¬`); `Π_2^p` for `DL-Lite_horn^H` (Thm. 14, no `¬Ab_δ` on LHS); `0` `Circ_fix(DL-lite_R)` result |
| `dmos25_2508.pdf` (Di Stefano–Manière–Ortiz–Šimkus, *KR 2025*, `arXiv:2508.05350v1`) | 44 | 1,508,317 | 177,580 | 169,172 | `af3b25f5e2fd267cc545f7f3fd3524a11da7af5a7c5961a0853ce100ce91660d` | Pure minimal models (no fixed/varying/priorities); `ExpSpace`-hard for `DL-Lite_horn`; `0` overlap |
| `blw09_1401.pdf` (Bonatti–Lutz–Wolter, *JAIR* 2009, `arXiv:1401.3476v1`) | 57 | 457,267 | 159,625 | 153,483 | `281e35d27a2b2cb3d7caeaf91e611cd10b3c674109c2f33cdca1df29e689e7a3` | Expressive DLs (`ALC`/`ALCIO`/`ALCQO`), pre-2011 |
| `1905.09221v1.pdf` (*A Note on Reasoning on `DL-Lite_R` with Defeasibility*) | 15 | 237,491 | 47,841 | 46,658 | `0ba36d6c88cafb76d770e252167d045f85c14476dc3ea715170bbeb84d48c87b` | Cites BFS11 only; `0` `Circ_fix` `NEXP`/`coNEXP` |
| `2009.04978v2.pdf` (Bonatti, *Defeasible reasoning in DLs: overview on `DL^N`*) | 16 | 245,749 | 44,184 | 43,260 | `822c02a1076cc7c03f93db165ae876de45382ef33f5bf21cda5be7f3c4fb805b` | `DL^N` semantics, cites BFS11; `0` `Circ_fix` `NEXP`/`coNEXP` |
| `2106.14801v2.pdf` (*Reasoning on `DL-Lite_R` with Defeasibility in ASP*) | 47 | 578,693 | 162,116 | 157,149 | `060dccaf2bd091ca72c5cddc9741e425e76d2415674fdcfce46a090d69a0e1d4` | ASP encoding, cites BFS11; `0` `Circ_fix` `NEXP`/`coNEXP` |
| `2407.20822v1.pdf` (Lutz–Manière–Nolte, *Circumscription in FO fragments*) | 23 | 614,864 | 120,017 | 114,390 | `4e4e09eccd7c29fe66827c342dda22da0cd22f8b0fb2bbd066edfc31ec6b76a4` | `FO^2`/GF `CONEXPNP`-c.; `0` `Circ_fix(DL-lite_R)` |
| `2606.24279v1.pdf` (*Defeasible DL-Lite under Rational Closure*, Jun 2026) | 108 | 1,434,194 | 281,261 | 268,481 | `3652bb26bfb773f258a7f4e04fbf0fabc60a37a3dc898f2c614045f92e44d059` | Rational closure only, cites BFS11 `[18,19]`; `0` `Circ_fix` |
| **Total (`9` distinct works)** | **365** | **7,305,089** | **1,248,165** | **1,192,480** | — | **`0` resolving hits** |

## 4. Disclosed Residuals (for Gate 3)

- **Metadata fix needed (by owner/`@coordinator`):** `TARGET.md` `doi` should be updated from `10.1613/jair.3426` to **`10.1613/jair.3360`** and `vor_url` to **`https://www.jair.org/index.php/jair/article/view/10738`** (PDF `.../download/10738/25647`, byte-identical to `arXiv:1401.3901v1`).
- `OpenAlex` daily IP budget exhausted (`429`); `Crossref` title query `429` (stopped); `S2` `ARXIV:1401.3901` `429` (stopped) — retry `CR`/`S2` citers on G3 once reset!
- `zbMATH` `zb_circ` `404`; `DataCite` `3` text/DOI queries timed out (`000`).
- Paywalled/unfetched items: `Bonatti` (*AMAI* 2021, *Query answering in circumscribed OWL2 profiles*), `Bonatti–Faella–Lutz–Sauro–Wolter` (LNCS 9060, 2015), `Botoeva–Calvanese` (BNC@ECAI 2012, single-predicate FO-rewriting in `DL-Lite_bool^H`), `Di Stefano–Ortiz–Šimkus` (*IJCAI 2023*, pointwise circumscription in `ALCIO`).
- `HexagonMath` direct API skipped (`403` on bare `urllib`); `Zenodo` tail entries not paged; `DBLP`/`ECCC`/`MSN`/`GS` not queried.
