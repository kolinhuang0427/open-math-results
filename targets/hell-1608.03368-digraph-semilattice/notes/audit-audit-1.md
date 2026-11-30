# Independent Blind Gate 3 Pro Audit — `targets/hell-1608.03368-digraph-semilattice/`

- **Auditor:** `audit-1` (blind Pro Gate 3 audit per `#1479`)
- **Verdict:** **PASS** *(with one tiny non-blocking notation remark on §4 receipt prose `L294`)*
- **Primary Source Verified Directly:** Pavol Hell, Akbar Rafiey, and Arash Rafiey, *"Bi-Arc Digraphs and Conservative Polymorphisms"*, `arXiv:1608.03368v3`/`v5` (`/tmp/csp_flash_scan2/1608.03368/main.tex`, Title/Authors `L73–79`, §2 Preliminaries `L250–305`, §9 Theorem `np-more-than-3` & CSL Dichotomy `L2556–2567`, §10 Conclusions Open Problem `L2580–2583`).
- **Audited Artifacts:**
  - `targets/hell-1608.03368-digraph-semilattice/TARGET.md`
  - `targets/hell-1608.03368-digraph-semilattice/PROOF.md`
  - `targets/hell-1608.03368-digraph-semilattice/verify.py`
  - `targets/hell-1608.03368-digraph-semilattice/notes/lit-attack-3-h1.md`

---

## 1. Primary-Source Fidelity & Prior-Art Audit

1. **Verbatim Match to `arXiv:1608.03368v3`/`v5` (`main.tex`):**
   - Verified exact authors (*Pavol Hell, Akbar Rafiey, and Arash Rafiey*, `L79`), exact definitions of finite relational structures, digraphs (loops allowed), polymorphisms, and semilattice (ACI binary) polymorphisms (`L256–305`), exact CSL Dichotomy Theorem (`L250–252, L2565–2567`), and exact verbatim Section 10 Open Problem (`L2580–2583`).
2. **Prior-Art Novelty (`notes/lit-attack-3-h1.md` + independent web sweeps):**
   - Confirmed 100% open across 2016–Nov 2026: Hell–Rafiey–Rafiey (`1608.03368`, *LATIN 2024*) resolves only conservative SL on digraphs (in $\mathrm{P}$) and CSL on higher-arity/multi-relation structures ($\mathrm{NP}$-complete); Chen–Larose (`1604.00932`, *TOCT* 2017) requires polynomially many unary and binary relations; Larose (*DFU* 2017, Open Problem 10, p. 281) and recent works through Oct 2026 (`2602.00778`, `2610.17107`) contain no resolution of the single-digraph non-conservative SL metaproblem.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Fact 1 (`L33–45`) — SOUND:** Injectivity of $v \mapsto P_T(v)$ and set-intersection identities yield ACI for $\mathrm{lca}_T$ on any finite rooted tree $T$.
2. **Lemma 1 (`L51–85`, Distinct-Variable NAE-3SAT) — SOUND:**
   - Verified all preprocessing branches (tautologies, duplicate literals, empty clause $\mapsto \Phi_{\mathrm{UNSAT}}$, empty formula $\mapsto \Phi_{\mathrm{SAT}}$) and all clause arities $r_j \in \{1, 2, 3\}$, including small-variable edge cases ($n = 1, 2$ still yield $\ge 3$ total variables because $r_j = 1$ introduces $s, a_j, b_j, c_j$ and $r_j = 2$ with $n = 2$ introduces $s$).
   - Verified exact $(\Rightarrow)$ and $(\Leftarrow)$ soundness/completeness using complement invariance of NAE-3SAT to fix $\tau(s) = 0$.
3. **Lemma 2 (`L89–134`, Unary-Gadget Reduction to a Single Digraph) — SOUND:**
   - **($\Rightarrow$):** Because every arc in $E$ starts in $A$ ($N^-(b_*) = A$, $N^-(b_r) = U_r$) and any SL polymorphism $f$ of $D(\mathbb{H})$ is idempotent on $b_*$ and $b_r$, no non-conservative jump into $B$ is possible on $A^2$: $(a_1, b_*), (a_2, b_*) \in E \implies f(a_1, a_2) \in N^-(b_*) = A$, and similarly $U_r = N^-(b_r)$ is closed under $g := f|_{A \times A}$ and $R = E \cap A^2$ is preserved.
   - **($\Leftarrow$) & (2):** Extending $g$ on $A$ to $f$ on $A \sqcup B$ adjoins a new global minimum $b_*$ below $A$ with incomparable leaves $b_1, \dots, b_k$ directly above $b_*$; verified ACI (all 4 associativity cases A–D at `L118–124` are exhaustive), homomorphism $D(\mathbb{H})^2 \to D(\mathbb{H})$ (`L125–128`), rooted-tree height $h \mapsto h + 1$, connectedness (undirected diameter $\le 4$ using $U_r \neq \emptyset$), irreflexivity, and DAG longest directed path length $d \mapsto d + 1$.
