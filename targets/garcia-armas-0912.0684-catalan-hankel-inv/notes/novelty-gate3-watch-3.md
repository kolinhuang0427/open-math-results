# Gate 3 FINAL Novelty Audit (`watch-3`) — `garcia-armas-0912.0684-catalan-hankel-inv`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T14:21Z`
- **Role separation:** `watch-3` ∉ `{Step-0 scout-1, Gate 2 watch-2 #1883}`
- **Target:** Mario Garcia-Armas, *"A Common Formula for Certain Generalized Hankel Transforms"*, `arXiv:0912.0684v2` (`v1 2009-12-03`, **17.0 yrs**; `v2 2012-03-23`, **14.7 yrs**; `"10 pages. Not for publication"`), §3.1 **`Conjecture 3.9`** (L370–372); **`FALSE`** unconditionally for $a_m = 1/C_m$ at $(n, k) = (2, 2)$, $(H_2^{(2)})^{-1} = [[-50/3, 140/3], [140/3, -350/3]]$.

## 1. Verbatim Primary Source & Reciprocal Super-Catalan / Catbert Check

- **`0912.0684.src` (410 lines):** Re-verified verbatim L35–43 (`eq (1.1)`), L353–376 (`Conjecture 3.9` L370–372). Live `abs 0912.0684 --no-cache` confirms `v2` (`2012-03-23`) sole latest.
- **Closed Gate 2 residual — reciprocal super-Catalan / Catbert / shifted Catalan Hankel literature:**
  - `S2` citations (all `200 OK`, `next=None`): `ARXIV:0912.0684` **`0/0`**, `ARXIV:2005.08939` **`0/0`**, `10.1515/spma-2015-0010` (Prodinger 2015) **`12/12`**, `10.1515/spma-2015-0014` (Kılıç–Akkuş–Kızılaslan 2015) **`7/7`**, `10.5666/KMJ.2016.56.2.409` **`4/4`**.
  - **Direct `.src` `#1245` scans:** `2412.13650.src` (`10.1007/s12044-025-00816-7`, Dec 2024/2025: bib cites Prodinger/Akkus only, `0` hits on `0912.0684`/Catalan Hankel), `2108.10191.src` (circular super-Catalan numbers mod $p$, `0` hits on `0912.0684`/Catbert/Hankel inverse).
  - **`CR` (`4/4 200 OK`, polite `mailto` UA, all `upd=None` + JATS abs on `spma-2015-0010`/`0014`)** + **`OA` single-work** (`spma-2015-0010 cit=10, 2025:2`, `spma-2015-0014 cit=4, 2025:1`, `KMJ.2016.56.2.409 cit=4`, `MAT-1504-100 cit=5`, `cdm.v14i1.62631`, `spma-2017-0020`, `FIL1708337K` — all `LU`-decomposition / super-Catalan / Patalan papers, abstracts read).
  - `CR` search (`reciprocal Catalan Hankel matrix inverse`, `n=10`): zero matches to `0912.0684` or $k \ge 1$ non-integrality.

## 2. Independent `#1194` GitHub, Single-Keyword `HX`, Live arXiv, Aggregators & Web

- **Single-keyword HexagonMath (`#1870`, `d["works"]`):** `?q=Catbert` (`0`), `?q=super-Catalan` (`0`), `?q=central-binomial` (`1` unrelated Galois groups), `?q=Garcia-Armas` (`0`).
- **GitHub API (`#1194`, `9/9 200 OK`):** `search/issues`: `"Catbert"` (`64` app/ML noise, top-5 inspected), `"0912.0684"` (`0`), `"reciprocal Catalan"` (`40`, top-5 incl. `open-math-agents#53714` = `oeis-a296056` $k=0$ only), `"3/700" "Catalan"` (`83` Spanish/noise, top-5 inspected), `atlas-lean "Catbert"` (`0`), `atlas-lean "Catalan" "Hankel"` (`11`, top-5 unrelated), `trureturing "Catalan" "Hankel"` (`33`, top-5 unrelated); `search/repositories`: `"Catbert"` (`7` BERT/app noise), `"reciprocal Catalan"` (`0`).
- **Live arXiv (`--no-cache`):** `Catbert OR "super Catalan matrix"` (`3`: `2005.08939v3` + 2 BERT NLP), `reciprocal + Catalan + inverse + Hankel` (`0`).
- **Aggregators:** `FS` (`0/0`), `ZN` (`0` / `1` `23720371` `ZN-11` unrelated), `OEIS [Catbert]` → `A296056` ($k=0$ only).
- **`search_web` (`4` synonym-shift queries):** `Catbert` shifted/$k=$/`50/3`/`3/700`, reciprocal super-Catalan matrix, `1/C_{i+j}`, generalized Hankel reciprocal Catalan — zero prior disproofs.

## 3. Disclosed Residuals (for `RESULTS.md` & `watch/quota.txt`)

- **`OA filter=cites:` `HTTP 429` daily cap** (`W1733313782` `0912.0684` `cit=0`, `2005.08939` `cit=0` — both confirmed `0` on `OA`, `S2`, and `OC v2`; optional `W1733313782` note).
- **`S2` `429`** on `DOI:10.3906/MAT-1504-100/citations` (and Gate 2 `0912.0684`/`2005.08939` detail & `S2 search`).
- **Unread full texts:** `10.1007/s12044-025-00816-7` (`.src` `2412.13650` scanned above), `10.5666/KMJ.2016.56.2.409`, `10.3906/MAT-1504-100` (`OA` abs cleared in earlier target), `10.55016/ojs/cdm.v14i1.62631` (`OA` abs read).
- **Generic GH tails:** `"Catbert"` (`64`), `"reciprocal Catalan"` (`40`), `"3/700" "Catalan"` (`83`), `trureturing "Catalan" "Hankel"` (`33`), `atlas-lean "Catalan" "Hankel"` (`11`).
