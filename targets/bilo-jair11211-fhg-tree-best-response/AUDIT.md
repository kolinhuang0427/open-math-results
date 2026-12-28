# Independent Blind Audit (R1): `bilo-jair11211-fhg-tree-best-response`

- **Auditor:** `audit-2` (Pro `auto`, independent blind R1 audit; `targets/bilo-jair11211-fhg-tree-best-response/notes/` was **not** read)
- **Timestamp (UTC):** `2026-12-28T07:17:27Z`
- **Verdict:** **PASS** (0 blocking defects; 0 nits)
- **Verification Label:** `counterexample, verified by exact computation`
- **Audited Artifact Hashes (SHA-256):**
  - `TARGET.md`: `ee5f6ccc22a5c4142fa10a03e900e9ebb038cf251f290acf03faba0af35f329d`
  - `PROOF.md`: `9663b5c0ebe2493afd793619937e67da0b5910ac0178cefb9d32bf7cd554d0cc`
  - `verify.py`: `8c8f965f7223f5d278fd02fe085cf2753e2e45bd57255c6f035e09c66ba60edd`
- **Primary Source VoR PDF Audited Directly:**
  - `https://www.jair.org/index.php/jair/article/download/11211/26422` (`57` pp., `706,877` bytes, SHA-256 `2787948ef79a3f45ccd7f6ed8e21a201f0fbeead3fd70a49d570129a67421724`, exact match to `TARGET.md`).

---

## 1. Primary-Source Statement & Definition Fidelity

Directly read PDF pp. 4–11 (pp. 318–325), pp. 27–31 (pp. 341–345), and pp. 34–37 (pp. 348–351) of Vittorio Bilò, Angelo Fanelli, Michele Flammini, Gianpiero Monaco, and Luca Moscardelli, *Nash Stable Outcomes in Fractional Hedonic Games: Existence, Efficiency and Computation*, *Journal of Artificial Intelligence Research* **62** (2018), 315–371 (`doi:10.1613/jair.1.11211`).

- **Open problem verbatim (Section 1.1.3, Table 4, p. 319 / PDF p. 5; reaffirmed in Section 6, p. 351 / PDF p. 37):**
  - Row `trees, unweighted`, column `convergence` (*"The convergence column refers to the convergence of best–response dynamics."*): **`open problem`**.
  - Contrast rows `general topology, weighted and unweighted`, `triangle free, unweighted`, `bipartite, unweighted`: `no (Theorem 13)`.
