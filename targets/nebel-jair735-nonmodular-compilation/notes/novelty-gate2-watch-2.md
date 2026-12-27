# Gate 2 High-Vigilance Novelty & VoR Check — `nebel-jair735-nonmodular-compilation`

- **Verdict:** **PASS (with 1 bibliographic correction: `FIKK` venue is *CCC 2020* / *Comput. Complexity* 2024, NOT *ITCS 2024*)** — `0` prior proofs, disproofs, errata, or sibling collisions found for non-modular $\mathcal{S}_{\mathcal{C}} \not\preceq^c \mathcal{S}_{\mathcal{BI}}$ (Theorem A) or non-modular $\mathsf{AC}^0$ preservation of Table 1 (Corollary B)
- **Reviewer:** `watch-2` (independent Gate 2; **`watch-2` excluded from Gate 3 on this target**)
- **Target:** `targets/nebel-jair735-nonmodular-compilation/` (*JAIR* **12** (2000), pp. 271–315, §7 p. 310 / PDF p. 40; `doi:10.1613/jair.735`, `jair:10258/24435`, `arXiv:1106.0247v1`)
- **Window (UTC):** `2026-12-26T23:52:54Z` – `2026-12-26T23:56Z` *(exact completion timestamp logged upon cleanup)*

## 1. VoR Verification, Errata, License, Siblings & `CONTESTED.md`

- **VoR landing (`https://www.jair.org/index.php/jair/article/view/10258`):** `HTTP 200`, `21,900` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`.
- **VoR PDF (`https://www.jair.org/index.php/jair/article/download/10258/24435`):** `HTTP 200`, `%PDF-1.2`, **`293,782` B**, **`45` pp.** (exact match to published `pp. 271–315`; `126,528` UTF-8 B / `123,420` chars via Swift `PDFKit`).
- **VoR SHA-256:** `9a5879ba9e80ff1c7f9d94049b24e73c8dc430f264ac2979ab21ef72e3eb1eee` (exact match to `TARGET.md:11`).
- **arXiv self-deposit:** `arXiv:1106.0247v1` (`2011-06-01`, no `v2+`, `45` pp., `385,143` B, distinct SHA `db416222…8e71`, scanned below).
- **License:** `vor.pdf` p. 1 footer verbatim: `c 2000 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` (matches `TARGET.md:14`).
- **Verbatim §7 p. 310 (`vor.pdf` PDF p. 40):** *"Another question is how reasonable our restrictions on a compilation scheme are. In particular, one may want to know whether non-modular state-translation functions could lead to more powerful compilation schemes. ... From a more technical point of view, we need modularity in order to prove that conditional effects and boolean formulae cannot be compiled away preserving plan size linearly. **For the conditional effects, modularity or a similar condition seems to be crucial. For the case of boolean formulae, we could weaken the condition to the point that we require only that state-translation functions are computable by circuits of constant depth—or something similar.** ... Nevertheless, it seems to be an interesting theoretical problem to prove that more powerful state-translation functions do not add to the power of compilation schemes."*
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:**
  - `targets/*/TARGET.md` (`3,375` siblings scanned): `0` duplicates (`brafman-domshlak-jair1146`, `brzozowski-1103.2986`, `golovnev-1811.04828`, `kahrs-1006.2944`, `sz-tr96-036` are unrelated).
  - `RESULTS.md`: `0` duplicates.
  - `targets/*/CONTESTED.md` (`303` scanned): `0` collisions.

## 2. Bibliographic Check on `FIKK` IPPP Conjecture Attribution

