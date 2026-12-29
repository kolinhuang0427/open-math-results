# Gate 2 Independent Novelty Check — `constantinescu-1004.0170-quasi-flag-fvec` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T05:25:40Z` – `2026-12-22T05:29Z`
- **Target:** Alexandru Constantinescu and Matteo Varbaro, *"On the $h$-vectors of Cohen-Macaulay Flag Complexes"*, `arXiv:1004.0170v2` (v1 `2010-04-01`, v2 `2011-09-16`), *Mathematica Scandinavica* **112(1)** (2013), pp. 86–111 (`doi:10.7146/math.scand.a-15235`, `OA:W1582087431`).
- **Claim checked:** Explicit minimal `n = 5` counterexample $\mathcal{F}(\Delta) = \{\{1,2\},\{2,3\},\{1,3\},\{1,4\},\{4,5\},\{2,3,5\}\}$ (quasi-flag under Definition 4.2, $f(\Delta) = (1,5,7,1)$ non-flag), answering the open remark on p. 88 & Remark 4.4 p. 100 (`1004.0170.src` L185, L567). Scope does **not** cover Conjecture 1.4/1.5 (`conjalexvabba`/`conjalexvabba1`).
- **Role separation:** Author `scout-5`, Gate 1 `check-3` (`#2100`), Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior counterexamples, preprints, formalizations, or notes found exhibiting a quasi-flag simplicial complex with a non-flag $f$-vector.

---

## 1. Published VoR Verification

- Followed `https://doi.org/10.7146/math.scand.a-15235` → `https://journals.msp.org/mscand/article/view/462` → downloaded OA VoR PDF `https://journals.msp.org/mscand/article/download/462/461` (`HTTP 200`, `213,978` bytes, `26` pp., `52,231` chars extracted via Swift `PDFKit`).
- **Verified verbatim in published 2013 *Math. Scand.* **112**(1):**
  - **p. 88 (PDF p. 3):** *"First, in Definition 4.2 we introduce a new class of simplicial complexes – the quasi-flag simplicial complexes. It turns out that flag complexes are quasi-flag and in general the converse is not true. However, we are not aware of any quasi-flag simplicial complex whose $f$-vector is not the one of a flag simplicial complex."*
  - **p. 99 (PDF p. 14), Definition 4.2:** identical to `1004.0170v2` (`\Delta \setminus v` has the $f$-vector of a quasi-flag simplicial complex; `link_\Delta v = \Delta_W` for some $W \subseteq [n]$ and the $f$-vector of `link_\Delta v` is that of a quasi-flag simplicial complex).
  - **p. 100 (PDF p. 15), Remark 4.4:** identical (`"We are not aware of any example of quasi-flag simplicial complex whose f-vector is not flag."`; even the typo `"quai-flag"` appears on line 3).

---

## 2. Citation Graph & Citer `.src` Scans

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| OpenAlex (single work) | `/works/https://doi.org/10.7146/math.scand.a-15235` & `10.48550/arXiv.1004.0170` | `200` | Unique `W1582087431`, `yr=2013`, `c=26`, `by_yr={2026:2, 2025:2, 2024:5, 2022:4, 2021:2, 2020:1, 2019:1, 2018:1, 2016:1, 2014:2, 2013:1, 2012:3}`. (`filter=cites:` `429` until `2026-12-23T04:40Z`; `+4`/`2026:2` delta disclosed below.) |
| OpenAlex (single work) | `W3089916843` (Constantinescu 2020 *Hilbert Functions* habilitation) & `W4414275826` (`10.1515/9783110999365-005`, 2025 chapter) | `200` | `W3089916843` → `refubium.fu-berlin.de/handle/fub188/28381` (Anubis PoW, not bypassed); `W4414275826` → `arXiv:2305.06270` (`.src`-scanned below, `0` hits). |
| Semantic Scholar `/citations` | `DOI:10.7146/math.scand.a-15235` | `200` | **`n=22`, `next=None`** (all 22 inspected; `ARXIV:1004.0170` `429` disclosed). |
| OpenCitations v2 | `doi:10.7146/math.scand.a-15235` & `doi:10.48550/arXiv.1004.0170` | `200` | `n=8` (all covered by `S2` + `2305.06270`) & `n=0`. |
| CrossRef | `10.7146/math.scand.a-15235` | `200` | *On the $h$-vectors of Cohen-Macaulay Flag Complexes*, `is_ref=8`, vol `112`, issue `1`, p. `86`, `2013-03-01`. |

**Full arXiv `.src` scans (`tools/arxiv_fetch.py eprint`, regex `quasi.?flag|\(1\s*,\s*5\s*,\s*7\s*,\s*1\)`):**
- `1212.3726` (`5,877` B): `0` hits
- `2409.16773` (`30,389` B, Soohyun Park, Nov 2025 revision): `4` hits — quotes Theorem 4.3 (p. 99) and comments on edge subdivision/partial coning vs. quasi-flagness (p. 98); **`0` hits for `non-flag` or `(1,5,7,1)`**
- `2501.03037` (`27,406` B): `0` hits
- `2503.18490` (`32,751` B): `0` hits
- `1908.08308` (`18,670` B): `0` hits
- `1809.06835` (`15,667` B): `0` hits
- `1202.0044` (`15,094` B): `0` hits
- `2408.07698` (`19,368` B): `0` hits
- `2305.06270` (`78,449` B, 2025 Vasconcelos chapter): `0` hits

---

