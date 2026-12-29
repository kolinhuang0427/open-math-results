# Independent Gate 1 Check — `haesevoets-0810.5725-center-of-mass` (`check-3`)

**Verdict: PASS** — Zero blocking defects. Primary-source statement, macro expansions, Lemmas 1–3 (parabolic coding, exact area/vertex centroid `\mathrm{MAJ}_{2r}` reduction, Collins CAD-to-`\mathrm{AC}^0` collapse), Theorem 1 (`\mathrm{MAJ}_{2r} \notin \mathrm{AC}^0`), clean-room checks, and author `verify.py` all verify cleanly.

## 1. Primary-Source Statement & Charter Check
- **Source fetched:** `arXiv:0810.5725` via `tools/arxiv_fetch.py` (`abs/0810.5725.html`: `v1` 2008-10-31, `v2` 2008-11-01; unpacked `/tmp/0810_5725/triangle-logic.tex`, 2628 lines).
- **CrossRef verified:** `10.1007/978-3-540-25954-1_4` (`Sofie Haesevoets`, `52-73`, `2004`, `c=0`); `10.1007/s10707-020-00402-1` (`Sofie Haesevoets`, `Bart Kuijpers`, `Peter Z. Revesz`, `24:849-879`, `2020-05-19`, `c=0`).
- **Verbatim match:** `TARGET.md` L19–28 matches `triangle-logic.tex` L1587–1594 word-for-word; macro expansions `\foms` (`L44`) and `\sigPolyNoBr` (`L117`) match verbatim.
- **CHARTER L15:** Complete uniform proof (`\neg\exists\varphi\,\forall k > 3`) for both area-weighted lamina centroid and vertex centroid, with honest fixed-`k` and perimeter-centroid non-claims (`TARGET.md` L42, `PROOF.md` L9, L128–129). (Note: even under the filled-polygon representation `\mathrm{conv}(P)`, the corner set `P` is `FO(+, *, <)`-definable as extreme points, so both encodings are equivalent.)

## 2. Proof Audit (Line-by-Line)
- **Lemma 1 (`PROOF.md` L27–36):** Strict convexity determinant `(t_2-t_1)(t_3-t_1)(t_3-t_2) > 0`, `|P(S_A)| = 2r + 1 + |A| >= 5`, `|Q(S_A)| = |P| + 1 >= 6`, `12r > 6r`, and `FO(+, *, <, 0, 1, S)` definitions `\mu, \pi_P, \pi_Q`: **SOUND.**
- **Lemma 2 (`L38–65`):**
  - Shoelace + cubic telescoping `3 t_j t_{j+1}(t_{j+1}-t_j) = (t_{j+1}^3 - t_j^3) - (t_{j+1}-t_j)^3` + block cubes (`9` vs `27`) -> `Area(conv(P(S_A))) = 36r^3 - 9r + 3|A| > 0` (`r >= 2`). **SOUND.**
  - Diagonal `v_0 v_N` (`y = 6rx`) separates `conv(P)` (`t^2 < 6rt`) from `q = (12r, 144r^2)` (`144r^2 > 72r^2`); `Area(\Delta) = 216r^3`, `c_x(\Delta) = 6r > c_x(P)`, additivity yields `6z^3(z - c_x(Q)) >= (z^3 - 6z)(c_x(Q) - c_x(P)) <=> |A| >= r` (`z = 6r`). **SOUND.**
  - Vertex centroid yields `2(2z - c_x^v(Q)) >= (z + 2)(c_x^v(Q) - c_x^v(P)) <=> |A| >= r`. **SOUND.**
- **Lemma 3 (`L71–108`):** Rewriting `S(t(\bar x))` as `\exists w (w = t(\bar x) \land S(w))`, adding `x_i - u` (`0 <= u <= 6r`) keeps `|\mathcal{P}_M| = O(r)` and degree `<= D` constant; Collins CAD (`q` and `D` independent of `r`) gives `poly(r)` cells, fiber surjectivity, and sign invariance of both `\mathcal{P}` and `S(x_i)` (since `S_A \subseteq \{0..6r\}`); downward induction builds a non-uniform unbounded-fan-in circuit of depth `<= q + d_\theta` (constant) and size `O_\Psi(r^{K(\Psi)})`. **SOUND.**
  - *(Tiny optional nit: `L84` `N_{cells} <= \prod_{j=1}^q (2 D_j s_j + 1)` bounds leaf cells; counting all internal levels `0..q` multiplies by at most `(q + 1)`, still `O_\Psi(r^{K(\Psi)})`.)*
- **Theorem 1 (`L114–122`):** Combines Lemmas 1–3 with Ajtai (1983) / Furst–Saxe–Sipser (1984) / Håstad (1986) non-uniform `\mathrm{AC}^0` lower bound for `\mathrm{MAJ}_{2r}` (note `d = q + d_\theta >= 2` trivially since depth-1 cannot compute `\mathrm{MAJ}_{2r}`). **SOUND.**

## 3. Clean-Room & Author Verification
- **Clean-room script (`scratch/clean_check_haesevoets.py`, written strictly BEFORE reading author `verify.py`):** exit `0`:
  - `CLEAN_ROOM_HAESEVOETS_PASS: 95 parabolic polygons (r=2,3 exhaustive + r=4,5,10 boundary), area & vertex centroids + k=4 check` (independent fan triangulation via `fractions.Fraction`).
- **Author `verify.py` (`.venv/bin/python -B -W error -u targets/haesevoets-0810.5725-center-of-mass/verify.py`):** exit `0`:
  - `test_parabolic_maj(r=2..4,polygons=336,area+vertex)=OK test_fixed_k4(quads=3)=OK`
  - `PASS`
- **External AST audit:** `IMPORTS: []`, `AST_BAD: []`.
