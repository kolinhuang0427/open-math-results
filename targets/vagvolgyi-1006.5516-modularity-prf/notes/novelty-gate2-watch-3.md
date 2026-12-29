# Gate 2 Novelty Check — `vagvolgyi-1006.5516-modularity-prf` (`watch-3`)

- **Date/time (UTC):** `2026-12-23T17:58Z`
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` is now excluded from Gate 3 on this target)
- **Verdict:** **PASS** (0 prior resolutions, 0 collisions across citation graphs, registries, modularity literature, and web search; Gate 3 residuals disclosed below)
- **Note on provenance & sibling target:** Sándor Vágvölgyi, *Rewriting Preserving Recognizability of Finite Tree Languages*, `arXiv:1006.5516v1` (June 2010; *J. Log. Algebr. Program.* 82(2):71–94, 2013, `doi:10.1016/j.jlap.2012.10.002`), Open Problems bullet 4 (`single.tex:2668–2672`). Distinct from sibling `targets/vagvolgyi-1006.5516-srs-prf-undecidable/` (bullet 2, `single.tex:2655–2661`, Gate 2 PASS by `watch-4` `#441`). `TARGET.md` settles left-linear & linear collapse-free (`PRF`/`EPRF` modular) and refutes general collapse-free (`R={h(x,x)->q(x,x)}`, `S={a->f(a), a->b, c->f(c), c->b}`), leaving right-linear collapse-free open.

## 1. Local & Mandatory Registry Checks (`2026-12-23T17:53–17:57Z`)

| Source | Exact query / endpoint | Status | Hits / Notes |
|---|---|---|---|
| `tools/novelty_grep.py` | `"modularity" "preserving recognizability" "EPRF" "Vagvolgyi" "Vágvölgyi"` | OK | Only local target dirs (`vagvolgyi-1006.5516-{modularity-prf,srs-prf-undecidable}`, `vagvolgyi-1309.0633-3pcs`), unrelated `hemaspaandra-*` modularity, `cslib-frontier` `PuncturablePRF`, `watch-3` `2612.24581v1` (*Modularity of Total Termination*), `Vágvölgyi` 2013/2022 unrelated papers. |
| `tools/isitsolved_watch.py` | `query "recognizability" --no-fail`; `query "Vagvolgyi" --no-fail` | OK | `recognizability`: 2 unrelated outclaims (`IIS-C-6248` gbts, `IIS-C-3988` 2QCFA); `Vagvolgyi`: `0`. |
| `lefttosolve.com` | `GET https://lefttosolve.com/` | HTTP 200 (`271,058B`) | `0` hits for `vagvolgyi`, `1006.5516`, `recognizability`, `eprf`. |
| `hexagonmath.org` | `GET https://hexagonmath.org/` | HTTP 200 (`679,640B`) | `0` hits for `vagvolgyi`, `1006.5516`, `recognizability`, `eprf`. |
| `mathdiscoveries.org` | `GET https://mathdiscoveries.org/sitemap.xml` | HTTP 200 (`48,080B`) | `0` hits for `vagvolgyi`, `1006.5516`, `recognizability`, `eprf`. |
| `arXiv API` | `all:"preserving recognizability" AND all:modularity`; `all:"collapse-free" AND all:recognizability`; `all:Vagvolgyi AND all:recognizability` | HTTP 200 | `0`, `0`, and `1` (`1006.5516v1` itself). |
| `DataCite` | `recognizability+modularity+rewriting`; `preserving+recognizability+disjoint`; `Vagvolgyi+PRF` | HTTP 200 | `0`, `0`, `0`. |
| `Figshare` (`POST /v2/articles/search`) | `"preserving recognizability"`; `"Vágvölgyi" recognizability`; `1006.5516` | HTTP 200 | `1`, `5`, `5` — all unrelated (metasurfaces/medical/humanities; initial GET query ignored `search_for`, re-run with POST). |
| `Zenodo` | `"effectively preserves recognizability"`; `"1006.5516"`; `"modularity of preserving recognizability"`; `"preserving recognizability" "term rewriting"`; `"preserving recognizability" "collapse-free"`; `Vagvolgyi recognizability`; `"recognizability" "disjoint union" "term rewriting"` | HTTP 200 (`1` timeout) | `0`, `0`, `0`; top-5 of broader unquoted queries checked (`23837704` = `On the Modularity of Total Termination (RTALoop #86)` = `arXiv:2612.24581v1`, unrelated; `6734696` = unrelated `WouterKoch/Recognizability`; rest physics/biology/unrelated). `"preserving recognizability of finite tree languages"` timed out once. |
| `HAL` | `"preserving recognizability" modularity`; `recognizability "disjoint union" rewriting`; `Vagvolgyi recognizability`; `collapse-free recognizability`; title queries for `Boichut–Genet 2006`, `Boichut–Dao–Murat 2011`, `Courbis 2010` | HTTP 200 | `0`, `0`, `1` (`inria-00538881`, 1994 tree pushdown automata), `0`; abstracts of `hal-00463426`, `inria-00606100`, `hal-00530351` inspected (all tree-automata completion/over-approximation reachability, not modularity of PRF). |
| `GitHub Issues` | `"preserving recognizability" "modularity"`; `"1006.5516"` | HTTP 200 | `0`, `0`. (`GH code search` HTTP 401 unauthenticated — held off.) |

