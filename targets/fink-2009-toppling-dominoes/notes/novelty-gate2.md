# Gate 2 Novelty Receipt — `fink-2009-toppling-dominoes`

- **Timestamp (UTC):** `2026-12-14T07:49Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (**`0` prior resolutions** of disjunctive-sum outcome-class `PSPACE`-completeness for `{B, R}` (or `{B, R, G}`) `Toppling Dominoes` — and `0` prior proofs of Fink–Nowakowski–Siegel–Wolfe *GONC 4* Conjectures 37 & 38 — across untruncated `origin/main:RESULTS.md` [`11,049` lines] & `targets/` [`1,905`], `429` snapshots [post-Sweep-318 `#1570`], `hexagonmath` [`3,853`], live `isitsolved`, `tools/arxiv_fetch.py`, live zero-`429` `gh api` [incl. `howtowin.games`, `open-goat`, `1337`], and `11` web queries incl. March 18, 2025 Hartje Lecture & Feb. 2025 *CGTC V*!)
- **Exact statement checked:** Disjunctive-sum normal-play outcome-class complexity of pure `{B, R}` (hence `{B, R, G}`) `Toppling Dominoes` rows $R_1, \dots, R_m$ (restated open March 18, 2025 in Kyle Burke's Hartje Lecture, `kyleburke.info/presentations/2025-03-18-CombinatorialGameTheoryHartje.pdf`; March 26, 2010 `combinatorialgametheory.blogspot.com`; Fink–Nowakowski–Siegel–Wolfe, *Toppling conjectures*, *Games of No Chance 4*, MSRI Vol. 63, pp. 65–76, 2015, `/tmp/gonc4_fink.pdf` Conjectures 37–38). *(Honest scope note: proves `PSPACE`-completeness of Left-wins-first, Right-wins-first, Left-wins-second, Right-wins-second, and recognition of $\mathcal{L}$, $\mathcal{R}$, and $\mathcal{N}$; no separate Karp reduction isolating $\mathcal{P}$ vs non-$\mathcal{P}$.)*

## Sources & Exact Queries Run (`2026-12-14T07:46Z–07:49Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`07:46Z`):** `11,049` lines (`d25baaff`): `toppling domino|dominoes.*pspace|fink.*nowakowski|gonc 4|131104-fink|albert.*nowakowski.*wolfe` = **`0`**, `wolfe.*(domino|switch|2002)|partizan.*domino` = **`0`**; `origin/main:targets/` (`1,905` total): only `finkel-0809.1812-regular-omega-power-sigma2` (unrelated).
2. **Local Snapshots & Feeds (`07:46Z–07:48Z`):**
   - `watch/snapshots/**` (`429` files, post-Sweep-318 `#1570`): `2` hits (`_search_sweep318.md:34–35`: `toppling dominoes` `13` issues / `14` PRs, all verified unrelated game/UI noise in `#1570`).
   - `watch/snapshots/hexagonmath/works.json` (`3,853` works): `3` orthogonal hits (thresholds, double-six domino frames, type B domino insertion).
   - `tools/isitsolved_watch.py query "toppling dominoes" "Toppling Conjectures" "Fink Nowakowski"`: `0` / `1` (`47d90f941586` sandpile toppling orders, orthogonal) / `0`.
3. **Primary Source Verification (`/tmp/gonc4_fink.pdf`, `pdftotext`, `07:48Z`):**
   - Verified verbatim **Conjecture 37**: *"The game $\{a \mid b\}$ is given (uniquely) by the TOPPLING DOMINOES position $a L R b$."*
   - Verified verbatim **Conjecture 38**: *"The game $\{a \parallel b \mid c\}$ is given (uniquely) by the TOPPLING DOMINOES position $a L R c R L b$."*
   - *(Note: our proof establishes the existence halves $\{a \mid b\} = aLRb$ and $\{a \parallel b \mid c\} = aLRcRLb$, NOT the uniqueness halves — make sure `RESULTS.md` states "existence halves" cleanly!)*
4. **`tools/arxiv_fetch.py` (`07:46Z`):**
   - `all:"toppling dominoes"`: `3/3` orthogonal (physics domino effect / electron cascade).
   - `all:"Toppling Conjectures" OR (all:"dominoes" AND all:"PSPACE")`: `5/5` orthogonal (slidable tiles, tromino tiling, NCL, Full Tilt, while programs).
5. **Live Zero-`429` GitHub API (`gh api`, `07:47Z–07:48Z`):**
   - `search/issues`: `"toppling dominoes" PSPACE` = **`0/0`**, `"toppling dominoes" "outcome class"` = **`0/0`**.
   - `search/code`: `"Toppling Conjectures" dominoes` = **`0`**, `repo:open-goat/pequalnp-proofs "toppling dominoes"` = **`0`**, `repo:1337isnot1337/solved-conjectures "toppling dominoes"` = **`0`**, `"toppling dominoes" PSPACE` = `1` (`trifle-labs/howtowin.games:index.md` & `games/toppling-dominoes.md` inspected directly -> generic wiki describing single-row formulas, no complexity proof!).
6. **Live Web Search (`google_search`, `07:46Z–07:49Z`):** `11` queries — **`0`** prior resolutions:
   - Kyle Burke, *Hartje Lecture: Combinatorial Game Theory via Toppling Dominoes* (March 18, 2025) verbatim confirms still open: *"Although we know outcome class of each row, don't have an efficient algorithm to determine the outcome class of a bunch of rows. (Could be PSPACE-complete.)"*
   - *CGTC V* (Feb. 2, 2025) covers bidding Toppling Dominoes, temperature of Toppling Dominoes, and 2D fork positions — none settle disjunctive-sum `PSPACE`-completeness.
   - `arXiv:2507.04717` (July 7, 2025, *A number game reconciliation*) uses a single Toppling Dominoes position only as an example of canonical forms / dyadics.
   - `arXiv:2007.03949v2` (*bipass*) mentions single-row Toppling Dominoes only in passing.
   - `Conjecture 37` / `Conjecture 38` / `aLRb` searches: `0` prior proofs found.

## Honest Coverage Gaps (re-check at Gate 3)

- `S2` returned `429` at `07:47Z` on all 3 searches (`Toppling conjectures`, `toppling dominoes PSPACE`, `Go endgames are PSPACE-hard`); retry `S2`/`OC` (Cambridge *GONC 4* book chapter has no individual Crossref article DOI in search results) at Gate 3!
- CrossRef (`429`), OpenAlex daily quota (`429`), and DBLP API (Anubis) were unavailable.
- Unpublished *CGTC V* / *Sprouts 2025* slide decks, *GONC 5*/*GONC 6* book chapters not indexed online, `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
