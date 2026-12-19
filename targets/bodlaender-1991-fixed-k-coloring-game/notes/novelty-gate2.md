# Gate 2 Novelty & Citation Verification Receipt — `bodlaender-1991-fixed-k-coloring-game`

- **Timestamp (UTC):** `2026-12-14T09:20Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (**`0` prior resolutions** of the uncolored fixed-$k$ proper vertex coloring game for any constant $k \ge 3$ across untruncated `origin/main:RESULTS.md` [`11,081` lines] & `targets/` [`1,907`], `454` snapshots [incl. `Okidoki9903/unsolved-science` `4,958/4,958` crossmatch & `1337`], `hexagonmath` [`3,885`], live `isitsolved`, **ALL `21/21` `S2` + ALL `14/14` `OC` citers of `CPSS 2020` (`10.1016/j.tcs.2020.03.022`)**, `OC Bodlaender 1991=115` [top 25 2020–2026 checked; 4 untitled DOIs resolved], `OC Koepke 2025=0`, `OC 2609.37796=0`, live `gh api`, and web search `2020–2026`! **Critical external dependency `Koepke 2025` verified peer-reviewed & exact match!**)
- **Exact statement checked:** Proper vertex coloring game (`Alice` starts, no precoloring, palette $\{1, \dots, k\}$) for **fixed constant $k$** not part of the input (`PSPACE`-complete for all fixed $k \ge 17$, with $\chi(G) = \omega(G) = k$; explicitly leaving $k \in \{3, \dots, 16\}$ open). Verbatim confirmed open Sept. 29, 2026 in `arXiv:2609.37796v1` L147–148 (`Structural_and_computational_aspects_of_majority_coloring_games.tex` read directly + PDF snippet): *"Moreover, the complexity is still unknown when the number of colors is not a part of the input to the problem."*

## Critical External Citation Verification (`Koepke 2025`)

- **Bibliographic record (verified live on `combinatorics.org/ojs/index.php/eljc/article/view/v32i4p41`):**
  - **Author:** Finn Koepke (single author)
  - **Title:** *"Solving Maker-Breaker Games on 5-Uniform Hypergraphs is PSPACE-Complete"*
  - **Venue:** *The Electronic Journal of Combinatorics*, **32**(4), `#P4.41` (**peer-reviewed**, published **`2025-11-14`**), `doi:10.37236/13920` (preprint `arXiv:2502.20271`).
- **Exact theorem verified from PDF (`arXiv:2502.20271`, `pdftotext`, p. 1 & p. 12):**
  - Hypergraph $(X, \mathcal{F})$: finite vertex set $X$, simple set family $\mathcal{F} \subseteq \mathcal{P}(X)$.
  - Play: **Maker-first** ($t = \mathfrak{m}$), alternating vertex claims; Maker wins iff she claims all vertices of some $F \in \mathcal{F}$, Breaker wins otherwise.
  - **Theorem 9** proves `PSPACE`-completeness for **rank 5**; **`Corollary 10`** (p. 12 — recommend citing `Corollary 10` explicitly in `PROOF.md`!) pads every edge of size $< 5$ to exact size `5` (via Rahman–Watson 2021 Cor. 17) with linear blowup, proving **`PSPACE`-completeness for exact `5`-uniform hypergraphs** with **zero** extra degree/disjointness/planarity hypotheses. Fully compatible with `PROOF.md`!

## Bibliographic Catch for `TARGET.md` (fix before push!)

- `Costa–Pessoa–Sampaio–Soares` (`doi:10.1016/j.tcs.2020.03.022`) is ***Theoretical Computer Science* 824–825:36–45 (2020)** (online Apr. 16, 2020), **not** `TCS 819:1–12` (`TARGET.md` L24)!

## Sources & Exact Queries Run (`2026-12-14T09:18Z–09:20Z`)

