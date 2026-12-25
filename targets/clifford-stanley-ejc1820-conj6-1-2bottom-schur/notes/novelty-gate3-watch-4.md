# Gate 3 Novelty Audit — `clifford-stanley-ejc1820-conj6-1-2bottom-schur` (`watch-4`)

- **Verdict:** **`PASS`** (no prior complete proof of Clifford–Stanley 2004 Conjecture 6.1 found; **confirmed partial prior art** — Raju Krishnamoorthy, MIT SPUR 2006, proved **spanning only** and explicitly left **linear independence open**; ready to publish with attribution to Krishnamoorthy 2006 for spanning!)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `scout-2`, `check-1` `#3147`, `watch-3` `#3153`, and `audit-5` `#3310`)
- **Checked UTC:** `2026-12-25T22:51:48Z`–`2026-12-25T22:53:18Z`
- **Target statement:** Peter Clifford and Richard P. Stanley, *"Bottom Schur Functions"*, *Electron. J. Combin.* **11** (2004), `#R67`, 16 pp. (`doi:10.37236/1820`, `arXiv:math/0311382v2`), **Conjecture 6.1** (p. 12): basis $\{\hat{s}^2_\lambda : \lambda \vdash n,\ \ell(\lambda) \le \operatorname{rank}(\lambda) + 1\}$ for the space of $2$-bottom Schur functions.

## 1. Direct Inspection of MIT SPUR 2006 (`Raju Krishnamoorthy`)

- **Index page (`https://math.mit.edu/research/undergraduate/spur/past-projects.html`, `HTTP 200`):** Lists *"Raju Krishnamoorthy — 2-Bottom Schur Functions"* under `2006 Topics` with **no standalone paper PDF linked** (unlike 2012/2021/2024 projects). Four candidate direct filenames (`2006Krishnamoorthy.pdf`, `2006krishnamoorthy.pdf`, `Krishnamoorthy2006.pdf`, `Krishnamoorthy.pdf` under `/documents/spur/`) all returned `HTTP 404`.
- **Official abstracts booklet (`https://math.mit.edu/documents/spur/SPURAbstracts2006.pdf`, `HTTP 200`, `62,705` B, `2` pp., SHA-256 `446e23b9145a13ea0687c5b420a9662f049dfbeda67e9f706d64e2a90e2a5f81`):** Read in full (`page_text`, pp. 1–2). Verbatim abstract (p. 1):
  > **2-Bottom Schur Functions — Raju Krishnamoorthy**
  > Given $\lambda \vdash n$ of rank $k$, define the $j$-bottom Schur function $\hat{s}^j_\lambda$ to be the sum of terms of degree $k, k + 1, \dots, k + j - 1$ in the expansion of $s_\lambda$ in terms of power sum symmetric functions $p_\lambda$ where $\deg(p_\lambda) = \ell(\lambda)$. Stanley and Clifford showed that the set $\{\hat{s}^1_\nu \mid \operatorname{rank}(\nu) = \ell(\nu)\}$ is a basis for the vector space of 1-bottom Schur functions. They conjectured that $\{\hat{s}^2_\nu \mid \operatorname{rank}(\nu) + 1 \ge \ell(\nu)\}$ is a basis for the space of 2-bottom Schur functions. In this paper, we show that this set indeed spans the space of 2-bottom Schur functions. The linear independence of the elements of this set remains open.
- **Note for Gate 5 (`RESULTS.md` / optional `TARGET.md`):** Explicitly credit Raju Krishnamoorthy (MIT SPUR 2006, *"2-Bottom Schur Functions"*) for prior partial progress proving **spanning**, while noting that **linear independence** remained open and that the full basis theorem (including self-contained spanning + linear independence proofs) is resolved here.
- **Other SPUR years (`past-projects.html`):** Checked all listed projects mentioning `bottom`/`Schur`/`Stanley`/`Clifford` (`2012Aggarwal`, `2021Colon`, `2024He_Robitaille_Tan`) — none concern $2$-bottom Schur functions.

## 2. Key Gate 3 Closures (Beyond `watch-3`'s Gate 2)

