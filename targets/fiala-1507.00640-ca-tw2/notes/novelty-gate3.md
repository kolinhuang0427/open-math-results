# Gate 3 Novelty Receipt — `fiala-1507.00640-ca-tw2`

- **Timestamp (UTC):** `2026-12-13T13:53Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of binary-weight `Channel Assignment` on treewidth-`2` / series-parallel graphs found across all refreshed local/live sources after blind Pro audit PASS `#1093`!)
- **Exact statement checked:** Colin McDiarmid & Bruce Reed, *Channel assignment on graphs of bounded treewidth*, *Discrete Math.* **273**(1–3):183–192 (2003, `doi:10.1016/s0012-365x(03)00236-x`); Jiří Fiala, Tomáš Gavenčiak, Dušan Knop, Martin Koutecký, & Jan Kratochvíl, *Fixed-Parameter Complexity of Distance Constrained Labeling and Uniform Channel Assignment Problems*, `arXiv:1507.00640v2` (Dec 3, 2015) / *COCOON 2016* / *DAM* **248**:46–55 (2018), §1.2 Problem 2: **binary-weight `Channel Assignment` (`|l(u) - l(v)| >= w(u, v)`, `l : V -> [0, λ]`) is weakly `NP`-complete even on simple connected `K_4`-minor-free series-parallel graphs (exact `tw = 2`)** (paired with standard `O(|V| λ^3)` unary `tw = 2` DP). *(Outerplanar binary `Channel Assignment` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T13:13Z–13:53Z`, `<45m` since G2, live refresh `<3m` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `13:51Z`):** `0` relevant hits (`:3174` is Valiant 1992 `lemma5_mcdiarmid`).
2. **Citation graph refresh (`13:51Z`):** `CR MR03` (`10.1016/s0012-365x(03)00236-x`) = **`16`**, `OC MR03` = **`17`**, `S2 MR03` = **`28`**; `CR DAM18` (`10.1016/j.dam.2017.02.010`) = **`8`**, `S2 DAM18` = **`13`** (all unchanged; ALL `28 + 12 + 13` S2 titles + `3/3` HTML scans [`2009.10502`, `2303.01290`, `1703.00544`] verified clean in Gate 2!).
3. **Live GitHub Issue/PR & Web-Indexed GitHub Search (`13:51Z–13:52Z`):**
   - `"1507.00640" is:issue` / `is:pr`: **`0 / 0`** (matching Sweep 304 `0/0`).
   - `site:github.com "channel assignment" "series-parallel" "NP-complete"`: only unrelated `gist.github.com/ankeshanand/3f3519bddc9b050b6916`.
   - `site:github.com "1507.00640" OR "channel assignment" "treewidth 2"`: **`0`**.
4. **Prior Gate 2 & Watch Checks (`12:55Z–13:18Z`):** `novelty_grep` `0/345` relevant, `isitsolved` `0`, `hexagonmath` `3,652` `0` relevant, web `0` (7 queries incl. `Škvarek` / `FGK`), `#1041/#1044/#1045` (`12:55Z` sweeps) `0` collisions.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- **`gh api search/code` secondary `429` (`retry in ~316s` at `13:51Z`):** the `25` raw API code hits for `"channel assignment" "series-parallel" "NP-complete"` flagged in `#1058` could not be listed directly via API before Gate 3 (checked via `site:github.com` web search + live `search/issues = 0/0` + Sweep 304 `31/31` repos instead — recommend re-running once cooldown expires!).
- Elsevier-paywalled *Discrete Math.* **273** & *DAM* **248** PDFs (vs. verbatim `1507.00640v2`), non-arXiv items among the `28+13` S2 citers (e.g., Škvarek 2010 bachelor's thesis, `2005` exact algorithm), `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
