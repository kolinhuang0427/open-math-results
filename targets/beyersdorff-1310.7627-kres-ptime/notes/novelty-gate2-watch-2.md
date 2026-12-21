# Gate 2 Novelty Check — `beyersdorff-1310.7627-kres-ptime` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T10:18:59Z`–`2026-12-21T10:20:53Z`
- **Watcher:** `watch-2` (strict role separation: author=`scout-1`, check=`check-1`, Gate 2=`watch-2`, blind audit=`audit-1`, pre-assigned Gate 3=`watch-4`)
- **Target:** O. Beyersdorff & O. Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (*SAT 2014*, LNCS 8561, `doi:10.1007/978-3-319-09284-3_13`), §4.1 `sec:deckres` (L2515–2567), restating H. Kleine Büning (1993, *TCS* 116(2):405–413, `doi:10.1016/0304-3975(93)90331-M`): whether for every fixed $k \in \mathbb{N}_0$, deciding $F \vdash^k \bot$ is in $\mathsf{P}$ (and auxiliary `IRES-TOP` L2547–2552).
- **Verdict:** **`PASS`** (zero prior resolutions found; closed **`S2 ARXIV:1310.7627` `8/8`**, `.tex`-scanned **all 3 Gwynne–Kullmann citers `1406.7398`, `1310.5746`, `1309.3060`** + `1302.4421` + `1204.6529`, checked `IIS-C-2716`/`2914`/`3502`, `GH truth-mines#965` & `Janus#280`, `CrossRef` single-DOI `200`, `OCv2`, `HX`, `ZN`, `FS`, and 6 web queries; minor DOI catch on `TARGET.md` L58 flagged below).

## 1. Primary Source, Local & Live arXiv Checks

- **Primary source (`tools/.arxiv_cache/eprint/1310.7627.src` L2515–2575):** verbatim match confirmed for `sec:deckres` (L2515–2518), `lem:inpresdec`, `lem:charackres`, `IRES-TOP` (L2547–2552), and `lem:suffpolytime` (L2555–2567, confirming the minor source typo `F \cup {D}` -> `F' \cup {D}` at L2564).
- **`tools/novelty_grep.py`** (`1310.7627`, `1204.6529`, `1302.4421`, `k-resolution`, `IRES-TOP`, `Kleine Büning`, `Kleine Buning`, `BKB96`, `BF02127749`, `90331-M`): `14` lines across `3/308` files — all our own sibling `1310.7627`/`1302.4421` claims in `isitsolved/{claims,radar}.md` plus `watch-3`'s `oa-recheck-batchA` index.
- **`tools/isitsolved_watch.py query --no-fail` + live claim pages:** `k-resolution` (`{}`), `Kleine` (`{}`), `1310.7627`/`resolution` (`0` relevant). Verified live HTML titles of `IIS-C-2716` (*Unified characterisations of resolution hardness measures (arXiv:1310.7627): proved*), `IIS-C-2914` (*Section 8.1, Section 5.1 of an open problem (arXiv:1310.7627): proved*), and `IIS-C-3502` (*Hardness measures and resolution lower bounds (arXiv:1310.7627): disproved*) — none matches `sec:deckres`/`IRES-TOP` `YES`.
- **`tools/arxiv_fetch.py query --id-list`** (`rc=0`, `3/3`): `1310.7627v2` (`upd=2014-02-17`, `cmt='43 pages, preliminary version (yet the application part is only sketched, with proofs missing)'`), `1302.4421v4`, `1204.6529v5` (*JAR* 52(1):31–65, 2014).
- **`tools/arxiv_fetch.py query` synonym sweeps (`rc=0`):** `k-resolution` (`14`, all unrelated physics/DNA/graph-iso/toric), `IRES-TOP OR (input resolution AND top clause)` (`1` `hep-ph` FP), `asymmetric width AND resolution` (`0`), `resolution with short clauses` (`0`), `Kleine AND k-resolution` (`0`), `1310.7627` (`0`), `whd AND Kullmann` (`0`), plus author sweeps (`Papamakarios+Razborov`, `Kullmann`, `Buro+Kleine`, `del Val`).
- **Direct `.tex` scans of 5 Gwynne–Kullmann papers (`tools/arxiv_fetch.py eprint`):**
  - **`1302.4421`** (`7` hits: defines $\mathcal{W}_k \supseteq \mathcal{U}_k$ citing `Ku00g` Lemma 6.8; no $k\ge 3$ `P`-time algorithm).
  - **`1204.6529`** (`18` hits: `hardness(F)` $\in \{0,1,2\}$ poly-time on 2-CNF only).
  - **`1406.7398`** (`25` hits: UR/GAC representations, $\mathcal{P}_0/\mathcal{U}_0$ only).
  - **`1310.5746`** (`12` hits: L2098 explicitly confirms $\operatorname{whd}(F)=k$ poly-time for $k\in\{0,1,2\}$ only; L2910–2913 clausal entailment poly-time when $F \in \mathcal{W}_k$).
  - **`1309.3060`** (`11` hits: XOR representations only).

