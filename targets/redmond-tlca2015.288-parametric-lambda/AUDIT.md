# Blind Adversarial Audit: `redmond-tlca2015.288-parametric-lambda`

**Verdict (Pass-2):** `PASS` (`blockers=0`, `nits=1`) — *Pass-1 was `NEEDS_REVISION` (`blockers=1`, `nits=2`); Blocker 1 and Nit 2 are resolved in Pass-2.*

**Audited files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py)

---

## 1. Primary-Source Alignment & Encoding Disclosure

- **Compiled VoR PDF verified directly:** Downloaded the LIPIcs *TLCA 2015* VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol038-tlca2015/LIPIcs.TLCA.2015.288/LIPIcs.TLCA.2015.288.pdf`, `14` pp., pp. `288–301`). Exact size `485,468` bytes and SHA-256 `27b63518253840647d1b88bcc7b05562ef9b9faf3dceee537e19e0ba3c303022`, matching [TARGET.md](TARGET.md) L22.
- **Author, title, venue & license footer (VoR p. 288):** Title *"Polynomial Time in the Parametric Lambda Calculus"*, author Brian F. Redmond (Grande Prairie Regional College, Grande Prairie, AB, Canada), *TLCA 2015* (editor: Thorsten Altenkirch), *LIPIcs* Vol. **38**, pp. `288–301`, DOI `10.4230/LIPIcs.TLCA.2015.288`. Page 1 footer reads `© Brian F. Redmond; licensed under Creative Commons License CC-BY`, matching [TARGET.md](TARGET.md) L23.
- **Verbatim §5 (*Conclusion*) p. 299 quote & Ref. `[11]`:** Visually verified VoR p. 299 (PDF p. 12) character-for-character against [TARGET.md](TARGET.md) L27 and [PROOF.md](PROOF.md) L4: *"However, if we change the final clause in the definition of $\Phi$ to specify that $x$ occurs *exactly* once in $P$, we conjecture that this smaller set of input values also characterizes polynomial time. In this case, the encoding of polynomial bounded TMs might follow that in [11]."* Ref. `[11]` (VoR p. 301) is Harry G. Mairson and Kazushige Terui, *"On the computational complexity of cut-elimination in linear logic"*, *ICTCS 2003*, LNCS **2841**, pp. 23–36, 2003. Matches [TARGET.md](TARGET.md) L29 verbatim.
- **Definitions & transparent encoding disclosure (VoR pp. 290–293, 299–300):**
  - Exact match with VoR p. 290 for term size $s(M)$, input-value axioms (Conditions 1–3), $\Phi$ and $\Phi_{\mathrm{lin}}$, one-step reduction $\to_{\Phi_{\mathrm{lin}}}$, player vs. opponent redexes, degree $d_{\mathrm{lin}}(M)$, and VoR p. 293 CBV operational semantics $\Downarrow_V$.
  - Transparent disclosure of $W_{\mathrm{lin}}$ replacing Redmond's p. 292 affine Booleans/bits (`True`, `False`, `zero`, `one`, all outside $\Phi_{\mathrm{lin}}$ and head-blocking $(\lambda a. B)\,a_i$) and p. 293 combinator $K$ (`\lambda xy. x \notin \Phi_{\mathrm{lin}}`) is accurate and clearly distinguishes this pure-linear bit encoding from p. 300's alternative systems placing binary strings themselves in the input set.
- **Independent openness check (`oa_cr=0`):** Web searches over 2016–2026 surface no subsequent paper resolving Redmond's §5 p. 299 conjecture.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Lemmas 1–3 (Soundness Foundations, L37–70)
- **Lemma 1 (Free-occurrence counting under substitution, L37–44):** Structural induction verified across all 4 term cases, including the subtle $\alpha$-renaming subcase $M \equiv \lambda w. M_1$ with originally $w \equiv x \not\equiv y$ (capture-avoiding renaming of $w$ away from $\{x, y\} \cup \mathrm{FV}(Q)$ keeps $\#_M(x) = 0$ and leaves free occurrences of $x$ in $Q$ free). Airtight.
- **Lemma 2 (Valid input values, confluence, non-membership preservation, L46–55):** Conditions 1–3 of Ronchi Della Rocca–Paolini (2004, Thm. 1.2.5) are proved cleanly via Lemma 1, including exact occurrence preservation under player reduction ($\#_N(x) = \#_M(x)$) and explicit non-membership preservation ($P \notin \Phi_{\mathrm{lin}}, Q \in \Phi_{\mathrm{lin}} \implies P[Q/x] \notin \Phi_{\mathrm{lin}}$). Airtight.
- **Lemma 3 (Degree invariance, SN, size & length bounds, L57–70):**
  - (1) $d_{\mathrm{lin}}(P[Q/x]) = d_{\mathrm{lin}}(P)$ follows directly from Lemma 2 (both membership and non-membership preservation).
  - (2) Player redex shrinks $s(M)$ by exactly $2$ (since $s((\lambda y. P) Q) = 1 + s(P) + s(Q)$ and $s(P[Q/y]) = s(P) + s(Q) - 1$) and preserves $d_{\mathrm{lin}}(M') \le d_{\mathrm{lin}}(M)$ via Lemma 2(3).
  - (3) Opponent redex strictly decreases $d_{\mathrm{lin}}$ and satisfies $s(M') \le c + s(P) s(Q) \le c + s(R)^2 \le (c + s(R))^2 = s(M)^2$.
  - (4) Lexicographic decrease of $(d_{\mathrm{lin}}(M), s(M)) \in \mathbb{N}^2$ gives strong normalization, reduct size $\le H := s(M)^{2^{d_{\mathrm{lin}}(M)}}$, and reduction length $\le d + (d + 1)\lfloor (H - 1)/2 \rfloor \le (d + 1) H$ for all $d \ge 0, H \ge 1$. Airtight.

### 2.2 Theorem 4 ($\mathsf{PTIME}$ Soundness, L72–97) — **1 BLOCKER FOUND (L83)**
- **Blocker 1 (Flawed derivation-tree size proof in L83, inherited from Redmond p. 293 Theorem 5):**
  [PROOF.md](PROOF.md) L83 asserts: *"removing the right premise of each minimal `(head)` rule leaves a top subtree of size $\le s(M) \le h$ (every remaining rule decomposes a term into disjoint subterms of strictly smaller total size: ...), and the removed subtrees have sizes $\le (\eta_i + 1) h$ with $\sum_i (\eta_i + 1) = \eta$."*
  **Both claims are false as written** whenever a minimal `(head)` rule has another `(head)` rule inside its *left* premise $Q \Downarrow_V Q'$:
  1. Non-minimal `(head)` rules inside $Q \Downarrow_V Q'$ are NOT removed when only right premises of *minimal* `(head)` rules are deleted; their right premises remain inside the top subtree, violating both "strictly smaller total size" and `top subtree size <= s(M)`.
  2. Any `(head)` rule inside $Q \Downarrow_V Q'$ is omitted from every removed right-premise subtree, so $\sum_i (\eta_i + 1) < \eta$.
  - **Concrete verified counterexamples ($I = \lambda x. x$, $D = \lambda y. y y$):**
    - $M = I (D I)$ has $s(M) = 7$ and $\eta = 3$, with a single minimal `(head)` rule at the root. Removing only the root's right premise leaves a top subtree of size `9 > 7 = s(M)` and $\sum_i (\eta_i + 1) = 1 \neq 3 = \eta$.
    - $M = I (D (D I))$ has $s(M) = 10$ and $\eta = 5$, leaving a top subtree of size `15 > 10 = s(M)` and $\sum_i (\eta_i + 1) = 1 \neq 5 = \eta$.
    - $M = I (D (D (D I)))$ has $s(M) = 13$ and $\eta = 7$, leaving a top subtree of size `21 > 13 = s(M)` and $\sum_i (\eta_i + 1) = 1 \neq 7 = \eta$.
  - **Clean 4-line fix (the bound $|\mathcal{D}| \le (\eta + 1) h$ itself is true):** Delete the right-premise edge of **every** `(head)` rule in the derivation tree $\mathcal{D}$ (not only minimal ones). Deleting $\eta$ edges partitions $\mathcal{D}$ into exactly $\eta + 1$ disjoint rooted subtrees $T_0, \dots, T_\eta$, where $T_0$ is rooted at $M \Downarrow_V N$ and each $T_j$ ($1 \le j \le \eta$) is rooted at the right premise $L_j \Downarrow_V N_j$ of a `(head)` rule. Inside each $T_j$, every remaining rule (`(var)`, `(abs)`, `(block)`, and `(head)` retaining only its left premise $Q \Downarrow_V Q'$) splits its conclusion into disjoint strict subterms of strictly smaller total size, so $|T_j| \le s(L_j)$ by structural induction on $T_j$. Furthermore, left-to-right DFS traversal of $\mathcal{D}$ induces a single valid $\eta$-step $\to_{\Phi_{\mathrm{lin}}}$-reduction sequence from $M$ to $N$ in which every $L_j$ occurs as a subterm of an intermediate reduct of $M$; thus $\eta \le (d_{\mathrm{lin}}(M) + 1) h$ (Lemma 3(4)) and $s(L_j) \le h$ for every $j \in \{0, \dots, \eta\}$, giving $|\mathcal{D}| = \sum_{j=0}^\eta |T_j| \le (\eta + 1) h$. (We verified this partition directly on all counterexamples above.)
  - *(Side check on termination of $\Downarrow_V$, L81: worth noting briefly that $\Downarrow_V$ terminates on every $M \in \Lambda$ by well-founded induction on `(max reduction length from M, s(M))`, since every premise of `(var)`, `(abs)`, `(block)` and the left premise of `(head)` has strictly smaller size and no larger max reduction length, while the right premise of `(head)` is a strict $\to_{\Phi_{\mathrm{lin}}}^+$-reduct of $M$.)*
- **Remaining steps of Theorem 4 (L87–97):** Verified $d_{\mathrm{lin}}(W_{\mathrm{lin}}) = 0$ for $n = 1$ and $1$ for $n \neq 1$, exact size $s(W_{\mathrm{lin}}) = 3 + 7n$, structural induction $d_{\mathrm{lin}}(C[W_{\mathrm{lin}}]) \le s(C[z]) = O(1)$, and $s(C[W_{\mathrm{lin}}]) = O(n + 1)$. Airtight.

### 2.3 Section 3: Pure-Linear Primitives, Horner Iteration, and Oblivious Sweep TMs (L101–205)
- **Linear primitives & Lemma 5 (L103–138):** Checked exact $\Phi_{\mathrm{lin}}$ membership (every bound variable occurs free exactly once) and $\Phi_{\mathrm{lin}}$ membership of every redex argument during reduction for $I$, $\langle M_1, \dots, M_m \rangle$, $\lambda \langle x_1, \dots, x_m \rangle. B$, $\mathrm{tt}$, $\mathrm{ff}$, $\mathrm{not}_B$, $\mathrm{erase}_B$, $\mathrm{copy}_B$, $\mathrm{erase}_{B^r}$, $\mathrm{if}_r$, $\mathrm{and}_B$, $\mathrm{or}_B$, and the universal finite-function compiler $\widehat{g}$ ($k = 0, 1, \ge 2$). Airtight.
- **Lemma 6 (Linear Horner iteration, L140–158):** Checked base case $P = a_0$ (including $a_0 = 0$) and inductive step $P_1 \cdot n + a_0$ (including $n = 0$): $F_0 \to_{\Phi_{\mathrm{lin}}}^* F \in \Phi_{\mathrm{lin}}$ (with $z \in \mathrm{Var} \subseteq \Phi_{\mathrm{lin}}$ firing the inner redex), $W_{\mathrm{lin}}\,F\,y$ fires cleanly since $F, y \in \Phi_{\mathrm{lin}}$, each $a_i \in \{\mathrm{ff}, \mathrm{tt}\} \subseteq \Phi_{\mathrm{lin}}$ erases to $I$, and $I (M^{P_1(n)} t) \to_{\Phi_{\mathrm{lin}}} M^{P_1(n)} t \in \Phi_{\mathrm{lin}}$, yielding $\lambda y. M^{P(n)} y \in \Phi_{\mathrm{lin}}$. Airtight.
- **Theorem 7 (Oblivious sweep TM simulation, L160–205):**
  - Checked `push_blank`, `pop_erase`, `set_head`, `write`, `cell_step_R`/`step_R`, `cell_step_L`/`step_L`, `reset`, `acc_fn`, `apply_reset`, `finish` — all closed terms in $\Phi_{\mathrm{lin}}$ (with exact-once bound variables).
  - Traced `init` stack construction for both $n \ge 1$ and $n = 0$ (where $P(n) + 1 \ge 2$ keeps the stack nonempty before `set_head`): exact tape length $(P(n) + 1) + n + (P(n) + 1) = 2P(n) + n + 2 = N(n)$ and initial head index $p_0 = P(n) + 1$.
  - Traced all three directions $d \in \{\mathrm{R}, \mathrm{L}, \mathrm{S}\}$ across $\mathrm{step}_R^{N(n)}$, $\mathrm{step}_L^{N(n)}$, and `reset`, and verified head bounds $p_k \in [2, 2P(n)] \subseteq [1, N(n) - 2]$ for all $0 \le k < P(n)$.
  - Verified that every single redex argument contracted in $C[W_{\mathrm{lin}}]$ reduces to a $\Phi_{\mathrm{lin}}$ term ($U_1, U_2, S_R, S_L, P_N, S_{\mathrm{sw}}, \langle \sigma_0, I, R_0 \rangle, \langle \sigma_{\mathrm{end}}, I, R_{\mathrm{end}} \rangle, I, \mathrm{ans}$), and `finish` erases all $N(n)$ tape cells and flags with zero weakening to return $\mathrm{tt}$ or $\mathrm{ff}$.
  - Independently executed the exact general Theorem 7 construction (`N(n) = 2P(n) + n + 2` with $P(n)+1$ blanks on each side) under `eval_cbv_top` on `[]`, `[0]`, `[1]`, `[0, 1]`, confirming exact `tt`/`ff` normal forms, constant degree `21` for $n \neq 1$ (`6` for $n = 1$), and exact linear size delta `+49` (`7 * 7`) per bit. Airtight.

---

## 3. Verifier, Determinism & Hygiene Audit

- **Script metadata & AST purity ([verify.py](verify.py)):**
  - SHA-256: `6a17598e6e9556261bb5a7cc95ccb813299fb6e51b4af350fb00163018b03598` (`sha8=6a17598e`), `1087` lines, `9319` AST nodes — exact match with [TARGET.md](TARGET.md) L39.
  - Imports: `['ast', 'signal', 'sys']` only (zero aliases, zero `ImportFrom`). Zero `/`, `//`, `**`, `float`, `complex`, `pow`, `random`, `eval`, `exec`, `input`, `compile`, `__import__`, `sys.argv` (`fdiv=0`). Hardened `_ast_self_audit()` checks all of these plus `open_calls == 1`, and `signal.alarm(30)` is enforced at L1073.
