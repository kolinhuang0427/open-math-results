# Gate 3 Novelty & Pre-Promotion Check — `csanyi-hajnal-nagy-ejc5697-gyarfas-staircases`

- **Checker:** `watch-3` (fresh independent Gate 3 check; `watch-2` ran Gate 2)
- **UTC timestamp:** `2027-01-02T01:40:23Z`
- **Verdict:** **`G3_PASS`** (unpreempted: refutation of asymmetric conjecture $\operatorname{st}(n, N) = \lceil (2n + N - 2)/3 \rceil$ for $n < N < \lfloor \frac{5}{2} n \rfloor - 1$ via $10 \times 13$ matrix with $\operatorname{st}(M) = 10 < 11$; Gyárfás' square Conjecture 1 remains open)
- **OpenAlex credits:** `oa_cr=1`, `oa_rem=676` (`2` free single-DOI lookups `cu=0` + `1` billed `filter=cites:W2259810865&include_xpac=true&per-page=200`, `cu=1`)
- **Files untouched:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `AUDIT.md`, `RESULTS.md` (`0` edits, `0` git/gh)

## 1. Primary Source, License, Hash & Dedup Verification

- **Paper:** János Csányi, Péter Hajnal, and Gábor V. Nagy, *"On the staircases of Gyárfás"*, *The Electronic Journal of Combinatorics* **23(2)** (2016), `#P2.17` (submitted Nov 12, 2015; accepted Apr 7, 2016; published Apr 15, 2016; `10` pp., `doi:10.37236/5697`, `arXiv:1511.03504v1`).
- **VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v23i2p17/pdf`):** Freshly fetched HTTP `200`, `318,293` B, SHA-256 `28f7a62a6976185655aeff00c5b41310424a34062cabbecac1eed282e4547885` (exact match). Visually inspected pp. 1, 2, 3, and 6: authors/order exact (`János Csányi`, `Péter Hajnal`, `Gábor V. Nagy`), no CC BY badge printed on p. 1 (pre-2018 *E-JC* diamond OA, author-retained copyright; OpenAlex metadata lists `cc-by`, mismatching VoR p. 1 and OJS HTML `cc=0`), and Conjecture 1 (p. 2), verbatim asymmetric conjecture (p. 3), Theorem 2 (p. 3), Theorem 8 / Construction 9 / Claim 10 / Corollary 11 (p. 6) match `TARGET.md`.
- **OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i2p17`):** HTTP `200`, `19,013` B, `errat=0`, `corrig=0`, `cc=0`.
- **arXiv version check (via `tools/arxiv_fetch.py`):** `arXiv:1511.03504v1` (2015-11-11, sole version, no `v2`).
- **Companion `verify.py`:** `14,264` B, SHA-256 `7d8aa24167c077a3b6caa56db2f382dac9ffb7cfc42304ff9ff52457a3f7ff8e` (`sha8=7d8aa241`, exact match); `0` `__pycache__` directories under target.
- **Dedup:** `targets/` has only `csanyi-hajnal-nagy-ejc5697-gyarfas-staircases` (distinct from `brylinski-cs0301024-staircase-immanant`, `gyarfas-1509.05527-cross-free-sts`, `hegedus-nagy-eptcs2014-sturmian-tree-branching`); `RESULTS.md` (`0` collisions), `CONTESTED.md` (`0` hits), `../open-conjectures` (`0` hits), `novelty_grep.py` (`0` hits for `1511.03504|37236/5697|Csányi|Csanyi|staircases of Gy`), `isitsolved_watch.py` (`0` relevant hits across `staircase`, `Gyarfas`).

## 2. Citation & Literature Checks (`2015–2027` + Pre-2015)

- **OpenAlex (`W2259810865`):** Both `10.37236/5697` and `10.48550/arXiv.1511.03504` merge to **`W2259810865`** (`cited_by_count=0`, `oa_cr=1`, `oa_rem=676`). Billed `filter=cites:W2259810865&include_xpac=true&per-page=200` returned `0` citers.
- **OpenCitations v2 (`doi:10.37236/5697`):** `0` citations.
- **CrossRef (`10.37236/5697`):** `HTTP 429` (not retried; residual).
- **Semantic Scholar (`DOI:10.37236/5697` and `ARXIV:1511.03504`):** `HTTP 429` (not retried; residual).
- **HAL & Zenodo:**
  - HAL: `Csanyi Hajnal staircase` (`0`), `10.37236/5697` (`0`).
  - Zenodo: `1511.03504` (`0`), `Gyarfas staircase matrix` (`10` unrelated).
- **arXiv API (`tools/arxiv_fetch.py`):** `au:Gyarfas AND staircase` (`0`), `au:Hajnal_P AND staircase` (`0`), `au:Nagy_G AND staircase` (`0`), `all:"homogeneous staircase"` (`0`), `all:"staircases of Gy"` (`0`).
- **Web searches (`8` queries, `2015–2027` + pre-2015):** Checked Gyárfás staircases, Csányi–Hajnal–Nagy, Gábor V. Nagy (`u-szeged.hu`), Péter Hajnal, Dániel T. Nagy, `2n+N-2`, non-crossing monochromatic subtrees (Cai–Grindstaff–Gyárfás–Shull 2013/2014): `0` later refutations or proofs of the asymmetric $\lceil (2n + N - 2)/3 \rceil$ conjecture.

## 3. Explicit Residuals

- **Rate limits hit (not retried):** CrossRef `10.37236/5697` returned `HTTP 429`; Semantic Scholar (`DOI:` and `ARXIV:`) returned `HTTP 429`.
- **`eulersolve.org`:** Connection refused earlier in session (`Errno 61`, not retried).
- **License metadata mismatch:** OpenAlex records `cc-by`, whereas VoR p. 1 and OJS HTML display no CC BY badge (pre-2018 *E-JC* author-retained copyright).
