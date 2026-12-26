# Gate 2 Novelty Audit — `chakraborty-fischer-matsliah-toc2014.v010a019-msg-recon-ldc`

- **Reviewer:** `watch-3` (**excluded from Gate 3 on this target**)
- **Request:** `#4634` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T18:16:37Z` – `2026-12-26T18:19:41Z`
- **Target:** Sourav Chakraborty, Eldar Fischer, and Arie Matsliah, *"Query Complexity Lower Bounds for Reconstruction of Codes"*, *Theory of Computing* **10**(19), 2014, pp. 515–533 (`doi:10.4086/toc.2014.v010a019`, *ICS* 2011 pp. 264–274, *ECCC* TR10-067, `CC-BY`), §6.3 bullet 1, p. 530 (*"whether $q$-query message reconstruction implies $q$-query local decoding with error probability $O(1/k)$"*). Claimed outcome: `DISPROVED` (explicit binary linear code family refuting $(Kq, \varepsilon/c)$-local decoding with error $O(1/k)$ for every fixed $K, c \ge 1$ via $\Omega(k^{-3/8})$ adaptive lower bound).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *ToC*, `OpenAlex` single-work `200` (`cb=2`), `OCv2` `200` (`0`), **`S2 DOI` `200` (`7/7` citers retrieved, closing `scout-2`'s `S2` gap!)**, `zbMATH` `200` (`Zbl 1319.68099`, `errata=None`), `4` related OA PDFs (`3` distinct works, `65` distinct pp. / `82` total pp.) full-text `PDFKit`-scanned, all `12` mandatory registries + `isitsolved.com` live + `mathdiscoveries.org` + `HexagonMath` + `LeftToSolve` + `GitHub` + `arXiv` API + `14` fresh `search_web` queries clean.

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://theoryofcomputing.org/articles/v010a019/`:** `HTTP 200`, `9,269` B, `0` errata/corrigenda/retractions (`Received: June 10, 2012; Revised: August 25, 2014; Published: December 29, 2014; CC-BY`).
- **Canonical *ToC* VoR PDF (`v010a019.pdf`):** `HTTP 200`, `279,328` B, `19` pp., `%PDF-` verified, SHA-256 `4b5f435a6c69924fd366e22b61b79125ec04ed9b0f3438d393053f87eac3c85a` (exact match to `TARGET.md`).
- **Visually verified (`page_image`, medium resolution):**
  - **Page 1:** *Theory of Computing*, Vol. 10(19), 2014, pp. 515–533; `ICS 2011` conference footnote; `CC-BY`; `DOI: 10.4086/toc.2014.v010a019`.
  - **Page 5 (journal p. 519):** Definition 3.1 (*Message Reconstruction*) matches `TARGET.md` (`d >= 2*delta*n`, `0 < eps < delta`, `A_r^w(i) = C_{i,r}(w|_{Q_{i,r}})`, `Pr_r[A_r^w = C^{-1}(D_C(w))] >= 2/3`).
  - **Page 16 (journal p. 530):** §6.3 (*Open problems*), bullet 1 matches `TARGET.md` verbatim.
- **Workspace dedup (`pathlib.glob` over `3,291` `targets/*/TARGET.md` and `302` `targets/*/CONTESTED.md`):** `0` siblings (distinct matches: `chakraborty-2006-one-input-face-mpcvp`, `katz-trevisan-2000-const-query-ldc-poly`, `zhang-0603034-qls-grid4-gap`); `0` `CONTESTED.md` hits.

## 2. Citation Graph Audits (`OpenAlex`, `CR`, `OCv2`, `S2`, `zbMATH`)
- **`OpenAlex` single-work (`HTTP 200`):** `doi:10.4086/toc.2014.v010a019` -> `W2111390375`, `yr=2014`, `cb=2`. Follow-up `works?filter=cites:W2111390375` returned `HTTP 429` — stopped immediately.
- **`CrossRef` (`10.4086/toc.2014.v010a019`):** `HTTP 429` — stopped immediately.
- **`OpenCitations v2` (`doi:10.4086/toc.2014.v010a019`):** `HTTP 200`, `0` citations indexed.
- **`Semantic Scholar` (`DOI:10.4086/toc.2014.v010a019`):** `HTTP 200`, `cc=7`, `inf=0`, `CorpusId=2724135` (merges `DBLP: conf/innovations/ChakrabortyFM11`), **all `7/7` citers retrieved:**
  1. `arXiv:2012.08735` / `10.48550/arXiv.2012.08735` — *Testing and reconstruction via decision trees* (Blanc–Lange–Tan, scanned below).
  2. `10.4230/LIPIcs.ICALP.2022.24` (`arXiv:2012.08735`) — *Reconstructing Decision Trees* (same work, conference VoR, scanned below).
  3. `arXiv:2003.09554` (`ICML 2020`) — *Black-box Methods for Restoring Monotonicity* (Gergatsouli–Lucier–Tzamos, scanned below).
  4. `10.1137/110840741` (`FOCS 2011` / `SICOMP 2013`) — *Testing and Reconstruction of Lipschitz Functions with Applications to Data Privacy* (Jha–Raskhodnikova; Lipschitz property reconstruction, distinct from codes).
  5. `10.1145/1989727.1989728` (`JACM 2011`) — *Online geometric reconstruction* (Chazelle–Seshadhri; geometric objects, distinct).
  6. `CorpusId:232216858` (2021) — *Reconstruction and testing via decision trees* (follow-up lookup returned `HTTP 429`, stopped immediately).
  7. `CorpusId:49471182` (2012) — *1 Summary of My Work in Property Testing* (skipped after `429` above).
