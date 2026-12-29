# Aichholzer–Aigner–Aurenhammer–Čech Dobiášová–Jüttler–Rote (JGAA 2015) — Conjecture 1: Convexity of the Non-Intersecting Arc-Quadrangle Parameter Region

- **Slug:** `aichholzer-jgaa346-arc-quad-conj1`
- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T03:36:52Z`
- **Outcome:** `proved`
- **Owner:** `scout-3`
- **Updated:** `2026-12-27`
- **Age:** `11.9` years (published January 2015; submitted `2012-09-01`, accepted/issued `2015-01-01`; OJS metadata `DC.Date.modified=2024-03-16`)
- **Source:** Oswin Aichholzer, Wolfgang Aigner, Franz Aurenhammer, Kateřina Čech Dobiášová, Bert Jüttler, and Günter Rote, *"Triangulations with Circular Arcs"*, *Journal of Graph Algorithms and Applications* (*JGAA*) **19**, No. 1, pp. 43–65 (January 2015), regular issue, §8 (*Future Work*), p. 62, **Conjecture 1** (prelim. *GD 2011*, *LNCS* **7034**:296–307, 2012, `doi:10.1007/978-3-642-25878-7_29`).
- **Identifiers:** `doi:10.7155/jgaa.00346`, `jgaa:paper346`, `MR3321736`, `ISSN 1526-1719`
- **VoR PDF:** `https://jgaa.info/index.php/jgaa/article/download/paper346/2591` (`437,240` B, `23` pp., `== pp. 43–65`, `51,632` UTF-8 B, `51,018` chars, SHA-256 `b7178f223e7da2e21acf0e7442d60d4ae860e00eee3e51e2fbae3d8996228d45`; `0` errata/corrigenda/retractions; OJS landing lists `CC BY 4.0` and `© 2015`, while PDF p. 1 carries no copyright or CC footer).
- **Domain:** Computational geometry / graph drawing / inversive geometry (circular-arc triangulations).

## Verbatim Open Problem

From §8 (*Future Work*), p. 62 of the primary VoR PDF (`paper346.pdf`):

> *"For a convex quadrangle, let $a$ and $b$ be two sides that lie opposite to each other. Let the angle $\alpha$ be the deviation angle between the side $a$ and an arc spanned by its two endpoints. In the same way, define the angle $\beta$ for the side $b$.*
>
> ***Conjecture 1** In the parameter space of $\alpha$ and $\beta$, the set of parameter pairs which correspond to non-intersecting arc pairs forms a convex region."*

Following §2 (p. 46, Observation 1, eqs. (1)–(3)) and p. 48 (which allows corner angles $> \pi$), the admissible parameter space for a strictly convex counterclockwise quadrangle $ABCD$ with opposite sides $a = AB$, $b = CD$ and interior angles $\gamma_A, \gamma_B, \gamma_C, \gamma_D \in (0, \pi)$ is
$$\mathcal{B}_2 := (-\pi, \alpha_{\max}] \times (-\pi, \beta_{\max}], \qquad \alpha_{\max} := \min(\gamma_A, \gamma_B), \quad \beta_{\max} := \min(\gamma_C, \gamma_D),$$
where $\alpha = \phi_{AB} = -\phi_{BA}$ and $\beta = \phi_{CD} = -\phi_{DC}$ are the signed left-deviation angles (all four corner angles lie in $[0, 2\pi)$ and arcs are simple with sweep $< 2\pi$).

## Result Summary

**Affirmative proof of Conjecture 1** (**not externally peer-reviewed and not formalized in Lean 4**): for every strictly convex quadrangle $ABCD$, the non-intersecting set $S := \{(\alpha, \beta) \in \mathcal{B}_2 : \widehat{AB}(\alpha) \cap \widehat{CD}(\beta) = \emptyset\}$ is **convex** (and coincides with the set of pairs in $\mathcal{B}_2$ yielding a non-self-intersecting arc quadrangle with straight sides $BC, DA$). Its closure $K = \overline{S}$ in $[-\pi, \alpha_{\max}] \times [-\pi, \beta_{\max}]$ is compact and convex. Consequently, convexity also holds on every convex sub-domain of $\mathcal{B}_2$ (including corner angles in $[0, \pi]$, inward arcs $\alpha, \beta \ge 0$, and any linear angle-bound box from §2).

Proof outline (full self-contained proof in [`PROOF.md`](PROOF.md)):