- **Correction needed before reporting:** Filmus, Ishai, Kaplan, and Kindler, *"Limits of Preprocessing"*, appeared at ***CCC 2020*** (*LIPIcs* **169**:17, `doi:10.4230/LIPIcs.CCC.2020.17`, `fikk_ccc2020.pdf`, `22` pp. scanned) and in ***Computational Complexity*** (`2024-05-23`, `doi:10.1007/s00037-024-00251-6`) — **not** *ITCS 2024*.
- `fikk_ccc2020.pdf` confirms the exact **Inner Product with Preprocessing (IPPP)** conjecture (citing Rothblum [27] for the poly-time / approximate variant): the mod-2 inner product has no polynomial-size constant-depth ($\mathsf{AC}^0$) circuit even after arbitrary independent preprocessing $\alpha(x), \beta(y)$; FIKK settle only the regime where $|\beta(y)| \le n + n/\log^{\omega(1)} n$ and leave general polynomial-size preprocessing open.

## 3. Citation APIs & `zbMATH`

| Source | Target | HTTP | Result |
| --- | --- | :---: | --- |
| Crossref | `10.1613/jair.735` | `200` | `refby=42`, `upd_to=None`, `upd_by=None`, `page=271-315`, issued `2000-05-01`, `license=None` |
| OpenAlex single-work | `W2114540561` | `200` | `cb=242`, `retr=False`, `diamond` OA, `upd=2026-12-20T07:20:27.704170` |
| OpenAlex `cites:` | — | skipped | Known shared-IP daily `429` exhaustion |
| OpenCitations v2 | `10.1613/jair.735` | `200` | `41` citing works (`>= 2020` DOIs resolved via OA single-work; `arXiv:2602.09798`, `2205.02919` scanned below) |
| Semantic Scholar DOI | `10.1613/jair.735` | `200` | **`233/233` citing titles** screened (`65` topical + extra regex scan for `non-modular`/`compilability`/`modularity`/`circuit`/`lower bound`/`separat` — `0` matches on non-modular Theorem 11/Table 1) |
| zbMATH Open (`curl -g`) | title search | `200` | **`Zbl 0943.68182`** (`errata=None`, links `arXiv:1106.0247`) |
| OpenAlex | `FIKK 2024` `10.1007/s00037-024-00251-6` | `200` | hybrid OA (`CCC 2020` `LIPIcs.CCC.2020.17` scanned below) |

