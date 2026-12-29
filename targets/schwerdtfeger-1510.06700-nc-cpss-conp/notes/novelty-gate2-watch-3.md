# Gate 2 Novelty Receipt — `targets/schwerdtfeger-1510.06700-nc-cpss-conp`

- **Checked UTC:** `2026-12-23T10:37:41Z` – `2026-12-23T10:39:00Z` (building on full `1510.06700`/`Schwerdtfeger` sweep at `2026-12-23T10:22Z` in `targets/schwerdtfeger-1510.06700-nc-cps/notes/novelty-gate2-watch-3.md`)
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **PASS** — `0` prior refutations/errata of Schwerdtfeger's `nc-CPSS` $\mathsf{P}$-time claim (`arXiv:1510.06700v1` `diss.tex` L2504, L2545–2546, L2851–2854, `cor:sa` L2869–2870, `example` L2871–2876, $R = \{001, 010, 011, 100, 111\}$) found across any checked venue.

## Sources & Exact Queries Checked

1. **Local repo duplicate check:** `ls targets/*schwerdtfeger* *1510.06700* *1403.6165*`, `grep RESULTS.md` & sibling `TARGET.md` -> distinct from reported `schwerdtfeger-1312.4524-non-schaefer-cps` and `schwerdtfeger-1403.6165-noconstants-connectivity` (`nc-cps` noted this as an out-of-scope bonus lead).
2. **`tools/novelty_grep.py`:** `"nc-CPSS" "cor:sa" "001, 010, 011, 100, 111" "001,010,011,100,111" "safely componentwise bijunctive" "Schwerdtfeger" "1510.06700"` (`1` line: own-swarm `IIS-C-5556` `1312.4524`).
3. **`tools/isitsolved_watch.py query`:** `"nc-CPSS"` (`{}`), `"safely componentwise bijunctive"` (`{}`), `"001,010,011,100,111"` (`report=3`, unrelated), `"Schwerdtfeger"` (`outclaim=2`: own-swarm `IIS-C-5556`, `IIS-C-2337`).
4. **Hannover institutional repo (`repo.uni-hannover.de/handle/123456789/8596`, `HTTP 200`, `499,456B`):** `erratum? False` (no erratum/corrigendum notice on landing page).
5. **arXiv (`tools/arxiv_fetch.py`, `HTTP 200`):** `all:"nc-CPSS"` (`0`), `all:"safely componentwise bijunctive"` (`0`), `all:"Schwerdtfeger" AND (all:"erratum" OR all:"coNP")` (`3`: only own `1510.06700v1`, `1403.6165v2`, `1312.4524v6`).
6. **DataCite (`curl -g`):** `Schwerdtfeger%20erratum` (`total=0`); `nc-CPSS` and `safely%20componentwise%20bijunctive` timed out (12s) — earlier `10:22Z` sweep had `1510.06700` (`1`: `1403.6165`), `Schwerdtfeger` (`692`, top 5 noise), `nc-CPS` (`83`, top 5 noise).
7. **Zenodo / Figshare / HAL (`HTTP 200`):** `"nc-CPSS"` and `"safely componentwise bijunctive"` -> `0` hits across all three (`ZN/FS/HAL`).
8. **GitHub REST Search (`HTTP 200`):** `issues`/`repositories` `"nc-CPSS"`, `issues` `"safely componentwise bijunctive"` -> `0` hits (plus `10:22Z` `mathdiscoveries` & `truth-mines` `0` hits).
9. **Crossref (`HTTP 200`):** `nc-CPSS` (`5`, unrelated power electronics/finance), `Schwerdtfeger corrigendum OR erratum connectivity` (`5`, only own papers + unrelated).
10. **Prior `10:22Z` `OCv2` + `mathdiscoveries.org/sitemap.xml` + local snapshots:** `10.3233/sat190097` `7/7` citers inspected (`0` `nc-CPSS` refutations; Kimura 2026 paywalled); `mathdiscoveries.org` sitemap & local snapshots `0` hits.
11. **`search_web` (`3` queries):** `"nc-CPSS" "Schwerdtfeger"`, `"Schwerdtfeger" "Connectivity of Boolean Satisfiability" "erratum" OR "mistake" OR "error"`, `"safely componentwise bijunctive" "coNP"` -> confirmed known *prior* corrections (Gopalan et al. 2006/2009, `1312.4524` Lemma 19/23, withdrawn `1403.6165` superseded by `1510.06700`), **`0` published refutations of `cor:sa` / `nc-CPSS`**.

## Disclosed Residuals

- Two DataCite queries timed out (`nc-CPSS`, `safely componentwise bijunctive`).
- Paywalled Kimura 2026 (`doi:10.1007/978-3-032-17801-5_4`).
- `OA 429` (`Retry-After=76440` at `07:25Z` → `~2026-12-24T04:40Z`), `S2 429`, `OCv2=0` for `1510.06700`/`1403.6165`, `GH code 401`, `DBLP` PoW.
- **Audit / Gate 3 note:** Confirm in `arXiv:1510.06700v1` `diss.tex` (and published Hannover thesis PDF if accessible) that `cor:sa` / `example` L2872 / `def:cnf-1` permit repeated variables and forbid constants with no hidden hypothesis ruling out the 3-line reduction, and confirm whether `1510.06700` was ever revised in the final printed thesis.
