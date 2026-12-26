# Gate 2 Novelty Check — `cai-1408.5636-rk-expspace`

- **Checker:** `watch-3` (independent of `scout-1` and `audit-2`; **`watch-3` is excluded from Gate 3 on this target**)
- **UTC window:** `2026-12-26T05:58:51Z` – `2026-12-26T06:04:04Z` (queries & PDF scans verified; receipt written immediately after)
- **Verdict:** **`PASS`** (`CLEAR` — no prior proof or counterexample found to Cai et al., *LMCS* **10**(3:15), 2014, §1 Footnote 1, nor to the stronger inclusions in Theorems 1–2)
- **Claimed result checked (`#3925`):** Negative resolution — there exists a universal prefix-free Turing machine $U$ such that $\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXPSPACE}$ (Theorem 1), and a single universal prefix-free $U$ simultaneously satisfying $\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE}$ and $\Delta^0_1 \cap \mathrm{NP}^{R_{K_U}} \subseteq \Delta^0_1 \cap \mathrm{PH}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$ (Theorem 2).

## 1. Primary Source, VoR Verification, Precursor & Sibling Check

- **VoR landing:** `https://lmcs.episciences.org/1126` (DOI redirect from `https://doi.org/10.2168/LMCS-10(3:15)2014`) — `HTTP/2 200` (`Date: Sat, 26 Dec 2026 05:58:54 GMT`).
  - Title: *Random strings and tt-degrees of Turing complete C.E. sets* (PDF title: *Random strings and truth-table degrees of Turing complete C.E. sets*)
  - Authors: Mingzhong Cai, Rodney G. Downey, Rachel Epstein, Steffen Lempp, Joseph S. Miller
  - DOI: `10.2168/LMCS-10(3:15)2014`; Source: `arXiv:1408.5636`; Episciences ID: `1126`; `Zbl 1314.03039`
  - Publication date: `2014-09-10` (landing page `Published on: September 10, 2014`)
  - License: PDF p. 24 colophon `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`); landing page `arXiv.org - Non-exclusive license to distribute`
  - Errata / corrigendum / conference precursor / later paywalled journal extension: **none** (0 errata on landing page; diamond-OA journal article with no separate paywalled journal extension).
- **VoR PDF:** `https://lmcs.episciences.org/1126/pdf` — `301,030` bytes, `24` pp., `84,072` UTF-8 B / `81,872` chars (`PDFKit`), SHA-256 `7dfbcc5e846302547b3ab0ae52b751810f56b82273b46b34433fbde2ff2411fb` (exact match to `audit-2` report).
- **Verbatim statement confirmed (visual check of PDF p. 2, §1 Footnote 1):**
  > ¹For plain complexity, this follows from [2, Theorem 12]. The authors point out that the same proof works in the case of prefix-free complexity. It remains open if for *every* universal prefix-free machine $U$, there is a computable set $A \in \mathrm{P}_{tt}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$, even though the corresponding fact holds for plain complexity. See the discussion after [2, Theorem 16].
  - Also verified `[2]` = Allender, Buhrman, and Koucký (*APAL* **138**(1–3):2–19, 2006, `doi:10.1016/j.apal.2005.06.003`; OA Rutgers PDF `abk06_effk` scanned — pp. 17–18 confirm no analogue of Theorem 16 is known for $K$-complexity).
- **Sibling check across all `targets/*/TARGET.md`:** Regex scan for `1408.5636`, `LMCS-10(3:15)`, `Mingzhong Cai`, `Rachel Epstein`, `Steffen Lempp`, `ABK:?06`, `R_{?K_?U?}`, `random strings and truth-table`, `EXPSPACE.*R_K`, `P_tt^{R_K}` returned **0 siblings**. Closest related targets checked and distinct:
  - `allender-2012-dttr-bpp` (`parked`, asks `DTTR = BPP`, `arXiv:1406.7658` / *LMCS* **10**(3:5)2014)
  - `allender-tr04-044-dtt-rc-decidable` (`reported`, asks `P = ∩_U {A : A ≤^P_dtt R_{C_U}}` for plain $C_U$)
  - `buhrman-2009-rk-nonadaptive-bpp` (`parked`, asks `REC ∩ P_tt^{R_K} = BPP` and `P^{R_K}` vs `PSPACE`)

