# Proof: Arbitrary Boolean Combinations of `WISL` Quantitative Games Are `EXPTIME`-Complete

## Theorem

**Theorem 1.** The threshold problem (and finite-memory strategy synthesis problem) for two-player zero-sum turn-based games with **arbitrary Boolean combinations** of heterogeneous quantitative objectives in $\mathcal{W} := \{\mathsf{WMP}, \mathsf{Inf}, \mathsf{Sup}, \mathsf{LimInf}, \mathsf{LimSup}\}$ (`arXiv:1511.08334v3`, `Conclusion.tex` L6 item (ii); *CONCUR 2016*, *LIPIcs* **59**:11:1–11:15, Remark 3(i)) is **$\mathsf{EXPTIME}$-complete**, and exponential-memory strategies are sufficient (and necessary) for both players.

This closes the prior `EXPTIME`-hard vs `EXPSPACE` gap completely.

---

## Lower Bound ($\mathsf{EXPTIME}$-Hardness & Exponential Memory)

By the fixed-window mean-payoff lower bound of Chatterjee–Doyen–Randour–Raskin (2015) `[2]` (restated in `[1]`, *CONCUR 2016* Theorem 2 and `arXiv:1511.08334v3` `Preliminaries.tex` L347–348), the threshold problem for the conjunction $\mathsf{WMP}(\lambda_1, \nu_1) \cap \mathsf{WMP}(\lambda_2, \nu_2)$ of already two fixed-window mean-payoff objectives is $\mathsf{EXPTIME}$-hard and requires exponential memory for both players. Since a conjunction is a special case of an arbitrary Boolean combination, $\mathsf{EXPTIME}$-hardness and the exponential memory lower bound carry over immediately.

---

## Upper Bound ($\mathsf{EXPTIME}$ Membership & Exponential-Memory Synthesis)

Let $I = (G, v_0, \Phi)$ be an instance of size $|I|$ (with binary-encoded integer edge weights, binary-encoded rational thresholds $\nu_m = a_m / b_m$ with $b_m \in \mathbb{N}_{\ge 1}$, and binary-encoded window sizes $\lambda_m \in \mathbb{N}_{\ge 1}$), where:
- $G = (V_1, V_2, E, w)$ is a deadlock-free $n$-weighted two-player game structure ($w : E \to \mathbb{Z}^n$);
- $v_0 \in V := V_1 \uplus V_2$ is the initial vertex;
- $\Phi$ is an arbitrary propositional Boolean formula (over $\land, \lor, \neg$, of size $|\Phi|$) whose atoms are $q \ge 1$ atomic objectives $\Omega_1, \dots, \Omega_q$, where each $\Omega_m$ refers to some dimension $d_m \in \{1, \dots, n\}$ and has the form $f_m(\sim_m \nu_m)$ with $f_m \in \{\mathsf{Inf}, \mathsf{Sup}, \mathsf{LimInf}, \mathsf{LimSup}\}$ and ${\sim_m} \in \{\ge, >, \le, <\}$, or $\mathsf{WMP}(\lambda_m, \sim_m \nu_m)$ with $\lambda_m \ge 1$.

*(If $q = 0$, $\Phi$ is a constant Boolean formula, evaluated directly in $O(|\Phi|)$ time with memoryless strategies.)*

### Step 1: Normalization of Atomic Objectives (Preserving Exact Negations)

For each atom $\Omega_m$ ($m \in \{1, \dots, q\}$) on dimension $d_m$ with rational threshold $\nu_m = a_m / b_m$ ($a_m \in \mathbb{Z}, b_m \in \mathbb{N}_{\ge 1}$), define a dedicated integer edge-weight function $w'_m : E \to \mathbb{Z}$ and a normalized positive atom $\widetilde{\Omega}_m$ (denoted $p_m$):

