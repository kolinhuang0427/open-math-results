# Gate 3 Final Independent Novelty Receipt — `watch-4`

- **Target:** `targets/wu-1402.6067-c2rrdpq-containment/` — Zhilin Wu, *"Regular path queries on graphs with data: A rigid approach"*, `arXiv:1402.6067v1` (`2014-02-25`, 12.8 yr, `25 pages, 2 figures`, no JREF/DOI), Theorem `thm-crrdpq-containment` (`C2RRDPQ` containment: `EXPSPACE`-hard vs `2EXPSPACE`; proved **`2EXPSPACE`-complete**).
- **Independence:** `author=attack-1`, `Gate 1=check-2`, `Gate 2=watch-3`, `blind Pro audit=audit-1` (`AUDIT.md` R2 `PASS`, helper `wu-audit-lit`), **`Gate 3=watch-4`** (strictly independent of all prior roles).
- **Checked at:** `2026-12-21T15:31:10Z`–`2026-12-21T15:34:36Z`
- **Verdict:** **`PASS` (FINAL)** — zero prior-art resolutions across 2014–2026; **closed ALL Gate 2 minor gaps** (`HexagonMath` DNS gap, `2602.13120.src`, `2511.01025.src`, `2605.11190.src`, `ZN 1402.6067` retry, and `[Sav70]` DOI via OpenAlex).

## Checks Run & Gate 2 Residuals Closed

1. **Closed Gate 2 `2602.13120` / `2511.01025` / `2605.11190` `.src` eprint scans (`tools/arxiv_fetch.py eprint`, NO raw arXiv HTTP):**
   - `2602.13120.src` (`16` files — also confirmed to be the **`2026` `OCv2` citer** of `1410.2022` `10.2168/LMCS-11(3:10)2015`, `oci:06023137259-06801394690`): **`0` hits** across `1402.6067`, `C2RRDPQ`, `RRDPQ`, `Zhilin Wu`, `2EXPSPACE`, `rigid`+`(register|regular|path)`, `containment`+`2EXPSPACE`.
   - `2511.01025.src` (`3` files): `1` FP (*"rigid constraints of regular expressions on a solution path (RPQ)"*), **`0` real hits**.
   - `2605.11190.src` (`34` files): **`0` hits**.

2. **Closed Gate 2 `HexagonMath` DNS Gap (`/api/v1/works?q=...`):**
   - `1402.6067`: `0` | `C2RRDPQ`: `0` | `RRDPQ`: `0` | `rigid register automata`: `0` | `regular path queries data containment`: `0`.

3. **Mandatory `DataCite` + `Zenodo` APIs (`#1171`):**
   - **DataCite (`api.datacite.org/dois`):** `1402.6067=0`, `C2RRDPQ=0`, `RRDPQ=1` (self `10.48550/arxiv.1402.6067`), `"rigid regular path"=1` (self), `"rigidly guarded"=1` (`10.48550/arxiv.1410.2022`, `.tex`-verified at G2/`wu-audit-lit`), `"register automata" AND "2EXPSPACE"=3` (self + `MFCS 2021.58` / `2010.10912` nominal μ-calculus, `.tex`-checked unrelated by `wu-audit-lit`), `"C2RPQ" AND "data" AND "2EXPSPACE"=0`.
   - **Zenodo (`zenodo.org/api/records`):** **`1402.6067=0`** (on retry `HTTP 200`; initial call timed out), `C2RRDPQ=0`, `RRDPQ=0`, `"rigid regular path"=0`, `"rigid register"=0`, `"register automata" AND "containment"=0`.