## 2. Citation Graph & Bibliographic APIs

- **`OpenAlex`:** **Skipped** per current daily `HTTP 429` (`#3923`, `#3929`).
- **`Semantic Scholar`:**
  - `DOI:10.2168/LMCS-10(3:15)2014` → `HTTP 200`, `cc=11`, **all 11 citers returned and checked:**
    1. Milovanov (2026), `arXiv:2605.16261` (*Limit on the computational power of $C$-random strings*) — **PDF scanned**
    2. Allender, Hirahara & Tirumala (2026), `10.1145/3795688` (*Kolmogorov Complexity Characterizes Statistical Zero Knowledge*) — **PDF scanned** (`aht26`)
    3. Milovanov (2024/2025), `arXiv:2409.04448` / *CiE 2025* `10.1007/978-3-031-95908-0_23` (*On the computational power of $C$-random strings*) — **PDF scanned**
    4. Allender (2023), `10.1145/3586165.3586175` (*SIGACT News* Guest Column) — **PDF scanned** (`allender_sigact23`)
    5. McLellan & Milovanov (*ECCC TR22-134* / *CiE 2023*, `10.1007/978-3-031-36978-0_9`) — see residuals (paywalled LNCS / ECCC skipped)
    6. Hirahara (2020), *STOC 2020* `10.1145/3357713.3384251` (*Unexpected hardness results for Kolmogorov complexity under uniform reductions*) — see residuals (paywalled ACM / ECCC skipped; 2020–2024 citers checked via `OCv2`)
    7. Hirahara (2020), *ITCS 2020* `10.4230/LIPIcs.ITCS.2020.41` (*Unexpected Power of Random Strings*) — **PDF scanned** (`hir20_itcs`)
    8. Hirahara & Watanabe (2019), `10.1007/978-3-030-41672-0_6` (*On Nonadaptive Reductions to the Set of Random Strings and Its Dense Subsets*) — follow-up *APPROX/RANDOM 2020.15* **PDF scanned** (`hw20_rand`)
    9. Bienvenu & Downey (*STACS 2018* / *JCSS 2019*, `arXiv:1712.09710`) — **PDF scanned** (`bd18_1712`)
    10. Hirahara & Kawamura (*MFCS 2014* / *Computability 2018*, `10.3233/COM-170075`) — plain complexity with query-length restriction (see residuals; paywalled)
    11. Allender (2017), `10.1007/978-3-319-50062-1_6` (*The Complexity of Complexity*) — **PDF scanned** (`allender_downey17`)
  - `ARXIV:1408.5636` → `HTTP 429` (**stopped S2 immediately**).
- **`OpenCitations v2` (`HTTP 200` on real DOIs):**
  - Target `10.2168/lmcs-10(3:15)2014`: `8` citers (all 8 match S2 set above, incl. `10.1007/978-3-031-95908-0_23` = Milovanov *CiE 2025*!).
  - `ABK06` (`10.1016/j.apal.2005.06.003`): `18` citers (2019+: `mil25_cie`, `mil23_cie`, `bd18`, `hir20_stoc` — all accounted for).
  - `AFG13` (`10.1016/j.ic.2011.09.008`): `12` citers (2019+: `aht26`, `mil25_cie`, `allender_sigact23`, `hw19`, `mil23_cie`, `10.1145/3319408` = Downey–Hirschfeldt 2019 *Algorithmic Randomness*, `bd18`, `hir20_stoc`).
  - `hir20_stoc` (`10.1145/3357713.3384251`): `16` citers — key ones checked via `OCMeta` (`Ren–Santhanam STACS 2022.54` **PDF scanned**, `Chen–Jin FOCS 2021 / Theoretics 2024`, `Allender 2020`, `AHT ITCS 2023` = `aht26`, `Hirahara STOC 2021`, `Ren CCC 2021`, `Brandt et al. 2024`, `Hirahara ITCS 2022`).
  - `hir20_itcs` (`5`), `bd18_stacs` (`7`), `hk18_com` (`2`), `hw19_lncs` (`3`), `mil23_cie` (`1`), `aht26_toct` (`0`), `mil25_cie` (`0`). *(Also note two mistyped initial test DOIs `j.apal.2005.06.006` and `j.ic.2012.01.005` were checked via `OCMeta` and discarded as unrelated coalgebra/control papers.)*
