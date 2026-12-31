# Blind Adversarial Audit: `lubiw-1707.00219-cap-unfolding`

- **Auditor:** `neon-audit-3` (`2026-12-31`, strictly blind — `notes/` not listed, opened, or read; board `#1099` not read)
- **Verdict:** **`AUDIT PASS`** (zero fatal or major defects; 5 minor editorial/citation nits listed in Section 5)
- **Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`
- **Primary source verified:** `tools/.arxiv_cache/eprint/1707.00219/AngMono.tex` (`arXiv:1707.00219v1`, latest version confirmed via `.venv/bin/python tools/arxiv_fetch.py query --id-list 1707.00219`; *CCCG 2017*)

---

## 1. Verbatim Problem & Definition Verification (`AngMono.tex`)

All quoted passages and definitions match `AngMono.tex` accurately:

1. **Conjecture (`AngMono.tex:777–782`):**
   > *"For an acutely triangulated convex cap $C$ with sufficiently small $\Phi$ bounding face normals, the spanning forest $\mathcal{F}_\bot$ resulting from Algorithm 1 lifts to a cut forest $\mathcal{F}$ that edge-unfolds $C$ without overlap."*
   Matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
2. **Closed wedge `W(\beta, v)` (`AngMono.tex:176–181`):** Explicitly states *"$W$ is closed along (i.e., includes) both rays, and has angular width of $90^\circ$."* A $\beta$-monotone path (`L183–189`) allows any edge vector in $W(\beta, v)$ (for $\beta = 45^\circ$, both $\Delta x \ge 0$ and $\Delta y \ge 0$).
3. **Quadrants (`AngMono.tex:616–623`):** Explicitly sets origin at an interior vertex $s$, with $Q_0$ coincident with $W(45^\circ, s)$, closed along the $+x$-axis, open along the $+y$-axis, including $s$; $Q_1, Q_2, Q_3$ rotated analogously without $s$. Matches `COUNTEREXAMPLE.md:62` and `verify.py:258–267` exactly.
4. **Algorithm 1 (`AngMono.tex:640–675`):** Loops over $j \in \{0, 1, 2, 3\}$ and $v \in Q_j$; if $v \notin F_j$, executes *"Grow $\beta_j$-path $p$ from $v$. Stop when $p$ reaches a vertex in $F_j$, or reaches $\partial G$."*
   - **No hidden restrictions:** A full-file grep of `AngMono.tex` confirms **no** general-position assumption, **no** prohibition on axis-aligned edges or $90^\circ$ turns, **no** tie-breaking rule inside $W(\beta_j, v)$ (no "most-radial", "shortest", "unique", or "strictly interior" clause; indeed footnote at `L785–789` notes the output depends on ordering choices), and **no** restriction requiring $s$ to be the highest vertex/apex (`L219, 486, 616` explicitly allow an arbitrary vertex $s$).
   - **Note on non-triviality / `< 90°` open-wedge robustness:** In `C(\varepsilon)` itself, $s = v_0 = (0,0)$ has $h_0 = 2975$ (below the highest vertex $v_6 = (-25, 24)$ with $h_6 = 4224$), $W(45^\circ, v_0)$ contains $\{v_1, v_3\}$, and $W(45^\circ, v_1)$ contains $\{v_2, v_4\}$; thus choosing $v_0 \to v_1 \to v_2$ is one completely valid nondeterministic execution of Algorithm 1 (and note every step of `verify.py`'s forest stays strictly inside $Q_j$, avoiding even Lubiw–O'Rourke's minor `+y`-axis edge case at $s$ in Lemma 8, `L694`). Moreover, the failure is **not** merely a closed-wedge artifact: in our independent check below, perturbing $p_1 = (14, 1000\varepsilon^2)$ and $p_2 = (14 + 2000\varepsilon^2, 14)$ places $v_0 \to v_1 \to v_2$ strictly inside the **open** wedge $(0^\circ, 90^\circ)$ with turn angle strictly $< 90^\circ$ and $\alpha_{\max} < 84^\circ$, and $\ell_1 \in \operatorname{int}(T_R)$ **still** holds (while the unperturbed closed-wedge $C(\varepsilon)$ achieves the even stronger refutation where the 2D base triangulation is fixed independently of $\varepsilon$, refuting `AngMono.tex:768–770` directly).
5. **Convex cap definition (`AngMono.tex:721–731`):** $C = P \cap H$ for a convex polyhedron (surface) $P$ and upper halfspace $H = \{z \ge 0\}$ with $\phi(f) \le \Phi < 90^\circ$ and all face angles strictly acute. Confirmed satisfied for every $\varepsilon \in (0, 10^{-3}]$.

---

## 2. Line-by-Line Mathematical Verification of `COUNTEREXAMPLE.md`

1. **Lemma 1 (Geometry, convexity, slope, acuteness):** **Verified.**
   - **Coordinates & triangulation:** Confirmed all 58 points distinct, `PTS[0..5]` match text verbatim, `V = 58, E = 151, F = 94, \chi = 1`, `2*Area = 26052`, strictly convex 20-gon boundary `38..57`. Beyond `verify.py`, our independent script confirmed `0` boundary ears (all 20 boundary-edge triangles have a strictly interior third vertex with $h > 0$), all 58 vertex links are single cycles (interior) or single arcs (boundary), and `0` proper edge crossings among all 151 edges.
   - **Fold-determinant sign (`COUNTEREXAMPLE.md:45`):** For CCW $(a, b, c)$ ($\det_3(p_a, p_b, p_c) > 0$) and CCW $(b, a, d)$ ($\det_3(p_a, p_b, p_d) < 0$), $((V_b - V_a) \times (V_c - V_a)) \cdot (V_d - V_a) = \varepsilon\,\operatorname{fold}(a,b;c,d) < 0$ (max $-12936 < 0$), so every adjacent vertex $V_d$ lies strictly below the plane of $(V_a, V_b, V_c)$. Since $C_\bot$ is convex and all 20 boundary-edge triangles have strictly positive height at their interior third vertex, intersecting the 94 lower face halfspaces with $\{z \ge -1\}$ yields a compact convex polyhedron $P(\varepsilon)$ whose upper surface above $\{z \ge 0\}$ is precisely $C(\varepsilon)$.
   - **Slope bound:** Cramer's rule in `verify.py:216–222` is exact, and $\phi_T(\varepsilon) = \arctan(\varepsilon\|g_T\|) \le 130\,\varepsilon$ holds for all $\varepsilon > 0$ (consistent with $\|\nabla h\| \le 2R = 130$ on the disk).
   - **All-$\varepsilon$ strict acuteness:** The 3D corner dot product $C + ab t$ is affine in $t = \varepsilon^2 \in [0, 10^{-6}]$, so $C > 0$ and $10^6 C + ab > 0$ certify strict acuteness for every $\varepsilon \in (0, 10^{-3}]$ across all 282 corners. Min 2D $\cos^2 = 484/33973 > 1/81$ ($\max \theta_{2\mathrm{D}} \approx 83.145^\circ < \arccos(1/9) \approx 83.621^\circ$).
2. **Lemma 2 (Algorithm 1 & forced local degrees):** **Verified.**
   - Every edge of $F_0, F_1, F_2, F_3$ stays in $Q_j$ and $W(\beta_j, \cdot)$; the 4 quadrant forests are pairwise vertex-disjoint; $|F| = 38$ edges form 12 acyclic boundary-rooted trees spanning all 38 interior vertices; the 93 uncut interior edges form a single dual spanning tree of all 94 triangles.
   - No $u \in Q_0 \setminus \{p_0, p_1\}$ satisfies $p_0 \in W(45^\circ, u)$ or $p_1 \in W(45^\circ, u)$, and $Q_1, Q_2, Q_3$ cannot enter $Q_0$, so $\deg_{\mathcal{F}}(p_0) = 1$ (only $(0,1)$) and $\deg_{\mathcal{F}}(p_1) = 2$ (only $(0,1), (1,2)$) in every valid completion.
3. **Section 4.1 (Unfolding orientation & containment criterion (1)–(3)):** **Verified.**
   - Starting at $u_0 = (0,0)$, $r_1 = (L_{01}, 0)$ and sweeping CW around $u_0$ through all 6 faces of $\text{Fan}_0$ (total angle $2\pi - \omega_0$) places $\ell_1$ at polar angle $-(2\pi - \omega_0) \equiv +\omega_0$, giving $\ell_1 - r_1 = 2 L_{01}\sin(\omega_0/2)\,(-\sin(\omega_0/2), \cos(\omega_0/2))$, so $\|\ell_1 - r_1\| = 2 L_{01}\sin(\omega_0/2)$ and $\arg(\ell_1 - r_1) = \frac{\pi}{2} + \frac{\omega_0}{2}$ — sign and magnitude exact.
   - Starting from $r_1 \to u_0$ (angle $\pi$) and sweeping CCW around $r_1$ through the 4 faces of $\text{Fan}_1^+$ (total angle $\frac{3\pi}{2} + \delta_1$) places $r_1 \to r_4$ at $\frac{\pi}{2} + \delta_1 - \theta_R$ and $r_1 \to r_2$ at $\frac{\pi}{2} + \delta_1$ — sign exact.
   - Since any point in the open angular sector strictly within distance $h_R(\varepsilon)$ of $r_1$ lies strictly inside $T_R = (r_1, r_4, r_2)$, criterion (3) is sound.
4. **Lemma 3 (Corner-angle derivative & MVT bounds):** **Verified algebraically.**
   - Differentiating $(C + abt)(PQ)^{-1/2}$: $2ab(AB + (Ab^2 + Ba^2)t + a^2b^2t^2) - (C + abt)(Ba^2 + Ab^2 + 2a^2b^2t) = [2ABab - C(Ba^2 + Ab^2)] + ab(Ab^2 + Ba^2 - 2Cab)t = -2N_0 + 2N_1 t$ (the $2a^3b^3 t^2$ terms cancel). Dividing by $-\sin\theta(t) = -\sqrt{S^2 + Dt}/\sqrt{PQ}$ yields (4) identically.
   - Monotonicity of $W(t)$, $(S + DT_0/(2S))^2 \ge S^2 + DT_0$, and signed endpoint bounds $L, U$ are exact.
5. **Theorem 4 & Table:** **Verified.**
   - Independent exact `fractions.Fraction` evaluation confirms **all 36 numeric approximations** in the table of `COUNTEREXAMPLE.md` match to 2 decimal places (including $\omega_0/\varepsilon^2 \in [732.8734, 856.3065] \subset (732, 857)$ and $\delta_1/\varepsilon^2 \in [1318.5042, 1553.8138] \subset (1318, 1554)$, giving $366 < \frac{1}{2}\omega_0/\varepsilon^2 < 428.5 < 1318 < \delta_1/\varepsilon^2 < 1554$, a $> 3\times$ uniform margin).
   - Lower angular inequality: $A_R = 410, B_R = 196, C_R = 154, S_R = 238$, $2C_R^2 = 47432 < 80360 = A_R B_R \implies \theta_R(\varepsilon) \ge \theta_R(0) > \frac{\pi}{4} > \frac{3}{4} > 1554 \cdot 10^{-6} > \delta_1(\varepsilon)$.
   - Radial inequality: $h_0 = 2975, h_1 = 2079, h_1 - h_0 = -896$, $L_{01} < 15$, $\|\ell_1 - r_1\| < 0.012855 < 1$; $h_2 = 2583, h_4 = 893, h_2 - h_4 = 1690$, $100(298 + 1690^2 \cdot 10^{-6}) = 30085.61 < 56644 = 238^2 \implies h_R > 10$.
   - $\ell_1 \in \operatorname{int}(T_R)$ implies $T_L \cap T_R$ contains a non-degenerate circular sector around $\ell_1$ of strictly positive 2D area.

---

## 3. Independent 80-Digit Rigid 3D Unfolding Simulation

An independent Python script (`scratch/audit_lubiw1707/check.py`, `decimal` precision 80 digits) unfolded **all 94 triangles** rigidly from 3D edge lengths along the dual spanning tree and computed exact barycentric coordinates of $\ell_1$ in $T_R = (r_1, r_4, r_2)$ plus exact Sutherland–Hodgman intersection area $\operatorname{Area}(T_L \cap T_R)$:

| $\varepsilon$ | Max edge-length error | Barycentric $(\lambda_{r_1}, \lambda_{r_4}, \lambda_{r_2})$ of $\ell_1$ in $T_R$ | $\operatorname{Area}(T_L \cap T_R)$ |
| :--- | :--- | :--- | :--- |
| $10^{-3}$ | $3.00 \times 10^{-78}$ | $(0.999204330118,\; 6.784582 \times 10^{-7},\; 7.949914 \times 10^{-4})$ | $6.687511 \times 10^{-11}$ |
| $10^{-4}$ | $2.00 \times 10^{-78}$ | $(0.999991996274,\; 6.792573 \times 10^{-11},\; 8.003658 \times 10^{-6})$ | $6.667455 \times 10^{-19}$ |
| $10^{-6}$ | $2.00 \times 10^{-78}$ | $(0.999999999200,\; 6.792645 \times 10^{-19},\; 8.004204 \times 10^{-10})$ | $6.667233 \times 10^{-35}$ |
| $10^{-9}$ | $2.00 \times 10^{-78}$ | $(1.000000000000,\; 6.792645 \times 10^{-31},\; 8.004204 \times 10^{-16})$ | $6.667233 \times 10^{-59}$ |

All three barycentric coordinates are strictly positive at every tested $\varepsilon$ (matching the predicted $\Theta(1), \Theta(\varepsilon^4), \Theta(\varepsilon^2)$ and area $\Theta(\varepsilon^8)$ scaling).

**Open-wedge (`< 90°`) perturbation check:** Shifting $p_1 = (14, 1000\varepsilon^2)$ and $p_2 = (14 + 2000\varepsilon^2, 14)$ (so both $v_0 \to v_1$ and $v_1 \to v_2$ have $\Delta x > 0, \Delta y > 0$ strictly inside the open wedge and $\langle v_{01}, v_{12} \rangle > 0$, turn angle strictly $< 90^\circ$) still produces strictly positive barycentric coordinates at $\varepsilon = 10^{-3}$ ($\lambda_{r_4} \approx 5.38 \times 10^{-7}$), $10^{-4}$ ($5.38 \times 10^{-11}$), and $10^{-6}$ ($5.38 \times 10^{-19}$).

---

## 4. `verify.py` and Hygiene Check

- `.venv/bin/python -B -W error -u targets/lubiw-1707.00219-cap-unfolding/verify.py`: exited **`0`**, all 7 checks passed (`ALL 7 EXACT INTEGER CHECKS PASSED`).
- AST check: `ast.Div` = `[]`, `float` constants = `[]`, `math` attributes accessed = `['gcd']` (solely pure-integer `math.gcd` at line 74). No tautological checks found; all coordinates/triangles are non-trivial and consistent.
- `COUNTEREXAMPLE.md` hygiene: balanced `$$` (`44`) and inline `$` (`848`), `0` `file://` links, `0` `notes/` references, `0` worker names, `0` board `#NNN` references, all 9 links are relative `[verify.py](verify.py)`.

