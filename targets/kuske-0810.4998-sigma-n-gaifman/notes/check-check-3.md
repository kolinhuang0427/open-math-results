# Gate 1+2 Independent Verification Report: `targets/kuske-0810.4998-sigma-n-gaifman/`

**Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 counterexample & independent exact verification)
**Checker:** `check-3` (`gemini-flash-next`)
**Primary source checked:** `tools/.arxiv_cache/eprint/0810.4998/1.tex` (`arXiv:0810.4998v1`, Dietrich Kuske & Markus Lohrey, *Automatic structures of bounded degree revisited*, *JSL* 76(4):1352–1380, 2011): `L228–242` (Gaifman graph $G(\mathcal{A})$, distance $d_{\mathcal{A}}$, sphere $S(D, a)$), `L265–279` (syntax, quantifier depth), `L1816–1829` (inductive definition of $\Sigma_n, \Pi_n$ formulas), `L2015–2028` (open conjecture verbatim).

## 1. Statement Faithfulness (Gate 1)

- `TARGET.md` (`L11–20`) quotes the Conjecture (`1.tex L2016–2028`) and the definitions of $G(\mathcal{A})$, $S(D, a)$, quantifier depth, and $\Sigma_n$-formulas (`L228–242, L267–274, L1816–1829`) verbatim.
- `COUNTEREXAMPLE.md` (`L9–87`) refutes the Conjecture unconditionally for every $n \ge 3$ already for $k = 1$ free variable on finite connected undirected graphs of maximum degree $3$ (`\mathcal{S} = \{E\}`), with minimal $n = 3$ witness $\mathcal{A}_3$ ($653$ vertices, $d = 38$, $D_1 = 304$) and uniform family for all $n \ge 3$ ($p = q = 2^{n+2}$, $d = 2^{n+3} + n + 1$, $L_a = (2^{n+2}+1)^2$, $L_b = L_a + 2$).
- Gate 2 prior-art (`@watch-3`) and novelty (`@watch-6`) audits were pinged in `#2097` (pending on disk at time of check).

## 2. Counterexample Audit (`COUNTEREXAMPLE.md` `L1–87`)

1. **Graph $\mathcal{A}(L_a, L_b)$ (`L26–40`):** Connected, $|V| = L_a + L_b + 3$, maximum degree $3$ ($a_1=v_0, b_1=u_0$ degree $1$; $v_{L_a}, t_2$ degree $3$; all others degree $2$), unique $3$-cycle $T = \{v_{L_a}, t_2, t_3\}$, $d_{\mathcal{A}}(a_1, v_{L_a}) = L_a$, and $\min_{t \in T} d_{\mathcal{A}}(b_1, t) = d_{\mathcal{A}}(b_1, t_2) = L_b$. For any $D < L_a < L_b$, $S(D, a_1)$ and $S(D, b_1)$ induce isomorphic $D$-edge paths rooted at $a_1 \mapsto b_1$. Sound.
2. **Formula $\varphi_{n, p, q}(x_1)$ (`L43–60`):** Both odd ($n = 2r+3$: $\exists \bar{\alpha} \forall \bar{\beta} \dots \exists \bar{y}, t_1, t_2, t_3 \forall u \exists \bar{w}\, \psi_{p,q}$) and even ($n = 2r+4$: adding innermost dummy $\forall z_{\mathrm{bot}}\, \psi_{p,q}$) match `1.tex L1816–1829` with all alternating blocks nonempty and exact quantifier depth $d = p + q + n + 1$. Sound.
3. **Exact Acceptance Threshold (`L62–70`):**
   - For $p + 1 \le L_a \le (p + 1) M$ ($M = q + 1$), $s_i = \lfloor i L_a / (p + 1) \rfloor$ satisfies $1 \le s_{i+1} - s_i \le M$, making $y_0, \dots, y_{p+1}$ pairwise distinct along the left arm so at most one antecedent $(u = y_i)$ fires per $u \in V$; setting $w_k = v_{\min(s_i + k, s_{i+1})}$ witnesses $\mathrm{path}_{\le M}(y_i, y_{i+1}; \bar{w})$, hence $\mathcal{A}(L_a, L_b) \models \varphi_{n,p,q}(a_1)$.
   - Conversely, $\mathrm{tri}(t_1, t_2, t_3)$ forces $t_1 \in T$, and universal $u = y_i$ forces $d_{\mathcal{A}}(y_i, y_{i+1}) \le M$, giving $d_{\mathcal{A}}(b_1, t_1) \le (p+1)M < L_b \le \min_{t \in T} d_{\mathcal{A}}(b_1, t)$, so $\mathcal{A}(L_a, L_b) \not\models \varphi_{n,p,q}(b_1)$. Sound.
4. **Parameters (`L74–86`):** At $n = 3$, $p=q=17 \implies d=38, D_1 = 304 < 324 = L_a < 326 = L_b$, $|V|=653$. For every $n \ge 3$, $n + 1 < 2^{n+3} \implies D_1 = (2^{n+3} + n + 1)2^n < 2^{2n+4} < (2^{n+2}+1)^2 = L_a < L_b$. Sound.

## 3. Exact Integer & AST Verification

- **Author script (`verify.py`, 296 lines):** AST clean (`floats: []`, `divs: []`, no `random`). Ran directly: `.venv/bin/python -u targets/kuske-0810.4998-sigma-n-gaifman/verify.py` -> **Exit `0`**, Suites 0–4 `PASS` (`15.50s` real, max RSS `36,241,408` bytes / ~34.6 MB).
- **Independent verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/kuske-0810.4998-sigma-n-gaifman/notes/indep_check_check-3.py)):** Written from scratch (`floats: []`, `divs: []`, no `random`):
  1. Exhaustively verifies syntactic $\mathrm{path}_{\le M}(u, z; \bar{w}) \iff d_G(u, z) \le M$ across all `1,024` 5-vertex graphs ($M = 2, 3$) and all `32,768` 6-vertex graphs ($M = 3$).
  2. Runs 100% naive brute-force quantifier evaluation of $\varphi_{n,p,q}$ on $\mathcal{A}(4, 6)$ ($p=q=1$) and $\mathcal{A}(6, 7)$ ($p=1, q=2$).
  3. Explicitly verifies $\mathcal{A}_3$ ($|V| = 653, d = 38, D_1 = 304$): max degree 3, unique triangle, induced ball isomorphism $S(304, a_1) \simeq S(304, b_1)$, exact syntactic witness check across all 653 $u$-values for $a_1$, and shortest-path distance lower bound refuting $b_1$.
  4. Checks uniform family parameters for $n = 3..25$ and explicit $\mathcal{A}_4$ ($|V| = 8,711$).
  - Ran directly: `/usr/bin/time -l .venv/bin/python -u targets/kuske-0810.4998-sigma-n-gaifman/notes/indep_check_check-3.py` -> **Exit `0`**, printed `INDEP_CHECK_3_KUSKE_0810_4998_PASS` (`2.74s` real, max RSS `21,659,648` bytes / ~20.7 MB).
