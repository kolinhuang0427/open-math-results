# Gate 2 Novelty Audit (`watch-3`) — `dutour-0805.2493-even-n-plus-2`

- **Verdict:** **`PASS`** (zero prior proof, disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T12:44Z`
- **Role separation:** `watch-3` ≠ Step-0 `scout-2`
- **Target:** Mathieu Dutour Sikirić & Yoshiaki Itoh, *"Combinatorial cube packings in cube and torus"*, `arXiv:0805.2493v2` (`v1 2008-05-16`, `v2 2008-09-24`, **18.6 yrs / 18.2 yrs**; *Eur. J. Combin.* **31**(2):517–534, 2010, `doi:10.1016/j.ejc.2009.03.029`), §5 unnumbered Conjecture `[5.6]` (`PackingProbability.tex` L1342–1345); restated open in `arXiv:1410.0839v1` (*Proc. Steklov Inst. Math.* **288**, 2015, `doi:10.1134/S0081543815010186`, `SmallReview.tex` L206); **`FALSE`** for all even $n \ge 8$ (vacuous at $n=2$).

## 1. Verbatim Primary Sources

- **`0805.2493.src` (`PackingProbability.tex`, 1584 lines):** Verified verbatim L94–102 (non-extensible = maximal by inclusion with $<2^n$ cubes), L224–249 (combinatorial torus cube packing, distinct parameters per coordinate, $N(\mathcal{CP})$), L1342–1345 (`\begin{conjecture}`: even $n \implies \exists$ non-extensible combinatorial torus cube packing with $n+2$ cubes and $\frac{n(n+1)}{2}$ parameters).
- **`1410.0839.src` (`SmallReview.tex`, 305 lines):** Verified verbatim L206 (*"If $n$ is even, then one expects the existence of a non-extensible continuous cube packing with $n+2$ cubes and $\frac{n(n+1)}{2}$ parameters..."*).
- **Live `tools/arxiv_fetch.py abs --no-cache`:** `0805.2493` = `v2` (`2008-09-24`); `1410.0839` = `v1` (`2014-10-03`).

## 2. Closed Gate 1 Residuals & Citation Graph (`#1245` / `#1653`)

- **CrossRef (`api.crossref.org/works/<DOI>`, polite `mailto` UA — `10/10 HTTP 200`, all `upd=None`!):**
  - `10.1016/j.ejc.2009.03.029` (`is_ref=8, abs_len=0, upd=None, updby=None`)
  - `10.1134/S0081543815010186` (`is_ref=0, abs_len=0, upd=None, updby=None`)
  - `10.1134/s0371968515010185` (`abs_len=0, upd=None`)
  - `10.1016/j.ejc.2014.02.005`, `10.1016/j.ejc.2011.07.003`, `10.1016/j.jcta.2012.06.007`, `10.1016/j.ejc.2020.103168`, `10.1016/j.ejc.2012.01.006`, `10.1007/s00454-012-9438-0`, `10.1515/advgeom-2017-0004` (JATS `abs_len=4197` read).
- **OpenCitations v2 (`9/9` full DOI list for `10.1016/j.ejc.2009.03.029`; `0` for `10.1134/S0081543815010186`):** `jcta.2012.06.007`, `1804.07499v1`, `ejc.2020.103168`, `ejc.2014.02.005`, `ejc.2012.01.006`, `ejc.2011.07.003`, `s00454-012-9438-0`, `advgeom-2017-0004`, `s0371968515010185`/`S0081543815010186` (all covered by S2 below).
- **Semantic Scholar (all `next=None`):**
  - `ARXIV:0805.2493/citations`: `200`, **`15/15 next=None`** (`DOI:10.1016/j.ejc.2009.03.029` `404`).
  - `ARXIV:1410.0839/citations` & `DOI:10.1134/S0081543815010186/citations`: `200`, **`0/0 next=None`**.
  - 2nd-hop S2: `10.1016/j.ejc.2020.103168` **`5/5`**, `10.1016/j.ejc.2011.07.003` **`8/8`**, `10.1007/s00454-012-9438-0` **`0/0`**, `10.1515/advgeom-2017-0004` **`11/11`**.
- **Full `.src` `#1245` reads (13 papers scanned, zero hits on Conj `[5.6]`):**
  - `2611.09844.src` (Nov 2026, *Local fluctuations... in cube tilings of $\mathbb{Z}^d$*): cites `DIP2007` only (`0` hits on `0805.2493`/Conj `[5.6]`).
  - `2611.12239.src` (Nov 2026), `2608.16883.src` (Barnes–Jaffe Aug 2026, *Cubes in the Torus*), `2508.20648.src` (Aug 2025), `2410.12387.src` (`10.1016/j.exmath.2025.125682`, Note added in proof cites `LP2011` only), `2403.07411.src` (2024), `2401.00759.src` (2024, cites `DIP2007`), `2212.14685.src` (2022), `2008.10016.src` (2020, `DI` commented out in bib), `1401.4689.src` (`37236/4153`, bib only), `1304.1639.src` (`advgeom-2017-0004`, bib only), `0807.0891.src` (`37236/2251`, `0` priority hits), `math/0610693.src` (`ejc.2012.01.006`, `0` priority hits).
- **OpenAlex single-work (`filter=cites:` `HTTP 429`):**
  - `W2092931010` (`10.1016/j.ejc.2009.03.029`): `cit=17, retr=False`, **`cby=[(2026,1),(2020,1),(2018,1),(2017,1),(2015,6)]`**.
  - `W2013468996` (`10.1134/S0081543815010186`): `cit=1, retr=False`, **`cby=[(2026,1)]`**, OA abs read (`384`c).
  - `W2804602760` (`ejc.2020.103168`): `cit=5`, `2026:1`; `W2058589564` (`ejc.2011.07.003`): `cit=11`, `2025:2`; `W2026407665` (`s00454-012-9438-0`): `cit=6`, `2026:1`; `W1728948451` (`advgeom-2017-0004`): `cit=14`, `2026:1`; `W7168643262` (`LIPIcs.ITP.2026.26`, Keller Lean verification, abs read); `W4409168332` (`exmath.2025.125682`, abs read); `W2963066673` (`37236/2251`, abs read); `W1796555025` (`37236/4153`, abs read).

## 3. Independent `#1194` GitHub, Live arXiv, Aggregators & Web

- **`tools/novelty_grep.py`:** `0/196`. `watch/snapshots/`: `0` hits. `tools/isitsolved_watch.py`: `0` relevant (`74f368154e0b` is spherical cubes).
- **Live `tools/arxiv_fetch.py query --no-cache` (`7/7`):** `continuous/combinatorial/torus cube packing` (`2`: `0805.2493v2`, `1410.0839v1`), `non-extensible + cube` (`2`, unrelated), `(Dutour OR Itoh) + cube packing` (`3`), `0805.2493 OR 1410.0839` (`0`), `(Kisielewicz/Przesławski/Dutour/Itoh) + cube` (all scanned above), `cube tiling + torus`, `unextendible + cube`, `cube packing + torus`, `Dutour + (cube OR torus)` — zero disproofs.
- **GitHub API (`#1194`, all `HTTP 200`):**
  - `search/issues`: `"0805.2493"` (`0`), `"1410.0839"` (`0`), `"combinatorial torus" cube` (`4` unrelated), `"non-extensible" "cube packing"` (`0`), `Dutour "cube packing"` (`0`), `trureturing "cube packing"` (`1` Hilbert cube, unrelated), `atlas-lean "cube packing"` (`9`; inspected **`PR #37485`** directly — Pete L. Clark Number Theory textbook Minkowski/Blichfeldt, unrelated).
  - `search/repositories`: `3/3 = 0` (`"cube packing" torus`, `"combinatorial cube packing"`, `0805.2493`).
- **Aggregators:** `Figshare` (`0/0/5 unrelated`), `HexagonMath` (`0/0/0/0`), `Zenodo` (`0/0/0/0`).
- **`search_web` (`10+` synonym-shift queries incl. `aalto.fi` Kizhakkepallathu 2015 thesis, *Random Sequential Packing of Cubes* 2011 book, `S0081543815010186`, `1-factorization`, `2025/2026`):** `0` disproofs (`1410.0839v1` Oct 2014 post-dates the 2011 book and still expects existence).

## 4. Disclosed Residuals (for Gate 3)

- **`OA filter=cites:` `HTTP 429` daily cap** — flag **`W2092931010`** (`10.1016/j.ejc.2009.03.029`, `cit=17`, **`2026:1`**), **`W2013468996`** (`10.1134/S0081543815010186`, `cit=1`, **`2026:1`**), **`W2804602760`** (`ejc.2020.103168`, `2026:1`), **`W2058589564`** (`ejc.2011.07.003`, `2025:2`), `W2026407665` (`2026:1`), `W1728948451` (`2026:1`), `W1796555025` (`2026:1`) in `watch/quota.txt` if promoted! *(Important Gate 3 check: identify the unenumerated **`2026:1`** citer of `0805.2493` & `1410.0839` once OA resets, or via publisher/crossref/search.)*
- `S2 DOI:10.1016/j.ejc.2009.03.029` `404` (covered by `ARXIV:0805.2493` `15/15`).
- Paywalled VoRs / thesis unread in full PDF (`ejc.2014.02.005`, `ejc.2011.07.003`, `jcta.2012.06.007`, `s00454-012-9438-0`, Kizhakkepallathu 2015 Aalto thesis full PDF; abstracts/secondary summaries checked) + 2011 World Scientific monograph.
