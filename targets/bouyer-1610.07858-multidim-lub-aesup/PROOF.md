# Exact Complexity of Multi-Dimensional Lower- and Upper-Bounded Average-Energy Games (`LUB`): `EXPTIME`-Complete

**Label:** Written proof, mechanically verified on small instances and exact hyperplane-separation checks (not peer-reviewed).

## 1. Problem Statement and Main Theorem

From P. Bouyer, P. Hofman, N. Markey, M. Randour, and M. Zimmermann, *Bounding Average-Energy Games*, *FoSSaCS 2017*, LNCS 10203:179–195 (`doi:10.1007/978-3-662-54458-7_11`, `arXiv:1610.07858v3`), `defs.tex` (L1–150), `undec2.tex` (L1–51), and `conc.tex` (L5):

- A *finite turn-based $k$-dimensional weighted game* ($k \ge 1$) is a tuple $\mathcal{G} = (S_0, S_1, E)$ where $S = S_0 \uplus S_1$ is a finite set of states partitioned between $\mathcal{P}_0$ and $\mathcal{P}_1$, and $E \subseteq S \times [-W, W]^k \times S$ (for some $W \in \mathbb{N}$) is a deadlock-free set of weighted edges (every $s \in S$ has at least one outgoing edge).
- Along an infinite play $\pi = (e_i)_{i \ge 1}$ from $s_{\mathrm{init}} \in S$ (with initial energy $\vec{0} \in \mathbb{N}^k$), the energy level after $m \ge 1$ steps is $\mathrm{EL}(\pi_{\le m}) = \sum_{i=1}^{m} w(e_i) \in \mathbb{Z}^k$, and the component-wise average-energy payoffs ($j \in \{1, \dots, k\}$) are
  $$
  \mathrm{AE}_{\sup, j}(\pi) = \limsup_{m \to \infty} \frac{1}{m} \sum_{i=1}^{m} \mathrm{EL}_j(\pi_{\le i}),
  \qquad
  \mathrm{AE}_{\inf, j}(\pi) = \liminf_{m \to \infty} \frac{1}{m} \sum_{i=1}^{m} \mathrm{EL}_j(\pi_{\le i}).
  $$
- **Multi-dimensional `LUB` threshold problem (`1610.07858v3`, `undec2.tex` L43–48):** *"Given a finite $k$-dimensional game $\mathcal{G} = (S_0, S_1, E)$, an initial state $s_{\mathrm{init}} \in S$, an upper bound $U \in \mathbb{N}^k$, and a threshold $t \in \mathbb{Q}^k$, determining if $\mathcal{P}_0$ has a winning strategy from $s_{\mathrm{init}}$ for objective $\mathrm{LUB}(U) \cap \mathrm{AE}(t)$,"* where all components are checked conjunctively:
  $$
  \mathrm{LUB}(U) = \bigl\{\pi \in \mathrm{Plays}(\mathcal{G}) \;\big|\; \forall m \ge 1,\; \forall j \in \{1, \dots, k\},\; \mathrm{EL}_j(\pi_{\le m}) \in [0, U_j]\bigr\},
  $$
  $$
  \mathrm{AE}(t) = \bigl\{\pi \in \mathrm{Plays}(\mathcal{G}) \;\big|\; \forall j \in \{1, \dots, k\},\; \mathrm{AE}_{\sup, j}(\pi) \le t_j\bigr\},
  $$
  with edge weights $w(e) \in [-W, W]^k$, upper bounds $U_j \in \mathbb{N}$, and thresholds $t_j = p_j / q_j \in \mathbb{Q}$ ($p_j \in \mathbb{Z}$, $q_j \in \mathbb{Z}_{\ge 1}$) encoded in binary (and dimension $k$ represented explicitly as the length of each vector, i.e., in unary). We also consider the dual infimum objective $\mathrm{AE}_{\inf}(t) := \{\pi \mid \forall j,\; \mathrm{AE}_{\inf, j}(\pi) \le t_j\}$.

**Open problem (`1610.07858v3`, `undec2.tex` L50–51):** *"Whether the $\mathrm{EXPTIME}$-hardness that trivially follows from the one-dimensional case `[BMRLL16]` can be enhanced to meet this upper bound (or conversely) is an open problem."* (Repeated in `conc.tex` L5.)

**Remark on the upper-bound sign in `1610.07858v3`.** In `undec2.tex` L42–48, Bouyer et al. wrote that $\mathrm{LUB}(U) \cap \mathrm{AE}(t)$ lies in $\mathrm{NEXPTIME} \cap \mathrm{coNEXPTIME}$ by citing Velner et al. (*Inf. Comput.* **241**:177–196, 2015; `arXiv:1209.3234`) for multi-dimensional *limsup* mean-payoff games. Because $\mathcal{P}_0$ *minimizes* $\limsup$ ($\mathrm{AE}_{\sup, j} \le t_j$), negating weights to match Velner et al.'s maximizing convention converts $\limsup a_m \le t_j$ into $\liminf(-a_m) \ge -t_j$—a conjunction of **mean-payoff-inf** ($\mathrm{MeanPayoffInf}$) objectives, which is $\mathrm{coNP}$-complete (`1209.3234`, Theorem `thrm:inf`), yielding $\mathrm{coNEXPTIME}$ rather than $\mathrm{NEXPTIME} \cap \mathrm{coNEXPTIME}$ (whereas $\mathrm{AE}_{\inf}(t)$ negates to $\mathrm{MeanPayoffSup}$, Theorem `thrm:sup`, which is in $\mathrm{NP} \cap \mathrm{coNP}$ and directly solvable in pseudo-polynomial time $O(k N^2 |E| W')$).

