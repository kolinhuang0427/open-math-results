# Blind Audit: `targets/fiala-1507.00640-ca-tw2`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof, internally audited; primary source verified verbatim; independently verified by exact Wald–Colbourn $\mathrm{tw} = 2$ elimination, edge-by-edge witness verification, and raw zero-hint CP-SAT)

## 1. Primary Source Verification (`arXiv:1507.00640v2` / McDiarmid–Reed 2003)

Checked directly against `src/introduction.tex` (L89–93) and `main.bbl` (L108–117) of `arXiv:1507.00640v2` (Jiří Fiala, Tomáš Gavenčiak, Dušan Knop, Martin Koutecký, and Jan Kratochvíl, Dec. 2015 / *DAM* 2016), citing Colin McDiarmid and Bruce Reed (*Discrete Mathematics* **273**(1–3):183–192, 2003):
- **Verbatim open problem match (`src/introduction.tex` L89–93):** *"McDiarmid and Reed [18] showed that it is NP-complete to decide whether a graph of tree width 3 allows a channel assignment of given span $\lambda$... It is worth to note that for graphs of tree width 2, i.e. for subgraphs of series-parallel graphs, the complexity characterization of the `Channel Assignment` is still open."*
- **Scope exclusions:** Honestly scopes Theorem 1 to **weak** $\mathsf{NP}$-completeness (binary weights and span $\lambda = O(S \cdot 3^n)$, paired with $O(|V|\lambda^3)$ DP for unary encoding in Corollary 2), clarifies that the constructed graph is simple, connected, and $K_4$-minor-free (series-parallel: main biconnected block is 2-terminal SP, 1-cut Interval Pin blocks are $K_3$, exact $\mathrm{tw}(G) = 2$), and explicitly excludes outerplanar graphs.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Interval Pin Gadget, L31–36) & Lemma 2 (Same-Half 2-Path Gadget, L38–43):** Both 100% elementary and airtight (1-cut $K_3$ with $w(a, b) = L$ forces $\{\ell(a), \ell(b)\} = \{0, L\}$ and $\ell(v) \in [\mathrm{lo}, \mathrm{hi}] \cup [L - \mathrm{hi}, L - \mathrm{lo}]$; 2-path with $w = M + 1$ forbids midpoint between $\ell(u)$ and $\ell(v)$ since $2(M + 1) = L + 2 > L$).
- **Lemma 3 (Left and Right Branching Gadgets, L45–70):** Soundness (3-way case split on $\ell(z)$ relative to $\ell(x_{\mathrm{new}}) < \ell(x_{\mathrm{old}})$) and completeness (explicit witnesses $\ell(z) = \ell(x_{\mathrm{old}}) - q$ and $\ell(z) = c_1$) verified completely airtight under $B, q, p > W$ and $B + p \ge q$. *(Non-blocking micro-note: at L65, $\ell(x_{\mathrm{old}}) - z \ge B + p \ge q$ is non-strict under abstract $B + p \ge q$, though strictly $> q$ in §3 where $B_k + p_k \ge 2 D_k > D_k = q_k$.)*
- **Lemma 4 (2-Bit Coupler Gadget, L72–98):**
  - Soundness: $\ell(x) \in X_{\mathrm{high}} \implies \ell(u) \in [a_2 - \alpha, b_2 - \alpha]$ and $\ell(y) \in Y_{\mathrm{low}} \implies \ell(v) \in [c_1 + \beta, d_1 + \beta]$, forcing $|\ell(u) - \ell(v)| \le \frac{(b_2 - a_2) + (d_1 - c_1)}{2} = W < W_{uv}$, contradiction!
  - Completeness: all three allowed pairs $(X_{\mathrm{low}}, Y_{\mathrm{low}})$, $(X_{\mathrm{high}}, Y_{\mathrm{high}})$, $(X_{\mathrm{low}}, Y_{\mathrm{high}})$ satisfy both pin intervals and $|\ell(u) - \ell(v)| \ge W_{uv}$. *(Verified algebraically that $\Delta = a_2 - c_1 = b_2 - d_1$ automatically guarantees $2\alpha > a_2 - a_1$, $2\alpha > b_2 - b_1$, $2\beta > c_2 - c_1$, and $2\beta > d_2 - d_1$ for all valid intervals in L75, in addition to $\alpha_k > b_2 - a_1, \beta_k > d_2 - c_1$ holding in §3 L147!)*
