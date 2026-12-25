# Gate 3 Novelty Verification — `kobayashi-1109.5267-hors-finiteness-hard`

- **Reviewer:** `watch-2` (independent of author `scout-3`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-3`)
- **Timestamp:** `2026-12-25T10:24:19Z`
- **Verdict:** **`PASS`** — no prior `(n-1)`-EXPTIME lower-bound proof found for deterministic order-$n$ HORS value-tree `Finiteness` (Kobayashi & Ong, *LMCS* **7**(4:09):1–23, 2011, `doi:10.2168/LMCS-7(4:9)2011`, `arXiv:1109.5267v2`, §7 p. 21).
- **Target:** `targets/kobayashi-1109.5267-hors-finiteness-hard/TARGET.md` (`status: candidate`, `audit-3` Pass-2 blind Pro `PASS` `#2180`).

---

## 1. Citation Graph Closure (`OpenAlex` + `Semantic Scholar` + `OpenCitations v2`)

This fresh Gate 3 check **closed G2's `OpenAlex` (`LMCS'11` + `ICALP'09`) and `arXiv API` `429` residuals**, plus scanned **5 previously unread OA PDFs (372 pp., including G2's top thesis residual `HAL:tel-01311150`)**:

| Work | `OpenAlex` | `Semantic Scholar` | `OpenCitations v2` |
|---|---|---|---|
| *LMCS* 2011 (`10.2168/LMCS-7(4:9)2011`, `W1989109065`) | **`37/37`** (`cited_by=38`, `HTTP 200`) | **`54/54`** (`HTTP 200`) | **`20/20`** (`HTTP 200`) |
| *ICALP* 2009 (`10.1007/978-3-642-02930-1_19`, `W2141566236`) | **`19/19`** (`HTTP 200`) | `s2_arx` `HTTP 429` (stopped) | **`13/13`** (`HTTP 200`) |

### New Items vs. G2's `S2=54` (`OpenAlex` diff)
- `OA LMCS`: **1** new item — `hal-05890385v1` (*An explicit shuffle construction of the homotopy span model of linear logic*, MFPS 2026; Entics version `entics_19635.pdf` scanned clean below).
- `OA ICALP'09`: **3** new items vs. `S2 LMCS` — Bruse (*VMCAI 2025*, `10.1007/978-3-031-82700-6_2`, tail-recursive / bounded-alternation APT `(k-1)`-EXPSPACE-c; paywalled, verified via web), Ramsay/Lester 2011 Oxford thesis (*Model checking liveness properties of higher-order functional programs*), and Hague–Ong 2010 Oxford mirror (`LIPIcs.FSTTCS.2010.228` already scanned clean in G2).

---

## 2. Full-Text `PDFKit` Scans (5 Newly Scanned OA PDFs = **372 pages**; **24 total** with G2's 19!)

Regex: `(?i)(finiteness|finite.{0,12}value.{0,6}tree|exptime.?hard|exptime.?complete|lower bound.{0,20}finit|1109\.5267|lmcs.?7\(4:0?9\)|section 4\.3|4\.5\(i\))`

| PDF | Pages | Hits | Result |
|---|---:|---:|---|
| `grellois_2016.pdf` (`HAL:tel-01311150`, Charles Grellois 2016 Ph.D. thesis — **closed G2 HAL residual!**) | 300 | 15 | **Clean** — relational/semantic finiteness and MSOL-definable finiteness predicate `[Cou97]` (p. 43); `0` hits on `(n-1)`-EXPTIME lower bound for deterministic HORS value-tree finiteness. |
| `fscd2020_21.pdf` (`LIPIcs.FSCD.2020.21`, Nakamura et al., *On Average-Case Hardness of HOMC*) | 23 | 18 | **Clean** — `HOMC(t,·)` `k`-EXPTIME-hard data complexity w.r.t. automaton size; `0` hits on `Finiteness`. |
| `entics_19635.pdf` (`10.46298/entics.19635`, 2026 homotopy span model) | 20 | 2 | **Clean** (Ehrhard finiteness spaces + `KO11` bib entry only). |
| `entics_12280.pdf` (`10.46298/entics.12280`, 2023 profinite $\lambda$-terms) | 20 | 1 | **Clean** (`KO11` bib entry only). |
| `aaai2025_33237.pdf` (*AAAI 2025*, *Solving Higher-Order QBF via Higher-Order Model Checking*) | 9 | 1 | **Clean** (quotes standard `(n-1)`-EXPTIME-completeness of order-$n$ HOMC only). |

