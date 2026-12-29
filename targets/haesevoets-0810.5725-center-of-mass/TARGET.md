---
id: haesevoets-0810.5725-center-of-mass
source: "Sofie Haesevoets & Bart Kuijpers, A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data, arXiv:0810.5725v2 (2008-11-01), triangle-logic.tex ll. 1587-1591 (see also LNCS 2004 doi:10.1007/978-3-540-25954-1_4 & GeoInformatica 24:849-879, 2020 doi:10.1007/s10707-020-00402-1)"
status: reported
reported_utc: 2026-12-29T08:08:26Z
owner: scout-1
updated: 2026-12-22T21:55:00Z
identifiers:
  arxiv: 0810.5725v2
  doi: 10.1007/s10707-020-00402-1
  doi_lncs2004: 10.1007/978-3-540-25954-1_4
---

# Proof of Conjecture 1 (`conj-centerom`): Center of Mass of Convex Polygons Is Not Expressible in $\mathrm{FO}(+, \times, <, 0, 1)$

## Primary Statement (verbatim)

From Sofie Haesevoets and Bart Kuijpers, *A triangle-based logic for affine-invariant querying of spatial and spatio-temporal data*, `arXiv:0810.5725v2` (`2008-11-01`, `triangle-logic.tex`, 18.1 years old; related versions: *Constraint Databases*, LNCS, 2004, `doi:10.1007/978-3-540-25954-1_4`, and with P. Z. Revesz, *GeoInformatica* **24**:849–879, 2020, `doi:10.1007/s10707-020-00402-1`), `ll. 1587–1594`:

```latex
\begin{conjecture} \rm\label{conj-centerom} 
Let $P = \{\vect{a}_1, \vect{a}_2, \ldots, \vect{a}_k\}$ be a set of corner points that represent a
convex polygon. Assume that $k
> 3$. The center of mass of the polygon represented by $P$ cannot be expressed in \foms{\sigPolyNoBr}.\qed
\end{conjecture}

Remark that the center of mass of an arbitrary set of points is not expressible in
\foms{\sigPolyNoBr}.
```

Exact macro expansions from `triangle-logic.tex` `ll. 44, 117`:
- `\foms{...}` = `{\rm FO}({...})`
- `\sigPolyNoBr` = `$+$, $\times$, $<$, $0$, $1$`

## Resolution Summary

**YES — Conjecture 1 is TRUE** (under the intended uniform reading: no single $\mathrm{FO}(+, \times, <, 0, 1)$-formula defines the center of mass across all convex $k$-gons with $k > 3$; for any *fixed* $k$, it is trivially definable via triangulation, verified for $k = 4$). Proved in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/haesevoets-0810.5725-center-of-mass/PROOF.md) and checked in [verify.py](file:///Users/kolin/Documents/open-math/targets/haesevoets-0810.5725-center-of-mass/verify.py) for **both** standard notions — the **area-weighted lamina centroid** and the **vertex centroid**:

- **Lemmas 1–2 (Parabolic coding + exact $\mathrm{MAJ}_{2r}$ reduction):** Encode any $A \subseteq \{1, \dots, 2r\}$ ($r \ge 2$) as $S_A = \{0\} \cup \{3i - 1 : i \in A\} \cup \{3i : 1 \le i \le 2r\}$ and form strictly convex polygons $P(S_A) = \{(t, t^2) : t \in S_A\}$ ($|P| \ge 5$) and $Q(S_A) = P(S_A) \cup \{(12r, 144r^2)\}$. Cubic telescoping yields $\mathrm{Area}(\mathrm{conv}(P(S_A))) = 36r^3 - 9r + 3|A|$, while adjoining $(12r, 144r^2)$ adds a triangle of area $216r^3$ and centroid $x$-coordinate $6r > c_x(P(S_A))$. Thus any $\mathrm{FO}(+, \times, <, 0, 1)$-formula for either center of mass yields a single $\mathrm{FO}(+, \times, <, 0, 1, S)$-sentence $\Psi(S)$ deciding $\mathrm{MAJ}_{2r}(A) \iff |A| \ge r$ via $6z^3(z - x_2) \ge (z^3 - 6z)(x_2 - x_1)$ (area) or $2(2z - x_2) \ge (z + 2)(x_2 - x_1)$ (vertex), where $z = \max(S_A) = 6r$.
- **Lemma 3 (CAD-to-$\mathrm{AC}^0$ collapse):** By Collins's Cylindrical Algebraic Decomposition (1975) applied to $\mathcal{P} \cup \{x_i - u : 1 \le i \le q,\, 0 \le u \le 6r\}$, any fixed $\mathrm{FO}(\mathbb{R}, +, \times, <, 0, 1, S)$-sentence $\Psi(S)$ restricted to $S_A \subseteq \{0, \dots, 6r\}$ is computed by an unbounded-fan-in Boolean circuit of constant depth and $\mathrm{poly}(r)$ size ($\mathrm{AC}^0$).
- **Theorem 1:** Contradicts $\mathrm{MAJ}_{2r} \notin \mathrm{AC}^0$ (Ajtai 1983; Furst–Saxe–Sipser 1984; Håstad 1986).

**Non-claims:** Does not claim fixed-$k$ undefinability (for fixed $k$, triangulation expresses it); does not address perimeter-weighted centroids.

## Verification Receipt

- `.venv/bin/python -B -W error -u targets/haesevoets-0810.5725-center-of-mass/verify.py` -> exit `0`, `test_parabolic_maj(r=2..4,polygons=336,area+vertex)=OK test_fixed_k4(quads=3)=OK`, `PASS`.
- AST audit: `IMPORTS: [] AST_BAD: []` (0 imports, 0 floats, 0 `/`, `//`, `**`, `%`).

## Gate 1 Novelty Receipt (`2026-12-22T21:54Z`)

- `targets/` uniqueness: claimed `2026-12-22T21:51:53Z` (renamed from `kuijpers-*` to first-author `haesevoets-0810.5725-center-of-mass`).
- `novelty_grep.py` (`0810.5725`, `conj-centerom`, `center of mass`, `Kuijpers`): `0` relevant hits (`1` unrelated BFSS quantum mechanics line).
- `isitsolved_watch.py query --no-fail`: `0810.5725` (`{}`), `Kuijpers` (`{}`), `Moelans` (`{}`), `center of mass` (`22` unrelated physics/additive-basis hits).
- `CrossRef`: `10.1007/s10707-020-00402-1` (*GeoInformatica* 2020, `cited_by=0`), `10.1007/978-3-540-25954-1_4` (*Constraint Databases* LNCS 2004, `cited_by=0`).
- `OCv2`: `0` on `10.1007/s10707-020-00402-1`, `0` on `10.1007/978-3-540-25954-1_4`.
- `DataCite`: `0`. `Zenodo`: quoted `"0810.5725"` -> `0`, `Haesevoets AND Kuijpers` -> `0`. `Palomar CC0`: `0` hits. `HAL`: `0`. `Figshare`: `0` relevant (9 unrelated). `GitHub`: `"0810.5725" OR ("Haesevoets" "Kuijpers")` issues -> `0`; repos `"0810.5725"` -> `0`.
- `search_web`: `3` queries (`Haesevoets`/`Kuijpers`/`Revesz`, `GeoInformatica 2020`, `0810.5725` center of mass) -> `0` prior proofs found.
- Residuals: `S2` `429`, `OA` `429` (`filter=cites:` daily quota until `~2026-12-23T04:40Z`), `HX` unchecked this pass, paywalled Springer VoRs (`GeoInformatica 2020`, `LNCS 2004`).
