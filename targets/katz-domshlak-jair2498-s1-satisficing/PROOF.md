# Disproof: Satisficing Plan Generation (and Plan Existence) for $\mathbf{S}_b^b(1)$ and $\mathbf{S}(1)$ Is $\mathrm{NP}$-Complete

**Target:** Michael Katz and Carmel Domshlak, *New Islands of Tractability of Cost-Optimal Planning*, *Journal of Artificial Intelligence Research* **32** (2008), 203–288, Section 1.2 (Figure 5(b) and p. 212 / PDF p. 10), `doi:10.1613/jair.2498`.

**Verdict:** **NO** (assuming $\mathrm{P} \neq \mathrm{NP}$). Plan existence is **$\mathrm{NP}$-complete**—and therefore satisficing plan generation is **$\mathrm{NP}$-hard** (no polynomial-time algorithm exists unless $\mathrm{P} = \mathrm{NP}$)—even for the most restricted class **$\mathbf{S}_b^b(1)$** (with maximum causal-graph in-degree $4$ and maximum out-degree $2$, binary variables, unary value-changing $1$-dependent operators, and directed-path singly connected DAG causal graphs), and hence also for **$\mathbf{S}_b(1)$**, **$\mathbf{S}^b(1)$**, and **$\mathbf{S}(1)$**.

---

## 1. Formal Definitions

Following Katz and Domshlak (*JAIR* **32**, 2008, §1.1–1.2, pp. 205–210, and §2, p. 213):

- A **$\mathbf{UB}$ planning task** is a tuple $\Pi = \langle V, A, I, G \rangle$ where:
  - $V$ is a finite set of **binary** (propositional) state variables, each with domain $D(v) = \{0, 1\}$;
  - $I : V \to \{0, 1\}$ is the initial complete state, and $G$ is a partial goal assignment on $V(G) \subseteq V$;
  - $A$ is a finite set of **unary, value-changing** actions: each $a = \langle \mathrm{pre}(a), \mathrm{eff}(a) \rangle$ satisfies $|V(\mathrm{eff}(a))| = 1$, and writing $V(\mathrm{eff}(a)) = \{v\}$, we have $v \in V(\mathrm{pre}(a))$ and $\mathrm{eff}(a)[v] = 1 - \mathrm{pre}(a)[v]$.
  - An action $a$ is *applicable* in a state $s$ iff $s[u] = \mathrm{pre}(a)[u]$ for all $u \in V(\mathrm{pre}(a))$; applying $a$ flips the value of its unique effect variable $v$ to $1 - \mathrm{pre}(a)[v]$ and leaves all other variables unchanged.
  - A *plan* is an action sequence $\rho = \langle a_1, \dots, a_L \rangle$ sequentially applicable from $I$ whose resulting state $s_L$ satisfies $s_L[v] = G[v]$ for all $v \in V(G)$.
- The **causal graph** $CG(\Pi)$ is the digraph on vertex set $V$ containing arc $(u, v)$ iff $u \neq v$ and some action $a \in A$ has $V(\mathrm{eff}(a)) = \{v\}$ and $u \in V(\mathrm{pre}(a))$.
- $\Pi$ belongs to **$\mathbf{S}$** (*directed-path singly connected*) if $CG(\Pi)$ is a DAG and there is at most one directed path from any vertex $u \in V$ to any other vertex $v \in V$.
- $\Pi$ belongs to **$\mathbf{S}_b^b$** if $\Pi \in \mathbf{S}$ and both the maximum in-degree and maximum out-degree of $CG(\Pi)$ are bounded by fixed constants.
- $\Pi$ is **$1$-dependent** (Definition 3, p. 210) if every action $a \in A$ has at most one *prevail* condition:
  $$\max_{a \in A}\, |\{u \in V \mid u \in V(\mathrm{pre}(a)) \setminus V(\mathrm{eff}(a))\}| \le 1.$$
- **$\mathbf{S}_b^b(1)$** (resp. **$\mathbf{S}(1)$**) denotes the class of all $1$-dependent tasks in $\mathbf{S}_b^b$ (resp. $\mathbf{S}$).
- **Plan existence** asks whether $\Pi$ admits a plan; **satisficing plan generation** outputs a plan if one exists and reports failure otherwise. (Clearly, a polynomial-time algorithm for satisficing plan generation decides plan existence in polynomial time.)

