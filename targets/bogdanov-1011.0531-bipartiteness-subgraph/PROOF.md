# Affirmative Settlement of Bogdanov–Li Conjecture 1 (2010): Distance Preservation of Bipartiteness Under $\tilde{O}(1/\varepsilon)$-Vertex Random Induced Subgraphs

## 1. Problem Statement and Main Results

In their 2010 preprint *"A better tester for bipartiteness?"* (`arXiv:1011.0531v1`, highlighted as *Oded's Choices Nr. 123*), Andrej Bogdanov and Fan Li formulated the following conjecture (`main.tex`, §1.1, Conjecture 1, `\label{conj:ak}`, L118–121):

> **Conjecture 1 (Bogdanov–Li, 2010).** *"If a graph $G$ is $\varepsilon$-far from bipartite, then with probability $1/2$ the induced graph on a random sample of $\tilde{O}(1/\varepsilon)$ vertices is $\tilde{\Omega}(\varepsilon)$-far from bipartite."*

### Exact Definitions (`main.tex` L92, L194)

Let $G = (V, E)$ be a finite undirected simple graph on $n = |V|$ vertices. For any 2-coloring $\psi : V \to \{0, 1\}$, let
$$E_{\mathrm{viol}}(\psi; G) := \bigl\{ \{u, v\} \in E : \psi(u) = \psi(v) \bigr\}$$
denote the set of monochromatic (violated) edges under $\psi$. The (unnormalized) **edge-deletion distance from bipartiteness** is
$$\mathrm{dist}_{\mathrm{bip}}(G) := \min_{\psi : V \to \{0, 1\}} \bigl|E_{\mathrm{viol}}(\psi; G)\bigr|.$$
Following `main.tex` L92 and L194, $G$ is **$m$-removed from bipartite** if $\mathrm{dist}_{\mathrm{bip}}(G) > m$, and **$\varepsilon$-far from bipartite** (in the dense graph model) if $\mathrm{dist}_{\mathrm{bip}}(G) > \varepsilon \binom{n}{2}$. Note that every simple graph $G$ on $n \ge 3$ vertices satisfies $\mathrm{dist}_{\mathrm{bip}}(G) < \frac{1}{2}\binom{n}{2}$ (a balanced bipartition of $K_n$ leaves $\binom{\lfloor n/2 \rfloor}{2} + \binom{\lceil n/2 \rceil}{2} < \frac{1}{2}\binom{n}{2}$ monochromatic edges), and every graph on $n \le 2$ vertices is bipartite. Hence any $\varepsilon$-far-from-bipartite graph automatically satisfies $n \ge 3$ and $\varepsilon \in (0, 1/2)$.

Our proof requires only the weaker hypothesis $n \ge 2$ and $\mathrm{dist}_{\mathrm{bip}}(G) \ge \varepsilon \binom{n}{2}$ (which still gives $\varepsilon\binom{n}{2} > 0$, forcing $n \ge 3$) and establishes the stronger strict inequality $\mathrm{dist}_{\mathrm{bip}}(G[S]) > \delta \binom{|S|}{2}$, so the theorem holds unconditionally under both strict ($>$) and non-strict ($\ge$, for $n \ge 2$) conventions.

### Main Theorem and Corollaries

**Theorem 1 (Unconditional Proof of Bogdanov–Li Conjecture 1 — Sampling Without Replacement).**
*Define the explicit absolute constants*
$$C_1 := 10^9, \qquad C_2 := 100, \qquad \varepsilon_0 := 2^{-15},$$
*and for any $\varepsilon \in (0, 1/2)$, set $\tilde{\varepsilon} := \min(\varepsilon, \varepsilon_0)$, $\lambda := \ln(1/\tilde{\varepsilon}) \ge 15 \ln 2 > 10$, $L := \lfloor \log_2(5/\tilde{\varepsilon}) \rfloor$, $K := \lceil 20\lambda \rceil$, and*
$$s(\varepsilon) := \left\lceil 2\bigl(1 + 96 (L+1)^3 K\bigr) \frac{C_1 \lambda^3}{\tilde{\varepsilon}} \right\rceil.$$
*Then:*
1. *$s(\varepsilon) \le C_s \cdot \varepsilon^{-1} \ln^7(2/\varepsilon)$ for an explicit constant $C_s := 2^{14} \cdot 8^7 \cdot 32259 \cdot C_1$ (and in fact $s(\varepsilon) \le 32259 \cdot 10^9 \cdot \varepsilon^{-1} \ln^7(1/\varepsilon)$ for all $\varepsilon \le 2^{-15}$).*
2. *For every $n$-vertex simple graph $G$ ($n \ge 2$) with $\mathrm{dist}_{\mathrm{bip}}(G) \ge \varepsilon \binom{n}{2}$, if $s := \min(n, s(\varepsilon))$ and $S_{\mathrm{unif}} \subseteq V(G)$ is a uniformly random $s$-element subset of $V(G)$ (sampled without replacement), then*
$$\Pr\left[ \mathrm{dist}_{\mathrm{bip}}\bigl(G[S_{\mathrm{unif}}]\bigr) > \delta(\varepsilon) \binom{s}{2} \right] \ge \frac{97}{100} > \frac{9}{10} > \frac{1}{2},$$
*where $\delta(\varepsilon) := c_d \cdot \varepsilon \ln^{-10}(2/\varepsilon)$ with $c_d := \frac{1}{320 \cdot 32259^2 \cdot 16 \cdot 15^{10}}$ (and in fact the bound holds with $\delta(\varepsilon)$ improved to $\frac{1}{320 \cdot 32259^2} \cdot \varepsilon \ln^{-10}(1/\varepsilon)$ for all $\varepsilon \le 2^{-15}$).*

**Corollary 2 (Sampling With Replacement).**
*Let $G$ be any $n$-vertex simple graph ($n \ge 3$) with $\mathrm{dist}_{\mathrm{bip}}(G) \ge \varepsilon \binom{n}{2}$ for $\varepsilon \in (0, 1/2)$.*
1. *(Cloned-vertex / query-matrix model): Let $v_1, \dots, v_s \in V(G)$ be $s = s(\frac{2}{3}\varepsilon) = O(\varepsilon^{-1}\ln^7(2/\varepsilon))$ vertices sampled independently and uniformly at random with replacement, and let $G[v_1, \dots, v_s]$ be the simple graph on $[s]$ with $\{a, b\}$ an edge iff $\{v_a, v_b\} \in E(G)$. Then*
$$\Pr\left[ \mathrm{dist}_{\mathrm{bip}}\bigl(G[v_1, \dots, v_s]\bigr) > \delta\Bigl(\tfrac{2}{3}\varepsilon\Bigr)\binom{s}{2} \right] \ge \frac{97}{100}.$$
2. *(Distinct-vertex set model): Let $s' := \lceil 4 s(\varepsilon) \ln(100 s(\varepsilon)) \rceil = O(\varepsilon^{-1}\ln^8(2/\varepsilon))$ and let $S_{\mathrm{dist}} := \{v_1, \dots, v_{s'}\} \subseteq V(G)$ be the set of distinct vertices among $s'$ i.i.d. uniform draws from $V(G)$. Then with probability at least $96/100 > 1/2$,*
$$\mathrm{dist}_{\mathrm{bip}}\bigl(G[S_{\mathrm{dist}}]\bigr) > \Omega\bigl(\varepsilon \ln^{-12}(2/\varepsilon)\bigr) \binom{|S_{\mathrm{dist}}|}{2}.$$

**Corollary 3 (Unconditional Subquadratic Adaptive Bipartiteness Tester).**
*Combining Theorem 1 (and Corollary 2(1)) with Theorem `\ref{thm:main}` of Bogdanov–Li (`arXiv:1011.0531v1`, §5, `main.tex` L127–130), bipartiteness in the dense graph model is testable with one-sided error in adaptive time (and query complexity) $O(1/\varepsilon^c)$ for a universal constant $c < 2$, unconditionally beating the $\Omega(1/\varepsilon^2)$ non-adaptive lower bound of Bogdanov–Trevisan (CCC 2004).*

### Proof Overview

Bogdanov and Li (`main.tex` §6, Theorem `\ref{thm:ak}`) proved Conjecture 1 for $d$-regular graphs by sampling a test set $T$ and $O(k \log(1/\varepsilon))$ dominating sets $S_i$ (where $d = k\varepsilon n$), using $S_i$ to induce a global coloring $\hat{\chi}$ and applying Janson's inequality to catch violating edges of $\hat{\chi}$ inside $T$. For general graphs with wildly varying degrees, three barriers arise:
1. Low-degree vertices require large dominating sets $R_0^*$ of size $\tilde{\Theta}(1/\varepsilon)$, while violating edges incident to high-degree vertices ($d_j \gg \varepsilon n$) make Janson's exponent collapse to $\tilde{O}(n / d_j) \ll |R_0^*|$.
2. Flipping vertices in $T$ that disagree with a dominating set $R_j^*$ could multiply errors by $\Delta(G[T]) \gg p d_j$ if a single threshold is used.
3. Edges between a high-degree bucket $V_j$ and lower-degree buckets $V_{< j}$ couple both small dominating sets $R_j^*$ and large dominating sets $R_i^*$ ($i < j$).

We overcome all three barriers simultaneously:
- **Core reduction & dyadic degree buckets (§3):** Iteratively delete vertices of degree $< \tilde{\varepsilon}(n-1)/4$ to obtain an induced subgraph $H = G[U]$ with $\mathrm{dist}_{\mathrm{bip}}(H) > \frac{1}{5}\tilde{\varepsilon} n^2$ and $\deg_H(u) \in [\frac{\tilde{\varepsilon} n}{5}, n)$, partitioned into $L+1 = O(\log(1/\tilde{\varepsilon}))$ dyadic degree buckets $V_0, \dots, V_L$.
- **Degree-cancelling majority flipping (§5):** Each $u \in V_j$ is colored by the opposite of the *majority* of $N_H(u) \cap R_j^*$. Disagreement with $\hat{\chi}_j(u)$ forces $\ge \frac{1}{4} q_j \deg_H(u)$ violated edges to $R_j^*$, while flipping $u$ in $T$ affects at most $3 p \deg_H(u)$ edges in $T$: the exact degree $\deg_H(u)$ cancels identically! Taking $m_j = \Theta((L+1)^2 K p / q_j)$ independent copies $R_{j, 1}, \dots, R_{j, m_j}$ keeps the total sample size $\tilde{O}(1/\varepsilon)$, and linearity of expectation + Markov over the grid $\prod_{j=0}^L [m_j]$ yields a single "good" tuple $(R_L^*, \dots, R_0^*)$.
- **Two-stage split for cross-bucket edges via an Asymmetric Bernstein-Scale Talagrand Inequality (§2, §4):** Because $T_j = T \cap V_j$ and $T_i = T \cap V_i$ ($i < j$) are *independent*, we reveal $T_j$ first. A naive symmetric Talagrand bound on $\mathrm{Bern}(p)^{\otimes N}$ loses a fatal factor of $p$ when $p \ll 1$. We prove from scratch an **Asymmetric Bernstein-Scale Talagrand Inequality** (Theorem 2.3) using the convex penalty $\phi(t) = \frac{t^2}{24(p + t)}$, eliminating the $p$-loss completely and proving that for *every* coloring $\chi_j$ of $R_j^*$ ($2^{|R_j^*|}$ choices), the weighted deficit of vertices in $V_{< j}$ whose monochromatic degree into $T_j$ falls below $\frac{1}{2} p w_{v, b}$ fails with probability $\le 2\exp(-\Omega(p m / d_j)) \ll 2^{-|R_j^*|}$. Conditioning on $T_j$ and capping each $v \in V_i$ at $p d_i$, an independent Chernoff bound on $T_i$ gives failure probability $\le \exp(-\Omega(p m / ((L+1) d_i))) \ll 2^{-(|R_j^*| + |R_i^*|)}$, closing the argument completely.

---

## 2. Self-Contained Probabilistic Preliminaries

To make the entire proof 100% self-contained and auditable, we prove every concentration inequality used in the sequel from first principles.

### Lemma 2.1 (Elementary Chernoff Bounds)
*Let $X_1, \dots, X_N$ be independent random variables taking values in $[0, 1]$, let $X = \sum_{i=1}^N X_i$, and let $\mu = \mathbb{E}[X]$.*
1. *For every $\delta \in (0, 1)$, $\Pr[X \le (1 - \delta)\mu] \le \exp(-\delta^2 \mu / 2)$. In particular:*
   - *$\Pr[X \le \frac{1}{2}\mu] \le \exp(-\mu/8)$,*
   - *$\Pr[X \le \frac{3}{4}\mu] \le \exp(-\mu/32)$.*
2. *For every $S \ge 2\mu$, $\Pr[X \ge S] \le \exp(-S/6)$. In particular, $\Pr[X \ge 2\mu] \le \exp(-\mu/3)$.*
3. *$\Pr[X \ge 3\mu] \le \exp(-\mu)$.*

**Proof.** For any $t \in [0, 1]$ and $\gamma \in \mathbb{R}$, convexity of $t \mapsto e^{\gamma t}$ on $[0, 1]$ gives $e^{\gamma t} \le 1 + (e^\gamma - 1)t$. Taking expectations and using $1 + u \le e^u$ gives $\mathbb{E}[e^{\gamma X_i}] \le 1 + (e^\gamma - 1)\mathbb{E}[X_i] \le \exp((e^\gamma - 1)\mathbb{E}[X_i])$, hence by independence $\mathbb{E}[e^{\gamma X}] \le \exp((e^\gamma - 1)\mu)$.

