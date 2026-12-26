# Exact Quasipolynomial Complexity of Unconstrained Pure Nash Equilibrium Existence for Conjunction and Lexicographic Ordered Büchi Objectives

**Source:** P. Bouyer, R. Brenguier, N. Markey, and M. Ummels, *Pure Nash Equilibria in Concurrent Deterministic Games*, *Logical Methods in Computer Science* **11**(2:9), 2015, pp. 1–72 (`doi:10.2168/LMCS-11(2:9)2015`, `arXiv:1503.06826v2`), Table 2 (p. 3), §3.4 (p. 20), and §6.4.

## Main Results

We consider finite concurrent deterministic games $\mathcal{G} = \langle \mathsf{States}, \mathsf{Agt}, \mathsf{Act}, \mathsf{Mov}, \mathsf{Tab}, (\preceq_A)_{A \in \mathsf{Agt}} \rangle$ with explicit transition table $\mathsf{Tab}$ (Definition 2.1 and Remark 2.2, p. 7) and pure state-history-based strategies (Definition 2.3, p. 7). Write $|\mathcal{G}|$ for the total encoding size of $\mathcal{G}$, where for $|\mathsf{States}| \ge 2$ we have
$$|\mathsf{Tab}| = \sum_{s \in \mathsf{States}} \Bigl(\prod_{A \in \mathsf{Agt}} |\mathsf{Mov}(s, A)|\Bigr) \cdot \lceil \log_2 |\mathsf{States}| \rceil \le |\mathcal{G}|,$$
and let $\mathrm{act}(s) := \{A \in \mathsf{Agt} \mid |\mathsf{Mov}(s, A)| \ge 2\}$ denote the set of active players at state $s$. Each player $A \in \mathsf{Agt}$ has an ordered Büchi objective $\omega_A = \langle (T_i^A)_{1 \le i \le r_A}, \preceq_A \rangle$ with $r_A \ge 1$ target sets $T_i^A \subseteq \mathsf{States}$ and $r := \max_{A \in \mathsf{Agt}} r_A \le |\mathcal{G}|$. For a play $\rho \in \mathsf{States}^\omega$, $\mathrm{payoff}_A(\rho) \in \{0, 1\}^{r_A}$ has coordinate $i$ equal to $1$ iff $\mathrm{Inf}(\rho) \cap T_i^A \neq \emptyset$. Both preorders $\preceq_{\mathrm{conj}}$ and $\preceq_{\mathrm{lex}}$ are **total** and **monotonic** (adding visited target sets can only weakly increase payoff) and **prefix-independent** (depending solely on $\mathrm{Inf}(\rho)$).

*(Degenerate edge cases: if $|\mathsf{States}| = 1$, there is only one infinite play and hence trivially a pure NE; if a player has $r_A = 0$, her payoff is constant and she can never strictly improve, so she imposes no constraint.)*

> **Theorem 1 (Unconditional Quasipolynomial Upper Bound).** For finite concurrent deterministic games with explicit transition table $\mathsf{Tab}$ and either conjunction or lexicographic ordered Büchi objectives (even allowing mixed instances where each player uses either $\preceq_{\mathrm{conj}}$ or $\preceq_{\mathrm{lex}}$), the unconstrained pure Nash equilibrium existence problem from a given initial state $s_{\mathrm{init}} \in \mathsf{States}$ is decidable in deterministic time $|\mathcal{G}|^{O(\log(r+1))} \subseteq \mathrm{DTIME}(|\mathcal{G}|^{O(\log |\mathcal{G}|)}) = \mathsf{QP}$. In particular, it lies in $\mathrm{P}$ whenever $r = O(1)$ or $\max_{s \in \mathsf{States}} |\mathrm{act}(s)| = O(1)$, and **neither problem is $\mathrm{NP}$-complete unless $\mathrm{NP} \subseteq \mathsf{QP}$**.

> **Theorem 2 (Conditional $\mathrm{ETH}$ Lower Bound).** For both conjunction and lexicographic ordered Büchi objectives (separately), there is a computable reduction mapping any $3\mathrm{SAT}$ instance $\varphi$ with $m \ge 1$ clauses to a finite concurrent deterministic game $\mathcal{G}_\varphi$ (with explicit $\mathsf{Tab}$) of size $|\mathcal{G}_\varphi| = 2^{\Theta(\sqrt{m})}$ such that $\mathcal{G}_\varphi$ admits a pure Nash equilibrium from $s_0$ if and only if $\varphi$ is satisfiable. Consequently, **neither problem lies in $\mathrm{DTIME}(|\mathcal{G}|^{o(\log |\mathcal{G}|)})$ — and in particular neither lies in $\mathrm{P}$ — unless the Exponential Time Hypothesis ($\mathrm{ETH}$) fails**.

Together, Theorems 1 and 2 place both problems at exact quasipolynomial complexity $2^{\Theta(\log^2 |\mathcal{G}|)}$ (assuming $\mathrm{ETH}$), resolving the Paper's Table 2 Row 3 / §3.4 question (`P` vs. `NP`-complete) negatively on both sides (under $\mathrm{ETH}$ and $\mathrm{NP} \not\subseteq \mathsf{QP}$).

---

## 1. Proof of Theorem 1 (Quasipolynomial Algorithm)

