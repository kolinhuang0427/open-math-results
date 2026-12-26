# Gate 2 High-Vigilance Novelty & VoR Check — `colcombet-loding-lmcs2007-set-interp-countable`

- **Verdict:** **PASS (with key prior-close-work disclosure: `Rabinovich–Rubin, LICS 2012` — recommend citing)** — `0` prior proofs, refutations, errata, or sibling collisions found for either the exact §2 p. 8 question OR Corollary 1 (*every countable injectively $\omega$-tree-automatic structure is tree-automatic*)
- **Reviewer:** `watch-2` (independent Gate 2; **`watch-2` excluded from Gate 3 on this target**)
- **Target:** `targets/colcombet-loding-lmcs2007-set-interp-countable/` (*LMCS* **3**(2:4), 2007, pp. 1–36, §2 p. 8; `doi:10.2168/LMCS-3(2:4)2007`, `arXiv:cs/0703039v2`, `lmcs:2221`)
- **Window (UTC):** `2026-12-26T22:56:07Z` – `2026-12-26T23:02Z` *(exact completion timestamp logged upon cleanup)*

## 1. VoR Verification, Errata, License, Siblings & `CONTESTED.md`

- **VoR landing (`https://lmcs.episciences.org/2221`):** `HTTP 200`, `73,400` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`.
- **VoR PDF (`https://lmcs.episciences.org/2221/pdf`):** `HTTP 200`, `%PDF-1.4`, **`426,661` B**, **`36` pp.** (exact match to published `pp. 1–36`; `115,071` UTF-8 B / `112,545` chars extracted via Swift `PDFKit`).
- **VoR SHA-256:** `6d19c999151489eadd95c88fdec0b7ac20fde6db61fa6238713d85a02c545193` (exact match to `TARGET.md:9`).
- **License & publication:** `vor.pdf` p. 1 confirms *Submitted Jul. 18, 2006; Published Mai 4, 2007*, `Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/` (`CC BY-ND 2.0`, matching `TARGET.md:11`; `Crossref` carries `assumed-1991-2003` metadata for the arXiv deposit).
- **arXiv check:** `export.arxiv.org/api/query?id_list=cs/0703039` returns `HTTP 200`, latest version **`cs/0703039v2`** (`2007-05-04T13:59:31Z`; no `v3+`).
- **Verbatim §2 p. 8 quote (`vor.pdf`):** *"relation between set interpretations and finite set interpretations is not yet understood. In particular, we do not know whether the countable structures obtainable by sets interpretations from trees coincide with the structures obtainable by finite sets interpretations from trees."* (exact match to `TARGET.md:27`).
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:**
  - `targets/*/TARGET.md` (`3,356` siblings scanned): `0` duplicates (`alur-2011`, `blumensath-1406.7684`, `bohm-stacs2017.14`, `bojanczyk-2008`, `colcombet-lmcs2015`, `facchini-1506.02153`, `fearnley-1006.1410`, `kirsten-stacs2009.1850`, `loding-fsttcs2009.2328`, `loding-fsttcs2013.327` are all distinct problems).
  - `RESULTS.md`: `0` duplicates.
  - `targets/*/CONTESTED.md` (`303` scanned): `0` collisions (`case-1306.3726` matched unrelated text).

## 2. Prior-Art & Consistency Check (Both §2 p. 8 AND Corollary 1)

