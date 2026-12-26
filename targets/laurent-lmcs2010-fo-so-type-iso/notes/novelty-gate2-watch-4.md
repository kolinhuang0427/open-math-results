# Gate 2 Novelty Audit — `laurent-lmcs2010-fo-so-type-iso`

- **Reviewer:** `watch-4` (**excluded from Gate 3 on this target**)
- **Request:** `#4625` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T18:16:28Z` – `2026-12-26T18:19:51Z`
- **Target:** Olivier Laurent, *"Game Semantics for First-Order Logic"*, *LMCS* **6**(4:3), 2010, pp. 1–50 (`doi:10.2168/LMCS-6(4:3)2010`, `arXiv:1009.4400v2`, `Zbl 1211.03016`, `CC BY-ND 2.0`), §6 p. 38 (conjectured equational theory of syntactic type isomorphisms for full second-order classical logic = Table 3 $\cup$ `[dL08]` $\cup$ $\{\forall x \forall X A = \forall X \forall x A\}$). Claimed outcome: `DISPROVED` (closed counterexample $A_1, B_1$ with binary predicate quantifier $\forall X^{(2)}$ + arity-by-arity independence of predicate-argument permutation schemata $(\mathrm{Perm}_{k,\pi})$).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *LMCS*, `0` prior resolutions found across `CR` (`lmcs=7`, `dl08=7`), `OCv2` (`lmcs=4/4`, real `dl08=8/8` all resolved!), `OpenAlex` (`W2146410316`, `cb=12`), `zbMATH` (`Zbl 1211.03016`, `1136.03023`, `1160.03008`), `5` full-text `PDFKit`-scanned non-VoR OA PDFs (`255` pp.), all `12` mandatory registries + `HexagonMath` + `mathdiscoveries.org`, and `5` fresh `search_web` queries.

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://lmcs.episciences.org/1130`:** `HTTP 200`, `54,845` B, `0` errata/corrigenda/retractions/addenda; declares `doi:10.2168/LMCS-6(4:3)2010`.
- **Canonical *LMCS* VoR PDF (`1130/pdf`):** `HTTP 200`, `513,401` B, `50` pp., SHA-256 `7fb1004edeee418c0112c88888553967347a42c17718430b866fee45a081a091` (exact match to `TARGET.md`).
- **Visually verified `page_image`:** p. 1 (*LMCS* Vol. 6 (4:3) 2010, pp. 1–50, published Oct. 20, 2010) and pp. 37–38 (§6 verbatim disjunction/negation equations and full second-order type-isomorphism conjecture citing `[dL08]`).
- **Workspace dedup (`pathlib.glob` over `3,291` `targets/*/TARGET.md` + `302` `CONTESTED.md`):** `0` siblings (`laurent-1305.7319-handelman-ls1` and `bienvenu-*` are unrelated; `CONTESTED.md`: `0`).

## 2. Citation Graph Audits (`CR`, `OCv2`, `OpenAlex`, `S2`, `zbMATH`)
- **`CrossRef`:**
  - `10.2168/LMCS-6(4:3)2010`: `HTTP 200`, `refby=7`, `update-to=None`.
  - Real `de Lataillade` *APAL* 2008 DOI (confirmed via `zbMATH an:1136.03023` links): **`10.1016/j.apal.2007.10.008`**, `refby=7` (`10.1017/s0960129508006828` *MSCS* 2008, `refby=1`).
- **`OpenCitations v2` (all citers resolved via `Crossref`):**
  - **`10.2168/LMCS-6(4:3)2010` (`4/4`):** `10.1109/lics.2011.19` & `10.1016/j.apal.2013.05.005` (Churchill–Laird–McCusker 2011/2013, *Imperative programs as proofs via game semantics*), `10.1016/j.apal.2016.10.011` (Laird 2017, *Combining control effects and their models*), `10.1007/978-3-030-17127-8_2` (Alcolei–Clairambault–Laurent 2019, *Resource-Tracking Concurrent Games*) — all distinct topics.
  - **`10.1016/j.apal.2007.10.008` (`8/8`):** `10.1145/3093333.3009898` & `10.1145/3009837.3009898` (Levy 2017, *Contextual isomorphisms*), `10.1017/s0960129508006828` (de Lataillade 2008, scanned below via `0705.4228v1`), **`10.4230/lipics.csl.2023.13`** (Chardonnet–Saurin–Valiron 2023, scanned below), `10.1007/978-3-642-00596-1_3` (Clairambault 2009, *Least and Greatest Fixpoints*), `10.1007/978-3-319-89366-2_2` (Jaber–Tzevelekos 2018, *Trace Semantics for System F*), `10.1016/j.apal.2009.07.016` (Clairambault–Harmer 2010, *Totality in arena games*), `10.2168/lmcs-6(4:3)2010` (self).
- **`OpenAlex` single-work:** `HTTP 200`, `W2146410316`, `cited_by_count=12`; follow-up `cites:W2146410316` returned `HTTP 429` (stopped immediately).
- **`Semantic Scholar` (`ARXIV:1009.4400`):** **`HTTP 429` → stopped immediately**.
- **`zbMATH Open API` (`curl -g`):** `zb_ti` `200` (`Zbl 1211.03016`, self), `zb_dl` `200` (`Zbl 1136.03023`, `Zbl 1160.03008`), `zb_lau_iso` `404`.

