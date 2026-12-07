# Adversarial Blind Audit (Pass 1 & Pass 2): `targets/jukna-tr97-023-decision-tree-weight`

- **Auditor:** `audit-52` (strictly blind Pro Adversarial Auditor; inspected ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary published sources outside `notes/`)
- **Date (UTC):** `2026-12-07`
- **Target:** Jukna–Razborov–Savický–Wegener (`ECCC TR97-023` §4, 1997 / *Comput. Complex.* 1999) & Jukna (*Boolean Function Complexity*, 2012, Research Problem 14.33); secondary bonus application: Filmus–Hirsch–Riazanov–Smal–Vinyals (`arXiv:2302.06241v2`, §4.1 L1265)
- **Pass-1 Verdict:** **FAIL** (surgical write-up defect in Corollary 1 only; zero flaws in Lemma 1, Lemma 2, Theorem 1, or the core of Theorem 2)
- **Pass-2 Verdict (FINAL):** **PASS** (all Pass-1 findings cleanly and rigorously patched in `TARGET.md` and `PROOF.md`; zero remaining mathematical, logical, primary-source, or verification defects)

> **Pass-1 Executive Summary (historical — resolved in Pass 2 below):** The core mathematical breakthrough—**Lemma 1**, **Lemma 2**, **Theorem 1** (affirmative resolution of `ECCC TR97-023` §4 and Jukna 2012 Research Problem 14.33: $\mathrm{Size}(f) \le \Psi(s, t) \le 2^{2\log_2^2 N} = N^{2\log_2 N}$), and the core proof of **Theorem 2** ($m^{O(\log m)}$ simulation of `Hitting` by `tl-Res`)—**survived full nuclear adversarial scrutiny completely intact**. Every inequality, sign pairing, exponent, independence step, boundary case, and exact integer verification in `verify.py` is mathematically sound.
>
> In Pass 1, `PROOF.md` contained **one blocking false mathematical statement** in **Corollary 1** (originally L24, echoed in L187 and `TARGET.md` L54), claiming an unconditional *"DNF–CNF Equivalence Algorithm"* that *"either outputs a counterexample $x \in \{0,1\}^n$ with $D(x)=E(x)=0$ ... or constructs a deterministic decision tree computing $D$ (and $\neg E$)"*, refuted by $D = (x_1 \land x_2)$, $E = (x_1 \land \bar{x}_2)$ and barred by coNP-completeness of DNF–CNF equivalence under $D \land E \equiv 0$. Pass 2 below confirms all required surgical repairs have been executed completely and rigorously.

---

## 1. Primary-Source Fidelity (`CHARTER.md` Rule 1) — **PASS**

All primary sources were checked directly (outside `notes/`):

1. **Jukna (2012), *Boolean Function Complexity: Advances and Frontiers* (`bool-V7.pdf`, §14.9, pp. 419–421):**
   - Verified verbatim: *"The size of a decision tree is the number of all its leaves. Let $\mathrm{Size}(f)$ denote the minimum size of a deterministic decision tree computing $f$. ... Note that $\mathrm{dnf}(f)$ is just the minimal number of monomials in a DNF of $f$. ... The sum $N(f) := \mathrm{dnf}(f) + \mathrm{dnf}(\neg f)$ will be called the weight of $f$."*
   - Verified verbatim: **14.32 Theorem (Ehrenfeucht and Haussler 1989):** $\mathrm{Size}(f) \le n^{O(\log^2 N)}$; **14.33 Research Problem:** *"Is it possible to improve the upper bound $\mathrm{Size}(f) \le n^{O(\log^2 N)}$ in Theorem 14.32 to $\mathrm{Size}(f) \le 2^{O(\log^2 N)}$?"*
   - Note that p. 419 also informally refers to "(the total number of nodes)" in prose; `PROOF.md` L41 explicitly covers all three conventions—leaves ($L \le 2^{2\log_2^2 N}$), internal nodes ($L - 1 < 2^{2\log_2^2 N}$), and total nodes ($2L - 1 < 2 \cdot 2^{2\log_2^2 N}$)—all matching $2^{O(\log^2 N)}$ (and for constant $f$, $N=1, L=1, 2L-1=1 = 2^{2\log_2^2 1}$).
2. **`ECCC TR97-023` (1997) / Jukna–Razborov–Savický–Wegener (*Comput. Complex.* 1999) & Saurabh (2019, MPII Lecture 7):**
   - Verified ECCC `TR97-023` abstract (`exp(O(\log n \log^2 N))` with $N$ = total monomials in minimal DNFs for $f$ and $\neg f$) and Saurabh Lecture 7 Open Problem 1.1 (`L_{dt}(f) \le 2^{O(\log^2 N)}` with leaf-count definition). *(The 1997 `TR97-023` PDF uses legacy Type-3 fonts with non-extractable text mapping, so exact theorem wording is cross-verified via Jukna 2012 §14.9 and ECCC abstract.)*