- **Execution & determinism:**
  - Command: `.venv/bin/python -u -B -W error targets/redmond-tlca2015.288-parametric-lambda/verify.py` under `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`.
  - Exit codes: `RC=[0, 0]`, empty stderr, byte-identical stdout (`DET=True`, `~13.9`s per run):
    `ALL_CHECKS_PASSED ast_nodes=9319 horner=[1, 4, 9, 16] tm_cases=10 tm_deg=15 tm_sizes=(6743, 6778, 6813, 6848) tm_heads=125447 tm_out=[0, 0, 1, 0, 1, 0, 1, 1, 0, 1]`
- **Hygiene & leak scan:** [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) have zero local URI links, zero local user paths, zero stray mention tokens, zero raw LaTeX cross-reference commands, balanced display and inline math delimiters (`TARGET.md`: 0 display / 182 inline; `PROOF.md`: 38 display / 1302 inline), and `NO_PYCACHE=OK`.

---

## 4. Blockers & Non-Blocking Nits

### Blockers (`1`)
1. **Flawed derivation-tree size proof in Theorem 4 ([PROOF.md](PROOF.md) L83):** Removing the right premise of only *minimal* `(head)` rules fails when a minimal `(head)` rule has another `(head)` rule in its left premise $Q \Downarrow_V Q'$; both `top subtree size <= s(M)` and $\sum_i (\eta_i + 1) = \eta$ fail on $M = I (D I)$ (`top_sz = 9 > 7 = s(M)`, $\sum_i (\eta_i + 1) = 1 \neq 3 = \eta$). **Required fix:** Replace the minimal-`(head)` pruning sentence in [PROOF.md](PROOF.md) L83 with the exact all-`(head)` edge-deletion partition into $\eta + 1$ subtrees $T_0, \dots, T_\eta$ (each $|T_j| \le s(L_j) \le h$), as detailed in Section 2.2 above (and optionally note well-founded termination of $\Downarrow_V$ on `(max reduction length, size)`).

