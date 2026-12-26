# Proof: Generic `STRONG-INF` in Imprecise Hidden Markov Models Is $\mathsf{NP}$-Complete

> **Disclaimer:** This proof has not been externally peer-reviewed and has not been formalized in Lean 4. It is a self-contained complexity-theoretic proof submitted for internal audit.

## Statement (§3.7 p. 627, Table 2 p. 632, §4 p. 633)

Following Mauá, de Campos, Benavoli, and Antonucci (*JAIR* **50**, 2014, pp. 603–637):
- A **(separately specified) credal network** $\mathcal{N} = (X, G, Q)$ (§2, p. 608) consists of a finite DAG $G$ on node set $N$ with finite-valued variables $X = \{X_i\}_{i \in N}$, together with a local credal set $Q(X_i \mid x_{\mathrm{Pa}(i)})$ for every node $i \in N$ and parent configuration $x_{\mathrm{Pa}(i)}$. Its **strong extension** $K_S$ (eq. (7), p. 611) is the convex hull of all Bayesian-network factorizations choosing one extreme distribution $q_i^{x_{\mathrm{Pa}(i)}} \in \mathrm{ext}\,Q(X_i \mid x_{\mathrm{Pa}(i)})$ per node and parent configuration.
- An **imprecise hidden Markov model (HMM)** (§3.7, p. 627) is a credal tree whose nodes partition into *hidden* and *manifest* nodes such that the hidden nodes form a directed chain and the manifest nodes are leaves of the graph. (Each node carries its own finite state space and separately specified local credal sets; i.e., the model is not constrained to be time-homogeneous.)
- **`STRONG-INF`** (p. 612; equivalent to `STRONG-INF2`, p. 614) takes a credal network $(X, G, Q)$, target node $t$ and value $\tilde{x}_t$, and evidence nodes $O$ with values $\tilde{x}_O$, and computes $\min_{p \in K_S} P_p(X_t = \tilde{x}_t \mid X_O = \tilde{x}_O)$ and $\max_{p \in K_S} P_p(X_t = \tilde{x}_t \mid X_O = \tilde{x}_O)$. When $\min_{p \in K_S} P_p(X_O = \tilde{x}_O) = 0$, any value in $[0, 1]$ is allowed (p. 613).

**Theorem.** *The decision version of `STRONG-INF` (asking whether $\max_{p \in K_S} P_p(X_t = \tilde{x}_t \mid X_O = \tilde{x}_O) \ge \mu$, or equivalently $\min_{p \in K_S} P_p(X_t = \tilde{x}_t \mid X_O = \tilde{x}_O) \le 1 - \mu$, for a given rational $\mu \in [0, 1]$) on separately specified imprecise HMMs (and simultaneously on imprecise Markov chains) is **$\mathsf{NP}$-complete** — and hence the optimization problem `STRONG-INF` is **$\mathsf{NP}$-hard** — even under all of the following simultaneous restrictions:*
1. *only $4$ nodes: a hidden chain $H_0 \to H_1 \to H_2$ with a single binary manifest leaf $O_2$ attached to $H_2$ (and optionally precise uniform unobserved manifest leaves $O_0, O_1$ attached to $H_0, H_1$ so every hidden node has a manifest child);*
2. *binary query node $H_0$ and binary observed leaf $O_2$, with $\min_{p \in K_S} P_p(O_2 = 0) > 0$ (so zero-probability conditioning never occurs in the hardness reduction);*
3. *all specified probabilities are **strictly positive rational numbers** with $O(\log(n + m))$ bits;*
4. *every local credal set has at most $2$ extreme distributions (a singleton or a closed line segment), admitting polynomial-size representations in **both** vertex-based and constraint-based form.*

*(Consequently, the strict decision variants $\max > \mu$ and $\min < \mu$ are $\mathsf{NP}$-complete for rational $\mu \in (0, 1)$, and the complementary questions $\max < \mu$ and $\min > \mu$ are $\mathrm{coNP}$-complete.)*

---

## Part 1: $\mathsf{NP}$-Hardness (Reduction from `MAX-CUT`)

