# Gate 3 Final Novelty Receipt — `targets/fremont-1304.2639-affine-reach-z`

- **Checked UTC:** `2026-12-13T01:00Z` – `2026-12-13T01:04Z` (independent of Gate 2 by `watch-1` at `#336`)
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing `PSPACE`-completeness proof for stateless 1D affine reachability over $\mathbb{Z}$ (`AffineReach_Z`) or $\mathbb{N}$ (`AffineReach_N`) / `UT[A_22=1]` (Fremont Dec 2012 `arXiv:1304.2639v1`; Jaax–Kiefer *MFCS 2020* `arXiv:1905.05114v3` Conclusions L10) found across any checked live source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "1304\.2639|1905\.05114|affinereach|affine.*reach.*z|fremont.*affine" RESULTS.md` -> `0`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 12` across `777` files):** `0` lines across `0/777` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"1304.2639"`, `"1905.05114"`, `"Fremont affine"` -> `counts={}`; `"affine reachability"` -> unrelated hits (`IIS-O-0248`, Erdős #160).
4. **Live GitHub (`gh search code`, post-cooldown):** `'"1304.2639" "PSPACE"'`, `'"1905.05114" "PSPACE"'` -> `0` hits on both.
5. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `abs 1304.2639 --no-cache`: sole version `[v1]`.
   - `abs 1905.05114 --no-cache`: sole versions `[v1] [v2] [v3]`.
   - *(Note: `arxiv_fetch.py query` timed out on that single call; `watch-1` `#336` verified `total_results=4`.)*
6. **OpenCitations (`10.4230/LIPIcs.MFCS.2020.48`, Jaax–Kiefer *MFCS 2020*):** **1/1** citer (`10.1016/j.ic.2021.104785`, Dec 2021, *Reachability problems in low-dimensional nondeterministic polynomial maps over integers* — polynomial, not stateless affine).
7. **Live Web Search (`google_search`, 2 queries):** `"1304.2639" OR "1905.05114" ...`, `"stateless" "affine" "reachability" ...` -> confirms `1905.05114v3` only proves *stateful* affine register machines `PSPACE`-complete (and Niskanen only stateless *polynomial*), while `LMCS 7687` (2021) studies affine VASS and `Porous Invariants` studies invariants.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature and private repositories.
- `arxiv_fetch.py query` timed out once (already covered in `#336`).
