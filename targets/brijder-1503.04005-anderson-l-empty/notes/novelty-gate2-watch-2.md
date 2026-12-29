# Gate 2 Novelty Check — `targets/brijder-1503.04005-anderson-l-empty/`

- **Watcher:** `watch-2` (independent from author `scout-5` and Gate 1 `check-1`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T21:46:34Z`
- **Target:** Robert Brijder, *Dominance and Deficiency for Petri Nets and Chemical Reaction Networks* (*DNA 2015*: *Dominance and T-Invariants for Petri Nets and Chemical Reaction Networks*), `arXiv:1503.04005v2` (`2015-06-15`; `LNCS 9211:1–15`, `doi:10.1007/978-3-319-21999-8_1`; *Nat. Comput.* 16:285–294, 2017, `doi:10.1007/s11047-017-9612-7`), `crns_dom_defic.tex` `L484–489` & `L508` *(note: `TARGET.md` cites `L579–589` & `L609`, likely a pre-unpack line-ref offset)*.
- **Verdict:** **PASS** (0 prior removals of $L \neq \emptyset$ from Theorem `\ref{thm:anderson}` found; closed Gate 1 `HX`/`FS` gaps, verified **4/4 + 6/6** S2 citations, `OA` **`0` cites in `2020–2026`**, read `.tex` of **all 4/4 arXiv citers** [`1701.02012` JACB18, `1701.02014` Johnston17, `1809.04613` AC19, `1811.10361` Brijder19], `OCv2`, `CR`, `DC`, `ZN`, `HAL`, `HX`, `Palomar`, `FS`, `GH`, `IIS` [IDs+surnames], `novelty_grep.py`, `arXiv`, and web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs 1503.04005`: only `1503.04005v1` and `1503.04005v2` exist (no `v3`).
- Unpacked `tools/.arxiv_cache/eprint/1503.04005.src` (`crns_dom_defic.tex`) and verified verbatim:
  - `L484–489` (`\label{thm:anderson}`): exact Theorem statement with *"Assume that $L \neq \emptyset$."*
  - `L508`: *"We conjecture that the assumption $L \neq \emptyset$ can be removed from \Cref{thm:anderson}."*
  - *(Line-ref nit for `TARGET.md`: update `L579–589` & `L609` → `L484–489` & `L508`.)*

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "1503.04005" "Brijder" "Doty" "Soloveichik" "s11047-017-9612-7" "978-3-319-21999-8_1" "thm:anderson" "structurally bounded" --no-fail`:
  - All 7 specific queries: `{}`. (`structurally bounded`: 250 generic hits, top 20 unrelated.)
- `.venv/bin/python tools/novelty_grep.py "1503.04005" "Brijder" "s11047-017-9612-7" "978-3-319-21999-8_1" "dominance" "deficiency"`: all hits unrelated (`BentleyDominance`, rank deficiency, isotope/matroid/graph deficiency).

## 3. Citation Graphs & Full `.tex` Reads of All 4 ArXiv Citers (`#1288`)
- **Semantic Scholar:**
  - `DOI:10.1007/s11047-017-9612-7`: `200`, **4/4** citations (`next: None`): `Szlobodnyik–Szederkényi 2019` (`10.1155/2019/1035974`), `Brijder 2019` (`1811.10361`), `DNA 2015` self, `Reachability Analysis of Subconservative Discrete CRNs` (`CorpusId: 251712885`).
  - `DOI:10.1007/978-3-319-21999-8_1`: `200`, **6/6** citations (`next: None`): `1809.04613` (`AC19`), `1701.02012` (`JACB18`), `1701.02014` (`Johnston17`), `1503.04005` self, BIRS `17w5099`, `CorpusId: 251712885`.
  - *(Note: `ARXIV:1503.04005` returned `429`, covered via both canonical DOIs above.)*
- **OpenAlex single-work:**
  - `W2136336342` (*Nat. Comput.* 2017): `200`, `cited_by_count: 3` (`2019: 3`, **`0` in `2020–2026`**).
  - `W1730897041` (*DNA 2015*): `200`, `cited_by_count: 6` (`2019: 2, 2017: 3, 2016: 1`, **`0` in `2020–2026`**).
- **OpenCitations v2:** `s11047-017-9612-7` (`200`, `2/2`), `978-3-319-21999-8_1` (`200`, `5/5`), `10.48550/arXiv.1503.04005` (`200`, `0`).
- **Full `.tex` scans (`#1288`) of all 4 arXiv citers + CrossRef abstract:**
  - `1701.02012` (Johnston–Anderson–Craciun–Brijder 2018, *J. Math. Biol.*): `Paper-Math.tex` scanned incl. `appendixc` (`L3170+`) — develops domination-expanded CRNs (`Theorem \ref{mainresult}`), cites Brijder only for Lemma 2/Corollary 2; does **not** remove $L \neq \emptyset$ from `\ref{thm:anderson}`.
  - `1701.02014` (Johnston 2017, *Math. Biosci.*): computational MILP implementation of `JACB18` on BioModels; `0` hits on `\ref{thm:anderson}` / $L = \emptyset$.
  - `1809.04613` (Anderson–Cappelletti 2019, *J. Math. Biol.*): counterexamples showing conservativity, deficiency, and non-terminal assumptions cannot be removed; does **not** remove $L \neq \emptyset$ from `\ref{thm:anderson}`.
  - `1811.10361` (Brijder 2019 tutorial, *Nat. Comput.*): surveys chemical reaction deciders / stably-computing CRNs; `0` hits on `\ref{thm:anderson}` / $L = \emptyset$.
  - `10.1155/2019/1035974` (Szlobodnyik–Szederkényi 2019): CrossRef abstract read — reachability analysis of sub-/superconservative d-CRNs, unrelated to removing $L \neq \emptyset$.

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"Brijder" AND ...` / `all:"Anderson" AND all:"deficiency" AND all:"complex-balanced"` / `all:"dominance" AND all:"deficiency" AND all:"reaction network"` → only `1503.04005v2` and unrelated `0803.3042v4` / astrophysics. Also queried `JACB18`, `AC19`, `Johnston17` titles cleanly.
- **DataCite (`api.datacite.org/dois`):** `200` on all 4 queries (`"1503.04005"` `0`, `"s11047-017-9612-7"` `0`, `Brijder AND "chemical reaction" AND deficiency` `1` [self], `Brijder AND Anderson AND CRN` `1` [self]).
- **Zenodo (`zenodo.org/api/records`):** `200` on all 4 strict quoted queries → all `total: 0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on all 3 queries → all `numFound: 0`.
- **HexagonMath (`hexagonmath.org/api/v1/works?limit=15&q=...`):** `200`, `total: 0`, `next_cursor: null` on all 4 queries (`1503.04005`, `Brijder`, `Anderson Enciso Johnston`, `domination CRN`).
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200`, `entries: 0` on all 4 queries (`1503.04005`, `Brijder`, `Enciso`, `deficiency CRN`).
- **Figshare POST (`api.figshare.com/v2/articles/search`):** `200` — `1503.04005` (`5/5` inspected, unrelated), `Brijder deficiency chemical reaction` (`0`), `Anderson Enciso Johnston` (`0`).
- **GitHub (unquoted `search/issues` & `search/repositories`):** `issues?q=1503.04005` (`0`), `issues?q=Brijder+deficiency` (`1` unrelated `quandle-orbit-series#102`), `issues?q=Brijder+Anderson+CRN` (`0`), `repositories?q=1503.04005` (`0`), `repositories?q=Brijder+CRN` (`0`).
- **Web & World Research State (`WRS-P`, `#1486`):** 4 `search_web` queries covering `JACB18`, `AEJ14`, `AC19`, `Brijder`, `"1503.04005"`, and `"WRS-P"` → `0` prior resolutions.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-23T04:40Z`), though both single-work entries show `0` citations in `2020–2026`.
2. **DBLP:** Anubis PoW; not bypassed.
3. **Unfetched full texts / paywalled VoRs:** `CorpusId: 251712885` (*Reachability Analysis of Subconservative Discrete CRNs*), BIRS `17w5099` report, paywalled Springer VoRs (`s11047-017-9612-7`, `s11047-018-9723-9`, `s00285-017-1182-x`, `s00285-019-01394-9`).
4. **Non-blocking nit:** `TARGET.md` cites `crns_dom_defic.tex` `L579–589` & `L609`, whereas unpacked `1503.04005v2` places them at `L484–489` & `L508`.