We reduce from the $\mathsf{NP}$-complete decision problem `MAX-CUT`: given a finite simple undirected graph $G = (V, E)$ with $V = \{1, \dots, n\}$ ($n \ge 2$), $m = |E| \ge 1$, and an integer $K \in \{1, \dots, m\}$, decide whether there exists $x \in \{0, 1\}^n$ such that
$$\mathrm{cut}(G, x) := \big|\{uv \in E : x_u \ne x_v\}\big| \ge K.$$
Orient each edge $e_i \in E$ ($i = 1, \dots, m$) arbitrarily as $e_i = (u_i, v_i)$ with $u_i \ne v_i$. Let $d_v := \deg_G(v)$ and $C := \max_{v \in V} d_v$ (so $1 \le C \le n - 1$).

### Step 1: Unperturbed Construction ($\mathcal{N}_0$)

Define the $4$-node imprecise HMM $\mathcal{N}_0$ with DAG $H_0 \to H_1 \to H_2 \to O_2$:
- **State spaces:**
  - $H_0 \in \{0, 1\}$ ($|H_0| = 2$);
  - $H_1 \in V \cup \{s\}$ ($|H_1| = n + 1$, with $s \notin V$ fresh);
  - $H_2 \in \{(e_i, +), (e_i, -) : 1 \le i \le m\} \cup \{\mathrm{sink}, \mathrm{top}\}$ ($S := |H_2| = 2m + 2$);
  - $O_2 \in \{0, 1\}$ ($|O_2| = 2$).
- **Exact rational constants:**
  $$D := 12m + 2K - 1, \qquad q := \frac{6}{D}, \qquad \rho := \frac{2K - 1}{D}, \qquad \gamma := \frac{D}{4Cn}, \qquad \mu := \frac{\gamma}{1 + \gamma} = \frac{D}{4Cn + D}.$$
  Since $m \ge 1$ and $1 \le K \le m$, we have $12m + 1 \le D \le 14m - 1 < 16m$, so $q, \rho, \gamma > 0$, $\mu \in (0, 1)$, and $2mq + \rho = (12m + 2K - 1)/D = 1$.
- **Local credal sets (separately specified):**
  1. $Q_0(H_0) = \{q_0\}$ with $q_0(0) = q_0(1) = \tfrac{1}{2}$ (precise).
  2. $Q_0(H_1 \mid H_0 = 0) = \{q_1^0\}$ is uniform on $V$: $q_1^0(v) = 1/n$ ($v \in V$), $q_1^0(s) = 0$.
     $Q_0(H_1 \mid H_0 = 1) = \{q_1^1\}$ is deterministic on $s$: $q_1^1(s) = 1$, $q_1^1(v) = 0$ ($v \in V$).
  3. $Q_0(H_2 \mid H_1 = s) = \{p_s\}$ with $p_s(e_i, +) = p_s(e_i, -) = q$ for all $1 \le i \le m$, $p_s(\mathrm{sink}) = 0$, and $p_s(\mathrm{top}) = \rho$ (precise; sums to $2mq + \rho = 1$).
  4. For each $v \in V$ and $b \in \{0, 1\}$, define $p_{v, b}$ on $H_2$ by:
     - for each edge $e_i = (u_i, v_i)$:
       - if $v = u_i$: $p_{v, b}(e_i, +) = b/C$ and $p_{v, b}(e_i, -) = (1 - b)/C$;
       - if $v = v_i$: $p_{v, b}(e_i, +) = (1 - b)/C$ and $p_{v, b}(e_i, -) = b/C$;
       - otherwise: $p_{v, b}(e_i, +) = p_{v, b}(e_i, -) = 0$;
     - $p_{v, b}(\mathrm{sink}) = 1 - d_v/C \ge 0$ and $p_{v, b}(\mathrm{top}) = 0$.
     Because $u_i \ne v_i$, each edge incident to $v$ contributes exactly $1/C$, so $\sum_{h_2 \in H_2} p_{v, b}(h_2) = d_v/C + (1 - d_v/C) = 1$. Set $Q_0(H_2 \mid H_1 = v) := \mathrm{co}\{p_{v, 0}, p_{v, 1}\}$ (a singleton at $\mathrm{sink}$ if $d_v = 0$, and a segment with two distinct extreme points if $d_v \ge 1$).
  5. For binary $O_2 \mid H_2$, writing $o(h_2) := P(O_2 = 0 \mid H_2 = h_2)$:
     - $Q_0(O_2 \mid H_2 = (e_i, \sigma)) = \mathrm{co}\{(0, 1), (1, 0)\}$ (i.e., $o(e_i, \sigma) \in [0, 1]$) for all $1 \le i \le m$, $\sigma \in \{+, -\}$;
     - $Q_0(O_2 \mid H_2 = \mathrm{sink}) = \{(0, 1)\}$ ($o(\mathrm{sink}) = 0$);
     - $Q_0(O_2 \mid H_2 = \mathrm{top}) = \{(1, 0)\}$ ($o(\mathrm{top}) = 1$).

