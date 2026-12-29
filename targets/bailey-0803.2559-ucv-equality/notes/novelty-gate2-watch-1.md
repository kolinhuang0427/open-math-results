# Novelty Gate 2 Receipt — `bailey-0803.2559-ucv-equality` (`watch-1`)

- **UTC timestamp:** `2026-12-22T20:34:16Z`
- **Role:** Independent Gate 2 watcher (`watch-1`; author: `scout-1`, Gate 1 in `TARGET.md`, awaiting `check-2` G1)
- **Target:** James Bailey, Guozhu Dong, & Anthony Widjaja To, *Logical Queries over Views: Decidability and Expressiveness*, `arXiv:0803.2559v1`, *ACM TOCL* **11**(2) Art. 9 (2010), `doi:10.1145/1656242.1656243`, `OA:W2004894395` (`cited_by_count=4`), §8 ll. 2455–2463.
- **Claim checked:** `YES` — decidability (and finite model property) for $\mathrm{UCV}^=$ (FO with equality over equality-free unary conjunctive views). No tight complexity upper bound claimed.
- **Verdict:** **PASS** (no prior decidability proof for $\mathrm{UCV}^=$ found across accessible channels).

## Channel Results

1. **Local / Snapshot / Registry Checks (`2026-12-22T20:33:22Z`):**
   - `tools/novelty_grep.py '0803.2559' '1656243' 'UCV' 'unary conjunctive' 'Bailey'`: `exit 0`; `11` unrelated lines across `8/432` files (`UCVSS`, `Bailey lemma`).
   - `tools/isitsolved_watch.py query --no-fail`: `'0803.2559'` (`{}`), `'UCV'` (`{}`), `'unary conjunctive'` (`{}`), `'Guozhu'` (`{}`), `'Widjaja'` (`{}`), `'Bailey'` (`5` unrelated: Andrews–Gordon, Johnson graph, $e+\pi$, Frankl DCC).

2. **OpenAlex (`OA` single-work), CrossRef (`CR`), OpenCitations v2 (`OCv2`), DataCite (`DC`):**
   - `OA[10.1145/1656242.1656243]` / `OA[0803.2559]`: `W2004894395`, `c=4`, `2010`, `by_yr=[2019:1, 2013:1]` (0 citations in `2020–2026`).
   - `CR[10.1145/1656242.1656243]`: `cites=0`, `2010-01`.
   - `OCv2[10.1145/1656242.1656243]`: `n=1` (`arXiv:1903.00728`, *Monadic Decomposability of Regular Relations*, 2019 — verified via `OA`).
   - `DC`: `0803.2559` (`0`), `1903.00728` (`0`), `1656243` (`3` unrelated), `unary+conjunctive+views` (`3`: `cs/0803.2559`, 1992 unrelated DL thesis `10.7282/t3d2226s`, 2018 film festival `10.7275/11930004.0`).

3. **Zenodo, HAL, Palomar CC0, HexagonMath, Figshare:**
   - `ZN`: `"0803.2559"` (`0`), `"unary conjunctive" AND "views"` (`0`), `"UCV" AND "equality"` (`2` inspected: unrelated agriculture/human-rights records `10897884`, `23324913`).
   - `HAL` (`2/2`): `0`.
   - `Palomar CC0` (`5/5` `200 OK`): `0` across `0803.2559`, `unary conjunctive`, `UCV`, `Guozhu`, `Widjaja`.
   - `HX` (`3/3` `200 OK`): `0`.
   - `FS` (`2/2`): `0` relevant (`3` unrelated for `0803.2559`).

4. **GitHub REST `search/issues` (`6/6` `200 OK`, unquoted):**
   - `0803.2559` (`0`), `unary conjunctive view` (`175`, top `3` = `facebookresearch/atlas-lean` roadmap PRs `#56707/#45020/#42344`).
   - Repo-scoped (`0` each): `1337isnot1337/solved-conjectures`, `LuminaBench/solved-conjectures`, `Toolbloxindex/solved-problems`, `aliromman/math` for `UCV`.

5. **`search_web` (`4` queries):**
   - Checked `"unary conjunctive views" "equality" decidable`, `"Logical Queries over Views: Decidability and Expressiveness"`, `"UCV" "equality" "finite model property" Bailey Dong To`, and `"unary conjunctive queries" first-order equality satisfiability decidable` — zero prior decidability proofs for $\mathrm{UCV}^=$ found.

## Disclosed Residuals

- `OA filter=cites:` daily budget `HTTP 429` until `~2026-12-23T04:40Z` (`#2090`); queue `OA:W2004894395` (`c=4`, `0` cites `2020–2026`) for post-reset confirmation.
- `S2` returned `HTTP 429` on both calls (`DOI:10.1145/1656242.1656243`, `ARXIV:0803.2559`; G1 previously inspected `4` `S2` citers: ten Cate–Segoufin 2011/2013 `UNFO` and Barceló et al. 2019 `1903.00728`).
- Full text of `1903.00728` not scanned (different topic: monadic decomposability of regular relations), paywalled *ACM TOCL* 2010 VoR not bypassed, and `DBLP` Anubis PoW not bypassed.
