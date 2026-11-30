# Gate 3 Independent Adversarial Audit (`audit-2`): `bulin-1406.6413-zigzag-maltsev-preservation`

- **Auditor:** `audit-2` (Pro / `auto`, blind Gate 3)
- **Date:** `2026-11-30`
- **Target:** `targets/bulin-1406.6413-zigzag-maltsev-preservation/`
- **Primary Source Verified Verbatim:** `arXiv:1406.6413` (`digraph_reduction_final.tex` unpacked directly from `tools/.arxiv_cache/eprint/1406.6413.src`, 2,126 lines; published as *LMCS* 11(4:18), 2015, `doi:10.2168/LMCS-11(4:18)2015`).
- **Verdict:** **PASS**

---

## 1. Primary Source & Problem Fidelity Audit

Verified directly against the unpacked LaTeX source `digraph_reduction_final.tex`:

- **Open Problem (`L2032–2034`):** Verbatim match: *"Still, we were not able to extend our result to include all linear idempotent Maltsev conditions (in particular, nonbalanced identities in more than two variables). Is it possible to characterize linear idempotent Maltsev conditions preserved by our construction? In particular, does it preserve precisely those which hold in the zigzag?"*
- **Terminology (`L474–499`):** Linear ($\le 1$ operation symbol per side), balanced (`L480`: $\mathrm{var}(u) = \mathrm{var}(v)$, i.e., regular), idempotent ($f(x, \dots, x) \approx x \in \Sigma$), strong Maltsev condition (finite set of identities). `PROOF.md` (`L21, L29, L262`) faithfully matches `L480` and `Claim 2` (`L1483–1524`, confirmed to be the 2nd `\begin{clm}` in `digraph_reduction_final.tex`, following `L1426` and preceding `L1526`).
- **Construction $\mathcal{D}(\mathbb{A})$ (`L735–775`) & Zigzag $\mathbb{Z}$ (`L1116–1125`):** Exact match on $\mathbb{Q}_{\mathcal{I}}$ (leading $\bullet \to \bullet$, $k$ segments $\mathbb{Q}_{\mathcal{I}, l}$, trailing $\bullet \to \bullet$), $\mathbb{P}_e = \mathbb{Q}_{\{i \mid a = r_i\}}$, `Observation` (`L756–763`), `Proposition rem:number` (`L861–867`), `Lemma lem:forwardreduction` (`L887–904`), `Theorem thm:preserved_conditions` (`L1030–1038`), `Lemma lemma:zigzag` (`L1130–1163`), `Example eg:fsp` (`L2002–2014`, `78v/80e` at `L2021`), and `Remark` (`L880–882`, Feder–Vardi Theorem 13 on digraphs).
- **Companion-Question Scoping (`L21, L263`):** Explicitly and honestly distinguishes `L2032–2034` (completely resolved here) from the separate `L2097–2104` companion questions on Feder–Vardi's general bipartite construction and Atserias's construction (while properly noting the immediate corollary for Feder–Vardi Theorem 13 on digraphs).

---

## 2. Line-by-Line Adversarial Mathematical Audit (`PROOF.md`)

