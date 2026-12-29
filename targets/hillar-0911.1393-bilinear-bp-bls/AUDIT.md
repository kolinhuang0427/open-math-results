# Independent Pro Audit Report (R1, Blind) — `hillar-0911.1393-bilinear-bp-bls`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, independent blind R1 audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Primary source:** Christopher J. Hillar and Lek-Heng Lim, *Most Tensor Problems Are NP-Hard*, `arXiv:0911.1393v5` (`tools/.arxiv_cache/eprint/0911.1393.src`, tarball containing `jacm3.tex`, 2,556 lines, dated `2013-06-28`; published in *J. ACM* **60**(6), Article 45, 2013, `doi:10.1145/2512329`)
- **Target statements (`jacm3.tex:2083–2108`, Section 13 `\section{Open problems}`, Conjectures 13.4 & 13.5):**
  - **Conjecture 13.4 (`\label{prob:BP}`, `jacm3.tex:2083–2096`):** Bilinear programming feasibility over $\mathbb{R}^n$ (resp. $\mathbb{C}^n$) for $3n$ bilinear inequalities $\mathbf{y}^\top A_i \mathbf{z} \le \alpha_i$, $\mathbf{x}^\top B_j \mathbf{z} \le \beta_j$, $\mathbf{x}^\top C_k \mathbf{y} \le \gamma_k$ ($A_k, B_k, C_k \in \mathbb{Q}^{n \times n}$, $\alpha_k, \beta_k, \gamma_k \in \mathbb{Q}$).
  - **Conjecture 13.5 (`\label{prob:BLS}`, `jacm3.tex:2098–2108`):** NP-hardness of approximating the bilinear least squares problem
    $$\min_{\mathbf{x},\mathbf{y},\mathbf{z} \in \mathbb{R}^n} \sum_{k=1}^n \bigl((\mathbf{x}^\top A_k \mathbf{y} - \alpha_k)^2 + (\mathbf{y}^\top B_k \mathbf{z} - \beta_k)^2 + (\mathbf{z}^\top C_k \mathbf{x} - \gamma_k)^2\bigr).$$
