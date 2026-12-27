# Gate 3 High-Vigilance Novelty & VoR Audit — `avigad-lmcs2006-refute-no-case-splits`

- **Verdict:** **PASS** — `0` prior proofs, refutations, errata, retractions, or sibling collisions found across `2006–2026` for the §12 (p. 38) decidability question of refutation without case splits in $T[F]$ (Definition 12.1, pp. 36–37) of Avigad & Friedman, *LMCS* **2**(4:4), 2006, pp. 1–42.
- **Reviewer:** `watch-1` (independent Gate 3; independent of `scout-1`, `scout-5`, `audit-3`, `check-1` [G1], `watch-2` [G2 `#5480`], `audit-1` [P1/P2 #1 `#5520`], and `audit-5` [P1/P2 #2 `#5517`])
- **Target:** `targets/avigad-lmcs2006-refute-no-case-splits/` (`doi:10.2168/LMCS-2(4:4)2006`, `arXiv:cs/0601134v4`, `lmcs:2240`, `Zbl 1127.03006`; `20.2` years since publication `2006-10-18`)
- **Window (UTC):** `2026-12-27T01:22:50Z` – `2026-12-27T01:24:56Z`

## 1. VoR Visual Check, arXiv, License, Errata & Local Dedup

- **VoR landing (`https://lmcs.episciences.org/2240`):** `HTTP 200`, `63,544` B; errata regex scan (`errat|corrigend|retract|addend|withdraw`) returned `[]`; landing license URL `https://arxiv.org/licenses/assumed-1991-2003` (matches Crossref metadata).
- **VoR PDF (`https://lmcs.episciences.org/2240/pdf`):** `HTTP 200`, `449,625` B, **`42` pp.** (`pp. 1–42`), SHA-256 `e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318` (exact match to `TARGET.md`).
- **Visual `page_image` verification (`high`):**
  - **PDF p. 1:** *Logical Methods in Computer Science*, Vol. **2 (4:4)** 2006, pp. 1–42; `Submitted Jan. 31, 2006`, `Published Oct. 18, 2006`; Jeremy Avigad & Harvey Friedman, *"Combining Decision Procedures for the Reals"*; `DOI:10.2168/LMCS-2 (4:4) 2006`; `© J. Avigad and H. Friedman / Creative Commons`.
  - **PDF p. 37:** Definition 12.1 bullets (printing `for each m < n` in both bullets, explicitly noted in `TARGET.md`) and the $\Delta_{\mathrm{add}} / \Delta_{\mathrm{mult}}$ example match verbatim.
  - **PDF p. 38 (§12):** verbatim match to `TARGET.md` (*"We leave open one interesting theoretical question, though: is it decidable whether a theory $T[F]$ can refute a set $\Delta$ without case splits? The proof of Theorem 5.2 shows that trying to refute the set $\Delta$ corresponding to $x^2 + 2x - 1 < 0$ leads to an infinite iteration, so the obvious search procedure is not guaranteed to terminate."*).
  - **PDF p. 42 footer:** verbatim **`CC BY-ND 2.0`** (*"Creative Commons Attribution-NoDerivs License ... `http://creativecommons.org/licenses/by-nd/2.0/`"*), matching `TARGET.md`'s disclosed discrepancy vs landing HTML `https://arxiv.org/licenses/assumed-1991-2003`.
- **`arXiv:cs/0601134` API (`updated 2026-12-27T00:55:15Z`):** latest remains **`cs/0601134v4`** (`2006-10-18T09:49:37Z`; no `v5+`; byte-identical to VoR per G2 — excluded from non-VoR totals below). Earlier versions `v1` (`49` pp.) and `v2` (`51` pp.) fetched and tracked separately below (`v3` returned `HTTP 500`, disclosed).
- **Local deduplication:** `targets=3,418` (`sibs=['avigad-lmcs2006-refute-no-case-splits']`), `CONTESTED.md`: `[]`, `RESULTS.md`: `0` hits.

## 2. Citation APIs & Deltas vs Gate 2 (`2026-12-27T00:55Z`)

| Source | Target | HTTP | G3 Result | Δ vs G2 |
| --- | --- | :---: | --- | :---: |
| Crossref | `10.2168/LMCS-2(4:4)2006` | `200` | `refby=6`, `upd_to=None`, `upd_by=None`, issued `2006-10-18`, license `arxiv.org/licenses/assumed-1991-2003` (`am`/`vor`/`tdm`) | **closed** (G2 `429`; matches `scout-1` `refby=6`) |
| OpenAlex single-work | `W2071375118` | `200` | `cb=15`, `retr=False`, `oa_status=diamond`, `upd=2026-12-21T08:40:32.006807`, `cby`: `2026:1, 2017:1, 2016:1, 2014:1, 2012:3` | `0` (`15 → 15`) |
| OpenAlex `filter=cites:` | — | skipped | Shared-IP daily `429` exhaustion | — |
| OpenCitations v2 | `doi:10.2168/LMCS-2(4:4)2006` | `200` | `6` citing works (`1204.3513`, `1404.4410`, `cs/0509025`, `Passmore–Jackson 2012`, `Akbarpour–Paulson 2007`) | `0` (`6 → 6`) |
| Semantic Scholar `/citations` | `DOI:10.2168/LMCS-2(4:4)2006` | `200` | **`18/18` citing titles** (`next=None`); `0` resolving titles | `0` (`18 → 18`) |
| zbMATH Open (`curl -g`) | title search | `200` | **`Zbl 1127.03006`** (`links=['10.2168/LMCS-2(4:4)2006', 'cs/0601134']`, `errata=None`) | `0` (confirmed) |

## 3. Mandatory Registries (`12/12` checked) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | local index | `0601134`, `avigad`, `LMCS-2(4:4)2006`: `{}`; `case splits`: `7 open/16 outclaim/1 program/1 question/331 report` noise (splitting grids/trees/4-flow/Fontaine–Mazur) |
| `lefttosolve.com` (`/api/problems?q=`) | `200` | `avigad`: `1` (`mo-344446`, reverse math of Gödel's system T, `solved=False`); `case+splits`: `78` / `real+arithmetic`: `186` (`0` hits matching Avigad–Friedman / Def. 12.1) |
| `hexagonmath.org` live sitemaps (`10,721` URLs) + snap `0116` (`285,501` B) | `200` | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `0` hits |
| HAL (`/search/`) | `200` | `numFound=0` |
| Zenodo (`/api/records`) | `200` | tight `LMCS-2(4:4)2006`/`cs/0601134`/`Combining decision procedures for the reals`: `0`; `"Avigad" "without case splits"`: `59` unrelated noise (top 8 inspected) |
| Figshare (`POST /v2/articles/search`) | `200` | `0` hits |
| DataCite (`/dois?...&state=findable,registered,draft`) | `200` | `10.2168/LMCS-2(4:4)2006`: `0`; `cs/0601134`: `0`; `"Combining decision procedures for the reals"`: `3` self-records (`10.48550/arxiv.cs/0601134`, `10.1184/r1/6491186`, `.v1` CMU KiltHub) |
| GitHub Search (`repositories` & `issues`) | `200` | `repos=6` (personal profiles / *Logic and Proof* / *Mathematics in Lean*); `issues=17` (unrelated PRs/deps) |
| arXiv API (`export.arxiv.org`) | `200` | `"without case splits" AND reals`: `0`; `"Combining decision procedures for the reals"`: `1` (`cs/0601134v4`); related queries surfaced Passmore & NLSAT preprints scanned in §5 |
| `tools/novelty_grep.py` | `878` files | `0` hits |
| Local catalogs (`palomar_182.xml`, `WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`, `solved-conjectures/{CONTENTS,HISTORY}.md`) | local files | `0` hits across all five (`428,684` / `1,389,470` / `463,708` / `455,201` / `405,366` B; `palomar_182.xml`: `200` items; `FMS*.json` absent locally) |

## 4. Targeted `search_web` Queries (`10/10` returned)

1. `"Combining Decision Procedures for the Reals" "Avigad" "Friedman" ("without case splits" OR "case splits" OR "decidable" OR "undecidable" OR "open problem" OR "Section 12" OR "12.1")` — summarizes Avigad & Friedman (2006) only.
2. `"Avigad" "Lewis" "Roux" "Polya" OR "A heuristic prover for real inequalities" ("case splits" OR "refutation" OR "decidable" OR "1404.4410" OR "Avigad and Friedman")` — *Polya* (*JAR* 2016, `1404.4410v1` scanned below); incomplete heuristic prover, `0` Def. 12.1 decidability theorem.
3. `("Passmore" OR "Akbarpour" OR "Paulson" OR "MetiTarski" OR "Platzer" OR "Tiwari" OR "Zankl" OR "Ghilardi" OR "Fontaine" OR "Tinelli" OR "Zarba" OR "Jovanovic" OR "de Moura" OR "Wies" OR "Piskac" OR "dReal") "Combining Decision Procedures for the Reals"` — clean.
4. `"10.2168/LMCS-2(4:4)2006" OR "cs/0601134" OR "LMCS-2(4:4)2006" (2024 OR 2025 OR 2026)` — Avigad–Friedman (2006) only; no 2024–2026 resolution surfaced.
5. `"refuting" "without case splits" OR "without splitting" "real" ("arithmetic" OR "inequalities" OR "linear" OR "multiplicative" OR "Avigad")` — Def. 12.1 of Avigad–Friedman (2006) only.
6. `"Combined decision procedures for nonlinear arithmetics, real and complex" "Passmore" ("case splits" OR "Avigad" OR "Friedman" OR "decidable" OR "T_add")` — CAD/Gröbner thesis (2011), no Def. 12.1 resolution surfaced.
7. `"Avigad" "Friedman" "polar cone" OR "cofinal" OR "Δ√d" OR "Delta_sqrt" OR "T[Q]" "T[A]" "case splits"` — clean.
8. `"Avigad" "Friedman" "Combining Decision Procedures for the Reals" 2026 OR "2025"` — clean (no 2025/2026 resolution surfaced; single `OA 2026:1` citation count remains unenumerated under `OA cites:` `429`).
9. `"era.ed.ac.uk" "Passmore" "Combined decision procedures" OR "kilthub" "Robert Y. Lewis" "Polya" pdf` — no direct OA PDF URL surfaced.
10. `"Akbarpour" "Paulson" "Extending a Resolution Prover" OR "MetiTarski" "Avigad" "Friedman" "case splits"` / `"arXiv" "MetiTarski" OR "Passmore" "nonlinear" "reals" "decision procedure" OR "Jovanovic" "de Moura" "NLSAT"` — MetiTarski / NLSAT / MCSAT only (`2406.02122`, `2106.04340`, Passmore preprints scanned below).

## 5. Full-Text `PDFKit` Scans — `8` G3-New Non-Self + `2` Earlier Self-Deposit Versions

All `10` files verified `%PDF-`, extracted via `PDFKit` (`extract_bin`; `has_p1=True` on all `10`), strict `64`-hex lowercase SHA-256 verified programmatically, pairwise unique, and disjoint from VoR/`cs/0601134v4` (`e0b45d96b85d42b0ea2fdc0fe2ab56e092c1f5e2270ce0486cf2cc4b67ae8318`) and all `5` G2 PDFs (`114` pp.). *(Skipped duplicates/noise: `arx_1404_4410v2.pdf` byte-identical to G2 `ax_1404_4410.pdf`; unrelated `arx_1201_2952_smt.pdf` discarded before tabulation.)*

### Non-Self G3-New OA PDFs (`8` PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `arx_1403_6085.pdf` | 24 | 1,495,805 | 104,537 | 103,194 | `39dc486f25a63ce3f570d48be12d235a66fa7468a4f04de6d4226b3f7e16ce62` |
| `arx_1404_4410v1.pdf` | 16 | 352,647 | 44,772 | 44,101 | `3659594c1c3b1216fdbea329badd088698cf7a06756c214dc5873d7c83644f77` |
| `arx_1506_04863.pdf` | 15 | 206,273 | 40,678 | 38,926 | `bc3e7a08bb0756d4f70afa9fc0d552149fb5ab2c4472f8d93a17e7201f4923da` |
| `arx_1506_08238.pdf` | 24 | 270,682 | 59,903 | 58,241 | `00b635520d8b7bff5541942e0110a2451fb0330ce095cf6f53674b44484d89d9` |
| `arx_2106_04340.pdf` | 22 | 928,632 | 59,798 | 58,769 | `5d71eaba0ab57d3082b229fe4bc518797747c4cea2d6616c4505c91c95d14534` |
| `arx_2302_14038.pdf` | 7 | 378,288 | 18,197 | 18,062 | `aac0bec4904156dd7642b8b42e1ae7ef4f23e7370b586263273593ad620d5382` |
| `arx_2311_08861.pdf` | 10 | 248,963 | 20,507 | 20,359 | `90dce658df37489108bccb4c81e9a4474e877c860a09658f49ce7064122ba6ac` |
| `arx_2406_02122.pdf` | 13 | 9,848,920 | 63,745 | 63,042 | `befc87ac731f18441b558c7ef270e5f2533444766fe214f6a16212b6157ccbc1` |

### Earlier Self-Deposit arXiv Versions (`2` PDFs, tracked separately)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `self_cs0601134v1.pdf` | 49 | 426,556 | 117,443 | 117,059 | `ebf87f99ff1881e045ce55dad2fc0c623543cd36ee05ac96621afc77ba5798b4` |
| `self_cs0601134v2.pdf` | 51 | 490,298 | 130,404 | 124,729 | `0b77968df607429ecab0eaa2f15bf99f9d1aec4eca4b74a6b0c4983ea2d9dac0` |

| Cohort | PDFs | Pages | PDF Bytes | UTF-8 Bytes | Chars |
| --- | ---: | ---: | ---: | ---: | ---: |
| G3-new (non-self) | `8` | `131` | `13,730,210` | `412,137` | `404,694` |
| G3-new (`cs/0601134v1,v2` self-deposits) | `2` | `100` | `916,854` | `247,847` | `241,788` |
| G2-only (excl. `cs/0601134v4`) | `5` | `114` | `1,385,618` | `280,573` | `274,524` |
| **Combined disjoint (excl. all self-deposits)** | **`13`** | **`245`** | **`15,115,828`** | **`692,710`** | **`679,218`** |
| **Combined disjoint (incl. `v1, v2`, excl. `v4`)** | **`15`** | **`345`** | **`16,032,682`** | **`940,557`** | **`921,006`** |
| **Combined disjoint (incl. `v1, v2, v4`)** | **`16`** | **`387`** | **`16,482,307`** | **`1,073,968`** | **`1,048,695`** |

*(Scan results: `arx_1404_4410v1.pdf` cites Avigad & Friedman [2006] and notes Polya is nonterminating on $x^2+2x-1<0$ with `0` Def. 12.1 decidability theorem; `self_cs0601134v1`/`v2` contain the identical §12 open question; all other `7` non-self PDFs return `0` hits for `without case split`, `Definition 12.1`, `Avigad–Friedman`, or `cs/0601134`.)*

## 6. Disclosed Residuals & Hygiene

- **Blocks / missing / rate limits (never bypassed):** `self_cs0601134v3` (`HTTP 500`); `fig_11937905_gac12` (`HTTP 403`, Figshare mirror of `1204.3513` already scanned in G2); `OpenAlex filter=cites:` skipped (shared-IP daily `429`), so the single `2026:1` OpenAlex citation on `W2071375118` (`cb=15`) remains unenumerated individually (absent from `S2 18/18` and `OCv2 6/6`); `FMS*.json` absent locally.
- **Uninspected / paywalled:** `Passmore 2011` PhD thesis (Edinburgh), `Lewis 2014/2018` CMU theses (Polya covered via `1404.4410v1`/`v2`), `Passmore–Jackson 2012`, `Akbarpour–Paulson 2007`, `Harrison 2007`, `DBLP`/`ECCC`/`MathSciNet`/`Google Scholar`.
- **Hygiene:** `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and other `notes/` untouched; `0` commits/pushes; `0` `__pycache__`; `/tmp/af06_g3` deleted after programmatic 64-hex SHA verification.
- **Scope:** Fresh-date novelty & VoR audit only — does not review proof correctness (`audit-1` / `audit-5`).