### Lemma 1 (`L42–67`: Single-Edge / Zigzag Pinning Lemma) — **SOUND**
- **Step 1 (`L54–57`):** Since $R \subseteq A^k$ is nonempty and $l \in [k]$ forces $k \ge 1$ and $A \neq \emptyset$, the level-0 vertices of $\mathcal{D}(\mathbb{A})$ are precisely $A$ and the level-$(k+2)$ vertices are precisely $R$ (every internal path vertex lies strictly at levels $1, \dots, k+1$ thanks to the leading and trailing edges). Thus $A = \{x : \exists y,\, x \stackrel{\mathbb{Q}}{\longrightarrow} y\}$ and $R = \{y : \exists x,\, x \stackrel{\mathbb{Q}}{\longrightarrow} y\}$ are pp-definable, and $a \stackrel{\mathbb{Q}_{\{j\}}}{\longrightarrow} \mathbf{r} \iff a = r_j$ forces $g(\mathbf{r}^1, \dots, \mathbf{r}^{r+1}) = (g|_A)^{(k)}(\mathbf{r}^1, \dots, \mathbf{r}^{r+1})$ coordinatewise (without even requiring idempotency of $g$).
- **Step 2 (`L59–65`):** $\mathbb{Q} \setminus \{\iota\mathbb{Q}, \tau\mathbb{Q}\}$ is a connected oriented path of $k \ge 1$ zigzags mapped into levels $\{1, \dots, k+1\}$, hence into a single connected component of $\mathcal{D}(\mathbb{A}) \setminus (A \cup R)$ adjacent to both $a_{\mathrm{out}}$ and $\mathbf{r}^{\mathrm{out}}$, which is uniquely $\mathbb{P}_{e_{\mathrm{out}}}$. Uniqueness of $\varphi_{e_{\mathrm{out}}} : \mathbb{Q} \to \mathbb{P}_{e_{\mathrm{out}}}$ follows from `Observation` (`L756–763`), and the explicit inductive check in `L65` is accurate. Furthermore, $\mathbb{Z}$ is rigid (its four vertices have distinct `(in, out)` degree pairs `(0,1), (2,0), (0,2), (1,0)`), so the isomorphisms $\Phi_e : \mathbb{P}_{e, l} \xrightarrow{\sim} \mathbb{Z}$ at `L49` are indeed unique.
- **Step 3 (`L67`):** Evaluating $\psi = \varphi_{e_{\mathrm{out}}}$ on $q_{00}, q_{01}, q_{10}, q_{11} \in \mathbb{Q}_l$ yields all four pinning identities.

### Lemma 2 (`L71–99`: Bipartite Equivalence for $\mathbb{Z}$) — **SOUND**
- Checked adversarial edge cases: non-regular identities, variable-only right-hand sides $q(\mathbf{u}) \approx y$, arbitrary arities $\ge 1$, multi-symbol signatures, variable-only identities $x \approx y$ (ruled out on $|S|=2$ so the equivalence holds vacuously) and $x \approx x$, and even infinite $\Theta$.
- Linearity ensures every ground instance $u^{\mathcal{E}}, v^{\mathcal{E}}$ lies in $\mathcal{T}_{\mathrm{ground}}$ (height $\le 1$) and that evaluating terms under $q^{\mathbb{Z}}(\mathbf{z}) = \rho([q(\mathbf{z})]_\sim)$ equals $\rho([u^{\mathcal{E}}]_\sim)$ directly with no nested term composition.
- All three valuations $v_{ST}, v_S, v_T$ are invariant under (G1)–(G3) (using idempotency of $q_S, q_T$ and $(S; \{q_S\}) \models \Theta$, $(T; \{q_T\}) \models \Theta$) and pairwise separate all $\binom{4}{2} = 6$ pairs in $Z = \{00, 01, 10, 11\}$. Since $E_{\mathbb{Z}} \subseteq S \times T$, (G1)+(G2)+condition (2) ensure $q^{\mathbb{Z}} \in \mathrm{Pol}(\mathbb{Z})$.

