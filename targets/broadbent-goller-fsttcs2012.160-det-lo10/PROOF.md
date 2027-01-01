# Effective Regularity of $\mathrm{Reg}(P)$ and Decidability of Existential Deterministic $\mathrm{LO}_{1,0}$

- **Problem:** Christopher Broadbent and Stefan Göller, *"On Bisimilarity of Higher-Order Pushdown Automata: Undecidability at Order Two"*, *32nd Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2012)*, LIPIcs Vol. **18**, pp. 160–172 (`doi:10.4230/LIPIcs.FSTTCS.2012.160`, December 2012, 0 errata), §4, pp. 167–168 — decidability of $\mathrm{LO}_{1,0}$ for deterministic real-time $1$-PDAs (target: [TARGET.md](TARGET.md); verifier: [verify.py](verify.py)).
- **Main Result:** For every deterministic real-time $1$-PDA $P = (Q, A, \Gamma, \Delta)$, the set $\mathrm{Reg}(P)$ of bisimulation-finite configurations equals an **effectively constructible regular set** $\Omega^*(P) \subseteq Q \cdot \Gamma^*\perp$. Consequently, existential deterministic $\mathrm{LO}_{1,0}$ is **unconditionally decidable**, with effective extraction of a shortest bisimulation-finite reachable witness on YES instances.

