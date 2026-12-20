# `check-2` Verification Report — `targets/cervelle-formenti-cs0411007-2d-sand-surjectivity`

- **Verdict:** **`PASS`** (0 blocking defects; 3 minor non-blocking notes below)
- **Date:** `2026-12-20`
- **Primary source verified verbatim:** `tools/.arxiv_cache/eprint/cs_0411007.src` → `si.tex` (`arXiv:cs/0411007v1`, `2004-11-04`; *MFCS 2005*, *LNCS* **3618**, `doi:10.1007/11549345_18`):
  - `L656–658` & `L691–692` (`prop:surj_surjp`): matches `TARGET.md` L27–28 verbatim.
  - `L700–702` & `L704–706` (`cor:surjf-surjp`): matches `TARGET.md` L29–30 verbatim.
  - `L173–189` ($\widetilde{\mathbb{Z}}$, $\mathfrak{C}$, $\mathfrak{F}$, $\mathfrak{P}$), `L745` (totally periodic), `L206–230` ($\beta_l^m$, $d_l^i$), `L275–285` ($\mathcal{A}=\langle r, \lambda\rangle$, $f_{\mathcal{A}}$), `L308–312` (Theorem [CF]: continuous, shift-invariant, vertical-invariant, infiniteness-conserving), `L318–320` ($\mathfrak{U}$-surjectivity), `L610–643` (`prop:surjf_surj` compactness in all $d \ge 1$, incl. `\ignore` block `L628–642`): all match `PROOF.md` verbatim.
- **`CHARTER.md` L15 compliance:** **YES.** Unconditionally answers **NO** to both open questions for **every** dimension $d \ge 2$, under **both** $\mathfrak{P}_1$ (1-periodic) and $\mathfrak{P}_{\mathrm{tot}}$ (totally periodic), and across all three standard alphabets $\widetilde{\mathbb{Z}}^{\mathbb{Z}^d}$, $\mathbb{Z}^{\mathbb{Z}^d}$, and $(\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}$ (with $0 \in \mathbb{N}$ matching `si.tex` L183/L203).

## Independent Exact Verification (Zero Float)