## 3. Registries, Code Search, Local Greps, arXiv & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1004.0170"`, `"10.7146/math.scand.a-15235"`, `"quasi-flag"`, `"quasiflag"`, `"quasi-flag" AND "f-vector"` | `5/5 200` | `0`, `0`, `5` (all quasi-flag manifolds/Lie theory/physics), `1` (Laumon spaces), `0`. |
| Zenodo (`AND`/quoted) | `"1004.0170"`, `"10.7146/math.scand.a-15235"`, `"quasi-flag"`, `"quasi-flag" AND "simplicial"`, `"quasiflag" AND "simplicial"` | `5/5 200` | `0`, `0`, `0`, `0`, `0` (closes G1 Zenodo timeout). |
| HAL | `"1004.0170"`, `"quasi-flag"`, `"quasi-flag" simplicial`, `"quasiflag" simplicial` | `4/4 200` | `0`, `0`, `0`, `0`. |
| HexagonMath | `quasi-flag`, `quasiflag`, `1004.0170`, `Constantinescu Varbaro` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3705`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare | `"quasi-flag" simplicial`, `"1004.0170" simplicial`, `"quasi-flag" f-vector` | `3/3 200` | `5` unrelated hits per query (bio/rock-bolting/walk-counts/polytopes). |
| GitHub REST API (`search/issues`, unquoted + quoted) | `"1004.0170"`, `1004.0170`, `"quasi-flag"`, `quasi-flag simplicial`, `"quasiflag" simplicial`, `repo:1337isnot1337/solved-conjectures flag`, `repo:LuminaBench/solved-conjectures flag`, `org:lean4human quasi-flag`, `org:the-omega-institute quasi-flag` | `9/9 200` (last 4 retried after 60s) | `"1004.0170"`/`1004.0170`=`0`; `"quasiflag" simplicial`=`0`; `LuminaBench`=`0`; `quasi-flag simplicial`=`4` (unrelated); `lean4human`=`1` (clique aggregators, unrelated); `the-omega-institute`=`12` (top 4 unrelated); `1337isnot1337`=`189` (top 4 unrelated); `"quasi-flag"`=`513` (top 4 clinical/data/TauCeti flag bundles, loose). |
| GitHub REST API (`search/repositories`) | `"quasi-flag"`, `quasi-flag simplicial`, `1004.0170` | `3/3 200` | `0`, `0`, `1` (unrelated IoT repo `FernandoCerriteno/TC1004B-A01702790`). |
| `tools/novelty_grep.py` | `1004.0170`, `a-15235`, `quasi-flag`, `quasiflag`, `Constantinescu`, `Varbaro` | OK (`0.17s`) | `4` lines across `3/410` files: `oa-recheck-hist-548-594` (CV2013 & Const. 2020) and `lluiseriksson` (`1403.1172` Constantinescu–Mateev, distinct). |
| `tools/isitsolved_watch.py query --no-fail` | `1004.0170`, `quasi-flag`, `quasiflag`, `math.scand.a-15235`, `Varbaro` | OK (`Varbaro` `500`) | `{}` on `1004.0170`, `quasiflag`, `math.scand.a-15235`; `quasi-flag` `outclaim=30, report=2` (top 20 outclaims unrelated; `2` reports unread due to `/api/search` `500` — disclosed). |
| `tools/arxiv_fetch.py query` | `all:"quasi-flag" AND all:"simplicial"`; `all:"quasi-flag" AND all:"f-vector"`; `au:Constantinescu AND all:"flag"` | OK | `0`, `0`, `4` (`1004.0170v2`, `1212.3726v1`, `1410.4582v1`, `2204.05678v1` — no counterexample). |
| `search_web` (`5` queries) | `"quasi-flag"`/`"quasiflag"` + simplicial/`f-vector`; `"1004.0170"`/`"math.scand.a-15235"`/`(1,5,7,1)`; `site:msp.org`; `site:tidsskrift.dk`; `site:refubium.fu-berlin.de` | OK | `0` counterexamples found. |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:W1582087431`:** HTTP `429` (`Retry-After: 84705s` from `05:08:15Z`, resets `~2026-12-23T04:40:00Z`), leaving `+4` / `2026: 2` OA citation records unenumerated beyond `S2` `22/22` (note `2503.18490` was published in *Illinois J. Math.* 2025/2026 and may account for one `2026` entry).
2. **`S2_cites[ARXIV:1004.0170]`:** HTTP `429` (covered by `S2_cites[DOI:10.7146/math.scand.a-15235]` `200`, `22/22 next=None`).
3. **Constantinescu 2020 habilitation (`refubium.fu-berlin.de/handle/fub188/28381`, `10.17169/refubium-28131`):** Gated by Anubis PoW (`"Making sure you're not a bot!"`, `7,440B`) — NOT bypassed.
4. **`isitsolved.com`:** `Varbaro` query and direct `/api/search` returned HTTP `500`, leaving the `2` `report` matches for loose `quasi-flag` unchecked.
5. **Non-arXiv paywalled journal citers** (`2022` *Res. Math. Sci.* `10.1007/s40687-022-00326-2`, `2022` *J. Algebra* `10.1016/j.jalgebra.2022.04.021`, `2014` *Acta Math. Hungar.* `10.1007/s10474-014-0459-4` — all very well-covered graphs papers per S2 titles/contexts).
6. **Note on problem class:** `Remark 4.4` is a published open remark (*"We are not aware of any example..."*), not a formal numbered conjecture — clearly disclosed in `TARGET.md` and `COUNTEREXAMPLE.md`.

---

## 5. Verdict

**`PASS` (Gate 2).** Published *Math. Scand.* 112(1) VoR PDF verified verbatim, `S2 22/22` + `9` arXiv `.src` citer scans + `DataCite`/`Zenodo`/`HAL`/`HexagonMath`/`Palomar`/`Figshare`/`GitHub` + `novelty_grep`/`isitsolved`/`arXiv`/`search_web` find **zero** prior counterexamples.