---

## 5. Minor Non-Blocking Nits (No Fatal/Major Defects)

1. **Citation page range (`COUNTEREXAMPLE.md:168`) & approximate constant (`L18`):** O'Rourke (*SoCG 2018*, LIPIcs vol. 99, `doi:10.4230/LIPIcs.SoCG.2018.64`) is published on pages `64:1–64:14` (not `64:1–64:15`). Also `L18` writes $\Phi \le 0.36\sqrt{\alpha}$ while the `arXiv:1707.01006v4` abstract writes $\Phi \approx 0.36\sqrt{\alpha}$ (and note the internal $\theta = 90^\circ - \alpha'$ remark was not verified inside the `1707.01006` PDF body during this audit).
2. **Boundary wording (`COUNTEREXAMPLE.md:11`):** *"exact horizontal circular boundary in $\{z = 0\}$"* is slightly informal for a piecewise-linear strictly convex 20-gon inscribed in a horizontal circle in $\{z = 0\}$ (correctly stated in §2.1).
3. **Undefined shorthand (`COUNTEREXAMPLE.md:45`):** $\det_3(p_a, p_b, p_c)$ is not written out inline (defined explicitly in `verify.py:114`).
4. **Line-range slack (`COUNTEREXAMPLE.md:16`):** Algorithm 1 spans `AngMono.tex:640–675` (cited as `L639–680`).
5. **Comment wording (`verify.py:420`):** Comment says denominator $W(t)$ is *"strictly increasing in $t$"*; Lemma 3 (`COUNTEREXAMPLE.md:112`) correctly states *"non-decreasing"* (valid even when $a = b = D = 0$).