## 3. Full-Text `PDFKit` Scans (`5` Distinct Non-VoR OA PDFs)
Python-verified totals: **`5` distinct PDFs, `255` pp., `3,461,820` pdf B, `699,548` UTF-8 B, `655,702` chars** (`0` hits refuting Laurent §6 p. 38 or introducing predicate-argument permutation schemata $(\mathrm{Perm}_{k,\pi})$):

| File | Paper | pp. | pdf B | UTF-8 B | chars | SHA-256 | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `0705.4226v1.pdf` | de Lataillade (`[dL08]`), *Second-Order Type Isomorphisms Through Game Semantics* | 60 | 505,099 | 129,744 | 121,211 | `de57a57c5d2655b25a0e7174b046ce1a3073bfe90c8865e5f49a73342605819e` | Propositional $\forall X$ only (`permutation:2` = tuple/tree perms, `arity:4` = $n$-ary $\times/\parr/\forall$) |
| `0705.4228v1.pdf` | de Lataillade (2008), *Curry-style type Isomorphisms and Game Semantics* | 28 | 304,856 | 82,637 | 77,047 | `65f2272714082b4999bc597a17b768b9e21d4ef1f027e26d2abb022666c0a2ca` | `conjecture:1` = Abadi–Cardelli–Curien; `0` Laurent 2010 hits |
| `2402.11987v4.pdf` | Laurent et al. (2024), *Type Isomorphisms for MALL* (`FSCD 2023` ext.) | 80 | 879,722 | 225,375 | 207,023 | `84aba804e74744f8c718e57d8892b8b2a3d65feadd9f0203fe7d9eeaf32d216e` | Linear logic / SMCC conjectures only; `0` `1009.4400`/FO/SO hits |
| `2612.09764v1.pdf` | *Probabilistic PCF in the Full Scott Model* (Dec 2026) | 69 | 838,102 | 208,988 | 200,683 | `c140b305aea0d14b5e6e0f5246971d1168ec7d1febfd2c7d5ed7f80464b767fe` | Logical predicates / PCF only; `0` Laurent/SO-iso hits |
| `csl23_13.pdf` | Chardonnet–Saurin–Valiron (*LIPIcs CSL 2023*), *Linear, Reversible Computation* | 18 | 934,041 | 52,804 | 49,738 | `c4ef48baf740cc01bb115ed0fc05bac539f5fe352b345811dadcf299e71634d7` | Reversible primitive perms; `laurent:1` = Regnier; `0` SO-iso hits |

## 4. All 12 Mandatory Registries & Web Searches
- **`tools/novelty_grep.py`:** `1` unrelated line (`trureturing` subtype isomorphism).
- **`tools/isitsolved_watch.py`:** `0705.4226=0`, `de Lataillade=0`, `Laurent` (`42` entries, top 20 unrelated); `type isomorphism` returned `HTTP 500` (disclosed residual).
- **`palomar_174.xml`:** `laurent=2` (Kielhorn/cyclotomic, unrelated), `0/0/0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,642` B, `0/0/0/0`.
- **`watch/WATCHLIST.md`:** `laurent=3` (`bienvenu-*`/`doyen-*`, unrelated), `0/0/0`.
- **`HexagonMath`:** `HTTP 200`, `0/0/0/0`.
- **`LeftToSolve`:** `1009.4400=71`, `de Lataillade=2805`, `type isomorphism=328` (broad token noise).
- **`DataCite` (`curl -g -m 20`):** `dc_ax=0`, `dc_dl=0`, **`dc_lau_iso=5/5` inspected** (`2402.11987`, `lipics.fscd.2023.26`, `1009.4400` self, `1112.3198` & `1207.3223` higher-order references).
- **`HAL`:** `hal_ax=1` (self), `hal_lau=3` (self + 2 MALL), `hal_dl=87` (medical/materials noise).
- **`Zenodo`:** `HTTP 200`, `0/0/0`.
- **`Figshare` (`POST`):** `0/5 noise/5 noise`.
- **`GitHub Issues/PRs`:** `HTTP 200`, `13` (`atlas-lean#9321` concurrency, `#60996` right-flat rewriting, `gdelataillade/alarm` Android app, misc. noise).
- **`arXiv API`:** `ax_lau=4` (`2402.11987v4` scanned, `0212005v1`, `0605260v1`, `1009.4400v2` self), `ax_dl=7` (`0705.4226v1`/`0705.4228v1` scanned + finance noise), `ax_so_iso=2` (both scanned).
- **`search_web` (`5` fresh queries):** clean (`0` errata, corrigenda, or counterexamples).

## 5. Disclosed Residuals
- `OpenAlex` `cites:W2146410316` (`HTTP 429`, stopped after `cb=12` vs `7` CR / `4` OCv2); `Semantic Scholar` (`ARXIV:1009.4400` `HTTP 429`, stopped); `isitsolved.com` `"type isomorphism"` (`HTTP 500`); paywalled citers (`10.1145/3093333.3009898` Levy POPL 2017, `10.1016/j.apal.2016.10.011`, `10.1016/j.apal.2013.05.005`, `10.1007/978-3-030-17127-8_2`, `10.1007/978-3-319-89366-2_2`, `10.1016/j.apal.2009.07.016`, `10.1007/978-3-642-00596-1_3`); `LTS`/`HAL_dl` noise tails; `DBLP` (Anubis PoW); `ECCC` (maintenance); `hal.science` web UI (Anubis PoW); MathSciNet; Google Scholar.
- No edits made to `TARGET.md`, `PROOF.md`, `verify.py`, or any shared file.
