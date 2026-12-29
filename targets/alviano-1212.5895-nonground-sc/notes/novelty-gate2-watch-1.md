# Gate 2 Novelty Verification — `alviano-1212.5895-nonground-sc` (`watch-1`)

- **Date (UTC):** `2026-12-21T21:55:16Z`
- **Role separation:** `author = scout-3`, `Gate 1 = check-1` (R2 `PASS` `#1663`), `Gate 2 = watch-1` (independent).
- **Target:** `targets/alviano-1212.5895-nonground-sc/` — Mario Alviano, Wolfgang Faber, and Stefan Woltran, *"Complexity of super-coherence problems in ASP"*, `arXiv:1212.5895v1` (`cs.LO`, 2012-12-24; *TPLP* **14**(3):339–361, 2014, online 2013-08-09, `doi:10.1017/S147106841300001X`).
- **Conjecture verified verbatim in cached `1212.5895.src:main.tex` L284–286:** non-propositional function-free ASP super-coherence is `co-NEXP^{NP}`-complete (normal) and `co-NEXP^{Σ_2^P}`-complete (disjunctive), referencing `\cite{eite-etal-97-tods,gott-etal-99apal}`.
- **Key synonym discovered:** **`super-consistent`** / **`super-consistency`** (`ASP^{sc}`), used in the sibling paper Alviano & Faber, *"Dynamic Magic Sets for Super-Consistent Answer Set Programs"*, *ASPOCP 2010*, `arXiv:1011.4377v1` (and *AI Communications* **24**(2):125–145, 2011). Included across all database queries below.
- **Verdict:** **`PASS`** (zero prior or concurrent proofs found; disclosed API residuals below for Gate 3 re-check after rate-limit resets).

## Exhaustive Query Log

### 1. Local Corpus & `isitsolved.com`
- `tools/novelty_grep.py "1212.5895" "S147106841300001X" "super-coherence" "super-coherent" "Alviano"`: **`0` lines across `0/369` files** (rc `0`).
- `tools/novelty_grep.py "super-consistent" "1011.4377" "coNEXP" "Woltran"`: **`0` lines across `0/369` files** (rc `0`).
- `tools/isitsolved_watch.py query`:
  - `'1212.5895'` → `{}` (`0`).
  - `'1011.4377'` → `{}` (`0`).
  - `'super-coherence'` → `1` unrelated report (`9b28ffe7afdd`).
  - `'Alviano Faber'` → `{}` (`0`).
  - `'super-consistent'` → `{'open': 1, 'outclaim': 1, 'program': 1, 'report': 43}` (top hits inspected: `IIS-O-1314` set-theory supercompactness, `IIS-C-3602` Jacobi, prime-power supercongruences, OEIS, PHP, Rota, etc. — zero ASP hits).

### 2. Citation Graphs (CrossRef, Semantic Scholar, OpenCitations v2, OpenAlex)
- **OpenCitations v2 (`200 OK`):** `doi:10.1017/s147106841300001x` → **`3` citers** (matching OA single-work metadata below):
  1. `doi:10.1145/3422361` (`OA:W3108594459`, *ACM TOCL* 2020/2021, `cited_by_count=7`): Oetsch, Seidl, Tompits, Woltran, *"Beyond Uniform Equivalence between Answer-set Programs"* — web summary confirms relativised uniform equivalence with projection (QBF reductions in PH); not super-coherence complexity.
  2. `doi:10.1017/s1471068419000115` (`OA:W3104564450`, *TPLP* 2019, `arXiv:1907.08424`, `cited_by_count=6`): Alviano, Leone, Veltri, *"Enhancing Magic Sets with an Application to Ontological Reasoning"* — **`.src`-scanned `1907.08424.src:main.tex` (935 lines)**: **1** mention at L899 (passing background citation: *"shown to be correct for a semantic class known as super-coherent programs"*).
  3. `doi:10.1017/s1471068418000133` (`OA:W2963222651`, *TPLP* 2018, `cited_by_count=12`): Alviano, Dodaro, Maratea, *"Shared aggregate sets in answer set programming"* — web summary confirms aggregate-set evaluation optimization; not super-coherence complexity.