- For (1), take $\gamma = \ln(1 - \delta) < 0$ (so $e^\gamma - 1 = -\delta$). By Markov's inequality,
$$\Pr[X \le (1 - \delta)\mu] = \Pr\bigl[e^{\gamma X} \ge e^{\gamma(1-\delta)\mu}\bigr] \le \exp\Bigl( -\bigl(\delta + (1-\delta)\ln(1-\delta)\bigr)\mu \Bigr).$$
Let $g(\delta) := \delta + (1-\delta)\ln(1-\delta) - \delta^2/2$ on $[0, 1)$. Then $g(0) = 0$ and $g'(\delta) = -\ln(1-\delta) - \delta = \sum_{k=2}^\infty \delta^k/k \ge 0$, so $g(\delta) \ge 0$ for all $\delta \in (0, 1)$, yielding $\exp(-\delta^2 \mu/2)$. Setting $\delta = 1/2$ and $\delta = 1/4$ gives the two special cases.
- For (2), take $\gamma = \ln 2 > 0$ (so $e^\gamma - 1 = 1$). Since $e < \frac{11}{4}$ implies $e^2 < \frac{121}{16} < 8 = 2^3$, we have $\ln 2 > \frac{2}{3} = \frac{1}{2} + \frac{1}{6}$. For $S \ge 2\mu$,
$$\Pr[X \ge S] \le e^{-(\ln 2)S} \mathbb{E}[e^{(\ln 2)X}] \le \exp(-(\ln 2)S + \mu) \le \exp\bigl(-(\ln 2 - \tfrac{1}{2})S\bigr) \le \exp(-S/6).$$
- For (3), take $\gamma = \ln 3 > 0$ (so $e^\gamma - 1 = 2$). Since $e < 3$ implies $e^3 < 27 = 3^3$, we have $3\ln 3 - 2 > 1$, so
$$\Pr[X \ge 3\mu] \le \exp(-(3\ln 3 - 2)\mu) \le \exp(-\mu). \qquad \square$$

---

