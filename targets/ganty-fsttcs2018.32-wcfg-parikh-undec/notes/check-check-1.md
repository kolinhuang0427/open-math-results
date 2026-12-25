# Gate 1 Independent Verification — `ganty-fsttcs2018.32-wcfg-parikh-undec`

**Verdict: PASS** (0 blocking defects; 2 tiny non-blocking remarks/nits + scope notes)

## 1. Hygiene & Local Dedup
- Checked `targets/ganty-fsttcs2018.32-wcfg-parikh-undec/`: contains `TARGET.md`, `PROOF.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`.
- Local dedup clean (only unrelated `ganty-1405.3069-flat-oct-np` and `teh-1506.06476-parikh-irreducible`).

## 2. Primary Source Verification
- Downloaded both OA VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol122-fsttcs2018/LIPIcs.FSTTCS.2018.32/LIPIcs.FSTTCS.2018.32.pdf`, 20 pp., 583 KB, CC-BY 3.0) and extended arXiv PDF (`https://arxiv.org/pdf/1810.01351v3`, 30 pp., 389 KB) to verifier scratch.
- Verified metadata in `TARGET.md`: `doi:10.4230/LIPIcs.FSTTCS.2018.32`, `LIPIcs` **122**, Art. 32, pp. 32:1–32:20, `arXiv:1810.01351`, CC-BY (p. 1).
- Verified both verbatim open problems in §6, p. 32:15 of the VoR PDF (and p. XX:15 of `arXiv:1810.01351v3`):
  1. *"Note that from the theoretical point of view, our decision procedure can be applied to WCFGs over any arbitrary field. For arbitrary semirings, the decidability of the Parikh property remains open. It would be interesting to tackle the question first in the unary case."*
  2. *"Finally, Theorem 3 shows an equivalent characterization of the Parikh property. Namely, the Parikh property holds for a WCFG $(G,W)$ iff there exists a Parikh-equivalent nonexpansive WCFG, i.e., iff $(G,W)$ is not inherently expansive. It is known that inherent expansiveness is undecidable in the noncommutative and unweighted case [10], but the question remains unsolved in the commutative case when weights are considered."*
