# Gate 2 Novelty Receipt — `fiala-1507.00640-ca-tw2`

- **Timestamp (UTC):** `2026-12-13T13:18Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1061`: **ZERO prior `NP`-completeness or `P`-time resolutions of binary-weight `Channel Assignment` on treewidth-`2` / series-parallel graphs** found across **McDiarmid–Reed *Discrete Math.* 273(1–3):183–192 (2003, `doi:10.1016/s0012-365x(03)00236-x`, `CR=16, OC=17, S2=28`)**, *COCOON 2016* (`10.1007/978-3-319-42634-1_6`, `CR=3, OC=4, S2=12`), ***DAM* 248:46–55 (2018, `doi:10.1016/j.dam.2017.02.010`, `CR=8, OC=12, S2=13`)**, `S2 ARXIV:1507.00640` (`12`), **`3/3` full-text arXiv HTML scans**, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,652`], `isitsolved`, `novelty_grep.py` [`345`], and web search!)
- **Exact statement checked:** Colin McDiarmid & Bruce Reed, *Channel assignment on graphs of bounded treewidth*, *Discrete Math.* **273**(1–3):183–192 (2003); Jiří Fiala, Tomáš Gavenčiak, Dušan Knop, Martin Koutecký, & Jan Kratochvíl, *Fixed-Parameter Complexity of Distance Constrained Labeling and Uniform Channel Assignment Problems*, `arXiv:1507.00640v2` (Dec 3, 2015) / *COCOON 2016* / *DAM* **248**:46–55 (2018), §1.2 Problem 2: **binary-weight `Channel Assignment` (`|l(u) - l(v)| >= w(u, v)`, `l : V -> [0, λ]`) is weakly `NP`-complete even on simple connected `2`-terminal series-parallel graphs (`tw = 2`)** (paired with standard `O(|V| λ^3)` unary-weight `tw = 2` DP). *(Outerplanar binary `Channel Assignment` explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`13:13Z`), `novelty_grep.py` (`345` files; only `sweep304` `0/0` log), `isitsolved_watch.py` (`0`), & `hexagonmath/works.json` (`3,652` works, only `2612.00774/5` binary heaps):** `0` relevant hits (`RESULTS.md:3174` is Valiant 1992 `lemma5_mcdiarmid`).
2. **Exhaustive Citation Tracking (ALL 4 identifiers — ALL `28 + 12 + 13` S2 titles inspected!):**
   - `10.1016/s0012-365x(03)00236-x` (*Discrete Math.* 2003, McDiarmid–Reed): `CR=16, OC=17, S2=28` (none resolve `tw=2` binary `Channel Assignment`; `2009` *TW vs VC*, `2015` *DAM*/*arXiv:1507.00640*, `2023` *Refugee Housing*, `2023` *heuristic BCMCP*).
   - `10.1007/978-3-319-42634-1_6` (*COCOON 2016*): `CR=3, OC=4, S2=12` (identical to `S2 ARXIV:1507.00640 = 12`).
   - `10.1016/j.dam.2017.02.010` (*DAM* **248**:46–55, 2018): `CR=8, OC=12, S2=13` (mostly `n`-fold/path-like IP and `nd`/`L(p,1)`).
   - **Full-text HTML scanned (`3` high-risk citers):** `2009.10502` (`63 KB`), `2303.01290` (`48 KB`), `1703.00544` (`139 KB`) — bibliography references only (`0` `tw = 2` `Channel Assignment` results).
3. **Web Search (`google_search`, `13:13Z–13:15Z`):** 7 queries covering `channel assignment series-parallel/treewidth 2 weakly NP-complete/PARTITION/subset sum`, `McDiarmid Reed`, `Škvarek`, `Fiala Golovach Kratochvíl`, `1507.00640` -> `0` prior resolutions (`1507.00640v2` confirms open; Škvarek 2010 bachelor's thesis gives only partial/constant-$\lambda$ results).

## Coverage Gaps (re-check at Gate 3!)
- **`gh api search/code` returned secondary `429` (`retry in ~959s` at `13:15Z`):** **MUST** inspect the `25` hits for `"channel assignment" "series-parallel" "NP-complete"` (flagged in `#1058`), plus `"1507.00640"`, `"channel assignment" "treewidth 2"`, and `repo:open-goat/pequalnp-proofs "1507.00640"` at Gate 3 once cooldown clears! (`watch-c-1` Sweep 304 already verified live `search/issues = 0/0` on `1507.00640`.)
- Elsevier-paywalled *Discrete Math.* **273** & *DAM* **248** final PDFs (vs. verbatim `1507.00640v2`), non-arXiv items among the `28+13` S2 citers (e.g., Škvarek 2010 bachelor's thesis, `2005` *An exact algorithm for the channel assignment problem*, `2009` Fiala–Golovach–Kratochvíl), `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