4. **Citation Graphs (`OpenAlex` single-work, `OpenCitations v2`, `S2`, `CrossRef`):**
   - **OA single-work (`HTTP 200`):**
     - `W1486949897` (`1402.6067`): `yr=2014`, `cited_by_count=1` (`2015:1` = `1410.2022` Colcombet–Ley–Puppis, `.tex`-verified).
     - `10.2168/LMCS-11(3:10)2015` → `W294553674`: `yr=2015`, `cited_by_count=26` (`2026:4, 2024:1, 2023:2, 2022:3, 2021:9, 2019:6, 2018:1`).
     - `10.1016/S0022-0000(70)80006-X` → `W1982129592`: Savitch (1970), *"Relationships between nondeterministic and deterministic tape complexities"*, `1786` cites (`[Sav70]` DOI verified!).
   - **OCv2:** `10.48550/arXiv.1402.6067`: `0`. `10.2168/LMCS-11(3:10)2015`: **`5/5`** checked (`2026` `arxiv:2602.13120` `.src`-scanned above; `2021` `lics52264.2021.9470626` *Parikh's theorem for infinite alphabets*; `2019` `978-3-030-17127-8_23` *Equational Axiomatization of Algebras with Structure*; `2021` `978-3-030-71995-1_19` *Nondeterministic and co-Nondeterministic Implies Deterministic, for Data Languages*; `2022` `978-3-031-13188-2_13` *Reasoning About Data Trees Using CHCs* — all distinct data-language/algebra/tree topics).

5. **Local Watch, `HAL`, `Figshare`, `GitHub`, and `search_web`:**
   - `novelty_grep.py`: `1` unrelated hit (`Chen–Song–Wu 2016` MapReduce transducer commutativity).
   - `isitsolved_watch.py query`: `0` on `1402.6067`, `C2RRDPQ`, `RRDPQ`; `42` unrelated `regular path` hits (tournaments, path decomposition, graph conjectures, Frankl, etc.).
   - **HAL:** `0` across all 4 queries.
   - **Figshare:** `C2RRDPQ=0`, `RRDPQ=0`, `"1402.6067"=5` unrelated FPs (lipidomics, pedagogy, clinical).
   - **GitHub:** `0` repos across all 3 queries; `0` issues for `C2RRDPQ`/`1402.6067`, `2` unrelated `RRDPQ` PR hits (same as G2).
   - **`search_web` (plain-keyword queries):** checked `C2RRDPQ`/`RRDPQ` `2EXPSPACE`, `regular path queries` + `data` + `containment` + `2EXPSPACE` (2020–2026), `Logics with rigidly guarded data tests` (2025–2026), `register automata` + `containment` + `2EXPSPACE` (2020–2026: Mottet–Quaas 2019/2021 & Czerwiński–Mottet–Quaas ICALP 2021 on **unambiguous** register automata, distinct from `C2RRDPQ`), and `Zhilin Wu` (2015–2026). Zero prior closure found.

## Disclosed Residuals

- **`OpenAlex` `filter=cites:`:** `HTTP 429` until `~2026-12-22T04:40Z` (`W1486949897` `1/1` closed via G2/`wu-audit-lit`; `W294553674` `1410.2022` has `26` citers — `5/5` `OCv2` + `12/12` `S2` at G2 checked, remaining unenumerated due to `OA`/`S2` `429`).
- **`Semantic Scholar` & `CrossRef`:** `HTTP 429` on `ARXIV:1402.6067`, `ARXIV:1410.2022`, `Sav70`, and `LMCS-11(3:10)2015` (already verified via `OA` single-work + G2 `S2 /citations`).
- **`arXiv` grep-filtered queries (`all:"rigidly guarded"`, `all:"1410.2022"`, `all:"C2RPQ" AND all:"data" AND all:"containment"`):** returned `0` matching JSON lines (`grep` suppressed any timeout message, so treat as non-conclusive; `DC ["rigidly guarded"]=1` returned only `1410.2022`).
- **`DBLP`:** `HTTP 202` Anubis PoW (not bypassed, noted in `wu-audit-lit`).
- Off-arXiv manuscripts/theses/private repos not indexed in the above APIs.