1. **Wedge containment, endpoint disjointness, and lune foliation (Lemma 1):** On $\mathcal{B}_2$, neither endpoint of one arc lies on the opposite arc (nor inside the opposite inward lune), and for $\alpha, \beta > 0$ each open arc stays strictly inside the open wedge between lines $BC$ and $DA$.
2. **Conformal Möbius reduction (Lemma 2):** Sending $(A, B, C, D) \mapsto (0, 1, \infty, z = x + iy)$ maps the two supporting circles to a circle $C_a(t)$ through $0, 1$ ($t = t_0 + \alpha$) and a line $C_b(p)$ through $z$ ($p = p_0 - \beta$). The inversive separation function $G(t, p) = (1 - 2x)\sin t\sin p + 2y\sin t\cos p + \cos t\cos p$ satisfies $B_q^2 - 4\sin t \cdot C_q = 1 - G^2$, with $G = +1$ (resp. $G = -1$) corresponding to anti-parallel (resp. parallel) directed tangents, and $\nabla G \ne 0$ on $\overline{\mathcal{B}_2} \cap \{G = +1\}$ (even for concyclic quadrangles).
3. **Strict convexity of $\{G \ge 1\}$ cells (Lemma 3):** By SVD of $M = \bigl(\begin{smallmatrix}1-2x & 2y \\ 0 & 1\end{smallmatrix}\bigr)$, an invertible affine map $(\alpha, \beta) \mapsto (\xi, \eta)$ turns $G$ into $g(\xi, \eta) = \lambda_1\cos\eta + \lambda_2\cos\xi$ with $0 \le \lambda_1 - \lambda_2 \le 1 < \lambda_1 + \lambda_2$ and $\lambda_2 > 0$. The fundamental cell $C_0 = \{(\xi, \eta) \in [-\pi, \pi]^2 : g \ge 1\} = \{|\xi| \le \xi_{\max},\, |\eta| \le \phi(\xi)\}$ satisfies $\phi''(\xi) = -\frac{\lambda_2}{\lambda_1^2\sin^3\phi}\bigl(\lambda_1 X(1-Y^2) + \lambda_2 Y(1-X^2)\bigr) < 0$ everywhere on $(-\xi_{\max}, \xi_{\max})$, so every cell of $\{G \ge 1\}$ is compact and strictly convex.
4. **No $G = -1$ tangencies (Lemma 4):** All sign cases of $(\alpha, \beta) \in \mathcal{B}_2$ (plus the boundary rays $\alpha = -\pi, \beta = -\pi$) rule out $G = -1$ arc tangencies via inscribed-angle bounds, an exact line-intercept formula for $(+, -)$, polar-angle ordering for $(-, 0)$, and an explicit inversion determinant identity for $(-, -)$.
5. **Path-connectedness and global convexity (Lemma 5 & Main Theorem):** Every $(\alpha, \beta) \in S$ connects to $(0, 0)$ by an axis-parallel L-path inside $S$, so $K = \overline{S}$ is compact and connected. Every point of $K$ (including boundary/corner points and trapezoids) is locally convex, so the Tietze–Nakajima theorem implies $K$ is convex; strict convexity of the $\{G \ge 1\}$ cells then implies $S$ is convex.

**Scope and non-claims:** Assumes a strictly convex quadrangle $ABCD$ with straight adjacent sides $BC, DA$ and the paper's non-negative-angle condition ($\alpha \le \alpha_{\max}, \beta \le \beta_{\max}$). If negative corner angles are allowed on the unrestricted domain $(-\pi, \pi)^2$, convexity fails: for the rectangle $2 \times \tfrac{1}{2}$ with $\alpha = -\pi + 2\arctan(\tfrac{1}{10})$, both $\beta_3 = 2\arctan(\tfrac{1}{10})$ and $\beta_1 = \pi - 2\arctan(\tfrac{1}{20})$ yield disjoint arcs while the intermediate angle $\beta_2 = \pi - 2\arctan(\tfrac{1}{5})$ (exact $(5, 12, 13)$ triple) yields an intersection strictly inside both open arcs at $y = -\tfrac{43}{122} < 0$.

## Novelty and Prior-Art Summary

- **Local dedup (`3,671` targets + `RESULTS.md`):** `0` same-paper siblings (`jgaa.00346=0`, `paper346=0` in `RESULTS.md`; existing `aichholzer-*` targets cover distinct papers `0705.3820` and `dmtcs525`).
- **`KW_HITS` (`novelty_grep.py`):** `2` lines across `2/963` files (excluding `"Rote"`): `1` own `aichholzer-dmtcs525` entry and `1` unrelated lattice-collinearity entry — `0` relevant hits.
- **Citation closure (`OCv2=4`; *GD 2011* prelim `LNCS 7034`:296–307 `OCv2=0`):**
  - Scanned full text of Eppstein–Frishberg–Osegueda (`10.1016/j.comgeo.2023.101982`, `arXiv:2107.03615`, `12` pp., `405,879` B, SHA-256 `6420e60c364c86acb37dc6ebb461f41117e554e008e679e7220fe94759a8bf6f`): cites `jgaa.00346` (`MR3321736`) as background only; `0` hits for `conject`/`convex`/`parameter space`.
  - Disclosed closed/unretrieved unrelated citers (`3` of `4`): Kpogli et al. (2017, `10.3844/ajeassp.2017.835.846`, FEM/BEM meshing), Vráblíková et al. (2024, `10.1016/j.cam.2024.115891`, polygon rolling motions), Kilian et al. (2023, `10.1145/3618345`, 3D meshes with spherical faces).
- **Registries and web searches:** HAL (`0`), DataCite (`0`), Zenodo (`0`), Figshare (`0`), isitsolved (`0` relevant), lefttosolve (`0`), hexagonmath (`11,370` URLs, `0` relevant), and `19` targeted web searches (covering `GD 2011`, `MR3321736`, coauthor pages, Möbius/Lombardi/circular-arc synonyms) found `0` prior resolutions of Conjecture 1.

## Verification Artifacts

- **Complete proof:** [`PROOF.md`](PROOF.md) (not externally peer-reviewed and not formalized in Lean 4).
- **Pure-integer verification script:** [`verify.py`](verify.py) (run with `.venv/bin/python -B -W error -u targets/aichholzer-jgaa346-arc-quad-conj1/verify.py`; AST-clean, zero floats/division/modulo/power/trig). Verifies finite pure-integer polynomial identities, rational-grid curvature $F > 0$ decompositions, the $(-, -)$ inversion determinant identity, the $(+, -)$ Weierstrass intercept identity, unit-square $G$ values, and the exact rational intersection $y = -\tfrac{43}{122} < 0$ for the unrestricted rectangle $2 \times \tfrac{1}{2}$ remark. *Finite algebraic sanity only — not a formal proof in Lean 4.*
