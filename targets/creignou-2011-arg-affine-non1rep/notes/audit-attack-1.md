# Blind Pro Gate 3 Adversarial Audit: `creignou-2011-arg-affine-non1rep`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-2.md` was **not** read)
- **Date (UTC):** `2026-12-01`
- **Target:** [`targets/creignou-2011-arg-affine-non1rep/`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/TARGET.md)
- **Verdict:** **PASS** (`0` blocking defects; `5` minor non-blocking editorial/citation nits; paywall/anti-bot and scope disclosures verified for `RESULTS.md`)

---

## 1. Primary Source, Definitions, and Prior-Art Audit

Checked [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/PROOF.md), [`tools/.arxiv_cache/eprint/2603.05055_tex/main.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/2603.05055_tex/main.tex) (`L2316–2320`), [`notes/watch-1-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/notes/watch-1-prior-art.md), and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/notes/novelty-gate2-watch-6.md):

1. **Citation & Verbatim Open Problem:**
   - Nadia Creignou, Johannes Schmidt, Michael Thomas, and Stefan Woltran, *"Complexity of logic-based argumentation in Post's framework"*, *Argument & Computation* **2**(2–3):107–129 (2011), `DOI:10.1080/19462166.2011.629736` (HAL `hal-01194337v1`); co-author Johannes Schmidt's open-access PhD thesis (*Complexity classifications for nonmonotonic reasoning and enumeration*, Leibniz Universität Hannover, 2012, `728986620.pdf`), Chapter 2.3 (pp. 29–30) and Chapter 3.4 (`Theorem 3.4.3` p. 65, `Table 3.4` p. 73, `Arg-Disp` pp. 70–71, Section 3.4.5 **p. 74**). *(Minor nit: `TARGET.md` `L12` cites p. 75 instead of p. 74 for the closing quote.)*
   - Exact open cases settled: `Arg(B)` and `Arg-Disp(B)` for the three non-$1$-reproducing affine clones $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ (previously placed only in $\mathrm{NP}$).
   - Clean framework & scope separation: Post's framework (`\mathcal{L}(B)`, $[B] \subseteq \mathrm{L}$, single $\mathbb{F}_2$-linear equation per formula, no intra-formula conjunction) is cleanly distinguished from Schaefer's framework (`arXiv:1304.5388` / *ACM TOCL* 2014) and from `Arg-Rel(B)` (1-valid clones $\mathrm{L}_1, \mathrm{L}_2$ already reported separately; remaining open `Arg-Rel(B)` for $\{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ tracked separately).
2. **Prior-Art & Disclosures:**
   - Directly verified `arXiv:2603.05055v1` (`main.tex` `L2316–2320`, Bezhanishvili–ten Cate–Ganguly–Meier, March 2026) still listing `Creignou0TW11` among works with open affine-clone classification gaps.
   - `watch-1` and `watch-6` confirm zero prior resolutions across 2011–Dec 2026 (`12` S2 citers, `7` OC citers, `novelty_grep.py`, `isitsolved_watch.py`, GitHub, Zenodo).
   - **Honest disclosures (carry into `RESULTS.md`):** Taylor & Francis journal VoR (`10.1080/19462166.2011.629736`, HTTP `403`) is paywalled and HAL (`hal-01194337`) is Anubis anti-bot gated (neither bypassed); co-author Schmidt's 2012 open-access Hannover dissertation (`728986620.pdf`) was audited directly, and `Arg-Rel(B)` for $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$ remains open and out of scope.

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md`)

Independently checked every lemma, reduction, and complexity bound in [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/PROOF.md) (`L1–135`) from scratch:

1. **Lemma 1 (`L16–24`, Affine Normal Form & Stackless Logspace Euler Tour):**
   - Exact structural induction verifies $\psi(x) = b'_\psi \oplus a_\psi \cdot x$ (`\psi(x) = 1 \iff a_\psi \cdot x = 1 \oplus b'_\psi = b_\psi`), counting active leaf parities and active internal constant parities (including 0-ary constants $\bot, \top$).
   - Verified the stackless $O(\log |\psi|)$-space Euler tour (`cursor`, depth `d`, `first_inactive_depth`, 1-bit parity accumulator): `first_inactive_depth` stores the minimum ancestor depth $p < d$ whose currently entered child fails $j \in S_{g_p}$ (or $\infty$), making a node at depth $d$ active iff `d <= first_inactive_depth`, with exact reset-before-retest on sibling advance and ascent; running one pass per variable $r$ plus one pass for $b'_\psi$ streams $(a_\psi, b_\psi)$ in $\mathrm{L}$. **100% airtight.**
2. **Section 2 & Lemma 2 (`L30–50`, Trivial Filtering & Weighted Binary Matroid Circuit Equivalence):**
   - Trivial $\alpha$ ($\top \to \text{YES}$ via $\Phi = \emptyset$; $\bot \to \text{NO}$) and filtering $\Delta' = \{\phi \in \Delta : a_\phi \neq \mathbf{0}\}$ (removing $\bot$ by C1 and $\top$ by C3) are exact.
   - Distinct formulas in $\Delta'$ are kept as distinct ground-set elements of $M = M(V)$ on $E = \Delta' \sqcup \{e_\alpha\}$ (handling parallel elements / duplicate equations cleanly).
   - **($\Leftarrow$):** Even-weight circuit $C \ni e_\alpha$ gives linearly independent $\Phi = C \setminus \{e_\alpha\}$ with $\sum_{\phi \in \Phi} a_\phi = a_\alpha$ (full row rank $\implies$ C1; $w(C) = 0 \implies$ C2; for any $\phi_0 \in \Phi$, linear independence yields shift vector $y$ separating $\Phi \setminus \{\phi_0\}$ from $\alpha \implies$ C3).
   - **($\Rightarrow$):** Any satisfiable $\Phi \subseteq \Delta'$ with $\Phi \models \alpha$ (witnessed by $x^*$) satisfies $a_\alpha \in \mathrm{span}_{\mathbb{F}_2}(\{a_\phi : \phi \in \Phi\})$; taking minimum-cardinality $S \subseteq \Phi$ summing to $a_\alpha$ yields a circuit $C = S \sqcup \{e_\alpha\}$ ($S \neq \emptyset$ since $a_\alpha \neq \mathbf{0}$; minimality prevents any proper dependent subset) with $w(C) = 0$ by evaluating at $x^*$. **100% airtight.**
3. **Lemma 3 (`L58–60`, Fundamental-Circuit Component Characterization):**
   - Basis $B \ni e_\alpha$ exists since $a_\alpha \neq \mathbf{0}$. Every edge $(b, g)$ of $G_B$ puts $b, g$ in $C(B, g)$, so every vertex in the connected component $K_1$ of $e_\alpha$ in $G_B$ lies in the matroid connected component $E_1$.
   - Conversely, for any circuit $C \ni e_\alpha$, $C = \Delta_{g \in C \setminus B} C(B, g)$; partitioning $C \setminus B$ across the connected components $K_1, \dots, K_t$ of $G_B$ yields pairwise disjoint cycle-space sets $Y_j = \Delta_{g \in (C \setminus B) \cap K_j} C(B, g) \subseteq K_j$ with $C = \bigsqcup_j Y_j$ and $e_\alpha \in Y_1 \in \ker(V)$, so circuit minimality forces $C = Y_1 \subseteq K_1$. Hence $E_1 = K_1$. **100% sound.** *(Non-blocking nit: making this 1-sentence component-minimality step explicit in `L60` improves clarity.)*
4. **Lemma 4 (`L64–78`, Connected Binary Matroid Circuit-Spanning Lemma):**
   - Pick circuit $C$ of connected binary $M_1$ with $e \in C$ and $C \cap D \neq \emptyset$ minimizing $|C \setminus D|$ (nonempty since $M_1$ is connected and $D \neq \emptyset$).
   - Decompose $C \Delta D = C_0 \sqcup C_1 \sqcup \dots \sqcup C_k$ into disjoint circuits with $e \in C_0$.
   - $C_0 \cap D \neq \emptyset$ (else $C_0 \subseteq C \setminus D \subsetneq C$, contradicting circuit minimality of $C$).
   - $k = 0$ (else $C_1 \not\subseteq D \setminus C$ by minimality of $D$, so $C_1 \cap (C \setminus D) \neq \emptyset$, whence $C_0 \setminus D \subseteq (C \setminus D) \setminus C_1 \subsetneq C \setminus D$, contradicting minimal $|C \setminus D|$).
   - Thus $C_0 = C \Delta D$ is a circuit containing $e$ and $D = C \Delta C_0$. **100% airtight.**
5. **Theorem 2 (`L80–91`, Exact Span Characterization on $M_1$):**
   - $|E_1| = 1 \implies e_\alpha$ is a coloop (NO).
   - $|E_1| \ge 2$: ($\Rightarrow$) immediate from summing $(a_\phi, b_\phi)$ over $C \setminus \{e_\alpha\}$. ($\Leftarrow$) Given $S \subseteq E_1 \setminus \{e_\alpha\}$ summing to $(a_\alpha, b_\alpha)$, decompose $S \sqcup \{e_\alpha\} = C_0 \sqcup \dots \sqcup C_r$ into disjoint circuits of $M_1$ with $e_\alpha \in C_0$. If $w(C_0) = 0$, done; if $w(C_0) = 1$, since $w(y) = 0$ some $C_j$ ($j \ge 1$, $e_\alpha \notin C_j$) has $w(C_j) = 1$. Lemma 4 writes $C_j = C \Delta C_0'$ with $e_\alpha \in C \cap C_0'$, and $w(C) \oplus w(C_0') = w(C_j) = 1$ forces exactly one of $C, C_0'$ to be an even-weight circuit through $e_\alpha$. **100% airtight.**
6. **Section 4.1–4.3 (`L97–135`, $\mathrm{P}$, $\oplus\mathrm{L}$-Completeness, & `Arg-Disp(B)`):**
   - **$\mathrm{P}$ algorithm (`L99–106`):** Clearly $O(\|\Delta\| + |\alpha| + |\Delta'|^2(n + |\Delta'|))$.
   - **$\oplus\mathrm{L}$ membership (`L110–115`):** Composing four $\mathrm{FL}^{\oplus\mathrm{L}}$ / $\mathrm{L}$ stages ($I \mapsto (I, B) \mapsto (I, B, G_B) \mapsto (I, E_1) \mapsto \text{augmented span query}$, using Reingold 2008 for undirected reachability in $G_B$, $\mathrm{Feasible} \in \oplus\mathrm{L}$ from Buntrock et al. 1992, and $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ from Buntrock et al. 1992 / Hertrampf–Reith–Vollmer 2000) cleanly places `Arg(B)` $\in \oplus\mathrm{L}$.
   - **$\oplus\mathrm{L}$-hardness (`L117–128`):** Verified both $\mathrm{L}_0 = [x \oplus y]$ and $\mathrm{L}_3 = [x \oplus y \oplus z \oplus 1]$ (self-dual odd-arity affine clone, non-$1$-reproducing!) reductions from $\mathrm{Mod}_2\text{-DAG-Reach}$ — checked edge cases including $s \in \mathrm{in}(v)$ (cancellation of $x_s \oplus x_s$ preserves exact equation AND odd semantic weight in $\mathrm{L}_3$!), $d_v = 0$, incoming edges to $s$ in a general DAG, unique satisfying assignment $x^*_v = (\#\text{paths } s \rightsquigarrow v) \bmod 2$ (triangular system with determinant $1$), balanced $O(\log |V|)$-depth formula trees ensuring polynomial size & logspace computability under arbitrary finite bases $B$ of $\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3$ (Post-clone invariance without exponential blowup), and $(\Delta, x_t) \in \mathrm{Arg}(B_0) \iff x^*_t = 1$. **100% airtight.**
   - **`Arg-Disp(B)` equivalence (`L129–135`):** $(\Delta, \alpha) \mapsto (\Delta \cup \{t\}, \alpha, t)$ (fresh variable $t$) and $(\Delta, \alpha, \phi) \mapsto (\Delta \setminus \{\phi\}, \alpha)$ are exact deterministic logspace reductions for all $[B] \in \{\mathrm{L}, \mathrm{L}_0, \mathrm{L}_3\}$. **100% airtight.**

---

## 3. Direct Execution & AST Audit of Verification Scripts

Ran both scripts directly in `.venv/bin/python` and audited their ASTs:

1. **[`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/verify.py) (`495` lines):**
   - **Raw execution:** Exit code `0` (`3.41s` wall, `2.67s` user): `PASS: all verification suites succeeded (Suites 0-3).` (Suite 0: deep unbalanced ASTs + stackless normalizer; Suite 1: Lemma 4 on `K_4, F_7, F_7^*, R_10, theta_par`; Suite 2: exhaustive check across all `37,448` $n=2, m \le 4$ instances + $n=3,4,5$ edge cases + `Arg-Disp` invariance; Suite 3: all `64` 4-vertex DAGs for both $\mathrm{L}_0$ and $\mathrm{L}_3$ reductions).
   - **External AST audit:** `lines=495`, `floats=[]`, `divs=[]`, `imports=[(12,['itertools']), (13,['sys'])]`, `froms=[]`, `calls=[]`. Completely clean pure integer/bitmask arithmetic.
2. **[`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/creignou-2011-arg-affine-non1rep/notes/indep_check_check-2.py) (`704` lines):**
   - **Raw execution:** Exit code `0` (`0.51s` wall, `0.40s` user):
     - `[1/4]` Lemma 1 stackless $O(\log n)$ Euler tour vs recursive eval on `250` ASTs (incl. `K0, K1, NOT, ID2, XOR2, G3, G3_INACT`) across all 16 truth-table rows PASS.
     - `[2/4]` Theorem 2 & `Arg-Disp` vs exact `(C1)–(C3)` brute force on `1,200` $\mathrm{L}/\mathrm{L}_0/\mathrm{L}_3$ instances + disconnected matroid trap + parallel opposite-weight duplicates PASS.
     - `[3/4]` Lemma 4 on `K_4, F_7, F_7^*, R_10` PASS.
     - `[4/4]` `Mod_2-DAG-Reach -> Arg(L_0)` and `Arg(L_3)` on all `8` 3-vertex and `64` 4-vertex DAGs PASS.
     - Final line: `ALL INDEPENDENT CHECKS PASSED`.
   - **External AST audit:** `lines=704`, `floats=[]`, `divs=[]`, `imports=[(8,['itertools'])]`, `froms=[(7,'collections',['deque'])]`, `calls=[]`. Completely clean.

---

## 4. Non-Blocking Editorial Nits

1. `TARGET.md` `L12`: update `p. 75` $\to$ `p. 74` for the Section 3.4.5 closing quote in Schmidt (2012, `728986620.pdf`, per `watch-1`).
2. `PROOF.md` `L60` (`Lemma 3`): could add the 1-sentence circuit-minimality explanation showing $C = \Delta_{g \in C \setminus B} C(B, g)$ cannot split across two components of $G_B$.
3. `PROOF.md` `L110–115`: could co-cite Hertrampf–Reith–Vollmer (*IPL* 75:91–93, 2000) for $\mathrm{L}^{\oplus\mathrm{L}} = \oplus\mathrm{L}$ and note the 4-stage $\mathrm{FL}^{\oplus\mathrm{L}}$ composition explicitly.
4. `PROOF.md` `L120, L127`: write `(\{x\}, x)` instead of `(x, x)` for the trivial $s = t$ YES instance, and "triangular (determinant $1$)" (lower-triangular in topological order $(s, v_1, \dots, v_{n-1})$, upper-triangular in reverse order).
5. `verify.py` `L71–73`: `stackless_logspace_normalize` handles `"const"` only for non-const formulas tested in Suite 0 (both `0` and `1` constants are covered in `notes/indep_check_check-2.py` `[1/4]`).
