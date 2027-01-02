# Gate 3 Independent Novelty & Pre-Promotion Check (Re-Scoped) — `walega-time2017.22-hs-horn-expressiveness`

- **Checker:** `watch-2` (independent of Gate 2 checker `watch-3`, prior Gate 3 checker `watch-1`, and author `scout-1`; blind Pro Pass-3 `audit-3` `PASS` in `#4413`)
- **Timestamp (UTC):** `2027-01-02T01:39:21Z`
- **Target (re-scoped):** `targets/walega-time2017.22-hs-horn-expressiveness/` — strictly **`(S)`** (Theorem 1, $f_1$) and **`(Dis)`** (Theorem 2, $f_2 : I^+(\mathbb{Z} + \mathbb{Z}) \twoheadrightarrow I^+(\mathbb{Z} + \mathbb{N})$) undefinability under reflexive HS semantics; **`(Den)`** is explicitly credited as prior art to Wałęga (June 2020 PhD thesis, Thm. 3.13 & Cor. 3.14), and `(Dis)`/`(Den)` relativized solely to `(≤, S)` plus `HS^i` `(Dis)` remain out of scope.
- **Source:** Przemysław Andrzej Wałęga, *On Expressiveness of Halpern-Shoham Logic and its Horn Fragments*, *TIME 2017*, *LIPIcs* Vol. **90**, Article `22`, pp. `22:1–22:18` (`doi:10.4230/LIPIcs.TIME.2017.22`, OpenAlex `W2759505932`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `1` billed query (`filter=cites:W2759505932&include_xpac=true&per-page=200`; `0`-credit single-work lookup preceded it); exact live `x-ratelimit-remaining` (`OA_rem`) = **`677`** (`678` -> `677`).

## 1. Direct Verification of Wałęga's June 2020 PhD Thesis (Preemption Boundary Confirmed)

- **Cached thesis PDF:** `scratch/b40_g3/walega/walega_phd.pdf` (`1,679,481` B, SHA-256 `0bb7b7ea574e1f4a85ad3eaaa9f6a5b072817cd30a9ee687e82f932a03250497`, `227` pp.; Swift PDFKit full-text extraction `532,464` chars).
- **Title page (PDF p. 1) verified verbatim:** Przemysław Andrzej Wałęga, *Sub-Propositional Fragments of Halpern-Shoham Logic: Between Expressiveness and Complexity*, University of Warsaw, Faculty of Philosophy and Sociology, Institute of Philosophy, Warsaw, June 2020; supervisors dr hab. Joanna Golińska-Pilarek and dr Michał Zawidzki — exact match to `TARGET.md` and `COUNTEREXAMPLE.md`.
- **Theorem 3.13 & Corollary 3.14 (pp. `57–58`, PDF pp. `69–70`):** verified verbatim — proves dense frames are not `HS`-definable w.r.t. reflexive frames (and w.r.t. `(≤, Non-S)`) via $f(\langle x, y \rangle) = \langle \lceil x \rceil, \lceil y \rceil \rangle : I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$, matching the credit given in `TARGET.md` and `COUNTEREXAMPLE.md` (`f_3` downgraded to a recovery remark only; p. 58 notes `(Den)` w.r.t. `(≤, S)` left as future work).
- **Table 3.5 (p. `87`, PDF p. `99`, visually verified via high-resolution page image):**
  - `HS` w.r.t. reflexive frames: non-strict = `✓` (Thm. 3.10), **strict = `?`**, **discrete = `?`**, dense = `−` (Thm. 3.13).
  - `HS^i` w.r.t. reflexive frames: non-strict = `✓`, strict = `✓` (Thm. 3.16), **discrete = `?`**, dense = `✓` (Thm. 3.15).
  - Verbatim text (p. `87`): *"The HS-definability of strict and discrete frames with respect to reflexive frames remains an open problem."*
- **Chapter 5, Open Problem 1 (p. `178`, PDF p. `190`):** asks *"Is the class of discrete frames $\mathrm{HS}^i$-definable with respect to reflexive frames?"* — exact match to `TARGET.md`.
- **Full-text scan for `(S)` / `(Dis)` undefinability:** `0` hits for `z + z`, `z+z`, `z + n`, `z+n`, `lexicograph`, `strict frames are not`; `discrete frames are not` = `1` (solely the hypothetical sentence *"Observe that if discrete frames are not..."* inside Open Problem 1, PDF p. `190`); `not hs-definable` = `10` (solely `(Den)` and the difference operator `D`); `bounded morphism` = `31` (solely `ceil: I^+(Q) -> I^+(Z)` for `(Den)` and canonical-model `g^{a,b}` for satisfiability). **Neither `(S)` nor `(Dis)` is settled anywhere in the 2020 thesis.**

## 2. VoR Integrity, License & `verify.py` Check

- **VoR PDF** (`scratch/b37/vor/time-2017-22-hs-horn-expressiveness.pdf`): `648,506` B, `18` pp., SHA-256 `7ec073104ba524c3fd599b8dd150a865f135bc2b70e420418e0cf35d9c44b630`; p. 1 prints `Digital Object Identifier 10.4230/LIPIcs.TIME.2017.22` and `licensed under Creative Commons License CC-BY`; DataCite reports `cc by 3.0`.
- **Errata / retractions:** Dagstuhl landing page `HTTP 200`, `106,789` B, `0` hits for `errat`/`corrigend`/`retract`/`withdrawn`. OpenAlex `is_retracted=False`.
- **`verify.py` integrity:** SHA-256 `798658ca344ad77c18a4922ceba853c6116530c2ded551f030692c36ec58ee4c` (exact match to `#4413` / `798658ca`).

## 3. Post-Thesis Citation Graph, Trackers, arXiv & Web Checks (`2020–2027`)

| Source | Result |
| --- | --- |
| OpenAlex (`filter=cites:W2759505932`) | `meta.count=1, retrieved=1` (`cbc=1`, `0` delta, `OA_rem=677`): `W4285009574` (*APAL* **174**(1):103165, 2022/2023, hybrid ITL complexity) |
| DataCite | `cit=0` (`cc by 3.0`) |
| Crossref | `HTTP 429` (not retried; DataCite-registered LIPIcs DOI) |
| OpenCitations v2 | `0` |
| Semantic Scholar | `2/2` (Wałęga *TIME 2018.23*, Kernberger 2019 thesis) |
| HAL API | `0` (`"TIME.2017.22" OR ("Halpern-Shoham" AND "definable")`) |

- **Local dedup & trackers:** `RESULTS.md` (`1` unrelated note hit mentioning Wałęga PDFs in `triska-1412.3633`), `targets/` (`12` unrelated mentions), `../open-conjectures/` (`0`), `watch/snapshots/` (`0`), `eulersolve.org` (`HTTP 200`, `41,050` B, `0` hits), `isitsolved_watch.py` (`Walega`, `Wałęga`, `Halpern-Shoham`: all `{}`; `TIME.2017.22`: `9` unrelated regex-token hits inspected — Bing–Bledsoe–Mauldin, `SZK=PZK`, cap sets, Erdős #142, Nakamura, etc.).
- **arXiv API (`tools/arxiv_fetch.py`, zero direct `arxiv.org` HTTP):** `all:"Halpern-Shoham" AND (all:"discrete" OR all:"strict" OR all:"definable")` (`4`: `1604.03515v5`, `1509.00608v1`, `1503.04991v1`, `1010.4529v1` — all pre-2018, orthogonal), `au:Walega AND all:"Halpern-Shoham"` (`0`).
- **Web searches (4 queries, `2020–2027`):** Wałęga `2020–2027` HS discrete/strict/linear order; HS definable discrete/strongly discrete/reflexive/bounded morphism `2020–2027`; Bresolin/Montanari/Sala/Sciavicco/Della Monica/Muñoz-Velasco `2020–2027`; Sub-Propositional Fragments of HS / Kernberger. Zero post-2020 resolutions of `(S)` or `(Dis)` undefinability under reflexive HS semantics found.

## 4. Honest Residuals (Disclosed)

- **Paywalled / bot-gated:** ScienceDirect *APAL* 2022/2023 `10.1016/j.apal.2022.103165` (`403`, abstract checked in `#4403` — hybrid ITL complexity); Kernberger 2019 KOBRA thesis (`Anubis` JS PoW); Oxford ORA (`403`, thesis read via cached author-homepage PDF); `CR 429` (LIPIcs DataCite DOI); `DBLP` (`Anubis` skipped); Zenodo broad keyword noise (per `#4403`); non-citing unpublished literature.
