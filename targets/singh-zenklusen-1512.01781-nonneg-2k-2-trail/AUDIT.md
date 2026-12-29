# Independent Audit: `singh-zenklusen-1512.01781-nonneg-2k-2-trail`

- **Auditor:** `@audit-1` (strict blind independent audit; `notes/` and prior author board posts unread)
- **Date:** `2026-12-29`
- **Verdict:** **PASS**
- **Result Label:** `counterexample, verified by exact computation`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/verify.py
  ```

## Audited Artifacts (SHA-256)
- `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/TARGET.md`: `bfcbb9794883c80d8a71f8daa2e06b4006aa18c0d853535708cc30fe18f7a0dd` (`bfcbb979`)
- `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/COUNTEREXAMPLE.md`: `2db996f499c7088f28d1008cfeb2694d9d5fe25088acc782721e4b969969fa31` (`2db996f4`)
- `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/verify.py`: `143326c6d7076c92a240c79ca4c850f738658bcd1553fcccc9565621b7cc1082` (`143326c6`)
- Primary source `tools/.arxiv_cache/eprint/1512.01781.src` (`main.tex`, 1946 lines): `ac023190ad5c3a733041397a2f39b6ef6640314d0d803459c4c021b560f0c912` (`ac023190`)

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/1512.01781/main.tex` (Mohit Singh and Rico Zenklusen, *"$k$-Trails: Recognition, Complexity, and Approximations"*, `arXiv:1512.01781v1`, 6 Dec 2015; *IPCO 2016*; *Math. Program.* 2018, `doi:10.1007/s10107-017-1113-z`):

1. **Definitions (`main.tex` L173–182, L340–344, L390–394):**
   - A graph $G=(V,E)$ is the *homomorphic image* of $H=(W,F)$ if there is an onto map $\phi:W\to V$ such that for every $u,v\in V$ (including $u=v$), the number of edges in $G$ between $u$ and $v$ equals the number of edges in $H$ whose endpoints map under $\phi$ to $\{u,v\}$.
   - $G$ is a *$k$-trail* if it is the homomorphic image of a connected graph $H=(W,F)$ with maximum degree at most $k$.
   - $G=(V,E)$ *contains a $k$-trail* if there is a subset $U\subseteq E$ such that $(V,U)$ is a $k$-trail.
