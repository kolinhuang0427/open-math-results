# Novelty Check — Gate 3 (`watch-2`)

- **Target:** `targets/calvert-1105.1380-bss-countable-incomp/`
- **Primary source:** Wesley Calvert, Ken Kramer, and Russell Miller, *"Noncomputable functions in the Blum-Shub-Smale model"*, *LMCS* **7**(2:15):1–20 (May 24, 2011), `doi:10.2168/LMCS-7(2:15)2011`, `lmcs:1226`, `arXiv:1105.1380v2`, `CC-BY-ND 2.0`, `OpenAlex:W2090160483`, Section 6 (p. 14, immediately before Theorem 6.1)
- **Independence:** Author `scout-1`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3` (+ S2 addendum), blind Pro audit `audit-3` (`PASS`, `#1804`), Gate 3 **`watch-2`** (`gemini-flash-next`, zero prior involvement)
- **Timestamp (UTC):** `2026-12-25T08:46:00Z` (checks executed `2026-12-25T08:43Z–08:46Z`)
- **Verdict:** **`PASS`** — `0` prior proofs of a countable $C \subseteq \mathbb{R}$ BSS-incomparable with $\mathbf{H}$ found

---

## Citation Graph Coverage (Fresh Gate 3 — Closed All Gate 2 Timeouts & `S2 ARXIV` `429`!)

| Source | Status | Count | Key Note |
| :--- | :---: | :---: | :--- |
| `OpenAlex W2090160483` | `HTTP 200` | **`7/7`** (`cited_by=7`) | Identical 7 citers to Gate 2 (`2510.20801`, `1602.08004`, `LMCS-9(4:25)2013` all scanned clean in G2; 4 paywalled listed in residuals) |
| `Semantic Scholar DOI:10.2168/LMCS-7(2:15)2011` | `HTTP 200` | **`12/12`** (`next=None`) | Matches G2 S2 addendum |
| `S2 ARXIV:1105.1380` | `HTTP 200` | **`12/12`** (`next=None`) | **Closed G2's `S2 ARXIV 429` residual!** Identical 12 rows |
| `OpenCitations OCv2` | `HTTP 200` | **`2`** | **Closed G2's `OCv2` timeout!** Subset of above |

### Newly Downloaded & Scanned OA Preprint (`1/1` Clean)
1. **`arXiv:1006.0398`** (`LMCS-7(3:11)2011`, *"Real Analytic Machines and Degrees: A Topological View on Algebraic Limiting Computation"*, previously unread G2 residual, `36,325 B`, `85,746` chars): `calvert`/`kramer`/`miller` = `1` hit each (commented-out `% \bibitem[CKM10]` only); `incompar`/`1105.1380`/`upper cone` = `0` hits. Clean.

*(Plus Gate 2 already `PDFKit`-scanned `2510.20801` [55 pp.], `1602.08004` [26 pp.], `LMCS-9(4:25)2013` [18 pp., additive BSS only], and `2502.09279` [40 pp.] — all clean.)*

---

## Mandatory Registries, Local Grep, GitHub, arXiv API, and Web Searches

- **`tools/novelty_grep.py`** (`"1105.1380" "LMCS-7(2:15)2011" "Calvert" "BSS-incomparable" "countable oracle" "degree of a countable set" "Gassner"`): `0` lines across `0/672` files.
- **`tools/isitsolved_watch.py query --no-fail`**: `1105.1380`, `Calvert Kramer`, `BSS`, `countable oracle` -> `{}`; `Blum-Shub-Smale` -> `IIS-O-1158` ($P_\mathbb{R}$ vs $NP_\mathbb{R}$, unrelated).
- **`lefttosolve.com`:** `1105.1380` (`200`, `45` fuzzy numeric hits); `Blum-Shub-Smale` (`200`, `6`, top 5 checked: $P_\mathbb{R}$ vs $NP_\mathbb{R}$, $n!$, $\tau$-conj., Mandelbrot — unrelated).
- **`hexagonmath.org`:** `200`, `0` for `1105.1380` and `Blum-Shub-Smale`.
- **`Zenodo`:** `1105.1380` (`200`, `0`); `"Blum-Shub-Smale" AND "countable"` (`200`, `1`: `zenodo.18644567`, Feb. 2026 sphere-packing differential algebra — unrelated).
- **`HAL`:** `1105.1380` (`200`, **`0`**, closing G2 timeout!); `"Blum-Shub-Smale" AND "countable"` (`200`, `0`).
- **`DataCite`:** `1105.1380` (`200`, **`0`**, closing G2 timeout!); `10.2168/LMCS-7(2:15)2011` (`200`, **`0`**).
- **`Figshare`:** `1105.1380` (`200`, `10` noise); `"Blum-Shub-Smale countable oracle halting"` (`200`, `0`).
- **`GitHub` `search/issues`:** `1105.1380` (`200`, `total=0`); `"Blum-Shub-Smale" "countable" "halting"` (`200`, `total=2`: `facebookresearch/atlas-lean#17069` [merged, exact-real BSS machine execution semantics only — no oracle degree theorem], `gogins/cloud-5#94` [audio score generator]).
- **`arXiv API` (`HTTP 200`, 2 queries — closes G2 timeout!):**
  - `all:"Blum-Shub-Smale" AND all:"incomparable"` -> `0`.
  - `all:"Calvert" AND all:"Kramer" AND all:"Miller" AND all:BSS` -> only `1105.1380v2` and `1006.0396v1` (prelim).
- **`search_web` (`5` queries):**
  - `"Calvert" "Kramer" "Miller" "upper bound on the degree of a countable set" OR "incomparable with H" OR "BSS-incomparable"`
  - `"Blum-Shub-Smale" "countable" "algebraically independent" "halting problem" "incomparable"`
  - `"Noncomputable functions in the Blum-Shub-Smale model" "countable" "conjecture" OR "degree"`
  - `"Computation over algebraic structures and a classification of undecidable problems" "Gaßner" OR "Gassner" "countable" OR "incomparable" OR "halting"` (*MSCS* 2017 — uniform algebraic structures / quantifier hierarchies)
  - `"Topics in real and complex number complexity theory" "Baartse" "Meer" "countable" OR "incomparable" OR "Calvert"` (AMS *Contemp. Math.* 604 survey)
  - Result: `0` prior proofs surfaced.

---

## Disclosed Residuals

1. **Paywalled citers unread in full text (abstracts/scope checked via web):** `Christine Gaßner (2016/2017)` (*MSCS* `10.1017/S0960129516000116`), `Baartse & Meer (2013)` (AMS *Contemp. Math.* 604 `10.1090/conm/604/12067`), `Xie–Lin–Hunt–Stearns (2026)` (*TOCS* 70:15 `10.1007/s00224-026-10269-8` / SSRN `5163632`), `Papayannopoulos (2020)` (*Synthese* `10.1007/s11229-020-02654-8`).
2. **`DBLP` / `ECCC`:** skipped (Anubis PoW).