Assume $|\mathsf{States}| \ge 2$ (otherwise return `YES`). For any nonempty subset $K \subseteq \mathsf{States}$, let $v(K) = (v_A(K))_{A \in \mathsf{Agt}}$ denote the payoff profile induced by any play $\pi$ with $\mathrm{Inf}(\pi) = K$, i.e., $(v_A(K))_i = 1 \iff K \cap T_i^A \neq \emptyset$. By monotonicity, $K \subseteq K' \implies v_A(K) \preceq_A v_A(K')$ for all $A \in \mathsf{Agt}$.

### 1.1. Bounded Suspect-Set Family $\mathcal{S}_P$

Define
$$\mathcal{S}_P := \bigcup_{s \in \mathsf{States}} 2^{\mathrm{act}(s)} \subseteq 2^{\mathsf{Agt}}.$$
Observe two key bounds directly from Remark 2.2 (p. 7) (for $|\mathsf{States}| \ge 2$, $\lceil \log_2 |\mathsf{States}| \rceil \ge 1$):
1. For every $s \in \mathsf{States}$, $2^{|\mathrm{act}(s)|} \le \prod_{A \in \mathsf{Agt}} |\mathsf{Mov}(s, A)|$, so
   $$|\mathcal{S}_P| \le \sum_{s \in \mathsf{States}} 2^{|\mathrm{act}(s)|} \le |\mathsf{Tab}| \le |\mathcal{G}|.$$
2. Every $P \in \mathcal{S}_P$ satisfies $|P| \le \max_{s \in \mathsf{States}} |\mathrm{act}(s)| \le \lfloor \log_2 |\mathsf{Tab}| \rfloor \le \lfloor \log_2 |\mathcal{G}| \rfloor$.
3. $\mathcal{S}_P$ is downward closed: if $P \in \mathcal{S}_P$ and $P' \subseteq P$, then $P' \in \mathcal{S}_P$.
4. For any state $s \in \mathsf{States}$, legal move $m$, and deviating successor $s' \neq \mathsf{Tab}(s, m)$, every player $A \in \mathsf{Susp}((s, s'), m)$ (Definition 4.3, p. 21) has some $m' \in \mathsf{Mov}(s, A)$ with $\mathsf{Tab}(s, m[A \mapsto m']) = s' \neq \mathsf{Tab}(s, m)$, forcing $m' \neq m_A$ and thus $|\mathsf{Mov}(s, A)| \ge 2$, i.e., $A \in \mathrm{act}(s)$. Hence $\mathsf{Susp}((s, s'), m) \subseteq \mathrm{act}(s)$, so $\mathsf{Susp}((s, s'), m) \in \mathcal{S}_P$ (and in particular $\mathsf{Agt}$ if $\mathrm{act}(s) = \mathsf{Agt}$, in which case $|\mathsf{Agt}| \le \log_2 |\mathsf{Tab}|$).

### 1.2. Computing $W_{\mathcal{S}_P}(\mathcal{G}, v)$ in Time $|\mathcal{G}|^{O(\log(r+1))}$

For any fixed payoff vector $v = (v_A)_{A \in \mathsf{Agt}}$, define the restricted suspect-game winning region
$$W_{\mathcal{S}_P}(\mathcal{G}, v) := \bigl\{(s, P) \in \mathsf{States} \times \mathcal{S}_P \;\big|\; \text{Eve has a winning strategy in } \mathcal{H}(\mathcal{G}, v) \text{ from } (s, P)\bigr\},$$
where $\mathcal{H}(\mathcal{G}, v)$ is the suspect game of §4.1 (p. 21) with winning condition $\forall A \in \lambda(\rho),\, \mathrm{payoff}_A(\mathrm{proj}_1(\rho)) \preceq_A v_A$ (well-defined because both objectives are prefix-independent). Clearly $v \preceq v'$ (pointwise for all $A$) implies $W_{\mathcal{S}_P}(\mathcal{G}, v) \subseteq W_{\mathcal{S}_P}(\mathcal{G}, v')$.