3. **Filmus–Hirsch–Riazanov–Smal–Vinyals (`arXiv:2302.06241v2`, `tools/.arxiv_cache/eprint/2302.06241/hitting-proof.tex`):**
   - Verified verbatim against `hitting-proof.tex`:
     - **Def. 2.1 (`def:hitformula`, L616–621):** Hitting formula $C_1 \land \dotsb \land C_m$ where every pair $C_i, C_j$ has contrary literals ($C_i \lor C_j$ is a tautology).
     - **Def. 2.3 (`def:hit`, L631–634):** A `Hitting` refutation of a CNF $F$ is an unsatisfiable hitting formula $H$ such that every clause $C \in H$ has a strengthening $C' \subseteq C$ in $F$.
     - **Theorem 4.2 (`th:tres-qsim-hit`, L1220–1243) & L1265:** Proves `tl-Res` simulates size-$m$ `Hitting` in size $O(2^{2\log^3 m})$ via decision-tree leaf count, and explicitly asks at L1265: *"however, we do not know whether it can be improved to $m^{O(\log m)}$."*

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Lemma 1 (Adaptively Biased Product-Distribution Split Lemma, `PROOF.md` L61–106) — **PASS**

Every step was scrutinized for sign flips, exponent mismatches, independence errors, duplicate/empty/contradictory terms, and boundary conditions:

- **Hypothesis hygiene:** Requires $n \ge 1, s \ge 1, t \ge 1$, and indexed families $D = (T_1, \dots, T_s), E = (S_1, \dots, S_t)$ of **nonempty, satisfiable** terms satisfying Disjointness and Covering. Indexing allows duplicate terms cleanly (preserving exact counts under restriction without breaking Disjointness, Covering, or the union bound).
- **Exact sign/exponent check (L78–100):**
  - $a_i := (2s)^{-q_i^-}(2t)^{-p_i^-} > 0$ and $b_i := (2s)^{-q_i^+}(2t)^{-p_i^+} > 0$, so $a_i + b_i$ is literally the LHS of $(1)$.
  - Under the contradiction hypothesis $a_i + b_i > 1$ for all $i \in [n]$, $\alpha_i := \frac{a_i}{a_i+b_i} \in (0, 1)$ satisfies the **strict** bounds $\alpha_i < a_i$ and $1 - \alpha_i < b_i$.
  - For any $T_r \in D$: satisfiability gives $T_r^+ \cap T_r^- = \emptyset$ (so the coordinate events $\{X_i = 1\}_{i \in T_r^+}$ and $\{X_i = 0\}_{i \in T_r^-}$ are over **distinct, independent** coordinates—zero correlation flaw); nonemptiness gives $|T_r^+| + |T_r^-| \ge 1$ (making the product bound **strictly** `<`).
  - Dropping $(2t)^{-p_i^\pm} \le 1$ (valid since $2t \ge 2 > 1$ and $p_i^\pm \ge 0$) leaves $(2s)^{-(\sum_{i \in T_r^+} q_i^- + \sum_{i \in T_r^-} q_i^+)}$.
  - Sign alignment check: $i \in T_r^+$ ($x_i \in T_r$) pairs with $q_i^-$ ($\bar{x}_i \in S_j$); $i \in T_r^-$ ($\bar{x}_i \in T_r$) pairs with $q_i^+$ ($x_i \in S_j$). Exchanging the finite double sum yields $\frac{1}{t}\sum_{j=1}^t (|T_r^+ \cap S_j^-| + |T_r^- \cap S_j^+|) \ge \frac{t}{t} = 1$ by Disjointness. Thus $\Pr[T_r(X) = 1] < (2s)^{-1} = \frac{1}{2s}$.
  - Symmetrically, dropping $(2s)^{-q_i^\pm} \le 1$ yields $\Pr[S_j(X) = 1] < (2t)^{-1} = \frac{1}{2t}$ for every $S_j \in E$.