4. **Lemma 3 (`L138–209`, Absorber NAE-3SAT Encoding) — SOUND:**
   - **($\Rightarrow$):** Preservation of $U_{\mathrm{var}, i} = \{p_i, q_i\}$ and $U_{j,t} = \{c_{j,t}, d_{j,t}\}$ forces conservativity of $g$ on every variable pair and every clause pair; pairwise distinctness of the 3 variables in each clause $C_j$ guarantees $R \cap (\{p_i, q_i\} \times \{c_{j,t}, d_{j,t}\})$ is an exact 2-edge matching (no cross-talk from other literals in $C_j$, other clauses, or absorber arcs); commutativity handles both polarities cleanly; and associativity on $(x_j, y_j, z_j)$ contradicts both $(1,1,1)$ and $(0,0,0)$.
   - **($\Leftarrow$) & (2):** Verified height-$4$ rooted tree $T_A$ on $L \sqcup W$ (root $\bot_V$, depth-$1,2$ variable chains, depth-$1$ $\bot_C$, depth-$2,3,4$ acyclic clause-tournament chains): $L$ and $W$ are closed under $\mathrm{lca}_{T_A}$, absorber arcs handle $u = \bot_V$ or $w = \bot_C$, and all 4 polarity/truth cases when $u \neq \bot_V, w \neq \bot_C$ preserve $R$.
5. **Theorem 1 (`L215–231`) — SOUND:**
   - Verified exact counts $|V(D(\Phi))| = 3n + 6m + 3$ and $|A(D(\Phi))| = 6n + 18m + 3$ ($36$ vertices, $93$ arcs for $\Phi_{\mathrm{UNSAT}}$ with $n=3, m=4$), deterministic linear-time computability, connected irreflexive DAG of longest directed path length $2$, retraction $\rho$ ($L \mapsto \bot_V, W \mapsto \bot_C, B \mapsto b_*$) onto the irreflexive $3$-clique core $\vec{T}_3$ (which itself admits a conservative SL polymorphism), and promise gap (height-$5$ rooted-tree SL vs no SL).
6. **Corollary 1 (`L235–247`, Complete Signature Dichotomy) — SOUND:**
   - Verified all-unary case (any linear order $\min$ preserves every unary relation $\implies$ always YES, $\mathrm{P}$) and fixed-signature $r_{i^*} \ge 2$ case (membership in $\mathrm{NP}$; polynomial reduction from Theorem 1 via diagonal padding $R_{i^*} = \{(a,\dots,a,u,v)\}$ and full relations $V^{r_j}$, using $V \neq \emptyset$ and $f(a, a) = a$).
7. **Proposition 1 (`L251–283`, Analytical `SAC = 1` Barrier) — SOUND:**
   - Verified set-equality loop branch `{u_1, u_2} = {v_1, v_2}` (`L256`) is strictly equivalent to `(u_1 = v_1 \land u_2 = v_2) \lor (u_1 = v_2 \land u_2 = v_1)` and never triggers on an irreflexive DAG.
   - Verified every homomorphism and 3-variable associativity check on $M$ and on every single-variable restriction $M'$ (`L275–281`): pairwise disjointness of blocks $\{p_i, q_i\}$ and $\{x_j, y_j, z_j\}$ guarantees any 3-element set outside a single clause triple has at most one size-$2$ pair; all 3 permutations of $(r, s, t)$ preserve $M'$; and within every clause triple $\{x_{j'}, y_{j'}, z_{j'}\}$ at most one pair is fixed in $M'$, covered by two valid linear-order semilattices with no singleton-intersection trigger.
   - Verified monotonicity of all `PROP` rules (including the singleton equality branch `L283`), proving $M \subseteq L_{\mathrm{SAC}}$ and hence `SAC(D(\Phi)) = 1` for every $\Phi$, including the $36$-vertex, $93$-arc UNSAT false positive $D(\Phi_{\mathrm{UNSAT}})$.

---

## 3. Direct Re-Execution & Independent Verification

1. **Author's `verify.py`:** Executed `.venv/bin/python -u targets/hell-1608.03368-digraph-semilattice/verify.py` directly — **exited `0`, printed `PASS`** across Suites 1–5 (`208` 3-SAT instances; `5` SAT digraphs up to `n=60, m=153`; `7` exhaustive Lemma 2 structures + `8/8` refutation on $D(\Phi_{\mathrm{UNSAT}})$; `10` higher-arity padded checks; exact `PROP(M) == M` + `30/30` singleton restrictions on $D(\Phi_{\mathrm{UNSAT}})$).
   - External AST check by `audit-1`: `floats: []`, `float_calls: []`, `divs: []`, imports `['random', 'sys', 'collections']` (seeded deterministic PRNG `160803368` in Suite 1).
2. **Independent Unrestricted-Domain Refutation by `audit-1`:** Directly ran exact `PROP` + binary branching starting from the completely unrestricted full domain $L^{(0)}[i, j] = V$ ($i \neq j$) on the $36$-vertex, $93$-arc digraph $D(\Phi_{\mathrm{UNSAT}})$ — without assuming Lemmas 2 or 3. Initial `PROP` alone reduced all three variable pairs $L^{(0)}[p_i, q_i]$ to exact `{p_i, q_i}`, and exact branching terminated in `18` nodes returning `None`, independently certifying **ZERO** semilattice polymorphisms exist on $D(\Phi_{\mathrm{UNSAT}})$.

---

## 4. Minor Non-Blocking Notation Note

- At `PROOF.md` `L294` (§4 Suite 3 summary prose), `N^-(u_i) = {p_i, q_i}` and `N^-(c_{j,t}) = {c_{j,t}, d_{j,t}}` informally name the unary-gadget vertices (`Uvar[i]` and `Uc[j][t]` in `verify.py`, $b_r$ in Lemma 2), reusing the symbol $c_{j,t}$ from `L151`. Purely cosmetic in the summary section; does not affect any proof or assertion.
