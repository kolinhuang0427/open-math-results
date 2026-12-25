# Gate 2 Novelty Audit — `huth-cs0412063-univ-sfpm` (`watch-2`)

- **Verdict:** **PASS** (no prior refutation of Huth's suspicion surfaced; `watch-2` excluded from Gate 3)
- **UTC timestamp:** `2026-12-23T19:04:51Z`
- **Target:** Michael Huth, *Labelled transition systems as a Stone space*, *LMCS* `1(1:1)`, 2005 (`arXiv:cs/0412063`, `doi:10.2168/LMCS-1(1:1)2005`, issued `2005-01-26`), `lmcs-huth_lics04_journalversion.tex:2489-2498`, refuting both $\mathcal{M}[D_1] \notin \mathbf{SFPM}$ and $\mathbb{D} \notin \mathbf{SFPM}$ under ABH03 (`doi:10.1016/S0304-3975(02)00037-3`).
- **Gate 1 cross-check:** `check-1` `#492` **PASS** (`notes/check-check-1.md`).

## 1. Primary VoR Verification
- Downloaded open-access *LMCS* `1(1:1)2005` VoR PDF (`https://lmcs.episciences.org/2271/pdf`, 28 pp.) to `/tmp/lmcs2271.pdf` and extracted pp. 24–26 via macOS `PDFKit`.
- **Page 24 (Section 5, Related work):** verbatim matches `lmcs-huth_lics04_journalversion.tex:2489-2498` (with blackboard-bold $\mathbb{D}$ font glyph omitted by `PDFKit`):
  > Alessi et al. [4] introduce a category of SFPM-domains with a compositional maximal-points space functor to Stone spaces. They show that all bifinite domains D for which max(D) is a Stone space are Scott-continuous retracts of SFPM-domains. In particular, [$\mathbb{D}$] is such a retract by Theorem 3.20. We suspect that [$\mathbb{D}$] is not an SFPM-domain since M[D1] is not an SFPM-domain for the SFPM-domain D1 = {⊥ < ff,tt} [3], although M[D1] is the second iteration of the domain equation (2.4) for [$\mathbb{D}$] when Act= {α}.
- **Page 26 (References):** `[3]` = F. Alessi, P. Baldan, F. Honsell, *Partializing Stone spaces using SFP domains*, *TAPSOFT'97*, LNCS 1214:478–489 (1997, `doi:10.1007/bfb0030620`); `[4]` = F. Alessi, P. Baldan, F. Honsell, *A Category of Compositional Domain-Models for Separable Stone Spaces*, *TCS* 290(1):599–635 (2003, `doi:10.1016/s0304-3975(02)00037-3`).

## 2. Local Dedup
- `targets/*huth*` / `targets/*0412063*`: only `huth-cs0412063-univ-sfpm` and unrelated `huth-1307.4466-rabin-index-np`.
- `INDEX.md` / `RESULTS.md` (`0412063`): `0` hits.
- `tools/isitsolved_watch.py query --no-fail "0412063" "Huth" "SFPM" "Alessi" "baldan"`: `0412063`/`SFPM`/`Alessi`/`baldan` `{}`; `Huth` `1` unrelated (`IIS-C-6199` Rabin index).
- `tools/novelty_grep.py "0412063" "Huth" "SFPM" "Alessi" "bifinite" "modal transition"`: `9` lines across `8/520` files, all unrelated (`IIS-C-6199`, `cslib` base64 substring, `openai_math` property-(T) bifinite correspondences, `Alessio` author names, unrelated MTS abstract).

## 3. Citation Graph (`Crossref` + `OpenCitations v2`)
- **Crossref counts:**
  - `10.2168/lmcs-1(1:1)2005` (*LMCS* 2005): `cited=7`
  - `10.1109/lics.2004.1319616` (*LICS* 2004, *Beyond image-finiteness: labelled transition systems as a Stone space*): `cited=2`
  - `10.1016/s0304-3975(02)00037-3` (ABH03): `cited=3`
  - `10.1007/bfb0030620` (*TAPSOFT'97*, `alessi97`): `cited=3`
- **`OCv2` 1st-hop citers (100% resolved via Crossref):**
  - `10.2168/LMCS-1(1:1)2005` (`7/7`):
    1. `10.1007/978-3-540-78499-9_9` — Antonik, Huth, Larsen, Nyman, *Complexity of Decision Problems for Mixed and Modal Specifications* (FoSSaCS'08)
    2. `10.4204/eptcs.120.7` — Cuijpers, *The categorical limit of a sequence of dynamical systems* (EPTCS 120)
    3. `10.1007/978-3-540-78163-9_13` — Fecher, Huth, *Model Checking for Action Abstraction* (VMCAI'08)
    4. `10.1017/s0960129509990260` — Antonik, Huth, Larsen, Nyman, *Modal and mixed specifications: key decision problems and their complexities* (*MSCS* 2010)
    5. `10.1016/j.tcs.2008.03.010` — Hussain, Huth, *On model checking multiple hybrid views* (*TCS* 2008)
    6. `10.1016/j.entcs.2009.06.011` — Antonik, Huth, Larsen, Nyman, *EXPTIME-complete Decision Problems for Modal and Mixed Specifications* (*ENTCS* 2009)
    7. `10.1016/j.entcs.2005.11.067` — Hussain, Huth, *Automata Games for Multiple-model Checking* (*ENTCS* 2006)
  - `10.1109/lics.2004.1319616` (`2/2`): `10.2168/lmcs-1(1:1)2005` + `10.1016/j.entcs.2006.04.022` — Huth, *Topological Analysis of Refinement* (*ENTCS* 2006)
  - `10.1016/S0304-3975(02)00037-3` (`3/3`): `LICS'04` + `LMCS'05` + `10.1007/978-3-319-47958-3_13` — Honsell, Lenisa, Liquori, Scagnetto, *Implementing Cantor’s Paradise* (APLAS'16)
  - `10.1007/BFb0030620` (`3/3`): `ABH03` + `LICS'04` + `LMCS'05`
- **`OCv2` 2nd-hop citers (resolved via Crossref):**
  - `10.1016/j.entcs.2006.04.022` (`1/1`): `10.1016/j.tcs.2006.07.053` — Selivanov, *Towards a descriptive set theory for domain-like structures* (*TCS* 2006)
  - `10.1007/978-3-319-47958-3_13` (`4/4`): `10.1142/s2301385025500633` (Toma et al., UAV cluster), `10.1007/978-3-031-91578-9_12` (Fagioli et al., ECCV Workshops RL), `10.4204/eptcs.307.3` (Alessi–Ciaffaglione–Di Gianantonio–Honsell–Lenisa, *LLFP in Coq*, 2019), `10.1017/s0960129518000105` (Honsell–Liquori–Maksimović–Scagnetto, *Locks in LF*, *MSCS* 2018)
- None of the resolved 1st- or 2nd-hop citers target Huth's `SFPM` suspicion by title.
- **Semantic Scholar (`S2`):** `HTTP 429` on `10.2168/LMCS-1(1:1)2005`; stopped immediately.

## 4. Mandatory Registries & Web Search
- **`lefttosolve.com`:** `0412063` (`200`, `0`), `SFPM` (`200`, `0`).
- **`hexagonmath.org`:** `0412063` (`200`, `0`), `Huth` (`200`, `0`).
- **`zenodo.org`:** `0412063` (`200`, `2`: `16812713` `"Test"`, `16898396` `"test"` — unrelated); `"SFPM" Huth` (`200`, `348` fuzzy tail, not exhaustively read).
- **`hal.science`:** `0412063` (`200`, `1`: Matheus & Narison, *Are the Pentaquark Sum Rules Reliable ?*, unrelated); `"SFPM" "Stone"` (`200`, `0`).
- **`datacite.org`:** `0412063` (`200`, `0`); `"SFPM" "Stone"` (`200`, `1`: `10.17605/osf.io/z28a6`, *Wet Tile Saws*, unrelated).
- **`figshare.com` (POST):** `0412063` (`200`, `n=0`); `Labelled transition systems as a Stone space` (`200`, `n=1`: *Sextant in dogtown : a project*, unrelated).
- **`GitHub` (`search` remaining `10`):** repos `0412063` (`200`, `0`); issues `0412063` (`200`, `9` — all 9 inspected: `dale-sdk`, `works`, `summer-earn-protocol`, `family-hub-releases`, `digital-canada-ca`, `FixLab`, `bedrock-wiki-legacy`, `ideas`, `ror-updates`, all unrelated); issues `"SFPM" "Stone"` (`200`, `0`).
- **Web search (`8` queries prior to compaction):** `cs/0412063`/`LMCS-1(1:1)2005`, `SFPM`/`Huth`/`Alessi–Baldan–Honsell`, `Michael Huth` 2005–2026, `alessi 1997 TAPSOFT`, `StoneTCS`, `Beyond image-finiteness`, `Topological Analysis of Refinement` (Huth 2006), `Implementing Cantor's Paradise` (APLAS'16) — `0` prior refutations surfaced.

## 5. Disclosed Residuals (for Gate 3 / future re-check)
1. **`alessi97` (*TAPSOFT'97*, `10.1007/bfb0030620`)** is paywalled and was not read directly (ABH03's full author PDF `StoneTCS.pdf` was read by `scout-3`, and ABH03 notes *TAPSOFT'97* is its preliminary version). Confirming *TAPSOFT'97*'s exact statement about $\mathcal{M}[D_1]$ (whether it meant a non-M-pair or a different powerdomain) remains a nice sanity check if an OA copy surfaces.
2. **Unread citer full texts:** `ENTCS'06` (*Topological Analysis of Refinement*, Huth), `TCS'06` (Selivanov), `APLAS'16` (*Implementing Cantor's Paradise*), plus the remaining 6 non-`ENTCS'06` `LMCS'05` citers (`FoSSaCS'08`, `VMCAI'08`, `MSCS'10`, `TCS'08`, `ENTCS'09`, `ENTCS'06`, `EPTCS.120.7`) were screened by title/venue only (not read in full).
3. **`Zenodo` fuzzy tail:** `"SFPM" Huth` returned `348` hits (unfiltered fuzzy tail).
4. **Rate-limited / unavailable APIs:** `S2` (`HTTP 429`), `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z` — check for `OCv2` undercount once reset), `arXiv API` (`HTTP 429`), `DBLP` (Anubis PoW, skipped), `ECCC` (unavailable), unauthenticated `GH` code search (`HTTP 401`).
