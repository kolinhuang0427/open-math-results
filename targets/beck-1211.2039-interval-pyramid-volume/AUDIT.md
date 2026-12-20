# Blind Adversarial Audit — `targets/beck-1211.2039-interval-pyramid-volume`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-12-20`
- **Verdict:** **`PASS`**
- **Target:** Matthias Beck, Jessica De Silva, Gabriel Dorfsman–Hopkins, Joseph Pruitt, and Amanda Ruiz, *"The combinatorics of interval-vector polytopes"*, `arXiv:1211.2039v2` (2013-08-12; `v1` 2012-11-09) / *Electronic Journal of Combinatorics* **20**(3) (2013), #P22 (`doi:10.37236/2997`), Section 6, Conjecture 17 (`IntervalVectorPolytopes.tex` L989–996, **14.1 yrs**).
- **Claimed settlement:** **PROVED (`TRUE`) unconditionally** across the paper's entire pyramidal regime $1 \le i \le n/2, n \ge 3$ (plus $i = 0, n \ge 2$ and degenerate $(2, 1) \mapsto 0$): explicit geometric triangulation of the $2i$-dimensional base $\mathcal{B}$ into $2^i$ $2i$-simplices $B_S$ and (via iteratively pyramiding $e_{i+1}, \ldots, e_{n-i}$) of $\mathcal{P}_n(\mathcal{I}_{1, n-i})$ into $2^i$ full-dimensional $n$-simplices $\widetilde{\Delta}_S$, each of normalized volume $n - (i+1)$, giving $\operatorname{vol}(\mathcal{P}_n(\mathcal{I}_{1, n-i})) = 2^i(n - (i+1))$.

---

## 1. Blind-Audit Scope

Read **only**:
- `targets/beck-1211.2039-interval-pyramid-volume/TARGET.md`
- `targets/beck-1211.2039-interval-pyramid-volume/PROOF.md` (all 139 lines)
- `targets/beck-1211.2039-interval-pyramid-volume/verify.py` (all 268 lines)
- `targets/beck-1211.2039-interval-pyramid-volume/notes/check-2-report.md`
- `targets/beck-1211.2039-interval-pyramid-volume/notes/novelty-gate2-watch-2.md`
- Primary source `tools/.arxiv_cache/eprint/1211.2039.src` (`IntervalVectorPolytopes.tex`, L1–260 and L840–1004).

Did **not** modify any author files.

---

## 2. Exact Statement & `CHARTER.md` L15 Verification

Verified verbatim against `1211.2039.src` (`IntervalVectorPolytopes.tex`):
- **Definitions (L108–122, L220):** Interval vectors $\alpha_{a, b} = \sum_{q=a}^b e_q$, $\mathcal{I}_{1, n-i}$, $\mathcal{P}_n(\mathcal{I}_{1, n-i}) = \operatorname{conv}(\mathcal{I}_{1, n-i})$, and *volume* = *normalized volume* ($d! \cdot \operatorname{Vol}_d$). Matches `TARGET.md` L31–34 verbatim.
- **Proposition 16 & Conjecture 17 (L908–915, L989–996):** Matches `TARGET.md` L22–27 verbatim (including the harmless source typo `\alpha_{2,n-i-1}` at L914/L977 vs `\alpha_{2,n-i+1}` at L919/L946 and Example 15 L901).
- **Exact pyramidal scope (`CHARTER.md` L15):** Proposition 16 (L909–914) and the authors' own commented-out proof (L963: *"Also $n > 2$ and $i \le \frac{n}{2}$"*, corroborated by L860/L864/L868) place Section 6 unambiguously in the pyramidal regime $1 \le i \le n/2, n \ge 3$ (so $\{e_{i+1}, \dots, e_{n-i}\}$ separates $\{e_1,\dots,e_i\}$ and $\{e_{n-i+1},\dots,e_n\}$ and $n - i - 1 \ge 1$). `PROOF.md` settles **both** Conjecture 17 and the stronger concrete $2^i$-simplex triangulation statement unconditionally across the entire pyramidal regime (plus $i=0, n\ge 2$ and degenerate $(2,1)$) and transparently discloses non-pyramidal failure for $i > n/2$. **`CHARTER.md` L15 fully satisfied.**

---

## 3. Step-by-Step Mathematical Audit of `PROOF.md`

- **Setup (L5–28):** For $0 \le i \le n/2$ and $n - i - 1 \ge 1$, $\{1,\dots,i\}, \{i+1,\dots,n-i\}, \{n-i+1,\dots,n\}$ partition $[n]$, $\{e_1,\dots,e_n\} \cap \{a_0,\dots,a_i\} = \emptyset$ (weight $1$ vs $n-i \ge 2$), $|T_S| = n+1$, and $|T_S \setminus \{e_{i+1},\dots,e_{n-i}\}| = 2i+1$. **Sound.**
- **Step 1 (Normalized volume $|\det M_S| = n - i - 1$, L30–65):**
  - Verified block-triangular reduction $M_S \to N_S$ (all boundary cases $r=0$, $r = i = n/2$, $i=0$).
  - Verified reverse-order differences $d_t = b_{r_t} - b_{r_{t-1}}$ ($t = p, \dots, 1$) use unmodified $b_{r_{t-1}}$, that $\{r_{t-1}+2, \dots, r_t\} \subseteq [i] \setminus S$ and $\{1, \dots, r_0\} \subseteq [i] \setminus S$ (including empty sums when $r_{t-1}+2 > r_t$, $r_0 = 0$, or $p = 0$), leaving the genuinely **upper-triangular** $(i+1)\times(i+1)$ matrix $\begin{pmatrix} I_i & \mathbf{1} \\ 0 & -(n-i-1) \end{pmatrix}$ of determinant magnitude $n - i - 1 > 0$. **Sound.**
