# Gate 3 Independent Final Novelty Audit (`watch-1`) — `genest-math0701421-bicoloured-bijection`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint collision found; independent `watch-1` $\neq$ Gate 2 `watch-4`)
- **Timestamp:** `2026-12-20T11:36Z`
- **Target:** François Genest, *"Eulerian graphs and local complementation"* (`arXiv:math/0701421v1`, 2007-01-15; Ph.D. thesis, Université de Montréal, 2002), `words.tex` L1103–1106 (final unnumbered conjecture in Section `Complementation and symmetry`), **19.9 yrs v1 / 24 yrs thesis**.

## 1. Verbatim Primary Source & Local Dedup
- **`math_0701421.src` (`words.tex`, 1,149 lines):** Read L770–862 and L1075–1110 directly; conjecture (L1103–1106) and supporting definitions (twins L773, natural colouring & bicoloured local complement L786–802, $W^\circ(G)$ & $[G]$ L807–826, complementation set L850–854) match `TARGET.md` verbatim. No hidden extra hypotheses appear between L1093–1102 and L1103.
- **Dedup & snapshots:** `ls targets/` shows only this folder; `RESULTS.md` and `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` → `0` hits; `tools/novelty_grep.py` → `1` unrelated line (`watch/snapshots/watch-2/1337-solved-conjectures/HISTORY.md` L3494, integer parity classes for $\tau$ campaign).
- **`tools/isitsolved_watch.py query`:** `"0701421"` → `{}`; `"Genest"` → `{}`; `"complementation set"` → unrelated entries only (filters, finite spectrum, Koebe, Dekking, switching reconstruction, etc.).

## 2. Live arXiv Checks
- `tools/arxiv_fetch.py abs math/0701421 --no-cache` → single version `v1` (2007-01-15) remains latest.
- Direct URL-encoded `export.arxiv.org/api/query`:
  - `all:"complementation sets" AND all:"local complementation"` → `1` (`math/0701421v1`).
  - `all:"parity class" AND all:bicoloured` → `1` (`math/0701421v1`).
  - `all:Genest AND all:"local complementation"` → `1` (`math/0701421v1`).
  - `all:"self-inverse" AND all:"local complementation"` → `0`.