- **Union bound & positivity (L102–106):** Covering forces $D(X) \lor E(X) = 1$ identically on $\{0,1\}^n$, so $1 = \Pr[\bigcup_r \{T_r(X)=1\} \cup \bigcup_j \{S_j(X)=1\}] \le \sum_r \Pr[T_r(X)=1] + \sum_j \Pr[S_j(X)=1] < s \cdot \frac{1}{2s} + t \cdot \frac{1}{2t} = 1$, contradiction. Positivity $p_i^+ + q_i^+ > 0$ and $p_i^- + q_i^- > 0$ follows immediately from $(2s)^0(2t)^0 = 1$ and $(2s)^{-q}(2t)^{-p} > 0$.
- **Independent adversarial search:** Tested exhaustively on all $n \in \{1, 2, 3\}$ non-constant Boolean functions, 500 random $n=4$ functions, adversarially duplicated ($\times 10$) and term-split non-minimal DNFs, skewed $\mathrm{AND}_k$ ($s=1, t=k \le 20$), $\mathrm{Tribes}_{m,w}$, bent functions $\mathrm{IP}_4, \mathrm{IP}_6$, and $\mathrm{Mux}_6$. Maximum observed $\min_i(a_i + b_i)$ is exactly $1.0$ (attained at $s = t = 1$); **0 counterexamples**.

### 2.2 Lemma 2 (Potential-Drop Inequality, `PROOF.md` L110–141) — **PASS**

- **Monotonicity (Part 1):** For $s, t \ge 1$, $\alpha = \log_2(2s) \ge 1$, $\beta = \log_2(2t) \ge 1$, so $\Psi(s, t) = 2^{2\alpha\beta} \ge 4 > 1 = \Psi(0, t) = \Psi(s, 0)$, nondecreasing in both coordinates.
- **Potential drop (Part 2):** Crucially, Lemma 2 explicitly restricts to $s' = (1-p)s \in \mathbb{Z}_{\ge 0}$ and $t' = (1-q)t \in \mathbb{Z}_{\ge 0}$, ensuring that whenever $s' \neq 0$ and $t' \neq 0$ we have $s', t' \ge 1$ and thus $\alpha' = \log_2(2s') \ge 1 > 0$, $\beta' = \log_2(2t') \ge 1 > 0$.
  - **Case 1 ($s' = 0$ or $t' = 0$, i.e. $p = 1$ or $q = 1$):** $\log_2 \Psi(s', t') = 0$, and $2\alpha\beta - (q\alpha + p\beta) \ge 2\alpha\beta - \alpha - \beta = \alpha(\beta - 1) + \beta(\alpha - 1) \ge 0$ for all $\alpha, \beta \ge 1$. Tight with equality at $(s, t, s', t') = (1, 1, 0, 0)$ where $\Psi(0,0)/\Psi(1,1) = 1/4 = 2^{-1} 2^{-1}$.
  - **Case 2 ($s' \ge 1, t' \ge 1$, so $p, q \in [0, 1)$):** $1 - z \le e^{-z} \le 2^{-z}$ for $z \in [0, 1)$ gives $-\log_2(1-z) \ge z$, hence $\alpha - \alpha' \ge p \ge 0$ and $\beta - \beta' \ge q \ge 0$. The exact identity $2(\alpha\beta - \alpha'\beta') = (\alpha-\alpha')(\beta+\beta') + (\beta-\beta')(\alpha+\alpha')$ yields $\ge p(\beta + \beta') + q(\alpha + \alpha') \ge p\beta + q\alpha$ (holding even at $p = 0$ or $q = 0$).
- **Independent adversarial check:** Tested across extreme grids up to $s, t = 10^6$ including all boundary values $s' \in \{0, 1, s-1, s\}$, $t' \in \{0, 1, t-1, t\}$; minimum slack is exactly `0.0`, **0 violations**.

### 2.3 Theorem 1 (Affirmative Resolution of `TR97-023` §4 & Jukna Problem 14.33, `PROOF.md` L145–184) — **PASS**

- Strong induction on $s + t \ge 0$ over all $n \ge 0$ and all pairs of DNFs $(D, E)$ (indexed lists) computing $(f, \neg f)$.
- Base cases ($s = 0$ or $t = 0$) correctly handle constant functions (including $n = 0$, where $N = 1$ and $\mathrm{Size}(f) = 1 = 2^{2\log_2^2 1}$).
- Inductive step ($s, t \ge 1$) cleanly prunes contradictory terms, rules out empty terms when both $D$ and $E$ consist of satisfiable terms, deduces $n \ge 1$, invokes Lemma 1, verifies exact restricted sizes $s_0 = (1 - p_i^+)s$, $t_0 = (1 - q_i^+)t$, $s_1 = (1 - p_i^-)s$, $t_1 = (1 - q_i^-)t$, verifies strict progress $s_0 + t_0 < s + t$ and $s_1 + t_1 < s + t$, and applies leaf-count additivity $\mathrm{Size}(f) \le \mathrm{Size}(f|_{x_i=0}) + \mathrm{Size}(f|_{x_i=1})$ (exact for leaves; no hidden $+1$ error!) together with Lemma 2(2) and $(1)$.
- Notice that if a unit term $T_r = \{\bar{x}_i\}$ becomes empty in $D_0$, Disjointness forces every $S_j \in E$ to contain $x_i$, so $t_0 = 0$ and the recursive call immediately hits the base case $t_0 = 0$.
- Final symmetric bound (L179–183): $4st \le (s+t)^2 = N^2 \implies \log_2(2s) + \log_2(2t) \le 2\log_2 N$, and AM–GM on positive reals $\log_2(2s), \log_2(2t) \ge 1$ gives $\log_2(2s)\log_2(2t) \le \log_2^2 N$, so $\Psi(s, t) \le 2^{2\log_2^2 N} = N^{2\log_2 N}$. Completely airtight.

