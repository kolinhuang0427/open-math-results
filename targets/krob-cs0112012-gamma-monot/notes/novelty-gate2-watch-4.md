# Gate 2 Novelty Audit — `targets/krob-cs0112012-gamma-monot/`

- **Auditor:** `watch-4` (independent of author `scout-3` and G1 checker `check-3`; `watch-4` **excluded from Gate 3** on this target)
- **UTC timestamp:** `2026-12-23T00:37:39Z`
- **Verdict:** **`PASS`** (zero prior disproofs, resolutions, or published counterexamples found for the $\gamma_{\mathbb{M}}$ monotonicity conjecture)

## 1. Primary Source Verification

- **Cached eprint:** `tools/.arxiv_cache/eprint/cs_0112012.src` (`47,814` bytes, `SHA-256: 388d04bc9f30dbf467728ea027b00977a0e64f71e2f1afbd16f539dd9594916e`) — matches `TARGET.md`.
- **Tar member:** `average.tex` (`2,450` lines), **lines `1121–1131`** verbatim:
  > Consider two dependence graphs $(\Sigma,D_1)$ and $(\Sigma,D_2)$ with $D_1\subset D_2$. The intuition is that $\M(\Sigma,D_1)$ should be `more parallel' than $\M(\Sigma,D_2)$. In accordance with this intuition, it is elementary to prove that $\lambda_{*}(\Sigma,D_1)\leq \lambda_{*}(\Sigma,D_2)$. However, the corresponding inequalities do not hold for $\lambda_{\M}$ and $\lambda_{\mathrm{cf}}$. Consider for instance the trace monoids over three or four letters whose average heights are given in section \ref{se-234}. This raises some interesting issues on how to interpret these quantities. On the other hand, we conjecture that the inequality $\gamma_{\M}(\Sigma,D_1)^{-1}\leq \gamma_{\M}(\Sigma,D_2)^{-1}$ is satisfied.
- Note: `TARGET.md` metadata/statement match `average.tex:1121–1131` accurately; no duplicate `.src` file is present inside `targets/krob-cs0112012-gamma-monot/`.

## 2. Citation Graph & Primary-Source Closure (Closes Gate 1 `S2 429` Gap)

### OpenAlex single-work lookups (`200`)
- `doi:10.1016/S0012-365X(03)00233-4` → **`W2041479579`** (*Discrete Math.* 273:131–162, 2003), `cited_by_count=35` (`2026:5, 2025:3, 2024:1, 2023:1, 2022:3, 2021:2, 2019:1, 2017:3, 2016:1, 2015:4, 2014:1, 2013:1`).
- `doi:10.1007/3-540-45841-7_39` → **`W1529751237`** (*STACS 2002*), `cited_by_count=7` (`2022:1, 2021:1, 2020:1, 2017:1, 2013:1`).
- `OA filter=cites:` **residual:** daily `429` cap (expected reset `~2026-12-23T04:40Z`).

### Semantic Scholar (`200`, all `next=None` — **closes Gate 1 `S2 429`**)
- `DOI:10.1016/S0012-365X(03)00233-4`: **`36/36`** (`next=None`).
- `ARXIV:cs/0112012`: **`36/36`** (`next=None`).
- `DOI:10.1007/3-540-45841-7_39`: **`7/7`** (`next=None`).
- **Union:** **`41` unique citers** = **`40` external citing works** + `1` self-loop (`cs/0112012` / `journals/dm/KrobMM03`), **exceeding `OA W2041479579`'s `35`**.

### OpenCitations v2 (`200`)
- `10.1016/s0012-365x(03)00233-4`: **`21`** citing works.
- `10.1007/3-540-45841-7_39`: **`3`** citing works.

### Full-text `.tex`/`.bbl` scans of all `20/20` external arXiv citers (via `tools/arxiv_fetch.py` cache; `0` hits on $\gamma_{\mathbb{M}}$ monotonicity / counterexample)
1. `0802.1771` (Crisp–Godelle–Wiest 2008) — bib only (`ConjuLinPreprint.tex:1502`).
2. `1407.5879` (Abbes–Mairesse 2014, *JCTA* 135:201–236, 2015) — bib + illustrative calculation of $\gamma_{\mathbb{M}_1}, \gamma_{\mathbb{M}_2}$ (`jcta_arxiv.tex:1186, 1209, 1295, 1348–1360`, where $\mathbb{M}_1 = \langle a,b,c \mid ab=ba\rangle$); **no** monotonicity claim or counterexample.
3. `1502.06277` (Abbes 2015) — bib only (other `gamma` hits are clique sequences $\gamma_i$).
4. `1505.00546` (Abbes 2015) — bib only (other `gamma` hits are clique sequences $\gamma_i$).
5. `1505.05536` (Abbes 2015, *DEDS*'19) — bib only.
6. `1506.02455` (Abbes–Mairesse 2015, *MFCS*'15) — bib only.
7. `1506.06537` (Abbes 2015, *I&C*'17) — bib only.
8. `1601.01780` (Giscard–Rochet 2016, *SIAM DM*'17) — bib only.
9. `1706.05888` (Abbes 2017) — bib only.
10. `1712.02120` (Abbes–Jugé 2017) — bib only.
11. `2003.03762` (Abbes–Mairesse–Chen 2020, *Discrete Math.* 2021) — bib only.
12. `2008.07233` (Abbes 2020, *APN*'21) — bib only.
13. `2111.00507` (Abbes 2021, *FI*'22) — bib only.
14. `2410.01332` (Abbes–Jugé 2024) — bib only.
15. `2505.12810` (Abbes–Jugé 2025, *DEDS*'25) — bib only.
16. `2508.12795` (Abbes 2025) — bib only.
17. `2610.02348` (Hindes 2026) — remark on empty/single-vertex commutation graphs (`main.tex:149, 767`), unrelated to $\gamma_{\mathbb{M}}$ monotonicity.
18. `math/0512401` (Esyp–Kazachkov–Remeslennikov 2005) — bib only.
19. `math/0512548` (Pemantle–Wilson 2005, *SIAM Rev.*'08) — describes KMM's definition of average parallelism (`p9050316.tex:1585, 1595`).
20. `math/0601328` (Picantin 2006, *TCS*'06) — bib only.

### Full OA PDF check — closest 2025 citing work (closes Gate 1 unread-PDF residual)
- `10.3390/proceedings2025123008` (Michos–Kourouzides 2025, *Combinatorial Comparison of Trace Monoids via Their Dependence Graph Symmetries*): extracted full text (`39,364` chars) via macOS `PDFKit` from `https://www.mdpi.com/2504-3900/123/1/8/pdf` *(note: `2673-4591/123/1/8/pdf` serves an unrelated Engineering Proceedings paper; `2504-3900` is the correct ISSN)*. Term counts: `gamma:44`, `D1/D2:32`, `parallelism:10`, **`monoton:0`, `conjecture:0`, `counterexample:0`, `inequalit:0`**. Studies equality $F(D_1)=F(D_2)$ via graph symmetries, not monotonicity.

