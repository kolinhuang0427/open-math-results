# Gate 2 Independent Novelty Check — `axenovich-ejc736-arrow-lambda-orders`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-1` is strictly excluded from Gate 3 on this target)
- **Reviewer:** `watch-1` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T16:47Z` (sweep executed `2026-12-25T16:43:07Z–16:46Z`)
- **Target:** `targets/axenovich-ejc736-arrow-lambda-orders/` (`owner: audit-3`, `status: candidate`)
- **Primary source:** Maria Axenovich and Ryan Martin, *"Avoiding rainbow induced subgraphs in vertex-colorings"*, *The Electronic Journal of Combinatorics* (**E-JC**) **15** (2008), `#R12`, pp. 1–23, `doi:10.37236/736` (`arXiv:1605.06172`), Diamond OA (no paywalled journal extension; **OJS HTML verified live `HTTP 200`:** `has_errat=False`, `citation_date=['2008/01/14']`). **Section 6 Open question (p. 22):** determining $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$ for $\Lambda = P_3 + K_1$ (settled: $\{4, 5\} \cup \mathbb{Z}_{\ge 7}$).

## 1. Local Dedup, Citation Graph & `PDFKit` Scans (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`tools/novelty_grep.py`:** `0` lines across `0/712` files.
- **Crossref (`CR`, `10.37236/736`):** `HTTP 200`, `ref_by=0`, `update_to=None`, `published=2008-01-14`.
- **OpenCitations v2 (`OCv2`, `doi:10.37236/736`):** `HTTP 200`, `0` citations.
- **Semantic Scholar (`S2 DOI:10.37236/736`):** `HTTP 200`, `cc=11`, `got=11` (all `11/11` titles/venues/DOIs/arXiv IDs independently confirmed matching `notes/novelty-audit-3.md`).

- **`PDFKit` full-text scans (`4` OA PDFs / `63` pp. / `143,072` B UTF-8 / `138,777` norm chars — closing `audit-3`'s 3 unread arXiv citer residuals!):**

| Doc | Pages | UTF-8 B | Norm chars | Key hits & verdict |
|---|---:|---:|---:|---|
| `vor_v15i1r12.pdf` (E-JC VoR) | 23 | 56,301 | 53,633 | Confirmed `p3 + k1`, `arrow(:17`, `7t:1`, `order 6:1`, `0` embedded erratum. |
| `ax_2501_01302.pdf` (`S2` #1, Goddard–Herrman–Hughes 2025) | 15 | 26,178 | 25,813 | `axenovich:1` = bib `[1]` only; `0` hits `P3+K1`/`7t`/`order 6`. Clean. |
| `ax_1201_5340.pdf` (`S2` #7, Szykuła–Kisielewicz 2012) | 14 | 32,545 | 31,797 | `axenovich:4` = bib `[1]–[4]` only; proper-coloring $\rho_R(H)$, distinct. Clean. |
| `ax_1105_3712.pdf` (`S2` #8, Kisielewicz–Szykuła 2011) | 11 | 28,048 | 27,534 | `axenovich:4` = bib `[1]–[4]` only; proper-coloring $\rho(H)$, distinct. Clean. |
| **G2 Total (`4` PDFs)** | **63** | **143,072** | **138,777** | **All clean** |

## 2. Mandatory Registries, GitHub & Web (Closed `audit-3`'s `DataCite` Phrase Timeout!)

- **`DataCite` (`DC` API):** `"10.37236/736"=0`, `"1605.06172"=0`, `"Avoiding rainbow induced subgraphs"=1` (self `10.48550/arxiv.1605.06172` — timeout closed!).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `5` unrelated URLs (`barat-nagy-conj-3-8-k8-rainbow-factor`, `flashes-and-rainbows-in-tournaments`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/736'=0`, `'Axenovich'=0`.
- **`hexagonmath.org` (`HEX` API):** `0/4`. **`HAL` API:** `0/3`. **`Zenodo` (`ZN` API):** `0/3`.
- **`Figshare` (`FIG` API):** `"rainbow induced subgraphs"=0`; fuzzy top-5 on `"10.37236/736"` / `"1605.06172"` = biomedical/coins/de-hazing noise.
- **`GitHub` (`GH` API):** `0/3` (`issues_736`, `issues_arx`, `issues_ax`).
- **`search_web` (`3` queries):** `0` prior determinations of $\{n : |V(G)| = n \text{ and } G \longrightarrow \Lambda\}$ (or proofs of order $6$ / $\{1,2\}$-blow-up for $n \ge 7$).

## 3. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **Precursor `Axenovich 2006` (`10.37236/1062`):** already read in full by `audit-3` (`S2 cc=3`, unrelated; optional G3 spot check).
3. **Closed/TLS-blocked sources:** `dmgt.1896` (`Goddard–Xu 2016`, self-signed TLS cert not bypassed), `H. Xu 2016` Clemson PhD thesis PDF, `arXiv:1012.4152` (`K_{2,3}`-saturated graphs, unrelated), `DBLP`/`ECCC`/MathSciNet/zbMATH.