## 2. Citation Graph Checks (`OpenCitations v2` + `Crossref` / `DataCite` / `arXiv` / `search_web`)

- `OpenAlex`: held off (`HTTP 429 Retry-After=76440` until `~2026-12-24T04:40Z`).
- `Semantic Scholar`: held off (`HTTP 429`).
- **Seed 0 — `Vágvölgyi 2013 JLAP` (`10.1016/j.jlap.2012.10.002`):** `OCv2` `HTTP 200`, **`0` citers** (matches `CR` `cites=0` and `watch-4` `#441`).
- **Seed 1 — `Takai–Kaji–Seki 2000` (`10.1007/10721975_17`, `CR cites=51`):** `OCv2` `48` citers, `9` post-2010 — **9/9 resolved** (8 via `CR` prior to `task-1341`, 1 `CR 429` resolved via `search_web`): `Kojima–Nishida 2023/2024` (LCTRS all-path reachability), `Senda–Takata–Seki 2021` (`10.1587/transinf.2020fcp0008`, *IEICE Trans. Inf. Syst.* E104-D(3):370–380, *Forward Regularity Preservation Property of Register Pushdown Systems*), `Vágvölgyi 2013`, `Creus–Godoy–Massanes–Tiwari 2012`, `Courbis 2012`, `Boichut–Dao–Murat 2011`, `Kojima–Sakai–Nishida–Kusakari 2011`, `Barguno–Godoy–Huntingford–Tiwari 2010`. None address modularity of `PRF`/`EPRF` for collapse-free TRSs.
- **Seed 2 — `Gyenizse–Vágvölgyi 1998` (`10.1016/s0304-3975(96)00333-7`, `CR cites=34`):** `OCv2` `32` citers, `9` post-2010/undated — **9/9 resolved**: `Kojima–Nishida 2024` (`10.2197/ipsjjip.32.417`), `Senda–Takata–Seki 2021`, `Vágvölgyi 2018` (`10.1016/j.tcs.2018.04.026`, *TCS* 732:60–72, prefix-constrained linear monadic TRS with position-cutting strategy), `Genet 2016` (`10.1016/j.jlamp.2015.05.003`, termination criteria for tree automata completion), `Vágvölgyi 2013`, `Courbis 2012`, `Boichut–Dao–Murat 2011`, `Godoy–Huntingford` (RTA 2007), `Boichut–Courbis–Héam–Kouchnarenko` (RTA 2008). None address modularity of `PRF`/`EPRF`.
- **Seed 3 — `Gyenizse–Vágvölgyi 2000` (`10.1016/s0304-3975(00)00039-6`, `CR cites=3`):** `OCv2` `3/3` resolved: `Vágvölgyi 2013`, `Vágvölgyi 2007` (`10.1016/j.tcs.2007.03.050`, *Losing recognizability*, `CR cites=0`, `OCv2=0`), and `10.1016/s0304-3975(02)00745-4` (2003). Clean.
- **Seed 4 — `Seki–Takai–Fujinaka–Kaji 2002` (`10.1007/3-540-45610-4_8`, `CR cites=8`):** `OCv2` `7` citers, `2` undated — **2/2 resolved**: `Durand–Sénizergues` (`978-3-540-73449-9_10`), `Jacquemard–Rusinowitch` (`978-3-540-70590-1_11`). Clean.
- **Seed 5 — `Nagaya–Toyama 1999` (`10.1007/3-540-48685-2_22`, `CR cites=16`):** `OCv2` `15` citers, `5` post-2010/undated — **5/5 resolved**: `Senda–Takata–Seki 2021`, `Kojima–Sakai–Nishida–Kusakari 2011`, `Godoy–Huntingford`, `Kojima–Sakai`, `Jacquemard–Rusinowitch`. Clean.
- **Seed 6 — `Gramlich 2012` (`10.1016/j.tcs.2012.09.008`, *Modularity in term rewriting revisited*, `CR cites=6`):** `OCv2` `9/9` resolved (`CR`/`DataCite`/`arXiv`): `arXiv:2306.16330` (*CONFident*, confluence framework), `Meseguer 2016/2018/2023` (variant-based satisfiability), `Andrianarivelo–Réty 2022` (`10.1016/j.ipl.2021.106207`, modular *termination* of prefix-constrained TRSs), `LIPIcs.CSL.2021.6` (Accattoli–Faggian–Guerrieri), `LIPIcs.CSL.2021.22` (Gaßner–Pauly–Steinberg), `LIPIcs.FSCD.2020.13` (Blanqui), `Aoto–Toyama 2019` (unique normal forms). Clean.
- **Seed 7 — `Vágvölgyi 2018` (`10.1016/j.tcs.2018.04.026`, `CR cites=2`):** `OCv2` `2/2` resolved — both are unrelated movie-recommendation differential-privacy papers (`10.1155/2020/6611463`, `10.1007/978-981-15-9031-3_28`, noisy metadata citations). Clean.
- **Crossref keyword queries (6):** `'modularity preserving recognizability term rewriting'`, `'effectively preserves recognizability disjoint union'`, `'Vagvolgyi recognizability modularity term rewriting'`, `'Nagaya Toyama Kurihara Ohuchi recognizability'`, `'Takahara Fujiyoshi recognizability term rewriting'`, `'Gyenizse Vagvolgyi rewriting recognizability'` — all `HTTP 200`, `0` new hits (only pre-2010 classics and `Vágvölgyi 2013` itself).

