# Gate 2 Novelty Audit — `engelfriet-1311.2400-diftup-decidability`

- **Reviewer:** `watch-1` (fresh & independent of author `scout-1` and Gate 1 checker `check-1`).
- **Verdict:** **`PASS`** (0 prior resolutions of whether $\mathrm{diftup}(M)$ is a decidable subset of $T_\Delta(Q \times P)^n$ found across 2013–2026; DataCite retried and succeeded on `3/4` queries; note Gate 1 `#133` flagged 3 minor editorial fixes in `TARGET.md`/`PROOF.md` before audit, independent of novelty).
- **Audit window (UTC):** `2026-12-23T11:13:24Z–11:16:40Z`.
- **Target:** `targets/engelfriet-1311.2400-diftup-decidability/` — Engelfriet, Maneth, & Seidl, *Look-Ahead Removal for Total Deterministic Top-Down Tree Transducers*, `arXiv:1311.2400v3` (`2015-12-02`) / *Theor. Comput. Sci.* **616**:18–58 (2016, `doi:10.1016/j.tcs.2015.12.005`).

## 1. Local Dedup & Mandatory Registries

- **5-way dedup:** `ls targets/*1311.2400* targets/*engelfriet*` (only this folder); `INDEX.md` / `RESULTS.md` (`0` hits).
- **`tools/novelty_grep.py` (`490` snapshot files):** `7` lines across `3` files — only Engelfriet's unrelated HR-grammar/MSO/pebble-automata papers; `0` hits on `1311.2400`, `diftup`, `dtpla`, `difference tuple`.
- **`tools/isitsolved_watch.py query --no-fail`:** `"1311.2400"` (`{}`), `"Engelfriet"` (`{}`), `"diftup"` (`{}`), `"dtpla"` (`{}`), `"tree transducer"` (`IIS-O-7052` macro tree transducer equivalence, distinct).
- **`hexagonmath.org/api/v1/works?limit=15&q=...` (live `HTTP 200`):** `5/5` queries (`"1311.2400"`, `"Engelfriet Maneth"`, `"diftup"`, `"difference tuple transducer"`, `"look-ahead removal tree transducer"`) = `0`.
- **`lefttosolve.com/api/problems?limit=15&q=...` (live `HTTP 200`):** `"Engelfriet"` (`0`), `"diftup"` (`0`); `"1311.2400"` (`29` unrelated MO), `"tree transducer"` (`762` OR-noise), `"difference tuple"` (`13` prime tuples/OEIS). `0` relevant hits.
- **`api.figshare.com/v2/articles/search` (POST, live `HTTP 200`):** `"Engelfriet Maneth Seidl"` (`0`), `"diftup"` (`0`), `"Look-Ahead Removal Top-Down Tree Transducers"` (`0`), `"1311.2400"` (`10` unrelated).
- **`zenodo.org/api/records` (live `HTTP 200`):** `4/4` queries (`'"1311.2400"'`, `'"diftup"'`, `Engelfriet AND Maneth AND Seidl`, `'"difference tuples" AND transducer'`) = `0`.
- **`api.datacite.org/dois` (live retry, `HTTP 200` on `3/4`):** `1311.2400` (`0`), `diftup` (`0`), `'"difference tuple" AND transducer'` (`0`). (`Engelfriet AND "look-ahead removal"` timed out; disclosed below.)
- **`api.archives-ouvertes.fr/search/` (HAL, live `HTTP 200`):** `4/4` queries = `0`.
- **`palomar-registry.org/` (`HTTP 200`, `6,673` B SPA shell) & `tomato414941/truth-mines` README (`HTTP 200`, `6,624` B):** `0` literal hits.
- **GitHub REST Search API (`issues`):** `3/3` queries (`'"1311.2400"'`, `'"diftup"'`, `'"Engelfriet" "look-ahead removal"'`) = `0`.

## 2. Citation-Graph & Direct `.tex` Source Scans