We close the complexity gap unconditionally for **both** variants, showing both collapse all the way to $\mathrm{EXPTIME}$-complete:

> **Theorem 1 (Main Result).** *The threshold problem for multi-dimensional lower- and upper-bounded average-energy games $\mathrm{LUB}(U) \cap \mathrm{AE}_{\sup}(t)$ is $\mathrm{EXPTIME}$-complete (under binary-encoded weights, bounds $U \in \mathbb{N}^k$, and thresholds $t \in \mathbb{Q}^k$, with $k \ge 1$ part of the input). The same problem for the dual objective $\mathrm{LUB}(U) \cap \mathrm{AE}_{\inf}(t)$ is likewise $\mathrm{EXPTIME}$-complete. Moreover, for any fixed initial credit $c_0 \in \prod_{j=1}^k \{0, \dots, U_j\}$ (given in binary), both problems remain $\mathrm{EXPTIME}$-complete.*

### Key Idea

Expanding the bounded counters $[0, U_1] \times \dots \times [0, U_k]$ yields a $k$-dimensional mean-payoff game $\mathcal{H}$ with $N = |S| \prod_{j=1}^k (U_j + 1) + 1 = 2^{O(L^2)}$ vertices and integer weights bounded by $W' = 2^{O(L)}$, where $L$ is the input bit-length (so $k \le L$). While $\mathrm{MeanPayoffInf}$ is $\mathrm{coNP}$-complete in general, using the hyperplane-separation technique (cf. Chatterjee–Velner, *CONCUR 2013* / *JCSS 2017*; Jurdziński–Lazić–Schmitz, *ICALP 2015*) we give a completely self-contained deterministic algorithm solving $k$-dimensional $\mathrm{MeanPayoffInf}$ on $N$ vertices with weights in $[-M, M]^k$ in time $(2 k N M)^{O(k^2)}$ (Theorem 2). Substituting $N = 2^{O(L^2)}$, $M = W' = 2^{O(L)}$, and $k \le L$ gives deterministic time $2^{O(L^4)} \subseteq \mathrm{EXPTIME}$.

---

## 2. Reduction to Multi-Dimensional Mean-Payoff Games

Let $(\mathcal{G}, s_{\mathrm{init}}, U, t)$ be an instance of multi-dimensional `LUB` (with initial credit $c_0 \in \prod_{j=1}^k \{0, \dots, U_j\}$; $c_0 = \vec{0}$ in the primary definition), where $\mathcal{G} = (S_0, S_1, E)$, $U = (U_1, \dots, U_k) \in \mathbb{N}^k$, and $t_j = p_j / q_j$ with $p_j \in \mathbb{Z}$, $q_j \in \mathbb{Z}_{\ge 1}$. Write $B := \prod_{j=1}^k \{0, \dots, U_j\}$.

