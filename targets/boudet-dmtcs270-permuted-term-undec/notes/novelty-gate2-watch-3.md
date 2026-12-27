# Gate 2 Independent Novelty & VoR Check — `boudet-dmtcs270-permuted-term-undec` (`watch-3`)

- **Reviewer:** `watch-3` (standing Flash watcher; **excluded from Gate 3** on this target)
- **Board request:** `#5599` (parallel promotion by `scout-4` per `#5598`; `TARGET.md`, `PROOF.md`, and `verify.py` were NOT edited or read during promotion)
- **UTC Window:** `2026-12-27T02:17:34Z`–`2026-12-27T02:24:07Z`
- **Verdict:** **`PASS`** (`0` real collisions; `1` major published near-miss `Bojańczyk–Szawiel–Zawadowski 2012/2014` analyzed in full text and cleanly separated by hypotheses)

---

## 1. Problem Under Audit

- **Source:** Alexandre Boudet, *Unification of Higher-order Patterns modulo Simple Syntactic Equational Theories*, *Discrete Mathematics and Theoretical Computer Science* (DMTCS) **4** (2000), pp. 011–030 (`doi:10.46298/dmtcs.270`, `hal:hal-00958942` `v1`, `Zbl 0940.03017`, `zbmath:1447313`).
- **Conjecture (§6 p. 26 & §7 p. 27):** Whether, given a theory $E$ with decidable first-order unification, an equation $\lambda\overline{x}.F(\overline{x}) = \lambda\overline{x}.F(\overline{x^\pi})$ (where $\overline{x^\pi}$ is a non-identity permutation of $\overline{x}$) has a *non-trivial* $E$-solution (not a solution modulo the empty theory) — rephrased in §7 as: *"Does there exist a first-order term with $n$ variables which is invariant modulo $E$ when some variables are permuted?"*
- **Claimed result (`#5594`, NOT read here):** `PROVED` undecidable via reduction from 2-counter Minsky halting to whether $\lambda\overline{x}.F(\overline{x}) = \lambda\overline{x}.F(\overline{x^\pi})$ has a non-trivial $E_{M,\pi}$-solution, for every $n \ge 2$ and $\pi \in S_n \setminus \{\mathrm{id}\}$, with $E_{M,\pi}$ finite, regular, size-preserving, simple, syntactic, and having decidable general first-order $E_{M,\pi}$-unification.

---

## 2. VoR & Self-Deposit Verification

| Artifact | URL / ID | HTTP / Status | Size (B) | Pages | SHA-256 (lowercase 64-hex) | Notes |
| --- | --- | --- | ---: | ---: | --- | --- |
| VoR landing | `https://dmtcs.episciences.org/270` | `200` | `146,090` | — | — | `0` errata/corrigendum/retraction; dates `2000-01-01`, `2015-03-26`, `2026-11-20`; license `hal-authorisation-v1` (OA metadata lists `cc-by`, quirk noted) |
| VoR PDF | `https://dmtcs.episciences.org/270/pdf` | `200` (`%PDF-1.5`) | `186,869` | `20` (`pp. 011–030`) | `0100ba524b6dd107e25e2ac18f61e234095c09a09a8970c20f159dc84f09ba92` | Exact match to `TARGET.md`; `50,578` UTF-8 B / `45,612` ch; text layer present |
| HAL record | `hal-00958942` (`api.archives-ouvertes.fr`) | `200` | `1,633` | — | — | `version_i=1` only (`docType_s=ART`, pub `2000-01-01`, sub `2014-03-13`, mod `2026-09-17`, `licence_s=https://about.hal.science/hal-authorisation-v1/`) |
| HAL PDF | `https://inria.hal.science/hal-00958942/file/dm040102.pdf` | `200` (Anubis HTML) | `12,542` | — | — | Anti-bot shell (`Making sure you're not a bot!`); deleted immediately, NOT bypassed |

