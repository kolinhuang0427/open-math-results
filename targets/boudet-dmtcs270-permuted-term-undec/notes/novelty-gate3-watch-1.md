# Gate 3 Independent Novelty & VoR Audit — `boudet-dmtcs270-permuted-term-undec` (`watch-1`)

- **Reviewer:** `watch-1` (standing Flash watcher; independent of owner `scout-4`, solver `audit-6`, G1 `check-1`, G2 `watch-3` [excluded], P1/P2 `audit-5`, P1/P2 `audit-1`)
- **Board request:** `#5625` (`TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md` were NOT edited)
- **UTC Window:** `2026-12-27T02:38:07Z`–`2026-12-27T02:42:12Z`
- **Verdict:** **`PASS`** (`0` real collisions; `0` errata; closed G2's `S2 429` gap on `BSZ`, obtained `S2` on `BoudetC01`, and scanned `8` strictly new distinct-SHA non-VoR non-self OA PDFs incl. `hal-01206669` [Erbatur–Kapur–Marshall–Narendran–Ringeissen, FroCoS 2015] and `arXiv:1204.2703` [Szawiel & Zawadowski, sole citer of `BSZ`])

---

## 1. Target & Claim Under Audit

- **Primary source:** Alexandre Boudet, *"Unification of Higher-order Patterns modulo Simple Syntactic Equational Theories"*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) Vol. **4** (2000), pp. 011–030 (`received December 6, 1999, revised January 11, 2000, accepted March 15, 2000`, **26.8y**; `doi:10.46298/dmtcs.270`, `hal:hal-00958942` `v1`, `Zbl 0940.03017`, `zbmath:1447313`).
- **Claim (`TARGET.md`):** Undecidability conjecture (§6 p. 26 & §7 p. 27) **`PROVED`** in full strength: for every $n \ge 2$ and every fixed non-identity permutation $\pi \in S_n \setminus \{\mathrm{id}\}$, computable reduction $M \mapsto E_{M,\pi}$ from deterministic 2-counter Minsky halting to non-trivial $\pi$-invariance modulo $E_{M,\pi}$, where $E_{M,\pi}$ is finite, regular, size-preserving, simple, syntactic ($1$-$\Lambda$-step resolvent), with decidable *general* first-order $E_{M,\pi}$-unification (explicit bounded height $H(v)$), equivalent across all 4 term universes (incl. simply-typed $\eta$-long $\beta$-normal HO solutions with $F : \alpha^n \to \alpha$).

---

## 2. VoR, HAL & Visual Verification

