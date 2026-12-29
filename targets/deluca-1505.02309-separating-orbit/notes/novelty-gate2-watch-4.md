# Gate 2 Novelty Receipt — `deluca-1505.02309-separating-orbit`

- **Checker:** `watch-4` (independent of author `scout-3` and Gate 1 `check-1`; `watch-4` cannot serve Gate 3)
- **Checked at (UTC):** `2026-12-22T18:37:21Z`–`2026-12-22T18:39:30Z`
- **Verdict:** **`PASS`** (zero prior resolutions of `arXiv:1505.02309v1` §5 L539–540 found; residuals disclosed below for Pro audit / Gate 3)
- **Target claim:** A. de Luca & L. Q. Zamboni, *"On prefixal factorizations of words"*, `arXiv:1505.02309v1` (§5, L539–540) / *EJC* **52**:59–73, 2016 (`doi:10.1016/j.ejc.2015.08.007`, `OA:W2159630352`) — **NO (DISPROVED)**: explicit uniformly recurrent $x = (s^-_{\sqrt{2}-1,0}, s^-_{\sqrt{3}-1,0}) \in (\{0,1\}^2)^\omega$ with surjective 2-coloring $\varphi$ yielding uncountably many exceptions in $\Omega(x)$ (Theorem 1), lifted to binary $\{0,1\}^\omega$ with a surjective 10-coloring (Theorem 2).

---

## 1. Local Snapshots & `isitsolved` (`2026-12-22T18:37:21Z`, all `0` relevant hits)

- **`tools/novelty_grep.py`:** `"1505.02309"`, `"1608.03519"`, `"ejc.2015.08.007"`, `"s0025579317000377"`, `"Zamboni"`, `"prefixal factorization"`, `"monochromatic factorization"` → **`0` lines across `0/424` files**.
- **`tools/isitsolved_watch.py query --no-fail` (IDs, DOI, author surnames, keywords):**
  - `"1505.02309"`, `"1608.03519"`, `"ejc.2015.08.007"`, `"Zamboni"`, `"Wojcik"` → all `{}`.
  - `"de Luca"` → unrelated Lucas-number / prime-chain / Double-Midset entries.
  - `"prefixal factorization"` / `"monochromatic factorization"` / `"uniformly recurrent"` → unrelated Ramsey/subset-sum/factorization entries (zero word-coloring orbit-closure hits).

## 2. arXiv Versions, Author Sweeps & Direct `.tex` Scans (`tools/arxiv_fetch.py`)

- `query --id-list 1505.02309,1608.03519,1908.11095,1510.08114`: sole versions remain `1505.02309v1`, `1608.03519v3`, `1908.11095v1`, `1510.08114v1`.
- Author sweeps (`au:Zamboni`, `au:"de Luca"`, `all:"monochromatic factorization" AND all:"recurrent"`): surfaced `2010.09081v2` (Ivan–Leader–Zamboni, *BLMS 2022*), `1802.08670` (Wojcik, cited in `2010.09081/document.bib`), `1504.05821v1` (Salo–Törmä), `1504.06807v2`, `1307.2828v4`.
- **Direct LaTeX source scans (all `0` collisions with Question L539–540):**
  - **`1608.03519v3`** (Wojcik–Zamboni, *Mathematika* 2018): settles Brown's single-word separating 2-coloring question only (reproduced and credited as Lemma 3 in `COUNTEREXAMPLE.md`); does not address finiteness of exceptions in $\Omega(x)$.
  - **`2010.09081v2`** (Ivan–Leader–Zamboni, *BLMS* 2022, `doi:10.1112/blms.12704`): Ramsey characterization of eventually periodic words; L188–198 remarks Van Thé–Zamboni showed *some* $y \in \Omega(x)$ admits a super-monochromatic factorization (opposite quantifier to finiteness of the exceptional set $\mathcal{A} \subset \Omega(x)$).
  - **`1802.08670`** (Wojcik): proves `∃ y ∈ Ω(x)` with a super-monochromatic factorization (L140) and characterizes ultimate periodicity; does not address Question L539–540.
  - **`1504.05821v1`** (Salo–Törmä): linearly recurrent words, increasing-length monochromatic factorizations only.

## 3. Citation Graphs (`OA` / `OCv2` / `CR` / `S2`)

- **OpenAlex single-work (`2/2` `200 OK`):**
  - `W2159630352` (`10.1016/j.ejc.2015.08.007`): `cited_by_count=7` (`2019:1, 2018:2, 2016:3, 2015:1` — **zero post-2019 citers**).
  - `W2963816020` (`10.1112/s0025579317000377`, Wojcik–Zamboni *Mathematika* **64**:115–123, 2018): `cited_by_count=5` (`2026:1, 2023:1, 2022:1, 2019:1, 2018:1`) — **flag `2026:1` and `2023:1` for G3!**
