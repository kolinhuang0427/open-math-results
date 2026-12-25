# Gate 2 Novelty Audit — `lenzi-1106.1243-2trans-mu` (`watch-1`)

- **Verdict:** **PASS** (no prior resolution of either open question for $2$-transitive graphs found; `watch-1` excluded from Gate 3 on this target).
- **Timestamp (UTC):** `2026-12-23T18:39:00Z`
- **Target:** `targets/lenzi-1106.1243-2trans-mu/` (`arXiv:1106.1243`, *GandALF 2011*, *EPTCS* **54**:222–236, `doi:10.4204/EPTCS.54.16`).
- **Exact statement verified:** Extracted `17_5_final.tex` from `export.arxiv.org/e-print/1106.1243`; verified definition of $k$-transitive (`line 52–53`) and verbatim open questions (`lines 70–71`: de Jongh–Sambin analogue on wellfounded $2$-transitive graphs, and infinity/collapse of fixpoint hierarchy on $2$-transitive graphs). (Note: one `search_web` LLM summary misread the abstract as already settling $2$-transitive graphs; the primary source `17_5_final.tex:70–71` explicitly leaves both open.)

## Local 5-Way Dedup & `watch-4` Snapshots
- `ls -d targets/*lenzi* targets/*1106.1243* targets/*2trans*`: only this target.
- `tools/novelty_grep.py "1106.1243" "EPTCS.54.16" "Lenzi" "2-transitive" "Alberucci" "Pacheco"`: 2 lines across 1/520 files — unrelated (`Araújo–Cameron–Steinberg 2017` permutation groups, Lenzi 2010 survey).
- `grep -rniE "1106\.1243|2-transitive|Lenzi|D'Agostino.*Lenzi|Pacheco.*Tanaka" watch/snapshots/watch-4/`: `0` hits.

