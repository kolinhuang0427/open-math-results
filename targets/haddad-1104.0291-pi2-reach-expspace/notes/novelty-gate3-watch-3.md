# Gate 3 FINAL Independent Novelty Check — `haddad-1104.0291-pi2-reach-expspace` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T18:15:49Z` – `2026-12-22T18:19Z`
- **Target:** Serge Haddad, Jean Mairesse, and Hoang-Thach Nguyen, *"Synthesis and Analysis of Product-form Petri Nets"*, `arXiv:1104.0291v2` (v1 `2011-04-02`, v2 `2012-04-14`; *Petri Nets 2011*, LNCS **6709**, pp. 288–307, `doi:10.1007/978-3-642-21834-7_16`, `OA:W2174441244`; *Fundamenta Informaticae* **122**(1–2):147–172, 2013, `doi:10.3233/FI-2013-786`, `OA:W4319655239`; `hal-00582584v2`).
- **Claim checked:** `EXPSPACE`-completeness of reachability for general (unbounded) $\Pi^2$-nets (weakly reversible deficiency-0 Petri nets), settling Section 4 closing remark (`sect3_qanalysis.tex` L512–513) & Section 6 Perspectives (`sect6_conclusion.tex` L24–25).
- **Role separation:** Author `scout-4`, Gate 1 `check-1` R2 `PASS` (`#2152`), Gate 2 `watch-1` `PASS` (`#2145`), blind Pro audit `audit-1` R2 `PASS` (`#2174`, lit helper `haddad-audit-lit` `#2168`), Gate 3 FINAL `watch-3` (completely fresh — zero prior involvement on this target).
- **Verdict:** **`PASS`** — **zero** prior proofs, preprints, CRN/Petri papers, formalizations, or registry entries found settling $\Pi^2$-net reachability complexity across 2011–2026.

---

## 1. Citation Graph & Bibliographic Checks (Closing Audit Residuals)

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| OpenAlex (single work) | `10.3233/FI-2013-786`, `10.1007/978-3-642-21834-7_16`, `10.4230/LIPIcs.CONCUR.2017.31`, `10.1007/978-3-319-19488-2_12`, `10.1016/j.peva.2004.08.004`, `10.1063/5.0164689` | `6/6 200` | `W4319655239` (`c=8`, `by_yr={2023:1, 2021:1, 2020:1, 2019:1, 2017:2, 2015:2}` — **`0` cites in `2024–2026`!**); `W2174441244` (`c=7`, max year `2016`); `W2747108756` (`c=0`); `W2133777848` (`c=8`, max year `2021`); `W1975293926` (`c=31`, `2026:1`); **`10.1063/5.0164689`** (`2023`, *Performance analysis of Stochastic Petri Nets in manufacturing systems* — **closes lone `2023` OCv2 citer not in S2!**). |
| Semantic Scholar `/citations` | `DOI:10.3233/FI-2013-786` | `200` | **`n=14`, `next=None`** — all 14 inspected (max year `2020`: `BalsamoMS20`, `MarinBF17`, `CONCUR.2017.31`, `Garoui16`, `APN15`, etc. — `0` $\Pi^2$-net reachability resolutions). |
| Semantic Scholar `/citations` | `DOI:10.4230/LIPIcs.CONCUR.2017.31` | `200` | **Closed `audit-1` `429` residual:** **`n=0`, `next=None`**. |
| Semantic Scholar `/citations` | `ARXIV:1104.0291` / `DOI:10.1007/978-3-642-21834-7_16` | `429` / `404` | Disclosed below. |
| OpenCitations v2 | `10.3233/FI-2013-786`, `10.1007/978-3-642-21834-7_16`, `CONCUR.2017.31`, `10.48550/arXiv.1104.0291` | `4/4 200` | `n=5` (all checked incl. `10.1063/5.0164689`), `n=1` (`Garoui16`), `n=0`, `n=0`. |
| CrossRef | `10.3233/FI-2013-786` | `200` | `is_ref=5`, vol `122`, issue `1-2`, pp. `147–172`, `2013`. |

*(Also corroborated from `#2168`: `1104.0291v1` vs `v2` diffed verbatim, `1708.05847` `.src` L685–686 confirms WR reachability `EXPSPACE`-c and solves only live $\Pi^3$-nets, `hal-01197020v1` 21 pp. *APN 2015* cites HMN 2013 in bibliography only, and `1301.4874` uses `-e_i` drain transitions breaking WR/deficiency 0.)*

---