---

## 2. Main Theorem

**Theorem 1.** Plan existence for **$\mathbf{S}_b^b(1)$** (with $\max \mathrm{in\text{-}deg}(CG(\Pi)) \le 4$ and $\max \mathrm{out\text{-}deg}(CG(\Pi)) \le 2$) is **$\mathrm{NP}$-complete**. Consequently, plan existence is $\mathrm{NP}$-complete—and satisficing plan generation is $\mathrm{NP}$-hard—for **$\mathbf{S}_b^b(1)$**, **$\mathbf{S}_b(1)$**, **$\mathbf{S}^b(1)$**, and **$\mathbf{S}(1)$**.

### $\mathrm{NP}$-Membership

By Lemma 1 of Brafman and Domshlak (*JAIR* **18**, 2003, pp. 315–349; cited in Katz & Domshlak 2008, p. 213), every solvable $\mathbf{UB}$ task in $\mathbf{S}$ on $n$ variables admits a plan of length polynomial in $n$. (For the explicit image family constructed below, every solvable instance in fact admits a plan of length $2N + \sum_{w \in W} p_w + 4(m_+ + m_-) = O(\|\Pi\|)$.) Guessing such a plan and simulating it step-by-step places plan existence for $\mathbf{S}(1)$ and all its subclasses (including $\mathbf{S}_b^b(1)$) in $\mathrm{NP}$.

### $\mathrm{NP}$-Hardness (Self-Contained Reduction from $\mathrm{3\text{-}SAT}$)

Let $\mathcal{F}$ be an instance of $\mathrm{3\text{-}SAT}$, i.e., a finite conjunction of clauses $C_1, \dots, C_M$, each a disjunction of at most $3$ literals over Boolean variables $X$. Preprocess $\mathcal{F}$ in polynomial time:
- Discard any tautological clause containing both $v$ and $\neg v$, and remove duplicate occurrences of the same literal within a clause.
- If no clauses remain, output the fixed yes-instance $\Pi_{\mathrm{YES}} = \langle \{z_1\}, \{\langle \{z_1 \leftarrow 0\}, \{z_1 \leftarrow 1\} \rangle\}, \{z_1 \leftarrow 0\}, \{z_1 \leftarrow 1\} \rangle \in \mathbf{S}_b^b(1)$.
- If an empty clause occurs, output the fixed no-instance $\Pi_{\mathrm{NO}} = \langle \{z_1\}, \emptyset, \{z_1 \leftarrow 0\}, \{z_1 \leftarrow 1\} \rangle \in \mathbf{S}_b^b(1)$.

Otherwise $M \ge 1$, every clause has size in $\{1, 2, 3\}$ with distinct variables, and letting $X = \{v_1, \dots, v_N\}$ be the variables appearing in $\mathcal{F}$, we have $N \ge 1$.

#### Step 1: Equivalent Monotone Form $(\mathcal{P}, \mathcal{N})$

Create two fresh Boolean variables $v_r^+, v_r^-$ for each $r \in [N]$, setting $W := \{v_1^+, v_1^-, \dots, v_N^+, v_N^-\}$ ($|W| = 2N$). Define:
- A list of **positive clauses** $\mathcal{P} = (P_1, \dots, P_{m_+})$ consisting of:
  1. the $N$ binary clauses $\{v_r^+, v_r^-\}$ for $r \in [N]$, and
  2. for each original clause $C_\ell$ of $\mathcal{F}$, the set of variables in $W$ obtained by replacing each positive literal $v_r$ by $v_r^+$ and each negative literal $\neg v_r$ by $v_r^-$.

  Thus $m_+ = N + M \ge 2$, and every $P_j$ consists of $1, 2,$ or $3$ **distinct** variables in $W$.
- A list of **negative clauses** $\mathcal{N} = (N_1, \dots, N_{m_-})$ consisting of the $N$ binary clauses $N_r = \{v_r^+, v_r^-\}$ for $r \in [N]$ (interpreted as $\neg v_r^+ \vee \neg v_r^-$). Thus $m_- = N \ge 1$, and each $N_k$ has **exact** size $2$ with distinct variables.

**Claim 1.** $\mathcal{F}$ is satisfiable iff there exists an assignment $\alpha : W \to \{\mathrm{T}, \mathrm{F}\}$ such that every $P_j \in \mathcal{P}$ contains at least one $w$ with $\alpha(w) = \mathrm{T}$ and every $N_k \in \mathcal{N}$ contains at least one $w$ with $\alpha(w) = \mathrm{F}$.

