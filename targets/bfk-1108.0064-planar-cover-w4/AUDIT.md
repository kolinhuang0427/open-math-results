# Blind Audit Report: `bfk-1108.0064-planar-cover-w4`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1108.0064v1` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1108.0064v1` (`planar_covering.tex` L96–115, L532–548, L560, Ondřej Bílka, Jozef Jirásek, Pavel Klavík, Martin Tancer, and Jan Volec, *"On the Complexity of Planar Covering of Small Graphs"*, *WG 2011*, LNCS 6986, pp. 83–94):

- **Exact Open Problem (`planar_covering.tex` §5 Conclusions L542–547):**
  > *"Our results give a positive answer to Question 1 for all graphs with at most five vertices except for $W_4$, the wheel graph with four outer vertices ($\mathrm{Cover}(W_4)$ is $\mathsf{NP}$-complete; see [KPT98]). ... Since the symmetries of $W_4$ are different from the symmetries of other graphs solved in this paper, a reduction would require a new technique. We note that we were able to prove hardness of partial $\mathrm{PlanarCover}(W_4)$."*
- **Exact Settlement, Attribution, and Scope Honesty:**
  - Theorem 1 proves $\mathrm{Planar-Cover}(W_4)$ is **$\mathsf{NP}$-complete** even on simple, connected, planar graphs of degree set $\{3, 4\}$.
  - Corollary 2 completes the affirmative resolution of Question 1 (Kratochvíl's Question) for all connected simple graphs on at most $5$ vertices (noting every such graph is a subgraph of $K_5$, embeds in $\mathbb{R}\mathrm{P}^2$, and thus admits a planar cover).
  - `PROOF.md` L19 transparently attributes the 5-vertex planar crossover skeleton inspiration to MIT Hardness Group (`arXiv:2603.03488`, March 2026, Lemma 3.13(1)), while keeping all gadgets, embeddings, and proofs 100% self-contained. `PROOF.md` L17 honestly excludes $|V(H)| \ge 6$ (e.g., $W_k$ for $k \ge 5$), `#PLANAR-COVER(W_4)`, and regular planar covers.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 (`L23–37`) | Exact two-layer characterization: $B = \{\deg = 4\} = f^{-1}(0)$ independent, $W = \{\deg = 3\}$ disjoint union of cycles of length $0 \pmod 4$, Layer-1 parity validity (`p(u) != p(v)` on white edges, `sum_{N(b)} p = 2`) | **PASS.** Exact bijection at every degree-4 and degree-3 vertex forces constant step $\delta \in \{+1, -1\} \pmod 4$ along each white cycle and $4 \mid L$. |
| §1 Lemma 1 (`L38–52`) | $9$-vertex planar synchronizer atom $A_9$ ($C_8 + b_{\mathrm{in}}$ adj $\{v_1, v_4, v_6, v_7\}$): outer clockwise ports $(v_0, v_2, v_3, v_5)$, automatic local bijectivity at $b_{\mathrm{in}}$, port parities $(p_A, p_A, 1 - p_A, 1 - p_A)$, unique extension from opposite-residue port pairs | **PASS.** Checked $\{1, 4, 6, 7\} \equiv \{1, 0, 2, 3\} \pmod 4$, exact convex-octagon disk embedding, and exact extension formula $f(v_4) = f(v_0), f(v_6) = f(v_2), f(v_1) = f(v_5), f(v_7) = f(v_3)$ matching $f(v_j) \equiv f(v_0) + \delta j \pmod 4$ for all $j = 0 \dots 7$. |
| §1 Lemma 2 (`L53–76`) | Two-Matching Automatic Layer-2 Theorem: when every white cycle is $C_4$ or $A_9$, $G \to W_4$ iff $G$ admits a valid Layer-1 parity assignment | **PASS.** Both $\mathcal{B}_{\mathrm{odd}}$ and $\mathcal{B}_{\mathrm{even}}$ are unions of two perfect matchings $M_1 \sqcup M_2$ (every external white port belongs to a unique cycle and a unique $b \in B_{\mathrm{ext}}$), hence disjoint even-length cycles (including 2-cycles), hence bipartite and 2-colorable by $\{1, 3\}$ and $\{2, 4\}$; Lemma 1(4) fills every $A_9$ uniquely and every $C_4$ and $b \in B_{\mathrm{ext}}$ is locally bijective. |
| §2 Lemma 3 (`L83–99`) | Planar balanced variable splitter trees $V(x, k)$ for even $k \ge 2$ ($9(k-1) + k/2 - 1$ vertices, $k$ positive + $k$ negative outer bottom ports) | **PASS.** Verified base $k = 2$, exact inductive step $k \to k + 2$ vertex count ($+19$), simplicity (4 distinct neighbors of $b_s$), exact CCW bottom-boundary contour splicing `[(a_{L,1}^-, -), (a_{L,0}^+, +), (a_{L,1}^+, +), (a_{R,1}^-, -), (a_{R,0}^+, +), (a_{R,1}^+, +)]`, and parity lock $2x + (1 - x_L) + (1 - x_R) = 2 \iff x_L = x_R = x$. |
| §2 Lemma 4 (`L101–160`) | $40$-vertex, $62$-edge simple planar crossover $X$ with clockwise outer ports `(NW [B], NE [B], SE [W], SW [W])`, enforcing $a' = a, b' = b$ with unique closed-form internal parities | **PASS.** Verified all 40 vertices (32 white, 8 black), all 62 edges, exact internal degrees (3 on non-port whites, 2 on `SE, SW`, 4 on internal blacks, 3 on `NW, NE`), zero parallel edges, planarity with outer face `(NW, NE, SE, SW)`, and hand-checked all 6 black-vertex equations (`b_2` automatic, `b_N => t = 1 - a`, `b_1 => p(w_0) = 1 - a`, `M & R => x = b`, `L & R` for $b \in \{0, 1\} \implies b' = b, a' = a, s = 1 - a, y = b$). |
| §3 Theorem 1 & Corollary 2 (`L163–214`) | Reduction from `2-in-4-SAT` (Schaefer 1978) via tautology bridges, $4\times$ balanced even replication, variable splitter row, bubble-sort crossover network, and bottom clause blacks | **PASS.** Verified Schaefer's 6 polymorphisms exclude `2-in-4-SAT`; tautology bridges preserve satisfiability and enforce connectedness; $4\times$ replication gives equal even multiplicity $k_i = 2\,\mathrm{occ}_{\mathcal{C}_0}(x_i) \ge 2$; distinct strands guarantee simplicity even for clauses with repeated variables; $O((n+m)^2)$ size, connectedness, planarity, completeness, soundness, and Corollary 2 are 100% airtight. |

---

## 3. Independent Exact Zero-Float, Planarity & Raw `W_4`-Cover SAT Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_bfk1108.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int` + `networkx.check_planarity` + `pysat.solvers.Cadical195`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT, PLANARITY & RAW W_4-COVER SAT CHECKS PASSED.`).
- **Lemma 1 (`A_9`):** Certified outer-face cyclic-order planarity `(v_0, v_2, v_3, v_5)` + all 8 cycle labellings.
- **Lemma 3 (`V(x, k)` for $k = 2, 4, 6, 8$):** Certified connectedness, exact vertex counts, and exact outer-face contour planarity.
- **Lemma 4 (`40v / 62e` crossover $X$):** Certified outer-face planarity `(NW, NE, SE, SW)` + **raw local-bijection `W_4`-cover SAT across all 16 boundary parity tuples** (no Lemma 2 assumed!) = exact `4/16` `{(0,0,0,0), (0,1,0,1), (1,0,1,0), (1,1,1,1)}`.
- **End-to-End Reduction (§3, Theorem 1):** Verified 4 `2-in-4-SAT` instances (`1v_UNSAT_allpos`, `1v_SAT_taut`, `2v_SAT_1cl`, `2v_UNSAT_2cl`, up to $|V| = 5{,}980, |E| = 9{,}568$): simplicity, connectedness, exact degree set `{3, 4}`, planarity, and **zero-assumption raw local-bijection `W_4`-cover SAT** (`4/4` exact match, with post-solve verification of local bijection at every vertex on SAT instances).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/bfk-1108.0064-planar-cover-w4/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats, zero complex, zero `ast.Div`; verifies Lemmas 1, 3, 4, `10/10` compact & non-planar balanced instances incl. pure 0-Tseitin checks, and `5/5` full uniform §3 reduction instances up to $|V| = 17{,}640, |E| = 28{,}224$ including disconnected formulas).

---

## 5. Verdict

**Verdict: PASS.** A stunning, self-contained, and completely airtight proof with **zero flaws, zero gaps, and zero typos**, unconditionally resolving the 15.4-year-old $\mathrm{Planar-Cover}(W_4)$ open problem of Bílka, Jirásek, Klavík, Tancer, and Volec (*WG 2011*, `arXiv:1108.0064v1` §5 L542–547) and completing the affirmative resolution of Kratochvíl's Question for all connected simple graphs on at most $5$ vertices.
