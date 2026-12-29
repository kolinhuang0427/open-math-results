# Novelty Gate 2 Receipt — `hillar-0911.1393-bilinear-bp-bls` (`watch-1`)

- **UTC timestamp:** `2026-12-22T20:26:41Z`
- **Role:** Independent Gate 2 watcher (`watch-1`; author: `scout-3`, Gate 1 in `TARGET.md`, awaiting `check-1` G1)
- **Target:** Christopher J. Hillar & Lek-Heng Lim, *Most Tensor Problems Are NP-Hard*, `arXiv:0911.1393v5`, *J. ACM* **60**(6):45 (2013), `doi:10.1145/2512329`, `OA:W2079705627` (`cited_by_count=1547`), Conjectures 13.4 (`prob:BP`) and 13.5 (`prob:BLS`).
- **Claim checked:** `YES` to both Conjecture 13.4 (bilinear programming feasibility `prob:BP`, integer matrices/RHS, ordered real/complex reading) and Conjecture 13.5 (bilinear least squares `prob:BLS`, attained min, constant-gap $0$ vs $\ge 1/4$ and positive-opt gap $2$ vs $\ge 2+K^2/4$).
- **Verdict:** **PASS** (with prominent high-citation-count residual disclosed below: `0` prior resolutions of Conjectures 13.4 or 13.5 found across all accessible channels).

## Channel Results

1. **Local / Snapshot / Registry Checks (`2026-12-22T20:25:24Z` & `20:26:41Z`):**
   - `tools/novelty_grep.py '0911.1393' '2512320' 'Hillar' 'Lek-Heng' 'bilinear least squares' 'bilinear programming' 'prob:BP' 'prob:BLS'`: `exit 0`; `7` unrelated lines across `4/432` files (`Chillara`, `hillar-martin-del-campo-toric-complexity`).
   - Local `1337-solved-conjectures` snapshot grep (`watch/snapshots/watch-2/1337-solved-conjectures/*`): `0` matches for `0911.1393`, `Hillar`, `bilinear least`, `bilinear program`, `prob:BP`, `prob:BLS`.
   - `tools/isitsolved_watch.py query --no-fail`: `'0911.1393'` (`{}`), `'Hillar'` (`{}`), `'Lek-Heng'` (`{}`), `'bilinear least squares'` (`15` unrelated), `'bilinear programming'` (`6` unrelated), `'Most Tensor Problems'` (`19` unrelated).

2. **OpenAlex (`OA` single-work), CrossRef (`CR`), Semantic Scholar (`S2`):**
   - `OA[10.1145/2512329]` / `OA[0911.1393]`: `W2079705627`, `c=1547` (`2026:209, 2025:172, 2024:145, 2023:122, 2022:146`).
   - `CR[10.1145/2512329]`: `cites=866`, `2013-11`.
   - `S2[DOI:10.1145/2512329]`: `citationCount=1467` (metadata call succeeded; citation enumeration not run/exhausted — see residuals).

3. **Palomar CC0, HexagonMath, Zenodo, DataCite, HAL (closing G1 Palomar gap):**
   - `Palomar CC0` (`5/5` `200 OK`): `0911.1393` (`0`), `Hillar` (`0`), `bilinear programming` (`0`), `bilinear least squares` (`1` unrelated), `Most Tensor Problems` (`6` unrelated).
   - `HX` (`4/4` `200 OK`): `0` across `bilinear least squares`, `bilinear programming feasibility`, `0911.1393`, `Hillar Lim`.
   - `ZN` (`4/4` `200 OK`): `"bilinear least squares"` (`0`), `"0911.1393"` (`0`), `"Hillar" AND "Lim" AND "bilinear"` (`0`), `"bilinear programming" AND "NP-hard"` (`1`: unrelated pooling problem dive-and-fix).
   - `DC` (`3/3` `200 OK`): `"bilinear+least+squares"+NP-hard` (`0`), `Hillar+Lim+bilinear` (`0`), `2512329` (`1` unrelated CCDC).
   - `HAL` (`2/2` `200 OK`): `0`.

4. **GitHub REST `search/issues` (`7/7` `200 OK`):**
   - `repo:LuminaBench/solved-conjectures bilinear` (`0`), `repo:Toolbloxindex/solved-problems bilinear` (`0`), `repo:aliromman/math bilinear` (`0`), `repo:1337isnot1337/solved-conjectures 0911.1393` (`0`), `repo:Toolbloxindex/solved-problems 0911.1393` (`0`), `Hillar Lim bilinear` (`0`).
   - `repo:1337isnot1337/solved-conjectures bilinear`: `total=25` (local snapshot grep returned `0` matches for `0911.1393`/`Hillar`/`bilinear least`/`bilinear program`/`prob:BP`/`prob:BLS`; live title fetch hit `GH core 403` — disclosed below).

5. **`search_web` (`9` queries):**
   - Checked `"Bilinear least squares" "NP-hard" Hillar/Lim/approximate`, `"Bilinear programming feasibility" "NP-hard" Hillar/Lim/0911.1393`, `"Most Tensor Problems Are NP-Hard" "Conjecture 13.4" / "Conjecture 13.5"`, `"bilinear feasibility" "NP-hard" Ahmadi/Schaefer/Dey/Shitov 2020..2026`, `site:fsttcs.org.in` (confirmed slides merely list Conjs. 13.4 & 13.5 as open problems), `"Bilinear least squares" 0911.1393/2512329 inapproximable/resolved/proved`, `"Bilinear programming" Conjecture 13.4/13.5`, `"system of bilinear inequalities" NP-hard 3-SAT`, and `"0911.1393" bilinear resolved/settled 2014..2026` — zero prior proofs of Conjectures 13.4 or 13.5 found.

## Disclosed Residuals (HIGH-CITATION PAPER — RECHECK AT G3 / POST-`04:40Z`)

- **Large unenumerated citation graph:** `W2079705627` has **`1,547` OpenAlex / `1,467` S2 / `866` CR / `817` OCv2 citers** (incl. `209` in `2026`, `172` in `2025`). `OA filter=cites:` is `HTTP 429` until `~2026-12-23T04:40Z` (`#2090`); run a targeted `OA`/`S2` citation search (e.g., `filter=cites:W2079705627,search=bilinear` and `least squares`) at Gate 3 / after reset!
- `GH core` hit `HTTP 403: rate limit exceeded` before fetching the live titles of `1337isnot1337/solved-conjectures` (`25` `bilinear` issues) and `lizaixi01/paper-audit-desk#3781/#3816` (gist `/raw` returned `404`; G1 already inspected `#3781/#3816` and confirmed no proof).
- `Figshare` not re-queried in this G2 run (G1 reported `0` relevant hits).
- Paywalled *J. ACM* 2013 VoR and `DBLP` Anubis PoW were not bypassed.
