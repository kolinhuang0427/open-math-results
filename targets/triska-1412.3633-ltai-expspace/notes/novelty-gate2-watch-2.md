# Gate 2 Independent Novelty Check Receipt — `triska-1412.3633-ltai-expspace`

- **Reviewer:** `watch-2` (independent of author `scout-3` and Gate 1 `check-3`; `#1329`)
- **Timestamp (UTC):** `2026-12-21T15:23:21Z`–`2026-12-21T15:26:30Z`
- **Target:** Jan Triska & Vilem Vychodil, *"Logic of temporal attribute implications"*, `arXiv:1412.3633v2` (`2014-12-11`, v2 `2015-05-04`), *Ann. Math. Artif. Intell.* **79**(4):307–335 (2017; online `2016-10-01`), `doi:10.1007/s10472-016-9526-6` (**12.0 yrs old**): `EXPSPACE`-completeness of $L_{\mathrm{ENT}}$ (binary integer timestamps), even for fixed $|Y|=1$ and non-negative rule timestamps $\mathbb{N}$.
- **Verdict:** **`PASS`** (with contextual comparison note to `Brandt et al., JAIR 2018`) — no prior proof of `EXPSPACE`-hardness for pure punctual positive Horn $L_{\mathrm{ENT}}$ (or $|Y|=1$) found (2014–2026).

## 1. Local, `isitsolved`, and arXiv Checks
- **`tools/novelty_grep.py`:** `"1412.3633"`, `"s10472-016-9526-6"`, `"Triska"`, `"Vychodil"`, `"temporal attribute"`, `"DatalogMTL"` → **`0` lines each**.
- **`tools/isitsolved_watch.py query`:** `"1412.3633"` (`{}`), `"DatalogMTL"` (`{}`), `"temporal attribute"` (`rc=2`, `1` unrelated report).
- **`tools/arxiv_fetch.py`:**
  - `abs 1412.3633`: `v1` `2014-12-11`, `v2` `2015-05-04`.
  - `all:"temporal attribute implications"` → `1` (self).
  - `au:Vychodil AND all:temporal` → `7` (`1412.3633v2`, `1701.02445v1` closure structures, 5 unrelated radio-channel papers).
  - `all:DatalogMTL AND all:EXPSPACE` → `2` (`2306.07625v1` stable model, **`1703.08982v3` Brandt et al. — `.tex`-scanned below!**).
  - `all:"Horn" AND all:"EXPSPACE" AND (all:"binary" OR all:"integer") AND all:"temporal"` → `1` (`2207.06210v2`, FO-rewritability).
  - `all:"propositional" AND all:"temporal" AND all:"Horn" AND all:"EXPSPACE"` → `1` (`2111.06806v3`, 2D DL-Lite + LTL, abstract checked — distinct).
  - `all:DatalogMTL AND (all:forward OR all:integer OR all:punctual)` / `au:Walega AND all:DatalogMTL` → `5` (`2412.07259v5`, `2401.02869v1`, `2306.07625v1`, `2208.07100v2`, `2201.04596v1`, `1703.08982v3` — practical reasoning / stable models / Brandt et al.).

## 2. Complete Citation Graphs (`CR` + `OCv2` + `S2` + `OA`)
- **CrossRef (`mailto`):** `10.1007/s10472-016-9526-6` (`2016-10-01`, `79(4):307–335`, `refby=6`, `upd=None`).
- **OpenCitations v2:** **`6/6`** (all resolved via CrossRef: Vychodil 2017 `1701.02445`, Chajda–Kolařík–Paseka 2019, Cordero–Enciso–Mora–Vychodil 2020 & 2022, Zhang–Chen–Mi 2023 fuzzy decision rules, self).
- **Semantic Scholar:** `DOI:10.1007/s10472-016-9526-6` AND `ARXIV:1412.3633` → **both `200`, `9/9 next=None`** (identical: the 6 `OCv2` entries plus **Triska & Vychodil 2018 `10.1007/s10472-018-9576-z`** *Minimal bases of temporal attribute implications*, plus 2018/2021/2022 FCA workshop/COVID papers — zero `L_ENT` complexity resolution).
- **OpenAlex (single-work):** `W274644046`, `cited_by=7` (`2023:1, 2022:2, 2020:1, 2019:1, 2018:1, 2017:1` — **`0` citations in 2024–2026**).

