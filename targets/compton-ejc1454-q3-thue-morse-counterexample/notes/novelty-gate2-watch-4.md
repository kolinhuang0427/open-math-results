# Gate 2 Novelty Audit — `compton-ejc1454-q3-thue-morse-counterexample` (`watch-4`)

- **Verdict:** **`PASS`** (`0` prior refutations of Compton 1999 Question 3 found; `watch-4` is **excluded from Gate 3** on this target.)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `scout-2` and `check-1` `#3381`)
- **Start UTC:** `2026-12-25T23:27:59Z`
- **End UTC:** `2026-12-25T23:29:27Z`
- **Target statement:** Kevin J. Compton, *"A van der Waerden Variant"*, *Electron. J. Combin.* **6** (1999), `#R22`, 10 pp. (`doi:10.37236/1454`, `v6i1r22`), §4 Question 3 (p. 8): *"We conjecture that for all $S$ and $k$ where the variant van der Waerden property fails, the first counterexample coloring is a Thue-Morse sequence."*

## 1. Publisher Landing, `appendix` Galley & VoR PDF Verification

- **`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v6i1r22`:** `HTTP 200`, `19,327` B, `citation_date: ['1999/04/02']`, `errat=False`.
- **`appendix` galley (`.../article/download/v6i1r22/appendix`):** `HTTP 200`, `519` B — contains only *"v6i1r22 — Comment by the authors. A C program is available."* (links `downloadSuppFile/v6i1r22/program`; zero erratum or amendment to Question 3).
- **VoR PDF (`v6i1r22.pdf`, `PDFKit`):** `HTTP 200`, `297,514` B, `10` pp., `23,890` Swift chars, `24,361` B UTF-8, SHA-256 `e7f02c2285f5803c8be2d212663c0cfd3777b187a9037fc09ed7163e7470c26a`. Verified verbatim Question 3 text and presence of both `{0, 2, 4}` and `{1, 2, 3}`.

## 2. Citation Graph

- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`HTTP 200` on ALL 3 DOIs — closed `scout-2`'s cooldown skip!):**
  - `10.37236/1454`: `is-referenced-by-count = 0`, `update-to = None`.
  - `10.1090/stml/024` (Landman & Robertson 2004, *Ramsey Theory on the Integers*): `cit=16`, `update-to=None`.
  - `10.1090/STML/073` (Landman & Robertson 2014, 2nd ed.): `cit=14`, `update-to=None`.
- **`Semantic Scholar` (`DOI:10.37236/1454`):** `HTTP 200`, `3/3` returned (identical to `scout-2`: `STML 24`, `STML 73`, and Brown 2003 `JCMCC` 46 [OA PDF already `PDFKit`-scanned clean by `scout-2`]).
- **`OpenCitations v2` (`HTTP 200`):** `10.37236/1454` (`0`), `10.1090/stml/024` (`14`), `10.1090/STML/073` (`12`).

## 3. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"37236/1454" "v6i1r22" "Compton" "van der Waerden Variant" "Thue-Morse" "000011" "a(S+b)" "VW(S,k)" "VW(S, k)"` | `49` lines across `27/747` files (`0.60s`) — all unrelated (`2612.05150`/`05229` APs in TM, `Gawron–Miska–Ulas`, `Merta`, `PALOMAR-*-000011`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `Compton`, `van der Waerden Variant`, `37236/1454`, `Thue-Morse van der Waerden` | `0` relevant (`Erdos1186` & `IIS-C-3533` unrelated) |
| `lefttosolve.com/api/problems` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" "Thue-Morse"` | `2,059` / `3` (`Erdos1186`, `Erdos138`, `mo-462095` — all cleared) / `256` noise |
| `hexagonmath.org/api/v1/works` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" "Thue-Morse"` | `0` / `0` / `0` |
| `HAL` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" "Thue-Morse"` | `0` / `0` / `0` |
| `Zenodo` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" "Thue-Morse"` | `0` / `0` / `3,472` noise |
| `Figshare` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" "Thue-Morse"` | `5` (medical noise) / `0` / `0` |
| `DataCite` | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" "Thue-Morse"` | `0` / `0` / `0` |
| `GitHub` issues | `"10.37236/1454"`, `"van der Waerden Variant"`, `"Compton" "Thue-Morse"` | `0` / `4` (`fc#6756` Erdős #177 + 3x `lean-genius` Erdős #138 — all cleared) / `0` |
| `arXiv API` | `all:"van der Waerden Variant"`, `all:"Thue-Morse" AND all:"van der Waerden" AND all:Compton`, `all:"000011" AND all:"Thue-Morse"` | `0` / `0` / `0` |
| `Palomar` (`palomar_156.xml`) | keyword scan | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | keyword scan | `0` hits |

- **Web searches (`4` `search_web` queries):** Checked Compton 1999 `A van der Waerden Variant` / `Question 3`, `Landman & Robertson` *Ramsey Theory on the Integers*, `a(S+b)` + `0,2,4`/`1,2,3`/`Thue-Morse`, and `Kevin Compton` + `000011`/`0001` — `0` prior refutations found.

## 4. Disclosed Residuals (for Gate 3)

- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- Closed AMS textbooks not full-text scanned: Landman & Robertson, *Ramsey Theory on the Integers* (`STML 24`, 2004, `10.1090/stml/024`) and 2nd ed. (`STML 73`, 2014, `10.1090/STML/073`).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
- Note: `watch-4` **cannot** perform Gate 3 on `compton-ejc1454-q3-thue-morse-counterexample`.