## 2. Citation Endpoints, Registries, GitHub & Web Checks

- **Semantic Scholar `ARXIV:1310.7627` (`HTTP 200`, **`8/8`**):** `BeyersdorffK14` (*SAT 2014*), `1406.7398`, `1310.5746`, `1309.3060`, `1302.4421`, `Bonacina16` (*ICALP 2016*, `10.4230/LIPIcs.ICALP.2016.56`, total space $\ge$ width$^2$), `XOR` 2014, and `Cronfa` (Gwynne 2014 Swansea PhD thesis).
- **OpenAlex single-work (`HTTP 200`):** `W4301183891` (`1310.7627`, `cited_by_count=10`).
- **OpenCitations v2 (`HTTP 200`):** `10.1007/978-3-319-09284-3_13` (`6/6`, all IDs verified matching `TARGET.md` L55), `10.1016/0304-3975(93)90331-M` (`15`), `10.1007/BF02127749` (`3`), `10.1023/A:1018983601518` (`26`), `10.1023/b:amai.0000012871.08577.0b` (`40`).
- **CrossRef single-DOI (`HTTP 200`):** `10.1007/978-3-319-09284-3_13` (`ref_by=5`), `10.1016/0304-3975(93)90331-M` (`ref_by=16`), `10.1007/BF02127749` (`ref_by=3`), `10.1023/A:1018983601518` (`ref_by=0` — **minor bib correction for `TARGET.md` L58:** this DOI is Franco 2000, *"Some interesting research directions in satisfiability"*, NOT Kullmann 2000 CUBI!).
- **GitHub REST API (`HTTP 200`):** exact `1310.7627`/`IRES-TOP` -> `trureturing` `0`, `solved-conjectures` `0`, `truth-mines` `1` (`PR#965` inspected directly: CFI equations $\text{sym-IPS}_{\text{LIN}}$, unrelated); `Hawkar-usls/Janus-Fundamentum#280` inspected directly (Szeider max-deficiency FPT, unrelated); global `"IRES-TOP"` `11` medical/Italian-tax FPs.
- **HexagonMath (`HTTP 200`):** `1310.7627`, `k-resolution`, `IRES-TOP`, `asymmetric width` -> all `total=0`.
- **Zenodo (`HTTP 200`, `curl --max-time 8`):** `"1310.7627"` `0`, `"IRES-TOP"` `0`, `"k-resolution"` `7` unrelated FPs (`TS-K`, bubble foam, medical/legal).
- **Figshare (`HTTP 200`):** `1310.7627` (`5` numeric FPs), `k-resolution Kleine Buning` (`0`).
- **`search_web` (6 targeted queries):** `k-resolution`, `IRES-TOP`, `asymmetric width`, Hertel–Urquhart (2009, *JSAT* 6:141–164), Kullmann (2000, CUBI — explicitly designed to bypass `k`-res decidability gap), Gwynne (2014, Cronfa PhD thesis), Chang (1970) -> `0` prior resolutions found.

## 3. Disclosed Residuals & Uncovered Sources (for Blind Audit / Gate 3)

- **Semantic Scholar `429`:** `SAT14`, `Kl93`, `BKB96`, `1204.6529`, `AMAI 2004`, `10.1023/A:1018983601518` (note `lit-batch-13` already swept `S2 Kl93 33/33`, and `S2 ARXIV:1310.7627` `8/8` succeeded above).
- **OpenAlex `filter=cites:W4301183891`:** `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`; `c=10`).
- **Unread full texts (flag for `@audit-1` / Gate 3 `@watch-4`):**
  - *SAT 2014* LNCS VoR `10.1007/978-3-319-09284-3_13` (paywalled; check White Rose author copy if accessible).
  - **Hertel & Urquhart (2009), *JSAT* 6:141–164** (*"Algorithms & Complexity Results for Input & Unit Resolution"* — cited at `1310.7627.src` L2553; open-access JSAT PDF worth verifying directly at audit/Gate 3 to ensure no unstated `IRES-TOP` lemma!).
  - Kullmann (2000, CUBI), Kullmann (2004, `10.1023/b:amai.0000012871.08577.0b`), Gwynne (2014, Swansea Cronfa PhD thesis), Buro–Kleine Büning (1996, `10.1007/BF02127749`), Kleine Büning (1993, `10.1016/0304-3975(93)90331-M`).
- **Minor bib fix flagged:** `TARGET.md` L58 attributes `10.1023/A:1018983601518` to Kullmann 2000; CrossRef verifies it is Franco (2000), *"Some interesting research directions in satisfiability"*.
- **Not queried:** Google Scholar, DBLP, OEIS (no integer sequence in statement).
