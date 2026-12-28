# Proof: Resolution of Păsăreanu–Pelánek–Visser (*LMCS* 2007) §6.1 on Namjoshi–Kurshan (*CAV 2000*) Bisimulation Completeness

## 1. Statement and Verdict

We resolve both questions posed in Section 6.1 (p. 11) of C. S. Păsăreanu, R. Pelánek, and W. Visser, *Predicate Abstraction with Under-approximation Refinement*, *Logical Methods in Computer Science*, Vol. **3**(1:5), pp. 1–22, 2007 (`doi:10.2168/LMCS-3(1:5)2007`, `arXiv:cs/0701140v2`), concerning the syntactic predicate abstraction algorithm of K. S. Namjoshi and R. P. Kurshan, *Syntactic Program Transformations for Automatic Abstraction*, *CAV 2000*, LNCS 1855, pp. 435–449 (`doi:10.1007/10722167_33`, referred to below as **NK00**; primary text verified from the author-hosted PDF `nk2000.pdf`, 15 pp., SHA-256 `e79b47012bef54cb2b9bb46f360f56a897179b66234ad604bd485ec499e4c5be`).

**Summary verdict (exact answers to Q1 and Q2):**

1. **Q1 (NK00 on Figure 4, and Theorem 3 of NK00):**
   - **Figure 4 itself (nuanced correction to PPV07 §6.1):** Under the intended NK00 algorithm (where `newPred_0` includes the atomic predicates of $I(X)$, the loop is stopped at an external iteration bound $K$, $\Phi$ couples $b$ and $c$, and $T_{\mathcal{A}}$ guards each action $a$ disjunctively by $\overline{g_a}$), **NK00 succeeds on PPV07 Figure 4 at $K = 1$**, producing an abstract program $\mathcal{A}_1$ whose reachable part is a single state with a self-loop, bisimilar to $\mathcal{C}$. PPV07 §6.1 is right only that *without* an external bound $K$ (waiting for `newPred = ∅`), the algorithm never terminates on Figure 4. (Under the literal typo in NK00 Fig. 3 where $\Phi$ omits the coupling to $b$, Figure 4 already fails at every finite $K \ge 1$.)
   - **Theorem 3 of NK00 is genuinely FALSE as stated:** We construct a 3-variable linear integer arithmetic (LIA) guarded-command program $M_3$ (with 3 deterministic actions, left-total transition relation, identical under simultaneous and sequential assignment) whose **reachable bisimulation quotient has size $1$** (and whose reachable states never satisfy $pc = 1$), yet for **every** finite iteration bound $K \ge 1$, **no** sound predicate abstraction over `oldPred_K` (even with `newPred_K`, exact Presburger QE for $\Phi(b,c)$ and $\Psi(b)$, `=`/`≠` splitting, sign/gcd normalization, guard-`true` simplification, NK00's `massage` rules, or §4.1 control-variable retention of `pc`) is bisimilar to $\mathcal{C}$ — in fact every abstraction satisfying Theorem 1 reaches $pc = 1$ from the initial abstract state $t_0$ in $2K + 7$ steps ($K + 2$ steps to $\alpha_K(s_{\mathrm{good}}) = \alpha_K(s_{\mathrm{bad}})$, then $K + 5$ additional steps to $pc = 1$).
   - **Exact missing hypothesis in NK00 Theorem 3:** The hypothesis *"finite **reachable** bisimulation quotient"* must be strengthened to *"finite **total** (all-states, i.e., reachable and unreachable) bisimulation quotient."* In NK00's Proof Sketch (p. 10), `[BFH90, LY92]` symbolic partition refinement computes the total quotient $\Pi_{\mathrm{tot}}$ on the entire state space $S$, not the reachable quotient $\Pi_{\mathrm{reach}}$.

2. **Q2 (Necessity of finite reachable and unreachable quotients):**
   - **Sufficiency (repaired Theorem 3):** For bounded-nondeterminism, fairness-free programs (NK00 §3), under the intended Fig. 3 semantics with finite `newPred_0 ⊇ atoms(AP, I, T)`, exact $\Psi(b)$ and $\Phi(b,c)$, and an external bound $K$, finiteness of the **total** bisimulation quotient $\Pi_{\mathrm{tot}}$ **is sufficient**: there exists $K \le |\Pi_{\mathrm{tot}}|$ (in fact $K \le |\Pi_{\mathrm{tot}}| - |\Pi_0| + 1$) such that $\mathcal{A}_K$ is bisimulation-equivalent to $\mathcal{C}$ w.r.t. $AP$.
   - **Instance-wise necessity: NO.** PPV07 Figure 4 has an infinite unreachable bisimulation quotient (infinitely many classes in $x < 0, y \ge 0$), yet NK00 succeeds at $K = 1$.
   - **Class-wise necessity: YES.** Dropping finiteness of the unreachable quotient makes Theorem 3 false across all bounded-nondeterminism LIA programs, as witnessed by $M_3$.
   - **Stronger separation for unbounded termination (`newPred = ∅`):** Even finiteness of the *total* quotient ($|\Pi_{\mathrm{tot}}| = 2$, with non-empty $AP = \{pc = 0\}$) does **not** guarantee `newPred = ∅` at any finite iteration, witnessed by a 1-data-variable program ($x := x - 1$) generating $x - k \ge 0$ for all $k \ge 0$ (pairwise inequivalent even restricted to the guard region $pc = 0 \land x \ge 0$).

---

## 2. Verbatim Source Specifications

### 2.1 Păsăreanu–Pelánek–Visser (*LMCS* 2007, §6.1, p. 11; `lmcsCAV05.tex` L827–875)

Figure 4 (with $pc = 0, x = 0, y = 0$ initially, and property "$pc = 1$ is unreachable"):
$$pc = 0 \land y \ge 0 \;\longmapsto\; y := y + x, \qquad pc = 0 \land y < 0 \;\longmapsto\; pc := 1.$$

Section 6.1 (p. 11):
> "This example also illustrates another difference between the method presented here and over-approximation based predicate abstraction with refinement, in particular [26]. If the analyzed system has a *reachable* finite bisimulation quotient then our algorithm is guaranteed to find it (see Theorem 2 and Lemma 8). In contrast, the method in [26] will fail to compute a finite state abstraction for the example; this result seems to contradict the bisimulation completeness claim (Theorem 3) from [26]. We conjecture that the method in [26] is not guaranteed to compute a finite state abstraction unless both the *reachable and unreachable* quotient is finite."

(Ref. [26] is NK00.)

### 2.2 Namjoshi–Kurshan (*CAV 2000*, `nk2000.pdf` pp. 3–10)

- **§2.1 (p. 3):** *"$\Delta \subseteq S \times S$, is the (left-total) transition relation."*
- **§2.4 (p. 5):** *"For guarded commands, $wlp(P)$ can be calculated by simple substitution as $(g(X) \Rightarrow P[U \leftarrow e(X)])$"*; footnote 2: *"In the case of negation, $wlp_a(\neg P) \equiv wlp_a(\mathit{false}) \vee \neg wlp_a(P)$."*
- **§3 (p. 5):** Transition relation is a bounded disjunction $T(X, X') = \bigvee_i T_i(X, X')$ of deterministic actions $a = T_i$; *"We do not consider fairness conditions in this section."*
- **§3.1 (p. 6):** *"We may simplify this further by replacing occurrences of the guard expression by `true` in the assignment"* (so $wlp_a(P)$ simplifies to $P[U \leftarrow e(X)]$).
- **§3.2 (p. 7–8):**
  - *"Boolean input variables are introduced for these predicates, which are constrained by $\Phi$ to valuations that are consistent relative to their corresponding predicates. Similarly, $\Psi$ constrains the initial values of boolean variables corresponding to the predicates in $oldPred$."* (p. 7)
  - *"the $\Phi$ (similarly, $\Psi$) can be computed by checking the predicate in the scope of the ($\exists X$) quantifier for satisfiability for each valuation of the boolean free variables."* (p. 8)
  - **Simplification rules (`massage`, p. 8):** $((\text{if } c \text{ then } e \text{ else } f) \le g) = \text{if } c \text{ then } (e \le g) \text{ else } (f \le g)$, $(\mathit{true} \land x) = \mathit{true}$ [sic; minor typo for $\lor$ or $= x$], $(x = x) = \mathit{true}$, $(x + y) \le (x + z) = (y \le z)$, $(\text{if } c \text{ then } e \text{ else } c) = (c \land e)$.
- **Fig. 3 (p. 9):**
  1. $newPred_0 := \mathrm{atoms}(AP, I, T)$, $oldPred_0 := \emptyset$, $C := \emptyset$.
  2. While $newPred \ne \emptyset$ and iteration bound $K$ is not reached: compute $(\overline{e}, C, fP) := massage(wlp_a(P), C)$ for each $P \in newPred$ and each action $a$, collect $fP$ into $freshPred$, and update $newPred, oldPred := freshPred, oldPred \cup newPred$.
  3. Form $\mathcal{A}_K = (X_{\mathcal{A}}, I_{\mathcal{A}}, T_{\mathcal{A}}, F_{\mathcal{A}})$ with $X_{\mathcal{A}} = b \cup c$ ($b \leftrightarrow oldPred$, $c \leftrightarrow newPred$), $I_{\mathcal{A}}(b) = massage(I, C) \land \Psi(b)$ where $\Psi = (\exists X :: I(X) \land (\bigwedge_i b_i \equiv P_i(X)))$, $F_{\mathcal{A}} = \mathit{true}$, and printed
     $$T_{\mathcal{A}}(bc, b'c') \;\equiv\; \bigl(\textstyle\bigvee a :: \Phi \land \bigl(\textstyle\bigwedge_{P_i \in oldPred} b'_i \equiv massage(wlp_a(P_i), C)\bigr)\bigr), \quad \Phi = \bigl(\exists X :: \textstyle\bigwedge_{Q_j \in newPred} c_j \equiv Q_j(X)\bigr).$$
- **Notation (p. 8):** For an abstract state $t$ (valuation of $b$ over $oldPred$), $\uparrow t := \{s \in S \mid \forall P \in oldPred : P(s) \equiv \overline{P}(t)\}$. Write $\alpha_K(s)$ for the unique valuation of $oldPred_K$ induced by concrete state $s$ (so $s \in \uparrow \alpha_K(s)$).
- **Lemma 0 (p. 8):** *"For every state $t$ of $\mathcal{A}$, $\uparrow t$ is a non-empty set of concrete states."*
- **Theorem 1 (Simulation Theorem, p. 9):** *"The finite state abstract program simulates the concrete program w.r.t. the set of predicates $AP$."*
- **Theorem 2 (Bisimulation Theorem, p. 9):** *"If $newPred = \emptyset$ on termination of step 2 of the abstraction algorithm, then the finite state abstract program is bisimulation-equivalent to the concrete program w.r.t. the set of predicates $AP$."*
- **Theorem 3 (Bisimulation Completeness, p. 9):** *"If the concrete program has a finite reachable bisimulation quotient, there is an appropriate choice for the iteration bound $K$ such that the abstract program produced by the algorithm is bisimulation-equivalent to the concrete program w.r.t. $AP$."*
- **Proof Sketch of Theorem 3 (p. 10):** *"Suppose that the concrete program has a finite reachable bisimulation quotient. By the results in [BFH90,LY92], the states of this quotient can be calculated as a finite partition $\Pi$ by a symbolic partition refinement algorithm. The classes of $\Pi$ are defined by boolean combinations of a finite set of atomic predicates, $\mathcal{P}$, that includes $AP$. ... Let $K$ be the least iteration after which $\mathcal{P} \subseteq oldPred$ holds."*

### 2.3 Two Minor Omissions in NK00 Figure 3 (p. 9)

For complete precision, the printed formula for $T_{\mathcal{A}}$ in Fig. 3 has two omissions relative to the prose in §3.2 (pp. 7–8) and the Bakery example in Fig. 2 (p. 7) (note that Fig. 3 already uses Dijkstra's bounded disjunction `(\bigvee a :: ...)`, matching `(\bigvee i :: T_i(X, X'))` on p. 5):
1. **$\Phi$ omits coupling to $b$:** Printed $\Phi(c) = (\exists X :: \bigwedge_{Q_j \in newPred} c_j \equiv Q_j(X))$ omits $\bigwedge_{P_i \in oldPred} b_i \equiv P_i(X)$, whereas pp. 7–8 specify that $\Phi$ constrains $c$ to valuations consistent relative to the current abstract state $b$:
   $$\Phi_{\mathrm{int}}(b, c) \;\equiv\; \bigl(\exists X :: \bigl(\textstyle\bigwedge_{P_i \in oldPred} b_i \equiv P_i(X)\bigr) \land \bigl(\textstyle\bigwedge_{Q_j \in newPred} c_j \equiv Q_j(X)\bigr)\bigr).$$
2. **Omitted action guard $\overline{g_a}$:** Printed $(\bigvee a :: \Phi \land \dots)$ omits the guard $\overline{g_a}$ of action $a$. The intended transition relation (cf. Fig. 2, p. 7) is:
   $$T_{\mathcal{A}}^{\mathrm{int}}(bc, b'c') \;\equiv\; \bigl(\textstyle\bigvee a :: \Phi_{\mathrm{int}}(b, c) \land \overline{g_a}(b) \land \bigl(\textstyle\bigwedge_{P_i \in oldPred} b'_i \equiv massage(wlp_a(P_i), C)\bigr)\bigr).$$
(Note that $\mathrm{atoms}(g_a) \subseteq newPred_0 \subseteq oldPred_K$ for every $K \ge 1$, so $\overline{g_a}$ is a Boolean formula over $b$ alone.)

**Crucial robustness:** Our negative result ($M_3$) defeats **every** sound abstraction satisfying Theorem 1 — including $T_{\mathcal{A}}^{\mathrm{int}}$ with exact $\Phi_{\mathrm{int}}(b, c)$ and $\Psi(b)$, exact existential predicate abstraction over $oldPred_K$, and the literal printed $T_{\mathcal{A}}$ (which is even more permissive). Our positive result (repaired Theorem 3) and our $K = 1$ analysis of Figure 4 use $T_{\mathcal{A}}^{\mathrm{int}}$ with exact $\Phi_{\mathrm{int}}(b, c)$ and $\Psi(b)$.

---

## 3. Resolution of Q1

### 3.1 PPV07 Figure 4: NK00 Succeeds at $K = 1$ (with Intended $\Phi_{\mathrm{int}}$ and External Bound $K$)

Make Figure 4 left-total (per NK00 §2.1) by adding the stuttering action on $pc = 1$, with $pc \in \{0, 1\}$, $x, y \in \mathbb{Z}$, $AP = \{pc = 1\}$ (or $\{pc = 0\}$), and $I(X) \equiv (pc = 0 \land x = 0 \land y = 0)$:
$$\begin{aligned}
a_1 &: (pc = 0 \land y \ge 0) \;\hookrightarrow\; y := y + x, \\
a_2 &: (pc = 0 \land y < 0) \;\hookrightarrow\; pc := 1, \\
a_3 &: (pc = 1) \;\hookrightarrow\; pc := 1.
\end{aligned}$$

**Proposition 1 (Figure 4 under intended NK00).**
1. *(Success at $K = 1$.)* Under $T_{\mathcal{A}}^{\mathrm{int}}$ with $\Phi_{\mathrm{int}}(b, c)$ and $\Psi(b)$, after $K = 1$ iteration of Step 2 we have $oldPred_1 = newPred_0 = \{pc = 0, pc = 1, x = 0, y = 0, y \ge 0, y < 0\}$ (up to `massage` rewriting $pc=1 \equiv \neg(pc=0)$ etc.; either way, $x = 0$ and $y = 0$ and $pc = 0$ are in $oldPred_1$).
   - Every initial abstract state $t_0$ satisfies $I_{\mathcal{A}}(t_0) = massage(I, C)(t_0) \land \Psi(t_0)$, which forces $pc = 0, x = 0, y = 0, y \ge 0, \neg(pc = 1), \neg(y < 0)$. Hence $I_{\mathcal{A}}$ has a **unique** initial state $t_0$, with concretization $\uparrow t_0 = \{(0, 0, 0)\}$.
   - For any input valuation $c$ over $newPred_1$, $\Phi_{\mathrm{int}}(t_0, c)$ requires $\exists (pc, x, y) \in \uparrow t_0$ realizing $c$. Since $\uparrow t_0 = \{(0, 0, 0)\}$, $c$ is uniquely forced to evaluate every predicate $Q \in newPred_1$ to $Q(0, 0, 0)$.
   - Guards: $\overline{g_{a_1}}(t_0) = \mathit{true}$, $\overline{g_{a_2}}(t_0) = \mathit{false}$, $\overline{g_{a_3}}(t_0) = \mathit{false}$. So only $a_1$ can fire from $t_0$.
   - Post-state: For every $P_i \in oldPred_1$, $b'_i \equiv wlp_{a_1}(P_i)(t_0, c) \equiv wlp_{a_1}(P_i)(0, 0, 0) \equiv P_i(a_1(0, 0, 0)) = P_i(0, 0, 0) = (t_0)_i$.
   - Thus $t_0 \to t_0$ is the unique transition out of $t_0$ in $\mathcal{A}_1$. Comparing with the concrete reachable system $\{(0, 0, 0)\}$ with self-loop, the relation $\{((0, 0, 0), t_0)\}$ is an exact bisimulation w.r.t. $AP$.
   - *(Note on `newPred` non-emptiness.)* In iteration $1$, $wlp_{a_1}(y \ge 0)$ generates $y + x \ge 0 \in newPred_1$, and inductively $y + kx \ge 0$ is generated for every $k \ge 0$. These are pairwise inequivalent (separated by $(-1, k)$ vs $(-1, k+1)$), so `newPred` never becomes empty; without an external bound $K$, Step 2 diverges, matching PPV07's non-termination observation.
2. *(Failure under the literal $\Phi(c)$ typo.)* If $\Phi$ omits the coupling to $b$ (literal Fig. 3), then for every finite $K \ge 1$, the concrete state $X^* = (pc = 0, x = -1, y = K - 1)$ satisfies $y + cx \ge 0$ for all $0 \le c \le K - 1$ while $y + Kx = -1 < 0$. Choosing $c$ from $X^*$ sets $c_{(y+Kx \ge 0)} = \mathit{false}$ and $c_{(y+Kx < 0)} = \mathit{true}$, and $K$ applications of $a_1$ shift that valuation down through $y + (K-1)x, \dots, y$ (yielding $y < 0, pc = 0$), followed by one application of $a_2$ to reach $pc = 1$ — a $(K + 1)$-step spurious trace from $t_0$ to $pc = 1$. (In particular, at $K = 1$, $X^* = (0, -1, 0)$ yields a $2$-step spurious trace.) Hence the literal omission of $b$-coupling in $\Phi(c)$ fails on Figure 4 at every finite $K \ge 1$.

*Remark on PPV07 §6.1:* PPV07 overlooked that NK00 Step 1 places the atoms of $I(X)$ (`x = 0, y = 0, pc = 0`) into `newPred_0`, which collapses $\uparrow t_0$ to the singleton $\{(0, 0, 0)\}$ after a single iteration ($K = 1$). (In contrast, pure CEGAR/WP refinement starting from $\{pc = 1, y \ge 0\}$ without $I(X)$ atoms indeed generates $y + kx \ge 0$ forever.) Nevertheless, PPV07's underlying suspicion about NK00 Theorem 3 is completely vindicated by the counterexample $M_3$ below.

---

### 3.2 Refutation of NK00 Theorem 3: The 3-Variable LIA Counterexample $M_3$

Define the guarded-command program $M_3$ with variables $pc \in \{0, 1\}$ and $x, y, z \in \mathbb{Z}$, atomic propositions $AP = \{pc = 1\}$, initial predicate
$$I(pc, x, y, z) \;\equiv\; (pc = 0 \land x = 0 \land y = 0 \land z = 1),$$
and three deterministic guarded actions (with $F = \mathit{true}$):
$$\begin{aligned}
a_1 &: (pc = 0 \land z \ge 0) \;\hookrightarrow\; (x, y, z) := (x + 1,\; y + 2,\; z + 2x - y + 1), \\
a_2 &: (pc = 0 \land z < 0) \;\hookrightarrow\; pc := 1, \\
a_3 &: (pc = 1) \;\hookrightarrow\; pc := 1.
\end{aligned}$$

Notice three elementary properties:
1. **Left-total and deterministic:** The guards of $a_1, a_2, a_3$ partition $\{0, 1\} \times \mathbb{Z}^3$, so every state has a unique enabled action and a unique successor (conforming strictly to NK00 §2.1 and §3).
2. **Simultaneous = sequential:** Because $2(x+1) - (y+2) = 2x - y$, executing `x := x + 1; y := y + 2; z := z + 2x - y + 1` sequentially produces the exact same transition as the simultaneous assignment $(x+1, y+2, z + 2x - y + 1)$.
3. **Invariant quantity:** Define $\delta(x, y) := 2x - y + 1$. Under $a_1$,
   $$\delta(x + 1, y + 2) = 2(x + 1) - (y + 2) + 1 = 2x - y + 1 = \delta(x, y).$$
   Thus after $j$ consecutive applications of $a_1$ from $(0, x, y, z)$, the state is $(0, x + j, y + 2j, z + j\delta(x, y))$ provided $z + r\delta(x, y) \ge 0$ for all $0 \le r < j$.

**Theorem (Refutation of NK00 Theorem 3).**
$M_3$ has a reachable bisimulation quotient of size $1$ (with $pc = 1$ unreachable from $I$), yet for **every** integer $K \ge 1$, the abstract program $\mathcal{A}_K$ produced by NK00 (and in fact **any** transition system over `oldPred_K` simulating $M_3$ per Theorem 1) is **not** bisimulation-equivalent to $M_3$ w.r.t. $AP = \{pc = 1\}$.

#### Proof

**Step 1: Reachable bisimulation quotient has size $1$.**
The unique initial state is $s_0 = (0, 0, 0, 1)$, where $\delta(0, 0) = 1$. By induction on $t \ge 0$, if $s_t = (0, t, 2t, t + 1)$, then $pc = 0$ and $z = t + 1 \ge 1 > 0$, so only $a_1$ is enabled and yields
$$s_{t+1} = (0, t + 1, 2t + 2, (t + 1) + 1) = (0, t + 1, 2(t + 1), (t + 1) + 1).$$
Hence the reachable state set is $\mathrm{Reach}(M_3) = \{(0, t, 2t, t + 1) : t \ge 0\}$, every reachable state has label $\emptyset$ ($pc = 1$ is false), and every reachable state has a unique successor in $\mathrm{Reach}(M_3)$. Therefore all reachable states are pairwise bisimilar, so the reachable bisimulation quotient has size $1$ (and $M_3$ never satisfies $pc = 1$ along any execution from $I$).

**Step 2: Exact closure of `oldPred_K` and `newPred_K`.**
For each integer $m \ge 1$, define the finite predicate family
$$\mathcal{F}_m := \{pc = 0,\; pc = 1,\; pc \ne 0,\; pc \ne 1\} \;\cup\; \Bigl\{x + c \bowtie b,\; y + 2c \bowtie b,\; z + c(2x - y + 1) \bowtie b \;:\; 0 \le c \le m - 1,\; b \in \{-1, 0, 1, 2\},\; \bowtie\, \in \{<, \le, =, \ge, >, \ne\}\Bigr\}.$$
(Including $b \in \{-1, 0, 1, 2\}$ and all six comparison operators makes $\mathcal{F}_m$ closed under negation, swapping LHS/RHS, splitting `$=$` into `$\ge \land \le$` and `$\ne$` into `$< \lor >$`, and integer $\pm 1$ strict/non-strict rewriting `$u < b \leftrightarrow u \le b - 1$`, `$u > b \leftrightarrow u \ge b + 1$` for atoms originally at $b \in \{0, 1\}$!)

We verify by induction on $K \ge 0$ that `oldPred_K ⊆ F_K` (taking $\mathcal{F}_0 := \emptyset$) and `newPred_K ⊆ F_{K+1}`:
- **Base case ($K = 0$):** $oldPred_0 = \emptyset = \mathcal{F}_0$. The atomic predicates of $AP$, $I$, and $T$ are $\{pc = 0, pc = 1, x = 0, y = 0, z = 1, z \ge 0, z < 0\}$, which all lie in $\mathcal{F}_1$ (with $c = 0$ and $b \in \{0, 1\}$). Thus $newPred_0 \subseteq \mathcal{F}_1$.
- **Inductive step ($K \to K + 1$):** Suppose $oldPred_K \subseteq \mathcal{F}_K$ and $newPred_K \subseteq \mathcal{F}_{K+1}$. Then $oldPred_{K+1} = oldPred_K \cup newPred_K \subseteq \mathcal{F}_{K+1}$. Consider any atom $P \in newPred_K \subseteq \mathcal{F}_{K+1}$ and any action $a \in \{a_1, a_2, a_3\}$:
  - For $a_1$: $wlp_{a_1}(P) \equiv (\neg g_{a_1} \lor P[(x, y, z) \leftarrow (x + 1, y + 2, z + 2x - y + 1)])$ (or just the substitution if $g_{a_1}$ is simplified to $\mathit{true}$ as in NK00 §3.1). The atoms of $g_{a_1}$ are in $\{pc = 0, z \ge 0\} \subseteq \mathcal{F}_1 \subseteq \mathcal{F}_{K+2}$. Applying the substitution to $P$:
    - $pc = 0, pc = 1, pc \ne 0, pc \ne 1$ are unchanged ($\in \mathcal{F}_1 \subseteq \mathcal{F}_{K+2}$).
    - $(x + c \bowtie b)[a_1] = (x + (c + 1) \bowtie b) \in \mathcal{F}_{K+2}$ (since $0 \le c + 1 \le K + 1$).
    - $(y + 2c \bowtie b)[a_1] = (y + 2(c + 1) \bowtie b) \in \mathcal{F}_{K+2}$.
    - $(z + c(2x - y + 1) \bowtie b)[a_1] = ((z + 2x - y + 1) + c(2(x + 1) - (y + 2) + 1) \bowtie b) = (z + (c + 1)(2x - y + 1) \bowtie b) \in \mathcal{F}_{K+2}$.
    No new atomic predicate outside $\mathcal{F}_{K+2}$ appears. All of NK00's `massage` rules (p. 8) produce no new atoms here: there are no `if-then-else` expressions, the three variables appear only on the LHS with $z$-coefficient $1$ (so $\gcd(2c, -c, 1) = 1$, no cancellation), and splitting `$=$`/`$\ne$` or flipping signs or applying integer $\pm 1$ strict/non-strict conversion to atoms originating from $b \in \{0, 1\}$ stays strictly inside $\mathcal{F}_{K+2}$ (since $b$ only shifts within $\{-1, 0, 1, 2\}$ when converting `$<$`/`$>$` at $b \in \{0, 1\}$ to `$\le$`/`$\ge$`, never chaining infinitely because `$u \le b-1$` is already non-strict and stays in $\{-1, 0, 1, 2\}$!).
    *(Explicit check: restrict the inductive invariant to `base` atoms with $b \in \{0, 1\}$, plus their single-step canonical conversions $u \le b - 1$ for $b \in \{0, 1\}$ giving $b' \in \{-1, 0\}$ and $u \ge b + 1$ for $b \in \{0, 1\}$ giving $b' \in \{1, 2\}$. Under $a_1$, the RHS $b'$ is invariant — only $c$ increments by $1$! Thus $b \in \{-1, 0, 1, 2\}$ is strictly preserved for all $K$!)*
  - For $a_2$: $a_2$ changes only $pc := 1$ and leaves $(x, y, z)$ unchanged. So $P[a_2]$ is a Boolean constant for $pc$-atoms and equals $P$ itself for $(x, y, z)$-atoms; atoms of $g_{a_2}$ are $\{pc = 0, z < 0\} \subseteq \mathcal{F}_1$. Thus all atoms lie in $\mathcal{F}_{K+1} \subseteq \mathcal{F}_{K+2}$.
  - For $a_3$: $a_3$ is the identity on all variables; atoms of $g_{a_3}$ are $\{pc = 1\} \subseteq \mathcal{F}_1$. Thus all atoms lie in $\mathcal{F}_{K+1} \subseteq \mathcal{F}_{K+2}$.
  Therefore $newPred_{K+1} \subseteq \mathcal{F}_{K+2}$, completing the induction.

*(Note: The invariant also holds verbatim if NK00 §4.1 retains the finite-domain control variable $pc$ unabstracted: then `oldPred_K` over data variables $\{x, y, z\}$ is a subset of $\mathcal{F}_K \setminus \{pc=0, pc=1, pc\ne 0, pc\ne 1\}$.)*

*(Note on avoiding semantically equivalent predicates: if an implementation drops any generated predicate semantically equivalent to an earlier one, `oldPred_K` can only shrink, remaining a subset of $\mathcal{F}_K$. Note also that no linear combination eliminating $z$ — e.g., $2x - y + 1 \ge 0$ — is ever produced by `wlp` substitution or any NK00 `massage` rule.)*

**Step 3: Indistinguishable pair $(s_{\mathrm{good}}, s_{\mathrm{bad}})$ for every $K \ge 1$.**
Fix any integer $K \ge 1$ and define:
$$s_{\mathrm{good}} := (0,\; K + 2,\; 2K + 4,\; K + 3), \qquad s_{\mathrm{bad}} := (0,\; K + 2,\; 2K + 6,\; K + 3).$$
1. **Agreement on all of $\mathcal{F}_{K+1}$ (hence on $oldPred_K \cup newPred_K$):**
   - Both states have $pc = 0$, so they agree on $\{pc = 0, pc = 1, pc \ne 0, pc \ne 1\}$.
   - Observe $\delta(s_{\mathrm{good}}) = 2(K + 2) - (2K + 4) + 1 = +1$ and $\delta(s_{\mathrm{bad}}) = 2(K + 2) - (2K + 6) + 1 = -1$.
   - For every integer $0 \le c \le K$:
     - At $s_{\mathrm{good}}$: $x + c = K + 2 + c \ge 3$, $y + 2c = 2K + 4 + 2c \ge 6$, $z + c\delta = K + 3 + c \ge 4$.
     - At $s_{\mathrm{bad}}$: $x + c = K + 2 + c \ge 3$, $y + 2c = 2K + 6 + 2c \ge 8$, $z + c\delta = K + 3 - c \ge 3$.
   - Since **every** LHS in $\mathcal{F}_{K+1}$ evaluates to an integer $\ge 3$ at **both** $s_{\mathrm{good}}$ and $s_{\mathrm{bad}}$, while every RHS satisfies $b \in \{-1, 0, 1, 2\}$ (so $b < 3$), every predicate in $\mathcal{F}_{K+1}$ with $\bowtie\, \in \{>, \ge, \ne\}$ is **true** at both states, and every predicate in $\mathcal{F}_{K+1}$ with $\bowtie\, \in \{<, \le, =\}$ is **false** at both states.
   - Hence $\alpha_K(s_{\mathrm{good}}) = \alpha_K(s_{\mathrm{bad}})$ (and in fact they even agree on all input predicates $newPred_K \subseteq \mathcal{F}_{K+1}$!).
2. **Spurious reachability of $pc = 1$ in $\mathcal{A}_K$:**
   - By Step 1, $s_0 \xrightarrow{a_1} s_1 \xrightarrow{a_1} \dots \xrightarrow{a_1} s_{K+2} = s_{\mathrm{good}}$ is a valid concrete execution of length $K + 2$.
   - From $s_{\mathrm{bad}}$, define $u_j := (0, K + 2 + j, 2K + 6 + 2j, K + 3 - j)$ for $0 \le j \le K + 4$. For $0 \le j \le K + 3$, $z = K + 3 - j \ge 0$, so $a_1$ is enabled and maps $u_j \to u_{j+1}$. At $j = K + 4$, $u_{K+4} = (0, 2K + 6, 4K + 14, -1)$ has $pc = 0$ and $z = -1 < 0$, so $a_2$ is enabled and maps $u_{K+4} \to u_{\mathrm{err}} := (1, 2K + 6, 4K + 14, -1)$, where $pc = 1$ holds.
   - Let $\mathcal{A}_K$ be **any** transition system over `oldPred_K` simulating $M_3$ w.r.t. $AP = \{pc = 1\}$ via the canonical simulation relation $R = \{(s, t) : s \in \uparrow t\}$ (Theorem 1, p. 9; we also verify directly for $T_{\mathcal{A}}^{\mathrm{int}}$ in the next paragraph). Writing $t_j := \alpha_K(s_j)$ and $w_j := \alpha_K(u_j)$:
     - $s_0 \in I \implies t_0 \in I_{\mathcal{A}_K}$, and $t_0 \to t_1 \to \dots \to t_{K+2} = \alpha_K(s_{\mathrm{good}})$ in $\mathcal{A}_K$.
     - Since $\alpha_K(s_{\mathrm{good}}) = \alpha_K(s_{\mathrm{bad}}) = w_0$, we have $t_{K+2} = w_0 \to w_1 \to \dots \to w_{K+4} \to \alpha_K(u_{\mathrm{err}})$ in $\mathcal{A}_K$.
     - Since $(pc = 1) \in AP \subseteq oldPred_K$ and $pc = 1$ holds at $u_{\mathrm{err}}$, the abstract state $\alpha_K(u_{\mathrm{err}})$ satisfies $pc = 1$.
   - *(Direct check for $T_{\mathcal{A}}^{\mathrm{int}}$:)* For any concrete step $s \xrightarrow{a} s'$, take $b = \alpha_K(s)$ and $c$ to be the valuation of $newPred_K$ at $s$. Then $\Phi_{\mathrm{int}}(b, c)$ holds (witnessed by $X = s$), $\overline{g_a}(b)$ holds (since $g_a(s)$ holds and $\mathrm{atoms}(g_a) \subseteq oldPred_K$), and for each $P_i \in oldPred_K$, $b'_i = wlp_a(P_i)(s) = P_i(s')$ (since $a$ is deterministic and $g_a(s)$ holds), giving $T_{\mathcal{A}}^{\mathrm{int}}(bc, \alpha_K(s')c')$. For $I_{\mathcal{A}}$, $\Psi(\alpha_K(s_0))$ holds (witnessed by $s_0$), so $t_0 \in I_{\mathcal{A}}$. (The same holds even for the literal printed $T_{\mathcal{A}}$ since $\Phi_{\mathrm{int}}(b, c) \Rightarrow \Phi(c)$.)
   - Consequently, $\mathcal{A}_K$ satisfies the $\mu$-calculus / CTL property $\mathrm{EF}(pc = 1)$ from $t_0$, whereas $M_3$ satisfies $\neg \mathrm{EF}(pc = 1)$ from $s_0$. By NK00 Theorem 0(2) (p. 4), $\mathcal{A}_K$ is **not** bisimulation-equivalent to $M_3$ w.r.t. $AP$. $\square$

*(Remark 1 — natural-number variant: Replacing $g_{a_1}$ by $pc = 0 \land z \ge 1 \land z + 2x + 1 \ge y$ and $g_{a_2}$ by $pc = 0 \land (z = 0 \lor z + 2x + 1 < y)$ keeps every state along both $s_t$ and $u_j$ strictly in $\mathbb{N}^3$. Because $z + 2x + 1 \ge y$ is equivalent to $z + (2x - y + 1) \ge 0$ ($c = 1, b = 0$), we have $newPred_0 \subseteq \mathcal{F}_2$ and $oldPred_K \cup newPred_K \subseteq \mathcal{F}_{K+2}$; taking $s_{\mathrm{good}} = (0, K + 3, 2K + 6, K + 4)$ and $s_{\mathrm{bad}} = (0, K + 3, 2K + 8, K + 4)$ gives agreement on all of $\mathcal{F}_{K+2}$ — every LHS is $\ge 3$ for $0 \le c \le K + 1$ — while $u_{K+4}$ reaches $z = 0$ and fires $a_2$ into $pc = 1$ in $K + 5$ steps!)*

*(Remark 2 — comparison with a 2-variable variant: The simpler 2-variable system $I \equiv (pc = 0 \land x = 0 \land y = 0)$, $a_1: (pc = 0 \land y \ge 0) \hookrightarrow (x, y) := (x + 1, y + x)$, $a_2: (pc = 0 \land y < 0) \hookrightarrow pc := 1$, $a_3: (pc = 1) \hookrightarrow pc := 1$ requires negative $x$ in the unreachable region to reach $pc = 1$, which is separated from reachable states $x \ge 0$ by $x \ge 0$ once `$x = 0$` is split into `$x \ge 0 \land x \le 0$`. Our 3-variable $M_3$ avoids that separation completely and survives full `=`/`≠` splitting, sign/gcd normalization, and $\pm 1$ integer rewriting.)*

*(Remark 3 — exact diagnosis of the bug in NK00's Proof Sketch, p. 10: The proof sketch claims that "[BFH90, LY92]" compute the finite *reachable* bisimulation quotient $\Pi_{\mathrm{reach}}$ by iterated `wlp` computations. In fact, symbolic partition refinement computes the **total** (all-states) bisimulation quotient $\Pi_{\mathrm{tot}}$ on $S$. Restricting to $\mathrm{Reach}(I)$ cannot be achieved by backward `wlp` without first expressing $\mathrm{Reach}(I)$ as a finite Boolean combination of `wlp`-generated atoms — which fails for $M_3$, where $\mathrm{Reach}(I) = \{(0, t, 2t, t + 1) : t \ge 0\}$ enforces $y = 2x$, orthogonal to every atom in $\bigcup_K \mathcal{F}_K$. When $M_3$ is viewed on all of $S$, the total quotient is infinite because states with $\delta = -1$ distinguish arbitrarily large countdowns $z$ to $pc = 1$.)*

---

## 4. Resolution of Q2

### 4.1 Sufficiency of Finite Total Quotient (Repaired NK00 Theorem 3)

**Theorem (Repaired Bisimulation Completeness).**
Let $\mathcal{C}$ be a bounded-nondeterminism, fairness-free concrete program (NK00 §3) with deterministic guarded actions $\{a : g_a \hookrightarrow U := e_a\}$, left-total transition relation $T = \bigvee_a T_a$, finite initial predicate set $newPred_0 = \mathrm{atoms}(AP, I, T)$, and intended abstract semantics $I_{\mathcal{A}}(b) = massage(I, C) \land \Psi(b)$ and $T_{\mathcal{A}}^{\mathrm{int}}(bc, b'c')$ with exact $\Phi_{\mathrm{int}}(b, c)$ (allowing `massage` rules that preserve semantics on $g_a$). If the **total** bisimulation quotient $\Pi_{\mathrm{tot}}$ of $\mathcal{C}$ on the entire state space $S$ w.r.t. $AP$ is finite of size $m = |\Pi_{\mathrm{tot}}|$, then there exists $K \le m$ (in fact $K \le m - |\Pi_0| + 1$, where $\Pi_0$ is the partition of $S$ induced by $AP$) such that $\mathcal{A}_K$ (with initial states $I_{\mathcal{A}}$) is bisimulation-equivalent to $\mathcal{C}$ w.r.t. $AP$.

#### Proof

Note that $S \ne \emptyset$ by NK00 Definition 2 (nonempty variable set with nonempty domains), so $m = |\Pi_{\mathrm{tot}}| \ge |\Pi_0| \ge 1$. If $I = \emptyset$, then $I_{\mathcal{A}} = \mathit{false}$ and $\mathcal{C}, \mathcal{A}_K$ are trivially bisimilar (empty initial set) for $K = \min(1, K_{\mathrm{term}}) \le m$ (where $K_{\mathrm{term}} = 0$ if $newPred_0 = \emptyset$). Assume $I \ne \emptyset$.

1. **Symbolic partition refinement terminates at $\Pi_{\mathrm{tot}}$ in $r \le m - |\Pi_0|$ steps.**
   Define partitions $\Pi_0, \Pi_1, \dots$ of $S$ by:
   - $\Pi_0$ groups states with identical valuations of $AP$.
   - Given $\Pi_j$, define $s \equiv_{j+1} u$ iff $s \equiv_j u$ and for every block $B' \in \Pi_j$,
     $$(\exists s' : T(s, s') \land s' \in B') \;\iff\; (\exists u' : T(u, u') \land u' \in B').$$
   By induction on $j \ge 0$, $\Pi_{\mathrm{tot}}$ refines $\Pi_j$ (notation $\Pi_{\mathrm{tot}} \preceq \Pi_j$): the base case holds since $\Pi_{\mathrm{tot}}$ preserves $AP$; for the step, if $s \approx_{\mathrm{tot}} u$ and $s \to s' \in B' \in \Pi_j$, then by bisimulation $\exists u'$ with $u \to u'$ and $s' \approx_{\mathrm{tot}} u'$, hence $u' \in B'$ since $\Pi_{\mathrm{tot}} \preceq \Pi_j$.
   Thus $1 \le |\Pi_0| \le |\Pi_1| \le \dots \le |\Pi_{\mathrm{tot}}| = m$. Consequently, there exists a least $r \le m - |\Pi_0|$ such that $\Pi_{r+1} = \Pi_r$. Then $\equiv_r$ is an equivalence relation preserving $AP$, and whenever $s \equiv_r u$ and $s \to s'$, $s$ satisfies $\exists s'' : T(s, s'') \land s'' \in [s']_{\Pi_r}$, so by $\Pi_{r+1} = \Pi_r$, $u$ has a successor $u' \in [s']_{\Pi_r}$. Hence $\equiv_r$ is a bisimulation on $S$ w.r.t. $AP$, so $\Pi_r \preceq \Pi_{\mathrm{tot}}$, yielding $\Pi_r = \Pi_{\mathrm{tot}}$.

2. **Every block of $\Pi_j$ is definable by a Boolean combination of atoms in $oldPred_{j+1}$ (or Step 2 terminates earlier with `newPred = ∅`).**
   Suppose Step 2 does not hit `newPred = ∅` before iteration $j + 1$. We prove by induction on $j \ge 0$ that each block $B \in \Pi_j$ is definable by a Boolean combination of atoms in $oldPred_{j+1}$:
   - *Base ($j = 0$):* Each block of $\Pi_0$ is a Boolean combination of $AP \subseteq newPred_0 = oldPred_1$.
   - *Step ($j \to j + 1$):* Assume every $B' \in \Pi_j$ is a Boolean combination $\beta_{B'}$ of atoms in $oldPred_{j+1}$. Since $T = \bigvee_a T_a$ and each $a$ is deterministic with guard $g_a$ and update $e_a$,
     $$(\exists s' : T(s, s') \land s' \in B') \;\iff\; \bigvee_a \bigl(g_a(s) \land \beta_{B'}[U \leftarrow e_a](s)\bigr) \;\iff\; \bigvee_a \bigl(g_a(s) \land \neg wlp_a(\neg \beta_{B'})(s)\bigr).$$
     Because $wlp_a$ distributes over $\land$ and $\lor$, and $wlp_a(\neg P) \equiv (\neg g_a \lor \neg P[U \leftarrow e_a])$, the formula $g_a \land \neg wlp_a(\neg \beta_{B'})$ is logically equivalent to $g_a \land \beta_{B'}[U \leftarrow e_a]$ (where each occurrence of $P[U \leftarrow e_a]$ is evaluated only under $g_a$, hence agrees with the `massage` output of $wlp_a(P)$ — even if `massage` simplifies $g_a$ to $\mathit{true}$ per §3.1 or rewrites an expression to a semantically equivalent Boolean combination of predicates already in $C$ or added to `freshPred`). Every atom of $P \in oldPred_{j+1}$ has its `wlp_a(P)` processed by the end of iteration $j + 1$, placing all resulting atoms in $oldPred_{j+1} \cup newPred_{j+1} = oldPred_{j+2}$ (and $\mathrm{atoms}(g_a) \subseteq newPred_0 \subseteq oldPred_{j+2}$). Hence every block of $\Pi_{j+1}$ is a Boolean combination of atoms in $oldPred_{j+2}$.

   Now take $K := \min(r + 1, K_{\mathrm{term}}) \le m - |\Pi_0| + 1 \le m$, where $K_{\mathrm{term}}$ is the iteration where `newPred` becomes empty (or $\infty$).
   - If $K = K_{\mathrm{term}}$ (`newPred_K = ∅`), then the proof below applies verbatim with $c$ empty (and recovers NK00 Theorem 2: every $s \in \uparrow t$ has the exact same post-state valuation under every action $a$).
   - Otherwise $K = r + 1$, so every block of $\Pi_{\mathrm{tot}} = \Pi_r$ is a Boolean combination of atoms in $oldPred_K$.

3. **Bisimulation between $\mathcal{C}$ and $\mathcal{A}_K$.**
   Let $S_{\mathcal{A}} := \{t : \uparrow t \ne \emptyset\}$ be the non-empty abstract states (note $I_{\mathcal{A}} \subseteq S_{\mathcal{A}}$ by $\Psi$, and every $T_{\mathcal{A}}^{\mathrm{int}}$-successor of a state lies in $S_{\mathcal{A}}$ because $\Phi_{\mathrm{int}}(b, c)$ provides a witness $u \in \uparrow t$ whose $a$-successor $u'$ lies in $\uparrow t'$). Since every block $C \in \Pi_{\mathrm{tot}}$ is a Boolean combination of atoms in $oldPred_K$, each $t \in S_{\mathcal{A}}$ has $\uparrow t$ contained in a **unique** block $C(t) \in \Pi_{\mathrm{tot}}$. Define $R \subseteq S \times S_{\mathcal{A}}$ by
   $$s \, R \, t \;\iff\; [s]_{\Pi_{\mathrm{tot}}} = C(t),$$
   and set $B := R \cup R^{-1}$. We check all bisimulation conditions:
   - *Initial states:* For $s_0 \in I$, $t_0 = \alpha_K(s_0)$ satisfies $I_{\mathcal{A}}(t_0)$ (since $s_0$ witnesses $\Psi(t_0)$ and $I(s_0)$ holds) and $s_0 \in \uparrow t_0$, so $s_0 R t_0$. Conversely, for $t_0 \in I_{\mathcal{A}}$, $\Psi(t_0)$ yields $s_0 \in I \cap \uparrow t_0$, so $s_0 R t_0$.
   - *Label preservation:* If $s R t$, choose any $u \in \uparrow t$. Then $s \approx_{\mathrm{tot}} u$, so $L_{\mathcal{C}}(s) = L_{\mathcal{C}}(u) = L_{\mathcal{A}}(t)$ (since $AP \subseteq oldPred_K$).
   - *Forward step ($\mathcal{C} \to \mathcal{A}_K$):* Suppose $s R t$ and $s \to s'$. Choose $u \in \uparrow t$. Since $u \in C(t) = [s]_{\Pi_{\mathrm{tot}}}$, there exist $u' \in [s']_{\Pi_{\mathrm{tot}}}$ and an action $a$ such that $u \xrightarrow{a} u'$. Set $c$ to the valuation of $newPred_K$ at $u$, and $t' := \alpha_K(u') \in S_{\mathcal{A}}$. Then $\Phi_{\mathrm{int}}(t, c)$ holds (witnessed by $u$), $\overline{g_a}(t)$ holds (since $g_a(u)$ holds and $\mathrm{atoms}(g_a) \subseteq oldPred_K$), and for each $P_i \in oldPred_K$, $t'_i = P_i(u') = wlp_a(P_i)(u) = massage(wlp_a(P_i), C)(t, c)$ (since $a$ is deterministic and $g_a(u)$ holds). Thus $T_{\mathcal{A}}^{\mathrm{int}}(tc, t'c')$ holds (for any $c'$), and $[s']_{\Pi_{\mathrm{tot}}} = [u']_{\Pi_{\mathrm{tot}}} = C(t')$, so $s' R t'$.
   - *Backward step ($\mathcal{A}_K \to \mathcal{C}$):* Suppose $s R t$ and $T_{\mathcal{A}}^{\mathrm{int}}(tc, t'c')$ via action $a$. By $\Phi_{\mathrm{int}}(t, c)$, there exists $u \in \uparrow t$ matching $c$ on $newPred_K$. Since $\overline{g_a}(t)$ holds, $g_a(u)$ holds; by determinism and left-totality of $a$ on $g_a$, there exists a unique $u'$ with $u \xrightarrow{a} u'$, and for every $P_i \in oldPred_K$, $P_i(u') = wlp_a(P_i)(u) = massage(wlp_a(P_i), C)(t, c) = t'_i$. Thus $u' \in \uparrow t'$ and $C(t') = [u']_{\Pi_{\mathrm{tot}}}$. Since $s \approx_{\mathrm{tot}} u$ and $u \to u'$, there exists $s'$ with $s \to s'$ and $[s']_{\Pi_{\mathrm{tot}}} = [u']_{\Pi_{\mathrm{tot}}} = C(t')$, so $s' R t'$.
   - *(Left-totality of $\mathcal{A}_K$ on $S_{\mathcal{A}}$ follows from the forward step applied to any $u \in \uparrow t$ and left-totality of $\mathcal{C}$.)*

   Therefore $B$ is a bisimulation between $\mathcal{C}$ and $\mathcal{A}_K$ w.r.t. $AP$. $\square$

### 4.2 Necessity Analysis (Instance-wise, Class-wise, and Unbounded Termination)

1. **Instance-wise necessity: NO.** PPV07 Figure 4 has infinitely many unreachable bisimulation classes (for $x = -1, y = k \ge 0$, the exact distance to $pc = 1$ is $k + 2$, pairwise distinct for all $k \ge 0$), yet by Proposition 1(1), NK00 produces a 1-state bisimilar abstraction at $K = 1$.
2. **Class-wise necessity: YES.** As proved in Section 3.2, $M_3$ has finite reachable bisimulation quotient ($|\Pi_{\mathrm{reach}}| = 1$) and infinite unreachable quotient, and NK00 fails for every finite $K \ge 1$. Thus finiteness of both the reachable and unreachable quotients (equivalently, finiteness of the total quotient) cannot be dropped from Theorem 3.
3. **Unbounded termination (`newPred = ∅`): not guaranteed even for finite total quotient.** Consider $pc \in \{0, 1\}$, $x \in \mathbb{Z}$, $AP = \{pc = 0\}$, $I \equiv (pc = 0 \land x = 0)$, and left-total deterministic actions:
   $$\begin{aligned}
   a_1 &: (pc = 0 \land x \ge 0) \;\hookrightarrow\; x := x - 1, \\
   a_2 &: (pc = 0 \land x < 0) \;\hookrightarrow\; x := x, \\
   a_3 &: (pc = 1) \;\hookrightarrow\; pc := 1.
   \end{aligned}$$
   Its total bisimulation quotient has size $2$ (blocks $\{pc = 0\}$ and $\{pc = 1\}$, each self-looping with distinct $AP$ labels), so repaired Theorem 3 succeeds at $K = 1$. Yet iterating `wlp_{a_1}` on $x \ge 0 \in newPred_0$ produces the infinite chain $x - k \ge 0$ ($k \ge 0$), which are pairwise semantically inequivalent **even restricted to the guard region $g_{a_1} \equiv (pc = 0 \land x \ge 0)$** (at $pc = 0, x = k \ge 0$, $g_{a_1}$ holds, $x - k \ge 0$ is true, and $x - (k + 1) \ge 0$ is false), so `newPred` is never empty for any finite $K$ under either literal §2.4 `wlp` (even with full semantic simplification modulo $g_{a_1}$) or §3.1 guard-`true` simplification.

---

## 5. Scope, Non-Claims, and Verification Summary

- **Primary sources verified:** PPV07 VoR (`arXiv:cs/0701140v2`, `lmcsCAV05.tex`, `doi:10.2168/LMCS-3(1:5)2007`); NK00 author-hosted *CAV 2000* PDF (`nk2000.pdf`, 15 pp., SHA-256 `e79b47012bef54cb2b9bb46f360f56a897179b66234ad604bd485ec499e4c5be`). The paywalled Springer LNCS 1855 version of record (`doi:10.1007/10722167_33`) was not downloaded; its pagination/statements match the author's copy and PPV07's citations.
- **Scope boundaries / non-claims:**
  - Repaired Theorem 3 is proved for NK00 §3's class (bounded nondeterminism, deterministic guarded commands, left-total transition relation, $F = \mathit{true}$, exact $\Psi(b)$ and $\Phi_{\mathrm{int}}(b, c)$, finite `newPred_0 ⊇ atoms(AP, I, T)`). We do **not** treat fairness conditions or unbounded nondeterminism (`[Y]`, where $\forall Y$ does not distribute over $\lor$).
  - We assume `massage` performs syntactic simplification (NK00 p. 8), possibly combined with `$=`/`$\ne$` splitting, sign/gcd normalization, strict/non-strict integer rewriting, guard-`true` simplification, and semantic-equivalence deduplication. We do **not** claim $M_3$ defeats arbitrary external invariant-synthesis or Craig-interpolation/QE-based predicate discovery methods outside NK00's syntactic `wlp` + `massage` framework (indeed, supplying the inductive invariant $y = 2x$ solves $M_3$ immediately).
  - Not externally peer-reviewed; not formalized in Lean 4 / Coq / Isabelle.
- **Companion executable check (`verify.py`):** Pure-integer Python script (stdlib `ast, sys` only, zero floats, AST self-audited) verifying: (1) PPV07 Fig. 4 at $K = 1$ under $\Phi_{\mathrm{int}}$ (unique $t_0$ with $\uparrow t_0 = \{(0,0,0)\}$ over $[-6,6]^2$, unique self-loop) vs failure under literal $\Phi(c)$ (concrete witness $(0, -1, K-1)$ for $K = 1..10$), plus WP chain $y + kx \ge 0$ and pairwise distinct unreachable distances $k + 2$; (2) $M_3$ counterexample for all $K = 1..20$: `sim == seq`, $\delta = 2x - y + 1$ invariance on $[-5,5]^3$, left-totality/determinism, symbolic BFS closure proving `oldPred_K ⊆ F_K` and `newPred_K ⊆ F_{K+1}` (with negation, `$=`/`$\ne$` splitting, sign flip, and $\pm 1$ integer rewriting), exact equality of every atom in $\mathcal{F}_{K+1}$ on $s_{\mathrm{good}}$ and $s_{\mathrm{bad}}$, concrete reachability of $s_{\mathrm{good}}$ in $K+2$ steps from $s_0$, and concrete reachability of $pc = 1$ from $s_{\mathrm{bad}}$ in $K+5$ steps; (3) the $\mathbb{N}^3$ variant of $M_3$ for $K = 1..10$; (4) Q2 `newPred ≠ ∅` witness with $|\Pi_{\mathrm{tot}}| = 2$ and $x - k \ge 0$ ($k = 0..19$, separated at $x = i \ge 0$ inside guard $g_{a_1}$).
