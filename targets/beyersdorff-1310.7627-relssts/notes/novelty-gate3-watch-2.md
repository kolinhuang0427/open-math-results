# Gate 3 Final Novelty Check — `watch-2`

- **Target:** `targets/beyersdorff-1310.7627-relssts/`
- **Source:** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (17 Feb 2014; *SAT 2014*, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`), §3.2 Thm 3.20 (`thm:relssts`, `rs(F) <= 3 ss(F) - 2`) & Quest 3.21 (`que:relssts`, *"Is the factor 3 in Theorem 3.20 optimal?"*).
- **Candidate claims:** Thm 1 (`hd(F) <= floor(c(F)/2)`, `ts(F) <= floor(c(F)/2)+1`), Thm 2 (`rs(F) <= floor((5/2) ss(F)) - 2` integrated erasure; `<= floor((5/2) ss(F)) - 1` separate erasure), Thm 3 (`ss(F) <= 4 => rs(F) <= 6`); Item 1 (`rs(F) = ss(F)`?) disclosed open.
- **Checked UTC:** `2026-12-20T22:08:53Z`–`2026-12-20T22:10:09Z`
- **Role separation:** Author = `attack-1`; Gate 2 = `watch-1` (`notes/novelty-gate2-watch-1.md`); Blind auditor = `audit-1` (`AUDIT.md`); Gate 3 = `watch-2` (fresh).
- **Verdict:** **PASS** (0 prior proofs of `hd(F) <= floor(c(F)/2)`, `rs(F) <= floor((5/2) ss(F)) - 2`, or `ss(F) <= 4 => rs(F) <= 6`, and 0 prior refutations of factor-3 optimality in BK's integrated-erasure model found across all covered sources; all residuals disclosed below).

## 1. Local & Tracker Checks
- `tools/novelty_grep.py "1310.7627" "978-3-319-09284-3_13" "relssts" "semantic space" "Horton-Strahler" "hardness measure"`: 4 hits across 1/250 files — all our own sibling `isitsolved` claims on `1310.7627` (`con:whdephp`, etc.).
- `tools/isitsolved_watch.py query`: `"1310.7627"` (`7` `outclaim` hits, all sibling `open-math-results` claims), `"Beyersdorff"` (`4` `outclaim` + `1` `receipt` `Beyersdorff2013SemSpaceWHardness` = `con:ss3`), `"Kullmann"` (`4` `outclaim` + `3` `receipt`, none on `que:relssts`).

## 2. Live arXiv (`tools/arxiv_fetch.py`) & `2608.06443` Scan
- `abs 1310.7627` (`v2`, `2014-02-17`); live queries:
  - `all:"semantic space" AND all:"resolution space"` -> `0`.
  - `all:"1310.7627" OR (all:"Horton-Strahler" AND all:"resolution")` -> `0`.
  - `all:"tree-like resolution" AND all:"clause space" AND all:"clauses"` -> `1` (`2608.06443v1`, Jaser & Torán, Aug 2026).
- **Freshly fetched & full `.tex`/`.bib` scanned `2608.06443`** (*The blue pebbling cost and the space in tree-like and negative Resolution*, Jaser & Torán, 6 Aug 2026): proves blue pebbling characterization of tree-like clause space and `n+2` upper bound in N-Resolution (`newversion-3.tex:695`); **0** hits for `Beyersdorff`, `1310.7627`, `semantic space`, `Horton-Strahler`, `c(F)/2`, `|F|/2`, or `5/2`.

## 3. Complete Citation Indexes & Registry Checks
- **Semantic Scholar (`200 OK`, `next=None`):**
  - `DOI:10.1007/978-3-319-09284-3_13`: **`19/19`** citers (**zero 2024–2026 citers**; latest is `Papamakarios & Razborov 2022/2023`, `LIPIcs.ICALP.2022.100`, already checked at Gate 2 / audit).
  - `ARXIV:1310.7627`: **`8/8`** citers (latest is `Bonacina 2016`, `LIPIcs.ICALP.2016.56`).
- **OpenAlex single-work checks (`200 OK`; `filter=cites:` `429` until `2026-12-21T04:40Z`):**
  - **`W1963246346`** (`10.1007/978-3-319-09284-3_13`): `cited_by_count=20` (`2023:1, 2022:2, 2021:1, 2020:2, 2019:1, 2017:4, 2016:4, 2015:3, 2014:2`; zero 2024–2026!).
  - **`W4301183891`** (`10.48550/arXiv.1310.7627`): `cited_by_count=10` (`2021:1, 2016:2, 2014:4, 2013:2`; zero 2022–2026!).
- **OpenCitations v2 (`200 OK`):** `10.1007/978-3-319-09284-3_13` -> `6` citers (all 2015–2021, incl. `suthesis.57815`, all in S2 or QBF); `10.48550/arXiv.1310.7627` -> `0`.
- **CrossRef direct DOI (`200 OK`):** `10.1007/978-3-319-09284-3_13`, `page=170-187`, `is-referenced-by-count=5`.
- **HexagonMath (`200 OK`):** `0` hits across `"1310.7627"`, `"relssts"`, `"semantic space resolution"`, `"Horton-Strahler resolution"`.
- **Zenodo (`200 OK`):** `0` hits. **Figshare (`200 OK`):** `0` hits.
- **GitHub REST API (`200 OK` on BOTH `issues` and `repositories`):** `0` repos across all 4 queries; `0` issues for `"relssts"`, `"978-3-319-09284-3_13"`, `"semspace" "resspace"`; `1` unrelated false positive for `"1310.7627"` (`metno/emep-ctm#50`, atmospheric model error log).
- **`search_web` (4 queries):** 0 prior proofs of `hd(F) <= floor(c(F)/2)`, `ts(F) <= floor(|F|/2)+1`, or `rs(F) <= (5/2) ss(F) - 2`.

## 4. ABRW02 Model Distinction
- Per blind audit (`AUDIT.md`, verified from Razborov's OA `spaceres.pdf` Thm 3.7), ABRW02's `CSpace <= 2 * CSpace_sem` uses single-clause addition with separate erasure, so it does **not** apply to Beyersdorff–Kullmann's multi-clause integrated-erasure step (`def:spaceres`; black-box gives `4 ss - 2`). `PROOF.md`'s Thm 1–3 directly improve BK's Thm 3.20 in BK's exact model.

## 5. Disclosed Residuals
- **OpenAlex** `filter=cites:` HTTP `429` (shared IP budget exhausted until `2026-12-21T04:40Z`); post-`04:40Z` audit IDs: **`W1963246346`** (`20`, latest `2023:1`), **`W4301183891`** (`10`, latest `2021:1`).
- **Unread paywalled/non-OA PDFs & books:** `ABRW02` *SICOMP* VoR (OA preprint `spaceres.pdf` verified at audit), `Buss & Nordström 2021` Handbook Ch. 10, `Krajíček 2019` (*Proof Complexity*), `Beyersdorff 2019` (`10.4171/009-1/14`), `10.1145/3381881`, `10.1145/3373718.3394793`, `10.1145/3157053`, `10.1137/15M1023269`, `10.1007/978-3-319-15579-1_38`, `10.1016/j.jal.2016.11.004`, `suthesis.57815`, `Vinyals` thesis, `BGNX11`. `dblp` not scraped (Anubis PoW). OEIS not queried (no integer-sequence target).