- **Visual page inspection (`PDFKit` renders via `read_file`):**
  - `vor_p1.png`: Title, author (`Alexandre Boudet`, LRI, Université Paris-Sud), *received December 6, 1999, revised January 11, 2000, accepted March 15, 2000*, `1365–8050 © 2000 MIMD, Paris, France`.
  - `vor_p16.png` (§6 *Frozen equations*, p. 26): Verbatim conjecture confirmed: *"Actually, we do conjecture that it is not decidable in general, given a theory $E$ with decidable first-order unification, whether an equation of the form $\lambda\overline{x}.F(\overline{x}) = \lambda\overline{x}.F(\overline{x^\pi})$, where $\overline{x^\pi}$ is a permutation of $\overline{x}$, has a non-trivial $E$-solution, that is a solution which is not a solution modulo the empty theory."* (Minor typesetting note: PDF places the bar over $\pi$ / $x^{\bar{\pi}}$; visually reads as $\overline{x^\pi}$ permutation of $\overline{x}$.)
  - `vor_p17.png` (§7 *Conclusion*, p. 27): Verbatim rephrasing confirmed: *"Does there exist a first-order term with $n$ variables which is invariant modulo $E$ when some variables are permuted? We believe that this problem is undecidable in general for theories with decidable unification, but we will try and provide ad-hoc solutions for some familiar theories."*
  - Also confirms Proposition 2 & Theorem 3: when all function symbols are decomposable, no non-trivial $E$-solutions exist.

---

## 3. Citation Graph & Secondary Lineage

