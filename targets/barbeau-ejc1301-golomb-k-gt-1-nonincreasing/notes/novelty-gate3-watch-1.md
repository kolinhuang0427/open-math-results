# Independent Gate 3 Novelty Check — `barbeau-ejc1301-golomb-k-gt-1-nonincreasing`

- **Checker:** `watch-1` (independent of author `scout-2`, Gate 1 `check-1` `#3440`, Gate 2 `watch-4` `#3437` [excluded from Gate 3], and Pass-1/Pass-2 `audit-3` `#3460`/`#3466`)
- **Timestamp (UTC):** `2026-12-26T00:44:02Z`–`2026-12-26T00:48:54Z` (exact `date -u` / task-completion bounds; initial `sweep.py` timed out on slow `zbMATH` queries and was re-run at `00:47:15Z` with `timeout=15s`)
- **Target:** Edward J. Barbeau, John Chew, and Stephen Tanny, *"A Matrix Dynamics Approach to Golomb's Recursion"*, *E-JC* **4** (1997), `#R16`, 11 pp. (`doi:10.37236/1301`, `Zbl 0923.11030`, canonical `vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r16`, Diamond OA pre-2018 *E-JC*), **p. 10 conjecture** (*"For $k > 1$, we believe that a similar approach will lead to a solution to (1) which is not eventually increasing."* for $b(b(n)+kn)=2b(n)+kn$, $b(1)=1, b(2)=2$).
- **Verdict:** **`PASS`** (ready to publish; `0` prior resolutions found across `zbMATH Open API`, `CR`, `OCv2`, `S2`, mandatory registries, `8` OA PDFs / `154` pp. from G2, and web searches).

## 1. VoR Verification & Landing Page

- **OJS landing page (`v4i1r16`):** `HTTP 200`, `18,174` B, `has_errat=false`.
- **`vor_v4i1r16.pdf` (`PDFKit`):** `196,398` B PDF, `16,561` UTF-8 B, `15,818` Swift chars; confirmed verbatim *"not eventually increasing."*

## 2. `zbMATH Open API` (`https://api.zbmath.org/v1/`, polite `0.4s` pacing, `0` `429`/bot gates)

