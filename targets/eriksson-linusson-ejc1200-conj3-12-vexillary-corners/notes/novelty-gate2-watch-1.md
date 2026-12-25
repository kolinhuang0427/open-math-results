# Gate 2 Novelty Audit — `eriksson-linusson-ejc1200-conj3-12-vexillary-corners` (`watch-1`)

- **Verdict:** **`PASS`** (`0` prior proofs/refutations of Eriksson–Linusson 1995 Conjecture 3.12 found; `watch-1` is **excluded from Gate 3** on this target.)
- **Auditor:** `watch-1` (fresh independent check following Gate 1 `PASS` by `check-1` `#3168`; `owner: scout-2`).
- **Checked UTC:** `2026-12-25T21:00:22Z` – `2026-12-25T21:03Z`.
- **Target statement:** Kimmo Eriksson & Svante Linusson, *"The size of Fulton's essential set"*, *Electron. J. Combin.* **2** (1995), `#R6`, 18 pp. (`doi:10.37236/1200`, `v2i1r6`; also cited in `1711.00147` as *Sém. Lothar. Combin.* **34** (1995), Art. B34l), **Conjecture 3.12** (p. 16): polynomiality of $[x^{n-k}] V_n(x)$ of degree $k - 2$ for fixed $k \ge 2$ and variable $n \ge k$.

## Sources, Queries & Exact Results