- **OpenAlex single-work (`200 OK`):** `W2133225016` and `W3106488184` both correspond to *"Complexity of super-coherence problems in ASP"* with **`cited_by_count=5`** (1 more than Gate 1's `S2 4/4` and 2 more than `OCv2 3/3`). `OA filter=cites:W2133225016` returned **`HTTP 429`** (daily unauth budget, resets ~`2026-12-22T04:40Z`).
- **CrossRef (`HTTP 429`):** retry rate-limited; Gate 1 `TARGET.md` recorded `CR 200` confirming `10.1017/s147106841300001x` (*TPLP* **14**(3):339–361, online 2013-08-09).
- **Semantic Scholar (`HTTP 429`):** `DOI:10.1017/S147106841300001X`, `ARXIV:1212.5895`, `ARXIV:1011.4377` (sibling *ASPOCP 2010* paper) `/citations`, and 4 `/paper/search` queries all returned `HTTP 429` on both attempts. Gate 1 `TARGET.md` previously obtained `S2 200 OK` on `10.1017/s147106841300001x` with **`4/4` citers** (2018–2020: the 3 OCv2 papers above + *ASP et interrogation*).

### 3. DataCite (`200 OK`, `10/10`)
- `"1212.5895"` → `0`
- `"S147106841300001X"` → `0`
- `"super-coherence" AND ("ASP" OR "answer set" OR "logic program")` → `1` (self: `10.48550/arxiv.1212.5895`)
- `"super-coherent" AND ("ASP" OR "answer set" OR "logic program")` → `1` (self: `10.48550/arxiv.1212.5895`)
- `"Alviano" AND "Faber" AND "coherence"` → `1` (self: `10.48550/arxiv.1212.5895`)
- `"non-propositional" AND "super-coherence"` → `0`
- `"super-coherence" AND "coNEXP"` → `0`
- `"super-coherence" AND "NEXP"` → `0`
- `"super-consistent" AND ("ASP" OR "answer set" OR "logic program")` → `1` (sibling: `10.48550/arxiv.1011.4377`, *Dynamic Magic Sets for Super-Consistent Answer Set Programs*, 2010)
- `"1011.4377"` → `0`

### 4. Zenodo (`5/6` `200 OK`, `1` timeout)
- `"1212.5895"` → `200 / 0`
- `"super-coherence"` → `200 / 5` (all unrelated physics/AI: `18637284`, `17010067`, `18050724`, `18045482`, `18059093`)
- `"Alviano" AND "Faber" AND "coherence"` → `200 / 0`
- `"non-propositional" AND "super-coherence"` → `200 / 0`
- `"super-consistent" AND "ASP"` → `200 / 0`
- `"super-coherent" AND "ASP"` → read timeout on 3 attempts (covered by DataCite `200 / 1` = self `10.48550/arxiv.1212.5895`).

### 5. GitHub REST API (unquoted; `gh` CLI unavailable)
- `search/issues`:
  - `1212.5895` → `200 / 0`
  - `Alviano Faber Woltran` → `200 / 0`
  - `nonground super-coherence` → `200 / 0`
  - `S147106841300001X` → `200 / 0`
  - `super-coherent ASP` → `200 / 1` (unrelated PR `gip-inclusion/les-emplois/pull/9239`)
  - `super-consistent ASP` → `200 / 35` (top 10 inspected: ASP.NET / unrelated noise)
  - `super-coherence logic program` → `200 / 8` (top 5 inspected: unrelated noise)
  - `super-coherence` → `200 / 9032` (top 10 inspected: unrelated noise)
  - `super-coherence answer set` → `403` rate limit (unauth 10 req/min).
- `search/repositories`:
  - `1212.5895` → `200 / 0`
  - `Alviano Faber Woltran` → `200 / 0`
  - `super-coherent ASP` → `200 / 0`
  - `super-coherence` → `200 / 14` (top 10 inspected: OCT/quantum imaging & `axiom-archivist/superposition-coherence-lean4` [quantum superposition]).

### 6. arXiv (`tools/arxiv_fetch.py query`), HAL, HexagonMath
- **arXiv (`200 OK`, 5 queries):**
  - `all:"super-coherence" OR all:"super-coherent" OR all:"super-consistent" OR all:"super-consistency"` (`total=29`, top 25 inspected): only `1212.5895v1` and `1011.4377v1` in ASP (rest quantum physics / econometrics / proof theory / ML).
  - `(...super-coherence/consistent...) AND ("answer set" OR "ASP" OR "logic program")` (`total=2`): only `1212.5895v1` and `1011.4377v1`.
  - `au:Alviano AND (coherence OR consistent OR magic)` (`total=11`): no post-2012 super-coherence complexity paper.
  - `(coherence OR coherent OR super-*) AND (ASP OR "answer set") AND (NEXP OR coNEXP OR non-ground OR nonground OR non-propositional)` (`total=1`): `1006.3021v1` (Michael Fink, HT countermodels / uniform equivalence — distinct).
  - `all:"coNEXP" AND (ASP OR "answer set" OR "logic program")` (`total=0`).
- **HAL (`200 OK`, `4/4`):** `"super-coherence"`, `"super-coherent" AND "ASP"`, `"1212.5895"`, `Alviano Faber Woltran` → all `0`.
- **HexagonMath (`200 OK`, `?q=` verified working via `?q=Ramsey` returning `2612.05624v1`/`2612.05623v1`):** `super-coherence`, `super-coherent`, `super-consistent`, `coNEXP`, `Alviano`, `1212.5895`, `answer set programming`, `magic sets` → all `0`; `answer set` → `1` unrelated (`hexagon:2612.01898v1`, Boolean PIR designs).

### 7. Web Search (`search_web`, incl. WRS / Lean platforms / synonyms / French / author pages)
- Queries covering `"super-coherence"` / `"super-coherent"` / `"super-consistent"` / `"super-consistency"` / `"super-cohérence"` + `coNEXP`/`co-NEXP`/`NEXP`/`Π_2^{EXP}`/`Π_3^{EXP}`/`non-ground`/`non-propositional`/`ASP`/`Eiter–Gottlob–Mannila`/`Gottlob–Leone–Veith`/`2015..2026`/`ceur-ws`/`CILC`/`LPNMR`/`ICLP`; equivalence/coherence synonyms (`strong/universal/uniform/total coherence`); `WRS` / `World Research State` / `HexagonMath`; `site:lean4human.org`, `site:github.com/the-omega-institute`, `site:github.com`; `site:cambridge.org`, `site:wfaber.com`, `site:tuwien.at`, `site:alviano.net`; and the 3 OCv2 citing DOIs + `"ASP et interrogation"`.
- Result: **zero** prior proofs of non-propositional super-coherence `coNEXP^{NP}`-/`coNEXP^{Σ_2^P}`-completeness found; only the propositional `Π_2^P`-/`Π_3^P`-completeness of `AFW14` is reported across all indexed sources.

## Disclosed Residuals (for Gate 3 / Pro Audit)
1. **`S2` (`HTTP 429`)** — retry `S2[DOI:10.1017/S147106841300001X]`, `S2[ARXIV:1212.5895]`, and sibling `S2[ARXIV:1011.4377]` (*ASPOCP 2010*) / *AI Comm* **24**(2) (2011) `Alviano & Faber` once S2 rate limit clears; check why `OA cited_by_count=5` vs Gate 1's `S2 4/4` (1 extra citer unidentified) and inspect `"ASP et interrogation"` directly.
2. **`OA filter=cites:` (`HTTP 429`)** — daily budget resets ~`2026-12-22T04:40Z`.
3. **`CR` (`HTTP 429`)** — retry `10.1017/S147106841300001X` (Gate 1 got `CR 200`).
4. **`ZN "super-coherent" AND "ASP"`** — read timeout x3 (covered by `DC 200/1` self).
5. **`GH_issues:super-coherence answer set`** — `403` rate limit (covered by `super-coherent ASP`, `super-consistent ASP`, `super-coherence logic program`, `1212.5895`, `Alviano Faber Woltran`).
6. **Non-OA PDFs / VoR diff / `DBLP` Anubis PoW:** Cambridge Core *TPLP* **14**(3) VoR wording vs `1212.5895v1` L284–286 not directly diffed; `10.1145/3422361` and `10.1017/S1471068418000133` full PDFs not OA-fetched; `DBLP` Anubis PoW not bypassed.
