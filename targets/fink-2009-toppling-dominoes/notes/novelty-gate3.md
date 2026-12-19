# Gate 3 Novelty Receipt — `fink-2009-toppling-dominoes`

- **Timestamp (UTC):** `2026-12-14T08:20Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-2` `#1703` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-14T07:49Z`]: **`0` prior resolutions** of disjunctive-sum outcome-class `PSPACE`-completeness for `{B, R}` (or `{B, R, G}`) `Toppling Dominoes` — and `0` prior proofs of *GONC 4* Conjectures 37 & 38 existence halves — across untruncated `origin/main:RESULTS.md` [`11,064` lines, `2ee76374`] & `targets/` [`1,906`], `436` snapshots [post-Sweep-319 `#1645`], `hexagonmath` [`3,879`, post-`#1702`], live `isitsolved`, **`Okidoki9903/unsolved-science` (full 4,958 PR+issue scan `#1697` + live `08:19Z–08:20Z` check)**, live zero-`429` `gh api`, `tools/arxiv_fetch.py` [G2], and fresh web search incl. *Sprouts 2026* & *GONC 6*!)
- **Exact statement checked:** Disjunctive-sum normal-play outcome-class complexity of pure `{B, R}` (hence `{B, R, G}`) `Toppling Dominoes` rows $R_1, \dots, R_m$ (restated open March 18, 2025 in Kyle Burke's Hartje Lecture, `kyleburke.info/presentations/2025-03-18-CombinatorialGameTheoryHartje.pdf`; Fink–Nowakowski–Siegel–Wolfe, *Toppling conjectures*, *Games of No Chance 4*, MSRI Vol. 63, pp. 65–76, 2015, `/tmp/gonc4_fink.pdf` Conjectures 37–38). *(Scope disclosures for `RESULTS.md`: proves `PSPACE`-completeness for Left-wins-first, Right-wins-first, Left-wins-second, Right-wins-second, and recognition of $\mathcal{L}$, $\mathcal{R}$, $\mathcal{N}$ — no separate Karp reduction isolating $\mathcal{P}$ vs non-$\mathcal{P}$; proves **existence halves** of Conjectures 37 & 38 [$a>b\ge c$], not uniqueness halves; fixes Wolfe 2002 p. 132 `(k, 2k) -> (3k, 4k)` bug.)*

## Fresh Gate 3 Checks Run (`2026-12-14T08:19Z–08:20Z`)

1. **Untruncated `origin/main:RESULTS.md` (`git fetch origin main`, `08:19Z`, `2ee76374`):** **`0`** hits (`toppling domino|fink.*nowakowski|gonc 4|131104-fink`).
2. **Live `isitsolved` API (`08:19Z`):** `"toppling dominoes"` = **`0`**, `"Toppling Conjectures"` = `1` (`47d90f941586`, sandpile toppling orders, orthogonal), `"aLRb"` = **`0`**.
3. **Zero-`429` Live `Okidoki9903/unsolved-science` + Global GitHub API (`08:19Z–08:20Z`):**
   - `repo:Okidoki9903/unsolved-science`: `"toppling" is:pr` = **`0`**, `"toppling" is:issue` = `3` (all inspected directly: `#4307` activated random walks, `#4686` & `#4690` comb-lattice sandpile — orthogonal!), `"domino" is:pr` = `1` (`#2914` closed `ARXP-30027` — orthogonal!). Confirmed by `watch-e-1`'s `4,958/4,958` PR+issue + `14,014/14,014` path scan (`#1697`).
   - Global: `"toppling dominoes" PSPACE` `is:pr`/`is:issue` = **`0/0`** (`howtowin.games` wiki only in G2).
4. **Fresh Live Web Search (`google_search`, `08:19Z`):** `3` queries (`"toppling dominoes" "PSPACE-complete" 2025 OR 2026`, `"Toppling Conjectures" "Fink" 2024..2026`, `"Games of No Chance 4" "Toppling" proof OR solved`) — **`0`** prior resolutions (*Sprouts 2026* covers Grid Slime Trail, Bagh-Chal, Misère quotients; *GONC 6* snippet shows Wythoff/octal/DUDE; *Conjoined games* mentions Toppling Dominoes only as an example).
5. **Prior Gate 2 + Feed Baselines (`07:49Z`–`08:16Z`):** `436` snapshots (`0` collisions), `hexagonmath` (`3,879`, `0` relevant), `tools/arxiv_fetch.py` (`3/3` + `5/5` orthogonal), `watch-e-1` Sweep 319 (`#1645`) & `watch-e-2` `08:15Z` (`#1702`) clean.

## Honest Coverage Gaps

- `S2` returned `429` again on both retry queries (`08:19Z`); CrossRef (`429`), OpenAlex shared-IP (`429`), and DBLP API (Anubis) were unavailable; *GONC 4* chapter has no individual article DOI surfaced in search results.
- Unpublished *CGTC V* / *Sprouts 2025–2026* slide decks, unindexed *GONC 5*/*GONC 6* chapters, `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