1. **Untruncated `origin/main` & `RESULTS.md` (`09:18Z`, `11,081` lines):** `coloring game|game chromatic|bodlaender.*1991|10\.37236/13920|koepke|2609\.37796|costa.*sampaio` = `7` orthogonal hits (impartial coloring games `1202.5762`, road coloring `1205.2174`, concave PoA `1507.08249`); `origin/main:targets/` (`1,907`): `0` overlap.
2. **Local Snapshots & Feeds (`09:19Z`):** `454` snapshots (`19` hits: `Okidoki9903` `MATH-10206` PRs `#3939` & `#1296` = degree bounds / Zhu monotonicity; `1337/zhu-coloring-game` & `IIS-C-4599` = Zhu monotonicity, NOT complexity; `hexagonmath` `3,885`: `2611.00872` greedy gap, `2611.00771` arboricity, `2612.00709` ZFC). `isitsolved`: `IIS-C-4599` (`zhu`), 3 unrelated reports, `0` on `game chromatic`/`2609.37796`/`2020.03.022`.
3. **Exhaustive Forward Citation Graphs (`09:19Z`, `200 OK`!):**
   - `CPSS 2020` (`10.1016/j.tcs.2020.03.022`): **`S2=21/21`**, **`OC=14/14`** — ALL inspected (`0` fixed-$k$ proper coloring game complexity resolutions; `Andres+ 2022/2023` uses initial partial coloring + orthogonal game; `Sales+ 2026` harmonious coloring game; `Figueiredo–dos Santos 2025` two-turn asymmetric; `Furtado+ 2026` complete multipartite; `Hollom 2023/2024` monotonicity / $\chi_g - \chi$; `Rahman–Watson 2023` 6-uniform Maker-Breaker; `Araujo+ 2024/2026` convexity / closed hull).
   - `Bodlaender 1991` (`10.1142/s0129054191000091`): `OC=115` (top 25 2020–2026 checked; 4 untitled DOIs resolved via web: `10.1016/j.disc.2026.115027` burning game, `10.1016/j.tcs.2023.114370` builder-blocker general position, `10.1007/s44425-025-00025-4` two-turn asymmetric, `10.1007/978-3-031-84128-6_9` Protti convexity/etc.).
   - `OC Koepke 2025` = `0`, `OC 2609.37796` = `0`.
4. **Live GitHub API (`09:19Z`):**
   - `Okidoki9903/unsolved-science`: `"coloring game" is:pr` = `5` (`#3939, #3612, #3691, #3692, #1296` — ALL `MATH-10206` Zhu monotonicity / degree bounds!), `"coloring game" is:issue` = `0`, `"game chromatic" is:pr` = `0`.
   - Global: `"coloring game" PSPACE is:pr` = `0`, `"2609.37796"` code = `19` (top 10 orthogonal: unfriendly partitions, game-grundy-gap, `2609.23803`, majority coloring Lean, CVs), `open-goat` = `0`, `1337` = `2` (Zhu monotonicity docs).
5. **Live Web Search (`google_search`, `09:18Z–09:19Z`):** `8` queries (`2020–2026`) — **`0`** prior resolutions of uncolored fixed-$k$ coloring game.

## Honest Coverage Gaps (re-check at Gate 3!)

- GitHub secondary search rate limit hit on 4 queries (`okidoki pr bodlaender`, `"game chromatic" PSPACE is:issue/is:pr`, `"coloring game" PSPACE is:issue`) — retry cleanly at Gate 3!
- `Bodlaender 1991` pre-2020 `OC` citers (`90` items) not checked individually (superseded by `CPSS 2020` and `arXiv:2609.37796v1` Sept. 29, 2026 verbatim open statement!).
- Paywalled `CPSS 2020` full PDF (abstract + secondary citations only), `10.1007/978-3-031-84128-6_9` chapter title snippet, CrossRef/OpenAlex (`429`), DBLP (Anubis), `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints.
