# Gate 2 Novelty Receipt — `kiraly-2009-12-acyclic-orient`

- **Timestamp (UTC):** `2026-12-13T17:53Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1405`: **ZERO prior `NP`-completeness or `P`-time resolutions of Problem 1 for `(k, ℓ) = (1, 2)` or `(2, 1)`** found across `S2 ARXIV:1806.03426` [`4/4`], `S2 ARXIV:2509.05245` [`0`], `OC 10.4230/LIPIcs.IPEC.2023.19` [`0` + abstract read!], `egres-24-19.pdf` [Dec. 31, 2024 verbatim open!], untruncated `origin/main` & `RESULTS.md`, `novelty_grep.py` [`0/400`], `hexagonmath` [`3,712`, `0`], `isitsolved`, **zero-429 live GH checks incl. `tyler3497` thesis**, and web search!)
- **Exact statement checked:** Zoltán Király (*EgresOpen* 2009, Category *Orientations*); Király & Pálvölgyi, `arXiv:1806.03426v1` / `EGRES TR-18-07` (June 2018), Problem 1 & Open Problem 1; restated verbatim open in `egres-24-19.pdf` (Dec. 31, 2024) & `arXiv:2509.05245` (Sept. 5, 2025, p. 2): **Problem 1 is `NP`-complete for `(k, ℓ) = (1, 2)` and `(2, 1)` (max edge multiplicity `2`, loopless multigraphs)**, completing the dichotomy for all `(k, ℓ) ∈ Z_{>= 1}^2` (plus the simple-graph `(s, t_1, t_2)` analogue). *(Open Problems 2–4 of `egres-18-07.pdf` explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `17:50Z`):** **`0`** in `origin/main:targets/` and **`0`** in `origin/main:RESULTS.md`.
2. **Snapshots & Feeds (`17:50Z–17:52Z`):** `novelty_grep.py` (**`0/400`**), `isitsolved_watch.py` (`0` relevant), `hexagonmath/works.json` (`3,712` works: **`0`**).
3. **Exhaustive Citation Tracking (`17:50Z–17:52Z`, ALL `200 OK`!):**
   - `S2 ARXIV:1806.03426`: **`4/4`** titles inspected:
     1. `2026` `2608.30203` (*Rival-Injective Allocations* — unrelated).
     2. `2025` `2509.06182` (*Separable convex optimization over indegree polytopes* — unrelated).
     3. `2025` `2509.05245` (*Vertex-ordering and arc-partitioning problems*, `egres-24-19.pdf` Dec. 31, 2024 — verbatim restates **`k = 1, ℓ = 2` remains open**!).
     4. `2023` *Finding Degree-Constrained Acyclic Orientations* (`10.4230/LIPIcs.IPEC.2023.19`, **`OC=0`**, full abstract read via `google_search` — general-factor / phylogenetic-network FPT/W[1], unrelated to Problem 1 `(1, 2)`!).
   - `S2 ARXIV:2509.05245`: **`0`**.
4. **Live GitHub Code & Issue/PR Checks (`17:50Z–17:52Z`, zero `429`!):**
   - `repo:open-goat/pequalnp-proofs "1806.03426"`: **`0`**!
   - `"1806.03426" is:issue` / `is:pr`: **`0 / 0`**!
   - `"1806.03426"`: `10` (top 5: `theoremkb`, `dblp`, `GDMC2024`, plus **`tyler3497/post_more` thesis hit inspected directly -> mis-cited "Bulyan Robust Aggregation"!**).
   - `"2509.05245"`: `13` (top 5: arXiv RSS/bib/stats noise).
5. **Web Search (`google_search`, `17:50Z`):** 3 queries -> `egres-18-07.pdf` & `egres-24-19.pdf` confirm verbatim open, **`0`** prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `2509.05245` returned HTML 404 on arXiv (covered by `egres-24-19.pdf` Google snippet verbatim!).
- `IPEC 2023.19` full PDF (abstract inspected directly; `OC=0`), remaining non-top-5 hits of `10`/`13` GH code searches, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
