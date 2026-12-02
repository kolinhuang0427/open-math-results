# Gate 1+2 Independent Verification Report — `targets/goller-1204.1196-monotone-hybrid-qpmp/` (`check-1`)

**Verdict: PASS (`0` blocking defects)**

## 1. Gate 1: Primary-Source & Definition Audit
Verified verbatim against `tools/.arxiv_cache/eprint/1204.1196/`:
- **Open question (`conclusion.tex` `L11`, *AiML 2012* p. 277):** `"The question remains whether the \PSPACE-complete largest fragment over \Natless admits some quasi-polynomial size model property."` — quoted verbatim in `TARGET.md` `L18`.
- **Fragment & semantics (`prelim.tex` `L11–65`, `L80`, `L88–106`):** Exact definition of $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ over $(\mathbb{N}, <)$: monotone Boolean connectives $\land, \lor$ (no $\neg$), operators $\{\Diamond, \Box, \downarrow, @\}$, free state variables simulating nominals (`(1)`), free variables never bound later and each variable bound at most once (`(2)`), and no atomic propositions (`(3)`).
- **Model-size notion (`short_M_np.tex` `L138–140`, `appendix_QLMP_specific.tex` `L185–191`):** Size measured by number of intermediary states between consecutive nominal states (plus discrete prefix size for closed formulae), where $\Phi_k(u_0, v_0)$ uses two free state variables $u_0, v_0$ as the sole nominals and $\Phi_k^{\mathrm{closed}}$ closes $u_0, v_0$ via $\downarrow$.

## 2. Gate 2: Mathematical Proof Audit (`COUNTEREXAMPLE.md` `L1–63`)
**`0` blocking defects.**
- **Explicit family (`L11–35`):** $\Phi_k(u_0, v_0)$ (`35k + 25` AST nodes) and $\Phi_k^{\mathrm{closed}}$ (`35k + 23` AST nodes) use only $\{\land, \lor, \Diamond, \Box, \downarrow, @\}$ (not even $\top, \bot$), no nominals/propositions, pairwise distinct bound variables $\{o, r, s, w, z_1, b_1, u_1, v_1, \dots, z_k, b_k, u_k, v_k\}$, and free variables $\{u_0, v_0\}$ (open) / $\emptyset$ (closed).
- **Lemma 1 (`L41–43`):** Over $(\mathbb{N}, <)$ with $g(r) < g(s)$, $\at_r \Box \downarrow w.(s \lor \at_s \Diamond w)$ holds iff $g(s) = g(r) + 1$. Sound.
- **Lemma 2 (`L45–59`):** By induction on $0 \le j \le k$, for any $g$ with $g(o) < g(r) < g(s) = g(r) + 1 \le g(u_{k-j}) < g(v_{k-j})$, $(\mathbb{N}, <), g, w_0 \models \Psi_j(u_{k-j}, v_{k-j}) \iff g(v_{k-j}) - g(u_{k-j}) \ge 2^j$. Both $(\Rightarrow)$ (via $b = g(s)$ and $b = g(s) + 1$ in $\at_r \Box \downarrow b_j$) and $(\Leftarrow)$ (via midpoint $m = g(u) + 2^{j-1}$) are exact.
- **Theorem 1 (`L5–8, L61–63`):** Satisfiability at $w_0 = 0, g(u_0) = 3, g(v_0) = 3 + 2^k$ (with $r = 1, s = 2$) and the forced lower bound $g(v_0) - g(u_0) \ge 2^k$ in every satisfying $(\mathbb{N}, <)$-model give $2^k - 1 = 2^{\Omega(|\Phi_k|)}$ states between the two consecutive nominal states $g(u_0), g(v_0)$ (and minimal discrete prefix/frame size $2^k + 4$ for $\Phi_k^{\mathrm{closed}}$), refuting every quasi-polynomial $2^{\mathrm{poly}(\log |\varphi|)}$ (and $2^{o(|\varphi| / \log |\varphi|)}$) size model property.

## 3. Independent Blind Verifier (`notes/indep_check_check-1.py`)
Written before reading `verify.py` (`245` lines, clean AST: `lines=245 floats=[] divs=[] float_calls=[] random=[]`).
Executed via `.venv/bin/python -u targets/goller-1204.1196-monotone-hybrid-qpmp/notes/indep_check_check-1.py` (`exit 0`, `95654374875 ns` / `~95.7s`):
- **`[1/4]`** Syntax, variable hygiene (`prelim.tex L89–90`), and exact AST sizes (`35k+25` open, `35k+23` closed) verified for `k = 0..20`.
- **`[2/4]`** Lemma 1 (`N = 3..7`) and Lemma 2 exhaustive finite-prefix $(\mathbb{N}, <)$ tuple checks:
  - `j=0 (threshold=1, N=8)`: `55` tuples PASS
  - `j=1 (threshold=2, N=8)`: `55` tuples PASS
  - `j=2 (threshold=4, N=10)`: `182` tuples PASS
  - `j=3 (threshold=8, N=14)`: `935` tuples PASS
- **`[3/4]`** Exhaustive `Phi_k(u_0, v_0)` valuation checks (confirming exact equivalence `(u0 >= w0 + 3) and (v0 - u0 >= 2^k)`):
  - `Phi_0` (`N=7`): `147` valuations PASS
  - `Phi_1` (`N=8`): `192` valuations PASS
  - `Phi_2` (`N=10`): `300` valuations PASS
  - `Phi_3` (`N=13`): `507` valuations PASS
- **`[4/4]`** Exact `Phi_k^closed` minimal discrete frame size `2^k + 4`: UNSAT on `N < 2^k + 4` (all `w0`), SAT at `N = 2^k + 4` and `N = 2^k + 7` for `k = 0..3`.
- `ALL INDEPENDENT CHECKS PASSED (95654374875 ns)`

## 4. Target Verifier (`verify.py`) Audit
Executed `targets/goller-1204.1196-monotone-hybrid-qpmp/verify.py` (`250` lines, clean AST: `lines=250 floats=[] divs=[] float_calls=[] random=[]`, `exit 0`, `9.63s` real under `/usr/bin/time -l` with `24,346,624` B max RSS; `10.90s` reported by standalone run):
- `[Suite 0] AST audit PASS (lines=250, floats=0, divs=0, mods=0, random=0)`
- `[Suite 1] AST size & Prelim(1)-(2) hygiene PASS for k=0..12 (size = 35k+25)`
- `[Suite 2a] Exhaustive AST eval k=1: 28 assignments exact, closed min |W| = 6`
- `[Suite 2a] Exhaustive AST eval k=2: 28 assignments exact, closed min |W| = 8`
- `[Suite 2b] Exact AST eval k=3: gap=7 UNSAT, gap=8 SAT, closed min |W|=12`
- `[Suite 3] Tight gap threshold 2^k - 1 UNSAT / 2^k SAT verified for k=1..6`
- `ALL VERIFICATION SUITES PASS (elapsed=10.90s)`