---

### 2.4 **BLOCKING DEFECT — Corollary 1 (`PROOF.md` L24, L187–196; `TARGET.md` L54) — FAIL**

#### Defect 1A (Blocking — Literally False Claim in `PROOF.md` L24, echoed in L187 & `TARGET.md` L54)

`PROOF.md` **L24** (Summary of Main Results) states:
> *"2. **Corollary 1 (Constructive Decision-Tree & DNF–CNF Equivalence Algorithm):** Given any pair of DNFs $D$ (size $s$) and $E$ (size $t$) with $D \land E \equiv 0$, the proof yields a deterministic top-down algorithm that **either outputs a counterexample $x \in \{0, 1\}^n$ with $D(x) = E(x) = 0$ (certifying $D \lor E \not\equiv 1$), or constructs a deterministic decision tree computing $D$ (and $\neg E$) of size at most $\Psi(s, t) \le N^{2 \log_2 N}$.**"*

**This statement is FALSE for the procedure in Corollary 1 (L189–196):**

1. **Explicit 2-variable counterexample:** Let $n = 2$, $D = (x_1 \land x_2)$ ($s = 1$), $E = (x_1 \land \bar{x}_2)$ ($t = 1$).
   - Both terms are nonempty and satisfiable, and $D \land E \equiv 0$.
   - $D \lor E = x_1 \not\equiv 1$ (since $D(0, 0) = E(0, 0) = D(0, 1) = E(0, 1) = 0$).
   - Running Corollary 1's algorithm (L189):
     - At the root $(D, E)$: variable $x_1$ has $(2)^{-1}(2)^{-1} + 1 = 5/4 > 1$, whereas variable $x_2$ satisfies $(1)$:
       $$(2s)^{-q_2^+}(2t)^{-p_2^+} + (2s)^{-q_2^-}(2t)^{-p_2^-} = 2^0 \cdot 2^{-1} + 2^{-1} \cdot 2^0 = \tfrac{1}{2} + \tfrac{1}{2} = 1 \le 1.$$
     - Branching on $x_2$:
       - Left child ($x_2 = 0$): $D_0 = \emptyset$, $E_0 = (x_1) \implies$ stopping condition (`D'` empty) outputs **leaf `0`**.
       - Right child ($x_2 = 1$): $D_1 = (x_1)$, $E_1 = \emptyset \implies$ stopping condition (`E'` empty) outputs **leaf `1`**.
     - The algorithm **never encounters a non-terminal node failing $(1)$**, so it outputs **no counterexample** and returns the 2-leaf tree $\mathcal{T}(x_1, x_2) = x_2$.
     - Yet $\mathcal{T}$ computes **neither $D$ nor $\neg E$**: $\mathcal{T}(0, 1) = 1 \neq 0 = D(0, 1)$, and $\mathcal{T}(0, 0) = 0 \neq 1 = \neg E(0, 0)$.
     - Verified directly against `verify.py`: `build_certified_dt([(0b11, 0)], [(0b01, 0b10)], 2)` returns `(('node', 1, ('leaf', 0), ('leaf', 1)), 2, 1)`.
2. **coNP-completeness obstruction against "DNF–CNF Equivalence Algorithm":**
   - Given *any* CNF $\varphi = C_1 \land \dots \land C_s$ on $n$ variables ($T_r := \neg C_r$), introduce a fresh variable $y$ and set $D := (y \land T_1, \dots, y \land T_s)$ ($s$ terms) and $E := (\bar{y})$ ($t = 1$ term).
   - Then $D \land E \equiv 0$, $\Psi(s, 1) = 4s^2 = \mathrm{poly}(s)$, and $D \lor E \equiv 1 \iff \varphi$ is UNSAT (coNP-complete!).
   - On *every* such instance (SAT or UNSAT), $y$ satisfies $(2s)^0 2^{-1} + (2s)^{-1} 2^0 = \frac{1}{2} + \frac{1}{2s} \le 1$, so Corollary 1's algorithm branches on $y$ and immediately outputs the 2-leaf tree $\mathcal{T}(y, x) = y$, which disagrees with $D$ whenever $\varphi$ is satisfiable (confirmed in memory on a 3-variable 2-clause SAT instance: `T = ('node', 3, ('leaf', 0), ('leaf', 1))` disagrees with $D$ on $6/16$ inputs).
   - Thus the algorithm does **not** decide DNF–CNF equivalence ($D \equiv \neg E$, which is coNP-complete even under $D \land E \equiv 0$!).
