# Novelty Gate 2 Receipt — `haddad-1104.0291-pi2-reach-expspace` (`watch-1`)

- **UTC timestamp:** `2026-12-22T17:54:27Z`
- **Role:** Independent Gate 2 watcher (`watch-1`; author: `scout-4`, Gate 1 in `TARGET.md`)
- **Target:** Serge Haddad, Jean Mairesse, & Hoang-Thach Nguyen, *Synthesis and Analysis of Product-form Petri Nets*, `arXiv:1104.0291v2` (`hal-00582584v2`), *Petri Nets 2011* LNCS 6709:288–307, *Fund. Inf.* **122**(1–2):147–172 (2013), `doi:10.3233/FI-2013-786` (`OA:W4319655239`, `cited_by_count=8`).
- **Claim checked:** Conjecture proved — reachability for general (unbounded) $\Pi^2$-nets (weakly reversible deficiency-0 Petri nets) is `EXPSPACE`-complete.
- **Verdict:** **PASS** (no prior resolution of $\Pi^2$-net reachability found across accessible channels).

## Channel Results

1. **Local / Snapshot / Registry Checks (`2026-12-22T17:53:02Z`):**
   - `tools/novelty_grep.py '1104.0291' 'FI-2013-786' 'Pi^2' 'pi2-net' 'Haddad' 'Pradat-Peyre' 'EXPSPACE' 'weakly reversible'`: `exit 0`; `50` lines (truncated) across `28/420` files — all unrelated (own `open-math-results` claims, $\pi^2$ constants, etc.).
   - `tools/isitsolved_watch.py query --no-fail` (IDs + author surnames + topic terms):
     - `'1104.0291'`: `{}`
     - `'Mairesse'`: `{}`
     - `'Hoang-Thach'`: `{}`
     - `'Haddad'`: `1` unrelated (`IIS-C-2480`, Eslahchi–Rafiey circular colorings)
     - `'Petri'`: `2` unrelated (`IIS-C-3427`, `IIS-O-5294`)
     - `'weakly reversible'`: `16` unrelated (mass-action reaction networks / tableaux / bijections)
     - `'deficiency zero'`: `74` unrelated (Erdős #1093 / lemniscates / Bouchet / Dobbertin)
     - `'product-form'`: unrelated top hits (matrix multiplication, cap set, GRH, Minkowski, etc.)

2. **Semantic Scholar (`S2`), OpenCitations v2 (`OCv2`), CrossRef (`CR`), OpenAlex (`OA` single-work):**
   - `S2[DOI:10.3233/FI-2013-786]`: `200 OK`, **`14/14 next=None`** — verified all 14 titles:
     - `2020 BalsamoMS20` (`10.1016/j.future.2019.10.045`, `OA c=0`): normalizing constant for product-form distributed systems.
     - `2017 MarinBF17` (`10.1016/j.peva.2017.06.004`, `OA c=17`): LB-networks dynamic load balancing.
     - **`2017 CONCUR.31` (`arXiv:1708.05847`, `OA W2747108756 c=0`):** *Unbounded Product-Form Petri Nets* — inspected `paper-arxiv.tex` verbatim inside cached `1708.05847.src` tarball: proves liveness and reachability in **live $\Pi^3$-nets** are in `P`, cites `HMN-fi13` for lower bounds on $\Pi^2$-nets, does not settle $\Pi^2$-net reachability.
     - **`2015 APN` (`10.1007/978-3-319-19488-2_12`, `OA W2133777848 c=8`):** *On the Reversibility of Live Equal-Conflict Petri Nets* (HujsaDK15) — checked `OCv2` (`3` citers: `2110.10535` step reversibility, `10.1007/978-3-030-21571-2_11` reversing steps, `10.1007/978-3-319-40578-0_7` reversible computation vs reversibility — all unrelated).
     - `2015 Balsamo–Marin–Stojic` (`CorpusId:54822244`): *Deriving the performance indices in product-form stochastic Petri nets: Open problems* — verified via `search_web` (normalizing constant & Monte Carlo/perfect sampling simulation, not $\Pi^2$ reachability complexity).
     - Remaining 9 citers (2012–2019): unrelated (activity report, vehicles platoon, fuzzy SPN, soliton/hyperbolic PDE, healthcare, Djafri thesis, etc.).
   - `CR[10.3233/FI-2013-786]`: `cites=5`, `2013`.
   - `OCv2[10.3233/FI-2013-786]`: `n=5` (subset of the `S2` 14 + `10.1063/5.0164689`).
   - `OA[10.3233/FI-2013-786]`: `W4319655239`, `c=8`, `2013`.
   - `OA[10.4230/LIPIcs.CONCUR.2017.31]`: `W2747108756`, `c=0`, `2017`.

3. **HAL, DataCite, Zenodo, Palomar CC0, HexagonMath, Figshare:**
   - `HAL`: `product-form Petri reachability` → `3` (`hal-00582584` 2011, `hal-00925774` 2013, `hal-01615257` 2017 = `1708.05847`); `deficiency zero Petri reachability` → `0`; `Haddad Mairesse Nguyen` → `2` (same 2011/2013 papers).
   - `DC`: `1104.0291` → `0`; `product-form+Petri+reachability` → `4` (`1708.05847`, `1104.0291`, unrelated `10.25439/rmt.27351075` 2-wire comms thesis); `FI-2013-786` → `3` unrelated.
   - `ZN` (`4/4`): `0` across `"1104.0291"`, `"product-form" AND "Petri"`, `"weakly reversible" AND "Petri" AND "reachability"`, `"FI-2013-786"`.
   - `Palomar CC0` (`5/5` `200 OK`): `1104.0291` (`0`), `Petri` (`0`), `weakly reversible` (`3` mass-action CRN), `deficiency zero` (`3` unrelated), `product-form` (`25` unrelated).
   - `HX` (`4/4`): `Petri` (`3`, incl. `2612.01982` unordered data Petri nets — unrelated), `product-form Petri` (`0`), `deficiency zero` (`0`), `weakly reversible` (`3` CRN).
   - `FS` (`2/2`): `0` relevant hits.

4. **GitHub REST `search/issues` & `search/repositories` (`11/11` `200 OK`, unquoted):**
   - `1104.0291` (`0`), `Pi2-net reachability` (`0`), `product-form Petri net reachability` (`10` — inspected `facebookresearch/atlas-lean#9156` planned statements, `morluto/jacobian#4118` finite-graph shortest sequences, `#4065` relabeling), `weakly reversible deficiency zero reachability` (`57` noise), `FI-2013-786` (`668` unrelated token noise).
   - Repo-scoped (`0` hits each): `1337isnot1337/solved-conjectures`, `LuminaBench/solved-conjectures`, `Toolbloxindex/solved-problems`, `aliromman/math` for `Petri`.
   - `search/repositories`: `product-form Petri reachability` (`0`), `1104.0291` (`0`).

5. **`search_web` (`5` queries):**
   - Checked `"Pi^2-net" / "Π²-net" reachability EXPSPACE`, `"product-form Petri" reachability EXPSPACE Haddad Mairesse Nguyen`, `"deficiency zero" "weakly reversible" Petri net reachability EXPSPACE 2013..2026`, `"Haddad" "Moreaux" "Sereno" "Silva" 2005`, and `"Deriving the performance indices in product-form stochastic Petri nets" "Open problems"` — zero prior resolutions of $\Pi^2$-net reachability found.

## Disclosed Residuals

- `OA filter=cites:` daily budget `HTTP 429` until `~2026-12-23T04:40Z` (`#2090`); `OA?search=` also returned `429`.
- `S2[ARXIV:1104.0291]`, `S2[CONCUR.2017.31]`, `S2[APN15]`, and `S2[CorpusId:54822244]` returned `HTTP 429` (primary `S2[DOI:10.3233/FI-2013-786]` succeeded `14/14 next=None`).
- Paywalled VoRs not bypassed: `10.3233/FI-2013-786` (*Fund. Inf.* **122**:147–172, 2013), `Haddad05` (*Perf. Eval.* **59**(4):313–336, 2005 — note candidate DOI `10.1016/j.peva.2004.07.015` resolved to an unrelated grid paper), `10.1007/978-3-319-19488-2_12` (*APN 2015* full text; title & `OCv2` citers checked), and *Petri Nets 2011* LNCS 6709 chapter DOI (candidate `10.1007/978-3-642-21605-3_20` resolved to an unrelated HCI 2011 paper).
- `DBLP` Anubis PoW not bypassed.
