# Exact Complexity of One-Dimensional Lower-Bounded Average-Energy Games (`AEL`): `EXPSPACE`-Completeness

**Target:** `bouyer-1610.07858-ael-expspace-2exptime` (Gap 1 of Patricia Bouyer, Piotr Hofman, Nicolas Markey, Mickaël Randour, and Martin Zimmermann, *"Bounding Average-Energy Games"*, *FoSSaCS 2017*, LNCS 10203, pp. 179–195; `arXiv:1610.07858v3`, `doi:10.1007/978-3-662-54458-7_11`, `conc.tex` L3 & `resultstab.tex` L17–18).

**Status disclaimer:** Not externally peer-reviewed; not formalized in Lean 4.

---

## Main Theorem

**Theorem 1 (`AEL` is `EXPSPACE`-complete).**
Given a finite two-player weighted game $\mathcal{G} = (S_0, S_1, E)$ with edge weights $w : E \to [-W, W]$ encoded in binary, an initial state $s_{\mathrm{init}} \in S = S_0 \sqcup S_1$, and a rational threshold $t = t_1 / t_2 \in \mathbb{Q}$ encoded in binary ($t_1 \in \mathbb{Z}$, $t_2 \in \mathbb{N}_{\ge 1}$), deciding whether player $P_0$ has a winning strategy from $(s_{\mathrm{init}}, 0)$ for the lower-bounded average-energy objective $\mathrm{LB}(0) \cap \mathrm{AE}_{\sup}(t)$ is **`EXPSPACE`-complete** (under polynomial-time many-one reductions).

Moreover:
1. If $W, |t_1|, t_2$ are encoded in unary (or bounded by $\mathrm{poly}(|S|)$), the problem lies in **`PSPACE`** (improving the `EXPTIME` upper bound in the Corollary at the end of `1610.07858v3`).
2. *(Gap 2 remark — sign correction for `1610.07858` `undec2.tex` L44–51)*: For multi-dimensional average-energy games with lower and upper bounds (`LUB`), the `1610.07858` definition minimizes $\limsup$ (`AEsup ≤ t`), which negates to `MeanPayoffInf` ($\bigwedge_j \liminf (-MP_j) \ge -t_j$), giving **`coNEXPTIME`** rather than `NEXPTIME ∩ coNEXPTIME` via Velner et al. (*Inf. Comput.* 2015, `arXiv:1209.3234`); the dual `liminf` variant (`AEinf ≤ t`) negates to `MeanPayoffSup` and is unconditionally **`EXPTIME`-complete**. Gap 2 for `AEsup ≤ t` (`EXPTIME`-hard vs. `coNEXPTIME`) is **not** claimed closed here.

---

## 1. Preliminaries and Exact Game Model

Following `1610.07858v3` (`defs.tex`, `algo.tex`):
- A finite game is $\mathcal{G} = (S_0, S_1, E)$ with $S = S_0 \sqcup S_1$ and transition set $E \subseteq S \times [-W, W] \times S$ (parallel edges allowed; indexed as distinct elements $e \in E$). Assume every $s \in S$ has at least one outgoing edge (any deadlock state owned by $P_0$ loses immediately, and owned by $P_1$ wins immediately for $P_0$; both can be replaced by a self-loop of weight $0$ to a dedicated losing/winning gadget).
- Starting at $(s_{\mathrm{init}}, 0)$, a play $\pi = (e_i)_{i \ge 1}$ induces configurations $(s_0, c_0), (s_1, c_1), \dots$ with $c_0 = 0$ and $c_i = c_{i-1} + w(e_i)$.
- Player $P_0$ wins $\pi$ for $\mathrm{LB}(0) \cap \mathrm{AE}_{\sup}(t)$ iff $c_i \ge 0$ for all $i \ge 0$ and
  $$\operatorname{MP}_{\sup}(\pi) := \limsup_{m \to \infty} \frac{1}{m} \sum_{i=1}^m c_i \le t.$$
- Equivalently, $P_0$ plays a mean-payoff game on the infinite configuration graph $G' = (\Gamma_0, \Gamma_1, E')$ with $\Gamma_b = S_b \times \mathbb{N}$ ($b \in \{0, 1\}$), edges $((s, c), c', (s', c'))$ whenever $(s, w, s') \in E$ and $c' = c + w \ge 0$, and an immediate loss for $P_0$ whenever an edge leads to $c' < 0$ (even if chosen by $P_1$). We model this by adding an absorbing losing configuration $\bot$ (owned by $P_0$, self-loop of weight $\lfloor t \rfloor + 1$) receiving every edge with $c + w < 0$.
- The objective $\operatorname{MP}_{\sup}(\pi) \le t$ is **prefix-independent** on $G'$ (as long as the prefix does not enter $\bot$).

Lower bound: **`EXPSPACE`-hardness** holds by Theorem `thm:hardness` of `1610.07858v3` (even for fixed threshold $t = 0$, via reduction from succinct one-counter reachability games, Hunter 2015).

If $t < 0$, then since every play avoiding $\bot$ satisfies $c_i \ge 0$, $\operatorname{MP}_{\sup}(\pi) \ge 0 > t$, so the answer is trivially `NO`. Assume henceforth $t = t_1 / t_2 \ge 0$ with integers $t_1 \ge 0$, $t_2 \ge 1$ (not required to be coprime; put $t_1 = 0, t_2 = 1$ when $t = 0$).

