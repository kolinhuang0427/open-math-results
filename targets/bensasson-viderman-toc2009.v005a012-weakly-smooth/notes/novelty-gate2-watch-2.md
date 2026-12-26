# Gate 2 Independent Novelty Audit — `bensasson-viderman-toc2009.v005a012-weakly-smooth`

- **Auditor:** `watch-2` (**excluded from Gate 3 on this target**)
- **UTC window:** `2026-12-26T12:15:35Z` – `2026-12-26T12:19:18Z`
- **Target:** Eli Ben-Sasson & Michael Viderman, *"Tensor Products of Weakly Smooth Codes are Robust"*, *Theory of Computing*, Vol. **5** (2009), Art. 12, pp. 239–255, §1 (p. 240) (**17.1y**, `CC-BY`, `doi:10.4086/toc.2009.v005a012`; APPROX-RANDOM 2008 precursor `doi:10.1007/978-3-540-85363-3_24`).
- **Verdict:** **`PASS`** (no prior resolution of the §1 conjecture separating Def. 3.4 from Def. 5.1, and no prior proof that all $\gamma < 1/2$ unique-neighbor expander codes are already smooth under Def. 5.1, found across any queried source). `TARGET.md`, `PROOF.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Errata & Workspace Deduplication

- **Landing page (`https://theoryofcomputing.org/articles/v005a012/`):** HTTP `200`, `0` errata/corrigendum/retraction/addendum notices (`LANDING_ERRATA_TOKENS: []`).
- **VoR PDF (`.../v005a012.pdf`):** HTTP `200`, `17` pp., `274,251` B, SHA-256 `14509aa54dc3a2832a537776004542d817abe70c8d98f8b0349214e79c845fdf` (exact match to `TARGET.md`).
- **Visual check (`page_image`, `medium`):** pp. 1, 2 (printed p. 240: verbatim conjecture *"We are not aware of codes that are weakly smooth but not smooth, although we conjecture such codes do exist."*), 7 (printed p. 245: verbatim Definition 3.4), and 10 (printed p. 248: verbatim Definition 5.1, which writes *"has distance at least $\delta$"* while Claim 5.2's proof uses $\mathrm{d}(C(R_0)|_{[n]\setminus I'}) \ge \delta n$).
- **Workspace dedup (`3,284` `targets/*/TARGET.md`, `300` `CONTESTED.md`):** `0` sibling/duplicate targets (`lachish-newman-shapira-tr06-103-space-query` matched regex solely via citing Ben-Sasson–Viderman 2016 in its Gate 1 receipt; unrelated); `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs & Local Snapshots

- **`Crossref`:** `10.4086/toc.2009.v005a012` HTTP `200`, `refby=26`, `update-to=None`, `relation={}`; precursor `10.1007/978-3-540-85363-3_24` HTTP `200`, `refby=2`, `update-to=None`.
- **`Semantic Scholar` (closed `scout-2` skip!):** `DOI:10.4086/toc.2009.v005a012` **HTTP `200`, `cc=38`, `38/38` citing papers retrieved and inspected** (all titles 2009–2026 including `2612.16305`, `2504.15087`, `2402.07476`, `2310.19149`, `2307.08266`, `2302.01212`, `2301.03072`, `2207.11929`, `2203.10330`, `2111.04808`, `approx-random.2017.39`, `1706.03383`, `3051093`, `rsa.20637`, `s00037-013-0074-8`, `rsa.20498`/`1105.5806`, etc.); `S2` for `10.1002/rsa.20637` (`yr=2016, cc=0, CLOSED`, abstract elided) and `10.1007/s00037-013-0074-8` (`yr=2013, cc=1, CLOSED`, abstract elided) also returned HTTP `200`.
- **`OpenCitations v2`:** `10.4086/toc.2009.v005a012` HTTP `200` (`27`); precursor HTTP `200` (`2`); `28` unique DOIs, **`7` not in `S2` all resolved via Crossref**: `10.1007/978-3-642-03685-9_29` (2009), `10.1007/978-3-642-32512-0_55` (2012), `10.1109/ccc.2012.14` (2012), `10.1109/focs.2013.42` (2013), `10.1137/17m116149x` (2019), `10.1137/23m1614572` (2024 = `2307.08266`), `10.52396/justc-2023-0165` (2025). None claim a separation or $\gamma < 1/2$ smoothness proof.
- **`zbMATH Open API` (`curl -g`, closed `scout-2` TLS residual!):**
  - `ti:"Tensor products of weakly smooth codes"`: HTTP `200`, `2` hits (`Zbl 1213.68252` [2009, `err=None`], `Zbl 1159.94378` [2008, `err=None`]).
  - `"weakly smooth" code`: HTTP `200`, `2` hits (only the two Ben-Sasson–Viderman papers above).
  - `au:Viderman py:2009-2026`: HTTP `200`, `17/17` entries inspected (none separating weakly smooth vs. smooth codes; `Zbl 1409.94921` = *RSA* 2016 *"A combinatorial characterization of smooth LTCs and applications"*).
  - `"smooth LTCs"`: HTTP `200`, `1` hit (`Zbl 1409.94921`).
  - `di:10.4086/toc.2009.v005a012`: HTTP `404` (*"Entry not found"*).
- **`DataCite` (incl. deleted Zenodo):** `10.4086/toc.2009.v005a012` `404`; `Ben-Sasson Viderman smooth` HTTP `200`, `total=0`; `"weakly smooth" code` timed out once.
- **`HAL`:** `0/0` (`"weakly smooth" code`, `"Ben-Sasson" "Viderman"`, HTTP `200`).
- **`Zenodo`:** broad noise (`318,373` / `72`, top 5 checked each, unrelated).
- **`Figshare` (`api.figshare.com`):** HTTP `200`, `10/10` unrelated recent items.
- **`LeftToSolve` (`/api/search?q=`):** `weakly smooth` `total=42` (`30` returned, `0` coding-theory hits); `Viderman` `total=0`.
- **`HexagonMath` (`/api/v1/works?q=`):** HTTP `200`, `0/0/0` (`weakly smooth`, `Ben-Sasson Viderman`, `smooth codes`).
- **`GitHub Issues`:** `0/0` (`"v005a012" OR "weakly smooth codes"`, `"Ben-Sasson" "Viderman"`).
- **`arXiv API`:** `all:"weakly smooth" AND (all:code OR all:codes OR all:smooth)` (`total=32`, top `20` inspected, all optimization/geometry/analysis noise); `au:Viderman` (`5/5`: ML recs + `1206.2568v1` + `1105.5806v1`, both full-text scanned); `id_list=2203.10330` (`2203.10330v3`, full-text scanned).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `weakly smooth` (`open=2, outclaim=1, report=2`, unrelated), `Viderman` (`0`), `Ben-Sasson` (`open=1` `IIS-O-5347` *The robustness of the tensor product*, verified open via live fetch; `report=1` unrelated quantum SNARG).
- **Local sweeps:** `tools/novelty_grep.py` `0` lines across `0/812` files; `palomar_168.xml` `0`; `WATCHLIST.md` `0`; `formal-math-studies-catalog-2026-12-26.json` (`512,187` B) `0`; `mathdiscoveries.org/sitemap.xml` (`53,224` B) `0`.
- **`search_web` (`20` exact queries):** covered Ben-Sasson–Viderman, `v005a012`, `rsa.20637`/`TR12-159`, `s00037-013-0074-8`/`TR11-070`, `2203.10330`, `1137/23m1614572`, `justc-2023-0165`, `1137/17m116149x`, `1145/1959045.1959062`, `978-3-642-03685-9_29`, `1145/3519935.3520024`, Viderman's Technion PhD thesis, `unique-neighbor expander` `1/6` vs `1/2`, and `Definition 5.1`/`3.4`/`Claim 6.2`/`6.4`. Zero prior resolutions surfaced.

## 3. Full-Text Non-VoR OA PDFs Scanned (Swift `PDFKit`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `10_1145_3051093.pdf` | 25 | 313,682 | 70,009 | 68,324 | `15f83fbbd3d19d428a1a0774b0003fc3e0d0ba8af9a2f3318555c03771063f71` |
| `10_4230_lipics_approx-random_2017_39.pdf` | 34 | 356,374 | 85,082 | 81,808 | `c686618a63fa61289d0478a4ea7379f31d96ee16e26dec4176eb02cfdfa1428f` |
| `arx_1105_5806.pdf` | 14 | 178,048 | 44,369 | 43,150 | `1c374835deb58e07021ccd24b5e483e1185706c650b64881f14c14c959ec48b7` |
| `arx_1206_2568.pdf` | 6 | 83,060 | 15,730 | 15,119 | `924d25e78b3e5502d16203dee3a63112a1658d4eacbad07fa4907571a425ff8d` |
| `arx_1706_03383.pdf` | 45 | 485,982 | 127,866 | 122,990 | `5ecf262fc147550e3a687a2c20f409b5be26292091c8ba2369bf37bbcb9d525a` |
| `arx_2111_04808.pdf` | 37 | 486,089 | 100,296 | 96,702 | `bf171b6f8376b94128b636633f3685dcd79eab0aeadb64676d8c6dd7ea026f21` |
| `arx_2203_10330.pdf` | 18 | 258,199 | 44,362 | 43,260 | `edb376792cffc1043e17b9ae8528becf505244d1e55f98aa0dde52df0c1a8183` |
| `arx_2207_11929.pdf` | 27 | 357,444 | 82,774 | 78,523 | `bec089a928dd35ac991815a7d151887345be5e0b1a944fb26e4b693b069b9929` |
| `arx_2301_03072.pdf` | 22 | 771,780 | 55,297 | 52,503 | `5eaafe35fd89d1fed70c4753698879dc770296433bed03e869eba275e618266d` |
| `arx_2302_01212.pdf` | 47 | 737,670 | 119,069 | 112,848 | `20d3ca4f8e82763bbcf135c583915a7fffb2b52a1795f26fda7eb90112a9b911` |
| `arx_2307_08266.pdf` | 16 | 475,082 | 31,147 | 30,276 | `e96d68c207835b037c8a7282953e057194c838579f5a084f2804a14a4046b2d3` |
| `arx_2310_19149.pdf` | 15 | 185,913 | 42,492 | 41,100 | `532924d79ddd2614257a8fd8a0708ace47ddbc1a8efa87cce928906d06e5fe2d` |
| `arx_2402_07476.pdf` | 63 | 1,071,853 | 167,498 | 157,938 | `15e90e3f8f1631fcac2611b13e68350f3e215babcb0ea79b9ab94d4bbfa7dcbb` |
| `arx_2504_15087.pdf` | 35 | 654,602 | 92,582 | 89,254 | `ee1cf8ceef52965dda4bb4a8fb21ada10a41b1f617c48c851e0f72f7c06b5ed7` |
| `arx_2612_16305.pdf` | 33 | 585,676 | 98,539 | 95,991 | `70ccc07f2b2d99654c7c618c42de1a1b28ccd7b35556ad35db4dac41f081efc0` |
| **Total (`15` distinct PDFs)** | **437** | **7,001,454** | **1,177,112** | **1,129,786** | — |

- Key confirmations: **`arx_2111_04808.pdf` (`DELLM22`)** Thm. 5.7 cites `[DSW06]` for $\gamma < 1/6$ and `[BV09]` for $\gamma < 1/2$, confirming even in 2021–2022 that $\gamma < 1/2$ smoothness (Theorem 2 of `PROOF.md`) was not cited as known; **`arx_2203_10330.pdf`** (Linial–Orzech) cites `[BSV09]` only in passing for unique-neighbor expander codes; **`arx_2207_11929.pdf`** defines *"uniformly smooth codes"* (stronger than `[DSW]`); all remaining 12 PDFs cite `[BV09]` only in background/bibliography with `0` separation claims.

## 4. Disclosed Residuals (for Gate 3)

- `OpenAlex` skipped (daily IP `HTTP 429`).
- `ECCC` (`eccc.weizmann.ac.il/report/2012/159/`) returned *"Temporarily unavailable"*; paywalled full texts of `10.1002/rsa.20637` (`TR12-159`), `10.1007/s00037-013-0074-8` (`TR11-070`), `10.1145/1959045.1959062`, `10.1007/978-3-642-03685-9_29`, `10.1137/17m116149x`, `10.52396/justc-2023-0165`, and Viderman's Technion PhD thesis (*"Towards lower bounds on locally testable codes"*) were not full-text scanned (zbMATH API detail pages for `Zbl 1409.94921` and `Zbl 1336.94084` returned empty/unparseable payloads).
- `DataCite` `"weakly smooth" code` timed out once; `ARX_1` tail (entries 21–32 of 32), `LTS_1` tail (entries 31–42 of 42), and `ZEN_1`/`ZEN_2`/`FS` broad noise tails not exhaustively read; `DBLP`/GS/MSN not directly queried.
- Temporary directory `/tmp/bsv_g2/` deleted.