### Theorem 1 (`L104–154`: Refutation of the Zigzag Characterization via $\Sigma_{\mathrm{BOOM}}$) — **SOUND**
- **Condition:** $\Sigma_{\mathrm{BOOM}}$ (`L105`) is finite, linear, idempotent, nonbalanced (variable sets $\{x,y,z\}$ vs $\{x,y\}$ and $\{x,z\}$), in 3 variables — sharp against `Theorem thm:preserved_conditions`.
- **Part 1 (`L117–128`):** Verified piecewise definition overlap ($z = w \land y = z \implies y = w \implies g^{\mathbb{Z}}(x, y) = g^{\mathbb{Z}}(x, w)$), commutativity, idempotency, identities, and edge preservation for both $g^{\mathbb{Z}}$ and $f^{\mathbb{Z}}$ on $E_{\mathbb{Z}}$ (since $f^{\mathbb{Z}}(S^4) \subseteq S$, $f^{\mathbb{Z}}(T^4) \subseteq T$, and $(f^{\mathbb{Z}}(\mathbf{a}) = 00 \implies a_1 = 00)$ while $(f^{\mathbb{Z}}(\mathbf{b}) = 11 \implies b_1 = 11)$, ruling out $(00, 11)$).
- **Part 2 (`L130–148`):** $\mathbb{E}_1$ is rigid (hence a core) and satisfies $\Sigma_{\mathrm{BOOM}}$ via $(g^{\mathbb{Z}}|_S, f^{\mathbb{Z}}|_S)$ since every idempotent operation preserves a singleton relation. In $\mathcal{D}(\mathbb{E}_1)$, both cases $g|_A(0, 1) \in \{0, 1\}$ satisfy all hypotheses of Lemma 1 ($r=1$) and produce an explicit edge $\mathbf{c} \to \mathbf{d}$ in $\mathcal{D}(\mathbb{E}_1)^4$ forcing $(00_{e}, 11_{e}) \in E(\mathcal{D}(\mathbb{E}_1))$, impossible since $01_e$ is the unique out-neighbor of $00_e$.
- **Part 3 (`L150–153`):** In $\mathcal{D}(\mathbb{Z})$, $g|_Z$ preserves $S = \{00, 10\}$, and in both cases $g|_Z(00, 10) \in \{10, 00\}$, choosing $r = (00, 01)$ or $r = (10, 11)$ (both in $E_{\mathbb{Z}}$) uses idempotency of $g|_Z$ on $r$ to yield $(g|_Z)^{(3)}(e_1, e_2) = e_2$ (zigzag at slot 1), giving the exact same contradiction.

### Theorem 2 & Corollary 2.1 (`L159–194`: $\Sigma_{\mathrm{SEP}}$, Non-Upward-Closure, Impossibility of Test-Class Characterization) — **SOUND**
- **Part 1 (`L171`):** Both $\mathrm{WNU}(2) \vdash \Sigma_{\mathrm{SEP}}$ (via $g(x_1, x_2, y) = h(x_1, x_2)$, $f(x_1, x_2, y, z, w) = h(x_1, x_2)$, pure minors of $h$) and $\mathrm{Maltsev} \vdash \Sigma_{\mathrm{SEP}}$ (via $g(x_1, x_2, y) = y = p(y, y, y)$, $f(x_1, x_2, y, z, w) = p(y, z, w)$, pure minors of $p$) are verified. All listed template memberships ($\mathbb{Z}$, 2-element semilattice/lattice, $\mathcal{D}(\mathbb{E}_1)$, $\mathbb{C}_2$, $\mathbb{Z}_2^{\mathrm{core}}$) hold.
- **Part 2 (`L173–183`):** Since $\pi_l(R) = A$ and $A \neq \emptyset$, $R \neq \emptyset$, so Lemma 1 applies. Case A (inessential 3rd coordinate) cleanly extracts a $\mathrm{WNU}(2)$ polymorphism $h(x_1, x_2) = g|_A(x_1, x_2, x_1)$. Case B (essential 3rd coordinate) works regardless of equalities among $c_1, c_2, a_0, b_0$ (only $a_0 \neq b_0$ is required) and derives $(00_{e_{\mathrm{out}}}, 11_{e_{\mathrm{out}}}) \in E(\mathcal{D}(\mathbb{A}))$, contradiction.
- **Part 3 (`L185`):** Both $\mathbb{C}_2$ and $\mathbb{Z}_2^{\mathrm{core}}$ have $\pi_1(R) = \{0, 1\}$, satisfy $\mathrm{Maltsev}$, and fail $\mathrm{WNU}(2)$ (verified both algebraically and exhaustively).
- **Corollary 2.1 (`L187–194`):** Since $\mathrm{WNU}(2) \in \mathcal{P}_{\mathcal{D}}$ (`thm:preserved_conditions`), $\mathrm{WNU}(2) \vdash \Sigma_{\mathrm{SEP}}$ via pure minors, and $\Sigma_{\mathrm{SEP}} \notin \mathcal{P}_{\mathcal{D}}$, $\mathcal{P}_{\mathcal{D}}$ is not upward-closed under $\vdash$, ruling out any characterization of the form $\Sigma \in \mathcal{P}_{\mathcal{D}} \iff \forall \mathbb{B} \in \mathcal{C},\, \mathbb{B} \models \Sigma$ for any class $\mathcal{C}$ of algebras, clones, minions, or relational structures.