- **`zbMATH Open API` (`curl -g`, `HTTP 200`):** `_search` (`Reconstruction of Codes Chakraborty` & `au:Chakraborty, Sourav ti:reconstruction`) -> `ZBL 6395189`, **`Zbl 1319.68099`** (2014, *Query complexity lower bounds for reconstruction of codes*, `errata=None`). (DOI lookup timed out `rc=28`; `au:Matsliah, Arie ti:codes` returned `502`.)

## 3. Full-Text `PDFKit` Scans (`4` Related OA PDFs / `3` Distinct Works)
Swift `PDFKit` extraction (all verified `%PDF-` + title preview; Python code-point `len(str)` reported consistently). Note `2012.08735.pdf` and `icalp22_24.pdf` are preprint + conference VoR of the same work:

| File | Paper | pp. | pdf B | UTF-8 B | Python chars | SHA-256 | Hits / Assessment |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `2012.08735.pdf` | Blanc–Lange–Tan (`2012.08735v2`, May 2022), *Reconstructing Decision Trees* | 26 | 322,132 | 59,435 | 57,185 | `0dd7da207660c7a777909dd313d4aab7df6f0379461e9041a0bd3e50b7736a84` | `cfm=9` (bib `[CFM14]` + `[CGSM11a]`), `msg_rec=0`, `ldc=0`, `o_1_over_k=0` |
| `icalp22_24.pdf` | Blanc–Lange–Tan (`LIPIcs.ICALP.2022.24`), *Reconstructing Decision Trees* (VoR dup of `2012.08735`) | 17 | 819,433 | 48,387 | 46,935 | `a1111b098c656d68f956ed6e946583e0f20ce203b6f43886ff849dc300adbc35` | `cfm=10` (bib + `[19]`), `msg_rec=0`, `ldc=0`, `o_1_over_k=0` |
| `2003.09554.pdf` | Gergatsouli–Lucier–Tzamos (`2003.09554v1`, *ICML* 2020), *Black-box Methods for Restoring Monotonicity* | 15 | 237,661 | 52,205 | 50,920 | `a56186e4dbde4d09b1071c51224b25c5c9c496954014156f2c25b174e83a9001` | `cfm=2` (bib `[7]` only), `msg_rec=0`, `ldc=0`, `o_1_over_k=0` |
| `1104.1377v1.pdf` | Rubinfeld–Tamir–Vardi–Xie (`1104.1377v1`, Apr 2011), *Fast Local Computation Algorithms* | 24 | 245,827 | 75,511 | 74,544 | `27965525d56723c54d9f709d6c49b222572cee134004ba51869cdcc62ad28c44` | `cfm=0`, `msg_rec=0`, `ldc=5` (context only), `o_1_over_k=0` |

- **Totals (`4` related OA PDFs):** **`82` pp., `1,625,053` pdf B, `235,538` UTF-8 B, `229,584` Python chars**.
- **Distinct-work totals (`3` distinct works, excluding `icalp22_24.pdf` dup):** **`65` pp., `805,620` pdf B, `187,151` UTF-8 B, `182,649` Python chars**.
- Note: an erroneous arXiv ID guess `1104.2216.pdf` (*PAMAM6 dendrimers and DNA*) was deleted immediately and excluded from all totals above.