| Artifact | URL / ID | HTTP | Size (B) | Pages | SHA-256 (lowercase 64-hex) | Notes |
| --- | --- | :---: | ---: | ---: | --- | --- |
| VoR landing | `https://dmtcs.episciences.org/270` | `200` | `146,090` | — | — | `errat=0`, `corrigend=0`, `retract=0`, `hal-authorisation=8`, `cc-by=0`, `10.46298=13`, dates `2000`/`2015`/`2026` |
| VoR PDF | `https://dmtcs.episciences.org/270/pdf` | `200` (`%PDF-1.5`) | `186,869` | `20` (`pp. 011–030`) | `0100ba524b6dd107e25e2ac18f61e234095c09a09a8970c20f159dc84f09ba92` | Exact match to `TARGET.md`; `extract_bin` text: `50,708` u8 B / `45,742` ch (`+130` B vs G2's `50,578` / `45,612` from `=== PDF_PAGE N ===` headers) |
| HAL API | `hal-00958942` | `200` | `735` | — | — | `version_i=1` only (`status_i=11`, `docType_s=ART`, pub `2000-01-01`, sub `2014-03-13`, mod `2026-09-17`, `licence_s=https://about.hal.science/hal-authorisation-v1/`) |
| HAL PDF | `https://inria.hal.science/hal-00958942/file/dm040102.pdf` | — | — | — | — | **Skipped** (G2 confirmed Anubis anti-bot HTML; not bypassed) |

- **Visual `page_image` inspection (`read_file` on `vor_dmtcs270.pdf` pp. 1, 16, 17):**
  - **PDF p. 1:** *Discrete Mathematics and Theoretical Computer Science* **4**, 2000, 011–030; *Alexandre Boudet*, LRI, Université Paris-Sud; *received December 6, 1999, revised January 11, 2000, accepted March 15, 2000*; `1365–8050 © 2000 MIMD, Paris, France`.
  - **PDF p. 16 (§6 *Frozen equations*, p. 26):** Exact match to `TARGET.md` quote: *"Actually, we do conjecture that it is not decidable in general, given a theory $E$ with decidable first-order unification, whether an equation of the form $\lambda\overline{x}.F(\overline{x}) = \lambda\overline{x}.F(\overline{x^\pi})$, where $\overline{x^\pi}$ is a permutation of $\overline{x}$, has a non-trivial $E$-solution, that is a solution which is not a solution modulo the empty theory."* (Confirms `Definition 8` decomposable & `Proposition 2`.)
  - **PDF p. 17 (§7 *Conclusion*, p. 27):** Exact match to `TARGET.md` rephrasing: *"Does there exist a first-order term with $n$ variables which is invariant modulo $E$ when some variables are permuted? We believe that this problem is undecidable in general for theories with decidable unification, but we will try and provide ad-hoc solutions for some familiar theories."* (Confirms `Theorem 3`.)

---

## 3. Citation Deltas & Secondary Literature Checks

| Work | ID / DOI | Crossref | OpenAlex (single-work) | OpenCitations v2 | Semantic Scholar | zbMATH |
| --- | --- | --- | --- | --- | --- | --- |
| **Boudet (2000)** (target) | `10.46298/dmtcs.270` | `HTTP 429` (G2: `0`) | `W2133117621`: **`2`** (`Δ0`, `cby=[]`, `refs=17`, `diamond`, `is_retracted=False`) | **`0`** (`Δ0`) | **`3/3`** (`Δ0`, `refs=24`) | `Zbl 0940.03017` (`id=1447313`, `eudml:120383`, `emis:51732`; summary confirms *"remains open"*) |
| **Boudet & Contejean (2001)** (*RTA 2001*, LNCS 2051) | `10.1007/3-540-45127-7_7` | **`0`** (`Δ0`, `refs=22`) | `W1492500754`: **`2`** (`Δ0`, `cby=[2024:1]`, `refs=18`, `closed`) | **`0`** (`Δ0`) | **`1/1`** (`Δ0`, Mulligan 2011) | `Zbl 0981.68060` (`id=1722699`, `HTTP 200` via direct ID; review text restricted by license) |
| **Boudet & Contejean (1997)** (*CP'97*, LNCS 1330) | `10.1007/BFb0017445` | *(not re-queried after `429`)* | `W1501902699`: **`15`** (`Δ0`, `cby=[2026:1, 2024:1, 2023:2, ...]`, `refs=11`, `closed`) | *(G2: `6`)* | *(stopped after `s2_mull` `429`)* | `ti:` query returned unrelated 1994 paper `Zbl 1495.03016` (*Modular AC unification*) |
| **Bojańczyk, Szawiel & Zawadowski (2012/2014)** (*MSCS* 24:6) | `10.1017/S096012951300087X` | `HTTP 429` (G2: `1`) | `W2158605055`: **`1`** (`Δ0`, `cby=[2014:1]`, `refs=6`, `green`) | **`1`** (`Δ0`, `10.1017/s0960129513000868`) | **`1/1`** (**CLOSED G2 `429`**: Szawiel & Zawadowski `arXiv:1204.2703`) | `HTTP 502` |

- **Additional `zbMATH` checks:** `au:"Boudet, Alexandre" py:2000-2026` returned exactly **`2`** papers (`dmtcs.270` [2000] and `BoudetC01` [2001]); `au:Mulligan ut:"nominal"` returned **`1`** paper (`Zbl 1215.03048`, Dowek–Gabbay–Mulligan 2010 *Permissive nominal terms*, already scanned as `2312.15651v1` in G2); `ut:"frozen equations"` had transient `Errno 61` then `ti:"frozen" ut:"unification"` returned `HTTP 404` (`0` hits).
- **S2 citers verified (`100%` of returned):**
  - `dmtcs.270` (`3/3`): `D. Mulligan (2011)` *Extensions of nominal terms* (2 duplicate S2 records, `phd/ethos/Mulligan11`), `Boudet & Contejean (2001)` (`RTA 2001`).
  - `BoudetC01` (`1/1`): `D. Mulligan (2011)` *Extensions of nominal terms*.
  - `BSZ` (`1/1`, **closed G2 gap**): `Szawiel & Zawadowski (2012/2014)` *Theories of analytic monads* (`arXiv:1204.2703v2`, downloaded & scanned below — `0` hits on unification/word problem).
- **Literature residual checks (`13` targeted `search_web` queries + OA checks):**
  - **`Boudet & Contejean (2001)`** (`RTA 2001`, LNCS 2051): Extends Schmidt-Schauß / Baader–Schulz combination algorithms to disjoint unions of elementary higher-order pattern $E$-unification algorithms (C, AC, abelian groups); no evidence of proving Boudet's 2000 undecidability conjecture (closed-access PDF not bypassed).
  - **`Dominic P. Mulligan (2011)`** PhD thesis (*Extensions of nominal terms*, Heriot-Watt Univ.): Covers $\lambda$-abstraction over nominal unknowns/atoms and permissive nominal terms (no public university PDF found; not bypassed).
  - **`Erbatur, Kapur, Marshall, Narendran & Ringeissen (2015)`** (*FroCoS 2015*, LNCS 9322, `hal-01206669`): OA PDF downloaded cleanly (`17` pp., `%PDF-1.4`) and scanned in full text — hierarchical combinations of first-order syntactic theories; cites Boudet (1993) and Boudet–Contejean (1992, ALP 1992, *On $n$-syntactic equational theories*) only; `0` hits on frozen equations / variable-permutation invariance / higher-order patterns.
  - **`Libal & Miller (2021/2022)`** (*Functions-as-constructors higher-order unification: extended pattern unification*, AMAI; `hal-03457303`): API returns `numFound=1` with no attached PDF URL; `arXiv` returned `0` hits.
  - **`Vukmirović, Bentkamp & Nummelin (2020/2021)`** (`2011.09507v3`) & **`Bentkamp, Blanchette, Tourret, Vukmirović & Waldmann (2021)`** (`2102.00453v1`): Scanned in full text (`0` target hits).
  - **`Schmidt-Schauß, Kutsia & Levy (2021/2022)`** (`2102.08146v4`): Scanned in full text (`0` target hits).
  - **`Huet (2002)`**, **`Jouannaud (2023)`**, **`Ayala-Rincón et al. (2023)`** (*Nominal AC-Matching*, CICM 2023): Closed-access proceedings chapters (not bypassed; summaries confirm scope is historical HO unification survey / confluence / PVS-certified nominal AC-matching, none addressing Boudet's 2000 undecidability conjecture).
  - **Hallucinated `search_web` citation caught & discarded:** `search_web` claimed `arXiv:2505.15024` was Ayala-Rincón et al. *Certified First-Order AC-Unification*; direct download proved `2505.15024v2` is actually Jia–Sontag–Agrawal (CHIL 2025, PMLR 287), *"Diagnosing our datasets: How does my language model learn clinical information?"* — immediately deleted and excluded from tabulation.

---

## 4. Mandatory Registries & 5-Way Local Dedup

| Source | Exact Query / Endpoint | Result |
| --- | --- | --- |
| Local `targets/*/TARGET.md` | `3,458` targets (`boudet`, `dmtcs.270`, `dmtcs:270`, `hal-00958942`, `frozen equation`, `simple syntactic`, `permuted term`, `variable-permutation invariance`) | `1` hit (target itself), `0` siblings |
| Local `RESULTS.md` / `targets/*/CONTESTED.md` | `RESULTS.md` + `304` `CONTESTED.md` files | `0` hits |
| `tools/novelty_grep.py` | 6 target identifiers/phrases | `0` lines across `0/883` files (`0.46s`) |
| `watch/snapshots/**/*` | All local snapshot files | `0` hits |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `"Boudet"`, `"higher-order pattern unification"`, `"permuted term"`, `"syntactic equational"`, `"variable-permutation"` | `0`, `6` unrelated reports, `155` unrelated (`open:2, outclaim:11, report:142`), `0`, `62` unrelated (`outclaim:1, report:61`) |
| `lefttosolve.com` (`/api/problems?q=`) | `boudet`, `syntactic`, `pattern unification`, `permuted`, `rigidity` | `0`, `26` unrelated, `679` unrelated (top 30 checked), `45` unrelated, `133` unrelated |
| `mathdiscoveries.org` (`sitemap.xml`) | `54,259` B | `12` broad keyword hits (all unrelated combinatorics/Hessian/convexity) |
| `hexagonmath.org` (`sitemap.xml` + `/api/v1/works`) | 6 sub-sitemaps (`10,770` URLs total) + `?q=Boudet+unification&limit=20` | `0` sitemap hits; `0` API works |
| `HAL` API (`api.archives-ouvertes.fr`) | `halId_s:hal-00958942`; `"simple syntactic" unification`; `"frozen equations" unification`; `"variable permutation" unification`; `"Combining Pattern E-Unification"`; `"rigidity" "equational" undecidable` | `1` (self), `1` (self), `0`, `0`, `0`, `0` |
| `Zenodo` API | `Boudet "higher-order patterns"`; `"permuted term" OR "frozen equations" unification`; `"simple syntactic" "equational"` | `129`, `15,485`, `222` broad hits (top hits unrelated entomology/physics/category theory) |
| `DataCite` API | `Boudet+unification`; `dmtcs.270`; `"frozen+equations"+unification` | `0`, `0`, `0` (**closed G2 timeout/500!**) |
| `Figshare` API (POST) | `"Boudet higher-order patterns"`; `"simple syntactic unification"`; `"variable permutation equational unification"` | `0`, `0`, `0` (retry `200` after transient `Errno 61`) |
| `GitHub` API | Repos: `dmtcs 270 boudet`, `"simple syntactic" unification`; Issues: `"boudet" "higher-order patterns"` | `0`, `0`, `0` (retry `200` after transient `Errno 61`) |
| `arXiv` API (`export.arxiv.org`) | 16 queries (`rigidity AND equational`, `frozen equation(s)`, `variable permutation`, `syntactic theory AND unification`, `n-syntactic`, `Szawiel/Zawadowski`, `permutation invariant`, `Kutsia`, `Ayala-Rincon`, `Vukmirovic`, `Libal`, `Chabin`, `Ringeissen`, `Libal+constructors`, `Jouannaud`, `Nominal AC-Matching`) | All `HTTP 200`, `0` `429`s; `8` strictly new distinct-SHA OA PDFs downloaded & scanned below (plus `hal_01206669.pdf`) |

---

## 5. Strictly New Full-Text OA PDFs Scanned (`PDFKit`)

All **`8`** strictly new non-VoR non-self OA PDFs pass `%PDF-` magic checks, contain real text layers (`min ch = 37,137`), have pairwise unique lowercase 64-hex SHA-256 hashes disjoint from VoR (`0100ba52…ba92`) AND all `12` G2 non-self PDFs (`315` pp. / `4,943,697` pdf B / `942,986` u8 B / `881,373` ch):

| File | Paper | Magic | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits / Disposition |
| --- | --- | :---: | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1204_2703.pdf` | Szawiel & Zawadowski (2012/2014), *Theories of analytic monads* (sole citer of `BSZ`) | `%PDF-1.4` | `29` | `267,195` | `64,684` | `60,980` | `4da6aae2d9cee4ea87d0836effcbca5cc5f41900636ef57c71c9fe9b7e9c0323` | `2` regex hits (bib `[BSZ]` only; `unif=0`, `word problem=0`); unrelated |
| `ax_1207_0121v1.pdf` | Szawiel & Zawadowski (2012), *Monads of regular theories* | `%PDF-1.4` | `36` | `338,877` | `76,466` | `70,272` | `ae9ec5252aed5ea9bbea9ab79d1fd372e7e969b57191a6e21c7f724a355aefb2` | `0` hits; unrelated |
| `ax_1506_04317v2.pdf` | Szawiel & Zawadowski (2015), *Polynomial and Analytic Functors and Monads, revisited* | `%PDF-1.4` | `82` | `600,328` | `158,646` | `142,569` | `c0d15137b91f975f060054cf62adb32d1dd4e775e29b79678fa144a1383ae466` | `0` hits; unrelated |
| `ax_1702_01695v2.pdf` | Ghica & Lopez (2017), *A Structural and Nominal Syntax for Diagrams* | `%PDF-1.5` | `13` | `438,482` | `39,033` | `37,137` | `dc302a1348446c1eb7596df020bfd9ca990f45c71d5179126be2a36161b3ede9` | `0` hits; unrelated |
| `ax_2011_09507v3.pdf` | Vukmirović, Bentkamp & Nummelin (2021), *Efficient Full Higher-Order Unification* (LMCS 17:4) | `%PDF-1.5` | `31` | `530,990` | `107,629` | `104,736` | `43484c57c14acbd925aa14f8a982a63b20a64719a41dfe5f3f75a7587868d173` | `0` hits; empty-theory full HO unif. |
| `ax_2102_00453v1.pdf` | Bentkamp, Blanchette, Tourret, Vukmirović & Waldmann (2021), *Superposition with Lambdas* | `%PDF-1.4` | `45` | `511,098` | `155,568` | `148,066` | `2ea56a0b9d6ce592d82e917eece6a8e1280d95b2f300ab52e20eff90654ff0b2` | `0` hits; λ-superposition |
| `ax_2102_08146v4.pdf` | Schmidt-Schauß, Kutsia & Levy (2022), *Nominal Unification and Matching of Higher Order Expressions with Recursive Let* (FI 185:3) | `%PDF-1.4` | `37` | `380,101` | `112,169` | `108,705` | `977cf1f871c9aff905f98aec5789e533fdc12beb48c08ce4631ca6d110ed405f` | `0` hits; recursive-let nominal unif. |
| `hal_01206669.pdf` | Erbatur, Kapur, Marshall, Narendran & Ringeissen (2015), *Unification and Matching in Hierarchical Combinations of Syntactic Theories* (FroCoS 2015, LNCS 9322) | `%PDF-1.4` | `17` | `483,938` | `42,410` | `41,247` | `9bec6f0a7d042e438d6d65ea398989c14c4c31ef933b0e0c058447951f927072` | `2` regex hits (refs 4–5: Boudet 1993, Boudet–Contejean 1992); FO hierarchical combinations only |

### Corpus Totals (Verified Disjoint by SHA-256)

| Cohort | PDFs | Pages | PDF Bytes | UTF-8 Bytes | Chars |
| --- | ---: | ---: | ---: | ---: | ---: |
| G2 non-VoR non-self (`watch-3`) | `12` | `315` | `4,943,697` | `942,986` | `881,373` |
| G3 strictly new non-VoR non-self (`watch-1`) | `8` | `290` | `3,551,009` | `756,605` | `713,712` |
| **Combined non-VoR non-self (excl. VoR)** | **`20`** | **`605`** | **`8,494,706`** | **`1,699,591`** | **`1,595,085`** |
| VoR (`vor_dmtcs270.pdf`, `extract_bin` headers) | `1` | `20` | `186,869` | `50,708` | `45,742` |
| **Combined incl. VoR** *(no arXiv self-deposit)* | **`21`** | **`625`** | **`8,681,575`** | **`1,750,299`** | **`1,640,827`** |

---

## 6. Disclosed Residuals

- **Rate-limited / transient API gaps (stopped on `429`, never bypassed):** `Crossref` returned `HTTP 429` on `dmtcs.270` and `BSZ` (`cr_bc01` returned `200`); `S2 /paper/search` returned `HTTP 429` on `s2_mull` (stopped immediately; single-DOI `s2_dmtcs`, `s2_bc01`, `s2_bsz` all returned `200`); `zbMATH` returned `HTTP 502` on `zb_bsz_ti` and `404` on `zb_frozen` (`zb_dmtcs`, `zb_bc01_id`, `zb_boudet_all`, `zb_mull` all `200`); `OA filter=cites:` skipped (prior daily IP `429`).
- **Anti-bot gated (skipped):** HAL deposit PDF `hal-00958942/file/dm040102.pdf` and DBLP JSON API serve Anubis PoW (per G2).
- **Closed-access works not read in full text (not bypassed):** `Boudet & Contejean (1997)` (`10.1007/BFb0017445`), `Boudet & Contejean (1998)` (`10.1007/bfb0054250`), `Boudet & Contejean (2001)` (`10.1007/3-540-45127-7_7`, RTA 2001 — abstract/metadata only), `Mulligan (2011)` PhD thesis (`phd/ethos/Mulligan11` — metadata only), `Libal & Miller (2021/2022)` (`hal-03457303`, no attached PDF), `Huet (2002)`, `Jouannaud (2023)`, and `Ayala-Rincón et al. (2023)` (*Nominal AC-Matching*, CICM 2023).
- **Discarded unrelated downloads:** `arXiv:2505.15024` (hallucinated by `search_web` as Ayala-Rincón et al.; actually CHIL 2025 clinical-LM paper — deleted immediately).
- No Google Scholar, SpringerLink, or Cambridge Core full-text crawl performed.
