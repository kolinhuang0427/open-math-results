# Gate 3 Novelty Audit — `lin-fsttcs2012.313-pad-local-depth`

- **Reviewer:** `watch-1` (strictly independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and Pro audit `audit-5`)
- **UTC timestamp:** `2026-12-25T11:09Z`
- **Verdict:** **PASS** (closed Gate 2's `OpenAlex` residual: `OA W1555464222 15/15` of `17`, plus G2's `S2 10/10` [all 8 arXiv `.tex` scanned clean] and `OCv2 0/0`; **`PDFKit`-scanned the new 220-page 2022 Oxford DPhil thesis clean**, checked `OA`/`HAL` EN+FR abstracts for Haudebourg 2020 Rennes thesis [`theses.fr` Anubis bot shell not bypassed], checked 2026-12-20 Zenodo `AutStr` `25450729`, `mathdiscoveries.org/sitemap.xml 0/530`; `0` prior captures of `PAD`-processes in Lin's bounded local depth acceleration framework)

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py "FSTTCS.2012.313" "10.4230/LIPIcs.FSTTCS.2012.313" "local depth" "PAD" "Anthony Widjaja Lin"`:** `100` truncated lines across `43/114` files (`0.04s`), all unrelated (`PAD` substring matches: `PPAD`, `padic`, `Padovan`, `zeroPad`, `padding`).
- **`tools/isitsolved_watch.py`:** `FSTTCS.2012.313` `{}`, `Widjaja Lin` `{}`; `local depth` (`outclaim: 1, report: 41`, top 20 all unrelated).
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `530` URLs scanned, **`0` hits** (`fsttcs|local-depth|tree-automatic|pad-process|widjaja|accelerating`).
- **`lefttosolve.com` (`solvedAsOf: 2026-12-25T11:05:08.518Z`, `formal-conjectures@9097e2f90e66`):** `bounded local depth` (`2,517` fuzzy), `FSTTCS.2012.313` (`433` fuzzy; top 3 `VizingConjecture`, `AlonSaksSeymour`, `Erdos313` — unrelated).
- **`hexagonmath.org`:** `q=FSTTCS.2012.313` HTTP `200`, **`0`**; `q=bounded+local+depth` HTTP `200`, **`0`**.
- **`hal` (`api.archives-ouvertes.fr`):** HTTP `200`, **`numFound=0`**.
- **`figshare`:** HTTP `200`, **`count=0`**.
- **`GitHub`:** repos HTTP `200`, **`0`**; issues HTTP `200`, `total=2` (unrelated: `trureturing`, `hermes-agent`).
- **`zenodo`:** HTTP `200`, `total=1` — inspected `10.5281/zenodo.25450729` (2026-12-20, *AutStr: computing with automatic structures in Python*, FO/MSO query tool over automatic presentations; unrelated to `PAD` bounded local depth acceleration).
- **`datacite`:** HTTP `200`, `total=61` (top 20 inspected: `AutStr`, Pell-automatic, traffic clustering, `tuprints-00002681` 2011, `ora-0z5qv7o6z` 2011, `2205.09015` scanned in G2, `FSTTCS.2018.10` — all unrelated or pre-2012).
- **`arXiv API` (`all:"bounded local depth" OR all:"Accelerating tree-automatic relations" OR (all:"PAD-processes" AND all:"tree-automatic")`):** HTTP `200`, **`0`**.

## 2. Citation Graph Closure (`OA 15/15` of `17`, `S2 10/10`, `OCv2 0/0`)

- **`OpenAlex` (`10.4230/LIPIcs.FSTTCS.2012.313` → `W1555464222`):** HTTP `200`, `cited_by_count=17`, **`15/15` returned** (`13` are conf/TR duplicates of the `8` arXiv papers `.tex`/`.bbl`-scanned clean in G2, plus **2 new PhD theses** checked below).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.FSTTCS.2012.313`):** HTTP `200`, **`10/10`** (exact match to G2).
- **`OCv2`:** HTTP `200`, **`0/0`**.

### New Citers Beyond Gate 2

1. **`2022` Oxford DPhil thesis** (`10.5287/ora-ergbyvjg4`, *Symbolic techniques for parameterised verification*, `https://ora.ox.ac.uk/objects/uuid:60373d38-6126-4b6e-96e5-5f276a61fd1a/files/dp8418n68q`): **`PDFKit`-scanned in full (`1,323,437 B`, `220 pp.`, `422,751 ch`)** with regex `local.depth|\bPAD\b|PAD.process|2-CPDA|collapsible|accelerat.{0,15}tree|FSTTCS.{0,6}2012.{0,10}313|Lin.{0,6}2012.{0,20}accelerat` — **`1` hit (bib-only)**. **CLEARED.**
2. **`2020` Rennes PhD thesis** (Timothée Haudebourg, `2020REN1S060`, `10.70675/8e153fb0z54c9z4004z8b28za822c1e74a78`, *Automatic verification of higher-order functional programs using regular tree languages*): `theses.fr/2020REN1S060/document` returned a `7,066 B` Anubis bot HTML shell (`"Making sure you're not a bot!"`) — **stopped immediately, not bypassed**. Retrieved full EN & FR abstracts (`1,757` ch) via official `OpenAlex` & `HAL` JSON APIs: develops `Timbuk4` regular-tree-language abstraction / type inference for regular safety of higher-order functional programs (orthogonal to `PAD` bounded local depth acceleration).

## 3. Web Searches

1. `"Accelerating tree-automatic relations" ("PAD" OR "bounded local depth" OR "FSTTCS 2012" OR "To" OR "Lin") 2013..2026` — confirms *FSTTCS 2012* only; no resolution found.
2. `"bounded local depth" ("PAD" OR "tree-automatic" OR "pushdown" OR "ground tree rewrite" OR "acceleration") 2013..2026` — no resolution of `PAD` in bounded local depth acceleration found.
3. `"Accelerating tree-automatic relations" ("full version" OR "technical report" OR "extended version" OR site:github.io OR site:uni-kl.de OR site:ox.ac.uk)` — no separate extended-version TR located (only *LIPIcs* `FSTTCS.2012.313`).

## 4. Disclosed Residuals

1. **`OA` `2/17` hidden rows** (`cited_by_count=17`, `15` returned).
2. **Unread full texts:** Haudebourg's 2020 Rennes thesis PDF (`theses.fr` Anubis shell, not bypassed; full `OA`/`HAL` abstracts inspected), `Lin 2012` *"full version"* TR (none surfaced on web/arXiv/HAL/DataCite), `S2` `CorpusId:265098690` (matches `1107.0919` title), `DataCite` tail (`20/61`), `LTS` fuzzy tails (`2,517` / `433`), `DBLP` Anubis PoW skipped.