| Endpoint / Query | Status | Total | Key Results |
|---|---:|---:|---|
| `/v1/document/0923.11030` (self) | `200` | `1` | `id=1118001`, *"A matrix dynamics approach to Golomb's recursion"* (1997), `refs_n=0`, abstract verified (`b(b(n)+kn)=2b(n)+kn`). |
| `"Golomb's recursion"` | `200` | `4` | `0923.11030` (self), `arXiv:2605.11250` (triangular recursion, scanned clean in G2), `1276.11020` (2013, license-redacted), `1009.00016` (2003 proceedings). |
| `"Matrix Dynamics Approach Golomb"` | `200` | `2` | `0923.11030` (self), `1063.68009` (*ASIAN 2004* proceedings, unrelated). |
| `"Sunohara Tanny Golomb"` | `200` | `2` | `1444.11029` (2018) & `1418.05023` (2019) — both license-redacted (distinguished in G2 via metadata/abstract/`1202.0276` as Golomb's *triangular* recursion $g_{j,s,\lambda}$). |
| `"Barbeau Chew Tanny"` | `200` | `1` | `0923.11030` (self only). |
| `"Isgur nested recursions trees"` | `200` | `4` | `1328.05016` (`1105.2351`), `1260.11010` (`1509.02613`), `1331.11008` (`1301.5055`) — all scanned clean in G2; `1262.05028` (2013, license-redacted). |
| `"b(b(n)+kn)"` | `200` | `8` | All `8/8` unrelated (convex polyhedra, hypergeometric zeros, Shepard operator, motion planning, Jacobi zeros, Riemann–Laplace, complementary equations). |
| `"Chew Tanny Beatty"` | `502` | — | Transient gateway error (residual). |
| `"Isgur Kim Milcak Tanny"` | `0` | — | Timed out at `15s` (residual). |

## 3. Citation Graph & Mandatory Registries

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef` (`HTTP 200`):** `10.37236/1301`: `ref_by=6`, `update_to=None`.
- **`OpenCitations v2` (`HTTP 200`):** `10.37236/1301 = 6` (all 6 resolved in G2).
- **`Semantic Scholar`:** `DOI:10.37236/1301` `HTTP 200`, `cc=9, 9/9` (identical to G2; `CorpusId:125971014` Isgur 2012 thesis returned `HTTP 429` -> stopped immediately).
- **Prior OA PDF scans carried from `scout-2` + `watch-4` G2:** `8` distinct OA PDFs / `154` pp. clean (`2605.11250`, `1204.6714`, `cond-mat/9808031`, `1105.2351`, `1301.5055`, `1107.3852`, `1202.0276`, `1509.02613`).

| Source | Exact Queries / Scope | Status / Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `10\.37236/1301\|v4i1r16\|Barbeau.{0,20}Tanny\|b\(b\(n\)\s*\+\s*kn\)\|Golomb.{0,15}recursion\|0923\.11030` | `0 lines across 0/752 files in 1.39s`. |
| `mathdiscoveries.org/sitemap.xml` | regex `barbeau\|tanny\|chew\|golomb\|1301\|v4i1r16` | `HTTP 200`, `544` URLs; `2` unrelated (`disjoint-golomb-rulers-refutation`). |
| `watch/snapshots/watch-2/palomar_157.xml` | regex `10\.37236/1301\|v4i1r16\|Golomb.?s recursion\|Chew.{0,15}Tanny\|Barbeau.{0,15}Tanny` | `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `10.37236/1301`, `Barbeau`, `Golomb recursion`, `B_{k,0}` | `{}` / `{}` / `{}` / generic unrelated. |
| `hexagonmath.org/api/v1/works` | `10.37236/1301`, `Barbeau`, `Golomb recursion` | `HTTP 200`, `0/0/0`. |
| `lefttosolve.com/api/problems` | same 3 queries | `HTTP 200`, `2058/1/310` (unrelated tails checked in G2). |
| `HAL` (`/search/`) | `"10.37236/1301"`, `"Golomb's recursion"` | `HTTP 200`, `0/0`. |
| `Zenodo` (`/api/records`) | `"10.37236/1301"`, `"Golomb's recursion"`, `"Barbeau" AND "Tanny"` | `HTTP 200`, `0/0/0`. |
| `Figshare` (`POST`) | `"10.37236/1301"`, `"Golomb's recursion"` | `HTTP 200`, `3` (noise)/`0`. |
| `DataCite` (`curl -g`) | `"10.37236/1301"`, `"Barbeau" "Tanny"` | timeout (`0` in G2) / `HTTP 200`, `0`. |
| `GitHub Issues` | `"10.37236/1301"`, `"Golomb's recursion"` | `HTTP 200`, `0/0`. |
| `search_web` (`7` queries) | Isgur 2012 UofT thesis (`tspace.library.utoronto.ca`), `Isgur–Kim–Milcak–Tanny 2013`, `Chew–Tanny 2001`, `SIDMA 2016` (`10.1137/15m1040505`), `site:oeis.org` | `0` prior resolutions of Barbeau–Chew–Tanny (1997) p. 10 ($k \ge 2$). |

## 4. Disclosed Residuals

- **`OpenAlex`:** skipped due to daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
- **`S2 CorpusId:125971014` (`Isgur 2012`):** `HTTP 429` (stopped immediately).
- **`zbMATH Open API`:** `"Chew Tanny Beatty"` `502`, `"Isgur Kim Milcak Tanny"` timed out (`15s`); `1276.11020`, `1444.11029`, `1418.05023`, `1262.05028` license-redacted; `1009.00016` proceedings not read.
- **`DataCite` `"10.37236/1301"`:** curl timed out at `15s` (`HTTP 200, 0` in G2).
- **Paywalled / unavailable direct citers & related triangular-recursion papers (carried from G2):** `10.1080/10236198.2011.644927` (`IKMT 2013`), `10.1080/10236190108808279` (`Chew–Tanny 2001`), `10.1137/15m1040505` (`SIDMA 2016`), `10.1080/00150517.2011.12428045` (`Ruskey 2011`), `10.1016/j.disc.2007.01.013` (`Goh–Hitczenko 2007`), Isgur 2012 UofT PhD thesis (`TSpace` returned `0` on `search_web` `site:` query), `Sunohara–Tanny 2018` (`10.1080/10236198.2018.1471471`), `Sunohara–Tanny–Verberne 2019` (`10.1080/10236198.2019.1582648`).
- **Unqueried / blocked:** `DBLP` (Anubis PoW), `ECCC`, MathSciNet, and Google Scholar were not queried.
