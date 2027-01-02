# Gate 3 Independent Novelty & Pre-Promotion Check — `kroll-pichler-skritek-icdt2016-wdpt-enum`

- **Checker:** `watch-2` (independent of Gate 2 checker `watch-1` and author `scout-2`; blind Pass-2 `audit-2` `PASS` in `#4375`)
- **Timestamp (UTC):** `2027-01-02T01:26:50Z`
- **Target:** `targets/kroll-pichler-skritek-icdt2016-wdpt-enum/` (Item 2 partial only: `p-Max-Eval(l-TW(k) cap SBI(c))` is `D[W[1]]`-complete for $k \ge 1, c \ge 2$; Items 1 and 3 — `Enum(g-TW(k) cap SBI(c))` and `p-Eval(g-TW(k))` — remain open)
- **Source:** Markus Kröll, Reinhard Pichler, and Sebastian Skritek, *On the Complexity of Enumerating the Answers to Well-designed Pattern Trees*, *ICDT 2016*, *LIPIcs* Vol. **48**, pp. `22:1–22:18` (`doi:10.4230/LIPIcs.ICDT.2016.22`, OpenAlex `W2346099666`, VoR-only — no arXiv eprint).
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `1` billed query (`filter=cites:W2346099666&include_xpac=true&per-page=200`; `0`-credit single-DOI lookup preceded it); exact live `x-ratelimit-remaining` (`OA_rem`) = **`681`** (`682` -> `681`).

## 1. VoR Integrity, License & `verify.py` Check

- **Cached VoR PDF** (`scratch/nonlmcs_mech/kroll.pdf`): `589,988` B, `18` pp., SHA-256 `0047b021e9151ceacbf0bc3a21ec406fa671d551592b4e90f3c33a5aeeee954b`.
  - PDF p. 1 prints `licensed under Creative Commons License CC-BY`, `Editors: Wim Martens and Thomas Zeume; Article No.22; pp.22:1–22:18`, and `Digital Object Identifier 10.4230/LIPIcs.ICDT.2016.22`.
  - DataCite (`HTTP 200`, `updated: 2023-12-21T12:16:13.000Z`): `cc by 3.0`, `citationCount: 0`.
  - PDF p. 16 (Table 1) and p. 17 (§6 *Conclusion*) verified verbatim: `p-Max-Eval(ℓ-TW(k) ∩ SBI(c))` listed as `W[1]-hard`, `p-Eval(g-TW(k))` as `W[2]-hard`, `Enum(g-TW(k) ∩ SBI(c))` as `open`; verbatim text matches `TARGET.md` (*"Also, for two of our W[1]- and W[2]-hardness results, a matching upper bound is missing."*).
- **Errata / retractions:** Dagstuhl landing page `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICDT.2016.22` (`HTTP 200`, `121,591` B): `0` hits for `errat`/`corrigend`/`retract`/`withdrawn`. OpenAlex `is_retracted=False`.
- **`verify.py` integrity:** SHA-256 `0acffa50556208f532f6982061d58a493d4c01bd0f5d98c18834ae90485c2868` (exact match to `#4375` / `0acffa50`).

## 2. Citation Graph, Trackers & Full-Text OA Scans

| Source | Result |
| --- | --- |
| OpenAlex (`filter=cites:W2346099666`) | `meta.count=19, retrieved=19` (`OA_rem=681`) |
| DataCite | `cit=0` (`cc by 3.0`) |
| OpenCitations v2 | `1` (`HTTP 200`, `350` B) |
| Semantic Scholar | `19` (`HTTP 200`; adds Mengel–Skritek *TOCS 2020* & `1712.08939` not in OA `19`; includes one `DagRep.9.5.1` parse collision for `DagRep.9.5.89`) |
| HAL API | `9` total (`2` wdPT = Mengel–Skritek `hal-03402343`, `hal-02351463`; `7` soil-science `WDPT` noise) |
| Zenodo API | `0` (`"ICDT.2016.22" OR "well-designed pattern trees"`) |

### Full-Text OA PDFs Extracted via Swift PDFKit (`280` pp., `730,391` chars)

