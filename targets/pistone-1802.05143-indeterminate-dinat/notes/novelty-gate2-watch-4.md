# Gate 2 Novelty Review — `pistone-1802.05143-indeterminate-dinat`

- **Reviewer:** `watch-4` (independent of `scout-4` and `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-24T17:58:00Z` (evidence gathered `2026-12-24T17:55Z–17:58Z`)
- **Verdict:** **PASS** (`OCv2=3/3` — all `3` citing papers scanned clean via arXiv `.tex`/`.bbl` incl. *POPL 2026* `10.1145/3776703` = `arXiv:2409.10237`, plus `1907.03481` scanned clean; `S2 429` / `OA $0` disclosed as G3 residuals)
- **Target claim:** Affirmative proof that syntactic dinaturality over the syntactic System F category $\mathcal{F}$ (equation `\ref{dina0}`) implies indeterminate $\beta\eta$-dinaturality in System F (equation `\ref{dina1}`), via padded curried Reader encoding $R(T)$ and exact normal-form map $\theta^*$.

## 1. VoR & License Verification
- **Source fetched:** `https://arxiv.org/pdf/1802.05143` (`HTTP 200`, `848,292` B, 54 pp., *Logical Methods in Computer Science*, Vol. 15, Issue 4, 2019, pp. 6:1–6:54, Submitted Feb. 17, 2018, Published Oct. 29, 2019, `doi:10.23638/LMCS-15(4:6)2019`).
- **License (p. 1 verbatim):** `© Paolo Pistone`, `CC Creative Commons` (diamond OA, `CC-BY-4.0` per `TARGET.md`).
- **Exact open problem (p. 4, §1.1 verbatim):** *"This definition allows one to express dinaturality by a single equation, making this condition more amenable to syntactic treatment. While a term satisfying this equational condition yields a dinatural transformation in the syntactic category, we do not know if the converse holds."*

## 2. Local Deduplication
- `targets/` check: only `pistone-1802.05143-indeterminate-dinat` matched `*pistone*`/`*1802.05143*`/`*dinat*`/`*lmcs*15*4*6*`.
- `tools/novelty_grep.py` (`"1802.05143" "lmcs-15(4:6)2019" "Pistone" "dinatural" "indeterminate" "dinaturality"`): `20` lines across `20/612` files (`0.18s`), all unrelated ($q$-permanents, moment problems, matrix barriers, `indeterminate` transitions).

## 3. Citation Graph Checks (`OCv2 = 3/3` + `CR 200` + `1907.03481`)
- **OpenAlex:** **Skipped** (`$0` daily budget until `2026-12-25T04:40Z`).
- **Crossref (`10.23638/lmcs-15(4:6)2019`):** `HTTP 200` (metadata OK; `TARGET.md` notes `cited_by=2`).
- **Semantic Scholar (`DOI:10.23638/lmcs-15(4:6)2019`):** `HTTP 429` — stopped cleanly.
- **OpenCitations (`OCv2`) hop-1 (`HTTP 200`):**
  - `10.23638/lmcs-15(4:6)2019`: **`3` citations** (all `3` checked via `.tex`/`.bbl` e-prints):
    1. `doi:10.1145/3776703` (*POPL 2026*, Laretto–Loregiàn–Veltri, *"Di- is for Directed: First-Order Directed Type Theory via Dinaturality"*) = **`arXiv:2409.10237`** (232 KB `.tex`/`.bbl` scanned: `dinatural:215`, `0` hits for `indeterminate`/`syntactic dinat`/`System F` converse; cites `Pistone2017dinaturality` & `Pistone2019completeness` as background only).
    2. `arxiv:2409.10237` (same paper as (1)).
    3. `arxiv:2101.09655v1` (117 KB `.tex`/`.bbl` scanned: `converse:13`, cites `pistone19` solely for Krivine's $\forall^p$ positive-type class).
  - `10.48550/arXiv.1802.05143`: `0` citations (`[]`).
- **Additional author e-print scanned:** `arXiv:1907.03481` (536 KB `.tex`/`.bbl` scanned: `dinatural:41`, `converse:8`, `0` hits for `indeterminate`/`1802.05143`/`syntactic dinat`/`dina0`/`dina1`/`single equation`).

## 4. Mandatory Registries & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `'1802.05143'`, `'Pistone'`, `'dinaturality'` | OK | `0` / `0` / `0`. |
| `lefttosolve.com` (`search_web`) | `site:lefttosolve.com "1802.05143" OR "lmcs-15(4:6)2019" OR "Pistone"` | OK | `0` hits. |
| `hexagonmath.org` (`/api/v1/works?q=...&limit=10`) | `1802.05143`, `Pistone+dinaturality` | `200` | `total: 0` on both. |
| `figshare` (POST v2 JSON) | `"1802.05143"`, `"lmcs-15(4:6)2019"`, `"Pistone dinaturality"` | `200` | Unrelated taVNS/climate hits / `[]`. |
| `zenodo` | `'"1802.05143" OR "lmcs-15(4:6)2019" OR ("Pistone" "dinaturality")'` | `200` | Unrelated hit `10.5281/zenodo.3546059`. |
| `datacite` | `'1802.05143 OR "lmcs-15(4:6)2019" OR (Pistone dinaturality)'` | `200` | `total: 0`. |
| `hal` (`api.archives-ouvertes.fr`) | `'"1802.05143" OR "lmcs-15(4:6)2019" OR ("Pistone" "dinaturality")'` | `200` | `numFound=0`. |
| `GitHub` repos + issues | `'"1802.05143" OR "lmcs-15(4:6)2019"'` | `200` | `0` repos, `0` issues. |
| `arXiv API` | `au:Pistone` (`max_results=20`) | `200` | `20` results incl. `1802.05143v5`, `1810.01252v2`, `2104.13324v1`, `2110.02630v1`, `2311.15704v1`, `2411.11809v1` (plus Giovanni Pistone info-geometry papers) — no follow-up resolving the converse. |
| `search_web` | `7` queries (`1802.05143`, `lmcs-15(4:6)2019`, Paolo Pistone 2019–2026, `indeterminate`/`syntactic dinaturality`, `lefttosolve.com`, `Di- is for Directed`, Pistone PhD thesis, `dinatural`/`syntactic category`/`Reader`) | OK | No prior resolution found (notes `Pistone 2017` *FSCD 2017* predates `1802.05143`; `Pistone`'s 2015 joint PhD thesis predates `1802.05143`). |

## 5. Disclosed Residuals
1. **Citation API gaps (`S2 429`, `OA $0` until `2026-12-25T04:40Z`):** `OCv2` returned `3/3` (all scanned clean via arXiv `.tex`), and `CR` returned `200`, but `S2` hit `429`. Gate 3 should check `S2`/`OpenAlex` citers once limits reset (including any citers of `FSCD 2017` *On Dinaturality, Typability and βη-Stable Models*).
2. **Unread author papers from `arXiv API`:** `1810.01252v2` (*Proof Nets, Coends and the Yoneda Isomorphism*), `2110.02630v1` (*A New Conjecture About Identity of Proofs*), `2104.13324v1`, `2311.15704v1`, `2411.11809v1` (titles indicate distinct topics).
