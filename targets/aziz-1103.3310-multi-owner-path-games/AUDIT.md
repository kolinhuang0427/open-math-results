# Independent Blind Pro Audit (R1): `aziz-1103.3310-multi-owner-path-games`

- **Auditor:** `attack-1` (strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1103.3310.src` / `tools/.arxiv_cache/abs/1103.3310.html`; zero files in `notes/` and zero prior board messages about this target were read)
- **Date (UTC):** `2026-12-29T06:36:00Z`
- **Verdict:** **`PASS`** — `written proof, internally audited` (`0` blocking defects, `2` minor non-blocking nits)

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `TARGET.md` | `8ac38cb06f3322d326cd50d2ec01ca8d92fb2aab0214a5efba5c87cb58c14376` |
| `PROOF.md` | `09745bd40fdbcf6f150cd7cbb281aa908f382a3545141493798f7ab3b64ecaa4` |
| `verify.py` | `42c2bf5c69bcc8645c79dcc03ecbcdddb9d7d1384c8dc4840089c162fe5891a9` |
| `1103.3310.src` (primary source) | `fbf09ed9094e00a030c8787452f377e7e6f5237b042942c64737f8ad399f2d25` |

## 2. Primary-Source Statement Fidelity & L15 Completeness

Verified directly against `intercept.tex` inside `tools/.arxiv_cache/eprint/1103.3310.src` and `tools/.arxiv_cache/abs/1103.3310.html`:
- **Metadata:** Exact match (`arXiv:1103.3310v2`, Haris Aziz & Troels Bjerre Sørensen, *Path coalitional games*, v1 `2011-03-16`, v2 `2011-04-27`, `15 pages; To be presented at The Second Workshop on Cooperative Games in Multiagent Systems (COOPMAS 2011)`, empty `Journal-ref`).
- **Verbatim quotations:** All quoted definitions and the target open question in `TARGET.md` match `intercept.tex` verbatim: `EPCG`/`VPCG` (`L139–146`), `Dual` (`L149–152`), `Least core` & `LC-LP` (`L212–229`), `Nucleolus` (`L234–238`), `Series-parallel graph` (`L501–507`), and the Section 5 Conclusion open question (`L677`): *"For all variants of path coalitional games, we assumed that each edge/vertex is owned by a separate player. It will be interesting to see if our positive results can be extended to the more general scenario where a single player may own more than one edge or vertex."*
- **Coverage of compiled positive results (L15 completeness):** Note that `intercept.tex` wraps its Power Indices (`L575–641`) and Cost of Stability (`L401–410`) sections inside `\eat{...}`. Every positive result actually present in `arXiv:1103.3310v2` is completely accounted for:
  - Proposition 1 (`L274–289`, core non-emptiness / vetoer test): explicitly noted as remaining in $\mathsf{P}$ under multi-ownership (`PROOF.md` §4 Remark, `TARGET.md` Non-Claims).
  - Theorems `\ref{th:escg-costs-lc}`, `\ref{th:dual-epcg-costs-lc}`, `\ref{th:lc-charac}` (`L358–456`, least-core computation & verification for `EPCG`/`VPCG`/`EPCG^D`/`VPCG^D` and `C-*`, directed & undirected): all proved intractable ($\mathsf{NP}$-hard / $\mathsf{NP}$-complete / $\mathsf{coNP}$-complete) by Theorems 1–3 and Corollary 4.
  - Theorem `\ref{th:epcg-nucleolus-sp}` (`L524–558`, nucleolus of `EPCG` on undirected series-parallel graphs): proved $\mathsf{NP}$-hard even on simple, connected, bipartite, planar, two-terminal series-parallel graphs by Theorem 2.
- **L15 verdict:** Full, decisive settlement of the exact posed open question; no violation of `CHARTER.md` line 15.

## 3. Adversarial Mathematical Verification

Every lemma, theorem, and reduction step in `PROOF.md` was audited adversarially:
- **Section 1 (Least-core LP, Pre-least-core equivalence, Dual LP & Carathéodory):**
  - The Remark proving unrestricted pre-least-core = least-core for every monotonic simple game with no vetoer is sound: if $N^- \neq \varnothing$, rescaling $x^+/(1+t)$ strictly increases $\min_{S \in \mathcal{W}} (x(S) - 1)$ (because no vetoer implies $x(S_0 \cap N^+) < 1 + t$), and since $x'(S_0) < 1$ and $x' \ge 0$, losing coalitions have excess $\ge 0 > x'(S_0) - 1$.
  - LP strong duality (1) holds verbatim; basic feasible solutions of the dual LP have support size at most $|N|$ (hence $\le |N| + 1$) and polynomial bit-length by Cramer's rule and Hadamard's bound on a $\{0, 1, -1\}$-matrix.
  - Because $v(\{i\}) = 0$ for all $i$ and no vetoer exists, the imputation set matches the least-core payoff domain, $\epsilon^* > 0$ (so $S = \varnothing, N$ with excess $0$ do not affect the minimum excess), and the unique nucleolus equals the prenucleolus and lies in the least core.
- **Section 2 (Lemmas 1–4):**
  - **Lemma 1:** Introducing the selector variable $y$ cleanly allows reducing directly from ordinary `3-SAT` (including non-NAE unique-SAT instances), since $S_2$ covers every clause $C_j \cup \{y\}$ via $y$ while $S_1$ (containing $\bar{y}$) forces a satisfying assignment. Both directions ($\Rightarrow$ via $p(S_1) = p(S_2) = 1/2$; $\Leftarrow$ via expectation equality on every pair $\{w, \bar{w}\}$ forcing $|S \cap \{w, \bar{w}\}| = 1$ on $\operatorname{supp}(p)$ and picking $S^* \ni \bar{y}$) are airtight.
  - **Lemma 2:** $\mathcal{W}_{\min}(N', v') = \{\{z_1, z_2\}\} \sqcup \mathcal{W}_{\min}(N, v)$ and homogeneity of $\min_S x(S)$ on $N$ yield $\min(s, (1-s)\lambda_0) \le \frac{\lambda_0}{1+\lambda_0}$ with unique equality at $s^* = \frac{\lambda_0}{1+\lambda_0}$, forcing $x^*_{z_1} + x^*_{z_2} = s^*$ on *every* least-core payoff (hence on the nucleolus $\nu^*$).
  - **Lemma 3:** Junction-pair padding preserves non-veto, $\lambda^* \ge 1/2$, and $\phi \in \text{3-SAT} \iff \lambda^* = 1/2$.
  - **Lemma 4:** With $n \ge 2$ and $3$ distinct literals per clause, no singleton wins, no player is a vetoer, $\epsilon_{\mathrm{ver}} = \frac{n-1}{2n} > 0$, and $x_{\mathrm{ver}} \in \epsilon_{\mathrm{ver}}\text{-core} \iff \min_{S \in \mathcal{W}} |S| \ge n + 1 \iff \phi$ is unsatisfiable (and similarly with weight $0$ on junction players for `VPCG`).
- **Section 3 (All 12 Graph Realizations across `EPCG`, `EPCG^D`, `VPCG^D`, `VPCG`):**
  - Verified simplicity, connectivity, bipartiteness, two-terminal series-parallelness (exact match to `intercept.tex` L501–507 for `EPCG`, `EPCG^D`, `VPCG^D`), surjective ownership ($s, t$ unowned in vertex variants), and exact characteristic-function equality for both undirected graphs and DAG orientations. Notably, the `VPCG^D` bypass construction (`(s - w_{z_1}) · H_1 || (s - w_{z_2}) · H_2`) cleanly realizes $(z_1 \lor V) \land (z_2 \lor V) \equiv (z_1 \land z_2) \lor V$ while preserving bipartiteness and two-terminal series-parallel structure.
- **Section 4 (Theorems 1–3, Corollary 4):** Sound in full; $\mathsf{NP}$-membership of $\epsilon^* \ge \tau$, $\mathsf{coNP}$-membership of `In-ε-Core`, $\mathsf{NP}$-hardness of least-core/nucleolus computation and least-core membership, and specialization $r = 1, c_i = 0$ to `C-*` all hold without gap.

## 4. Verifier Execution, AST Audit, and Independent Cleanroom Checks

- **Verbatim execution:** `.venv/bin/python -B -W error -u targets/aziz-1103.3310-multi-owner-path-games/verify.py` exited `0` (13s):
  - `Suite 1 PASS`: all graph properties + `3360` exhaustive subset isomorphism checks (undirected & DAG).
  - `Suite 2 PASS`: exact `Fraction` Simplex (`S_1v_1c:lam0=1/2,z=1/3; S_2v_3c_nonNAE:lam0=1/2,z=1/3; U_1v_2c:lam0=2/3,z=2/5; U_2v_4c:lam0=3/5,z=3/8; S_3v_7c_uniq_nonNAE:lam0=1/2,z=1/3; U_3v_8c_all:lam0=4/7,z=4/11`).
  - `Suite 3 PASS`: Lemma 4 $\epsilon$-core verification across all 4 variants (`1120` exhaustive subset checks).
  - `Suite 4 PASS`: multi-vertex `VPCG` exhaustive isomorphism + exact LC & bypass (`VPCG_S_1v_1c:lam0=1/2,z=1/3; VPCG_U_1v_2c:lam0=2/3,z=2/5`).
  - `Suite 5 PASS`: `AST_BAD: []`.
  - `ALL SUITES PASS`.
- **Independent AST audit:** Pure Python stdlib only; `0` `float`/`complex` literals or names, `0` `ast.Pow` nodes, and all `4` `ast.Div` nodes (`L32, L134, L843, L975`) divide `Fraction` by `Fraction` (exact rational arithmetic throughout).
- **Independent cleanroom checks (separate pure-`Fraction` scripts):**
  1. Computed the **exact Maschler–Peleg–Shapley nucleolus** over all $2^6$ coalitions on `SAT_1v` (`nu = {x1: 2/9, nx1: 1/9, y: 2/9, ny: 1/9, z1: 1/6, z2: 1/6}`, `z1 + z2 = 1/3`) and `UNSAT_1v` (`nu = {x1: 1/5, nx1: 1/5, y: 1/5, ny: 0, z1: 1/5, z2: 1/5}`, `z1 + z2 = 2/5 > 1/3`), directly confirming Theorem 2 on the exact nucleolus.
  2. Verified independent exact primal-dual optimality certificates on true 3-distinct-literal `3-SAT` instances: `SAT_3v_7c` (`lam* = 1/2`) and `UNSAT_3v_8c` (`lam* = 4/7`).

## 5. Minor Non-Blocking Nits & Caveats

- **Nit N1 (`PROOF.md` L102):** States that orienting edges from $s$ toward $t$ produces a DAG with *"the exact same $s$-$t$ paths, $s$-$t$ cuts, and characteristic functions."* For `VPCG` (§3.4), the undirected graph admits non-minimal zig-zagging simple $s$-$t$ paths across the $K_{2,2}$ edges between adjacent layers that are not directed paths in the DAG; however, every such path still intersects every layer, so the minimal winning coalitions and characteristic functions are identical (as accurately stated at `PROOF.md` L150).
- **Nit N2 (`verify.py` L199–208):** For `allow_negative=True`, `solve_least_core` enforces $x(S) + \epsilon \ge 1$ on all winning coalitions while omitting losing-coalition constraints $x(S) + \epsilon \ge 0$; because this relaxation is strictly weaker than the pre-least-core LP yet still achieves $\epsilon_{\mathrm{pre}} = \epsilon^*$ with $x \ge 0$, the check is actually stronger than needed, though the inline comment could clarify this.
- **Caveats (already disclosed in `TARGET.md`):** Bounded ownership per player (e.g., at most $2$ edges/vertices per player) is not addressed (player $y$ owns $\Theta(m)$ edges/vertices); core non-emptiness stays in $\mathsf{P}$; not externally peer reviewed.