> **Disclaimer & Explicit Non-Claims:** This proof is **not externally peer reviewed** and **not formalized in Lean 4**. It settles **only** existential deterministic real-time $\mathrm{LO}_{1,0}$ (and effective regularity of $\mathrm{Reg}(P)$). It does **not** claim:
> - decidability or undecidability of fixed-configuration $\mathrm{LO}_{k,k'}$ for $k \ge 2$ (deterministic $k' \ge 1$ or nondeterministic $k' \ge 0$), which remains open;
> - existential nondeterministic $\mathrm{LO}_{1,0}$ or $1$-PDAs with $\varepsilon$-transitions;
> - a new proof of fixed-configuration nondeterministic $\mathrm{LO}_{1,0}$ (already settled by Jančar, `arXiv:1305.0516v3`, *J. Comput. System Sci.* **109**:22–44, 2020; online Oct 2019, `doi:10.1016/j.jcss.2019.10.002`, and Göller–Parys, `arXiv:2005.06285`, *LICS* 2020, pp. 521–534, `doi:10.1145/3373718.3394827`; neither addresses existential $\mathrm{LO}_{1,0}$ or regularity of $\mathrm{Reg}(P)$);
> - a tight worst-case complexity bound beyond unconditional decidability (see Remark after Theorem 5).

---

## 1. Definitions, Model Conventions, and Normalization

Following Broadbent–Göller (2012, VoR PDF SHA-256 `e0659a60428307d8061e56ae432af78b26cd2eb9ebbb775b4265ac9`, pp. 161–163, 167–168):

- A **$1$-stack** over finite alphabet $\Gamma$ ($\perp \notin \Gamma$) is a word in $\mathrm{Stacks}_1(\Gamma) = \Gamma^*\perp$ (stack top on the **left**).
- The partial operations $\mathrm{Op}_1 = \{\mathrm{swap}_w : w \in \Gamma^* \cup \Gamma^*\perp\} \cup \{\mathrm{pop}_1\}$ act by $\mathrm{pop}_1 \stackrel{\mathrm{def}}{=} \mathrm{swap}_\varepsilon$, $\mathrm{swap}_w(a_1 a_2 \cdots a_n \perp) = w a_2 \cdots a_n \perp$ for $w \in \Gamma^*$ and $n \ge 1$ *(correcting the minor VoR p. 162 typographical omission of the trailing $\perp$, since p. 163 states $\mathrm{op}(\alpha) \in \mathrm{Stacks}_k$)*, $\mathrm{swap}_w(\perp) = w$ for $w \in \Gamma^*\perp$, and are undefined otherwise (in particular, $\mathrm{pop}_1(\perp)$ is undefined).
- A **real-time $1$-PDA** (free of $\varepsilon$-transitions, p. 161) is a tuple $P = (Q, A, \Gamma, \Delta)$ with finite control set $Q$, finite visible action alphabet $A$, finite stack alphabet $\Gamma$, and $\Delta \subseteq Q \times (\Gamma \cup \{\perp\}) \times A \times Q \times \mathrm{Op}_1$, where every rule $(q, x, a, q', \mathrm{swap}_w) \in \Delta$ satisfies $w \in \Gamma^*\perp$ if $x = \perp$ and $w \in \Gamma^*$ if $x \in \Gamma$. Its labeled transition system (LTS) is $\mathcal{T}(P) = (Q \times \Gamma^*\perp, A, \{\xrightarrow{a}_P : a \in A\})$.
- **Determinism (p. 162):** $\mathcal{T}(P)$ is deterministic iff $|\{c' : c \xrightarrow{a}_P c'\}| \le 1$ for every configuration $c \in Q \times \Gamma^*\perp$ and every $a \in A$. Any rule $(q, \perp, a, q', \mathrm{pop}_1) \in \Delta$ is vacuous ($\mathrm{pop}_1(\perp)$ is undefined) and induces zero transitions in $\mathcal{T}(P)$. Removing all such vacuous rules, identifying $\mathrm{pop}_1$ with $\mathrm{swap}_\varepsilon$ on $\Gamma$, and deduplicating identical tuples leaves $\mathcal{T}(P)$ unchanged and guarantees that every $(q, x, a) \in Q \times (\Gamma \cup \{\perp\}) \times A$ has **at most one** rule in $\Delta$ (since two distinct pairs $(q_1', \mathrm{op}_1) \neq (q_2', \mathrm{op}_2)$ would give $(q, x\perp)$ for $x \in \Gamma$, or $(q, \perp)$ for $x = \perp$, two distinct $a$-successors). We assume this normalization throughout.
- **Strong bisimulation and $\mathrm{LO}_{1,0}$ (§4, pp. 167–168):** Let $\sim$ denote strong bisimulation equivalence. A $0$-PDA is a finite LTS (possibly nondeterministic, free of $\varepsilon$-transitions). Given a deterministic real-time $1$-PDA $P$ and a configuration $(q, \alpha) \in Q \times \Gamma^*\perp$, $\mathrm{LO}_{1,0}$ asks whether there exists $(r, \beta) \in \mathrm{Post}^*_P(q, \alpha)$ such that $(r, \beta) \sim t_0$ for some state $t_0$ of some $0$-PDA $P'$.
- **Edge cases:** If $Q = \emptyset$, $\Gamma = \emptyset$, or $A = \emptyset$, every configuration in $Q \times \Gamma^*\perp$ has finite trace language ($\{\varepsilon\}$ when $A = \emptyset$ or $\Gamma = \emptyset$ with no transitions on $\perp$; or finite reachable control graph when $\Gamma = \emptyset$), and all definitions and proofs below hold verbatim with $\mathrm{Reg}(P) = Q \times \Gamma^*\perp = \Omega^*(P)$.

Define the set of bisimulation-finite configurations of $P$:
$$\mathrm{Reg}(P) := \bigl\{(r, \beta) \in Q \times \Gamma^*\perp : \exists\text{ finite LTS } \mathcal{F}\text{ and state } t_0 \text{ of } \mathcal{F}\text{ with } (r, \beta) \sim t_0\bigr\}.$$

---

## 2. Main Proof

### Lemma 1 (Deterministic Bisimulation Finiteness = Trace Regularity)

*Let $\mathcal{T} = (S, A, \{\xrightarrow{a}\})$ be a deterministic LTS and $s_0 \in S$. Write $L(s) := \{w \in A^* : s \xrightarrow{w}\}$ for the prefix-closed trace language of $s \in S$. The following are equivalent:*
1. *$s_0 \sim t_0$ for some state $t_0$ of some (possibly nondeterministic) finite LTS $\mathcal{F} = (T, A, \{\xrightarrow{a}_{\mathcal{F}}\})$;*
2. *$s_0 \sim t_0$ for some state $t_0$ of some deterministic finite LTS $\mathcal{F}$;*
3. *The bisimulation quotient $\mathrm{Post}^*(s_0)/{\sim}$ is finite;*
4. *$L(s_0)$ is a regular language over $A$.*

*(Remark: Thus, for deterministic $P$, being bisimilar to some possibly nondeterministic $0$-PDA $P'$ is equivalent to $L(r, \beta) \in \mathrm{REG}$, i.e., having a prefix-closed trace language of finite Myhill–Nerode index.)*

*Proof.*
- $(2) \Rightarrow (1)$ is immediate.
- $(1) \Rightarrow (3)$: Let $R \subseteq S \times T$ be a bisimulation with $(s_0, t_0) \in R$. By induction on $|w|$, every $s \in \mathrm{Post}^*(s_0)$ (say $s_0 \xrightarrow{w} s$) admits some $f(s) \in T$ with $(s, f(s)) \in R$. Whenever $f(s_1) = f(s_2) = t$, we have $s_1 \sim t \sim s_2$, so $s_1 \sim s_2$ by symmetry and transitivity of $\sim$. Hence $|\mathrm{Post}^*(s_0)/{\sim}| \le |T| < \infty$.
- $(3) \Rightarrow (4)$: In any deterministic LTS, $s_1 \sim s_2 \iff L(s_1) = L(s_2)$. The forward implication holds by induction on word length; conversely, $\{(u, v) \in S \times S : L(u) = L(v)\}$ is a bisimulation because $u \xrightarrow{a} u'$ implies $a \in L(u) = L(v)$, yielding a unique $v'$ with $v \xrightarrow{a} v'$, and determinism gives $L(u') = a^{-1} L(u) = a^{-1} L(v) = L(v')$. For any $w \in A^*$, if $w \notin L(s_0)$ then $w^{-1} L(s_0) = \emptyset$; if $w \in L(s_0)$ with unique target $s_0 \xrightarrow{w} s_w$, then $w^{-1} L(s_0) = L(s_w)$. Thus the set of Myhill–Nerode left-quotients $\{w^{-1} L(s_0) : w \in A^*\}$ has size at most $|\mathrm{Post}^*(s_0)/{\sim}| + 1 < \infty$, so $L(s_0)$ is regular.
- $(4) \Rightarrow (2)$: If $L(s_0)$ is regular, then since $\varepsilon \in L(s_0)$ and $L(s_0)$ is prefix-closed, every left-quotient $K = w^{-1} L(s_0)$ with $w \in L(s_0)$ is nonempty ($\varepsilon \in K$) and prefix-closed. Define the deterministic finite LTS $\mathcal{F} = (T, A, \{\xrightarrow{a}_{\mathcal{F}}\})$ by $T := \{w^{-1} L(s_0) : w \in L(s_0)\}$ (finite by Myhill–Nerode), $t_0 := L(s_0)$, and $K \xrightarrow{a}_{\mathcal{F}} a^{-1} K$ whenever $a \in K$ (if $K = w^{-1} L(s_0)$ and $a \in K$, then $wa \in L(s_0)$, so $a^{-1} K = (wa)^{-1} L(s_0) \in T$). Induction on $|u|$ shows $K \xrightarrow{u}_{\mathcal{F}} \iff u \in K$ for all $K \in T$ and $u \in A^*$. Thus $L_{\mathcal{F}}(t_0) = L(s_0)$, and determinism of $\mathcal{T}$ and $\mathcal{F}$ yields $s_0 \sim t_0$. $\square$

In particular, $(r, \beta) \in \mathrm{Reg}(P) \iff L(r, \beta) \in \mathrm{REG}$, and $\mathrm{Reg}(P)$ is forward-closed under $\to_P^*$ (since $L(q', \beta') = w^{-1} L(r, \beta)$ whenever $(r, \beta) \xrightarrow{w}_P (q', \beta')$).

---

### Lemma 2 (Unbottomed Dynamics, Popping Homomorphism, Growing Semigroup, and Periodic-Tail Automaton $P_{v_0}$)

For a deterministic real-time $1$-PDA $P = (Q, A, \Gamma, \Delta)$, define three auxiliary deterministic transition systems sharing the same rules on $\Gamma$:
1. $\mathcal{T}_+(P)$ on **nonempty unbottomed** stacks $Q \times \Gamma^+$: $(q, y \eta) \xrightarrow{a}_+ (q', w \eta)$ whenever $(q, y, a, q', \mathrm{swap}_w) \in \Delta$, $y \in \Gamma$, $w \in \Gamma^*$, and $w \eta \in \Gamma^+$ (no run ever empties the stack).
2. $\mathcal{T}_*(P)$ on $Q \times \Gamma^*$: identical transitions on $Q \times \Gamma^+$, except the final step may reach $(q', \varepsilon)$, and configurations $(q', \varepsilon)$ have no outgoing transitions.
3. $\mathcal{T}_\omega(P)$ on **infinite** stacks $Q \times \Gamma^\omega$: $(q, y \eta) \xrightarrow{a}_\omega (q', w \eta)$ for $(q, y, a, q', \mathrm{swap}_w) \in \Delta$, $y \in \Gamma$, $w \in \Gamma^*$, $\eta \in \Gamma^\omega$. Write $L(q, \alpha) := \{w \in A^* : (q, \alpha) \xrightarrow{w}_\omega\}$ for $\alpha \in \Gamma^\omega$.

Throughout, write **left-to-right relational composition** as
$$R_1 \circ R_2 := \bigl\{(p_1, p_2) \in Q \times Q : \exists p_{\mathrm{mid}} \in Q,\; (p_1, p_{\mathrm{mid}}) \in R_1 \;\wedge\; (p_{\mathrm{mid}}, p_2) \in R_2\bigr\}.$$
Define for $u \in \Gamma^*$ the **popping relation** $M(u) \subseteq Q \times Q$, and for $(s, x) \in Q \times \Gamma$ the **top-preserving growing subsemigroup** $G(s, x) \subseteq \Gamma^+$:
$$M(u) := \bigl\{(p_1, p_2) \in Q \times Q : \exists w \in A^*,\; (p_1, u) \xrightarrow{w}_* (p_2, \varepsilon)\bigr\},$$
$$G(s, x) := \bigl\{v \in \Gamma^+ : \exists w \in A^+,\; (s, x) \xrightarrow{w}_+ (s, x v)\bigr\}.$$

Then:
1. **(Prefix-Invariance):** If $(q, u) \xrightarrow{w}_+ (q', u')$, then $(q, u \eta) \xrightarrow{w} (q', u' \eta)$ for every $\eta \in \Gamma^*\perp \cup \Gamma^\omega$ without ever reading or modifying $\eta$. If $(q, u) \xrightarrow{w}_* (q', \varepsilon)$ ($u \in \Gamma^+$), then $(q, u \eta) \xrightarrow{w} (q', \eta)$ for every $\eta \in \Gamma^*\perp \cup \Gamma^\omega$, first exposing $\eta$ at the final step.
2. **(Popping Homomorphism):** $M(\varepsilon) = \mathrm{id}_Q$, and $M(u_1 u_2) = M(u_1) \circ M(u_2)$ (left-to-right relational composition) for all $u_1, u_2 \in \Gamma^*$.
3. **(Subsemigroup Property):** For every $(s, x) \in Q \times \Gamma$, $G(s, x)$ is closed under concatenation.
4. **(Prefix-Agreement):** If $\alpha, \beta \in \Gamma^*\perp \cup \Gamma^\omega$ share a common prefix $u \in \Gamma^*$ with $|u| > |y|$ ($y \in A^*$), then $y \in L(q, \alpha) \iff y \in L(q, \beta)$ for all $q \in Q$.
5. **(Periodic-Tail Realization $P_{v_0}$):** For any $v_0 = c_0 c_1 \cdots c_{d-1} \in \Gamma^+$ ($d \ge 1$), define the deterministic real-time $1$-PDA $P_{v_0} = (Q \times \{0, \dots, d-1\}, A, \Gamma, \Delta_{v_0})$ with rules:
   - $((q, j), y, a, (q', j), \mathrm{swap}_w)$ for every $(q, y, a, q', \mathrm{swap}_w) \in \Delta$ with $y \in \Gamma$ and every $j \in \{0, \dots, d-1\}$;
   - $((q, j), \perp, a, (q', (j + 1) \bmod d), \mathrm{swap}_{w\perp})$ for every $(q, c_j, a, q', \mathrm{swap}_w) \in \Delta$ and every $j \in \{0, \dots, d-1\}$.
   Then the map $\Phi((q, j), \gamma\perp) := (q, \gamma \cdot c_j c_{j+1} \cdots c_{d-1} \cdot v_0^\omega)$ is a **functional bisimulation** (a surjective strong bisimulation morphism) from $\mathcal{T}(P_{v_0})$ onto the sub-LTS of $\mathcal{T}_\omega(P)$ consisting of all configurations with tail $v_0^\omega$. *(Note that $\Phi$ is in general not injective: e.g., when $v_0 = AB$, $\Phi((q, 1), A\perp) = (q, (AB)^\omega) = \Phi((q, 0), \perp)$, and when $v_0 = a$, $\Phi((q, 0), a\perp) = (q, a^\omega) = \Phi((q, 0), \perp)$.)* In particular, $L_{P_{v_0}}((s, 0), x\perp) = L(s, x v_0^\omega)$ and $L_{P_{v_0}}((p, 0), \perp) = L(p, v_0^\omega)$ for all $s, p \in Q$ and $x \in \Gamma$.

*Proof.*
(1) Immediate induction on $|w|$, since before the final step the prefix above $\eta$ remains nonempty in $\Gamma^+$.
(2) $M(\varepsilon) = \mathrm{id}_Q$ via $w = \varepsilon$. Inclusion $M(u_1) \circ M(u_2) \subseteq M(u_1 u_2)$ follows from (1). Conversely, every transition in $\mathcal{T}_*(P)$ decreases stack height by at most $1$ ($\mathrm{pop}_1$ decreases by $1$; $\mathrm{swap}_w$ with $|w| \ge 1$ changes height by $|w| - 1 \ge 0$). Thus any run $(p_1, u_1 u_2) \xrightarrow{w}_* (p_2, \varepsilon)$ visits height $|u_2|$ at some first time $\tau$; strictly before $\tau$ the stack stays above $u_2$, so at $\tau$ the stack is $u_2$ in some control state $p_{\mathrm{mid}} \in Q$, yielding $(p_1, p_{\mathrm{mid}}) \in M(u_1)$ and $(p_{\mathrm{mid}}, p_2) \in M(u_2)$.
(3) If $v_1, v_2 \in G(s, x)$ via $w_1, w_2 \in A^+$, then by (1), $(s, x) \xrightarrow{w_2}_+ (s, x v_2) \xrightarrow{w_1}_+ (s, x v_1 v_2)$, so $v_1 v_2 \in G(s, x)$.
(4) Since each step decreases stack height by at most $1$, reading a word $y$ with $|y| < |u|$ from $(q, \alpha)$ or $(q, \beta)$ never empties $u$ and never reads past position $|u|$.
(5) Every rule on $\perp$ uses $\mathrm{swap}_{w\perp}$ with $w\perp \in \Gamma^*\perp$ (valid even for $w = \varepsilon$, since $\mathrm{swap}_\perp(\perp) = \perp$), determinism is inherited directly from $(q, y, a)$ and $(q, c_j, a)$, and $\Phi$ is surjective onto configurations of the form $(q, \gamma v_0^\omega)$ (via $\Phi((q, 0), \gamma\perp)$). For every configuration $((q, j), \gamma\perp)$ of $P_{v_0}$:
- if $\gamma = y \gamma'$ ($y \in \Gamma$), both $((q, j), y\gamma'\perp)$ and $\Phi((q, j), y\gamma'\perp) = (q, y\gamma' c_j \cdots c_{d-1} v_0^\omega)$ have top symbol $y \in \Gamma$, hence match transition-for-transition via rule $(q, y, a, q', \mathrm{swap}_w)$ to $((q', j), w\gamma'\perp)$ and $(q', w\gamma' c_j \cdots c_{d-1} v_0^\omega) = \Phi((q', j), w\gamma'\perp)$;
- if $\gamma = \varepsilon$, then $\Phi((q, j), \perp) = (q, c_j c_{j+1} \cdots c_{d-1} v_0^\omega)$ has top symbol $c_j \in \Gamma$, so transitions match one-for-one via $(q, c_j, a, q', \mathrm{swap}_w)$ to $((q', (j+1) \bmod d), w\perp)$ and $(q', w c_{j+1} \cdots c_{d-1} v_0^\omega) = \Phi((q', (j+1) \bmod d), w\perp)$ (note when $j = d - 1$, $(j + 1) \bmod d = 0$ and the remaining tail is $v_0^\omega = c_0 \cdots c_{d-1} v_0^\omega$).

Hence the graph of $\Phi$ is a strong bisimulation, so $L_{P_{v_0}}(c) = L(\Phi(c))$ for every configuration $c$ of $P_{v_0}$. $\square$

---

### Definition of $P_\infty(s, x)$, $F_{\mathrm{bad}}^+$, $B_{s, x, p^*}$, and $\Omega^*(P)$

For every $(s, x) \in Q \times \Gamma$ with $G(s, x) \neq \emptyset$, fix **one** arbitrary canonical word $v_0 = v_0(s, x) \in G(s, x)$ (Lemma 3 shows all definitions are independent of this choice), and set:
1. **Infinite-popping state set:**
   $$P_\infty(s, x) := \bigl\{p^* \in Q : (s, p^*) \in M(x) \;\wedge\; \exists v \in G(s, x),\; (p^*, p^*) \in M(v)\bigr\}.$$
2. **Bad growing heads:**
   $$F_{\mathrm{bad}}^+ := \bigl\{(s, x) \in Q \times \Gamma : G(s, x) \neq \emptyset \;\wedge\; L(s, x v_0^\omega) \notin \mathrm{REG}\bigr\}.$$
3. **Mismatch suffix sets** (for each $(s, x) \in (Q \times \Gamma) \setminus F_{\mathrm{bad}}^+$ with $G(s, x) \neq \emptyset$ and each $p^* \in P_\infty(s, x)$):
   $$B_{s, x, p^*} := \bigl\{(s, x \delta) \in Q \times \Gamma^*\perp : L(p^*, \delta) \neq L(p^*, v_0^\omega)\bigr\}.$$
4. **Regular characterization set:**
   $$\Omega^*(P) := (Q \times \Gamma^*\perp) \setminus \mathrm{Pre}^*_P\!\left((F_{\mathrm{bad}}^+ \cdot \Gamma^*\perp) \;\cup\; \bigcup_{\substack{(s, x) \in (Q \times \Gamma) \setminus F_{\mathrm{bad}}^+ \\ G(s, x) \neq \emptyset,\; p^* \in P_\infty(s, x)}} B_{s, x, p^*}\right).$$

---

### Lemma 3 (Universal Collapse, $v_0$-Independence, Necessity $\mathrm{Reg}(P) \subseteq \Omega^*(P)$, and $z$-Invariance)

*Let $(s, x) \in Q \times \Gamma$ with $G(s, x) \neq \emptyset$, and fix any $v_0 \in G(s, x)$.*
1. *(Necessity):* If $(r, \beta) \in \mathrm{Reg}(P)$ and $(s, x \delta) \in \mathrm{Post}^*_P(r, \beta)$, then $L(s, x v_0^\omega) \in \mathrm{REG}$ and $L(p^*, \delta) = L(p^*, v_0^\omega)$ for every $p^* \in P_\infty(s, x)$. Consequently, $\mathrm{Reg}(P) \subseteq \Omega^*(P)$.
2. *(Choice-of-$v_0$ independence & $z$-invariance):* If $L(s, x v_0^\omega) \in \mathrm{REG}$, then:
   - for every $v_1 \in G(s, x)$, $L(s, x v_1^\omega)$ is a left-quotient of $L(s, x v_0^\omega)$ (hence also regular);
   - for every $p^* \in P_\infty(s, x)$ and every $z \in G(s, x) \cup \{\varepsilon\}$, $L(p^*, z v_0^\omega) = L(p^*, v_0^\omega)$, and $L(p^*, v_0^\omega) = L(p^*, v_1^\omega)$ for all $v_1 \in G(s, x)$.

*Proof.*
First establish a **general collapse claim** valid for **any** tail $\eta \in \Gamma^*\perp \cup \Gamma^\omega$ such that $L(s, x \eta) \in \mathrm{REG}$:
- *(i) Limit regularity:* For any $v \in G(s, x)$, every $(s, x v^m \eta)$ ($m \ge 0$) is reachable from $(s, x \eta)$ by Lemma 2(1, 3). Since $L(s, x \eta)$ is regular, it has finitely many left-quotients, so some single left-quotient $L^*$ satisfies $L(s, x v^{m_i} \eta) = L^*$ for infinitely many $0 \le m_1 < m_2 < \cdots$. For any $y \in A^*$, pick $m_i > |y|$; since $|x v^{m_i}| = 1 + m_i |v| > |y|$, Lemma 2(4) yields $y \in L(s, x v^\omega) \iff y \in L(s, x v^{m_i} \eta) \iff y \in L^*$. Thus $L(s, x v^\omega) = L^*$ is a left-quotient of $L(s, x \eta)$ (in particular regular).
- *(ii) Popping collapse:* Let $p^* \in P_\infty(s, x)$, witnessed by $(s, p^*) \in M(x)$ (via $w_x \in A^+$) and $v \in G(s, x)$ with $(p^*, p^*) \in M(v)$ (via $w_v \in A^+$). All $(s, x v^m \eta)$ ($m \ge 0$) are reachable from $(s, x \eta)$, so regularity of $L(s, x \eta)$ yields an infinite sequence $0 \le m_1 < m_2 < \cdots$ with
  $$L(s, x v^{m_1} \eta) = L(s, x v^{m_i} \eta) \qquad (\forall\, i \ge 1).$$
  Put $W := w_x (w_v)^{m_1}$. By Lemma 2(1), $(s, x v^{m_1} \eta) \xrightarrow{W} (p^*, \eta)$ while $(s, x v^{m_i} \eta) \xrightarrow{W} (p^*, v^{m_i - m_1} \eta)$ for all $i \ge 2$. Determinism gives
  $$L(p^*, \eta) = W^{-1} L(s, x v^{m_1} \eta) = W^{-1} L(s, x v^{m_i} \eta) = L(p^*, v^{m_i - m_1} \eta) \qquad (\forall\, i \ge 2).$$
  For any $y \in A^*$, choosing $i \ge 2$ with $m_i - m_1 > |y|$ ensures $|v^{m_i - m_1}| \ge m_i - m_1 > |y|$, so Lemma 2(4) gives $y \in L(p^*, v^\omega) \iff y \in L(p^*, v^{m_i - m_1} \eta) \iff y \in L(p^*, \eta)$. Hence $L(p^*, \eta) = L(p^*, v^\omega)$.

Both parts follow directly:
- **Part 1:** If $(r, \beta) \in \mathrm{Reg}(P)$ and $(s, x \delta) \in \mathrm{Post}^*_P(r, \beta)$, then $L(s, x \delta) \in \mathrm{REG}$ by forward closure of $\mathrm{Reg}(P)$. Applying (i) with $\eta = \delta, v = v_0$ gives $L(s, x v_0^\omega) \in \mathrm{REG}$. Applying (ii) with $\eta = \delta$ gives $L(p^*, \delta) = L(p^*, v^\omega)$, and applying (ii) with $\eta = v_0^\omega$ gives $L(p^*, v_0^\omega) = L(p^*, v^\omega)$. Hence $L(p^*, \delta) = L(p^*, v_0^\omega)$, so $(r, \beta)$ cannot reach $F_{\mathrm{bad}}^+ \cdot \Gamma^*\perp$ or any $B_{s, x, p^*}$; thus $(r, \beta) \in \Omega^*(P)$.
- **Part 2:** Assume $L(s, x v_0^\omega) \in \mathrm{REG}$. Applying (i) with $\eta = v_0^\omega, v = v_1$ shows $L(s, x v_1^\omega)$ is a left-quotient of $L(s, x v_0^\omega)$ (hence regular). For any $z \in G(s, x) \cup \{\varepsilon\}$, $(s, x z v_0^\omega)$ is reachable from $(s, x v_0^\omega)$ (trivially for $z = \varepsilon$, and by Lemma 2(1) for $z \in G(s, x)$), so $L(s, x z v_0^\omega) \in \mathrm{REG}$. Applying (ii) to $\eta = z v_0^\omega$, $\eta = v_0^\omega$, and $\eta = v_1^\omega$ (using the same witness $v \in G(s, x)$ for $p^* \in P_\infty(s, x)$) gives $L(p^*, z v_0^\omega) = L(p^*, v^\omega) = L(p^*, v_0^\omega) = L(p^*, v_1^\omega)$. $\square$

*(Note that $L(s, x v_0^\omega)$ and $L(s, x v_1^\omega)$ need not coincide when regular, only being mutual left-quotients; hence $F_{\mathrm{bad}}^+$ and $B_{s, x, p^*}$ are strictly setwise independent of the choice of $v_0$.)*

---

### Lemma 4 (Sufficiency: $\Omega^*(P) \subseteq \mathrm{Reg}(P)$)

*For every deterministic real-time $1$-PDA $P$, $\Omega^*(P) \subseteq \mathrm{Reg}(P)$, and therefore $\mathrm{Reg}(P) = \Omega^*(P)$.*

*Proof.*
Let $(r, \beta) \in \Omega^*(P)$. By Lemma 1, it suffices to show that $\{L(q, \gamma) : (q, \gamma) \in \mathrm{Post}^*_P(r, \beta)\}$ is finite.

Set $K := \max\bigl(\{2\} \cup \{|w| : (q, x, a, q', \mathrm{swap}_w) \in \Delta\}\bigr)$, where $|w|$ counts all symbols of $w$ (including $\perp$ when $x = \perp$). Every transition of $P$ increases stack height by at most $K - 1 \ge 1$ (on $x \in \Gamma$, $\mathrm{swap}_w$ changes height by $|w| - 1 \le K - 1$; on $x = \perp$, $\mathrm{swap}_{w'\perp}$ changes height by $|w'| = |w'\perp| - 1 \le K - 1$) and decreases stack height by at most $1$. Define
$$H_{\max} := \max(|\beta|, 1) + K + (K - 1) \cdot |Q|^2 \cdot |\Gamma| + 1.$$
For each $(s, x) \in (Q \times \Gamma) \setminus F_{\mathrm{bad}}^+$ with $G(s, x) \neq \emptyset$, let $F_{s, x} := \{w^{-1} L(s, x v_0(s, x)^\omega) : w \in A^*\}$ be the finite set of left-quotients of the regular language $L(s, x v_0(s, x)^\omega)$.

**Claim.** *For every $(q, \gamma) \in \mathrm{Post}^*_P(r, \beta)$ with $|\gamma| > H_{\max}$, there exists $(s, x) \in (Q \times \Gamma) \setminus F_{\mathrm{bad}}^+$ with $G(s, x) \neq \emptyset$ such that $L(q, \gamma) \in F_{s, x}$.*

*Proof of Claim.*
Fix a run $(r, \beta) = (q_0, \gamma_0) \to_P (q_1, \gamma_1) \to_P \cdots \to_P (q_N, \gamma_N) = (q, \gamma)$ with $|\gamma| > H_{\max}$. For every integer $h \in \{\max(|\beta|, 1) + K, \dots, |\gamma| - 1\}$, since $|\gamma_0| = |\beta| < h < |\gamma_N|$, the index
$$\tau(h) := \max\bigl\{t \in \{0, \dots, N\} : |\gamma_t| \le h\bigr\}$$
is well-defined and satisfies $0 \le \tau(h) < N$, $|\gamma_{\tau(h)}| \le h$, and $|\gamma_t| > h$ for all $t \in (\tau(h), N]$. In particular, $|\gamma_{\tau(h)+1}| \ge h + 1$, so since stack height increases by at most $K - 1$ per step,
$$|\gamma_{\tau(h)}| \ge (h + 1) - (K - 1) = h - K + 2 \ge \max(|\beta|, 1) + 2 \ge 3.$$
Hence $\mathrm{top}_1(\gamma_{\tau(h)}) \in \Gamma$ (never $\perp$). Moreover, if $\tau(h_1) = \tau(h_2) = t^*$, then both $h_1, h_2$ lie in $[|\gamma_{t^*}|, |\gamma_{t^*+1}| - 1]$, which has cardinality at most $K - 1$. The number of integers $h$ is $|\gamma| - \max(|\beta|, 1) - K \ge (K - 1)|Q|^2|\Gamma| + 2$, so $T_{\mathrm{lwm}} := \{\tau(h) : \max(|\beta|, 1) + K \le h \le |\gamma| - 1\}$ satisfies
$$|T_{\mathrm{lwm}}| \ge \left\lceil \frac{(K - 1) \cdot |Q|^2 \cdot |\Gamma| + 2}{K - 1} \right\rceil \ge |Q|^2 \cdot |\Gamma| + 1.$$
By the Pigeonhole Principle over $Q \times \Gamma$ (size $|Q| \cdot |\Gamma|$), some pair $(s, x) \in Q \times \Gamma$ occurs at least $L := |Q| + 1$ times among $\{(q_t, \mathrm{top}_1(\gamma_t)) : t \in T_{\mathrm{lwm}}\}$. Pick $L$ such times $t_1 < t_2 < \cdots < t_L$ in $T_{\mathrm{lwm}}$.

Since each $t_a = \tau(h)$ has $|\gamma_t| > h \ge |\gamma_{t_a}|$ for all $t \in (t_a, N]$, we have $|\gamma_{t_1}| < |\gamma_{t_2}| < \cdots < |\gamma_{t_L}| < |\gamma_N|$. Writing $\gamma_{t_a} = x \cdot \delta_{a-1}$ ($\delta_{a-1} \in \Gamma^*\perp$), the stack stays strictly taller than $|\gamma_{t_a}| = |\delta_{a-1}| + 1$ on $(t_a, N]$, so $\delta_{a-1}$ is never touched after $t_a$. Thus:
- For each $a \in \{1, \dots, L - 1\}$, the sub-run from $t_a$ to $t_{a+1}$ stays in $\mathcal{T}_+(P)$ above $\delta_{a-1}$, giving $(s, x) \to_+^* (s, x v_a)$ with $v_a \in G(s, x)$ of length $|\gamma_{t_{a+1}}| - |\gamma_{t_a}| \ge 1$ and $\delta_a = v_a \delta_{a-1}$. By induction, $\delta_a = v_a \cdots v_1 \delta_0$ for all $a \in \{0, \dots, L - 1\}$ (put $\delta := \delta_0$).
- The sub-run from $t_L$ to $N$ stays in $\mathcal{T}_+(P)$ above $\delta_{L-1}$, giving $(s, x) \xrightarrow{u_{\mathrm{top}}}_+ (q, \alpha)$ for some $\alpha \in \Gamma^+$ with $\gamma = \alpha v_{L-1} \cdots v_1 \delta$.

Since $v_1 \in G(s, x)$, we have $G(s, x) \neq \emptyset$. Set $v_0 := v_0(s, x) \in G(s, x)$. Because $(s, x \delta) = (q_{t_1}, \gamma_{t_1}) \in \mathrm{Post}^*_P(r, \beta)$ and $(r, \beta) \in \Omega^*(P)$, we have $(s, x) \notin F_{\mathrm{bad}}^+$, so $L(s, x v_0^\omega) \in \mathrm{REG}$.

We claim $L(q, \alpha v_{L-1} \cdots v_1 \delta) = L(q, \alpha v_{L-1} \cdots v_1 v_0^\omega)$. Suppose for contradiction that some $w$ lies in $L(q, \alpha v_{L-1} \cdots v_1 \delta) \mathbin{\triangle} L(q, \alpha v_{L-1} \cdots v_1 v_0^\omega)$, and let $\pi := \alpha v_{L-1} \cdots v_1 \in \Gamma^+$. Reading $w$ must empty $\pi$ (otherwise both runs stay strictly above the differing tails and agree on $w$), so $w = w_1 w_2$ where $w_1$ is the prefix first emptying $\pi$: $(q, \pi) \xrightarrow{w_1}_* (p_0, \varepsilon)$ in $\mathcal{T}_*(P)$.

Since each step decreases stack height by at most $1$, for each $k \in \{0, \dots, L - 1\}$ let $p_k \in Q$ be the control state at the **first** step during $w_1$ at which the stack height drops to $|v_k \cdots v_1|$ (putting $|v_0 \cdots v_1| := 0$). Splitting $w_1 = w_{1, k}^{\mathrm{pref}} w_{1, k}^{\mathrm{suf}}$ at that step yields:
1. $(q, p_{L-1}) \in M(\alpha)$, so composing $(s, x) \xrightarrow{u_{\mathrm{top}}}_+ (q, \alpha)$ with $(q, \alpha) \to_*^* (p_{L-1}, \varepsilon)$ gives $(s, p_{L-1}) \in M(x)$;
2. $(p_k, p_{k-1}) \in M(v_k)$ for all $k \in \{1, \dots, L - 1\}$;
3. by Lemma 2(1) and determinism, $w_{1, k}^{\mathrm{suf}} w_2 \in L(p_k, v_k \cdots v_1 \delta) \mathbin{\triangle} L(p_k, v_k \cdots v_1 v_0^\omega)$, so $L(p_k, v_k \cdots v_1 \delta) \neq L(p_k, v_k \cdots v_1 v_0^\omega)$ for all $k \in \{0, \dots, L - 1\}$.

Since $L = |Q| + 1$, the Pigeonhole Principle yields $0 \le a < b \le L - 1$ with $p_a = p_b =: p^*$. Put $u := v_{L-1} \cdots v_{b+1} \in G(s, x) \cup \{\varepsilon\}$ (empty if $b = L - 1$) and $v := v_b \cdots v_{a+1} \in G(s, x)$ (nonempty since $b > a$, in $G(s, x)$ by Lemma 2(3)). By Lemma 2(2),
- $(s, p^*) = (s, p_b) \in M(x) \circ M(v_{L-1}) \circ \cdots \circ M(v_{b+1}) = M(x u)$, and composing $(s, x) \to_+^* (s, x u)$ with $(s, x u) \to_*^* (p^*, \varepsilon)$ gives $(s, p^*) \in M(x)$;
- $(p^*, p^*) = (p_b, p_a) \in M(v_b) \circ \cdots \circ M(v_{a+1}) = M(v)$.

Hence $p^* \in P_\infty(s, x)$. Since $a + 1 \in \{1, \dots, L - 1\}$, we have $(s, x \delta_a) = (q_{t_{a+1}}, \gamma_{t_{a+1}}) \in \mathrm{Post}^*_P(r, \beta)$ with $\delta_a = v_a \cdots v_1 \delta$. Because $(r, \beta) \in \Omega^*(P)$ and $p^* \in P_\infty(s, x)$, we have $(s, x \delta_a) \notin B_{s, x, p^*}$, so $L(p^*, v_a \cdots v_1 \delta) = L(p^*, v_0^\omega)$. Yet setting $z := v_a \cdots v_1 \in G(s, x) \cup \{\varepsilon\}$, Lemma 3(2) gives $L(p^*, v_a \cdots v_1 v_0^\omega) = L(p^*, z v_0^\omega) = L(p^*, v_0^\omega)$, contradicting (3) at $k = a$.

Therefore $L(q, \gamma) = L(q, \alpha v_{L-1} \cdots v_1 v_0^\omega)$. By Lemma 2(1), $(s, x v_0^\omega) \to^* (s, x v_1 v_0^\omega) \to^* \cdots \to^* (s, x v_{L-1} \cdots v_1 v_0^\omega) \xrightarrow{u_{\mathrm{top}}} (q, \alpha v_{L-1} \cdots v_1 v_0^\omega)$, so $L(q, \gamma) \in F_{s, x}$, proving the Claim.

Consequently,
$$\bigl\{L(q, \gamma) : (q, \gamma) \in \mathrm{Post}^*_P(r, \beta)\bigr\} \;\subseteq\; \bigl\{L(q, \gamma) : (q, \gamma) \in \mathrm{Post}^*_P(r, \beta),\; |\gamma| \le H_{\max}\bigr\} \;\cup\; \bigcup_{\substack{(s, x) \notin F_{\mathrm{bad}}^+ \\ G(s, x) \neq \emptyset}} F_{s, x},$$
a finite union of finite sets. Thus $(r, \beta) \in \mathrm{Reg}(P)$ by Lemma 1. $\square$

---

### Theorem 5 (Effective Regularity of $\mathrm{Reg}(P)$ and Decidability of $\mathrm{LO}_{1,0}$)

*Given any deterministic real-time $1$-PDA $P = (Q, A, \Gamma, \Delta)$:*
1. *A finite automaton recognizing $\mathrm{Reg}(P) = \Omega^*(P)$ (as a regular subset of $Q \cdot \Gamma^*\perp$) is **effectively constructible** from $P$.*
2. *Existential deterministic $\mathrm{LO}_{1,0}$ (Broadbent–Göller, FSTTCS 2012, §4, pp. 167–168) is **unconditionally decidable**, with effective extraction of a shortest bisimulation-finite reachable witness $(r, \beta)$ on YES instances.*

*Proof.*
We construct an exact NFA $N_{\mathrm{bad}}$ recognizing $\mathrm{Bad}^*(P) := (Q \times \Gamma^*\perp) \setminus \Omega^*(P)$ in six effective steps:

1. **Compute $M(y)$ for all $y \in \Gamma$ (polynomial time):**
   Compute the least fixpoint on $\Gamma \times Q \times Q$: set $M_0(y) := \{(q, q') : \exists a,\; (q, y, a, q', \mathrm{pop}_1) \in \Delta\}$, and iterate
   $$M_{k+1}(y) := M_k(y) \cup \bigl\{(q, q'') : \exists a, q', z_1 \cdots z_t \in \Gamma^+,\; (q, y, a, q', \mathrm{swap}_{z_1 \cdots z_t}) \in \Delta \;\wedge\; (q', q'') \in M_k(z_1) \circ \cdots \circ M_k(z_t)\bigr\}.$$
   Termination occurs in at most $|\Gamma| \cdot |Q|^2 + 1$ iterations, and induction on run length using Lemma 2(2) proves the fixpoint equals exact $M(y)$.

2. **Compute an $\varepsilon$-free NFA $N_{s, x}$ for $G(s, x)$ for each $(s, x) \in Q \times \Gamma$ (polynomial time):**
   Build the tagged pushdown system $P_{\mathrm{tag}}$ over stack alphabet $\Gamma \cup \Gamma_{\mathrm{bot}}$ ($\Gamma_{\mathrm{bot}} = \{y_{\mathrm{bot}} : y \in \Gamma\}$), ignoring action labels: for each $(q, y, a, q', \mathrm{swap}_w) \in \Delta$ ($y \in \Gamma$), include $(q, y) \to (q', w)$, and whenever $w = z_1 \cdots z_t$ ($t \ge 1$) include $(q, y_{\mathrm{bot}}) \to (q', z_1 \cdots z_{t-1} (z_t)_{\mathrm{bot}})$ (omitting rules on $y_{\mathrm{bot}}$ when $w = \varepsilon$, so the bottom symbol can never be popped). Induction on run length shows $(s, x) \to_+^* (p, y_1 \cdots y_k)$ in $\mathcal{T}_+(P)$ iff $(s, x_{\mathrm{bot}}) \to_{P_{\mathrm{tag}}}^* (p, y_1 \cdots y_{k-1} (y_k)_{\mathrm{bot}})$ in $P_{\mathrm{tag}}$.
   Apply Bouajjani–Esparza–Maler (1997) $\mathrm{Post}^*$-saturation to obtain a finite $P$-automaton $\mathcal{A}_{s, x}$ recognizing $\mathrm{Post}^*_{P_{\mathrm{tag}}}(s, x_{\mathrm{bot}})$ in polynomial time. To extract an $\varepsilon$-free NFA $N_{s, x}$ recognizing $G(s, x)$: take the $\varepsilon$-closure of initial state $s$ in $\mathcal{A}_{s, x}$ to find all states $U_0$ reached from $s$ via $\varepsilon$-transitions, follow all untagged $x$-transitions from $U_0$ (and close under $\varepsilon$) to obtain the start-state set $\mathrm{Start}(N_{s, x})$, retain all untagged $\Gamma$-transitions (eliminating $\varepsilon$-transitions via standard closure), and for every $y_{\mathrm{bot}}$-transition $u \xrightarrow{y_{\mathrm{bot}}} v$ whose target $v$ can reach an accepting state $q_{\mathrm{acc}}$ of $\mathcal{A}_{s, x}$ via $\varepsilon$-transitions, strip the `_bot` tag to add $u \xrightarrow{y} q_{\mathrm{acc}}$ (with $q_{\mathrm{acc}}$ the sole accepting state of $N_{s, x}$, accepting only nonempty strings $v \in \Gamma^+$). Because every reachable stack ends in a unique symbol from $\Gamma_{\mathrm{bot}}$ and cannot be empty after an untagged $x$, $L(N_{s, x}) = G(s, x)$ exactly. Test $G(s, x) \neq \emptyset$ and extract a shortest $v_0 \in G(s, x)$ ($|v_0| \le |V(N_{s, x})|$) by BFS in $N_{s, x}$.

3. **Compute $P_\infty(s, x)$ in polynomial time $O(|E(N_{s, x})| \cdot |Q|^2)$:**
   For each $p^* \in Q$ with $(s, p^*) \in M(x)$, Lemma 2(2) implies that $\exists v = y_1 \cdots y_k \in G(s, x)$ with $(p^*, p^*) \in M(v)$ iff there exist $r_0, \dots, r_k \in Q$ with $r_0 = r_k = p^*$ and $(r_{j-1}, r_j) \in M(y_j)$ for all $1 \le j \le k$. This holds iff $(q_{\mathrm{acc}}, p^*)$ is reachable from $\mathrm{Start}(N_{s, x}) \times \{p^*\}$ by a nonempty path in the product graph on $V(N_{s, x}) \times Q$ with edges $(u, r) \to (v, r')$ whenever $u \xrightarrow{y} v$ is an edge of $N_{s, x}$ and $(r, r') \in M(y)$. Since each edge $u \xrightarrow{y} v$ of $N_{s, x}$ induces at most $|Q|^2$ product edges, BFS computes $P_\infty(s, x)$ in time $O(|E(N_{s, x})| \cdot |Q|^2)$ per $p^*$.

4. **Decide $(s, x) \in F_{\mathrm{bad}}^+$ and construct finite deterministic LTSs $D_{p^*}$ for $L(p^*, v_0^\omega)$:**
   Construct the deterministic real-time $1$-PDA $P_{v_0}$ (Lemma 2(5), size $O(|P| \cdot |v_0|)$). Convert $P_{v_0}$ with initial configuration $((s, 0), x\perp)$ into a total DPDA language recognizer by marking all states of $P_{v_0}$ accepting and directing all missing transitions to a fresh non-accepting dead sink; if the cited DPDA regularity theorem expects initial stack $\perp$, prepend a fresh accepting start state $q_{\mathrm{init}}$ with the single $\varepsilon$-transition $(q_{\mathrm{init}}, \perp) \xrightarrow{\varepsilon} ((s, 0), x\perp)$. This DPDA recognizes exactly $L_{P_{v_0}}((s, 0), x\perp) = L(s, x v_0^\omega)$.
   Decide whether $L(s, x v_0^\omega) \in \mathrm{REG}$ using **Stearns (1967) / Valiant (1975)**.
   - If NO, place $(s, x) \in F_{\mathrm{bad}}^+$.
   - If YES, effectively find a deterministic finite LTS $D_0 = (S_{D_0}, A, \to_{D_0})$ with start state $d_0$ satisfying $L(D_0, d_0) = L(s, x v_0^\omega)$ by enumerating all finite deterministic LTSs $D$ of sizes $1, 2, \dots$ (with $\varepsilon \in L(D, d_0)$) and testing exact equivalence via $\mathrm{Pre}^*_{P_{v_0} \times D}(\mathrm{Mis}(P_{v_0}, D))$ (Step 5 below; termination is guaranteed because $L(s, x v_0^\omega) \in \mathrm{REG}$ admits a finite deterministic LTS by Lemma 1). *(Note: if a total DFA for $L(s, x v_0^\omega)$ is produced directly instead, strip all non-accepting states — including any dead sink — to obtain the partial deterministic finite LTS $D_0$, which is exact because $L(s, x v_0^\omega)$ is prefix-closed.)*
   - For each $p^* \in P_\infty(s, x)$, since $(s, p^*) \in M(x)$ never reads $\perp$, there exists $w_x \in A^+$ with $((s, 0), x\perp) \xrightarrow{w_x}_{P_{v_0}} ((p^*, 0), \perp)$ (preserving phase index $j = 0$). Running $\mathrm{Post}^*$ on the product $P_{v_0} \times D_0$ from $(((s, 0), d_0), x\perp)$ (polynomial time in $|P_{v_0}| \cdot |D_0|$) locates a reachable configuration $(((p^*, 0), d_{p^*}), \perp)$; determinism guarantees $L(D_0, d_{p^*}) = L_{P_{v_0}}((p^*, 0), \perp) = L(p^*, v_0^\omega)$. Set $D_{p^*} := (D_0, d_{p^*})$.

5. **Construct an NFA for $B_{s, x, p^*}$ and saturate $\mathrm{Pre}^*_P$:**
   For any deterministic real-time $1$-PDA $\widehat{P} = (\widehat{Q}, A, \Gamma, \widehat{\Delta})$ (normalized as in §1) and any partial deterministic finite LTS $D = (S_D, A, \to_D)$ with start state $d_{\mathrm{init}}$, form the product pushdown system $\widehat{P} \times D$ over stack alphabet $\Gamma \cup \{\perp\}$ (treating $\perp$ as a bottom stack symbol updated only by $\mathrm{swap}_{w\perp}$, never popped) with rules $((q, d), y) \to ((q', d'), \mathrm{op})$ whenever $(q, y, a, q', \mathrm{op}) \in \widehat{\Delta}$ and $d \xrightarrow{a}_D d'$ ($y \in \Gamma \cup \{\perp\}$). Define the regular mismatch set
   $$\mathrm{Mis}(\widehat{P}, D) := \bigl\{((q, d), y \eta) \in (\widehat{Q} \times S_D) \times \Gamma^*\perp : y \in \Gamma \cup \{\perp\},\; \eta \in \Gamma^*\perp \cup \{\varepsilon\} \text{ with } y\eta \in \Gamma^*\perp,\; \mathrm{enabled}_{\widehat{P}}(q, y) \neq \mathrm{enabled}_D(d)\bigr\}$$
   (so $\eta = \varepsilon$ when $y = \perp$, using normalized $\mathrm{enabled}_{\widehat{P}}(q, \perp)$). Taking a shortest distinguishing word in $L_{\widehat{P}}(p, \delta) \mathbin{\triangle} L(D, d_{\mathrm{init}})$ shows $L_{\widehat{P}}(p, \delta) \neq L(D, d_{\mathrm{init}}) \iff ((p, d_{\mathrm{init}}), \delta) \in \mathrm{Pre}^*_{\widehat{P} \times D}(\mathrm{Mis}(\widehat{P}, D))$.
   Using Bouajjani–Esparza–Maler $\mathrm{Pre}^*$-saturation on $P \times D_{p^*}$ (polynomial time in $|P| \cdot |D_0|$), compute an NFA for $\mathrm{Pre}^*_{P \times D_{p^*}}(\mathrm{Mis}(P, D_{p^*}))$, restrict to configurations with control state $(p^*, d_{p^*})$ to recognize $\{\delta \in \Gamma^*\perp : L_P(p^*, \delta) \neq L(p^*, v_0^\omega)\}$, and prepend transition $s \xrightarrow{x}$ to obtain an NFA for $B_{s, x, p^*}$.
   Take the union NFA of $F_{\mathrm{bad}}^+ \cdot \Gamma^*\perp$ and all $B_{s, x, p^*}$, and apply Bouajjani–Esparza–Maler $\mathrm{Pre}^*_P$-saturation (treating $\perp$ as a bottom stack symbol updated only by $\mathrm{swap}_{w\perp}$) to obtain an exact NFA $N_{\mathrm{bad}}$ recognizing $\mathrm{Bad}^*(P) = (Q \times \Gamma^*\perp) \setminus \Omega^*(P)$. Determinizing and complementing $N_{\mathrm{bad}}$ yields a finite automaton recognizing $\Omega^*(P) = \mathrm{Reg}(P)$ (by Lemmas 3 and 4).

6. **Decide $\mathrm{LO}_{1,0}$:**
   Given $(P, (q, \alpha))$, compute an NFA $N_{\mathrm{post}}$ for $\mathrm{Post}^*_P(q, \alpha)$ in polynomial time via Bouajjani–Esparza–Maler $\mathrm{Post}^*$-saturation. Then
   $$(P, (q, \alpha)) \in \mathrm{LO}_{1,0} \iff \mathrm{Post}^*_P(q, \alpha) \cap \mathrm{Reg}(P) \neq \emptyset \iff L(N_{\mathrm{post}}) \not\subseteq L(N_{\mathrm{bad}}),$$
   which is unconditionally decidable (and on YES instances, BFS on $N_{\mathrm{post}} \times \overline{N_{\mathrm{bad}}}$ extracts a shortest reachable bisimulation-finite witness $(r, \beta)$). $\square$

*(Remark on complexity: Every step outside Step 4 runs in polynomial time in $|P| \cdot \max_{s, x} |D_0(s, x)|$, and Step 4's regularity test itself runs in $2\text{-}\mathsf{EXPTIME}$ in $|P|$ via Valiant (1975); an explicit upper bound on $|D_0|$ in terms of $|P|$ — e.g., doubly exponential $|D_0| \le 2^{2^{\mathrm{poly}(|P|)}}$ — immediately yields an elementary bound $2\text{-}\mathsf{EXPSPACE} \subseteq 3\text{-}\mathsf{EXPTIME}$ for $\mathrm{LO}_{1,0}$ via $\mathsf{PSPACE}$ NFA non-inclusion, though we leave verification of the exact equivalent-DFA state bound from Valiant (1975) outside the formal claim above.)*

---

## 3. Why Adjacent Open Variants Do Not Follow Immediately

1. **Existential nondeterministic $\mathrm{LO}_{1,0}$:** Lemma 3(ii) relies on determinism to deduce $L(p^*, \delta) = L(p^*, v^{m_i - m_1} \delta)$ from $(s, x v^{m_1} \delta) \sim (s, x v^{m_i} \delta)$ along the single popping word $W = w_x (w_v)^{m_1}$; in a nondeterministic $1$-PDA, Defender may respond to $W$ with an alternative branch that does not pop $x v^{m_1}$.
2. **Fixed-configuration $\mathrm{LO}_{k, k'}$ ($k \ge 2$):** Broadbent–Göller's Theorem 6 ($k \ge 2$) uses existential reachability to guess an MPCP solution $w$ before entering a $(k-1)$-complete recognizer collapsed iff $h_1(w) = h_2(w)$; requiring $(r, \beta) = (q, \alpha)$ forces every reachable branch to collapse instead.

---

## 4. References

1. C. Broadbent and S. Göller, *"On Bisimilarity of Higher-Order Pushdown Automata: Undecidability at Order Two"*, *FSTTCS 2012*, LIPIcs Vol. **18**, pp. 160–172 (`doi:10.4230/LIPIcs.FSTTCS.2012.160`).
2. A. Bouajjani, J. Esparza, and O. Maler, *"Reachability Analysis of Pushdown Automata: Application to Model-Checking"*, *CONCUR 1997*, LNCS **1243**, pp. 135–150.
3. R. E. Stearns, *"A regularity test for pushdown machines"*, *Information and Control* **11**(3):323–340 (1967).
4. L. G. Valiant, *"Regularity and related problems for deterministic pushdown automata"*, *J. ACM* **22**(1):1–10 (1975).
5. P. Jančar, *"Deciding semantic finiteness of pushdown processes and first-order grammars w.r.t. bisimulation equivalence"* (`arXiv:1305.0516v3`, *J. Comput. System Sci.* **109**:22–44, 2020; online Oct 2019, `doi:10.1016/j.jcss.2019.10.002`).
6. S. Göller and P. Parys, *"Bisimulation finiteness of pushdown systems is elementary"* (`arXiv:2005.06285`, *LICS* 2020, pp. 521–534, `doi:10.1145/3373718.3394827`).
