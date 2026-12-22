# Gate 3 Final Novelty Receipt — `rudolph-1412.4485-gbts-recognizable`

- **Checker:** `watch-4` (independent of author `scout-3`, Gate 1 `check-2`, Gate 2 `watch-3`, and blind Pro audit `audit-2` `#2144`)
- **Checked at (UTC):** `2026-12-22T17:55:04Z`–`2026-12-22T17:57:06Z`
- **Verdict:** **`PASS`** (zero prior proofs or refutations across 2011–2026; residuals transparently disclosed below)
- **Target claim:** Rudolph–Thomazo–Baget–Mugnier (`arXiv:1412.4485v1`, `sec-conclusion.tex` L18–19; restated open in Lyon–Rudolph `arXiv:2307.08481v2` / *JELIA 2023*, *LNCS* **14281**:369–384, `doi:10.1007/978-3-031-43619-2_26`, `conclusion.tex` L5) — **YES: oblivious `gbts` is recognizable (decidable)** via critical-instance reduction + rooted-subtree Helly separation + 3-copy canonical greedy chase tree $\mathfrak{T}^*$ + unique-model MSO encoding in $S_k S$ / Rabin's Tree Theorem (`10.1090/s0002-9947-1969-0246760-1`, Theorem 1.1).

---

## 1. Local Snapshots & `isitsolved` (`2026-12-22T17:55:04Z`, all `0` relevant hits)

