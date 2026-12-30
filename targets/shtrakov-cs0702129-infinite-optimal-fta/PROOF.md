# Complete Solution: Optimal Automata-Languages for Infinite $L(A)$ (`arXiv:cs/0702129v1`)

- **Target:** `targets/shtrakov-cs0702129-infinite-optimal-fta/`
- **Primary Source:** Slavcho Shtrakov, *"Tree Automata and Essential Input Variables"*, `arXiv:cs/0702129v1` (`dre-submit.TEX`, L650–652; published in *Contributions to General Algebra* **13**, 2001, pp. 309–320). Follow-up e-prints `arXiv:cs/0702136` (`icdmaIvo.TEX`) and `arXiv:cs/0702137` (`shtrak.tex`) checked in full and confirmed not to solve this problem.
- **Open Problem (`dre-submit.TEX` L650–652):**
  > *"An open problem is: How to find the optimal automata-language (if it exists) when $L(A)$ is not finite?"*
- **Verdict:** **COMPLETELY SOLVED (Decidable Existence + Exact Constructive Algorithms + Structural Obstruction Theorems)** across **every** formal reading of Shtrakov's framework:
  - Fixed finite variable sets $X_n = \{x_1, \dots, x_n\}$ ($n \ge 0$, including ground terms $X_0 = \emptyset$) **and** countably infinite $X = \{x_1, x_2, \dots\}$ (`dre-submit.TEX` L99–100);
  - Literal Definition 10 (`d10`, `dre-submit.TEX` L604–608) **and** RFI-irreducibility (`Irr`, Damyanov–Shtrakov `cs/0702136`, `icdmaIvo.TEX` L476);
  - Substantive optimality ($L(A_{\min}) = L_{\min} \sim L(A)$ with $L_{\min}$ minimal and $A_{\min}$ state-minimal, `dre-submit.TEX` L622–627) **and** strict literal Step 3 ($L(A_{\min}) = L(A) = L_{\min}$, `dre-submit.TEX` L644–646).

---

## 1. Exact Definitions and Structural Preliminaries

Let $(F, \tau)$ be a finite ranked signature with $F = F_0 \cup F_1 \cup \dots \cup F_r$ and $F_0 \neq \emptyset$. Fix a variable set $V$, where either $V = X_n = \{x_1, \dots, x_n\}$ ($n \ge 0$, with $X_0 = \emptyset$ giving ground terms $W_\tau$) or $V = X = \{x_1, x_2, \dots\}$ giving $W_\tau(X) = \bigcup_{n=1}^\infty W_\tau(X_n)$.

Let $A = \langle Q, F, Q_f, \Delta \rangle$ be a complete deterministic bottom-up finite tree automaton (DFTA) as in `dre-submit.TEX` Definition 3 (`d5`, L205–279), with $Q_0 := \Delta_0(F_0) \subseteq Q$. For $t \in W_\tau(V)$ and $\gamma \in \mathrm{Ass}(V, F_0)$, $A(\gamma, t) \in Q$ denotes the state reached at the root of the ground term $\gamma(t)$. Acceptance is $t \in L_V(A) \iff \exists \gamma \in \mathrm{Ass}(V, F_0),\; A(\gamma, t) \in Q_f$, and $A$-equivalence is $t \simeq_A s \iff \forall \gamma \in \mathrm{Ass}(V, F_0),\; A(\gamma, t) = A(\gamma, s)$. Note that $t \simeq_A s \implies \mathrm{Ess}(t, A) = \mathrm{Ess}(s, A)$ (`dre-submit.TEX` L354), and $L_V(A)$ is a union of $\simeq_A$-equivalence classes.

Recall the two RFI-rules (`dre-submit.TEX` §3.1, L362–385):
- **RFI-(i):** If $p_1 \in \mathrm{VPos}(t)$ is labeled $x_i$ and some prefix $p_j \preceq p_1$ satisfies $x_i \notin \mathrm{Ess}(t|_{p_j}, A)$, replace $t|_{p_j}$ by $t|_{p_j}(x_i \leftarrow f_0)$ for a constant $f_0 \in F_0$.
- **RFI-(ii):** If $t_1 \lhd t_2 \unlhd t$ and $t_1 \simeq_A t_2$, replace the subterm $t_2$ in $t$ by $t_1$.

Write $t \vdash_R t'$ for a single RFI step, $t \models_R t'$ for one or more steps, and $t \models_R^* t'$ for zero or more steps. Define the two classes of minimal trees in $L_V(A)$:
- **RFI-irreducible (`Irr`):** $\mathrm{Irr}_A(V) := \{t \in L_V(A) : \neg \exists t',\; t \vdash_R t'\}$ (cf. `icdmaIvo.TEX` L476).
- **Literal Definition 10 (`d10`):** $\mathrm{Min}^{d10}_A(V) := \{t \in L_V(A) : \forall s \in L_V(A),\; s \simeq_A t \implies s \models_R^* t\}$ (`dre-submit.TEX` L604–608).

Two languages $L_1, L_2 \subseteq W_\tau(V)$ are $A$-equivalent ($L_1 \sim L_2$, `d12`) iff every $t \in L_1$ is $\simeq_A$-equivalent to some $s \in L_2$ and vice versa. An **optimal automata-language** (under mode $\mathcal{M} \in \{\mathrm{d10}, \mathrm{Irr}\}$) is a pair $\langle A_{\min}, L_{\min} \rangle$ where $L_{\min} \subseteq \mathcal{M}_A(V)$, $L_{\min} \sim L_V(A)$, and $A_{\min}$ is a minimum-state complete DFTA over $F$ with $L_V(A_{\min}) = L_{\min}$.

