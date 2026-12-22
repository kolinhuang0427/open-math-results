# Exact Complexity of Diagnosability for POpVPA (`EXPTIME`-Completeness)

## 1. Problem Statement and Main Theorem

In **Bertrand, Haddad, and Lefaucheux** (*CONCUR 2016*, [BHL16, Theorems 15–16 and Section 5]; long version `hal-01334218`; restated in **Lefaucheux** [Lef18, Theorems 5.3–5.4 and Chapter 8, p. 236]), the authors proved that for **partially observable probabilistic visibly pushdown automata (POpVPA)**:
- `FF`-diagnosability, `IF`-diagnosability, and `IA`-diagnosability are decidable in `EXPSPACE` ([BHL16, Theorem 15]; [Lef18, Theorem 5.3]), and
- all diagnosability variants are `EXPTIME`-hard ([BHL16, Theorem 16]; [Lef18, Theorem 5.4]),

and posed as their main complexity open problem ([BHL16, Section 5, p. 37:14]):
> *"A natural research aim is to reduce the complexity gap for the diagnosability of POpVPA (currently `EXPTIME`-hard and in `EXPSPACE`)."*

We close this gap completely for all three decidable notions.

> **Theorem 1 (Main Theorem).**
> For convergent partially observable probabilistic visibly pushdown automata (`POpVPA`), the **`FF`-diagnosability**, **`IF`-diagnosability**, and **`IA`-diagnosability** decision problems are **`EXPTIME`-complete**.

**Scope note.** As in [BHL16] and [Lef18], `POpVPA`s are assumed convergent (no infinite unobservable run from any reachable configuration, [BHL16, Section 2.2]). Decidability and exact complexity of `FA`-diagnosability for `POpVPA` remain separate open problems ([BHL16, Propositions 8–9]; [Lef18, Chapter 8, p. 236]) and are **not** claimed here.

**Why the original bound was `EXPSPACE` and how we improve it to `EXPTIME`.**
Bertrand, Haddad, and Lefaucheux reduce `FF`/`IF`- and `IA`-diagnosability of a `POpVPA` $\mathcal{V}$ of size $L$ to qualitative co-Büchi pLTL model checking on the synchronized product $\mathcal{V}_{\mathcal{A}(\mathcal{V})} = \widehat{\mathcal{V}} \times \mathcal{A}(\mathcal{V})$ ([BHL16, Theorem 15]), whose size is $N = 2^{O(|Q|^2 |\Gamma|^2)}$. Treating $\mathcal{V}_{\mathcal{A}(\mathcal{V})}$ as a black-box probabilistic pushdown automaton (or Recursive Markov Chain) of size $N$ and invoking the `PSPACE(N)` qualitative pLTL model checker of [EY12] yields `EXPSPACE`.

However, the nonlinear real-algebraic step (deciding whether stack non-popping probabilities $p_{\mathrm{ne}}$ are positive via the existential theory of the reals) is needed **only** to determine which stack symbols diverge with positive probability. Because the estimate automaton $\mathcal{A}(\mathcal{V})$ is a deterministic, stack-height-synchronized observer that never alters transition probabilities, the non-popping probability of a product configuration in $\mathcal{V}_{\mathcal{A}(\mathcal{V})}$ equals the non-popping probability of the underlying configuration in the **polynomial-size** input automaton $\mathcal{V}$ alone (Lemma 1). Computing $\{p_{\mathrm{ne}}(q, \gamma) > 0\}$ once on $\mathcal{V}$ takes `PSPACE(L)` $\subseteq$ `EXPTIME(L)` time (Lemma 2). All remaining steps—computing reachable configurations and good/bad finite well-matched return relations via unweighted pushdown Horn-clause saturation (Lemma 3), constructing the underlying support graph $G_{\mathrm{sum}}$ of the finite-state conditioned summary Markov chain $\mathcal{M}_{\mathrm{sum}}$ (Lemma 4), and checking reachability of a safe bottom strongly connected component (Lemma 5)—run in polynomial time in $N = 2^{O(|Q|^2 |\Gamma|^2)}$, hence in deterministic `EXPTIME(L)` (Theorem 2).

*Related work.* An analogous step-chain decoupling—computing non-termination probabilities on a small `pVPA` via ETR while analyzing the product with a deterministic visibly pushdown observer in polynomial time—appears inside the proof of qualitative model checking of fully observed `pVPA` against nondeterministic Büchi VPA in Winkler, Gehnen, and Katoen ([WGK23, Section 5]), where partial observation and diagnosability are not considered. Below we give a fully self-contained proof directly tailored to the `POpVPA` model of [BHL16] and [Lef18], explicitly handling unobservable local transitions, top-of-stack rewriting on local and push transitions, two-step pop transitions with deterministic $\ominus$-merges, and direct co-Büchi excursion-flagging on $\mathcal{M}_{\mathrm{sum}}$.

---

## 2. Formal Preliminaries

We follow verbatim the definitions of [BHL16, Sections 2–4] and [Lef18, Chapter 5, Section 2].

