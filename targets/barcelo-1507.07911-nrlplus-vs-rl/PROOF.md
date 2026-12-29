# Proof: $\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ (Even for Boolean Queries on Graph Databases)

## Definitions (from `arXiv:1507.07911v4`, Sections 2 and 5)

Fix finite alphabet $\Sigma = \{a, c_0, c_1, s, t\}$. A *data graph* over $\Sigma$ is $G = (V, E, \kappa)$ with finite node set $V$, edge relation $E \subseteq V \times \Sigma \times V$, and labeling $\kappa : V \to \mathbb{D}$. It is a *graph database* when $\kappa$ is injective. A *path* is a finite nonempty sequence $\rho = v_1 \sigma_1 v_2 \cdots v_{m-1} \sigma_{m-1} v_m$ ($m \ge 1$) with $(v_j, \sigma_j, v_{j+1}) \in E$.

- **$\mathrm{REM}$** over $\Sigma$ and $k$ registers $\{r_1, \dots, r_k\}$:
  $$e ::= \varepsilon \mid \sigma \mid e \cup e \mid e \cdot e \mid e^+ \mid e[c] \mid \downarrow \!\bar{r}.\, e,$$
  where $\sigma \in \Sigma$, $c ::= r_j^= \mid c \land c \mid \neg c$, and $\bar{r}$ is a tuple of registers. Semantics $\llbracket e \rrbracket_G \subseteq V \times \mathbb{D}_\bot^k \times \mathrm{Paths}(G) \times V \times \mathbb{D}_\bot^k$ is as in Section 5.1 (with $e^* := \varepsilon \cup e^+$).
  In particular, $(d, \lambda) \models r_j^=$ iff $d = \lambda_j$ (for $d \in \mathbb{D}$, $\lambda \in \mathbb{D}_\bot^k$; since $\bot \notin \mathbb{D}$, $\lambda_j = \bot$ makes $r_j^=$ false).
- **$\mathrm{NREM}$** adds $\langle e \rangle$: $\llbracket \langle e \rangle \rrbracket_G = \{(u, \lambda, u, u, \lambda) \mid \exists v, \rho', \lambda' : (u, \lambda, \rho', v, \lambda') \in \llbracket e \rrbracket_G\}$.
- **$\mathrm{RL}$** over $\Sigma$ and $\{r_1, \dots, r_k\}$:
  $$\mathrm{atom} ::= x = y \mid \pi = \pi' \mid \nu = \nu' \mid \nu = \bar{\bot} \mid (x, \pi, y) \mid e(\pi, \nu_1, \nu_2),$$
  $$\varphi ::= \mathrm{atom} \mid \neg \varphi \mid \varphi \lor \varphi \mid \exists x\, \varphi \mid \exists \pi\, \varphi \mid \exists \nu\, \varphi,$$
  where $e$ is a $\mathrm{REM}$ over $\Sigma$ and $\{r_1, \dots, r_k\}$, $\exists x$ ranges over $V$, $\exists \pi$ over $\mathrm{Paths}(G)$, and $\exists \nu$ over $D_\bot^k$ with $D = \{\kappa(v) \mid v \in V\}$.
- **$\mathrm{NRL}^+$** is the existential-positive fragment $\mathrm{RL}^+$ with atomic formulas $e(\pi, \nu_1, \nu_2)$ for $\mathrm{NREM}$s $e$.

*(Remark: $\mathrm{RL}$ trivially expresses non-monotone queries such as $\neg \exists x\,(x = x)$ that positive $\mathrm{NRL}^+$ cannot. Thus showing $\mathrm{NRL}^+ \not\subseteq \mathrm{RL}$ establishes that $\mathrm{NRL}^+$ and $\mathrm{RL}$ are incomparable — answering the question negatively in the literal inclusion sense and affirmatively in the sense that nesting adds expressiveness beyond $\mathrm{RL}$ — and immediately implies $\mathrm{RL} \subsetneq \mathrm{NRL}$.)*

---

## Theorem

There is a Boolean $\mathrm{NRL}^+$ query $\Phi_{\mathrm{even}}$ over $\Sigma = \{a, c_0, c_1, s, t\}$ (using $1$ unused register, or $0$ registers) that is **not** expressible in $\mathrm{RL}$, even over the class of finite graph databases (injective $\kappa$).

