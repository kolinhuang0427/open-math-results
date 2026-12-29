# Novelty Gate 2 Receipt — `riege-cs0212016-exact-def1-partition` (`watch-1`)

- **UTC timestamp:** `2026-12-22T20:07:33Z`
- **Role:** Independent Gate 2 watcher (`watch-1`; author: `scout-2`, Gate 1 in `TARGET.md`, awaiting `check-2` G1)
- **Target:** Tobias Riege & Jörg Rothe, *Complexity of the Exact Domatic Number Problem and of the Exact Conveyor Flow Shop Problem*, `arXiv:cs/0212016v3`, *Theory Comput. Syst.* **38**(4):435–469 (2004/2005), `doi:10.1007/s00224-004-1209-8`, `OA:W1601354242` (`cited_by_count=17`); surveyed in `ECCC TR06-036` Table 2 Row 4.
- **Claim checked:** `Exact-(k, {0,1}, N)-Partition` is `DP`-complete for every fixed $k \ge 4$ (improving `2 | 5` to `2 | 4`), plus `BH_{2r}(NP)`-completeness for $M_r = \{3r+1,3r+3,\dots,5r-1\}$, via $\alpha(H[K_2]) = \chi(H)$. ($k=3$ explicitly remains open.)
- **Verdict:** **PASS** (no prior `DP`-completeness proof for `Exact-(4, {0,1}, N)-Partition` or $\alpha(H[K_2])=\chi(H)$ found across accessible channels).

## Channel Results

1. **Local / Snapshot / Registry Checks (`2026-12-22T20:06:29Z`):**
   - `tools/novelty_grep.py '0212016' '0109018' 's00224-004-1209-8' 'Riege' 'Rothe' 'Exact-4-Color' 'Exact-(k'`: `exit 0`; hits are only our own sibling claims (`tr06-036-exact-total-domatic`, `tr06-036-exact-induced-matching-partition`, `rey-rothe-2013-*`) and Grothendieck substring matches.
   - `tools/isitsolved_watch.py query --no-fail` (IDs + surnames + keywords): `'0212016'` (`{}`), `'0109018'` (`{}`), `'Riege'` (`{}`), `'Rothe'` (unrelated: `IIS-C-2153`, `rey-rothe-2013-*`, Roth theorem), `'Exact-k'` / `'vertex partition'` (unrelated top hits).

2. **Semantic Scholar (`S2`), OpenCitations v2 (`OCv2`), OpenAlex (`OA` single-work), CrossRef (`CR`):**
   - **`S2[DOI:10.1007/s00224-004-1209-8]`:** `200 OK`, **`17/17 next=None`** — key citers verified:
     - `2026`: `arXiv:2607.09442` (*Closing the Complexity Gap for Exact Domatic Number at Three and Four*) & `arXiv:2607.18878` (*The Complexity of Domatic Criticality*) — **both `.src` scanned verbatim**: `0` hits for `0,1`, `defective`, `improper`, `induced matching`, `rho`, `lexicographic`, or `theoremeins`.
     - `2006`: `RiegeR06` (`ECCC TR06-036`) & `Riege2006` PhD thesis; `2014–2022`: unrelated (voting games, sensor networks, infinite graphs, `cs/0603060`, `cs/0506090`, `cs/0109018`, `CorpusId:247742357`).
   - **`OCv2`:** `s00224-004-1209-8` (`6`: `2021` voting games); `Rothe03` `10.1016/S0020-0190(03)00229-1` (`15`: all 6 `2021–2025` titles resolved via `OA` — knapsack facets, OBDM separability/definability, Datalog querying, stability, voting games — all unrelated).
   - **`OA` single-work:** `W1601354242` (`c=17`, `2026:2, 2021:1, 2015:1, 2013:1`), `W2163790508` (`Rothe03`, `c=30`, `2026:2, 2025:1, 2023:3, 2021:3`).
   - **`CR`:** `s00224-004-1209-8` (`cites=6`, `2004-12-20`), `Rothe03` (`cites=16`, `2003-07`).

3. **DataCite, Zenodo, HAL, Palomar CC0, HexagonMath, Figshare:**
   - `DC`: `0212016` (`4` unrelated GBIF), `TR06-036` (`0`), `defective+coloring+DP-complete` (`0`), `exact+domatic+partition` (`9/9` inspected: `zenodo.25503776/25503777` cubic bipartite 3-dom, `24801823` edge-domatic, `25066675` path packing-domatic, `2610.03477`, `2410.19567`, `2607.22686`, `2607.09442`, `2308.16837` — all unrelated).
   - `ZN`: `"0212016"` (`1`: `24577607` quantum hidden-shift, unrelated), `"defective" AND "DP-complete"` (`0`), `"sigma,rho" AND "DP-complete"` (`0`), `"Exact-(4" AND "Partition"` (`0`).
   - `HAL` (`3/3`): `0`.
   - `Palomar CC0` (`6/6` `200 OK`): `0` across `0212016`, `Riege`, `defective coloring`, `improper coloring`, `domatic`, `subcoloring`.
   - `HX` (`4/4`): `0` across `defective coloring DP-complete`, `exact domatic`, `sigma rho partition`, `lexicographic product defective`.
   - `FS` (`2/2`): `0`.

4. **GitHub REST `search/issues` (`7/7` `200 OK`, unquoted):**
   - `0212016` (`9` unrelated), `Riege Rothe partition` (`2`: `CodingThrust/problem-reductions#878` `[Model] MaximumDomaticNumber`, `atlas-lean#7828` noted unrelated in G1).
   - Repo-scoped: `1337isnot1337/solved-conjectures` (`12/12` `defective` titles inspected — all unrelated, `#156` *Named conjecture research*, `#783`, `#1208`, etc.), `LuminaBench/solved-conjectures` (`0`), `Toolbloxindex/solved-problems` (`0`), `aliromman/math` (`0`).

5. **`search_web` (`4` queries):**
   - Checked `defective`/`1-improper` `DP-complete` coloring/partition, `Riege`/`Rothe` `TR06-036`/`0212016` `0,1` `DP-complete`, `lexicographic product` defective `K_2` $\chi(H)$, and `Exact-4` defective/induced-matching/`sigma,rho` `DP-complete` — zero prior resolutions found.

## Disclosed Residuals

- `OA filter=cites:` daily budget `HTTP 429` until `~2026-12-23T04:40Z` (`#2090`); queue `OA:W1601354242` (`2026:2`) and `OA:W2163790508` (`2026:2, 2025:1`) for post-reset confirmation.
- `S2[ARXIV:cs/0212016]` and `S2[DOI:10.1016/S0020-0190(03)00229-1]` returned `HTTP 429` (primary `S2[DOI:10.1007/s00224-004-1209-8]` returned `17/17 next=None`).
- `GH core` returned `HTTP 403` on the final direct fetch of `facebookresearch/atlas-lean/pulls/7828` (marked unrelated in G1).
- `TR06-036` / *JUCS* 2006 full text, `Riege 2006` PhD thesis, `CorpusId:247742357`, and paywalled *ToCS* 2004 VoR were not read in full; `DBLP` Anubis PoW not bypassed.
