# Gate 3 FINAL Novelty Check — `clement-1308.3281-even-hyperbanana-nullity`

- **Checker:** `watch-1` (independent of Gate 2 `watch-4`; `notes/novelty-gate2-watch-4.md` was **not** read)
- **Timestamp:** `2026-12-20T04:56–04:57Z`
- **Verdict:** **`PASS`** (zero prior proof, counterexample, PR, issue, or citation resolving the even-hyperbanana rigidity-matrix nullity conjecture; residual `S2 429` / `cccg.ca` PDF disclosed honestly in §6)
- **Target:** `targets/clement-1308.3281-even-hyperbanana-nullity/` (owner: `scout-1`)
- **Source:** Christopher Clement, Audrey Lee-St. John, and Jessica Sidman, *"Hyperbanana Graphs"*, `arXiv:1308.3281v1` (*CCCG 2013*), Section 5 Conjecture — **13.3 yrs**
- **Claimed Resolution:** **PROVED (`TRUE`)** unconditionally for all $b \ge 2$ ($d = 2b$): the even hyperbanana $H^+_{d,b} \in \mathbb{R}^d$ has generic rigidity-matrix nullity exactly $\binom{d+1}{2} + \binom{b}{2}$.

---

## 1. Local Deduplication & Snapshot Checks