*(The exact same proof separates the binary query $\varphi_{\mathrm{even}}(x, y) :\equiv \exists \pi\, \exists \nu\, ((x, \pi, y) \land e_{\mathrm{even}}(\pi, \nu, \nu))$ over $\Sigma = \{a, c_0, c_1\}$ from $\mathrm{RL}$.)*

---

## Step 1: The Separating $\mathrm{NRL}^+$ Query

Let $e_0 := \langle c_0 \rangle \cdot a$, $e_1 := \langle c_1 \rangle \cdot a$, and define the $\mathrm{NREM}$ (containing no register tests or stores):
$$e_{\mathrm{even\text{-}st}} := \langle s \rangle \cdot e_0^* \cdot \bigl(e_1 \cdot e_0^* \cdot e_1 \cdot e_0^*\bigr)^* \cdot \langle c_0 \rangle \cdot \langle t \rangle,$$
and the Boolean $\mathrm{NRL}^+$ sentence:
$$\Phi_{\mathrm{even}} :\equiv \exists x\, \exists y\, \exists \pi\, \exists \nu\; \bigl((x, \pi, y) \land e_{\mathrm{even\text{-}st}}(\pi, \nu, \nu)\bigr).$$
*(Note: $\Phi_{\mathrm{even}}$ uses only $\exists, \land, (x, \pi, y)$, and one $\mathrm{NREM}$ atom, with $k = 1$ unused register — or any $k \ge 0$.)*

For any integers $P \ge 1$, $r \ge 1$, and any bitstring $w = b_0 b_1 \cdots b_N \in \{0, 1\}^{N+1}$ with $N = 3rP$ and $b_N = 0$, define the graph database $G(w) = (V, E, \kappa)$ over $\Sigma = \{a, c_0, c_1, s, t\}$:
- **Nodes:** spine $v_0, v_1, \dots, v_N$, private bit leaves $t_0, \dots, t_N$, and marker leaves $u_s, u_t$ ($2N + 4$ nodes total).
- **Edges:**
  - spine edges $(v_i, a, v_{i+1})$ for $0 \le i < N$;
  - bit-marker edges $(v_i, c_{b_i}, t_i)$ for $0 \le i \le N$;
  - endpoint markers $(v_0, s, u_s)$ and $(v_N, t, u_t)$.
- **Data values:** any injective map $\kappa : V \to \mathbb{D}$ (so $G(w)$ is a graph database).

Notice that:
- $v_0$ is the unique node with an outgoing $s$-edge, and $v_N$ is the unique node with an outgoing $t$-edge;
- every leaf $t_i, u_s, u_t$ has out-degree $0$;
- there is a unique path from $v_0$ to $v_N$, namely the spine $\rho_{\mathrm{full}} = v_0 a v_1 a \cdots a v_N$;
- for each $0 \le i \le N$, $\langle c_0 \rangle$ matches $(v_i, \lambda, v_i, v_i, \lambda)$ iff $b_i = 0$, and $\langle c_1 \rangle$ matches iff $b_i = 1$ (mutually exclusive).

Therefore $(v_0, \lambda, \rho_{\mathrm{full}}, v_N, \lambda) \in \llbracket e_{\mathrm{even\text{-}st}} \rrbracket_{G(w)}$ iff $b_0 \cdots b_{N-1} \in 0^*(1 0^* 1 0^*)^*$, i.e., iff $\sum_{i=0}^{N-1} b_i$ is **even**. Setting $B_0 := 0^P$, $B_1 := 1 0^{P-1}$,
$$w_0 := B_0^r B_1^{2r} 0, \qquad w_1 := B_0^{r-1} B_1^{2r+1} 0,$$
and $G_0 := G(w_0)$, $G_1 := G(w_1)$, both graphs have length $N = 3rP$ and $6rP + 4$ nodes, while $w_0$ has $2r$ ones (even) and $w_1$ has $2r + 1$ ones (odd). Hence:
$$G_0 \models \Phi_{\mathrm{even}}, \qquad G_1 \not\models \Phi_{\mathrm{even}}.$$

---

## Step 2: Exact Finite Boolean-Matrix Abstraction for $\mathrm{REM}$s on $G(w)$