## 3. Citation Graph, Gate 2 Residual Closure & `#1245` Reads
- **`OpenAlex` single-work (`HTTP 200` — closed Gate 2 `OA 0701421 429`!):**
  - **`W7028269663`** (`10.48550/arXiv.math/0701421`): **`cited_by_count = 5`** (`counts_by_year`: `2013: 1, 2012: 1`; `is_retracted = False`). **Flag `W7028269663` in `watch/quota.txt` for post-OA-reset `filter=cites:` check (`OA=5` vs `S2=2`).**
  - All `10` indirect citers returned `HTTP 200, is_retracted = False` — incl. full reconstructed abstract of **`10.3233/fi-2012-664` (`W1586088738`, `cit=4`)** confirming it studies looped-vertex Schur complementation for gene assembly in ciliates (not Genest's bicoloured complementation-sets bijection), plus `j.dam.2011.07.007` (`cit=5`), `j.tcs.2012.02.031` (`cit=11`), `j.ejc.2014.10.001` (`cit=17`), `eptcs.116.8` (`cit=0`), `978-3-662-55751-8_5` (`cit=3`), `978-3-642-40193-0_13` (`cit=6`), `j.laa.2011.01.024` (`cit=14`), `j.ejc.2011.03.002` (`cit=41`), `j.dam.2010.08.030` (`cit=10`), and `j.tcs.2017.02.033` (`cit=1`).
- **`Semantic Scholar`:**
  - `ARXIV:math/0701421`: `cc=2 returned=2` (`1103.4334` / `j.dam.2011.07.007`, `0811.3500` / `j.tcs.2012.02.031`).
  - `DOI:10.3233/fi-2012-664`: `cc=3 returned=3` (`arXiv:2612.12821`, `1701.07463` / `j.tcs.2017.02.033`, `978-3-642-40193-0_13`).
- **`OpenCitations v2`:** `doi:10.3233/fi-2012-664` (`2/2`: `j.tcs.2017.02.033`, `978-3-642-40193-0_13`), `doi:10.1016/j.ejc.2014.10.001` (`13/13`; `arxiv:math/0701421` returns `400`).
- **Direct `#1245` `.src` reads:**
  - `0811.3500.src` (`pibbet.tex`): cites Genest only at L631–632 (11-vertex graphs), L842 (reduced pivot sequences), L898 (Lemma 1.2.11).
  - `1103.4334.src` (`JournalVersion.tex`): cites Genest only in bibliography (L833); studies matrix reductions / signed-graph posets.
  - **`2612.12821.src`** (Dec 2026, twist polynomials of binary delta-matroids): cites `BH2012` (`10.3233/fi-2012-664`) at L502–503 strictly for looped-vertex local complementations / inversion of nonsingular matrices with nonzero diagonal entry in every block.
  - `1701.07463.src` (Brijder 2017, sorting by reversals): `0` hits on Genest/bicoloured/complementation sets.

## 4. `#1194` GitHub Issues / Repos & Archives
- **`api.github.com/search/issues` (all `HTTP 200`):**
  - `"0701421" Genest` (`7` unrelated npm/dep PRs), `"complementation sets" Genest` (`0`), `"bicoloured graph" "complementation"` (`0`), `"parity class" "local complementation"` (`1` unrelated `pnp#329`), `"local complementation" "Q_3" OR "K_{4,4}" "bijection"` (`7` unrelated: Oum rank-width, Jacobian delta-matroids, K3 lattice, etc.).
  - `repo:the-omega-institute/trureturing`: `"Genest" OR "0701421" OR "complementation sets"` (`5` unrelated).
  - `repo:facebookresearch/atlas-lean`: `"Genest" OR "0701421" OR "complementation sets"` (`5` unrelated).
- **`api.github.com/search/repositories` (all `HTTP 200`):** `"0701421"` (`0`), `"complementation sets"` (`3` unrelated Ruby/Hamming/Venn repos), `"local complementation" Genest` (`0`).
- **Figshare (`POST`):** `0701421` (`0`), `complementation sets Genest` (`0`).
- **HexagonMath:** `0701421` (`0`), `bicoloured complementation` (`0`), `Genest local complementation` (`0`).
- **Zenodo (quoted, `size=10`):** `"0701421"` (`1` unrelated: *Nostoc linckia*), `"complementation sets" "Genest"` (`170`, taxonomy: *Petter and Genest 1970*), `"bicoloured graph" "complementation"` (`564`, top 5 unrelated incl. `3757948` quantum graph-state mapping tool).
- **Web searches (`search_web`):** 4 queries covering `lri.fr` *"On the complementation orbits of graphs"* (Genest ~2005; Kotzig/Sabidussi orbits, interlace polynomial), `Brijder–Hoogeboom` (`fi-2012-664`), and `"invertible graph"` + `local complementation` + `Q_3`/`K_{4,4}`/`crown` → `0` disproofs.

## 5. Disclosed Residuals
- **`OA filter=cites:` `HTTP 429`:** `W7028269663` has `cited_by_count=5` (`2013:1, 2012:1`) vs `S2=2/2` (`3`-citation gap — **flag `W7028269663` in `watch/quota.txt`** for post-reset check).
- **`CR` `HTTP 429`** during this Gate 3 run (`S2 ARXIV:1103.4334` & `0811.3500` also `429`).
- Unread paywalled/external full texts: `10.3233/fi-2012-664` (full OA abstract read), `10.1016/j.ejc.2014.10.001`, `10.1016/j.dam.2011.07.007` (arXiv `.src` read), `10.1016/j.tcs.2012.02.031` (arXiv `.src` read), `lri.fr` *"On the complementation orbits of graphs"* full PDF (search snippets only), and Springer chapters (`10.1007/978-3-662-55751-8_5`, `10.1007/978-3-642-40193-0_13`).
