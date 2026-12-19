# Gate 2 Novelty Receipt — `cfk-1995-total-coloring-split`

- **Timestamp (UTC):** `2026-12-13T17:02Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1328`: **ZERO prior `O(n + m)` algorithms, polynomial-time classifications, or asymptotic Neighborhood-Hilton characterizations for `Total Coloring` (Type 1 vs. Type 2) on general split graphs** found across `Hilton 1990` [`CR=21, S2=29`], `CFK 1995` [`CR` query clean], `S2 ARXIV:2303.05723` [`6/6`], `2411.01314` [`S2=0`, `33 KB` HTML scan = edge-coloring only], **`arXiv:2612.08238` [Dec. 2026, `223 KB` HTML inspected directly -> `Δ >= (n+1)/2` only, orthogonal!]**, untruncated `origin/main` & `RESULTS.md`, `novelty_grep.py` [`393` files], `hexagonmath` [`3,712`], `isitsolved`, **zero-429 live GH checks incl. `1337isnot1337#156`, `leenadav#392`, `lefttosolve2#170086`, `oneski/left-to-solve-dossiers`**, and web search!)
- **Exact statement checked:** Bor-Liang Chen, Hung-Lin Fu, & Ming-Tat Ko, *Total chromatic number and chromatic index of split graphs*, *JCMCC* **17**:119–128 (1995); Anthony J. W. Hilton, *Discrete Math.* **79**:169–175 (1990, `doi:10.1016/0012-365X(90)90031-C`); Fernanda Couto, Diego Amaro Ferraz, & Sulamita Klein, `arXiv:2303.05723v2` (June 12, 2024): **exact deterministic `O(n + m)`-time algorithm deciding Type 1 vs. Type 2 for ALL finite simple split graphs, plus asymptotic Neighborhood-Hilton characterization for `Δ >= Δ_0`**. *(Single external preprint dependency `Chen–Shan arXiv:2611.32763v1` Theorem 1.1 [Lean-4 verified in `PALOMAR-2026-12-03-000115`], existential `Δ_0`, and decision vs. construction honestly disclosed.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `16:58Z`):** **`0`** total-coloring-on-split reports (only edge-coloring sister `johnson-1985-chrind-split`).
2. **Snapshots & Feeds (`16:59Z–17:01Z`):** `novelty_grep.py` (`393` files: only `lefttosolve2#170086` / `#268099` / `#229002` — confirmed mis-formalized 3-admissibility spanning-tree statement!), `isitsolved_watch.py` (`0` relevant), `hexagonmath/works.json` (`3,712` works: `0`).
3. **Exhaustive Citation Tracking + HTML Scans (`16:59Z–17:02Z`):**
   - `10.1016/0012-365X(90)90031-C` (*Hilton 1990*): `CR=21, S2=29` (only `2` split-graph citers: `2303.05723` & 2012 *split-indifference graphs*).
   - `S2 ARXIV:2303.05723`: **`6/6`** titles inspected (`2411.01314` + 2026 edge-coloring only + Welsh–Powell–Tabu + set-labelings + 2023 thesis -> **`0` total coloring!**).
   - `S2 ARXIV:2411.01314`: **`0`** (`33 KB` HTML scanned: edge-coloring only!).
   - **`S2 ARXIV:2611.32763`: `1` (`arXiv:2612.08238`, Dec. 2026 — *"A proof of the Conformability Conjecture"*)!** **Read `Theorem 1.1` (`223 KB` HTML) directly:** proves `G` is Type 1 iff admissible for `n >= n_0` and **`Δ >= (n + 1)/2`**. **Orthogonal** to general split graphs (which have arbitrarily large `|I|`, so `Δ / n -> 0` — NOT covered by `Δ >= (n + 1)/2`!; `0` hits for `split graph`, `Chen–Fu–Ko`, or `neighborhood-Hilton` in `2612.08238`). *(Nice related-work citation to mention transparently in `RESULTS.md`!)*
4. **Live GitHub Code & Issue/PR Checks (`16:58Z–16:59Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "2303.05723"`: **`0`**!
   - `1337isnot1337/solved-conjectures#156`: generic meta-thread; `leenadav/Self-Evolving#392`: `0` split-graph total-coloring comments; `lefttosolve2#170086` & `oneski/left-to-solve-dossiers:dossiers/arxiv-2303.05723.md`: confirms mis-formalized `IsAdmissible G 3` spanning-tree statement!
   - `"2303.05723"`: `13` (top 5: dossiers/stats/RSS noise); `"total coloring" "split graphs" "Overfull"`: `5` (power-of-cycles / CL-bench JSON noise).
5. **Web Search (`google_search`, `16:58Z`):** 3 queries covering `total coloring split graphs polynomial/Type 1`, `2303.05723/CFK 2024..2026`, `total chromatic number split graphs Hilton/overfull` -> `0` prior resolutions (`2303.05723v2` June 2024 confirms open).

## Coverage Gaps (re-check at Gate 3)
- `2026` non-arXiv items among the `6` `2303.05723` citers (*Filling more gaps on the edge-coloring problem of split graphs* — edge-coloring only by title), `CFK 1995` (*JCMCC* **17**, unindexed by DOI in CrossRef), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
- **Note for Gate 3 / `RESULTS.md`:** Mention `arXiv:2612.08238` (Dec. 2026, *Conformability Conjecture* for `Δ >= (n + 1)/2`) as orthogonal recent related work (`|I|` unbounded on split graphs).