### Lemma 2.2 (Harris's Inequality and Janson's Lower-Tail Inequality)
1. *(Harris's inequality): Let $\mu = \bigotimes_{u=1}^N \mu_u$ be any product probability measure on $\{0, 1\}^N$, and let $f, g : \{0, 1\}^N \to \mathbb{R}$ be coordinate-wise non-increasing functions. Then $\mathbb{E}_\mu[f g] \ge \mathbb{E}_\mu[f]\,\mathbb{E}_\mu[g]$.*
2. *(Janson's lower-tail inequality): Let $\Omega$ be a finite ground set, let $T \subseteq \Omega$ include each element independently with probability $p \in (0, 1)$, and let $\mathcal{F}$ be a family of nonempty subsets of $\Omega$. Define $I_A := \mathbf{1}\{A \subseteq T\}$, $X := \sum_{A \in \mathcal{F}} I_A$, $\mu := \mathbb{E}[X]$, and*
$$\overline{\Delta} := \sum_{\substack{(A, B) \in \mathcal{F} \times \mathcal{F} \\ A \cap B \ne \emptyset}} \mathbb{E}[I_A I_B] = \mu + \sum_{\substack{(A, B) \in \mathcal{F} \times \mathcal{F} \\ A \ne B,\, A \cap B \ne \emptyset}} \mathbb{E}[I_A I_B].$$
*Then for every $t \in [0, \mu]$ (provided $\overline{\Delta} > 0$),*
$$\Pr[X \le \mu - t] \le \exp\left( - \frac{t^2}{2 \overline{\Delta}} \right).$$

**Proof.**
*(1)* We induct on $N$. For $N = 0$ both sides are equal. For $N = 1$, letting $X', Y'$ be i.i.d. draws from $\mu_1$, non-increasingness implies $(f(X') - f(Y'))(g(X') - g(Y')) \ge 0$ everywhere; taking expectations gives $2(\mathbb{E}[fg] - \mathbb{E}[f]\mathbb{E}[g]) \ge 0$. For $N \ge 2$, write $x = (x_1, \tilde{x})$ and set $F(x_1) := \mathbb{E}_{\tilde{x}}[f(x_1, \tilde{x})]$ and $G(x_1) := \mathbb{E}_{\tilde{x}}[g(x_1, \tilde{x})]$, which are non-increasing in $x_1$. By the induction hypothesis on $\tilde{x}$ followed by the $N = 1$ case on $x_1$:
$$\mathbb{E}[fg] = \mathbb{E}_{x_1}\bigl[\mathbb{E}_{\tilde{x}}[f(x_1, \tilde{x}) g(x_1, \tilde{x})]\bigr] \ge \mathbb{E}_{x_1}[F(x_1) G(x_1)] \ge \mathbb{E}_{x_1}[F(x_1)]\,\mathbb{E}_{x_1}[G(x_1)] = \mathbb{E}[f]\,\mathbb{E}[g].$$

*(2)* For $\gamma > 0$, define $\Phi(\gamma) := \mathbb{E}[e^{-\gamma X}] > 0$. Differentiating under the finite sum,
$$-\Phi'(\gamma) = \sum_{A \in \mathcal{F}} \mathbb{E}\bigl[I_A e^{-\gamma X}\bigr] = \sum_{A \in \mathcal{F}} \mathbb{E}[I_A]\,\mathbb{E}\bigl[e^{-\gamma X} \mid I_A = 1\bigr].$$
For each $A \in \mathcal{F}$, decompose $X = X_A + Y_A$ where $X_A := \sum_{B \in \mathcal{F} : B \cap A \ne \emptyset} I_B$ and $Y_A := \sum_{B \in \mathcal{F} : B \cap A = \emptyset} I_B$. Conditioned on $I_A = 1$ (which fixes $\xi_u = 1$ for $u \in A$ and leaves the remaining coordinates $\Omega \setminus A$ independent $\mathrm{Bern}(p)$), both $e^{-\gamma X_A}$ and $e^{-\gamma Y_A}$ are coordinate-wise non-increasing functions of the remaining coordinates. By Part (1),
$$\mathbb{E}\bigl[e^{-\gamma X} \mid I_A = 1\bigr] = \mathbb{E}\bigl[e^{-\gamma X_A} e^{-\gamma Y_A} \mid I_A = 1\bigr] \ge \mathbb{E}\bigl[e^{-\gamma X_A} \mid I_A = 1\bigr]\,\mathbb{E}\bigl[e^{-\gamma Y_A} \mid I_A = 1\bigr].$$
Since $Y_A$ is independent of $I_A$ and satisfies $Y_A \le X$, we have $\mathbb{E}[e^{-\gamma Y_A} \mid I_A = 1] = \mathbb{E}[e^{-\gamma Y_A}] \ge \mathbb{E}[e^{-\gamma X}] = \Phi(\gamma)$. By Jensen's inequality applied first to $e^{-\gamma X_A}$ and then to the probability weights $\mathbb{E}[I_A]/\mu$:
$$-\frac{\Phi'(\gamma)}{\Phi(\gamma)} \ge \sum_{A \in \mathcal{F}} \mathbb{E}[I_A]\,\exp\bigl(-\gamma\,\mathbb{E}[X_A \mid I_A = 1]\bigr) \ge \mu \exp\left( - \frac{\gamma}{\mu} \sum_{A \in \mathcal{F}} \mathbb{E}[I_A]\,\mathbb{E}[X_A \mid I_A = 1] \right) = \mu \exp\left( -\gamma \frac{\overline{\Delta}}{\mu} \right).$$
Integrating from $\gamma = 0$ to $u > 0$ using $\ln \Phi(0) = 0$ and $e^{-y} \ge 1 - y$:
$$-\ln \Phi(u) \ge \mu \int_0^u \left(1 - \gamma \frac{\overline{\Delta}}{\mu}\right) d\gamma = \mu u - \frac{1}{2}\overline{\Delta} u^2.$$
Hence $\Phi(u) \le \exp(-\mu u + \frac{1}{2}\overline{\Delta} u^2)$. By Markov's inequality, for every $u > 0$,
$$\Pr[X \le \mu - t] \le e^{u(\mu - t)} \Phi(u) \le \exp\left(-u t + \frac{1}{2}\overline{\Delta} u^2\right).$$
Setting $u = t / \overline{\Delta}$ gives $\exp(-t^2 / (2\overline{\Delta}))$. $\square$

---

### Theorem 2.3 (Asymmetric Bernstein-Scale Talagrand Inequality)
*Fix $p \in (0, 1/10]$ and let $\mu_N = \mathrm{Bern}(p)^{\otimes N}$ be the product probability measure on $\{0, 1\}^N$. Define the convex penalty function $\phi : [0, 1] \to [0, \infty)$ by*
$$\phi(\theta) := \frac{\theta^2}{24(p + \theta)}.$$
*For any nonempty event $\mathcal{A} \subseteq \{0, 1\}^N$ and any $x \in \{0, 1\}^N$, let*
$$U_+(x, \mathcal{A}) := \bigl\{ s(x, y) \in \{0, 1\}^N : y \in \mathcal{A} \bigr\}, \qquad \text{where } s(x, y)_u := \mathbf{1}\{x_u = 0 \text{ and } y_u = 1\},$$
*and define the asymmetric convex distance*
$$F_{\mathcal{A}}(x) := \min_{s \in \mathrm{conv}(U_+(x, \mathcal{A}))} \sum_{u=1}^N \phi(s_u).$$
*Then*
$$\mathbb{E}_{x \sim \mu_N}\bigl[ e^{F_{\mathcal{A}}(x)} \bigr] \le \frac{1}{\mu_N(\mathcal{A})}.$$

**Proof.** First observe that $\phi$ is strictly convex on $[0, 1]$: writing $\phi(\theta) = \frac{1}{24}\bigl(\theta - p + \frac{p^2}{p + \theta}\bigr)$, we have
$$\phi''(\theta) = \frac{p^2}{12(p + \theta)^3} > 0 \qquad \forall \theta \in [0, 1].$$
Also $\phi(0) = 0$ and $\phi(1) = \frac{1}{24(p+1)} < \frac{1}{24}$. Because $U_+(x, \mathcal{A})$ is finite and nonempty, $\mathrm{conv}(U_+(x, \mathcal{A}))$ is compact and convex, so the minimum defining $F_{\mathcal{A}}(x)$ is attained.

**Key 1-Coordinate Algebraic Claim.** *For every $p \in (0, 1/10]$ and every $r \in (0, 1)$, there exists $\theta \in [0, 1]$ such that*
$$p + (1 - p) e^{\phi(\theta)} r^{\theta - 1} \le \frac{1}{(1 - p)r + p}.$$

*Proof of Claim.* Subtracting $p$ from both sides and noting
$$\frac{1}{(1 - p)r + p} - p = \frac{1 - p(1-p)r - p^2}{(1 - p)r + p} = (1 - p)\,\frac{1 + p(1 - r)}{r + p(1 - r)},$$
the desired inequality is equivalent (after dividing by $1 - p > 0$ and taking logarithms) to:
$$\phi(\theta) \le \mathrm{RHS}(p, r, \theta) := (1 - \theta)\ln r + \ln\left(\frac{1 + p(1 - r)}{r + p(1 - r)}\right).$$
Substitute $x := \frac{1 - r}{r} \in (0, \infty)$, so $r = \frac{1}{1+x}$ and $\frac{1 + p(1-r)}{r + p(1-r)} = \frac{1 + x + px}{1 + px}$. Using the exact algebraic identity
$$\frac{(1 + x)(1 + px)}{1 + x + px} = 1 + \frac{p x^2}{1 + x + px},$$
we rewrite
$$\mathrm{RHS}(p, r, \theta) = \theta \ln(1 + x) - \ln\left(1 + \frac{p x^2}{1 + x + px}\right).$$
We verify $\phi(\theta) \le \mathrm{RHS}(p, r, \theta)$ in three exhaustive cases for $x > 0$:

- **Case 1: $0 < x \le 2$.** Choose $\theta := \frac{2px}{1 + 2px} \in (0, 1)$. Recall the elementary inequalities $\ln(1 + u) \le u$ (for $u \ge 0$) and $\ln(1 + x) \ge \frac{2x}{2 + x}$ (for $x \ge 0$; indeed $h(x) := \ln(1+x) - \frac{2x}{2+x}$ satisfies $h(0) = 0$ and $h'(x) = \frac{x^2}{(1+x)(2+x)^2} \ge 0$). Hence
$$\mathrm{RHS} \ge \frac{2px}{1 + 2px}\cdot \frac{2x}{2 + x} - \frac{px^2}{1 + x + px} = px^2 \cdot \frac{4(1 + x + px) - (1 + 2px)(2 + x)}{(1 + 2px)(2 + x)(1 + x + px)}.$$
The numerator simplifies to $2 + 3x - 2px^2$. Since $p \le 1/10 < 1/2$ and $x \le 2$, we have $2px^2 \le x^2 \le 2x$, so $2 + 3x - 2px^2 \ge 2 + x$. Cancelling $(2 + x)$ yields
$$\mathrm{RHS} \ge \frac{px^2}{(1 + 2px)(1 + x + px)}.$$
Meanwhile, $p + \theta = p\cdot\frac{1 + 2x + 2px}{1 + 2px}$, so
$$\phi(\theta) = \frac{\theta^2}{24(p + \theta)} = \frac{4 p x^2}{24(1 + 2px)(1 + 2x + 2px)} = \frac{p x^2}{6(1 + 2px)(1 + 2x + 2px)} \le \frac{p x^2}{(1 + 2px)(1 + x + px)} \le \mathrm{RHS}.$$

- **Case 2: $2 < x \le \frac{1}{2p}$.** Choose $\theta := \frac{2px}{1 + 2px} \in (0, 1/2]$, and set $t := px \in (0, 1/2]$. Since $x > 2$ and $3 > e^{109/100}$ (indeed $e < \frac{272}{100}$ and $(272/100)^{109} < 3^{100}$; explicitly, using $\ln 3 = \ln\frac{1 + 1/2}{1 - 1/2} = 2\sum_{k=0}^\infty \frac{1}{(2k+1)2^{2k+1}} > 2(\frac{1}{2} + \frac{1}{24} + \frac{1}{160}) = \frac{263}{240} > \frac{109}{100}$), we have $\ln(1+x) > \ln 3 > \frac{109}{100}$. Also $\frac{px^2}{1 + x + px} < px = t$, so $\ln(1 + \frac{px^2}{1 + x + px}) < t$. Because $t \le \frac{1}{2}$, we have $1 + 2t \le 2$, so $t \le \theta \le 2t$. Therefore
$$\mathrm{RHS} > \theta \cdot \frac{109}{100} - t \ge \frac{109}{100} t - t = \frac{9}{100} t \ge \frac{9}{200}\theta > \frac{\theta}{24} \ge \frac{\theta^2}{24(p + \theta)} = \phi(\theta).$$

- **Case 3: $x > \frac{1}{2p}$.** Choose $\theta := 1$. Then $r = \frac{1}{1+x} < 2p$, so $r + p(1 - r) < 3p$ while $1 + p(1 - r) > 1$. Since $p \le 1/10$, we obtain
$$\mathrm{RHS}(p, r, 1) = \ln\left(\frac{1 + p(1 - r)}{r + p(1 - r)}\right) > \ln\left(\frac{1}{3p}\right) \ge \ln\left(\frac{10}{3}\right) > 1 > \frac{1}{24(p + 1)} = \phi(1)$$
(using $\frac{10}{3} > 3 > e$, so $\ln(10/3) > 1$). This completes the proof of the Claim. $\blacksquare$

**Induction on $N$.** For $N = 0$, $\{0, 1\}^0 = \{\emptyset\}$, $\mathcal{A} = \{\emptyset\}$, $\mu_0(\mathcal{A}) = 1$, and $F_{\mathcal{A}}(\emptyset) = 0$, so $e^0 = 1 \le 1/1$.

Now let $N \ge 1$ and assume the theorem holds for $N - 1$. Write $x = (x_1, \tilde{x}) \in \{0, 1\} \times \{0, 1\}^{N-1}$, and define the slices
$$A_0 := \{ \tilde{y} \in \{0, 1\}^{N-1} : (0, \tilde{y}) \in \mathcal{A} \}, \qquad A_1 := \{ \tilde{y} \in \{0, 1\}^{N-1} : (1, \tilde{y}) \in \mathcal{A} \},$$
with $a_0 := \mu_{N-1}(A_0)$, $a_1 := \mu_{N-1}(A_1)$, and $\mu_N(\mathcal{A}) = (1 - p)a_0 + p a_1 > 0$.

- *When $x_1 = 1$:* For every $y = (y_1, \tilde{y}) \in \mathcal{A}$, coordinate 1 has $s((1, \tilde{x}), y)_1 = 0$, so $U_+((1, \tilde{x}), \mathcal{A}) = \{0\} \times U_+(\tilde{x}, A_0 \cup A_1)$. Thus $F_{\mathcal{A}}(1, \tilde{x}) = F_{A_0 \cup A_1}(\tilde{x})$. Since $A_0 \cup A_1$ is nonempty and $\mu_{N-1}(A_0 \cup A_1) \ge \max(a_0, a_1)$, the induction hypothesis gives
$$\mathbb{E}_{\tilde{x}}\bigl[e^{F_{\mathcal{A}}(1, \tilde{x})}\bigr] \le \frac{1}{\mu_{N-1}(A_0 \cup A_1)} \le \frac{1}{\max(a_0, a_1)}.$$

- *When $x_1 = 0$:* We split into the boundary cases and interior case:
  - **Subcase (i): $a_0 = 0$** (so $a_1 > 0$ and $A_1 \ne \emptyset$). For every $s^{(1)} \in \mathrm{conv}(U_+(\tilde{x}, A_1))$, the vector $(1, s^{(1)})$ lies in $\mathrm{conv}(U_+((0, \tilde{x}), \mathcal{A}))$, so $F_{\mathcal{A}}(0, \tilde{x}) \le \phi(1) + F_{A_1}(\tilde{x})$. By induction, $\mathbb{E}_{\tilde{x}}[e^{F_{\mathcal{A}}(0, \tilde{x})}] \le e^{\phi(1)} / a_1$. Combining with $x_1 = 1$:
    $$\mathbb{E}_x\bigl[e^{F_{\mathcal{A}}(x)}\bigr] \le \frac{p}{a_1} + (1 - p)\frac{e^{\phi(1)}}{a_1} \le \frac{1}{p a_1} = \frac{1}{\mu_N(\mathcal{A})},$$
    since $e^{\phi(1)} > 1$ gives $p + (1-p)e^{\phi(1)} \le e^{\phi(1)} < e^{1/24} < 2 < 10 \le 1/p$.
  - **Subcase (ii): $a_1 = 0$** (so $a_0 > 0$ and $A_0 \ne \emptyset$). Using $(0, s^{(0)}) \in \mathrm{conv}(U_+((0, \tilde{x}), \mathcal{A}))$ and $\phi(0) = 0$ gives $F_{\mathcal{A}}(0, \tilde{x}) \le F_{A_0}(\tilde{x})$, so $\mathbb{E}_{\tilde{x}}[e^{F_{\mathcal{A}}(0, \tilde{x})}] \le 1/a_0$. Combining with $x_1 = 1$:
    $$\mathbb{E}_x\bigl[e^{F_{\mathcal{A}}(x)}\bigr] \le \frac{p}{a_0} + \frac{1 - p}{a_0} = \frac{1}{a_0} \le \frac{1}{(1 - p)a_0} = \frac{1}{\mu_N(\mathcal{A})}.$$
  - **Subcase (iii): $a_0 > 0$ and $a_1 > 0$.** For any $\theta \in [0, 1]$, any $s^{(0)} \in \mathrm{conv}(U_+(\tilde{x}, A_0))$, and any $s^{(1)} \in \mathrm{conv}(U_+(\tilde{x}, A_1))$, the convex combination
    $$(1 - \theta)(0, s^{(0)}) + \theta(1, s^{(1)}) = \bigl(\theta,\, (1-\theta) s^{(0)} + \theta s^{(1)}\bigr)$$
    belongs to $\mathrm{conv}(U_+((0, \tilde{x}), \mathcal{A}))$. By convexity of $\phi$,
    $$F_{\mathcal{A}}(0, \tilde{x}) \le \phi(\theta) + \sum_{u=2}^N \phi\bigl((1-\theta)s^{(0)}_u + \theta s^{(1)}_u\bigr) \le \phi(\theta) + (1-\theta)\sum_{u=2}^N \phi(s^{(0)}_u) + \theta\sum_{u=2}^N \phi(s^{(1)}_u).$$
    Minimizing independently over $s^{(0)}$ and $s^{(1)}$ gives $F_{\mathcal{A}}(0, \tilde{x}) \le \phi(\theta) + (1-\theta)F_{A_0}(\tilde{x}) + \theta F_{A_1}(\tilde{x})$. By Hölder's inequality (with conjugate exponents $\frac{1}{1-\theta}, \frac{1}{\theta}$ for $\theta \in (0, 1)$, and trivially for $\theta \in \{0, 1\}$) and the induction hypothesis:
    $$\mathbb{E}_{\tilde{x}}\bigl[e^{F_{\mathcal{A}}(0, \tilde{x})}\bigr] \le e^{\phi(\theta)} \bigl(\mathbb{E}_{\tilde{x}}[e^{F_{A_0}}]\bigr)^{1-\theta} \bigl(\mathbb{E}_{\tilde{x}}[e^{F_{A_1}}]\bigr)^{\theta} \le \frac{e^{\phi(\theta)}}{a_0^{1-\theta} a_1^\theta}.$$
    Combining with $x_1 = 1$, for every $\theta \in [0, 1]$:
    $$\mathbb{E}_x\bigl[e^{F_{\mathcal{A}}(x)}\bigr] \le \frac{p}{\max(a_0, a_1)} + (1 - p)\frac{e^{\phi(\theta)}}{a_0^{1-\theta} a_1^\theta}.$$
    Set $r := a_0 / a_1 > 0$. If $r \ge 1$, taking $\theta = 0$ gives $\frac{p}{a_0} + \frac{1-p}{a_0} = \frac{1}{a_0} \le \frac{1}{(1-p)a_0 + p a_1} = \frac{1}{\mu_N(\mathcal{A})}$. If $r \in (0, 1)$, multiplying the Key 1-Coordinate Claim by $1/a_1$ yields a $\theta \in [0, 1]$ for which
    $$\frac{p}{a_1} + (1 - p)\frac{e^{\phi(\theta)}}{a_0^{1-\theta} a_1^\theta} \le \frac{1}{(1 - p)a_0 + p a_1} = \frac{1}{\mu_N(\mathcal{A})}.$$
This completes the induction and proves Theorem 2.3. $\square$

---

### Corollary 2.4 (Degree-Deficit Tail Bound via Asymmetric Talagrand)
*Let $p \in (0, 1/10]$, $d > 0$, $\Delta > 0$, and let $T \subseteq V_1$ include each element of a finite set $V_1$ independently with probability $p$. Let $V_2$ be a finite index set, and for each $v \in V_2$, let $A_v \subseteq V_1$ have size $w_v := |A_v|$ such that:*
1. *(Left degree cap): For every $u \in V_1$, $|\{v \in V_2 : u \in A_v\}| \le 2d$.*
2. *(Single-vertex weight cap): For every $v \in V_2$, $p w_v \le \Delta$.*
3. *(Baseline goodness): The event*
$$\mathcal{A} := \left\{ y \subseteq V_1 : \sum_{v \in V_2} p w_v \cdot \mathbf{1}\left\{ |A_v \cap y| < \frac{3}{4} p w_v \right\} < \frac{1}{10}\Delta \right\}$$
*satisfies $\Pr[\mathcal{A}] \ge \frac{1}{2}$.*

*Then the bad-deficit event*
$$\mathcal{E} := \left\{ x \subseteq V_1 : \sum_{v \in V_2} p w_v \cdot \mathbf{1}\left\{ |A_v \cap x| < \frac{1}{2} p w_v \right\} \ge \Delta \right\}$$
*satisfies*
$$\Pr[\mathcal{E}] \le 2 \exp\left( - \frac{\Delta}{20000\, d} \right).$$

**Proof.** Identify subsets of $V_1$ with $\{0, 1\}^{V_1}$ under $\mu = \mathrm{Bern}(p)^{\otimes V_1}$. Take any $x \in \mathcal{E}$ and set $B := \{ v \in V_2 : |A_v \cap x| < \frac{1}{2} p w_v \}$. Since $\sum_{v \in B} p w_v \ge \Delta$ and every single term satisfies $p w_v \le \Delta$, greedily adding elements of $B$ until the partial sum first reaches at least $\Delta$ produces a subset $B_0 \subseteq B$ such that
$$\Delta \le \sum_{v \in B_0} p w_v < 2\Delta.$$
Define the non-negative weight vector $\alpha \in \mathbb{R}_{\ge 0}^{V_1}$ (depending only on $x$, not on $y$) by
$$\alpha_u := \begin{cases} |\{v \in B_0 : u \in A_v\}| & \text{if } u \notin x, \\ 0 & \text{if } u \in x. \end{cases}$$
By hypothesis (1), $0 \le \alpha_u \le 2d$ for every $u \in V_1$, and
$$\sum_{u \in V_1} \alpha_u \le \sum_{v \in B_0} |A_v| = \sum_{v \in B_0} w_v < \frac{2\Delta}{p}.$$
Now take any $y \in \mathcal{A}$, and let $B_{\mathrm{bad}}(y) := \{v \in V_2 : |A_v \cap y| < \frac{3}{4} p w_v\}$. Since $y \in \mathcal{A}$, $\sum_{v \in B_{\mathrm{bad}}(y)} p w_v < \frac{1}{10}\Delta$, so $B_0' := B_0 \setminus B_{\mathrm{bad}}(y)$ satisfies $\sum_{v \in B_0'} p w_v > \Delta - \frac{1}{10}\Delta = \frac{9}{10}\Delta$. For every $v \in B_0'$, we have $|A_v \cap x| < \frac{1}{2}p w_v$ and $|A_v \cap y| \ge \frac{3}{4}p w_v$, hence $|A_v \cap (y \setminus x)| \ge |A_v \cap y| - |A_v \cap x| > \frac{1}{4} p w_v$. Therefore,
$$\sum_{u \in V_1} \alpha_u \, s(x, y)_u = \sum_{u \in y \setminus x} |\{v \in B_0 : u \in A_v\}| = \sum_{v \in B_0} |A_v \cap (y \setminus x)| \ge \sum_{v \in B_0'} \frac{1}{4} p w_v > \frac{9}{40}\Delta.$$
Since this holds for every $y \in \mathcal{A}$, linearity implies $\sum_{u \in V_1} \alpha_u s_u \ge \frac{9}{40}\Delta$ for every $s \in \mathrm{conv}(U_+(x, \mathcal{A}))$.

Fix any $s \in \mathrm{conv}(U_+(x, \mathcal{A}))$, and partition $V_1$ into $S_1 := \{u \in V_1 : s_u \le p\}$ and $S_2 := \{u \in V_1 : s_u > p\}$. At least one of $\sum_{u \in S_1} \alpha_u s_u$ or $\sum_{u \in S_2} \alpha_u s_u$ is at least $\frac{9}{80}\Delta$:
- *If $\sum_{u \in S_1} \alpha_u s_u \ge \frac{9}{80}\Delta$:* For $u \in S_1$, $p + s_u \le 2p$, so $\phi(s_u) \ge \frac{s_u^2}{48p}$. Notice $\sum_{u \in S_1} \alpha_u^2 > 0$ (since $\sum_{u \in S_1} \alpha_u s_u > 0$) and $\sum_{u \in S_1} \alpha_u^2 \le (2d)\sum_{u \in V_1} \alpha_u < \frac{4 d \Delta}{p}$. By Cauchy–Schwarz,
$$\sum_{u \in V_1} \phi(s_u) \ge \frac{1}{48p} \sum_{u \in S_1} s_u^2 \ge \frac{1}{48p} \cdot \frac{\bigl(\sum_{u \in S_1} \alpha_u s_u\bigr)^2}{\sum_{u \in S_1} \alpha_u^2} > \frac{1}{48p} \cdot \frac{\frac{81}{6400}\Delta^2}{\frac{4 d \Delta}{p}} = \frac{81}{1228800}\frac{\Delta}{d} > \frac{\Delta}{20000\,d}.$$
- *If $\sum_{u \in S_2} \alpha_u s_u \ge \frac{9}{80}\Delta$:* For $u \in S_2$, $p + s_u < 2 s_u$, so $\phi(s_u) > \frac{s_u}{48}$. Since $\alpha_u \le 2d$,
$$\sum_{u \in V_1} \phi(s_u) \ge \frac{1}{48} \sum_{u \in S_2} s_u \ge \frac{1}{48 \cdot 2d} \sum_{u \in S_2} \alpha_u s_u \ge \frac{9}{7680}\frac{\Delta}{d} > \frac{\Delta}{20000\,d}.$$

In both cases $F_{\mathcal{A}}(x) \ge \frac{\Delta}{20000\,d}$ for every $x \in \mathcal{E}$. Applying Theorem 2.3 and Markov's inequality yields
$$\Pr[\mathcal{E}] \cdot \exp\left(\frac{\Delta}{20000\,d}\right) \le \mathbb{E}\bigl[e^{F_{\mathcal{A}}(x)}\bigr] \le \frac{1}{\Pr[\mathcal{A}]} \le 2,$$
whence $\Pr[\mathcal{E}] \le 2 \exp(-\Delta / (20000\,d))$. $\square$

---

## 3. Core Reduction, Dyadic Bucketing, and Multi-Scale Sampling Setup

Fix any $\varepsilon \in (0, 1/2)$ and any simple $n$-vertex graph $G = (V, E)$ ($n \ge 2$) with $\mathrm{dist}_{\mathrm{bip}}(G) \ge \varepsilon \binom{n}{2}$ (since $\varepsilon\binom{n}{2} > 0$, we have $\mathrm{dist}_{\mathrm{bip}}(G) \ge 1$ and hence $n \ge 3$). Set $\tilde{\varepsilon} := \min(\varepsilon, 2^{-15}) \in (0, 2^{-15}]$, so $\mathrm{dist}_{\mathrm{bip}}(G) \ge \tilde{\varepsilon} \binom{n}{2}$. Let
$$\lambda := \ln(1/\tilde{\varepsilon}) \ge 15\ln 2 > 10, \qquad L := \lfloor \log_2(5/\tilde{\varepsilon}) \rfloor, \qquad K := \lceil 20\lambda \rceil.$$
First verify the clean bounds relating $L+1$, $K$, and $\lambda$:
- Since $\ln 2 > \frac{693}{1000}$ and $10^2 = 100 < 128 = 2^7$ (so $\log_2 10 < \frac{7}{2}$), for all $\lambda \ge 10$:
  $$L + 1 \le \log_2(5/\tilde{\varepsilon}) + 1 = \log_2(10) + \frac{\lambda}{\ln 2} < \frac{7}{2} + \frac{1000}{693}\lambda \le \left(\frac{7}{20} + \frac{1000}{693}\right)\lambda < 2\lambda.$$
- Since $\tilde{\varepsilon} \le 2^{-15}$, $L + 1 > \log_2(5 \cdot 2^{15}) > 17 > 10$.
- Since $\lambda \ge 10$, $20\lambda \le K < 20\lambda + 1 \le 21\lambda$.

Define the target sample size:
$$s(\varepsilon) = S_{\mathrm{target}}(\tilde{\varepsilon}) := \left\lceil 2\bigl(1 + 96 (L+1)^3 K\bigr) \frac{C_1 \lambda^3}{\tilde{\varepsilon}} \right\rceil, \qquad C_1 := 10^9, \quad C_2 := 100.$$

**Reduction to $n > S_{\mathrm{target}}(\tilde{\varepsilon})$.** If $n \le S_{\mathrm{target}}(\tilde{\varepsilon})$, then $s = \min(n, s(\varepsilon)) = n$, so the uniformly random $s$-subset is $S_{\mathrm{unif}} = V(G)$ deterministically, and $\mathrm{dist}_{\mathrm{bip}}(G[S_{\mathrm{unif}}]) = \mathrm{dist}_{\mathrm{bip}}(G) \ge \varepsilon \binom{n}{2} > \delta(\varepsilon)\binom{s}{2}$ with probability $1$. Henceforth assume **$n > S_{\mathrm{target}}(\tilde{\varepsilon})$** (in particular $n > 10^{12}$).

### Lemma 3.1 (Core Reduction and Dyadic Degree Partition)
*There exists an induced subgraph $H = G[U]$ ($U \subseteq V$) such that:*
1. *$\mathrm{dist}_{\mathrm{bip}}(H) > \frac{1}{2}\tilde{\varepsilon}\binom{n}{2} \ge \frac{1}{5}\tilde{\varepsilon} n^2$.*
2. *Every vertex $u \in U$ satisfies $\frac{\tilde{\varepsilon} n}{5} \le \deg_H(u) < n$.*
3. *Setting $d_j := 2^j \frac{\tilde{\varepsilon} n}{5}$ for $j = 0, 1, \dots, L$, the sets $V_j := \{u \in U : d_j \le \deg_H(u) < 2 d_j\}$ partition $U = \bigsqcup_{j=0}^L V_j$, and $\frac{\tilde{\varepsilon} n}{5} \le d_j \le n$ for every $j \in \{0, \dots, L\}$.*

**Proof.** Starting from $G$, iteratively delete any vertex whose degree in the current induced subgraph is strictly less than $\frac{\tilde{\varepsilon}(n - 1)}{4}$, stopping when no such vertex remains, and let $H = G[U]$ be the remaining induced subgraph. At most $n$ vertices are deleted, and each deletion removes strictly fewer than $\frac{\tilde{\varepsilon}(n - 1)}{4}$ edges, so $|E(G) \setminus E(H)| < n \cdot \frac{\tilde{\varepsilon}(n-1)}{4} = \frac{1}{2}\tilde{\varepsilon}\binom{n}{2}$.

Any optimal 2-coloring $\psi_H$ of $H$ extends to a 2-coloring $\psi_G$ of $G$ (assigning all vertices in $V \setminus U$ to color $0$) with $|E_{\mathrm{viol}}(\psi_G; G)| \le |E_{\mathrm{viol}}(\psi_H; H)| + |E(G) \setminus E(H)|$. Hence
$$\mathrm{dist}_{\mathrm{bip}}(H) \ge \mathrm{dist}_{\mathrm{bip}}(G) - |E(G) \setminus E(H)| > \tilde{\varepsilon}\binom{n}{2} - \frac{1}{2}\tilde{\varepsilon}\binom{n}{2} = \frac{1}{2}\tilde{\varepsilon}\binom{n}{2}.$$
Because $n > 10^{12} \ge 5$, we have $n - 1 \ge \frac{4}{5} n$, giving $\frac{1}{2}\tilde{\varepsilon}\binom{n}{2} = \frac{1}{4}\tilde{\varepsilon} n(n-1) \ge \frac{1}{5}\tilde{\varepsilon} n^2$ and $\deg_H(u) \ge \frac{\tilde{\varepsilon}(n-1)}{4} \ge \frac{\tilde{\varepsilon} n}{5}$ for all $u \in U$. Since $H$ is simple, $\deg_H(u) \le |U| - 1 < n$. Finally, $L = \lfloor \log_2(5/\tilde{\varepsilon}) \rfloor$ satisfies $2^L \le 5/\tilde{\varepsilon} < 2^{L+1}$, so $d_L = 2^L \frac{\tilde{\varepsilon} n}{5} \le n < 2 d_L$; thus every $u \in U$ lies in a unique bucket $V_j$ ($0 \le j \le L$). $\square$

### Multi-Scale Independent Bernoulli Sample

Define the parameters:
$$m := \frac{\tilde{\varepsilon} n^2}{5(L+1)}, \qquad p := \frac{C_1 \lambda^3}{\tilde{\varepsilon} n}, \qquad q_j := \frac{C_2 \lambda}{d_j}, \qquad m_j := \left\lceil \frac{48(L+1)^2 K p}{q_j} \right\rceil \quad (0 \le j \le L),$$
$$M := \frac{p^2 m}{32(L+1)} = \frac{C_1^2 \lambda^6}{160(L+1)^2 \tilde{\varepsilon}}.$$
Now construct a random subset $S \subseteq V$ as the union of **mutually independent** Bernoulli subsets of $V$:
- $T \subseteq V$, where each $v \in V$ is included independently with probability $p$;
- For every $j \in \{0, \dots, L\}$ and every $r \in \{1, \dots, m_j\}$, a subset $R_{j, r} \subseteq V$, where each $v \in V$ is included independently with probability $q_j$.

Set $S := T \cup \bigcup_{j=0}^L \bigcup_{r=1}^{m_j} R_{j, r}$. Crucially, **every vertex $v \in V$ (whether in $U$ or in $V \setminus U$) is included in $S$ independently with the exact same probability**
$$p_{\mathrm{tot}} := 1 - (1 - p)\prod_{j=0}^L (1 - q_j)^{m_j}.$$

### Lemma 3.2 (Deterministic Parameter Sanity Inequalities)
*Under $n > S_{\mathrm{target}}(\tilde{\varepsilon})$ and $\tilde{\varepsilon} \le 2^{-15}$ (so $\lambda \ge 10$ and $10 < L + 1 < 2\lambda$), all of the following hold:*
1. *$m_j \le \frac{96(L+1)^2 K p}{q_j}$ and $n m_j q_j \le 96(L+1)^2 K \frac{C_1 \lambda^3}{\tilde{\varepsilon}}$ for every $j \in \{0, \dots, L\}$.*
2. *$p_{\mathrm{tot}} n \le p n + \sum_{j=0}^L m_j q_j n \le \frac{1}{2} S_{\mathrm{target}}(\tilde{\varepsilon}) < \frac{1}{2} n$.*
3. *$p < 10^{-6} < \frac{1}{10}$ and $q_j \le m_j q_j \le \frac{1}{2(L+1)} < \frac{1}{20} < \frac{1}{10}$ for every $j \in \{0, \dots, L\}$.*
4. *$p d_j \ge \frac{C_1 \lambda^3}{5} \ge 2 \cdot 10^{11} > 1$ and $q_j n \ge C_2 \lambda \ge 1000$ for every $j \in \{0, \dots, L\}$.*
5. *$p n < \Delta := \frac{1}{40} p m = \frac{p \tilde{\varepsilon} n^2}{200(L+1)}$.*

**Proof.**
1. Since $d_j \ge \frac{\tilde{\varepsilon} n}{5}$, we have $\frac{48(L+1)^2 K p}{q_j} = 48(L+1)^2 K \frac{C_1 \lambda^2}{C_2}\frac{d_j}{\tilde{\varepsilon} n} \ge \frac{48 C_1}{5 C_2} > 1$, so $\lceil x \rceil \le 2x$ gives $m_j \le \frac{96(L+1)^2 K p}{q_j}$ and $n m_j q_j \le 96(L+1)^2 K p n = 96(L+1)^2 K \frac{C_1 \lambda^3}{\tilde{\varepsilon}}$.
2. By union bound, $p_{\mathrm{tot}} \le p + \sum_{j=0}^L m_j q_j$, so by (1), $p_{\mathrm{tot}} n \le \bigl(1 + 96(L+1)^3 K\bigr)\frac{C_1 \lambda^3}{\tilde{\varepsilon}} \le \frac{1}{2} S_{\mathrm{target}}(\tilde{\varepsilon}) < \frac{1}{2} n$.
3. Dividing by $n > S_{\mathrm{target}}(\tilde{\varepsilon})$ gives $m_j q_j \le \frac{96(L+1)^2 K p n}{2(1 + 96(L+1)^3 K) p n} < \frac{1}{2(L+1)} < \frac{1}{20}$ (since $L+1 > 10$), $q_j \le m_j q_j$ (as $m_j \ge 1$), and $p < \frac{1}{2(1 + 96 \cdot 10^3 \cdot 200)} < 10^{-6}$.
4. By Lemma 3.1(3), $\frac{\tilde{\varepsilon} n}{5} \le d_j \le n$, yielding $p d_j \ge \frac{C_1 \lambda^3}{5} \ge 2 \cdot 10^{11}$ and $q_j n = \frac{C_2 \lambda n}{d_j} \ge C_2 \lambda = 100\lambda \ge 1000$.
5. $p n < \frac{p \tilde{\varepsilon} n^2}{200(L+1)} \iff n > \frac{200(L+1)}{\tilde{\varepsilon}}$, which holds since $n > S_{\mathrm{target}}(\tilde{\varepsilon}) > \frac{2 C_1 \lambda^3}{\tilde{\varepsilon}} > \frac{400\lambda}{\tilde{\varepsilon}} > \frac{200(L+1)}{\tilde{\varepsilon}}$. $\square$

---

## 4. Concentration Analysis for a Single Tuple $(T; R_L^*, \dots, R_0^*)$

Fix any single index tuple $\vec{r} = (r_L, \dots, r_0) \in \mathcal{I} := \prod_{j=0}^L [m_j]$, and abbreviate $R_j^* := R_{j, r_j}$ ($0 \le j \le L$). The random sets $T, R_L^*, \dots, R_0^*$ are **mutually independent**. Furthermore, because $V_0, \dots, V_L$ are pairwise disjoint, the intersections $T_j := T \cap V_j$ ($0 \le j \le L$) are **mutually independent** of one another and of $R^* := (R_L^*, \dots, R_0^*)$.

Given any coloring $\chi_j : R_j^* \to \{0, 1\}$, define the **majority-induced coloring** $\hat{\chi}_j : V_j \to \{0, 1\}$ by letting $\hat{\chi}_j(u)$ be the opposite of the majority color among $N_H(u) \cap R_j^*$ under $\chi_j$ (explicitly, $\hat{\chi}_j(u) := 1$ if $|\{w \in N_H(u) \cap R_j^* : \chi_j(w) = 0\}| \ge \frac{1}{2}|N_H(u) \cap R_j^*|$, and $\hat{\chi}_j(u) := 0$ otherwise). Given $\chi = (\chi_L, \dots, \chi_0)$, let $\hat{\chi} : U \to \{0, 1\}$ be the combined global 2-coloring whose restriction to $V_j$ is $\hat{\chi}_j$.

We define five good events on $(T; R^*)$:
- $\mathcal{E}_{\mathrm{size}}$: For every $j \in \{0, \dots, L\}$, $|R_j^*| \le 2 q_j n$.
- $\mathcal{E}_{\mathrm{deg}}$: For every $j \in \{0, \dots, L\}$ and every $u \in T \cap V_j$, both $\deg_{H[T]}(u) \le 3 p \deg_H(u)$ and $|N_H(u) \cap R_j^*| \ge \frac{1}{2} q_j \deg_H(u)$.
- $\mathcal{E}_2$: For every $j \in \{0, \dots, L\}$ and every coloring $\chi_j : R_j^* \to \{0, 1\}$, letting $F_j(\chi_j) := E_{\mathrm{viol}}(\hat{\chi}_j; H[V_j])$, if $|F_j(\chi_j)| \ge \frac{m}{2}$ then $|F_j(\chi_j) \cap E(H[T_j])| > \frac{1}{4} p^2 m$.
- $\mathcal{E}_3$: For every $j \in \{1, \dots, L\}$, every coloring $\chi_j : R_j^* \to \{0, 1\}$, and every $b \in \{0, 1\}$, letting $A_{v, b}^{(j)}(\chi_j) := N_H(v) \cap V_j \cap \hat{\chi}_j^{-1}(b)$ and $w_{v, b}^{(j)}(\chi_j) := |A_{v, b}^{(j)}(\chi_j)|$ for $v \in V_{< j} := \bigsqcup_{i=0}^{j-1} V_i$,
  $$\sum_{v \in V_{< j}} p w_{v, b}^{(j)}(\chi_j) \cdot \mathbf{1}\left\{ \bigl|A_{v, b}^{(j)}(\chi_j) \cap T_j\bigr| < \frac{1}{2} p w_{v, b}^{(j)}(\chi_j) \right\} < \frac{1}{8} p m.$$
- $\mathcal{E}_4$: For every pair $(i, j)$ with $0 \le i < j \le L$ and every pair of colorings $(\chi_j, \chi_i)$ on $(R_j^*, R_i^*)$, defining for each $v \in V_i$ the capped monochromatic $T_j$-degree
  $$\widetilde{c}_{i, j}(v) := \min\Bigl( \bigl|A_{v, \hat{\chi}_i(v)}^{(j)}(\chi_j) \cap T_j\bigr|,\; p d_i \Bigr) \in [0, p d_i],$$
  if $\sum_{v \in V_i} \widetilde{c}_{i, j}(v) \ge \frac{p m}{8(L+1)}$, then $\sum_{v \in T_i} \widetilde{c}_{i, j}(v) \ge \frac{p^2 m}{16(L+1)} = 2M$.

Let $\mathrm{GOOD}(\vec{r}) := \mathcal{E}_{\mathrm{size}} \cap \mathcal{E}_{\mathrm{deg}} \cap \mathcal{E}_2 \cap \mathcal{E}_3 \cap \mathcal{E}_4$. We bound the failure probability of each event uniformly (with **zero $n$-dependence**).

### Lemma 4.1 (Size and Degree Concentration)
*$\Pr[\neg \mathcal{E}_{\mathrm{size}}] \le 10^{-100}$ and $\Pr[\neg \mathcal{E}_{\mathrm{deg}}] \le 10^{-30}$.*

**Proof.**
For $\mathcal{E}_{\mathrm{size}}$: for each $j \in \{0, \dots, L\}$, $|R_j^*| \sim \mathrm{Bin}(n, q_j)$ has mean $q_j n \ge C_2 \lambda = 100\lambda$ (Lemma 3.2(4)). By Lemma 2.1(2) and $L + 1 < 2\lambda$,
$$\Pr[\neg \mathcal{E}_{\mathrm{size}}] \le (L+1) e^{-100\lambda/3} \le 2\lambda e^{-100\lambda/3}.$$
Since $\frac{d}{d\lambda}(\ln(2\lambda) - \frac{100}{3}\lambda) = \frac{1}{\lambda} - \frac{100}{3} < 0$ for $\lambda \ge 10$, this is maximized at $\lambda = 10$, giving $20 e^{-1000/3} < 10^{-100}$.

For $\mathcal{E}_{\mathrm{deg}}$:
- *(a) Upper bound on $\deg_{H[T]}(u)$:* Fix $u \in U$. Since $H$ has no self-loops, $u \notin N_H(u)$, so the indicator $\mathbf{1}\{u \in T\}$ is independent of $|N_H(u) \cap T| \sim \mathrm{Bin}(\deg_H(u), p)$, whose mean is $p \deg_H(u) \ge p \frac{\tilde{\varepsilon} n}{5} = \frac{C_1 \lambda^3}{5}$. By Lemma 2.1(3) and union bound over $u \in U$ (noting $|U|\,p \le n p = \frac{C_1 \lambda^3}{\tilde{\varepsilon}} = C_1 \lambda^3 e^\lambda$ — **independent of $n$!**):
  $$\Pr\bigl[\exists u \in T \cap U : \deg_{H[T]}(u) > 3 p \deg_H(u)\bigr] \le \sum_{u \in U} p \cdot e^{-C_1 \lambda^3/5} \le C_1 \lambda^3 e^{\lambda - C_1 \lambda^3 / 5}.$$
  For $\lambda \ge 10$, $\lambda - C_1 \lambda^3 / 5 \le 10 - 2 \cdot 10^{11} < -10^{11}$, so this probability is $< 10^{-100}$.
- *(b) Lower bound on $|N_H(u) \cap R_j^*|$:* Fix $j \in \{0, \dots, L\}$ and $u \in V_j$. Since $T$ and $R_j^*$ are independent, $\mathbf{1}\{u \in T\}$ is independent of $|N_H(u) \cap R_j^*| \sim \mathrm{Bin}(\deg_H(u), q_j)$, whose mean is $q_j \deg_H(u) \ge q_j d_j = C_2 \lambda = 100\lambda$. By Lemma 2.1(1) ($\delta = 1/2$) and union bound over $j$ and $u \in V_j$:
  $$\Pr\bigl[\exists j,\, \exists u \in T \cap V_j : |N_H(u) \cap R_j^*| < \tfrac{1}{2} q_j \deg_H(u)\bigr] \le \sum_{j=0}^L \sum_{u \in V_j} p \cdot e^{-100\lambda/8} \le C_1 \lambda^3 e^{\lambda - 12.5\lambda} = C_1 \lambda^3 e^{-11.5\lambda}.$$
  For $\lambda \ge 10$, $\frac{d}{d\lambda}(3\ln\lambda - 11.5\lambda) = \frac{3}{\lambda} - 11.5 < 0$, so $C_1 \lambda^3 e^{-11.5\lambda} \le 10^{12} e^{-115} < 10^{-35}$.

Summing parts (a) and (b) gives $\Pr[\neg \mathcal{E}_{\mathrm{deg}}] < 10^{-30}$. $\square$

---

### Lemma 4.2 (Event $\mathcal{E}_2$: Janson Bound Inside Each Bucket $V_j$)
*Conditioned on any realization of $R^*$ satisfying $\mathcal{E}_{\mathrm{size}}$, $\Pr[\neg \mathcal{E}_2 \mid R^*] \le 10^{-100}$.*

**Proof.** Condition on any $R^*$ satisfying $\mathcal{E}_{\mathrm{size}}$, so $|R_j^*| \le 2 q_j n = 2 C_2 \lambda \frac{n}{d_j}$ for all $j$. Fix $j \in \{0, \dots, L\}$ and any coloring $\chi_j : R_j^* \to \{0, 1\}$ such that $|F_j(\chi_j)| \ge \frac{m}{2}$. Let $F := F_j(\chi_j)$ and $X := |F \cap E(H[T_j])| = \sum_{e \in F} \mathbf{1}\{e \subseteq T_j\}$. Since $T_j \sim \mathrm{Bern}(p)$ on $V_j$ is independent of $R^*$:
- $\mu := \mathbb{E}[X] = p^2 |F| \ge \frac{1}{2} p^2 m$.
- Every vertex $v \in V_j$ satisfies $\deg_F(v) \le \deg_H(v) < 2 d_j$, so
  $$\overline{\Delta} = \mu + p^3 \sum_{v \in V_j} \deg_F(v)\bigl(\deg_F(v) - 1\bigr) \le \mu + p^3 (2|F|)(2 d_j) = \mu(1 + 4 p d_j).$$
  By Lemma 3.2(4), $p d_j > 1$, so $1 + 4 p d_j \le 5 p d_j$ and $\overline{\Delta} \le 5 p d_j \mu$.

Applying Janson's lower-tail inequality (Lemma 2.2(2)) with $t = \frac{1}{2}\mu$ (so $\mu - t = \frac{1}{2}\mu \ge \frac{1}{4} p^2 m$):
$$\Pr_{T_j}\bigl[X \le \tfrac{1}{4} p^2 m\bigr] \le \Pr_{T_j}\bigl[X \le \tfrac{1}{2}\mu\bigr] \le \exp\left( - \frac{\mu^2}{8 \overline{\Delta}} \right) \le \exp\left( - \frac{\mu}{40 p d_j} \right) \le \exp\left( - \frac{p m}{80 d_j} \right).$$
Substituting $p m = \frac{C_1 \lambda^3 n}{5(L+1)}$ and using $L + 1 < 2\lambda$ and $\lambda \ge 10$:
$$\frac{p m}{80 d_j} = \frac{C_1 \lambda^3}{400(L+1)} \cdot \frac{n}{d_j} > \frac{C_1 \lambda^2}{800} \cdot \frac{n}{d_j} \ge 1.25 \cdot 10^7 \lambda \cdot \frac{n}{d_j}.$$
Meanwhile, the number of colorings $\chi_j : R_j^* \to \{0, 1\}$ is $2^{|R_j^*|} \le \exp\bigl(2(\ln 2) C_2 \lambda \frac{n}{d_j}\bigr) < \exp\bigl(140 \lambda \frac{n}{d_j}\bigr)$. Since $\frac{n}{d_j} \ge 1$ (Lemma 3.1(3)), taking a union bound over all $j \in \{0, \dots, L\}$ and all $\chi_j$ gives
$$\Pr[\neg \mathcal{E}_2 \mid R^*] \le (L+1) \exp\bigl(-(1.25 \cdot 10^7 - 140)\lambda\bigr) \le 2\lambda e^{-10^7 \lambda} < 10^{-100}. \qquad \square$$

---

### Lemma 4.3 (Event $\mathcal{E}_3$: Asymmetric Talagrand Degree Preservation from $V_j$ to $V_{< j}$)
*Conditioned on any realization of $R^*$ satisfying $\mathcal{E}_{\mathrm{size}}$, $\Pr[\neg \mathcal{E}_3 \mid R^*] \le 10^{-100}$.*

**Proof.** Condition on any $R^*$ satisfying $\mathcal{E}_{\mathrm{size}}$. Fix $j \in \{1, \dots, L\}$, a coloring $\chi_j : R_j^* \to \{0, 1\}$, and $b \in \{0, 1\}$. Abbreviate $A_v := A_{v, b}^{(j)}(\chi_j) \subseteq V_j$ and $w_v := |A_v|$ for $v \in V_{< j}$. Set
$$w_{\min} := \frac{m}{10 n} = \frac{\tilde{\varepsilon} n}{50(L+1)}, \qquad V_{< j}^* := \{v \in V_{< j} : w_v \ge w_{\min}\}, \qquad \Delta := \frac{1}{40} p m = \frac{p \tilde{\varepsilon} n^2}{200(L+1)}.$$
First, the vertices $v \in V_{< j} \setminus V_{< j}^*$ contribute at most
$$\sum_{v \in V_{< j} \setminus V_{< j}^*} p w_v < |V_{< j}|\cdot p w_{\min} \le n \cdot p \frac{m}{10 n} = \frac{1}{10} p m.$$
Hence, if $\sum_{v \in V_{< j}^*} p w_v \cdot \mathbf{1}\{|A_v \cap T_j| < \frac{1}{2} p w_v\} < \Delta = \frac{1}{40} p m$, then the full sum over $V_{< j}$ is strictly less than $\frac{1}{10} p m + \frac{1}{40} p m = \frac{1}{8} p m$.

If $V_{< j}^* = \emptyset$, the sum over $V_{< j}^*$ is $0 < \Delta$ deterministically. Otherwise, we verify the three hypotheses of Corollary 2.4 with $V_1 = V_j$, $V_2 = V_{< j}^*$, $d = d_j$, and $p \in (0, 1/10]$ (Lemma 3.2(3)):
1. *Left degree cap:* For every $u \in V_j$, $|\{v \in V_{< j}^* : u \in A_v\}| \le \deg_H(u) < 2 d_j$.
2. *Single-vertex weight cap:* For every $v \in V_{< j}^*$, $w_v \le \deg_H(v) < n$, so $p w_v < p n < \Delta$ by Lemma 3.2(5).
3. *Baseline goodness ($\Pr[\mathcal{A}] \ge \frac{1}{2}$):* For every $v \in V_{< j}^*$, $|A_v \cap T_j| \sim \mathrm{Bin}(w_v, p)$ has mean $p w_v \ge p w_{\min} = \frac{C_1 \lambda^3}{50(L+1)}$. By Lemma 2.1(1) ($\delta = 1/4$),
   $$\Pr_{T_j}\bigl[|A_v \cap T_j| < \tfrac{3}{4} p w_v\bigr] \le \exp\left(-\frac{p w_{\min}}{32}\right) = \exp\left(-\frac{C_1 \lambda^3}{1600(L+1)}\right).$$
   Since $\sum_{v \in V_{< j}^*} p w_v \le p n^2$ and $\frac{1}{10}\Delta = \frac{p \tilde{\varepsilon} n^2}{2000(L+1)}$, Markov's inequality yields (**with $p n^2$ cancelling identically!**)
   $$\Pr[\neg \mathcal{A}] \le \frac{p n^2}{\frac{p \tilde{\varepsilon} n^2}{2000(L+1)}} \exp\left(-\frac{C_1 \lambda^3}{1600(L+1)}\right) = \frac{2000(L+1)}{\tilde{\varepsilon}} \exp\left(-\frac{C_1 \lambda^3}{1600(L+1)}\right).$$
   Using $L + 1 < 2\lambda$, $\tilde{\varepsilon}^{-1} = e^\lambda$, $C_1 = 10^9$, and $\lambda \ge 10$:
   $$\Pr[\neg \mathcal{A}] \le 4000\lambda \exp\left(\lambda - \frac{10^9 \lambda^2}{3200}\right) \le 4000\lambda \exp(-3 \cdot 10^5 \lambda^2) < \frac{1}{2},$$
   so $\Pr[\mathcal{A}] \ge \frac{1}{2}$.

Applying Corollary 2.4 gives
$$\Pr_{T_j}\bigl[\text{fail for } (j, \chi_j, b)\bigr] \le 2 \exp\left(-\frac{\Delta}{20000\, d_j}\right) = 2 \exp\left(-\frac{C_1 \lambda^3}{4 \cdot 10^6 (L+1)} \cdot \frac{n}{d_j}\right).$$
Since $L + 1 < 2\lambda$, $C_1 = 10^9$, and $\lambda \ge 10$, we have $\frac{C_1 \lambda^3}{4 \cdot 10^6 (L+1)} > \frac{10^9 \lambda^2}{8 \cdot 10^6} = 125\lambda^2 \ge 1250\lambda$, whereas $2(\ln 2) C_2 \lambda < 140\lambda$. Taking a union bound over all $j \in \{1, \dots, L\}$, both $b \in \{0, 1\}$, and all $2^{|R_j^*|} \le \exp(140\lambda \frac{n}{d_j})$ colorings $\chi_j$ (using $\frac{n}{d_j} \ge 1$):
$$\Pr[\neg \mathcal{E}_3 \mid R^*] \le L \cdot 2 \cdot 2 \exp\bigl(-(1250 - 140)\lambda\bigr) \le 8\lambda e^{-1110\lambda} < 10^{-100}. \qquad \square$$

---

### Lemma 4.4 (Event $\mathcal{E}_4$: Conditional Chernoff Bound on $T_i$ Given $T_j$)
*Conditioned on any realization of $R^*$ satisfying $\mathcal{E}_{\mathrm{size}}$, $\Pr[\neg \mathcal{E}_4 \mid R^*] \le 10^{-100}$.*

**Proof.** Condition on any $R^*$ satisfying $\mathcal{E}_{\mathrm{size}}$. Fix any pair $(i, j)$ with $0 \le i < j \le L$, and further condition on any fixed realization of $T_j \subseteq V_j$. Because $V_i \cap V_j = \emptyset$, the random set $T_i \sim \mathrm{Bern}(p)$ on $V_i$ is completely independent of $(R^*, T_j)$.

Fix any pair of colorings $(\chi_j, \chi_i)$ on $(R_j^*, R_i^*)$ such that $\sum_{v \in V_i} \widetilde{c}_{i, j}(v) \ge \frac{p m}{8(L+1)}$. Notice that the values $\widetilde{c}_{i, j}(v) \in [0, p d_i]$ are completely deterministic given $(R^*, T_j)$. Define the rescaled independent $[0, 1]$-valued random variables
$$X_v := \frac{\widetilde{c}_{i, j}(v)}{p d_i} \cdot \mathbf{1}\{v \in T_i\} \in [0, 1] \qquad (v \in V_i),$$
and $X := \sum_{v \in V_i} X_v = \frac{1}{p d_i} \sum_{v \in T_i} \widetilde{c}_{i, j}(v)$. Its conditional expectation satisfies
$$\mu_{i, j} := \mathbb{E}_{T_i}[X \mid R^*, T_j] = \frac{p}{p d_i} \sum_{v \in V_i} \widetilde{c}_{i, j}(v) \ge \frac{p m}{8(L+1) d_i}.$$
By Lemma 2.1(1) ($\delta = 1/2$),
$$\Pr_{T_i}\left[\sum_{v \in T_i} \widetilde{c}_{i, j}(v) < \frac{p^2 m}{16(L+1)} \;\middle|\; R^*, T_j\right] \le \Pr_{T_i}\bigl[X \le \tfrac{1}{2}\mu_{i, j} \mid R^*, T_j\bigr] \le \exp\left(-\frac{\mu_{i, j}}{8}\right) \le \exp\left(-\frac{p m}{64(L+1) d_i}\right).$$
Substituting $p m = \frac{C_1 \lambda^3 n}{5(L+1)}$ and using $L + 1 < 2\lambda$:
$$\frac{p m}{64(L+1) d_i} = \frac{C_1 \lambda^3}{320(L+1)^2} \cdot \frac{n}{d_i} > \frac{C_1 \lambda}{1280} \cdot \frac{n}{d_i} = 781250\,\lambda \cdot \frac{n}{d_i}.$$
Meanwhile, since $i < j$ implies $d_j \ge 2 d_i$ and hence $q_j \le \frac{1}{2} q_i$, the number of pairs $(\chi_j, \chi_i)$ is at most
$$2^{|R_j^*| + |R_i^*|} \le 2^{2 q_j n + 2 q_i n} \le 2^{3 q_i n} = \exp\left(3(\ln 2) C_2 \lambda \frac{n}{d_i}\right) < \exp\left(208\,\lambda \cdot \frac{n}{d_i}\right).$$
Taking a union bound over all $(\chi_j, \chi_i)$ (using $\frac{n}{d_i} \ge 1$), then averaging over $T_j$, and finally taking a union bound over all $\binom{L+1}{2} < 2\lambda^2$ pairs $(i, j)$ yields
$$\Pr[\neg \mathcal{E}_4 \mid R^*] \le 2\lambda^2 \exp\bigl(-(781250 - 208)\lambda\bigr) \le 2\lambda^2 e^{-7 \cdot 10^5 \lambda} < 10^{-100}. \qquad \square$$

---

### Proposition 4.5 (Universal Violated-Edge Lower Bound on $T$)
*Whenever the events $\mathcal{E}_2, \mathcal{E}_3, \mathcal{E}_4$ all hold for $(T; R^*)$, every tuple of colorings $\chi = (\chi_L, \dots, \chi_0)$ on $(R_L^*, \dots, R_0^*)$ produces a global induced coloring $\hat{\chi} : U \to \{0, 1\}$ satisfying*
$$\bigl|E_{\mathrm{viol}}(\hat{\chi}; H[T])\bigr| \ge 2M.$$
*Moreover, $\Pr[\neg \mathrm{GOOD}(\vec{r})] < 10^{-25}$ for every fixed tuple $\vec{r} \in \mathcal{I}$.*

**Proof.** Assume $\mathcal{E}_2 \cap \mathcal{E}_3 \cap \mathcal{E}_4$ holds and let $\chi = (\chi_L, \dots, \chi_0)$ be arbitrary. By Lemma 3.1(1), $|E_{\mathrm{viol}}(\hat{\chi}; H)| \ge \mathrm{dist}_{\mathrm{bip}}(H) > \frac{1}{5}\tilde{\varepsilon} n^2 = (L+1)m$. Partitioning $E_{\mathrm{viol}}(\hat{\chi}; H)$ according to the maximum bucket index $j \in \{0, \dots, L\}$ of the two endpoints of each edge, by pigeonhole there exists $j \in \{0, \dots, L\}$ such that at least $m$ edges of $E_{\mathrm{viol}}(\hat{\chi}; H)$ have one endpoint in $V_j$ and the other in $V_{\le j} = \bigsqcup_{i=0}^j V_i$.

- **Case 1:** At least $\frac{m}{2}$ of these edges have both endpoints in $V_j$ (i.e., $|F_j(\chi_j)| \ge \frac{m}{2}$). Then by $\mathcal{E}_2$,
  $$\bigl|E_{\mathrm{viol}}(\hat{\chi}; H[T])\bigr| \ge \bigl|F_j(\chi_j) \cap E(H[T_j])\bigr| \ge \frac{1}{4} p^2 m > \frac{p^2 m}{16(L+1)} = 2M.$$

- **Case 2:** At least $\frac{m}{2}$ of these edges have one endpoint in $V_j$ and the other in $V_{< j}$ (so $j \ge 1$). Then
  $$\sum_{v \in V_{< j}} w_{v, \hat{\chi}(v)}^{(j)}(\chi_j) \ge \frac{m}{2} \implies \sum_{v \in V_{< j}} p w_{v, \hat{\chi}(v)}^{(j)}(\chi_j) \ge \frac{1}{2} p m.$$
  Let $D_{\mathrm{bad}} := \bigl\{v \in V_{< j} : |A_{v, \hat{\chi}(v)}^{(j)}(\chi_j) \cap T_j| < \frac{1}{2} p w_{v, \hat{\chi}(v)}^{(j)}(\chi_j)\bigr\}$. Splitting $D_{\mathrm{bad}}$ according to $\hat{\chi}(v) = b \in \{0, 1\}$ and applying $\mathcal{E}_3$ twice gives
  $$\sum_{v \in D_{\mathrm{bad}}} p w_{v, \hat{\chi}(v)}^{(j)}(\chi_j) \le \sum_{b \in \{0, 1\}} \sum_{v \in V_{< j}} p w_{v, b}^{(j)}(\chi_j) \cdot \mathbf{1}\left\{\bigl|A_{v, b}^{(j)}(\chi_j) \cap T_j\bigr| < \tfrac{1}{2} p w_{v, b}^{(j)}(\chi_j)\right\} < \frac{1}{8} p m + \frac{1}{8} p m = \frac{1}{4} p m.$$
  For every $v \in V_{< j} \setminus D_{\mathrm{bad}}$, say $v \in V_i$ ($0 \le i < j$), we have $w_{v, \hat{\chi}_i(v)}^{(j)}(\chi_j) \le \deg_H(v) < 2 d_i$, so $\frac{1}{2} p w_{v, \hat{\chi}_i(v)}^{(j)}(\chi_j) < p d_i$ and therefore
  $$\widetilde{c}_{i, j}(v) = \min\Bigl(\bigl|A_{v, \hat{\chi}_i(v)}^{(j)}(\chi_j) \cap T_j\bigr|,\; p d_i\Bigr) \ge \frac{1}{2} p w_{v, \hat{\chi}_i(v)}^{(j)}(\chi_j).$$
  Summing over all $v \in V_{< j} \setminus D_{\mathrm{bad}}$ yields
  $$\sum_{i=0}^{j-1} \sum_{v \in V_i} \widetilde{c}_{i, j}(v) \ge \frac{1}{2}\left(\frac{1}{2} p m - \frac{1}{4} p m\right) = \frac{1}{8} p m.$$
  By pigeonhole over $i \in \{0, \dots, j-1\}$ (at most $L < L+1$ values), there exists $i < j$ such that $\sum_{v \in V_i} \widetilde{c}_{i, j}(v) \ge \frac{p m}{8(L+1)}$. By $\mathcal{E}_4$ and disjointness of $T_i \subseteq V_i$ and $T_j \subseteq V_j$,
  $$\bigl|E_{\mathrm{viol}}(\hat{\chi}; H[T])\bigr| \ge \bigl|E_{\mathrm{viol}}(\hat{\chi}; T_i, T_j)\bigr| = \sum_{v \in T_i} \bigl|A_{v, \hat{\chi}_i(v)}^{(j)}(\chi_j) \cap T_j\bigr| \ge \sum_{v \in T_i} \widetilde{c}_{i, j}(v) \ge 2M.$$

Finally, combining Lemmas 4.1–4.4 by a union bound:
$$\Pr[\neg \mathrm{GOOD}(\vec{r})] \le \Pr[\neg \mathcal{E}_{\mathrm{size}}] + \Pr[\neg \mathcal{E}_{\mathrm{deg}}] + \Pr[\neg \mathcal{E}_2 \mid \mathcal{E}_{\mathrm{size}}] + \Pr[\neg \mathcal{E}_3 \mid \mathcal{E}_{\mathrm{size}}] + \Pr[\neg \mathcal{E}_4 \mid \mathcal{E}_{\mathrm{size}}] < 10^{-25}. \qquad \square$$

---

## 5. Multi-Copy Tuple Selection, Degree-Cancelling Flipping, and Coupling

We now assemble the full multi-scale sample $S = T \cup \bigcup_{j=0}^L \bigcup_{r=1}^{m_j} R_{j, r}$. For each $j \in \{0, \dots, L\}$ and $w \in V$, let $N_j(w) := |\{r \in [m_j] : w \in R_{j, r}\}| \sim \mathrm{Bin}(m_j, q_j)$ be the multiplicity of $w$ across level-$j$ copies. Define the global multiplicity event
$$\mathcal{E}_{\mathrm{mult}} := \bigl\{ \forall j \in \{0, \dots, L\},\; \forall w \in V : N_j(w) < K \bigr\}$$
and the total sample-size event $\mathcal{E}_{\mathrm{tot}} := \{|S| \le S_{\mathrm{target}}(\tilde{\varepsilon})\}$.

### Lemma 5.1 (Uniform Multiplicity and Total Sample-Size Bounds — Zero $n$-Dependence)
*$\Pr[\neg \mathcal{E}_{\mathrm{mult}}] < \frac{1}{100}$ and $\Pr[\neg \mathcal{E}_{\mathrm{tot}}] < \frac{1}{100}$.*

**Proof.**
For $\mathcal{E}_{\mathrm{mult}}$: fix $j \in \{0, \dots, L\}$ and $w \in V$. If $N_j(w) \ge K$, there exists at least one $K$-element subset $A \subseteq [m_j]$ such that $w \in R_{j, r}$ for all $r \in A$. By a union bound over all $\binom{m_j}{K}$ subsets $A$ (using $\binom{m_j}{K} \le m_j^K / K!$), $\Pr[N_j(w) \ge K] \le (m_j q_j)^K / K!$. Summing over all $n$ vertices $w \in V$ and factoring out **one** factor of $m_j q_j$ to cancel $n$ completely:
$$\Pr\bigl[\exists w \in V : N_j(w) \ge K\bigr] \le n \cdot \frac{(m_j q_j)^K}{K!} = (n m_j q_j) \cdot \frac{(m_j q_j)^{K - 1}}{K!}.$$
Notice that as $n \to \infty$ with $\varepsilon$ fixed, $n (m_j q_j)^K = \Theta(n^{-(K-1)}) \to 0$. More strongly, by Lemma 3.2(1) and 3.2(3), for **every** $n > S_{\mathrm{target}}(\tilde{\varepsilon})$ simultaneously, $n m_j q_j \le 96(L+1)^2 K \frac{C_1 \lambda^3}{\tilde{\varepsilon}}$ and $m_j q_j < \frac{1}{20} < \frac{1}{10}$. Summing over $j = 0, \dots, L$ and using $L + 1 < 2\lambda$, $K \in [20\lambda, 21\lambda]$, $\tilde{\varepsilon}^{-1} = e^\lambda$, and $K! \ge 1$:
$$\Pr[\neg \mathcal{E}_{\mathrm{mult}}] \le (L+1) \cdot 96(L+1)^2 K \frac{C_1 \lambda^3}{\tilde{\varepsilon}} \cdot 10^{-(K-1)} < 10 \cdot 96 \cdot 8 \cdot 21 \cdot C_1 \lambda^7 e^\lambda \cdot 10^{-20\lambda}.$$
Since $10^{-20\lambda} = e^{-(20 \ln 10)\lambda} < e^{-46\lambda}$, the exponent is $(1 - 46)\lambda = -45\lambda$, and for $\lambda \ge 10$ the product $1.62 \cdot 10^{14} \lambda^7 e^{-45\lambda}$ is strictly decreasing in $\lambda$ (as $\frac{7}{\lambda} - 45 < 0$) and bounded at $\lambda = 10$ by $1.62 \cdot 10^{21} e^{-450} < 10^{-170} < \frac{1}{100}$.

For $\mathcal{E}_{\mathrm{tot}}$: $|S| \sim \mathrm{Bin}(n, p_{\mathrm{tot}})$ has mean $p_{\mathrm{tot}} n \le \frac{1}{2} S_{\mathrm{target}}(\tilde{\varepsilon})$ by Lemma 3.2(2). Applying Lemma 2.1(2) with $S = S_{\mathrm{target}}(\tilde{\varepsilon}) > 10^{12}$ gives $\Pr[\neg \mathcal{E}_{\mathrm{tot}}] \le \exp(-S_{\mathrm{target}}(\tilde{\varepsilon})/6) < 10^{-100} < \frac{1}{100}$. $\square$

---

### Lemma 5.2 (Markov Tuple Selection and Degree-Cancelling Majority Flipping)
*Define the bad-tuple fraction $F_{\mathrm{bad}} := \frac{1}{|\mathcal{I}|} \sum_{\vec{r} \in \mathcal{I}} \mathbf{1}\{\neg \mathrm{GOOD}(\vec{r})\}$.*
1. *$\Pr\bigl[F_{\mathrm{bad}} \ge \frac{1}{10}\bigr] < \frac{1}{100}$.*
2. *Deterministically, whenever $F_{\mathrm{bad}} < \frac{1}{10}$ and $\mathcal{E}_{\mathrm{mult}}$ both hold, we have $\mathrm{dist}_{\mathrm{bip}}(H[S]) \ge M$.*

**Proof.**
*(1)* By linearity of expectation (no independence across distinct $\vec{r} \in \mathcal{I}$ is needed!) and Proposition 4.5, $\mathbb{E}[F_{\mathrm{bad}}] = \frac{1}{|\mathcal{I}|}\sum_{\vec{r} \in \mathcal{I}} \Pr[\neg \mathrm{GOOD}(\vec{r})] < 10^{-25}$. By Markov's inequality, $\Pr[F_{\mathrm{bad}} \ge \frac{1}{10}] \le 10\,\mathbb{E}[F_{\mathrm{bad}}] < 10^{-24} < \frac{1}{100}$.

*(2)* Suppose $F_{\mathrm{bad}} < \frac{1}{10}$ and $\mathcal{E}_{\mathrm{mult}}$ hold, and assume for contradiction that there exists a 2-coloring $\psi : S \to \{0, 1\}$ with $|E_{\mathrm{viol}}(\psi; H[S])| < M$. For each $j \in \{0, \dots, L\}$ and $r \in [m_j]$, define the directed violated-edge count
$$b_{j, r}(\psi) := \sum_{u \in T \cap V_j} \bigl|\{ w \in N_H(u) \cap R_{j, r} : \psi(w) = \psi(u) \}\bigr|.$$
Summing over $r = 1, \dots, m_j$ and using $\mathcal{E}_{\mathrm{mult}}$ ($N_j(w) < K$ for every $w \in V$):
$$\sum_{r=1}^{m_j} b_{j, r}(\psi) = \sum_{u \in T \cap V_j} \sum_{\substack{w \in N_H(u) \cap S \\ \psi(w) = \psi(u)}} N_j(w) \le K \sum_{u \in S \cap U} \bigl|\{w \in N_H(u) \cap S : \psi(w) = \psi(u)\}\bigr| = 2 K \bigl|E_{\mathrm{viol}}(\psi; H[S])\bigr| < 2 K M.$$
(Each undirected violated edge $\{u, w\} \in E_{\mathrm{viol}}(\psi; H[S])$ is counted at most twice in the double sum over ordered endpoints $(u, w)$ and $(w, u)$, even if $u \in T$ also lies in $R_{j, r}$, since $H$ has no self-loops.) Let
$$A_j(\psi) := \left\{ r \in [m_j] : b_{j, r}(\psi) \ge \frac{4(L+1) K M}{m_j} \right\}.$$
Then $|A_j(\psi)| < \frac{2 K M}{4(L+1) K M / m_j} = \frac{m_j}{2(L+1)}$. Consequently, the fraction of tuples $\vec{r} = (r_L, \dots, r_0) \in \mathcal{I}$ satisfying $r_j \in A_j(\psi)$ for at least one $j \in \{0, \dots, L\}$ is at most
$$\sum_{j=0}^L \frac{|A_j(\psi)|}{m_j} < \sum_{j=0}^L \frac{1}{2(L+1)} = \frac{1}{2}.$$
Because $F_{\mathrm{bad}} < \frac{1}{10} < \frac{1}{2}$, there exists a tuple $\vec{r}^* = (r_L^*, \dots, r_0^*) \in \mathcal{I}$ such that:
- $\mathrm{GOOD}(\vec{r}^*)$ holds (with $R_j^* := R_{j, r_j^*}$), and
- $b_{j, r_j^*}(\psi) < \frac{4(L+1) K M}{m_j}$ for every $j \in \{0, \dots, L\}$.

Set $\chi_j := \psi|_{R_j^*}$ ($0 \le j \le L$), and let $\hat{\chi} : U \to \{0, 1\}$ be the majority-induced global coloring from $\chi = (\chi_L, \dots, \chi_0)$. Let $D := \{u \in T \cap U : \psi(u) \ne \hat{\chi}(u)\}$ be the set of vertices in $T \cap U$ where $\psi$ disagrees with $\hat{\chi}$. Every edge in $E_{\mathrm{viol}}(\hat{\chi}; H[T])$ is either already in $E_{\mathrm{viol}}(\psi; H[T])$ or incident to at least one vertex in $D$, so
$$\bigl|E_{\mathrm{viol}}(\hat{\chi}; H[T])\bigr| \le \bigl|E_{\mathrm{viol}}(\psi; H[T])\bigr| + \sum_{u \in D} \deg_{H[T]}(u).$$
For every $u \in D \cap V_j$, because $\psi(u) \ne \hat{\chi}_j(u)$ and $\hat{\chi}_j(u)$ is opposite to the majority color of $N_H(u) \cap R_j^*$ under $\chi_j = \psi|_{R_j^*}$, the vertex $u$ agrees in color under $\psi$ with at least half of its neighbors in $R_j^*$:
$$\bigl|\{ w \in N_H(u) \cap R_j^* : \psi(w) = \psi(u) \}\bigr| \ge \frac{1}{2}\bigl|N_H(u) \cap R_j^*\bigr|.$$
Since $\mathrm{GOOD}(\vec{r}^*)$ includes $\mathcal{E}_{\mathrm{deg}}$, we have $|N_H(u) \cap R_j^*| \ge \frac{1}{2} q_j \deg_H(u)$ and $\deg_{H[T]}(u) \le 3 p \deg_H(u)$, so **$\deg_H(u)$ cancels identically**:
$$\deg_{H[T]}(u) \le 3 p \deg_H(u) = \frac{12 p}{q_j} \cdot \frac{1}{4} q_j \deg_H(u) \le \frac{12 p}{q_j} \bigl|\{ w \in N_H(u) \cap R_j^* : \psi(w) = \psi(u) \}\bigr|.$$
Summing over all $j \in \{0, \dots, L\}$ and all $u \in D \cap V_j$, and using $m_j \ge \frac{48(L+1)^2 K p}{q_j}$:
$$\sum_{u \in D} \deg_{H[T]}(u) \le \sum_{j=0}^L \frac{12 p}{q_j} \, b_{j, r_j^*}(\psi) < \sum_{j=0}^L \frac{12 p}{q_j} \cdot \frac{4(L+1) K M}{m_j} \le \sum_{j=0}^L \frac{M}{L+1} = M.$$
Therefore, since $|E_{\mathrm{viol}}(\psi; H[T])| \le |E_{\mathrm{viol}}(\psi; H[S])| < M$,
$$\bigl|E_{\mathrm{viol}}(\hat{\chi}; H[T])\bigr| < M + M = 2M.$$
This directly contradicts Proposition 4.5 (which gives $|E_{\mathrm{viol}}(\hat{\chi}; H[T])| \ge 2M$ under $\mathrm{GOOD}(\vec{r}^*)$). Hence $\mathrm{dist}_{\mathrm{bip}}(H[S]) \ge M$. $\square$

---

### Proof of Theorem 1

By Lemmas 5.1 and 5.2 and a union bound, for $n > S_{\mathrm{target}}(\tilde{\varepsilon}) = s(\varepsilon)$,
$$\Pr\Bigl[ \mathrm{dist}_{\mathrm{bip}}\bigl(G[S]\bigr) \ge M \text{ and } |S| \le s(\varepsilon) \Bigr] \ge \Pr\Bigl[ \mathrm{dist}_{\mathrm{bip}}\bigl(H[S]\bigr) \ge M \text{ and } |S| \le s(\varepsilon) \Bigr] \ge 1 - \frac{3}{100} = \frac{97}{100},$$
using $\mathrm{dist}_{\mathrm{bip}}(G[S]) \ge \mathrm{dist}_{\mathrm{bip}}(H[S])$ (as $H[S] = G[S \cap U]$ is an induced subgraph of $G[S]$).

**Exact Monotonic Coupling into $S_{\mathrm{unif}}$.** Because every vertex $v \in V$ belongs to $S$ independently with the identical probability $p_{\mathrm{tot}}$, the distribution of $S$ is invariant under all permutations of $V$. Define a random $s(\varepsilon)$-element subset $S_{\mathrm{unif}} \subseteq V$ coupled to $S$ as follows:
- If $|S| \le s(\varepsilon)$, obtain $S_{\mathrm{unif}}$ by adding $s(\varepsilon) - |S|$ vertices chosen uniformly at random without replacement from $V \setminus S$;
- If $|S| > s(\varepsilon)$, let $S_{\mathrm{unif}}$ be a uniformly random $s(\varepsilon)$-element subset of $S$.

By $\mathrm{Sym}(V)$-invariance of the joint construction, the marginal distribution of $S_{\mathrm{unif}}$ is **strictly uniform** over $\binom{V}{s(\varepsilon)}$. Whenever $|S| \le s(\varepsilon)$, we have $S \subseteq S_{\mathrm{unif}}$, so $G[S]$ is an induced subgraph of $G[S_{\mathrm{unif}}]$. Consequently, the *unnormalized* edge-deletion count satisfies $\mathrm{dist}_{\mathrm{bip}}(G[S_{\mathrm{unif}}]) \ge \mathrm{dist}_{\mathrm{bip}}(G[S])$. (We never claim monotonicity of normalized distance under growing $|S|$; we compare unnormalized edge-deletion counts first and then divide by the fixed denominator $\binom{s(\varepsilon)}{2}$.) Hence with probability at least $\frac{97}{100}$,
$$\mathrm{dist}_{\mathrm{bip}}\bigl(G[S_{\mathrm{unif}}]\bigr) \ge M = \frac{C_1^2 \lambda^6}{160(L+1)^2 \tilde{\varepsilon}}.$$

**Explicit Constant Bounds for $s(\varepsilon)$ and $\delta(\varepsilon)$.** Using $L + 1 < 2\lambda$, $K \le 21\lambda$, and $\lambda \ge 10$:
$$1 + 96(L+1)^3 K < 1 + 96(8\lambda^3)(21\lambda) = 1 + 16128\lambda^4 < 16129\lambda^4,$$
so since $C_1 \lambda^7 / \tilde{\varepsilon} > 10^{20}$,
$$s(\varepsilon) = \left\lceil 2\bigl(1 + 96(L+1)^3 K\bigr) \frac{C_1 \lambda^3}{\tilde{\varepsilon}} \right\rceil \le 32259 C_1 \frac{\lambda^7}{\tilde{\varepsilon}},$$
and hence
$$\binom{s(\varepsilon)}{2} < \frac{1}{2} s(\varepsilon)^2 \le \frac{1}{2}(32259 C_1)^2 \frac{\lambda^{14}}{\tilde{\varepsilon}^2}.$$
Meanwhile, $M = \frac{C_1^2 \lambda^6}{160(L+1)^2 \tilde{\varepsilon}} > \frac{C_1^2 \lambda^4}{640 \tilde{\varepsilon}}$. Taking the ratio ($C_1^2$ cancels identically!):
$$\frac{M}{\binom{s(\varepsilon)}{2}} > \frac{1}{320 \cdot 32259^2} \cdot \frac{\tilde{\varepsilon}}{\lambda^{10}}.$$
- If $\varepsilon \le 2^{-15}$, then $\tilde{\varepsilon} = \varepsilon$ and $\lambda = \ln(1/\varepsilon) < \ln(2/\varepsilon)$, yielding directly $s(\varepsilon) \le 32259 C_1 \varepsilon^{-1} \ln^7(2/\varepsilon)$ and $M / \binom{s(\varepsilon)}{2} > \frac{1}{320 \cdot 32259^2} \varepsilon \ln^{-10}(2/\varepsilon)$.
- If $\varepsilon \in (2^{-15}, 1/2)$, then $\tilde{\varepsilon} = 2^{-15}$ and $\lambda = 15\ln 2$. Since $\varepsilon < 1/2$, we have $\frac{1}{\tilde{\varepsilon}} = 2^{15} < \frac{2^{14}}{\varepsilon}$ and $\ln(2/\varepsilon) > \ln 4 = 2\ln 2$, so $\frac{\lambda}{\ln(2/\varepsilon)} < \frac{15}{2} < 8$. Therefore:
  $$s(\varepsilon) \le 32259 C_1 \frac{\lambda^7}{\tilde{\varepsilon}} < 2^{14} \cdot 8^7 \cdot 32259 C_1 \cdot \frac{\ln^7(2/\varepsilon)}{\varepsilon} = C_s \frac{\ln^7(2/\varepsilon)}{\varepsilon},$$
  and
  $$\frac{M}{\binom{s(\varepsilon)}{2}} > \frac{1}{320 \cdot 32259^2} \cdot \frac{2^{-15}}{(15\ln 2)^{10}} > \frac{1}{320 \cdot 32259^2} \cdot \frac{2^{-14} \varepsilon}{(15/2)^{10} \ln^{10}(2/\varepsilon)} = \frac{1}{320 \cdot 32259^2 \cdot 16 \cdot 15^{10}} \cdot \frac{\varepsilon}{\ln^{10}(2/\varepsilon)} = \delta(\varepsilon).$$

In all cases (including $n \le s(\varepsilon)$), $\Pr\bigl[\mathrm{dist}_{\mathrm{bip}}(G[S_{\mathrm{unif}}]) > \delta(\varepsilon)\binom{s}{2}\bigr] \ge \frac{97}{100}$. This proves Theorem 1. $\square$

---

### Proof of Corollaries 2 and 3

**Proof of Corollary 2.**
*(1) Cloned-vertex model via $N$-blowup limit:* For any integer $N \ge 1$, let $G^{(N)}$ be the $N$-blowup of $G$ on vertex set $V \times [N]$, where $\{(u, a), (v, b)\} \in E(G^{(N)}) \iff \{u, v\} \in E(G)$. For any 2-coloring $f : V \times [N] \to \{0, 1\}$, let $x_v := \frac{1}{N}|\{a \in [N] : f(v, a) = 0\}| \in [0, 1]$. The number of monochromatic edges of $f$ in $G^{(N)}$ is
$$\Phi(x) = N^2 \sum_{\{u, v\} \in E(G)} \bigl(x_u x_v + (1 - x_u)(1 - x_v)\bigr).$$
Because $G$ is simple (no self-loops), $\Phi$ is affine-linear in each coordinate $x_v$ when the other coordinates are fixed, so its minimum over $[0, 1]^V$ is attained at a vertex $x \in \{0, 1\}^V$. Hence $\mathrm{dist}_{\mathrm{bip}}(G^{(N)}) = N^2 \mathrm{dist}_{\mathrm{bip}}(G)$. Since $n \ge 3$,
$$\mathrm{dist}_{\mathrm{bip}}(G^{(N)}) \ge N^2 \varepsilon \binom{n}{2} = \varepsilon \frac{N(n-1)}{Nn - 1} \binom{Nn}{2} > \varepsilon \frac{n-1}{n}\binom{Nn}{2} \ge \frac{2}{3}\varepsilon \binom{Nn}{2}.$$
Set $s := s(\frac{2}{3}\varepsilon)$ and sample $(v_1, a_1), \dots, (v_s, a_s)$ independently and uniformly from $V \times [N]$. Notice two exact facts:
- Because $G$ is simple, $\{(v_i, a_i), (v_j, a_j)\} \in E(G^{(N)}) \iff \{v_i, v_j\} \in E(G)$ (even when $v_i = v_j$), so the graph on $[s]$ induced by $(v_1, a_1), \dots, (v_s, a_s)$ in $G^{(N)}$ is **identically** $G[v_1, \dots, v_s]$ (independent of $a_1, \dots, a_s$ and $N$).
- Conditioned on the event $\mathcal{D}_N$ that the $s$ pairs $(v_1, a_1), \dots, (v_s, a_s)$ are pairwise distinct, the unordered set $W_N := \{(v_1, a_1), \dots, (v_s, a_s)\}$ is uniformly distributed over $\binom{V \times [N]}{s}$.

Let $E := \bigl\{\mathrm{dist}_{\mathrm{bip}}(G[v_1, \dots, v_s]) > \delta(\frac{2}{3}\varepsilon)\binom{s}{2}\bigr\}$. For every $N > s$, $Nn > s$, so Theorem 1 applied to $G^{(N)}$ with parameter $\frac{2}{3}\varepsilon$ gives $\Pr[E \mid \mathcal{D}_N] \ge \frac{97}{100}$. By union bound over $\binom{s}{2}$ pairs, $\Pr[\mathcal{D}_N] \ge 1 - \frac{\binom{s}{2}}{Nn}$. Thus
$$\Pr[E] \ge \Pr[E \mid \mathcal{D}_N]\,\Pr[\mathcal{D}_N] \ge \frac{97}{100}\left(1 - \frac{\binom{s}{2}}{Nn}\right).$$
Letting $N \to \infty$ yields $\Pr[E] \ge \frac{97}{100}$.

*(2) Distinct-vertex set model:* Let $s' := \lceil 4 s(\varepsilon) \ln(100 s(\varepsilon)) \rceil = O(\varepsilon^{-1}\ln^8(2/\varepsilon))$ and $S_{\mathrm{dist}} := \{v_1, \dots, v_{s'}\}$.
- *If $n \le 2 s(\varepsilon)$:* By union bound over $v \in V$, $\Pr[S_{\mathrm{dist}} \ne V] \le n(1 - 1/n)^{s'} \le 2 s(\varepsilon) e^{-s'/(2 s(\varepsilon))} \le 2 s(\varepsilon) e^{-2\ln(100 s(\varepsilon))} = \frac{2}{10000 s(\varepsilon)} < \frac{1}{100}$, so $G[S_{\mathrm{dist}}] = G$ is $\varepsilon$-far from bipartite with probability $> \frac{99}{100}$.
- *If $n > 2 s(\varepsilon)$:* While fewer than $s(\varepsilon)$ distinct vertices have been sampled, each new i.i.d. draw hits an unseen vertex with probability $> 1 - \frac{s(\varepsilon)}{n} > \frac{1}{2}$, so $|S_{\mathrm{dist}}|$ stochastically dominates $\min(s(\varepsilon), \mathrm{Bin}(s', 1/2))$. Since $s' \ge 4 s(\varepsilon)$, Lemma 2.1(1) ($\delta = 1/2$) gives $\Pr[|S_{\mathrm{dist}}| < s(\varepsilon)] \le \Pr[\mathrm{Bin}(s', 1/2) \le \frac{1}{4}s'] \le e^{-s'/16} < \frac{1}{100}$. Conditioned on $|S_{\mathrm{dist}}| = k \ge s(\varepsilon)$, $S_{\mathrm{dist}}$ is a uniformly random $k$-element subset of $V$, which couples monotonically above a uniformly random $s(\varepsilon)$-element subset $S_{\mathrm{unif}} \subseteq S_{\mathrm{dist}}$. Hence with probability $\ge \frac{97}{100} - \frac{1}{100} = \frac{96}{100}$,
  $$\mathrm{dist}_{\mathrm{bip}}\bigl(G[S_{\mathrm{dist}}]\bigr) \ge \mathrm{dist}_{\mathrm{bip}}\bigl(G[S_{\mathrm{unif}}]\bigr) \ge M(\tilde{\varepsilon}) > \frac{M(\tilde{\varepsilon})}{2\binom{s'}{2}}\binom{|S_{\mathrm{dist}}|}{2} = \Omega\bigl(\varepsilon \ln^{-12}(2/\varepsilon)\bigr)\binom{|S_{\mathrm{dist}}|}{2}.$$

**Proof of Corollary 3.** Theorem 1 (and Corollary 2(1)) unconditionally establishes Conjecture `\ref{conj:ak}` of Bogdanov–Li (`arXiv:1011.0531v1`, `main.tex` L118–121) with probability $\ge 97/100 > 9/10$ (matching the $9/10$ soundness threshold used on `main.tex` L445 / §5). Substituting Theorem 1 into Theorem `\ref{thm:main}` of Bogdanov–Li yields the unconditional $O(1/\varepsilon^c)$ ($c < 2$) one-sided adaptive tester for bipartiteness in the dense graph model. $\square$

---

## 6. Verification Summary

The accompanying pure-stdlib exact rational verification script [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/bogdanov-1011.0531-bipartiteness-subgraph/verify.py) (zero `float`, `complex`, `/`, negative `**`/`pow`, or `random`; passes `.venv/bin/python -B -W error -u`) certifies:
1. **Suite 1 (Exact rational verification of the 3-case Asymmetric Talagrand 1-coordinate inequality & constants):** Certifies exact rational bounds $\ln 2 \in (\frac{693}{1000}, \frac{694}{1000})$, $\ln 2 > \frac{2}{3}$, $\ln 3 > \frac{109}{100}$, $\ln(10/3) > 1$, $20\ln 10 > 46$, $e < \frac{11}{4} < 3$, $e^{1/24} < 2$, Corollary 2.4 constants ($\frac{81}{1228800} > \frac{1}{20000}$ and $\frac{9}{7680} > \frac{1}{20000}$), the exact algebraic identity $\frac{(1+x)(1+px)}{1+x+px} = 1 + \frac{px^2}{1+x+px}$, strict midpoint convexity of $\phi$, boundary subcase $p + (1-p)e^{\phi(1)} \le 1/p$, and the exact 1-coordinate inequality over 96 rational $(p, r)$ pairs spanning all three cases via certified Taylor-series interval arithmetic.
2. **Suite 2 (Exact small-$N$ exhaustive verification of Theorem 2.3):** Exhaustively enumerates all $2^N$ states across 84 exact $(N, p, \mathcal{A})$ instances ($N \in \{1, 2, 3, 4\}$, $p \in \{\frac{1}{10}, \frac{1}{20}, \frac{1}{100}\}$, diverse events $\mathcal{A}$), certifying $\mathbb{E}[e^{F_{\mathcal{A}}(x)}] \le 1/\mu_N(\mathcal{A})$ in exact `Fraction` arithmetic.
3. **Suite 3 (Exact numerical certification of all constants & tail margins in Lemmas 3.2, 4.1–4.4, 5.1, and Theorem 1):** Certifies all 8 parameter and tail-probability chains across $\tilde{\varepsilon} = 2^{-k}$ for $k \in \{15, 20, 30, 50, 100, 500, 2000\}$ (including $10 < L+1 < 2\lambda$, $p < 10^{-6}$, $m_j q_j < \frac{1}{20}$, zero-$n$ multiplicity bound, $\Pr[\neg \mathcal{A}] < 1/2$, Janson/Talagrand/Chernoff margins beating $2^{2 q_j n}$ and $2^{3 q_i n}$, and explicit $C_s, c_d$ bounds including the large-$\varepsilon$ bridge $\varepsilon \in (2^{-15}, 1/2)$).
4. **Suite 4 (Exact combinatorial verification of core reduction, $N$-blowup identity, monotonicity & multi-scale graphs):** Exhaustively certifies $\mathrm{dist}_{\mathrm{bip}}(G^{(N)}) = N^2 \mathrm{dist}_{\mathrm{bip}}(G)$ and the Corollary 2(1) density bound for $K_3, C_5, K_{1,2,2}, C_5\text{+pendant}, K_4{-}e\text{+hub}$ ($N=2, 3$), core reduction (Lemma 3.1) on $K_5$ + pendant vertices and $K_{2,4,4}$, 840 exact unnormalized monotonicity checks (plus explicit normalized non-monotonicity on $K_3 \hookrightarrow K_3 \sqcup K_1$), and the exact induced-subgraph distribution of $K_{2,4,4}$ on all $\binom{10}{7}$ subsets.
5. **Suite 5 (Exact verification of Lemma 2.1 Chernoff bounds and Lemma 2.2 Janson lower-tail inequality):** Exhaustively computes exact binomial tail probabilities (45 exact Chernoff checks across $n \in \{10, 20, 40\}$) and exact $2^n$-state induced edge-count distributions on $K_5$, $W_6$, Hub+Star, and $K_{2,3,3}$ (36 exact Janson lower-tail checks).