## 4. All 12 Mandatory Registries & Live APIs
- **`tools/novelty_grep.py`:** `v010a019|Chakraborty.*Matsliah|message reconstructor|codeword reconstructor|Reconstruction of Codes` -> `0 lines across 0/842 files`.
- **`tools/isitsolved_watch.py` (live):** `v010a019=0`, `Matsliah=0`, `message reconstructor=0`, `message reconstruction=2` reports (unrelated cap bounds & degree-73 recovery), `Reconstruction of Codes` (`45` reports / `2` outclaims / etc., unrelated token noise), `locally decodable` (`IIS-O-0032`/`IIS-O-7440` poly-length constant-query LDCs, unrelated).
- **`palomar_174.xml` (`428,684` B):** `locally decodable=1`, others `0`.
- **`formal-math-studies-catalog-2026-12-26.json` (`512,187` B):** `0/0/0/0/0/0`.
- **`watch/WATCHLIST.md` (`1,385,645` B):** `0/0/0/0/0/0`.
- **`watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md` (`463,708` B):** `0/0/0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `53,642` B, `552` URLs):** `reconstruct=3` (`matroid-reconstruction-fails`, unrelated), others `0`.
- **`HAL`:** `4` queries `0`; `"Reconstruction of Codes"=1` (`10.1007/s10623-018-00593-7`, partial Gaussian elimination of unknown code, unrelated).
- **`Zenodo`:** `"v010a019"=0`, `"message reconstructor"=0`, `"Reconstruction of Codes"=2` (spam), `"Chakraborty" AND "Matsliah"=1` (DIPLOMAT DLC video set, unrelated).
- **`Figshare` (`POST`):** `"v010a019"=0`, `"message reconstructor"=0`, `"message reconstruction" "locally decodable"=0`; `"Reconstruction of Codes"=5` & `Matsliah "local decoding"=5` (unrelated noise).
- **`DataCite` (`curl -g`, `page[size]=15`):** `10.4086/toc.2014.v010a019=1` (`LIPIcs.ICALP.2022.24`, scanned above), `"message reconstructor"=0`, `"message reconstruction" AND "locally decodable"=0`, `Matsliah AND "codes"=0`, `"Reconstruction of Codes"=11` (all unrelated: music, spam, blind reconstruction of cyclic/turbo/convolutional codes).
- **`HexagonMath` (`api/v1/works`):** `v010a019=0`, `Matsliah=0`, `Reconstruction of Codes=0`, `message reconstructor=0`, `locally decodable codes=2` (abstracts checked: `hexagon:2612.06397v1` DPF/LDC joint privacy; `hexagon:2612.01538v1` binary linear 3-query LDC blocklength — both unrelated).
- **`LeftToSolve` (`/api/search?q=`):** `v010a019=0`, `Matsliah=0`, `message reconstruction=30` (graph reconstruction conjecture noise), `Reconstruction of Codes=2` (unrelated), `locally decodable=1` (`tcs500-1020`, poly-length constant-query LDCs).
- **`GitHub` (`search/issues`):** `"v010a019"=0`, `"Matsliah" "local decoding"=0`; `"Reconstruction of Codes"=185` & `"message reconstructor"=130` (generic software/ML issue noise; top 5 inspected each).
- **`arXiv` API (`8` queries):** `ax_mr_ldc=0`, `ax_mr_ldc2=0`, `ax_cfm=0`, `ax_cf_ldc=1` (neutrino mass hierarchy), `all:"message reconstruction" AND cat:cs.CC=0`, `all:"TR10-067"=0`, `ax_local_recon_ldc=1` (`1104.1377v1`, scanned above), `ax_recon_codes=140` (top 15 unrelated ML/3D/code-review noise).

## 5. Web Searches (`14` Fresh `search_web` Queries)
Queried across: `"Query Complexity Lower Bounds for Reconstruction of Codes" Chakraborty Fischer Matsliah`; `"message reconstruction" ("local decoding" OR "locally decodable") ("1/k" OR "O(1/k)" OR "reconstructor")`; `"message reconstructor" ("locally decodable" OR "LDC" OR "codeword reconstructor")`; `"Chakraborty" "Fischer" "Matsliah" ("local decoding" OR "LDC") 2012..2026`; `"local reconstruction" "locally decodable" "error" ("1/k" OR "union bound") codes`; `"ICS 2011" "Reconstruction of Codes" Chakraborty OR "264"`; `"TR10-067" "Reconstruction of Codes"`; `"O(1/k)" "locally decodable" ("reconstruction" OR "reconstructor") codes`; `"Saks" "Seshadhri" "local reconstruction" ("locally decodable" OR "message reconstruction")`; `"Chakraborty" "Fischer" "Matsliah" ("bidirectional" OR "open problem" OR "Section 6.3")`; `"local reconstruction" ("error-correcting codes" OR "linear codes") "query complexity" 2015..2026`; `"message reconstruction" ("RLDC" OR "relaxed locally decodable" OR "Kopparty" OR "Gur")`; `"Chakraborty" "Fischer" "Matsliah" "message reconstruction" ("O(1/k)" OR "1/k")`; `"implies" "local decoding with error probability" OR "error probability O(1/k)"`. (`0` prior resolutions of §6.3 bullet 1.)

## 6. Disclosed Residuals
- `OpenAlex` `works?filter=cites:W2111390375` (`HTTP 429`, stopped immediately; single-work `cb=2` recorded); `CrossRef` `DOI` (`HTTP 429`, stopped immediately); `S2 CorpusId:232216858` (`HTTP 429`, stopped after `S2_DOI` `7/7` list); `zbMATH` DOI lookup (`rc=28`) and `au:Matsliah` (`502`, after `Zbl 1319.68099` verified `errata=None`).
- `10.1137/110840741` (Jha–Raskhodnikova, Lipschitz functions) and `10.1145/1989727.1989728` (Chazelle–Seshadhri, online geometric reconstruction): not on arXiv / paywalled; titles/topics verified distinct.
- `ECCC` (`TR10-067` hosting site, maintenance), `DBLP` (Anubis PoW), `hal.science` UI (Anubis PoW), MathSciNet, Google Scholar, and broad `GitHub`/`arXiv`/`isitsolved`/`LTS` token tails.
- Strictly read-only on `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and shared files; no `git` commit/push performed.
