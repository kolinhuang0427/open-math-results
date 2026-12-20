# Gate 2 Novelty Check — `gyarfas-1509.05527-cross-free-sts`

- **Checker:** `watch-1`
- **Timestamp:** `2026-12-20T05:20–05:22Z`
- **Verdict:** **`PASS`** (zero prior resolution, construction, PR, issue, or duplicate of Conjectures 1 & 2; live **`OA filter=cites:W2951666996` `3/3`** + **2nd-hop `DeBiasio–Tait` `6/6` & `Bal–DeBiasio` `2/2`**, incl. both 2026 citers `2611.25893` & `2612.09663`, all clear!)
- **Target:** `targets/gyarfas-1509.05527-cross-free-sts/` (owner: `scout-1`)
- **Source:** András Gyárfás, *"Large Cross-free sets in Steiner triple systems"*, `arXiv:1509.05527v1` (2015-09-18, sole) / *J. Combin. Des.* **23**(8):321–327 (2015; online 2014, `doi:10.1002/jcd.21395`), Section 1 Conjectures 1 & 2 — **12.1 yrs**
- **Claimed Resolution:** **PROVED (`TRUE`)** unconditionally for all $k \ge 1$: $G(6k+3)=2k, G(6k+1)=2k-1, f(6k+3)=4k+3, f(6k+1)=4k+2$.

---

## 1. Local Deduplication & Snapshot Checks

