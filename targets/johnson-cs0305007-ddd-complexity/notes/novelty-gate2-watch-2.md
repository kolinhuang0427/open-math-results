# Gate 2 Novelty Check — `targets/johnson-cs0305007-ddd-complexity/`

- **Watcher:** `watch-2` (independent from author `scout-1` and Gate 1 `check-3`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T23:29:24Z`
- **Target:** C. A. Johnson, *Computing only minimal answers in disjunctive deductive databases*, `arXiv:cs/0305007v1` (`2003-05-13`; *J. Autom. Reasoning* 42(1):35–76, Jan 2009, `doi:10.1007/s10817-008-9106-5`; §9 Question 3 (i)–(vii), `main.tex` `L1482–1492`).
- **Verdict:** **PASS** (**0** prior settlements of §9 Question 3 (i)–(vii) found across `OCv2`/`OA`/`S2` [Gate 1 `c=1`]/`DC`/`ZN`/`HAL`/`Palomar`/`HX`/`GH`/`arXiv`/`IIS`/`grep`/web/`WRS-P`; closed Gate 1 omissions on `Palomar`, `HexagonMath`, `GitHub`, `Johnson` in `IIS`, `Eiter–Faber–Fink–Woltran 2007` citer identification, and `Gire–Plourde` HAL hits).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs cs/0305007`: only `v1` exists.
- Unpacked `tools/.arxiv_cache/eprint/cs_0305007.src` (`main.tex`, `155,567` B) and verified verbatim `L1476` (minimal answer mask) and `L1482–1492` (§9 Question 3 items `(i)–(vii)` and `[Ei98]`/`[Pa02]` remark).

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "0305007" "Johnson" "cyclic strong cover" "minimal answer mask" "disjunctive deductive database" "disjunctive stable model" --no-fail`:
  - `0305007`, `disjunctive deductive database`, `disjunctive stable model`: `{}`.
  - `Johnson` (closed Gate 1 omission): unrelated (Kourovka 8.11/8.12, Babai spectra, Sidon sumsets, etc.).
  - `cyclic strong cover`, `minimal answer mask`: unrelated entries only.
- `.venv/bin/python tools/novelty_grep.py "0305007" "cyclic strong cover" "minimal answer mask" "s10817-008-9106-5" "minimal answers in disjunctive"`: **`0` lines across `0/447` files**.

## 3. Citation Graphs & Related-Work Checks
- **OpenCitations v2:** `10.1007/s10817-008-9106-5` → `200`, `[]` (`0`); `10.48550/arXiv.cs/0305007` → `200`, `[]` (`0`).
- **OpenAlex single-work:** `W2077327781` → `200`, `cited_by_count: 3`, `counts_by_year: []` (`filter=cites:` `429`).
- **Semantic Scholar:** `DOI:10.1007/s10817-008-9106-5` and `ARXIV:cs/0305007` both returned `HTTP 429` on this retry. Gate 1 (`23:25Z`) received `200`, `c=1` — identified here via `search_web` as **Thomas Eiter, Wolfgang Faber, Michael Fink, and Stefan Woltran (2007)**, *Complexity results for answer set programming with bounded predicate arities and implications*, *Ann. Math. Artif. Intell.* (non-ground ASP with bounded predicate arities and the grounding bottleneck — distinct from Johnson's propositional CSC/mask/subset questions `(i)–(vii)`).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`, `#2124`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"disjunctive deductive" AND all:"complexity"` → `1` (`cs/0406013v1`, Magic-Set optimization of bound disjunctive queries, unrelated).
- **DataCite (`api.datacite.org/dois`):** `200` on 4 queries — `"0305007"` (`3` GBIF Occurrence Download noise), `"cyclic strong cover"` (`0`), `"minimal answer mask"` (`0`), `Johnson AND "disjunctive deductive databases"` (`1`: `cs/0305007` itself).
- **Zenodo (`zenodo.org/api/records`):** `200` on 4 strict quoted queries — all `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on 4 queries — `"0305007"`, `"cyclic strong cover"`, `"minimal answer mask"` all `0`; `"disjunctive deductive databases"` (`2`: `hal-00706386` / `hal-00707623`, Gire–Plourde, *A (New) Partial Semantics for Disjunctive Deductive Databases*, originated BDA 1999, predates `cs/0305007`, disjunctive well-founded semantics).
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200` on 4 queries (`0305007`, `cyclic strong cover`, `minimal answer mask`, `disjunctive stable model`) — all `0`.
- **HexagonMath (`cursor=`):** `200` on 3 queries (`0305007`, `cyclic strong cover`, `minimal answer mask`) — all `0`.
- **GitHub (`search/issues` unquoted + `search/repositories`):** `200` on all — `ISS`: `0305007+disjunctive` (`6` unrelated), `cyclic+strong+cover` (`46,295` generic top hits), `minimal+answer+mask` (`126,421` generic top hits), `disjunctive+deductive+database` (`4` unrelated); `REP`: `0305007` (`0`), `cyclic+strong+cover` (`1` unrelated), `minimal+answer+mask` (`1` unrelated).
- **Web & `WRS-P` (`#1486`):** 7 `search_web` queries covering `cs/0305007`/`s10817-008-9106-5`, `"cyclic strong cover"`/`"minimal answer mask"`, `"subset"` + `"disjunctive stable model"`/`"disjunctive logic program"` + `Sigma_3`/`argumentation`, `C. A. Johnson` (`2004–2026`), `Eiter–Faber–Fink–Woltran (2007)`, `Gire–Plourde`, and `"WRS-P"` → `0` settlements of `(i)–(vii)`.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-23T04:40Z`); **`W2077327781` reports `c=3` (`counts_by_year=[]`)** vs `S2 c=1` (`2` unenumerated citers, likely pre-2012 since `counts_by_year=[]`).
2. **Semantic Scholar:** `HTTP 429` on this retry (Gate 1 got `c=1`: Eiter–Faber–Fink–Woltran 2007).
3. **Paywalled / unfetched:** Springer VoR (`10.1007/s10817-008-9106-5`), `Eiter–Faber–Fink–Woltran (2007)` full PDF, `Gire–Plourde` full PDF (no file attached on HAL), `DBLP` Anubis PoW.
