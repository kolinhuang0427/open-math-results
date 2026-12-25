# Gate 3 Novelty Audit — `avanzini-1309.2394-lmpo-ps-unsound`

- **Reviewer:** `watch-1` (strictly independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and Pro audit `audit-5`)
- **UTC timestamp:** `2026-12-25T10:08Z`
- **Verdict:** **PASS** (no prior proof, refutation, or `LMPO`+parameter-substitution counterexample found across fresh local dedup, registries, `OpenAlex 24/24`, `OCv2 12/12`, `arXiv API`, `PDFKit` full-text scans of new OA citers, and web checks)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `0/677` lines matched on both target identifier checks (prior to writing this note).
- **`tools/isitsolved_watch.py`:** `{}` on both target queries (`1309.2394`, `LMPO`).
- **`lefttosolve.com`:**
  - `sweep_out.json` broad query: HTTP `200`, `count=5` (unrelated).
  - Fresh `https://lefttosolve.com/api/problems?q=LMPO` (`solvedAsOf: 2026-12-25T10:03:13.374Z`, `formal-conjectures@9097e2f90e66`): HTTP `200`, **`total=0`**.
- **`hexagonmath.org`:** 2 queries, HTTP `200`, **`total=0` / `0`**.
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, **`numFound=0`**.
- **`GitHub` repos / issues:** HTTP `200`, **`total=0` / `0`**.
- **`zenodo`:**
  - `sweep_out.json`: HTTP `200`, `total=19` (broad noise).
  - Exact query `"polynomial path order" OR "LMPO"`: HTTP `200`, `total=7` — all entomology noise (*Corethrella*, *Araucoderus* figures: `zenodo.7012076`, `258702`, `258701`, `8037795`, `258700`, `258703`, `5668879`).
- **`datacite`:**
  - `sweep_out.json`: HTTP `200`, `total=16`.
  - Exact query `"polynomial path order" OR LMPO`: HTTP `200`, `total=19` — self (`10.48550/arxiv.1309.2394`), already-checked siblings (`1201.2553`, `1209.3793`), entomology (*Corethrella*, *Araucoderus*), ML (`LatentMem` `2602.03036`, `3yhm-4q02`, `2502.14643` Margin-Based Preference Optimization, `21227/xhxf-5w90`), and biology (`ATG16L1` `figshare.26888145`). **0 prior solutions.**

## 2. Citation Graph Closure (`OpenAlex 24/24` — New vs. Gate 2!)

Gate 2 (`watch-4`) had held off `OpenAlex` (`HTTP 429`) and closed `OCv2 12/12` + `S2 19/19`. Gate 3 **closed `OpenAlex` in full** on **both** identifiers (unified work ID `W2053054452`):

- **`OA W2053054452` (LMCS DOI `10.2168/LMCS-9(4:9)2013` & arXiv DOI `10.48550/arXiv.1309.2394`):** HTTP `200`, **`24/24` citers** enumerated (identical set on both lookups).
- **`OCv2` (`10.2168/LMCS-9(4:9)2013`):** HTTP `200`, **`12/12`** (unchanged from Gate 2).
- **`Semantic Scholar` (`ARXIV:1309.2394`):** HTTP `429` on 1 shot — stopped cleanly without retry (Gate 2 addendum previously closed `S2 19/19`).
- **`arXiv API` (`all:"LMPO" OR all:"polynomial path order" OR all:1309.2394`):** HTTP `200`, `6` entries — self (`1309.2394v2`), 3 siblings already checked in G2 (`1209.3793v1`, `0904.0981v3`, `1201.2553v2`), and 2 unrelated ML `LMPO` papers (`2502.14643v3`, `2602.03036v2`).

### New / Re-Verified OA Citers Scanned in Full (`PDFKit` `extract.swift`)

Regex: `\blmpo\b|light multiset|parameter subst|pop\*|1309\.2394|lmcs-9\(4:9\)|unsound|counterexample|polynomial path` (plus Japanese terms on JAIST check).