Construct the expanded finite $k$-dimensional game $\mathcal{H} = (\Gamma_0, \Gamma_1, \Delta, \hat{w})$ by:
- $\Gamma_0 := S_0 \times B$, $\Gamma_1 := (S_1 \times B) \uplus \{\bot\}$ (for a fresh sink state $\bot$), $\Gamma := \Gamma_0 \uplus \Gamma_1$.
- For every $(s, c) \in S \times B$ and every $e = (s, w, s') \in E$:
  - If $c + w \in B$, add the directed edge $\hat{e} = ((s, c), (s', c + w)) \in \Delta$ with weight vector
    $$
    \hat{w}_j(\hat{e}) := p_j - q_j (c_j + w_j) \in \mathbb{Z} \qquad (j = 1, \dots, k).
    $$
  - If $c + w \notin B$, add the directed edge $((s, c), \bot) \in \Delta$ with weight vector $-\mathbf{1}_k = (-1, \dots, -1)$.
- Add the self-loop $(\bot, \bot) \in \Delta$ with weight vector $-\mathbf{1}_k$.
- *(Deduplication.)* Treat $\Delta \subseteq \Gamma \times \Gamma$ as a simple directed graph (allowing self-loops): between $(s, c)$ and $(s', c') \in S \times B$, at most one edge $(s, c' - c, s') \in E$ produces it (so $\hat{w}$ is uniquely determined); multiple out-of-bounds edges from $(s, c)$ collapse to the single edge $((s, c), \bot)$ of weight $-\mathbf{1}_k$.

Since $\mathcal{G}$ is deadlock-free and $\bot$ has a self-loop, $\mathcal{H}$ is deadlock-free. Its size parameters are
$$
N := |\Gamma| = |S| \prod_{j=1}^{k} (U_j + 1) + 1 \ge 2,
\qquad
|\Delta| \le N^2,
\qquad
W' := \max\!\Bigl(1,\; \max_{1 \le j \le k} \bigl(|p_j| + q_j U_j\bigr)\Bigr) \ge 1,
$$
and every edge $\hat{e} \in \Delta$ satisfies $\hat{w}(\hat{e}) \in [-W', W']^k$. Note we clear each coordinate's denominator $q_j$ *independently*, avoiding the $k$-fold common denominator $\prod_j q_j$.

### Lemma 1 (Exact Equivalence of Expanded Game)

1. *$\mathcal{P}_0$ has a winning strategy from $s_{\mathrm{init}}$ (with initial credit $c_0$) in $\mathcal{G}$ for $\mathrm{LUB}(U) \cap \mathrm{AE}_{\sup}(t)$ if and only if $\mathcal{P}_0$ has a winning strategy from $(s_{\mathrm{init}}, c_0)$ in $\mathcal{H}$ for*
   $$
   \mathrm{MeanPayoffInf}(\vec{0}) := \bigl\{\hat{\pi} = (\hat{e}_i)_{i \ge 1} \in \mathrm{Plays}(\mathcal{H}) \;\big|\; \forall j \in \{1, \dots, k\},\; \liminf_{m \to \infty} \tfrac{1}{m}\textstyle\sum_{i=1}^{m} \hat{w}_j(\hat{e}_i) \ge 0\bigr\}.
   $$
2. *$\mathcal{P}_0$ has a winning strategy from $s_{\mathrm{init}}$ (with initial credit $c_0$) in $\mathcal{G}$ for $\mathrm{LUB}(U) \cap \mathrm{AE}_{\inf}(t)$ if and only if $\mathcal{P}_0$ has a winning strategy from $(s_{\mathrm{init}}, c_0)$ in $\mathcal{H}$ for*
   $$
   \mathrm{MeanPayoffSup}(\vec{0}) := \bigl\{\hat{\pi} = (\hat{e}_i)_{i \ge 1} \in \mathrm{Plays}(\mathcal{H}) \;\big|\; \forall j \in \{1, \dots, k\},\; \limsup_{m \to \infty} \tfrac{1}{m}\textstyle\sum_{i=1}^{m} \hat{w}_j(\hat{e}_i) \ge 0\bigr\}.
   $$

*Proof.* Every finite prefix $\rho = (e_1, \dots, e_r)$ of $\mathcal{G}$ from $s_{\mathrm{init}}$ that keeps $c^{(i)} := c_0 + \sum_{\ell=1}^{i} w(e_\ell) \in B$ for all $1 \le i \le r$ lifts uniquely to the prefix $\hat{\rho} = ((s_0, c^{(0)}), (s_1, c^{(1)})), \dots, ((s_{r-1}, c^{(r-1)}), (s_r, c^{(r)}))$ in $\mathcal{H}[S \times B]$ (with $c^{(0)} = c_0$), preserving player ownership. Conversely, every prefix of $\mathcal{H}$ from $(s_{\mathrm{init}}, c_0)$ avoiding $\bot$ projects to a unique safe prefix of $\mathcal{G}$. Any play $\pi$ in $\mathcal{G}$ leaving $B$ for the first time at step $m$ corresponds to entering $\bot$ at step $m$ and looping on $(\bot, \bot)$ forever, yielding $\mathrm{MP}_{\inf, j}(\hat{\pi}) = \mathrm{MP}_{\sup, j}(\hat{\pi}) = -1 < 0$ for all $j$ (so $\mathcal{P}_0$ loses in both $\mathcal{G}$ and $\mathcal{H}$; choosing any single canonical out-of-bounds witness edge in $\mathcal{G}$ translates a move $((s, c), \bot)$ back to $\mathcal{G}$).

For any play $\pi$ staying in $B$ forever, its lifted play $\hat{\pi}$ satisfies, for every $m \ge 1$ and every $j \in \{1, \dots, k\}$,
$$
\frac{1}{m} \sum_{i=1}^{m} \hat{w}_j(\hat{e}_i) = p_j - q_j \left(\frac{1}{m} \sum_{i=1}^{m} c^{(i)}_j\right).
$$
Since $q_j > 0$, using $\liminf(-a_m) = -\limsup(a_m)$ and $\limsup(-a_m) = -\liminf(a_m)$:
$$
\liminf_{m \to \infty} \frac{1}{m} \sum_{i=1}^{m} \hat{w}_j(\hat{e}_i) = p_j - q_j \mathrm{AE}_{\sup, j}(\pi) \ge 0 \iff \mathrm{AE}_{\sup, j}(\pi) \le \frac{p_j}{q_j} = t_j,
$$
and symmetrically $\limsup_{m \to \infty} \frac{1}{m}\sum_{i=1}^{m} \hat{w}_j(\hat{e}_i) \ge 0 \iff \mathrm{AE}_{\inf, j}(\pi) \le t_j$. Hence $\mathcal{P}_0$ strategies translate verbatim between $\mathcal{G}$ and $\mathcal{H}$ preserving winningness for both objectives. $\square$

---

## 3. Solving $\mathrm{MeanPayoffInf}$ in Time $(2 k N M)^{O(k^2)}$

Let $H_0 = (V_0, V_1, E_0, w)$ be any finite deadlock-free $k$-dimensional two-player game ($k \ge 1$) with $V = V_0 \uplus V_1$, $N := |V| \ge 1$, $E_0 \subseteq V \times V$ (so $|E_0| \le N^2$), and integer weights $w : E_0 \to [-M, M]^k$ with $M \in \mathbb{Z}_{\ge 1}$. Let $\mathrm{Win}_0(H_0) \subseteq V$ denote the set of states from which $\mathcal{P}_0$ wins $\mathrm{MeanPayoffInf}(\vec{0})$, and let $\mathrm{Win}_1(H_0) \subseteq V$ denote the set of states from which $\mathcal{P}_1$ wins the complementary objective
$$
\overline{\mathrm{MeanPayoffInf}}(\vec{0}) := \bigl\{\pi = (e_i)_{i \ge 1} \;\big|\; \exists j \in \{1, \dots, k\},\; \mathrm{MP}_{\inf, j}(\pi) < 0\bigr\}.
$$
By Velner et al. (`1209.3234`, Theorem `thrm:inf`, item 1, and Appendix, citing Kopczyński, *ICALP 2006*, pp. 336–347, plus Borel determinacy since $\mathrm{MeanPayoffInf}(\vec{0})$ is a $\mathbf{\Pi}^0_3$ set), the game is determined ($V = \mathrm{Win}_0(H_0) \uplus \mathrm{Win}_1(H_0)$) and from every $s \in \mathrm{Win}_1(H_0)$, $\mathcal{P}_1$ has a *memoryless* winning strategy $\lambda_1 : V_1 \to E_0$ (with $\mathrm{src}(\lambda_1(v)) = v$).

For any subset $X \subseteq V$, define the $\mathcal{P}_1$-attractor $\mathrm{Attr}_1(X) := \bigcup_{r \ge 0} A_r$ in $H_0$ by $A_0 := X$ and
$$
A_{r+1} := A_r \cup \{v \in V_1 \mid \exists (v, v') \in E_0,\; v' \in A_r\} \cup \{v \in V_0 \mid \forall (v, v') \in E_0,\; v' \in A_r\}.
$$
If $\mathrm{Attr}_1(W_1) = W_1$, then in the complement $U := V \setminus W_1$: (i) every $v \in V_1 \cap U$ has *all* its $E_0$-successors in $U$ (at least one, as $H_0$ is deadlock-free), and (ii) every $v \in V_0 \cap U$ has *at least one* $E_0$-successor in $U$, and every $E_0$-successor of $v$ outside $U$ lies in $W_1$. Hence the induced subgame $H_0[U]$ on $U$ (keeping $E_0 \cap (U \times U)$) is finite and deadlock-free.

### Lemma 2 (Bounded-Integer Separating Hyperplane for a Sink SCC)

*Let $C = (V_C, E_C)$ be a finite, strongly connected directed graph with $1 \le |V_C| \le N$ and at least one edge, with weights $w : E_C \to [-M, M]^k$ ($k, M \ge 1$). Suppose there is no non-empty family of simple cycles $\gamma_1, \dots, \gamma_q$ in $C$ and positive integers $m_1, \dots, m_q \in \mathbb{Z}_{\ge 1}$ such that $\sum_{a=1}^{q} m_a w(\gamma_a) \ge \mathbf{0}_k$. Set*
$$
A := (k N M)^k.
$$
*Then there exists an integer vector $\tilde{\alpha} \in \{0, 1, \dots, A\}^k \setminus \{\mathbf{0}_k\}$ such that $\tilde{\alpha} \cdot w(\gamma) \le -1$ for every simple cycle $\gamma$ in $C$.*

*Proof.* Since $C$ is strongly connected with $|E_C| \ge 1$, every vertex of $C$ has out-degree $\ge 1$ in $C$, so $C$ contains $r \ge 1$ simple cycles $\gamma_1, \dots, \gamma_r$. Each $\gamma_a$ has length $|\gamma_a| \le |V_C| \le N$, so $w(\gamma_a) \in [-NM, NM]^k$. Let $P \in \mathbb{Z}^{k \times r}$ be the matrix with columns $w(\gamma_1), \dots, w(\gamma_r)$.

We claim the linear system $\{P y \ge \mathbf{0}_k,\; \mathbf{1}_r^T y \ge 1,\; y \ge \mathbf{0}_r\}$ has no solution $y \in \mathbb{R}^r$. Indeed, since the constraints have integer coefficients, if a real solution existed then a basic feasible solution $y \in \mathbb{Q}_{\ge 0}^r \setminus \{\mathbf{0}_r\}$ would exist; clearing denominators yields $m \in \mathbb{Z}_{\ge 0}^r \setminus \{\mathbf{0}_r\}$ with $\sum_{a : m_a > 0} m_a w(\gamma_a) \ge \mathbf{0}_k$, contradicting the hypothesis.

Rewrite the infeasible system as $\bigl\{\binom{-P}{-\mathbf{1}_r^T} y \le \binom{\mathbf{0}_k}{-1},\; y \ge \mathbf{0}_r\bigr\}$. By Farkas' Lemma, there exist $\alpha \in \mathbb{R}_{\ge 0}^k$ and $\eta \in \mathbb{R}_{\ge 0}$ such that $-\alpha^T P - \eta \mathbf{1}_r^T \ge \mathbf{0}_r^T$ and $-\eta < 0$. Thus $\eta > 0$, and dividing by $\eta$ shows the polyhedron
$$
Q := \{\beta \in \mathbb{R}^k \mid -\beta_j \le 0 \text{ for } 1 \le j \le k,\;\; w(\gamma_a)^T \beta \le -1 \text{ for } 1 \le a \le r\}
$$
is non-empty. Since $Q \subseteq \mathbb{R}_{\ge 0}^k$, $Q$ contains no line (it is pointed), so $Q$ possesses at least one vertex $\alpha^* \in Q$. Hence there is an invertible $k \times k$ subsystem $B \alpha^* = b$ where each row $(B_{i,\cdot}, b_i)$ is either $(-e_j^T, 0)$ (for some $j$) or $(w(\gamma_a)^T, -1)$ (for some $a$).

Set $D := |\det(B)| \in \mathbb{Z}_{\ge 1}$ and $\tilde{\alpha} := D \alpha^*$. By Cramer's rule, $\alpha^*_j = \det(B^{(j)}) / \det(B)$, where $B^{(j)}$ replaces column $j$ of $B$ with $b$. Because $\alpha^*_j \ge 0$ and $B^{(j)} \in \mathbb{Z}^{k \times k}$, we have $\tilde{\alpha}_j = |\det(B^{(j)})| \in \mathbb{Z}_{\ge 0}$. Each of the $k - 1$ columns of $B^{(j)}$ taken from $B$ has $k$ entries in $[-NM, NM]$ (Euclidean norm $\le \sqrt{k}\, NM$), and column $j$ is $b \in \{0, -1\}^k$ (Euclidean norm $\le \sqrt{k}$). By Hadamard's inequality,
$$
0 \le \tilde{\alpha}_j = |\det(B^{(j)})| \le (\sqrt{k}\, NM)^{k-1} \sqrt{k} = k^{k/2} (NM)^{k-1} \le (k N M)^k = A.
$$
Finally, for every $a \in \{1, \dots, r\}$, $\tilde{\alpha} \cdot w(\gamma_a) = D (\alpha^* \cdot w(\gamma_a)) \le -D \le -1$, which (since $r \ge 1$) also implies $\tilde{\alpha} \ne \mathbf{0}_k$. $\square$

### Lemma 3 (Beating a Memoryless Strategy from a Non-Negative Cycle Combination)

*Suppose $G_1$ is a finite directed graph with weights $w : E(G_1) \to [-M, M]^k$, and a strongly connected subgraph $C$ reachable from $s \in V(G_1)$ contains simple cycles $\gamma_1, \dots, \gamma_q$ ($q \ge 1$) and integers $m_1, \dots, m_q \in \mathbb{Z}_{\ge 1}$ with $\sum_{a=1}^{q} m_a w(\gamma_a) \ge \mathbf{0}_k$. Then $G_1$ contains an infinite play $\pi$ from $s$ with $\mathrm{MP}_{\inf, j}(\pi) \ge 0$ for all $j \in \{1, \dots, k\}$.*

*Proof.* Let $v_a := \mathrm{first}(\gamma_a) \in V(C)$. Pick a finite path $\rho$ in $G_1$ from $s$ to $v_1$, and finite paths $\beta_a$ in $C$ from $v_a$ to $v_{a+1}$ (with $v_{q+1} := v_1$; $\beta_a$ empty if $v_a = v_{a+1}$). Set $\pi := \rho \cdot \sigma_1 \cdot \sigma_2 \cdots$, where $\sigma_r := \gamma_1^{m_1 r} \beta_1 \gamma_2^{m_2 r} \beta_2 \cdots \gamma_q^{m_q r} \beta_q$ for $r \ge 1$. Put $L_{\mathrm{cyc}} := \sum_{a=1}^{q} m_a |\gamma_a| \ge 1$ and $L_{\mathrm{con}} := \sum_{a=1}^{q} |\beta_a| \ge 0$. Then $|\sigma_r| = r L_{\mathrm{cyc}} + L_{\mathrm{con}}$ and $w(\sigma_r) = r \sum_{a=1}^{q} m_a w(\gamma_a) + \sum_{a=1}^{q} w(\beta_a) \ge -L_{\mathrm{con}} M \mathbf{1}_k$.

For any $m > |\rho| + |\sigma_1|$, let $R \ge 1$ be maximal with $|\rho| + \sum_{r=1}^{R} |\sigma_r| \le m$, leaving a remainder prefix $\tau$ of $\sigma_{R+1}$ of length $|\tau| < (R + 1)(L_{\mathrm{cyc}} + L_{\mathrm{con}})$. Then $m \ge \frac{R(R+1)}{2} L_{\mathrm{cyc}}$, while for every $j \in \{1, \dots, k\}$,
$$
\frac{1}{m} \sum_{i=1}^{m} w_j(e_i)
\ge -\frac{M \bigl(|\rho| + R L_{\mathrm{con}} + (R + 1)(L_{\mathrm{cyc}} + L_{\mathrm{con}})\bigr)}{\frac{1}{2} R(R + 1) L_{\mathrm{cyc}}}
\ge -\frac{2 M \bigl(|\rho| + 2(R + 1)(L_{\mathrm{cyc}} + L_{\mathrm{con}})\bigr)}{R(R + 1) L_{\mathrm{cyc}}} \xrightarrow{R \to \infty} 0,
$$
so $\mathrm{MP}_{\inf, j}(\pi) \ge 0$ for all $j$. $\square$

### Theorem 2 (Deterministic Hyperplane-Separation Algorithm for $\mathrm{MeanPayoffInf}$)

*Given $H_0 = (V_0, V_1, E_0, w)$ as above ($N = |V| \ge 1$, $|E_0| \le N^2$, $w : E_0 \to [-M, M]^k$ with $k, M \ge 1$), $\mathrm{Win}_1(H_0)$ (and hence $\mathrm{Win}_0(H_0) = V \setminus \mathrm{Win}_1(H_0)$) can be computed deterministically in time $(2 k N M)^{O(k^2)}$.*

*Proof.* Set $A := (k N M)^k$ and execute the following fixed-point algorithm:
1. Initialize $W_1 := \emptyset$.
2. Repeat:
   - Let $U := V \setminus W_1$. If $U = \emptyset$, halt and return $W_1$.
   - For each $\alpha \in \{0, 1, \dots, A\}^k \setminus \{\mathbf{0}_k\}$:
     - Form the 1-dimensional game $H_\alpha[U]$ on $H_0[U]$ with scalar edge weights $w_\alpha(e) := \alpha \cdot w(e) \in [-k A M, k A M]$.
     - Compute $X_\alpha := \{v \in U : \nu_\alpha(v) < 0\}$, the set of vertices from which $\mathcal{P}_1$ (minimizer) has a strategy ensuring $\mathrm{MP}_{\sup}(\pi) < 0$ in $H_\alpha[U]$.
     - If $X_\alpha \ne \emptyset$, update $W_1 := \mathrm{Attr}_1(W_1 \cup X_\alpha)$ and restart Step 2.
   - If $X_\alpha = \emptyset$ for all $\alpha$, halt and return $W_1$.

*(Computing $X_\alpha$ in pseudo-polynomial time.)* Subdivide each edge $e = (u, v)$ of $H_\alpha[U]$ whose endpoints have the same owner $p \in \{0, 1\}$ into $(u, z_e)$ of weight $w_\alpha(e)$ and $(z_e, v)$ of weight $0$, with a fresh vertex $z_e$ owned by $1 - p$ (leaving edges between opposite owners unchanged). This yields a strictly bipartite deadlock-free 1-dimensional mean-payoff game $H_\alpha^{\mathrm{bip}}[U]$ with $N' \le N + N^2$ vertices, $E' \le 2 N^2$ edges, and weights in $[-k A M, k A M]$. By Ehrenfeucht–Mycielski (1979) and Zwick–Paterson (*Theor. Comput. Sci.* **158**(1–2):343–359, 1996, Theorem 2.3), the exact value $\nu_\alpha^{\mathrm{bip}}(v)$ of every vertex is computable in deterministic time $O((N')^3 E' \cdot k A M \cdot \mathrm{poly}(\log(N k A M)))$ (including arithmetic bit-complexity; note `BCDGR` *FMSD* 2011 achieves $O(N' E' k A M)$). Because each step of $H_\alpha[U]$ maps to $1$ or $2$ steps of $H_\alpha^{\mathrm{bip}}[U]$ with identical weight sum (stopping at a subdivision vertex $z_e$ preserves the weight sum since $(z_e, v)$ has weight $0$, changing length by at most $1$, which vanishes as $m' \to \infty$), any play $\pi$ in $H_\alpha[U]$ and its lift $\pi'$ satisfy $\mathrm{MP}_{\sup}(\pi) < 0 \iff \mathrm{MP}_{\sup}(\pi') < 0$ (if $\frac{1}{m'} S_{m'} \le -\varepsilon < 0$ for all large $m'$, then for $m$ original steps lifting to $m' \in [m, 2m]$ steps, $\frac{1}{m} S_{m'} = \frac{m'}{m} \frac{1}{m'} S_{m'} \le -\varepsilon$; conversely $\mathrm{MP}_{\sup}(\pi) \le -\varepsilon \implies \mathrm{MP}_{\sup}(\pi') \le -\varepsilon / 2$). Thus $X_\alpha = \{v \in U : \nu_\alpha^{\mathrm{bip}}(v) < 0\}$.

*(Soundness: $W_1 \subseteq \mathrm{Win}_1(H_0)$ and $\mathrm{Attr}_1(W_1) = W_1$.)* We induct on the iterations of Step 2. Initially $W_1 = \emptyset$ satisfies both invariants (as $H_0$ is deadlock-free). Suppose both hold at the start of an iteration, and $X_\alpha \ne \emptyset$ for some $\alpha \in \{0, \dots, A\}^k \setminus \{\mathbf{0}_k\}$. Let $\tau_1$ be a memoryless winning strategy for $\mathcal{P}_1$ in $H_\alpha[U]$ from $X_\alpha$ (ensuring $\mathrm{MP}_{\sup} < 0$). From any $v \in X_\alpha$, define a $\mathcal{P}_1$-strategy in $H_0$ that follows $\tau_1$ while the play remains in $U$, and upon first entering $W_1$ switches to a winning strategy of $\mathcal{P}_1$ from that entry state (existing by induction hypothesis). Let $\pi = (e_i)_{i \ge 1}$ be any consistent play from $v$. Since $\tau_1$ never leaves $U$, if $\pi$ ever enters $W_1$ then $\mathcal{P}_1$ wins by prefix-independence of $\overline{\mathrm{MeanPayoffInf}}(\vec{0})$. Otherwise $\pi$ stays inside $H_\alpha[U]$ forever and satisfies $\mathrm{MP}_{\sup}(\pi) < 0$ under $w_\alpha$. Since $\alpha \ge \mathbf{0}_k$, superadditivity of $\liminf$ gives
$$
0 > \limsup_{m \to \infty} \frac{1}{m} \sum_{i=1}^{m} \sum_{j=1}^{k} \alpha_j w_j(e_i)
\ge \liminf_{m \to \infty} \sum_{j=1}^{k} \alpha_j \frac{1}{m} \sum_{i=1}^{m} w_j(e_i)
\ge \sum_{j=1}^{k} \alpha_j \liminf_{m \to \infty} \frac{1}{m} \sum_{i=1}^{m} w_j(e_i).
$$
Hence some $j$ (necessarily with $\alpha_j > 0$) has $\mathrm{MP}_{\inf, j}(\pi) < 0$, so $\mathcal{P}_1$ wins $\pi$. Thus $X_\alpha \subseteq \mathrm{Win}_1(H_0)$. By prefix-independence, $\mathrm{Attr}_1(W_1 \cup X_\alpha) \subseteq \mathrm{Win}_1(H_0)$, and $\mathrm{Attr}_1$ is idempotent.

*(Completeness: $\mathrm{Win}_1(H_0) \subseteq W_1$ at termination.)* Suppose the algorithm halts with $W_1$ and $U = V \setminus W_1$, so $X_\alpha = \emptyset$ for all $\alpha \in \{0, \dots, A\}^k \setminus \{\mathbf{0}_k\}$. Assume for contradiction there exists $s \in \mathrm{Win}_1(H_0) \cap U$. By Velner et al. (`1209.3234`, Theorem `thrm:inf`(1)), $\mathcal{P}_1$ has a memoryless winning strategy $\lambda_1 : V_1 \to E_0$ from $s$ in $H_0$. Because $\mathrm{Attr}_1(W_1) = W_1$, every $v \in V_1 \cap U$ satisfies $\mathrm{tgt}(\lambda_1(v)) \in U$. Let $G_1$ be the directed graph on $U$ retaining all $H_0[U]$-edges leaving $V_0 \cap U$ and only the single edge $\lambda_1(v)$ leaving each $v \in V_1 \cap U$. Since $G_1$ is finite and deadlock-free, the subgraph of $G_1$ reachable from $s$ contains a bottom (sink) strongly connected component $C = (V_C, E_C)$ with $|V_C| \ge 1$ and no $G_1$-edge leaving $V_C$ (hence $|E_C| \ge 1$).

By Lemma 3, $C$ cannot admit a non-negative positive-integer combination of simple cycles—otherwise $G_1$ contains an infinite play $\pi$ from $s$ (an outcome of $\lambda_1$ in $H_0$) with $\mathrm{MP}_{\inf, j}(\pi) \ge 0$ for all $j$, contradicting that $\lambda_1$ wins for $\mathcal{P}_1$ from $s$. By Lemma 2, there exists $\tilde{\alpha} \in \{0, 1, \dots, A\}^k \setminus \{\mathbf{0}_k\}$ such that $\tilde{\alpha} \cdot w(\gamma) \le -1$ for every simple cycle $\gamma$ in $C$.

Consider $\mathcal{P}_1$ playing $\lambda_1$ in $H_{\tilde{\alpha}}[U]$ from any vertex $v \in V_C$. Because $C$ is a sink SCC of $G_1$, every $H_0[U]$-edge out of $V_0 \cap V_C$ lands in $V_C$, and $\lambda_1$ maps $V_1 \cap V_C$ into $V_C$; thus every consistent play $\pi$ stays inside $C$ forever. Decomposing any $m$-edge prefix of $\pi$ iteratively into simple cycles $\gamma$ (each of length $|\gamma| \le |V_C| \le N$ and weight $w_{\tilde{\alpha}}(\gamma) \le -1 \le -|\gamma| / N$) plus a simple acyclic remainder of length $< N$ (weight $\le N k A M$) yields
$$
\frac{1}{m} \sum_{i=1}^{m} w_{\tilde{\alpha}}(e_i) \le -\frac{m - N}{m N} + \frac{N k A M}{m} \xrightarrow{m \to \infty} -\frac{1}{N} < 0.
$$
Therefore $V_C \subseteq X_{\tilde{\alpha}}$, contradicting $X_{\tilde{\alpha}} = \emptyset$.

*(Running time.)* Step 2 executes at most $N + 1$ times (each non-terminating iteration adds at least one vertex to $W_1$). Each iteration loops over $(A + 1)^k - 1 \le (2 A)^k = 2^k (k N M)^{k^2}$ vectors $\alpha$, spending $O(N^8 k A M \cdot \mathrm{poly}(\log(N k A M)))$ deterministic time per vector (computing $H_\alpha^{\mathrm{bip}}[U]$, Zwick–Paterson, and $\mathrm{Attr}_1$). Thus total time is $(2 k N M)^{O(k^2)}$. $\square$

---

## 4. Proof of Theorem 1

Let $(\mathcal{G}, s_{\mathrm{init}}, U, t)$ (with initial credit $c_0 \in \prod_{j=1}^k \{0, \dots, U_j\}$) have binary encoding length $L \ge 1$. Because $k$ coordinates are explicitly present in $U$, $t$, and every edge, we have $k \le L$, $|S| \le L$, $|E| \le L$, $U_j \le 2^L - 1$, $|p_j| \le 2^L$, and $1 \le q_j \le 2^L$.

1. **Upper bound for $\mathrm{LUB}(U) \cap \mathrm{AE}_{\sup}(t)$:** By Lemma 1(1), construct $\mathcal{H}$ with $N = |S|\prod_{j=1}^k (U_j + 1) + 1 \le L \cdot 2^{kL} + 1 = 2^{O(L^2)}$ vertices, $|\Delta| \le N^2$, and $W' = \max(1, \max_j(|p_j| + q_j U_j)) \le 2^L + 2^{2L} = 2^{O(L)}$, and run Theorem 2 to decide $(s_{\mathrm{init}}, c_0) \in \mathrm{Win}_0(\mathcal{H})$. Total deterministic time is
   $$
   (2 k N W')^{O(k^2)} = \bigl(2 L \cdot 2^{O(L^2)} \cdot 2^{O(L)}\bigr)^{O(L^2)} = 2^{O(L^4)} \subseteq \mathrm{EXPTIME}.
   $$
2. **Upper bound for $\mathrm{LUB}(U) \cap \mathrm{AE}_{\inf}(t)$:** By Lemma 1(2), we decide $(s_{\mathrm{init}}, c_0) \in \mathrm{Win}_0(\mathcal{H})$ for $\mathrm{MeanPayoffSup}(\vec{0})$. By Velner et al. (`1209.3234`, Theorem `thrm:sup`, item 3), this is computed deterministically via at most $k N$ calls to a 1-dimensional mean-payoff game solver on $\mathcal{H}$, in time $O(k N^2 |\Delta| W' \cdot \mathrm{poly}(\log(N W'))) = 2^{O(L^2)} \subseteq \mathrm{EXPTIME}$.
3. **$\mathrm{EXPTIME}$-hardness (both objectives):** For $k = 1$, deciding whether $\mathcal{P}_0$ has a winning strategy for the lower- and upper-bounded energy objective $\mathrm{LUB}(U)$ alone (binary-encoded weights and $U \in \mathbb{N}$, initial credit $c_0 = 0$) is $\mathrm{EXPTIME}$-complete by Bouyer, Fahrenberg, Larsen, Markey, and Srba (*FORMATS 2008*, LNCS 5215:33–47; see also Bouyer et al., *Acta Inf.* 2018, `arXiv:1512.08106v3`, Theorem `thm:aelu_reduc`). Setting the single threshold $t := (U)$ (i.e., $p_1 = U, q_1 = 1$), every play $\pi \in \mathrm{LUB}(U)$ satisfies $\mathrm{EL}(\pi_{\le i}) \le U$ for all $i \ge 1$, hence automatically satisfies $\mathrm{AE}_{\inf}(\pi) \le \mathrm{AE}_{\sup}(\pi) \le U$. Thus $\mathrm{LUB}(U) \cap \mathrm{AE}_{\sup}(U) = \mathrm{LUB}(U) \cap \mathrm{AE}_{\inf}(U) = \mathrm{LUB}(U)$, proving $\mathrm{EXPTIME}$-hardness for both objectives. For any fixed $c_0 \in \mathbb{N}$ (for $U = 0$ the game is trivial; for $U \ge 1$, scale all weights and $U$ by $c_0 + 1$ so $U' = (c_0 + 1) U \ge c_0 + 1$), prepending a new initial state $s_{\mathrm{init}}' \xrightarrow{-c_0} s_{\mathrm{init}}$ drops the credit from $c_0$ to $0 \in [0, U']$ on the first step, giving $\mathrm{EXPTIME}$-hardness for every fixed $c_0 \in \mathbb{N}$ as well.

*(Remark on unary $U$ and fixed $k$.)* Our proof also yields that when $k$ is fixed and $U, q_j$ are encoded in unary, $N = O(|S| U_{\max}^k)$ and $W' = O(q_{\max} U_{\max})$ are polynomial, so both $\mathrm{AE}_{\sup}$ and $\mathrm{AE}_{\inf}$ variants are solvable in polynomial time (extending `1512.08106v3` Table `tab:results` for $k = 1$). $\blacksquare$

---

## 5. Independent Machine Verification

The standalone, zero-float Python standard-library script [`verify.py`](verify.py) runs via:
```bash
.venv/bin/python -B -W error -u targets/bouyer-1610.07858-multidim-lub-aesup/verify.py
```
and verifies:
1. **Theorem 2 vs. exact brute-force ground truth** on deterministic seeded suites of 2-player multi-dimensional $\mathrm{MeanPayoffInf}$ games ($k = 1, 2, 3$): our attractor fixed-point hyperplane-separation algorithm (Algorithm 1, using an exact Karp/memoryless 1D solver separately cross-checked against exact Zwick–Paterson value iteration on the bipartite subdivision across $30$ random 1D games) matches brute-force enumeration of *all* memoryless $\mathcal{P}_1$ strategies combined with Tarjan SCC decomposition and exact `Fraction` vertex enumeration of the dual Farkas polyhedron $Q$ over all simple cycles of each SCC.
2. **Lemma 2 Hadamard/Cramer bound** directly on winning-for-$\mathcal{P}_1$ sink SCCs and an extremal integer cycle matrix ($[(-5, 3), (3, -2)]$), verifying a separating $\tilde{\alpha} \in \{0, \dots, \lfloor k^{k/2}(NM)^{k-1} \rfloor\}^k \setminus \{\mathbf{0}_k\}$ exists with $\tilde{\alpha} \cdot w(\gamma) \le -1$ on every simple cycle.
3. **Full multi-dim `LUB` reduction (Lemma 1)** on explicit 2-player and 1-player games (including the sign-discrepancy witness separating $\mathrm{LUB}((1, 1)) \cap \mathrm{AE}_{\sup}((1/3, 1/3))$ [NO] from $\mathrm{LUB}((1, 1)) \cap \mathrm{AE}_{\inf}((1/3, 1/3))$ [YES] and $\mathrm{AE}_{\sup}((1/2, 1/2))$ [YES], 1-variable SAT $(x \lor \neg x)$ and UNSAT $(x) \land (\neg x)$ instances of Velner et al.'s gadget, non-trivial rational thresholds, negative thresholds, $U_j = 0$, and deduplicated out-of-bounds transitions to $\bot$).