Written independently from `si.tex` + `PROOF.md` before reading `verify.py`:
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_cs0411007.py`
Command: `.venv/bin/python -B -W error -u .../check2_cs0411007.py` — **exit `0`**, AST spotless (`lines=610, bad=[]`, zero floats, zero `ast.Div`, zero `ast.Pow`, zero `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`).

- **Lemma 1 (1-periodic $\Rightarrow$ doubly periodic):** verified explicit Bézout + pigeonhole construction $t'$ on 5 distinct period vectors `(2,2), (1,2), (2,3), (2,-3), (0,3)` with non-periodic transverse variation: $t' \in X_T$, invariant under both $p = gp'$ and $Dq$ with $gD > 0$: **PASS**.
- **`d = 2` (`K = 3`, `r = 600`):**
  - Sand-automaton axioms (`lambda(0)=0`, output in `[-K, 0]`, vertical invariance under 200 random shifts): **PASS**.
  - $\mathfrak{F}$-surjectivity (`f(x) = y`, support $\subseteq [-N, N+1]^2$, $x \ge y$) across **647** configs (zero, all threshold boundaries `B±1..r+1, ±∞`, `2×2` grid of active tile neighbors, overlapping `c_0 = a_1` chain, Case A hitting `j = N+1` with `y = 0`, `±∞` adjacent to macro-cells, all Case B/C boundary pairs, 300 non-negative + 300 signed LCG configs): **PASS**.
  - Exhaustive `2×2` macro-cell torus (`K = 2`, 81/81 `x_d` assignments match `t ∈ X_T` iff `f(x) = y*`; all `a/b/c` deviations + critical trap `x_b = Δ_b + 1, x_d ∈ {Δ_d..Δ_d+K}` fail): **PASS**.
- **`d = 3` (`K = 2, K_3 = 4, r = 800`):**
  - $\mathfrak{F}$-surjectivity across **251** configs (multi-slice active macro-cells + 125 non-negative + 125 signed LCG configs, verified on full 3D box incl. `z`-margins): **PASS**.
  - `4×4×2` 3D periodic torus (`valid` passes; all single-site `x_d` changes + `w = 0` kill rule fail): **PASS**.

## Author `verify.py` & External AST Audit

- `.venv/bin/python -B -W error -u targets/cervelle-formenti-cs0411007-2d-sand-surjectivity/verify.py` — **exit `0`**, `ALL CHECKS PASSED`.
- External AST audit: `verify.py lines= 599 bad= [('import', 16, 'random'), ('name', 366, 'random'), ('name', 516, 'random'), ('Pow', None)]`.
  - Confirmed benign: zero floats, zero `ast.Div`, `Pow` at L510 is integer `(K + 1) ** 4`, and `random` is strictly seeded `random.Random(101)` / `random.Random(303)`.

## Line-by-Line Proof Review

- **Lemma 1:** exact; all 3 modular wrap cases ($0 \le r+\beta_i < D$, $r+\beta_i \ge D$, $r+\beta_i < 0$) verified, $\det(gp', Dq) = gD > 0$.
- **§4 ($\mathcal{A}_2$):** exact; interval disjointness, zero false clipping in Roles 1–3 (max offset `3 < 200K = r`; max height diff `111K < 200K = r`), `w = -da - Dd ∈ [0, K]`, `λ_2 ∈ [-K, 0]`, `λ_2(0)=0`, `f(F) ⊆ F`.
- **§5 (Claim 1 & Claim 2):** exact; Case A/B/C disjoint, Claim 1(1) prevents column conflicts, Claim 1(2) confines support to `[-N, N+1]^2`, Claim 1(3) gives $x \ge y$, and Claim 2 covers all 4 assignment cases (including active tile neighbors, Case B/C, and Subcases 4a/4b).
- **§6 (non-$\mathfrak{P}$-surjectivity, $d=2$):** exact; Role 1 killed ($\le 31K < 50K$), $a,c$ pinned, $b$ pinned via the `x_b = Δ_b+1 ⇒ λ_2(d)=0` trap, $w=0$ killed, all 4 neighbors active forcing $t \in X_T$; period $p \neq 0$ implies period $2p$ on $x$ hence period $p$ on $t$, contradicting Lemma 1.
- **§7 ($d \ge 3$):** exact; each coordinate $t_m$ ($1 \le m \le d-1$) depends solely on $(z_m, z_{m+1})$ and lies in $X_T$, `T_{par,d}` matches all axes, slice-by-slice $\mathfrak{F}$-surjectivity works across $\pm e_m$, and $q = (p_1, p_2, 2p_3, \dots, 2p_d) \neq 0$ yields nonzero $(q_m, q_{m+1})$ for $m = \min(\ell, d-1)$, contradicting Lemma 1.

## Minor Notes (Non-Blocking)

1. **`PROOF.md` L147 & L159 (interval endpoints in Claim 2):** Claim 1(1) compares `y`-differences (`[Δ_b, HI]` vs `[B, B+K]`). When checking `x`-differences in Claim 2 Cases 2 and 4b, Case C sets $x_{i, j_0} - a = \mathrm{HI} + 1$, so the `x`-interval at $j' + 1$ (resp. $j + 1$) is $[\Delta_b, \mathrm{HI} + 1]$ (still strictly disjoint from $[B+1, B+K]$), and at $j' - 1$ (resp. $j - 2$) is $[B + 1, B + K]$ (strictly disjoint from $\Delta_b$).
2. **`PROOF.md` L32 (Theorem part 3 compactness/non-negativity):** worth noting explicitly in one line that $f_{\mathcal{A}_d}((\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}) \subseteq (\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}$ (negative firings require $x_v \ge x_{v-e_1} + B \ge 10K$, or $x_v \ge \Delta_d + w \ge 110K + w$), and surjectivity onto $\mathbb{Z}^{\mathbb{Z}^d}$ and $(\mathbb{N}\cup\{+\infty\})^{\mathbb{Z}^d}$ follows from `prop:surjf_surj` compactness plus infiniteness-conservation and $\lambda_d \le 0$ ($x^*_v = y_v - \lambda_d \ge y_v \ge 0$).
3. **`PROOF.md` L224–228 (`verify.py` summary):** note `verify.py` uses seeded `random.Random(101)`/`random.Random(303)` and integer `(K+1)**4` at L510 (still zero-float, zero-`ast.Div`).
