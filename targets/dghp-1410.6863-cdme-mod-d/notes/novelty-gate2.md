# Gate 2 Novelty Receipt — `dghp-1410.6863-cdme-mod-d`

- **Timestamp (UTC):** `2026-12-13T16:00Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1237`: **ZERO prior `FPT` or `W[1]`-hardness resolutions of `ℓ-CDME({ed})`, `ℓ-DME({ed})`, `ℓ-CDME({ea})`, or `ℓ-DME({ea})` for fixed `ℓ >= 3`** found across *FSTTCS 2014* [`OC=4`], *JCSS 2016* [`CR=4, OC=4`], `S2 ARXIV:1410.6863` [`9/9`], *CSR 2023* [`CR=30`] / `S2 2001.06867` [`74`], **`3/3` HTML scans**, **`3/3` 2025–2026 RSS XML checks**, untruncated `origin/main` & `RESULTS.md`, `novelty_grep.py` [`376` files], `hexagonmath` [`3,675`], `isitsolved`, live GH checks, and web search!)
- **Exact statement checked:** Konrad K. Dabrowski, Petr A. Golovach, Pim van 't Hof, & Daniël Paulusma, *Editing to Eulerian Graphs*, *FSTTCS 2014* (`LIPIcs 29:97–108`, `doi:10.4230/LIPIcs.FSTTCS.2014.97`) / *JCSS* **82**(2):213–228 (2016, `doi:10.1016/j.jcss.2015.10.003`), `arXiv:1410.6863` L1605–1639; generalized in Crespelle–Drange–Fomin–Golovach, *Comput. Sci. Rev.* **48**:100556 (2023), `arXiv:2001.06867v2` (`anonymization-degrees.tex` L169–180): **for every fixed integer `ℓ >= 3`, `ℓ-CDME({ed})`, `ℓ-DME({ed})`, `ℓ-CDME({ea})`, and `ℓ-DME({ea})` are all `NP`-complete and `W[1]`-hard parameterized by edit budget `k` on simple graphs**. *(Mixed `S = {ea, ed}` [incl. `3-CDME({ea, ed})`] and `W[1]`-membership explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `15:56Z`):** **`0`** in `origin/main:targets/`; **`0`** relevant in `origin/main:RESULTS.md` (`:10426` is Gutin–Jones–Wahlström `MCPP`).
2. **Snapshots & Feeds (`15:56Z–15:58Z`):** `novelty_grep.py` (`376` files: only Alexander Dabrowski unrelated papers), `isitsolved_watch.py` (`0` relevant), `hexagonmath/works.json` (`3,675` works: `0` relevant).
3. **Exhaustive Citation Tracking:**
   - `10.4230/LIPIcs.FSTTCS.2014.97` (*FSTTCS 2014*): `OC=4` (`CR`/`S2` `404` — identical 4 papers as *JCSS 2016*!).
   - `10.1016/j.jcss.2015.10.003` (*JCSS 2016*): `CR=4, OC=4` (`2025` straight-line parity, `2020` plane parity, `2017` planar exact degrees, `2023` `2001.06867` restating open!).
   - `S2 ARXIV:1410.6863`: **`9/9`** titles inspected (`0` `ℓ-CDME`/`ℓ-DME`).
   - `CR CSR23` (`10.1016/j.cosrev.2023.100556`): `30`; `S2 ARXIV:2001.06867`: **`74`** (`20` degree/mod/euler/parity-filtered titles inspected — `0` relevant!).
   - **Full-text HTML scanned (`3` highest-risk citers):** `1601.03174` (`80 KB`: `0` paper hits), `1905.06895` (`25 KB`: `0` paper hits), `2007.11863` (`93 KB`: `0` paper hits).
4. **Live GitHub Code & Issue/PR Searches (`15:57Z–15:58Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "1410.6863"`: **`0`**!
   - `"1410.6863" is:issue` / `is:pr`: **`0 / 0`**!
   - `"1410.6863"`: `126` (top 10: Paulusma `preprints.html`, `GDMC2024`, game/CSV noise).
   - `"CDME" "Eulerian"`: `203` (top 10: `1410.6863.tex` itself + adblock/LeetCode noise).
   - `"degree" "modulo" "edge deletion" "W[1]"`: `22` (top 10: **all 3 `2025–2026` `ehijano/rss_fetch` XML files inspected directly** -> `2511.00992` strong bimonoids, `2510.08185` Primal TW SETH, `2607.05698` commuting conductor, `2605.02610` Kruskal–Katona — 100% unrelated!).
5. **Web Search (`google_search`, `15:56Z`):** 4 queries covering `Editing to Eulerian Graphs modulo/CDME/W[1]`, `edge deletion/addition degree modulo FPT/W[1]-hard`, `1410.6863`, `divisible by connected edge deletion` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- Elsevier-paywalled *JCSS* **82** & *CSR* **48** final PDFs (vs. `1410.6863` & `2001.06867v2`), remaining non-top-10 hits of `126`/`203`/`22` GH code searches, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