**Query:** Target $H_0 = 0$, evidence $O_2 = 0$ (satisfying $P_p(O_2 = 0) \ge \tfrac{1}{2}\rho > 0$ for all $p \in K_S(\mathcal{N}_0)$).

Define the linear functional $F_0(p) := P_p(H_0 = 0, O_2 = 0) - \gamma P_p(H_0 = 1, O_2 = 0)$. By eq. (7) (p. 611), each extreme point $p_0 \in \mathrm{ext}\,K_S(\mathcal{N}_0)$ is parameterized by $x \in \{0, 1\}^n$ (choosing $p_{v, x_v}$ for each $v \in V$) and $o = (o(e_i, \sigma)) \in \{0, 1\}^{2m}$. Computing the joint marginals on $H_2$:
- For each edge $e_i = (u_i, v_i)$:
  $$P_{p_0}(H_0 = 0, H_2 = (e_i, +)) = \frac{1}{2n}\left(\frac{x_{u_i}}{C} + \frac{1 - x_{v_i}}{C}\right) = \frac{x_{u_i} + 1 - x_{v_i}}{2Cn}, \qquad P_{p_0}(H_0 = 1, H_2 = (e_i, +)) = \frac{q}{2} = \frac{3}{D}.$$
  Multiplying $P_{p_0}(0, (e_i, +)) - \gamma P_{p_0}(1, (e_i, +))$ by $2Cn$ gives
  $$W_0(e_i, +) = x_{u_i} + 1 - x_{v_i} - 2Cn \cdot \frac{D}{4Cn} \cdot \frac{3}{D} = x_{u_i} + 1 - x_{v_i} - \frac{3}{2},$$
  and symmetrically $W_0(e_i, -) = 1 - x_{u_i} + x_{v_i} - \tfrac{3}{2}$.
- For $h_2 = \mathrm{sink}$: $o(\mathrm{sink}) = 0$, contributing $0$.
- For $h_2 = \mathrm{top}$: $P_{p_0}(0, \mathrm{top}) = 0$, $P_{p_0}(1, \mathrm{top}) = \rho/2 = (2K - 1)/(2D)$, and $o(\mathrm{top}) = 1$, contributing
  $$W_0(\mathrm{top}) = -2Cn \cdot \frac{D}{4Cn} \cdot \frac{2K - 1}{2D} = -\frac{2K - 1}{4} = -\frac{K}{2} + \frac{1}{4}.$$

For fixed $x \in \{0, 1\}^n$, maximizing over $o(e_i, \sigma) \in \{0, 1\}$ sets $o(e_i, \sigma) = 1$ iff $W_0(e_i, \sigma) > 0$. Checking all four pairs $(x_{u_i}, x_{v_i}) \in \{0, 1\}^2$:
- $(1, 0)$ gives $(W_0(e_i, +), W_0(e_i, -)) = (+\tfrac{1}{2}, -\tfrac{3}{2})$, max contribution $+\tfrac{1}{2}$;
- $(0, 1)$ gives $(-\tfrac{3}{2}, +\tfrac{1}{2})$, max contribution $+\tfrac{1}{2}$;
- $(0, 0)$ and $(1, 1)$ each give $(-\tfrac{1}{2}, -\tfrac{1}{2})$, max contribution $0$.