*Proof.* ($\Rightarrow$) If $\beta : X \to \{\mathrm{T}, \mathrm{F}\}$ satisfies $\mathcal{F}$, define $\alpha(v_r^+) := \beta(v_r)$ and $\alpha(v_r^-) := \neg \beta(v_r)$. Each pair $\{v_r^+, v_r^-\}$ takes opposite truth values (satisfying both $P_r = \{v_r^+, v_r^-\}$ and $N_r = \{v_r^+, v_r^-\}$), and every rewritten clause $C_\ell$ retains a true literal. ($\Leftarrow$) Conversely, if $\alpha$ satisfies all clauses in $\mathcal{P}$ and $\mathcal{N}$, then for every $r \in [N]$ the clauses $\{v_r^+, v_r^-\} \in \mathcal{P}$ and $N_r = \{v_r^+, v_r^-\} \in \mathcal{N}$ force $\alpha(v_r^-) = \neg \alpha(v_r^+)$. Defining $\beta(v_r) := \alpha(v_r^+)$ therefore satisfies every original clause $C_\ell$ of $\mathcal{F}$. $\square$

Notice also that **every** variable $w \in W$ occurs in a nonempty list of positive clauses: let $1 \le j_{w,1} < \dots < j_{w,p_w} \le m_+$ be the indices $j$ with $w \in P_j$ (so $p_w \ge 1$ because $w \in \{v_r^+, v_r^-\} \in \mathcal{P}$), and let $k_w \in [m_-]$ be the **unique** index $k$ with $w \in N_k$ (namely $k_w = r$ if $w \in \{v_r^+, v_r^-\}$).

#### Step 2: Construction of $\Pi_{\mathcal{F}} = \langle V, A, I, G \rangle \in \mathbf{S}_b^b(1)$

Intuition: every variable in a set of irreversible ($0 \to 1$) chains flips exactly once. A global clock chain $Z = (z_1, \dots, z_{m_+}, z'_1, \dots, z'_{m_-})$ splits time at $t(z_{m_+})$: a variable $w \in W$ is assigned $\mathrm{T}$ iff its chain root $x_w$ flips before $z_{m_+}$. Each positive clause $P_j$ forces its gadget $c_j$ to pulse $0 \to 1 \to 0$ (witnessed by $d_j: 0 \to 1$), turning on via some $y_{w,b} = 1$ (after $t(x_w)$) and turning off via $z_j = 0$ (before $t(z_{m_+})$), forcing $t(x_w) < t(z_{m_+})$. Each negative clause $N_k$ forces $c'_k$ to pulse $0 \to 1 \to 0$ (witnessed by $d'_k: 0 \to 1$), turning on via $z'_k = 1$ (after $t(z_{m_+})$) and turning off via some $x_w = 0$ (before $t(x_w)$), forcing $t(z_{m_+}) < t(x_w)$.

Formally, define:

- **Variables $V$ (all binary, domain $\{0, 1\}$):**
  - Clock chain $Z$: $z_1, \dots, z_{m_+}, z'_1, \dots, z'_{m_-}$.
  - Variable chains $H_w$ (for each $w \in W$): $x_w, y_{w,1}, \dots, y_{w,p_w}$.
  - Clause variables $C$: $c_1, \dots, c_{m_+}, c'_1, \dots, c'_{m_-}$.
  - Witness variables $D$: $d_1, \dots, d_{m_+}, d'_1, \dots, d'_{m_-}$.