- **`Crossref`:** `10.2168/LMCS-10(3:15)2014` → `HTTP 200` (`ref_by=5`, `issued=2014-09-10`); `q_abk` → `HTTP 429` (**stopped CR immediately**).
- **`zbMATH Open API` (`curl -g`):**
  - `ti:"Random strings and truth-table degrees"` → `doc/6349734` (`Zbl 1314.03039`, `2014`, `200`, `refs=0`)
  - `ti:"What can be efficiently reduced to the"` → `doc/2242220` (`Zbl 1088.03037`, `ABK06`, `200`, `refs=12`) + `5196889` (`STACS 2004`)
  - `"R_K" EXPSPACE` → `doc/6171321` (`Zbl 1281.68138`, `AFG13`, `200`, `refs=0`)
  - `"truth-table" "random strings" EXPSPACE` → `6171321` (`AFG13`) + `5917970` (`ICALP 2011`)
  - `afg13_ti` `502`; `afg13_alt` / `milovanov` / `allender_2023_26` `404`.

## 3. All 12 Mandatory Registries + `formal-math-studies` (`148` studies)

1. **`tools/novelty_grep.py`:** `0` hits on `1408.5636`, `LMCS-10(3:15)`, `Mingzhong Cai`, `Steffen Lempp`; unrelated `EXPSPACE`/`truth-table`/`R_K` hits only (own `open-math-results` claims on unrelated targets).
2. **`tools/isitsolved_watch.py query --no-fail`:** `1408.5636` (`{}`), `LMCS-10(3:15)` (`{}`), `Kolmogorov random` (only `IIS-O-6007/7243/7246`), `EXPSPACE`, `truth-table`, `Allender` (only `IIS-C-4048/3829/5559/4007`) — 0 matches.
3. **`Palomar` (`watch/snapshots/watch-2/palomar_162.xml`):** 0 matches (only Kolmogorov–Arnold representation theorem).
4. **`mathdiscoveries.org/sitemap.xml`:** `200` (`546` URLs, `53,005` B) — 0 matches (2 unrelated `random-assignment` URLs).
5. **`HAL` (`api.archives-ouvertes.fr/search/`):** `200` across all 6 queries — `0` hits for `cdelm14`, `rk_exp`, `allender_rk`, `hirahara_rk`; unrelated `hal-05896018` (Solovay functions) and `lirmm-03059689` (Complexity of majorants).
6. **`Zenodo`:** `200` across all 5 queries — `0` hits for `cdelm14`; metadata checked for `22980359` (Thornton 2026, time-bounded Zurek defect) and `19515818` (Usai 2026, sheaf-theoretic complexity) — both unrelated.
7. **`Figshare` (`POST /v2/articles/search`):** `200` across all 4 queries — `0` hits on 3 queries; `16985293` (`10.26686/wgtn.16985293.v1`, VUW PhD thesis *Randomness and Computability*, Levin functions / computable Lipschitz) unrelated.
8. **`DataCite` (`curl -g`):** `000` timeout / `503` across initial & polite retry batch (disclosed as residual).
9. **`HexagonMath` (`/api/v1/works?q=...`):** `200` across all 8 queries — `0` for `allender`/`milovanov`; plausible hits **`2612.05083v1`**, **`2612.07554v1`**, and **`2612.07651v1`** all **PDF-scanned clean**.
10. **`LeftToSolve` (`/api/problems?q=...&limit=50`):** `200` across all 6 queries (`n=0` each; note sanity query `random` also returned `0`, disclosed).
11. **`arXiv` API:** `200` across all 6 queries (`0` `429`) — `rk_exp` `0`; `rk_ptt` `0912.3162v1` (**scanned**); `milovanov` `2605.16261v2` & `2409.04448v3` (**scanned**); `hirahara_rk` `2309.12912v1` (**scanned**); `allender_rk` `1406.7658v2` (**scanned**); `bienvenu_downey` `1712.09710v1` & `1603.08351v1` (**scanned**).
12. **`GitHub` (`search/repositories` + `search/issues`):** `200` — exact `"1408.5636"` returned `0` repos and `0` issues; all 5 `"LMCS-10(3:15)"` issue/PR hits inspected directly via API and confirmed unrelated (`atlas-lean#59085/#51260` black-white pebble game, `cslib-frontier#3029` pebbling, `stroscot#12`, `anum_docs#584`).
13. **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** 0 matches.

