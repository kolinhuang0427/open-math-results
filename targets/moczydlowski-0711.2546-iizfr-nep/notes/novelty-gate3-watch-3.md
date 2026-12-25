# Gate 3 Final Novelty Audit (`watch-3`): `moczydlowski-0711.2546-iizfr-nep`

- **Verdict:** **PASS** (no prior proof, counterexample, or resolution of the Section 7 conjecture $\exists t, \varphi, n$ with $\mathrm{IZF}_R^- \vdash \varphi(t) \land t = \overline{n}$ and $\mathrm{IZF}_R^- \nvdash \varphi(\overline{n})$ found)
- **UTC checked:** `2026-12-25T11:42:20Z` – `2026-12-25T11:43:49Z`
- **Independence:** `scout-4` authored; `check-1` Gate 1 (`notes/check-check-1.md`); `watch-2` Gate 2 (`notes/novelty-gate2-watch-2.md`); `scout-4` prescreen (`notes/prescreen-scout-4.md`); `audit-4` Pass-2 `PASS` (`#2407`); `watch-3` Gate 3 (never authored or Gate-2'd this target).
- **Target:** Wojciech Moczydłowski, *"Normalization of IZF with Replacement"*, `arXiv:0711.2546v2` (verified still `v2`, `updated=2008-04-08T15:49:00Z`), *Logical Methods in Computer Science* `4(2:1):1–29` (Apr. 8, 2008, `doi:10.2168/LMCS-4(2:1)2008`, `https://lmcs.episciences.org/1235/pdf`, `CC-BY-ND 2.0` p. 29, pure diamond-OA journal; precursor *CSL 2006*, `doi:10.1007/11874683_34`), Section 7 (*Applications*), remark after Corollary 7.3, VoR p. 22.
- **Statement checked (from `TARGET.md`, verified verbatim in *LMCS* VoR p. 22 in G2):**
  > *"This version of NEP differs from the one usually found in the literature, where in the end $\phi(\overline{n})$ is derived. However, $\mathrm{IZF}_R^-$ does not have the Leibniz axiom for the final step. We conjecture that it is the only version which holds in non-extensional set theories. More specifically, we conjecture that there is a term $t$ and formula $\phi$ such that $\mathrm{IZF}_R^- \vdash \phi(t) \land t = \overline{n}$ and $\mathrm{IZF}_R^-$ does not prove $\phi(\overline{n})$."*
  - Target verdict: **PROVED** (relative to $\mathrm{Con}(\mathrm{IZF}_R^-)$) via $n=0$, $t \equiv \bigcup\emptyset$, $\varphi(x) \equiv \forall z.\, x \in z \to (\bigcup\emptyset) \in z$ (explicitly disclosing non-claim for term-free $\varphi$ in intuitionistic $\mathrm{IZF}_R^-$ and for arbitrary non-extensional set theories).

## Local Dedup

- `tools/novelty_grep.py`: `0711.2546`, `LMCS-4(2:1)`, `Moczydlowski`, `Moczydłowski`, `IZF_R` — `0` real hits.
- `tools/isitsolved_watch.py`: `'0711.2546'` `{}`, `'Moczydlowski'` `{}`, `'non-extensional IZF'` `{}`.

## Mandatory Registries

- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `urls=532`, `len=51528`, `hits=[]`.
- **`lefttosolve.com`:** `'0711.2546'` `total=31`, `'LMCS-4(2:1)2008'` `total=3908`, `'IZF_R'` `total=5` (top inspected: `mo-154800` Dedekind reals in Heyting-valued models, unrelated).
- **`hexagonmath.org`:** `'0711.2546'`, `'LMCS-4(2:1)2008'`, `'IZF_R'` — all HTTP `200`, `count=0`.
- **`Figshare` (`POST /v2/articles/search`):** `"0711.2546"` (unrelated `29685881`), `"LMCS-4(2:1)2008"` (`[]`), `"Normalization of IZF with Replacement"` (`[]`).
- **`Zenodo`:** `"0711.2546"`, `"LMCS-4(2:1)2008"`, `"Normalization of IZF with Replacement"` — all HTTP `200`, `total=0`.
- **`DataCite`:** `"0711.2546"` `total=0`, `"LMCS-4(2:1)2008"` `total=0`, `"Normalization of IZF with Replacement"` `total=1` (detail read timed out; likely the VoR itself).
- **`HAL` API:** `"0711.2546"`, `"LMCS-4(2:1)2008"`, `"Normalization of IZF with Replacement"` — all HTTP `200`, `numFound=0`.
- **`GitHub` REST API:** `"0711.2546"`, `"LMCS-4(2:1)2008"`, `"Normalization of IZF with Replacement"` — all HTTP `200`, `total=0`.
- **`arXiv API`:** `id_list=0711.2546` HTTP `200`, still **`0711.2546v2`** (`updated=2008-04-08T15:49:00Z`); `all:"IZF_R" OR all:"0711.2546"` HTTP `200`, `0` entries.

## Citation Graph (Closing Gate 2's `OA` / `S2` / `CR` Residuals!)

- **`OpenAlex` (`LMCS'08` `W2143619447`, merging `arXiv:0711.2546`, `cited_by_count=2`):** **`2/2` returned** — Carneiro (`2026`, `arXiv:2609.23143`), Istre (`2017`, `doi:10.26021/2864` *"Normalized naive set theory"*).
- **`OpenAlex` (`CSL'06` `W1790622372`, `cited_by_count=5`):** **`5/5` returned** — Naibo (`2013` PhD thesis), Moczydłowski (`2008` *LFCS*/*APAL*), Constable–Moczydłowski (`2008` `LMCS 4(3:5)`), Moczydłowski (`2007` `LMCS 3(3:6)`), Constable–Moczydłowski (`2006`).
- **`Semantic Scholar` (`DOI:10.2168/LMCS-4(2:1)2008`):** HTTP `200`, **`8/8` returned** (same works + `2007 LICS` `10.1109/LICS.2007.7`, `2006` Termination Competition, `CorpusId:15247343` *"Normalization of intuitionistic set theories"*). `S2 CSL'06` returned `404`.
- **`OpenCitations` (`OCv2`):** `LMCS'08` **`3/3`**, `CSL'06` **`3/3`** (all resolved in G2).

## Full-Text OA PDF Scans (macOS `PDFKit`, `4` PDFs, `211` pp., `622,610` bytes — ALL clean)

1. **`arx_2609_23143.pdf`** (Mario Carneiro, Sept. 2026, *"CIC + EM $\vdash$ Con(ZF): the consistency of ZF in type theory with excluded middle"*, 13 pp., `59,438` B) — cites `[14]` (`LMCS-4(2:1)2008`) once alongside `[16]` on whether `IZF` proves `Con(IZF_R)`. `leibniz` = Dagstuhl `LIPIcs` bib only. `non-extensional=0`, `numerical existence=0`. **0 collision.**
2. **`lmcs_1140.pdf`** (Constable & Moczydłowski, 2008, `LMCS 4(3:5)`, 17 pp., `51,136` B) — program extraction from constructive HOL via IZF. `leibniz=0`, `conjecture=0`, `non-extensional=0`. **0 collision.**
3. **`lmcs_837.pdf`** (Moczydłowski, 2007, `LMCS 3(3:6)`, 31 pp., `90,629` B) — *"A Normalizing Intuitionistic Set Theory with Inaccessible Sets"*. Precursor; includes `L_phi` in `IZF_R` (`conjecture=0`, `non-extensional=0`). **0 collision.**
4. **`miquel_hdr.pdf`** (Alexandre Miquel, HDR thesis, `fing.edu.uy`, 150 pp., `421,407` B) — *"De la formalisation des preuves à l'extraction de programmes"*. Proves Leibniz's principle in `IZ_sk` (`Prop. 8`); critiques Moczydłowski `[81]` on pp. 25–26 solely for weak vs strong normalization and Replacement vs Collection (`non-extensional=0`, `numerical existence=0`). **0 collision.**

## Web Checks (`search_web`, 8 queries)

- Checked `0711.2546` / `LMCS-4(2:1)2008`, `Normalization of IZF with Replacement`, `Investigations on Sets and Types` (Cornell 2007 PhD), `Unifying Sets and Programs via Dependent Types` (*LFCS 2009* / *APAL* `163(6):789–808`, 2012), `Miquel IZ_sk`, `Naibo 2013` (*Le statut dynamique des axiomes*, philosophy/verificationism), `Normalization of intuitionistic set theories`, and `Istre 2017` (*Normalized naive set theory*, non-classical/relevant naive comprehension). **0 prior resolutions found.**

## Disclosed Residuals

- **Blocked / paywalled / unread secondary works (not bypassed):**
  - `ir.canterbury.ac.nz` (`Istre 2017`, *"Normalized naive set theory"*): `HTTP 403` (verified via web summary as paraconsistent/non-transitive naive comprehension).
  - Paywalled / unread: Moczydłowski (*Investigations on Sets and Types*, Cornell 2007 PhD; *LFCS 2009* / *APAL* `163(6):789–808` 2012; *LICS 2007* `10.1109/LICS.2007.7`; *LFCS 2007* `10.1007/978-3-540-72734-7_11`; Constable–Moczydłowski *2006* `10.1007/11814771_16`), Naibo (2013 PhD thesis, philosophy of axioms), `S2 CorpusId:15247343` (*"Normalization of intuitionistic set theories"*).
- **`DataCite`:** `"Normalization of IZF with Replacement"` `total=1` detail fetch timed out (likely the VoR record itself).
- **Skipped anti-bot sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance shell).
- **Fuzzy tails:** `LTS` (`31`/`3908`/`5`).
- **Scope note:** Proves the explicit "more specifically" conjecture using the closed term $\bigcup\emptyset$ inside $\varphi$; term-free $\varphi$ for intuitionistic $\mathrm{IZF}_R^-$ and arbitrary non-extensional set theories remain open and disclosed.