- Verified §2 definitions (pp. 32:3–32:5): CFGs are always assumed cycle-free; semirings are always assumed commutative (with no requirement of idempotence, completeness, $\omega$-continuity, or finite generation); `G_cat` matches Example 2 (p. 32:5); Theorem 3 (p. 32:5, Appendix A) holds over every commutative semiring `A` (and indeed `A` is also naturally/partially ordered via `f <= g iff exists h, f + h = g`, satisfying §4's partially ordered phrasing as well).

## 3. Hand Audit & Clean-Room Check (`scratch/check_ganty18.py`)
- **Mathematical audit of `PROOF.md` (140 lines):**
  - **Lemma 1 (Monomial ideal closure):** $\mathbf{0} \in \mathrm{Surv}$ vacuously (even if $U(x)$ halts in 0 steps); monotonicity of $\mathrm{Halt}_{\le}(x, t)$ gives $\alpha + \beta \in \mathrm{Surv} \implies \alpha, \beta \in \mathrm{Surv}$. Exact.
  - **Lemma 2 (Semiring axioms & computability):** Commutative monoid under $\oplus$, annihilation, identity $1_A = e^{\mathbf{0}}$, commutativity, associativity (triple-sum bijection justified via Lemma 1(2)), distributivity, non-idempotence ($1_A \oplus 1_A \ne 1_A$), canonical sorted-list representation, primitive-recursive $\oplus, \otimes, =$. Exact. Power formula $w_x^m = 0_A$ iff $\mathrm{Halt}_{\le}(x, m)$, else $e^{m\mathbf{1}_x}$ (for all $m \ge 1$, including step-0 halting). Exact.
  - **Lemma 3 (Evaluation homomorphism $\varphi_x$ for $x \notin H$):** For $x \notin H$, $m\mathbf{1}_x \in \mathrm{Surv}$ for all $m \ge 0$; coordinatewise nonnegativity ensures $\alpha + \beta = m\mathbf{1}_x \iff \alpha = j\mathbf{1}_x, \beta = k\mathbf{1}_x$ with $j + k = m$, so terms involving $e_y$ ($y \ne x$) annihilate cleanly. Exact.
  - **Lemma 4 (Catalan quadratic identity & irrationality):** $z F^2 - F + z = 0$ in $\mathbb{Q}[[z]]$; assuming coprime $P, D \in \mathbb{Q}[z]$ with $D F = P$ gives $D \mid z P^2 \implies D \mid z$; $D = z$ yields $z \mid P$ (contradicting coprimality), while $D = 1$ yields $(c^2+1)z - c = 0$ (if $\deg P = 0$) or $2d + 1 > d$ (if $d = \deg P \ge 1$). Exact.
  - **Lemma 5 (Rationality of cycle-free regular unary WCFGs over $\mathbb{N}$):** Handles arbitrary linear rules $X_i \to \alpha X_j \beta$, unit rules ($d=0$), $\varepsilon$-rules, parallel rules, self-loops ($d \ge 1$), and unproductive variables. Cycle-freeness makes the unit-rule graph acyclic, so topological reordering makes $Q(0)$ strictly upper triangular and $D(0) = \det(I - Q(0)) = 1$. Left-multiplying by $\mathrm{adj}(I - Q(z))$ works in $\mathbb{Q}[[z]]$. Exact.
  - **Section 3 (Reduction & Theorem 1):** $G_{\mathrm{cat}}$ is cycle-free; parse-tree weight formula and Catalan counts exact; for $T \ge 2$, $K = \lfloor T/2 \rfloor$ covers exactly $\{n \ge 0 : 2n + 1 < T\}$ with strictly positive-length right-regular rules $S \to a^{2n+1} \in \Sigma^+$. For $x \notin H$, applying $\varphi_x$ to a cycle-free regular witness yields $F(z)$, contradicting Lemmas 4–5. Exact.
  - **Complexity & inherent expansiveness:** Correctly states $\Sigma^0_1$-hardness for general unary cycle-free WCFGs over $A$ (and $\Sigma^0_1$-completeness for the fixed-grammar family $\{(G_{\mathrm{cat}}, W_x)\}_{x \in \mathbb{N}}$), and $\Pi^0_1$-hardness of inherent expansiveness via Theorem 3 (both directions valid: regular $\implies$ nonexpansive, and nonexpansive $\implies$ Parikh property by Theorem 3, noting `A` satisfies all hypotheses of Appendix A).
- **Clean-room verifier (`scratch/check_ganty18.py`):** Implemented independent quotient semiring over a 9-input machine (halting steps 0, 1, 2, 3, 4, 5, 6 and two non-halting inputs), checked ideal closure, natural partial order, all semiring axioms, $\varphi_x$ homomorphisms, full parse-tree enumeration up to length 15 (matching `C_n (n+1) = comb(2n, n)`), halting witnesses `G_l`, Catalan quadratic identity to $z^{31}$ plus exact `Fraction` RREF check excluding degree-$\le 5$ rational fits, and full $4\times 4$ matrix determinant/adjugate Cramer's rule check on a cycle-free regular unary WCFG with unit rules, $\varepsilon$-rule, self-loop, left/right padding, parallel rules, and an unproductive variable.
- Executed `.venv/bin/python -B -W error -u scratch/check_ganty18.py` (exit `0`):
  ```
  SEMIRING_AND_PHI_OK
  CAT_TREES_AND_WITNESSES_OK
  CATALAN_AND_CRAMER_OK degD= 5 degP= 5
  CLEAN_ROOM_GANTY18_ALL_OK
  ```

## 4. Audit & Execution of Finder's `verify.py`
- Read `targets/ganty-fsttcs2018.32-wcfg-parikh-undec/verify.py` (343 lines) in full.
- External AST audit:
  - `IMPORTS: ['functools.lru_cache']`
  - `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`
- Executed `.venv/bin/python -B -W error -u targets/ganty-fsttcs2018.32-wcfg-parikh-undec/verify.py` (exit `0`):
  ```
  ALL CHECKS PASSED
  ```
- Code logic is exact and matches `PROOF.md`.

## 5. Non-Blocking Remarks / Nits & Scope Notes
- **Scope (already disclosed in `TARGET.md`):** $A$ is a single fixed computable commutative (even naturally ordered, positive, non-idempotent) semiring, countably generated by $\{e_0, e_1, \dots\}$ (not finitely generated). The paper places no finite-generation assumption on "arbitrary semirings", so this completely settles the verbatim open question in the negative; decidability for fixed classical semirings such as $\mathbb{N}$ or $(\mathbb{N} \cup \{\infty\}, \min, +)$ (or finitely generated commutative semirings) remains separate.
- `PROOF.md:104`: parenthetical "since each variable generates at least one $a$" is redundant for cycle-freeness (every step of $X \to aXX$ or $X \to a$ already increases terminal count by $1$).
- `PROOF.md:120` ($T = 1$ witness): assigns $0_A$ to $S \to a$ (explicitly allowed by `paper.pdf` p. 32:4); under a zero-free-rule convention, $R_\ell = \emptyset$ also gives the identically zero semantics.

## 6. Residuals for Gate 2 / Gate 3
- Confirm no post-2018 paper (including *TOCS 2021* `10.1007/s00224-021-10046-9`, *ICALP 2020* Art. 117, *POPL 2026* `10.1145/3776686`, or weighted automata literature) already established undecidability of the Parikh property / inherent expansiveness for arbitrary computable commutative semirings. (Routed to `watch-4`.)