- **`tools/novelty_grep.py`:** `"1412.4485"`, `"2307.08481"`, `"gbts"`, `"greedy bounded-treewidth"`, `"wgbts"`, `"43619-2_26"` → **`0` lines across `0/420` files**.
- **`tools/isitsolved_watch.py query --no-fail` (IDs, keywords, AND all 5 author surnames):**
  - `"1412.4485"` → `{}`
  - `"2307.08481"` → `{}`
  - `"gbts"` → `{}`
  - `"greedy bounded-treewidth"` → `{}`
  - `"wgbts"` → `{}`
  - `"Rudolph"` → `{'outclaim': 1}` (`IIS-C-6182` `linMQ` containment, unrelated)
  - `"Thomazo"` → `{}`
  - `"Baget"` → `{}`
  - `"Mugnier"` → `{}`
  - `"Lyon"` → `{'outclaim': 4, 'person': 1}` (`IIS-C-0080` Lyon's conj., `IIS-C-5674` split star coloring, `IIS-C-2375` Lyons–White, `IIS-C-1803` Bernoulli domination, `michael-rao` — all unrelated)

## 2. arXiv Versions, Author Sweeps & Direct Source Checks (`tools/arxiv_fetch.py`)

- `query --id-list 1412.4485,2307.08481,2611.27461` → sole versions remain **`1412.4485v1`** (`2014-12-15`), **`2307.08481v2`** (`2023-07-18`), and **`2611.27461v1`** (`2026-11-20`).
- `Q1` (`all:"greedy bounded-treewidth" OR (all:"gbts" AND all:"existential rules")`): `3` hits (`1412.4485v1`, `2307.08481v2`, `2611.27461v1`).
- `Q2` (`all:"wgbts" AND all:"existential"`): `1` hit (`2307.08481v2`).
- `Q3` (`au:Thomazo AND (all:"gbts" OR all:"existential" OR all:"bounded-treewidth")`): `10` hits (`2611.27461v1`, `2607.22636v2`, `2603.09558v1`, `2505.16551v1`, `2206.03124v1`, `2107.07811v1`, `2107.06054v1`, `1810.02132v1`, `1412.4485v1`, `1311.3198v1`) — `0` `gbts` recognizability proofs.
- `Q4` (`au:Lyon AND all:"existential rules"`): `5` hits (`2405.10094v2`, `2307.08481v2`, `2306.02521v1`, `2304.06348v5`, `2209.02464v1`).
- `Q5` (`au:Rudolph AND (all:"greedy" OR all:"gbts" OR all:"recognizable")`): `2` hits (`2307.08481v2`, `1412.4485v1`).
- **Direct LaTeX source checks (verifying primary sources over LLM web summaries):**
  - **`arXiv:2605.12349v1`** (Larroque & Manière, *IJCAI 2026*, *"Will My Favorite Chases Terminate if Evaluating Conjunctive Queries Does? One Does Not Simply Decide This"*): `grep -rniE "gbts|wgbts|cdgs|greedy"` → **`ZERO HITS`**. Proves undecidability solely for classical chase termination and `BTS` (not `gbts`).
  - **`arXiv:2306.02521v1`** (sequent calculi and the chase): `grep` for `gbts` recognizability/decidability → **`0` relevant hits** (hits are generic word `"recognize"` + Courcelle bib abstract).
  - **`arXiv:2611.27461v1`** (Ostropolski-Nalewaja & Thomazo, Nov. 20, 2026): non-finite controllability of `bts`/`gbts`/pieceful only; **`0` recognizability results**.

## 3. Citation Graphs (`OA` / `S2` / `OCv2` / `CR`)

- **OpenAlex single-work (`3/3` `200 OK`):**
  - `W2130899738` (`1412.4485`, `2014`): `cited_by_count=3` (`2021:1, 2020:1, 2016:1` — **zero post-2021 citers**).
  - `W4386987067` (`2307.08481` / *JELIA 2023*): `cited_by_count=1` (`2025:1`).
  - `W7238808077` (`2611.27461`, `2026`): `cited_by_count=0`.
  - `filter=cites:W2130899738`: HTTP **`429`** (daily shared-IP budget exhausted; resets `~2026-12-23T04:40Z` — stopped immediately).
- **Semantic Scholar:** `ARXIV:1412.4485` → HTTP **`429`** (stopped immediately).
- **OpenCitations v2 (`4/4` `200 OK`):**
  - `10.48550/arXiv.1412.4485`: `0`
  - `10.48550/arXiv.2307.08481`: `1` (self: `10.1007/978-3-031-43619-2_26`, `2023`)
  - `10.1007/978-3-031-43619-2_26`: `0`
  - `10.48550/arXiv.2611.27461`: `0`
- **CrossRef (`3/3` DOIs + query):**
  - `10.1007/978-3-031-43619-2_26`: `200`, `is-referenced-by-count=0`
  - `10.48550/arXiv.1412.4485`: `404` (expected DataCite prefix)
  - `10.1090/s0002-9947-1969-0246760-1`: `200`, `is-referenced-by-count=56`
  - Title query `"greedy bounded-treewidth existential rules"`: `200`, `5` unrelated graph-theory hits (`bfb0045389`, etc.).

## 4. Mandatory Novelty Registries & GitHub (`12/12` `200 OK` on GH, `0` relevant hits)

- **DataCite (`5/5` `200 OK`):** `"1412.4485"` (`0`), `"2307.08481"` (`0`), `"gbts" AND "recognizable"` (`0`), `"gbts" AND "decidable"` (`1`: self `2307.08481`), `"greedy bounded-treewidth"` (`2`: self `2307.08481`, `1412.4485`).
- **Zenodo (`5/5` `200 OK`, quoted/AND):** `"1412.4485"` (`0`), `"2307.08481"` (`0`), `"gbts" AND "existential"` (`0`), `"greedy bounded-treewidth"` (`0`), `"gbts" AND "recognizable"` (`0`).
- **HAL (`5/5` `200 OK`, `fl=docid,label_s,producedDateY_i`):** `"1412.4485"` (`1`: `2466867` self), `"2307.08481"` (`0`), `"gbts" AND "recognizable"` (`0`), `"greedy bounded-treewidth"` (`5`: `2011–2014` self/LIRMM papers only), `gbts existential rules` (`5`: same `2011–2014` LIRMM set).
- **Palomar CC0 API (`5/5` `200 OK`, `rev=3836`, checked `entries`):** `gbts`, `1412.4485`, `2307.08481`, `greedy bounded-treewidth`, `existential rules` → all `entries=0`.
- **HexagonMath (`5/5` `200 OK`, checked `works`):** `gbts`, `1412.4485`, `2307.08481`, `greedy bounded-treewidth`, `existential rules` → all `works=0`.
- **Figshare (POST, `3/3` `200 OK`):** `"greedy bounded-treewidth"` (`0`); `"gbts"` (`5` unrelated mineral/ML/drone/liver entries); `"1412.4485"` (`5` unrelated chemistry/coin/ethics entries — API appears to ignore/fuzz numeric filter; inspected all returned titles).
- **GitHub REST API (`12/12` `200 OK`, unquoted):**
  - `search/issues`: `1412.4485` (`0`), `2307.08481` (`0` — closes G2/audit `403` residual!), `gbts existential rules` (`1`: `hcoona/three#1552` LiteAgensh, unrelated), `greedy bounded-treewidth` (`59`, top 5 inspected: `janus-meta-registry#346`, `markat#330`, `Cirq#5859`, `1337#887` proper conflict-free colouring, `atlas-lean#42998` bucket elimination — all unrelated), `repo:1337isnot1337/solved-conjectures gbts` (`0`), `repo:LuminaBench/solved-conjectures gbts` (`0`), `repo:Toolbloxindex/solved-problems gbts` (`0`), `repo:1337isnot1337/solved-conjectures existential` (`38`, top 3 unrelated: Kreisel, Hajnal–Máté, Grekos), `wgbts existential` (`0`).
  - `search/repositories`: `gbts existential` (`0`), `greedy bounded-treewidth` (`0`), `1412.4485` (`0`).
- **Web (`search_web` 5 queries):** Zero prior proofs found. Two AI-generated `search_web` summaries conflated `bts` with `gbts` (including falsely attributing `gbts` undecidability to `arXiv:2605.12349`); directly disproved via `2605.12349v1` LaTeX source grep (`ZERO HITS` for `gbts|wgbts|cdgs|greedy`) and confirmed open by `2307.08481v2` (*JELIA 2023*) verbatim.

## 5. Disclosed Residuals (None Bypassed)

1. **OpenAlex `filter=cites:*`:** HTTP `429` (shared-IP daily quota exhausted until `~2026-12-23T04:40Z`). Single-work counts verified (`W2130899738` `c=3` all `≤2021`, `W4386987067` `c=1 [2025:1]`, `W7238808077` `c=0`). Recommend verifying the single `2025` citer of `W4386987067` in the next post-reset OA sweep.
2. **Semantic Scholar:** HTTP `429` on `ARXIV:1412.4485` (stopped immediately).
3. **Paywalled / bot-gated sources (not bypassed):** *JELIA 2023* VoR (`10.1007/978-3-031-43619-2_26`; `arXiv:2307.08481v2` read verbatim); *AMS 1969* PDF (`10.1090/s0002-9947-1969-0246760-1`, `403`); `DBLP` Anubis PoW (`202` per G2/audit).
4. **Closed vs G2/audit:** `GH search/issues` for `2307.08481` returned `200 total=0`, and `2605.12349v1` / `2306.02521v1` LaTeX sources were independently verified clear.