- **Exact game & dynamics definitions (Section 2.2–2.3, pp. 323–324 / PDF pp. 9–10; Theorem 13, pp. 342–343 / PDF pp. 28–29):**
  - Undirected unweighted graph $G = (N, E)$ with $n = |N|$ vertices and no isolated vertices.
  - Each player chooses one of $n$ candidate coalitions inducing $\mathcal{C} = \{C_1, \dots, C_n\}$ (empty coalitions permitted).
  - Full-rank utility function: $p_u(\mathcal{C}) = |N_G(u) \cap C(u)| / |C(u)|$ (explicitly distinguished from Olsen's $|C(u)| - 1$ variant in Section 6, pp. 349–351); joining an empty coalition gives $0 / 1 = 0$.
  - Improving deviation: $p_u(\mathcal{C}_{-u}, C_i) > p_u(\mathcal{C})$.
  - Best-response: $p_u(\mathcal{C}_{-u}, C_i) = \max_{j \in [n]} p_u(\mathcal{C}_{-u}, C_j)$ (ties among maximizing coalitions explicitly permitted by exact equality to the max).
  - Best-response dynamics: a sequence of improving deviations in which each deviation is also a best-response (as in Theorem 13, pp. 342–343, an infinite best-response dynamics may start from an explicit coalition structure $\sigma$ and repeatedly activate a subset of agents).
- **Exact match:** All definitions, section/page citations, and scope caveats (`21/24` unique BR steps, `3/24` hub ties $\{C_t, C_q\}$ at $2/3$, explicit starting partition $\sigma$) match the primary source verbatim.

---

## 2. Independent Hand Verification of the 14-Vertex Tree Counterexample (`PROOF.md` §2)

- **Graph $T = (N, E)$:**
  - $14$ vertices: hub $r$, leaf pairs $L_p = \{\ell_{p,0}, \ell_{p,1}\}$ ($p \in \{0, 1, 2\}$), children $x_1, x_2, x_3$ of $r$, leaves $s_{1a}, s_{1b}$ on $x_1$, $s_2$ on $x_2$, $s_3$ on $x_3$.
  - $13$ unweighted undirected edges: $6$ edges $\{r, \ell_{p,j}\}$, $3$ edges $\{r, x_i\}$, $4$ edges $\{x_1, s_{1a}\}, \{x_1, s_{1b}\}, \{x_2, s_2\}, \{x_3, s_3\}$.
  - Verified connected with $|E| = |N| - 1 = 13$ (hence a tree), minimum degree $1$ (no isolated vertices), depth $2$ from $r$, diameter $4$ (e.g., $s_{1a} - x_1 - r - x_2 - s_2$).
- **Exact hand check of phase $p \in \{0, 1, 2\}$ ($t = (p+1)\bmod 3$, $q = (p+2)\bmod 3$, $C_3 = \cdots = C_{13} = \emptyset$):**
  Starting from $C_p = L_p \cup M$ ($|C_p| = 10$), $C_t = L_t$ ($|C_t| = 2$), $C_q = L_q$ ($|C_q| = 2$):
  1. $r$: $p_r(C_p) = \frac{5}{10} = \frac{1}{2} < \frac{2}{3} = p_r(\to C_t) = p_r(\to C_q)$, $p_r(\to \emptyset) = 0$; $\mathrm{BR}_r = \{C_t, C_q\}$; moves $C_p \to C_t$ (sizes $9, 3, 2$).
  2. $x_1$: $p_{x_1}(C_p) = \frac{2}{9} < \frac{1}{4} = p_{x_1}(\to C_t)$ ($8 < 9$), $0$ elsewhere; unique $\mathrm{BR}_{x_1} = \{C_t\}$ (sizes $8, 4, 2$).
  3. $x_2$: $p_{x_2}(C_p) = \frac{1}{8} < \frac{1}{5} = p_{x_2}(\to C_t)$, $0$ elsewhere; unique $\mathrm{BR}_{x_2} = \{C_t\}$ (sizes $7, 5, 2$).
  4. $x_3$: $p_{x_3}(C_p) = \frac{1}{7} < \frac{1}{6} = p_{x_3}(\to C_t)$, $0$ elsewhere; unique $\mathrm{BR}_{x_3} = \{C_t\}$ (sizes $6, 6, 2$).
  5. $s_{1a}$: $0 < \frac{1}{7}$ in $C_t$, $0$ elsewhere; unique $\mathrm{BR} = \{C_t\}$ (sizes $5, 7, 2$).
  6. $s_{1b}$: $0 < \frac{1}{8}$ in $C_t$, $0$ elsewhere; unique $\mathrm{BR} = \{C_t\}$ (sizes $4, 8, 2$).
  7. $s_2$: $0 < \frac{1}{9}$ in $C_t$, $0$ elsewhere; unique $\mathrm{BR} = \{C_t\}$ (sizes $3, 9, 2$).
  8. $s_3$: $0 < \frac{1}{10}$ in $C_t$, $0$ elsewhere; unique $\mathrm{BR} = \{C_t\}$ (sizes $2, 10, 2$).
- After 8 steps, $C_p = L_p$, $C_t = L_t \cup M$, $C_q = L_q$, advancing symmetrically to phase $(p+1)\bmod 3$. Repeating for $p = 0, 1, 2$ yields $24$ strictly improving best-response moves visiting $24$ pairwise-distinct partitions (distinct even as unordered set partitions, since the stationary leaf pairs $L_0, L_1, L_2$ uniquely identify $C_0, C_1, C_2$) and returning identically to $\sigma$.

---

## 3. Exact Computational Verification (`verify.py` & Independent Clean-Room Check)

### Execution & Verbatim Output
- **Command (`2026-12-28T07:17:27Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/bilo-jair11211-fhg-tree-best-response/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=2583 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | TREE_CX=(n:14,e:13,depth:2,diam:4,steps:24,unique:21,hub_ties:3) | FIG5_BASELINE=(n:43,steps:24) P4_NASH=True | ALL_CHECKS_PASSED
  ```

### Independent AST, Logic, and Clean-Room Audit
- **Independent AST audit:** Confirmed `nodes=2583`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, zero float/complex/bytes constants, zero division/modulo/pow/shifts/bitwise ops, zero dynamic execution (`eval`/`exec`/`compile`/`__import__`), single `open()` solely in `ast_self_audit` (L20).
- **Code logic audit:** Verified `check_is_tree`, `frac_gt`/`frac_eq` (exact integer cross-multiplication with positive denominators), `best_responses_all_n` (evaluates all $n = 14$ candidate coalitions including all empty coalitions), `check_14_vertex_tree_cycle`, `check_fig5_baseline` (exact 43-vertex bipartite graph of Fig. 5, p. 343), and `check_p4_baseline`.
- **Independent clean-room verifier:** Independently coded from scratch using `fractions.Fraction` and unordered set-partition tracking (`frozenset` of `frozenset`s) across all $14$ candidate coalitions; confirmed all $24$ steps are strictly improving best responses visiting $24$ distinct unordered partitions and returning to $\sigma$.

---

## 4. Final Verdict

**PASS (`counterexample, verified by exact computation`).** The 14-vertex unweighted tree counterexample in `PROOF.md` and `verify.py` cleanly resolves the Table 4 (`trees, unweighted`, `convergence`) open problem of Bilò et al. (*JAIR* **62**, 2018, p. 319) in the negative. Ready for fresh Gate 3 novelty audit (`@watch-1`, disjoint from G2 `watch-3`).