Thus
$$\max_{p_0 \in \mathrm{ext}\,K_S(\mathcal{N}_0)} 2Cn\,F_0(p_0) = \max_{x \in \{0, 1\}^n}\left(\frac{\mathrm{cut}(G, x)}{2} - \frac{K}{2} + \frac{1}{4}\right) = \frac{2(\mathrm{MAX\text{-}CUT}(G) - K) + 1}{4}.$$
Hence $\mathrm{MAX\text{-}CUT}(G) \ge K \implies \max 2Cn\,F_0 \ge +\tfrac{1}{4}$, and $\mathrm{MAX\text{-}CUT}(G) \le K - 1 \implies \max 2Cn\,F_0 \le -\tfrac{1}{4}$.

### Step 2: Strictly Positive Rational Perturbation ($\mathcal{N}_\alpha$)

Set
$$\alpha := \frac{1}{40(Cn + 4m)}.$$
Since $n \ge 2$, $C \ge 1$, and $m \ge 1$, we have $40(Cn + 4m) \ge 240$, so $0 < \alpha \le \tfrac{1}{240}$ and $1 - 2\alpha > 0$. Construct $\mathcal{N}_\alpha$ from $\mathcal{N}_0$ by:
- keeping $Q_\alpha(H_0) = \{(\tfrac{1}{2}, \tfrac{1}{2})\}$ unchanged;
- replacing each local distribution $p$ on $H_1$ (resp. $H_2$) by $p' := (1 - \alpha)p + \alpha U$, where $U$ is the uniform distribution on $H_1$ (resp. $H_2$);
- replacing each local distribution $(o, 1 - o)$ on $O_2 \mid H_2$ by $(o', 1 - o')$ with $o' := (1 - 2\alpha)o + \alpha$ (so $Q_\alpha(O_2 \mid (e_i, \sigma)) = \mathrm{co}\{(\alpha, 1 - \alpha), (1 - \alpha, \alpha)\}$, $Q_\alpha(O_2 \mid \mathrm{sink}) = \{(\alpha, 1 - \alpha)\}$, and $Q_\alpha(O_2 \mid \mathrm{top}) = \{(1 - \alpha, \alpha)\}$).

1. **Strict positivity and validity:** Every local distribution sums to $1$ and has strictly positive rational entries (at least $\tfrac{1}{2}$ on $H_0$, $\alpha/(n+1)$ on $H_1$, $\alpha/S$ on $H_2$, and $\alpha$ on $O_2$). In particular, $P_p(O_2 = 0) \ge \alpha > 0$ for every $p \in K_S(\mathcal{N}_\alpha)$.
2. **Exact perturbation bound:** For any distribution $p$ and uniform $U$, $\|(1 - \alpha)p + \alpha U - p\|_1 = \alpha\|U - p\|_1 \le \alpha(\|U\|_1 + \|p\|_1) = 2\alpha$. For any $o \in \{0, 1\}$, $|o' - o| = \alpha$. Pairing each $p_\alpha \in \mathrm{ext}\,K_S(\mathcal{N}_\alpha)$ with the corresponding $p_0 \in \mathrm{ext}\,K_S(\mathcal{N}_0)$ (identical $x \in \{0, 1\}^n$ and $o \in \{0, 1\}^{2m}$), telescoping
   $$|q_1' q_2' o' - q_1 q_2 o| \le |q_1' - q_1|\, q_2' o' + q_1\, |q_2' - q_2|\, o' + q_1 q_2\, |o' - o|,$$
   using $0 \le o' \le 1$, and summing over $(h_1, h_2) \in H_1 \times H_2$ gives, for each $h_0 \in \{0, 1\}$,
   $$\big|P_{p_\alpha}(H_0 = h_0, O_2 = 0) - P_{p_0}(H_0 = h_0, O_2 = 0)\big| \le \frac{1}{2}(2\alpha + 2\alpha + \alpha) = \frac{5}{2}\alpha.$$
   Define $F_\alpha(p) := P_p(H_0 = 0, O_2 = 0) - \gamma P_p(H_0 = 1, O_2 = 0)$. Because $D < 16m$, we have $\gamma = D/(4Cn) < 4m/(Cn)$, hence $Cn(1 + \gamma) < Cn + 4m$, and therefore
   $$2Cn\,\big|F_\alpha(p_\alpha) - F_0(p_0)\big| \le 2Cn(1 + \gamma)\cdot\frac{5}{2}\alpha = 5Cn(1 + \gamma)\alpha < 5(Cn + 4m)\cdot\frac{1}{40(Cn + 4m)} = \frac{1}{8}.$$