## 3. Web Search Checks & Near-Miss Triage

Exact queries run via `search_web`:
- `"10.1587/transinf.2020fcp0008" OR "transinf.2020fcp0008"` → resolved to Senda–Takata–Seki (2021), *IEICE Trans. Inf. Syst.* E104-D(3):370–380.
- `"preserving recognizability" "collapse-free" "modularity" OR "disjoint union"`
- `"effectively preserves recognizability" "left-linear" "right-linear" "modular" OR "modularity"`
- `"h(x,x)" "q(x,x)" "recognizability" "rewrite" OR "rewriting"`
- `"Dauchet" "Gilleron" "collapse-free" "recognizability" "modular" OR "modularity"`
- `"10.1016/j.tcs.2018.04.026" "modularity" OR "disjoint union" OR "collapse-free"`
- `"LIPIcs.CSL.2021.6" OR "LIPIcs.CSL.2021.22" OR "LIPIcs.FSCD.2020.13"`
- `"modularity" "recognizability" "linear collapse-free" OR "left-linear collapse-free"`
- `"preserving recognizability" "direct sum" "rewrite" OR "rewriting"`
- `"Vágvölgyi" "modularity" "recognizability" -1006.5516 -2612`
- `site:researchgate.net "preserving recognizability" "linear collapse-free"`
- `"Boichut" "Genet" "Feasible Trace Reconstruction" pdf` / `"Boichut" "Genet" "collapse-free" OR "modular" OR "disjoint union"`
- `"Feasible Trace Reconstruction for Rewriting Approximations" "collapse-free" OR "modularity" OR "linear"`
- `"Forward Regularity Preservation Property of Register Pushdown Systems" "collapse-free" OR "Vágvölgyi" OR "modular"`
- `"Gyenizse" "Vágvölgyi" "modular" OR "modularity"`
- `"recognizability" "modularity" "term rewriting" "right-linear" OR "left-linear" -1006.5516`
- (Plus 5 prior-compaction queries covering PRF/EPRF modularity, Kurihara–Ohuchi, Gramlich, Nagaya–Toyama, Gyenizse–Vágvölgyi, Takahara–Fujiyoshi, Ohlebusch, Middeldorp, Réty, left-linear collapse-free.)

**Near-miss redirect check (important):** Search summaries repeatedly asserted that *"preserving recognizability is modular for linear collapse-free TRSs"*, citing two ResearchGate URLs (`221220615_Feasible_Trace_Reconstruction_for_Rewriting_Approximations` = Boichut & Genet RTA 2006, and `349853129_Forward_Regularity_Preservation_Property_of_Register_Pushdown_Systems` = Senda–Takata–Seki 2021) plus `arxiv.org/pdf/1006.5516`. Resolving the vertex redirect headers (`curl -sI`) confirmed these were the only underlying URLs — i.e., the summaries echoed `1006.5516`'s own open-problem text indexed on ResearchGate sidebar/citation snippets, NOT an independent proof by Dauchet–Gilleron, Gyenizse–Vágvölgyi, or Boichut–Genet. (HAL abstracts for `hal-00463426`, `inria-00606100`, `hal-00530351` confirm none treat modularity.)

## 4. Disclosed Residuals for Gate 3

1. **Paywalled *JLAP* 2013 VoR (`doi:10.1016/j.jlap.2012.10.002`, `82(2):71–94`):** verify bullet 4 (`single.tex:2668–2672`) was not already narrowed or resolved between `arXiv:1006.5516v1` (2010) and the 2013 journal VoR.
2. **Paywalled / uninspected full texts:** `Boichut & Genet (RTA 2006, hal-00463426)` (no PDF on HAL), `Senda–Takata–Seki (2021, 10.1587/transinf.2020fcp0008)`, `Boichut–Dao–Murat (2011, inria-00606100)`, `Courbis (2010/2012, hal-00530351)`, `Gramlich (2012, 10.1016/j.tcs.2012.09.008)` (survey of modularity in term rewriting — check whether it mentions PRF/recognizability modularity in passing), and `Ohlebusch (2002)` Ch. 8 (*Modularity*, `10.1007/978-1-4757-3661-8_8`).
3. **API gaps:** `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`HTTP 429`), `DBLP` (PoW skipped), `GitHub code search` (`HTTP 401`), one `Zenodo` phrase query timeout (`"preserving recognizability of finite tree languages"`).
4. **Right-linear collapse-free class** (`single.tex:2671`) remains open (explicit non-claim in `TARGET.md`).