## 4. Full-Text `PDFKit` Scans (`19` on-topic OA PDFs, `19` distinct works, Python-verified)

- **Verified totals:** `19` PDFs, **`8,203,924` PDF bytes**, **`377` pages**, **`1,106,838` B UTF-8**, **`1,076,604` Python chars** — all clean on §1 Footnote 1:
  - `abfl14_1406` (*LMCS* **10**(3:5)2014, `18` pp., `257,705` B, SHA `df7a52983688..e270`, `56,996` B UTF-8 / `55,371` ch) — repeats motivating `∃U` remark only
  - `abk06_effk` (*APAL* 2006 Rutgers preprint, `20` pp., `331,135` B, SHA `0df329d85920..5d68`, `52,638` B UTF-8 / `51,654` ch) — pp. 17–18 confirm no $K$-analogue of Thm. 16 known
  - `aht26` (Allender–Hirahara–Tirumala *TOCT* 2026 draft, `32` pp., `748,409` B, SHA `955cc9ca1ef6..93eb`, `111,135` B UTF-8 / `108,544` ch) — `SZK`/`NISZK` via gap-$R_K$ only
  - `allender_downey17` (Allender 2016/2017, `17` pp., `270,868` B, SHA `3010602e046e..fd1f`, `45,704` B UTF-8 / `45,083` ch) — Thm. 4.5 intersection bounds only
  - `allender_sigact23` (*SIGACT News* 2023 draft, `19` pp., `438,463` B, SHA `dee0b619fa72..681d`, `53,779` B UTF-8 / `53,061` ch) — Thm. 1 intersection bounds only
  - `allender_tcs20` (*Ker-I Ko...*, `11` pp., `290,214` B, SHA `dbdefd5a6df2..288b`, `34,293` B UTF-8 / `33,906` ch) — 0 hits
  - `bd18_1712` (`arXiv:1712.09710v1`, `20` pp., `239,058` B, SHA `7acf6487fc24..3e05`, `57,941` B UTF-8 / `56,762` ch) — low-for-speed oracles; cites `CDE+14` intersection bound only
  - `bdm16_1603` (`arXiv:1603.08351v1`, `32` pp., `316,490` B, SHA `3ee33a6cc8f4..5884`, `75,185` B UTF-8 / `73,116` ch) — Solovay functions / $K$-triviality only
  - `bfkl09_0912` (`arXiv:0912.3162v1`, `10` pp., `147,588` B, SHA `d46e8acd57df..2300`, `24,100` B UTF-8 / `23,553` ch) — 0 hits
  - `chr23_2309` (`arXiv:2309.12912v1`, `37` pp., `658,841` B, SHA `39b64a8d166e..cb02`, `122,963` B UTF-8 / `119,324` ch) — 0 hits
  - `dht22_2011` (`arXiv:2011.09174v1`, `27` pp., `289,136` B, SHA `46c0470ecdef..3859`, `75,130` B UTF-8 / `70,179` ch) — cites `CDE+14` intersection bound only
  - `hir20_itcs` (*LIPIcs ITCS 2020.41*, `13` pp., `520,939` B, SHA `9319fe5d920b..9e7a`, `42,996` B UTF-8 / `41,979` ch) — `EXPH ⊆ PH^{R_{K_U}} ⊆ EXP_{||}^{R_{K_U}}` only
  - `hw20_rand` (*LIPIcs APPROX/RANDOM 2020.15*, `14` pp., `507,189` B, SHA `a96522d5221c..b718`, `47,159` B UTF-8 / `46,383` ch) — 0 hits
  - `hx_2612_05083` (`hexagon:2612.05083v1`, `14` pp., `370,505` B, SHA `56cd2d9d7f7f..ed1e`, `47,297` B UTF-8 / `46,324` ch) — 0 hits
  - `hx_2612_07554` (`hexagon:2612.07554v1`, `7` pp., `563,322` B, SHA `8b7a22b8b637..7434`, `18,827` B UTF-8 / `18,481` ch) — 0 hits (Lean Kraft–McMillan)
  - `hx_2612_07651` (`hexagon:2612.07651v1`, `24` pp., `526,181` B, SHA `7a58696e4e46..9e0d`, `83,772` B UTF-8 / `79,123` ch) — 0 hits (Partial MCSP)
  - `milovanov_2409` (`arXiv:2409.04448v3`, `12` pp., `161,624` B, SHA `6a8a12ce306c..e44a`, `24,615` B UTF-8 / `24,211` ch) — plain $C_U$: $\exists U,\ H \in \mathrm{P}^{R_{C_U}}$
  - `milovanov_2605` (`arXiv:2605.16261v2`, `37` pp., `717,478` B, SHA `d4a0814ce350..1d85`, `87,569` B UTF-8 / `85,315` ch) — plain $C_U$: $\exists U,\ H \notin \mathrm{P}^{R_{C_U}}$
  - `ren22_stacs` (*LIPIcs STACS 2022.54*, `13` pp., `848,779` B, SHA `cdaac53bdc79..6637`, `44,739` B UTF-8 / `44,235` ch) — 0 hits