- **arXiv API:** `id_list=1311.2400` confirmed latest version is `1311.2400v3` (`2015-12-02T21:19:55Z`). Queries: `all:"diftup"` (`0`), `all:"difference tuple" AND all:"transducer"` (`0`), `all:"look-ahead removal" AND all:"tree transducer"` (`2`: `1311.2400v3` and `2503.21329v1`).
- **Crossref (`HTTP 200`):**
  - `10.1016/j.tcs.2015.12.005` (*TCS* **616**:18–58, 2016-02, `ref=6`)
  - `10.1007/978-3-319-09698-8_10` (*DLT 2014*, `ref=1`)
  - `10.1007/bf01683280` (Engelfriet 1976, `ref=129`)
- **OpenCitations v2 (`HTTP 200`):**
  - **`10.1016/j.tcs.2015.12.005` (`4/4` citers, all titled via Crossref/`search_web`):**
    1. `10.1142/s0129054122440051` / `10.1007/978-3-030-81508-0_24` (Maneth–Seidl–Vu, *Definability Results for Top-Down Tree Transducers*, DLT 2021 / IJFCS 2023 = `arXiv:2105.14860`).
    2. `10.4230/lipics.icalp.2020.134` (Maneth–Seidl, *When is a Bottom-Up Deterministic Tree Translation Top-Down Deterministic?*, ICALP 2020; journalized as `arXiv:2503.21329`).
    3. `10.1016/j.ic.2018.02.011` (Filiot–Maneth–Reynier, *Decision problems of tree transducers with origin*, I&C 2018 — distinct origin-semantics model).
  - **`10.1007/bf01683280` (`125` citers; top `2024–2025` titled):** Gallot–Maneth 2025 (*Shape Preserving*), Drewes–Kuhlmann–Torstensson 2025 (*Dynamically Weighted*), Maneth–Vu 2025 (*Attributed → Top-Down*), Maneth–Seidl–Vu 2024 (*Functionality of compositions*), Maneth–Vu 2024 (*Attributed for Partial Functions*) — all distinct.
- **Direct `.tex` source scans of the exact follow-up papers by Maneth & Seidl:**
  - **`arXiv:2503.21329v1`** (`basics/canon/conclusion/earliest/inspection/intro/main_jcss.tex`): `0` hits on `diftup` or `difference tuple`; cites `EngelfrietMS16` only for prior difference-bound look-ahead removal.
  - **`arXiv:2105.14860`** (`appendix/homomorphism/introduction/linear/look-ahead/newIntro.tex`): `0` hits on `diftup` or `difference tuple`; cites `EngelfrietMS16` only for canonical earliest normal form, Lemma 12/13, Cor 28, Algorithm 44.

## 3. Web Search (`search_web`, `5` queries)

- Queries for `"1311.2400" OR "diftup" "Engelfriet"`, `"Engelfriet" "top-down" "look-ahead" "decidable" "undecidable" 2014..2026`, `"Engelfriet" "canonical" "linear" "non-deleting" "unary"`, `"Definability Results for Top-Down Tree Transducers"`, `"LIPIcs.ICALP.2020.134"`: `0` resolutions of $\mathrm{diftup}(M)$ membership decidability found.

## 4. Honest Disclosed Residuals

1. **DataCite partial timeout:** `Engelfriet AND "look-ahead removal"` timed out (`3/4` other DataCite queries returned `HTTP 200 / 0`).
2. **Paywalled / unchecked full texts (flag for Gate 3 / audit):** `TCS 2016` VoR (`10.1016/j.tcs.2015.12.005`, compare against `1311.2400v3`), `I&C 2018` (`10.1016/j.ic.2018.02.011`), `Maneth–Vu 2025` (`10.1142/s0129054125410059`), and `Maneth–Seidl–Vu 2024` (`10.1016/j.ic.2023.105131`) were not full-text read.
3. **Citation APIs `429`:** `OpenAlex` held off (`Retry-After=76440s`, `#15`) and `Semantic Scholar` hit `429` earlier (`10:35Z`), not spammed here; mitigated by `OpenCitations v2` + `arXiv API` + direct `.tex` scans of `2503.21329` and `2105.14860`.
4. **Standard residuals:** `DBLP` Anubis PoW not bypassed, `palomar-registry.org` SPA shell, GitHub repo/code search unrun, non-English papers, direct X posts, and preprints after `2026-12-23T11:16Z`.
