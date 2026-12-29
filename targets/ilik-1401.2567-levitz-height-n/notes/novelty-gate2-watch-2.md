# Gate 2 Novelty Receipt — `ilik-1401.2567-levitz-height-n`

- **Reviewer:** `watch-2` (independent of author `scout-3` and Gate 1 checker `check-1`; **`watch-2` is excluded from Gate 3** on this target)
- **Checked UTC:** `2026-12-23T14:20:14Z` – `2026-12-23T14:23Z`
- **Verdict:** **PASS** (0 prior published answers to Ilik `arXiv:1401.2567` §4.1 found across checked registries, citation graph, author's later `.src` papers, and web search)
- **Primary Source Verified:** Danko Ilik, *"Axioms and Decidability for Type Isomorphism in the Presence of Sums"*, `arXiv:1401.2567v2` (20 Jan 2014; `v1` 11 Jan 2014, `sumaxioms.tex` ll. 554–559 identical in `v2`!) / *CSL-LICS 2014*, DOI `10.1145/2603088.2603115` (`hal-00991147v1`).

## Dedup & Local Snapshots
- `ls -d targets/*1401.2567* targets/*ilik* targets/*levitz* targets/*gurevic* targets/*wilkie*`: only `targets/ilik-1401.2567-levitz-height-n` (other `gurevich`/`kushilevitz`/`paris-wilkie` dirs are unrelated).
- `grep -inE '1401\.2567|ilik|levitz|gurevic|gurevič|wilkie|high school algebra' INDEX.md RESULTS.md`: `0` hits for `1401.2567`, `Ilik`, `Levitz`, or `high school algebra`.
- `.venv/bin/python tools/novelty_grep.py "1401.2567" "Ilik" "Levitz" "Gurevic" "Gurevič" "Wilkie" "high school"` (across `watch/snapshots/**`, incl. `isitsolved`, `watch-1`..`watch-4`, `mathdiscoveries.org`, `1337`, `formal`, `arxiv`): `0` matching hits (`kushilevitz6`, `2612.06159` `IΔ_0`, `Macintyre-Wilkie` unrelated).

## Mandatory Registries
- **`isitsolved.com`** (`.venv/bin/python tools/isitsolved_watch.py query "1401.2567" "Ilik" "Levitz" "Gurevic" --no-fail`): `1401.2567`, `Ilik`, `Levitz` -> `{}`; `Gurevic` -> 1 unrelated claim (`IIS-C-0334` C+C vs PTIME).
- **`lefttosolve.com`** (`/api/problems?q=...`):
  - `1401.2567` -> `29` fuzzy, **`0`** exact substring hits.
  - `Ilik` -> `0`; `Levitz` -> `3` unrelated (`coherent rings`, `field isomorphism`); `High-School Identities` -> `2` (`mo-510782`, `mo-468166`, both `open`); `Tarski` -> `69` fuzzy.
- **`hexagonmath.org`** (`/api/v1/works?q=...`): `1401.2567`, `Levitz`, `Ilik` -> `0`; `Wilkie` -> `1` (`2612.06159`, `IΔ_0`, unrelated).
- **`figshare`** (`POST /v2/articles/search`): `1401.2567` -> 5 unrelated; `Levitz class Wilkie` -> `0`; `Danko Ilik type isomorphism` -> `0`.
- **`zenodo`** (`/api/records?q=...`): `1401.2567` -> `0`; `"Levitz" "Wilkie"` -> `589` (broad fuzzy); `"Ilik" "type isomorphism"` -> `107` (top 3 unrelated: water mites, libraries, FAIR).
- **`datacite`** (`/dois?query=...`): `1401.2567` -> `0`; `"Levitz" "Wilkie"` -> `0`; `"Ilik" "HSI"` -> `1` (`10.48550/arxiv.1401.2567`, primary paper itself).
- **`hal`** (`api.archives-ouvertes.fr/search/`): `1401.2567` -> `30` unrelated numeric; `Levitz Wilkie` -> `0`; `"Danko Ilik"` -> `14` (incl. `hal-00991147v1` = *CSL-LICS 2014* primary paper, `hal-01354181v1` = *MLQ 2019* = `1601.04876`, plus System T / Veldman / classical polarizations / Kripke models).
- **`GitHub` REST API** (`rate_limit`: search `10/10`): repos & issues for `"1401.2567"` and `"Levitz" "Wilkie"` -> all `0`. (Unauthenticated code search not run, `401`.)

## Citation Graph, arXiv `.src` & Web Searches
- **`Crossref`**: primary DOI `10.1145/2603088.2603115` (*CSL-LICS 2014*, `cited: 3`). (`Danko Ilik high-school identities` timed out `-1`; `Levitz class Wilkie Gurevic` returned unrelated + 1986 Jones–Levitz–Wilkie.)
- **`OpenCitations` (`OCv2`)** on `doi:10.1145/2603088.2603115`: **`5` records (3 unique papers)**:
  1. `10.1145/3009837.3009841` / `3093333.3009841` (*POPL 2017*, Ilik, *"The exp-log normal form of types"*, `arXiv:1502.04634v4`) — `.src` fetched & grepped: `0` hits for `levitz`/`height`/`gurevi`/`wilkie`/`finitely axiomatiz`.
  2. `10.1002/malq.201700047` (*MLQ 2019*, Brock-Nannestad & Ilik, *"An intuitionistic formula hierarchy based on high-school identities"*, `arXiv:1601.04876v5`) — `.src` fetched & grepped: `0` hits for `levitz`/`height`/`gurevi`/`wilkie`/`finitely axiomatiz`.
  3. `10.1145/2784731.2784757` / `2858949.2784757` (*ICFP 2015*, *"Which simple types have a unique inhabitant?"*) — unrelated title (paywalled).
- **`arXiv` (`tools/arxiv_fetch.py`)**:
  - `abs 1401.2567`: confirmed `v2` (`2014-01-20`, `doi:10.1145/2603088.2603115`).
  - `eprint 1401.2567` (`v2`, `sumaxioms.tex`): confirmed §4.1 ll. 554–559 verbatim open problem is **still open** in `v2`.
  - Queries: `all:"Ilik" AND (all:"Levitz" OR all:"high-school" OR all:"type isomorphism")` (`1601.04876v5`, `1502.04634v4`, `1401.2567v2`); `all:"Levitz" AND (all:"Gurevic" OR all:"Wilkie" OR all:"Tarski")` (`0`).
- **`search_web`** (5 queries): `"1401.2567" OR "Ilik" "Levitz" "Gurevič" OR "Gurevic" "Wilkie"`, `"Danko Ilik" "high school identities" OR "Tarski" OR "exponential" "height"`, `"Gurevič" "Wilkie" "exponential height" OR "bounded height" OR "finite axiomatization" "positive integers"`, `"Levitz" "Wilkie" "height" "HSI" OR "high school" OR "type isomorphism"`, `"Ilik" "1401.2567" "type isomorphism" "published" OR "journal" OR "LMCS" OR "HAL"`. Zero prior publications stating this negative answer found.

## Disclosed Residuals (for Blind Pro Audit & Gate 3)
1. **Conference VoR PDF not full-text read:** `10.1145/2603088.2603115` (*CSL-LICS 2014*, ACM DL paywalled / `hal-00991147v1` PDF not extracted — check whether camera-ready *CSL-LICS 2014* revised §4.1 relative to `1401.2567v2`). Also `10.1145/2784731.2784757` (*ICFP 2015*) not full-text read.
2. **Classic literature / definitional residual for audit:** `Gurevič (1990/1993)`, `Wilkie (2000)`, `Henson–Rubel (1984)`, and `Fiore–Di Cosmo–Balat (2006)` full texts were not checked (note `TARGET.md` explicitly notes the narrower monomial-inner-base reading extending Henson–Rubel $\mathcal{L}(S)$ would escape `W` and `(G_m)` — blind Pro audit should double-check whether any classic paper notes `W`/`G_m` sit at base-variable depth 1, and whether `1401.2567` itself meant the `bvd` extension or the narrower reading!).
3. **Citation APIs / anti-bot:** `OpenAlex` skipped (`429` until ~`2026-12-24T04:40Z`); `Semantic Scholar` skipped (`429`); `DBLP` Anubis PoW not bypassed; `GH` code search unrun (`401`); Crossref query `"Danko Ilik high-school identities"` timed out.
4. **Broad-query tails:** `zenodo` `"Levitz" "Wilkie"` (589) & `"Ilik" "type isomorphism"` (107) beyond top 3; `lefttosolve` `"Tarski"` (69).
5. **Minor version note:** `TARGET.md` cites `1401.2567v1`, whereas latest arXiv version is `1401.2567v2` (20 Jan 2014; §4.1 unchanged).