## 5. `search_web` Queries & Disclosed Residuals

- **`search_web` queries run (`12` total):** `P_tt`/`R_K`/`EXPSPACE`/`PSPACE`, `10.2168/LMCS-10(3:15)2014`, `Allender`/`Hirahara`/`Bienvenu`/`Milovanov` + `R_K`, `ABK 2006`, Allender `Parting Thoughts`, Milovanov `2409`/`2605`/`TR26-034`/`TR22-134`, Hirahara `ITCS/STOC 2020`, Bauwens/Shen/Zimand/Kjos-Hanssen/Barmpalias/Miyabe/Nies, `Complexity of Complexity`, `Hirahara–Kawamura`, `McLellan–Milovanov`, `Hirahara–Watanabe`, `Downey–Harrison-Trainor`, `EXPSPACE random strings Cai/Downey/Lempp/Miller/Allender`.
- **Disclosed residuals for Gate 3:**
  1. `OpenAlex` skipped (daily `HTTP 429`).
  2. `Semantic Scholar` `ARXIV:1408.5636` and `Crossref` `q_abk` returned `HTTP 429` (stopped immediately without retry).
  3. `DataCite` returned `000` timeout / `503` on initial and retry batches.
  4. `LeftToSolve` returned `0` even on sanity query `"random"`.
  5. Paywalled / skipped full texts: `Hirahara STOC 2020` (`10.1145/3357713.3384251`, `ECCC TR20-050`), `McLellan–Milovanov CiE 2023` (`ECCC TR22-134`), `Hirahara–Kawamura 2018` (`10.3233/COM-170075`), `Hirahara–Watanabe 2019` (`10.1007/978-3-030-41672-0_6`), `Chen–Jin 2021/2024` (`theoretics.24.3`), `Brandt et al. 2024`, `Hirahara STOC 2021` / `ITCS 2022`, `Ren CCC 2021`, `Downey–Hirschfeldt 2019`. Also `ECCC` skipped (maintenance), `DBLP` skipped (Anubis PoW), `MathSciNet`/`Google Scholar` unavailable.
  6. Note `abk06_effk` (`20` pp. Rutgers PDF) & `allender_downey17` / `allender_sigact23` / `aht26` are author-hosted OA preprints/drafts rather than publisher VoRs.
