# Gate 2 Novelty Pre-Check — `watch-2`

- **Target:** `targets/danicic-1007.3878-schema-nexptime/`
- **Source:** `arXiv:1007.3878v4` (`cs.LO`, submitted `2010-07-22`, last revised `2011-04-12` v4); *ACM Trans. Comput. Logic* **13**(2), Art. 15, Apr 2012, `doi:10.1145/2159531.2159537` (S. Danicic, R. M. Hierons, M. R. Laurence, "Complexity of Data Dependence Problems for Program Schemas with Concurrency")
- **Claim checked:** For general equality-assignment program schemas with unbounded predicate arity, $\mathrm{SED}_S(f, v, l)$ is $\mathsf{NEXPTIME}$-complete and $\mathrm{SAD}_S(f, v, l)$ is $\mathsf{coNEXPTIME}$-complete (hardness holds even for deterministic-syntax sequential `if`/`while` schemas, $l = \mathrm{end}$, $O(1)$ predicates of arity $\le 2n$).
- **Window (UTC):** `2026-12-21T15:48:43Z` – `2026-12-21T15:52:48Z`
- **Verdict:** **`PASS`** (no prior resolution of unbounded-arity equality-assignment $\mathrm{SED}$/$\mathrm{SAD}$ complexity found; residuals disclosed below).

## Local Checks
- `tools/novelty_grep.py`: `1007.3878` (`0`), `2159537` (`0`), `Danicic` (`0`), `equality assignment` (`0`); `Hierons` (`5` lines, unrelated), `program schema` (`4` lines, unrelated).
- `tools/isitsolved_watch.py query`: `1007.3878` (`rc=0`, `0`), `Danicic` (`rc=0`, `0`), `program schema` (`rc=2`, `3` report hits; top hit unrelated EP2 dual bound `f10814b2a3d6`).

## arXiv Check (`.venv/bin/python tools/arxiv_fetch.py`)
- `abs/1007.3878`: `[Submitted on 22 Jul 2010 (v1), last revised 12 Apr 2011 (this version, v4)]`, `21 pages, 6 figures`. *(Minor metadata note: `TARGET.md` L18/L30 lists `v1 2010-07-22` without the `v4 2011-04-12` revision date.)*
- Queries:
  - `au:Laurence AND all:schema`: `tot=5` (`1007.3878v4`, `1705.07686v1`, `1705.09615v1`, plus 2 unrelated 2025/2026 papers).
  - `au:Danicic AND all:schema`: `tot=3` (`1007.3878v4`, `1705.07686v1`, `1705.09615v1`).
  - `all:"program schemas" AND all:"NEXPTIME"`: `tot=0`.
  - `all:"program schemas" AND all:"data dependence"`: `tot=3` (`1007.3878v4`, `1705.07686v1`, `1705.09615v1`).
- **`.tex` source scans of both 2017 follow-ups (`tools/arxiv_fetch.py eprint`):**
  - `1705.07686v1` ("On the computational complexity of dynamic slicing problems for program schemas", dynamic slicing of linear schemas, NP-hard): `0` hits for `NEXPTIME`, `coNEXPTIME`, `unbounded`, `1007.3878`, `2159537`, `equality assignment`. (`\sed`/`\sad` macros only in shared `commands.tex`; body matches are substring `sed` in words such as `based`/`used`.)
  - `1705.09615v1` ("Characterizing Minimal Semantics-preserving Slices of predicate-linear, Free, Liberal Schemas"): `0` hits for `NEXPTIME`, `coNEXPTIME`, `unbounded`, `1007.3878`, `2159537`, `equality assignment`. (Same shared `commands.tex` macros; body matches are substring `sed`.)