1. **Probabilistic Visibly Pushdown Automaton (`pVPA`, [BHL16, Definitions 10–11]).**
   A `pVPA` is a tuple $\mathcal{V} = (Q, q_0, \Sigma, \Gamma, \delta, \mathbf{P})$ where:
   - $Q$ is a finite set of control states with initial state $q_0 \in Q$;
   - $\Sigma = \Sigma_\natural \uplus \Sigma_\sharp \uplus \Sigma_\flat$ is a finite event alphabet partitioned into local, push, and pop events, containing a distinguished fault event $\mathbf{f} \in \Sigma$;
   - $\Gamma$ is a finite stack alphabet with a non-empty subset $\Gamma_\bot \subseteq \Gamma$ of bottom stack symbols and initial symbol $\bot_0 \in \Gamma_\bot$; we write $\Gamma_+ := \Gamma \setminus \Gamma_\bot$;
   - $\delta \subseteq Q \times \Gamma \times \Sigma \times Q \times \Gamma^*$ satisfies: for every $t = (q, \gamma, a, q', w) \in \delta$, $|w| \le 2$, $\gamma \in \Gamma_\bot \implies w \in \Gamma_\bot \Gamma_+^*$, $\gamma \in \Gamma_+ \implies w \in \Gamma_+^*$, and $|w| = 1$ (resp. $|w| = 2$, $|w| = 0$) iff $a \in \Sigma_\natural$ (resp. $a \in \Sigma_\sharp$, $a \in \Sigma_\flat$); we partition $\delta = \delta_\natural \uplus \delta_\sharp \uplus \delta_\flat$ accordingly;
   - $\mathbf{P} : \delta \to \mathbb{Q}_{>0}$ satisfies $\sum_{(q, \gamma, a, q', w) \in \delta} \mathbf{P}[(q, \gamma, a, q', w)] = 1$ for every $(q, \gamma) \in Q \times \Gamma$.

   Its semantics is the finitely-branching deadlock-free pLTS $\mathcal{M}_{\mathcal{V}}$ with configurations $(q, z) \in Q \times \Gamma_\bot \Gamma_+^*$ (rightmost symbol = top of stack), initial configuration $(q_0, \bot_0)$, and transitions $((q, z\gamma), a, (q', zw))$ of probability $\mathbf{P}[(q, \gamma, a, q', w)]$. In particular, the stack height $h(c) := |z| \ge 1$ never drops below $1$, and every run is infinite.

2. **Partially Observable `pVPA` (`POpVPA`, [BHL16, Definition 13]).**
   A `POpVPA` is a tuple $\langle \mathcal{V}, \Sigma_o, \mathcal{P} \rangle$ where $\Sigma_o = \Sigma_{o,\natural} \uplus \Sigma_{o,\sharp} \uplus \Sigma_{o,\flat}$ and $\mathcal{P} : \Sigma \to \Sigma_o \cup \{\varepsilon\}$ satisfies $\mathcal{P}(\Sigma_\natural) \subseteq \Sigma_{o,\natural} \cup \{\varepsilon\}$, $\mathcal{P}(\Sigma_\sharp) \subseteq \Sigma_{o,\sharp}$, and $\mathcal{P}(\Sigma_\flat) \subseteq \Sigma_{o,\flat}$. Thus pushes and pops are always observable and distinguishable; only local events may be unobservable. As in [BHL16, Section 2.2], $\langle \mathcal{V}, \Sigma_o, \mathcal{P} \rangle$ is assumed convergent.

3. **Fault-Tracking Duplication $\widehat{\mathcal{V}}$, Estimate VPA $\mathcal{A}(\mathcal{V})$, and Product $\mathcal{V}_{\mathcal{A}(\mathcal{V})}$ ([BHL16, Sections 4.2.1–4.2.2]; [Lef18, Definitions 5.6–5.8]).**
   - Let $\widehat{\mathcal{V}} = (\widehat{Q}, q_{0,c}, \Sigma, \Gamma, \widehat{\delta}, \widehat{\mathbf{P}})$ duplicate $Q$ into $\widehat{Q} = Q_c \uplus Q_f$ with $Q_c = \{q_c : q \in Q\}$, $Q_f = \{q_f : q \in Q\}$, where transitions from $q_f$ stay in $Q_f$ and transitions from $q_c$ enter $Q_f$ iff the event is $\mathbf{f}$, inheriting the exact transition probabilities of $\mathcal{V}$.
   - The deterministic estimate VPA $\mathcal{A}(\mathcal{V}) = (Q_e, \mathrm{run}, \Sigma_o, \Gamma_e, \delta_e)$ ([Lef18, Definition 5.6], with the obvious typographical fix `(r, \varepsilon)` in pop-rule bullet 4(2) matching [BHL16, Section 4.2.1, p. 37:12]) has stack alphabet $\Gamma_e \subseteq 2^{(\Gamma \times \{U, V, W\} \times \widehat{Q})^2} \setminus \{\emptyset\}$, initial stack symbol $bel_0 = \left\{\frac{\bot_0, U, q_{0,c}}{\bot_0, U, q_{0,c}}\right\}$, and control states $Q_e = \{\mathrm{run}\} \uplus (2^{\Gamma \times (\{U, V, W\} \times \widehat{Q})^2} \setminus \{\emptyset\})$.
   - Their synchronized product $\mathcal{W} := \mathcal{V}_{\mathcal{A}(\mathcal{V})} = (Q_A, q_0^A, \Sigma \cup \{\ominus\}, \Gamma_A, \delta_A, \mathbf{P}_A)$ has control states $Q_A = \widehat{Q} \times Q_e$, stack alphabet $\Gamma_A = \Gamma \times \Gamma_e$, bottom symbols $\Gamma_{A,\bot} = \Gamma_\bot \times \Gamma_{e,\bot}$, initial configuration $c_0 = ((q_{0,c}, \mathrm{run}), (\bot_0, bel_0))$, and transitions:
     - **Unobservable local:** $((q, \mathrm{run}), (\gamma, bel), a, (q', \mathrm{run}), (\gamma', bel))$ of probability $\widehat{\mathbf{P}}[(q, \gamma, a, q', \gamma')]$ when $\mathcal{P}(a) = \varepsilon$;
     - **Observable local:** $((q, \mathrm{run}), (\gamma, bel), a, (q', \mathrm{run}), (\gamma', bel'))$ of probability $\widehat{\mathbf{P}}[(q, \gamma, a, q', \gamma')]$ when $\mathcal{P}(a) = o \in \Sigma_{o,\natural}$ and $(\mathrm{run}, bel, o, \mathrm{run}, bel') \in \delta_e$;
     - **Push:** $((q, \mathrm{run}), (\gamma, bel), a, (q', \mathrm{run}), (\gamma', bel')(\gamma'', bel''))$ of probability $\widehat{\mathbf{P}}[(q, \gamma, a, q', \gamma'\gamma'')]$ when $\mathcal{P}(a) = o \in \Sigma_{o,\sharp}$ and $(\mathrm{run}, bel, o, \mathrm{run}, bel' bel'') \in \delta_e$;
     - **Pop + deterministic $\ominus$-merge (two steps):** $((q, \mathrm{run}), (\gamma, bel), a, (q', \ell), \varepsilon)$ of probability $\widehat{\mathbf{P}}[(q, \gamma, a, q', \varepsilon)]$ when $\mathcal{P}(a) = o \in \Sigma_{o,\flat}$ and $(\mathrm{run}, bel, o, \ell, \varepsilon) \in \delta_e$, followed immediately by the deterministic local transition $((q', \ell), (\gamma_{\mathrm{below}}, bel_{\mathrm{below}}), \ominus, (q', \mathrm{run}), (\gamma_{\mathrm{below}}, bel'_{\mathrm{below}}))$ of probability $1$ where $(\ell, bel_{\mathrm{below}}, \varepsilon, \mathrm{run}, bel'_{\mathrm{below}}) \in \delta_e$.
   - Configurations with control state $(q, \mathrm{run})$ are called **stable**; configurations with $(q, \ell)$ ($\ell \neq \mathrm{run}$) are called **transient**. We abbreviate a stable `(state, top-of-stack)` pair $((q, \mathrm{run}), (\gamma, bel))$ simply as the triple $u = (q, \gamma, bel) \in S_{\mathrm{st}} := \widehat{Q} \times \Gamma \times \Gamma_e$, and a pop-return state as $r = (q, \ell) \in R_{\mathrm{pop}} := \widehat{Q} \times (Q_e \setminus \{\mathrm{run}\})$.
   - Atomic propositions $\nu_f, \nu_u, \nu_w$ on $S_{\mathrm{st}}$ ([BHL16, Section 4.2.2]; [Lef18, Definition 5.8]) are defined by $\nu_f(q, \gamma, bel) \iff q \in Q_f$, $\nu_u(q, \gamma, bel) \iff U \text{ occurs in } bel$, and $\nu_w(q, \gamma, bel) \iff W \text{ occurs in } bel$, and are extended as `true` on every transient configuration.

4. **Reduction to Qualitative Co-Büchi Model Checking ([BHL16, Theorems 5 and 15, Propositions 6, 7, 14]; [Lef18, Theorem 5.3]).**
   For any convergent `POpVPA` $\langle \mathcal{V}, \Sigma_o, \mathcal{P} \rangle$:
   - $\mathcal{V}$ is `FF`-diagnosable $\iff$ $\mathcal{V}$ is `IF`-diagnosable $\iff \mathcal{W} \models \mathbb{P}^{=0}(\Diamond\Box(\nu_f \land \nu_u))$;
   - $\mathcal{V}$ is `IA`-diagnosable $\iff \mathcal{W} \models \mathbb{P}^{=0}(\Diamond\Box(\nu_u \land \nu_w))$.

   *(By convergence, only finitely many unobservable local transitions occur between consecutive signalling prefixes; since $bel$—hence $\nu_u$ and $\nu_w$—is invariant across unobservable steps, $\nu_f$ is absorbing/monotone, and all three propositions are `true` on transient $\ell \neq \mathrm{run}$ configurations, evaluating $\Diamond\Box(\nu_f \land \nu_u)$ and $\Diamond\Box(\nu_u \land \nu_w)$ over all steps of $\bar{\rho}$ agrees identically with [BHL16, Proposition 14].)*

Thus, combining with the `EXPTIME`-hardness of [BHL16, Theorem 16], Theorem 1 follows immediately once we prove:

> **Theorem 2 (`EXPTIME` Qualitative Co-Büchi Decision Procedure on $\mathcal{W} = \mathcal{V}_{\mathcal{A}(\mathcal{V})}$).**
> Given a `POpVPA` $\langle \mathcal{V}, \Sigma_o, \mathcal{P} \rangle$ of bit-encoding size $L$ and any predicate $p \subseteq S_{\mathrm{st}}$ (computable in $\mathrm{poly}(L)$ time from a triple $(q, \gamma, bel)$, extended as `true` on transient configurations), deciding whether $\mathbb{P}_{\mathcal{W}}(\Diamond\Box p) = 0$ is in deterministic **`EXPTIME`**.

---

## 3. Proof of Theorem 2

Let $n_Q := |Q|$, $n_\Gamma := |\Gamma|$, and let $L$ be the total bit-length of $\langle \mathcal{V}, \Sigma_o, \mathcal{P} \rangle$ (with transition probabilities given as ratios of binary integers). Observe that $|\widehat{Q}| = 2 n_Q$, $|\Gamma_e| \le 2^{(6 n_Q n_\Gamma)^2} = 2^{36 n_Q^2 n_\Gamma^2}$, $|Q_e| \le 1 + 2^{36 n_Q^2 n_\Gamma}$, and therefore $|S_{\mathrm{st}}| + |R_{\mathrm{pop}}| = 2^{O(n_Q^2 n_\Gamma^2)} = 2^{\mathrm{poly}(L)}$.

### Lemma 1 (Reachability Closure and Projection Invariance of Non-Popping Probabilities)

For each $(q, \gamma) \in Q \times \Gamma$ and $r \in Q$, let
$$q^*_{(q, \gamma), r} \;:=\; \mathbb{P}^{\mathcal{V}}_{(q, \gamma)}\bigl(\exists\, t \ge 1:\; \text{stack at step } t \text{ is } \varepsilon \text{ and control state is } r\bigr)$$
(where for $\gamma \in \Gamma_\bot$ we have $q^*_{(q, \gamma), r} = 0$ since bottom symbols are never popped), and set
$$q^*_{(q, \gamma)} \;:=\; \sum_{r \in Q} q^*_{(q, \gamma), r}, \qquad p_{\mathrm{ne}}(q, \gamma) \;:=\; 1 - q^*_{(q, \gamma)}.$$
By definition of $\widehat{\mathcal{V}}$, for any $\hat{q} \in \{q_c, q_f\}$, the non-popping probability from $(\hat{q}, \gamma)$ in $\widehat{\mathcal{V}}$ equals $p_{\mathrm{ne}}(q, \gamma)$ (which we also denote $p_{\mathrm{ne}}(\hat{q}, \gamma)$).

Let $\mathrm{Reach} \subseteq S_{\mathrm{st}}$ be the set of stable triples $u = (\hat{q}, \gamma, bel)$ for which there exists a finite stack prefix $z \in \Gamma_A^*$ such that $((q_{0,c}, \mathrm{run}), (\bot_0, bel_0)) \to_{\mathcal{W}}^* ((\hat{q}, \mathrm{run}), z(\gamma, bel))$. Then for every $u = (\hat{q}, \gamma, bel) \in \mathrm{Reach}$:
1. Every finite or infinite run $\rho$ of $\widehat{\mathcal{V}}$ starting at $(\hat{q}, \gamma)$ that never pops below height $1$ lifts to a **unique** valid run $\bar{\rho}$ of $\mathcal{W}$ starting at $((\hat{q}, \mathrm{run}), (\gamma, bel))$ with the exact same probability and matching stack heights after each stable step; in particular, $\mathcal{A}(\mathcal{V})$ never deadlocks on $\rho$, and for every push transition $(\hat{q}, \gamma, a, \hat{q}', \gamma'\gamma'')$ followed by any finite well-matched return run $\pi$ from $(\hat{q}', \gamma'')$ popping $\gamma''$ into $\hat{q}_2$, the lifted run of $a\pi$ in $\mathcal{W}$ ends in a unique pop-return state $(\hat{q}_2, \ell)$ whose deterministic $\ominus$-merge with the updated lower symbol $(\gamma', bel')$ produces a unique non-empty $bel_2 \in \Gamma_e$ with $(\hat{q}_2, \gamma', bel_2) \in \mathrm{Reach}$.
2. The probability in $\mathcal{W}$ starting from $((\hat{q}, \mathrm{run}), (\gamma, bel))$ that the stack never drops to height $0$ (equivalently, starting from any reachable $((\hat{q}, \mathrm{run}), z(\gamma, bel))$ that the stack height stays $\ge |z| + 1$ forever) is identically equal to $p_{\mathrm{ne}}(q, \gamma)$, independent of $bel$ and $z$.
3. For every $\gamma \in \Gamma_+$ and $r \in Q$, summing over all $\ell \in Q_e \setminus \{\mathrm{run}\}$ and $\hat{r} \in \{r_c, r_f\}$:
   $$\sum_{\hat{r} \in \{r_c, r_f\}} \sum_{\ell \in Q_e \setminus \{\mathrm{run}\}} \mathbb{P}^{\mathcal{W}}_{((\hat{q}, \mathrm{run}), (\gamma, bel))}\bigl(\text{first return to height } 0 \text{ is in state } (\hat{r}, \ell)\bigr) \;=\; q^*_{(q, \gamma), r}.$$

*Proof.*
Since $u = (\hat{q}, \gamma, bel) \in \mathrm{Reach}$, fix a witnessing finite run $\bar{\rho}_0$ of $\mathcal{W}$ from $c_0$ to $((\hat{q}, \mathrm{run}), z(\gamma, bel))$, and let $\rho_0$ be its projection onto $\widehat{\mathcal{V}}$, ending at $(\hat{q}, z_V \gamma)$. Because $\mathcal{A}(\mathcal{V})$ is deterministic and tracks all runs consistent with the observed sequence ([BHL16, Section 4.2.2]; [Lef18, Proposition 5.1]), every finite run $\rho_0 \rho_1$ of $\widehat{\mathcal{V}}$ lifts to a unique valid run $\overline{\rho_0 \rho_1}$ of $\mathcal{W}$ of identical probability, obtained by inserting the unique probability-$1$ $\ominus$-transition after each pop transition. Whenever $\rho_1$ starts from $(\hat{q}, \gamma)$ and never drops below stack height $1$ (or executes $a\pi$ where $a$ pushes $(\gamma', \gamma'')$ and $\pi$ is a well-matched return run popping $\gamma''$), the suffix of $\overline{\rho_0 \rho_1}$ after $\bar{\rho}_0$ never reads or modifies the prefix $z$ underneath height $|z| + 1$, so it depends solely on $((\hat{q}, \mathrm{run}), (\gamma, bel))$ and $\rho_1$. This yields (1).

Since $\rho \mapsto \bar{\rho}$ is a measure-preserving bijection between the run space of $\widehat{\mathcal{V}}$ from $(\hat{q}, \gamma)$ (before height drops to $0$) and that of $\mathcal{W}$ from $((\hat{q}, \mathrm{run}), (\gamma, bel))$ (before height drops to $0$), preserving stack height at every stable step and hitting height $0$ simultaneously on both sides (with a single pop transition reaching a unique $(\hat{r}, \ell)$), both (2) and (3) follow immediately. $\square$

---

### Lemma 2 (Exact One-Step Equation System on $\mathcal{V}$ and `PSPACE(L)` $\subseteq$ `EXPTIME(L)` Decision of $p_{\mathrm{ne}} > 0$)

Let $m := n_Q^2 |\Gamma_+|$ and define the quadratic polynomial map $F_{\mathcal{V}} : \mathbb{R}_{\ge 0}^m \to \mathbb{R}_{\ge 0}^m$ indexed by $(q, \gamma, r) \in Q \times \Gamma_+ \times Q$:
$$\bigl(F_{\mathcal{V}}(x)\bigr)_{q, \gamma, r} \;:=\; \sum_{(q, \gamma, a, r, \varepsilon) \in \delta_\flat} \mathbf{P}[\cdot] \;+\; \sum_{(q, \gamma, a, q', \gamma') \in \delta_\natural} \mathbf{P}[\cdot]\, x_{q', \gamma', r} \;+\; \sum_{(q, \gamma, a, q', \gamma'\gamma'') \in \delta_\sharp} \mathbf{P}[\cdot] \sum_{q_2 \in Q} x_{q', \gamma'', q_2}\, x_{q_2, \gamma', r}.$$
Note that by Definition 10 of [BHL16], $\gamma \in \Gamma_+$ implies $\gamma', \gamma'' \in \Gamma_+$, so $F_{\mathcal{V}}$ is closed on $\mathbb{R}_{\ge 0}^m$. Then:
1. The vector $q^* = (q^*_{(q, \gamma), r})_{(q, \gamma, r) \in Q \times \Gamma_+ \times Q}$ is the **coordinatewise least non-negative pre-fixed point** of $F_{\mathcal{V}}$: $F_{\mathcal{V}}(q^*) = q^*$, and for every $y \in \mathbb{R}_{\ge 0}^m$, $F_{\mathcal{V}}(y) \le y \implies q^* \le y$.
2. For every $(q_0, \gamma_0) \in Q \times \Gamma_+$,
   $$p_{\mathrm{ne}}(q_0, \gamma_0) > 0 \;\Longleftrightarrow\; \exists\, y \in \mathbb{R}^m:\; \left(\bigwedge_{i=1}^m \bigl(y_i \ge 0 \;\land\; (F_{\mathcal{V}}(y))_i \le y_i\bigr) \;\land\; \sum_{r \in Q} y_{q_0, \gamma_0, r} < 1\right).$$
3. The set $\mathrm{Live}_{\mathcal{V}} := \{(q, \gamma) \in Q \times \Gamma : p_{\mathrm{ne}}(q, \gamma) > 0\}$ is computable in **`PSPACE(L)`** and deterministic time $2^{O(n_Q^2 n_\Gamma \log(n_Q n_\Gamma))} \cdot \mathrm{poly}(L) \subseteq \mathsf{EXPTIME}(L)$.

*Proof.*
For (1), conditioning on the first transition from $(q, \gamma)$ and applying the strong Markov property at the first return of $\gamma''$ to height $1$ shows $q^* = F_{\mathcal{V}}(q^*)$ (as in [EY09]). Since $F_{\mathcal{V}}$ has non-negative coefficients, $F_{\mathcal{V}}$ is coordinatewise monotone on $\mathbb{R}_{\ge 0}^m$. Set $x^{(0)} := \mathbf{0}$ and $x^{(k+1)} := F_{\mathcal{V}}(x^{(k)})$. For any $y \in \mathbb{R}_{\ge 0}^m$ with $F_{\mathcal{V}}(y) \le y$, induction on $k$ gives $0 \le x^{(k)} \le x^{(k+1)} \le y$; in particular, $x^{(k)} \le q^*$ for all $k$. Conversely, let $p^{(\le k)}_{q, \gamma, r}$ be the probability of popping $\gamma$ into $r$ in at most $k$ transitions. We prove $p^{(\le k)} \le x^{(k)}$ by induction on $k$: the base $k = 0$ is $0 = 0$; for $k \to k+1$, a run popping $\gamma$ into $r$ in $\le k+1$ steps either pops in $1$ step, takes a local step and pops in $\le k$ steps, or pushes $\gamma'\gamma''$ and pops $\gamma''$ in $j_1$ steps and then $\gamma'$ in $j_2$ steps with $j_1 + j_2 \le k$ (hence $j_1 \le k$ and $j_2 \le k$), giving $p^{(\le k+1)} \le F_{\mathcal{V}}(p^{(\le k)}) \le F_{\mathcal{V}}(x^{(k)}) = x^{(k+1)}$. Taking $k \to \infty$, $q^* = \lim_{k\to\infty} p^{(\le k)} \le \lim_{k\to\infty} x^{(k)} \le y$ for every pre-fixed point $y \ge 0$, and setting $y = q^*$ yields $q^* = \lim_{k\to\infty} x^{(k)}$.

For (2), if $p_{\mathrm{ne}}(q_0, \gamma_0) > 0$, then $y := q^* \ge 0$ satisfies $F_{\mathcal{V}}(y) = y \le y$ and $\sum_r y_{q_0, \gamma_0, r} = 1 - p_{\mathrm{ne}}(q_0, \gamma_0) < 1$. Conversely, if such $y \ge 0$ exists, then (1) gives $q^* \le y$, whence $\sum_r q^*_{(q_0, \gamma_0), r} \le \sum_r y_{q_0, \gamma_0, r} < 1$, i.e., $p_{\mathrm{ne}}(q_0, \gamma_0) > 0$.

For (3), for every $\gamma \in \Gamma_\bot$ we unconditionally have $p_{\mathrm{ne}}(q, \gamma) = 1 > 0$. For each of the $n_Q |\Gamma_+|$ pairs $(q_0, \gamma_0) \in Q \times \Gamma_+$, clearing denominators per equation in (2) (multiplying equation $(q, \gamma, r)$ by the product of denominators of transitions out of $(q, \gamma)$, whose bit-length is $\le L$) yields a purely existential sentence of the first-order theory of the reals (`ETR`) with $m = n_Q^2 |\Gamma_+| \le L^3$ variables, $s = 2m + 1$ polynomial inequalities of degree $d \le 2$, and integer coefficients of bit-length $B = O(L)$. By the decision procedures of Canny [Can88] and Renegar [Ren92, Part I], each existential sentence is decidable in $\mathrm{poly}(m, \log s, \log d, B) = \mathrm{poly}(L)$ space and deterministic time $(s d)^{O(m)} \cdot \mathrm{poly}(B) = 2^{O(n_Q^2 n_\Gamma \log(n_Q n_\Gamma))} \cdot \mathrm{poly}(L) \subseteq \mathsf{EXPTIME}(L)$. $\square$

---

### Lemma 3 (Unweighted Pushdown Saturation for $\mathrm{Ret}_{\mathrm{any}}, \mathrm{Ret}_{\mathrm{good}}, \mathrm{Ret}_{\mathrm{bad}}, \mathrm{Reach}$)

For a stable triple $v = (\hat{q}_1, \gamma_1, bel_1) \in S_{\mathrm{st}}$ and a pop-return state $r = (\hat{q}_2, \ell) \in R_{\mathrm{pop}}$, a **well-matched return run** from $v$ to $r$ is a finite run $\pi = c_0 \to c_1 \to \dots \to c_k$ ($k \ge 1$) of $\mathcal{W}$ using positive-probability transitions such that $c_0 = ((\hat{q}_1, \mathrm{run}), (\gamma_1, bel_1))$, $h(c_i) \ge 1$ for all $0 \le i < k$, and $c_k = ((\hat{q}_2, \ell), \varepsilon)$.
Let:
- $q^{\mathrm{any}}_{v, r}$ be the total probability of all well-matched return runs from $v$ to $r$;
- $q^{\mathrm{good}}_{v, r}$ be the total probability of all well-matched return runs $\pi = c_0 \cdots c_k$ from $v$ to $r$ such that $p(c_i) = \mathrm{true}$ for **all** $0 \le i < k$;
- $q^{\mathrm{bad}}_{v, r} := q^{\mathrm{any}}_{v, r} - q^{\mathrm{good}}_{v, r}$ be the total probability of all well-matched return runs from $v$ to $r$ such that $p(c_i) = \mathrm{false}$ for **some** $0 \le i < k$.

Define $\mathrm{Ret}_{\mathrm{any}} := \{(v, r) : q^{\mathrm{any}}_{v, r} > 0\}$, $\mathrm{Ret}_{\mathrm{good}} := \{(v, r) : q^{\mathrm{good}}_{v, r} > 0\}$, and $\mathrm{Ret}_{\mathrm{bad}} := \{(v, r) : q^{\mathrm{bad}}_{v, r} > 0\}$.

Then $\mathrm{Ret}_{\mathrm{any}}$, $\mathrm{Ret}_{\mathrm{good}}$, $\mathrm{Ret}_{\mathrm{bad}}$, and $\mathrm{Reach}$ are computable deterministically in time $\mathrm{poly}(|S_{\mathrm{st}}| + |R_{\mathrm{pop}}|) = 2^{O(n_Q^2 n_\Gamma^2)} \subseteq \mathsf{EXPTIME}(L)$.

*Proof.*
First construct the explicit transition table of $\mathcal{W}$ (size $N = O(|\delta_A|) = 2^{O(n_Q^2 n_\Gamma^2)}$): precompute the unobservable local reachability relation and signalling step relations $(\hat{q}, \alpha) \xRightarrow{o}_\mu (\hat{r}, w)$ in $\widehat{\mathcal{V}}$ in $\mathrm{poly}(L)$ time, then evaluate the deterministic transitions of $\mathcal{A}(\mathcal{V})$ for each $bel \in \Gamma_e, o \in \Sigma_o$ and each $\ell \in Q_e \setminus \{\mathrm{run}\}, bel \in \Gamma_e$ in time $N \cdot \mathrm{poly}(L)$.

Because every transition in $\delta_A$ has strictly positive probability and the set of finite runs is countable, a sum of probabilities over finite runs is strictly positive iff the set of such runs is non-empty. Moreover, by Lemma 1(1), every transition fired along any run starting from $c_0$ (or from any $v \in \mathrm{Reach}$ prior to popping below $v$) yields a non-empty belief in $\Gamma_e$ or $Q_e \setminus \{\mathrm{run}\}$ and remains within $\mathrm{Reach}$, so restricting to transitions with non-empty belief targets in $\delta_A$ never drops any valid continuation from $\mathrm{Reach}$.

1. **Saturation for $\mathrm{Ret}_{\mathrm{any}}$ and $\mathrm{Ret}_{\mathrm{good}}$.**
   $\mathrm{Ret}_{\mathrm{good}}$ is the least subset of $S_{\mathrm{st}} \times R_{\mathrm{pop}}$ closed under the three monotone rules (where $v = (\hat{q}, \gamma, bel)$):
   - **(G-Pop):** If $p(v)$ and $(v, a, r, \varepsilon) \in \delta_A$, then $(v, r) \in \mathrm{Ret}_{\mathrm{good}}$.
   - **(G-Local):** If $p(v)$, $(v, a, v') \in \delta_A$ is a local transition (observable or unobservable), and $(v', r) \in \mathrm{Ret}_{\mathrm{good}}$, then $(v, r) \in \mathrm{Ret}_{\mathrm{good}}$.
   - **(G-Push):** If $p(v)$, $v$ has a push transition $(v, a, (\hat{q}', \mathrm{run}), (\gamma', bel')(\gamma'', bel'')) \in \delta_A$, $((\hat{q}', \gamma'', bel''), (\hat{q}_2, \ell_2)) \in \mathrm{Ret}_{\mathrm{good}}$, $((\hat{q}_2, \ell_2), (\gamma', bel'), \ominus, (\hat{q}_2, \mathrm{run}), (\gamma', bel_2)) \in \delta_A$, and $((\hat{q}_2, \gamma', bel_2), r) \in \mathrm{Ret}_{\mathrm{good}}$, then $(v, r) \in \mathrm{Ret}_{\mathrm{good}}$.

   Induction on run length $k$ proves soundness and completeness: if $k = 1$, $\pi$ is a single pop step matching (G-Pop); if $k > 1$, the first step is either local (matching (G-Local)) or a push to height $2$, which must first return to height $1$ via a shorter clean well-matched run from $(\hat{q}', \gamma'', bel'')$ to some $(\hat{q}_2, \ell_2)$ (note that every transient configuration has $p = \mathrm{true}$), followed by the unique $\ominus$-step to $(\hat{q}_2, \gamma', bel_2)$, followed by a shorter clean well-matched run to $r$ (matching (G-Push)).
   Dropping the guard $p(v)$ from all three rules yields the exact least fixed point characterization of $\mathrm{Ret}_{\mathrm{any}}$.

2. **Saturation for $\mathrm{Ret}_{\mathrm{bad}}$.**
   $\mathrm{Ret}_{\mathrm{bad}}$ is the least subset of $S_{\mathrm{st}} \times R_{\mathrm{pop}}$ closed under:
   - **(B-Start):** If $\neg p(v)$ and $(v, r) \in \mathrm{Ret}_{\mathrm{any}}$, then $(v, r) \in \mathrm{Ret}_{\mathrm{bad}}$.
   - **(B-Local):** If $(v, a, v') \in \delta_A$ is local and $(v', r) \in \mathrm{Ret}_{\mathrm{bad}}$, then $(v, r) \in \mathrm{Ret}_{\mathrm{bad}}$.
   - **(B-Push-1):** If $v$ pushes $(\gamma', bel')(\gamma'', bel'')$ to $\hat{q}'$, $((\hat{q}', \gamma'', bel''), (\hat{q}_2, \ell_2)) \in \mathrm{Ret}_{\mathrm{bad}}$, $((\hat{q}_2, \ell_2), (\gamma', bel')) \xrightarrow{\ominus} (\hat{q}_2, \gamma', bel_2)$, and $((\hat{q}_2, \gamma', bel_2), r) \in \mathrm{Ret}_{\mathrm{any}}$, then $(v, r) \in \mathrm{Ret}_{\mathrm{bad}}$.
   - **(B-Push-2):** Same as (B-Push-1), with $((\hat{q}', \gamma'', bel''), (\hat{q}_2, \ell_2)) \in \mathrm{Ret}_{\mathrm{any}}$ and $((\hat{q}_2, \gamma', bel_2), r) \in \mathrm{Ret}_{\mathrm{bad}}$.

   Induction on run length $k$ again establishes exact equivalence: a violating configuration $c_i$ ($0 \le i < k$) is either $c_0$ itself (B-Start), occurs after a local first step (B-Local), or after a push occurs either during the inner height-$\ge 2$ excursion (B-Push-1) or in the outer continuation after the inner excursion returns (B-Push-2).

3. **Exact computation of $\mathrm{Reach}$.**
   $\mathrm{Reach}$ is the least subset of $S_{\mathrm{st}}$ containing $u_0 = (q_{0,c}, \bot_0, bel_0)$ and closed under:
   - local transitions $u \to_{\mathrm{loc}} u'$;
   - push transitions $u \xrightarrow{\mathrm{push}} ((\gamma', bel'), u_{\mathrm{top}})$ adding $u_{\mathrm{top}}$;
   - push-and-return transitions: if $u \in \mathrm{Reach}$ pushes $((\gamma', bel'), u_{\mathrm{top}})$, $(u_{\mathrm{top}}, r) \in \mathrm{Ret}_{\mathrm{any}}$, and $(r, (\gamma', bel')) \xrightarrow{\ominus} u_2$, then $u_2 \in \mathrm{Reach}$.

   Every rule builds a valid run from $c_0$ to a stable configuration with the added triple on top; conversely, decomposing any finite run from $c_0$ to $((\hat{q}, \mathrm{run}), z(\gamma, bel))$ at the last times the stack height equals $1, 2, \dots, |z|+1$ expresses the run as a sequence of local, push, and well-matched push-and-return steps, proving completeness by induction.

4. **Complexity.**
   Standard worklist saturation (indexing outgoing pushes by $u_{\mathrm{top}}$ and merged states by $u_2$) processes each combination of a transition in $\delta_A$ and at most two return states in $R_{\mathrm{pop}}$ a constant number of times, running in time $O(|\delta_A| \cdot |R_{\mathrm{pop}}|^2) = \mathrm{poly}(N) = 2^{O(n_Q^2 n_\Gamma^2)} \subseteq \mathsf{EXPTIME}(L)$. $\square$

---

### Lemma 4 (Conditioned Summary Markov Chain $\mathcal{M}_{\mathrm{sum}}$ and Doob $h$-Transform Law Equivalence)

Define the live reachable state set and its duplicated state space:
$$S_{\mathrm{sum}} \;:=\; \bigl\{ u = (\hat{q}, \gamma, bel) \in \mathrm{Reach} \;\big|\; p_{\mathrm{ne}}(\hat{q}, \gamma) > 0 \bigr\}, \qquad S_{\mathrm{sum}}^{\pm} \;:=\; S_{\mathrm{sum}} \times \{\mathrm{ok}, \mathrm{bad}\}.$$
Note that $u_0 = (q_{0,c}, \bot_0, bel_0) \in S_{\mathrm{sum}}$ because $u_0 \in \mathrm{Reach}$ and $p_{\mathrm{ne}}(q_{0,c}, \bot_0) = 1 > 0$.

For each $u = (\hat{q}, \gamma, bel) \in S_{\mathrm{sum}}$ and each $u' = (\hat{q}', \gamma', bel') \in S_{\mathrm{sum}}$, define the unconditioned step weights for the four disjoint step types $e \in \{A, B, C_{\mathrm{ok}}, C_{\mathrm{bad}}\}$:
- $w(u, A, u') := \sum_{a :\, u \xrightarrow{a}_{\mathrm{loc}} u'} \mathbf{P}_A(u, a, u')$;
- $w(u, B, u') := \sum_{a, \gamma_-, bel_- :\, u \xrightarrow{a}_{\mathrm{push}} ((\gamma_-, bel_-), u')} \mathbf{P}_A(u, a, (\gamma_-, bel_-) u')$;
- $w(u, C_{\mathrm{ok}}, u') := \sum_{\substack{a, \gamma_-, bel_-, u_{\mathrm{top}}, r:\; u \xrightarrow{a}_{\mathrm{push}} ((\gamma_-, bel_-), u_{\mathrm{top}}) \\ (r, (\gamma_-, bel_-)) \xrightarrow{\ominus} u'}} \mathbf{P}_A(\cdot)\, q^{\mathrm{good}}_{u_{\mathrm{top}}, r}$;
- $w(u, C_{\mathrm{bad}}, u') := \sum_{\substack{a, \gamma_-, bel_-, u_{\mathrm{top}}, r:\; u \xrightarrow{a}_{\mathrm{push}} ((\gamma_-, bel_-), u_{\mathrm{top}}) \\ (r, (\gamma_-, bel_-)) \xrightarrow{\ominus} u'}} \mathbf{P}_A(\cdot)\, q^{\mathrm{bad}}_{u_{\mathrm{top}}, r}$.

Define the transition probabilities of the finite-state Markov chain $\mathcal{M}_{\mathrm{sum}}$ on $S_{\mathrm{sum}}^{\pm}$ (independent of $\mathrm{tag} \in \{\mathrm{ok}, \mathrm{bad}\}$):
$$P_{\mathcal{M}_{\mathrm{sum}}}\bigl((u, \mathrm{tag}), (u', \mathrm{ok})\bigr) \;:=\; \bigl(w(u, A, u') + w(u, B, u') + w(u, C_{\mathrm{ok}}, u')\bigr) \cdot \frac{p_{\mathrm{ne}}(\hat{q}', \gamma')}{p_{\mathrm{ne}}(\hat{q}, \gamma)},$$
$$P_{\mathcal{M}_{\mathrm{sum}}}\bigl((u, \mathrm{tag}), (u', \mathrm{bad})\bigr) \;:=\; w(u, C_{\mathrm{bad}}, u') \cdot \frac{p_{\mathrm{ne}}(\hat{q}', \gamma')}{p_{\mathrm{ne}}(\hat{q}, \gamma)}.$$

Now, for any infinite run $\rho = c_0 a_0 c_1 a_1 \cdots$ of $\mathcal{W}$ starting at $c_0$, define the **spine times** $0 = \tau_0 < \tau_1 < \tau_2 < \cdots$, spine triples $U_k = \mathrm{top}(c_{\tau_k}) \in \mathrm{Reach}$, and excursion tags $\mathrm{Tag}_k \in \{\mathrm{ok}, \mathrm{bad}\}$ inductively:
- $\tau_0 := 0$, $\mathrm{Tag}_0 := \mathrm{ok}$ (here $c_0$ is stable, $h(0) = 1$, and $h(t) \ge 1$ for all $t \ge 0$).
- Given $\tau_k$ with $c_{\tau_k}$ stable, $h(\tau_k) = d_k$, and $h(t) \ge d_k$ for all $t \ge \tau_k$:
  - Step $\tau_k \to \tau_k + 1$ cannot be a pop. If it is local (type $A$), set $\tau_{k+1} := \tau_k + 1$, $\mathrm{Tag}_{k+1} := \mathrm{ok}$.
  - If it is a push and $h(t) \ge d_k + 1$ for all $t \ge \tau_k + 1$ (type $B$), set $\tau_{k+1} := \tau_k + 1$, $\mathrm{Tag}_{k+1} := \mathrm{ok}$.
  - Otherwise, it is a push and $s_k := \inf\{t > \tau_k + 1 : h(t) = d_k\} < \infty$; configuration $c_{s_k}$ is transient and $c_{s_k + 1}$ is the stable configuration immediately after the unique $\ominus$-step. Set $\tau_{k+1} := s_k + 1$, and set $\mathrm{Tag}_{k+1} := \mathrm{ok}$ (type $C_{\mathrm{ok}}$) if $p(c_t) = \mathrm{true}$ for all $\tau_k < t < \tau_{k+1}$, else $\mathrm{Tag}_{k+1} := \mathrm{bad}$ (type $C_{\mathrm{bad}}$).

Then:
1. $\mathcal{M}_{\mathrm{sum}}$ is a genuine finite-state Markov chain (every row sums to $1$), and its support graph $G_{\mathrm{sum}} = (S_{\mathrm{sum}}^{\pm}, E_{\mathrm{sum}})$ where $((u, \mathrm{tag}), (u', \mathrm{tag}')) \in E_{\mathrm{sum}} \iff P_{\mathcal{M}_{\mathrm{sum}}}((u, \mathrm{tag}), (u', \mathrm{tag}')) > 0$ is determined **solely** by $\mathrm{Live}_{\mathcal{V}}$, $\mathrm{Reach}$, $\mathrm{Ret}_{\mathrm{good}}$, $\mathrm{Ret}_{\mathrm{bad}}$, and $\delta_A$ (without computing numerical values of $p_{\mathrm{ne}}, q^{\mathrm{good}}, q^{\mathrm{bad}}$).
2. With $\mathbb{P}_{\mathcal{W}}$-probability $1$, $(U_k, \mathrm{Tag}_k) \in S_{\mathrm{sum}}^{\pm}$ for all $k \ge 0$, and the process $((U_k, \mathrm{Tag}_k))_{k \ge 0}$ under $\mathbb{P}_{\mathcal{W}}$ has the **exact** probability law of the Markov chain $\mathcal{M}_{\mathrm{sum}}$ started from $(u_0, \mathrm{ok})$.

*Proof.*
**Row stochasticity and support.** Fix $u = (\hat{q}, \gamma, bel) \in S_{\mathrm{sum}}$. By Lemma 1(1), every outgoing push transition of $\widehat{\mathcal{V}}$ from $(\hat{q}, \gamma)$ lifts uniquely to $\mathcal{W}$, and every finite return excursion from $u_{\mathrm{top}}$ pops into a unique $r = (\hat{q}_2, \ell)$ whose $\ominus$-merge yields a unique $u' = (\hat{q}_2, \gamma_-, bel_2) \in \mathrm{Reach}$. Since $q^{\mathrm{good}}_{u_{\mathrm{top}}, r} + q^{\mathrm{bad}}_{u_{\mathrm{top}}, r} = q^{\mathrm{any}}_{u_{\mathrm{top}}, r}$, summing over all $u' \in S_{\mathrm{sum}}$ and using Lemma 1(3) (noting that terms with $u' \notin S_{\mathrm{sum}}$ have $p_{\mathrm{ne}}(\hat{q}', \gamma') = 0$ and contribute $0$!) gives
$$\sum_{u' \in S_{\mathrm{sum}}} \Bigl[ P_{\mathcal{M}_{\mathrm{sum}}}\bigl((u,\mathrm{tag}), (u',\mathrm{ok})\bigr) + P_{\mathcal{M}_{\mathrm{sum}}}\bigl((u,\mathrm{tag}), (u',\mathrm{bad})\bigr) \Bigr]$$
$$= \frac{1}{p_{\mathrm{ne}}(\hat{q}, \gamma)} \left[ \sum_{(\hat{q},\gamma,a,\hat{q}',\gamma') \in \widehat{\delta}_\natural} \widehat{\mathbf{P}}[\cdot]\, p_{\mathrm{ne}}(\hat{q}', \gamma') \;+\; \sum_{(\hat{q},\gamma,a,\hat{q}',\gamma'\gamma'') \in \widehat{\delta}_\sharp} \widehat{\mathbf{P}}[\cdot] \left( p_{\mathrm{ne}}(\hat{q}', \gamma'') + \sum_{\hat{q}_2 \in \widehat{Q}} q^*_{(\hat{q}', \gamma''), \hat{q}_2}\, p_{\mathrm{ne}}(\hat{q}_2, \gamma') \right) \right].$$
By conditioning on the first step from $(\hat{q}, \gamma)$ in $\widehat{\mathcal{V}}$ (and noting that pop transitions contribute $0$ to never dropping below height $1$), the bracketed expression equals $p_{\mathrm{ne}}(\hat{q}, \gamma)$ identically; dividing by $p_{\mathrm{ne}}(\hat{q}, \gamma) > 0$ gives $1$. Moreover, because every transition probability in $\delta_A$ and every $p_{\mathrm{ne}}$ on $S_{\mathrm{sum}}$ is strictly positive, $P_{\mathcal{M}_{\mathrm{sum}}}((u, \mathrm{tag}), (u', \mathrm{ok})) > 0$ iff $u \to u'$ via a local step, a push to $u'$, or a push-return via $\mathrm{Ret}_{\mathrm{good}}$, and $P_{\mathcal{M}_{\mathrm{sum}}}((u, \mathrm{tag}), (u', \mathrm{bad})) > 0$ iff $u \to u'$ via a push-return via $\mathrm{Ret}_{\mathrm{bad}}$. This proves (1).

**Exact cylinder law equivalence.** Fix any $m \ge 1$, any sequence of triples $u_0, u_1, \dots, u_m \in \mathrm{Reach}$ (starting at $u_0 = (q_{0,c}, \bot_0, bel_0)$), and any step-type vector $\mathbf{e} = (e_0, \dots, e_{m-1}) \in \{A, B, C_{\mathrm{ok}}, C_{\mathrm{bad}}\}^m$. Define **$\mathcal{F}_t$-adapted stopping times** $0 = \sigma_0 < \sigma_1 < \dots < \sigma_m \le \infty$ (with zero lookahead!) inductively: $\sigma_0 := 0$; given $\sigma_k < \infty$ at height $d_k = h(\sigma_k)$,
- if $e_k = A$ (resp. $e_k = B$), set $\sigma_{k+1} := \sigma_k + 1$ if step $\sigma_k \to \sigma_k + 1$ is local (resp. a push), else $\sigma_{k+1} := \infty$;
- if $e_k \in \{C_{\mathrm{ok}}, C_{\mathrm{bad}}\}$, if step $\sigma_k \to \sigma_k + 1$ is a push and $s_k := \inf\{t > \sigma_k + 1 : h(t) = d_k\} < \infty$ and the excursion $(\sigma_k, s_k + 1)$ stays in $p$ (for $C_{\mathrm{ok}}$) or visits $\neg p$ (for $C_{\mathrm{bad}}$), set $\sigma_{k+1} := s_k + 1$, else $\sigma_{k+1} := \infty$.

We claim the **exact event identity**
$$E(u_0, \dots, u_m; \mathbf{e}) \;:=\; \bigl\{\forall\, 0 \le k \le m:\; U_k = u_k \;\text{ and }\; \forall\, 0 \le k < m:\; \text{spine step } k \text{ has type } e_k\bigr\}$$
$$=\; \bigl\{\sigma_m < \infty,\;\; \forall\, 0 \le k \le m:\; \mathrm{top}(c_{\sigma_k}) = u_k,\;\; \text{and } \forall\, t \ge \sigma_m:\; h(t) \ge h(\sigma_m)\bigr\}.$$
Indeed, ($\subseteq$) follows immediately by induction on $k$ since $\sigma_k = \tau_k$ and $h(t) \ge h(\tau_m)$ for all $t \ge \tau_m$. For ($\supseteq$), observe that on $\{\sigma_m < \infty\}$, the heights $h(\sigma_0) \le h(\sigma_1) \le \dots \le h(\sigma_m)$ are non-decreasing, and inside each segment $[\sigma_k, \sigma_{k+1}]$ we have $h(t) \ge h(\sigma_k)$ (with $h(t) \ge h(\sigma_k) + 1$ strictly inside any Type $C$ excursion). Combined with $h(t) \ge h(\sigma_m)$ for all $t \ge \sigma_m$, this implies $h(t) \ge h(\sigma_k)$ for all $t \ge \sigma_k$ and every $k \le m$, and whenever $e_k = B$, $h(t) \ge h(\sigma_{k+1}) = h(\sigma_k) + 1$ for all $t \ge \sigma_{k+1}$ (so that push genuinely never returns). Induction on $k = 0, \dots, m$ therefore yields $\tau_k = \sigma_k$ and spine step $k$ has type $e_k$.

Now apply the strong Markov property of $\mathcal{W}$ at the genuine stopping times $\sigma_0, \sigma_1, \dots, \sigma_m$:
- At $\sigma_m$, by Lemma 1(2), the conditional probability of $\{\forall\, t \ge \sigma_m : h(t) \ge h(\sigma_m)\}$ given $\mathcal{F}_{\sigma_m}$ on $\{\sigma_m < \infty, \mathrm{top}(c_{\sigma_m}) = u_m\}$ is identically $p_{\mathrm{ne}}(\hat{q}_m, \gamma_m)$.
- By induction on $k = 0, \dots, m-1$, on the $\mathcal{F}_{\sigma_k}$-measurable event $\{\sigma_k < \infty,\; \forall\, j \le k:\; \mathrm{top}(c_{\sigma_j}) = u_j\}$, the transition from $\sigma_k$ to $\sigma_{k+1}$ for fixed $e_k$ never reads below height $h(\sigma_k)$, depends solely on $\mathrm{top}(c_{\sigma_k}) = u_k$ (for $e_k \in \{C_{\mathrm{ok}}, C_{\mathrm{bad}}\}$, note that $c_{s_k}$ is transient so $p(c_{s_k}) = \mathrm{true}$, whence $\forall\, \sigma_k < t < s_k + 1 : p(c_t) = \mathrm{true}$ coincides exactly with the definition of $q^{\mathrm{good}}$), and has conditional probability identically equal to $w(u_k, e_k, u_{k+1})$.

Hence
$$\mathbb{P}_{\mathcal{W}}\bigl(E(u_0, \dots, u_m; \mathbf{e})\bigr) \;=\; \left(\prod_{k=0}^{m-1} w(u_k, e_k, u_{k+1})\right) \cdot p_{\mathrm{ne}}(\hat{q}_m, \gamma_m).$$
In particular, if $p_{\mathrm{ne}}(\hat{q}_k, \gamma_k) = 0$ for some $k \le m$, applying the same identity at prefix length $k$ shows $\mathbb{P}_{\mathcal{W}}(U_k = u_k) = 0$; taking a countable union over all $k \ge 0$ and all $u \in \mathrm{Reach} \setminus S_{\mathrm{sum}}$ proves $\mathbb{P}_{\mathcal{W}}(\forall\, k \ge 0 : U_k \in S_{\mathrm{sum}}) = 1$.

Finally, for any sequence $(u_0, \mathrm{tag}_0), (u_1, \mathrm{tag}_1), \dots, (u_m, \mathrm{tag}_m) \in S_{\mathrm{sum}}^{\pm}$ with $\mathrm{tag}_0 = \mathrm{ok}$, the events $E(u_0, \dots, u_m; \mathbf{e})$ are pairwise disjoint across $\mathbf{e} \in \{A, B, C_{\mathrm{ok}}, C_{\mathrm{bad}}\}^m$. Inserting the telescoping identity $\frac{p_{\mathrm{ne}}(\hat{q}_m, \gamma_m)}{p_{\mathrm{ne}}(\hat{q}_0, \bot_0)} = \prod_{k=0}^{m-1} \frac{p_{\mathrm{ne}}(\hat{q}_{k+1}, \gamma_{k+1})}{p_{\mathrm{ne}}(\hat{q}_k, \gamma_k)}$ (using $p_{\mathrm{ne}}(\hat{q}_0, \bot_0) = 1$) and summing over all $\mathbf{e} = (e_0, \dots, e_{m-1})$ compatible with $(\mathrm{tag}_1, \dots, \mathrm{tag}_m)$ (i.e., $e_k \in \{A, B, C_{\mathrm{ok}}\}$ if $\mathrm{tag}_{k+1} = \mathrm{ok}$, and $e_k = C_{\mathrm{bad}}$ if $\mathrm{tag}_{k+1} = \mathrm{bad}$):
$$\mathbb{P}_{\mathcal{W}}\bigl(\forall\, 0 \le k \le m:\; (U_k, \mathrm{Tag}_k) = (u_k, \mathrm{tag}_k)\bigr) \;=\; \prod_{k=0}^{m-1} P_{\mathcal{M}_{\mathrm{sum}}}\bigl((u_k, \mathrm{tag}_k), (u_{k+1}, \mathrm{tag}_{k+1})\bigr).$$
Since cylinder sets form a $\pi$-system generating the product $\sigma$-algebra on $(S_{\mathrm{sum}}^{\pm})^{\mathbb{N}}$, Carathéodory's uniqueness theorem yields (2). $\square$

---

### Lemma 5 (Exact Safe-BSCC Criterion and Completion of Theorem 2)

Define the safe subset of $\mathcal{M}_{\mathrm{sum}}$:
$$P_{\mathrm{safe}} \;:=\; \bigl\{ (u, \mathrm{ok}) \in S_{\mathrm{sum}}^{\pm} \;\big|\; p(u) = \mathrm{true} \bigr\}.$$
Then:
$$\mathbb{P}_{\mathcal{W}}(\Diamond\Box p) = 0 \;\Longleftrightarrow\; \text{no BSCC } C \text{ of } G_{\mathrm{sum}} \text{ reachable from } (u_0, \mathrm{ok}) \text{ satisfies } C \subseteq P_{\mathrm{safe}}.$$

*Proof.*
Let $\rho = c_0 a_0 c_1 \cdots$ be any infinite run of $\mathcal{W}$ with spine process $((U_k, \mathrm{Tag}_k))_{k \ge 0}$. We claim:
$$\rho \models \Diamond\Box p \;\Longleftrightarrow\; ((U_k, \mathrm{Tag}_k))_{k \ge 0} \models \Diamond\Box P_{\mathrm{safe}}.$$
- ($\Rightarrow$): If there exists $T \in \mathbb{N}$ such that $p(c_t) = \mathrm{true}$ for all $t \ge T$, then since $\tau_k \ge k$, for every $k \ge T + 1$ we have $\tau_k > \tau_{k-1} \ge T$. Hence $p(U_k) = p(c_{\tau_k}) = \mathrm{true}$, and every intermediate configuration $c_t$ ($\tau_{k-1} < t < \tau_k$) has $t > T$ and satisfies $p(c_t) = \mathrm{true}$, so $\mathrm{Tag}_k = \mathrm{ok}$. Thus $(U_k, \mathrm{Tag}_k) \in P_{\mathrm{safe}}$ for all $k \ge T + 1$.
- ($\Leftarrow$): If there exists $K \in \mathbb{N}$ such that $(U_k, \mathrm{Tag}_k) \in P_{\mathrm{safe}}$ for all $k \ge K$, then for every $t \ge \tau_K$, pick the unique $k \ge K$ with $\tau_k \le t < \tau_{k+1}$. If $t = \tau_k$, then $p(c_t) = p(U_k) = \mathrm{true}$ since $(U_k, \mathrm{Tag}_k) \in P_{\mathrm{safe}}$. If $\tau_k < t < \tau_{k+1}$, then since $(U_{k+1}, \mathrm{Tag}_{k+1}) \in P_{\mathrm{safe}}$ we have $\mathrm{Tag}_{k+1} = \mathrm{ok}$, which by definition means $p(c_t) = \mathrm{true}$ for every $\tau_k < t < \tau_{k+1}$. Thus $\rho \models \Diamond\Box p$.

By Lemma 4(2), $\mathbb{P}_{\mathcal{W}}(\Diamond\Box p) = \mathbb{P}_{\mathcal{M}_{\mathrm{sum}}}(\Diamond\Box P_{\mathrm{safe}})$. Because $\mathcal{M}_{\mathrm{sum}}$ is a **finite-state** Markov chain, with probability $1$ a run started at $(u_0, \mathrm{ok})$ eventually enters some BSCC $C$ of its support graph $G_{\mathrm{sum}}$ reachable from $(u_0, \mathrm{ok})$ and thereafter visits every state of $C$ infinitely often while never leaving $C$. Consequently:
- If some reachable BSCC $C$ satisfies $C \subseteq P_{\mathrm{safe}}$, then $\mathbb{P}_{\mathcal{M}_{\mathrm{sum}}}(\Diamond\Box P_{\mathrm{safe}}) \ge \mathbb{P}_{\mathcal{M}_{\mathrm{sum}}}(\text{reach } C) > 0$.
- If every reachable BSCC $C$ contains at least one state $x_C \notin P_{\mathrm{safe}}$, then almost surely the run visits $S_{\mathrm{sum}}^{\pm} \setminus P_{\mathrm{safe}}$ infinitely often, so $\mathbb{P}_{\mathcal{M}_{\mathrm{sum}}}(\Diamond\Box P_{\mathrm{safe}}) = 0$.

**Algorithm and Total Complexity (Proof of Theorem 2).**
1. Compute $\mathrm{Live}_{\mathcal{V}}$ on $\mathcal{V}$ alone via Lemma 2: deterministic time $2^{O(n_Q^2 n_\Gamma \log(n_Q n_\Gamma))} \cdot \mathrm{poly}(L) \subseteq \mathsf{EXPTIME}(L)$.
2. Construct $\mathcal{W} = \mathcal{V}_{\mathcal{A}(\mathcal{V})}$ and compute $\mathrm{Ret}_{\mathrm{any}}$, $\mathrm{Ret}_{\mathrm{good}}$, $\mathrm{Ret}_{\mathrm{bad}}$, and $\mathrm{Reach}$ via Lemma 3: deterministic time $\mathrm{poly}(N) = 2^{O(n_Q^2 n_\Gamma^2)} \subseteq \mathsf{EXPTIME}(L)$.
3. Construct the directed graph $G_{\mathrm{sum}}$ on $S_{\mathrm{sum}}^{\pm}$ (at most $2 |S_{\mathrm{st}}| = 2^{O(n_Q^2 n_\Gamma^2)}$ vertices) using Lemma 4(1) in time $\mathrm{poly}(N)$.
4. Find all vertices reachable from $(u_0, \mathrm{ok})$ in $G_{\mathrm{sum}}$, decompose them into strongly connected components via Tarjan's linear-time algorithm, identify all BSCCs (SCCs with no outgoing edge to another SCC), and accept iff no reachable BSCC is contained in $P_{\mathrm{safe}}$ (Lemma 5): deterministic time $O(|S_{\mathrm{sum}}^{\pm}| + |E_{\mathrm{sum}}|) = \mathrm{poly}(N) = 2^{O(n_Q^2 n_\Gamma^2)}$.

The total deterministic running time is $2^{O(n_Q^2 n_\Gamma^2)} \cdot \mathrm{poly}(L) \subseteq \mathsf{EXPTIME}(L)$, proving Theorem 2. $\square$

### Proof of Theorem 1
- **Upper bound (`EXPTIME`):** Apply [BHL16, Theorems 5 and 15] to reduce `FF`- and `IF`-diagnosability to $\mathcal{W} \models \mathbb{P}^{=0}(\Diamond\Box(\nu_f \land \nu_u))$ and `IA`-diagnosability to $\mathcal{W} \models \mathbb{P}^{=0}(\Diamond\Box(\nu_u \land \nu_w))$. Both predicates $p_{\mathrm{FF}} = \nu_f \land \nu_u$ and $p_{\mathrm{IA}} = \nu_u \land \nu_w$ depend solely on $(q, \gamma, bel) \in S_{\mathrm{st}}$ (and are `true` on transient configurations) and are decidable in polynomial time from $(q, \gamma, bel)$, so Theorem 2 decides all three problems in `EXPTIME`.
- **Lower bound (`EXPTIME`-hard):** Established by [BHL16, Theorem 16] (detailed in [Lef18, Theorem 5.4]) via polynomial-time reduction from VPA universality ([AM04]). $\square$

---

## 4. Computational Verification (`verify.py`)

The companion script [verify.py](file:///Users/kolin/Documents/open-math/targets/bertrand-concur2016.37-popvpa-diag/verify.py) implements the full construction ($\widehat{\mathcal{V}}$, $\mathcal{A}(\mathcal{V})$, $\mathcal{V}_{\mathcal{A}(\mathcal{V})}$, exact polynomial operator $F_{\mathcal{V}}$, Horn-clause saturation for $\mathrm{Ret}_{\mathrm{any}}/\mathrm{Ret}_{\mathrm{good}}/\mathrm{Ret}_{\mathrm{bad}}/\mathrm{Reach}$, $G_{\mathrm{sum}}$ on $S_{\mathrm{sum}} \times \{\mathrm{ok}, \mathrm{bad}\}$, and Tarjan safe-BSCC test) in **pure Python standard-library exact rational arithmetic** (`fractions.Fraction`, zero floating-point operations) and executes 7 independent verification suites:

1. **Suite 1 (Published Benchmarks):** Verifies [BHL16, Figure 4 / Example 12] and [Lef18, Figure 5.2 / Example 5.3] under both masks $P_1$ (non-diagnosable, `|Reach| = 55` for Fig. 4) and $P_2$ (`FF`/`IF`/`IA`-diagnosable, `|Reach| = 39` for Fig. 4), plus [BHL16, Figure 2 Left] (`FF = IF = True`, `IA = False`) and [BHL16, Figure 2 Right] (`FF = IF = IA = True`).
2. **Suite 2 (Infinite-Stack Phase Transition):** Tests a parametric biased random-walk `POpVPA` for $\alpha \in \{1/3, 1/2, 2/3, 3/5\}$ with identical underlying graph, verifying the sharp phase transition at $\alpha = 1/2$ where $p_{\mathrm{ne}}(q_{f1}, g)$ switches from $0$ (`FF = IA = True`) to $(2\alpha - 1)/\alpha > 0$ (`FF = IA = False`).
3. **Suite 3 (Necessity of `Type C-bad` Excursion Tagging):** Constructs a 10-state `POpVPA` (`TypeCBadTrap_Sharp`) with a reachable BSCC of $\mathcal{M}_{\mathrm{sum}}$ on `qc1` where **every** spine vertex $u$ satisfies $p_{\mathrm{IA}}(u) = \mathrm{true}$, yet a push-and-return excursion transiently drops tag $W$ and places $(u, \mathrm{bad})$ inside the BSCC, proving that `Type C-bad` edges are essential and correctly yielding `IA = True`.
4. **Suite 4 (Exact `Fraction` Doob $h$-Transform & Spine-Cylinder Law Equivalence):** On a multi-symbol `POpVPA` (`DoobExactRational`, $24$ states in $\mathcal{M}_{\mathrm{sum}}$) with both live ($p_{\mathrm{ne}} = 1/3$) and terminating ($p_{\mathrm{ne}} = 0$) stack symbols, solves $q^{\mathrm{any}}, q^{\mathrm{good}}, q^{\mathrm{bad}}$ in exact `Fraction` arithmetic and verifies: (i) Lemma 1(3) projection invariance $\sum_\ell q^{\mathrm{any}}((q,\gamma,bel),(q_2,\ell)) = q^*_{(q,\gamma),q_2}$, (ii) exact row-stochasticity $\sum_y P_{\mathcal{M}_{\mathrm{sum}}}(x, y) = 1$ for every state, (iii) exact support equality with $G_{\mathrm{sum}}$, and (iv) exact probability equality across all $31$ length-$4$ spine cylinders against direct stopping-time enumeration multiplied by tail $p_{\mathrm{ne}}$ (for both `pred_FF` and `pred_IA`).
5. **Suite 5 (Multi-Exit Irrational $q^*$ Certified by Pure Rational ETR Witness):** Builds a coupled 2-exit `POpVPA` whose exact return probabilities lie in $\mathbb{Q}(\sqrt{11}) \setminus \mathbb{Q}$ (discriminant $44$), and certifies $p_{\mathrm{ne}}(a, g) > 0$ and $p_{\mathrm{ne}}(b, g) > 0$ via an explicit rational ETR pre-fixed-point $y \ge 0$ satisfying $F_{\mathcal{V}}(y) \le y$ and $\sum_r y_{a,g,r} = \sum_r y_{b,g,r} = 7/10 < 1$.
6. **Suite 6 (Unobservable & Push Top-Rewriting + Infinite-Stack `FF` vs `IA` Separation):** Simultaneously exercises unobservable local top-rewriting, push lower-symbol rewriting, and an unbounded-stack separation with `FF = IF = True` and `IA = False` (`|Reach| = 15`, `|S_sum| = 15`).
7. **Suite 7 (`CONCUR 2016` Theorem 16 Reduction Instances):** Runs the exact `EXPTIME` algorithm on the $V'$ and $V''$ reduction instances of [BHL16, Theorem 16] / [Lef18, Theorem 5.4] for universal and non-universal VPAs (4 instances), verifying exact agreement on both `FF`/`IF` and `IA` (with explicit rational ETR pre-fixed-point certificates in the `ia_mode=True` instances).

---

## 5. References

- **[AM04]** R. Alur and P. Madhusudan. *Visibly pushdown languages*. In *Proc. 36th Annual ACM Symposium on Theory of Computing (STOC 2004)*, pp. 202–211, ACM, 2004. DOI: `10.1145/1007352.1007390`.
- **[BHL16]** N. Bertrand, S. Haddad, and E. Lefaucheux. *Diagnosis in infinite-state probabilistic systems*. In *Proc. 27th International Conference on Concurrency Theory (CONCUR 2016)*, *LIPIcs*, Vol. 59, Article 37, pp. 37:1–37:15, Schloss Dagstuhl, 2016. DOI: `10.4230/LIPIcs.CONCUR.2016.37`. Long version: HAL `hal-01334218`, 2016.
- **[Can88]** J. Canny. *Some algebraic and geometric computations in PSPACE*. In *Proc. 20th Annual ACM Symposium on Theory of Computing (STOC 1988)*, pp. 460–469, ACM, 1988. DOI: `10.1145/62212.62257`.
- **[EY09]** K. Etessami and M. Yannakakis. *Recursive Markov chains, stochastic grammars, and monotone systems of nonlinear equations*. *Journal of the ACM*, **56**(1), Article 1, pp. 1–66, 2009. DOI: `10.1145/1462153.1462154`.
- **[EY12]** K. Etessami and M. Yannakakis. *Model checking of recursive probabilistic systems*. *ACM Transactions on Computational Logic*, **13**(2), Article 12, pp. 1–40, 2012. DOI: `10.1145/2159531.2159534`.
- **[Lef18]** E. Lefaucheux. *Controlling Information in Probabilistic Systems*. PhD Thesis, Université de Rennes 1, September 2018. HAL `tel-01946840`.
- **[Ren92]** J. Renegar. *On the computational complexity and geometry of the first-order theory of the reals. Part I: Introduction. Preliminaries. The geometry of semi-algebraic sets. The decision problem for the existential theory of the reals*. *Journal of Symbolic Computation*, **13**(3):255–299, 1992. DOI: `10.1016/S0747-7171(10)80003-3`.
- **[WGK23]** T. Winkler, C. Gehnen, and J.-P. Katoen. *Model checking temporal properties of recursive probabilistic programs*. *Logical Methods in Computer Science*, **19**(4), Article 24, 2023. DOI: `10.46298/lmcs-19(4:24)2023` (`arXiv:2111.03501v6`; conf. *FoSSaCS 2022*, *LNCS* 13242, pp. 449–469, DOI: `10.1007/978-3-030-99253-8_23`).
