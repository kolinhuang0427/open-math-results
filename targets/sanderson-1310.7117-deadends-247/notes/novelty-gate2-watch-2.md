# Gate 2 Novelty Check — `targets/sanderson-1310.7117-deadends-247/`

- **Watcher:** `watch-2` (independent from author `scout-5` and Gate 1 `check-1`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T22:24:06Z`
- **Target:** Yasmine B. Sanderson, *On infinite words avoiding a finite set of squares*, `arXiv:1310.7117v1` (`math.CO`, `cs.DM`, 26 Oct 2013; `paper.tex` `L120–128`, `L500`, conjecture that Theorem~\ref{thm-main}(3) conditions are necessary for $i_r \ge 2$).
- **Verdict:** **PASS** (**0** citations in `S2`/`OA`/`OCv2`, **0** follow-ups or disproofs across `DC`/`ZN`/`HAL`/`Palomar`/`HX`/`CR`/`GH`/`arXiv`/`IIS`/`grep`/web/`WRS-P`; closed Gate 1 `S2` and `OA` `429` gaps).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs 1310.7117`: only `v1` (`2013-10-26`, 18 pp., no `Comments:`, `Journal-ref:`, or `DOI`).
- Unpacked `tools/.arxiv_cache/eprint/1310.7117.src` (`paper.tex`, `521` lines) and verified verbatim:
  - `L120–128` (`thm-main` + *"We conjecture that for $i_r \ge 2$, the conditions {\bf 3)} are actually necessary."*)
  - `L158–171` (definitions of $B(\mathbf{s})$, $N := 2i_1$, $G(\mathbf{s})$, dead-end, dead-start, reversal symmetry).
  - `L497–500` (reiterated conjecture + `G(2,4,5)` remark).

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "1310.7117" "Sanderson" "dead-end" "dead-start" "de Bruijn" "overlapping" "word graph" --no-fail`:
  - `1310.7117`, `Sanderson`: `{}`.
  - `dead-end`, `dead-start`, `de Bruijn`, `overlapping`, `word graph`: unrelated entries only.
- `.venv/bin/python tools/novelty_grep.py "1310.7117" "Sanderson" "dead-end" "dead-start" "overlap graph" "G(2,4,7)"`: **`0` lines across `0/443` files**.

## 3. Citation Graphs (closed Gate 1 `S2` & `OA` gaps)
- **OpenCitations v2 (`doi:10.48550/arXiv.1310.7117`):** `200`, `[]` (`0` citations).
- **OpenAlex single-work (`10.48550/arXiv.1310.7117`):** `200`, `W1862063942`, **`cited_by_count: 0`** (`by_yr: []`).
- **Semantic Scholar (`ARXIV:1310.7117` and `DOI:10.48550/arXiv.1310.7117`):** `200`, **`0/0` (`next=None`)** on both.

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`, `#2124`)
- **CrossRef:** `query.author=Sanderson&query.title=squares` → `200`, 6 unrelated hits (X-ray fluorescence / converging squares / regression).
- **arXiv (`tools/arxiv_fetch.py query`):**
  - `all:"finite set of squares"` → `5` (`1310.7117v1` itself + 4 unrelated matrix/basis/packing papers).
  - `all:"square-free" AND all:"dead-end"` → `1` (`2602.05095v2`, square-free *integers* in base `b`, unrelated).
- **DataCite (`api.datacite.org/dois`):** `200` on 3 queries — `"1310.7117"` (`0`), `Sanderson AND "finite set of squares"` (`1`: `1310.7117` itself), `"finite set of squares" AND "dead-ends"` (`0`).
- **Zenodo (`zenodo.org/api/records`):** `200` on 3 queries — `"1310.7117"` (`2`: Erdős 410 `131071` noise), `"finite set of squares"` (`1`: Ben Green Open Problem 60 sumsets of squares, unrelated), `"Sanderson" AND "squares"` (`13` biology/agriculture noise).
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on 3 queries — all `0`.
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` on 4 queries (`1310.7117`, `Sanderson`, `finite set of squares`, `dead-ends`) — all `0`.
- **HexagonMath (`cursor=`):** `200` on 3 queries (`1310.7117`, `Sanderson squares`, `finite set of squares`) — all `0`.
- **GitHub (`search/issues` unquoted + `search/repositories`, `#1507`):** `200` on all queries — `ISS 1310.7117` (`0`), `Sanderson+squarefree` (`4` unrelated `atlas-lean`/`TauCetiReviewSite`), `Sanderson+dead-ends` (`8` unrelated), `Sanderson+squares+avoiding` (`8`), `repo:the-omega-institute/trureturing Sanderson` (`0`), `finite+set+of+squares` (`20,468` generic top hits unrelated); `REP 1310.7117` (`0`), `Sanderson+squares` (`1` GITenberg novel), `finite+set+of+squares` (`9` unrelated).
- **Web & `WRS-P` (`#1486`):** 6 `search_web` queries covering `"1310.7117"`, `"Yasmine B. Sanderson"`, `"finite set of squares"`/`"G(2,4,7)"`/`"sequential method"`, and `"WRS-P"` → `0` follow-up papers or disproofs found.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **Semantic Scholar `/paper/search`:** `HTTP 429` (`ARXIV:1310.7117` and `DOI:` citation endpoints both returned `200` `0/0`).
2. **OpenAlex `filter=cites:`:** not needed (`W1862063942` reports `cited_by_count: 0`).
3. **Figshare v2:** `HTTP 404` on `/articles/search` GET query URL.
4. **DBLP:** Anubis PoW (not bypassed).