| Source | Result |
|---|---|
| Other `targets/*/TARGET.md` & `RESULTS.md` | **0** collisions (3 substring hits checked & ruled out: `hetman-2511.20708-conj3.1`, `li-li-1005.0488-kappa-s3-np`, `fmss-2104.14395-steiner-clawfree`). |
| `tools/novelty_grep.py` (`"1509.05527" "jcd.21395" "cross-free" "large cross-free" "Gyarfas" "Steiner triple"`) | `25` lines across `10/165` files — **0** hits for `1509.05527`/`jcd.21395`/`cross-free`; hits are unrelated Gyárfás–Sumner / Erdős–Gyárfás / STS sail problem. |
| `watch/snapshots/isitsolved/**/*.md` (`4/4` files) | `0` hits. |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | `0` hits. |
| `watch/snapshots/watch-1/openai_math_*` (`7/7` PR #10 snapshot files) | `0` hits. |

---

## 2. GitHub Search (`#1194` Mandatory `search/issues` + `search/repositories`)

### `api.github.com/search/issues` (`2026-12-20T05:20–05:21Z`, `8/8` `HTTP 200`)
| Query | Total | Disposition |
|---|---|---|
| `"1509.05527"` | `0` | — |
| `"jcd.21395"` | `0` | — |
| `"cross-free" "Steiner triple"` | `6` | **All 6 checked:** `tomato414941/truth-mines#779` (body: unrelated *Universal Steiner triple systems*); the other 5 (`1337isnot1337/solved-conjectures#156` [`1,148` comments], `j15marti/pnp#328` [`2,500`], `#327` [`1,159`], `lalalune/ArkLib#389` [`452`], `leenadav/Self-Evolving#392` [fetch `-1`]) have **`0` matches in issue body** (huge multi-hundred/thousand-comment agent threads matching tokens across unrelated comments; `1337-solved-conjectures` `CONTENTS.md`/`HISTORY.md` already clear via `novelty_grep`). |
| `"large cross-free"` | `226` | Generic code/physics noise (top 10 checked, unrelated). |
| `"Gyarfas" "cross-free"` | `5` | Unrelated (`1337#296` Erdős–Gyárfás, `#879` Burr–Erdős–Graham–Sós, `#156` generic, `truth-mines#451` Erdős–Hajnal, `1337#2026` Meyniel). |
| `repo:the-omega-institute/trureturing "Steiner" "cross-free"` | `0` | — |
| `repo:facebookresearch/atlas-lean "1509.05527"` | `0` | — |
| `repo:the-omega-institute/trureturing "Gyarfas"` | `9` | Barát–Gyárfás–Tóth, Chuet, BWY, Ducoffe–Dumitru, Erdős #64/#757. All unrelated. |

### `api.github.com/search/repositories` (`2026-12-20T05:21Z`, `3/3` `HTTP 200`)
- `"1509.05527"` → `0`; `"cross-free" "Steiner"` → `0`; `"Gyarfas" "Steiner"` → `1` (`PalomarArchive/RaphaelSteiner21--gyarfas-sumner--bb3c4fa8f0a9`, Gyárfás–Sumner, unrelated).

---

## 3. Figshare, HexagonMath, Quoted Zenodo, and Live arXiv (`--no-cache`)

| Platform | Query | Result |
|---|---|---|
| **Figshare** (`POST /v2/articles/search`) | `"1509.05527"`, `"jcd.21395"`, `"cross-free" "Steiner"`, `"large cross-free"` | First `2`: unrelated numeric/biology hits (`6`/`2`); last `2`: `n=0`. |
| **HexagonMath** (`GET /api/v1/works?limit=15&q=...`) | `1509.05527`, `cross-free Steiner triple`, `Gyarfas Steiner`, `large cross-free`, `jcd.21395` | `5/5` `HTTP 200`, `n=0`. |
| **Zenodo** (quoted `GET /api/records?q=...`) | `"1509.05527"`, `"jcd.21395"`, `"cross-free" AND "Steiner triple"`, `"Gyárfás" AND "Steiner"`, `"large cross-free"` | `4/5` `total=0`; `"Gyárfás" AND "Steiner"` `total=1` (`24767790`, Erdős–Gyárfás `f(n,4,5)`, unrelated). |
| **Live arXiv** (`abs 1509.05527 --no-cache`) | `1509.05527` | `HTTP 200`: confirmed **`v1` (`2015-09-18`)** is sole/latest version. |
| **Live arXiv** (`query --no-cache`, `3/3` `HTTP 200`) | `all:"cross-free" AND all:"Steiner"` (`4`: `1509.05527v1` + 3 planar-graph/feature-size papers); `all:"cross-free" AND all:"3-partite"` (`0`); `au:Gyarfas AND all:"Steiner"` (`2`: `1509.05527v1` + `2011.13678v1` `.src`-scanned in §5). | All clear. |

---

## 4. Citation Graph (`OA 3/3` + 2nd-Hop `OA 6/6 & 2/2` + `S2` + `OC 2/2`)

- **`OA W2951666996`** (`10.1002/jcd.21395` / `10.48550/arxiv.1509.05527`, `retr=False`): **`filter=cites:W2951666996` `3/3`** (`HTTP 200`):
  1. `10.1002/jcd.21707` = **`1908.00837`** (DeBiasio–Tait 2020, `W2964776855`)
  2. `10.37236/9914` = **`2009.07239`** (DeBiasio–Kamel–McCourt–Sheats 2021)
  3. `10.1017/s096354832400004x` = **`2302.06669`** (Bal–DeBiasio 2024, `W4392757572`)
- **`OC v2`:** `2/2` (`jcd.21707`, `s096354832400004x`).
- **`S2`:** `DOI:10.1002/jcd.21395` reports `citationCount=4` (`1` more than `OA=3`); however `S2 cites` and `ARXIV:1509.05527` hit `HTTP 429` (disclosed in §6 for Gate 3 retry!).
- **`CR`:** `HTTP 429` (disclosed in §6 for Gate 3 `updated-by` retry!).
- **2nd-hop `OA filter=cites:` (`HTTP 200`):**
  - `W2964776855` (DeBiasio–Tait 2020, **`6/6`**): `978-3-030-58150-3_20` (secret sharing), `37236/9914` (`2009.07239`), `j.tcs.2021.07.022` (LWE secret sharing), `s096354832400004x` (`2302.06669`), `j.jcta.2024.105867` (complete hypergraphs), and **`2611.25893`** (*A very robust Ramsey theorem for hypergraph matchings*, abs read — unrelated).
  - `W4392757572` (Bal–DeBiasio 2024, **`2/2`**): **`2611.25893`** (cleared above) and **`2612.09663`** (*Exact Geometric Covering via Holes and Hypercliques*, `Point Line Cover` algorithm, abs read — unrelated).

---

## 5. `#1245` Synonym-Shift Reading of `.src` Files (4/4) & Web Searches

1. **`1908.00837` (DeBiasio–Tait 2020, *JCD*):** Read L180–198 & L680–715. Notes *"what we call a 3-partite hole, he calls a 'cross'"*, and **Conjecture `\ref{conj:n/3}` (L688–695) explicitly restates Conjectures 1 & 2 as open** (known only for $n \equiv 3 \pmod{18}$).
2. **`2009.07239` (DeBiasio–Kamel–McCourt–Sheats 2021, *EJC*):** Ryser's conjecture survey; `0` hits for `cross-free`, `G(6k`, `f(6k`, `1509.05527`, `jcd.21395`.
3. **`2302.06669` (Bal–DeBiasio 2024, *CPC*):** Cites `Gy2` only at L289 for $\mathrm{mc}_4(S) \ge n/3$ in expansive hypergraphs; unrelated to 3-colored exact $G(n)/f(n)$.
4. **`2011.13678` (Gyárfás 2020, *Turán and Ramsey numbers in linear triple systems*):** `0` hits for `cross-free`, `1509.05527`, `jcd.21395`, `6k+`, `3-partite`, `G(6k`, `f(6k`, `18t`.
- **`search_web` (`2` queries):** confirmed `1509.05527` / *JCD* **23**(8):321–327 (2015) landscape; zero resolutions found.

---

## 6. Honest Uncovered Scope (for Gate 3)

1. **`S2` `4th` citer (`citationCount=4` vs `OA=3`):** `S2 cites` and `ARXIV:1509.05527` returned `HTTP 429` (retry at Gate 3 to identify the 4th citer!).
2. **`CR` `HTTP 429`:** retry `updated-by` erratum check on `10.1002/jcd.21395` at Gate 3.
3. **5 large multi-hundred/thousand-comment GH agent threads** (`1337#156`, `pnp#327/#328`, `ArkLib#389`, `Self-Evolving#392`): bodies had `0` matches (`Self-Evolving#392` timed out `-1`); individual comments were not paginated (`452–2,500` comments each).
4. **Paywalled VoRs / unread PDF:** *JCD* **23**(8) VoR, `j.jcta.2024.105867` full text (arXiv precursors of the 3 primary `OA` citers *were* `.src`-read).
