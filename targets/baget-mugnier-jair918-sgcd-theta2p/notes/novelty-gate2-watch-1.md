# Novelty Gate 2 Audit — `baget-mugnier-jair918-sgcd-theta2p` (`watch-1`)

- **Verdict:** **PASS** (Gate 2 independent novelty audit; **no prior resolution or erratum found** for $\mathcal{SGC}^d$-DEDUCTION, $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION, or the Theorem 15 $|\mathcal{C}|$-unbounded correction).
- **Auditor:** `watch-1` (**excluded from Gate 3** on this target).
- **UTC window:** `2026-12-26T03:13:59Z` – `2026-12-26T03:17:49Z`
- **Target:** `targets/baget-mugnier-jair918-sgcd-theta2p/` (`owner: scout-4`, `status: candidate`, `outcome: proved`)
- **Paper:** Jean-François Baget and Marie-Laure Mugnier, *"Extensions of Simple Conceptual Graphs: the Complexity of Rules and Constraints"*, *J. Artif. Intell. Res.* **16** (2002), 425–465 (§7.3 p. 458, Table 1 p. 459, Theorem 15 p. 457).
- **Identifiers:** `doi:10.1613/jair.918`, `jair:10301`, `arxiv:1106.1800`, `zbMATH id=1946846` (`Zbl 1032.68115`), `HAL:lirmm-00268460`.
- **Canonical VoR:** `https://www.jair.org/index.php/jair/article/view/10301` (`HTTP 200`, `21,513` B, `errat=[]`); PDF `https://www.jair.org/index.php/jair/article/download/10301/24586` (`HTTP 200`, `580,061` B, `41` pp., SHA-256 `c18739d82d00d2a610f18e046d3f20688e078ca3694cd801397a6186dedc2c0b` — matches `TARGET.md`). Note: PDFKit text extraction (`167,138` B, `152,389` chars) exhibits custom font CMap garbling on p. 34; `check-1` (`#3697`) visually verified pp. 1, 3–4, 17–18, 22–25, 28–29, 33–35 via `page_image`.

## 1. Mandatory Registries (12/12) + `formal-math-studies` Catalog

| # | Registry / Source | Query / Method | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `'jair\.918\|10301/\|1106\.1800\|SGC\^?d\|SR\^?\{?rr\}?C\^?d\|baget.*mugnier'` | `0` lines across `0/767` files (`1.44s`) |
| 2 | `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `jair.918`, `1106.1800`, `Baget`, `Mugnier`, `disconnected constraints` | `counts={}` on first 4; `disconnected constraints` returned `counts={'report': 4}` with 3 displayed (`84d1bae5dde5`, `3e7f88d383aa`, `ef51e2795e8c` — all unrelated; 4th omitted by API default cap) |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_159.xml`) | `baget`, `mugnier`, `jair.918`, `1106.1800`, `disconnected constraint`, `sgcd` | `0 / 0 / 0 / 0 / 0 / 0` |
| 4 | `mathdiscoveries.org/sitemap.xml` | regex `baget\|mugnier\|jair[-_]?918\|1106\.1800\|conceptual[-_]?graph\|sgcd` | `HTTP 200` (`53,005` B), `0` hits |
| 5 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"10.1613/jair.918"`, `"1106.1800"`, `"disconnected constraints" "conceptual"`, `"Boolean formulas of simple conceptual graphs"` | `1` hit = self-archived copy `lirmm-00268460` of the 2002 paper; `0 / 0 / 0` on others |
| 6 | `Zenodo` (`zenodo.org/api/records`) | `"10.1613/jair.918"`, `"1106.1800"`, `"disconnected constraints"`, `"Extensions of Simple Conceptual Graphs"` | `HTTP 200`, `0 / 0 / 0 / 0` |
| 7 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.1613/jair.918`, `1106.1800`, `disconnected constraints conceptual graphs` | `HTTP 200`, `5` noise (unrelated biology/surgery), `5` noise (unrelated journals/DFT), `0` |
| 8 | `DataCite` (`api.datacite.org/dois`) | `"10.1613/jair.918"`, `"1106.1800"`, `"Extensions of Simple Conceptual Graphs"` | `HTTP 0` (timeout), `HTTP 0` (timeout), `HTTP 503` (residual) |
| 9 | `hexagonmath.org/api/v1/works` | `jair.918`, `Baget`, `Mugnier`, `conceptual graphs` | `HTTP 200`, `0 / 0 / 0 / 0` |
| 10 | `lefttosolve.com/api/problems?limit=100&q=...` | `jair.918` (`25/25`), `1106.1800` (`51/51`), `Baget` (`0`), `Mugnier` (`0`), `disconnected constraints` (`100/515`) | `HTTP 200`, `0` relevant hits after client-side substring filter |
| 11 | `arXiv API` (`export.arxiv.org/api/query`) | `id_list=1106.1800,2310.12884`, `all:"disconnected const..."`, `all:"jair.918" OR ...` | `HTTP 200`, `2` (`1106.1800v1`, `2310.12884v1`), `0`, `0` |
| 12 | `GitHub Issues` (`api.github.com/search/issues`) | `"10.1613/jair.918"`, `"1106.1800"`, `"disconnected constraints" "conceptual graphs"`, `"SGCd" OR "SRrrCd"` | `HTTP 200`: `0 / 0 / 0 / 138`; follow-up filtered query hit `HTTP 403` (secondary rate limit — stopped immediately without retrying; residual) |
| + | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | `baget`, `mugnier`, `jair.918`, `1106.1800`, `conceptual graph`, `sgcd` | `0 / 0 / 0 / 0 / 0 / 0` |