Suppose for contradiction that some $\mathrm{RL}$ sentence $\varphi$ over $\Sigma$ and $k \ge 0$ registers $\{r_1, \dots, r_k\}$ defines $\Phi_{\mathrm{even}}$ on all graph databases. Let $E_\varphi$ be the finite set of $\mathrm{REM}$s occurring in $\varphi$, and let $q \ge 0$ be the quantifier nesting depth of $\varphi$.

### Thompson $\varepsilon$-NRA Compilation

Each $\mathrm{REM}$ $e \in E_\varphi$ compiles by standard structural induction into a finite register automaton $\mathcal{A}_e = (Q_e, \Delta_e, q_0^e, q_F^e)$ with transitions labeled by:
- a letter $\sigma \in \Sigma$,
- $\varepsilon$ (silent),
- $[c]$ (condition guard over $\{r_1, \dots, r_k\}$), or
- $\downarrow\!\bar{r}$ (register store):
1. $\varepsilon$: $q_0 \xrightarrow{\varepsilon} q_F$.
2. $\sigma \in \Sigma$: $q_0 \xrightarrow{\sigma} q_F$.
3. $e_1 \cup e_2$: fresh $q_0, q_F$ with $q_0 \xrightarrow{\varepsilon} q_0^{e_i}$ and $q_F^{e_i} \xrightarrow{\varepsilon} q_F$ ($i = 1, 2$).
4. $e_1 \cdot e_2$: $q_0 = q_0^{e_1}$, $q_F = q_F^{e_2}$, and $q_F^{e_1} \xrightarrow{\varepsilon} q_0^{e_2}$.
5. $e_1^+$: fresh $q_0, q_F$ with $q_0 \xrightarrow{\varepsilon} q_0^{e_1}$, $q_F^{e_1} \xrightarrow{\varepsilon} q_F$, and $q_F^{e_1} \xrightarrow{\varepsilon} q_0^{e_1}$.
6. $e_1[c]$: fresh $q_F$ with $q_F^{e_1} \xrightarrow{[c]} q_F$.
7. $\downarrow\!\bar{r}.\, e_1$: fresh $q_0$ with $q_0 \xrightarrow{\downarrow\!\bar{r}} q_0^{e_1}$.