### Minor Non-Blocking Nits (`2` in Pass-1; `1` remaining in Pass-2)
1. **Stale comment & unused method in `verify.py` (remaining cosmetic nit, intentionally left untouched to avoid SHA churn):** [verify.py](verify.py) L1035 has a stale comment `# Double-check TM spec equals (n >= 1 and bits[0] == 0 and bits[-1] == 1)` above the correct assertion `spec = (len(bits) >= 1 and bits[-1] == 1)` (matching L685); also `LinCircuit._take` (L755–760) is unused.
2. ~~**Symmetric repackaging note for `cell_step_L` in `PROOF.md` L185:**~~ **Resolved in Pass-2** ([PROOF.md](PROOF.md) L185 now includes the matching flat-to-nested tuple repackaging note).

---

## 5. Pass-2 Re-Audit Verification (`PASS`)

- **Blocker 1 resolved (`PROOF.md` L81–84, Theorem 4):**
  - Verified the new well-founded termination proof of $\Downarrow_V$ on $(\mathrm{maxlen}(M), s(M)) \in \mathbb{N}^2$: finite $\mathrm{maxlen}(M)$ by Lemma 3(4), strict subterm decrease for `(var)`/`(abs)`/`(block)` and left premise of `(head)`, and strict $\mathrm{maxlen}$ decrease for the right premise of `(head)` ($M \to_{\Phi_{\mathrm{lin}}}^+ P[Q'/x] M_1 \cdots M_m$).
  - Verified the all-`(head)` right-premise edge-deletion partition of $\mathcal{D}$ into $\eta + 1$ disjoint rooted subtrees $T_0, \dots, T_\eta$ (explicitly noting Redmond p. 293's minimal-`(head)` slip on $I(DI)$): every rule inside each $T_j$ retains disjoint strict subterms of strictly smaller total size (verified exact equalities/inequalities for `(var)`, `(abs)`, `(block)`, and right-pruned `(head)` against Redmond's size function), giving $|T_j| \le s(L_j)$; left-to-right DFS produces one valid $\eta$-step $\to_{\Phi_{\mathrm{lin}}}$-reduction sequence from $M$ to $N$ containing every $L_j$ as a subterm of an intermediate reduct $R_i$, giving $\eta \le (d_{\mathrm{lin}}(M) + 1) h$, $s(L_j) \le h$, and $|\mathcal{D}| = \sum_{j=0}^\eta |T_j| \le (\eta + 1) h$. Zero regressions elsewhere in [PROOF.md](PROOF.md).
- **Nit 2 & `TARGET.md` cleanup:** [PROOF.md](PROOF.md) L185 includes the symmetric `cell_step_L` repackaging note; [TARGET.md](TARGET.md) L24 strips all internal pipeline references (zero non-exempt leaks across both files).
- **Verifier & hygiene unchanged/clean:** [verify.py](verify.py) is byte-identical (`sha256` `6a17598e6e9556261bb5a7cc95ccb813299fb6e51b4af350fb00163018b03598`, `sha8=6a17598e`, `1087` lines, `9319` AST nodes, `fdiv=0`, `RC=[0,0]`, `DET=True` from Pass-1), `TARGET.md` (`0` display / `182` inline) and `PROOF.md` (`38` display / `1372` inline) have balanced math delimiters and `0` leaks, and `NO_PYCACHE=OK`.
- **Final Pass-2 Verdict:** **`PASS`** (`blockers=0`, `nits=1`).