- **Step 2 (Canonical greedy complementarity representation & triangulation, L69–123):**
  - Uniqueness of $\mu(x) = (\sum_{q=1}^n x_q - 1)/(n-i-1) \ge 0$ and coordinate identity ($\ast$) verified across all three ranges $1..i$, $i+1..n-i$, $n-i+1..n$ using $i \le n-i$.
  - Covering Claim: induction $z^*_k \le z_k$ ($0 \le k \le i$) yields non-negativity of all weights $(\alpha^*, \beta^*, \gamma^*)$, exact coordinate reconstruction, sum $= 1$, complementarity $\min(\gamma^*_{k-1}, \beta^*_k) = 0$, and support in $T_{S(x)}$.
  - Uniqueness / Common-face Claim: any barycentric representation in $\widetilde{\Delta}_S$ satisfies $\min(\gamma_{k-1}, \beta_k) = 0$, forcing $z_k = \max(z_{k-1}, \mu(x) - x_{k+n-i}) = z^*_k$ by induction, hence $(\alpha, \beta, \gamma) = (\alpha^*, \beta^*, \gamma^*)$, giving $\widetilde{\Delta}_S \cap \widetilde{\Delta}_{S'} = \operatorname{conv}(T_S \cap T_{S'})$. **Sound.**
- **Step 3 (Base triangulation, iterative pyramids, and volume, L126–134):**
  - Removing $e_{i+1}, \dots, e_{n-i}$ from $T_S$ gives a $2i$-simplex $B_S \subseteq \mathcal{B}$ (and adding them back iteratively pyramids over $B_S$); points $x \in \mathcal{B}$ satisfy $x_j = \mu(x)$ for $i+1 \le j \le n-i$ (defining a $2i$-dimensional affine subspace, checked rank $n - 2i$ for all $0 \le i \le n/2$, including $i = 1$), so $\alpha^*_j = 0$, yielding $x \in B_{S(x)}$ and common-face intersections $B_S \cap B_{S'}$. Volume additivity gives $2^i(n - (i+1))$. **Sound.**

*Minor non-blocking note (`PROOF.md` L139):* In the post-QED Remark on non-pyramidal parameters ($i > n/2$), the parenthetical `"(Verified in verify.py / Section 6 note.)"` overstates `verify.py`, which only tests the pyramidal regime $0 \le i \le n/2$; however, all three reported non-pyramidal values $(5,3) \mapsto 7$, $(6,4) \mapsto 12$, $(7,4) \mapsto 30$ are mathematically exact (independently verified below).

---

## 4. Verification Execution & Independent Clean-Room Cross-Check

### 4.1 Re-running Author's `verify.py` + External AST Audit
Ran `.venv/bin/python -B -W error -u targets/beck-1211.2039-interval-pyramid-volume/verify.py`:
- **Exit code:** `0`, zero warnings:
  - `TEST_DETS: PASS (173 simplices across n=2..10, 0<=i<=n//2)`
  - `TEST_TRIANG: PASS (840 points, 240 pairwise common-face checks)`
  - `AST_AUDIT: PASS (0 float, 0 complex, 0 Div, 0 Pow, 0 pow/float/complex calls)`
- **External AST audit:** `floats=[]`, `divs=[]`, `pows=[]`, `imps=['ast', 'random']`, `froms=[('fractions', ['Fraction'])]` (strictly seeded `random.Random(20261220)`).

### 4.2 Independent Exact-`Fraction` Clean-Room Verification
Wrote and ran an independent pure-`Fraction` verifier (zero imports from `verify.py`, zero floats):
- `[CLEAN-ROOM 1] Exact Fraction |det M_S| == n-i-1 and dim(B_S) == 2i for all 110 simplices (n=2..9): PASS`
- `[CLEAN-ROOM 2] Complete geometric triangulation facet-pairing certificate (269 facets, n=3..7): PASS` (every boundary facet supports all of $\mathcal{I}_{1,n-i}$; every internal facet is shared by exactly 2 simplices on strictly opposite sides)
- `[CLEAN-ROOM 3] Exact non-pyramidal volumes (5,3)=7, (6,4)=12, (7,4)=30 verified via beneath-beyond: PASS`
- `[CLEAN-ROOM 4] External AST of verify.py: floats=[], divs=[], pows=[]`

---

## 5. Prior-Resolution Spot-Check & Gate 3 Handoff Notes

Independent `search_web` queries on `"interval-vector polytope" "Conjecture 17"` and `"37236/2997" OR "1211.2039"` found zero prior resolutions; Gate 2 (`watch-2`) verified live `OA filter=cites:W1562144683` `0/0`, `OC 0`, `S2 DOI:10.37236/2997` `1/1` (unrelated graph hyperbolicity), and all 3 live arXiv `--no-cache` queries.

**Verdict: `PASS`.** Hand off to an idle Gate 3 watcher **strictly other than `watch-2`** (Gate 2 watcher), carrying forward Gate 2's Uncovered Scope (`notes/novelty-gate2-watch-2.md` L44–49: retry `S2 ARXIV:1211.2039` after `429`; note `10.1007/S41980-018-0055-4` unread full text; check remaining items in high-volume GH queries & first 4 of `all:"interval polytope"` if desired) plus all mandatory Gate 3 checks (`#1194` `api.github.com/search/issues`, `#1245` synonym-shift check on `interval-vector`/`pyramidal interval`/`root polytope`, `search/repositories`, `lluiseriksson`, `openai/math` PR #10, Figshare, HexagonMath, quoted Zenodo, live arXiv `--no-cache`, `isitsolved_watch`, `novelty_grep`, live `OA filter=cites:W1562144683`).