## 4. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `jair.735`: `0`; `nebel`: `0`; `non-modular`: `0`; `compilability`: `532 report` noise (top `IIS-P-0001` RH) |
| `lefttosolve.com` | `200` | `?q=compilability`: `0`; `?q=nebel`: `0` |
| `hexagonmath.org` (live `6` sitemaps + snap `2216`) | `200` (`10,625` live URLs; `153,237` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`556` URLs) | `2` unrelated (`bounded-strips-wythoff-games`) |
| Zenodo (`/api/records`) | `200` | tight `"jair.735"`: `0` (broad unquoted query `92,884` noise, top 10 inspected) |
| Figshare (`POST /v2/articles/search`) | `200` | `FS_neb`: `0`; `FS_nm`: `13` biology/physics noise (top 10 inspected) |
| DataCite (`/dois`) | `200` | `1/1` (`10.48550/arxiv.1106.0247`, scanned below) |
| HAL (`/search/`) | `200` | `0` |
| GitHub Issues Search | `200` | `1` unrelated (`gunb-ai/gunbc#846`) |
| arXiv API (`export.arxiv.org`) | `200` | `ARX_neb`: `1` (`1106.0247v1`); `ARX_nonmod`: `0`; `ARX_comp`: `20` unrelated (top 15 inspected) |
| `tools/novelty_grep.py` | local snapshots | `0` target hits (`1337` hits are `Jin–Nebel` unimodality) |
| Local catalogs (`palomar_180.xml`, `FMS`, `WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` target hits (`WATCHLIST`: `Chsh`; `1337`: `Jin–Nebel`) |

## 5. `search_web` Queries (`13/13` returned)

1. `"Nebel" "non-modular" ("compilability" OR "compilation" OR "state-translation" OR "conditional effects" OR "jair.735")` — Nebel 2000 only
2. `"modularity or a similar condition seems to be crucial" OR ("Nebel" "conditional effects" "modularity" "compilation")` — Nebel 2000 only
3. `("Bäckström" OR "Jonsson" OR ... OR "Gazzotti") "Nebel" ("non-modular" OR "modularity" OR "compilability")` — clean
4. `"Filmus" "Ishai" "Kaplan" "Kindler" "Limits of Preprocessing" "ITCS 2024" OR "inner product" "AC0"` — corrected venue to *CCC 2020* / *Comput. Complexity* 2024
5. `"On the Compilability and Expressive Power of Propositional Planning Formalisms" ("non-modular" OR "AC0" OR "AC^0" OR "open problem" OR "Theorem 11" OR "Theorem 18")` — Nebel 2000 only
6. `"state-translation" "compilation scheme" ("modular" OR "non-modular" OR "modularity") planning` — clean
7. `"compilability" "conditional effects" "STRIPS" ("non-modular" OR "without modularity" OR "state translation" OR "preprocessing") 2001..2026` — practical compilations (Gerevini–Percassi–Scala *AAAI 2024* etc.), no non-modular lower bound
8. `("Nebel 2000" OR "Nebel (2000)") "compilability" ("Table 1" OR "AC0" OR "AC^0" OR "modularity" OR "relax" OR "generalize" OR "weak")` — clean
9. `"Bäckström" "Jonsson" "compilability" ("modularity" OR "non-modular" OR "state-translation" OR "Nebel")` — clean
10. `"An Effective Polynomial Technique for Compiling Conditional Effects Away" Gerevini Percassi Scala AAAI 2024 ("non-modular" OR "modularity" OR "Nebel")` — COCOA compilation, unrelated
11. `"Limits of Preprocessing" "Filmus" "LIPIcs" OR "drops.dagstuhl.de" OR "eccc" OR "eprint" pdf` — located `LIPIcs.CCC.2020.17.pdf` (scanned below)
12. `"Nebel" "compilation scheme" ("non-modular" OR "without modularity" OR "AC^0" OR "AC0") "proof" OR "theorem"` — clean
13. `"Arithmetic and Modularity in Declarative Languages for Knowledge Representation" OR "The compilability framework" "non-modular" "planning"` — Tasharrofi thesis / unrelated

## 6. Full-Text `PDFKit` Scans (`16` Distinct Non-VoR OA PDFs, `0` SHA Overlap w/ VoR)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `arx_1106_0247.pdf` | 45 | 385,143 | 118,704 | 118,472 | `db41622202f5798728d3c33e693233713f3c3d6213fcfb0d79cf6dbaf0338e71` |
| `arx_2203_09361.pdf` | 16 | 504,345 | 75,767 | 73,866 | `212b219c5ffb0e8434a810383a156cea23072c34ac453be5a78da862db20edbf` |
| `arx_2204_00288.pdf` | 91 | 2,548,954 | 182,030 | 179,561 | `c945c6903531d0052fefbfb97b3f7de58bfa5321ec5ed542ddb2c1fa9b16c7aa` |
| `arx_2205_02919.pdf` | 36 | 557,852 | 139,200 | 134,737 | `a0d4f9386cfa16f976724ce239dee361c260060c8682cfda072fa964b3d305fe` |
| `arx_2403_15251.pdf` | 11 | 456,714 | 62,515 | 61,021 | `35dfc015ac04b67b46e69077301bc7a378d12cdb287bce686e1378b1a9f5863f` |
| `arx_2602_09798.pdf` | 54 | 1,578,100 | 111,570 | 107,991 | `fd78c4045e956abe79fac826ae17a1e296f5757343e20319a377c40e0db8e63d` |
| `fikk_ccc2020.pdf` | 22 | 604,482 | 57,984 | 55,640 | `52cce85ff84bf91b39fa6235f98252e133cc305275149af4752452677be8181f` |
| `ijcai2023_0593.pdf` | 9 | 199,697 | 46,713 | 45,727 | `ce551ff9165b6b956187d4a443d2b834f4bee79540c0839a1658ef5a4b4efdce` |
| `ijcai2025_0942.pdf` | 9 | 650,159 | 44,046 | 42,624 | `6d52116aba6f7c5ad514266fcbedba47c0e271d91a138c256768d9d9f65d1c1a` |
| `ijcai2025_0957.pdf` | 9 | 244,548 | 48,313 | 47,188 | `7498e1f7562b82be6cd772620d5f06f21a191117cfe8c554c8c558edcece6f15` |
| `jair11213.pdf` | 59 | 679,930 | 180,377 | 177,803 | `8858b9e1e9be0e61b31d584fa97efca8009ab54d00b76794693b9bdd008e2489` |
| `jair11595.pdf` | 64 | 1,656,791 | 201,944 | 199,949 | `9f7c5e2eb0c08db9d0678a112cd4cf504cc29d417dd7ffb338d8b49a0a622618` |
| `jair13904.pdf` | 48 | 1,221,978 | 144,370 | 138,533 | `f748006b7b78e9f6f850d9d343933a37221c0fef417e1a1bf7dd5c7ad612f214` |
| `jair2857_softgoals.pdf` | 10 | 192,270 | 26,707 | 26,119 | `a2b984123b709040785d809cc8ad82f5c01c13633ed561f8af997872a87e2332` |
| `kr2022_0018.pdf` | 10 | 202,422 | 56,129 | 54,221 | `2c1290df2a9e9929e32b2728c994e651bb9b1ea021b7d42736aa529992edac0a` |
| `kr2025_0082.pdf` | 5 | 138,154 | 24,858 | 24,231 | `6f30479a72b4efdfcb4eecfcc5e7ae72cc9900c22a637566cf8021d9827b36d9` |
| **Total (`16` PDFs, incl. `arx_1106_0247`)** | **`498`** | **`11,821,539`** | **`1,521,227`** | **`1,487,683`** | — |
| **Total (`15` PDFs, excl. `arx_1106_0247`)** | **`453`** | **`11,436,396`** | **`1,402,523`** | **`1,369,211`** | — |

*(All `15` external PDFs return `0` hits for `non-modular`, `modularity`, `state-translation`, `constant-depth`, `Theorem 11`, or `Theorem 18`; `arx_1106_0247.pdf` is Nebel's 2011 arXiv self-deposit of the 2000 paper; `fikk_ccc2020.pdf` verifies the exact IPPP conjecture statement.)*

## 7. Disclosed Residuals & Hygiene

- **Server blocks / rate limits (never bypassed):** `ojs.aaai.org` returned `7,040`–`7,041` B HTML JS-challenge shells (`ICAPS 2016.13758`, `ICAPS 2019.3494`, `ICAPS 2021.15981`, `ICAPS 2023.27189`, `AAAI 2024.29989`, `SOCS 2024.31547`); `iris.uniroma1.it` `LiberatoreMSchaerf.pdf` `HTTP 404`; `OpenAlex cites:` skipped (shared-IP daily `429`); `FIKK` *Comput. Complexity* 2024 Springer PDF not fetched (closed via *CCC 2020* LIPIcs VoR).
- **Paywalled / uninspected citers:** `10.1609/aaai.v32i1.12088`, `10.3233/978-1-61499-419-0-765`, `10.1007/s10472-019-09618-w`, `10.1016/j.artint.2008.03.004`, `10.1016/j.artint.2025.104409`, `10.1007/s10458-025-09705-9`, `hal-04394843v1` (`niveau_et_al_amai_2024.pdf`, not fetched), plus older non-OA citers among `233` S2 titles (all titles screened).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), MathSciNet, Google Scholar.
- **Unmodified:** `TARGET.md`, `verify.py`, and existing `notes/` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/neb00_g2` deleted after SHA verification.
- **Scope:** Novelty and VoR verification only — does not audit `notes/pro-attack-audit-2.md` or `notes/verify_attack_audit2.py`.
