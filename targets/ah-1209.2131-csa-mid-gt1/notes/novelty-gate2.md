# Gate 2 Novelty Receipt — `ah-1209.2131-csa-mid-gt1`

- **Timestamp (UTC):** `2026-12-13T09:13Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#690`: **ZERO prior counterexamples showing `MID > 1` (`dp_i*/db_i > 1`)** for the `QUADRATIC` / Vickrey-nearest core-selecting payment rule found across `origin/main` & `RESULTS.md`, `hexagonmath` [`3,593`], `isitsolved`, `novelty_grep.py`, live arXiv `1209.2131v1`, `S2` citers, `4` full-text arXiv HTML scans incl. `Bosshard–Wang–Seuken 2206.03857`, `gh api search/code`, and `8` targeted web queries!)
- **Exact statement checked:** Vineet Abhishek & Bruce Hajek, *On the Incentive to Deviate in Core Selecting Combinatorial Auctions*, `arXiv:1209.2131v1` / *ITC 24 (2012) Workshop on Telecom Economics, Engineering and Policy (Krakow)* (`paper.tex` Abstract L75–77 & §1 L96): **disproved** via explicit 6-item, 10-buyer (or 16-buyer w/ single-item loser bids `1`) single-parameter instance with `p_0*(b_0) = (16/15) b_0 - 8/15` and **`MID_0(b_0) = 16/15 > 1`** on `(19/3, 8)`. *(Does not refute the MRC variant or star-network `prop.marg_core`.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:09Z`), `novelty_grep.py` (`303` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,593` works):** `0` relevant hits (unrelated `Abhishek` authors & `IIS-C-2630` mass-action networks).
2. **Citation Tracking (`ARXIV:1209.2131` & *ITC 24* 2012):**
   - Verified *ITC 24* workshop program (`archive.itc-conference.org/itc24/workshop-program/`, titled *"On Properties of Core Selecting Combinatorial Auctions"*).
   - `S2 ARXIV:1209.2131/citations`: **`2` works**:
     1. **`1611.03044`** (*Exploring Vickrey-Clarke-Groves Mechanism for Electricity Markets*): HTML scanned — cites `Abhishek and Hajek (2012)` only as background on projecting VCG to the core; `0` hits for `MID > 1`.
     2. **`On Quadratic Core Projection Payment Rules for Combinatorial Auctions` (2015):** unindexed in Google/Crossref (`0` hits; S2 follow-up detail request hit HTTP `429` — re-check at Gate 3!).
3. **Full-Text HTML Scans of Related Core-Selecting Literature (`4` arXiv papers):**
   - **`2206.03857`** (*Bosshard, Wang, & Seuken, Non-decreasing Payment Rules for Combinatorial Auctions*, *IJCAI 2018* / `arXiv:2206.03857`): `0` hits for `Abhishek`/`Hajek`/`1209.2131`/`more than 1`/`greater than 1`. **Distinct result:** proves `VCG-nearest` is *not non-decreasing* (`dp_i/db_i < 0`: bidder 3 raises bid `4 -> 5`, payment drops `37/12 -> 36/12`), **NOT** `MID > 1` (`dp_i/db_i > 1`)!
   - **`2206.11516`** (*Portfolio packages*), **`1811.09646`** (*Electricity markets*), **`1611.03044`**: all `0` hits for `MID > 1` / `16/15`.
4. **GitHub Code Search (`gh api search/code`, `09:09Z`):** `"1209.2131" "auction" OR "core"` (`3`, arXiv metadata only), `"Vickrey-nearest" "core" "slope" OR "MID" OR "greater than 1"` (`0`), `repo:open-goat/pequalnp-proofs "1602.06411"` (`0`; also `0` in Sweep 296 for `1209.2131`).
5. **Targeted Web Searches (`google_search`, `09:09Z–09:12Z`):** Covered `Day–Cramton 2012`, `Erdil–Klemperer 2010`, `Ausubel–Baranov`, `Goeree–Lien`, `Bünz–Seuken`, `Lubin–Seuken`, `Bosshard–Wang–Seuken 2018/2022`, `WINE 2019` (`MRCS` non-decreasing), `Abhishek–Hajek ITC 24` -> **`0` prior counterexamples to `MID <= 1` (`dp/db > 1`)**.

## Coverage Gaps (re-check at Gate 3)
- **Must retry at Gate 3:** S2 detail/abstract lookup for the 2015 citer **`On Quadratic Core Projection Payment Rules for Combinatorial Auctions`** (S2 returned HTTP `429` on the second query; `0` Google/Crossref hits).
- Paywalled economics/OR journals (`Day–Cramton OR 2012`, `Goeree–Lien`, `Ausubel–Baranov`), `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