- **`Zenodo` API (`HTTP 200` — closed `watch-3`'s `403` skip!):** `"10.37236/1820"` (`0`), `"2-bottom Schur"` (`0`), `"bottom Schur"` (`0`), `"Krishnamoorthy" "Schur"` (`3,075` taxonomy/MPC noise).
- **`Crossref` (`HTTP 200`):** `10.37236/1820` (`1`, `update-to=None`); `10.2140/pjm.2010.244.211` (`0`, `update-to=None`).
- **`Semantic Scholar` (`HTTP 200`):**
  - `DOI:10.37236/1820`: `3/3` (`2612.13767`, `0805.2782`/`pjm.2010.244.211`, dup `CorpusId:73627912`).
  - `ARXIV:math/0311382`: `3/3` (same 3 records).
  - `DOI:10.2140/pjm.2010.244.211`: `0/0`.
  - `ARXIV:0805.2782`: `HTTP 429` (stopped `S2` immediately).
- **`OpenCitations v2` (`HTTP 200`):** `10.37236/1820` (`1`), `10.2140/pjm.2010.244.211` (`0`).
- **Preprint/VoR & previously scanned OA PDFs:** `E-JC v11i1r67` `200` (`errat=False`); `arXiv:math/0311382` still **`v2`**. Both third-party `S2` citers (`arXiv:2612.13767`, `13` pp., and `arXiv:0805.2782`, `25` pp.; total `38` pp. / `81,673` B UTF-8 / `76,900` chars) were already full-text scanned clean by `watch-3` in Gate 2.

## 3. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"37236/1820" "v11i1r67" "0311382" "2-bottom" "bottom Schur" "Krishnamoorthy" "0805.2782" "2612.13767" "pjm.2010.244.211"` | `1` unrelated hit (`ECCC TR26-280`, different Krishnamoorthy) across `1/742` files (`0.26s`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `bottom Schur`, `2-bottom`, `Krishnamoorthy`, `0311382`, `37236/1820` | `0` relevant (`fd27a779e9e9` Lascoux-series unrelated) |
| `lefttosolve.com/api/problems` | `0311382`, `2-bottom Schur`, `bottom Schur` | `0`/`3`/`3` (`mo-325899` $\ker(R-D)$ unrelated; `mo-221176`/`mo-279072` unrelated) |
| `hexagonmath.org/api/v1/works` | `"10.37236/1820"`, `"2-bottom Schur"`, `"bottom Schur"` | `0`/`0`/`0` |
| `HAL` | `"10.37236/1820"`, `"2-bottom Schur"`, `"bottom Schur"` | `0`/`0`/`0` |
| `Zenodo` | `"10.37236/1820"`, `"2-bottom Schur"`, `"bottom Schur"`, `"Krishnamoorthy" "Schur"` | `0`/`0`/`0`/`3,075` (noise) |
| `Figshare` | `"10.37236/1820"`, `"2-bottom Schur"`, `"bottom Schur"` | `5` (unrelated medical noise)/`0`/`0` |
| `DataCite` | `"10.37236/1820"`, `"2-bottom Schur"`, `"bottom Schur"` | `0`/`0`/`1` (self `math/0311382`) |
| `GitHub` (issues + repos) | `"10.37236/1820"`, `"2-bottom Schur"`, `"bottom Schur"` | Issues: `0`/`4`/`59` (cleared in G2); Repos: `0`/`0`/`0` |
| `arXiv API` | `au:Krishnamoorthy AND all:Schur`, `all:"2-bottom" AND all:Schur`, `all:"bottom Schur"` | `1` (unrelated power-electronics `2212.05044v1`)/`0`/`1` (self `0311382v2`) |
| `Palomar` (`palomar_155.xml`) | keyword scan | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | keyword scan | `0` hits |

- **Web searches (`4` `search_web` queries):** Checked `math.mit.edu` SPUR 2006 Krishnamoorthy, `"2-Bottom Schur Functions"` PDF/arXiv/thesis/linear independence, 2007–2026 SPUR/REU follow-ups, and `0805.2782`/`pjm.2010.244.211` — `0` prior proofs of linear independence found.

## 4. Disclosed Residuals

- **Krishnamoorthy (2006) standalone MIT SPUR report PDF** is not posted online at `math.mit.edu/documents/spur/` (only `SPURAbstracts2006.pdf` is hosted; abstract explicitly leaves linear independence open).
- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `S2 ARXIV:0805.2782` returned `HTTP 429` (stopped immediately; `DOI:10.2140/pjm.2010.244.211` returned `200`, `0` citers).
- `pjm.2010.244.211` VoR diff vs scanned `arXiv:0805.2782` (`25` pp.).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