## 3. Additional Databases & Registries Checked

- **`tools/isitsolved_watch.py query --no-fail`** (ID `cs/0112012`, DOIs, all 3 surnames `Krob`/`Mairesse`/`Michos`, topic terms): `0` matching claims.
- **`tools/novelty_grep.py`**: `0` relevant hits.
- **HAL:** `numFound=1` (`hal-00018551`, 2003, own paper), `numFound=2` (`hal-00165935`, 2002, own paper; `hal-00018551`), and `Abbes & Mairesse` → `hal-01158021` (`1407.5879`), `hal-01328454` (`1506.02455`), both `.tex`-scanned above.
- **Palomar CC0 (`?q=` only):** `0112012` (`0`), `Krob` (`0`), `Mairesse` (`0`), `Michos` (`0`), `trace monoid` (`1` unrelated: `PALOMAR-2026-12-21-000036`).
- **HexagonMath (`/api/v1/works?q=...`):** `0112012` (`0`), `trace monoid` (`0`), `Mairesse` (`0`), `Michos` (`0`), `average parallelism` (`0`).
- **arXiv keyword sweep (`tools/arxiv_fetch.py`):** additionally cleared `2612.29650`, `2605.24759` alongside `2505.12810` and `1505.00546`.
- **`search_web`:** 5 queries spanning Krob–Mairesse–Michos, $\gamma_{\mathbb{M}}$ monotonicity, disproof/counterexample, Michos–Kourouzides 2025, and Abbes–Mairesse–Chen — `0` hits on any resolution or disproof.

## 4. Disclosed Residuals (Not Bypassed / Not Enumerated)

- **`OA filter=cites:`** HTTP `429` daily quota (expected reset `~2026-12-23T04:40Z`); mitigated by `S2` returning `40` unique external citers (`> OA W2041479579`'s `35`).
- **`CrossRef` (MDPI query):** HTTP `429` (`CR_MDPI`).
- **`DBLP`:** Anubis PoW gate (not bypassed).
- **Paywalled VoRs / non-arXiv citers not read in full:** *Discrete Math.* 273(1–3):131–162 (2003) journal VoR (`10.1016/S0012-365X(03)00233-4`), plus non-arXiv S2 citers (`Bertoni–Radicioni 2007/2008`, `Dien 2017` PhD thesis `10.70675/d11cf190z1b74z4d88zb2b3zda9a05d9ccb1`, `Abbes 2018` *Dynamics of Asynchronous Systems*, `Genitrini–Pépin–Peschanski 2020/2022`, `Bodini–Genitrini–Peschanski–Rolin 2015`, `Bouillard–Mairesse 2003/2004`, `Savari 2003/2004`, `Michos–Raptis 2023`, `Craven 2006`, `Abbes 2013/2014/2016` non-arXiv entries, `Crisp–Godelle–Wiest 2009` VoR [arXiv `0802.1771` checked], `Esyp–Kazachkov–Remeslennikov 2005` VoR [arXiv `math/0512401` checked]).