3. **True dichotomy (clean surgical repair):**
   - Notice that the two numbered items of Corollary 1 (**L190–191**) are individually true as written, because Item 1 assumes $D \lor E \equiv 1$ and Item 2 assumes a non-terminal node fails $(1)$; they simply omit the third case ($D \lor E \not\equiv 1$ while every non-terminal node finds a split satisfying $(1)$), which L24 falsely collapsed into *"computes $D$ (and $\neg E$)"*.
   - **Fix:** Replace *"DNF–CNF Equivalence Algorithm"* and L24 / L187–196 (and `TARGET.md` L54) with the true **Constructive Decision-Tree Separator (Interpolant) & Counterexample Algorithm**: given disjoint DNFs $(D, E)$ of nonempty satisfiable terms, the procedure **either** halts at a non-terminal node failing $(1)$ and outputs a counterexample $x^*$ with $D(x^*) = E(x^*) = 0$ (certifying $D \lor E \not\equiv 1$), **or** constructs a deterministic decision tree $\mathcal{T}$ of size $\le \Psi(s, t) \le 2^{2\log_2^2(s+t)}$ **separating** $D$ and $E$ (i.e., $D(x) = 1 \implies \mathcal{T}(x) = 1$ and $E(x) = 1 \implies \mathcal{T}(x) = 0$ for all $x \in \{0, 1\}^n$); in particular, whenever $D \lor E \equiv 1$, $\mathcal{T}$ computes $D = \neg E$. *(Bonus note for the proof of separator soundness: two stopping conditions $D' = \emptyset$ and $E' = \emptyset$ can never trigger simultaneously after a split satisfying $(1)$, because $p_i^+ = q_i^+ = 1 \implies p_i^- = q_i^- = 0 \implies a_i = 1 \implies a_i + b_i > 1$.)*

#### Defect 1B (Minor — Precision in Corollary 1 Item 2, `PROOF.md` L191)
- L191 states that conditional expectations finds $x^*$ in *"$O(n(|D'|+|E'|))$ arithmetic operations"*. Computing the exact biases $\alpha_i = \frac{a_i}{a_i + b_i}$ uses real fractional powers $(2s')^{-q_i^-}(2t')^{-p_i^-}$ (not field operations alone), and achieving $O(n(|D'|+|E'|))$ rather than $O(n^2(|D'|+|E'|))$ requires maintaining per-term probability weights incrementally across the $n$ variable-fixing steps. Clarify "real-RAM operations (or rational approximations $\tilde{\alpha}_i \in (0,1)$ with $\tilde{\alpha}_i < a_i$ and $1 - \tilde{\alpha}_i < b_i$) using incremental per-term weight updates".

---

### 2.5 Theorem 2 (`Hitting` $\to$ `tl-Res`, `PROOF.md` L200–234) — **CORE PASS / MINOR EXPOSITION GAP**