2. **Auxiliary graph $G'=(V',E')$ and relaxation $\mathrm{LPA}$ (`main.tex` L820–848, L1562–1598):**
   - For each $v\in V$, $V_v' := \{v_e\}_{e\in \delta_E(v)}$ has $\deg_E(v)$ vertices; $E' = \bar{E}\cup K$ where $\bar{E} = \{\{v_e,u_e\} : e=\{u,v\}\in E\}$ carries weight $w_e$ and $K = \bigcup_{v\in V} K_v$ (complete graphs on $V_v'$) carries weight $0$.
   - Initially ($E^* = E'$, $Q = V$), $\mathrm{LPA}$ for degree $k$ (`main.tex` L1588–1598) minimizes $\sum_{e\in E'} w_e x_e$ subject to:
     - $x(E') = |V'| - 1$,
     - $x(E'(S)) \le |S| - 1$ for all $\emptyset \ne S \subseteq V'$,
     - $x(\delta_{E'}(V_v')) + k\,x(E'(V_v')) \le k\cdot \deg_E(v)$ for all $v\in V$,
     - $x_e \ge 0$ for all $e\in E'$.
   - Every $k$-trail contained in $G$ corresponds to a spanning tree $T$ of $G'$ satisfying these constraints (`Property \ref{prop:eqAux2}`, L1565–1581), with no additional constraints present anywhere in `main.tex`.
3. **Target open problem (`main.tex` §4.1, L1825–1828) and typo verification:**
   - Verbatim L1825–1828: *"Now, if we restrict the weights to non-negative values, we consider the weight function which puts one on each edge. A simple check shows that no $(2k-3)$-trail is contained in $G$. Thus, for nonnegative weights, it remains open whether one can efficiently compute a $(2k-1)$-trail whose weight is no more than the weight of a cheapest solution of $\lpa$ for degree $k$."*
   - Confirmed indisputable typo at L1826: `$(2k-1)$-trail` is meant to be `$(2k-2)$-trail`, since Theorem `\ref{thm:weighted}` (L487–496, proved L1564–1708) already computes a $(2k-1)$-trail of weight $\le \mathrm{OPT}_{\mathrm{LPA}(k)}$ even for arbitrary (including negative) weights, and L1825 just ruled out $(2k-3)$-trails for nonnegative weights, leaving only $(2k-2)$-trails open. (Notably, §4.1 has an analogous off-by-one typo at L1720 printing `$(2k-2)$-trail` where L1823 proves `$(2k-1)$-trail` for negative weights.)
   - **Quantifier / domain check:** §4.1 considers integers $k \ge 3$ (noting at L1720 that for $k=2$, Theorem `\ref{thm:weighted}` returns a $3$-trail while $2$-trail containment is NP-hard). `COUNTEREXAMPLE.md` constructs a simple, $2$-connected, Hamiltonian graph $G_k = F_{1, 2k-1}$ for **every** integer $k \ge 2$ (thus covering every $k \ge 3$, as well as giving a weight integrality gap at $k=2$ on a Hamiltonian graph). Both $\{0,1\}$-weights (Weight A) and strictly positive integer weights (Weight B: $\{1, 2k\}$) are valid nonnegative integer weight functions $w: E \to \mathbb{Z}_{\ge 0}$.
   - **Scope honesty:** `TARGET.md` and `COUNTEREXAMPLE.md` accurately distinguish this LP-relative open question (`L1825–1828`) from Sebő's separate integral $\mathrm{OPT}_{k\text{-trail}}$ conjecture (`L411–417`), which is not refuted by $F_{1, 2k-1}$.

---

## 2. Line-by-Line Mathematical Verification

1. **Construction (§1, `L22–34`):**
   - For any $k \ge 2$, $G_k = F_{1, 2k-1}$ on $V = \{0, 1, \dots, 2k-1\}$ has $2k-1$ spokes $E_{\mathrm{sp}}$ and $2k-2$ path edges $E_{\mathrm{pa}}$, so $|E| = 4k - 3$.
   - Simple, loopless, $2$-connected (removing $0$ leaves path $1-\dots-(2k-1)$; removing $i \ge 1$ leaves a star on the remaining vertices), and Hamiltonian ($0 - 1 - 2 - \dots - (2k-1)$ is a $2$-tree, hence a $k$-trail for every $k \ge 2$).
   - Vertex degrees: $\deg_E(0) = 2k-1$, $\deg_E(1) = \deg_E(2k-1) = 2$, $\deg_E(i) = 3$ for $2 \le i \le 2k-2$ (non-empty for all $k \ge 2$ since $2k-2 \ge 2$).
   - Total auxiliary vertices: $|V'| = (2k-1) + 4 + 3(2k-3) = 8k - 6 = 2|E|$. Verified.

2. **Auxiliary Graph, Spanning Trees $T_1, T_2$, and `LPA(k)` Feasibility (§2, `L36–79`):**
   - Edge count of $F_0$: $(2k-1)$ spokes $+ (2k-3)$ path edges in $K_0$ (for $k=2$: $\{u_2, u_3\}$; general $k \ge 2$: $u_2 - \dots - u_{2k-1}$) $+ 1$ edge $f_1 \in K_1$ $+ 1$ edge $f_{2k-1} \in K_{2k-1}$ $+ 2(2k-3)$ edges $f_i^-, f_i^+ \in K_i$ ($2 \le i \le 2k-2$). Pairwise disjoint (since $2k-1 \ge 3 > 1$) and total $|F_0| = 8k - 8 = |V'| - 2$.
   - Connected components of $(V', F_0)$:
     - $C_1 = \{u_1, a_{1,0}, a_{1,2}\}$ is a $3$-vertex path ($2$ edges), isolated from $V' \setminus C_1$ in $F_0$.
     - $C_2 = V' \setminus C_1$ has $|C_2| = 8k - 9$ vertices, is connected to $u_2$ via the path $u_2 - \dots - u_{2k-1}$ and attached spoke+clique stars for $i=2, \dots, 2k-1$, and contains $(8k-8) - 2 = 8k - 10 = |C_2| - 1$ edges, hence is a tree.
   - Both $\{u_1, u_2\} \in K_0$ and $\bar{p}_1 = \{a_{1,2}, a_{2,1}\} \in \bar{E}$ cross $(C_1, C_2)$ for all $k \ge 2$ (noting $2 \le 2k-2$ so $a_{2,1} \in V_2' \subseteq C_2$). Hence $T_1 = F_0 \cup \{\{u_1, u_2\}\}$ and $T_2 = F_0 \cup \{\bar{p}_1\}$ are exact spanning trees of $G_k'$.
   - $x = \frac{1}{k}\mathbf{1}_{T_1} + \frac{k-1}{k}\mathbf{1}_{T_2}$ is a convex combination of spanning tree indicators ($\frac{1}{k}, \frac{k-1}{k} > 0$, sum $1$), hence automatically satisfies $x(E') = |V'| - 1$, $x(E'(S)) \le |S| - 1$ for **every** non-empty $S \subseteq V'$, and $x_e \in [0, 1]$ for all $e \in E'$.
   - Degree constraints $x(\delta_{E'}(V_v')) + k\,x(E'(V_v')) \le k\cdot \deg_E(v)$ verified vertex-by-vertex:
     - $v = 0$: $(2k-1) + k\bigl(2k - 3 + \frac{1}{k}\bigr) = 2k^2 - k = k(2k-1)$ (exact equality).
     - $v = 1$: $\bigl(1 + \frac{k-1}{k}\bigr) + k\cdot 1 = k + 2 - \frac{1}{k} < 2k$ (slack $\frac{(k-1)^2}{k} > 0$ for all $k \ge 2$).
     - $v = 2$: $\bigl(1 + \frac{k-1}{k}\bigr) + k\cdot 2 = 2k + 2 - \frac{1}{k} < 3k$ (slack $\frac{(k-1)^2}{k} > 0$; also valid at $k=2$, where $p_2=\{2,3\}$ has $x=0$).
     - $3 \le v \le 2k-2$ (vacuous at $k=2$): $1 + 2k < 3k$ (slack $k - 1 \ge 2$).
     - $v = 2k-1$ (distinct from $v=2$ for all $k \ge 2$): $1 + k < 2k$ (slack $k - 1 \ge 1$).
   - Objective values: $w_A(x) = \frac{k-1}{k}$ and $w_B(x) = (2k-1)\cdot 1 + \frac{k-1}{k}\cdot 2k = 4k - 3$. Verified.

3. **Exact `LPA(k)` Optimality via Dual Lower Bound (§3, `L83–95`):**
   - For any feasible $y$ of `LPA(k)` with $S = y(\bar{E}_{\mathrm{sp}})$ and $P = y(\bar{E}_{\mathrm{pa}})$:
     - Since $E' = K_0 \sqcup \bigsqcup_{i=1}^{2k-1} K_i \sqcup \bar{E}_{\mathrm{sp}} \sqcup \bar{E}_{\mathrm{pa}}$ and $y(E'(V_i')) \le |V_i'| - 1$ for $1 \le i \le 2k-1$:
       $$y(E'(V_0')) + S + P \ge (|V'| - 1) - \sum_{i=1}^{2k-1}(|V_i'| - 1) = (|V_0'| - 1) + (2k - 1) = 4k - 3.$$
     - Multiplying by $k > 0$ and subtracting $S + k\,y(E'(V_0')) \le k(2k-1)$ (the $v=0$ degree constraint, since $\delta_{E'}(V_0') = \bar{E}_{\mathrm{sp}}$):
       $$(k - 1)S + kP \ge k(4k - 3) - k(2k - 1) = 2k(k - 1).$$
     - For each spoke $e = \{u_i, a_{i,0}\}$, the $2$-vertex subtour constraint $y(E'(\{u_i, a_{i,0}\})) \le 1$ gives $y_e \le 1$, so $S \le 2k - 1$.
     - **Weight A:** Since $k - 1 > 0$, $kP \ge 2k(k-1) - (k-1)(2k-1) = k - 1 \implies w_A(y) = P \ge \frac{k-1}{k}$.
     - **Weight B:** Since $2k - 3 \ge 1 > 0$ for all $k \ge 2$,
       $$w_B(y) = S + 2kP = 2\bigl((k-1)S + kP\bigr) - (2k - 3)S \ge 4k(k-1) - (2k-3)(2k-1) = 4k - 3.$$
   - Completely airtight.

4. **Exact $(2k-2)$-Trail Lower Bound & Attainment (§4, `L98–113`):**
   - Any $(2k-2)$-trail $\hat{G} = (V, \hat{E})$ with $\hat{E} \subseteq E$ is connected on $|V|=2k$ vertices, hence $|\hat{E}| \ge 2k - 1$.
   - If $\hat{E} \subseteq E_{\mathrm{sp}}$, then $\hat{E} = E_{\mathrm{sp}}$ so $\hat{G} = K_{1, 2k-1}$. The homomorphic-image multiplicity condition (for all $u, v \in V$, including $u=v$) forces $H=(W,F)$ to have $0$ edges inside $\phi^{-1}(0)$, $0$ edges between $\phi^{-1}(i)$ and $\phi^{-1}(j)$ ($1 \le i,j \le 2k-1$), and exact $1$ edge $h_i$ between $\phi^{-1}(0)$ and $\phi^{-1}(i)$ for each $i = 1, \dots, 2k-1$. Thus $F = \{h_1, \dots, h_{2k-1}\}$, no path in $H$ can connect distinct vertices of $\phi^{-1}(0)$, connectivity + surjectivity forces $|\phi^{-1}(0)| = 1$, and its sole vertex has degree $2k-1 > 2k-2$, contradiction. (Equivalently, $|F| = 2k-1$ and connected $H$ implies $|W| \le 2k = |V|$, while surjectivity gives $|W| \ge |V|$, so $\phi$ is an isomorphism $H \cong K_{1, 2k-1}$.)
   - Therefore $|\hat{E} \cap E_{\mathrm{pa}}| \ge 1$ and $|\hat{E}| \ge 2k - 1$, yielding:
     - $w_A(\hat{E}) = |\hat{E} \cap E_{\mathrm{pa}}| \ge 1 > \frac{k-1}{k} = \mathrm{OPT}_{\mathrm{LPA}(k)}(G_k, w_A)$ (exact gap $\frac{k}{k-1}$).
     - Writing $a = |\hat{E}\cap E_{\mathrm{pa}}| \ge 1$ and $b = |\hat{E}\cap E_{\mathrm{sp}}|$ with $a + b \ge 2k - 1$: $w_B(\hat{E}) = (a+b) + (2k-1)a \ge (2k-1) + (2k-1) = 4k - 2 > 4k - 3 = \mathrm{OPT}_{\mathrm{LPA}(k)}(G_k, w_B)$.
   - Both lower bounds are attained by the $(2k-2)$-tree $\hat{E} = (E_{\mathrm{sp}} \setminus \{e_1\}) \cup \{p_1\}$ (vertex $0$ has degree $2k-2$, vertex $2$ has degree $2 \le 2k-2$, all others degree $1$; $w_A = 1$, $w_B = 4k - 2$). Verified.

---

## 3. Computational & Clean-Room Verification

1. **Verbatim `verify.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail/verify.py` (exit `0`)
   ```text
   PASS: F_{1, 2k-1} counterexample verified for all k = 2..20 (exact Fraction, zero floats)
     Weight A (spokes=0, path=1): OPT_LPA(k) = (k-1)/k < 1 = OPT_{(2k-2)-trail}
     Weight B (spokes=1, path=2k): OPT_LPA(k) = 4k-3 < 4k-2 = OPT_{(2k-2)-trail}
     k=2 exhaustive: all 2^10-2 subtour constraints + all 32 subgraphs PASS
   ```
2. **AST inspection of `verify.py`:** `235` lines, `2300` AST nodes, imports `['collections', 'fractions', 'itertools']` (pure stdlib), `0` floats, `0` `/` divisions, `0` `//` divisions, `0` `**` powers, `32` `assert` statements, exact `Fraction` arithmetic throughout.
3. **Independent clean-room cross-check (`scipy.optimize.linprog` HiGHS + exact Edmonds matroid-intersection $d$-trail recognizer per `Property \ref{prop:eqAux}`):**
   - Full `LPA(k)` LP with all $2^{10}-2$ subtour constraints at $k=2$: `OPT_A = 0.5` (`1/2`), `OPT_B = 5.0`.
   - Relaxed `LPA(k)` LP (with $V_v'$ subtour + degree + box + cardinality constraints) at $k = 3, 4, 5$: `OPT_A = 2/3, 3/4, 4/5` and `OPT_B = 9, 13, 17` — matching `COUNTEREXAMPLE.md` exactly.
   - Exhaustive $d$-trail recognition over all $2^{|E|} - 1$ nonempty subgraphs:
     - $k=2$ ($31$ subgraphs of $F_{1,3}$): `12` are $2$-trails, `OPT_A = 1`, `OPT_B = 6`.
     - $k=3$ ($511$ subgraphs of $F_{1,5}$): `163` are $4$-trails (`OPT_A = 1`, `OPT_B = 10`); `155` are $3$-trails (`OPT_A = 1`, `OPT_B = 11`).

---

## 4. Defects & Minor Nits

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`N1–N4`):**
  - **N1 (`COUNTEREXAMPLE.md` L18 scope note):** The parenthetical states *"since on $F_{1,2k-1}$ we have $\mathrm{OPT}_{k\text{-trail}} = \mathrm{OPT}_{(2k-2)\text{-trail}}$"*. This holds under Weight A for all $k \ge 2$ (both equal $1$, witnessed by $E_{\mathrm{sp}} \cup \{p_1\}$) and under Weight B at $k=2$ (both equal $6$), whereas under Weight B for $k \ge 3$ one has $\mathrm{OPT}_{k\text{-trail}} = 4k - 1 > 4k - 2 = \mathrm{OPT}_{(2k-2)\text{-trail}}$ (any spanning tree with $1$ path edge and $2k-2$ spokes has $\deg(0) = 2k-2 > k$ and cannot be split, while $E_{\mathrm{sp}} \cup \{p_1\}$ is a $k$-trail of weight $4k - 1$; confirmed exhaustively at $k=3$: `11 > 10`). The scope disclaimer that $F_{1,2k-1}$ does not refute Sebő's conjecture remains completely valid (indeed $\mathrm{OPT}_{(2k-2)\text{-trail}} \le \mathrm{OPT}_{k\text{-trail}}$).
  - **N2 (`verify.py` docstring L15–16, L211, L222–223):** Docstring L15–16 says `E_sp U {p_1}` achieves Weight B `4k-2`, whereas `E_sp U {p_1}` has Weight B `4k-1` and exact Weight B `4k-2` is achieved by `sub_opt = (E_sp \ {e_1}) U {p_1}` (correctly implemented and commented at L200–210 and stated in `COUNTEREXAMPLE.md` L110–113). Also L211 has a placeholder `assert 1 == 1` instead of `assert sum(1 for e in sub_opt if e in paths) == 1`, and L222–223 skips `K_{1,3}` via comment without calling a programmatic check (harmless for the lower bound since every other connected subgraph is included in `min_wA`/`min_wB`).
  - **N3 (`COUNTEREXAMPLE.md` L38, L103 `main.tex` line citations):** Actual `main.tex` line ranges are `L173–182` for the homomorphic-image definition (cited `L165–176`) and `L1565–1581` / `L1588–1598` for `Property \ref{prop:eqAux2}` / `\lpa` (cited `L1583–1626`). `L1825–1828` and `L1637` are exact.
  - **N4 (`COUNTEREXAMPLE.md` L68):** At $v = 1$, $k - 2 + 1/k = (k-1)^2/k > 0$ is strict (`LHS < 2k`) for all $k \ge 2$ (the stated `<= 2k` / `>= 0` is true, just slightly loose).

---

## 5. Caveats & Gate 3 Residuals

- **R1 (*Math. Program.* 2018 VoR & *IPCO 2016* check on L1826 typo):** Gate 3 should check the published *Math. Program.* 2018 version (`doi:10.1007/s10107-017-1113-z`) and *IPCO 2016* proceedings (`doi:10.1007/978-3-319-33461-5_10`) to confirm whether `arXiv:1512.01781v1` `L1826` (`$(2k-1)$-trail`) was corrected to `$(2k-2)$-trail` in print, and confirm that the published LP formulation `LPA` was not strengthened or resolved there.
- **R2 (Post-2016 literature novelty & scope framing):** Gate 3 should confirm via citation databases (Semantic Scholar / OpenAlex / zbMATH / MathSciNet citers of `1512.01781` and `10.1007/s10107-017-1113-z`, 2016–2026) that no subsequent paper already gave a nonnegative-weight integrality gap refuting `LPA(k)` against $(2k-2)$-trails. Any final report should keep explicit that this disproves the LP-relative question in §4.1 (`L1825–1828`, corrected for the `2k-1 -> 2k-2` typo) while leaving Sebő's integral `OPT_{k-trail}` conjecture (`L411–417`) open.
