# Independent Check Report (`check-2`): `hell-1608.03368-digraph-semilattice`

**Gate 1 Verdict:** `PASS`
**Gate 2 Verdict:** `PASS`

---

## 1. Gate 1 — Statement Faithfulness & Proof Audit (`main.tex` vs. `TARGET.md` & `PROOF.md`)
- **Primary source inspected:** `/tmp/unpack_1608_03368/main.tex` (`arXiv:1608.03368v3`/`v5`, 2,590 lines: §2 `L254–310`, §9 `L2560–2567`, §10 `L2570–2583`).
- **Open problem verbatim match:** `TARGET.md` (`L13–16`) and `PROOF.md` (`L7`) quote `\begin{open-problem}` (`main.tex` `L2580–2583`) verbatim (*"What is the complexity of deciding whether a digraph admits a (not necessarily conservative) semilattice polymorphism?"*), and §1 definitions (`L256–301`, relational structure, digraph with loops allowed, binary homomorphism $H^2 \to H$, ACI binary polymorphism, contrast with CSL dichotomy) match `main.tex` without quantifier drift or hidden assumptions.
- **Prior-art & literature files checked:** `notes/lit-check.md` and `notes/lit-attack-3-h1.md` accurately verify `arXiv:1608.03368` + 2016–Nov 2026 citers (`1604.00932`, `2602.00778`, `2610.17107`, LATIN 2024) leave non-conservative SL on digraphs open.
- **Line-by-line proof audit of `PROOF.md` (`L35–284`):**
  - *Fact 1 (`L38–44`):* Rooted-tree LCA satisfies ACI via prefix intersection $P_T(u) \cap P_T(v)$. Sound.
  - *Lemma 1 (`L51–85`):* Linear-time 3-SAT $\to$ Distinct-Variable NAE-3SAT reduction handles degenerate empty-clause ($\Phi_{\mathrm{UNSAT}}$), all-tautology ($\Phi_{\mathrm{SAT}}$), duplicate literals, $r_j = 1, 2, 3$ with distinct fresh variables; complement symmetry fixes $\tau(s) = 0$. Sound.
  - *Lemma 2 (`L89–134`):* Unary-Gadget Reduction $D(\mathbb{H}) = \langle A \sqcup \{b_*, b_1, \dots, b_k\}, E \rangle$ ($U_r \neq \emptyset$): $N^-(b_*) = A$ and $N^-(b_r) = U_r$ force $f|_{A^2}$ to preserve $A, R, U_1, \dots, U_k$; converse explicitly verifies all Cases A–D of associativity, homomorphism, height $h + 1$ tree LCA, connectedness ($\mathrm{diam} \le 4$), irreflexivity, and DAG depth $d + 1$. Sound.
  - *Lemma 3 (`L138–209`):* $\mathbb{H}(\Phi)$ absorber arcs $(\bot_V, w), (u, \bot_C)$ plus distinct-variable clause-variable matchings force $g(c_{j,t}, d_{j,t})$ iff $\tau(\ell_{j,t}) = 1$ (uniqueness of position $t$ guarantees zero cross-talk on $\{x_j, y_j, z_j\}$) and $(x_j, y_j, z_j)$ associativity rules out $(1,1,1), (0,0,0)$; converse builds height-4 tree $T_A$ from acyclic tournament order $\prec_j$ and checks all $R$ cases. Sound.
  - *Theorem 1 (`L215–231`) & Corollary 1 (`L235–247`):* Exact counts $|V| = 3n + 6m + 3$, $|A| = 6n + 18m + 3$, core retraction onto $\vec{T}_3$, promise gap height-5 vs none, and signature dichotomy ($r_i = 1$ via $\min_\le$; $r_{i^*} \ge 2$ via $(a,\dots,a,u,v)$ padding). Sound.
  - *Proposition 1 (`L251–284`):* $\mathrm{PROP}(D(\Phi), M) = M$, all $2(n + 3m)$ singletons yield fixed points $M'$ (pairwise distinct clause vars leave $\ge 2$ size-$2$ pairs per clause covered by two linear semilattices), and monotonicity of $\mathrm{PROP}$ preserves $M \subseteq L_{\mathrm{SAC}}$. Sound.

## 2. Gate 2 — Independent Exact Verification (`notes/indep_check_check-2.py`)
Written purely from `main.tex` and `PROOF.md` before inspecting `verify.py`:
- **Command:** `.venv/bin/python -u targets/hell-1608.03368-digraph-semilattice/notes/indep_check_check-2.py`
- **AST check:** `INDEP AST: floats: [] divs: [] float_calls: []` (pure integer/set/bitmask arithmetic, deterministic, no randomness).
- **Observed results (exit `0`):**
  - `Lemma 1`: `65` 3-SAT $\to$ DV-NAE-3SAT instances (degenerate empty/tautology/duplicate/1-/2-/3-literal + systematic 3-var instances) all yield 3 distinct variables per clause and exact satisfiability equivalence.
  - `Lemma 2`: `6` adversarial structures (non-conservative, cyclic, acyclic, $k=0$, no-SL) verified via exact independent backtracking (`has_sl(H) == has_sl(D(H))`, $\mathrm{diam} \le 4$, irreflexivity, DAG depth $d + 1$).
  - `Theorem 1`: `3` SAT instances (up to Fano-minus-1: $n=7, m=6$, `60` vertices, `153` arcs) verified for height-$5$ LCA ACI + homomorphism, longest directed path $2$, core $\vec{T}_3$ retraction; $D(\Phi_{\mathrm{UNSAT}})$ (`36` vertices, `93` arcs) independently refuted directly from digraph arcs $E$ across all variable-pair assignments.
  - `Corollary 1`: arity $r = 3, 4$ padding verified by exact backtracking on YES/NO digraphs.
  - `Proposition 1`: ran `PROP` from full domain table $L^{(0)}$ (`PROP(L0) != FAIL`), verified $M \le L_{\mathrm{prop0}}$, `PROP(M) == M`, and all `30/30` singleton restrictions of the `15` size-2 pairs pass `PROP`.

## 3. Author `verify.py` Verification
- **Command:** `.venv/bin/python -u targets/hell-1608.03368-digraph-semilattice/verify.py`
- **AST check:** `VERIFY AST: floats: [] divs: [] float_calls: []`, imports `collections.deque`, `random` (deterministic `random.Random(160803368)`), `sys`.
- **Result:** Exit code `0`, printed `PASS` across Suites 1–5 (`208` 3-SAT instances, `5` SAT digraphs up to `60v/153a`, `7` Lemma 2 structures + `8/8` UNSAT refutation on `36v/93a`, `10` arity-$3,4$ padded structures, and `SAC` invariant `M` + `30/30` singletons).