*(An exact induction on $e$ confirms $(u, \lambda, \rho, v, \lambda') \in \llbracket e \rrbracket_G$ iff $\mathcal{A}_e$ has a run from $(q_0^e, \lambda)$ at $u$ to $(q_F^e, \lambda')$ at $v$ reading $\rho$, where $\varepsilon, [c], \downarrow\!\bar{r}$ stay at the current node $z$ — with $[c]$ requiring $(\kappa(z), \sigma) \models c$ and $\downarrow\!\bar{r}$ updating $\sigma \mapsto \sigma_{\bar{r} = \kappa(z)}$ — and $\sigma \in \Sigma$ traverses an edge $(z, \sigma, z')$ leaving $\sigma$ unchanged.)*

### Finite Abstraction Along a Simple $a$-Chain

Fix any data graph $G(w)$ (so $\kappa$ is injective), any pair of register tuples $\lambda, \lambda' \in D_\bot^k$, and let $U \subseteq D$ be the set of data values occurring in $\lambda$ or $\lambda'$ (so $|U| \le 2k$). Fix an injection $\mathrm{idx} : U \to \{1, \dots, 2k\}$. Define the *type* of a node $z \in V$ relative to $(U, \mathrm{idx})$ by
$$\alpha(z) := \begin{cases} \mathrm{idx}(\kappa(z)) & \text{if } \kappa(z) \in U, \\ \mathrm{FRESH} & \text{otherwise.} \end{cases}$$
Define the finite abstract state space
$$S_e := Q_e \times \bigl(\{\bot, \star, \mathrm{cur}\} \cup \{1, \dots, 2k\}\bigr)^k,$$
which has finite size $|S_e| = |Q_e| \cdot (2k + 3)^k$ independent of $w$ and $U$. At any node $z \in V$, define the abstraction map $\mathrm{abs}_z : D_\bot^k \to \{\bot, \star, \mathrm{cur}, 1, \dots, 2k\}^k$ coordinatewise by:
$$\mathrm{abs}_z(\sigma)_j := \begin{cases} \bot & \text{if } \sigma_j = \bot, \\ \mathrm{idx}(\sigma_j) & \text{if } \sigma_j \in U, \\ \mathrm{cur} & \text{if } \sigma_j = \kappa(z) \notin U, \\ \star & \text{if } \sigma_j \in D \setminus (U \cup \{\kappa(z)\}). \end{cases}$$

Define the following $|S_e| \times |S_e|$ Boolean matrices (under Boolean matrix multiplication $(AB)_{x,y} = \bigvee_z (A_{x,z} \land B_{z,y})$):
1. For each $\alpha \in \{\mathrm{FRESH}\} \cup \{1, \dots, 2k\}$, let $E_\alpha$ be the reflexive-transitive closure of the single-node transition relation on $S_e$ consisting of:
   - $(q, \tau) \to (q', \tau)$ for each $(q, \varepsilon, q') \in \Delta_e$;
   - $(q, \tau) \to (q', \tau)$ for each $(q, [c], q') \in \Delta_e$ such that $\tau$ satisfies $c$ under $\alpha$ (where atomic guard $r_j^=$ holds iff ($\alpha \neq \mathrm{FRESH}$ and $\tau_j = \alpha$) or ($\alpha = \mathrm{FRESH}$ and $\tau_j = \mathrm{cur}$));
   - $(q, \tau) \to (q', \tau')$ for each $(q, \downarrow\!\bar{r}, q') \in \Delta_e$, where $\tau'$ replaces every coordinate in $\bar{r}$ by $\alpha$ if $\alpha \neq \mathrm{FRESH}$, and by $\mathrm{cur}$ if $\alpha = \mathrm{FRESH}$.
2. Let $\mathrm{Step}_a$ contain $((q, \tau), (q', \tau'))$ iff $(q, a, q') \in \Delta_e$ and $\tau'$ is obtained from $\tau$ by replacing every occurrence of $\mathrm{cur}$ with $\star$ (leaving all other values unchanged).

**Lemma 1 (Exact Chain Simulation).** For any spine path $\rho = v_j a v_{j+1} a \cdots a v_l$ ($0 \le j \le l \le N$) in $G(w)$ and any $\lambda, \lambda' \in D_\bot^k$ with entries in $U \cup \{\bot\}$, let $\tau_{\mathrm{start}} := \mathrm{abs}_{v_j}(\lambda)$ and $\tau_{\mathrm{end}} := \mathrm{abs}_{v_l}(\lambda')$ (neither contains $\mathrm{cur}$ or $\star$). Then:
$$(v_j, \lambda, \rho, v_l, \lambda') \in \llbracket e \rrbracket_{G(w)} \iff \Bigl(E_{\alpha(v_j)} \cdot \mathrm{Step}_a \cdot E_{\alpha(v_{j+1})} \cdot \mathrm{Step}_a \cdots \mathrm{Step}_a \cdot E_{\alpha(v_l)}\Bigr)_{(q_0^e, \tau_{\mathrm{start}}),\,(q_F^e, \tau_{\mathrm{end}})} = 1.$$

*Proof.* First observe that because $\rho$ is a simple path on a directed chain and $\kappa$ is injective, the values $\kappa(v_j), \kappa(v_{j+1}), \dots, \kappa(v_l)$ are pairwise distinct.
- Along any prefix $v_j, \dots, v_s$, any concrete register assignment $\sigma$ reachable by $\mathcal{A}_e$ takes values strictly in $U \cup \{\bot\} \cup \{\kappa(v_j), \dots, \kappa(v_s)\}$.
- **Single-node transitions at $v_s$:** For any reachable $\sigma$ at $v_s$:
  - $[c]$: $\kappa(v_s) = \sigma_m$ holds iff ($\kappa(v_s) \in U$ and $\sigma_m = \kappa(v_s)$, i.e., $\mathrm{abs}_{v_s}(\sigma)_m = \alpha(v_s)$) or ($\kappa(v_s) \notin U$ and $\sigma_m = \kappa(v_s)$, i.e., $\mathrm{abs}_{v_s}(\sigma)_m = \mathrm{cur}$). Exact!
  - $\downarrow\!\bar{r}$: $\mathrm{abs}_{v_s}(\sigma_{\bar{r} = \kappa(v_s)})$ replaces every $m \in \bar{r}$ by $\mathrm{idx}(\kappa(v_s)) = \alpha(v_s)$ if $\kappa(v_s) \in U$, or by $\mathrm{cur}$ if $\kappa(v_s) \notin U$. Exact!
  (Conversely, note that two concrete registers holding distinct values in $\{\kappa(v_j), \dots, \kappa(v_{s-1})\} \setminus U$ are both mapped to $\star$, and neither can ever equal $\kappa(v_{s'})$ for any $s' \ge s$, nor equal any entry of $U$, so forgetting their identities is exact.)
- **Edge step $v_s \xrightarrow{a} v_{s+1}$:** Since $\kappa(v_{s+1}) \notin \{\kappa(v_j), \dots, \kappa(v_s)\}$, for any reachable $\sigma$ at $v_s$, $\mathrm{abs}_{v_{s+1}}(\sigma)$ is obtained from $\mathrm{abs}_{v_s}(\sigma)$ precisely by changing $\mathrm{cur}$ to $\star$ (and keeping $\bot, \star, \mathrm{idx}(d)$ unchanged). Exact!
- **Endpoint check at $v_l$:** Since all entries of $\lambda'$ lie in $U \cup \{\bot\}$, a reachable $\sigma$ at $v_l$ equals $\lambda'$ iff $\mathrm{abs}_{v_l}(\sigma) = \tau_{\mathrm{end}}$ (every $\bot$ matches $\bot$, every $d \in U$ matches $\mathrm{idx}(d)$ uniquely by injectivity of $\mathrm{idx}$, and neither $\mathrm{cur}$ nor $\star$ can match any entry of $\lambda'$).

By induction on $s = j, \dots, l$, the forward reachability relation on $S_e$ agrees identically with the Boolean matrix product. $\square$

### Ultimate Periodicity

For each $e \in E_\varphi$, define the single $|S_e| \times |S_e|$ Boolean matrix
$$M_e := \mathrm{Step}_a \cdot E_{\mathrm{FRESH}}.$$
Because there are only finitely many $|S_e| \times |S_e|$ Boolean matrices (at most $2^{|S_e|^2}$), the sequence $M_e^0, M_e^1, M_e^2, \dots$ (with $M_e^0 = I$) is ultimately periodic: there exist integers $t_e \ge 0$ and $p_e \ge 1$ such that
$$\forall x, y \ge t_e : \quad x \equiv y \pmod{p_e} \implies M_e^x = M_e^y.$$
Observe that for any two spine indices $a < b$ such that every strictly intermediate index $c \in (a, b)$ satisfies $\alpha(v_c) = \mathrm{FRESH}$, the factor between $E_{\alpha(v_a)}$ and $E_{\alpha(v_b)}$ equals:
$$\underbrace{(\mathrm{Step}_a \cdot E_{\mathrm{FRESH}}) \cdots (\mathrm{Step}_a \cdot E_{\mathrm{FRESH}})}_{b - a - 1 \text{ copies}} \cdot \mathrm{Step}_a \cdot E_{\alpha(v_b)} = M_e^{b - a - 1} \cdot \mathrm{Step}_a \cdot E_{\alpha(v_b)}.$$

---

## Step 3: Parameters and the $q$-Round $\mathrm{RL}$ Ehrenfeucht–Fraïssé Game

Set:
- $P := \mathrm{lcm}(\{1\} \cup \{p_e \mid e \in E_\varphi\}) \ge 1$;
- $t_{\max} := \max(\{0\} \cup \{t_e \mid e \in E_\varphi\})$;
- $T_{\mathrm{base}} := P \cdot (\lfloor t_{\max} / P \rfloor + 1)$ (so $P \mid T_{\mathrm{base}}$, $T_{\mathrm{base}} \ge P$, and $T_{\mathrm{base}} \ge t_{\max} + 1$);
- $B := 2(\max(2, k) + 1) \ge 6$;
- $T_i := B^{q - i} \cdot T_{\mathrm{base}}$ for $i = 0, 1, \dots, q$ (each $T_i$ is a multiple of $P$ and $\ge T_{\mathrm{base}} \ge P$);
- $r := 2 B^q \cdot (T_{\mathrm{base}} / P) = 2 T_0 / P \ge 2$.

Form $G_0 = G(B_0^r B_1^{2r} 0)$ and $G_1 = G(B_0^{r-1} B_1^{2r+1} 0)$ with $N = 3rP$, and designate anchor spine indices:
$$w_{\mathrm{anc}}^{(0)} := rP \quad (\text{in } G_0), \qquad w_{\mathrm{anc}}^{(1)} := (r - 1)P \quad (\text{in } G_1).$$

### Game Invariant $(I_i)$ at Round $i \in \{0, 1, \dots, q\}$

For any node $z \in V(G_m)$, define its *spine index* $\mathrm{sp}(z) \in \{0, \dots, N\}$ by $\mathrm{sp}(v_j) = \mathrm{sp}(t_j) = j$, $\mathrm{sp}(u_s) = 0$, $\mathrm{sp}(u_t) = N$. For any data value $d = \kappa(z)$, write $\mathrm{sp}(d) = \mathrm{sp}(z)$.

After $i$ rounds (assigning a subset of the node, path, and register variables of $\varphi$), let $A_0 \subseteq \{0, \dots, N\}$ (resp. $A_1 \subseteq \{0, \dots, N\}$) be the set containing the three anchors $\{0, w_{\mathrm{anc}}^{(m)}, N\}$ together with the spine indices of all assigned node variables, all endpoints of assigned path variables, and all non-$\bot$ coordinates of assigned register variables.

Invariant $(I_i)$ states that there is a strictly order-preserving bijection $f : A_0 \to A_1$ such that:
1. $f(0) = 0$, $f(w_{\mathrm{anc}}^{(0)}) = w_{\mathrm{anc}}^{(1)}$, $f(N) = N$;
2. For every $j \in A_0$, $j \equiv f(j) \pmod{P}$;
3. The induced map $\hat{f}$ on assigned objects — sending $v_j \mapsto v_{f(j)}$, $t_j \mapsto t_{f(j)}$, $u_s \mapsto u'_s$, $u_t \mapsto u'_t$, $\bot \mapsto \bot$, $\kappa_0(z) \mapsto \kappa_1(\hat{f}(z))$, and each path $\rho$ with endpoints $(z_1, z_2)$ to the unique path $\rho'$ with endpoints $(\hat{f}(z_1), \hat{f}(z_2))$ — matches every variable assignment in $G_0$ to the corresponding variable assignment in $G_1$;
4. For every pair of consecutive indices $j_1 < j_2$ in $A_0$ (so $f(j_1) < f(j_2)$ are consecutive in $A_1$), setting $d = j_2 - j_1$ and $d' = f(j_2) - f(j_1)$:
   - **either** $d = d'$,
   - **or** $d \ge T_i$, $d' \ge T_i$, and $d \equiv d' \pmod{P}$.

*(Consequence of (1) and (2): For every $j \in A_0$, $b_0(j) = b_1(f(j))$! Indeed, if $j < w_{\mathrm{anc}}^{(0)}$ then $f(j) < w_{\mathrm{anc}}^{(1)}$, so $b_0(j) = 0 = b_1(f(j))$; if $w_{\mathrm{anc}}^{(0)} \le j < N$ then $w_{\mathrm{anc}}^{(1)} \le f(j) < N$ and $j \equiv f(j) \pmod P$, so $b_0(j) = \mathbf{1}[P \mid j] = \mathbf{1}[P \mid f(j)] = b_1(f(j))$; if $j = N$ then $f(j) = N$ and $b_0(N) = 0 = b_1(N)$.)*

### Verification of Base Case $(I_0)$

At round $0$, $A_0 = \{0, rP, 3rP\}$ and $A_1 = \{0, (r-1)P, 3rP\}$. Conditions (1)–(3) hold trivially (all three indices are multiples of $P$). For (4):
- Left gap: $rP = 2T_0 \ge T_0$, $(r-1)P = 2T_0 - P \ge T_0$ (as $P \le T_{\mathrm{base}} \le T_0$), and both are $\equiv 0 \pmod P$.
- Right gap: $2rP = 4T_0 \ge T_0$, $(2r+1)P = 4T_0 + P \ge T_0$, and both are $\equiv 0 \pmod P$.

### Verification of Inductive Step $(I_i) \implies (I_{i+1})$

Suppose Spoiler quantifies a new variable (either $\exists x$, $\exists \pi$, or $\exists \nu$) in $G_0$ (the case of $G_1$ is completely symmetric by swapping the roles of $G_0, G_1$). The new variable introduces at most $s \le \max(2, k)$ new spine indices ($1$ for $x$, $2$ for $\pi$'s endpoints, at most $k$ for $\nu$'s non-$\bot$ entries).

Handle each existing gap $(j_1, j_2)$ of $A_0$ containing at least one new index independently. Let $j_1 = a_0 < a_1 < \cdots < a_t < a_{t+1} = j_2$ be the new indices strictly inside $(j_1, j_2)$, so $1 \le t \le s \le \max(2, k)$. Write $D = j_2 - j_1$ and $D' = f(j_2) - f(j_1)$, and let $g_h := a_{h+1} - a_h \ge 1$ for $0 \le h \le t$.
- **Case 1 ($D = D'$):** Set $f(a_h) := f(j_1) + (a_h - j_1)$. Every new sub-gap matches identically, and $f(a_h) \equiv a_h \pmod P$.
- **Case 2 ($D \ge T_i$, $D' \ge T_i$, and $D \equiv D' \pmod P$):** Call sub-gap $h$ *short* if $g_h < T_{i+1}$ and *long* if $g_h \ge T_{i+1}$. Since $t + 1 \le \max(2, k) + 1 = B/2$, the sum of all short sub-gaps is strictly less than $(B/2) T_{i+1} = T_i / 2 < D$, so at least one sub-gap $h^* \in \{0, \dots, t\}$ is long.
  - For each $h \neq h^*$:
    - if $g_h < T_{i+1}$, set $g'_h := g_h$ (exact match; $1 \le g'_h < T_{i+1}$);
    - if $g_h \ge T_{i+1}$, set $g'_h := T_{i+1} + (g_h \bmod P)$ (then $T_{i+1} \le g'_h < T_{i+1} + P \le 2T_{i+1}$ since $P \le T_{\mathrm{base}} \le T_{i+1}$, and $g'_h \equiv g_h \pmod P$ since $P \mid T_{i+1}$).
  - Set $g'_{h^*} := D' - \sum_{h \neq h^*} g'_h$.
  Then:
  - Since every $g'_h$ ($h \neq h^*$) satisfies $g'_h < 2T_{i+1}$ and $t \le \max(2, k)$, we have
    $$\sum_{h \neq h^*} g'_h < 2t T_{i+1} \le 2\max(2, k)\, T_{i+1} = (B - 2) T_{i+1} = T_i - 2T_{i+1} \le D' - 2T_{i+1},$$
    hence $g'_{h^*} > 2T_{i+1} > T_{i+1}$ (and $g_{h^*} \ge T_{i+1}$).
  - Since $D' \equiv D \pmod P$ and $g'_h \equiv g_h \pmod P$ for all $h \neq h^*$, we also have $g'_{h^*} \equiv g_{h^*} \pmod P$.
  - Setting $f(a_h) := f(j_1) + \sum_{l=0}^{h-1} g'_l$ yields strictly increasing indices in $(f(j_1), f(j_2))$ with $f(a_h) \equiv a_h \pmod P$ and satisfies (4) for every new sub-gap.

Mapping each new node/leaf/endpoint/register value via $\hat{f}$ (keeping node kind $v$/$t$/$u_s$/$u_t$ identical; for a path $\rho$ from $z_1$ to $z_2$, the unique path from $\hat{f}(z_1)$ to $\hat{f}(z_2)$ exists in $G_1$ because $\hat{f}$ preserves spine order and marker edges!) establishes $(I_{i+1})$.

### Preservation of All Atomic Formulas Under $(I_i)$ ($i \le q$)

At any leaf of $\varphi$ (depth $i \le q$), invariant $(I_i)$ holds:
- $x = y$, $\nu = \nu'$, $\nu = \bar{\bot}$, $(x, \pi, y)$: immediate because $\hat{f}$ is a bijection preserving endpoints and $\bot$.
- $\pi = \pi'$: in $G(w)$, every pair of nodes has at most one directed path between them, so $\pi = \pi'$ iff $\mathrm{start}(\pi) = \mathrm{start}(\pi') \land \mathrm{end}(\pi) = \mathrm{end}(\pi')$, preserved by $\hat{f}$.
- $e(\pi, \nu_1, \nu_2)$ (with $e \in E_\varphi$, $\rho$ from $z_1$ to $z_2$ in $G_0$, $\lambda, \lambda'$ values of $\nu_1, \nu_2$):
  Let $U$ be the set of data values in $\lambda \cup \lambda'$, with any injection $\mathrm{idx} : U \to \{1, \dots, 2k\}$, and use $\mathrm{idx}'(\hat{f}(d)) := \mathrm{idx}(d)$ on $U' = \hat{f}(U)$. Because $\hat{f}$ is a bijection on $U$, every node $z$ with $\kappa_0(z) \in U$ satisfies $\alpha_0(z) = \alpha_1(\hat{f}(z))$ (and $\kappa_0(z) \notin U \iff \alpha_0(z) = \mathrm{FRESH} \iff \alpha_1(\hat{f}(z)) = \mathrm{FRESH}$).
  - **If $z_1 = z_2$ (length $0$):** $\mathcal{A}_e$ runs using only $E_{\alpha(z_1)}$, identical in $G_0$ and $G_1$.
  - **If $z_1 = v_j$ and $z_2 = t_j$ (bit leaf edge):** edge label is $c_{b_0(j)} = c_{b_1(f(j))}$, and $\alpha_0(v_j) = \alpha_1(v_{f(j)})$, $\alpha_0(t_j) = \alpha_1(t_{f(j)})$; exact match.
  - **If $z_1 = v_0, z_2 = u_s$ (or $v_N, u_t$):** edge label is $s$ (resp. $t$) in both graphs, and node types match; exact match.
  - **If $z_1 = v_j, z_2 = v_l$ with $j < l$ (spine path):** let $j = p_0 < p_1 < \cdots < p_h = l$ be all indices of $A_0$ in $[j, l]$. Every strictly intermediate spine index $c \in (p_s, p_{s+1})$ lies outside $A_0$, hence has $\kappa_0(v_c) \notin U$ (and similarly in $G_1$), so $\alpha_0(v_c) = \mathrm{FRESH} = \alpha_1(v_{c'})$. By Lemma 1, satisfaction of $e(\pi, \nu_1, \nu_2)$ in $G_0$ (resp. $G_1$) is equivalent to entry $((q_0^e, \tau_{\mathrm{start}}), (q_F^e, \tau_{\mathrm{end}}))$ of
    $$E_{\alpha_0(v_{p_0})} \cdot \prod_{s=0}^{h-1} \Bigl(M_e^{p_{s+1} - p_s - 1} \cdot \mathrm{Step}_a \cdot E_{\alpha_0(v_{p_{s+1}})}\Bigr)$$
    (resp. with $f(p_s)$ and $\alpha_1$). For each $s$:
    - $\alpha_0(v_{p_s}) = \alpha_1(v_{f(p_s)})$ by condition (3);
    - writing $d_s = p_{s+1} - p_s$ and $d'_s = f(p_{s+1}) - f(p_s)$, by condition (4) either $d_s = d'_s$ (so $M_e^{d_s - 1} = M_e^{d'_s - 1}$) or $d_s, d'_s \ge T_i \ge T_{\mathrm{base}} \ge t_e + 1$ and $d_s \equiv d'_s \pmod P$, so $d_s - 1, d'_s - 1 \ge t_e$ and $d_s - 1 \equiv d'_s - 1 \pmod{p_e}$, whence $M_e^{d_s - 1} = M_e^{d'_s - 1}$ by ultimate periodicity of $M_e$.
    Thus the two matrix products are identical, so $(G_0, \alpha) \models e(\pi, \nu_1, \nu_2) \iff (G_1, \hat{f}(\alpha)) \models e(\pi, \nu_1, \nu_2)$.
  - **If $z_1 = v_j, z_2 = t_l$ with $j < l$ (spine path followed by leaf edge $c_{b_0(l)}$):** factor the last edge $(v_l, c_{b_0(l)}, t_l)$ as $\mathrm{Step}_{c_b} \cdot E_{\alpha(t_l)}$ right after the spine product from $v_j$ to $v_l$; exact same argument (using $b_0(l) = b_1(f(l))$ and $\alpha_0(t_l) = \alpha_1(t_{f(l)})$).
  - **If $z_1 = v_0, z_2 = u_s$ (already covered) or $z_1 = v_j, z_2 = u_t$ with $j < N$:** factor the last edge $(v_N, t, u_t)$ as $\mathrm{Step}_t \cdot E_{\alpha(u_t)}$; exact same argument.

By induction on the structure of $\varphi$, $G_0 \models \varphi \iff G_1 \models \varphi$, contradicting $G_0 \models \Phi_{\mathrm{even}}$ and $G_1 \not\models \Phi_{\mathrm{even}}$. $\square$