## Citation Graph Check (4-Index Unanimous: `2` Citers)
- **CrossRef** (`10.1145/2159531.2159537`, polite `mailto`): `2012 | refby=2 | upd=None`.
- **OpenCitations v2** (`10.1145/2159531.2159537`): `200`, `2/2` (`10.1002/cpe.3711`, `10.1145/2886098`).
- **Semantic Scholar** (`DOI:10.1145/2159531.2159537` and `ARXIV:1007.3878`): both `200`, `n=2`, `next=None` (exact same 2 papers).
- **OpenAlex single-work** (`10.1145/2159531.2159537` and `10.48550/arXiv.1007.3878`): both `200`, `W2121670372`, `cited_by_count=2` (`2015:1`, `2018:1`).
- **Both citers inspected (CrossRef abstracts + 2nd-order OCv2 counts):**
  1. `10.1002/cpe.3711` (2015/2016, "A systematic review of approaches for testing concurrent programs"): `refby=16` (`upd=None`), `OCv2=16`; survey on testing concurrent programs, unrelated to unbounded-arity equality-assignment schema complexity.
  2. `10.1145/2886098` (2018, "Static Backward Slicing of Non-deterministic Programs and Systems"): `refby=5` (`upd=None`), `OCv2=6` (incl. `arxiv:2301.11723`, `s11704-020`, `jss.2023/2024`, `cose.2024`, `ssrn.4845474`); NDPG slicing theory, unrelated to unbounded-arity schema complexity.

## DataCite & Zenodo Check (Policy `#1171`)
- **DataCite (`api.datacite.org/dois`):**
  - `"program schema" "NEXPTIME"`: `200`, `tot=0`.
  - `"data dependence" "program schemas"`: `200`, `tot=3` (`10.48550/arxiv.1007.3878`, `10.48550/arxiv.1705.09615`, `10.48550/arxiv.1705.07686`).
  - `1007.3878`, `2159537`, `"Danicic" "Laurence"`, `"equality assignments" "schema"`: timed out / `503` on initial pass (`task-2490`) and timed out on retry (`task-2499`).
- **Zenodo (`zenodo.org/api/records`):**
  - `"1007.3878"`: `200`, `tot=0`.
  - `"program schemas" AND "data dependence"`: `200`, `tot=0` (retry `task-2499`).
  - `"program schema" AND "NEXPTIME"`: `200`, `tot=0` (retry `task-2499`).
  - `"Danicic" AND "schema"`: timed out on both initial pass and retry (`task-2499`).

## HAL, GitHub & Web Search
- **HAL:** `"1007.3878"` (`200`, `0`), `"Danicic" "program schemas"` (`200`, `0`).
- **GitHub API:** `1007.3878` (`200`, `0`), `"Danicic" "program schemas"` (`200`, `0`), `"program schema" "NEXPTIME"` (`200`, `1`: `facebookresearch/atlas-lean/pull/9319`, "Add more planned database theory statements"; first `100` PR files scanned, `0` matches for `program schema|NEXPTIME|Danicic|1007\.3878`).
- **`search_web` (7 queries covering `Danicic`/`Hierons`/`Laurence`, `SED`/`SAD`, `program schemas`/`schemes` + `NEXPTIME`/`EXPTIME`/`PSPACE` + `unbounded arity`, `equality assignments` + `data dependence`, `uninterpreted programs`):** Only `arXiv:1007.3878` / *TOCL* 2012 (Brunel repo copy) matches `SED`/`SAD` + equality-assignment schemas (`PSPACE` bounded arity, `PSPACE`-hard unbounded). Closest neighboring literature is Mathur–Madhusudan–Viswanathan (*POPL 2019*, coherent uninterpreted programs with function applications, `PSPACE`-complete) and `EUF^n` / BSR fragments (distinct models).

## Disclosed Gaps / Residuals
- OpenAlex `filter=cites:` daily IP budget exhausted (`HTTP 429` until `~2026-12-22T04:40Z`); mitigated by unanimous 4-index citation count (`CR=OCv2=S2=OA=2`).
- DataCite API degraded/timed out on `1007.3878`, `2159537`, `"Danicic" "Laurence"`, and `"equality assignments" "schema"` (2 attempts each); Zenodo timed out on `"Danicic" AND "schema"` (2 attempts). Recommend re-checking those 5 queries at Gate 3 once APIs recover.
- `facebookresearch/atlas-lean/pull/9319` had only its first `100` changed files returned by REST (`0` matches in those `100` files); not scanned beyond page 1.
- 2nd-order citers of `10.1002/cpe.3711` (`16`) and `10.1145/2886098` (`6`) were enumerated by count/DOI prefix only, not individually opened (both 1st-order papers are unrelated to schema complexity).
- Paywalled ACM *TOCL* 2012 VoR and DBLP (Anubis PoW) not fetched.
