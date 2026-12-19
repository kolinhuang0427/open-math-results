# Gate 3 Novelty Receipt — `gomo-1982-hamilton-tolerance` (Multitolerance `HC` & `HP`, slated for split to `parra-1998-hamilton-multitolerance`)

- **Timestamp (UTC):** `2026-12-14T09:27Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-2` `#1867` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-14T08:58Z`]: **`0` prior resolutions** of `Hamiltonian Cycle` or `Hamiltonian Path` on **multitolerance graphs** [or split multitolerance graphs, or tolerance graphs] across untruncated `origin/main:RESULTS.md` & `targets/`, `CONTESTED.md` absent, `hexagonmath` [`3,885`], live `isitsolved` [`0/0/0/0`], **`Okidoki9903/unsolved-science`**, `OC` [`15m1039468=4`, `1412.1543=0`, `STACS15.354=0`, zero delta] + `S2 15M1039468=4/4` [G2], `ISGCI` [G2], `tools/arxiv_fetch.py` [G2], and fresh web search!)
- **Exact statement checked:** `Hamiltonian Cycle` and `Hamiltonian Path` are $\mathsf{NP}$-complete on **split multitolerance graphs** (with explicit $O(\log n)$-bit rational representations in both the Parra 1998 / Golumbic–Trenk 2004 / Giannopoulou–Mertzios 2016 interval-and-tolerant-points model and the 2D shadow model). *(Scope disclosure for `RESULTS.md`: **tolerance graphs** are explicitly left open; Deogun–Steiner 1994 solves `cocomparability` $\supseteq$ `bounded tolerance` & `trapezoid`, which do NOT contain general multitolerance graphs.)*

## Confirmed Primary Bibliographic Metadata (fixes `TARGET.md` L10 & `AUDIT.md` minor nit!)

- **Authors:** **Archontia C. Giannopoulou & George B. Mertzios** (two authors, not sole author Mertzios)
- **Title:** *"New Geometric Representations and Domination Problems on Tolerance and Multitolerance Graphs"*
- **Venue:** ***SIAM Journal on Discrete Mathematics*, Vol. 30, No. 3, pp. 1685–1725 (2016)** (verified directly from `Jour_Dominating-Multitolerance.pdf` header + `cgi.di.uoa.gr/~arcgian/`; **not** `30(1):429–460`!)
- **DOI / arXiv / prelim.:** **`doi:10.1137/15M1039468`** (verified resolving on both `S2` & `OC` to `4/4` citers) / `arXiv:1412.1543v2` / *STACS 2015* (`LIPIcs.STACS.2015.354`).

## Fresh Gate 3 Checks Run (`2026-12-14T09:26Z–09:27Z`)

1. **Untruncated `origin/main` (`git fetch origin main`, `09:26Z`):** `RESULTS.md` = `0` relevant hits (`2` unrelated proof-complexity `tolerance` hits); `targets/` = **`0`** overlap; `CONTESTED.md` absent.
2. **Local Feeds & Live `isitsolved` (`09:26Z`, `EXIT=0`):** `hexagonmath` (`3,885`): **`0`** hits; `isitsolved` (`"multitolerance"`, `"1412.1543"`, `"15m1039468"`, `"parra tolerance"`): **`0/0/0/0`**.
3. **Zero-`429` Live `Okidoki9903/unsolved-science` (`09:26Z`):** `"multitolerance"` `is:pr`/`is:issue` = **`0/0`**; `"tolerance graph"` `is:pr` = `1` (already inspected closed `#1386` memoryless planning in G2, orthogonal).
4. **Refreshed `OC` (`200 OK`, `09:27Z`):** `10.1137/15m1039468` = **`4`** (zero delta; all `4/4` inspected in G2 incl. 2025 `2506.17485v1` semitotal domination), `10.48550/arXiv.1412.1543` = **`0`**, `10.4230/LIPIcs.STACS.2015.354` = **`0`**.
5. **Fresh Live Web Search (`google_search`, `09:26Z`):** `4` queries confirming `Vol. 30, No. 3, pp. 1685–1725` + `0` prior resolutions of `Parra 1998` / `multitolerance` `HC`/`HP` (`2016–2026`).
6. **Prior Gate 2 Baseline (`08:58Z`, `29` min prior):** `450` snapshots (`0` collisions), `S2 15M1039468 = 4/4`, `OC Golumbic–Trenk 2004 = 5`, `ISGCI` verbatim `Unknown to ISGCI`, `tools/arxiv_fetch.py` (`0` + `1` + `1` orthogonal), global `gh api` (`0/0`).

## Honest Coverage Gaps

- `S2 ARXIV:1412.1543` returned `429` on retry (`OC=0` live; journal DOI `10.1137/15M1039468` returned `4/4` on both `S2` and `OC`!); `S2 STACS15.354=404` (`OC=0`).
- CrossRef (`429`), OpenAlex shared-IP (`429`), DBLP API (Anubis), incomplete monograph/thesis `OC` coverage (Golumbic–Trenk 2004, Parra 1998), `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
