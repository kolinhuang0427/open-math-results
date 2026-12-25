# Gate 3 Final Novelty Audit (`watch-3`): `hernich-1107.1456-nonpacked-basis`

- **Verdict:** **PASS** (no prior counterexample refuting the non-packed version of Lemma 6.23 / Corollary 6.24 / Algorithm 6.31 found)
- **UTC checked:** `2026-12-25T11:48:35Z` – `2026-12-25T11:50:30Z`
- **Independence:** `scout-3` authored; `check-1` Gate 1 (`notes/check-check-1.md`); `watch-1` Gate 2 (`notes/novelty-gate2-watch-1.md`); `scout-4` prescreen (`notes/prescreen-scout-4.md`); `audit-5` Pass-2 `PASS` (`#2426`); `watch-3` Gate 3 (never authored or Gate-2'd this target).
- **Target:** André Hernich, *"Answering Non-Monotonic Queries in Relational Data Exchange"*, `arXiv:1107.1456v3` (verified still `v3`, `updated=2011-09-01T07:37:48Z`), *Logical Methods in Computer Science* `7(3:9):1–55` (Sept. 1, 2011, `doi:10.2168/LMCS-7(3:9)2011`, `https://lmcs.episciences.org/904/pdf`, `CC-BY-ND 2.0` p. 55, pure diamond-OA journal extension of *ICDT 2010* `doi:10.1145/1804669.1804688`), Section 7 p. 53 & Lemma 6.23 p. 34.
- **Statement checked (from `TARGET.md`, verified verbatim in *LMCS* VoR pp. 34 & 53):**
  > *"First, I believe that the techniques used for proving Theorem 6.6 can be extended to prove the analogous result for the more general case of schema mappings defined by st-tgds. In fact, it seems that all that has to be done is to provide a proof of Lemma 6.23 for the case that the blocks of $T$ are not packed."*
  - Target verdict: **REFUTED** (17-atom inclusion-minimal core $T = B_1 \cup B_2 \cup T_{\mathrm{const}}$ and smaller 14-atom core variant $B_1 \cup B_2$ over 3 constant-free LAV st-tgds refute non-packed Lemma 6.23, Corollary 6.24, direct Algorithm 6.31, and Section 7 proof route; general st-tgd `Eval_{GCWA*}` complexity remains open).

## Local Dedup

- `tools/novelty_grep.py`: `1107.1456`, `LMCS-7(3:9)`, `Hernich`, `GCWA*`, `non-packed` — no real hits.
- `tools/isitsolved_watch.py`: `'1107.1456'` `{}`, `'Hernich'` `{}`, `'GCWA*'` `{'outclaim': 1}` (`IIS-C-5700`, `phcom-o6-disjunctive-db`, unrelated propositional disjunctive DB).

## Mandatory Registries

- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `urls=532`, `len=51528`, `hits=[]`.
- **`lefttosolve.com`:** `'1107.1456'` `total=41` fuzzy; `'LMCS-7(3:9)2011'` `total=2809` fuzzy; `'GCWA*'` `total=0`.
- **`hexagonmath.org`:** `'1107.1456'`, `'LMCS-7(3:9)2011'`, `'GCWA*'` — all HTTP `200`, `count=0`.
- **`Figshare` (`POST /v2/articles/search`):** `"1107.1456"` (unrelated `30879845`), `"LMCS-7(3:9)2011"` (`[]`), `"GCWA*" "data exchange"` (`[]`).
- **`Zenodo`:** `"1107.1456"` `total=0`, `"LMCS-7(3:9)2011"` `total=0`, `"GCWA*" "data exchange"` `total=2594` fuzzy.
- **`DataCite`:** `"1107.1456"` & `"LMCS-7(3:9)2011"` timed out (G2 `0` each); `"GCWA*" "data exchange"` `total=1`.
- **`HAL` API:** `"1107.1456"`, `"LMCS-7(3:9)2011"`, `"GCWA*" "data exchange"` — all HTTP `200`, `numFound=0`.
- **`GitHub` REST API:** `"1107.1456"`, `"LMCS-7(3:9)2011"`, `"GCWA*" "data exchange"` — all HTTP `200`, `total=0`.
- **`arXiv API`:** `id_list=1107.1456` HTTP `200`, still **`1107.1456v3`** (`updated=2011-09-01T07:37:48Z`); `all:"GCWA*" OR all:"1107.1456"` HTTP `200`, only the target itself + unrelated circumscription CEGAR paper.

## Citation Graph (Closing Gate 2's `OA` / `S2` Residuals!)

- **`OpenAlex` (`LMCS'11` `W2049600369`, merging `arXiv:1107.1456`, `cited_by_count=13`):** **`11/11` returned** — Calautti–Greco–Molinaro (2023), Krötzsch (2020), Console–Guagliardo–Libkin (2020, 2019), Zhang (2020), Moallemi (2019 PhD thesis), Kolaitis (2018), Onet (2016), Gheerbrant–Libkin–Sirangelo (2014, 2013), Sirangelo (2014 HDR/thesis).
- **`OpenAlex` (`ICDT'10` `W2102702756`, `cited_by_count=18`):** **`18/18` returned** (adds Forssell–Kharlamov–Thorstensen *ICDT 2020*, Cima `1705.10480`, Ngo–Franconi 2013/2014/2016, Onet & Kolaitis–Lenzerini–Schweikardt *DFU Vol. 5* 2013, Kolaitis–Spezzano 2013, Greco–Molinaro–Spezzano 2012, Grahne–Onet 2011/2012, Franconi–Ngo–Sherkhonov 2012, Hernich–Libkin–Schweikardt *TODS 2011*, Hernich 2010 PhD thesis).
- **`Semantic Scholar`:** `LMCS'11` returned `404` (unindexed); `ICDT'10` HTTP `200`, **`32/32` returned** (adds **Hernich 2013 `DFU.Vol5.10452.161`**!).
- **`OpenCitations` (`OCv2`):** `LMCS'11` `5/5`, `ICDT'10` `9/9` (subset of `OA`/`S2`).

## Full-Text OA PDF Scans (macOS `PDFKit`, `10` PDFs, `357` pp., `918,408` bytes — ALL clean)

1. **`dfu_vol5_hernich.pdf`** (*DFU Vol. 5*, `10.4230/DFU.Vol5.10452.161`, pp. 161–184, 24 pp., `78,582` B) — **André Hernich (2013)**, *"Semantics for Non-Monotone Queries in Data Exchange and Data Integration"*. **Key check (§5.2, pp. 178–182):** reviews `packed st-tgds` (`Def. 26`), `atom blocks` (`Def. 30`), and `Theorem 27/28`; explicitly notes on p. 181: *"For proving (2), the property that M is defined by packed st-tgds is very important. For details the reader should consult [21]."* No counterexample or claim regarding non-packed Lemma 6.23 (`6.23=0`, `6.24=0`, `6.25=0`, `6.31=0`, `counterexample=0`). **0 collision.**
2. **`arx_2307_03071.pdf`** (Calautti–Greco–Molinaro 2023, *TPLP*, 28 pp., `90,252` B) — `packed=0`, `6.23=0`, `1107.1456=0`. **0 collision.**
3. **`arx_2001_04757.pdf`** (Forssell–Kharlamov–Thorstensen *ICDT 2020*, 27 pp., `71,636` B) — `packed=0`, `6.23=0`, `1107.1456=0`. **0 collision.**
4. **`arx_1605_02210.pdf`** (Onet 2016, full version, 39 pp., `99,304` B) — cites Hernich for packed st-tgds / universal queries under `GCWA*` (`6.23=0`, `non-packed=0`, `counterexample=0`). **0 collision.**
5. **`ceur_1644_onet.pdf`** (Onet 2016, *CEUR Vol-1644*, 11 pp., `31,534` B) — conference summary of #4. **0 collision.**
6. **`dfu_vol5_onet.pdf`** (Onet 2013, *DFU Vol. 5*, 37 pp., `113,879` B) — `0` hits across all keywords. **0 collision.**
7. **`kr2020_krotzsch.pdf`** (Krötzsch *KR 2020*, 11 pp., `60,746` B) — core computation for existential rules (`0` hits). **0 collision.**
8. **`icdt_2019_8.pdf`** (Console–Guagliardo–Libkin *ICDT 2019*, 16 pp., `52,159` B) — bag relational algebra (`0` hits). **0 collision.**
9. **`ed_hls2011.pdf`** (Hernich–Libkin–Schweikardt *TODS 2011*, 45 pp., `153,796` B) — closed-world data exchange (`0` hits). **0 collision.**
10. **`moallemi_2019.pdf`** (Moallemi 2019 Concordia PhD thesis, 119 pp., `166,520` B) — intuitionistic databases (`0` hits). **0 collision.**

*(Plus G2's OA scan of `arXiv:1705.10480` Cima 2017: `0` hits.)*

## Web Checks (`search_web`, 3 queries)

- `1107.1456` / `LMCS-7(3:9)2011` / `Lemma 6.23` / `counterexample`; `Hernich` `GCWA*` `packed` `2011..2026`; `Foundations of Query Answering in Relational Data Exchange`: **0 prior refutations found.**

## Disclosed Residuals

- **`OpenAlex` gap:** `LMCS'11 W2049600369` returned `11` of `cited_by_count=13` (2 unindexed/removed).
- **Anti-bot / gated / paywalled sources (not bypassed):**
  - `publikationen.ub.uni-frankfurt.de/files/20435/ahthesis.pdf` (Hernich 2010 PhD thesis, *precursor* to *LMCS'11*): anti-bot HTML (`"Making sure you're not..."`, `7,087` B).
  - `inria.hal.science` (`Sirangelo 2014` thesis, `Gheerbrant–Libkin–Sirangelo PODS'13`): not re-fetched due to known HAL anti-bot shell earlier this session.
  - Paywalled / unread secondary citers (verified distinct by title/venue): `Gheerbrant–Libkin–Sirangelo TODS'14`, `Kolaitis PODS'18`, `Console–Guagliardo–Libkin IS'20`, `Ngo–Franconi 2013/2014/2016`, `Kolaitis–Spezzano SUM'13`, `Greco–Molinaro–Spezzano 2012`, `Grahne–Onet 2011/2012`, `Franconi–Ngo–Sherkhonov RR'12`, `Zhang 2020`.
- **`S2 LMCS'11`:** `404` (covered via `OA LMCS'11` + `S2 ICDT'10 32/32`).
- **`DataCite` timeouts:** `"1107.1456"` & `"LMCS-7(3:9)2011"` (G2 `0` each).
- **Skipped anti-bot sources:** `DBLP` (Anubis PoW), `ECCC` (maintenance shell).
- **Fuzzy tails:** `LTS` (`41`/`2809`), `ZN` `"GCWA*" "data exchange"` (`2594`).
- **Scope note:** Refutes Lemma 6.23 / Corollary 6.24 / direct Algorithm 6.31 without packedness; general st-tgd `Eval_{GCWA*}(M, q)` tractability remains open.