### Theorem 3 & Corollary 3.1 (`L197–257`: General Join-Obstruction Theorem) — **SOUND**
- **Well-definedness & Part 1 (`L203–223`):** $\Psi \in \mathcal{P}_{\mathcal{D}}$ cannot entail $x \approx y$ (since $\mathcal{D}((\{0\}; \{(0)\}))$ has $4$ vertices). All three groups of $\Theta^{\Psi}$ are linear and idempotent. Both $\Psi \vdash \Theta^{\Psi}$ and $\Theta \vdash \Theta^{\Psi}$ check out on every identity group (notably `L207` $g(\mathbf{u}, v) \approx g(x, \dots, x, v)$ holds under $g(\cdot, v) := v$, and $\mathcal{Q} \neq \emptyset$ since $\mathbb{Z} \not\models \Theta$ with every identity containing an operation symbol, so $v = q_0(v, \dots, v)$ is a minor).
- **Part 2 (`L225–242`):**
  - *Case A (`L228`):* Inessentiality of the $(r+1)$-st coordinate handles both $h(\mathbf{u}) \approx h(\mathbf{w})$ and $h(\mathbf{u}) \approx x$ (via $g|_A(\mathbf{u}, u_1) = g|_A(\mathbf{u}, x) = g|_A(x, \dots, x, x) = x$).
  - *Case B (`L229–242`):* Carefully verified the critical geometric properties across all $k \ge 1$ and $l \in [k]$ (including boundary $k=1, l=1$): because $\mathbb{Q}_{\mathcal{I}}$ has leading and trailing edges and $\mathbb{P}_{e_{\mathrm{out}}}$ is internally vertex-disjoint from all other paths, $01_{e_{\mathrm{out}}}$ has exact in-neighborhood $S_{e_{\mathrm{out}}} = \{00_{e_{\mathrm{out}}}, 10_{e_{\mathrm{out}}}\}$ and out-degree $0$ in ALL of $\mathcal{D}(\mathbb{A})$, $10_{e_{\mathrm{out}}}$ has exact out-neighborhood $T_{e_{\mathrm{out}}} = \{01_{e_{\mathrm{out}}}, 11_{e_{\mathrm{out}}}\}$ and in-degree $0$ in ALL of $\mathcal{D}(\mathbb{A})$, and $\mathbb{P}_{e_{\mathrm{out}}, l}$ is an **induced** subgraph of $\mathcal{D}(\mathbb{A})$ (since $00_{e_{\mathrm{out}}}$ has unique out-neighbor $01_{e_{\mathrm{out}}} \neq 11_{e_{\mathrm{out}}}$). Padded idempotency in Group (3) (`L210`) together with Lemma 1 forces $\tilde{q}(\mathbf{u}, S_{e_{r+1}}^m) \subseteq S_{e_{\mathrm{out}}}$ and $\tilde{q}(\mathbf{v}, T_{e_{r+1}}^m) \subseteq T_{e_{\mathrm{out}}}$, yielding $(q_S, q_T)$ satisfying Lemma 2's hypotheses and contradicting $\mathbb{Z} \not\models \Theta$.
- **Part 3 (`L244`):** Properly handles arbitrary finite relational structures with empty relations by dropping empty relations and multiplying by the full unary relation $A$ (so `Example example:1` applies cleanly without collapsing any relation, preserving $\mathrm{Pol}(\mathbb{A})$ and guaranteeing $\pi_{k'}(R') = A$).
- **Corollary 3.1 (`L246–257`):** Both $\mathrm{WNU}(m)$ and $\mathrm{TSI}(m)$ ($m \ge 2$) are finite, balanced, single-symbol, and satisfied by $\mathbb{Z}$ (`Lemma lemma:zigzag (ii)`), while $\mathbb{Z} \not\models \mathrm{Maltsev}$. For any prime $p \mid m$, $\mathbb{Z}_p^{\mathrm{core}}$ is rigid, every polymorphism is $\sum c_i x_i \pmod p$ with $\sum c_i \equiv 1 \pmod p$, $x - y + z \pmod p$ witnesses $\mathrm{Maltsev}$, and $\mathrm{WNU}(m)$ (hence $\mathrm{TSI}(m)$) fails since $mc \equiv 0 \not\equiv 1 \pmod p$.

---