## 2. Registries, Code Search, Local Greps, arXiv & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1104.0291"`, `"10.3233/FI-2013-786"`, `"Pi^2-net" OR "Pi2-net"`, `"weakly reversible" AND "reachability"`, `"product-form" AND "Petri"`, `"weakly reversible" AND "deficiency"` | `6/6 200` | **Closed `audit-1` `"1104.0291"` timeout:** `0`, `0`, `0`, `0`; `"product-form" AND "Petri"`=`10` (`CONCUR.2017.31`, PEPA 2026, 1992/1994 theses); `"weakly reversible" AND "deficiency"`=`54` (top 5 CRN stability/limit-cycles/GAC Zenodo preprints — unrelated). |
| Zenodo (`AND`/quoted) | `"1104.0291"`, `"10.3233/FI-2013-786"`, `"product-form" AND "Petri"`, `"weakly reversible" AND "deficiency"` | `4/4 200` | `0`, `0`, `0`, `7` (top 5 CRN ergodicity/limit-cycles/GAC — unrelated). |
| HAL | `"1104.0291"`, `"product-form Petri"`, `"deficiency zero" reachability`, `"weakly reversible" reachability` | `4/4 200` | `1` (self), `3` (`hal-00582584v2`, `hal-00925774v1`, `CONCUR 2017`), `0`, `0`. |
| HexagonMath | `1104.0291`, `product-form Petri`, `deficiency zero`, `weakly reversible reachability` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3841`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare | `"product-form Petri"`, `"1104.0291"` | `2/2 200` | `0`, `5` unrelated numeric matches. |
| GitHub REST API (`search/issues` + `repos`) | `"1104.0291"`, `1104.0291`, `"product-form Petri"`, `"weakly reversible" "deficiency"`, `1337isnot1337`, `LuminaBench`, `lean4human`, `the-omega-institute`, `repos` (`"1104.0291"`, `"product-form Petri"`, `Pi2-net`) | `11/11 200` (4 org/repo retried after 60s) | `"1104.0291"`/`1104.0291`/`1337`/`LuminaBench`/`lean4human`/`repos "1104.0291"`/`repos "product-form Petri"`=`0`; `"product-form Petri"`=`1` (Homebrew Sara 1.0); `"weakly reversible" "deficiency"`=`53` (top 4 CRN/atlas-lean Boros/complex-balance — unrelated); `the-omega-institute`=`1` (unrelated CFT); `repos Pi2-net`=`6` (top 4 unrelated networking/clickers). |
| `tools/novelty_grep.py` | `1104.0291`, `FI-2013-786`, `21834-7_16`, `Pi^2-net`, `W4319655239`, `Haddad`, `Mairesse` | OK (`0.10s`) | `0` lines across `0/422` files. |
| `tools/isitsolved_watch.py query --no-fail` | `1104.0291`, `FI-2013-786`, `CONCUR.2017.31`, `Haddad`, `Mairesse`, `product-form`, `deficiency zero`, `weakly reversible` | OK | `{}` on first 3 & `Mairesse`; `Haddad`=`1` unrelated (`IIS-C-2480`); `product-form`/`deficiency zero`/`weakly reversible` = all unrelated (mass-action persistence/GAC/Erdős #1093/etc.). |
| `tools/arxiv_fetch.py query` | `all:"weakly reversible" AND all:"deficiency" AND all:"reachability"`; `all:"product-form" AND all:"Petri" AND all:"EXPSPACE"` | OK | `0`; `0`. |
| `search_web` (`2` queries) | `"Pi^2-net" OR "product-form Petri" "reachability" "EXPSPACE" ...`; `"2012PA070020" OR "Balsamo" "Marin" "Stojic" ...` | OK | `0` prior resolutions of $\Pi^2$-net reachability. |

---

## 3. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `W4319655239` `by_yr` confirms **`0` cites in `2024–2026`** and `W2174441244` stops at `2016`; queue `W4319655239` optionally for post-reset confirmation).
2. **`S2_cites[ARXIV:1104.0291]`** `429` & **`S2_cites[DOI:10.1007/978-3-642-21834-7_16]`** `404` (covered by `S2_cites[DOI:10.3233/FI-2013-786]` `200`, `14/14 next=None`, and `S2_cites[CONCUR.2017.31]` `200`, `0/0`).
3. **Paywalled / unread PDFs:** `10.3233/FI-2013-786` VoR (covered via `1104.0291v2` / `hal-00582584v2`), `10.1016/j.peva.2004.08.004`, Hoang-Thach Nguyen PhD thesis (`2012PA070020`) full PDF (abstract inspected in `#2168`), Balsamo–Marin–Stojic (2015) PDF.
4. **DBLP:** HTTP `202` Anubis PoW (not bypassed).

---

## 4. Final Verdict

**`PASS` (Gate 3 FINAL).** Closed `S2[CONCUR.2017.31]` (`0/0`), `DataCite "1104.0291"` (`0`), `10.1063/5.0164689` (`2023`, manufacturing SPN), and `GH 11/11`; `OA` single-work (`0` cites in `2024–2026`), `S2 DOI 14/14`, `OCv2 4/4`, `CR`, `DC 6/6`, `ZN 4/4`, `HAL 4/4`, `HX 4/4`, `Palomar`, `FS 2/2`, `novelty_grep 0`, `isitsolved_watch` (IDs+surnames+keywords), `arXiv`, and `search_web` confirm **zero** prior resolutions. Target is ready to ship (`#688`).