- **Core proof of $\mathrm{Size}_{\mathrm{search}}(H) \le \Phi_H(m)$ (L210–232) — 100% SOUND:**
  - Base case $m = 1$: non-tautological unsatisfiable 1-clause formula must be $C_1 = \bot$, solved by 1 leaf labeled `1`.
  - Inductive step $m \ge 2$: each $T_r = \neg C_r$ is satisfiable (non-tautological $C_r$) and nonempty ($C_r$ must clash with $C_{r'}$ for $r' \neq r$), forcing $n \ge 1$.
  - Claim $(8)$: $(2m)^{-p_i^+} + (2m)^{-p_i^-} \le 1$ is airtight: since $T_r^+ \cap T_r^- = \emptyset$, the self-term $r' = r$ contributes $0$ to $\sum_{i \in T_r^+} p_i^- + \sum_{i \in T_r^-} p_i^+$, so the sum equals $\frac{1}{m}\sum_{r' \neq r}(|T_r^+ \cap T_{r'}^-| + |T_r^- \cap T_{r'}^+|) \ge \frac{m-1}{m}$. Strict inequality gives $\Pr[T_r(X)=1] < (2m)^{-(m-1)/m} = \frac{(2m)^{1/m}}{2m} \le \frac{2}{2m} = \frac{1}{m}$ via $2m \le 2^m$ for all $m \ge 2$, contradicting $1 = \sum_{r=1}^m \Pr[T_r(X)=1] < 1$.
  - Restriction preservation (L225): $p_i^+, p_i^- > 0$ strictly; surviving clauses in $H_0 = H|_{x_i = 0}$ all omit $\bar{x}_i$ (so their $T_r$ omit $x_i$), meaning no two surviving clauses could have clashed on $x_i$ and therefore they still clash on some $j \neq i$ after deleting $x_i$. Unsatisfiability is preserved (hence $1 \le m_0 < m$, $1 \le m_1 < m$), and deleting literals preserves non-tautology.
  - Potential drop (L227–230): for $\alpha = \log_2(2m) \ge 2$, $\Phi_H(m) = 2^{\alpha^2}$ satisfies $\alpha^2 - 0 \ge p_i^+ \alpha$ when $m_0 = 1$, and $\alpha^2 - \alpha_0^2 = (\alpha - \alpha_0)(\alpha + \alpha_0) \ge p_i^+ \alpha$ when $m_0 \ge 2$ (saving a full factor of $2$ in the exponent compared to $2^{2\log_2^2(2m)}$!).
  - Bottom-up `Search` $\to$ `tl-Res` conversion (L233): sign pairing is verified exact (left branch $x_i = 0$ can only leave $x_i$ in $D_0$, right branch $x_i = 1$ can only leave $\bar{x}_i$ in $D_1$; resolving eliminates $x_i$ without creating tautologies because every literal of $D_v$ is falsified by the root-to-$v$ partial assignment $\rho_v$, and every path is read-once since $x_i$ is eliminated from $H_0, H_1$). Leaf count $\le L \le \Phi_H(m)$ and total resolution nodes $\le 2L - 1 \le 2 \cdot 2^{\log_2^2(2m)} - 1$ (valid at $m = 1$ too since $1 \le 3$, and $2 \cdot 2^{\log_2^2(2m)} - 1 \le 2^{2\log_2^2(2m)}$ for all $m \ge 1$).
