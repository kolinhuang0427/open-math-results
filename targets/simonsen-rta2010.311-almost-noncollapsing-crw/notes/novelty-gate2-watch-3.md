# Gate 2 Independent Novelty Receipt — `simonsen-rta2010.311-almost-noncollapsing-crw` (`watch-3`)

- **Verdict:** **`PASS`** (zero prior-art resolution/refutation found; `CONTESTED.md` not created)
- **Reviewer:** `watch-3` (independent of `scout-2` and `check-1`; **`watch-3` is excluded from Gate 3** on this target)
- **UTC Window:** `2026-12-26T06:25:58Z` – `2026-12-26T06:32:52Z`
- **Target:** `targets/simonsen-rta2010.311-almost-noncollapsing-crw/` (`outcome: disproved` via 3-rule `R_3` and 4-rule finite-ground-start `R_4` non-collapsing orthogonal finite iTRSs refuting Conjecture 5.1 of Simonsen, *RTA 2010*, *LIPIcs* **6**:311–324, p. 323; Conjecture 5.2 explicitly excluded)

## 1. Primary VoR Verification & Local Dedup

- **Landing page:** `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.RTA.2010.311` (`HTTP 200`, `Published: 2010-07-06`, `CC BY-NC-ND 3.0`, `urn:nbn:de:0030-drops-26609`, **0** errata/retraction/corrigendum/withdrawal/addendum notices in HTML).
- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.311/LIPIcs.RTA.2010.311.pdf` (`164,746` B, `14` pp., `46,484` B UTF-8 / `45,286` Python chars extracted via `PDFKit`, SHA-256 `30051f39912aed0b763529f46a9eae428fcb73236286a49927b91c1d28a9bba6` — exact match to `TARGET.md`).
- **Visual statement check:** Visually verified **p. 13 (printed p. 323) Conjecture 5.1 verbatim** (matches `PROOF.md` and `TARGET.md`; Conjecture 5.2 on $\mathrm{CR}^\infty_w(R)/{\sim_c}$ is separate and outside scope).
- **No later journal extension:** `search_web`, `DataCite`, `zbMATH`, and `S2` confirm publication solely in *RTA 2010* (*LIPIcs* **6**:311–324).
- **Sibling / `CONTESTED.md` scan:** `0` siblings across `targets/*/TARGET.md` (`arisaka-1505.06896` only noted `rta.2010.311` as a separate secondary lead; `ketema-0910.4081-weak-orthogonality-icrs` addresses higher-order iCRSs under *LMCS* 5(4:3)2009, not first-order iTRSs). `CONTESTED.md` absent (`False`).

## 2. Citation Graph & Bibliometric APIs

- **`OpenAlex`:** **Skipped cleanly** (daily `HTTP 429` active since `~05:50Z`).
- **`OpenCitations v2` (`HTTP 200` on all 6 DOIs):**
  - `10.4230/lipics.rta.2010.311` (`sim10`): `0` citing records
  - `10.2168/lmcs-8(2:6)2012` (`bahr12`): `2` (`10.4204/eptcs.110.4` [scanned as `bahr13_eptcs`], `10.1017/s0960129518000166` [paywalled *MSCS* 2018 journal version of `bahr13_eptcs`])
  - `10.4230/lipics.types.2011.16` (`ep11`): `0`
  - `10.1016/j.tcs.2012.08.018` (`ehk12`): `9` (`arxiv:2505.06193`, `10.4230/lipics.fscd.2025.12`, `10.1007/978-3-319-23660-5_1`, `10.1017/s0956796813000324`, `10.1007/978-3-642-40355-2_8`, `10.1007/978-3-319-08918-8_12`, `10.1109/lics.2017.8005077`, `10.1007/978-3-319-68732-2_5`, `10.1007/s00236-019-00353-7` — see `S2 ehk12` below)
  - `10.1007/s00236-012-0174-y` (`kahrs13`): `0`
  - `10.1016/j.tcs.2009.03.005` (`ks09` conf/related): `3` (`10.1051/ita/2014007`, `10.1007/978-3-319-13350-8_22`, `10.4204/eptcs.386.20` [Truthe AFL 2023, tree-controlled grammars — unrelated])
- **`Semantic Scholar` (`HTTP 200` on both):**
  - `sim10` (`10.4230/LIPIcs.RTA.2010.311`, `CorpusId: 1039248`, **`citationCount=6`, ALL 6 returned**):
    1. Kahrs (2013), *Infinitary rewriting: closure operators, equivalences and models*, *Acta Inf.* **50**(2):123–156 (`10.1007/s00236-012-0174-y`) — **closed/paywalled residual** (`kar.kent.ac.uk/33337/` returns `200` metadata, `0` PDFs).
    2. Endrullis–Hendriks–Klop (2012), *Highlights in infinitary rewriting and lambda calculus*, *TCS* **464**:48–71 (`10.1016/j.tcs.2012.08.018`) — **paywalled residual** (`endrullis.de/papers/highlights_itrs.pdf` returned `HTTP 403`).
    3. Bahr (2012), *Modes of Convergence for Term Graph Rewriting*, *LMCS* **8**(2:6)2012 (`10.2168/LMCS-8(2:6)2012`, `arXiv:1205.0357`) — **PDFKit-scanned (`bahr12_lmcs`, bib `[33]` only, zero body citation, clean)**.
    4. *Universitet Modes of convergence for term graph rewriting* (2012, `CorpusId: 4899026`) — duplicate thesis entry; see #5.
    5. Bahr (2012), *Modular Implementation of Programming Languages and a Partial-Order Approach to Infinitary Rewriting* (PhD thesis, DIKU/KU, `CorpusId: 220759832`) — **unavailable residual** (`curis.ku.dk` returned Cloudflare `HTTP 403` `"Just a moment..."`; not bypassed).
    6. Endrullis–Polonsky (2011), *Infinitary Rewriting Coinductively*, *LIPIcs.TYPES.2011.16* — **PDFKit-scanned (`ep11_types`, cites `[16]` only for the 1-cycle theorem — clean)**.
  - `ehk12` (`10.1016/j.tcs.2012.08.018`, `citationCount=31`, ALL `31` returned): scanned OA items incl. `2610.06368` (`dd26_2610`), `1808.05481` (`czajka18_lmcs`), `1706.00677` (`ehhpo17_lmcs`), `1505.01128` (`ehhpo15_rta`), `1501.04354` (`czajka15_1501`), `1403.6172` (`eghko14_lmcs`), `1306.6224` (`ehhps13_1306`), `LIPIcs.RTA.2015.106` (`czajka15_rta`), `LIPIcs.TYPES.2011.16` (`ep11_types`). Remaining entries are automata/transducers/clocked λ-calculus/λI-calculus Ohana trees (`2505.06193` / `LIPIcs.FSCD.2025.12`)/Hydras/Radboud repository stubs.
- **`Crossref`:** `cr_sim10` returned `HTTP 404` (expected for `LIPIcs` DataCite-registered DOI).
- **`zbMATH Open API` (`curl -g`):** `zb_sim10_ti` **`HTTP 200`**: `id=6027907`, **`zbl:1236.68150`**, year `2010`, author `Simonsen, Jakob Grue`. `zb_sim10_au` `404` (no match on exact query form); `zb_almost_nc`/`zb_bahr_inf`/`zb_kahrs_inf` returned `502`, `zb_endr_inf` timed out (`000`) — disclosed residuals.

## 3. Mandatory 12 Registries + `FMS 148`

1. **`tools/novelty_grep.py`:** `19` lines across `17/783` files (all unrelated).
2. **`tools/isitsolved_watch.py query --no-fail`:** `Simonsen`, `RTA.2010.311`, `infinitary rewriting` → `{}`; `almost non-collapsing` → `8` unrelated reports.
3. **`Palomar` (`watch/snapshots/watch-2/palomar_163.xml`):** `0` hits.
4. **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `548` URLs, `53,224` B):** `0` matches (`cross-exam-debate-collapse` unrelated).
5. **`HAL` (`api.archives-ouvertes.fr/search/`, `HTTP 200`):** `hal_sim10=0`, `hal_almost_nc=0`, `hal_weak_conv_itrs=0`.
6. **`Zenodo`:** timed out (`ReadTimeout` across `3` batch queries + `15s` follow-up `HTTP=000` — disclosed residual).
7. **`Figshare` (`POST /v2/articles/search`, `HTTP 200`):** `fs_sim10=0`, `fs_itrs_weak=0`, `fs_almost_nc=10` (all unrelated: scheduling, FEM cuts, drought, SiC BJTs, Mexican crisis, random 2-complexes, spinal metastases, gov debt, cavitation, cannabinoids).
8. **`DataCite` (`curl -g`, `HTTP 200`):** `dc_sim10=0`, `dc_sim_inf=0`, `dc_itrs_weak=1` (self: `10.4230/lipics.rta.2010.311`, confirming `2010-07-06`, `CC BY-NC-ND 3.0`, `14 pages, 164746 bytes`).
9. **`HexagonMath` (`/api/v1/works?q=...`, `HTTP 200`):** `hx_simonsen=0`, `hx_collapsing=0`, `hx_bahr=1` (`2612.05089` pathwise Itô formula — unrelated), `hx_infinitary=8` (all finite-model/Scott-rank/CSP/Borel/Vaught logic — unrelated), `hx_rewriting=12` — **4 plausible rewriting/counterexample PDFs PDFKit-scanned** (`2612.00601`, `2612.06425`, `2612.06733`, `2612.07548` — all `0` hits; remaining 8 unrelated).
10. **`LeftToSolve` (`/api/problems?q=...&limit=50`, `HTTP 200`):** `lts_simonsen=0`, `lts_infinitary=0`, `lts_collapsing=0`.
11. **`arXiv` API (`HTTP 200` on all 6 queries):** `ax_inf_weak=0`, `ax_non_coll=1` (`0910.4081v2`), `ax_simonsen_inf=2` (`0912.4947v3`, `0910.4081v2`), `ax_bahr_inf=5` (`1805.06736v1`, `1403.5644v2`, `1302.6335v1`, `1205.0357v2`, `1107.0666v1`), `ax_endr_inf=2` (`1403.6172v2`, `0911.1009v1`), `ax_czajka_inf=1` (`1808.05481v4`). All relevant works scanned below.
12. **`GitHub` (`HTTP 200`):** `gh_repo_sim=0`; `gh_iss_sim=7,309` (broad keyword match on `infinitary`; top hits checked are unrelated: `stroscot/issues/12`, `anteroom`, `manolo`, `mdstack`).
- **Extra catalog:** `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` Lean 4 studies): `0` hits.

## 4. Full-Text `PDFKit` Scans of Non-VoR OA PDFs

All `24` files verified for `%PDF-` magic and first-page title (`2` earlier mis-fetched unrelated files `bahr10_am`=`1006.1430` and `bahr10_po`=`1006.1431` were caught and deleted prior to tallying).

- **Exact Python-verified totals:** **`24` PDFs | `655` pp. | `10,905,665` PDF B | `2,007,645` UTF-8 B | `1,906,882` Python chars**
- **Distinct-work count:** **`21` distinct works** (grouping `bahr10_67` → `bahr14_lmcs` conf/journal pair, and `ehhps13_1306` → `ehhpo15_rta` → `ehhpo17_lmcs` three-version work series), or **`20`** if also grouping companion TR `bahr11_1107` with `bahr12_lmcs`.

| Key | Pages | PDF B | UTF-8 B | Chars | SHA-256 (prefix..suffix) | Finding |
|---|---:|---:|---:|---:|---|---|
| `bahr10_49` | 18 | 207,553 | 55,102 | 53,754 | `f75bf011ee34..fcd2` | *RTA 2010* pp. 49–66; cites `Sim04` only, clean |
| `bahr10_67` | 18 | 211,226 | 56,934 | 55,265 | `c5f321ed4db8..9ac8` | *RTA 2010* pp. 67–84 (`→ bahr14_lmcs`); cites `Sim04` only, clean |
| `bahr11_1107` | 52 | 652,169 | 153,847 | 143,769 | `df568d9b7706..8b89` | `arXiv:1107.0666v1` (p. 1 date `29th August 2018`); term graph TR, clean |
| `bahr12_lmcs` | 60 | 757,885 | 184,683 | 175,351 | `28c702df9995..aae7` | *LMCS* 8(2:6)2012 (citer #3); bib `[33]` only, zero body refs, clean |
| `bahr13_eptcs` | 12 | 236,380 | 41,766 | 40,517 | `7b42772709b6..0d41` | `arXiv:1302.6335v1` / *EPTCS* 110.4; term graph soundness note, clean |
| `bahr14_lmcs` | 52 | 640,371 | 171,233 | 163,272 | `f2d1d2b49014..0f17` | *LMCS* 10(2:6)2014 (ext. of `bahr10_67`); `Ketema–Simonsen`/`Sim04` only, clean |
| `bahr18_1805` | 52 | 648,569 | 149,488 | 139,944 | `dde84a19410a..bbad` | `arXiv:1805.06736v1`; ideal completions of λ-calculus, App. C weak conv., clean |
| `czajka15_1501` | 50 | 562,653 | 146,289 | 137,828 | `7146518a31f6..e8ef` | `arXiv:1501.04354v8` (*Coinduction: an elementary approach*); 0 hits, clean |
| `czajka15_rta` | 21 | 588,570 | 69,805 | 65,234 | `e997c483072b..67b0` | *LIPIcs.RTA.2015.106*; nearly orthogonal strong conv., clean |
| `czajka18_lmcs` | 31 | 495,204 | 96,747 | 90,396 | `faff68676bee..e294` | `arXiv:1808.05481v4` / *LMCS* 16(1:31)2020; λ-calculus coinductive, clean |
| `dd26_2610` | 28 | 733,434 | 111,781 | 102,177 | `cba183db5076..09d7` | `arXiv:2610.06368v2` (Dec. 15, 2026); cites `EHK12` & `EGZ11` only, clean |
| `eghko14_lmcs` | 33 | 438,556 | 104,276 | 100,147 | `65c4901f95e0..e428` | `arXiv:1403.6172v2` / *LMCS* 10(2:7)2014; weakly orthog. strong conv., clean |
| `ehhpo15_rta` | 19 | 632,833 | 58,781 | 55,321 | `d23900d0acf6..6638` | `arXiv:1505.01128v1` / *RTA 2015.143* (`→ ehhpo17_lmcs`); `Sim04` only, clean |
| `ehhpo17_lmcs` | 44 | 616,163 | 122,808 | 115,734 | `8dd347ef88b1..84ee` | `arXiv:1706.00677` / *LMCS* 14(1:3)2018; `Sim04` only, clean |
| `ehhps13_1306` | 17 | 253,745 | 46,758 | 44,061 | `e52b4688d64e..7d83` | `arXiv:1306.6224v2` (`→ ehhpo15/17`); `Sim04` only, clean |
| `ep11_types` | 12 | 491,496 | 27,458 | 24,732 | `70f7469974a9..7ebf` | *LIPIcs.TYPES.2011.16* (citer #6); cites `[16]` for 1-cycle Thm. only, clean |
| `hx_2612_00601` | 12 | 339,095 | 38,720 | 38,351 | `ccc971a04b07..8de8` | `hexagon:2612.00601v1` (Kaminsky, physics/cosmology); 0 hits, clean |
| `hx_2612_06425` | 4 | 342,346 | 8,784 | 8,361 | `f69c332d25ca..ed87` | `hexagon:2612.06425v1` (Lean 4 ARS); 0 hits, clean |
| `hx_2612_06733` | 6 | 316,245 | 16,073 | 15,863 | `c453fd6e6986..6f62` | `hexagon:2612.06733v1` (Madlener–Otto groups); 0 hits, clean |
| `hx_2612_07548` | 7 | 498,779 | 17,697 | 17,156 | `31c028abc967..5a88` | `hexagon:2612.07548v1` (Lean 4 SKI combinatory logic); 0 hits, clean |
| `kahrs10_161` | 16 | 170,403 | 46,453 | 45,112 | `19fb5ccf960e..5dfa` | *RTA 2010* pp. 161–176; foundations/closure operators, 0 hits, clean |
| `kahrs10_arx` | 27 | 325,746 | 88,466 | 86,007 | `fd7c8c0f3560..600f` | *LMCS* 6(3:18)2010; modularity (`Sim04`/`Sim06` only), clean |
| `ks09_0910` | 29 | 344,453 | 86,629 | 83,889 | `f4dd1ae08cf0..969f` | *LMCS* 5(4:3)2009 (pre-dates RTA 2010; higher-order iCRSs, §4.3 cites `[8]`=KKSV95), clean |
| `ks09_0912` | 35 | 401,791 | 107,067 | 104,641 | `dc529f5f5329..cdc0` | *LMCS* 6(1:7)2010 (higher-order iCRS normalising strategies), clean |

## 5. `search_web` & Near Misses

- **`17` `search_web` queries total** (`11` prior + `6` this turn covering EHK12 PDF, Kahrs 2013 KAR 33337, Bahr 2012 thesis `curis.ku.dk`, `10.1051/ita/2014007`/`eptcs.386.20`/`lipics.fscd.2025.12`/`10.1017/s0960129518000166`, `endrullis.de`, `almost non-collapsing` + `weak convergence`, `Simonsen` `RTA 2010` + `conjecture`/`counterexample`, exact rule strings `f(g(x,y))` / `h(c(x))`) — **0 hits** resolving Conjecture 5.1.
- **Near misses:** `ks09_0910` (higher-order iCRSs, published 6 mo. *before* *RTA 2010*); `eghko14_lmcs` (weakly orthogonal iTRSs, strong convergence, collapsing counterexample); `czajka15_rta` (nearly orthogonal iTRSs, strong convergence); `ep11_types` (cites *RTA 2010* for 1-cycle Thm., mislabeled *RTA 2009*).

## 6. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` daily `HTTP 429`** (skipped; retry after reset).
2. **Paywalled / blocked direct citers of `sim10` (`3` items out of `6`):**
   - **Kahrs (2013)**, *Acta Inf.* **50**(2):123–156 (`10.1007/s00236-012-0174-y`) — closed SpringerLink; `kar.kent.ac.uk/33337/` has metadata only (`0` PDFs).
   - **Endrullis–Hendriks–Klop (2012)**, *TCS* **464**:48–71 (`10.1016/j.tcs.2012.08.018`) — paywalled Elsevier; `endrullis.de/papers/highlights_itrs.pdf` returned `HTTP 403`.
   - **Bahr (2012) PhD thesis** (DIKU/KU, `CorpusId: 220759832`) — `curis.ku.dk` returned Cloudflare `HTTP 403` (not bypassed).
3. **Paywalled journal extension:** Bahr (2018), *MSCS* **28**(8):1363–1414 (`10.1017/s0960129518000166`; extended abstract `bahr13_eptcs` scanned).
4. **Transient API gaps:** `Crossref` `404` on `LIPIcs` DOI; `zbMATH` `502`/`000` on secondary keyword queries (`id=6027907`/`zbl:1236.68150` verified `200`); `Zenodo` timed out (`HTTP=000`); `DBLP` (Anubis PoW), `ECCC` (maint), and `hal.science` UI skipped without bypass.
5. **`GH iss_sim`:** `7,309` broad matches on `infinitary`; only top items inspected.
