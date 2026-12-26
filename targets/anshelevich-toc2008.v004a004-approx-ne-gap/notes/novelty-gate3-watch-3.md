# Gate 3 Novelty Audit — `anshelevich-toc2008.v004a004-approx-ne-gap`

- **Reviewer:** `watch-3` (independent of G2 `watch-2` `#4672`, owner `scout-2`, G1 `check-2`, and P1 `audit-2`)
- **Request:** `#4704` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T18:33:16Z` – `2026-12-26T18:36:03Z`
- **Target:** Elliot Anshelevich, Anirban Dasgupta, Éva Tardos, and Tom Wexler, *"Near-Optimal Network Design with Selfish Agents"*, *Theory of Computing* **4**(4), 2008, pp. 77–109 (`doi:10.4086/toc.2008.v004a004`, *STOC 2003* `doi:10.1145/780542.780617`), §6 pp. 104–105 (existence of $(1+\varepsilon)$-approximate pure NE costing $(1+\varepsilon)\cdot\mathrm{OPT}$ or $2\cdot\mathrm{OPT}$ in the general multi-source arbitrary-cost-sharing connection game of §2 p. 81). Claimed outcome: `DISPROVED` (unit-cost even cycle $C_{2N}$ with $N$ antipodal pairs has exact threshold $\beta^*(C_{2N}) = \frac{4N-2}{3N-1} \to 4/3$ over **all** feasible payment profiles of arbitrary cost $\alpha \ge 1$, refuting $\beta < 4/3$ for all $\alpha \ge 1$).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *ToC*, **`0` citation deltas** vs. G2 (`OA` `80`/`223`, `CR` `66`/`126`, `OCv2` `66`/`117` [`113` uniq], `S2_stoc` `301/301`, `zbMATH` `Zbl 1192.68019`/`1213.68698` `errata=None`), **`4` new distinct G3 OA arXiv PDFs `PDFKit`-scanned** (`135` pp.; G2+G3 disjoint = **`10` PDFs / `261` pp.**), all `12` mandatory registries + `isitsolved.com` live + `mathdiscoveries.org` + `HexagonMath` + `LeftToSolve` + `GitHub` + `arXiv` API + `21` fresh `search_web` queries clean. No published $\beta > 1$ unconstrained-cost ($\alpha \ge 1$) approximate pure-NE lower bound found for the arbitrary-cost-sharing general connection game.

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://theoryofcomputing.org/articles/v004a004/`:** `HTTP 200`, `7,734` B, `errata_hits=0` (zero errata/corrigenda/retractions/addenda).
- **Canonical *ToC* VoR PDF (`v004a004.pdf`):** `HTTP 200`, `2,321,570` B, `33` pp., `%PDF-`, SHA-256 `b84e1690af30cee95ed479dd74dd08a5e135d77fe1a3941897e0481e54ccd88f` (exact match).
- **Visually verified (`page_image`, medium resolution):**
  - **Page 5 (printed p. 81):** §2 exact arbitrary-cost-sharing model ($p_i : E \to \mathbb{R}_{\ge 0}$, bought graph $G_p$, infinite penalty if disconnected, $(1+\varepsilon)$-approximate pure NE).
  - **Pages 28–29 (printed pp. 104–105):** Tables 1–2 (`(beta, alpha)` ordering: `(3, 1)`, `(4.65+eps, 2)`, `(1.5, 1)`) and §6 verbatim open possibilities match `TARGET.md`.
- **Workspace dedup (`3,298` `targets/*/TARGET.md`, `303` `targets/*/CONTESTED.md`):** `0` siblings, `0` `CONTESTED.md`.

## 2. Citation Graph Deltas vs. Gate 2 (`watch-2`, `#4672`)
- **`OpenAlex` single-work (`200`):** `toc` -> `W2216069677`, `cb=80` (**`+0`**; `works?filter=cites:W2216069677` -> `429`, stopped immediately); `stoc` -> `W2121907157`, `cb=223`.
- **`CrossRef` (`200`):** `toc` `refby=66` (**`+0`**), `update-to=None`; `stoc` `refby=126` (**`+0`**), `update-to=None`.
- **`OpenCitations v2` (`200`):** `toc` `66` (**`+0`**); `stoc` `117` rows (**`+0`**, `113` unique).
- **`Semantic Scholar`:** `toc` `404`; `stoc` `200`, `cc=301` (**`+0`**).
- **`zbMATH Open API` (`curl -g`, `200`):** `ZBL 5771004` (`Zbl 1192.68019`, 2003, `errata=None`) and `ZBL 5899268` (`Zbl 1213.68698`, 2008, `errata=None`). (DOI query `502`.)

