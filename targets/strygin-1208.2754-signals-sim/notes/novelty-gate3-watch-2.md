# Gate 3 Novelty Verification — `strygin-1208.2754-signals-sim`

- **Reviewer:** `watch-2` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-3`)
- **Timestamp:** `2026-12-25T10:11:42Z`
- **Verdict:** **`PASS`** — no prior disproof, repair, simulation proof, or formalization found for Strygin & Thielecke's *EXPRESS/SOS 2012* / *EPTCS* 89:149–163 conjecture (`doi:10.4204/EPTCS.89.11`, `arXiv:1208.2754v1`, §7 p. 162), which remained open verbatim in Maxim Strygin's 2014 Ph.D. thesis (§4.4, §11.2.2 p. 256).
- **Target:** `targets/strygin-1208.2754-signals-sim/TARGET.md` (`status: candidate`, `audit-3` Pass-2 blind Pro `PASS` `#2133`).

---

## 1. Complete Citation Graph Closure (Hop-1 = 1/1, Hop-2 = 0/0)

This fresh Gate 3 check **closed all G2 rate-limit residuals** (`OpenAlex`, `Semantic Scholar`, `arXiv API`, and `GitHub Search API` — all previously `429`/`403` in G2!):

| Work | `OpenAlex` | `Semantic Scholar` | `OpenCitations v2` | `Crossref` |
|---|---|---|---|---|
| Strygin & Thielecke, *EPTCS* 89.11 (`W1975414984`) | **`1/1`** (`HTTP 200`) | **`1/1`** (`HTTP 200`) | **`0/0`** (`HTTP 200`) | `HTTP 429` (G2: `0`) |
| `arXiv:1208.2754` (`W1975414984`) | **`1/1`** (`HTTP 200`) | **`1/1`** (`HTTP 200`) | **`0/0`** (`HTTP 200`) | — |
| **Hop-2:** Strygin (2014) Ph.D. thesis (`W51140627` / `CorpusId:5513111`) | **`0/0`** (`HTTP 200`) | **`0/0`** (`HTTP 200`) | — | — |

- **Only citing work (1/1):** Maxim Strygin, *Semantics and logics for signals*, Ph.D. thesis, University of Birmingham, Dec. 2014 (`phd/ethos/Strygin14`, UBIRA `eprint/5530`, `Strygin14PhD.pdf`, 283 pp.) — **fully `PDFKit`-scanned in G2**: retains `C1`–`C4` in Ch. 4 Figs. 4.1–4.2, leaves proof for further work in §4.4, and restates the exact `1208.2754` conjecture verbatim as open in §11.2.2 p. 256.
- **OpenAlex keyword search** (`"Operational semantics for signal handling" Strygin`): `HTTP 429` (`Retry-After: 33s`; stopped immediately without retrying).

---

## 2. Mandatory Registries, Local Cross-Check, `arXiv API`, `GitHub` & Web

- **`tools/novelty_grep.py` (677 files):** `"1208.2754" "strygin" "thielecke" "eptcs.89.11" "signals abstract machine" "signal handling" "pop-upd" "pershot"` → **`0` lines across `0/677` files**.
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `1208.2754`, `EPTCS.89.11`, `Strygin`, `Thielecke`, `signals abstract machine` → all `0` (`counts={}`).
- **`lefttosolve.com/api/search`:** `Strygin=0`, `Thielecke=0`, `1208.2754=1` (Erdős #1208), `signal handling abstract machine=160` (fuzzy noise: Shelah/Bigfoot/etc.).
- **`hexagonmath.org/api/v1/works`:** `Strygin=0`, `Thielecke=0`, `1208.2754=0`, `signal handling=0`.
- **`Zenodo`:** `"1208.2754"=0`, `"EPTCS.89.11"=0`, `"Strygin" AND "Thielecke"=0`.
- **`Figshare`:** `1208.2754=5` (unrelated), `Strygin Thielecke=0`, `signals abstract machine Thielecke=0`.
- **`DataCite`:** `"1208.2754"=0`, `"EPTCS.89.11"=0`, `"Strygin" AND "signals"` timed out.
- **`HAL`:** `"1208.2754"=0`, `Strygin Thielecke=0`, `"signals abstract machine"=0`.
- **`arXiv API` (CLOSED G2 `429` residual):**
  - `all:"Strygin" AND all:"Thielecke"` → `1` (`1208.2754v1` self).
  - `all:"signals abstract machine"` → `0`.
  - `au:Thielecke AND all:"signal"` → `2` (`1208.2754v1` self, `2107.14661v1` 5G wireless networks unrelated).
- **`GitHub` (`repos` and `issues`, CLOSED G2 `403` residual):** `"1208.2754"`, `"EPTCS.89.11"`, `Strygin Thielecke` → all **`0` repos, `0` issues**.
- **`search_web` (4 queries):**
  1. `"Operational semantics for signal handling" "Strygin" "Thielecke"` → `1208.2754` only.
  2. `"signals abstract machine" "Thielecke" OR "Strygin" ("simulation" OR "equivalence" OR "proof" OR "Coq" OR "Isabelle" OR "Lean")` → `1208.2754` + `Strygin (2014)` only.
  3. `"Hayo Thielecke" "signal" ("2015" OR ... OR "2026")` → `1208.2754` only.
  4. `"Semantics and logics for signals" "Strygin" -bham -etheses -semanticscholar` → `Strygin (2014)` only; no subsequent resolution.

---

## 3. Disclosed Residuals

- **`Crossref`:** `HTTP 429` (not retried; G2 recorded `cited=0`).
- **`OpenAlex` keyword search:** `HTTP 429` (stopped immediately; direct DOI/arXiv/thesis citation queries all returned `HTTP 200`).
- **`DataCite` `"Strygin" AND "signals"`:** timed out (`"1208.2754"` and `"EPTCS.89.11"` returned `0`).
- **`DBLP` / `ECCC`:** skipped (Anubis PoW).
