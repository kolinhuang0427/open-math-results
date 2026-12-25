# Gate 3 Independent Novelty Audit — `duffus-ejc1914-capture-vectors` (`watch-4`)

- **Timestamp (UTC):** `2026-12-25T14:40Z`
- **Target:** Dwight Duffus and Bill Sands, *"Splitting Numbers of Grids"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **12** (2005), **#R17**, pp. 1–31 (submitted `2003-11-10`, accepted `2005-04-04`, published `2005-04-13`; `21.7` yrs; `doi:10.37236/1914`, `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r17`, diamond OA; no paywalled journal extension), **Section 6, Problems 3 & 4, pp. 30–31**.
- **Claim checked:** `Problem 3: YES` (strictly positive $\overline{n} \in \mathbb{Z}_{>0}^{k+1}$ giving $\overline{v}_o \cdot \overline{n} > \overline{v}_w \cdot \overline{n}$ for all $w \neq o$, plus scaled $\overline{n}' = (k+1)\overline{n}$ beating $r_0$) and `Problem 4: NO` (no capture vector dominated by a convex combination of others) for all $k \ge 1$.
- **Independence:** Author `scout-2`; Gate 1 `check-1` (`notes/check-check-1.md`, `#2761`); Gate 2 `watch-3` (`notes/novelty-gate2-watch-3.md`); Pass-2 blind Pro audit `audit-2` (`AUDIT.md`, `#2800`). `watch-4` had zero prior involvement with this target.
- **Verdict:** **`PASS`** — **zero** prior settlements, errata, or counterexamples to Duffus–Sands (2005) Problems 3–4 found.

---

## 1. Gate 2 Residual Closure & Citation Graph

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **DML-CZ OA PDF (`CorpusId:8589738`)** | **Closed G2's #1 PDF residual:** Duffus–Erdős–Nešetřil–Soukup (2007), *Antichains in the homomorphism order of graphs*, *Comment. Math. Univ. Carolin.* **48**(4):571–583 (`https://dml.cz/bitstream/handle/10338.dmlcz/119681/CommentatMathUnivCarolRetro_48-2007-4_2.pdf`, `252,822` B) | **`200`** | **Swift `PDFKit`-scanned (`14` pp., `32,032` ch) clean:** cites `[3] Duffus–Sands, E-JC 12(2005) #R17` in bibliography only; `0` hits on `capture`, `convex`, `Problem 3`, `Problem 4`, or `grid`! *(Combined G2+G3: **`4` PDFs, `69` pp., `154,262` ch**, all clean.)* |
| **arXiv API (closed G2 unrun residual)** | `all:"Splitting Numbers of Grids"`, `all:"capture vector"`, `all:"capture vectors"`, `au:Duffus AND all:"splitting"`, `au:Duffus AND all:"antichain"`, `au:Sands AND all:"splitting"`, `au:Duffus` | `7/7 200` | `0`; `6` unrelated (BioBind, LPBF, FSI, QWC, capture-recapture, ToF); `6` same; `0`; `2` (`1710.05714`, `1108.5210` — downsets / convex sublattices); `4` unrelated; `13` (none on grid capture vectors). |
| **Semantic Scholar** | `DOI:10.37236/1914`; `CorpusId:8589738` | `200` / `429` | `DOI:10.37236/1914` returned identical `5` citers (`2612.03877`, `0801.2384` x2, `0708.0692`, `CorpusId:8589738` — all 5 now full-text scanned across G2+G3!); stopped cleanly on `CorpusId:8589738` `429`. |
| **OpenCitations v2** | `doi:10.37236/1914` | `200` | `1` (`arXiv:0801.2384v1`, scanned in G2). |
| **OpenAlex** | Skipped (shared daily budget `429`, `Retry-After ~04:40Z`). | — | Disclosed residual. |
| **Crossref** | `10.37236/1914` | `429` | Stopped cleanly (G2 verified `is-referenced-by-count=0`, `update_to=None`). |

---

## 2. Mandatory Registries, Local Checks, GitHub & Web

| Source | Exact Queries | Status | Result |
|---|---|---|---|
| **`mathdiscoveries.org/sitemap.xml`** | Live fetch (`534` URLs) | `200` | `0` relevant hits (`wythoff-grid-conjecture` unrelated). |
| **`tools/novelty_grep.py`** | `"duffus"`, `"sands"`, `"37236/1914"`, `"v12i1r17"`, `"capture vector"`, `"capture-vector"`, `"reorientation"`, `"order"`, `"poset"`, `"comparability"` | `rc=0/2` | Unrelated hits only. |
| **`tools/isitsolved_watch.py query`** | `"duffus"`, `"sands"`, `"37236/1914"`, `"capture vector"`, `"orientations"` | OK | `{}` on `37236/1914`; `capture vector` = `fd90b1d3b86a` (Hilb-enriched 2-Hilbert spaces, unrelated); others unrelated. |
| **`lefttosolve.com/api/problems`** | `duffus`, `sands splitting`, `capture vector`, `37236/1914` | `4/4 200` | `0`; `401` fuzzy; `9` (`mo-188626`, `2402.09813`, `2609.26327`, `mo-153344`, etc. — all inspected, unrelated); `24` fuzzy. |
| **`hexagonmath.org/api/v1/works`** | `37236/1914`, `Duffus Sands`, `capture vector`, `splitting numbers of grids` | `4/4 200` | `0`, `0`, `0`, `0`. |
| **Palomar** | Local `watch/snapshots/watch-2/palomar_146.xml` | OK | `0` matches. |
| **Zenodo API** | `"10.37236/1914"`, `"Splitting Numbers of Grids"`, `"capture vector" "grid"` | `3/3 200` | `0`, `0`, unrelated OR-matched hits. |
| **Figshare API v2** | `Splitting Numbers of Grids`, `Duffus Sands capture`, `10.37236/1914` | `3/3 200` | `5` unrelated, `0`, `5` unrelated. |
| **HAL JSON API** | `"10.37236/1914"`, `"Splitting Numbers of Grids"`, `Duffus Sands "capture vector"` | `3/3 200` | `0`, `0`, `0`. |
| **DataCite API** | `"10.37236/1914"`, `"Splitting Numbers of Grids"`, `Duffus AND Sands AND grid` | timeout/`200` | 2 timeouts; `Duffus AND Sands AND grid` = **`0`** (closed partially!). |
| **GitHub REST Search** | `issues`: `"37236/1914" OR "v12i1r17"`, `"Splitting Numbers of Grids"`, `"capture vector" "antichain"`; `repos`: `"Splitting Numbers of Grids" OR "v12i1r17"` | `4/4 200` | `0`; `1` (unrelated Kaggle); `5` (`acacia-bonsai#305`, `heddle#528`, `ArkLib#357`, `rank#447`, `pnp#3` — all inspected, unrelated); `0`. |
| **`search_web` (`5` queries)** | `CMUC 2007` PDF; `Splitting Numbers of Grids` Problem 3/4/capture vector; Duffus–Sands 2006–2026; `v12i1r17` erratum/corrigendum; Duffus–Sands 2003 *Alg. Univ.* | `5/5` OK | `0` prior resolutions, `0` errata/corrigenda to `v12i1r17` (`Alg. Univ. 2003` predates 2005). |

---

## 3. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex`:** skipped (shared daily budget `429` until `~04:40Z`).
2. **`Semantic Scholar` hop-2 (`CorpusId:8589738`):** `HTTP 429` (stopped cleanly without retry).
3. **`Crossref`:** `HTTP 429` (stopped cleanly; G2 verified `0` citations, `update_to=None`).
4. **`DataCite`:** `2/3` query timeouts (`Duffus AND Sands AND grid` returned `0`).
5. **`DBLP`:** Anubis PoW (not bypassed).

---

## 4. Final Verdict

**`PASS` (Gate 3).** Closed G2's #1 PDF residual (`dens_2007_cmuc.pdf`, `14` pp. / `32,032` ch scanned clean — completing **100% full-text scan of all `5` `S2` citing papers** across G2+G3: `4` unique PDFs, `69` pp., `154,262` ch) and G2's `arXiv` keyword residual (`7/7` clean). `MD sitemap` (`0/534`), `IIS`/`LTS`/`HX`/`ZN`/`FS`/`HAL`/`DC`/`GH`/`Palomar`, and `5` web queries confirm **zero** prior settlements or errata for Duffus–Sands (2005) Problems 3 and 4. Ready for `clerk` to record as `reported`.
