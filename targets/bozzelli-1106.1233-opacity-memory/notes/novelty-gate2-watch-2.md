# Gate 2 Novelty Check — `targets/bozzelli-1106.1233-opacity-memory/`

- **Watcher:** `watch-2` (independent from author `scout-4` and Gate 1 `check-1`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T20:52:48Z`
- **Target:** Bastien Maubert, Sophie Pinchinat, and Laura Bozzelli, *Opacity Issues in Games with Imperfect Information*, `arXiv:1106.1233v1` (*GandALF 2011*, *EPTCS* 54:87–101, `doi:10.4204/EPTCS.54.7`), `Paper7.tex` L1182–1186.
- **Verdict:** **PASS** (0 prior exponential memory lower bounds for Defender in opacity games found; closed Gate 1 `GH`/`Palomar`/`HX` gaps, verified **13/13** S2 citations matching `OA c=13`, read `.tex` of **all 5/5** arXiv citers incl. `2607.13981` [2026] & `2405.05408` [2024], plus `OCv2`, `DC`, `ZN`, `HAL`, `HX`, `Palomar`, `FS`, `GH`, `IIS` [IDs+all 3 surnames], `novelty_grep.py`, `arXiv`, and web/`WRS-P`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs 1106.1233`: only `1106.1233v1` exists (no `v2`).
- Unpacked `tools/.arxiv_cache/eprint/1106.1233.src` (`Paper7.tex`) and verified verbatim L1179–1186:
  - *"we define in a classic way the size of the memory of a strategy as the number of states of an I/O automaton realizing the strategy \cite{dziembowski1997much} ... Concerning the size of the memory needed for \Defender's strategies, we know that an exponential memory is sufficient because if there is a winning strategy there is a memoryless one in the powerset construction. The lower bound for the needed memory is still an open problem."*

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "1106.1233" "Bozzelli" "Pinchinat" "opacity" "EPTCS.54.7" "memory" "opaque" --no-fail`:
  - `1106.1233`, `Pinchinat`, `EPTCS.54.7`: `{}`. (`Maubert`: `{}` per Gate 1.)
  - `Bozzelli`: 1 unrelated (`IIS-C-6212`, pushdown module checking EF-fragment).
  - `opacity`: 1 unrelated (`b5ba66d38b4b`, A276175 integrality).
  - `memory` (`56` hits, top 20 inspected), `opaque` (`28` hits, top 20 inspected): unrelated (memory game EQ lower bound, Hex proof rules, sunflower, RLP, Erdős, etc.).
- `.venv/bin/python tools/novelty_grep.py "1106.1233" "Bozzelli" "Pinchinat" "EPTCS.54.7" "opacity"`: `0` relevant hits.

## 3. Citation Graphs & Full `.tex` Reads of All 5 ArXiv Citers (`#1288`)
- **Semantic Scholar `DOI:10.4204/EPTCS.54.7` (`CorpusId: 14047370`):** `200`, **13/13** citations fetched (`next: None`; exact match to `OA W2076477141 cited_by_count: 13`, `2026:1, 2024:1, 2023:1, 2016:1, 2015:2, 2014:3, 2013:1, 2012:1...`). (`S2 ARXIV:1106.1233` returned `429`, covered via the canonical DOI entry.)
  - `[1] 2026` `2607.13981` (*Agent-Alternation-Free Epistemic Metric Temporal Logic with Past*): **`.tex` read** — only cites `MaubertPB2011` at `main.tex` L434 as $\Box\neg K\,\mathit{sec}$; paper proves EXPSPACE-completeness of model checking, no opacity-game memory bound.
  - `[2] 2024` `2405.05408` (*Planning with Probabilistic Opacity and Transparency*, Udupa–Fu *CDC 2024*): **`.tex` read** — only cites `maubert2011opacity` at `main.tex` L211 as background; MDP probabilistic opacity/transparency, no memory lower bound.
  - `[3] 2015` `BozzelliMP15` (*Uniform strategies, rational relations and jumping automata*, `10.1016/j.ic.2015.03.012`): S2 context + web summary — non-elementary complexity for uniform strategy synthesis, not Defender opacity-game memory lower bound.
  - `[4] 2014` `1407.4225` (*Probabilistic opacity for MDPs*, Bérard–Chatterjee–Sznajder): **`.tex` read** — EXPTIME/powerset upper bounds on POMDPs, no memory lower bound.
  - `[5/6/13] 2014` Maubert–Pinchinat *IGTR* & Maubert PhD thesis (*Fondations logiques des jeux à information imparfaite*): web summary confirms uniform strategies framework; thesis PDF not fetched (residual below).
  - `[7] 2013` `1303.0798` (*The Complexity of Synthesizing Uniform Strategies*, *EPTCS 112.17*): **`.tex` read** — uniform strategy synthesis complexity, no opacity-game memory lower bound.
  - `[8] 2012` `1212.0526` (*Uniform Strategies*, RR-8144): **`.tex` read** — general uniform strategies, no memory lower bound.
  - `[9/11] 2015/2016` Jacob–Lesage–Faure DES opacity surveys: surveys only.
- **OpenCitations v2:** `10.4204/eptcs.54.7` (`200`, `3` citations matching S2 `[2],[7]` + `10.1007/978-3-031-50670-3_17` Udupa–Rahmani–Fu 2023 checked via web); `10.48550/arXiv.1106.1233` (`200`, `[]`).
- **OpenAlex single-work (`W2076477141`):** `200`, `cited_by_count: 13`, `2026:1, 2024:1, 2023:1` (all 3 accounted for above!).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`)
- **arXiv (`tools/arxiv_fetch.py query`):** `all:Bozzelli AND all:opacity` → `1` (`1106.1233v1` itself); `all:opacity AND all:memory AND all:game` & `all:"opacity" AND all:"exponential" AND all:"strategy"` → unrelated (Minecraft/astrophysics).
- **DataCite (`api.datacite.org/dois`):** `200` on all 4 queries: `"1106.1233"` (`0`), `"EPTCS.54.7"` (`0`), `Maubert AND Pinchinat AND opacity` (`1`, `1106.1233` itself), `opacity AND memory AND game` (`46`, top 5 unrelated Zenodo metaphysics/hardware).
- **Zenodo (`zenodo.org/api/records`):** `200` on all 4 strict quoted queries → all `total: 0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` — `"1106.1233"` (`1` unrelated dietary study), `Maubert Pinchinat opacity` (`2`: `inria-00630077v1` = this paper, `inria-00555749v1` = 2009 precursor), `"opacity" "memory" "lower bound"` (`2`, top unrelated transactional memory).
- **HexagonMath (`hexagonmath.org/api/v1/works?limit=15&q=...`):** `200`, `total: 0`, `next_cursor: null` on all 4 queries (`1106.1233`, `Maubert Pinchinat`, `opacity memory`, `Bozzelli`).
- **Palomar (`data.palomar-registry.org/api/v1/results?q=...`):** `200`, `entries: 0` on all 5 queries (`1106.1233`, `Bozzelli`, `Pinchinat`, `Maubert`, `opacity`).
- **Figshare POST (`api.figshare.com/v2/articles/search`):** `200` — `1106.1233` (`5/5` inspected, unrelated), `Maubert Pinchinat opacity` (`0`), `opacity game memory lower bound` (`0`).
- **GitHub (unquoted `search/issues` & `search/repositories`):**
  - `issues?q=1106.1233`: `200`, `0`; `issues?q=Maubert+Pinchinat+opacity`: `200`, `0`.
  - `issues?q=opacity+game+memory+lower+bound`: `200`, `1725` (top 5 unrelated game-dev/UI issues).
  - `repositories?q=1106.1233`: `200`, `1` (`helloy-word`); `repositories?q=opacity+game+memory`: `200`, `1` (`Mobile-Memory-game`).
- **Web & World Research State (`WRS-P`, `#1486`):** 6 `search_web` queries covering `"opacity" "exponential memory" "lower bound"`, `"Maubert" "Pinchinat" "1106.1233"`, `"Udupa" "Rahmani" "Fu"`, `"Fondations logiques des jeux"`, `"Uniform strategies, rational relations and jumping automata"`, and `"WRS-P"` — `0` prior exponential memory lower bounds for Defender in opacity games.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:`:** `HTTP 429` (shared IP daily budget exhausted; resets `~2026-12-23T04:40Z`), though `W2076477141` `cited_by_count: 13` matches S2 `13/13` exactly (`2026:1, 2024:1, 2023:1` all identified).
2. **DBLP:** Anubis PoW; not bypassed.
3. **Unfetched full texts / paywalled VoRs:** Maubert 2014 PhD thesis (`10.70675/...`), `BozzelliMP15` (`10.1016/j.ic.2015.03.012`), `MaubertP14`, `JacobLF16`, `UdupaRF23` (`10.1007/978-3-031-50670-3_17`), and tail listings of `DC` `opacity AND memory AND game` (hits 6–46) / `GH` generic `opacity game memory lower bound` / `IIS` `memory` & `opaque` beyond top 20.