3. **Exact decision equivalence:** Since $P_p(O_2 = 0) > 0$ for all $p \in K_S(\mathcal{N}_\alpha)$, we have $P_p(H_0 = 0 \mid O_2 = 0) \ge \mu \iff (1 - \mu)P_p(0, O_2 = 0) - \mu P_p(1, O_2 = 0) \ge 0 \iff F_\alpha(p) \ge 0$. By linearity of $F_\alpha$ on $K_S(\mathcal{N}_\alpha) = \mathrm{co}(\mathrm{ext}\,K_S(\mathcal{N}_\alpha))$, $\max_{p \in K_S(\mathcal{N}_\alpha)} F_\alpha(p) = \max_{p_\alpha \in \mathrm{ext}\,K_S(\mathcal{N}_\alpha)} F_\alpha(p_\alpha)$:
   - If $\mathrm{MAX\text{-}CUT}(G) \ge K$: $\max 2Cn\,F_\alpha > +\tfrac{1}{4} - \tfrac{1}{8} = +\tfrac{1}{8} > 0$, so $\max_{p \in K_S} P_p(H_0 = 0 \mid O_2 = 0) > \mu$.
   - If $\mathrm{MAX\text{-}CUT}(G) \le K - 1$: $\max 2Cn\,F_\alpha < -\tfrac{1}{4} + \tfrac{1}{8} = -\tfrac{1}{8} < 0$, so $\max_{p \in K_S} P_p(H_0 = 0 \mid O_2 = 0) < \mu$.
   - Equivalently, $\min_{p \in K_S} P_p(H_0 = 1 \mid O_2 = 0) = 1 - \max_{p \in K_S} P_p(H_0 = 0 \mid O_2 = 0) \le 1 - \mu$ (or $< 1 - \mu$) iff $\mathrm{MAX\text{-}CUT}(G) \ge K$.