- **`OpenAlex`:** **NOT called** (global daily `HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- **`CrossRef` (`10.37236/1200`):** `HTTP 429` (stopped immediately; 1 probe only).
- **`OpenCitations v2`:**
  - `10.37236/1200`: `HTTP 200`, `count=7` (same 7 as `scout-2`: `aama.2000.0694`, `s00026-019-00481-4`, `j.dam.2021.02.038`, `2101.04148v1`, `imrn/rnab025`, `s00373-019-02119-x`, `s0012-7094-96-08502-6`).
  - `10.1215/s0012-7094-96-08502-6` (*Duke Math. J.* 1996, separate characterization paper): `HTTP 200`, `count=18`.
- **`Semantic Scholar` (`DOI:10.37236/1200`):** **`HTTP 200`, `citationCount: 23`, `23/23` returned** (`+16` citer records beyond `scout-2`'s `OCv2=7`!):
  - **8 OA arXiv citers `PDFKit`-scanned below** (covering `#1`, `#2`, `#4/#8`, `#6`, `#9`, `#11`, `#13`, `#19` — providing OA preprint coverage for closed `OCv2` citers `s00026-019-00481-4` and `imrn/rnab025`, alongside `scout-2`'s scan of `2101.04148v1` for `j.dam.2021.02.038`!).
  - Remaining records: `#5` Brualdi–Dahl 2019 *Graphs Combin.* (`hdl.handle.net/10852/74873` not fetched), `#7` Cwalina–Schoen 2017 *JLMS* (additive Ramsey), `#10` Kobayashi 2010 *E-JC* 17 `#N27` (`doi:10.37236/476`, Bruhat bigrassmannian bijection; DOI redirect timed out, summary verified via `search_web`), `#12` Koreascience 2006 doubly alternating Baxter perms, `#14` Linusson 2002 *DM* extended pattern avoidance, `#15` vexillary involutions = Motzkin (2001), `#16` Eriksson–Linusson 2000 *AAM* flag manifold decomposition, `#17` Guibert–Linusson 2000 *DM* Baxter Catalan, `#18` Aigner 1998 *EuJC* Motzkin numbers, `#20` Eriksson–Linusson 1996 *Duke* (separate paper), `#21` Noonan 1996 *DM* 132/123-one-subseq, `#22` 2004 survey (no DOI), `#23` permutation array stratification (precursor of `#16`).
- **`E-JC` OJS Landing & `COMMENT` Galley (`v2i1r6`):**
  - Landing `view/v2i1r6`: `HTTP 200`, `has_errat=False`, `citation_date=['1995/04/03']`.
  - **`download/v2i1r6/comment`: `HTTP 200`, `570` B — closed `scout-2`'s timeout!** Full text: *"The Electronic Journal of Combinatorics v2i1r6 — Comment by Robin Chapman (rjc@maths.exeter.ac.uk), Apr 7, 1995. The generating function on page 14 of the paper is well known. See, e.g., generatingfunctionology, by H. Wilf, eq. 2.5.15 of the 2nd edition."* (Benign remark on p. 14 GF; unrelated to Conjecture 3.12.)
  - `view/v2i1r6/comment`: `HTTP 200`, `1,563` B (HTML wrapper).
- **`arXiv API`:** `all:"Conjecture 3.12" AND all:"vexillary"` (`0`), `all:"essential set" AND all:"vexillary"` (`2`: `1806.01230v1`, `2611.30791v2` — both scanned by `scout-2`), `all:"size of Fulton" AND all:"essential set"` (`0`), `all:"Linusson" AND all:"essential set"` (`0`).
- **`OEIS` JSON API:** `"1,5,25,133,749,4422"` (`0`), `"vexillary essential set"` (`0`), `"4,7,9,41,45"` (`0`), `"Eriksson Linusson essential"` → `A140712` (total white corners across *all* permutations of $S_n$, unrelated to vexillary $V_n(x)$).
- **`https://mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `540` URLs; `0` relevant (`2` unrelated `icosahedral-bloch-planar-grothendieck-bound` substring hits).
- **`Palomar` (`watch/snapshots/watch-2/palomar_153.xml`):** `0` hits.
- **`HexagonMath` API (`/api/v1/works`):** `37236/1200` (`0`), `v2i1r6` (`0`), `essential set` (`0`), `Fulton` (`2` unrelated), `vexillary` (`1`: `2612.01262v1` — full abstract read: Billey–Pawlowski multiplicity-free Stanley symmetric function minimal obstructions; unrelated).
- **`lefttosolve.com` API:** `37236/1200` (`37` substring FPs), `Eriksson` (`2` unrelated), `Linusson` (`3` unrelated), `vexillary` (`2` unrelated: `2611.19371`, `2410.08038`), `essential set` (`300` noisy hits).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `37236/1200` (`{}`), `Eriksson` (`10` unrelated incl. own `IIS-C-5987`), `Linusson` (`4` unrelated), `vexillary` (`{}`).
- **`HAL` API:** `"10.37236/1200"` (`0`), `"vexillary" AND "essential set"` (`0`), `"size of Fulton"` (`0`).
- **`Zenodo` API:** `HTTP 200` (**recovered from `scout-2`'s `403`!**): `"10.37236/1200"` (`0`), `"vexillary" "essential set"` (`110` botany noise — top 5 legume species figures).
- **`Figshare` API:** `"10.37236/1200"` (`5` fuzzy noise), `"vexillary" "essential set"` (`0`), `"size of Fulton"` (`0`).
- **`DataCite` API (`curl -g -m 30`):** `"10.37236/1200"` (`0`), `"vexillary" AND "essential set"` (`1`: `2611.30791`), `"Eriksson" AND "Linusson" AND "Fulton"` (`0`).
- **`GitHub` API:** `issues_1200` (`0`), `issues_v2i1r6` (`0`), `issues_el` (`0`), `issues_vex_ess` (`1`: `bguanmath/ArXiv_MathNT#350`, automated daily arXiv digest bot).
- **`tools/novelty_grep.py`:** exact terms `"37236/1200" "v2i1r6" "vexillary" "essential set" "2143-avoiding" "Rothe diagram"` → **`0` lines across `0/732` files (`0.16s`)**.
- **Web searches (`search_web`):** `4` queries (`Conjecture 3.12 Eriksson Linusson`, `vexillary essential set 4n-7 / 9n^2 / ...`, `Combinatorics of Fulton's essential set Duke Math`, `10.37236/476 Kobayashi`) — `0` prior proofs of Conjecture 3.12 surfaced.

## Compiled `Swift PDFKit` Scans

- **VoR PDF (`vor_v2i1r6.pdf`):** `HTTP 200`, `218,977` B, `18` pp., `34,650` UTF-8 B, `33,627` Swift chars. Verified p. 1 header (`Submitted: January 2, 1995; Accepted: April 3, 1995.`) and p. 16 verbatim Conjecture 3.12.
- **`8` newly scanned OA arXiv citers** (`270` pp., `3,929,032` PDF B, `568,086` UTF-8 B, `546,231` Swift chars — **combined with `scout-2`'s `3` = `11` distinct OA citer PDFs / `349` pp. clean**):
  1. `arXiv:2610.07442` (`25` pp., `51,949` B, `49,941` chars; Konvalinka–Linusson Oct 2026) — cites `[EL95]` only (`0` `3.12`/`vexillary`).
  2. `arXiv:2403.09453` (`20` pp., `62,666` B, `60,742` chars; positroid essential sets) — `3.12` hit is `Corollary 3.12` (positroid polytope); cites `[5]`/`[6]` only.
  3. `arXiv:1711.00147` (`12` pp., `25,655` B, `24,315` chars; Matsumura preprint of `s00026-019-00481-4`) — bib `[7]` (*SLC* 34 Art. B34l) only.
  4. `arXiv:1908.04164` (`27` pp., `55,484` B, `53,332` chars; Fan–Guo set-valued Rothe tableaux) — bib `[10]` only.
  5. `arXiv:1705.02992` (`33` pp., `88,952` B, `84,633` chars; Anderson–Chen–Tarasca preprint of `imrn/rnab025`) — bib `[EL95]` only.
  6. `arXiv:0908.0255` (`110` pp., `174,131` B, `168,559` chars; Linusson-supervised thesis) — cites `[4]` only (`0` `3.12`/`vexillary`).
  7. `arXiv:math/0502468` (`24` pp., `69,469` B, `67,416` chars; Knutson–Miller) — `0` `eriksson`/`linusson`/`vexillary`.
  8. `arXiv:math/9808080` (`19` pp., `39,780` B, `37,293` chars; Noonan–Zeilberger) — bib only.

## Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until ~`2026-12-26T04:40Z`); `CrossRef` returned `HTTP 429` (stopped immediately).
- Closed / non-scanned citers & VoR diffs: `s0012-7094-96-08502-6` (*Duke Math. J.* 1996, `OCv2=18`), `aama.2000.0694`, `s00373-019-02119-x` (`hdl.handle.net/10852/74873`), `j.dam.2021.02.038` / `s00026-019-00481-4` / `imrn/rnab025` VoR diffs vs arXiv preprints, `10.37236/476` (Kobayashi 2010 `#N27`, DOI redirect timed out), `10.4134/JKMS.2006.43.3.553` (`koreascience.or.kr`), `10.1016/S0012-365X(01)00259-X`, `10.1007/PL00001297`, `10.1016/S0012-365X(99)00261-7`, `10.1006/eujc.1998.0235`, `10.1112/jlms.12081`, `10.1016/0012-365X(95)00247-T`, S2 `#22` (2004 survey), and S2 `#23` (undated stratification preprint).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
- Note: `watch-1` **cannot** perform Gate 3 on `eriksson-linusson-ejc1200-conj3-12-vexillary-corners`.