- **$\Omega_m = \mathsf{WMP}(\lambda_m, \sim_m a_m / b_m)$:**
  Define the integer edge-weight function $w'_m$ and closing threshold $\theta_m \in \{0, 1\}$ directly for each relation:
  - If ${\sim_m} = {\ge}$: set $w'_m(e) := b_m w_{d_m}(e) - a_m$ and $\theta_m := 0$.
  - If ${\sim_m} = {>}$: set $w'_m(e) := b_m w_{d_m}(e) - a_m$ and $\theta_m := 1$.
  - If ${\sim_m} = {\le}$: set $w'_m(e) := a_m - b_m w_{d_m}(e)$ and $\theta_m := 0$.
  - If ${\sim_m} = {<}$: set $w'_m(e) := a_m - b_m w_{d_m}(e)$ and $\theta_m := 1$.
  In all four cases set $\widetilde{\Omega}_m := \mathsf{WMP}(\lambda_m, w'_m, \theta_m) := \{\rho : \forall k \ge 0\, \exists l \in \{1, \dots, \lambda_m\},\, \sum_{j=k}^{k+l-1} w'_m(\rho_j, \rho_{j+1}) \ge \theta_m\}$.
  *(Check exact equivalence using integrality of $w'_m(e)$ and $b_m \ge 1$: for every history $\rho[k..k+l]$ of length $l \ge 1$, $\mathsf{MP}(\rho[k..k+l]) \ge a_m/b_m \iff \sum (b_m w_{d_m} - a_m) \ge 0$, $\mathsf{MP} > a_m/b_m \iff \sum (b_m w_{d_m} - a_m) > 0 \iff \sum (b_m w_{d_m} - a_m) \ge 1$, $\mathsf{MP} \le a_m/b_m \iff \sum (a_m - b_m w_{d_m}) \ge 0$, and $\mathsf{MP} < a_m/b_m \iff \sum (a_m - b_m w_{d_m}) > 0 \iff \sum (a_m - b_m w_{d_m}) \ge 1$. Note that `<` and `>` are NOT obtained by negating `WMP(>=)` / `WMP(<=)`, which would swap $\forall k\, \exists l$ with $\exists k\, \forall l$!)*

- **$\Omega_m = f_m(\sim_m a_m / b_m)$ with $f_m \in \{\mathsf{Inf}, \mathsf{Sup}, \mathsf{LimInf}, \mathsf{LimSup}\}$:**
  Since every play takes values in the finite set $\{w_{d_m}(e) : e \in E\}$, the extrema $\inf, \sup, \liminf, \limsup$ are attained. Define the predicate $\pi_m(e) \in \{0, 1\}$ to hold iff $b_m w_{d_m}(e) \sim_m a_m$. Reversing the inequality flips the quantifier ($\inf \leftrightarrow \sup$, $\liminf \leftrightarrow \limsup$), yielding the exact 8-case equivalence:
  - $f_m = \mathsf{Inf},\, {\sim_m} \in \{\ge, >\}$ (all-edges, `all`): $\Omega_m(\rho) \iff \forall k,\, \pi_m(e_k) = 1$.
  - $f_m = \mathsf{Sup},\, {\sim_m} \in \{\le, <\}$ (all-edges, `all`): $\Omega_m(\rho) \iff \forall k,\, \pi_m(e_k) = 1$.
  - $f_m = \mathsf{Sup},\, {\sim_m} \in \{\ge, >\}$ (some-edge, `some`): $\Omega_m(\rho) \iff \exists k,\, \pi_m(e_k) = 1$.
  - $f_m = \mathsf{Inf},\, {\sim_m} \in \{\le, <\}$ (some-edge, `some`): $\Omega_m(\rho) \iff \exists k,\, \pi_m(e_k) = 1$.
  - $f_m = \mathsf{LimInf},\, {\sim_m} \in \{\ge, >\}$ (eventually-all, `ev_all`): $\Omega_m(\rho) \iff \forall^\infty k,\, \pi_m(e_k) = 1$.
  - $f_m = \mathsf{LimSup},\, {\sim_m} \in \{\le, <\}$ (eventually-all, `ev_all`): $\Omega_m(\rho) \iff \forall^\infty k,\, \pi_m(e_k) = 1$.
  - $f_m = \mathsf{LimSup},\, {\sim_m} \in \{\ge, >\}$ (infinitely-often, `io`): $\Omega_m(\rho) \iff \exists^\infty k,\, \pi_m(e_k) = 1$.
  - $f_m = \mathsf{LimInf},\, {\sim_m} \in \{\le, <\}$ (infinitely-often, `io`): $\Omega_m(\rho) \iff \exists^\infty k,\, \pi_m(e_k) = 1$.
  *(Sanity check: on $[-1, 1^\omega]$, $\inf \le 0 \iff \exists k\, w_k \le 0$ (`true`) and $\sup \le 0 \iff \forall k\, w_k \le 0$ (`false`); on $(-1, 1)^\omega$, $\liminf \le 0 \iff \exists^\infty k\, w_k \le 0$ (`true`) and $\limsup \le 0 \iff \forall^\infty k\, w_k \le 0$ (`false`).)*

Let $\Phi_0(p_1, \dots, p_q)$ be the formula obtained from $\Phi$ by replacing each atom $\Omega_m$ with $p_m$. Note $|\Phi_0| = |\Phi|$, and let $W'_m := \max_{e \in E} |w'_m(e)|$ for each $\mathsf{WMP}$ atom $m$ (bit-length $O(|I|)$, so $W'_m \le 2^{O(|I|)}$).

### Step 2: Single Deterministic Product Arena $(G', \Psi)$ with Per-Coordinate Absorbing Flags

Unlike a pure conjunction (where a single global sink $\beta$ suffices), for an arbitrary Boolean combination each coordinate $m$ must track its own truth value independently while the game vertex $v \in V$ and all other coordinates continue evolving along every play.

For each $m \in \{1, \dots, q\}$, define a finite deterministic tracker $(T_m, t_m^0, \delta_m, F_m)$ over edges $E$ (with $t_m^0 \in T_m$, $\delta_m : T_m \times E \to T_m$, and $F_m \subseteq T_m$):

1. **If $\Omega_m$ is $\mathsf{WMP}$ (so $\widetilde{\Omega}_m = \mathsf{WMP}(\lambda_m, w'_m, \theta_m)$ with $\theta_m \in \{0, 1\}$):**
   Set
   $$T_m := \bigl(\{-\lambda_m W'_m, \dots, 0\} \times \{0, \dots, \lambda_m - 1\}\bigr) \cup \{\beta_m\}, \qquad t_m^0 := (0, 0), \qquad F_m := \{\beta_m\}.$$
   For every $e \in E$:
   - $\delta_m(\beta_m, e) := \beta_m$ (absorbing **in coordinate $m$ only**);
   - $\delta_m((s, l), e) := (0, 0)$ if $s + w'_m(e) \ge \theta_m$;
   - $\delta_m((s, l), e) := (s + w'_m(e),\, l + 1)$ if $s + w'_m(e) < \theta_m$ and $l < \lambda_m - 1$;
   - $\delta_m((s, l), e) := \beta_m$ if $s + w'_m(e) < \theta_m$ and $l = \lambda_m - 1$.
   *(Range check: since $\theta_m \in \{0, 1\}$ and $s + w'_m(e) \in \mathbb{Z}$, whenever $s \in \{-l W'_m, \dots, 0\}$ and $s + w'_m(e) < \theta_m$ with $l < \lambda_m - 1$, we have $-(l+1)W'_m \le s + w'_m(e) \le \theta_m - 1 \le 0$, so the state stays in $T_m$.)*
   **Exactness:** We claim a play $\rho = \rho_0 \rho_1 \cdots$ satisfies $\widetilde{\Omega}_m$ iff the tracker run $(t_m^r)_{r \ge 0}$ never hits $\beta_m$, equivalently iff it visits $F_m = \{\beta_m\}$ only finitely often:
   - *($\Rightarrow$)* Suppose $\rho \in \widetilde{\Omega}_m$, and suppose for contradiction that the tracker first hits $\beta_m$ at step $k + \lambda_m$. Then the tracker was at $(0, 0)$ at step $k$ and satisfied $\sum_{j=k}^{k+l-1} w'_m(\rho_j, \rho_{j+1}) < \theta_m$ for every $l \in \{1, \dots, \lambda_m\}$, contradicting that the $\lambda_m$-window starting at $k$ closes.
   - *($\Leftarrow$)* Suppose the tracker never hits $\beta_m$, and let $0 = k_0 < k_1 < k_2 < \cdots$ be all indices where it visits $(0, 0)$. For every $i \ge 0$, we have $k_{i+1} - k_i \in \{1, \dots, \lambda_m\}$, $\sum_{j=k_i}^{k_{i+1}-1} w'_m(\rho_j, \rho_{j+1}) \ge \theta_m$, and $\sum_{j=k_i}^{k'-1} w'_m(\rho_j, \rho_{j+1}) \le \theta_m - 1$ for every $k' \in \{k_i + 1, \dots, k_{i+1} - 1\}$ (by integrality). Hence for every $k' \in \{k_i + 1, \dots, k_{i+1} - 1\}$, subtracting yields $\sum_{j=k'}^{k_{i+1}-1} w'_m(\rho_j, \rho_{j+1}) \ge \theta_m - (\theta_m - 1) = 1 \ge \theta_m$ with $1 \le k_{i+1} - k' < \lambda_m$. Therefore every $\lambda_m$-window along $\rho$ closes, so $\rho \in \widetilde{\Omega}_m$.
   Since $\beta_m$ is absorbing in coordinate $m$, $\rho$ hits $\beta_m$ iff $t_m^r \in F_m$ for infinitely many $r$. Thus $\widetilde{\Omega}_m(\rho) \iff \neg \bigl(\mathsf{Inf}(t_m) \cap F_m \neq \emptyset\bigr)$.

2. **Type `all` ($\mathsf{Inf}(\ge, >)$ and $\mathsf{Sup}(\le, <)$):** $T_m := \{0, 1\}$, $t_m^0 := 0$, $F_m := \{1\}$, $\delta_m(1, e) := 1$, $\delta_m(0, e) := 0$ if $\pi_m(e) = 1$ else $1$. Then $\Omega_m(\rho) \iff \neg (\mathsf{Inf}(t_m) \cap F_m \neq \emptyset)$.

3. **Type `some` ($\mathsf{Sup}(\ge, >)$ and $\mathsf{Inf}(\le, <)$):** $T_m := \{0, 1\}$, $t_m^0 := 0$, $F_m := \{1\}$, $\delta_m(1, e) := 1$, $\delta_m(0, e) := 1$ if $\pi_m(e) = 1$ else $0$. Then $\Omega_m(\rho) \iff (\mathsf{Inf}(t_m) \cap F_m \neq \emptyset)$.

4. **Type `ev_all` ($\mathsf{LimInf}(\ge, >)$ and $\mathsf{LimSup}(\le, <)$):** $T_m := \{0, 1\}$, $t_m^0 := 0$, $F_m := \{1\}$, $\delta_m(t, e) := 0$ if $\pi_m(e) = 1$ else $1$. Then $\Omega_m(\rho) \iff \neg (\mathsf{Inf}(t_m) \cap F_m \neq \emptyset)$.

5. **Type `io` ($\mathsf{LimSup}(\ge, >)$ and $\mathsf{LimInf}(\le, <)$):** $T_m := \{0, 1\}$, $t_m^0 := 0$, $F_m := \{1\}$, $\delta_m(t, e) := 1$ if $\pi_m(e) = 1$ else $0$. Then $\Omega_m(\rho) \iff (\mathsf{Inf}(t_m) \cap F_m \neq \emptyset)$.

Form the unweighted product arena $G' = (V'_1, V'_2, E')$:
- $V' := V \times \prod_{m=1}^q T_m$, with $(v, \mathbf{t}) \in V'_p \iff v \in V_p$;
- $v'_0 := (v_0, t_1^0, \dots, t_q^0)$;
- $((v, \mathbf{t}),\, (v', \mathbf{t}')) \in E' \iff e = (v, v') \in E$ and $t'_m = \delta_m(t_m, e)$ for all $m \in \{1, \dots, q\}$.
- For each $m \in \{1, \dots, q\}$, define the color set $U_m := \{(v, \mathbf{t}) \in V' : t_m \in F_m\}$.

Since each tracker is deterministic and $G$ has no deadlocks, $G'$ has no deadlocks and induces a bijection between plays $\rho$ from $v_0$ in $G$ and plays $\rho'$ from $v'_0$ in $G'$. Replacing each $\mathsf{WMP}$ atom $p_m$ and each `all`/`ev_all` atom $p_m$ in $\Phi_0$ by $\neg c_m$, and each `some`/`io` atom $p_m$ by $c_m$, produces a Boolean formula $\Psi(c_1, \dots, c_q)$ of size $|\Psi| = O(|\Phi|)$ such that:
$$\rho \in \Phi(\Omega_1, \dots, \Omega_q) \iff \Psi\bigl(S(\rho')\bigr) = 1,$$
where $S(\rho') := \{m \in \{1, \dots, q\} : \mathsf{Inf}(\rho') \cap U_m \neq \emptyset\}$.

**Size of $G'$:** Writing $\lambda := \max(\{1\} \cup \{\lambda_m : \Omega_m \text{ is }\mathsf{WMP}\})$ and $W' := \max(\{1\} \cup \{W'_m : \Omega_m \text{ is }\mathsf{WMP}\})$:
$$N := |V'| \le |V| \cdot \bigl((\lambda W' + 1)\lambda + 1\bigr)^q = 2^{\mathrm{poly}(|I|)}, \qquad M := |E'| \le |E| \cdot \bigl((\lambda W' + 1)\lambda + 1\bigr)^q = 2^{\mathrm{poly}(|I|)}.$$
Note also that $G'$ is built explicitly in time $O((N + M) \cdot q) = 2^{\mathrm{poly}(|I|)}$.

### Step 3: Solving the $q$-Color Emerson–Lei Game $(G', \Psi)$ in Time $(3kN)^k \cdot O(N + M + |\Phi|)$

We prove by induction on $k = |C|$ the correctness, complexity, and memory bound of the following self-contained McNaughton–Zielonka recursive algorithm $\mathsf{Solve}(H, C, \Psi_1, \alpha)$, which takes:
- a deadlock-free unweighted game arena $H = (V_1, V_2, E)$ with $|V(H)| \le N$;
- a subset of active colors $C \subseteq \{1, \dots, q\}$ of size $k = |C|$ with vertex sets $\{U_c \subseteq V(H) : c \in C\}$;
- a Boolean formula $\Psi_1$ over $\{c_1, \dots, c_q\}$ (of size $|\Phi|$) and a partial assignment $\alpha : \{1, \dots, q\} \setminus C \to \{0, 1\}$ fixing all inactive colors.

It returns the partition $(W_1, W_2)$ of $V(H)$ into winning regions for Players 1 and 2 for the prefix-independent objective $\Psi_1(\alpha \cup S(\rho))$ (where $S(\rho) = \{c \in C : \mathsf{Inf}(\rho) \cap U_c \neq \emptyset\}$), together with deterministic Moore machines $(\mathcal{M}_1, \mathcal{M}_2)$ implementing winning strategies from every vertex of $W_1$ and $W_2$, respectively.

**Algorithm $\mathsf{Solve}(H, C, \Psi_1, \alpha)$:**
1. If $V(H) = \emptyset$: return $(\emptyset, \emptyset)$ with trivial empty machines.
2. If $k = 0$: evaluate $b := \Psi_1(\alpha) \in \{0, 1\}$ in $O(|\Phi|)$ time. If $b = 1$, return $(V(H), \emptyset)$ with a 1-state memoryless strategy for Player 1 (picking any outgoing edge at each $v \in V_1(H)$, existing since $H$ is deadlock-free); otherwise return $(\emptyset, V(H))$ with a 1-state memoryless strategy for Player 2.
3. Otherwise ($k \ge 1$): evaluate $b := \Psi_1(\alpha \cup (C \mapsto 1))$ (whether seeing all colors in $C$ infinitely often wins for Player 1). Let $p := 1$ if $b = 1$ else $2$, $\bar{p} := 3 - p$, and $\Psi_p := \Psi_1$ if $p = 1$ else $\neg \Psi_1$ (so $\Psi_p(\alpha \cup (C \mapsto 1)) = 1$).
4. Initialize $H' \leftarrow H$, $W_{\bar{p}} \leftarrow \emptyset$, and a list of peeled regions $\mathcal{L} \leftarrow [\,]$.
5. Repeat:
   - If $V(H') = \emptyset$, break.
   - `changed` $\leftarrow \mathrm{false}$.
   - For each $c \in C$:
     - Compute $X_c := \mathsf{Attr}_p(H', U_c \cap V(H'))$ (in $O(|V(H')| + |E(H')|)$ time) and $T_c := V(H') \setminus X_c$.
     - Since $T_c$ is $p$-closed and $H'$ is deadlock-free, $H'[T_c]$ is deadlock-free (every $v \in T_c \cap V_p$ keeps all its outgoing edges in $T_c$, and every $v \in T_c \cap V_{\bar{p}}$ has at least one outgoing edge in $T_c$).
     - Recursively compute $(R_p^{(c)}, R_{\bar{p}}^{(c)}, \sigma_p^{(c)}, \sigma_{\bar{p}}^{(c)}) := \mathsf{Solve}(H'_p[T_c],\, C \setminus \{c\},\, \Psi_p,\, \alpha \cup \{c \mapsto 0\})$, where $H'_p[T_c] := (T_c \cap V_p(H'),\, T_c \cap V_{\bar{p}}(H'),\, E(H') \cap T_c^2)$ swaps the role-1 and role-2 vertex sets when $p = 2$ (so role 1 is always Player $p$ with objective $\Psi_p$, and role 2 is Player $\bar{p}$ with objective $\neg \Psi_p$).
     - If $R_{\bar{p}}^{(c)} \neq \emptyset$:
       - Compute $A := \mathsf{Attr}_{\bar{p}}(H', R_{\bar{p}}^{(c)})$ together with its memoryless attractor strategy $\tau_A$ reaching $R_{\bar{p}}^{(c)}$ from $A$.
       - Append $(A, R_{\bar{p}}^{(c)}, \tau_A, \sigma_{\bar{p}}^{(c)})$ to $\mathcal{L}$.
       - Update $W_{\bar{p}} \leftarrow W_{\bar{p}} \cup A$, $H' \leftarrow H'[V(H') \setminus A]$ (which is $\bar{p}$-closed and deadlock-free), `changed` $\leftarrow \mathrm{true}$, and break the `for` loop to restart step 5.
   - If `changed` $= \mathrm{false}$, break.
6. Set $W_p := V(H')$.
   - **Strategy $\sigma_{\bar{p}}$ on $W_{\bar{p}}$:** Notice the sets $A_1, \dots, A_s$ recorded in $\mathcal{L}$ partition $W_{\bar{p}}$, where $H'_j := H \setminus (A_1 \cup \dots \cup A_{j-1})$ is the subgame at peel step $j$ and $A_j = \mathsf{Attr}_{\bar{p}}(H'_j, R_{\bar{p}}^{(c_j)})$. Use a single initial dispatch state $m_0$ plus, for each $j \in \{1, \dots, s\}$, a 1-state attractor mode $\mathsf{att}_j$ and the states of $\sigma_{\bar{p}}^{(c_j)}$. At any vertex $v \in W_{\bar{p}}$:
     - from $m_0$, let $j$ be the unique index with $v \in A_j$ and dispatch to stratum $j$: if $v \in R_{\bar{p}}^{(c_j)}$, play $\sigma_{\bar{p}}^{(c_j)}$'s initial action at $v$ and transition to $\sigma_{\bar{p}}^{(c_j)}$'s post-$v$ state; otherwise play $\tau_{A_j}(v)$ and transition to $\mathsf{att}_j$;
     - from $\mathsf{att}_j$ or a state $m$ of $\sigma_{\bar{p}}^{(c_j)}$: first check whether $v \in A_j$ (when in $\mathsf{att}_j$) or $v \in R_{\bar{p}}^{(c_j)}$ (when in $\sigma_{\bar{p}}^{(c_j)}$). If not, $v$ lies in some strictly earlier stratum $A_{j'}$ with $j' < j$ (proved below), so reset and dispatch freshly to stratum $j'$ as above; otherwise continue with $\tau_{A_j}(v)$ / enter $\sigma_{\bar{p}}^{(c_j)}$ (if in $\mathsf{att}_j$) or advance $\sigma_{\bar{p}}^{(c_j)}$ from $m$ at $v$ (if in $\sigma_{\bar{p}}^{(c_j)}$).
   - **Strategy $\sigma_p$ on $W_p$:** If $W_p = \emptyset$, take the empty machine. Otherwise order $C = \{c_1, \dots, c_k\}$ cyclically. For each $r \in \{1, \dots, k\}$, keep a dispatch state $\mathsf{disp}_r$, a 1-state attractor mode $\mathsf{att}_r$ (for the memoryless attractor strategy $\tau_{X_{c_r}}$ in $H'$ to $U_{c_r} \cap W_p$), and a copy of $\sigma_p^{(c_r)}$ (winning for $p$ on all of $T_{c_r} = W_p \setminus X_{c_r}$). Start in $\mathsf{disp}_1$. When in $\mathsf{disp}_r$ at vertex $v \in W_p$:
     - if $v \in U_{c_r}$, take any outgoing edge in $H'$ (exists since $H'$ is deadlock-free and stays in $W_p$ since $H'$ is $\bar{p}$-closed) and update memory to $\mathsf{disp}_{r+1}$ (indices mod $k$);
     - else if $v \in X_{c_r}$, play $\tau_{X_{c_r}}(v)$ and update memory to $\mathsf{att}_r$ (staying in $\mathsf{att}_r$ until a vertex of $U_{c_r}$ is reached, at which point take any edge in $H'$ and update memory to $\mathsf{disp}_{r+1}$);
     - else ($v \in T_{c_r}$), play $\sigma_p^{(c_r)}$'s initial action at $v$ and update memory to $\sigma_p^{(c_r)}$'s post-$v$ state (whenever play subsequently leaves $T_{c_r}$, it must enter $X_{c_r}$ because $T_{c_r}$ is $p$-closed and $W_p$ is $\bar{p}$-closed; on the first vertex in $X_{c_r}$, switch to $\mathsf{att}_r$, and upon hitting $U_{c_r}$, take one step and advance to $\mathsf{disp}_{r+1}$).
7. Return $(W_1, W_2, \sigma_1, \sigma_2)$ (mapping $(p, \bar{p})$ back to $(1, 2)$).

#### Proof of Correctness (by Induction on $k = |C|$)

The base case $k = 0$ is immediate. For $k \ge 1$, assume correctness for $k - 1$:
- **Every peeled region $A_j$ is winning for Player $\bar{p}$ (and $W_{\bar{p}} = \biguplus_{j=1}^s A_j$ is winning for Player $\bar{p}$):** By induction on $j$, each $H'_j = H \setminus (A_1 \cup \dots \cup A_{j-1})$ is a $\bar{p}$-closed subgame of $H$: if $u \in V(H'_j) \cap V_{\bar{p}}$ had an edge to $A_{j'}$ ($j' < j$), it would have been pulled into $A_{j'} = \mathsf{Attr}_{\bar{p}}(H'_{j'}, R_{\bar{p}}^{(c_{j'})})$. Hence $\sigma_{\bar{p}}$ never leaves $W_{\bar{p}}$, and from any $v \in A_j$ (whether at a $\bar{p}$-vertex obeying $\sigma_{\bar{p}}$, or at a $p$-vertex taking any outgoing edge in $H$), the next vertex either stays in $A_j \subseteq V(H'_j)$ or jumps to some strictly earlier stratum $A_{j'}$ with $j' < j$. Furthermore, when in $\sigma_{\bar{p}}^{(c_j)}$ at a vertex $v \in R_{\bar{p}}^{(c_j)}$, because $T_{c_j} = V(H'_j) \setminus X_{c_j}$ is $p$-closed in $H'_j$ and $R_{\bar{p}}^{(c_j)}$ is $p$-closed in $H'_j[T_{c_j}]$ (by determinacy of the inductive call: if a $p$-vertex in $R_{\bar{p}}^{(c_j)}$ had an edge inside $T_{c_j}$ leaving $R_{\bar{p}}^{(c_j)}$, Player $p$ would win from it in $H'_p[T_{c_j}]$, contradiction), the next vertex either stays in $R_{\bar{p}}^{(c_j)}$ or jumps to some $A_{j'}$ with $j' < j$ (it cannot enter $V(H'_j) \setminus R_{\bar{p}}^{(c_j)}$). Consequently, along any play from $W_{\bar{p}}$ consistent with $\sigma_{\bar{p}}$, the active stratum index $j \in \{1, \dots, s\}$ is non-increasing and therefore drops at most $s - 1$ times before stabilizing permanently at some $j^*$. After that finite reset step, the play stays in $A_{j^*}$ under $\tau_{A_{j^*}}$ (forcing arrival in $R_{\bar{p}}^{(c_{j^*})}$ in at most $|A_{j^*}|$ steps) and then stays permanently inside $R_{\bar{p}}^{(c_{j^*})} \subseteq T_{c_{j^*}}$ following $\sigma_{\bar{p}}^{(c_{j^*})}$ from its initial state. Since $T_{c_{j^*}} \cap U_{c_{j^*}} = \emptyset$, the suffix avoids $U_{c_{j^*}}$ ($c_{j^*} \notin S(\rho)$) and satisfies $\neg \Psi_p(\alpha \cup \{c_{j^*} \mapsto 0\} \cup S(\rho)) = 1$ by the inductive hypothesis; by prefix-independence of $\Psi_p$, $\sigma_{\bar{p}}$ wins in $H$ from all of $W_{\bar{p}}$.
- **The surviving region $W_p = V(H')$ is winning for Player $p$:** Since `changed` $= \mathrm{false}$, for every $c \in C$ we have $R_{\bar{p}}^{(c)} = \emptyset$, so by the inductive hypothesis $\sigma_p^{(c)}$ wins $(H'[T_c], C \setminus \{c\}, \Psi_p, \alpha \cup \{c \mapsto 0\})$ from all of $T_c$. Moreover, $H'$ is $\bar{p}$-closed and deadlock-free, so $\sigma_p$ never leaves $W_p$. Consider any outcome $\rho$ from $W_p$ consistent with $\sigma_p$:
  - *Case 1 (infinitely many phase transitions):* Every phase $r \in \{1, \dots, k\}$ terminates only after visiting a vertex of $U_{c_r}$. Thus $S(\rho) = C$, and by choice of $p$, $\Psi_p(\alpha \cup C) = 1$, so Player $p$ wins.
  - *Case 2 (eventually stuck in a single phase $r$):* After some finite step $K$, the play stays forever in phase $r$. It cannot visit $X_{c_r}$ after step $K$, because once in $X_{c_r}$ the attractor strategy $\tau_{X_{c_r}}$ forces hitting $U_{c_r}$ within $|X_{c_r}|$ steps and advancing to phase $r + 1$. Thus for all steps $\ge K$, the play remains inside $T_{c_r}$ and is consistent with $\sigma_p^{(c_r)}$. Hence $c_r \notin S(\rho)$, and by the inductive hypothesis $\Psi_p(\alpha \cup \{c_r \mapsto 0\} \cup S(\rho)) = \Psi_p(\alpha \cup S(\rho)) = 1$, so Player $p$ wins.

This proves both correctness and determinacy (and validates the claim that $R_{\bar{p}}^{(c_j)}$ is $p$-closed in $H'[T_{c_j}]$).

*(Minor implementation note on Case 2: if at step $K$ the play enters $T_{c_r}$ from $U_{c_{r-1}}$ at a vertex $v \in T_{c_r}$, $\sigma_p$ switches into $\sigma_p^{(c_r)}$ starting fresh from $v$ using $\sigma_p^{(c_r)}$'s initial state, so the suffix from $K$ onward is genuinely consistent with $\sigma_p^{(c_r)}$.)*

#### Running Time and Memory Bounds

- **Time:** Let $T(N, k)$ be the maximum running time on $|V(H)| \le N, |C| = k$ (with $M \le N^2$ edges, and formula size $|\Phi|$). Let $B := C_0 (N + M + |\Phi|)$ cover the cost of evaluating $\Psi_1$ once and running one attractor computation (standard $O(N + M)$ BFS/backward-reachability attractor). At step 5, each peeling pass makes at most $k$ recursive calls and shrinks $|V(H')|$ by at least $1$; if $|V(H')|$ drops to $0$ after $s \le N$ peels we break immediately (at most $N k$ calls), and if $|V(H')| > 0$ after $s \le N - 1$ peels the final non-restarting pass adds $k$ calls (still at most $(s + 1)k \le N k$ calls total).
  Hence (for $N \ge 1, k \ge 1$):
  $$T(N, 0) \le B, \qquad T(N, k) \le N \cdot k \cdot \bigl(T(N, k - 1) + B\bigr) + B.$$
  By induction, $T(N, k) \le (3 k N)^k \cdot B$:
  - $k = 0$: $(3 \cdot 0 \cdot N)^0 B = B$ (with convention $0^0 = 1$).
  - $k = 1$: $N(B + B) + B = (2N + 1) B \le 3 N B = (3 \cdot 1 \cdot N)^1 B$.
  - $k \ge 2$: $N k \bigl((3(k-1)N)^{k-1} + 1\bigr) B + B \le N k \bigl((3kN)^{k-1} + 2(3kN)^{k-1}\bigr) B = (3kN)^k B$ (since $1 \le (3kN)^{k-1}$ and $1/(Nk) \le 1 \le (3kN)^{k-1}$).
  (Constructing the Moore machines takes $O(|M_{\mathrm{mem}}| \cdot (N + M))$ time per node; let $M_{\mathrm{mem}}(N, k)$ be bounded below, and include it in the inductive bound.)

- **Memory:** Let $\mu(N, k)$ be the maximum number of states of either returned Moore machine for $|V(H)| \le N, |C| = k$ (for $N \ge 1$).
  - Base $k = 0$: $\mu(N, 0) = 1$.
  - Inductive step $k \ge 1$:
    - Player $\bar{p}$'s machine $\sigma_{\bar{p}}$ has $1 + \sum_{j=1}^s (1 + \mu(N, k - 1)) \le 1 + N(1 + \mu(N, k - 1)) \le N(2 + \mu(N, k - 1))$ states (since $s \le N$ and $N \ge 1$).
    - Player $p$'s machine $\sigma_p$ has $\sum_{r=1}^k (2 + \mu(N, k - 1)) = k(2 + \mu(N, k - 1))$ states (for $\mathsf{disp}_r$, $\mathsf{att}_r$, and $\sigma_p^{(c_r)}$).
    - Letting $D := \max(N, k)$, we have $\mu(N, k) \le D(2 + \mu(N, k - 1)) \le (3D)^k$ (check $k = 1$: $3D$; $k \ge 2$: $D(2 + (3D)^{k-1}) \le 3D(3D)^{k-1} = (3D)^k$ since $2 \le 2(3D)^{k-1}$).
  - Including the explicit Moore-machine construction time $O((N + M) \cdot \mu(N, k))$ at each node (precomputing an $O(N)$ vertex-to-stratum array allows filling every entry of the transition/action tables in $O(1)$ time, so per-node construction takes $O(N \cdot \mu(N, j)) \le O((N + M) \cdot (3D)^k)$ across all nodes $0 \le j \le k$) simply replaces $B$ by $B' = C_0 (N + M + |\Phi|) \cdot (3D)^k$, yielding total synthesis time at most
    $$(3 k N)^k \cdot O\bigl((N + M + |\Phi|) \cdot (3 \max(N, k))^k\bigr).$$

### Step 4: Concluding $\mathsf{EXPTIME}$-Completeness & Exponential Memory

Substitute $N = |V'| \le 2^{p(|I|)}$, $M = |E'| \le 2^{p(|I|)}$ (for a polynomial $p$), and $k = q \le |\Phi| \le |I|$ (so $D = \max(N, k) \le 2^{p(|I|)}$ for large $|I|$):
- **Total decision & synthesis time:**
  $$(3 |I| \cdot 2^{p(|I|)})^{\,|I|} \cdot O\bigl((2^{p(|I|)} + |I|) \cdot (3 \cdot 2^{p(|I|)})^{\,|I|}\bigr) = 2^{O(|I| \cdot p(|I|))} = 2^{\mathrm{poly}(|I|)} \in \mathsf{EXPTIME}.$$
- **Memory in the original game $G$:** Because $G'$ is a deterministic product of $G$ with $\prod_{m=1}^q T_m$, composing the Moore machine of size $\le (3D)^q$ with the deterministic trackers yields a finite-memory winning strategy in $G$ of size at most
  $$(3D)^q \cdot \prod_{m=1}^q |T_m| = 2^{O(|I| \cdot p(|I|))},$$
  i.e., **exponential** in $|I|$ (matching the exponential memory lower bound from `[2]`).

Together with $\mathsf{EXPTIME}$-hardness, the threshold and synthesis problems for arbitrary Boolean combinations of `WISL` objectives are **$\mathsf{EXPTIME}$-complete** with exponential-memory winning strategies. $\square$

### Related Work & Alternative Upper-Bound Remark

In `[1]` (*CONCUR 2016* Remark 3(i)), the prior `EXPSPACE` bound came from invoking Alur–La Torre–Madhusudan (2003) `[5]` on the exponential-size product arena (while Emerson–Lei / Muller games are `PSPACE`-complete in general by Hunter–Dawar (2005) `[6]`). Once Steps 1–2 construct our exact deterministic per-coordinate product arena $(G', \Psi)$ ($|V'| = 2^{\mathrm{poly}(|I|)}$, $q \le |I|$ colors, handling strict `WMP` relations $<, >$ via $\theta_m \in \{0, 1\}$, all 8 `ISL` quantifier swaps, and independent per-coordinate flags $\beta_m$), plugging $(G', \Psi)$ into published single-exponential-in-$q$, polynomial-in-$|V'|$, linear-in-$|\Phi|$ Emerson–Lei / Boolean-Büchi solvers — notably Bruyère–Fievet–Raskin–Tamines (2024) `[7]` (via Set Appearance Record + parity games) or Hausmann–Lehaut–Piterman (2024) `[8]` (Zielonka-tree solver in time $O(q! \cdot |E'| \cdot |V'|^q)$ and memory $\le q!$) — likewise gives `EXPTIME` (with tighter $O(q!)$ / $O(q! \cdot |V'|)$ memory in $G'$). Step 3 above provides an elementary, 100% self-contained McNaughton–Zielonka decision and Moore-machine synthesis proof.

---

## Verification

See [verify.py](verify.py) (zero-float exact stdlib verification, AST-audited with `AST_BAD: []`):
- **Suite 1:** Exact verification of the per-coordinate `DFWMP` tracker equivalence (including non-zero rational thresholds $a_m/b_m$, all 4 relations $\ge, >, \le, <$ with $\theta_m \in \{0, 1\}$, explicit counterexample `DFWMP(1, <0)` on `[1, -1^w]`, and per-coordinate absorption where coordinate $m$ enters $\beta_m$ while other coordinates keep evolving!) plus all 8 `Inf`/`Sup`/`LimInf`/`LimSup` quantifier-swap cases (incl. `[-1, 1^w]` and `(-1, 1)^w`).
- **Suite 2:** Full McNaughton–Zielonka solver $\mathsf{Solve}(H, C, \Psi, \alpha)$ tested on:
  - non-DNF/non-CNF nested Boolean formulas (e.g., XOR $(c_1 \oplus c_2) \land (\neg c_3 \lor (c_1 \land c_2))$, biconditional $(c_1 \leftrightarrow c_2) \land \neg c_3$);
  - an explicit multi-peel regression game where Player $p$ jumps from $R_{\bar{p}}^{(c_2)}$ into an earlier stratum $A_1$, asserting the $j' < j$ finite-descent reset fires and still defeats all opponent cycles;
  - exact simulation of the **returned Moore machines** $(\sigma_1, \sigma_2)$ against all opponent cycles (via exact Kosaraju SCC lasso detection) on 24 random nested-Boolean 3-color games and a concrete 5-dim heterogeneous game combining $\mathsf{WMP}(2, < 1/2)$, $\mathsf{Inf}(\le 0)$, $\mathsf{Sup}(\ge 1)$, $\mathsf{LimInf}(< 0)$, $\mathsf{LimSup}(\ge 1)$.
- **Suite 3:** Exact verification of the recurrence bounds $T(N, k) \le (3kN)^k B$ and $\mu(N, k) \le (3 \max(N, k))^k$ for $k = 0..8, N = 1..50$, plus exact `EXPTIME` exponent bound.
- **Suite 4:** Zero-float/complex AST audit (`AST_BAD: []`).

## References

1. V. Bruyère, Q. Hautem, and J.-F. Raskin, *On the Complexity of Heterogeneous Multidimensional Quantitative Games*, `arXiv:1511.08334v3`, 2015–2016; published as *On the Complexity of Heterogeneous Multidimensional Games*, in *Proc. CONCUR 2016*, *LIPIcs* **59**, pp. 11:1–11:15, 2016 (`doi:10.4230/LIPIcs.CONCUR.2016.11`).
2. K. Chatterjee, L. Doyen, M. Randour, and J.-F. Raskin, *Looking at mean-payoff and total-payoff through windows*, *Information and Computation* **242**, pp. 25–52, 2015 (`doi:10.1016/j.ic.2015.03.010`).
3. R. McNaughton, *Infinite games played on finite graphs*, *Annals of Pure and Applied Logic* **65**(2), pp. 149–184, 1993 (`doi:10.1016/0168-0072(93)90036-d`).
4. W. Zielonka, *Infinite games on finitely coloured graphs with applications to automata on infinite trees*, *Theoretical Computer Science* **200**(1–2), pp. 135–183, 1998 (`doi:10.1016/s0304-3975(98)00009-7`).
5. R. Alur, S. La Torre, and P. Madhusudan, *Playing Games with Boxes and Diamonds*, in *Proc. CONCUR 2003*, LNCS **2761**, pp. 128–143, 2003 (`doi:10.1007/978-3-540-45187-7_8`).
6. P. Hunter and A. Dawar, *Complexity Bounds for Regular Games*, in *Proc. MFCS 2005*, LNCS **3618**, pp. 495–506, 2005 (`doi:10.1007/11549345_43`).
7. V. Bruyère, E. Fievet, J.-F. Raskin, and C. Tamines, *Stackelberg-Pareto Synthesis*, *ACM Trans. Comput. Logic* **25**(2), Art. 14, pp. 1–49, 2024 (`doi:10.1145/3651162`; `arXiv:2203.01285v1`).
8. D. Hausmann, M. Lehaut, and N. Piterman, *Symbolic Solution of Emerson-Lei Games for Reactive Synthesis*, in *Proc. FoSSaCS 2024*, LNCS **14574**, pp. 55–78, 2024 (`doi:10.1007/978-3-031-57228-9_4`; `arXiv:2305.02793v2`).
