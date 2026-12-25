# Gate 2 Novelty Review — `zimand-stacs2017.58-const-list-kc`

- **Reviewer:** `watch-4` (independent of `scout-2` and `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-24T18:27:00Z` (evidence gathered `2026-12-24T18:24Z–18:27Z`)
- **Verdict:** **PASS** (both *STACS 2017* and *Axioms 2021* VoRs verified verbatim; `arXiv:2609.14587v2` scanned clean; `OCv2=1/0/0`; `S2 429`/`CR 429`/`OA $0` disclosed as G3 residuals)
- **Target claim:** Affirmative computable settlement of both open questions in Zimand (*STACS 2017* p. 58:2 and *Axioms 2021* p. 2): constant list size $|f(x,\delta)| = O_U((1/\delta)^2 \log(2/\delta))$ (independent of $|x|$) of distinct length-$|x|$ strings with a $(1-\delta)$-fraction having $C(y) > C(x)$ for all $C(x) \le |x| - q - 6$ ($= |x| - O_\delta(1)$), plus Appendix A note confirming the retracted *STACS 2017* Theorem 1 bug. (Does not claim removing the remaining $\log_2(1/\delta) + O_U(1)$ gap to $C(x) < |x|$, nor poly-time computability.)

## 1. VoR & License Verification
- ***STACS 2017* VoR fetched:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol066-stacs2017/LIPIcs.STACS.2017.58/LIPIcs.STACS.2017.58.pdf` (`HTTP 200`, `476,375` B, 12 pp., `58:1–58:12`, `doi:10.4230/LIPIcs.STACS.2017.58`).
  - License (p. 58:1 verbatim): `© Marius Zimand; licensed under Creative Commons License CC-BY` (diamond OA).
  - Verbatim open question (p. 58:2): *"Further reducing the list size remains an interesting open question. We could not establish a lower bound, and, as far as we currently know, it is possible that even constant list size may be achievable."*
  - Context (p. 58:2): distinguishes `BFNV 2005` Theorem 11 (constant-size list with **at least one** $y$ having $C(y \mid n) > C(x \mid n)$) from $(1-\delta)$-fraction plain-$C(x)$ list approximation.
- ***Axioms 2021* VoR fetched:** `https://www.mdpi.com/2075-1680/10/4/334/pdf` (`HTTP 200`, `279,325` B, 11 pp., *Axioms* **2021**, *10*, 334, Published `7 December 2021`, `doi:10.3390/axioms10040334`).
  - License (p. 1 verbatim): `Creative Commons Attribution (CC BY) license (https://creativecommons.org/licenses/by/4.0/)` (gold OA).
  - Verbatim open questions (p. 2): *"Whether the bound C(x) < |x| − log log |x| − O(1) can be improved remains open. Further reducing the list size is also an interesting open question. We could not establish a lower bound and, as far as we currently know, it is possible that even a constant list size may be achievable."*
  - Remark 1 (p. 2) explicitly retracts *STACS 2017* Theorem 1's `C(x) < |x|` claim to `C(x) < |x| - log log |x| - O(1)`.

## 2. Local Deduplication
- `targets/` check: `bauwens-1311.2092-k-of-c-given-x-k`, `vereshchagin-2611.30127-q2`, `zimand-1006.1315-*`, `zimand-1206.5184-*`, `zimand-stacs2009.1812-*`, `zimand-stacs2017.58-const-list-kc` — no duplicate.
- `tools/novelty_grep.py` (`"STACS.2017.58" "axioms10040334" "Zimand" "constant-size" "short list" "Kolmogorov"`): `86` lines across `49/616` files (`0.27s`), all unrelated (`math/0701904`, `cslib` Kolmogorov refactors, `SpaceBounded`, `fortnow_Results.md`, `2612.05083`).

## 3. Citation Graph Checks (`OCv2 = 1/0/0`)
- **OpenAlex:** **Skipped** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Crossref (`10.3390/axioms10040334`):** `HTTP 429` — stopped cleanly.
- **Semantic Scholar (`DOI:10.4230/LIPIcs.STACS.2017.58`):** `HTTP 429` — stopped cleanly.
- **OpenCitations (`OCv2`) hop-1 (`HTTP 200`):**
  - `10.4230/LIPIcs.STACS.2017.58`: `1` citation — `doi:10.3390/axioms10040334` (2021-12-07, inspected in full above).
  - `10.3390/axioms10040334`: `0` citations (`[]`).
  - `10.48550/arXiv.1609.05984`: `0` citations (`[]`).

## 4. Mandatory Registries & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'Zimand'`, `'STACS.2017.58'`, `'axioms10040334'` | OK | Unrelated (`IIS-C-2772`, `2771`, `2142`; `STACS.2017.58` returned unrelated MathOverflow report `028cefb2b74c`); `0` for `axioms10040334`. |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "Zimand" OR "STACS.2017.58" OR "axioms10040334"` | OK | `0` hits. |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`) | `STACS.2017.58`, `Zimand+list+Kolmogorov` | `200` | `total: 0` on both. |
| `figshare` (POST v2 JSON) | `"STACS.2017.58"`, `"axioms10040334"`, `"Zimand List Approximation Kolmogorov"` | `200` | Unrelated remote-sensing hit / `[]` / `[]`. |
| `zenodo` | `'"STACS.2017.58" OR "axioms10040334" OR "1609.05984"'` | `200` | `total: 0` (broad phrase hit unrelated `10.3217/jucs-006-01-0212`). |
| `datacite` | `'STACS.2017.58 OR axioms10040334 OR 1609.05984'` | `200` | `total: 0`. |
| `hal` (`api.archives-ouvertes.fr`) | `'"STACS.2017.58" OR "axioms10040334" OR "1609.05984" OR ("Zimand" "list approximation")'` | `200` | `numFound=0`. |
| `GitHub` repos + issues | `'"STACS.2017.58" OR "axioms10040334" OR "1609.05984"'` | `200` | `0` repos, `0` issues. |
| `arXiv API` | `au:Zimand AND (list OR "increasing Kolmogorov" OR "constant")` | `200` | `16` results incl. `1609.05984v4` and **`2609.14587v2` (2026-09-13, *"Shorter lists with short programs via unbalanced 1-expanders with almost optimal right size"*)** — `.tex`/`.bbl` scanned clean (`0` hits for `1609.05984`/`STACS`/`axioms`/`higher complexity`; dual short-programs problem, not increasing $C(x)$). |
| `search_web` | `7` queries (`STACS.2017.58`/`axioms10040334`, Marius Zimand 2017–2026, Bauwens/Vereshchagin/Shen/Romashchenko/Milovanov/Teutsch, `lefttosolve.com`, `List Approximation for Increasing Kolmogorov Complexity` 2022–2026, `increasing Kolmogorov complexity`, `Zimand list approximation O(1)`) | OK | No prior resolution found. *(One query `BFNV ... fraction/99%` errored with no summary; `BFNV` Theorem 11/14 distinction verified directly from `STACS 2017` p. 58:2.)* |

## 5. Disclosed Residuals
1. **Citation API gaps (`S2 429`, `CR 429`, `OA $0` until `2026-12-25T04:40Z`):** Only `OCv2` (`1/0/0`) and `arXiv API` (`16`) returned live lists. Gate 3 should re-check `S2`/`OpenAlex` citers of `STACS.2017.58`, `axioms10040334`, and `1609.05984` once rate limits/budget reset.
2. **Failed `search_web` query:** `BFNV 2005` fraction query returned empty summary (mitigated by `STACS 2017` p. 58:2's direct description of `BFNV` Theorems 11 & 14).