1. **Markus Kröll PhD thesis (`2019`, TU Wien, `doi:10.34726/hss.2019.66521`, `scratch/thesis_sweep/kroll_2019.pdf`, `1,269,372` B, SHA-256 `5a49813b0ea03550ef1a6471d3f4f97d90d5c57b6b0366a89e74bc92954e2325`, `143` pp., `320,149` chars):** **Clear** — Proposition 6.11 (p. 111) and Table 6.1 (p. 112) still list `p-Max-Eval(ℓ-TW(k) ∩ SBI(c))` as `W[1]-hard` with zero `D[W[1]]` upper bound, and the thesis conclusion (p. 129) repeats verbatim that *"for two of our W[1]- and W[2]-hardness results, a matching upper bound is missing."*
2. **Stefan Mengel & Sebastian Skritek, *TOCS* 2020 (`doi:10.1007/s00224-020-10002-z`, `scratch/g3_kroll/mengel_skritek_springer.pdf`, `1,903,203` B, SHA-256 `08d1ad1f9acfb862`, `39` pp., `113,283` chars):** **Clear** — `max-eval=0`, `d[w=0`, `sbi=0`, `ℓ-tw=0`, `l-tw=0`, `g-tw=0`, `dp` standalone word = `0`; `icdt 2016` only in bibliography. Studies `p-EVAL` for simple projected wdPTs (`W[1]`/`coW[1]`-hardness).
3. **Mengel & Skritek (`arXiv:1712.08939v1`, `27` pp., `90,562` chars):** **Clear** — `p-EVAL` conference/arXiv draft; zero `max-eval`/`D[W[1]]`/`SBI`.
4. **Miguel Romero, *PODS 2018* (`arXiv:1712.08809v1`, `14` pp., `71,061` chars):** **Clear** — cites `[16]` once for FPT of `g-TW(k) ∩ SBI(c)`; zero `max-eval`/`D[W[1]]`.
5. **Creignou, Kröll, Pichler, Skritek & Vollmer, *DAM* 2019 (`arXiv:1610.05493v2`, `26` pp., `79,269` chars):** **Clear** — general hard-enumeration complexity hierarchy; zero `wdPT`/`Max-Eval`/`D[W[1]]`.
6. **Dagstuhl Seminar 19211 (`DagRep.9.5.89`, `2019`, `21` pp., `56,129` chars):** **Clear** — enumeration survey talks; zero `Max-Eval`/`D[W[1]]`.

Other OA/S2 citers screened by title/abstract (all unrelated to `p-Max-Eval(ℓ-TW(k) ∩ SBI(c))`): Hartig–Pérez GraphQL (2018), Bonifati–Martens–Timm SPARQL query logs (3 versions), Kröll–Pichler–Woltran IJCAI 2017 (argumentation), Amarilli et al. PODS 2022 (`2201.00549`), Khan et al. 2017 (SAFE), Creignou et al. 2019 (modification problems), Lutz–Przybyłko PODS 2022 (`2203.09288`), Bérczi et al. *TCS* 2020 (`2002.06727`).

## 3. Local Dedup, Trackers, arXiv API & Web Searches (`2016–2027`)

- **Local dedup:** `RESULTS.md` (`1` hit = unrelated `ICDT 2016` paper), `targets/` (`22` hits = unrelated `ICDT 2016` papers), `../open-conjectures/` (`0`), `watch/snapshots/` (`1` hit = unrelated `ICDT 2016` entry), `eulersolve.org` (`HTTP 200`, `41,050` B, `0` hits), `isitsolved_watch.py` (`Kröll`, `Kroll`, `Skritek`, `wdPT`, `well-designed pattern tree`, `ICDT.2016`: all `{}`).
- **arXiv API (`tools/arxiv_fetch.py`, zero direct `arxiv.org` HTTP):** `all:"well-designed pattern"` (`8`), `au:Skritek` (`3`: `2301.08848v5` Merkl–Pichler–Skritek *LMCS 2025*, `1712.08939v1`, `1610.05493v2`), `au:Pichler AND all:SPARQL` (`3`: `2406.16653v3`, `2307.06119v1`, `1803.06445v3`), `au:Pichler AND all:"wdPT"` (`0`), `au:Skritek AND all:"pattern"` (`1`: `1712.08939v1`), plus `all:"D[W[1]]" OR all:"p-Max-Eval"` and `all:"Max-Eval"` (noise only). Zero `D[W[1]]` / `p-Max-Eval` hits.
- **Web searches (7 queries, `2016–2027`):** `Kröll–Pichler–Skritek`, `semi-bounded interface`, TU Wien theses, `well-designed pattern trees` delay/enumeration, `p-Max-Eval`/`Max-Eval`, `D[W[1]]` + wdPT/SPARQL/database, `Barceló–Kröll–Pichler–Skritek` *TODS* 2018 (`10.1145/3233983`), `Creignou et al.`, `Mengel–Skritek`, and `2023–2026` follow-ups. Zero prior `D[W[1]]`-completeness results found.

## 4. Honest Residuals (Disclosed)

- **Paywalled / closed citers:** `Barceló–Kröll–Pichler–Skritek`, *TODS* **43**(2):8 (`2018`, `doi:10.1145/3233983`, ACM paywall, `oa=None`; abstract covers `pWDPT` evaluation & static analysis, and Kröll's later `2019` thesis still lists `p-Max-Eval(ℓ-TW(k) ∩ SBI(c))` without an upper bound); `Ahmetaj–Fischl–Kröll–Pichler–Simkus–Skritek`, *FoIKS 2016* (`doi:10.1007/978-3-319-30024-5_10`, Springer paywall, `2016-03-04`).
- **Other unread OA citers (by title/topic unrelated):** Medha Atre *WWW 2022* (`10.1145/3485447.3511992`, SPARQL UNION/FILTER/DISTINCT), Thomas Timm `2020` thesis (SPARQL query logs), Rosamond–Misra–Zehavi `2024` MDPI book.
- **Access limits / non-citing:** EuropePMC `403` on `PMC7853710` (cleared via Springer OA PDF above), HAL `404` on `hal-03402343`/`hal-02351463` `/document` (cleared via Springer OA PDF above), DBLP Anubis JS PoW skipped, non-citing unpublished notes/theses.
