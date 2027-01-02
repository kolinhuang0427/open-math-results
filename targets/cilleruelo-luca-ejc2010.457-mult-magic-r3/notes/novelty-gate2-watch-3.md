# Gate 2 Pre-Claim Novelty Receipt — `cilleruelo-luca-ejc2010.457` (Problem 3, `r = 3` only)

- **Checker:** `watch-3` (Gate 2; excluded from Gate 3 on this target)
- **UTC timestamp:** `2027-01-02T04:16:38Z`
- **Verdict:** **`G2_PASS`** (Problem 3, **`r = 3` ONLY**; Problems 1, 2, and Problem 3 for `r >= 4` remain open and out of scope)
- **OpenAlex credits used / remaining:** `oa_cr=1` (`1` credit for `W1862490784` citers; `1` DOI work lookup unbilled), `oa_rem=624`
- **Target directory touched:** none (`0` `mkdir targets/`)

## 1. Primary Source Verification (VoR PDF)

- **Paper:** Javier Cilleruelo & Florian Luca, *"On multiplicative magic squares"*, *Electron. J. Combin.* **17** (2010), `#N8`, `8` pp. (`doi:10.37236/457`; submitted Apr 22, 2008; accepted Jan 8, 2010; published Jan 14, 2010).
- **VoR PDF:** `scratch/b39/vor/ejc-2010-457-mult-magic.pdf` (`116,135` B, SHA-256 `04dbd0a6477616fb11a03fd3070b13d64fa08529ff4724ad44b6fc790809d76f`, `8` pp., `14,234` chars via macOS `swift` `PDFKit`).
- **Verbatim Problem 3 (p. 3, §1):** *"Find an asymptotic estimate for the number of multiplicative magic squares A of order r (for example when r = 3) having p(A) <= x."* (p. 1 explicitly defines *"We shall deal only with magic squares whose entries are distinct positive integers"* and writes $A = [A(i, j)]_{1 \le i,j \le r}$.)
- **License note (p. 1):** Pre-2018 *E-JC* publication; PDF p. 1 prints **no CC-BY badge** (disclose accurately if claimed; `combinatorics.org` article HTML returned `0` B).
- **Drafting note (ordered vs. modulo $D_4$):** State both the ordered matrix count $N_3(x) = \frac{1}{54\pi^4} x^{1/3} (\log x)^4 + O(x^{1/3}(\log x)^3)$ and the count modulo the $8$ dihedral symmetries $D_4$ ($\frac{1}{432\pi^4} x^{1/3}(\log x)^4 + O(x^{1/3}(\log x)^3)$). Note also that `1/54 pi^4` corresponds to $S(Y) = \frac{3}{2\pi^4} Y(\log Y)^4$ at $Y = x^{1/3}$.

## 2. Citation & Index Coverage

| Source | Identifier / Query | Result |
| --- | --- | --- |
| OpenAlex work & citers | `W1862490784` (`10.37236/457`) | `cited_by_count=1`, `1/1` retrieved (`1` credit) |
| CrossRef | `10.37236/457` | `cbc=0, updated-by=None, license=None` |
| OpenCitations v2 | `doi:10.37236/457` | `0` citations |
| Semantic Scholar | `DOI:10.37236/457` | `2/2` (`Barbero–Cerruti–Murru 2013` + `Heliyon 2022 e12046` / `PMC9853301`) |
| HAL | `"multiplicative magic square"` | `0` hits |
| Zenodo | `"multiplicative magic square"` | `0` hits |
| Figshare (`POST /v2/articles/search`) | `"multiplicative magic square"` | `5` unrelated hits |
| arXiv API (`tools/arxiv_fetch.py`) | `all:"multiplicative magic"` | `5` total (`1302.1163v1` & `2311.06326v1` scanned; other `3` unrelated physics/quantum/materials) |
| OEIS JSON & internal | `"multiplicative magic square"`, `A111029`, `A166113`, `A270305` | `10` sequences (`A111029`–`A111031`, `A113026`–`A113027`, `A114060`, `A126977`, `A194941`, `A232393`, `A124581`); `A111029` lists Boyer (2005) only, no asymptotic count |
| Local `novelty_grep.py` | `37236/457`, `Cilleruelo`, `multiplicative magic` | `0` relevant (`1` unrelated Entin `2612.04302` LCM conjecture hit) |
| Local `isitsolved_watch.py` | `multiplicative magic` | `0` relevant (`3` unrelated hits) |
| Local `RESULTS.md` / `../open-conjectures` / `eulersolve.org` | target terms | `0` / `0` / `200`, `0` hits |
| HexagonMath | API check | `200`, `2,581` B (no match) |
| `search_web` | `7` queries (Cilleruelo–Luca, asymptotic/`pi^4`/`log x`, `multimagie.com`, MathOverflow/MSE, OEIS, counting `3x3`, Borkovitz/`A111029`) | `0` preemptions surfaced |

## 3. Full-Text OA PDF Scans (macOS `swift` `PDFKit`) & Abstract Checks

| Document | SHA-256 (12) | Pages | Chars | Result |
| --- | --- | --- | --- | --- |
| Cilleruelo & Luca, *E-JC* 17 `#N8` (2010) VoR | `04dbd0a64776` | `8` | `14,234` | target VoR (`r=3` explicitly asked on p. 3) |
| Barbero, Cerruti & Murru, *Squaring the magic squares of order 4* (`arXiv:1302.1163v1`) | `1bb2a842a37c` | `11` | `17,428` | clean (counts normal `4x4` multiplicative magic squares = `4224` only; cites `[5]` Cilleruelo–Luca for `r=4` Hilbert basis) |
| Weisenberg, *Some Thoughts on the Search for 5x5 and 6x6 Additive-Multiplicative Magic Squares* (`arXiv:2311.06326v1`) | `7499a525a4a3` | `10` | `31,627` | clean (`0` keyword hits) |

- **Heliyon 2022 (`doi:10.1016/j.heliyon.2022.e12046`, `PMC9853301`):** Checked via EuropePMC metadata — *"Construction of a repetitive magic square with Ramanujan's number as its product"*, unrelated to `N_3(x)` asymptotics.

## 4. Residuals for Gate 3

- `combinatorics.org` HTML view page returned `0` B (no erratum notice visible in CrossRef/OA/web; Gate 3 should double-check *E-JC* Volume 17 errata page and `multimagie.com/English/Multiplicative.htm` directly).
- `Heliyon 2022` (`PMC9853301`) checked by title/EuropePMC only (not PDF-scanned).
- *E-JC* 2010 VoR prints no CC-BY badge (pre-2018 *E-JC* open-access note).
- Gate 3 should independently re-verify no 1990–2026 number-theory note (e.g., MathOverflow, AMM/Monthly, Crux, or *Integers* / *J. Integer Seq.* / *Res. Number Theory*) derived the asymptotic $N_3(x) \sim \frac{1}{54\pi^4} x^{1/3} (\log x)^4$.