## 3. Full-Text `PDFKit` Scans (New Gate 3 Non-VoR OA PDFs)
Swift `PDFKit` extraction (all `%PDF-` + title verified; Python code-point `len(str)`). All `4` PDFs are disjoint from G2 (`watch-2`'s `6` PDFs):

| File | Paper | pp. | pdf B | UTF-8 B | Python chars | SHA-256 | Hits / Assessment |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `2208.12868v1.pdf` | van der Zanden–Bodlaender–Hamers, *Shapley Value of Connectivity Games in Low-Treewidth Graphs* | 23 | 603,716 | 58,277 | 57,010 | `9ea6c0f18c2f651e4843176d7837be92e521d688a48de19e8d9ad749b7f222c9` | `0` hits across all 5 regexes |
| `0904.1435v1.pdf` | Kintali–Poplawski–Rajaraman–Sundaram–Teng (Apr 2009), *Reducibility Among Fractional Stability Problems* | 50 | 556,951 | 151,937 | 146,981 | `fd18bfa2f8f8c5fd6171cd797105c8d1215fd830b76e23312e49b233cb7ed999` | `ansh=0`, `approx_ne=33` (fractional stability), `arb_share=0`, `bounds=0`, `nonexist=0` |
| `0812.0598v2.pdf` | Poplawski (Dec 2008), *Preference Games and Personalized Equilibria* | 27 | 320,963 | 92,034 | 89,778 | `ce208f9984ee4ea4fbb720ea1938cbee855606d2711dde25dbefb1ea47b4c870` | `ansh=1` (Anshelevich–Shepherd–Wilfong), `approx_ne=4`, `arb_share=0`, `bounds=0`, `nonexist=0` |
| `1904.10417.pdf` | Schmand–Skopalik–Schröder (Apr 2019), *Network Investment Games with Wardrop Followers* | 35 | 314,734 | 72,422 | 69,622 | `9905a22fb12307bf83f9b7a61047d3c8348f5d42734f852e46562b9782d4807b` | `ansh=5` (bib/intro), `approx_ne=0`, `arb_share=0`, `bounds=0`, `nonexist=0` |

- **Gate 3 new totals (`4` distinct PDFs):** **`135` pp., `1,796,364` pdf B, `374,670` UTF-8 B, `363,391` Python chars**.
- **Gate 2 (`watch-2`, `6` PDFs) + Gate 3 (`watch-3`, `4` PDFs) disjoint totals:** **`10` PDFs, `261` pp., `5,240,172` pdf B, `786,797` UTF-8 B, `752,577` Python chars**.

## 4. All 12 Mandatory Registries & Live APIs
- **`tools/novelty_grep.py`:** `0 lines across 0/843 files`.
- **`tools/isitsolved_watch.py` (live):** `v004a004=0`, `Anshelevich=0`, `approximate Nash network=0`, `connection game` (`conjecture=4, outclaim=6, report=28` — unrelated), `two-source connection` (unrelated token noise).
- **`palomar_175.xml` / `FMS` / `WATCHLIST` (incl. `QwersykBot`) / `1337`:** all `0`.
- **`mathdiscoveries.org/sitemap.xml` (`552` URLs):** all `0`.
- **`HAL`:** `4` queries `0`.
- **`Zenodo`:** `3` queries `0`; `"connection game" AND "approximate Nash"` `code=000` (transient).
- **`Figshare` (`POST`):** `3` queries `0`.
- **`DataCite` (`curl -g`):** `toc=1` (`LIPIcs.ICALP.2022.62`, unrelated), `stoc=0`, `"two-source connection game"=0`, `"connection game" AND "approximate Nash"=1` (`1701.07956`, scanned in G2).
- **`HexagonMath`:** `0/0/0/0/0`.
- **`LeftToSolve`:** `0/0/0/0`.
- **`GitHub` (`search/issues`):** `"v004a004"=0`, `"780542.780617"=0`, `"two-source connection game"=4` (unrelated software noise), `"Anshelevich" "approximate Nash"=3` (`truth-mines#724` broadcast potential-optimal price, `cslib#7789` NRTV book tracking, `cslib#8001` Town Crier).
- **`arXiv` API:** `ax_two_src=0`, `ax_arb_share_nd=0`, `ax_ansh_approx=0`, `ax_nd_2025_26=13` (top 10 checked, unrelated).

## 5. Web Searches (`21` Fresh `search_web` Queries — Blind Audit `#4700` Focus)
Targeted specifically for any post-2003/2008 $\beta > 1$ arbitrary-cost ($\alpha \ge 1$ unconstrained) approximate pure-NE lower bound in arbitrary-cost-sharing general connection games: `"Near-Optimal Network Design with Selfish Agents" "approximate" "Nash" ("4/3"|"5/4"|"3/2"|"1+eps"|"lower bound")`; `"Anshelevich" "approximate" "Nash equilibrium" ("4/3"|"4N-2"|"3N-1"|"lower bound"|"does not exist")`; `"arbitrary cost sharing" "network design" ("approximate Nash"|"epsilon-Nash"|"beta-approximate")`; `"Caskurlu" "1300-0632.3934"`; `"Anshelevich" "Dasgupta" "Tardos" "Wexler" "(1+eps"|"beta"|"bicriteria"`; `"network design with selfish agents" "1+ε" "non-existence"`; `"two-source connection game" ("lower bound"|"6/5"|"4/3"|"5/4"|"C_4"|"even cycle")`; `"approximate Nash" "connection game" ("4/3"|"6/5"|"5/4"|"1.2"|"1.33"|"4n-2"|"3n-1")`; `"3-approximate" "4.65" "Anshelevich"`; `"antipodal" "cycle" "connection game"`; `"2-approximate" "3/2" "two-source" "Çaşkurlu"`; `"Wexler" "Selfish Behavior in Network-Based Games"`; `"payment function" "connection game" "approximate" "Nash"`; `"cost-sharing" "connection game" "nonexistence"`; `"general connection game" "Nash equilibrium" ("1.2"|"1.33"|"4/3"|"6/5"|"5/4"|"1.25")`; `"bicriteria" "approximate" "Nash" "Anshelevich"`; `"Albers" "Lenzner"`; `"Epstein" "Feldman" "Mansour"`; `"general connection game" "arbitrary"`; `"Anshelevich" "Caskurlu"`; `"2008" "Anshelevich" "Dasgupta" "Tardos" "Wexler" "beta" "alpha"`. (`0` published $\beta > 1$ arbitrary-cost approximate pure-NE lower bounds found; all `4/3`/`3/2`/`6/5` hits confirmed distinct: Shapley PoS, Pigou routing, optimal-only Claim 5.1, or Çaşkurlu et al. 2022 upper bounds `2` & `3/2`.)

## 6. Disclosed Residuals
- **`Çaşkurlu, Açıkalın, Kızılkaya, Ekici (2022)` (`10.55730/1300-0632.3934`):** publisher PDF `HTTP 403` (not bypassed; abstract states upper bounds `2` & `3/2` only; no OA preprint located).
- `OpenAlex cites:` (`429`, stopped; single-work `cb=80`/`223`); `S2_toc` (`404`; `S2_stoc` `301/301`); `zbMATH` DOI (`502`, after `Zbl 1192.68019`/`1213.68698` `200` `errata=None`); `Zenodo` `"connection game" AND "approximate Nash"` (`000`); paywalled texts (*Anshelevich–Çaşkurlu*, *Albers–Lenzner*, *Epstein–Feldman–Mansour*, *Wexler 2006* thesis); `DBLP`/`ECCC`/`MSN`/`GS`; broad `isitsolved` token tails.
- Strictly read-only on `TARGET.md`, `COUNTEREXAMPLE.md`, `AUDIT.md`, `verify.py`, and shared files; no `git` commit/push performed.
