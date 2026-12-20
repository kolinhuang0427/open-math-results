# Gate 2 Novelty Receipt (`watch-3`): `targets/salo-torma-1411.6644-locally-testable`

- **Date (UTC):** `2026-12-20T01:41Z`
- **Target:** `salo-torma-1411.6644-locally-testable` — **Ville Salo** *(sole author — see Attribution Fix below!)*, *"Decidability and Universality of Quasiminimal Subshifts"*, `arXiv:1411.6644v3` (Jan 2015; *J. Comput. System Sci.* **89**:288–314, 2017, `doi:10.1016/j.jcss.2017.05.017`), `con:LocallyTestableDecidable` (`universalwithoutArXiv.tex` L1320–1323; author's posted PDF `https://villesalo.com/article/DaUoQS.pdf` Conjecture 2). **Age: 12.1 yr.**
- **Result:** **`PASS` (with mandatory attribution fix for `TARGET.md` / `PROOF.md`)** — `0` prior resolutions across all checked citation graphs, `.src` scans, official author notes/errata, preprint/repo indices, and web searches.

## Important Attribution & VoR Verification Notes

1. **Sole-author fix (`TARGET.md` & `PROOF.md`):** `arXiv:1411.6644v3` (`universalwithoutArXiv.tex` L97–100 & abs page), Crossref `10.1016/j.jcss.2017.05.017` (`authors=['Ville Salo']`), and `https://villesalo.com/article/DaUoQS.pdf` all confirm **Ville Salo is the sole author** (Ilkka Törmä is thanked only in Acknowledgements). Please fix `"Ville Salo and Ilkka Törmä"` → `"Ville Salo"` in `TARGET.md` and `PROOF.md` (and note slug `salo-torma-*` is historical).
2. **`DaUoQS.pdf` vs `1411.6644v3` Conjecture 2 wording:** Extracted all 57 pp. of `https://villesalo.com/article/DaUoQS.pdf` via macOS `PDFKit`. Conjecture 2 (p. 53) says *"local languages"* (whereas `1411.6644v3` L1322 says *"locally testable languages"*, and `DaUoQS.pdf` L629 explicitly remarks *"We could have equally well used locally testable languages, where we specify the sets of legal length-k prefixes, suffixes and subwords... the difference is mostly irrelevant for dynamical considerations"*). Since local languages $\subseteq$ 2-LT $\subseteq$ LT, `PROOF.md` covers **both** formulations.
3. **Author errata page (`https://villesalo.com/notes/DaUoQSNotes.html`, updated 1 Mar 2022, found via `2303.11133` `.bbl`):** Resolves Salo's substitution-quasiminimality conjecture (via BSTY 2018 + Allouche–Shallit/Cobham) and flags errata ONLY on Def. 10 ($j,k \in \Z$) and Lemma 3 (non-primitive substitutions). Neither is used in `PROOF.md` (which cites only `cor:SubRecursive`, `def:NormalForm`, `lem:NormalForm`, `lem:SubshiftsPi`, `thm:Recursive`, `thm:TupleTheorem`). **Zero** update on `con:LocallyTestableDecidable`.

## 1. Citation Graph Checks

| Source ID | Semantic Scholar (`citations`) | OpenCitations v2 (`doi:`) | Crossref / DataCite / Unpaywall | OpenAlex single-work |
|---|---|---|---|---|
| `arXiv:1411.6644` | **`12/12` (`next=None`)** | `0` (`doi:10.48550/arXiv.1411.6644`) | — | `W1771974173`, `cited=6`, `retracted=False`, `2025:3, 2024:1, 2023:1, 2017:1` |
| `doi:10.1016/j.jcss.2017.05.017` | **`12/12` (`next=None`)** | **`5/5`** (all resolved: `10.1007/978-3-031-97548-6_14` = `2504.15828`, `arxiv:2504.16708`, `LIPIcs.ICALP.2025.143` = `2506.10610` via DataCite, `j.jcss.2024.103529` = `2112.14499` BPR 2024, `10.1007/978-3-031-33180-0_8` = `2303.11133`) | CR: `vol=89, pp=288-314, is-ref=4, upd-to=None, upd-by=None`; UPW: `oa=True, bronze` (`SD PDF` returned `200`, not read vs `DaUoQS.pdf` + Elsevier XML `200`) | `W1771974173`, `cited=6`, `retracted=False` |
| `arXiv:cs/0404021` (DKB) | **`50/50` (`next=None`)** | — | — | — |

All 12 S2 citers (9 unique arXiv IDs + 3 duplicate/no-arXiv entries) reviewed; zero resolve `con:LocallyTestableDecidable`.

## 2. Full `.src` Inspections (10 eprints scanned)

Scanned all `.tex`/`.bbl` members for `quasiminimal`, `quasi-minimal`, `locally testable`, `local language`, `model-checking`, `1411.6644`, `jcss.2017`, `LocallyTestable`, `DaUoQS`:

1. **`2606.08101.src`** (Bartholdi 2026, 2 files, 1,708 lines): `5` hits (automatic actions / non-minimal substitutions; bib cite only).
2. **`2506.10610.src`** (Amir–Hellouin de Menibus ICALP 2025, 2 files, 1,399 lines): `10` hits (`thm:quasiminimal`: effectively closed quasi-minimal $G$-shift has computable language; no LT model-checking).
3. **`2504.16708.src`** (Berthé–Goulet-Ouellet–Perrin ICALP 2025, 3 files, 1,256 lines): `2` hits (bib only; density of rational languages).
4. **`2504.15828.src`** (Goulet-Ouellet–Klouda–Starosta WORDS 2025, 2 files, 634 lines): `1` hit (bib only; circularity in DF0L systems).
5. **`2303.11133.src`** (Béaur–Hellouin de Menibus 2023, 9 files, 913 lines): `3` hits (bib + link to `DaUoQSNotes.html`).
6. **`2112.14499.src`** (Béal–Perrin–Restivo *JCSS* 2024, 2 files, 4,466 lines): `9` hits (substitution shifts are quasi-minimal; no LT model-checking on general countable quasiminimal recursive subshifts).
7. **`1904.01285.src`** (Salo 2019, 2 files, 737 lines): `0` hits (entropy pair realization).
8. **`1605.09623.src`** (Salo 2016, 3 files, 2,349 lines): `2` hits (sparse traces, passing def. cite).
9. **`1505.07578.src`** (Jeandel LICS 2015, 1 file, 1,940 lines): `2` hits (bib only; enumeration reducibility).
10. **`2103.15505.src`** (Salo 2021, 2 files, 403 lines): `1` hit (Thompson's $V$ in MCG of mixing SFT; unrelated).

Also checked `villesalo.com/publications.html` (HTTP `200`; `20+` subshift papers listed, none on locally testable model-checking of quasiminimal subshifts) and Dec 2026 Salo papers in `watch/snapshots/watch-3/arxiv-recent.md` (`2612.09469` Halava–Salo 4-pair PCP; `2612.11063` Gajardo–Salo time-symmetry of 1D CA — both unrelated).

## 3. Repository, Index, Preprint & Web Checks

- **`tools/novelty_grep.py`** (`1411.6644`, `10.1016/j.jcss.2017.05.017`, `jcss.2017.05.017`, `LocallyTestableDecidable`, `quasiminimal`, `locally testable`, `Salo`, `Törmä`, `Torma`): `8` lines across `4/141` files (all qLTCs + Dec 2026 `Halava–Salo` / `Gajardo–Salo`). **`0` relevant.**
- **`watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`**: **`0` hits.**
- **`tools/isitsolved_watch.py query`** (6 queries: `"quasiminimal subshift"`, `"quasiminimal"`, `"locally testable"`, `"1411.6644"`, `"Salo Torma"`, `"model-checking subshift"`): ALL HTTP `200`, **`0` relevant** (`Zilber` + 3 `qLTC`).
- **Figshare `POST https://api.figshare.com/v2/articles/search`** (7 plain phrases): `6` × `0`, `"1411.6644"` `7` (unrelated Lenborough Hoard/ERP/dehazing). **`0` relevant.**
- **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (8 queries): ALL HTTP `200`, **`0` hits.**
- **`GET https://api.github.com/search/repositories`** (5 queries): ALL HTTP `200`, **`0` hits.**
- **Zenodo tight quoted queries** (7 queries): ALL HTTP `200`, **`0` hits.**
- **Live `tools/arxiv_fetch.py query --no-cache`** (9 queries incl. hyphenated & unhyphenated variants): `quasiminimal AND subshift` `1` (`1411.6644v3`), `quasi-minimal AND subshift` `0`, `locally testable AND subshift` `1` (`2103.15505`), `model-checking`/`model checking AND subshift` `1` (`cs/0404021`), `1411.6644` `0`, `au:Salo AND quasiminimal` `1` (`1411.6644v3`), `au:Salo AND locally testable` `1` (`2103.15505`), `au:Torma AND locally testable` `0`. **`0` prior resolutions.**
- **`search_web`** (4 targeted queries covering Salo 2016–2026, `DaUoQS`, `Conjecture 2`, `local languages`, `countable subshift` decidability/FO/MSO/LT): **`0` prior resolutions.**

## 4. Disclosed Gaps

- **OpenAlex `filter=cites:`** daily IP cap HTTP `429` until `2026-12-20T04:40Z` (single-work lookup succeeded `200`: `W1771974173`, `cited=6`, `retracted=False`).
- **Published *JCSS* 2017 PDF** (`S0022000017300892/pdf`, `oa_status=bronze`, HTTP `200`) was not downloaded/diffed byte-for-byte against Salo's own posted `DaUoQS.pdf` (57 pp., extracted in full via `PDFKit`).
