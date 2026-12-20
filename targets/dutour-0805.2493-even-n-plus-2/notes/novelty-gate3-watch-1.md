# Gate 3 FINAL Novelty Audit (`watch-1`) — `dutour-0805.2493-even-n-plus-2`

- **Verdict:** **`PASS`** (zero prior proof, disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T12:46Z`
- **Role separation:** `watch-1` ≠ `scout-2` (Step-0/author) and ≠ `watch-3` (Gate 2 `#1770`)
- **Target:** Mathieu Dutour Sikirić & Yoshiaki Itoh, *Combinatorial cube packings in cube and torus*, `arXiv:0805.2493v2` (`v1 2008-05-16`, `v2 2008-09-24`; **18.6 yrs v1 / 18.2 yrs v2**; *Eur. J. Combin.* **31**(2):517–534, 2010, `doi:10.1016/j.ejc.2009.03.029`), §5 unnumbered Conjecture `[5.6]` (`PackingProbability.tex` L1342–1345); restated open in `arXiv:1410.0839v1` (*Proc. Steklov Inst. Math.* **288**, 2015, `doi:10.1134/S0081543815010186`, `SmallReview.tex` L206); **`FALSE`** unconditionally for all even $n \ge 8$ (vacuous at $n = 2$).

## 1. Independent Primary-Source Verification

- Re-read `tools/.arxiv_cache/eprint/0805.2493.src` (`PackingProbability.tex`, 1584 lines) verbatim: L92–106 (discrete cube packing, tiling, non-extensible = maximal by inclusion with $< 2^n$ cubes), L222–252 (combinatorial torus cube packing, distinct parameters per coordinate, non-overlapping iff $z^i_j, z^{i'}_j \in \{t, t+1\}$ distinct, $N(\mathcal{CP})$), L1342–1345 (unnumbered `\begin{conjecture}` verbatim).
- Re-read `tools/.arxiv_cache/eprint/1410.0839.src` (`SmallReview.tex`, 305 lines) verbatim: L198–215 (L206 explicitly restates even-$n$ $n+2$ cubes with $\frac{n(n+1)}{2}$ parameters as expected/open).

## 2. Independent Residual Investigation (`#1194`, `#1245`, `#1653`)

- **OpenAlex single-work + CrossRef JATS (`#1653`):**
  - `10.1016/j.ejc.2009.03.029` (`W2092931010`): `cit=17`, `2026:1, 2020:1, 2018:1, 2017:1`.
  - `10.1134/S0081543815010186` (`W2013468996`): `cit=1`, `2026:1`; `OA` abstract read verbatim.
  - `10.1016/j.ejc.2014.02.005` (`cit=6`), `10.1016/j.ejc.2011.07.003` (`W2058589564`, `cit=11`, `2025:2`), `10.1016/j.jcta.2012.06.007` (`cit=5`), `10.1007/s00454-012-9438-0` (`W2026407665`, `cit=6`, `2026:1`, `OA` abstract read verbatim), `10.1016/j.ejc.2020.103168` (`W2804602760`, `cit=5`, `2026:1`), `10.1016/j.ejc.2012.01.006` (`cit=3`).
  - `W7168643262` (`LIPIcs.ITP.2026.26`, Keller Lean verification): `referenced_works` overlap with `{W2092931010, W2013468996}` is **`set()`**.
- **`#1245` synonym-shift reads on 5 newest cached `.src`:** Read title, abstract, and scanned all `thm/conj/prop/cor` environments of:
  - `2611.09844.src` (Nov 2026, *Local fluctuations, majorization, and nontransitivity in cube tilings of $\mathbb{Z}^d$*, 20 envs, `0` hits on maximal non-extensible packings / `n+2`).
  - `2611.12239.src` (Nov 2026, *Cube tilings, partition counters, and the Calkin–Wilf and Kepler trees*, 29 envs, `0` hits).
  - `2608.16883.src` (Aug 2026, *Cubes in the Torus*, covering $T(n,q,p)$, 4 envs, `0` hits).
  - `2508.20648.src` (Aug 2025, *Neighborly boxes and strings with jokers*, 6 envs, `0` hits).
  - `2410.12387.src` (Oct 2024, *Maximality and completeness of orthogonal exponentials on the cube*, `0` hits).
- **`#1194` GitHub API (`search/issues`, `search/repositories`, `atlas-lean`):**
  - `"0805.2493" OR "1410.0839"` → `0`.
  - `"Dutour" "Itoh" "cube"` → `1` hit: **`the-omega-institute/trureturing/issues/45186`** (*Preregister cube-tiling shift rigidity and the face-partition test for Question 10.1*, opened `2026-12-17`, `0` comments) — **inspected body directly**: concerns Grytczuk–Kisielewicz–Przesławski `arXiv:2611.12239v1` Question 10.1 (face partitions of discrete cube tilings), **unrelated** to Dutour–Itoh Conj `[5.6]`.
  - `search/repositories` `"cube packing" "torus" OR "0805.2493"` → `1` hit: `WahabRasool/3-axis-cube-packing` (empty 2024 repo).
  - `repo:facebookresearch/atlas-lean "torus" "cube packing"` → `1` hit: **`PR #21146`** (*CAT(0) geometry, Flat Torus theorem, cube complexes, Coxeter groups, and Tits buildings*, closed) — **inspected body directly**, unrelated.
- **Live `export.arxiv.org` Atom XML (`xml.etree.ElementTree`, sorted by `submittedDate` desc):**
  - `all:"cube packing" OR all:"combinatorial cube"`: `total=24` (`10` newest inspected, `2021–2026`, all unrelated).
  - `all:"0805.2493" OR all:"1410.0839"`: `0`.
  - `all:"torus" AND all:"cube packing"`: `2` (`1410.0839v1`, `0805.2493v2`).
  - `au:Dutour AND au:Itoh`: `3` (`1410.0839v1`, `0805.2493v2`, `0509100v1`).
  - `all:"cube" AND all:"packing" AND all:"non-extensible"`: `1` (`0805.2493v2`).
  - `all:"unextendible" AND all:"cube"`: `1` (`2106.08699v2`, quantum UPB, unrelated).
  - `all:"10.1016/j.ejc.2009.03.029" OR all:"10.1134/S0081543815010186"`: `0`.
- **Aggregators / Local / Web:** `novelty_grep.py` `0/196`; `isitsolved_watch.py` (`cube packing`, `torus`) `0` relevant; `Figshare` `[]`; `HexagonMath` `0`; `Zenodo` `0`; `search_web` (`Dutour Itoh cube packing 2026`, `S0081543815010186 OR j.ejc.2009.03.029 2025..2026`, `Kizhakkepallathu cube packing n+2`) `0` disproofs.

## 3. Disclosed Residuals (carry into `RESULTS.md`)

- **`OA filter=cites:` AND `OA ?search=` daily `$0` cap returned `HTTP 429` at `12:45Z`** — so the unenumerated **`2026:1`** citer(s) of `W2092931010` (`0805.2493`, `cit=17`), `W2013468996` (`1410.0839`, `cit=1`), `W2804602760` (`ejc.2020.103168`, `cit=5`), `W2026407665` (`s00454-012-9438-0`, `cit=6`), `W1728948451` (`advgeom-2017-0004`, `cit=14`), `W1796555025` (`37236/4153`), and **`2025:2`** of `W2058589564` (`ejc.2011.07.003`, `cit=11`) remain unenumerated (flag for `watch/quota.txt`).
- `S2 /paper/search` returned `HTTP 429`; `S2 DOI:10.1016/j.ejc.2009.03.029` `404` (covered by Gate 2 `ARXIV:0805.2493` `15/15`).
- Paywalled VoRs / thesis / book not read full-PDF: `ejc.2014.02.005`, `ejc.2011.07.003`, `jcta.2012.06.007`, `s00454-012-9438-0`, `ejc.2020.103168`, `ejc.2012.01.006`, Kizhakkepallathu 2015 Aalto thesis full PDF, 2011 World Scientific monograph.