- **Minor Exposition Gap (`PROOF.md` L208 & L233):**
  - L233 constructs a `tl-Res` refutation of **$H$**, whereas L208 claims `tl-Res` simulates `Hitting` proofs of an arbitrary CNF $F$ (Def. 2.3 of `arXiv:2302.06241v2`). Add the explicit 2-sentence bridge: (1) given a `Hitting` refutation $H$ of $F$ with $m$ clauses, deleting any tautological clauses leaves an unsatisfiable hitting formula $H'$ of $1 \le m' \le m$ non-tautological clauses; (2) since each $C_r \in H'$ has a strengthening $C'_r \subseteq C_r$ in $F$, replacing each leaf label $C_r$ of the $\mathrm{Search}(H')$ tree by $C'_r \in F$ solves $\mathrm{Search}(F)$ with the same $L \le \Phi_H(m') \le \Phi_H(m)$ leaves, and the identical bottom-up conversion yields a weakening-free `tl-Res` refutation of **$F$** with $\le L$ axiom leaves and $\le 2L - 1 \le 2 \cdot 2^{\log_2^2(2m)} - 1$ total clauses. (Also clarify that $m^{O(\log m)}$ applies for $m \ge 2$ and holds equally under bit-size since $H'$ mentions at most $m - 1$ essential variables.)

---

## 3. Mechanical, AST, & Independent Adversarial Verification — **PASS**

1. **Repository verifier execution:**
   - Command: `.venv/bin/python -W error -u targets/jukna-tr97-023-decision-tree-weight/verify.py`
   - Result: **exit `0`**, printed `PASS`, all 7/7 suites passed:
     - `[1/7]` AST self-audit PASS
     - `[2/7]` Analytic & `52,900` Lemma-2 tuples certified PASS
     - `[3/7]` Exhaustive $n=3$ (`256/256`, `990` Lemma-1 nodes) PASS
     - `[4/7]` Random $n=4,5$ (`340`), Symmetric $n=4,5$ (`96`), Kushilevitz ($n=6$, `s=31, t=31, L=28`) PASS
     - `[5/7]` Hard families: Iterated $\mathrm{NAND}_2$ $h=1..4$ (up to $n=16$, $65{,}536$ inputs + exact WHT Fourier $L_1$), Iterated $\mathrm{Maj}_3$, $\mathrm{Tribes}$ PASS
     - `[6/7]` Edge cases ($n=0..3$ constants, contradictory/dup pruning, $n=103$ dummy invariance) & Corollary 1 exact `Fraction` counterexample finder ($k=3, 4$) PASS
     - `[7/7]` Theorem 2 `Hitting` $\to$ `tl-Res` (`windmill_3`, `irred_4`, `irred_5`, `windmill_3_o_XOR2`) PASS
2. **Independent AST audit of `verify.py`:**
   - Imports: `ast`, `fractions.Fraction`, `pathlib.Path` (pure stdlib).
   - Float literals: `0`; complex literals: `0`; `ast.Div` (`/`): `0`; `AugAssign` `/`: `0`; forbidden calls (`float`, `complex`, `eval`, `exec`, `truediv`): `0`.
   - Audited all `27` `pow(...)` calls (zero `**` operators): every exponent is provably a nonnegative integer, so zero floats are produced even dynamically at runtime.
3. **Independent in-memory adversarial stress tests (zero files written to disk):**
   - Tested from-scratch implementations of Lemma 1, Lemma 2, Theorem 1, and Theorem 2 across bent functions (`IP_4`, `IP_6`), `Mux_6`, skewed `AND_k` ($k \le 20$), duplicated/split non-minimal DNFs, Lemma 2 up to $s, t = 10^6$, `200` random twisted/windmill `Hitting` partitions up to $n = 7$, and `Hitting` refutation $H$ of a strictly stronger base CNF $F$ (verifying weakening-free `tl-Res` refutation of $F$ deriving $\bot$): **all passed with zero violations**.
   - Reproduced both Corollary 1 Line 24 counterexamples ($D = (x_1 \land x_2), E = (x_1 \land \bar{x}_2)$ directly on `verify.py`'s `build_certified_dt`, and the 4-variable coNP DNF-TAUT reduction $D = (y \land T_1, y \land T_2), E = (\bar{y})$).

---

## 4. Required Surgical Repairs Before Pass 2 Re-Audit

1. **Fix `PROOF.md` L24, L187, L189–196 & `TARGET.md` L54 (Blocking — Defect 1A & 1B):**
   - Remove the false *"DNF–CNF Equivalence Algorithm"* label and the false L24 dichotomy (*"either counterexample ... or computes $D$ (and $\neg E$)"*).
   - Restate Corollary 1 accurately as a **Constructive Decision-Tree Separator & Counterexample Algorithm**: on any disjoint pair $(D, E)$ of nonempty satisfiable terms, it either outputs a counterexample $x^*$ with $D(x^*)=E(x^*)=0$ OR outputs a decision tree $\mathcal{T}$ of size $\le \Psi(s,t)$ separating $D$ and $E$ ($D \le \mathcal{T} \le \neg E$), which computes $D = \neg E$ whenever $D \lor E \equiv 1$.
   - Qualify L191's complexity remark for bias computation (real-RAM / rational approximations $\tilde{\alpha}_i$) and incremental per-term weight updates.
2. **Polish `PROOF.md` L208 & L233 (Minor — Theorem 2 $H \to F$ bridge):**
   - Explicitly add the 2-sentence reduction from a `Hitting` refutation $H$ of an arbitrary CNF $F$ (pruning tautological clauses of $H$ and relabeling leaves by strengthenings $C'_r \subseteq C_r$ in $F$) to obtain a weakening-free `tl-Res` refutation of $F$ of size $\le 2 \cdot 2^{\log_2^2(2m)} - 1$, and note $m \ge 2$ for $m^{O(\log m)}$.

*(No changes needed to Lemma 1, Lemma 2, Theorem 1, or the core proofs of Theorem 2 and `verify.py`—though optionally adding a separator test to `verify.py` Suite 6 is welcome.)*

---

## 5. Pass-2 Re-Audit Verification (`2026-12-07`, Strictly Blind) — **PASS**

All Pass-1 findings have been independently re-verified line by line against the patched `TARGET.md` and `PROOF.md` (strictly blind to `notes/*`), and `verify.py` was re-run and re-audited:

1. **Defect 1A (Blocking — Corollary 1 dichotomy & title, `TARGET.md` L54, `PROOF.md` L24 & L187–205) — RESOLVED (PASS):**
   - The false *"DNF–CNF Equivalence Algorithm"* claim is completely removed from `TARGET.md` L54 and `PROOF.md` L24 & L187.
   - `PROOF.md` L24 and L187–205 now state and prove the exact, mutually exclusive and exhaustive dichotomy for any disjoint nonempty satisfiable pair $(D, E)$ ($s, t \ge 1$): either (1) every non-terminal node finds a variable satisfying $(1)$ and the procedure returns a deterministic decision tree $\mathcal{T}$ of leaf size $\le \Psi(s, t) \le 2^{2\log_2^2(s+t)}$ **separating** $D$ and $E$ ($D \le \mathcal{T} \le \neg E$, computing $D = \neg E$ whenever $D \lor E \equiv 1$), or (2) some non-terminal node fails $(1)$ and outputs a counterexample $x^*$ with $D(x^*) = E(x^*) = 0$.
   - Verified every step of the new separator proof (`PROOF.md` L199–201):
     - Disjointness and term satisfiability are invariant under restriction; $\emptyset \in D' \implies E' = \emptyset$ and $\emptyset \in E' \implies D' = \emptyset$.
     - $D'_0 = \emptyset$ and $E'_0 = \emptyset$ never occur simultaneously after a split satisfying $(1)$ ($p_i^+ = q_i^+ = 1 \implies p_i^- = q_i^- = 0 \implies \text{LHS}(1) > 1$, symmetrically for $x_i = 1$).
     - Termination and the leaf-size bound $\le \Psi(s, t)$ hold without requiring $D \lor E \equiv 1$ because Lemma 1's strict progress ($p_i^+ + q_i^+ > 0$, $p_i^- + q_i^- > 0$, L106) and Lemma 2(2) rely solely on $(1)$.
   - Verified directly in memory on both Pass-1 counterexample families (`2-var-ce` and `coNP-red`): $D \le \mathcal{T} \le \neg E$ holds on every input.
2. **Defect 1B (Minor — Corollary 1 Item 2 bias approximation & complexity, `PROOF.md` L196 & L203–205) — RESOLVED (PASS):**
   - Verified $a_i, b_i \in (0, 1]$ and $a_i + b_i > 1 \implies 0 \le 1 - b_i < a_i \le 1$, so $(1 - b_i, a_i) \subseteq (0, 1)$ is nonempty, contains $\alpha_i = \frac{a_i}{a_i + b_i}$ as well as rational approximations $\tilde{\alpha}_i$, and never divides by $0$ during incremental per-term probability-weight updates ($O(n(|D'| + |E'|))$ real-RAM or rational operations once biases are computed).
3. **Minor Exposition Gap (Theorem 2 `Hitting` $\to$ `tl-Res` bridge for arbitrary CNF $F$, `PROOF.md` L27, L217, L242) — RESOLVED (PASS):**
   - Checked every step of the new bridge at L242: deleting tautological clauses from a size-$m$ `Hitting` refutation $H$ of $F$ yields an unsatisfiable hitting formula $H'$ of $1 \le m' \le m$ non-tautological clauses; the recursion yields a $\mathrm{Search}(H')$ tree with $L \le \Phi_H(m') \le \Phi_H(m)$ leaves and depth $\le m' - 1 \le m - 1$ (since clause count decreases strictly at every branch); relabeling each leaf $C_r \in H'$ by its strengthening $C'_r \subseteq C_r$ in $F$ solves $\mathrm{Search}(F)$ with every literal of $C'_r$ falsified by $\rho_v$, hence $|C'_r| \le |\rho_v| \le m - 1$; and bottom-up conversion yields a weakening-free `tl-Res` refutation of $F$ with $\le \Phi_H(m)$ axiom leaves, $\le 2\Phi_H(m) - 1 \le 2 \cdot 2^{\log_2^2(2m)} - 1$ total clauses, width $\le m - 1$ at every node, and $\le (m - 1)(2\Phi_H(m) - 1)$ total literal occurrences ($= m^{O(\log m)}$ for $m \ge 2$). Verified exact even at $m = 1$ ($0$ literals, $1$ clause $\bot$) and on `windmill_3` refuting a strictly stronger $F$.
4. **Pass-2 Mechanical & AST Re-Verification — PASS:**
   - Re-ran `.venv/bin/python -W error -u targets/jukna-tr97-023-decision-tree-weight/verify.py`: **exit `0`**, printed `PASS` (all 7/7 suites passed).
   - Re-ran independent AST audit on `verify.py`: pure stdlib (`ast`, `fractions.Fraction`, `pathlib.Path`), `0` floats, `0` complex, `0` `ast.Div`, `0` `AugAssign` `/`, `0` forbidden calls.

### Final Pass-2 Verdict: **PASS**

Both main results—**Theorem 1** (affirmative resolution of Jukna–Razborov–Savický–Wegener `ECCC TR97-023` §4 and Jukna 2012 Research Problem 14.33: $\mathrm{Size}(f) \le \Psi(s, t) \le 2^{2\log_2^2 N} = N^{2\log_2 N}$), **Corollary 1** (constructive decision-tree separator & counterexample algorithm), and **Theorem 2** (weakening-free `tl-Res` simulation of size-$m$ `Hitting` proofs in $\le 2\Phi_H(m) - 1$ clauses and $\le (m-1)(2\Phi_H(m) - 1)$ literals $= m^{O(\log m)}$ for $m \ge 2$, resolving `arXiv:2302.06241v2` §4.1 L1265)—are **complete, rigorous, primary-source faithful, and mechanically verified with zero remaining defects**.
