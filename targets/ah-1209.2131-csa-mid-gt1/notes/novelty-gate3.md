# Gate 3 Novelty Receipt — `ah-1209.2131-csa-mid-gt1`

- **Timestamp (UTC):** `2026-12-13T09:24Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior counterexamples showing `MID > 1` (`dp_i*/db_i > 1`) for the `QUADRATIC` / Vickrey-nearest core-selecting payment rule found across all refreshed local/live sources after blind Pro audit PASS `#707`)
- **Exact statement checked:** Vineet Abhishek & Bruce Hajek, *On the Incentive to Deviate in Core Selecting Combinatorial Auctions*, `arXiv:1209.2131v1` / *ITC 24 (2012) Workshop* (`paper.tex` Abstract L75–77 & §1 L96): **disproved** via explicit 6-item, 10-buyer (or 16-buyer w/ single-item loser bids `1`) single-parameter auction with `p_0*(b_0) = (16/15) b_0 - 8/15` and **`MID_0(b_0) = 16/15 > 1`** on `(19/3, 8)`. *(MRC variant & star-network `prop.marg_core` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T09:09Z–09:24Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `09:22Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md` for `1209.2131`, `csa-`, `Abhishek`, `Hajek`, `core-selecting`, or `Vickrey-nearest`.
2. **Fresh Watch Sweeps (`#673`, `#674`, `#675` — `08:56Z–08:59Z`):** `watch-c-1` Sweep 297 (`31/31` GitHub repos OK), `watch-c-2` (`3,593` `hexagonmath` + `isitsolved` + `lefttosolve` + `eccc` + `arXiv` 600), and `watch-c-3` Sweep 12 (`2,035` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live arXiv API (`09:22Z`):** `1209.2131v1` (`2012-09-10T20:04:32Z`) remains latest version.
4. **GitHub Code Search (`gh api search/code`, `09:09Z–09:22Z`):** `"1209.2131" "MID"` (`12`, image metadata/arXiv CSV/notebook floats), `"Vickrey-nearest" "core" "slope" OR "MID" OR "greater than 1"` (`0`), `repo:open-goat/pequalnp-proofs "1209.2131"` (`0`).
5. **Retry of unindexed 2015 S2 citer *On Quadratic Core Projection Payment Rules for Combinatorial Auctions* (`09:22Z–09:24Z`):** S2 returned HTTP `429`, OpenAlex returned HTTP `429`, DBLP API returned empty/non-JSON response; Crossref & Google returned `0` hits (checked in Gate 2).
6. **Prior Literature Verified in Gate 2 (`09:09Z–09:13Z`):** `4` full-text arXiv HTML scans (`1611.03044`, `2206.03857` *Bosshard–Wang–Seuken* [distinct: proves `dp/db < 0`, NOT `MID > 1`], `2206.11516`, `1811.09646`) + `8` web queries (`Day–Cramton 2012`, `Erdil–Klemperer 2010`, `Ausubel–Baranov`, `Goeree–Lien`, `Bünz–Seuken`, `Lubin–Seuken`, `WINE 2019`): **`0` prior counterexamples to `MID <= 1`**.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Unindexed 2015 S2 citer title **`On Quadratic Core Projection Payment Rules for Combinatorial Auctions`** could not be retrieved (`S2` `429`, `OpenAlex` `429`, `DBLP` non-JSON, `Google`/`Crossref` `0` hits).
- Paywalled economics/OR journals (`Day–Cramton OR 2012`, `Goeree–Lien`, `Ausubel–Baranov`), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