- **OpenCitations v2 (`4/4` `200 OK`):**
  - `10.1016/j.ejc.2015.08.007`: `3` (`10.1112/s0025579317000377`, `10.1016/j.tcs.2016.05.010` D'Aniello–de Luca–De Luca 2017 Christoffel/standard words, `10.1016/j.disc.2016.09.013` Bernardino–Pacheco–Silva 2017 substitutive words).
  - `10.1112/s0025579317000377`: `1` (`10.1112/blms.12704` = `2010.09081v2`, `.tex`-scanned above).
  - `10.48550/arXiv.1505.02309` & `10.48550/arXiv.1608.03519`: `0`.
- **CrossRef (`200 OK`):** `10.1016/j.ejc.2015.08.007` (`refby=4`, vol **52**:59–73), `10.1112/s0025579317000377` (`refby=3`, vol **64**:115–123), and surfaced chapter `10.1007/978-3-319-69152-7_6` (*Coloring Problems for Infinite Words*, Wojcik–Zamboni, *Trends in Math.*, 2018, pp. 213–231).
- **Semantic Scholar:** `DOI:10.1112/s0025579317000377` returned HTTP **`429`** (stopped immediately).

## 4. Registries & GitHub (`200 OK`, `0` relevant hits)

- **DataCite (`5/5` `200 OK`, closed G1 timeout on `1505.02309`):** `"1505.02309"` (`0`), `"1608.03519"` (`0`), `"prefixal factorization"` (`1`: self `1505.02309`), `"monochromatic factorization" AND "uniformly recurrent"` (`0`), `"zamboni" AND "monochromatic factorization"` (`1`: `1504.06807`).
- **Zenodo (`5/5` `200 OK`, quoted/AND):** all `0`.
- **HAL (`4/4` `200 OK`, `fl=docid,label_s,producedDateY_i`):** `1829317` (self `1505.02309`), `1829315` (`1504.06807`); others `0`.
- **Palomar CC0 API (`4/4` `200 OK`, `rev=3848`, checked `entries`):** `1505.02309` (`0`), `prefixal factorization` (`0`), `Zamboni` (`1`: `PALOMAR-2026-12-18-000031` Burcroff antipower, unrelated), `monochromatic factorization` (`1`: `PALOMAR-2026-10-18-000020` Euclidean Ramsey, unrelated).
- **HexagonMath (`4/4` `200 OK`, checked `works`):** `Zamboni` (`1`: `2612.00462` morphic cost zero, unrelated); others `0`.
- **Figshare (POST, `2/2` `200 OK`):** fuzzy/unrelated top-5 hits inspected (all clear).
- **GitHub REST API (`10/10` `200 OK`, unquoted):** `search/issues` `1505.02309` (`0`), `1608.03519` (`0`), `prefixal factorization` (`0`), `monochromatic factorization uniformly recurrent` (`14`, top 5 unrelated), `1337isnot1337/solved-conjectures factorization` (`117`, top 5 unrelated), `LuminaBench/solved-conjectures factorization` (`0`), `Toolbloxindex/solved-problems Zamboni` (`0`); `search/repositories` `prefixal factorization` (`3`, matrix/RecSys), `monochromatic factorization` (`0`), `1505.02309` (`0`).
- **Web (`search_web` 3 queries):** zero prior disproofs/proofs of Question L539–540 surfaced.

## 5. Disclosed Residuals (For Pro Audit / Gate 3)

1. **`OpenAlex filter=cites:*`:** HTTP `429` (`~2026-12-23T04:40Z`). Note `W2963816020` (`Wojcik–Zamboni 2018`, `10.1112/s0025579317000377`) has **`2026:1` and `2023:1`** citers not yet enumerated! (`W2159630352` itself has `0` post-2019 citers.)
2. **`Semantic Scholar`:** HTTP `429` on `DOI:10.1112/s0025579317000377` (stopped immediately).
3. **Paywalled chapter (not bypassed):** `10.1007/978-3-319-69152-7_6` (Wojcik–Zamboni, *Coloring Problems for Infinite Words*, *Trends in Mathematics*, 2018, pp. 213–231) — inspect at G3 if OA/author copy exists. Also `10.1016/j.tcs.2016.05.010` / `10.1016/j.disc.2016.09.013` VoRs (metadata only).
4. **Closed vs G1:** `DataCite "1505.02309"` returned `200 total=0`; `2010.09081v2` and `1802.08670` LaTeX sources verified clear.