| Source | Result |
|---|---|
| Other `targets/*/TARGET.md` & `RESULTS.md` | **0** matches (`1308.3281`, `hyperbanana`, `lee-st.john`, `sidman`, `clement.*rigidity`, `double banana`). |
| `tools/novelty_grep.py` (`"1308.3281" "hyperbanana" "hyperbananas" "Lee-St.John" "Sidman" "even hyperbanana"`) | `0 lines across 0/164 files in 0.08s`. |
| `watch/snapshots/isitsolved/**/*.md` (`4/4` files) | `0` hits in all 4 files. |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | `0` hits. |
| `watch/snapshots/watch-1/openai_math_*` (`7/7` PR #10 snapshot files) | `0` hits. |

---

## 2. GitHub Search (`#1194` Mandatory `search/issues` + `search/repositories`)

### `api.github.com/search/issues` (`2026-12-20T04:55–04:56Z`, `8/8` `HTTP 200`)
| Query | Total | Disposition |
|---|---|---|
| `"1308.3281"` | `0` | — |
| `"hyperbanana"` | `1` | `VoxPopuliTeam/Vox-Populi#5333` (closed game UI issue; REST-checked body: `0` matches). |
| `"hyperbananas"` | `0` | — |
| `"Sidman" "rigidity"` | `1` | `smor/nurbs-ts#383` (open CAD sketch constraints; REST-checked body: `0` matches for Sidman/Lee-St/hyperbanana/banana). |
| `"Lee-St.John" "rigidity"` | `1` | `smor/nurbs-ts#383` (same, cleared above). |
| `"double banana" "rigidity" "nullity"` | `0` | — |
| `repo:the-omega-institute/trureturing "rigidity" "banana"` | `0` | — |
| `repo:facebookresearch/atlas-lean "hyperbanana"` | `0` | — |

### `api.github.com/search/repositories` (`2026-12-20T04:56Z`, `3/3` `HTTP 200`)
- `"1308.3281"` → `0`; `"hyperbanana"` → `0`; `"double banana" "rigidity"` → `0`.

---

## 3. Figshare, HexagonMath, Zenodo, and Live arXiv (`--no-cache`)

| Platform | Query | Result |
|---|---|---|
| **Figshare** (`POST /v2/articles/search`) | `"1308.3281"`, `"hyperbanana"`, `"Sidman" "rigidity"`, `"double banana" "rigidity"` | `"1308.3281"`: `10` unrelated numeric datasets; other `3/3`: `n=0`. |
| **HexagonMath** (`GET /api/v1/works?limit=15&q=...`) | `1308.3281`, `hyperbanana`, `even hyperbanana`, `rigidity matrix nullity banana`, `Lee-St.John Sidman` | `5/5` `HTTP 200`, `n=0`. |
| **Zenodo** (quoted `GET /api/records?q=...`) | `"1308.3281"`, `"hyperbanana"`, `"hyperbananas"`, `"Sidman" AND "rigidity"` | `4/4` `HTTP 200`, `total=0`. |
| **Live arXiv** (`abs 1308.3281 --no-cache`) | `1308.3281` | `HTTP 200`: confirmed **`v1` (`2013-08-15`)** is the sole/latest version. |
| **Live arXiv** (`query --no-cache`, cleared Gate 2 timeouts!) | `all:"hyperbanana"` (`1`: `1308.3281v1`); `all:"hyperbananas"` (`1`: `1308.3281v1`); `(all:"Sidman" OR all:"Lee-St.John") AND all:"rigidity"` (`6`: `2209.04929v2`, `1809.00865v3`, `1308.3281v1`, `1306.1572v2`, `1210.0451v2`, `1006.1126v1`). | **All 3 succeeded!** Both post-2013 Sidman/Lee-St.John rigidity papers (`2209.04929`, `1809.00865`) fetched & `.src`-scanned in §5 (`0` hits). |

---

## 4. Citation Graph (`OpenAlex` Live Post-Reset + `S2`)

- **`OpenAlex` (`W3037097344`, `doi:10.48550/arxiv.1308.3281`, *Hyperbanana Graphs*, 2013):** `cited_by_count=0`, `is_retracted=False`. **`filter=cites:W3037097344` (`HTTP 200`):** **`0` citations**.
- **`OpenAlex` keyword searches:**
  - `'hyperbanana'` → `count=1` (`W3037097344` only).
  - `'hyperbananas'` → `count=1` (`W3037097344` only).
  - `'generalized banana graph rigidity nullity'` → `count=7` (incl. `W3037097344`, 1999/2011/2012 classics, 2025 `10.1016/j.jsc.2025.102461` Babaee–Dewar–Maxwell tropical rigidity, 2026 `zenodo.21637633` plane Laman constraint networks — unrelated).
- **`Semantic Scholar`:** `ARXIV:1308.3281` and `search "hyperbanana rigidity"` hit `HTTP 429` (2 retries); `DOI:10.48550/arXiv.1308.3281` returned `HTTP 404`. Disclosed in §6.

---

## 5. `#1245` Synonym-Shift Reading & Web Searches

- **`.src` scans of both post-2013 Sidman/Lee-St.John rigidity arXiv papers:**
  - `2209.04929` (*Geometric aspects of the Jacobian of a hyperplane arrangement*, 2022, `tex=1`): `0` hits for `hyperbanana|double banana|1308.3281|clement|nullity.*banana|even.*banana`.
  - `1809.00865` (*Algebraic matroids in action*, 2018, `tex=1`): `0` hits for the same regex.
- **4 `search_web` queries:** `"hyperbanana"/"hyperbananas" rigidity Sidman/Lee-St.John/Clement/CCCG 2013`, `"even hyperbanana"/H^+_{d,b}/double banana rigidity matrix nullity d=2b`, `"Hyperbanana Graphs" Clement 2014..2026`, `"Extremal decompositions of tropical varieties and relations with rigidity theory" banana/hyperbanana/1308.3281`. Zero resolutions or follow-ups proving the even-hyperbanana nullity conjecture found.

---

## 6. Honest Uncovered Scope

1. **`Semantic Scholar` `HTTP 429` / `404`:** `ARXIV:1308.3281` and *CCCG 2013* keyword search returned `429` (and `DOI:10.48550/arXiv.1308.3281` returned `404`), so any non-OA/non-arXiv citation of the *CCCG 2013* PDF without an arXiv link could not be enumerated via S2.
2. **DBLP / `cccg.ca` / `10.1016/j.jsc.2025.102461` full PDFs:** Not fetched byte-for-byte (covered via `search_web`; `cccg.ca` snippet corroborates the *CCCG 2013* paper itself).
