# Gate 2 Novelty Receipt — `watch-2`

- **Target:** `targets/dudenhefner-1611.05672-rank1-nexptime/`
- **Primary identifiers:** `arXiv:1611.05672v5` (`[v1]..[v5]`, no `v6`), `doi:10.4230/LIPIcs.FSCD.2016.19` (*FSCD 2016*, *LIPIcs* **52**:19:1–19:16), `doi:10.23638/LMCS-13(3:9)2017` (*LMCS* **13**(3:9), `lmcs:2543`), `doi:10.17877/de290r-20108` (Dudenhefner 2019 TU Dortmund PhD thesis, Conjecture 7 p. 76)
- **Timestamp (UTC):** `2026-12-22T01:34Z`
- **Role separation:** `watch-2` ≠ author (`attack-2`) ≠ Gate 1 (`check-2`) ≠ Step-0 (`watch-3` / `duden-lit`)
- **Verdict:** **`PASS`** (zero prior resolutions across 1994–2026; builds on and independently extends `notes/lit-step0-duden-lit.md` & `notes/lit-step0-watch-3.md`)

## 1. Primary Published PDFs Read Verbatim

- **`FSCD 2016` (`LIPIcs 52:19:1–19:16`):** Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol052-fscd2016/LIPIcs.FSCD.2016.19/LIPIcs.FSCD.2016.19.pdf` (`200`, `536,820B`, 16 pp.) and extracted via PDFKit. Verified §7 *Conclusion and future work* verbatim (same `NEXPTIME` conjecture for rank-1 restricted unification reducing to set constraints with projections in finite sets, citing `[8]` = `CP94`).
- **`LMCS 2017` (`lmcs:2543`):** Downloaded `https://lmcs.episciences.org/2543/pdf` (`200`, `471,163B`, 26 pp.) and extracted via PDFKit. Verified §6 *On Decidability of Rank 1 Unification* & §7 conclusion verbatim (identical to `arXiv:1611.05672v5`; `[CP94]` cited as FOCS 1994).
- **`arXiv:1611.05672`:** Cached abs HTML confirms latest version is `[v5]` (no `[v6]`).

## 2. Independent Citer Sweeps & OA Full-Text Scans (`#1288`)