- **Most closely related work — Rabinovich & Rubin, *Interpretations in Trees with Countably Many Branches*, *LICS 2012*, pp. 551–560 (`doi:10.1109/LICS.2012.65`, `rr_lics2012.pdf`, `10` pp. scanned in full):**
  - **Problem 5.1 (p. 8) explicitly leaves the same-tree variant open:** *"If $A$ is countable and set-interpretable in (not necessarily scattered) tree $T$, is $A$ finite-set interpretable in $T$? **We do not solve this difficult problem.**"*
  - **Theorem 5.2 (p. 8):** For every *injective* set interpretation $\Gamma$ on a (not necessarily scattered) labelled tree $T$, if $\Gamma T$ is countable, then $\Gamma T$ is set-interpretable in $T$ via an injective $\Gamma_f$ whose sets are either **finite subsets of $T$ or finite unions of infinite branches of $T$** (does *not* eliminate infinite branches on non-scattered trees, so it does not resolve Colcombet–Löding §2 p. 8).
  - **Scattered finite-rank case (p. 2):** If $A$ is countable and injectively set-interpretable in a scattered tree $T$ of *finite rank*, then $A$ is finite-set interpretable in $T$; *"We do not know if this holds for $\mathrm{rank}(T) = \omega$."*
  - *(Note: Colcombet–Löding §2 p. 8 allows changing the underlying tree $T$ to a new tree $t'''$, whereas Rabinovich–Rubin Problem 5.1 requires interpreting in the same tree $T$. Recommend citing `RR2012` in `TARGET.md`/`PROOF.md`.)*
- **Recent 2025–2026 work checked in full text:**
  - **Rabinovich, *From Sets to Points: Simplifying MSO Interpretations via Reparameterizations*, *ICALP 2026* (`LIPIcs` 374:189, `20` pp.):** finite-set reparameterization iff countably many satisfying assignments **over countable Dedekind-complete labeled chains** (not trees).
  - **Rabinovich, *Decidability of MSO Reparameterization over Countable Chains*, `arXiv:2605.18248` / *WoLLIC 2026* (`17` pp.):** countable labeled chains only.
  - **Colcombet–Lhote–Ohlmann, *Expregular Functions*, *ICALP 2026* (`LIPIcs` 374:176, `15` pp.):** string-to-string MSO set interpretations (settles Bárány's conjecture on decidable MSO theory of automatic $\omega$-words; explicitly defers $\omega$-words/trees/$\omega$-trees to future work).
  - **Gallot–Lhote–Nguyên, `arXiv:2501.10270` (`60` pp., revised Jun. 2026)** & **Nguyên et al., `arXiv:2605.03928` (`44` pp., May 2026)** & **Filiot–Lhote–Reynier, *MFCS 2025* (`LIPIcs` 345:50, `18` pp.):** polynomial growth, Hennie machines, lexicographic transductions — unrelated.
  - **Cuvelier–Morvan et al., `arXiv:2602.18238v2` (`33` pp., Oct. 2026):** homomorphism CSP dichotomies — unrelated.
- **Corollary 1 consistency check (*every countable injectively $\omega$-tree-automatic structure is tree-automatic*):**
  - `0` published proofs or counterexamples found across `2007–2026`.
  - **Finkel & Todorčević (`arXiv:1205.1775v1`, `11` pp., *Automatic Ordinals*):** proves the countable injectively $\omega$-tree-automatic **ordinals** are exactly those $< \omega^{\omega^\omega}$, matching Delhommé's tree-automatic ordinals (consistent with Corollary 1).
  - **Bárány, Kaiser, & Rubin (`arXiv:0802.2866v1`, *STACS 2008*, `12` pp.):** proves every countable $\omega$-automatic (**word**) structure is automatic (not $\omega$-tree-automatic).
  - **Bárány, Kaiser, & Rabinovich (*CSL 2009* / *FI 2010*, `10.3233/fi-2010-260`):** eliminates cardinality quantifiers in MLO over finitely branching trees; does not collapse countable injectively $\omega$-tree-automatic structures to tree-automatic.
  - **Finkel & Todorčević (`arXiv:1007.0822v1`, `26` pp.; `arXiv:1111.1504v1`, `20` pp.):** isomorphism complexity and $\omega^n$-automatic hierarchy — no counterexample to Corollary 1.

## 3. Citation APIs & `zbMATH`

| Source | Target | HTTP | Result |
| --- | --- | :---: | --- |
| Crossref | `10.2168/LMCS-3(2:4)2007` | `200` | `refby=23`, `upd_to=None`, `upd_by=None`, issued `2007-05-04` |
| OpenAlex single-work | `W2127749484` | `200` | `cb=79`, `retr=False`, `diamond` OA, `upd=2026-12-23T07:11:59.697180` |
| OpenAlex `cites:` | — | skipped | Known shared-IP daily `429` exhaustion |
| OpenCitations v2 | `10.2168/LMCS-3(2:4)2007` | `200` | **`26` citing works** — ALL `26/26` resolved via OA single-work/arXiv (OA PDFs scanned below) |
| Semantic Scholar | `DOI:10.2168/LMCS-3(2:4)2007` | **`429`** | Stopped immediately (no retry, `S2_ARX` skipped) |
| zbMATH Open (`curl -g`) | `Transforming structures by set interpretations` | `200` | **`Zbl 1128.03026`** (`year=2007`, `errata=None`) |
| Crossref / OA / OCv2 | `RR2012` `10.1109/lics.2012.65` | `200` | `CR refby=2`, `OA cb=4` (`retr=False`), `OCv2=3` (`2501.10270`, `APAL 2013` `10.1016/j.apal.2012.11.007`, `STACS 2013` `10.4230/LIPIcs.STACS.2013.562` — 2/3 scanned) |
| Crossref | `BKR09` / `FI 2010` | `200` | `10.1007/978-3-642-04027-6_11` (`refby=2`), `10.3233/fi-2010-260` (`refby=9`) |

## 4. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `0703039`: `0`; `colcombet`: `0`; `loding`: `1` own outclaim (`IIS-C-6516`); `set interpretation`: `3 open / 66 report` (noise); `omega-tree-automatic`: `4 report` (noise); `tree-automatic`: `4 open / 4 outclaim / 1 receipt / 17 report` (`IIS-O-7066` ordinals w/o addition) |
| `lefttosolve.com` | `200` | `?q=colcombet`: `1` (`nondeterministic-tree-index`); `?q=tree-automatic`: `2` (unrelated `mo-153204` etc.) |
| `hexagonmath.org` (live `6` sitemaps + snap `2216`) | `200` (`10,582` live URLs; `153,237` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`556` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `ZN_cl`: `4` noise; `ZN_ota`: `0` |
| Figshare (`POST /v2/articles/search`) | `200` | `FS_ota`: `4` biology noise; `FS_cl`: `0` |
| DataCite (`/dois`) | `200` | `DC_cl`: `1` (`cs/0703039`); `DC_ota`: `61` (`50` fetched, top 20 inspected: `AutStr`, `2205.09015` [scanned], `FSTTCS 2018.10`, unrelated) |
| HAL (`/search/`) | `200` | `HAL_cl`: `1` (`tel-01286343`); `HAL_ota`: `6` (known: `hal-00497724`, `hal-00638581`, `hal-00695443`, `hal-05056476`, `inria-00455744`, `hal-00192051`) |
| GitHub Issues Search | `200` | `GH_cl`: `15` software noise; `GH_ota`: `4` software noise |
| arXiv API (`export.arxiv.org`) | `200` | `ARX_ota`: `29` (key papers downloaded & scanned below); `ARX_si`: `35` (`2501.10270`, `2605.03928`, `1903.00728`, `cs/0703039v2` scanned below) |
| `tools/novelty_grep.py` | local snapshots | `0` target hits (`claims.md`: own `loding-fsttcs2009`/`2013`; `oa-recheck`: unrelated Colcombet papers) |
| Local catalogs (`palomar_179.xml`, `FMS`, `WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` target hits (`WATCHLIST.md` `2` hits are `Exploding-Sandpiles`) |

## 5. `search_web` Queries (`39` issued; `38` substantive, `1` echo)

1. `("injectively omega-tree-automatic" OR "injective omega-tree-automatic" OR "omega-tree-automatic") "tree-automatic" countable` — FT12 ordinals only
2. `"Colcombet" "Löding" "Transforming structures by set interpretations" ("countable" OR "WMSO" OR "weak" OR "finite sets" OR "open problem")` — cites open question verbatim
3. `("omega-tree-automatic" OR "ω-tree-automatic") ("countable" AND ("tree-automatic" OR "strictly" OR "equal" OR "coincide" OR "WMSO" OR "Büchi" OR "Rabin"))` — clean
4. `("Bárány" "Kaiser" "Rubin" OR "Kuske" "Liu" "Lohrey" OR "Hjorth" "Khoussainov" "Montalbán" "Nies") ("omega-tree-automatic" OR "tree-automatic" OR "set interpretation")` — clean
5. `("Finkel" "Todorčević" OR "Zaid" "Grädel" "Kaiser" "Pakusa" OR "Kartzow" OR "Blumensath") ("omega-tree-automatic" OR "ω-tree-automatic" OR "set interpretations" OR "WMSO")` — clean
6. `"is every countable" ("ω-tree-automatic" OR "omega-tree-automatic" OR "ω-automatic") "tree-automatic"` — clean (ordinals match; general case not refuted)
7. `"injectively ω-tree-automatic" OR "injectively omega-tree-automatic" OR "injective ω-tree-automatic"` — FT12 only
8. `"not tree-automatic" ("ω-tree-automatic" OR "omega-tree-automatic" OR "Rabin" OR "Muller" OR "Büchi")` — clean
9. `"Bárány" "Kaiser" "Rubin" ("tree-automatic" OR "trees" OR "branching" OR "omega-tree-automatic" OR "set interpretation")` — clean
10. `"Colcombet" "Löding" ("2008" OR "2009" OR "2010" OR "2011" OR "2012") ("set interpretations" OR "finite sets" OR "tree-automatic" OR "countable")` — CL07 only
11. `("ω-tree-automatic" OR "omega-tree-automatic") ("finite" OR "weak" OR "WMSO" OR "Büchi" OR "isomorphism" OR "Bojańczyk" OR "Toruńczyk" OR "Kuperberg" OR "Skrzypczak")` — WMSO+U unrelated
12. `"Bárány" "Kaiser" "Rubin" "every countable" ("ω-automatic" OR "omega-automatic" OR "automatic")` — STACS 2008 word case (`0802.2866`)
13. `"countable" ("ω-tree-automatic" OR "omega-tree-automatic") "not" "tree-automatic"` — clean
14. `"Finkel" "Todorcevic" ("1205.1775" OR "Automatic Ordinals") ("tree-automatic" OR "countable" OR "Colcombet")` — ordinals `< ω^{ω^ω}`
15. `"Kuske" "Lohrey" ("ω-tree-automatic" OR "omega-tree-automatic" OR "injectively" OR "countable") "tree-automatic"` — clean
16. `"Colcombet" "Löding" "Transforming structures by set interpretations" ("proved" OR "solved" OR "resolved" OR "answer" OR "open")` — clean
17. `"10.2168/LMCS-3(2:4)2007" OR "cs/0703039"` — clean
18. `"Interpretations in Trees with Countably Many Branches" Rabinovich Rubin LICS 2012` — surfaced `RR2012`
19. `"Automatic Structures: Twenty Years Later" Grädel LICS 2020 ("omega-tree" OR "ω-tree" OR "set interpretation" OR "Colcombet" OR "countable")` — survey (paywalled ACM)
20. `"Definability and Transformations for Cost Logics and Automatic Structures" Lang Löding Manuel 2014` — cost logics, distinct
21. `"The Caucal hierarchy: Interpretations in the (W)MSO+U logic" Parys 2021 ("set interpretation" OR "countable" OR "Colcombet")` — Caucal hierarchy, distinct
22. `"Tree-automatic scattered linear orders" Jain Khoussainov Schlicht Stephan 2016 ("omega-tree" OR "ω-tree" OR "Colcombet" OR "set interpretation")` — echo/empty return (disclosed)
23. `"Interpretations in Trees with Countably Many Branches" ("finitary" OR "finite sets" OR "Colcombet" OR "Löding" OR "injective" OR "pdf")` — `RR2012` details
24. `"Rabinovich" "Rubin" "Interpretations in Trees" site:tau.ac.il OR site:ista.ac.at OR site:arxiv.org OR site:hal.science OR pdf` — located `arise.or.at` direct OA PDF
25. `"Parys" "The Caucal hierarchy: Interpretations in the (W)MSO+U" site:mimuw.edu.pl OR site:arxiv.org pdf` — redirect only
26. `"Size and Computation of Injective Tree Automatic Presentations" Kuske Weidner pdf OR arxiv` — MFCS 2011 (paywalled Springer)
27. `"Automatic Structures: Twenty Years Later" Grädel site:rwth-aachen.de OR site:muni.cz OR site:arxiv.org pdf` — paywalled ACM
28. `"Rabinovich" "Rubin" "finite-set interpretable" OR "set-interpretable" "countable" "scattered tree" OR "trees"` — `RR2012`
29. `"Interpretations in Trees with Countably Many Branches" (journal OR "Logical Methods" OR "JSL" OR "Information and Computation" OR "2013" OR "2014" OR "2015" OR "2016" OR "2020" OR "2024")` — no journal version found
30. `"Rabinovich" "finite-set" "set-interpretation" ("countable" OR "Colcombet" OR "Löding") 2013..2026` — surfaced Rabinovich 2026 chains papers
31. `"finite set interpretation" ("MSO" OR "WMSO") "countable" "tree" ("equal" OR "coincide" OR "equivalent" OR "strictly" OR "counterexample")` — clean
32. `"Rabinovich" ("reparameterization" OR "reparametrization") ("set" OR "finite-set") ("tree" OR "trees" OR "chain" OR "chains") 2020..2026` — located `arXiv:2605.18248` & `LIPIcs.ICALP.2026.189`
33. `"Cardinality quantifiers in MLO over trees" Bárány Kaiser Rabinovich CSL 2009 ("injective" OR "countable" OR "tree-automatic" OR "finite set")` — cardinality quantifiers only
34. `"countable" "injectively" "ω-tree-automatic" "finite-set" OR "tree-automatic" ("Bárány" OR "Kaiser" OR "Rabinovich" OR "Rubin")` — clean
35. `"Interpretations in Trees with Countably Many Branches" ("Theorem" OR "cited by" OR "follow-up" OR "non-scattered" OR "tree-automatic")` — clean
36. `"Rabinovich" "countable" "finite-set" "rank(T) = ω" OR "rank(T) =" "scattered tree"` — clean
37. `"cardinality" "omega-tree-automatic" OR "ω-tree-automatic" ("boolean algebra" OR "linear order" OR "graph" OR "structure" OR "injectively")` — clean
38. `"Rabinovich" "Rubin" "Finite-set interpretations" "scattered" "10.1016/j.apal.2012.11.007" OR "10.4230/lipics.stacs.2013.562"` — clean
39. `"Bárány" "Kaiser" "Rabinovich" "2010" "Expressing Cardinality Quantifiers" "countable" "finite-set" OR "tree-automatic"` — clean

## 6. Full-Text `PDFKit` Scans (`23` Distinct Non-VoR OA PDFs, `0` SHA Overlap w/ VoR)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `ax_0802_2866_bkr.pdf` | 12 | 240,328 | 34,216 | 32,553 | `c43d74b9a13e60cdf4b4e578741e377144c5f5d2bb76f3f45034d61c7c455a87` |
| `ax_0809_3430_rubin.pdf` | 43 | 394,789 | 122,098 | 119,569 | `e5750c8e9dd798d3a047752ee6fd6e99f4cd8e96cf340637b4ca6e07e8a3d7d0` |
| `ax_0810_4998_kl.pdf` | 26 | 327,509 | 78,430 | 75,233 | `c7aa41cd71f29b9cd0ba5dd3b1b0127f818d9945fdac94d7f0db0ca9eb528363` |
| `ax_1007_0822_iso.pdf` | 26 | 244,466 | 58,302 | 56,678 | `5559322e0cdbc8a4b4ce5862ba9c5f7de36757cdd6d3e98587695bff2b9588c5` |
| `ax_1111_1504_hier.pdf` | 20 | 279,461 | 60,845 | 58,712 | `fe5b6013c54843caf6bd579072e4729b90cda39ddd0e2cbbf2db8dc19f138c93` |
| `ax_1201_5070_sl.pdf` | 19 | 272,834 | 44,768 | 41,848 | `39179ed1c7c56ab7f97f9b0732c0e341ab937c1c4c2f05f963ccc9542b9df92f` |
| `ax_1201_5495_wf.pdf` | 44 | 517,812 | 127,603 | 120,773 | `4c39b5a566b8069a8b65856201bafa59f0ef696349ecfb99f8a4d079d1481566` |
| `ax_1204_3048.pdf` | 20 | 306,300 | 49,246 | 46,367 | `640c7c1f27eda7df5bb2752fd811c81721d699792c8ff50b1d86f66e2492c522` |
| `ax_1205_1775_ft.pdf` | 11 | 141,853 | 24,630 | 23,863 | `41d3efd3ff143864dbd0b7e51df1d4e99467092c291bb0c44008fd19947eb91d` |
| `ax_1903_00728.pdf` | 19 | 627,746 | 62,215 | 58,411 | `d856ce0b7c00b239c1f969aaad0c92d5ad64d15b94974e6f84fcfa5ae68a8411` |
| `ax_2010_02340.pdf` | 20 | 293,860 | 53,806 | 50,933 | `6ec5d9366ff4c020a8dab1fddb048c8858ecb0b464f594308482b3fb0ac1ac08` |
| `ax_2205_09015.pdf` | 19 | 466,601 | 127,695 | 109,505 | `532ac66e61d9fdb4d9b9ce04cc52eda24e0eec208f4d4b3f532350616ebfd750` |
| `ax_2501_10270.pdf` | 60 | 696,981 | 186,412 | 172,185 | `4aeed30d3e6c4b289b46df57ad69f3a56c367dcd61e706f0491a36e451bac1f8` |
| `ax_2505_09963.pdf` | 17 | 560,301 | 104,280 | 101,084 | `b90595383fa090f5cffe23e6101e8a187deef31d7abcb6ae10f928c8986f9722` |
| `ax_2602_18238.pdf` | 33 | 1,037,682 | 98,671 | 95,548 | `2bfe1da53564563401e5fe5f9a7e067b8611422702ec4c41a27db139750173b9` |
| `ax_2605_03928.pdf` | 44 | 907,661 | 142,031 | 134,633 | `b3d8300bdf6ec3cce60289e398343928fb12d7548b0611d1da618b7277ed5e02` |
| `ax_2605_18248_rab26.pdf` | 17 | 540,542 | 37,440 | 36,502 | `ffb436ce0cf532377fb7a7c72252925fa93bee403a5141a29904d0e2ca071e9c` |
| `eptcs_96_18.pdf` | 9 | 97,736 | 30,386 | 29,554 | `76b7ad3518711568bc36024fa4c285999b1c130db879bd93a2d7347c75a436aa` |
| `lipics_icalp2026_176.pdf` | 15 | 1,645,557 | 50,116 | 48,786 | `eb74abd8f7eac059d190d82d8052bb748fde240a6c3f1f2502ce0d5bf72a12eb` |
| `lipics_icalp2026_189.pdf` | 20 | 826,699 | 54,698 | 53,423 | `8d5c9af6e4f5a518033d529c46970efcafa30d9834202d7aa2dfc0caadeda9e6` |
| `lipics_mfcs2025_50.pdf` | 18 | 1,023,643 | 64,256 | 62,307 | `4c8d144b5fc47899dfcdd75e29ea4dffcc2f8510b94d1f4f361cf7fd0f876d67` |
| `lipics_stacs2013_562.pdf` | 12 | 576,676 | 38,238 | 37,601 | `c13136c9b668b12ec3cfecac28a7dee04e3731c4f4c12ae4e5bac071a07e94b3` |
| `rr_lics2012.pdf` | 10 | 232,003 | 59,880 | 57,731 | `096f3e05c9d0ef512ed5fe7de013f8694cc4e75b7f14d9a8fc663c919ca4c41c` |
| **Total (`23` PDFs)** | **`534`** | **`12,259,040`** | **`1,710,262`** | **`1,623,799`** | — |

*(All `23` PDFs returned `0` resolving hits on Colcombet–Löding §2 p. 8 or counterexamples to Corollary 1; `rr_lics2012.pdf` explicitly leaves same-tree Problem 5.1 open.)*

## 7. Disclosed Residuals & Hygiene

- **Rate limits / server blocks (never bypassed):** `Semantic Scholar` `HTTP 429` (stopped immediately, `S2_ARX` skipped); `OpenAlex cites:` skipped (shared-IP daily `429`); `ACM` `10.1145/3434295` `HTTP 403`; `Springer` `10.1007/s00224-022-10085-w`, `10.1007/s00224-017-9769-6`, `10.1007/978-3-030-25540-4_27` `HTTP 503`; `ScienceDirect` (`Jain et al. 2016`, `Parys 2021`, `APAL 2013`) and `hal.science` HTML challenge shells not bypassed.
- **Paywalled / uninspected citers:** `Grädel LICS 2020` (`10.1145/3373718.3394734`), `Kuske–Weidner MFCS 2011` (`10.1007/978-3-642-22993-0_39`), `Lang–Löding–Manuel MFCS 2014` (`10.1007/978-3-662-44522-8_33`), `Parys` (`10.1007/978-3-030-13435-8_27`, `10.1016/j.ic.2021.104782`), `Hjorth et al. LICS 2008` (`10.1109/lics.2008.28`), `Csima–Khoussainov 2008`, `Rubin BSL 2008`, `Blumensath MLQ 2011`, `Lin–Rümmer 2021`, `Jain et al. TCS 2016`, `BKR09` (`FI 2010`), `eptcs.279.8` (not fetched).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), MathSciNet, Google Scholar; `DataCite` `DC_ota` tail (`20/61` inspected).
- **Unmodified:** `TARGET.md`, `verify.py`, and existing `notes/` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/cl07_g2` deleted after SHA verification.
- **Scope:** Novelty and VoR check only — does not audit `notes/pro-attack-audit-4.md` or `PROOF.md`.