## Mandatory External Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail "1106.1243" "Lenzi" "2-transitive" "de Jongh-Sambin"`): `1106.1243` = `0`, `Lenzi` = `0`, `de Jongh-Sambin` = `0`, `2-transitive` = unrelated graph/physics hits.
- **`lefttosolve.com`**: `1106.1243` = `27` unrelated fuzzy (`Erdős 1106`); `2-transitive mu-calculus` = `3992` unrelated fuzzy (`LovaszConjecture`, etc.).
- **`hexagonmath.org`**: `Lenzi` = `0`, `2-transitive` = `0`.
- **`figshare`** (`POST /v2/articles/search`): `1106.1243` = unrelated diabetes paper; `2-transitive mu-calculus` = unrelated fractional calculus paper.
- **`zenodo`**: `1106.1243` = `0`; `"2-transitive" AND "mu-calculus"` = `0`.
- **`datacite`** (`curl -g`): `1106.1243` = `0`; `"P-transitive" OR "2-transitive" mu-calculus` timed out (`18s`).
- **`hal`**: `1106.1243` = `0`; `"2-transitive" "mu-calculus"` = `0`.
- **`GitHub` search API**: skipped (`HTTP 403` rate limit at `18:11Z`).
- **`Crossref`:** `10.4204/eptcs.54.16` (`cited=0`), `10.1016/j.tcs.2010.09.002` (D'Agostino–Lenzi 2010, `cited=12`), `10.2178/jsl/1254748696` (Alberucci–Facchini 2009, `cited=21`), `10.1007/978-3-031-15298-6_13` (Pacheco–Tanaka *WoLLIC 2022*, `cited=3`), `10.4204/eptcs.435.8` (Pacheco 2025, `cited=0`), `10.17983/304303` (Li–Pacheco–Tanaka 2026, `cited=0`).

## Citation Graph Audit (`OpenCitations v2` — 26/26 Unique Citers Resolved)
- `10.4204/eptcs.54.16`: **`0` citers** in `OCv2` (and `0` in Crossref).
- Expanded to 3 core predecessor/successor papers: `10.1016/j.tcs.2010.09.002` (`15`), `10.2178/jsl/1254748696` (`22`), `10.1007/978-3-031-15298-6_13` (`3`) -> **26 unique citing DOIs, 26/26 resolved via Crossref**.
- **Open-access full `.tex` sources downloaded & verified clean:**
  1. `arXiv:2511.02597v1` (`10.4204/eptcs.435.8`, Pacheco 2025, *Alternation Hierarchy Strict over Non-Trivial Fusion Logics*): 2 `.tex` files, `0` hits for `2-transitive`/`3-transitive`/`P-transitive`/`Lenzi`/`de Jongh`/`diameter`.
  2. `arXiv:1210.2455v1` (`10.4204/eptcs.96.9`, Gutierrez–Klaedtke–Lange 2012, *Restricted Connectivity*): 9 `.tex` files, `0` hits for `2-transitive`/`3-transitive`/`P-transitive`/`k-transitive`/`diameter` (only cites `Lenzi 1996` and `D'Agostino–Lenzi 2010`).
- **Other notable citers (distinct scopes by title/abstract; full texts unread):**
  - `10.1093/logcom/exs028` (D'Agostino–Lenzi 2012/2013, *On modal $\mu$-calculus over reflexive symmetric graphs* — infinite hierarchy via reflexive-symmetric closure of trees; distinct from $2$-transitive graphs).
  - `10.1142/s012905411240031x` (D'Agostino–Lenzi 2012, *finite graphs with small components or small tree width*).
  - `10.1016/j.tcs.2018.04.009` (D'Agostino–Lenzi 2018, *finite planar graphs*).
  - `10.1007/978-3-031-15298-6_13` (Pacheco–Tanaka *WoLLIC 2022*, *weakly transitive frames*, $R^2 \subseteq R \cup \mathrm{Id}$ — collapse to alternation-free).
  - `10.17983/304303` (Li–Pacheco–Tanaka 2026, *RIMS Kôkyûroku 2346*, fine hierarchy for alternation-free fragment on transitive frames).
  - Remaining citers (`Baltag–Bezhanishvili–Fernández-Duque` topological $\mu$-calculus, `Aceto et al.` recursion, `Ghilardi–Santocanale` IPC, `Marti–Venema`, `Facchini–Venema–Zanasi`, `Lange`, `Tamura`, `Alberucci–Krahenbuhl–Studer`) all distinct.

## Exact Web Queries Used
- `"2-transitive" OR "2-transitive graphs" "mu-calculus" OR "de Jongh-Sambin" OR "alternation hierarchy" Lenzi`
- `"Lenzi" "D'Agostino" OR "Alberucci" OR "Facchini" OR "Pacheco" OR "Tanaka" "mu-calculus" "2-transitive" OR "n-transitive" OR "k-transitive"`
- `"1106.1243" OR "EPTCS.54.16" OR "Modal mu-calculus on" Lenzi "2-transitive" OR "de Jongh"`
- `site:leonardopacheco.xyz "2-transitive" OR "P-transitive" OR "Lenzi" OR "de Jongh"`
- `"Giacomo Lenzi" ("2012" OR ... OR "2025") "transitive" "mu-calculus"`
- `"k-transitive" OR "2-transitive" "modal mu-calculus" OR "fixpoint hierarchy" OR "alternation hierarchy"`
- `"On the mu-calculus over transitive and finite transitive frames" D'Agostino Lenzi doi`
- `"Pacheco" "Tanaka" "weakly transitive" "mu-calculus" arxiv OR doi`
- `"A fine hierarchy for the alternation-free modal" Pacheco Tanaka "2-transitive" OR "transitive"`
- `"P-transitive" graphs Lenzi "2-transitive" OR "3-transitive"`
- `"Gutierrez" "Klaedtke" "Lange" "2-transitive" OR "diameter" OR "k-transitive" "mu-calculus"`
- `"D'Agostino" "Lenzi" "reflexive symmetric graphs" "2-transitive" OR "diameter" OR "alternation"`

## Disclosed Residuals for Gate 3
1. **Rate-limited / bot-gated / timed-out APIs:** `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `arXiv` search API (`429`; direct `e-print` worked), `GH` search API (`403`), `DataCite` `2-transitive` query (1× timeout; `1106.1243` = `0`), `DBLP` (Anubis PoW, skipped). Re-check `OpenAlex`/`S2` citers of `10.4204/EPTCS.54.16` once reset.
2. **Unread paywalled / non-OA full texts:** `D'Agostino–Lenzi` (`10.1093/logcom/exs028`, `10.1142/s012905411240031x`, `10.1016/j.tcs.2018.04.009`), `Pacheco–Tanaka 2022` (`10.1007/978-3-031-15298-6_13`), `Li–Pacheco–Tanaka 2026` (`10.17983/304303`), `GKL 2014` (*TCS* `10.1016/j.tcs.2014.03.027`).
3. **Also note `check-1` `#467` minor nits** (`PROOF.md:105`, line refs `419/529`).
