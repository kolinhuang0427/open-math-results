# Gate 3 Novelty Receipt — `bfk-1108.0064-planar-cover-w4`

- **Timestamp (UTC):** `2026-12-13T15:46Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of `PLANAR-COVER(W_4)` found across ALL refreshed local/live sources — **including untruncated `origin/main`, ALL `11/11` `WG11`/`arXiv` citers, `2603.03488` `2/2` + `105 KB` HTML scan, `15:28Z–15:34Z` watch sweeps, and zero-429 live GH code & issue checks (`0/0/0/0`)!** — after blind Pro audit PASS `#1227`!)
- **Exact statement checked:** Ondřej Bílka, Jozef Jirásek, Pavel Klavík, Martin Tancer, & Jan Volec, *On the Complexity of Planar Covering of Small Graphs*, *WG 2011* (`LNCS 6986:83–94`, `doi:10.1007/978-3-642-25870-1_9`) / `arXiv:1108.0064v1` (Jul 30, 2011), §1 Question 1 & §5 (`planar_covering.tex` L542–547): **`PLANAR-COVER(W_4)` is `NP`-complete** even on simple, connected, planar graphs of degree set `{3, 4}`, completing the affirmative answer to Kratochvíl's Question for all connected simple graphs on `<= 5` vertices that admit a planar cover. *(Larger wheels `W_k` for `k >= 5`, general `|V(H)| >= 6`, `#PLANAR-COVER(W_4)`, and regular planar covers explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T15:24Z–15:46Z`, `<25m` since G2, live refresh `<1m` old)

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `15:45Z`):** **`0`** in `origin/main:targets/` and **`0`** in `origin/main:RESULTS.md`.
2. **Complete Citation Graph Refresh (`15:45Z`, ALL `200 OK`!):**
   - `CR WG11` (`10.1007/978-3-642-25870-1_9`) = **`5`**, `OC WG11` = **`6`**, `S2 WG11` = **`11`**, `S2 ARXIV:1108.0064` = **`11`**, `S2 ARXIV:2603.03488` = **`2`** (all unchanged; ALL titles + `105 KB` HTML scan of `2603.03488` inspected clean in Gate 2!).
3. **Live GitHub Code & Issue/PR Searches (`15:45Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "1108.0064"`: **`0`**!
   - `"PLANAR-COVER" "W_4"`: **`0`**!
   - `"1108.0064" is:issue` / `is:pr`: **`0 / 0`**!
   - Gate 2 (`15:24Z–15:26Z`): `"PlanarCover" "wheel"` = `8/8` noise, `spartacus242/frontier-knowledge:Q-RES-CS-PNP-1-3.json` = random `n`-lifts of `K_4` (unrelated!), `novelty_grep` (`369` files) `0` relevant, `isitsolved` `0` relevant, `hexagonmath` (`3,671`) `0`, web `0`.
4. **Watch Sweeps (`#1217`, `#1219`, `#1220` — `15:28Z–15:34Z`):** `watch-d-1` Sweep 310 (`31/31` OK), `watch-d-2` (`3,675` `hexagonmath` works), `watch-d-3` Sweep 24 (`2,008` unique `WATCHLIST.md` URLs): **`0` collisions**.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Springer-paywalled *WG 2011* `LNCS 6986` final PDF (vs. verbatim `1108.0064v1`), non-arXiv items among the `11` S2 citers (*2017 Extension Properties*, *2021 Two-vertex Multigraphs*, *2022 List covering*), remaining non-top-10 hits of `"1108.0064"` (`202` hits), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