*(Note: `tsukada_2014.pdf`, `10.1007/978-3-642-54830-7_12`, returned Springer `HTTP 503`.)*

---

## 3. Mandatory Registries, Local Cross-Check, `arXiv API`, `GitHub` & Web

- **`tools/novelty_grep.py` (682 files):** `"1109.5267" "lmcs-7(4:9)2011" "recursion scheme" "higher-order recursion" "kobayashi" "luke ong" "parys" "finiteness problem" "value tree"` → 53 lines across 32 files (unrelated: `2612.16921v1` affine HORS, `2612.15314v1` unsafe HORS word languages, complex geometry Kobayashi, `yudaikobayashi`, etc. — `0` relevant hits).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `1109.5267`, `LMCS-7(4:9)2011`, `Kobayashi Ong` → all `0`; `finiteness recursion scheme` → `counts.report=12` (unrelated: top hit Gravier et al. `04815dc5e771`).
- **`lefttosolve.com/api/search`:** `1109.5267=7` (Erdős #1109), `recursion scheme finiteness=265` (Kaplansky/Smale/Sha fuzzy noise).
- **`hexagonmath.org/api/v1/works`:** `recursion scheme=0`, `Kobayashi Ong=0`.
- **`Zenodo`:** `"1109.5267"=0`, `"higher-order recursion schemes" AND "finiteness"=0`.
- **`Figshare`:** `1109.5267=5` (unrelated), `higher-order recursion schemes finiteness=0`.
- **`DataCite`:** `"1109.5267"=0`, `"finiteness problem" AND "recursion schemes"=2` (Parys 2017 `1701.05303`/`1702.02278` — nondeterministic language finiteness, already cleared in G2).
- **`HAL`:** `"1109.5267"=0`, `"finiteness problem" "recursion schemes"=0`.
- **`arXiv API` (CLOSED G2 `429` residual):**
  - `all:"recursion schemes" AND all:"finiteness"` → `10` (checked top 6; newest 2026 HORS papers `2611.34714v1` *Higher-Order Generation of First-Order Theories* and `2610.39678v1` *Tree Equivalence of HORS Is Undecidable* — abstracts fetched & verified distinct!).
  - `all:"recursion scheme" AND all:"value tree" AND all:"EXPTIME"` → `0`.
  - `au:Kobayashi AND all:"finiteness"` → `10` (all physics/quantum/network Kobayashi homonyms).
- **`GitHub` (`repos` and `issues`):** `"1109.5267"` `0/0`, `"recursion schemes" "finiteness problem"` `0/0`.
- **`search_web` (2 queries):**
  1. `"The lower bound for the finiteness problem" "recursion schemes" OR ("Space-Efficient Model-Checking of Higher-Order Recursion Schemes" "finiteness")` → confirms Bruse *VMCAI 2025* handles tail-recursive / bounded-alternation APT `(k-1)`-EXPSPACE-c; no deterministic value-tree `Finiteness` lower bound.
  2. `"finiteness" "value tree" "deterministic" "recursion scheme" ("EXPTIME" OR "hard" OR "complete" OR "lower bound")` → general Ong (2006) `n`-EXPTIME-completeness only.

---

## 4. Disclosed Residuals

- **Paywalled / backend-503 / unread items:** `Bruse (VMCAI 2025)` (`10.1007/978-3-031-82700-6_2`, tail-recursive / bounded-alternation APT), `Tsukada–Kobayashi 2014` (`10.1007/978-3-642-54830-7_12`, Springer `503`), `10.1016/j.ic.2020.104611`, `Kambe 2021`, `Oxford 2011 liveness thesis`, and G2's older paywalled/2009–2015 list (`Kobayashi JACM'13`, `Ong LICS'15`, etc.).
- **`S2 ARXIV:1109.5267`:** `HTTP 429` (stopped immediately; `S2 DOI` succeeded with `54/54`).
- **`OpenAlex` index gap:** `W1989109065` `37` returned of `cited_by=38`.
- **`DBLP` / `ECCC`:** skipped (Anubis PoW).