- **Section 3 (Closed-Form Reduction $G(a_1, \dots, a_n)$, L102–150):**
  - Exact counts independently re-derived: per staircase $25n + 7$ vertices, $41n + 8$ edges; two staircases + cycle glue (`2v, 6e`) give **$|V(G)| = 50n + 16$**, **$|E(G)| = 82n + 22$**.
  - Simplicity, connectedness, exact series-parallel decomposition of the main block $\bigl(G_A^{\mathrm{core}} ; (e_P \parallel \mathrm{SH}_{AB}) ; G_B^{\mathrm{core}}\bigr) \parallel (e_Q \parallel \mathrm{SH}_{BA})$ plus 1-cut $K_3$ pin blocks $\implies K_4$-minor-free, exact $\mathrm{tw}(G) = 2$.
  - All parameter bounds verified: super-increasing margin $D_k - W_{k-1}^{(\tau)} \ge 2S + 4 \ge 6$; even $2\Delta_k^{(\tau)}$ with identical width $b_2 - a_2 = d_1 - c_1 = W_{k-1}^{(\tau)}$; $W_{uv} \ge 8 D_{\max} + 99 > D_{\max} \ge W_{k-1}^{(\tau)}$; all weights in $[1, L]$ with $L = O(S \cdot 3^n)$ ($O(n + \log S)$ bits). Airtight.
- **Section 4 (Soundness & Completeness, L153–207):**
  - Soundness: Same-Half 2-Path spanning subgraph + reflection $\ell \mapsto L - \ell$ puts all main terminals in $[0, M - 1]$; Lemmas 1–4 give $I_1 \cup I_2 = J_1 \cup J_2 = [n]$ and $dx_n^{(A)} + dy_n^{(A)} \ge \mathrm{TOT}_A + \sum_{I_1 \cap I_2} c_k^{(A)}$, $dx_n^{(B)} + dy_n^{(B)} \ge \mathrm{TOT}_B + \sum_{J_1 \cap J_2} D_k$; final edges $P, Q$ resolve deterministically ($\ell(x_n) \ge Y_0 + 9D_{\max} + 100 > Y_0 + D_{\max} \ge \ell(y_n)$) giving $dx_n^{(A)} + dy_n^{(B)} \le T$ and $dx_n^{(B)} + dy_n^{(A)} \le T$; summing forces exact equality throughout ($I_1 \cap I_2 = J_1 \cap J_2 = \emptyset$ and $\sum_{I_1} D_k - \sum_{J_1} D_k = S - \sum_{I_1} a_k$); super-increasing $D_k$ ($K = 4S + 4 > S$) forces $I_1 = J_1$ and $\sum_{I_1} a_k = S$.
  - Completeness: explicit closed-form witness $\ell_I$ satisfies every pin, branching gadget, coupler, Same-Half 2-Path, and $dx_n^{(A)} + dy_n^{(B)} = dx_n^{(B)} + dy_n^{(A)} = T$. $\mathsf{NP}$-membership is immediate. Airtight.

## 3. Independent Zero-Float Verification

Written and executed from scratch (pure `int` + Wald–Colbourn $\mathrm{tw} = 2$ elimination + raw zero-hint zero-symmetry CP-SAT, BEFORE inspecting `verify.py`):
1. **10 diverse YES & NO `PARTITION` instances (`n = 2..5`, up to `|V| = 266, |E| = 432, L = 594,504`):** Independently verified simplicity, connectedness, exact $|V| = 50n + 16, |E| = 82n + 22$, exact $\mathrm{tw}(G) = 2$ (degree-$\le 2$ elimination empties $G$ and triangles exist), edge-by-edge completeness witness $\ell_I$ on all YES instances, and raw CP-SAT `FEASIBLE` $\iff$ `PARTITION` YES (`0` mismatches).
2. **Target `verify.py` (inspected post-audit):** Pure `int` + OR-Tools CP-SAT, AST-verified `0` float literals / `0` `float()` calls / `0` `ast.Div` nodes; ran `.venv/bin/python -B -W error -u targets/fiala-1507.00640-ca-tw2/verify.py` -> exit `0`, **`ALL 24/24 INSTANCES (11 YES + 13 NO) PASSED!` (`ALL CHECKS PASSED`)** up to $n = 6, |V| = 316, L = 11{,}493{,}680$.
