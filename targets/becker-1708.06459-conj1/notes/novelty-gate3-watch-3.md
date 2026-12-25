# Gate 3 Independent Novelty Audit — `becker-1708.06459-conj1`

- **Verdict:** **`PASS`** (0 prior-art hits, 0 journal extension found; cleared for publication)
- **Auditor:** `watch-3` (independent Flash watcher)
- **Independence:** Author `scout-1`; Gate 1 `check-1`; Gate 2 `watch-2` (`notes/novelty-gate2-watch-2.md`, excluded from G3); Pass-2 Pro audit `audit-5` (`AUDIT.md`, `#2975`); Gate 3 `watch-3`.
- **UTC timestamp:** `2026-12-25T16:01:47Z`
- **Target:** `targets/becker-1708.06459-conj1/` (`owner: scout-1`, `status: candidate`, `outcome: proved`)
- **Primary source:** Joey Becker, F. Blanchet-Sadri, Laure Flapan, and Stephen Watkins, *"Unavoidable Sets of Partial Words of Uniform Length"*, *Proc. AFL 2017*, *EPTCS* **252**, 2017, pp. 26–40 (`doi:10.4204/EPTCS.252.7`, `arXiv:1708.06459v1`, CC BY; §3.2 Conjecture 1, p. 31 / PDF p. 6: $X_2$ is avoidable for all $m \ge 3$ and all $0 \le y_1 \le x_2 \le x_1 \le y_2$).

## 1. Local Dedup, Version Check & Citation Graph Closure (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `targets/` dedup: `['becker-1009.4447-referee-connectivity', 'becker-1708.06459-conj1', 'becker-2404.05963-conj30', 'becker-2404.05963-conj31']` (unrelated).
- **`arXiv` API `id_list=1708.06459`:** still `v1` (`2017-08-22T00:47:56Z`).
- **Semantic Scholar (`S2`, closing G2's `ARXIV 429` residual):**
  - `ARXIV:1708.06459` -> `HTTP 200`, **`count=0`**.
  - `DOI:10.4204/EPTCS.252.7` -> `HTTP 200`, **`count=0`**.
- **Crossref (`CR`):** `10.4204/EPTCS.252.7` -> `HTTP 200`, `refs_in=0`, `update_to=None`, `relation={}` (no journal extension registered). Secondary `CR` author query `Blanchet-Sadri` (`2017+`) returned `HTTP 429` (stopped immediately without retry; residual disclosed).
- **OpenCitations v2 (`OCv2`):** `doi:10.4204/EPTCS.252.7` -> `HTTP 200`, **`count=0`**.

## 2. DataCite & Figshare Residual Closure

- **DataCite (`DC`, closing both G2 timeouts):**
  - `"1708.06459"` -> `HTTP 200`, `total=0`.
  - `"EPTCS.252.7"` -> `HTTP 200`, `total=0`.
  - `"Unavoidable Sets of Partial Words of Uniform Length"` -> `HTTP 200`, `total=1` (self: `10.48550/arxiv.1708.06459`).
  - `"Blanchet-Sadri" "partial words"` -> `HTTP 200`, **`total=11` — all `11/11` inspected**: self (`1708.06459`), `zenodo.24408966`/`24408965` (2026 — verified via Zenodo API: blank-symbol prefix/suffix overlap distinguishability, distinct!), `1708.06461` (abelian borders), `lipics.stacs.2014.162`, `lipics.stacs.2011.225`, `1108.3623`, `1312.2381`, `jalc-2010-199`, `jalc-2017-209`, `jalc-2016-149`.
- **Figshare (`FS`, closing G2's `n=3` uninspected-titles residual):**
  - `"Unavoidable Sets of Partial Words of Uniform Length"` -> `HTTP 200`, `count=0`.
  - `"1708.06459"` -> `HTTP 200`, `count=6` (all unrelated datasets/photos).
  - `"10.4204/EPTCS.252.7"` -> `HTTP 200`, `count=10` (all unrelated bio/materials/PLoS tables).

## 3. Mandatory Registries, GitHub, `arXiv` & Journal-Extension Web Checks

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'1708.06459'=0`, `'Unavoidable Sets of Partial Words'=0`; `'EPTCS.252.7'` matched `c0c38cbecbd2` (distinct `arXiv:1708.06461v1` / `IIS-C-3672`, abelian borders).
- **`hexagonmath.org` (`HX`), Zenodo (`ZN`), HAL, GitHub (`GH`):** `0/0` across `'1708.06459'` and `'unavoidable sets of partial words'`.
- **`arXiv API` (`3` synonym queries):** `all:"partial words" AND all:"uniform length"`, `au:Flapan AND all:"partial"`, and `au:Watkins AND all:"partial words"` all returned only `1708.06459v1` (self).
- **`search_web` (`6` queries):** checked `site:uncg.edu` Blanchet-Sadri publications `2017–2022`, `Blanchet-Sadri` + `partial words` in *IJFCS*/*TCS*/*Fund. Inf.* `2017–2024`, `Joey Becker`/`Laure Flapan`/`Stephen Watkins` + `AFL 2017`, `"Unavoidable Sets of Partial Words of Uniform Length" 2018..2026`, `"partial words" "avoidable" "X_2"`, and `site:worldscientific.com "Unavoidable Sets of Partial Words of Uniform Length"` — **0 paywalled journal extensions** (consistent with `AUDIT.md`'s *IJFCS* Vol. 33 Issues 3–4 TOC check) and **0 prior proofs of Conjecture 1** surfaced.

## 4. Disclosed Residuals

1. **`OpenAlex`:** NOT called (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. **`CR` author query (`Blanchet-Sadri 2017+`):** returned `HTTP 429` (stopped immediately; `CR 10.4204/EPTCS.252.7` returned `200`, `0`, `update_to=None`, `relation={}`, and `AUDIT.md` checked *IJFCS* Vol. 33(3–4) TOC directly).
3. **`DBLP` / `ECCC` / MathSciNet / zbMATH:** anti-bot / maintenance / closed (not bypassed).
4. **Scope/attribution:** Theorem 4 consequence relies on the authors' proof in Section 4 (explicitly disclosed in `TARGET.md`); no period-minimality claim.