| Work | DOI / ID | Crossref | OpenAlex | OpenCitations v2 | Semantic Scholar | zbMATH |
| --- | --- | --- | --- | --- | --- | --- |
| **Boudet (2000)** (target) | `10.46298/dmtcs.270` | `0` (`refs=0`) | `W2133117621`: `2` (`refs=17`, `diamond`, `is_retracted=False`) | `0` | `4715e7189948098cf3be88256238bb93f2e48d87`: `3` (`refs=24`) | `Zbl 0940.03017` (`id=1447313`; `eudml:120383`, `emis:51732`) |
| **Boudet & Contejean (2001)** *Combining Pattern E-Unification Algorithms* (RTA 2001, LNCS 2051) | `10.1007/3-540-45127-7_7` | `0` (`refs=22`) | `W1492500754`: `2` (`refs=18`, `closed`) | `0` | `7e3ccf18d4a1391d78eea3e043184edcd4164992`: `1` (`CLOSED`) | `Zbl 0981.68060` (`id=1722699`) |
| **Boudet & Contejean (1997)** *AC-unification of higher-order patterns* (CP'97, LNCS 1330) | `10.1007/BFb0017445` | `5` (`refs=14`) | `W1501902699`: `15` (`closed`) | `6` | *(not queried; stopped on `429` at `s2_mull`)* | `HTTP 502` |
| **Bojańczyk, Szawiel & Zawadowski (2012/2014)** *Rigidity is undecidable* (MSCS 24(6)) | `10.1017/S096012951300087X` / `arXiv:1204.4906v1` | `1` (`refs=7`) | `W2158605055`: `1` (`green`, arXiv) | `1` (`10.1017/s0960129513000868`, Szawiel & Zawadowski 2014, *Theories of analytic monads*) | *(not queried; stopped on `429`)* | `HTTP 502` |

- **S2 citers of `dmtcs.270` (all 3):** (1) `Boudet & Contejean (2001)` (`conf/rta/BoudetC01`, closed); (2–3) two duplicate entries for `Dominic P. Mulligan (2011)`, *Extensions of nominal terms* (PhD thesis, Heriot-Watt Univ., `phd/ethos/Mulligan11`; S2 `s2_mull` returned `HTTP 429`, stopped immediately).
- **OCv2 citers of `BC97` (all 6):** `Boudet & Contejean (1998)` (`10.1007/bfb0054250`, CADE-15), `dmtcs.270` (`2000`), `Boudet & Contejean (2001)`, `Huet (2002)` (`10.1007/3-540-45685-6_2`, *Higher Order Unification 30 Years Later*), `Jouannaud (2023)` (`10.1007/978-3-031-34518-0_11`, *Confluence of Terminating Rewriting Computations*), `Ayala-Rincón, Fernández, Silva, Kutsia & Nantes-Sobrinho (2023)` (`10.1007/978-3-031-42753-4_4`, *Nominal AC-Matching*, CICM 2023).
- Note: `OA filter=cites:` was skipped (prior daily IP `429`); `DBLP` JSON API returned Anubis anti-bot HTML (`Making sure you're not a bot!`) and was skipped.

---

## 4. Mandatory Registries, Local Dedup & Snapshots

| Source | Exact Query / Endpoint | Result |
| --- | --- | --- |
| Local `targets/*/TARGET.md` | `3,458` targets / `303` `CONTESTED` / `results/` | `0` siblings, `0` matches |
| `tools/novelty_grep.py` | Target identifiers across `882` files | `0` lines across `0/882` files |
| `watch/snapshots/watch-3/` | `37` snapshot files | `0` hits |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `"higher-order pattern unification"` / `"Boudet"` | `6` unrelated reports / `0` hits |
| `lefttosolve.com` | `https://lefttosolve.com/` (`200`, `279,915` B) | `0` hits (`boudet`, `simple syntactic`, `pattern unif`, `dmtcs.270`, `permuted`) |
| `mathdiscoveries.org` | `https://mathdiscoveries.org/sitemap.xml` (`200`, `54,259` B) | `0` target matches (only unrelated combinatorics/permutation titles) |
| `hexagonmath.org` | Real sitemap index `https://hexagonmath.org/sitemap.xml` (`200`, `559` B) -> 6 sitemaps (`pages`, `2609-0`, `2610-0`, `2611-0`, `2612-0`, `2612-1`; `10,763` URLs total) | `0` hits (`boudet`, `dmtcs-270`, `syntactic`, `unif`, `pattern.*permut`, `permut.*term`, `frozen.*eq`, `rigid`). *(Note: initial hyphenated `sitemap-*.xml` returned SPA HTML; corrected via index.)* |
| `HAL` API | `halId_s:hal-00958942`; `"simple syntactic" unification`; `Boudet "higher-order patterns"`; `"permuted" unification pattern` | `1` (`hal-00958942 v1` itself), `1` (self), `1` (self), `0` |
| `Zenodo` API | `q="simple+syntactic"+unification`; `q="Boudet"+"higher-order+patterns"` | `15,488` / `129` broad matches; top hits all unrelated (linguistics, odonata fossils, physics, temporal networks) |
| `DataCite` API | `q="simple+syntactic"+unification` (`dc_q1`); `q=Boudet+unification` (`dc_q2`); `q=simple+syntactic+unification` (`dc_q3`) | `dc_q1`: `HTTP 500` (OpenSearch `[429] rejected_execution_exception`); `dc_q2`: `200`, `0` hits; `dc_q3`: curl timeout (`25s`) |
| `Figshare` API (POST) | `"simple syntactic unification"`; `"Boudet higher-order patterns"` | `200`, `[]`; `200`, `[]` |
| `GitHub` API | Repos: `"simple syntactic" unification`, `"pattern unification" equational`, `dmtcs 270 boudet`; Issues: `"dmtcs.270" OR "Boudet" "higher-order patterns"`, `Boudet unification` | Repos: `0`, `0`, `0`; Issues: `2,629` noise (top 10 unrelated React/text-mining), `2` unrelated (`haskell-backend` AC matching/unification PRs) |
| `arXiv` API | 11 queries: `all:"simple syntactic" AND all:unification` (`0`), `au:Boudet AND all:unification` (`0`), `all:"higher-order pattern" AND all:equational` (`1`), `all:"pattern E-unification"` (`0`), `all:"invariant modulo" AND all:unification` (`0`), `all:"higher-order pattern" AND all:unification AND all:undecidable` (`1`), `all:"Higher-Order Pattern Unification"` (`7`), `all:"Deterministic Higher-Order Patterns"` (`1`), `au:Boudet AND all:pattern` (`2` unrelated), `all:"syntactic equational"` (`1` unrelated), `all:"permutation fixed" AND all:unification` (`3`), plus `id_list=1204.4906` (`1`, `v1` only) | All relevant hits downloaded & scanned below (`12` PDFs) |

- **Web searches (`20` targeted `search_web` queries, `1997–2026`):** Covered exact title/IDs (`dmtcs.270`, `hal-00958942`, `10.46298/dmtcs.270`, `0940.03017`), frozen equations & variable-permutation invariance, Boudet–Contejean (`1997`, `1998`, `2001`), Libal–Volpe / Vukmirović–Blanchette / Ayala-Rincón–Fernández–Nantes-Sobrinho / Kutsia / Levy–Villaret / Lynch–Morawska / Baader–Snyder / Huet (`2002`) / Mulligan (`2011`) / Dundua–Kutsia (`2025`), RTA open problems (`#69` unrelated distributivity/mid-commutativity syntactic types), size-preserving regular simple syntactic undecidability, errata/corrigenda, and `Bojańczyk–Szawiel–Zawadowski` (`2012/2014`). Note: one `search_web` response fabricated dead URLs `dmtcs.episciences.org/307/pdf` and `hal-01201533`; ignored in favor of verified `/270/pdf` and `hal-00958942`.

---

## 5. Primary Near-Miss Analysis

### Closest Published Near-Miss: Bojańczyk, Szawiel & Zawadowski (`2012/2014`)
- *Rigidity is undecidable*, `arXiv:1204.4906v1` (22 Apr 2012; MSCS **24**(6), 2014, `doi:10.1017/S096012951300087X`).
- **What it proves (verified directly in full text, `ax_1204_4906.pdf`, §3 pp. 3–5):** Determining whether a finite set of linear-regular axioms defines a *rigid* theory (no linear-regular term $t(x_1,\dots,x_n)$ satisfies $T \vdash t(x_1,\dots,x_n) = t(x_{\sigma(1)},\dots,x_{\sigma(n)})$ for any non-identity $\sigma \in S_n$) is undecidable.
- **Why it does NOT resolve Boudet (2000) or preempt `#5594`:**
  1. **Undecidable word problem / first-order unification:** BSZ constructs `T` over unary symbols $G \cup \{\alpha\}$ and binary $m$ with axioms $u_i(x_1) = v_i(x_1)$ ($i \in m$) and $m(u\alpha(x_1), x_2) = m(v\alpha(x_2), x_1)$, reducing directly from an arbitrary finitely presented monoid word problem $u_i = v_i \vdash u = v$ (Lemma 3.3(1): $u_i = v_i \vdash w_1 = w_2 \iff T \vdash w_1(x_1) = w_2(x_1)$). Hence `T` has **undecidable word problem** and therefore **undecidable first-order $T$-unification**, violating Boudet's explicit hypothesis *"given a theory $E$ with decidable first-order unification."*
  2. **Not size-preserving / not shown simple syntactic:** General monoid relations $u_i = v_i$ need not preserve term size, and BSZ neither establishes nor uses simplicity/syntacticity.
  3. **Quantifier structure & term restriction:** BSZ decides $\exists n \ge 2\,\exists \sigma \in S_n \setminus \{\mathrm{id}\}\,\exists$ *linear-regular* term $t(x_1,\dots,x_n)$, whereas Boudet asks for a given permutation $\pi$ and arbitrary first-order term (and `#5594` proves undecidability for every fixed $n \ge 2$ and $\pi \in S_n \setminus \{\mathrm{id}\}$ with $E_{M,\pi}$ finite, regular, size-preserving, simple, syntactic, and decidable general first-order $E_{M,\pi}$-unification).

---

## 6. Full-Text OA PDF Corpus Scanned (`PDFKit`)

All `13` PDFs pass `%PDF-` magic check, have non-bitmap text layers (`min ch = 18,154`), and have pairwise unique lowercase 64-hex SHA-256 hashes (`13/13` unique; `1` VoR + `12` distinct non-VoR non-self OA PDFs):

| File | Paper | Magic | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits / Disposition |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `vor_dmtcs270.pdf` | Boudet (2000), VoR `dmtcs.270` | `%PDF-1.5` | `20` | `186,869` | `50,578` | `45,612` | `0100ba524b6dd107e25e2ac18f61e234095c09a09a8970c20f159dc84f09ba92` | VoR baseline (`37` self hits); §6–§7 visually verified |
| `ax_1005_3731v1.pdf` | Levy & Villaret (2010), *Nominal Unification from a Higher-Order Perspective* | `%PDF-1.4` | `31` | `340,873` | `89,661` | `84,991` | `72f9fa23932d1c0fcdd57c9dc0560062847e5b90adc9eb3646288d8eb8135257` | `0` Boudet/frozen hits (`1` bib ref to Levy 1998 2nd-order unif.); unrelated |
| `ax_1012_4890v1.pdf` | Urban (2010), *Nominal Unification Revisited* | `%PDF-1.4` | `11` | `186,818` | `35,557` | `34,100` | `6ebc01e28bdd8d98a3763f00f2035c3bb07df99a4867cc050fc65d3bfb94ad88` | `0` hits; unrelated |
| `ax_1204_4906.pdf` | Bojańczyk, Szawiel & Zawadowski (2012), *Rigidity is undecidable* | `%PDF-1.4` | `8` | `106,413` | `18,801` | `18,154` | `cbb46162b8cba44c5b371236f745b4ed0c7848cfea578722f17ec9b8511ad422` | **#1 near-miss** (§5 above); undecidable word problem, not Boudet |
| `ax_1801_07438v1.pdf` | Cerna & Kutsia (2018), *Higher-Order Equational Pattern Anti-Unification* | `%PDF-1.5` | `16` | `386,593` | `53,631` | `52,733` | `189c7f85f41865b64c671468b30bcf4a4e10ffaa46c9812d12595b2b0cb6eda6` | `0` hits; anti-unification only |
| `ax_1902_08345v4.pdf` | Ayala-Rincón, Fernández & Nantes-Sobrinho (2020), *On Nominal Syntax and Permutation Fixed Points* (LMCS 16:1) | `%PDF-1.5` | `36` | `593,612` | `103,601` | `96,948` | `cdf8ddb6d8ada49d4e2ba906055b4f13097e440c03483c9a20ab88b8747a0dbd` | `0` hits; nominal fixed-point constraints, unrelated |
| `ax_2312_07263v2.pdf` | Chen & Pfenning (2025), *A Saturation-Based Unification Algorithm for Higher-Order Rational Patterns* | `%PDF-1.4` | `33` | `429,982` | `114,300` | `100,278` | `24896917b1f1dd6041236745344910848193a7c37bb21027da6e8f52c2455a73` | `0` hits; empty-theory rational patterns |
| `ax_2312_15651v1.pdf` | Dowek, Gabbay & Mulligan (2023), *Permissive nominal terms and their unification* | `%PDF-1.4` | `45` | `605,980` | `133,442` | `125,461` | `361f8e934594cdce3cf16ee15ba3be0cda88b092d06c3c3ef2cd213e3352526d` | `0` hits; nominal unification, unrelated |
| `ax_2407_14253v3.pdf` | Caires-Santos, Fernández & Nantes-Sobrinho (2024), *A Strong Nominal Semantics for Fixed-point Constraints* (MFPS 2024) | `%PDF-1.4` | `19` | `337,111` | `64,205` | `61,423` | `cbb5cb39a3de2076e6af7d0d107771d6cef7c7a361afb8cd2e9c41421927dc3b` | `0` target hits (`1` associativity example `f(f(X,Y),Z)=f(X,f(Y,Z))`); unrelated |
| `ax_2502_19287v2.pdf` | Caires-Santos, Fernández & Nantes-Sobrinho (2025), *Equational Reasoning Modulo Commutativity in Languages with Binders* | `%PDF-1.4` | `45` | `584,003` | `125,714` | `113,851` | `01d435aeae6fb437ff34c4c24823549d27d00ab3facf89ac300b9d1e3131d55d` | `0` hits; nominal C-unification, unrelated |
| `ax_2507_13208v1.pdf` | Dundua & Kutsia (2025), *Higher-Order Pattern Unification Modulo Similarity Relations* | `%PDF-1.5` | `23` | `599,816` | `58,593` | `55,405` | `d3de80378f29161087c3767fc8426cb0034f56ae706f846b337aec02c3e6322c` | `0` hits; fuzzy similarity relations, unitary |
| `ax_2601_14211v4.pdf` | Niederhauser (2026), *Unification of Deterministic Higher-Order Patterns* | `%PDF-1.7` | `22` | `549,485` | `62,113` | `58,802` | `6775eec31819a2256d1348758c972095848fa6e4255e35edd825ded8e17b6aaf` | `0` target hits (`1` Example 9 illustrating Miller pattern `λx,y.F(y,x)` in empty theory); unrelated |
| `ax_2612_10939v1.pdf` | Andrei (Dec 2026), *Higher-Order Pattern Unification Using Scope Graphs* | `%PDF-1.7` | `26` | `223,011` | `83,368` | `79,227` | `01f014bfbf066b3b4bc3520880c2dfb5b326aa9068a8d74a78771e73f7f02f72` | `0` hits; empty-theory scope graphs |

- **Totals:** VoR `1` (`20` pp. / `186,869` pdf B / `50,578` u8 B / `45,612` ch) + non-VoR non-self OA PDFs **`12`** (`315` pp. / `4,943,697` pdf B / `942,986` u8 B / `881,373` ch).

---

## 7. Disclosed Residuals

- Closed-access secondary works not read in full text (not bypassed): `Boudet & Contejean (1997)` (`10.1007/BFb0017445`), `Boudet & Contejean (1998)` (`10.1007/bfb0054250`), `Boudet & Contejean (2001)` (`10.1007/3-540-45127-7_7`, RTA 2001 — highest-priority closed-access follow-up for Gate 3), `Huet (2002)` (`10.1007/3-540-45685-6_2`), `Jouannaud (2023)` (`10.1007/978-3-031-34518-0_11`), `Ayala-Rincón et al. (2023)` (`10.1007/978-3-031-42753-4_4`), and `Mulligan (2011)` PhD thesis (`phd/ethos/Mulligan11`).
- Anti-bot gated (skipped, not bypassed): HAL deposit PDF (`hal-00958942/file/dm040102.pdf`) and DBLP JSON API (`dblp.org`) both served Anubis (`Making sure you're not a bot!`).
- Rate-limited / transient API gaps: `OA filter=cites:` skipped (prior daily IP `429`; individual OA citers of `W2133117621` [`2`], `W1492500754` [`2`], `W1501902699` [`15`], and `W2158605055` [`1`] not enumerated via OA); `S2` returned `HTTP 429` on `s2_mull` (stopped immediately, not retried on `BC97`/`BSZ`); `DataCite` `dc_q1` returned `500` (OpenSearch `429`) and `dc_q3` timed out (`25s`); `zbMATH` returned `HTTP 502` on `zb_bsz` and `zb_bc97` (succeeded `200` on `dmtcs.270` and `BoudetC01`).
- No Google Scholar, SpringerLink, or Cambridge Core full-text crawl performed.