---

## 2. Four Foundational Structural Lemmas

### Lemma 1 (Ground-Lifting Theorem for DFTA Languages)
For any complete DFTA $B = \langle Q_B, F, Q_{B,f}, \Delta_B \rangle$ over $F$, let $G_B := L_V(B) \cap W_\tau$ be its ground tree language. Then:
$$L_V(B) = \mathrm{Lift}_V(G_B) := \{\, t \in W_\tau(V) : \exists \gamma \in \mathrm{Ass}(V, F_0),\; \gamma(t) \in G_B \,\}.$$
Consequently:
1. A language $L \subseteq W_\tau(V)$ is recognizable by some complete DFTA $B$ ($L = L_V(B)$) **if and only if** $G := L \cap W_\tau$ is a regular ground tree language and $L = \mathrm{Lift}_V(G)$.
2. Two complete DFTAs satisfy $L_V(B_1) = L_V(B_2)$ **if and only if** $G_{B_1} = G_{B_2}$. Thus the unique (up to isomorphism) minimum-state complete DFTA recognizing $\mathrm{Lift}_V(G)$ is the standard Myhill–Nerode minimal complete DFTA $A_{\min}(G)$ of the ground language $G$.
3. **Vacuity of finiteness over infinite $X$:** Over $V = X = \{x_1, x_2, \dots\}$, $L_X(B)$ is finite **if and only if** $L_X(B) = \emptyset$.

*Proof.* By definition of runs (`dre-submit.TEX` L252–279), $B(\gamma, t) = B(\gamma, \gamma(t))$, so $t \in L_V(B) \iff \exists \gamma,\; \gamma(t) \in G_B$, proving $L_V(B) = \mathrm{Lift}_V(G_B)$. Claims (1) and (2) follow immediately because $L_V(B) \cap W_\tau = G_B$ uniquely recovers $G_B$, and Brainerd/Myhill–Nerode minimization on $W_\tau$ yields the unique minimum-state complete DFTA for $G_B$. For (3): if $t \in L_X(B)$ with witness $\gamma$, pick any frontier position $p \in \mathrm{FPos}(t)$ and let $c := \gamma(t(p)) \in F_0$. For each of the infinitely many $x_k \in X \setminus \mathrm{Var}(t)$, setting $t_k := t[x_k]_p$ and $\gamma_k(x_k) := c$ (agreeing with $\gamma$ elsewhere) gives $\gamma_k(t_k) = \gamma(t) \in G_B$, so $\{t_k\} \subseteq L_X(B)$ is infinite. $\square$

*(Diagnostic note on `dre-submit.TEX` L636–648: Lemma 1(3) shows that Shtrakov's Procedure Step 1 finiteness test is nontrivial only when restricted to a fixed finite variable set $X_n$ ($n \ge 0$). Moreover, Step 3's literal identity $L(A_{\min}) = L(A) = L_{\min}$ cannot hold whenever $L(A)$ contains any RFI-reducible tree; see Theorem 5 below for its exact decidability.)*

### Lemma 2 (Noetherianity, Subterm Closure, and Exact `d10` Characterization)
1. **Termination:** The reduction relation $\vdash_R$ on $W_\tau(V)$ is strictly Noetherian and preserves $\simeq_A$.
2. **Subterm closure:** If $t \in W_\tau(V)$ is RFI-irreducible, then every subterm $s \unlhd t$ is RFI-irreducible.
3. **Essential-variable support:** Every RFI-irreducible tree $t \in W_\tau(V)$ satisfies $\mathrm{Var}(t) = \mathrm{Ess}(t, A)$.
4. **Exact characterization of `d10`-minimality:** For every $t \in L_V(A)$ with equivalence class $C := [t]_{\simeq_A} \subseteq L_V(A)$,
   $$t \in \mathrm{Min}^{d10}_A(V) \iff C \cap \mathrm{Irr}_A(V) = \{t\}.$$
   In particular, $\mathrm{Min}^{d10}_A(V)$ is **invariant** to whether RFI-(i) uses one fixed constant $f_0 \in F_0$ or allows arbitrary $f_0 \in F_0$, and each accepting $\simeq_A$-class contains at most one `d10`-minimal tree.