We compute $W_{\mathcal{S}_P}(\mathcal{G}, v)$ inductively in increasing order of $|P| = 0, 1, \dots, \max_s |\mathrm{act}(s)|$:
- **Base case ($P = \emptyset$):** Every $(s, \emptyset)$ lies in $W_{\mathcal{S}_P}(\mathcal{G}, v)$ vacuously (no player remains in $\lambda(\rho) = \emptyset$).
- **Inductive step ($P \in \mathcal{S}_P$, $|P| \ge 1$):** By downward closure of $\mathcal{S}_P$, membership in $W_{\mathcal{S}_P}(\mathcal{G}, v)$ is already known for all $(s', P')$ with $P' \subsetneq P$.
  Let $L_P := \{A \in P \mid v_A \text{ is not maximal under } \preceq_A\}$ (players in $P$ whose payoff is maximal always satisfy $\mathrm{payoff}_A(\rho) \preceq_A v_A$ and drop out). If $L_P = \emptyset$, then every $(s, P)$ lies in $W_{\mathcal{S}_P}(\mathcal{G}, v)$.
  Otherwise, consider the turn-based two-player arena $\mathcal{H}_P$ with Eve-vertices $(\mathsf{States} \times \{P\}) \cup \{\top_{\mathrm{Adam}}, \bot_{\mathrm{Adam}}\}$ and Adam-vertices $\{(s, P, m) \mid s \in \mathsf{States},\, m \text{ legal at } s\}$:
  - From $(s, P)$, Eve chooses a legal move $m$ and transitions to $(s, P, m)$.
  - From $(s, P, m)$, Adam chooses any $s' \in \mathsf{States}$; let $P' := P \cap \mathsf{Susp}((s, s'), m) \subseteq P$. If $P' = P$, move to $(s', P)$. If $P' \subsetneq P$, move to $\bot_{\mathrm{Adam}}$ if $(s', P') \in W_{\mathcal{S}_P}(\mathcal{G}, v)$ (already computed), or to $\top_{\mathrm{Adam}}$ if $(s', P') \notin W_{\mathcal{S}_P}(\mathcal{G}, v)$.
  - Both $\top_{\mathrm{Adam}}$ and $\bot_{\mathrm{Adam}}$ are self-loops.

  Clearly $(s, P) \in W_{\mathcal{S}_P}(\mathcal{G}, v)$ iff Eve wins $\mathcal{H}_P$ from $(s, P)$ under the objective:
  $$\Phi_P(\rho) \iff \rho \text{ reaches } \bot_{\mathrm{Adam}}, \;\text{ or }\; \Bigl(\rho \text{ stays in } P \text{ forever and } \forall A \in L_P,\, \mathrm{payoff}_A(\mathrm{proj}_1(\rho)) \preceq_A v_A\Bigr).$$
  Taking the negation (since $\preceq_A$ is total), Adam wins iff $\rho$ reaches $\top_{\mathrm{Adam}}$ or stays in $P$ forever with $\exists A \in L_P,\, \mathrm{payoff}_A(\mathrm{proj}_1(\rho)) \succ_A v_A$.

  Note that $\mathcal{H}_P$ has $|V_P| = O(|\mathsf{States}| + |\mathsf{Tab}|) = O(|\mathcal{G}|)$ vertices and $|E_P| = O(|\mathsf{States}| \cdot |\mathsf{Tab}|) = O(|\mathcal{G}|^2)$ edges.

  - **Case A (Conjunction preorder):** Here $v_A = 0$ for every $A \in L_P$, so Adam's objective (staying in $P$) is $\bigvee_{A \in L_P} \bigwedge_{i=1}^{r_A} \mathsf{GF}(T_i^A)$. By distributivity on infinite plays, Eve's objective (staying in $P$) is
    $$\bigwedge_{A \in L_P} \bigvee_{i=1}^{r_A} \mathsf{FG}(\neg T_i^A) \equiv \bigvee_{f \in \mathcal{F}_P} \mathsf{FG}\!\Bigl(\neg \bigcup_{A \in L_P} T_{f(A)}^A\Bigr),$$
    where $\mathcal{F}_P := \prod_{A \in L_P} \{1, \dots, r_A\}$ has cardinality $|\mathcal{F}_P| \le r^{|L_P|} \le r^{\log_2 |\mathcal{G}|} = |\mathcal{G}|^{O(\log(r+1))}$. Thus Adam wins iff $\rho$ satisfies the generalized Büchi condition $\bigwedge_{f \in \mathcal{F}_P} \mathsf{GF}(U_f)$ on $\mathcal{H}_P$, where $U_f := \{\top_{\mathrm{Adam}}\} \cup \{(s, P) \mid s \in \bigcup_{A \in L_P} T_{f(A)}^A\}$ (and $\bot_{\mathrm{Adam}} \notin U_f$). The standard nested fixed-point algorithm for turn-based generalized Büchi games computes Adam's winning region in time $O(|\mathcal{F}_P| \cdot |V_P| \cdot |E_P|) = |\mathcal{G}|^{O(\log(r+1))}$.

  - **Case B (Lexicographic preorder, or mixed conjunction/lexicographic):** For each $A \in L_P$, since $v_A \neq 1^{r_A}$, let $u^A \in \{0, 1\}^{r_A}$ be the immediate lexicographic successor of $v_A$ (adding $1$ in binary), so $\mathrm{payoff}_A(\pi) \succ_{\mathrm{lex}} v_A \iff \mathrm{payoff}_A(\pi) \succeq_{\mathrm{lex}} u^A$. Construct the complete deterministic Büchi automaton $\mathcal{B}_A(u^A)$ over alphabet $\mathsf{States}$ (refining Lemma 6.9, p. 51):
    - Let $I_A := \{0\} \cup \{i \in \{1, \dots, r_A\} \mid u_i^A = 1\}$ (so $1 \le |I_A| \le r_A + 1$). For $i \in I_A$, let $\mathrm{succ}_A(i) := \min\{j \in I_A \mid j > i\}$ if nonempty, else $0$.
    - States $Q_A := \{q_i \mid i \in I_A\}$, initial and unique accepting state $q_0$.
    - Transitions on letter $s \in \mathsf{States}$: from $q_0$, go to $q_{\mathrm{succ}_A(0)}$; from $q_i$ ($i \in I_A \setminus \{0\}$), (1) if there exists $k < i$ with $u_k^A = 0$ and $s \in T_k^A$, go to $q_0$; (2) else if $s \in T_i^A$, go to $q_{\mathrm{succ}_A(i)}$; (3) else stay in $q_i$.

    *Correctness of $\mathcal{B}_A(u^A)$:*
    - ($\Rightarrow$) Suppose $\pi$ visits $q_0$ infinitely often. If $\mathrm{succ}_A(\max I_A) = 0$ is taken infinitely often, then between consecutive $q_0$-visits every $T_i^A$ with $u_i^A = 1$ is visited, so $\mathrm{payoff}_A(\pi) \succeq_{\mathrm{lex}} u^A$. Otherwise, rule (1) fires infinitely often; let $k^*$ be the *minimum* index $k$ for which rule (1) fires on $T_k^A$ infinitely often. Then $u_{k^*}^A = 0$ and $\mathrm{Inf}(\pi) \cap T_{k^*}^A \neq \emptyset$. Moreover, after the finite point where no $k < k^*$ triggers rule (1) again, every time rule (1) fires for $k^*$ from some $q_i$ ($i > k^*$), the run has already passed through every $q_j$ with $j < k^*$ and $u_j^A = 1$, advancing via rule (2) on $T_j^A$; hence $\mathrm{Inf}(\pi) \cap T_j^A \neq \emptyset$ for all $j < k^*$ with $u_j^A = 1$. Therefore $\mathrm{payoff}_A(\pi) \succ_{\mathrm{lex}} u^A$.
    - ($\Leftarrow$) Suppose $\mathrm{payoff}_A(\pi) \succeq_{\mathrm{lex}} u^A$. From any visit to $q_0$, if $\mathrm{payoff}_A(\pi)_i = 1$ for all $i$ with $u_i^A = 1$, then rule (2) (or an earlier rule (1)) inevitably returns the run to $q_0$ from every $q_i$. Otherwise, let $k^*$ be the least index where $\mathrm{payoff}_A(\pi)_{k^*} \neq u_{k^*}^A$; then $\mathrm{payoff}_A(\pi)_{k^*} = 1$, $u_{k^*}^A = 0$, and $\mathrm{Inf}(\pi) \cap T_j^A \neq \emptyset$ for all $j < k^*$ with $u_j^A = 1$. From $q_0$, every $q_i$ with $i < k^*$ inevitably advances via rule (2) (or exits via rule (1)); once $i > k^*$, rule (1) fires upon the next visit to $T_{k^*}^A$ (or earlier), returning to $q_0$. Thus $q_0$ is visited infinitely often.

    *(For any player $A \in L_P$ with a conjunction preorder instead, use the $(r_A + 1)$-state DBA of Lemma 6.9, p. 51, recognizing $\bigwedge_{i=1}^{r_A} \mathsf{GF}(T_i^A)$.)*

    Form the synchronous product of $\mathcal{H}_P$ (reading $s$ when entering $(s, P)$) with $\prod_{A \in L_P} \mathcal{B}_A(u^A)$ (size $\le \prod_{A \in L_P} (r_A + 1) \le (r+1)^{\log_2 |\mathcal{G}|} = |\mathcal{G}|^{O(\log(r+1))}$). Because $L_P$ is finite, Adam's winning condition $\bigvee_{A \in L_P} \mathsf{GF}(\{q_0^A\})$ equals the **single** Büchi condition $\mathsf{GF}(F_P)$, where $F_P$ consists of $\top_{\mathrm{Adam}}$ (self-looping) together with all product states having $q_A = q_0^A$ for at least one $A \in L_P$ (with $\bot_{\mathrm{Adam}}$ a non-accepting self-loop). Solving this single turn-based Büchi game takes time $O(|V_P \times \prod_A Q_A| \cdot |E_P \times \prod_A Q_A|) = O(|V_P| \cdot |E_P| \cdot |\prod_A Q_A|^2) = |\mathcal{G}|^{O(\log(r+1))}$.

Summing over all $|\mathcal{S}_P| \le |\mathcal{G}|$ sets $P$ gives total time $|\mathcal{G}|^{O(\log(r+1))}$ per call to $W_{\mathcal{S}_P}(\mathcal{G}, v)$.

### 1.3. Safe-SCC Characterization and `SSG_safe` Algorithm

For any nonempty $K \subseteq \mathsf{States}$, define:
$$\mathrm{SafeMoves}(K) := \bigl\{(s, m) \mid s \in \mathsf{States},\, m \text{ legal at } s,\; \forall s' \neq \mathsf{Tab}(s, m),\; (s', \mathsf{Susp}((s, s'), m)) \in W_{\mathcal{S}_P}(\mathcal{G}, v(K))\bigr\},$$
$$\mathrm{SafeEdges}(K) := \bigl\{(s, s'') \in \mathsf{States}^2 \mid \exists m,\; (s, m) \in \mathrm{SafeMoves}(K) \land \mathsf{Tab}(s, m) = s''\bigr\}.$$

**Lemma A (Exact Characterization).** $\mathcal{G}$ has a pure Nash equilibrium from $s_{\mathrm{init}}$ iff there exist nonempty $K \subseteq \mathsf{States}$ and nonempty $E \subseteq K \times K$ such that:
1. $\langle K, E \rangle$ is strongly connected;
2. $E \subseteq \mathrm{SafeEdges}(K)$; and
3. $K$ is reachable from $s_{\mathrm{init}}$ in $(\mathsf{States}, \mathrm{SafeEdges}(K))$.

*Proof.*
- ($\Rightarrow$) Let $\sigma_{\mathsf{Agt}}$ be a pure NE from $s_{\mathrm{init}}$ with outcome $\pi = s_0 s_1 \dots$ ($s_0 = s_{\mathrm{init}}$). Set $K := \mathrm{Inf}(\pi) \neq \emptyset$ and $E := \{(u, w) \in K^2 \mid (u, w) \text{ occurs i.o. along } \pi\} \neq \emptyset$. Then $\langle K, E \rangle$ is strongly connected. For any step $i \ge 0$, let $m := \sigma_{\mathsf{Agt}}(\pi_{\le i})$ (so $\mathsf{Tab}(s_i, m) = s_{i+1}$) and pick any $s' \neq s_{i+1}$. Set $P_1 := \mathsf{Susp}((s_i, s'), m) \in \mathcal{S}_P$ (by Observation 4 above). From $(s', P_1)$, Eve's strategy induced by $\sigma_{\mathsf{Agt}}$ after history $\pi_{\le i} \cdot s'$ ensures that every compatible play $\rho$ in $\mathcal{H}(\mathcal{G}, v(K))$ satisfies $\pi_{\le i} \cdot \mathrm{proj}_1(\rho) = \mathrm{Out}(s_{\mathrm{init}}, \sigma_{\mathsf{Agt}}[A \mapsto \sigma'_A])$ for every $A \in \lambda(\rho)$ (by Definition 4.3 and Lemma 4.4, pp. 21–22), hence $\mathrm{payoff}_A(\mathrm{proj}_1(\rho)) \preceq_A v_A(K)$ because $\sigma_{\mathsf{Agt}}$ is a NE and objectives are prefix-independent. Thus $(s', P_1) \in W_{\mathcal{S}_P}(\mathcal{G}, v(K))$, so $(s_i, s_{i+1}) \in \mathrm{SafeEdges}(K)$ for all $i \ge 0$. Properties (2) and (3) follow immediately.
- ($\Leftarrow$) Given $\langle K, E \rangle$ satisfying (1)–(3), choose an infinite play $\pi = s_0 s_1 \dots$ with $s_0 = s_{\mathrm{init}}$, $(s_i, s_{i+1}) \in \mathrm{SafeEdges}(K)$ for all $i \ge 0$, and $\mathrm{Inf}(\pi) = K$ (walk in $\mathrm{SafeEdges}(K)$ to $K$, then traverse all edges of the strongly connected graph $\langle K, E \rangle$ cyclically forever). For each $i$, pick a legal move $m_i$ with $(s_i, m_i) \in \mathrm{SafeMoves}(K)$ and $\mathsf{Tab}(s_i, m_i) = s_{i+1}$. Define Eve's strategy $\sigma_\exists$ in $\mathcal{H}(\mathcal{G}, v(K))$ from $(s_{\mathrm{init}}, \mathsf{Agt})$ to play $m_i$ as long as Adam obeys $\pi$; upon the first deviation at step $i$ to $s' \neq s_{i+1}$, the suspect set becomes $P_1 = \mathsf{Susp}((s_i, s'), m_i) \in \mathcal{S}_P$ with $(s', P_1) \in W_{\mathcal{S}_P}(\mathcal{G}, v(K))$, after which Eve switches to a winning strategy from $(s', P_1)$. If Adam obeys forever, Eve's outcome is $\pi$ with payoff $v(K) \preceq v(K)$; if Adam ever deviates, Eve wins by prefix-independence. By Lemma 4.4 (p. 22) and Lemma 4.2 (p. 20), $\sigma_\exists$ yields a pure NE from $s_{\mathrm{init}}$ with outcome $\pi$. $\square$

**Algorithm `SSG_safe`($\langle U, F \rangle$):**
1. If $U = \emptyset$ or $F = \emptyset$, return $\emptyset$.
2. Compute $W_{\mathcal{S}_P}(\mathcal{G}, v(U))$ and $\mathrm{SafeEdges}(U)$.
3. If $\langle U, F \rangle$ is strongly connected and $F \subseteq \mathrm{SafeEdges}(U)$, return $\{\langle U, F \rangle\}$.
4. Otherwise, let $F' := F \cap \mathrm{SafeEdges}(U)$, compute the strongly connected components of $\langle U, F' \rangle$ having at least one edge (including self-loops), and return $\bigcup_{\langle U', F'' \rangle} \mathrm{SSG\_safe}(\langle U', F'' \rangle)$.

Finally, return `YES` iff some $\langle K^*, E^* \rangle \in \mathrm{SSG\_safe}(\langle \mathsf{States}, \mathsf{Edg} \rangle)$ has $K^*$ reachable from $s_{\mathrm{init}}$ in $(\mathsf{States}, \mathrm{SafeEdges}(K^*))$.

**Correctness & Complexity:** Soundness is immediate from Lemma A. For completeness, suppose $\langle K, E \rangle \subseteq \langle U, F \rangle$ satisfies (1)–(2). By monotonicity, $K \subseteq U \implies W_{\mathcal{S}_P}(\mathcal{G}, v(K)) \subseteq W_{\mathcal{S}_P}(\mathcal{G}, v(U)) \implies \mathrm{SafeEdges}(K) \subseteq \mathrm{SafeEdges}(U)$, so $E \subseteq F' = F \cap \mathrm{SafeEdges}(U)$. Since $\langle K, E \rangle$ is strongly connected with $E \neq \emptyset$, it is contained in a unique nontrivial SCC $\langle U', F'' \rangle$ of $\langle U, F' \rangle$. If step 3 does not terminate, either $F' \subsetneq F$ or $\langle U, F' \rangle$ is not strongly connected, so $|U'| + |F''| < |U| + |F|$. By induction, some returned $\langle K^*, E^* \rangle$ contains $\langle K, E \rangle$; again by monotonicity $\mathrm{SafeEdges}(K) \subseteq \mathrm{SafeEdges}(K^*)$, so $K^*$ is reachable from $s_{\mathrm{init}}$ in $(\mathsf{States}, \mathrm{SafeEdges}(K^*))$.

In the recursion tree of `SSG_safe`, sibling vertex sets are pairwise disjoint, so there are at most $|\mathsf{States}|$ leaves and at most $|\mathsf{States}| - 1$ branching calls (splitting into $\ge 2$ disjoint nonempty SCCs). Every unary non-leaf call returns a single proper sub-SCC with strictly smaller $|U| + |F|$, giving at most $|\mathsf{States}| + |\mathsf{Edg}|$ unary calls. Hence `SSG_safe` makes at most $3|\mathsf{States}| + |\mathsf{Edg}| = O(|\mathcal{G}|)$ total calls to $W_{\mathcal{S}_P}$. Each call takes time $|\mathcal{G}|^{O(\log(r+1))}$, giving total time $|\mathcal{G}|^{O(\log(r+1))} \subseteq \mathsf{QP}$. (When $r = O(1)$, $(r+1)^{\log_2 |\mathcal{G}|} = \mathrm{poly}(|\mathcal{G}|)$; when $\max_s |\mathrm{act}(s)| = O(1)$, $(r+1)^{\max_s |\mathrm{act}(s)|} = \mathrm{poly}(|\mathcal{G}|)$.) $\square$

---

## 2. Proof of Theorem 2 ($\mathrm{ETH}$ Lower Bound via $3\mathrm{SAT} \to k\text{-CLIQUE} \to \mathcal{G}_\varphi$)

Let $\varphi = C_1 \land \dots \land C_m$ be a $3\mathrm{SAT}$ instance ($m \ge 1$) with at most $3$ literals per clause. Set $k := \lceil \sqrt{m} \rceil \ge 1$, and partition the clauses into $k$ nonempty groups $\Gamma_1, \dots, \Gamma_k$ each of size at most $\lceil m / k \rceil \le \lceil \sqrt{m} \rceil$ (since $k = \lceil \sqrt{m} \rceil \le m$ for all $m \ge 1$). For each $j \in \{1, \dots, k\}$, let $X_j$ be the set of variables occurring in $\Gamma_j$, and let $V_j$ be the set of all partial assignments $u : X_j \to \{0, 1\}$ satisfying every clause in $\Gamma_j$. Since each clause has at most $3$ literals, $|X_j| \le 3|\Gamma_j| \le 3\lceil \sqrt{m} \rceil$, hence $|V_j| \le 2^{|X_j|} \le 2^{3\lceil \sqrt{m} \rceil} = 8^{\lceil \sqrt{m} \rceil}$.

If any $V_j = \emptyset$, $\varphi$ is unsatisfiable; output the $3$-state matching-pennies game (two players choosing $\{0, 1\}$ at $s_0$ into two mutually exclusive winning self-loops $w_0, w_1$, with no pure NE) padded with $k = \lceil \sqrt{m} \rceil$ dummy $\{0, 1\}$-players at $s_0$ (who do not affect transitions, have $\{\bot\}$ at $w_0, w_1$, and each hold the single Büchi target $\{w_0\}$). This padded NO-instance has no pure NE and satisfies $|\mathsf{Tab}(s_0)| = 2^{k+2} \cdot \lceil \log_2 3 \rceil = 2^{\Theta(\sqrt{m})}$, matching the size bound $2^{\sqrt{m}} \le |\mathcal{G}_\varphi| \le 2^{c\sqrt{m}}$ unconditionally for all $\varphi$.

Otherwise, every $V_j$ is nonempty. Define a $k$-partite graph $H = (V_1 \sqcup \dots \sqcup V_k, E_H)$ by putting an undirected edge $\{u, w\} \in E_H$ ($u \in V_j$, $w \in V_{j'}$, $j \neq j'$) iff $u(x) = w(x)$ for every $x \in X_j \cap X_{j'}$. Clearly:
$$\varphi \text{ is satisfiable} \iff H \text{ contains a } k\text{-clique } \{u_1, \dots, u_k\} \text{ with } u_j \in V_j \text{ for all } j.$$
(Because every clause lies in some $\Gamma_j$ and is satisfied by $u_j$, and pairwise agreement on $X_j \cap X_{j'}$ guarantees a well-defined global assignment $\bigcup_{j=1}^k u_j$.)

### 2.1. Construction of $\mathcal{G}_\varphi$

Construct a finite concurrent deterministic game $\mathcal{G}_\varphi$ with $k + 3$ players $\mathsf{Agt} = \{\mathsf{Eve}, R, Q, C_1, \dots, C_k\}$ and initial state $s_0$:
- **States:**
  $$\mathsf{States} := \{s_0, w_0\} \cup \bigcup_{b \in \{0, 1\}} \Bigl(\{t_1^{(b)}, \dots, t_k^{(b)}\} \cup \bigsqcup_{j=1}^k \{u^{(b)} \mid u \in V_j\}\Bigr).$$
- **Actions and transitions:**
  - At $s_0$: each player in $\{R, Q, C_1, \dots, C_k\}$ has actions $\{0, 1\}$ (and $\mathsf{Eve}$ has a dummy action $\{\bot\}$). For any legal move $m$:
    - If $m_{C_1} = \dots = m_{C_k} = 0$, go to $w_0$.
    - Else if $m_R = m_Q$, go to $t_1^{(0)}$.
    - Else ($m_R \neq m_Q$), go to $t_1^{(1)}$.
  - At $w_0$: all players have action $\{\bot\}$; self-loop $w_0 \to w_0$.
  - At $t_j^{(b)}$ ($b \in \{0, 1\}$, $1 \le j \le k$): $\mathsf{Eve}$ has action set $V_j$ (all other players have $\{\bot\}$); action $u \in V_j$ moves deterministically to $u^{(b)}$.
  - At $u^{(b)}$ ($u \in V_j$): all players have $\{\bot\}$; move deterministically to $t_{j+1}^{(b)}$ (indices mod $k$, so $t_{k+1}^{(b)} := t_1^{(b)}$).
- **Objectives:**
  - $\mathsf{Eve}$: single Büchi target $\{w_0, t_1^{(0)}, t_1^{(1)}\}$ (always wins).
  - $R$: single Büchi target $\{w_0, t_1^{(0)}\}$.
  - $Q$: single Büchi target $\{w_0, t_1^{(1)}\}$.
  - For each $j \in \{1, \dots, k\}$, enumerate $V_j = \{u_{j,1}, \dots, u_{j, N_j}\}$ ($N_j = |V_j| \ge 1$). Give player $C_j$ exactly $N_j$ Büchi target sets $T_{j, 1}, \dots, T_{j, N_j}$, where for each $u = u_{j, \ell} \in V_j$:
    $$T_{j, \ell}^{\mathrm{base}} := \bigl\{w^{(b)} \;\big|\; b \in \{0, 1\},\; w \in V_j \setminus \{u\}\bigr\} \;\cup\; \bigcup_{j' \neq j} \bigl\{w^{(b)} \;\big|\; b \in \{0, 1\},\; w \in V_{j'},\; \{u, w\} \notin E_H\bigr\}.$$
    - **Conjunction variant:** $T_{j, \ell} := T_{j, \ell}^{\mathrm{base}}$ for all $\ell \in \{1, \dots, N_j\}$.
    - **Lexicographic variant:** $T_{j, \ell} := T_{j, \ell}^{\mathrm{base}} \cup \{w_0\}$ for $1 \le \ell \le N_j - 1$, and $T_{j, N_j} := T_{j, N_j}^{\mathrm{base}}$.

*(Note: for $\mathsf{Eve}, R, Q$, a single Büchi target $T$ behaves identically under both conjunction and lexicographic preorders: $1 \succ 0$.)*

### 2.2. Exact Correctness (Both Preorders)

Observe first that for any $b \in \{0, 1\}$ and any infinite play $\pi^{(b)}$ starting at $t_1^{(b)}$:
1. Because $\pi^{(b)}$ traverses $t_1^{(b)} \to V_1^{(b)} \to \dots \to t_k^{(b)} \to V_k^{(b)} \to t_1^{(b)}$ cyclically, $\mathrm{Inf}(\pi^{(b)}) \cap V_j^{(b)} \neq \emptyset$ for every $j \in \{1, \dots, k\}$.
2. Since $w_0 \notin \mathrm{Inf}(\pi^{(b)})$, player $C_j$ satisfies $\mathrm{Inf}(\pi^{(b)}) \cap T_{j, \ell} = \emptyset$ iff $\mathrm{Inf}(\pi^{(b)}) \cap T_{j, \ell}^{\mathrm{base}} = \emptyset$.
3. By definition of $T_{j, \ell}^{\mathrm{base}}$ and (1), we have $\mathrm{Inf}(\pi^{(b)}) \cap T_{j, \ell}^{\mathrm{base}} = \emptyset$ iff $\mathrm{Inf}(\pi^{(b)}) \cap V_j^{(b)} = \{u_{j, \ell}^{(b)}\}$ AND every $w^{(b)} \in \mathrm{Inf}(\pi^{(b)}) \cap V_{j'}^{(b)}$ ($j' \neq j$) satisfies $\{u_{j, \ell}, w\} \in E_H$.
4. In **both** variants, $C_j$'s payoff on $w_0^\omega$ is $0$ (conjunction) or $(1, \dots, 1, 0)$ (lexicographic, which equals $(0)$ when $N_j = 1$). Because the unique vector in $\{0, 1\}^{N_j}$ strictly exceeding $w_0^\omega$'s payoff is $1^{N_j}$, we have:
   $$\mathrm{payoff}_{C_j}(\pi^{(b)}) \succ_{C_j} \mathrm{payoff}_{C_j}(w_0^\omega) \iff \forall \ell \in \{1, \dots, N_j\},\; \mathrm{Inf}(\pi^{(b)}) \cap T_{j, \ell}^{\mathrm{base}} \neq \emptyset.$$

- **($\Rightarrow$) Satisfiable implies pure NE:** Let $\{u_1, \dots, u_k\}$ ($u_j \in V_j$) be a $k$-clique in $H$. Define $\sigma$ to play $0$ for every player in $\{R, Q, C_1, \dots, C_k\}$ at $s_0$ (yielding outcome $w_0^\omega$), and at every history ending in $t_j^{(b)}$ ($b \in \{0, 1\}$), $\mathsf{Eve}$ chooses $u_j$. Players $\mathsf{Eve}, R, Q$ each achieve their maximum payoff $1$ on $w_0^\omega$ and cannot improve. If any single player $C_j$ deviates to $1$ at $s_0$, play enters $t_1^{(0)}$ (since $\sigma_R(s_0) = \sigma_Q(s_0) = 0$) and produces the cyclic play $\pi^{(0)} = (t_1^{(0)} u_1^{(0)} \dots t_k^{(0)} u_k^{(0)})^\omega$. Writing $u_j = u_{j, \ell_j}$, the clique property gives $\mathrm{Inf}(\pi^{(0)}) \cap T_{j, \ell_j}^{\mathrm{base}} = \emptyset$, so by (4) player $C_j$ does not strictly improve. (No player has multiple actions after entering $w_0$.) Hence $\sigma$ is a pure NE from $s_0$.

- **($\Leftarrow$) Pure NE implies satisfiable:** Let $\sigma$ be a pure NE from $s_0$ with outcome $\rho = \mathrm{Out}(s_0, \sigma)$.
  - If $\rho$ enters $t_1^{(0)}$, then $\exists j,\, \sigma_{C_j}(s_0) = 1$ and $\sigma_R(s_0) = \sigma_Q(s_0)$. Then $Q$ receives payoff $0$ on $\rho$, yet deviating at $s_0$ to $1 - \sigma_Q(s_0)$ sends play to $t_1^{(1)}$ where $Q$ receives payoff $1$ — contradiction.
  - Symmetrically, if $\rho$ enters $t_1^{(1)}$, player $R$ receives $0$ and improves to $1$ by deviating at $s_0$ to $1 - \sigma_R(s_0)$ — contradiction.
  - Hence $\rho = s_0 w_0^\omega$, which forces $\sigma_{C_j}(s_0) = 0$ for all $j \in \{1, \dots, k\}$.
  - Let $b := 0$ if $\sigma_R(s_0) = \sigma_Q(s_0)$, and $b := 1$ otherwise. For **every** $j \in \{1, \dots, k\}$, if $C_j$ unilaterally deviates to $1$ at $s_0$, the transition enters $t_1^{(b)}$ with the **exact same state history** $s_0 \cdot t_1^{(b)}$. Because only $\mathsf{Eve}$ has more than one action inside the $t_1^{(b)}$ component, the resulting play $\pi^{(b)}$ is **identical for all $j$**.
  - Since $\sigma$ is a pure NE, no $C_j$ strictly improves over $w_0^\omega$; by (4), for each $j \in \{1, \dots, k\}$ there exists $\ell_j \in \{1, \dots, N_j\}$ with $\mathrm{Inf}(\pi^{(b)}) \cap T_{j, \ell_j}^{\mathrm{base}} = \emptyset$. By (3), $\mathrm{Inf}(\pi^{(b)}) \cap V_j^{(b)} = \{u_{j, \ell_j}^{(b)}\}$ for all $j$, and $\{u_{j, \ell_j}, u_{j', \ell_{j'}}\} \in E_H$ for all $j \neq j'$. Thus $\{u_{1, \ell_1}, \dots, u_{k, \ell_k}\}$ is a $k$-clique in $H$, so $\varphi$ is satisfiable.

### 2.3. Size Bound and $\mathrm{ETH}$ Contradiction

With $k = \lceil \sqrt{m} \rceil$ and $N_j \le 8^{\lceil \sqrt{m} \rceil}$:
- $|\mathsf{States}| = 2 + 2k + 2\sum_{j=1}^k N_j = 2^{O(\sqrt{m})}$.
- $|\mathsf{Tab}(s_0)| = 2^{k+2} \cdot \lceil \log_2 |\mathsf{States}| \rceil = 2^{\Theta(\sqrt{m})}$, and $|\mathsf{Tab}(t_j^{(b)})| = N_j \cdot \lceil \log_2 |\mathsf{States}| \rceil = 2^{O(\sqrt{m})}$.
- The total encoding size of all target sets $T_{j, \ell}$ is $O\bigl((\sum_j N_j) \cdot |\mathsf{States}|\bigr) = 2^{O(\sqrt{m})}$.
- Construction time is polynomial in $|\mathcal{G}_\varphi|$, i.e., $2^{O(\sqrt{m})}$.

Thus $2^{\sqrt{m}} \le |\mathcal{G}_\varphi| \le 2^{c \sqrt{m}}$ for a universal constant $c > 0$. If unconstrained pure NE existence were solvable in time $|\mathcal{G}|^{o(\log |\mathcal{G}|)}$ (in particular, in polynomial time $|\mathcal{G}|^{O(1)}$), solving $\mathcal{G}_\varphi$ would decide $m$-clause $3\mathrm{SAT}$ in time $2^{O(\sqrt{m})} + (2^{c\sqrt{m}})^{o(c\sqrt{m})} = 2^{o(m)}$ (or $2^{O(\sqrt{m})}$ if in $\mathrm{P}$). By the Sparsification Lemma (Impagliazzo–Paturi–Zane, 2001), this decides $n$-variable $3\mathrm{SAT}$ in time $2^{o(n)}$, contradicting $\mathrm{ETH}$. $\square$

---

## Scope and Non-Claims

- Both sides of the `P` vs. `NP`-complete resolution are **conditional**: Theorem 1 rules out $\mathrm{NP}$-completeness assuming $\mathrm{NP} \not\subseteq \mathsf{QP}$, and Theorem 2 rules out $\mathrm{P}$ (and $|\mathcal{G}|^{o(\log |\mathcal{G}|)}$) assuming $\mathrm{ETH}$.
- Theorem 1 assumes the paper's explicit transition-table representation $\mathsf{Tab}$ (Definition 2.1, Remark 2.2, p. 7) and unconstrained pure NE existence; *constrained* pure NE existence remains $\mathrm{NP}$-complete (Corollary 6.20, p. 57), and succinct/circuit-encoded $\mathsf{Tab}$ makes unconstrained existence $\mathrm{NP}$-complete via the same gadget with $k = m$ clauses and width-$3$ targets.
- Theorem 2 requires total preorders (conjunction and lexicographic) and does not contradict Corollary 6.6 (p. 50), which shows that the non-total *subset* preorder is $\mathrm{P}$-complete.
- This proof and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