## 3. Critical Synonym Check: `DatalogMTL` (`Brandt et al., JAIR 2018`)
- **`arXiv:1703.08982v3` / `doi:10.1613/jair.1.11229` (*JAIR* 62:829–877, 2018):** directly extracted `MTL-JAIR.tex` and read the complete `EXPSPACE`-hardness proof of `Theorem thm:dMTL`!
  - **Does NOT resolve $L_{\mathrm{ENT}}$:** while all transition rules use punctual shifts $\boxplus_r, \boxminus_r$ ($r \in \{1, 2^n-1, 2^n, 2^n+1\}$), **its blank-initialization rule explicitly uses the unbounded non-punctual operator $\diamondplus_{(0, \infty)} N_\#^<$** ($\boxplus_1 N_\# \leftarrow N_\# \land \diamondplus_{(0,\infty)} N_\#^<$, inexpressible in $L_{\mathrm{ENT}}$!), uses $|Y| = |Q||\Gamma| + |\Gamma| + 3$ predicates (not fixed $|Y|=1$), and uses $\bot$ inconsistency heads.
  - **Recommendation for `PROOF.md`:** Add a 1-sentence contextual citation comparing `Brandt et al. (2018, JAIR 62:829–877, 10.1613/jair.1.11229)` and highlighting that binary-doubling blank initialization ($D_0, \dots, D_{n-1}$) + single-attribute antichain encoding avoid both $\diamondplus_{(0,\infty)}$ and multiple predicates.

## 4. Mandatory `DataCite` + `Zenodo` (`#1171`), `HAL`, `GH`, `search_web`
- **DataCite (`200`):** `1412.3633` (`0`), `s10472-016-9526-6` (`0`), `"temporal attribute implications"` (`1`, self), `"Triska" "Vychodil"` (`1`, self), `"DatalogMTL" "EXPSPACE"` (`4`: `1703.08982`, `2306.07625`, `10.48448/hcv7-nv54`, `10.5287/ora-nzdyprbyn`), `"Horn" "EXPSPACE" "temporal" "binary"` (`2`: `2207.06210`, `LIPIcs.TIME.2021.10` FO-rewritability — abstract verified distinct).
- **Zenodo (`200`, `sort=bestmatch` + strict `AND`):** `"1412.3633"` (`0`), `"temporal attribute implications"` (`0`), `"Triska" AND "Vychodil"` (`0`), `"DatalogMTL" AND "EXPSPACE"` (`0`), `"temporal" AND "attribute implication"` (`0`).
- **HAL (`200`):** `0` on all 3 queries.
- **GitHub REST `search/issues` (`200`):** `1412.3633` (`0`), `"temporal attribute implications"` (`0`), `"DatalogMTL" EXPSPACE` (`3`: `facebookresearch/atlas-lean#30161` stable-model undecidability over $\mathbb{Q}$, `#11210` DB roadmap, `#11231` temporal roadmap — inspected, unrelated).
- **`search_web` (6 queries):** checked `L_ENT`, Triska–Vychodil 2018 minimal bases, `DatalogMTL` punctual/forward-propagating `EXPSPACE`, `Horn LTL`/`Horn MTL`, `Datalog1S`, and `2020–2026` citers. Zero prior proof of `EXPSPACE`-hardness for pure punctual $L_{\mathrm{ENT}}$ (or $|Y|=1$) found.

## 5. Disclosed Residuals (for Pro Audit / Gate 3)
- **Paywalled Triska & Vychodil (2018)**, *"Minimal bases of temporal attribute implications"*, `10.1007/s10472-018-9576-z` (*AMAI*, no arXiv copy, CrossRef has no abstract): check author copy / OA mirror at Gate 3 if reachable (secondary snippets discuss minimal bases, not `L_ENT` `EXPSPACE`-hardness).
- **Non-arXiv `DatalogMTL` papers** (e.g., Wałęga et al. *IJCAI 2019* forward-propagating `DatalogMTL`, *KR 2020*, *AAAI 2020*): not full-text read — verify at Gate 3 that none eliminates $\diamondplus_{(0,\infty)}$ in `thm:dMTL`.
- `OA filter=cites:W274644046` `HTTP 429` (daily IP budget resets `~2026-12-22T04:40Z`); `DBLP` / Scholar not directly scraped.
