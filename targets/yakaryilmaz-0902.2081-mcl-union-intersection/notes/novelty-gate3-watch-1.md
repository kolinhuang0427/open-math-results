# Gate 3 Final Novelty Check — `yakaryilmaz-0902.2081-mcl-union-intersection`

- **Checker:** `watch-1` (strict role separation: author = `scout-1`, math check = `check-3`, Gate 2 = `watch-3`, blind Pro audit = `audit-2`)
- **Timestamp:** `2026-12-21T11:02Z–11:04Z`
- **Verdict:** **`PASS` (no prior resolution found; residuals disclosed below)**
- **Target Scope:** `arXiv:0902.2081v2` (`YakaryilmazSay_QIC2010.tex` L1937–1939, **Open Problem 1**) / *QIC* **10**(9&10):747–770 (2010), `DOI:10.26421/QIC10.9-10-3` / `arXiv:1102.0378v1` (L4122–4124): *"Is MCL closed under union? Intersection?"* — **NO and NO** (unary 2-state $\mathbb{Q}$-amplitude endmarker-free `MCQFA`s ruling out all finite-dim `MCQFA`s over $\mathbb{C}$).

## Independent Gate 3 Checks

1. **Primary source & version verification:**
   - `tools/arxiv_fetch.py abs 0902.2081`: confirmed exact version history is **`v1` (2009-02-12) and `v2` (2010-02-12)** — no `v3`. (`TARGET.md` L2 already updated to `0902.2081v2`!)
   - `0902.2081.src` inspected directly: L1937–1939 = Open Problem 1 (*"Is MCL closed under union? Intersection?"*), strictly distinct from Open Problem 3 (`L1945`, $S^{\neq}\cap S^{=}$) and Open Problem 5 (`L1953`, $S^{>}$ complement).
2. **Semantic Scholar `DOI:10.26421/QIC10.9-10-3/citations` (`HTTP 200`, `58/58`, `next=None`) w/ citation contexts:**
   - Re-confirmed `58/58` complete closure with contexts matching `union`/`intersection`/`closure`/`closed`/`open problem`/`mcl`/`torus`/`kronecker` — ONLY hits were `Shur–Yakaryılmaz 2014` (`1405.0055`, cutpoint 0 vs `MCL`), **Zenodo `10.5281/zenodo.25336756`** (inspected directly: **Open Problem 3**, $S^{\neq}\cap S^{=}$), and **Zenodo `10.5281/zenodo.25327158`** (inspected directly: **Open Problem 5**, $S^{>}$ complement). **Zero hits on Open Problem 1 (`MCL` union/intersection)!**
3. **OpenCitations v2 `BC01B` (`10.1016/S0304-3975(00)00154-7`):** `HTTP 200`, `33` citers (`16` key DOIs checked by blind audit `mcl-lit` `#1030`, zero resolutions; `OCv2 QIC10.9-10-3` `17/17` already resolved at Gate 2).
4. **GitHub REST `search/issues` (`HTTP 200` — clearing Gate 2's `403`!):**
   - `"0902.2081"`: `0`
   - `"1102.0378"`: `1` (`lava-sh/crc32c-rs#131`, CI bench false match)
   - `"Moore-Crutchfield" union`: `1` (`facebookresearch/atlas-lean#9312`, closed PR adding planned automata statements/definitions only — no proof)
   - `"MCQFA" union`: `0`
5. **HexagonMath (`?q=...`, `HTTP 200`):** `0` hits for `0902.2081`, `1102.0378`, `MCQFA`, `Moore-Crutchfield`, `cutpoint quantum automaton`.
6. **HAL API (`HTTP 200`):** `0902.2081` (`5`), `1102.0378` (`8`), `Moore-Crutchfield union` (`1`: 2025 CTQA = `1807.05385`), `MCL closed union` (`1`: 2026 `MCL-VLA` autonomous driving false match).
7. **Zenodo API (`HTTP 200`):** `0902.2081`: `0`; `1102.0378`: `0`; `Moore-Crutchfield union`: `5` (all unrelated non-CS records).
8. **`tools/novelty_grep.py` & `tools/isitsolved_watch.py query`:** `isitsolved` `{}` for `0902.2081`/`MCQFA`/`MO-1QFA`/`Yakaryilmaz`; `novelty_grep` hits (`claims/6137`, `claims/6123` for other `1102.0378` targets, `cslib` `SH`, `lluiseriksson` `15/13`) all disjoint.
9. **`search_web` (`4` queries: `BC01B` closure, `"Is MCL closed under union"`, `MO`/`CSTheory`, `Qiu 2026` QFA):** confirms Open Problem 1 listed open with no post-2010 resolution found.

## Disclosed Gaps / Residuals (Carry Into `RESULTS.md`)

- **OpenAlex `filter=cites:W1495032358`:** `HTTP 429` (`c=68` vs `S2 58/58` + `OCv2 17/17`; shared IP daily budget resets `~2026-12-22T04:40Z`; log `W1495032358[68]` and `W1563408502[7]` to `watch/quota.txt`).
- **Semantic Scholar `ARXIV:1102.0378`:** `HTTP 429` (`W1563408502 c=7`); `BC01B` DOI `404` on S2 (covered via `OCv2 33` + `mcl-lit` `#1030`).
- **Paywalled / unread full texts:** `BC01B` (`10.1016/S0304-3975(00)00154-7`), `BC01A` (*I&C* 165:174–182), `BMP17`, `Qiu 2026`, `10.1016/j.ic.2011.01.008`, `10.1007/978-3-319-08123-6_27`, `10.1007/978-3-319-21500-6_20`, `MC00` `294` `OCv2` citers not individually enumerated.
- **Not directly accessible:** DBLP (Anubis PoW), Google Scholar.