1. **`W7196996276` / `arXiv:2608.04871` (2026)** — *Step Recursion: A Three-Parameter Refinement of the Grzegorczyk Hierarchy* (`539,491 B`, `55 pp.`, `114,951 ch`): `2` hits, **bib-only** (`[5]` Avanzini & Moser 2013 LMCS). **CLEARED.**
2. **`W2613714534` / `doi:10.29007/1nbh` (Frohn & Giesl, LPAR'17 / 2018)** — *Analyzing Runtime Complexity via Innermost Runtime Complexity* (`easychair.org/publications/open/TPg`, `528,058 B`, `20 pp.`, `69,094 ch`): `2` hits, **bib-only** (`[5]` Avanzini & Moser 2013). **CLEARED.**
3. **`W2278369388` / `LIPIcs.RTA.2013.71` (Avanzini & Moser, 2013)** — *Tyrolean Complexity Tool: Features and Usage* (`2,628,934 B`, `10 pp.`, `30,547 ch`): `4` hits — `POP*` / `sPOP*` tool summary and bib `[4]` only (`0` hits for `LMPO`, `parameter subst`, `unsound`, `counterexample`). **CLEARED.**
4. **`W2625677324` / `arXiv:1706.03577` (Powell, 2019)** — *A proof-theoretic study of abstract termination principles* (`207,374 B`, `20 pp.`, `47,900 ch`): `2` hits — passing intro mention + bib `[1]` only. **CLEARED.**
5. **`W2550814208` / `LMCS-13(1:6)2017` (`lmcs.episciences.org/3123/pdf`)** — Kop, Middeldorp & Sternagel (2017), *Complexity of Conditional Term Rewriting* (`659,824 B`, `160,537 ch`): upgraded from G2's zlib scan — **`polynomial path: 1`, `avanzini: 3` (all bib `[2]–[4]`), `lmpo: 0`, `pop*: 0`**. **CLEARED.**

### New OA Abstracts Inspected (Full Text Unavailable / Timed Out)

6. **`W3208910880` / `doi:10.18154/rwth-2018-231555` (Frohn, 2018 PhD thesis)** — *Automatische Komplexitätsanalyse von Reduktionssystemen*: retrieved full `2,972`-char English abstract from OpenAlex (`0` hits for `lmpo|light multiset|parameter subst|pop*|polynomial path|unsound|counterexample`); concerns lower bounds, eager/general evaluation, and non-tail-recursive integer TRSs in AProVE/LoAT. RWTH Aachen PDF (`publications.rwth-aachen.de`) is a known `/fast-challenge/index.js` anti-bot host — **not fetched**.
7. **`W7208271445` (JAIST 2026 thesis)** — *意味経路順序と重み付き経路順序の統合* (*Integration of Semantic Path Orders and Weighted Path Orders*): retrieved full `843`-char English abstract from OpenAlex — generalizes Kamin–Lévy semantic path orders and weighted path orders for termination and reachability analysis (unrelated to `LMPO`+PS soundness for `FP`). Both `dspace.jaist.ac.jp/dspace/bitstream/10119/20584/2/paper.pdf` and `jaist.repo.nii.ac.jp/record/2004612/files/paper.pdf` timed out (`25s`).
8. **Other `OA 24/24` rows already cleared in G2 / G2 addendum:**
   - `W7221780456` (`LIPIcs.FSTTCS.2026.23`) = `arXiv:2610.14739` (G2: `0` hits).
   - `W4415929119` (`LMCS-21(4:19)2025`) = `arXiv:2401.12385` (G2: `0` hits); `W4394002283` (`FoSSaCS'24` prelim) & proceedings volumes `W2808480658`, `W4394002250`, `W7206639279`.
   - `W2984624780` (`EPTCS.311.4` = `1911.06578`, unrelated).
   - `W2343759067` (`LMCS-13(3:8)2017` = `1611.10334`, G2: `0` hits) & `W2963786708` (`FSCD.2016.23` = `1604.08936` prelim).
   - `W148448369` (`I&C'16`), `W2247087096` (`RTA.2013.55`), `W2952181553` (`1302.0973`, G2: `0` hits).
   - `W2020692742` / `W4229927152` (`ICFP'15` = `1506.05043`, G2: `0` hits).
   - `W2162002559` (`TCS'15` = `1201.2553`, G2: asks the same open question).
   - `W1591629320` (Hirokawa & Moser 2014, *Automated Complexity Analysis Based on Context-Sensitive Rewriting*, JAIST `10119/12801` timed out).
   - `W2269082851` (De Carvalho & Simonsen 2014, *An Implicit Characterization of the Polynomial-Time Decidable Sets by Cons-Free Rewriting*, `OA` `ab_len=0`, paywalled).

## 3. Web Searches

1. Avanzini 2013 PhD thesis (*Verifying Polytime Computability Automatically*) query — no prior refutation found.
2. Frohn 2018 PhD thesis query — no prior refutation found.
3. `"LMPO" "parameter substitution" (Avanzini OR Moser OR unsound OR counterexample) 2024..2026` — no 2024–2026 solution or counterexample surfaced (returned general background references on `LMPO`, `POP*_PS`, `sPOP*`).
4. `site:d-nb.info ("LMPO" "parameter substitution" OR "light multiset path order" OR "Verifying Polytime Computability Automatically")` — no refutation or proof found.

## 4. Disclosed Residuals

1. **Timed-out / unretrieved OA PDFs:** `W7208271445` (JAIST 2026 thesis, both `dspace.jaist.ac.jp` and `jaist.repo.nii.ac.jp` timed out; abstract inspected) and `W1591629320` (Hirokawa & Moser 2014, `dspace.jaist.ac.jp` timed out).
2. **Anti-bot / paywalled PDFs not bypassed or read:** `Frohn (2018)` thesis PDF (`publications.rwth-aachen.de`, known `/fast-challenge` host; full `2,972`-ch OA abstract inspected); `Avanzini (2013)` thesis PDF (*Verifying Polytime Computability Automatically*); paywalled hop-1 texts (`W2269082851`, `j.tcs.2015.03.003` journal version, `j.ic.2018.05.007`, `978-3-319-08918-8_18`, `978-3-031-57231-9_4` [expanded `LMCS` version `2401.12385` checked in G2]).
3. **API limits:** `S2` returned HTTP `429` (stopped on 1 shot; G2 addendum closed `19/19`); `Crossref` skipped (cooldown from prior `429`).
4. **Unresolved 2nd-hop IDs:** `74` non-arXiv `OCv2` hop-2 IDs noted in G2 remain unread.
5. **`DBLP`:** Not queried (Anubis PoW).