## 3. Computational & Independent Adversarial Verification

1. **Execution of `targets/bulin-1406.6413-zigzag-maltsev-preservation/verify.py`:**
   - Command: `.venv/bin/python -u targets/bulin-1406.6413-zigzag-maltsev-preservation/verify.py`
   - Result: Exit code `0`, `PASS` across Suites 1–4 (`D(E_1)` `13v/12e` refuted by raw AC-3+DFS, `D(Z)` `79v/84e`, `D(C_2)` `24v/24e` across all `4` valid $g|_A$, `D(Z_2^{core})` `78v/80e` across all `2` valid $g|_A$, `D(Z_3^{core})` `291v/306e`, `Z_5^{core}`, `Z_3^{core}` `WNU(4)` vs `WNU(3)`, Lemma 2 ground quotient, AST check).
   - Code review of Suite 1c (`L246–317`): Verified that the pair-graph constraint ($g(a, u) \to g(b, v)$ for all edges $a \to b$ and zigzags $u \to y \leftarrow z \to v$) is a sound necessary condition for $\Sigma_{\mathrm{BOOM}}$ and that the AC-3 + DFS search is complete (no unsound pruning).
   - *Non-blocking cosmetic note:* `verify.py` docstring `L19` refers to `Proposition 4` where `PROOF.md` numbers the result `Corollary 3.1`.
2. **Independent From-Scratch Adversarial Script (`scratch/audit_bulin.py`):**
   - Independent AST audit of `verify.py`: `0` float constants, `0` `ast.Div` ops, `0` `float()` calls, imports restricted strictly to `{'ast', 'collections', 'itertools'}`.
   - Independently implemented $\mathcal{D}(\mathbb{A})$ from `digraph_reduction_final.tex` `L735–775` with symbolic vertex identifiers and verified exact vertex/edge counts, level function (`lvl 0 == A`, `lvl k+2 == R`), exact interior neighborhoods (`in(01) == {00, 10}`, `out(01) == ∅`, `out(10) == {01, 11}`, `in(10) == ∅`, `out(00) == {01}`, `(00, 11) ∉ E`), and unique $\mathbb{Q}$-homomorphisms for **all** $(a, \mathbf{r}) \in A \times R$ on `triv_1` (`4v/3e`), `unary_k1` (`16v/16e`), `E_1` (`13v/12e`), `Z` (`79v/84e`), `C_2` (`24v/24e`), and `Z_2^{core}` (`78v/80e`).
   - Calibrated an independent AC-3+DFS solver for the $\Sigma_{\mathrm{BOOM}}$ necessary condition: confirmed **SAT** on $\mathbb{Z}$ and $\mathbb{E}_1$, and **UNSAT** on $\mathcal{D}(\mathbb{E}_1)$.
   - Constructively ran Lemma 2's quotient + selector on both 3-permutability (non-regular, bare-variable RHS) and $\Sigma_{\mathrm{BOOM}}$, verifying all identities and $E_{\mathbb{Z}}$-preservation on all tuples of $Z$.
   - Brute-force enumerated all $3^9 = 19{,}683$ binary operations on $\mathbb{Z}_3$ confirming $\mathrm{Pol}^{(2)}(\mathbb{Z}_3^{\mathrm{core}})$ consists exclusively of the 3 affine operations $x, y, 2x+2y \pmod 3$.

---

## 4. Independent Prior-Art Novelty Audit (2014–Nov 2026)

Ran independent web searches across `arXiv:1406.6413` / `arXiv:1512.08815` / `doi:10.2168/LMCS-11(4:18)2015`, Bulín–Delič–Jackson–Niven, zigzag Maltsev preservation, nonbalanced linear idempotent identities, and pp-constructibility / minion homomorphisms. No prior publication resolves the open problem at `digraph_reduction_final.tex` `L2032–2034` (disproving the zigzag characterization of $\mathcal{P}_{\mathcal{D}}$ and proving failure of upward closure / impossibility of any test-class characterization via the $\Theta^{\Psi}$ join obstruction).

---

## 5. Final Verdict

**PASS** — Zero blocking defects. Every lemma, theorem, corollary, edge case, primary-source citation, computational verification, and novelty check is independently verified and mathematically airtight.
