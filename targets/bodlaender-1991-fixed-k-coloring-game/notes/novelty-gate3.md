# Gate 3 Novelty Receipt — `bodlaender-1991-fixed-k-coloring-game`

- **Timestamp (UTC):** `2026-12-14T10:00Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-2` `#1931` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-14T09:20Z`]: **all 4 Gate 2 GH secondary-rate-limit queries cleared with zero errors!** **`0` prior resolutions** of the uncolored fixed-$k$ proper vertex coloring game for any constant $k \ge 3$ across untruncated `origin/main:RESULTS.md` & `targets/` [`f435fbbe`], `CONTESTED.md` absent, `hexagonmath` [`3,885`], live `isitsolved`, **`Okidoki9903/unsolved-science`**, `OC` [`CPSS20=14`, `Koepke25=0`, `2609.37796=0`, zero delta] + `S2 CPSS20=21/21` [G2], and fresh web search `2025–2026`!)
- **Exact statement checked:** Proper vertex coloring game (`Alice` starts, zero precoloring, fixed constant palette size $k$ not part of the input): **`PSPACE`-complete for every fixed $k \ge 17$** (even with $\chi(G) = \omega(G) = k$; **$k \in \{3, \dots, 16\}$ explicitly left open**).

## Confirmed Primary Bibliographic Metadata (fixes for `RESULTS.md`!)

- **Bodlaender (1991):** Hans L. Bodlaender, *"On the complexity of some coloring games"*, *WG 1990*, ***LNCS* 484:30–40 (1991)** (**not** `LNCS 570`, which is *WG 1991*!) and journal version *Int. J. Found. Comput. Sci.* **2**(2):133–147 (1991), `doi:10.1142/S0129054191000091`.
- **Costa–Pessoa–Sampaio–Soares (2020):** ***Theoretical Computer Science* 824–825:36–45 (2020)** (**not** `TCS 819:1–12`!), `doi:10.1016/j.tcs.2020.03.022` (variable-$k$ `PSPACE`-complete).
- **Restated open (Sept. 29, 2026):** `arXiv:2609.37796v1`, L147–148 (*"Moreover, the complexity is still unknown when the number of colors is not a part of the input to the problem."*).
- **Peer-reviewed external dependency (`Koepke 2025`):** Finn Koepke, *"Solving Maker-Breaker Games on 5-Uniform Hypergraphs is PSPACE-Complete"*, ***The Electronic Journal of Combinatorics* 32(4), `#P4.41` (published `2025-11-14`)**, `doi:10.37236/13920` (`arXiv:2502.20271`, **`Corollary 10`**, p. 12: Maker-first exact `5`-uniform Maker-Breaker is `PSPACE`-complete, zero extra hypotheses).

## Fresh Gate 3 Checks Run (`2026-12-14T09:59Z–10:00Z`)

1. **Untruncated `origin/main` (`git fetch origin main`, `09:59Z`):** `RESULTS.md` = `0` relevant hits (`3` orthogonal entries: `1202.5762`, `1205.2174`, `1507.08249`); `targets/` = `0` overlap; `CONTESTED.md` absent.
2. **Local Feeds & Live `isitsolved` (`09:59Z`):** `hexagonmath` (`3,885`): `3` orthogonal (`2612.00709`, `2611.00872`, `2611.00771`); `isitsolved`: `IIS-C-4599` (Zhu monotonicity), unrelated reports, `0` on `game chromatic`/`2609.37796`.
3. **All 4 Gate 2 GH Rate-Limit Retries CLEARED (`09:59Z–10:00Z`, zero `403`s!):**
   - `repo:Okidoki9903/unsolved-science bodlaender is:pr` = **`0`** (Gate 2 also checked `5` `MATH-10206` Zhu/degree PRs, `0` issues, `0` `game chromatic` PRs).
   - `"game chromatic" PSPACE is:issue` = **`0`**, `"game chromatic" PSPACE is:pr` = **`0`**.
   - `"coloring game" PSPACE is:issue` = `2` unrelated (`CodingThrust/problem-reductions#572` GeneralizedHex, `StanleyLl0yd/morph-kem#208`).
4. **Refreshed `OC` (`200 OK`, `09:59Z`):** `CPSS20 = 14` (zero delta; all `21/21` `S2` + `14/14` `OC` checked in G2), `Koepke25 = 0`, `2609.37796 = 0`.
5. **Fresh Live Web Search (`google_search`, `09:59Z`):** `3` queries confirming `LNCS 484:30–40 (1991)` + `0` prior resolutions of uncolored fixed-$k$ coloring game (`2609.23803` is majority precoloring extension game; `2610.12508` is complete multipartite).

## Honest Coverage Gaps

- `Bodlaender 1991` pre-2020 `OC` citers (`90` items) not checked individually (superseded by `CPSS 2020` and `arXiv:2609.37796v1` Sept. 29, 2026 verbatim open statement).
- Paywalled `CPSS 2020` full PDF, `10.1007/978-3-031-84128-6_9` chapter snippet, CrossRef/OpenAlex (`429`), DBLP (Anubis), `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