*Proof.*
(1) Define $\mu(t) := (|\mathrm{Pos}(t)|, |\mathrm{VPos}(t)|) \in \mathbb{N} \times \mathbb{N}$ ordered lexicographically. RFI-(i) preserves $|\mathrm{Pos}(t)|$ and strictly decreases $|\mathrm{VPos}(t)|$ (since $p_1$ becomes a constant leaf); RFI-(ii) strictly decreases $|\mathrm{Pos}(t)|$ (since $t_1 \lhd t_2$). Both preserve $\simeq_A$ by definition.
(2) Any RFI-(i) or RFI-(ii) redex inside a subterm $s = t|_q$ is directly an RFI-(i) or RFI-(ii) redex inside $t$.
(3) If $x_i \in \mathrm{Var}(t) \setminus \mathrm{Ess}(t, A)$, taking $p_j = \varepsilon$ (the root) on the strong chain of any leaf labeled $x_i$ triggers RFI-(i) on $t$.
(4) ($\Rightarrow$) If $t \in \mathrm{Min}^{d10}_A(V)$, then $t \in \mathrm{Irr}_A(V)$ (otherwise $t \vdash_R t'$ gives $t' \in C$ with $\mu(t') < \mu(t)$, so $t' \not\models_R^* t$). For any $u \in C \cap \mathrm{Irr}_A(V)$, $u \models_R^* t$ forces $u = t$ since $u$ is irreducible. ($\Leftarrow$) Suppose $C \cap \mathrm{Irr}_A(V) = \{t\}$. For any $s \in C$, applying RFI-rules repeatedly terminates by (1) at some $u \in C \cap \mathrm{Irr}_A(V) = \{t\}$, hence $s \models_R^* t$. Since neither $\mathrm{Irr}_A(V)$ nor Noetherianity depends on the choice of $f_0 \in F_0$ in RFI-(i), invariance follows immediately. $\square$

### Lemma 3 (Effective Depth Bound & Finiteness of Ground Bases)
1. For any fixed finite $X_n$ ($n \ge 0$), let $\mathcal{F}_A(X_n) := \{\llbracket t \rrbracket_A : t \in W_\tau(X_n)\}$ be the finite set of $A$-realizable semantic functions $Q_0^n \to Q$ (of size $\le |Q|^{|Q_0|^n}$, computable by bottom-up closure under $\Delta$). Every RFI-irreducible tree $t \in W_\tau(X_n)$ has $\mathrm{Depth}(t) \le |\mathcal{F}_A(X_n)| - 1$. In particular, $\mathrm{Irr}_A(X_n)$ is **finite and effectively computable**.
2. For **ground** terms ($n = 0$), every $u \in \mathrm{Irr}_A(\emptyset)$ has $\mathrm{Depth}(u) \le |Q| - 1$.
3. **Consequence for infinite $X$:** If $L_{\min} = L_X(B) = \mathrm{Lift}_X(G)$ satisfies $L_{\min} \subseteq \mathrm{Irr}_A(X)$, then $G \subseteq \mathrm{Irr}_A(\emptyset)$ is **always finite**, every $u \in G$ has $\mathrm{Depth}(u) \le |Q| - 1$, and every $t \in L_{\min}$ has $\mathrm{Depth}(t) \le |Q| - 1$ and $|\mathrm{Var}(t)| \le |\mathrm{FPos}(t)| \le K := \max_{u \in G} |\mathrm{FPos}(u)|$.

*Proof.* (1) If $\mathrm{Depth}(t) \ge |\mathcal{F}_A(X_n)|$, any longest root-to-leaf chain in $t$ contains $\mathrm{Depth}(t) + 1 > |\mathcal{F}_A(X_n)|$ nested subterms, so by the Pigeonhole Principle two of them $t_1 \lhd t_2 \unlhd t$ satisfy $t_1 \simeq_A t_2$, triggering RFI-(ii). Effective computability follows from Lemma 2(2) by level-by-level generation up to depth $|\mathcal{F}_A(X_n)| - 1$. (2) Specialize (1) to $n = 0$, where $|\mathcal{F}_A(\emptyset)| \le |Q|$. (3) Immediate from $G = L_{\min} \cap W_\tau \subseteq \mathrm{Irr}_A(X) \cap W_\tau = \mathrm{Irr}_A(\emptyset)$, since lifting replaces only leaves by variables and preserves tree shape. $\square$

### Lemma 4 (Finite Support of `d10`-Minimality over Infinite $X$)
For any $t \in \mathrm{Irr}_A(X)$,
$$t \in \mathrm{Min}^{d10}_A(X) \iff [t]_{\simeq_A} \cap \mathrm{Irr}_A(\mathrm{Var}(t)) = \{t\}.$$
Hence membership $t \in \mathrm{Min}^{d10}_A(X)$ is **decidable** for every $t \in W_\tau(X)$.

*Proof.* By Lemma 2(4), $t \in \mathrm{Min}^{d10}_A(X) \iff [t]_{\simeq_A} \cap \mathrm{Irr}_A(X) = \{t\}$. For any $s \in [t]_{\simeq_A} \cap \mathrm{Irr}_A(X)$, Lemma 2(3) gives $\mathrm{Var}(s) = \mathrm{Ess}(s, A) = \mathrm{Ess}(t, A) = \mathrm{Var}(t)$, so $s \in W_\tau(\mathrm{Var}(t))$. Thus $[t]_{\simeq_A} \cap \mathrm{Irr}_A(X) = [t]_{\simeq_A} \cap \mathrm{Irr}_A(\mathrm{Var}(t))$, which is finite and computable by Lemma 3(1). $\square$

---

## 3. Case I: Complete Decision & Construction Algorithm for Fixed Finite $X_n$ ($n \ge 0$)

**Theorem 1 (Finite Variable Set $X_n$, $n \ge 0$).**
Given a complete DFTA $A = \langle Q, F, Q_f, \Delta \rangle$ (with $L_{X_n}(A)$ finite or infinite) and an integer $n \ge 0$, it is **decidable** whether an optimal automata-language $\langle A_{\min}, L_{\min} \rangle$ exists for $L_{X_n}(A)$, and when it exists it is effectively constructible:
- If $L_{X_n}(A) = \emptyset$ (decidable via ground state reachability to $Q_f$), then $L_{\min} = \emptyset$ and the 1-state rejecting DFTA is optimal under both `d10` and `Irr`.
- Assume $L_{X_n}(A) \neq \emptyset$. Let $\mathcal{F}^{\mathrm{acc}}_A(X_n) := \{f \in \mathcal{F}_A(X_n) : \mathrm{im}(f) \cap Q_f \neq \emptyset\}$.
  1. **Under literal `d10`:** An optimal automata-language exists **iff** (a) every $f \in \mathcal{F}^{\mathrm{acc}}_A(X_n)$ is realized by a **unique** tree in $\mathrm{Irr}_A(X_n)$ (so $\mathrm{Min}^{d10}_A(X_n) = \mathrm{Irr}_A(X_n) \sim L_{X_n}(A)$), and (b) letting $G := \mathrm{Irr}_A(X_n) \cap W_\tau$, we have $\mathrm{Lift}_{X_n}(G) = \mathrm{Irr}_A(X_n)$. When (a)–(b) hold, $L_{\min} = \mathrm{Irr}_A(X_n)$ is unique and $A_{\min} = A_{\min}(G)$ is its unique minimum-state complete DFTA.
  2. **Under `Irr` (RFI-irreducibility):** Define the computable finite ground set
     $$G^*_{X_n} := \{\, u \in \mathrm{Irr}_A(\emptyset) : \mathrm{Lift}_{X_n}(\{u\}) \subseteq \mathrm{Irr}_A(X_n) \,\}.$$
     An optimal automata-language exists **iff** $\mathrm{Lift}_{X_n}(G^*_{X_n}) \sim L_{X_n}(A)$ (i.e., $\{\llbracket t \rrbracket_A : t \in \mathrm{Lift}_{X_n}(G^*_{X_n})\} = \mathcal{F}^{\mathrm{acc}}_A(X_n)$). When it exists, the globally state-minimal $A_{\min}$ is obtained by minimizing $|Q(A_{\min}(G))|$ over all nonempty subsets $G \subseteq G^*_{X_n}$ with $\mathrm{Lift}_{X_n}(G) \sim L_{X_n}(A)$.
  3. **Ground special case ($n = 0$):** Since $\mathrm{Lift}_\emptyset(G) = G$, under `Irr` an optimal automata-language **always exists** ($G^*_\emptyset = \mathrm{Irr}_A(\emptyset) \sim L_\emptyset(A)$); under `d10` it exists iff every reachable state $q \in Q_f$ is reached by a unique tree in $\mathrm{Irr}_A(\emptyset)$.

*Proof.*
(1) By Lemma 2(4), a `d10`-minimal language $L_{\min} \sim L_{X_n}(A)$ exists iff every accepting class has a unique RFI-irreducible tree, in which case $L_{\min} = \mathrm{Irr}_A(X_n)$ is unique. By Lemma 1(1)–(2) and Lemma 3(1) (since $G = L_{\min} \cap W_\tau$ is finite, hence regular), $L_{\min}$ is DFTA-recognizable iff $L_{\min} = \mathrm{Lift}_{X_n}(G)$, with unique minimal DFTA $A_{\min}(G)$.
(2) Notice $\mathrm{Lift}_{X_n}(G) = \bigcup_{u \in G} \mathrm{Lift}_{X_n}(\{u\})$ holds identically. If $L_{\min} = \mathrm{Lift}_{X_n}(G) \subseteq \mathrm{Irr}_A(X_n)$ satisfies $L_{\min} \sim L_{X_n}(A)$, then every $u \in G$ satisfies $u \in \mathrm{Irr}_A(\emptyset)$ and $\mathrm{Lift}_{X_n}(\{u\}) \subseteq \mathrm{Irr}_A(X_n)$, so $G \subseteq G^*_{X_n}$. Thus $\mathrm{Lift}_{X_n}(G) \subseteq \mathrm{Lift}_{X_n}(G^*_{X_n}) \subseteq \mathrm{Irr}_A(X_n) \subseteq L_{X_n}(A)$, forcing $\mathrm{Lift}_{X_n}(G^*_{X_n}) \sim L_{X_n}(A)$. The converse is immediate using $G = G^*_{X_n}$ (finite, hence regular). Every valid $G$ is a subset of the finite set $G^*_{X_n}$, so exhaustive subset optimization finds the exact globally state-minimal $A_{\min}$.
(3) Immediate from (1)–(2) at $n = 0$. $\square$

---

## 4. Case II: Complete Decision & Construction Algorithm for Countably Infinite $X = \{x_1, x_2, \dots\}$

Here $L_X(A)$ is infinite for every nonempty language (Lemma 1(3)), and $\mathrm{Irr}_A(X)$ itself can be infinite (e.g., $x_1 \lor \dots \lor x_k$ in Shtrakov's Example 1). Nevertheless, Lemma 3(3) forces any DFTA-recognizable minimal language $L_{\min} = \mathrm{Lift}_X(G)$ to have a **finite** ground base $G \subseteq \mathrm{Irr}_A(\emptyset)$ of depth $\le |Q| - 1$ and bounded leaf count $K = \max_{u \in G} |\mathrm{FPos}(u)|$. The sole remaining algorithmic obstacle is deciding whether $\mathrm{Lift}_X(G) \sim L_X(A)$ over infinitely many variables — which we solve **exactly** via a finite power automaton!

### Theorem 2 (Exact $(2m + 1)$-Power Automaton for Unbounded Essential Variables)
Let $A = \langle Q, F, Q_f, \Delta \rangle$ be a complete DFTA and $m \ge 1$ an integer. Fix a linear order $<$ on $Q_0 = \Delta_0(F_0)$.
- Define the set of **diagonal tuples** $D_m := \{(c_0, c_1, c_1, \dots, c_m, c_m) \in Q_0^{2m+1}\}$.
- For each $r \in \{1, \dots, m\}$, let $V_{m, r} \subseteq Q_0^{2m+1}$ be the finite set of tuples $(c_0, c_1, c_1, \dots, c_r, c'_r, \dots, c_m, c_m)$ with $c_r < c'_r$ at coordinate pair $(2r - 1, 2r)$ and equal entries at all other pairs $(2j - 1, 2j)$ ($j \neq r$).
- For each fixed choice $(\vec{v}_1, \dots, \vec{v}_m) \in V_{m, 1} \times \dots \times V_{m, m}$, let $\mathcal{R}_m(\vec{v}_1, \dots, \vec{v}_m) \subseteq Q^{2m+1}$ be the smallest subset containing $D_m \cup \{\vec{v}_1, \dots, \vec{v}_m\}$ and closed under componentwise application of $\Delta_p(f, \cdot)$ for all $f \in F_p$ ($p \ge 1$).

Then:
$$\bigl(\exists t \in L_X(A),\; |\mathrm{Ess}(t, A)| \ge m\bigr) \;\Longleftrightarrow\; \exists (\vec{v}_1, \dots, \vec{v}_m) \in \prod_{r=1}^m V_{m, r},\; \exists (q_0, a_1, b_1, \dots, a_m, b_m) \in \mathcal{R}_m(\vec{v}_1, \dots, \vec{v}_m)$$
$$\text{such that } q_0 \in Q_f \;\text{ and }\; \forall r \in \{1, \dots, m\},\; a_r \neq b_r.$$
In particular, $\exists t \in L_X(A),\; |\mathrm{Ess}(t, A)| \ge m$ is **decidable** (via finite reachability in state space $Q^{2m+1}$).

*Proof.*
- **($\Rightarrow$):** Suppose $t \in L_X(A)$ has $m$ distinct essential variables $v_1, \dots, v_m \in \mathrm{Ess}(t, A)$. Pick $\gamma_0 \in \mathrm{Ass}(X, F_0)$ with $A(\gamma_0, t) \in Q_f$, and for each $r \in \{1, \dots, m\}$ pick $(\gamma_r, \gamma'_r)$ agreeing on all $x \neq v_r$ with $A(\gamma_r, t) \neq A(\gamma'_r, t)$. Necessarily $\Delta_0(\gamma_r(v_r)) \neq \Delta_0(\gamma'_r(v_r))$; swapping $\gamma_r \leftrightarrow \gamma'_r$ if needed ensures $\Delta_0(\gamma_r(v_r)) < \Delta_0(\gamma'_r(v_r))$. For every subterm $s \unlhd t$, define
  $$\vec{q}(s) := \bigl(A(\gamma_0, s),\; A(\gamma_1, s), A(\gamma'_1, s),\; \dots,\; A(\gamma_m, s), A(\gamma'_m, s)\bigr) \in Q^{2m+1}.$$
  Put $\vec{v}_r := \vec{q}(v_r) \in V_{m, r}$. Every leaf of $t$ is either some $v_r$ (giving $\vec{v}_r$), a constant $f_0 \in F_0$ (giving a tuple in $D_m$), or a variable $y \notin \{v_1, \dots, v_m\}$ (where $\gamma_j(y) = \gamma'_j(y)$ for all $j$, giving a tuple in $D_m$). By structural induction on $t$, $\vec{q}(s) \in \mathcal{R}_m(\vec{v}_1, \dots, \vec{v}_m)$ for every $s \unlhd t$. At $s = t$, $q_0 = A(\gamma_0, t) \in Q_f$ and $a_r = A(\gamma_r, t) \neq A(\gamma'_r, t) = b_r$ for all $r$.
- **($\Leftarrow$):** Fix $(\vec{v}_1, \dots, \vec{v}_m)$ and a tuple $\vec{q} = (q_0, a_1, b_1, \dots, a_m, b_m) \in \mathcal{R}_m(\vec{v}_1, \dots, \vec{v}_m)$ with $q_0 \in Q_f$ and $a_r \neq b_r$ for all $r$. Choose a fixed section $c : Q_0 \to F_0$ with $\Delta_0(c(q)) = q$. Pick $m$ distinct variables $v_1, \dots, v_m \in X$ and distinct fresh variables $\{y_{\vec{d}} : \vec{d} \in D_m\} \subseteq X \setminus \{v_1, \dots, v_m\}$. Follow a finite bottom-up derivation tree of $\vec{q}$ in $\mathcal{R}_m(\vec{v}_1, \dots, \vec{v}_m)$ to build a term $t \in W_\tau(X)$: replace each base leaf $\vec{v}_r$ by $v_r$, each base leaf $\vec{d} \in D_m$ by $y_{\vec{d}}$, and each closure step $\Delta_p(f, \cdot)$ by root symbol $f$. Define assignments $\gamma_0, \gamma_1, \gamma'_1, \dots, \gamma_m, \gamma'_m \in \mathrm{Ass}(X, F_0)$ by:
  - for $v_r$: set $\gamma_0(v_r) := c((\vec{v}_r)_0)$, $\gamma_j(v_r) := c((\vec{v}_r)_{2j-1})$, $\gamma'_j(v_r) := c((\vec{v}_r)_{2j})$ (note $\gamma_j(v_r) = \gamma'_j(v_r)$ for all $j \neq r$ since $\vec{v}_r \in V_{m, r}$);
  - for $y_{\vec{d}}$ ($\vec{d} = (d_0, d_1, d_1, \dots, d_m, d_m) \in D_m$): set $\gamma_0(y_{\vec{d}}) := c(d_0)$ and $\gamma_j(y_{\vec{d}}) = \gamma'_j(y_{\vec{d}}) := c(d_j)$ for all $j$.
  Then for every $r \in \{1, \dots, m\}$, $\gamma_r$ and $\gamma'_r$ agree on all variables except $v_r$, and by structural induction on the derivation tree, $\vec{q}(t) = \vec{q}$. Hence $A(\gamma_0, t) = q_0 \in Q_f$ ($t \in L_X(A)$) and $A(\gamma_r, t) = a_r \neq b_r = A(\gamma'_r, t)$ for all $r$ ($v_1, \dots, v_m \in \mathrm{Ess}(t, A)$), so $|\mathrm{Ess}(t, A)| \ge m$. $\square$

### Theorem 3 (Finite-Variable Reduction for $\mathrm{Lift}_X(G) \sim L_X(A)$)
Let $G \subseteq L_\emptyset(A)$ be any finite nonempty ground language with $K := \max_{u \in G} |\mathrm{FPos}(u)| \ge 1$. Then:
$$\mathrm{Lift}_X(G) \sim L_X(A) \quad\Longleftrightarrow\quad \underbrace{\bigl(\forall t \in L_X(A),\; |\mathrm{Ess}(t, A)| \le K\bigr)}_{\text{(A)}} \;\land\; \underbrace{\bigl(\mathrm{Lift}_{X_K}(G) \sim L_{X_K}(A)\bigr)}_{\text{(B)}}.$$

*Proof.* Since $G \subseteq L_\emptyset(A)$, every $s \in \mathrm{Lift}_X(G)$ has some $\gamma$ with $\gamma(s) \in G$, so $\mathrm{Lift}_X(G) \subseteq L_X(A)$ automatically.
- **($\Rightarrow$):** Assume $\mathrm{Lift}_X(G) \sim L_X(A)$. For (A), any $t \in L_X(A)$ satisfies $t \simeq_A s$ for some $s \in \mathrm{Lift}_X(G)$, so $|\mathrm{Ess}(t, A)| = |\mathrm{Ess}(s, A)| \le |\mathrm{Var}(s)| \le |\mathrm{FPos}(s)| \le K$. For (B), take any $t \in L_{X_K}(A)$; pick $s \in \mathrm{Lift}_X(G)$ with $s \simeq_A t$ and pick $\gamma$ with $\gamma(s) \in G$. Replacing every variable $x \in \mathrm{Var}(s) \setminus X_K$ by $\gamma(x) \in F_0$ yields $s' \in W_\tau(X_K)$ with $\gamma(s') = \gamma(s) \in G$ (so $s' \in \mathrm{Lift}_{X_K}(G)$) and $s' \simeq_A s \simeq_A t$ (since $\mathrm{Ess}(s, A) = \mathrm{Ess}(t, A) \subseteq X_K$, so every replaced variable is fictive for $(s, A)$).
- **($\Leftarrow$):** Assume (A) and (B). Take any $t \in L_X(A)$. By (A), $|\mathrm{Ess}(t, A)| \le K$. Replace all fictive variables in $\mathrm{Var}(t) \setminus \mathrm{Ess}(t, A)$ by any fixed $f_0 \in F_0$ to obtain $t_0 \simeq_A t$ with $\mathrm{Var}(t_0) = \mathrm{Ess}(t, A)$. Pick a bijection $\bar{\pi} : X \to X$ mapping $\mathrm{Ess}(t, A)$ into $X_K$. Then $\tilde{t} := \bar{\pi}(t_0) \in L_{X_K}(A)$. By (B), there exists $s^* \in \mathrm{Lift}_{X_K}(G)$ with $s^* \simeq_A \tilde{t}$. Pick $\gamma$ with $\gamma(s^*) \in G$, and replace every $y \in \mathrm{Var}(s^*) \setminus \bar{\pi}(\mathrm{Ess}(t, A))$ by $\gamma(y) \in F_0$ to get $s^{**} \in \mathrm{Lift}_{X_K}(G)$ with $\mathrm{Var}(s^{**}) \subseteq \bar{\pi}(\mathrm{Ess}(t, A))$ and $s^{**} \simeq_A s^* \simeq_A \tilde{t}$. Setting $s := \bar{\pi}^{-1}(s^{**})$, we have $(\gamma \circ \bar{\pi})(s) = \gamma(s^{**}) \in G$ (so $s \in \mathrm{Lift}_X(G)$) and $s \simeq_A t_0 \simeq_A t$. $\square$

### Theorem 4 (Complete Decision & Construction Algorithm over Countably Infinite $X$)
Given any complete DFTA $A = \langle Q, F, Q_f, \Delta \rangle$, it is **decidable** whether an optimal automata-language $\langle A_{\min}, L_{\min} \rangle$ exists for $L_X(A)$, and when it exists it is effectively constructible:
- If $L_X(A) = \emptyset$, return $L_{\min} = \emptyset$ and the 1-state rejecting DFTA.
- Assume $L_X(A) \neq \emptyset$. Compute the finite set $\mathrm{Irr}_A(\emptyset)$ (all accepting ground RFI-irreducible trees, depth $\le |Q| - 1$, Lemma 3(2)). Define the computable finite ground sets:
  $$G^{*,\mathrm{Irr}}_X := \{\, u \in \mathrm{Irr}_A(\emptyset) : \mathrm{Lift}_{X_{|\mathrm{FPos}(u)|}}(\{u\}) \subseteq \mathrm{Irr}_A(X_{|\mathrm{FPos}(u)|}) \,\},$$
  $$G^{*,\mathrm{d10}}_X := \{\, u \in G^{*,\mathrm{Irr}}_X : \forall t \in \mathrm{Lift}_{X_{|\mathrm{FPos}(u)|}}(\{u\}),\; [t]_{\simeq_A} \cap \mathrm{Irr}_A(\mathrm{Var}(t)) = \{t\} \,\}.$$
- **Under `d10`:** An optimal automata-language exists **iff** $G^{*,\mathrm{d10}}_X \neq \emptyset$ and $G := G^{*,\mathrm{d10}}_X$ satisfies Conditions (A) and (B) of Theorem 3 (decidable via Theorem 2 with $m = K + 1$ and finite clone $\mathcal{F}_A(X_K)$). When it exists, $L_{\min} = \mathrm{Lift}_X(G^{*,\mathrm{d10}}_X)$ is **unique** and $A_{\min} = A_{\min}(G^{*,\mathrm{d10}}_X)$ is its unique minimal DFTA.
- **Under `Irr`:** An optimal automata-language exists **iff** $G^{*,\mathrm{Irr}}_X \neq \emptyset$ and $G^{*,\mathrm{Irr}}_X$ satisfies Conditions (A) and (B) of Theorem 3. When it exists, minimizing $|Q(A_{\min}(G))|$ over all nonempty subsets $G \subseteq G^{*,\mathrm{Irr}}_X$ satisfying (A) and (B) yields the exact globally state-minimal optimal automata-language $\langle A_{\min}(G), \mathrm{Lift}_X(G) \rangle$.

*Proof.* By Lemma 1(1) and Lemma 3(3), any DFTA-recognizable $L_{\min} \subseteq \mathrm{Irr}_A(X)$ has the form $\mathrm{Lift}_X(G)$ for a finite subset $G \subseteq \mathrm{Irr}_A(\emptyset)$. Because RFI-(i), RFI-(ii), and `d10`-minimality are invariant under injective variable renaming, for any $u \in \mathrm{Irr}_A(\emptyset)$ with $m := |\mathrm{FPos}(u)|$:
- $\mathrm{Lift}_X(\{u\}) \subseteq \mathrm{Irr}_A(X) \iff \mathrm{Lift}_{X_m}(\{u\}) \subseteq \mathrm{Irr}_A(X_m)$ (hence $G \subseteq G^{*,\mathrm{Irr}}_X$);
- by Lemma 4, $\mathrm{Lift}_X(\{u\}) \subseteq \mathrm{Min}^{d10}_A(X) \iff \mathrm{Lift}_{X_m}(\{u\}) \subseteq \mathrm{Min}^{d10}_A(X_m)$ (hence $G \subseteq G^{*,\mathrm{d10}}_X$).
For `d10`: if $L_{\min} = \mathrm{Lift}_X(G) \subseteq \mathrm{Min}^{d10}_A(X)$ satisfies $L_{\min} \sim L_X(A)$, then for every $u \in G^{*,\mathrm{d10}}_X \subseteq \mathrm{Min}^{d10}_A(X)$, there is $s \in L_{\min} \subseteq \mathrm{Min}^{d10}_A(X)$ with $s \simeq_A u$, forcing $s = u$ by uniqueness (Lemma 2(4)), so $G = G^{*,\mathrm{d10}}_X$ is unique. For `Irr`: $G \subseteq G^{*,\mathrm{Irr}}_X$ implies $\mathrm{Lift}_X(G) \subseteq \mathrm{Lift}_X(G^{*,\mathrm{Irr}}_X) \subseteq \mathrm{Irr}_A(X) \subseteq L_X(A)$, so some valid $G$ exists iff $G^{*,\mathrm{Irr}}_X$ itself satisfies $\mathrm{Lift}_X(G^{*,\mathrm{Irr}}_X) \sim L_X(A)$, which is decided exactly by Theorems 2 and 3. $\square$

### Corollary (Immediate Obstructions for Infinite $L(A)$)
No optimal automata-language exists for $L_X(A)$ (even under the weaker `Irr` notion) whenever any of the following holds:
1. **Unbounded essential arity:** $\sup_{t \in L_X(A)} |\mathrm{Ess}(t, A)| = \infty$ (e.g., Shtrakov's Example 1 with Boolean OR/AND, or binary XOR);
2. **Collapse of constants:** $|\Delta_0(F_0)| = 1$ and $L_X(A) \neq \emptyset$ (every leaf variable is fictive, so $G^{*,\mathrm{Irr}}_X = \emptyset$);
3. **Ground-instance reducibility:** $L_V(A)$ contains an accepting class whose every representative $t$ has every accepting ground instance $\gamma(t)$ RFI-reducible (e.g., $g(x_1, x_2)$ in Boolean OR/AND/XOR, where all accepting ground instances $g(0,1), g(1,0), g(1,1)$ reduce to $1$ by RFI-(ii)).

---

## 5. Strict Literal Step 3 ($L_V(A_{\min}) = L_V(A) = L_{\min}$)

**Theorem 5 (Literal Step 3 Decidability).**
Given a complete DFTA $A$, the literal Step 3 requirement (`dre-submit.TEX` L644–646) that $L_V(A)$ itself is minimal under mode $\mathcal{M} \in \{\mathrm{d10}, \mathrm{Irr}\}$ (so $L_V(A_{\min}) = L_V(A) = L_{\min}$ with $A_{\min}$ equivalent to $A$) is **decidable** for both $V = X_n$ ($n \ge 0$) and $V = X$:
- It holds **iff** the ground language $G_A := L_V(A) \cap W_\tau$ is **finite** (decidable via standard cycle detection on co-reachable states in $A$, forcing $\mathrm{Depth}(u) \le |Q| - 1$ for all $u \in G_A$) **and** $G_A \subseteq G^{*,\mathcal{M}}_V$.
- In particular: for fixed finite $X_n$, if $L_{X_n}(A)$ is infinite then literal Step 3 **never** holds; for countably infinite $X$, literal Step 3 **can** hold even when $L_X(A)$ is infinite (precisely when $G_A$ is finite and nonempty with $G_A \subseteq G^{*,\mathcal{M}}_X$, e.g., $L_X(A) = \{1\} \cup X$ in Benchmark 7).

*Proof.* By Lemma 1(1), $L_V(A) = \mathrm{Lift}_V(G_A)$. Thus $L_V(A) \subseteq \mathcal{M}_A(V) \iff G_A \subseteq \mathrm{Irr}_A(\emptyset)$ and $\mathrm{Lift}_V(G_A) \subseteq \mathcal{M}_A(V)$. By Lemma 3(2), $G_A \subseteq \mathrm{Irr}_A(\emptyset)$ forces $G_A$ to be finite (every tree of depth $\le |Q| - 1$); conversely, when $G_A$ is finite we compute $G_A$ explicitly by enumerating ground terms of depth $\le |Q| - 1$ and test $G_A \subseteq G^{*,\mathcal{M}}_V$. $\square$

---

## 6. Executable Verification & Concrete Benchmark Suite

[`verify.py`](verify.py) (zero-float, division-free, pure Python stdlib, self-auditing AST) implements the complete decision and construction algorithms of Theorems 1–5 (including exact RFI-(i)/(ii) checking, bottom-up $\mathrm{Irr}_A(X_n)$, exact Myhill–Nerode minimization $A_{\min}(G)$ for finite $G$, and the exact $(2m+1)$-power automaton $\mathcal{R}_m(\vec{v}_1, \dots, \vec{v}_m)$ of Theorem 2) and verifies 8 benchmark automata:

| # | Automaton $A$ | Ground $L_\emptyset(A)$ | $n=0$ (`d10` / `Irr`) | $n=1$ (`d10` / `Irr`) | $n=2$ (`d10` / `Irr`) | Infinite $X$ (`d10` / `Irr`) | Key Phenomenon Verified |
|---|---|---|---|---|---|---|---|
| 1 | Identity-unary ($\Delta_1(f,q)=q$) | Infinite | YES (2) / YES (2) | YES (2) / YES (2) | YES (2) / YES (2) | YES (2) / YES (2) | Infinite $L(A)$ where `d10` optimal pair **exists** ($G=\{1\}$) |
| 2 | Boolean-NOT ($\Delta_1(f,q_i)=q_{1-i}$) | Infinite | NO / YES (2) | NO / YES (3) | NO / YES (3) | NO / YES (3) | `d10` fails ($1 \simeq_A f(0)$); `Irr` exists & drops 3$\to$2 states at $n=0$ |
| 3 | Depth-1 Binary $g$ + Unary id $f$ | Infinite | YES (4) / YES (4) | YES (4) / YES (4) | YES (4) / YES (4) | YES (4) / YES (4) | Nontrivial depth-1 arity-2 `d10` optimal pair ($G=\{g(0,1)\}$; $\mathcal{R}_3$ false) |
| 4 | **Shtrakov Example 1** (NOT/OR/AND) | Infinite | NO / YES (2) | NO / YES (3) | NO / NO | NO / NO | Strict phase transition ($n=0,1$ vs $n \ge 2, X$); 3 distinct `Irr` trees for $x_1 \lor x_2$ |
| 5 | Binary XOR | Infinite | YES (2) / YES (2) | NO / NO | NO / NO | NO / NO | `d10` exists on ground $W_\tau$ ($G=\{1\}$), fails even under `Irr` for $n \ge 1$ & $X$ |
| 6 | Single constant state ($\Delta_0(0)=\Delta_0(1)$) | Infinite | NO / YES (3) | NO / NO | NO / NO | NO / NO | $|\Delta_0(F_0)|=1$ kills all variable lifts via RFI-(i) |
| 7 | Already-minimal $A_{\min}$ ($L_X = \{1\} \cup X$) | Finite ($\{1\}$) | YES (2) / YES (2) | YES (2) / YES (2) | YES (2) / YES (2) | YES (2) / YES (2) | **Infinite $L_X(A)$** satisfying literal Step 3 ($L_X(A_{\min})=L_X(A)=L_{\min}$) |
| 8 | 3-ess-var trap ($\Delta_2(g,q_0,q_1)=q_2$, else $q_0$) | Infinite | — | — | — | NO / NO | $G^{*,\mathrm{Irr}}_X = \{g(0,1)\}$ nonempty ($K=2$), blocked by $\mathcal{R}_3$ witness $g(g(x_1,x_2),x_3)$ |

**Verification Command & Output:**
```text
$ .venv/bin/python -B -W error -u targets/shtrakov-cs0702129-infinite-optimal-fta/verify.py
PASS benchmarks=8 thmI_d10_irr=OK thmII_power_automaton=OK myhill_nerode=OK ast=clean
```
Exit code: **`0`**.