- **Initial state $I$ and goal $G$ (total goal, $V(G) = V$):**
  - $I[v] = 0$ for **all** $v \in V$.
  - $G[c_j] = 0$ ($j \in [m_+]$), $G[c'_k] = 0$ ($k \in [m_-]$), and $G[v] = 1$ for all $v \in Z \cup \bigl(\bigcup_{w \in W} H_w\bigr) \cup D$.
- **Actions $A$ (all unary, value-changing, and $1$-dependent):**
  1. *Clock chain $Z$:*
     - $\langle \{z_1 \leftarrow 0\},\, \{z_1 \leftarrow 1\} \rangle$;
     - for $2 \le j \le m_+$: $\langle \{z_{j-1} \leftarrow 1,\, z_j \leftarrow 0\},\, \{z_j \leftarrow 1\} \rangle$;
     - $\langle \{z_{m_+} \leftarrow 1,\, z'_1 \leftarrow 0\},\, \{z'_1 \leftarrow 1\} \rangle$;
     - for $2 \le k \le m_-$: $\langle \{z'_{k-1} \leftarrow 1,\, z'_k \leftarrow 0\},\, \{z'_k \leftarrow 1\} \rangle$.
  2. *Variable chains $H_w$ (for each $w \in W$):*
     - $\langle \{x_w \leftarrow 0\},\, \{x_w \leftarrow 1\} \rangle$;
     - $\langle \{x_w \leftarrow 1,\, y_{w,1} \leftarrow 0\},\, \{y_{w,1} \leftarrow 1\} \rangle$;
     - for $2 \le b \le p_w$: $\langle \{y_{w,b-1} \leftarrow 1,\, y_{w,b} \leftarrow 0\},\, \{y_{w,b} \leftarrow 1\} \rangle$.
  3. *Positive clause gadgets (for each $j \in [m_+]$):*
     - for each $w \in P_j$, letting $b \in [p_w]$ be the unique index with $j_{w,b} = j$:
       $$\mathrm{pos\_on}_{j,w} = \langle \{y_{w,b} \leftarrow 1,\, c_j \leftarrow 0\},\, \{c_j \leftarrow 1\} \rangle;$$
     - $\mathrm{pos\_off}_j = \langle \{z_j \leftarrow 0,\, c_j \leftarrow 1\},\, \{c_j \leftarrow 0\} \rangle$;
     - $\mathrm{pos\_done}_j = \langle \{c_j \leftarrow 1,\, d_j \leftarrow 0\},\, \{d_j \leftarrow 1\} \rangle$.
  4. *Negative clause gadgets (for each $k \in [m_-]$):*
     - $\mathrm{neg\_on}_k = \langle \{z'_k \leftarrow 1,\, c'_k \leftarrow 0\},\, \{c'_k \leftarrow 1\} \rangle$;
     - for each $w \in N_k$:
       $$\mathrm{neg\_off}_{k,w} = \langle \{x_w \leftarrow 0,\, c'_k \leftarrow 1\},\, \{c'_k \leftarrow 0\} \rangle;$$
     - $\mathrm{neg\_done}_k = \langle \{c'_k \leftarrow 1,\, d'_k \leftarrow 0\},\, \{d'_k \leftarrow 1\} \rangle$.

Clearly $\Pi_{\mathcal{F}}$ is constructed in polynomial time: $|V| = 3(m_+ + m_-) + 2N + \sum_{w \in W} p_w$ and $|A| = 3(m_+ + m_-) + 2N + 2\sum_{w \in W} p_w + 2m_-$.

#### Step 3: Verification That $\Pi_{\mathcal{F}} \in \mathbf{S}_b^b(1)$

- **$\mathbf{UB}$ and $1$-dependent:** Every variable has domain $\{0, 1\}$. Every action specifies a single effect variable $v$ with $\mathrm{pre}(a)[v] = 1 - \mathrm{eff}(a)[v]$, and at most one prevail variable $u \neq v$.
- **Degree bounds ($\max \mathrm{in\text{-}deg} \le 4$, $\max \mathrm{out\text{-}deg} \le 2$):**
  - Each $z_j$ ($j \in [m_+]$): $\mathrm{in\text{-}deg} \le 1$, $\mathrm{out\text{-}deg} = 2$ (next node in $Z$ and $c_j$).
  - Each $z'_k$ ($k \in [m_-]$): $\mathrm{in\text{-}deg} = 1$, $\mathrm{out\text{-}deg} \le 2$ (next node in $Z$ if $k < m_-$, and $c'_k$).
  - Each $x_w$ ($w \in W$): $\mathrm{in\text{-}deg} = 0$, $\mathrm{out\text{-}deg} = 2$ ($y_{w,1}$ and $c'_{k_w}$).
  - Each $y_{w,b}$ ($w \in W, b \in [p_w]$): $\mathrm{in\text{-}deg} = 1$, $\mathrm{out\text{-}deg} \le 2$ ($y_{w,b+1}$ if $b < p_w$, and $c_{j_{w,b}}$).
  - Each $c_j$ ($j \in [m_+]$): $\mathrm{in\text{-}deg} = |P_j| + 1 \in \{2, 3, 4\}$ (from $z_j$ and one $y_{w,b}$ per distinct $w \in P_j$), $\mathrm{out\text{-}deg} = 1$ ($d_j$).
  - Each $c'_k$ ($k \in [m_-]$): $\mathrm{in\text{-}deg} = |N_k| + 1 = 3$ (from $z'_k$ and the two $x_w$ for $w \in N_k$), $\mathrm{out\text{-}deg} = 1$ ($d'_k$).
  - Each $d_j, d'_k \in D$: $\mathrm{in\text{-}deg} = 1$, $\mathrm{out\text{-}deg} = 0$.
- **DAG:** Every arc within $Z$ or within $H_w$ strictly advances the chain index; every arc leaving $Z \cup \bigcup_w H_w$ enters $C$; every arc leaving $C$ enters $D$; and $D$ has out-degree $0$. Setting $\mathrm{layer}(x_w) = 0$, $\mathrm{layer}(y_{w,b}) = b$, $\mathrm{layer}(z_j) = j$, $\mathrm{layer}(z'_k) = m_+ + k$, $\mathrm{layer}(c) = L_{\max} + 1$ for $c \in C$, and $\mathrm{layer}(d) = L_{\max} + 2$ for $d \in D$ (where $L_{\max} = \max(m_+ + m_-, \max_w p_w)$) strictly increases along every arc.
- **Directed-path singly connected ($\mathbf{S}$):** Let $a, b \in V$ be distinct. Observe that every vertex in $Z$ (resp. $H_w$) has all its incoming arcs inside $Z$ (resp. $H_w$), and $C$ only has outgoing arcs to $D$, which has out-degree $0$.
  - If $b \in Z$ (resp. $b \in H_w$): any directed path to $b$ lies entirely within the simple directed path $Z$ (resp. $H_w$), so there is at most one path from $a$ to $b$.
  - If $b \in C$: any directed path from $a$ to $b$ must stay inside $a$'s own chain (so $a \in Z \cup \bigcup_w H_w$) until taking a direct arc into $b$. Because $b = c_j$ receives at most one arc from $Z$ (from $z_j$) and at most one arc from each $H_w$ (as $P_j$ contains distinct variables, and $b$ is uniquely determined by $j_{w,b} = j$), and $b = c'_k$ receives exactly one arc from $Z$ (from $z'_k$) and at most one arc from each $H_w$ (from $x_w$), there is at most one directed path from $a$ to $b$.
  - If $b \in D$: $b$ has a unique incoming arc from its corresponding $c \in C$, so every path from $a \neq c$ to $b$ consists of a path from $a$ to $c$ followed by $(c, b)$; by the previous case there is at most one such path. (If $a = c$, the single arc $(c, b)$ is unique because $CG(\Pi_{\mathcal{F}})$ is a DAG.)

Thus $\Pi_{\mathcal{F}} \in \mathbf{S}_b^b(1)$.

#### Step 4: Correctness of the Reduction

**($\Rightarrow$)** Suppose $\mathcal{F}$ is satisfiable. By Claim 1, pick $\alpha : W \to \{\mathrm{T}, \mathrm{F}\}$ satisfying every $P_j \in \mathcal{P}$ and every $N_k \in \mathcal{N}$. Execute the following five phases starting from $I \equiv 0$:
1. For each $w \in W$ with $\alpha(w) = \mathrm{T}$, flip the chain $H_w$ in order: $x_w, y_{w,1}, \dots, y_{w,p_w}$ (all become $1$).
2. For each $j \in [m_+]$, choose $w \in P_j$ with $\alpha(w) = \mathrm{T}$, let $b \in [p_w]$ satisfy $j_{w,b} = j$. Since $y_{w,b} = 1$ (from Phase 1), $z_j = 0$ (unchanged), $c_j = 0$, and $d_j = 0$, execute $\mathrm{pos\_on}_{j,w}$ ($c_j: 0 \to 1$), $\mathrm{pos\_done}_j$ ($d_j: 0 \to 1$), and $\mathrm{pos\_off}_j$ ($c_j: 1 \to 0$).
3. Flip the entire clock chain $Z$ in order: $z_1, \dots, z_{m_+}, z'_1, \dots, z'_{m_-}$ (all become $1$).
4. For each $k \in [m_-]$, choose $w \in N_k$ with $\alpha(w) = \mathrm{F}$. Since $z'_k = 1$ (from Phase 3), $x_w = 0$ (unchanged since $\alpha(w) = \mathrm{F}$), $c'_k = 0$, and $d'_k = 0$, execute $\mathrm{neg\_on}_k$ ($c'_k: 0 \to 1$), $\mathrm{neg\_done}_k$ ($d'_k: 0 \to 1$), and $\mathrm{neg\_off}_{k,w}$ ($c'_k: 1 \to 0$).
5. For each $w \in W$ with $\alpha(w) = \mathrm{F}$, flip the chain $H_w$ in order: $x_w, y_{w,1}, \dots, y_{w,p_w}$ (all become $1$).

Every action is applicable when executed, and the final state agrees with $G$ on all variables ($c_j = c'_k = 0$ and all other variables $= 1$). Its length is exactly $2N + \sum_{w \in W} p_w + 4(m_+ + m_-)$.

**($\Leftarrow$)** Conversely, suppose $\rho = \langle a_1, \dots, a_L \rangle$ is any valid plan for $\Pi_{\mathcal{F}}$, with induced state sequence $s_0 = I, s_1, \dots, s_L$ (so $a_t$ transforms $s_{t-1}$ into $s_t$).

Every variable $v \in Z \cup \bigcup_{w \in W} H_w$ starts at $I[v] = 0$, ends at $G[v] = 1$, and has **only** a single action flipping $0 \to 1$ (no $1 \to 0$ action). Therefore, each such $v$ flips from $0$ to $1$ at a **unique** step index $t(v) \in [L]$; in particular, for every $0 \le r \le L$:
$$s_r[v] = 0 \iff r < t(v), \qquad s_r[v] = 1 \iff r \ge t(v).$$
Moreover, the chain preconditions force strict monotonic ordering along every chain:
- $t(z_1) < t(z_2) < \dots < t(z_{m_+}) < t(z'_1) < \dots < t(z'_{m_-})$, and
- for every $w \in W$, $t(x_w) < t(y_{w,1}) < \dots < t(y_{w,p_w})$.

Define a truth assignment $\alpha : W \to \{\mathrm{T}, \mathrm{F}\}$ by
$$\alpha(w) := \mathrm{T} \iff t(x_w) < t(z_{m_+}).$$
We verify that $\alpha$ satisfies every clause in $\mathcal{P}$ and $\mathcal{N}$:
- **Positive clause $P_j$ ($j \in [m_+]$):** Since $s_0[d_j] = 0$ and $s_L[d_j] = 1$, the unique action $\mathrm{pos\_done}_j$ must fire at some step $s \in [L]$, requiring $s_{s-1}[c_j] = 1$. Since $s_0[c_j] = 0$, let $p \in \{1, \dots, s - 1\}$ be the last step before $s$ at which $c_j$ transitions from $0$ to $1$; then $a_p = \mathrm{pos\_on}_{j,w}$ for some $w \in P_j$ (with $j_{w,b} = j$), requiring $s_{p-1}[y_{w,b}] = 1$, hence $t(y_{w,b}) \le p - 1 < p$. On the other hand, since $a_s$ modifies $d_j \neq c_j$, we have $s_s[c_j] = 1$, while $s_L[c_j] = G[c_j] = 0$; let $q \in \{s + 1, \dots, L\}$ be the first step after $s$ at which $c_j$ transitions from $1$ to $0$. Then $a_q = \mathrm{pos\_off}_j$, requiring $s_{q-1}[z_j] = 0$, hence $q - 1 < t(z_j)$, i.e., $q \le t(z_j)$. Chaining inequalities yields
  $$t(x_w) < t(y_{w,b}) < p < s < q \le t(z_j) \le t(z_{m_+}),$$
  so $\alpha(w) = \mathrm{T}$.
- **Negative clause $N_k$ ($k \in [m_-]$):** Since $s_0[d'_k] = 0$ and $s_L[d'_k] = 1$, $\mathrm{neg\_done}_k$ fires at some step $s \in [L]$, requiring $s_{s-1}[c'_k] = 1$. Let $p \in \{1, \dots, s - 1\}$ be the last step before $s$ at which $c'_k$ flips $0 \to 1$; then $a_p = \mathrm{neg\_on}_k$, requiring $s_{p-1}[z'_k] = 1$, hence $t(z'_k) \le p - 1 < p$. Since $s_s[c'_k] = 1$ and $s_L[c'_k] = G[c'_k] = 0$, let $q \in \{s + 1, \dots, L\}$ be the first step after $s$ at which $c'_k$ flips $1 \to 0$; then $a_q = \mathrm{neg\_off}_{k,w}$ for some $w \in N_k$, requiring $s_{q-1}[x_w] = 0$, hence $q - 1 < t(x_w)$, i.e., $q \le t(x_w)$. Chaining inequalities yields
  $$t(z_{m_+}) < t(z'_k) < p < s < q \le t(x_w),$$
  so $\alpha(w) = \mathrm{F}$.

By Claim 1, $\mathcal{F}$ is satisfiable. This completes the proof of Theorem 1. $\square$

---

## 3. Summary Against Katz & Domshlak (*JAIR* **32**, 2008, Figure 5)

| Fragment | $k = 1$ | $k = 2$ | $k = 3$ | $k = \Theta(n)$ |
|---|---|---|---|---|
| Cost-optimal $\mathbf{S}_b^b(k)$ (Fig. 5a) | $\mathrm{NPC}$ (Thm. 11) | — | — | $\mathrm{NPC}$ |
| Satisficing $\mathbf{S}_b^b(k)$ (Fig. 5b) | **$\mathrm{NPC}$ (Theorem 1)** | $\mathrm{NPC}$ (Thm. 12) | — | $\mathrm{NPC}$ |

Thus, for $\mathbf{S}_b^b(k)$ and $\mathbf{S}(k)$, the complexity of satisficing plan generation coincides with that of cost-optimal plan generation at every $k \ge 1$ (all $\mathrm{NP}$-complete).

---

## 4. Scope and Non-Claims

- This proof settles the open cell $\mathbf{S}_b^b(1)$ in Figure 5(b) and the open question on satisficing plan generation for $\mathbf{S}(1)$ on p. 212 of Katz and Domshlak (*JAIR* **32**, 2008): plan existence is $\mathrm{NP}$-complete and satisficing plan generation is $\mathrm{NP}$-hard (assuming $\mathrm{P} \neq \mathrm{NP}$) for $\mathbf{S}_b^b(1)$ (with $\mathrm{in\text{-}deg} \le 4, \mathrm{out\text{-}deg} \le 2$), and therefore also for $\mathbf{S}_b(1)$, $\mathbf{S}^b(1)$, and $\mathbf{S}(1)$.
- It does **not** optimize the constant degree bounds $(4, 2)$ (e.g., whether $\mathrm{in\text{-}deg} \le 3$ or $\mathrm{out\text{-}deg} \le 2$ with $\mathrm{in\text{-}deg} \le 2$ stays $\mathrm{NP}$-complete).
- It does **not** address the other open question mentioned on p. 212 ($\mathbf{P}(k)$ for constant $k = O(1)$ — note that $\mathbf{P}(2)$ and $\mathbf{P}(3)$ were later addressed in Giménez & Jonsson 2009/2012), nor does it address non-binary domains or non-unary operators.
- In $\Pi_{\mathcal{F}}$, every variable $v \in Z \cup \bigcup_w H_w$ starts at $0$, ends at $1$, and flips once, giving an exact plan length of $2N + \sum_w p_w + 4(m_+ + m_-)$ on yes-instances. For general $\mathbf{S}(1)$ $\mathrm{NP}$-membership, the proof cites Lemma 1 of Brafman and Domshlak (*JAIR* **18**, 2003, pp. 315–349; Katz & Domshlak 2008, p. 213).
- `verify.py` uses pure integer arithmetic (zero floats, division, modulo, exponentiation, shifts, or bitwise operators) to verify Claim 1, all syntactic properties of $\Pi_{\mathcal{F}}$ (binary, unary value-changing, $1$-dependent, exact degree bounds, DAG, exact all-pairs directed-path count $\le 1$), exact forward plan simulation, and exact state-space BFS solvability equivalence on small $\mathrm{3\text{-}SAT}$ instances (both satisfiable and unsatisfiable); the universal $\mathrm{NP}$-completeness theorem is established by the proof above.
- Nothing in this document has been externally peer-reviewed or formalized in Lean 4.