---

## 2. Parameters and Minimal Good-Cycle Bound

Set
$$N := \max\!\bigl(|S|,\; 16\, t_1 t_2 (\lfloor t \rfloor + 2)^3 |S|^2\bigr), \qquad M := \lfloor t \rfloor + W(N + 1).$$
Define the finite configuration boxes
$$V_M := S \times \{0, \dots, M\}, \qquad V_M^+ := S \times \{0, \dots, M + W\}, \qquad \Gamma^{\le t} := S \times \{0, \dots, \lfloor t \rfloor\}.$$
In terms of the binary input size $n$ (so $|S|, |E| \le n$ and $W, t_1, t_2 \le 2^n$), we have $N = 2^{O(n)}$, $M = 2^{O(n)}$, and $|V_M| \le |V_M^+| = |S|(M + W + 1) = 2^{O(n)}$.

A **good cycle** in $G'$ is a nonempty cycle $\rho = (e_i)_{1 \le i \le \ell}$ with configurations $(s_0, c_0), \dots, (s_\ell, c_\ell) = (s_0, c_0)$ (all $\ge 0$) such that $c_0 \le t$ and $\operatorname{MP}(\rho) = \frac{1}{\ell} \sum_{i=1}^\ell c_i \le t$.

**Lemma 1 (Minimal good-cycle bound, handling $t = 0$ and the $k$-vs-$(k+1)$ edge case).**
1. Every infinite play $\pi$ in $G'$ from any $(s_0, c_0) \in S \times \mathbb{N}$ avoiding $\bot$ with $\operatorname{MP}_{\sup}(\pi) \le t$ contains a good cycle $\pi_{[i,j]}$ ($1 \le i \le j$).
2. Every good cycle $\mathcal{C}$ with no good strict sub-cycle has length $|\mathcal{C}| \le N$.

*Proof.*
- **Case $t = 0$:** Since $c_i \ge 0$, $\operatorname{MP}_{\sup}(\pi) \le 0$ means $\frac{1}{m} \sum_{i=1}^m c_i \to 0$, so the density of $I_0 := \{i \ge 1 : c_i = 0\}$ is $1$. Hence there must exist a contiguous block $[a, a + |S|]$ contained entirely in $I_0$ (otherwise every disjoint block of length $|S| + 1$ would contain at least one position with $c_i \ge 1$, giving $\operatorname{MP}_{\sup}(\pi) \ge 1/(|S|+1) > 0$, a contradiction). By pigeonhole, some $(s, 0)$ repeats inside $[a, a + |S|]$, yielding a good cycle with all $c_i = 0$ and length $\le |S| = N$. Moreover, any good cycle $\mathcal{C}$ at $t = 0$ has $c_i = 0$ at every position, so if it has no good strict sub-cycle, no $(s, 0)$ repeats internally and therefore $|\mathcal{C}| \le |S| = N$.
- **Case $t > 0$ ($t_1, t_2 \ge 1$):** Part (1) follows from `1610.07858v3` Lemmas `lemma-density`, `coro:density`, and `lemma:good_cycle` (whose proofs use only $c_i \ge 0$ for $i \ge 1$ and prefix-independence of $\operatorname{MP}_{\sup}$, so they hold from any initial $(s_0, c_0) \in S \times \mathbb{N}$). For part (2), let $\mathcal{C}$ be a good cycle of length $\ell$ with no good strict sub-cycle. Write $\tilde{t} := \lfloor t \rfloor + 1 - t = (t_2(\lfloor t \rfloor + 1) - t_1)/t_2 \ge 1/t_2 > 0$. Applying `lemma-density` to the periodic winning play $\mathcal{C}^\omega$ yields $\operatorname{density}(\Gamma^{\le t}, \mathcal{C}) \ge \frac{\tilde{t}}{2(t+1)}$. Since $|\Gamma^{\le t}| = (\lfloor t \rfloor + 1)|S| \le (t+1)|S|$, some $\gamma \in \Gamma^{\le t}$ satisfies
  $$\operatorname{density}(\{\gamma\}, \mathcal{C}) \ge \frac{\tilde{t}}{2(t+1)^2 |S|}.$$
  Let $r := |\{1 \le i \le \ell : \hat{\mathcal{C}}_i = \gamma\}| \ge 1$.
  - If $r = 1$: then $\frac{1}{\ell} \ge \frac{\tilde{t}}{2(t+1)^2 |S|}$, so $\ell \le \frac{2(t+1)^2 |S|}{\tilde{t}} \le 2 t_2 (t+1)^2 |S| \le N$.
  - If $r \ge 2$: write $\mathcal{C} = \rho_0 \cdot \mathcal{D}_1 \cdots \mathcal{D}_k \cdot \rho_1$ where $\gamma$ occurs in $\rho_0$ only at its end, in $\rho_1$ only at its start, and each $\mathcal{D}_i$ is a cycle with $\gamma$ only at its endpoints. Note $k \ge r - 1 \ge r/2$, so $k \ge \frac{\tilde{t}}{4(t+1)^2 |S|} \ell$.
    - If $k = 1$ and $\rho_0 = \rho_1 = \varepsilon$ (so $\mathcal{D}_1 = \mathcal{C}$), then $r = 1$, already covered above!
    - Otherwise every $\mathcal{D}_i$ is a **strict** sub-cycle of $\mathcal{C}$ starting at $\gamma \in \Gamma^{\le t}$, hence not good, so $\operatorname{MP}(\mathcal{D}_i) > t$. Factor maximal cycles over $\Gamma^{\le t}$ out of $\rho_0$ and $\rho_1$ into $\mathcal{E}_0^j, \mathcal{E}_1^j$; each is also a strict sub-cycle starting in $\Gamma^{\le t}$, hence $\operatorname{MP}(\mathcal{E}_b^j) > t$. Setting $\Omega = \{\mathcal{D}_i\} \cup \{\mathcal{E}_b^j\}$, we have $|\Omega| \ge k \ge \frac{\tilde{t}}{4(t+1)^2 |S|} \ell$, and the remaining positions in $\Gamma^{\le t}$ satisfy $|J_\Omega^{\le t}| \le 2|S|(\lfloor t \rfloor + 1)$ (each element of $\Gamma^{\le t}$ appears at most once in the residual of $\rho_0$ and once in the residual of $\rho_1$). Exactly as in `1610.07858v3` `lemma:short`, using $\sum_{i \in \omega} c_i \ge (t_1 |\omega| + 1)/t_2$ for each $\omega \in \Omega$ and $\operatorname{MP}(\mathcal{C}) \le t$:
      $$t \sum_{\omega \in \Omega} |\omega| + \frac{|\Omega|}{t_2} + (\lfloor t \rfloor + 1)|J_\Omega^{>t}| \le t \Bigl(\sum_{\omega \in \Omega} |\omega| + |J_\Omega^{\le t}| + |J_\Omega^{>t}|\Bigr).$$
      Canceling $t \sum_{\omega} |\omega|$ and dropping $|J_\Omega^{>t}| \tilde{t} \ge 0$ gives
      $$\frac{\tilde{t}}{4 t_2 (t+1)^2 |S|} \ell \le \frac{|\Omega|}{t_2} \le 2 t |S| (\lfloor t \rfloor + 1) \le 2 \frac{t_1}{t_2} |S| (t+1),$$
      whence $\ell \le \frac{8 t_1 (t+1)^3 |S|^2}{\tilde{t}} \le 8 t_1 t_2 (t+1)^3 |S|^2 \le 16 t_1 t_2 (\lfloor t \rfloor + 2)^3 |S|^2 \le N$. $\square$

