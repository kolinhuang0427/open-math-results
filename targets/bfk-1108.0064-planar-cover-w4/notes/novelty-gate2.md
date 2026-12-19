# Gate 2 Novelty Receipt — `bfk-1108.0064-planar-cover-w4`

- **Timestamp (UTC):** `2026-12-13T15:26Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1204`: **ZERO prior `NP`-completeness or `P`-time resolutions of `PLANAR-COVER(W_4)`** found across *WG 2011* `10.1007/978-3-642-25870-1_9` [`CR=5, OC=6, S2=11`], `S2 ARXIV:1108.0064` [`11/11` identical], **`S2 ARXIV:2603.03488` [`2/2`] + full `105 KB` HTML scan [`0`]**, untruncated `origin/main` & `RESULTS.md`, `novelty_grep.py` [`369` files, `0` relevant], `isitsolved`, `hexagonmath` [`3,671`], **live zero-429 GH code & issue checks (`0/0/0/0`)**, `spartacus242/frontier-knowledge`, and web search!)
- **Exact statement checked:** Ondřej Bílka, Jozef Jirásek, Pavel Klavík, Martin Tancer, & Jan Volec, *On the Complexity of Planar Covering of Small Graphs*, *WG 2011* (`LNCS 6986:83–94`, `doi:10.1007/978-3-642-25870-1_9`) / `arXiv:1108.0064v1` (Jul 30, 2011), §1 Question 1 & §5 (`planar_covering.tex` L542–547): **`PLANAR-COVER(W_4)` is `NP`-complete** even on simple, connected, planar graphs of degree set `{3, 4}`, completing the affirmative answer to Kratochvíl's Question for all connected simple graphs on `<= 5` vertices. *(Larger wheels `W_k` for `k >= 5`, general `|V(H)| >= 6`, `#PLANAR-COVER(W_4)`, and regular planar covers explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `15:24Z`):** **`0`** in `origin/main:targets/` and **`0`** in `origin/main:RESULTS.md`.
2. **Snapshots & Feeds (`15:24Z–15:26Z`):** `novelty_grep.py` (`369` files: only Sweeps `306–309` `0/0` logs + Negami's conjecture), `isitsolved_watch.py` (`0` relevant), `hexagonmath/works.json` (`3,671` works: `0`).
3. **Exhaustive Citation Tracking (ALL 3 identifiers — `200 OK`!):**
   - `10.1007/978-3-642-25870-1_9` (*WG 2011*): `CR=5, OC=6, S2=11`.
   - `S2 ARXIV:1108.0064`: **`11`** (exact same `11` papers, `2014–2025`: `2509.06841`, `2507.00564`, `2502.20151`, `2204.04280`, `2103.15214`, `1609.03013`, `1503.06556`, `1402.3774`, plus 3 theses — **`0` resolving `PLANAR-COVER(W_4)`**!).
   - `S2 ARXIV:2603.03488` (*Planar Graph Orientation Frameworks*, MIT Hardness Group, Mar 2026): **`2/2`** citers (`2611.31145`, `2603.09958`) + **full `105 KB` HTML scan**: **`0` hits** for `planar cover` / `W_4` / `wheel` / `1108.0064` / `Kratochvíl`.
4. **Live GitHub Code & Issue/PR Searches (`15:24Z–15:26Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "1108.0064"`: **`0`**!
   - `"PLANAR-COVER" "W_4"`: **`0`**!
   - `"PlanarCover" "wheel"`: `8` (ALL 8 inspected: `kentron`, `moblocks`, `DEEPLEARNING`, `EVEngine` x3, `chicago-evidence`, `testVertexCover.cpp` — 100% noise!).
   - `"1108.0064" is:issue` / `is:pr`: **`0 / 0`**!
   - `"1108.0064"`: `202` (top 10 inspected; `spartacus242/frontier-knowledge:Q-RES-CS-PNP-1-3.json` inspected directly -> random `n`-lifts of `K_4`, unrelated!).
5. **Web Search (`google_search`, `15:24Z`):** 4 queries covering `planar cover/PLANAR-COVER/PlanarCover W_4/wheel NP-complete`, `1108.0064`, `Kratochvíl 5 vertices`, `2603.03488` -> `0` prior resolutions (`opal.latrobe.edu.au` Nov 2025 thesis confirms graph-cover background only).

## Coverage Gaps (re-check at Gate 3)
- Springer-paywalled *WG 2011* `LNCS 6986` final PDF (vs. verbatim `1108.0064v1`), non-arXiv items among the `11` S2 citers (*2017 Extension Properties*, *2021 Two-vertex Multigraphs*, *2022 List covering*), remaining non-top-10 items of `"1108.0064"` (`202` hits), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