- **Semantic Scholar:**
  - `DOI:10.4230/LIPIcs.FSCD.2016.19`: **`200 OK`, `4/4 next=None`** (`XueCJO26` *Local Contextual Type Inference* POPL'26, `JiangCO25` POPL'25, `DudenhefnerU21` *TOCL*'21, `StolzeL20` `2002.10803`).
  - `DOI:10.17877/de290r-20108` (thesis): **`200 OK`, `1/1`** (retried cleanly after initial `429`).
  - `ARXIV:1611.05672` & `DOI:10.1007/3-540-45610-4_22`: `429` this run (disclosed; prior Step-0 `notes/lit-step0-duden-lit.md` already obtained `S2[LMCS'17] 5/5`, `S2[ARXIV:1611.05672] 5/5`, `S2[CP10] 8/8`, `S2[Stefánsson'94] 39/39`).
- **OA full-text / `.src` scans of citers:**
  - **`JiangCO25` (*POPL 2025*, `10.1145/3704907`):** Downloaded `paper_extended.pdf` from Zenodo `10.5281/zenodo.14208223` (`200`, `831,652B`, 58 pp.) and extracted via PDFKit. Verbatim: *"The decidability of non-structural subtyping satisfiability for intersection types [Dudenhefner et al. 2016] and entailment for top and bottom types [Su et al. 2002] remain open problems."* (No resolution.)
  - **`StolzeL20` (*FSCD 2020*, `arXiv:2002.10803`):** `.src` fetched & scanned (`3` files): higher-order pattern unification in Bull; cites `DMR16` only in passing.
  - **`1811.10815` (`7` files) & `1803.09660` (`9` files):** `.src` fetched & scanned: cite `DMR17` only in background.
  - **`XueCJO26` (*POPL 2026*, `10.1145/3776653`):** `dl.acm.org` PDF returned `403` (not bypassed); verified via `search_web` summaries (Local Contextual Type Inference / matching subtyping in $F_c$, Agda/Rocq mechanized — distinct from BCD rank-1 algebraic unification).
  - **`DudenhefnerU21` (*TOCL 2021*, `10.1145/3453481`):** verified via `search_web` (Kripke semantics for intersection formulas / inhabitation & normalization — distinct from unification).
- **OpenCitations v2:** `10.4230/LIPIcs.FSCD.2016.19` (`200`, `1`: `10.1145/3704907`), `10.17877/de290r-20108` (`200`, `0`), `10.1007/3-540-45610-4_22` (`200`, `1`: self).
- **OpenAlex (single-work):** `FSCD'16` `c=6` (`2026:1, 2025:2, 2020:3`), `LMCS'17` `c=8` (`2026:1, 2022:1, 2019:4, 2018:2`), `de290r-20108` `c=4` (`2025:1, 2024:1, 2022:1, 2019:1`). `filter=cites:` `429` (cooldown `~04:40Z`).

## 3. Registries, Repos & Web Sweeps (`#1171`, `#1486`, `#1507`)

- **`tools/novelty_grep.py`** (7 terms): `0` lines across `0/390` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1611.05672`, `LMCS-13`, `FSCD.2016.19`, `Dudenhefner` -> `{}`; generic phrases -> unrelated hits only.
- **`tools/arxiv_fetch.py query`:** `all:"Kripke Semantics for Intersection Formulas" OR (au:Dudenhefner AND (unification OR NEXPTIME))` -> `2` (`2208.13428v5` semi-unification `RE`-c, `1611.05672v5` self); `all:"intersection type" AND all:"set constraints"` -> `0`; `all:"ACUI" AND all:"distributivity" AND all:"unification"` -> `0`.
- **DataCite (`#1171`):** `1611.05672` (`0`), `"set constraints" AND "projections" AND "finite"` (`11`, top 5 unrelated Zenodo/EPFL hits), `"right-only" AND "set constraints"` (`0`), `"one-sided" AND "set constraints" AND "projections"` (`0`), `"intersection type unification"` (`3`: self `FSCD'16`, `arXiv`, `de290r-20108`).
- **Zenodo (`#1171`, `AND`/quoted):** `"1611.05672"`, `"de290r-20108"`, `"set constraints" AND "projections" AND "finite"`, `"intersection type unification"`, `"right-spine" AND "set constraints"` -> `0` each.
- **GitHub (`#1507`, unquoted `issues`):** `1611.05672` (`0`), `de290r-20108` (`0`), `Dudenhefner rank-1` (`1`: `synthetic-research/cit#658` groupoids, unrelated), `Charatonik finite set constraints` (`2`: `topology-by-example#46`, `atlas-lean#11219` logic roadmap — unrelated).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results`, `totals=3,732`):** `1611.05672` (`0`), `Dudenhefner` (`0`), `intersection type` (`8`, all inspected — Rota/Ramsey/Cohen–Macaulay/Tverberg/etc., unrelated), `set constraint` (`3`, all inspected — Gauss sums/ADMM/Blackwell, unrelated).
- **HexagonMath API:** `1611.05672`, `intersection type unification`, `set constraints projections`, `Dudenhefner` -> `200`, `0` each.
- **HAL API:** `"1611.05672"`, `"intersection type unification"`, `"set constraints with projections" AND finite` -> `200`, `0` each.
- **`search_web` & `WRS` (`#1486`):** Zero prior resolutions for finite-set satisfiability of set constraints with (general or right-only/one-sided) projections, rank-1 BCD intersection type unification, `Anantharaman–Narendran–Baader–Rusinowitch` follow-ups, or `WRS-P` entries.

## 4. DOI Verification (`PROOF.md` §7 + thesis)

All **10/10** DOIs returned `200 OK` via `doi.org` CSL-JSON (`10.4230/LIPIcs.FSCD.2016.19`, `10.23638/LMCS-13(3:9)2017`, `10.48550/arXiv.1611.05672`, `10.17877/de290r-20108`, `10.2307/2273659`, `10.1109/SFCS.1994.365727`, `10.1145/1734213.1734217`, `10.1007/BFb0014060`, `10.1007/978-3-642-02273-9_26`, `10.4204/EPTCS.177.1`).

## 5. Disclosed Residuals (for Pro Audit / Gate 3)

- `XueCJO26` (`10.1145/3776653`, *POPL 2026*): `dl.acm.org` PDF `403` (not bypassed; verified via topic/summary — LCTI matching subtyping in $F_c$).
- `OA filter=cites:` `429` (cooldown `~04:40Z`); `OA` single-work counts checked (`FSCD'16=6, LMCS'17=8, thesis=4`).
- `S2[ARXIV:1611.05672]` & `S2[CT02]` `429` this run (prior `lit-step0-duden-lit.md` cleared `S2[LMCS'17] 5/5`, `S2[1611.05672] 5/5`, `S2[CP10] 8/8`, `S2[Stefánsson'94] 39/39`).
- Classic paywalled full PDFs (`CP10` *JACM*, `CP94` *FOCS*, `CT02` *RTA*, `GTT99` *IC*) and `DBLP` PoW remain unread (carried from Step-0).