*(Remark: for $t = 0$, the original formula in `1610.07858v3` yields $0$ and the proof of `lemma:short` omits the $r = 1$ and $k = r - 1$ edge cases; Lemma 1 closes all three cleanly with a factor-of-2 margin.)*

---

## 3. Exact Least-Fixed-Point Characterization on $V_M^+$

Let $W_{\mathrm{win}} \subseteq S \times \mathbb{N}$ be the set of configurations from which $P_0$ wins $\mathrm{LB}(0) \cap \mathrm{AE}_{\sup}(t)$ in $G'$.

For any subset $R \subseteq V_M^+$, define two subsets of $V_M^+$:

1. **Bounded-box trap operator $\mathrm{Trap}(R) \subseteq V_M$:**
   Form the finite 1-dimensional mean-payoff game $\mathcal{H}(R)$ on vertex set $V_M \sqcup \{\mathsf{win}, \mathsf{lose}\}$ (where $\mathsf{win}, \mathsf{lose}$ are owned by $P_0$ with self-loops of integer weights $0$ and $t_1 + 1$, respectively; vertices $(s, c) \in V_M$ keep owner $P_0$/$P_1$). For each $(s, c) \in V_M$ and each $e = (s, w, s') \in E$, let $c' := c + w$ (note $c' \le M + W$):
   - if $c' < 0$, direct the transition to $\mathsf{lose}$ with weight $t_1 + 1$;
   - else if $(s', c') \in R$, direct the transition to $\mathsf{win}$ with weight $0$;
   - else if $c' > M$, direct the transition to $\mathsf{lose}$ with weight $t_1 + 1$;
   - else ($(s', c') \in V_M \setminus R$), direct the transition to $(s', c')$ with integer weight $t_2 c'$.

   Define $\mathrm{Trap}(R) := \{\gamma \in V_M : P_0 \text{ wins } \operatorname{MP}_{\sup} \le t_1 \text{ in } \mathcal{H}(R) \text{ from } \gamma\}$. (Since $\mathcal{H}(R)$ is a finite 1-dimensional mean-payoff game, $P_0$ wins $\operatorname{MP}_{\sup} \le t_1$ from $\gamma$ iff the game value satisfies $\mathrm{val}_{\mathcal{H}(R)}(\gamma) \le t_1$, independent of whether finite memory is allowed.)

2. **Unbounded-excursion reachability operator $\mathrm{Excurs}(R) \subseteq V_M^+$:**
   $$\mathrm{Excurs}(R) := \{\gamma \in V_M^+ : P_0 \text{ has a strategy in } G' \text{ from } \gamma \text{ to reach } R \text{ while avoiding } \bot\}.$$

Define the monotone sequence $R_0 := \emptyset$ and $R_{k+1} := R_k \cup \mathrm{Trap}(R_k) \cup \mathrm{Excurs}(R_k)$, and let $R_\infty := \bigcup_{k \ge 0} R_k$. Since $V_M^+$ is finite, $R_\infty = R_{|V_M^+|}$.

**Theorem 2 (Exact fixed-point characterization).**
$$R_\infty = W_{\mathrm{win}} \cap V_M^+.$$

*Proof.*
- **Soundness ($R_\infty \subseteq W_{\mathrm{win}} \cap V_M^+$):** By induction on $k$. Base $R_0 = \emptyset$ is trivial. Assume $R_k \subseteq W_{\mathrm{win}} \cap V_M^+$; for each $\gamma' \in R_k$, fix a winning `AEL(t)`-strategy $\tau_{\gamma'}$ in $G'$.
  - If $\gamma \in \mathrm{Excurs}(R_k)$, $P_0$ follows its $G'$-reachability strategy from $\gamma$ to $R_k$ (avoiding $\bot$); upon first entering some $\gamma' \in R_k$, $P_0$ switches to $\tau_{\gamma'}$. By prefix-independence of $\operatorname{MP}_{\sup} \le t$, $\gamma \in W_{\mathrm{win}}$.
  - If $\gamma \in \mathrm{Trap}(R_k)$, $P_0$ follows a winning strategy $\tau$ in $\mathcal{H}(R_k)$ from $\gamma$ while the play stays in $V_M \setminus R_k$; if it ever hits some $\gamma' \in R_k$, $P_0$ switches to $\tau_{\gamma'}$. Since $\tau$ wins $\operatorname{MP}_{\sup} \le t_1$ in $\mathcal{H}(R_k)$, it never takes an edge redirected to $\mathsf{lose}$ (so it never hits $c' < 0$ or $c' > M$ outside $R_k$). If it hits $R_k$, it wins by prefix-independence; if it stays in $V_M \setminus R_k$ forever, every edge weight in $\mathcal{H}(R_k)$ equals $t_2 c_i$, so $\operatorname{MP}_{\sup} \le t_1 / t_2 = t$, winning!

- **Completeness ($W_{\mathrm{win}} \cap V_M^+ \subseteq R_\infty$):** Let $\gamma_0 \in W_{\mathrm{win}} \cap V_M^+$, and fix a winning strategy $\sigma$ for $P_0$ from $\gamma_0$ in $G'$. By Lemma 1(1) and `1610.07858v3` Lemma `lemma:Tsigma` (with the minimal good-cycle bound $N$ of Lemma 1(2)), construct the finite good strategy tree $\mathcal{T}_\sigma = (\mathcal{N}, \mathcal{E}, \lambda, \dashrightarrow)$ rooted at $\mathbf{n}_{\mathrm{root}}$ with $\lambda(\mathbf{n}_{\mathrm{root}}) = \gamma_0$, together with its finite graph $\mathcal{G}_{\mathcal{T}_\sigma} = (\mathcal{N}, \mathcal{E}')$ (adding back-edges $(\mathbf{n}, \mathbf{n}'')$ whenever $\mathbf{n} \dashrightarrow \mathbf{n}'$ and $(\mathbf{n}', \mathbf{n}'') \in \mathcal{E}$).

  Partition $\mathcal{N} = K \sqcup C$, where $K$ is the set of nodes lying on at least one segment $[\mathbf{n}_1 \leadsto \mathbf{n}_2]$ with $\mathbf{n}_2 \dashrightarrow \mathbf{n}_1$, and $C := \mathcal{N} \setminus K$. Note:
  - Every leaf of $\mathcal{T}_\sigma$ satisfies $\mathbf{n} \dashrightarrow \mathbf{n}'$, so lies in $K$.
  - For every $\mathbf{u} \in K$, $\mathbf{u}$ lies on a minimal good cycle $[\mathbf{n}_1 \leadsto \mathbf{n}_2]$ starting at $c(\mathbf{n}_1) \le \lfloor t \rfloor$ of length $\le N$ (Lemma 1(2)), so $c(\mathbf{u}) \le \lfloor t \rfloor + WN$ (hence $\lambda(\mathbf{u}) \in V_M$).
  - Every immediate successor $\mathbf{v}$ of $\mathbf{u} \in K$ in $\mathcal{G}_{\mathcal{T}_\sigma}$ satisfies $c(\mathbf{v}) \le \lfloor t \rfloor + W(N+1) = M$ (hence $\lambda(\mathbf{v}) \in V_M \subseteq V_M^+$). *(Note: if $\mathbf{u}$ is a leaf and $(\mathbf{u}, \mathbf{v})$ is a back-edge via $\mathbf{u} \dashrightarrow \mathbf{n}'$, then $\lambda(\mathbf{u}) = \lambda(\mathbf{n}')$ so $c(\mathbf{v}) \le c(\mathbf{u}) + W \le M$.)*

  Call a node $\mathbf{v} \in C$ **frontier-critical** if $\mathbf{v} = \mathbf{n}_{\mathrm{root}}$ or its tree-parent belongs to $K$. Every frontier-critical node $\mathbf{v}$ satisfies $\lambda(\mathbf{v}) \in V_M^+$ (either $\lambda(\mathbf{n}_{\mathrm{root}}) = \gamma_0 \in V_M^+$, or its parent lies in $K$ so $c(\mathbf{v}) \le M$). For each frontier-critical $\mathbf{v}$, let $\mathrm{target}(\mathbf{v}) \subseteq K$ be the set of first nodes in $K$ reached along downward paths from $\mathbf{v}$ in $\mathcal{T}_\sigma$; since $\mathcal{T}_\sigma$ is finite and every leaf is in $K$, following $\sigma_{\mathcal{T}_\sigma}$ from $\mathbf{v}$ guarantees reaching $\mathrm{target}(\mathbf{v})$ in finitely many steps while avoiding $\bot$.

  Form the finite collapsed directed graph $\mathcal{D}$ whose vertices are: (a) all strongly connected components $S$ of the induced subgraph $\mathcal{G}_{\mathcal{T}_\sigma}[K]$, and (b) all frontier-critical nodes $\mathbf{v} \in C$. Put directed edges:
  - $S \to S'$ if some $(\mathbf{u}, \mathbf{w}) \in \mathcal{E}'$ has $\mathbf{u} \in S, \mathbf{w} \in S'$ ($S \neq S'$);
  - $S \to \mathbf{v}$ if some $(\mathbf{u}, \mathbf{v}) \in \mathcal{E}'$ has $\mathbf{u} \in S$ and $\mathbf{v}$ is frontier-critical (note every $\mathbf{v} \in C$ with an incoming edge from $K$ is indeed frontier-critical, because back-edges only enter children of $\mathbf{n}'$ on $[\mathbf{n}' \leadsto \mathbf{n}] \subseteq K$!);
  - $\mathbf{v} \to S'$ if some $\mathbf{w} \in \mathrm{target}(\mathbf{v})$ lies in $S'$.

  **Claim: $\mathcal{D}$ is acyclic (a DAG).**
  Indeed, no cycle stays inside $K$-SCCs (since they are SCCs of $\mathcal{G}_{\mathcal{T}_\sigma}[K]$). Moreover, no directed cycle in $\mathcal{G}_{\mathcal{T}_\sigma}$ can pass through any node $\mathbf{v} \in C$: the only way a directed path leaving $\mathbf{v}$ can exit the subtree $\mathcal{T}_\sigma(\mathbf{v})$ is via a back-edge $(\mathbf{n}_2, \mathbf{n}'')$ with $\mathbf{n}_2 \in \mathcal{T}_\sigma(\mathbf{v})$, $\mathbf{n}_2 \dashrightarrow \mathbf{n}_1$, and $\mathbf{n}_1$ a strict ancestor of $\mathbf{v}$ (if $\mathbf{n}_1 = \mathbf{v}$, then $\mathbf{n}''$ is a child of $\mathbf{v}$, still inside $\mathcal{T}_\sigma(\mathbf{v})$), which would place $\mathbf{v}$ on $[\mathbf{n}_1 \leadsto \mathbf{n}_2] \subseteq K$, contradicting $\mathbf{v} \in C$. Since every edge in $\mathcal{D}$ lifts to a directed path in $\mathcal{G}_{\mathcal{T}_\sigma}$, $\mathcal{D}$ has no cycle containing any frontier-critical node either. Hence $\mathcal{D}$ is a finite DAG.

  We prove by induction on the topological height $h(x)$ of $x \in V(\mathcal{D})$ (where sink vertices have $h(x) = 0$) that $\lambda(\mathbf{u}) \in R_{h(x) + 1}$ for every node $\mathbf{u}$ in $x$ (i.e., $\mathbf{u} \in S$ if $x = S$, or $\mathbf{u} = \mathbf{v}$ if $x = \mathbf{v}$). Let $k := h(x)$, so by IH every out-neighbor $y$ of $x$ in $\mathcal{D}$ has $\lambda(y) \subseteq R_k$ (note when $k = 0$, $x$ has no out-neighbors and $R_0 = \emptyset$).
  - If $x = \mathbf{v}$ is frontier-critical: since every leaf is in $K$, $\mathrm{target}(\mathbf{v}) \neq \emptyset$, so $k \ge 1$ and $\lambda(\mathrm{target}(\mathbf{v})) \subseteq R_k$. Following $\sigma_{\mathcal{T}_\sigma}$ from $\mathbf{v}$ reaches $\mathrm{target}(\mathbf{v})$ avoiding $\bot$, so $\lambda(\mathbf{v}) \in \mathrm{Excurs}(R_k) \subseteq R_{k+1}$.
  - If $x = S$ is a $K$-SCC: let $\mathbf{u}_0 \in S$. Every node $\mathbf{u} \in S$ has $\lambda(\mathbf{u}) \in V_M$, and every edge $(\mathbf{u}, \mathbf{w}) \in \mathcal{E}'$ leaving $S$ lands in another $K$-SCC $S'$ or a frontier-critical node $\mathbf{v}$, so $\lambda(\mathbf{w}) \in R_k$ (and therefore redirects to $\mathsf{win}$ in $\mathcal{H}(R_k)$). In $\mathcal{H}(R_k)$, $P_0$ plays from $\lambda(\mathbf{u}_0)$ by maintaining a token $\mathbf{u} \in S$ moving along $\mathcal{G}_{\mathcal{T}_\sigma}$: if the play leaves $S$, it hits $\lambda(\mathbf{w}) \in R_k$ (going to $\mathsf{win}$, payoff $0 \le t_1$); if the play stays in $S$ forever, yielding an infinite path $\rho$ in $S \subseteq V_M$, then prepending the finite tree path $[\mathbf{n}_{\mathrm{root}} \leadsto \mathbf{u}_0]$ gives an infinite outcome $\mu$ of $\sigma_{\mathcal{T}_\sigma}$ from $\mathbf{n}_{\mathrm{root}}$. By `1610.07858v3` Proposition `prop:goodtree-stratwinning`, $\operatorname{MP}_{\sup}(\mu) \le t$, so by prefix-independence $\operatorname{MP}_{\sup}(\rho) \le t$, hence the play in $\mathcal{H}(R_k)$ achieves $\operatorname{MP}_{\sup} \le t_1$! Thus $\lambda(\mathbf{u}_0) \in \mathrm{Trap}(R_k) \subseteq R_{k+1}$.

  Finally, $\mathbf{n}_{\mathrm{root}}$ is either in some $K$-SCC or is frontier-critical, so $\gamma_0 = \lambda(\mathbf{n}_{\mathrm{root}}) \in R_\infty$. $\square$

---

## 4. Self-Contained `EXPSPACE` Algorithm for $\mathrm{Excurs}(R)$

*(We do not even require Serre 2006 as a black box: for reachability, the dual safety game admits a 10-line `NPSPACE` sliding-window periodicity certificate, converted to deterministic space via Savitch's theorem.)*

Fix any subset $R \subseteq V_M^+$ and any starting configuration $\gamma_0 = (s_0, c_0) \in V_M^+$.

### 4.1 Reduction to a Unary One-Counter Reachability Game $\mathcal{P}_{R, \gamma_0}$

Construct a unary one-counter game $\mathcal{P}_{R, \gamma_0} = (Q, Q_0, Q_1, \Delta_{=0}, \Delta_{>0})$ with counter values in $\mathbb{N}$ (zero-tested: at counter $c = 0$ use $\Delta_{=0} \subseteq Q \times \{0, +1\} \times Q$; at counter $c > 0$ use $\Delta_{>0} \subseteq Q \times \{-1, 0, +1\} \times Q$), dedicated absorbing states $\mathsf{win}, \mathsf{lose} \in Q_0$ (self-loops with displacement $0$ in both $\Delta_{=0}$ and $\Delta_{>0}$), and start state $\mathsf{init}_0 \in Q_0$ at counter $0$:

1. **Phase 1 (Initialize counter to $c_0$):** States $\mathsf{init}_0, \dots, \mathsf{init}_{c_0} \in Q_0$. If $c_0 = 0$, transition $(\mathsf{init}_0, 0, (s_0, \mathsf{chk}))$ in $\Delta_{=0}$ (and arbitrary self-loop in $\Delta_{>0}$). If $c_0 > 0$: $(\mathsf{init}_j, +1, \mathsf{init}_{j+1})$ for $0 \le j < c_0$ (in $\Delta_{=0}$ for $j=0$, $\Delta_{>0}$ for $j \ge 1$), and $(\mathsf{init}_{c_0}, 0, (s_0, \mathsf{chk}))$ in $\Delta_{>0}$.
2. **Phase 2 (Simulate $G'$ with unary $\pm 1$):**
   - For each $s \in S$, include a $P_0$-owned stopping state $(s, \mathsf{chk}) \in Q_0$ with two $0$-transitions (in both $\Delta_{=0}, \Delta_{>0}$): one to $(s, \mathsf{test}, 0)$ (claiming the current $(s, c)$ belongs to $R$), and one to $(s, \mathsf{sim})$ (continuing simulation; owned by $P_0$ if $s \in S_0$, else $P_1$).
   - For each edge $e = (s, w, s') \in E$:
     - if $w = 0$: transition $((s, \mathsf{sim}), 0, (s', \mathsf{chk}))$ (in both $\Delta_{=0}, \Delta_{>0}$);
     - if $w > 0$: chain of $w - 1$ intermediate $P_0$-states $(e, 1), \dots, (e, w - 1)$ performing $+1$ steps from $(s, \mathsf{sim})$ to $(s', \mathsf{chk})$ (in both $\Delta_{=0}, \Delta_{>0}$);
     - if $w < 0$ (let $u := -w \ge 1$): chain of $u - 1$ intermediate $P_0$-states $(e, 1), \dots, (e, u - 1)$ performing $-1$ in $\Delta_{>0}$ from $(s, \mathsf{sim})$ through $(e, 1), \dots, (e, u-1)$ to $(s', \mathsf{chk})$, and jumping with $0$ to $\mathsf{lose}$ in $\Delta_{=0}$ (modeling immediate loss for $P_0$ when $c < u$, even if $s \in S_1$).
3. **Phase 3 (Test $(s, c) \in R$):**
   - For each $s \in S$ and $j \in \{0, \dots, M + W\}$, include $(s, \mathsf{test}, j) \in Q_0$:
     - in $\Delta_{=0}$: move with $0$ to $\mathsf{win}$ if $(s, j) \in R$, else to $\mathsf{lose}$;
     - in $\Delta_{>0}$: move with $-1$ to $(s, \mathsf{test}, j+1)$ if $j < M + W$, else with $0$ to $\mathsf{lose}$ (since $c > M + W$ implies $(s, c) \notin V_M^+ \supseteq R$).

*(Every state has at least one enabled transition in both $\Delta_{=0}$ and $\Delta_{>0}$; add dummy self-loops where unreachable.)*

**Size:** $|Q| \le (M + W + 2) + 2|S| + |E|W + |S|(M + W + 1) + 2 = 2^{O(n)}$. Every state ID and transition can be computed on the fly in $O(n)$ space given random access to the bit-vector $R$ (stored in $|V_M^+| = 2^{O(n)}$ bits).

**Equivalence:** Player $P_0$ has a winning strategy in $\mathcal{P}_{R, \gamma_0}$ from $(\mathsf{init}_0, 0)$ to reach $\{\mathsf{win}\} \times \mathbb{N}$ iff $\gamma_0 \in \mathrm{Excurs}(R)$. *(Since $\mathsf{win}$ is only entered from Phase 3 when the current $(s, c) \in R$, staying in Phase 2 forever or causing $c < 0$ fails to reach $\mathsf{win}$.)*

### 4.2 `NPSPACE(|Q|)` Certificate for the Dual Safety Objective

By determinacy of reachability/safety games, $\gamma_0 \notin \mathrm{Excurs}(R)$ iff player $P_1$ has a winning strategy in $\mathcal{P}_{R, \gamma_0}$ from $(\mathsf{init}_0, 0)$ for the safety objective $\mathrm{Safe}(\neg \mathsf{win})$ (never visiting $\{\mathsf{win}\} \times \mathbb{N}$).

**Lemma 2 (Periodic sliding-window certificate for one-counter safety).**
Player $P_1$ wins $\mathrm{Safe}(\neg \mathsf{win})$ from $(\mathsf{init}_0, 0)$ in $\mathcal{P}_{R, \gamma_0}$ if and only if there exist integers $1 \le K < L \le 2^{2|Q|} + 1$ and subsets $S_0, S_1, \dots, S_L \subseteq Q$ such that:
1. $\mathsf{init}_0 \in S_0$, and $\mathsf{win} \notin S_i$ for all $0 \le i \le L$;
2. $(S_{L-1}, S_L) = (S_{K-1}, S_K)$;
3. for every $0 \le i \le L - 1$ (writing $\Delta_0 := \Delta_{=0}$ and $\Delta_i := \Delta_{>0}$ for $i \ge 1$) and every $q \in S_i$:
   - if $q \in Q_0$, then for every $(q, \delta, q') \in \Delta_i$, we have $q' \in S_{i + \delta}$;
   - if $q \in Q_1$, then there exists $(q, \delta, q') \in \Delta_i$ such that $q' \in S_{i + \delta}$.

*Proof.*
- **($\Rightarrow$)** Let $S_i^* := \{q \in Q : P_1 \text{ wins } \mathrm{Safe}(\neg \mathsf{win}) \text{ from } (q, i)\}$ for every $i \ge 0$. Clearly $\mathsf{init}_0 \in S_0^*$ and $\mathsf{win} \notin S_i^*$ for all $i$. Condition (3) holds for every $i \ge 0$ by definition of the winning region (for $q \in Q_0$, any move leaving $S^*$ lets $P_0$ force $\mathsf{win}$; for $q \in Q_1$, $P_1$'s winning strategy takes a move staying in $S^*$). Among the $2^{2|Q|} + 1$ pairs $(S_{i-1}^*, S_i^*) \in (2^Q)^2$ for $i = 1, \dots, 2^{2|Q|} + 1$, the Pigeonhole Principle yields $1 \le K < L \le 2^{2|Q|} + 1$ with $(S_{K-1}^*, S_K^*) = (S_{L-1}^*, S_L^*)$.
- **($\Leftarrow$)** Extend $(S_i)$ to all $i \ge 0$ by setting $S_i := S_{K + ((i - K) \bmod (L - K))}$ for $i \ge K$. By (2), for every $i \ge L$, letting $j := K + ((i - K) \bmod (L - K)) \in \{K, \dots, L - 1\}$, we have $(S_{i-1}, S_i, S_{i+1}) = (S_{j-1}, S_j, S_{j+1})$ (specifically, when $j = K$, $S_{i-1} = S_{L-1} = S_{K-1}$). Moreover, since $K \ge 1$, both $i \ge L$ and $j \ge K$ use $\Delta_{>0}$. Hence (3) holds for all $i \ge 0$. Player $P_1$ defines a memoryless strategy $\pi$ keeping the play in $\bigcup_{i \ge 0} (S_i \times \{i\})$: at any $(q, i)$ with $q \in Q_1 \cap S_i$, pick an edge $(q, \delta, q') \in \Delta_i$ with $q' \in S_{i+\delta}$. By induction on play length (starting at $\mathsf{init}_0 \in S_0$), every play consistent with $\pi$ satisfies $q_t \in S_{i_t}$, hence $q_t \neq \mathsf{win}$ for all $t \ge 0$. $\square$

*(Remark: matching only $S_L = S_K$ without $S_{L-1} = S_{K-1}$ is unsound because a $-1$ transition at level $L$ enters $S_{L-1}$ rather than $S_{K-1}$; see `verify.py` ablation.)*

**Space bound for $\mathrm{Excurs}(R)$:** A nondeterministic Turing machine checks Lemma 2 in space $O(|Q|)$ (storing only the current window $(S_{i-1}, S_i, S_{i+1})$, anchor $(S_{K-1}, S_K)$, and binary counters $K, i \le 2^{2|Q|} + 1$, generating transitions of $\mathcal{P}_{R, \gamma_0}$ on the fly from $\mathcal{G}$ and the $|V_M^+|$-bit table $R$). By Savitch's Theorem, $\gamma_0 \notin \mathrm{Excurs}(R)$ is decidable in deterministic space $O(|Q|^2)$ (plus $|V_M^+|$ to hold $R$). Complementing (deterministic space is closed under complement), $\gamma_0 \in \mathrm{Excurs}(R)$ is decidable in deterministic space $O(|Q|^2) = 2^{O(n)}$.

---

## 5. Complete Algorithm and Proof of Theorem 1

```text
Input: G = (S_0, S_1, E, w), s_init in S, rational t = t_1 / t_2.
1. If t_1 < 0: return NO.
2. N := max(|S|, 16 * t_1 * t_2 * (floor(t_1 / t_2) + 2)^3 * |S|^2)
   M := floor(t_1 / t_2) + W * (N + 1)
3. R := empty subset of V_M^+ = S x {0, ..., M + W}.   // |V_M^+| = 2^{O(n)} bits
4. Repeat:
     T := Trap(R) subseteq V_M         // solve H(R) via Zwick-Paterson in poly(|V_M|, t_2*M) = 2^{O(n)} time & space
     E_set := empty
     For each gamma in V_M^+:          // loop counter uses O(n) bits
       If gamma in Excurs(R):          // deterministic space O(|Q|^2) = 2^{O(n)}, workspace reused
         add gamma to E_set
     R_new := R union T union E_set
     If R_new == R: break
     R := R_new
5. Return YES iff (s_init, 0) in R.
```

- **Correctness:** By Theorem 2, the loop computes $R_\infty = W_{\mathrm{win}} \cap V_M^+$ in at most $|V_M^+|$ iterations, and $(s_{\mathrm{init}}, 0) \in V_M^+$.
- **Space:** Storing $R, T, E_{\mathrm{set}}, R_{\mathrm{new}}$ takes $4 |V_M^+| = 2^{O(n)}$ bits. Computing $T = \mathrm{Trap}(R)$ runs Zwick–Paterson (1996) on $\mathcal{H}(R)$ ($|V_M| + 2$ vertices, integer weights in $[0, t_2 M + t_1 + 1]$) in deterministic time $\mathrm{poly}(|V_M|, t_2 M) = 2^{O(n)}$, hence space $2^{O(n)}$. Each call to $\mathrm{Excurs}(R)$ reuses a scratch tape of size $O(|Q|^2) = 2^{O(n)}$ bits. Total deterministic space: $2^{O(n)} \implies \mathsf{EXPSPACE}$.
- **Completeness:** Combined with `EXPSPACE`-hardness from `1610.07858v3` Theorem `thm:hardness`, `AEL` is **`EXPSPACE`-complete**.
- **Unary weights/threshold corollary:** If $W, |t_1|, t_2$ are encoded in unary, then $N, M, |V_M^+|, |Q| = \mathrm{poly}(n)$, so total deterministic space is $\mathrm{poly}(n) \implies \mathsf{PSPACE}$.

---

## 6. Verification Summary

Exact pure-stdlib zero-float script [`verify.py`](verify.py) checks:
1. AST self-audit (pure stdlib, zero floats/divisions/eval/exec).
2. Lemma 2 periodic sliding-window safety certificate vs. independent bounded-height backward reachability across 5 concrete unary 1-counter games (including excursions above $M$, infinite climbs to $+\infty$, cycles, negative-edge blocking, and the $t=0$ `fig-onecountergadget` for $c = 12$ vs. $c = 13$), plus the ablation showing matching only $S_L = S_K$ (without $S_{L-1} = S_{K-1}$) accepts a bogus witness!
3. Exact $\mathrm{Trap}(R)$ mean-payoff solver on $\mathcal{H}(R)$ with rational thresholds $t \in \{0, 1/2, 1, 3/2\}$.
4. End-to-end $R_\infty$ fixed-point iteration on 6 concrete `AEL` instances (required excursion $> M$, multi-round $K$-SCC/$C$ DAG, fake excursion-cycle rejected by lfp, `fig-onecountergadget` at $c=12, 13$, non-integer $t=1/2$, forced negative energy).
5. Lemma 1 minimal good-cycle bound integer inequalities across $t_1, t_2, |S|$ including $t = 0, r = 1, r \ge 2$.
6. Gap 2 `VelnerC0HRR15` sign duality witness on a finite 2-dim game.