4. **Polynomial encoding size (both vertex and constraint form):** Every local credal set has at most $2$ extreme distributions, giving $O(mn)$ rational numbers in vertex form. In constraint form, for each $v \in V$ with $d_v \ge 1$, fix any incident edge $e_0$ and let $\sigma_0 = +$ if $e_0$ leaves $v$ or $\sigma_0 = -$ if $e_0$ enters $v$; then $Q_\alpha(H_2 \mid H_1 = v)$ is exactly the set of vectors $p \in \mathbb{R}^{H_2}$ satisfying the $O(m)$ linear constraints:
   - $p(h_2) = \alpha/S$ for $h_2 = \mathrm{top}$ and all non-incident $(e_i, \sigma)$;
   - $p(\mathrm{sink}) = (1 - \alpha)(1 - d_v/C) + \alpha/S$;
   - $p(e_i, +) + p(e_i, -) = (1 - \alpha)/C + 2\alpha/S$ for each edge $e_i$ incident to $v$;
   - $p(e_i, +) = p(e_0, \sigma_0)$ for outgoing $e_i$ from $v$, and $p(e_i, -) = p(e_0, \sigma_0)$ for incoming $e_i$ to $v$;
   - $\alpha/S \le p(e_0, \sigma_0) \le (1 - \alpha)/C + \alpha/S$.
   (Indeed, setting $t := \tfrac{C}{1 - \alpha}(p(e_0, \sigma_0) - \alpha/S) \in [0, 1]$ recovers $p = t\,p'_{v, 1} + (1 - t)\,p'_{v, 0}$ identically, and automatically sums to $1$ and stays strictly positive; for $d_v = 0$, $p = p'_{v, 0}$ directly.) Every numerator and denominator is bounded by $O(m^3 n^3)$, i.e., $O(\log(n + m))$ bits, and the entire reduction runs in polynomial time.
5. **Optional manifest leaves on every hidden node:** Attaching unobserved precise binary manifest leaves $O_0, O_1$ with uniform probabilities $(\tfrac{1}{2}, \tfrac{1}{2})$ to $H_0, H_1$ preserves strict positivity, leaves $K_S$ marginals on $(H_0, H_1, H_2, O_2)$ unchanged, and keeps the model size polynomial.

---

## Part 2: $\mathsf{NP}$ Membership (Decision Version)

Given a separately specified imprecise HMM $\mathcal{N} = (X, G, Q)$, target $X_t = \tilde{x}_t$, evidence $X_O = \tilde{x}_O$, and rational threshold $\mu \in [0, 1]$:
- By linearity of $P_p(X_O = \tilde{x}_O)$ and $P_p(X_t = \tilde{x}_t, X_O = \tilde{x}_O) - \mu P_p(X_O = \tilde{x}_O)$ on $K_S = \mathrm{co}(\mathrm{ext}\,K_S)$, we have $\max_{p \in K_S} P_p(X_t = \tilde{x}_t \mid X_O = \tilde{x}_O) \ge \mu$ iff there exists an extreme point $p \in \mathrm{ext}\,K_S$ (eq. (7), p. 611) such that either $P_p(X_O = \tilde{x}_O) = 0$ (zero-probability convention, p. 613) or $P_p(X_t = \tilde{x}_t, X_O = \tilde{x}_O) \ge \mu\,P_p(X_O = \tilde{x}_O)$.
- A nondeterministic witness selects one extreme distribution $q_i^{x_{\mathrm{Pa}(i)}} \in \mathrm{ext}\,Q(X_i \mid x_{\mathrm{Pa}(i)})$ for every node $i$ and parent assignment $x_{\mathrm{Pa}(i)}$. In vertex form, membership in $\mathrm{ext}\,Q$ is verified by direct lookup; in constraint form, an extreme point of a rational polytope $\{q \ge 0 : A q \le b,\, \mathbf{1}^\top q = 1\} \subseteq \mathbb{R}^{|X_i|}$ is a basic feasible solution, hence has polynomial bit-length (by Cramer's rule) and is verified in polynomial time by checking feasibility and that the active constraint rows have full column rank $|X_i|$ via exact Gaussian elimination.
- On the resulting precise HMM (a tree Bayesian network), exact forward-backward message passing computes the exact rationals $P_p(X_O = \tilde{x}_O)$ and $P_p(X_t = \tilde{x}_t, X_O = \tilde{x}_O)$ in polynomial time, and checks the inequality by exact integer cross-multiplication.
- Replacing $\ge \mu$ with $\le \mu$ (i.e., $P_p(X_t = \tilde{x}_t, X_O = \tilde{x}_O) \le \mu\,P_p(X_O = \tilde{x}_O)$) puts `min ≤ μ` in $\mathsf{NP}$; replacing $\ge$ with $>$ puts `max > μ` and `min < μ` in $\mathsf{NP}$ for rational $\mu \in (0, 1)$; negating gives $\mathrm{coNP}$-completeness for `max < μ` and `min > μ`. $\square$

---

## Scope and Non-Claims

- Resolves the open question in Table 2 (p. 632: `Imprecise HMMs | Unknown | P`) and §4 (p. 633) for generic `STRONG-INF` on separately specified imprecise HMMs (and imprecise Markov chains) as defined in §2 (p. 608) and §3.7 (p. 627), with arbitrary finite hidden-state cardinalities.
- Does **not** resolve the bounded constant hidden-state cardinality regime (e.g., $|H_t| = 3$ for all $t$ with growing chain length $T$; note binary polytrees are already in $\mathsf{P}$ via `2U`).
- Does **not** address time-homogeneous (stationary) imprecise HMMs where all hidden transitions share a single repeated credal set $Q(H_t \mid H_{t-1})$ independent of $t$ (which is a more restrictive model than §3.7's credal-tree definition).
- Nothing in this proof has been externally peer-reviewed or formalized in Lean 4.