- **Audited file SHA-256 digests:**
  - `TARGET.md`: `cd12b4a22b3d730b7024adf59cc5ffe00a1feb737527d58fd179db7e129aefde`
  - `PROOF.md`: `55ae9d976cce73b009d30f982d6456b63503aae3495226c2ad2958e6afbce182`
  - `verify.py`: `f05af5c692ad144c16ff9c5e41ea9229b8185fbe1f2b539be29aaa6e7b04120e`
  - `tools/.arxiv_cache/eprint/0911.1393.src`: `4e7baee9cfbdf5042dd23fb4ce5f37b66f8558ec6d5fd094727b73fd08e5e2a8`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/hillar-0911.1393-bilinear-bp-bls/verify.py` (exit `0`, `PASS`, stdlib-only exact `Fraction` arithmetic, zero floats)
- **Blocking defects:** `0`
- **Non-blocking nits:** `4` (`N1–N4`, zero impact on soundness or statement fidelity)

---

## 1. Primary Source & Statement Fidelity Check

Inspected `jacm3.tex` directly from `tools/.arxiv_cache/eprint/0911.1393.src`:

1. **Verbatim quote & numbering:**
   - `jacm3.tex:2083–2108` matches `TARGET.md:14–34` character for character.
   - Section 13 (`\section{Open problems}`, `L2002`) lists Conjectures 13.1 (`hyp_approx_conjec`), 13.2 (`sym_rank_conj`), 13.3 (`rankQ_conj`), **13.4 (`prob:BP`)**, and **13.5 (`prob:BLS`)**.
2. **Bilinear factor ordering & RHS semantics:**
   - In `prob:BP` (`L2089–2091`): $(\mathbf{y}^\top A_i \mathbf{z}, \mathbf{x}^\top B_j \mathbf{z}, \mathbf{x}^\top C_k \mathbf{y})$ — matched exactly in `PROOF.md` Theorem 1 and `verify.py:build_bp`.
   - In `prob:BLS` (`L2103–2105`): $(\mathbf{x}^\top A_k \mathbf{y} - \alpha_k, \mathbf{y}^\top B_k \mathbf{z} - \beta_k, \mathbf{z}^\top C_k \mathbf{x} - \gamma_k)$ — matched exactly in `PROOF.md` Theorem 2 and `verify.py:build_bls`.
   - The remark immediately following `prob:BLS` (`jacm3.tex:2113`) observes that unlike homogeneous `\eqref{tquadeq}`, all-zero solutions cannot be disregarded; `PROOF.md` explicitly leverages nonzero integer right-hand sides ($\alpha, \beta, \gamma \in \mathbb{Z} \subset \mathbb{Q}$) to pin coordinate `1` to $\pm 1$ and rule out $(\mathbf{0}, \mathbf{0}, \mathbf{0})$.
3. **Explicit disclosures (`TARGET.md:36–39`, `PROOF.md:18`):**
   - Index typos $\alpha_k, \beta_k \mapsto \alpha_i, \beta_j$ and ambient space $(\mathbb{F}^n)^3$ in `prob:BP` are accurately disclosed.
   - Over $\mathbb{C}^n$, Hillar & Lim do not define $\le$ on $\mathbb{C}$; `TARGET.md` and `PROOF.md` adopt the canonical ordered reading ($f \in \mathbb{R}$ and $f \le \alpha$, under which $f \le c \land -f \le -c \iff f = c$ over $\mathbb{C}$), and explicitly disclaim the alternative $\operatorname{Re}(f) \le \alpha$ reading. Over $\mathbb{R}^n$ both theorems are completely unambiguous.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Theorem 1 (`prob:BP`, `PROOF.md:17–64`)
- **Dimensions & counts:** $n = 2 + 2V + M$, active coordinates $\{1, 2, \dots, 1 + V\}$ ($1 + V < n$ for $V, M \ge 1$). Exact count of inequalities per block: $2 + 2V + M = n$ (after padding types $A$ and $B$ with $M$ zero constraints $0 \le 0$).
- **Matrix entries & transpose checks:**
  - Type $A$ ($\mathbf{y}^\top A \mathbf{z}$): $\pm E_{1,1}$ gives $y_1 z_1 = 1$; $\pm(E_{v_t, v_t} - E_{v_t, 1})$ gives $y_{v_t} z_{v_t} - y_{v_t} z_1 = 0$.
  - Type $B$ ($\mathbf{x}^\top B \mathbf{z}$): $\pm E_{1,1}$ gives $x_1 z_1 = 1$; $\pm(E_{v_t, 1} - E_{1, v_t})$ gives $x_{v_t} z_1 - x_1 z_{v_t} = 0$.
  - Type $C$ ($\mathbf{x}^\top C \mathbf{y}$): $\pm E_{1,1}$ gives $x_1 y_1 = 1$; $\pm(E_{v_t, 1} - E_{1, v_t})$ gives $x_{v_t} y_1 - x_1 y_{v_t} = 0$; clause matrix $-(L(\ell_{r,1}) + L(\ell_{r,2}) + L(\ell_{r,3}))$ with $\gamma = -1$ gives $-x_1 \sum_{a=1}^3 \hat\ell_{r,a}(\mathbf{y}) \le -1$. Since the 3 literals are on 3 distinct variables, all matrix entries lie in $\{-3, -2, -1, 0, 1\}$.
- **Completeness & Soundness ($\mathbb{R}$ and $\mathbb{C}$):**
  - Completeness: setting $x_1 = y_1 = z_1 = 1$, $x_{v_t} = y_{v_t} = z_{v_t} = \phi(x_t) \in \{0, 1\}$, rest $0$, satisfies all $3n$ inequalities with integer evaluations.
  - Soundness: exact field equalities $y_1 z_1 = x_1 z_1 = x_1 y_1 = 1$ force $y_1^2 = 1 \implies x_1 = y_1 = z_1 = s \in \{+1, -1\}$ in any field $\mathbb{F} \in \{\mathbb{R}, \mathbb{C}\}$; sign-flip $(s\mathbf{x}, s\mathbf{y}, s\mathbf{z})$ preserves every bilinear form and sets $x_1 = y_1 = z_1 = 1$; consistency gives $x_{v_t} = y_{v_t} = z_{v_t}$ and $y_{v_t}(y_{v_t} - 1) = 0 \implies y_{v_t} \in \{0, 1\}$; clause inequalities enforce $\sum_{a=1}^3 \phi(\ell_{r,a}) \ge 1$.
  - **Airtight.**

### Theorem 2 (`prob:BLS`, `PROOF.md:67–154`)
- **Dimensions, coordinate disjointness & factor ordering:**
  - $W = V + 2M$, $n = 3 + W + M$. Active coordinates of $F_0$ are $\{1, \dots, 1 + W\}$, decoupled offset coordinate is $n > 1 + W$ ($M + 1 \ge 2$ unused coordinates in between).
  - Exact counts: $1 + W + M + 2 = n$ terms each in $A, B, C$.
  - Checked transpose ordering of $\mathbf{x}^\top A_k \mathbf{y}$, $\mathbf{y}^\top B_k \mathbf{z}$, and $\mathbf{z}^\top C_k \mathbf{x}$ across all constant, variable, clause, and offset matrices. All match `jacm3.tex:2103–2105` verbatim.
- **Quantitative Rounding & Attainment Lemma (`PROOF.md:104–134`):**
  - $F_0 \le 4M$ and $S = 2000M$ force every unscaled constant/variable residual $\le \frac{2\sqrt{M}}{2000M} \le \frac{1}{1000} = \varepsilon$.
  - Step 1: $x_1 y_1, y_1 z_1, z_1 x_1 \in [0.999, 1.001] \implies$ common sign $s \in \{\pm 1\}$ and $|x_1|, |y_1|, |z_1| \in [0.998, 1.002]$ (verified both exact bounds with `Fraction`; see `N1` for a harmless typo in the expanded polynomial factor on `L113`).
  - Step 2: Contradiction for $|y_v| \ge 2$ yields $|z_v| \le 1.0025 \implies |x_v| < 1.008 \implies |y_v| < 1.014 < 2$. Hence $|y_v| < 2$, $|x_v - y_v| < 0.01$, $|x_v| < 2.01$, $|z_v - x_v| < 0.01$, $|z_v| < 2.02$. Verified by exact `Fraction`.
  - Step 3 (Attainment): $F_0(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_1) \le 4M$, so $\mathcal{K} = \{F_0 \le 4M,\; x_s = y_s = z_s = 0 \text{ for } s > 1+W\}$ is nonempty, closed, and contained in $[-2.02, 2.02]^{3n}$. By Weierstrass's theorem $F_0$ attains its global minimum on $\mathcal{K}$ (and hence on $\mathbb{R}^{3n}$ since $F_0$ ignores $s > 1+W$). Decoupled $F_{\mathrm{off}}(x_n, y_n) = 2(x_n y_n)^2 + 2$ attains its global minimum $2$ at $x_n = y_n = 0$. **Airtight.**
  - Step 4: $|z_v - y_v| < 0.02$ and the identity $y_v(y_v - 1) = (y_v z_v - y_v z_1) + y_v(y_v - z_v) + y_v(z_1 - 1)$ give $|y_v(y_v - 1)| \le 0.045$, hence rounding at $1/2$ achieves $|y_{v_t} - \phi(t)| \le 0.09$ for all $t \in \{1, \dots, W\}$. **Airtight.**
- **Completeness & Soundness (`PROOF.md:136–154`):**
  - Completeness: SAT assignment + 2 slack bits $a_r + b_r = \sigma_r - 1 \in \{0, 1, 2\}$ give $F_0 = 0$ (so $\min F = 0$ in (1) and $\min F = 2$ in (2)).
  - Soundness: $F_0 < 1/4$ forces each clause residual $< 1/2$, hence $|\sum_{a=1}^3 \hat\ell_{r,a}(\mathbf{y}) - y_{p_r} - y_{q_r} - 1| < \frac{251}{499} < 0.504$. Combining with literal error $\le 0.092$ and slack error $\le 0.09$ yields $|I_r| < 0.504 + 3(0.092) + 2(0.09) = 0.96 < 1 \implies I_r = 0 \implies \sum_{a=1}^3 \phi(\ell_{r,a}) \in \{1, 2, 3\}$. Thus UNSAT $\implies \min F_0 \ge 1/4$, giving $\min F \ge K^2/4$ in (1) and $\min F \ge 2 + K^2/4$ in (2). **Airtight.**

---

## 3. Non-Blocking Nits (No Impact on Soundness)

- **`N1` (`PROOF.md:113`):** The parenthetical polynomial expansion writes $(1 - \varepsilon)(1 + 2\varepsilon)^2 - (1 + \varepsilon)^2 = \varepsilon(1 - 3\varepsilon - 4\varepsilon^2) > 0$; the exact expansion is $\varepsilon(1 - \varepsilon - 4\varepsilon^2) = \frac{249749}{250000000} > 0$. The inequality $(1 - \varepsilon)(1 + 2\varepsilon)^2 > (1 + \varepsilon)^2$ holds strictly and is verified directly in `verify.py:204`.
- **`N2` (`PROOF.md:75`):** In the parenthetical for the trivial empty-clause NO edge case of Theorem 2(2), the $n = 2$ gadget gives $\min F = 2K^2$, which satisfies $\min F \ge 2 + K^2/4$ and $\min F > 2\rho$ for every $K \ge 2$ (including $K = 2\lceil\sqrt{2\rho}\rceil \ge 2$ for all $\rho \ge 1$), but gives $\min F = 2 < 2 + 1/4$ at $K = 1$. Since 3-SAT restricted to $V \ge 1, M \ge 1$ (3 distinct literals per clause) is already NP-complete (and an empty-clause input can trivially map to a fixed UNSAT 3-CNF or to $n = 3$ with $A_3 = 0, \alpha_3 = K$ giving $\min F = 2 + K^2$), this does not affect Theorem 2.
- **`N3` (`PROOF.md:71, 101`):** For $\rho(N) = \mathrm{poly}(N)$ as a function of the total instance bit-length $N = O(n^3 \log(MK))$, choosing $K = 2^n$ (polynomial bit-length $O(n)$, since $n = 3 + V + 3M$ is independent of $K$) yields $N = \Theta(n^4)$ and gap $\ge 2^{2n-3} = 2^{\Omega(N^{1/4})}$, cleanly dominating every $\rho(N) = \mathrm{poly}(N)$ (as well as $\rho(n) = 2^n$) without circularity.
- **`N4` (`PROOF.md:3, 18`):** Raw LaTeX macros `Conjecture~\ref{prob:BP}`, `Section~\ref{sec:openprobs}`, and `\eqref{eq:BP}` appear in Markdown prose.

---

## 4. Verification Execution & Independent Clean-Room Checks

1. **Existing `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/hillar-0911.1393-bilinear-bp-bls/verify.py`
   - Exit code: `0`
   - Verbatim stdout:
     ```text
     Lemma exact Fraction bounds: PASS
     Case 1 (SAT V=3, M=3, sat=5, n_bp=11, n_bls=15): PASS
     Case 2 (UNSAT V=3, M=8, n_bp=16, n_bls=30, F0(e1)=8): PASS
     Case 3 (Mixed slack sums 1,2,3; K=20, OPT_YES=2, OPT_NO>=102): PASS
     PASS
     ```
   - External AST audit: stdlib-only imports (`fractions.Fraction`, `itertools.product`), `0` float literals, `0` `float()` calls; every `/` node (`L211, 213, 215, 219, 222, 230, 234`) operates on `Fraction` operands and produces exact rationals.
2. **Independent clean-room check (auditor scratch):**
   - Independently re-verified all rounding inequalities in exact `Fraction` arithmetic (catching `N1` and `N2` while confirming every inequality in Steps 1–4 and Soundness holds with exact total integer gap `24/25 < 1`).

---

## 5. Completeness (`CHARTER.md`) & Gate 3 Caveats

- **Completeness:** Proves both Conjecture 13.4 (`prob:BP`) and Conjecture 13.5 (`prob:BLS`) of Hillar & Lim (*J. ACM* 2013 / `arXiv:0911.1393v5`), with explicit disclosure of the canonical ordered reading over $\mathbb{C}$ in `prob:BP`.
- **Gate 3 caveat (disjoint watcher, excluding G2 `watch-1`):** `arXiv:0911.1393` / `doi:10.1145/2512329` has ~817 citations; Gate 3 should double-check that no citing work or recent optimization/complexity paper has already published an NP-hardness reduction for Conjecture 13.4 (`prob:BP`) or Conjecture 13.5 (`prob:BLS`).