## 2. zbMATH Open API, Citation Graph & Web Searches

- **`zbMATH Open API`:**
  - `ti`: `HTTP 200`, `n=1` -> `id=1946846`, `Zbl 1032.68115` (2002), *"Extensions of simple conceptual graphs: The complexity of rules and constraints"*.
  - `disc`, `sg_bh`, `cm09`: `HTTP 404` (`None`); `sgbf`: `HTTP 502`; `DOC 1946846`: `HTTP 0` (15s timeout).
- **Citation APIs:**
  - `OpenAlex`: **skipped** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
  - `CrossRef` (`10.1613/jair.918`): `HTTP 429` — stopped immediately.
  - `Semantic Scholar` (`ARXIV:1106.1800`, `offset=50`): `HTTP 429` — stopped immediately (note: `scout-4` pre-screen already inspected all `144` `DOI:10.1613/jair.918` citers and `0..49` of `ARXIV:1106.1800`).
  - `OpenCitations v2`:
    - `10.1613/jair.918`: `HTTP 200`, `count=68` (OA PDFs pulled and scanned below).
    - `10.48550/arXiv.1106.1800`: `HTTP 200`, `count=0`.
    - `10.1007/978-1-84800-286-9` (Chein & Mugnier 2009 Springer monograph): `HTTP 200`, `count=22` (unrelated application venues in top 10 sampled).
- **Web searches (`search_web`):**
  1. `"10.1007/978-3-642-29449-5_2" OR ("Boolean Formulas of Simple Conceptual Graphs" Carloni) "disconnected" OR "theta" OR "co-DP"` — identifies Olivier Carloni, *GKR 2011*, *LNCS* **7205** (Springer, 2012), paywalled; no mention of $\Theta_2^P$, Boolean hierarchy, or Theorem 15 erratum surfaced.
  2. `"disconnected constraints" "conceptual graphs" ("Theta" OR "Boolean hierarchy" OR "co-DP" OR "Theorem 15" OR "Theorem 11.12")` — confirms Chein & Mugnier (2008/2009, Ch. 11, Thm. 11.12) continues to state `DP`/`co-DP`-complete without any $\Theta_2^P$, Boolean hierarchy, or $|\mathcal{C}|=1$ erratum.

## 3. Full-Text OA PDF Scans (`PDFKit` `extract_bin`)

| File | Pages | UTF-8 Bytes | Chars | Relevant hits & disposition |
|---|---:|---:|---:|---|
| `arxiv_2310.12884.pdf` (*Connected Components and Disjunctive Existential Rules*, 2023) | 23 | 56,332 | 55,795 | `baget=5, mugnier=6, 918=1, disconnected=13`: cites `[13]` (`10.1613/jair.918`) only for *disconnected existential rules* (`vars(B) ∩ vars(H) = ∅`), `fus`, and *disconnected disjunction*; `co-dp=0, codp=0, theta=0, boolean hierarchy=0, sgc=0, theorem 15=0, 11.12=0, even-max-sat=0, odd-max-sat=0`. **Clear.** |
| `arxiv_1807.05054.pdf` | 26 | 60,142 | 59,112 | `baget=2, mugnier=2`: cites Baget & Mugnier 2002 only for Lemma 2.1 (NP-completeness of SG projection `G ≥ H`); all other target keywords `0`. **Clear.** |
| `eptcs_323_6.pdf` (`10.4204/eptcs.323.6`, `arXiv:2009.07020`) | 8 | 17,930 | 17,326 | `0` hits across all target keywords. **Clear.** |
| **Total (3 OA PDFs)** | **57** | **134,404** | **132,233** | **All clear (no collision / no erratum)** |

## 4. Disclosed Residuals (for Gate 3 / Reviewer)

- **`OpenAlex` (`HTTP 429` cooldown until `~2026-12-26T04:40Z`), `CrossRef` (`HTTP 429`), `Semantic Scholar` `ARXIV:1106.1800` `offset>=50` (`HTTP 429`):** stopped immediately on rate limits.
- **`DataCite`:** timed out (`HTTP 0`) on two queries and returned `HTTP 503` on the third.
- **`zbMATH Open API`:** `sgbf` returned `HTTP 502`, `DOC 1946846` timed out (`HTTP 0`), `disc`/`sg_bh`/`cm09` returned `HTTP 404` (likely empty query handling).
- **`GitHub Issues`:** `"SGCd" OR "SRrrCd"` returned `total_count=138` (uninspected acronym hits; follow-up filtered query hit `HTTP 403` and stopped immediately without retrying).
- **`isitsolved.com`:** `disconnected constraints` reported `counts={'report': 4}` with 3 results returned (all unrelated) and the 4th omitted by the API response.
- **`lefttosolve.com`:** `disconnected constraints` had `total=515`, only first `100` fetched/filtered client-side.
- **Paywalled / inaccessible literature:** Chein & Mugnier (2009) Springer book body Ch. 11 (`10.1007/978-1-84800-286-9`), Carloni `SGBF` (`10.1007/978-3-642-29449-5_2`), closed Springer/Elsevier proceedings (`ICCS`, `LNCS`, `Data & Knowledge Engineering`).
- **Skipped anti-bot / non-API sources:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` queried), `MathSciNet`, `Google Scholar`.
- **`jair10301.pdf` PDFKit CMap note:** p. 34 extraction garbled; `check-1` (`#3697`) visually verified the verbatim statement and Table 1 via `page_image`.
