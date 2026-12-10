# Asymptotic $O(\sqrt{k})$ Sharpening of the Real-Valued OSSS Inequality, Exact Constant-$1$ and Low-Degree Regimes, and Improved Lower Bounds

**Target:** `targets/odonnell-cs0508071-osss-real-efron-stein`  
**Status Label:** Written proof, internally audited (blind Pro audit `audit-120` Pass 1 PASS in `AUDIT.md`; independent Gate 1 exact verifier `check-80` PASS in `notes/check-80-verify.py`; Gate 5 coordinator-verified; not externally peer reviewed).

## 1. Problem Statement, Verbatim Primary Source, and Scope Boundary

This document addresses the open question posed by Ryan O'Donnell, Michael Saks, Oded Schramm, and Rocco A. Servedio in *"Every Decision Tree Has an Influential Variable"*, **46th Annual IEEE Symposium on Foundations of Computer Science (FOCS 2005)**, pp. 31–39 (`DOI:10.1109/SFCS.2005.34`; `arXiv:cs/0508071v1`, source file `osss-focs.tex`).

### Verbatim Primary-Source Statements

- **Corollary 3.4 (`osss-focs.tex`, §3.4 `\label{cor:real}`, L916–927):**
  > "Let $f : \Omega \to (\mathbb{R}, \rho_2)$ be a function mapping an $n$-wise product probability space into the real line with semimetric $\rho_2(z,z') = (z-z')^2/2$, and let $\mathcal{T}$ be an RDT computing $f$. Let $k$ be the length of the longest path in any DDT in $\mathcal{T}$'s support. Then
  > $$\operatorname{Var}[f] \leq k\;\sum_{i=1}^n \delta_i(\mathcal{T})\;\operatorname{Inf}^{\rho_2}_i(f),$$
  > and $f$ has a coordinate with $\rho_2$-influence at least $\operatorname{Var}[f]/k^2$ (since $\sum_{i=1}^n \delta_i(\mathcal{T})\le k$)."

- **§3.5 (`osss-focs.tex`, L1030–1043, Figure 1 L1046–1067):**
  > "Finally, we discuss the necessity of the factor $k$ in Corollary~\ref{cor:real}. Indeed, as far as we know, it may be possible to replace the factor $k$ by an absolute constant. However we *can* show that the factor $k$ cannot be replaced by $1$. The $\{-1,1\}^3 \to (\mathbb{R}, \rho_2)$ example shown in Figure 1 demonstrates that a constant slightly greater than 1 is necessary. Except for optimizing the leaf labels in this particular tree, this is the worst example we know."
  *(Figure 1 yields $\operatorname{Var}[f] = 3/2$ vs. $\sum_{i=1}^3 \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f) = 23/16$, ratio $24/23 \approx 1.04348$.)*

- **§4 *Questions for Future Work* (`osss-focs.tex`, L1092–1095):**
  > "Can our inequality in the real-valued, $\rho_2$ case --- Corollary~\ref{cor:real} --- be sharpened? If the factor $k$ could be replaced by a universal constant, this would be a very strong variant of the Efron-Stein inequality."

### Summary of Results and Explicit Scope Boundary

We unconditionally settle the first question of §4 L1092–1093 in the **affirmative** across all finite $n$-wise product probability spaces $\Omega$, all real-valued functions $f : \Omega \to \mathbb{R}$, and all zero-error randomized decision trees $\mathcal{T}$ computing $f$:

1. **Theorem 1 & Corollary 1 (Asymptotic $O(\sqrt{k})$ and $O(\min(\Delta(\mathcal{T}), k\,\delta_{\max}(\mathcal{T})))$ Sharpening):**
   - For $k \in \{1, 2\}$, $\operatorname{Var}[f] \le \sum_{i=1}^n \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f)$ with exact constant $1$ (showing $k = 3$ is the exact minimal depth at which constant $1$ fails).
   - For every depth $k \ge 2$,
     $$\operatorname{Var}[f] \le 6\sqrt{k - 1}\sum_{i=1}^n \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f),$$
     and, independently of worst-case depth $k$ (for all $k \ge 1$),
     $$\operatorname{Var}[f] \le 8\min\!\big(\Delta(\mathcal{T}),\; k\,\delta_{\max}(\mathcal{T})\big)\sum_{i=1}^n \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f),$$
     where $\Delta(\mathcal{T}) = \sum_{i=1}^n \delta_i(\mathcal{T})$ and $\delta_{\max}(\mathcal{T}) = \max_{i \in [n]} \delta_i(\mathcal{T})$.
   - Consequently, for every $k \ge 2$,
     $$\max_{i \in [n]} \operatorname{Inf}_i^{\rho_2}(f) \ge \max\!\left(\frac{\operatorname{Var}[f]}{6\sqrt{k - 1}\,\Delta(\mathcal{T})},\; \frac{\operatorname{Var}[f]}{8\,\Delta(\mathcal{T})^2}\right) \ge \frac{\operatorname{Var}[f]}{6 k \sqrt{k - 1}},$$
     asymptotically improving OSSS Corollary 3.4's $\operatorname{Var}[f]/k^2$ lower bound by $\Omega(\sqrt{k})$ (and yielding universal constant $8$ whenever $k\,\Delta(\mathcal{T}) \le n$ for transitive functions).

2. **Theorem 2 (Exact Constant-$1$ and $O_d(1)$ Universal Regimes):**
   - **Co-ordered DDTs (Theorem 2(a)):** Every pair of co-ordered DDTs $(T_g, T_h)$ computing $g, h : \Omega \to \mathbb{R}$ satisfies $(\operatorname{Cov}[g, h])^2 \le (\sum_i \delta_i(T_g)\operatorname{Inf}_i^{\rho_2}(h))(\sum_i \delta_i(T_h)\operatorname{Inf}_i^{\rho_2}(g))$; in particular, every ordered DDT satisfies $\operatorname{Var}[f] \le \sum_i \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f)$ with constant $1$, strictly generalizing OSSS's separated trees (§3.5).
   - **2-stage non-adaptive selector trees and depth-$2$ DDTs (Theorem 2(b)):** Exact constant $1$.
   - **Fixed Efron–Stein degree $d$ (Theorem 2(c)):** Every $f : \Omega \to \mathbb{R}$ of Efron–Stein degree $\le d$ and every RDT $\mathcal{T}$ computing $f$ satisfies $\operatorname{Var}[f] \le \big(\sum_{r=1}^d (r-1)!\big)\sum_i \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f)$ (in particular, constant $2$ for all degree-$2$ functions, covering OSSS Figure 1).
   - **Pairwise root reduction and 2-branch barrier (Theorem 2(d)):** Every 2-branch uniform-root DDT with separated (or ordered) subtrees has ratio $\le 2$; more generally, any universal constant $C \ge 1$ in the pairwise inequality $\operatorname{Var}[g] + \operatorname{Var}[h] \le C(\operatorname{Var}[g-h] + S(T_g, h) + S(T_h, g))$ implies $\operatorname{Var}[f] \le C \sum_i \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f)$ for all $(\Omega, f, \mathcal{T})$.

3. **Theorem 3 (Improved Explicit Lower Bounds and Projection Barrier):**
   - **Forward-vs-Reverse OR-stopping witnesses (Theorem 3(a)):** Explicit integer-labeled DDTs achieve ratio $> \frac{117}{100} = 1.17$ on uniform $\{-1,1\}^9$, $> \frac{1177}{1000} = 1.177$ on uniform $\{-1,1\}^{13}$, $> \frac{1132}{1000} = 1.132$ on biased $\{0,1\}^4$, and $> \frac{1184}{1000} = 1.184$ on biased $\{0,1\}^{41}$—substantially improving OSSS's worst-known lower bound $24/23 \approx 1.04348$ (and its exact leaf-label optimum $\approx 1.04881$).
   - **Disproof of the unconstrained two-function projection inequality (Theorem 3(b)):** Even for the read-once OR-tree $T_k$ on uniform $\{-1,1\}^k$, the unconstrained strengthening $\operatorname{Var}[\mathbb{E}[h \mid \mathcal{L}(T_k)]] \le C\sum_{i=1}^k \delta_i(T_k)\operatorname{Inf}_i^{\rho_2}(h)$ (equivalently $(\operatorname{Cov}[g, h])^2 \le C\operatorname{Var}[g]\sum_i \delta_i(T_k)\operatorname{Inf}_i^{\rho_2}(h)$ for $g \in \mathcal{V}_{T_k}$ and arbitrary $h$) fails with ratio strictly exceeding $k/4$ for every $k \ge 1$.

> **Explicit Scope Boundary:** While Theorems 1–3 unconditionally sharpen OSSS Corollary 3.4 from $k$ to $6\sqrt{k-1}$ (and $8\min(\Delta(\mathcal{T}), k\,\delta_{\max}(\mathcal{T}))$) and sharpen the maximal $\rho_2$-influence bound from $\operatorname{Var}[f]/k^2$ to $\operatorname{Var}[f]/(6k\sqrt{k-1})$, **whether the factor $6\sqrt{k-1}$ can be further replaced by a universal constant $C = O(1)$ independent of $k$ (the second sentence of `osss-focs.tex` §4 L1093–1095) remains OPEN and is NOT claimed here.**

---

## 2. Notation, Definitions, and Self-Contained Preliminaries

Following OSSS §3.1 (`osss-focs.tex` L630–682), let $\Omega = (\mathcal{X}, \mu)$ be a finite $n$-wise product probability space, where $\mathcal{X} = \mathcal{X}_1 \times \cdots \times \mathcal{X}_n$ is a finite product set and $\mu = \mu_1 \times \cdots \times \mu_n$ is a product probability measure. Write $[n] := \{1, \dots, n\}$. For any subset $I \subseteq [n]$, write $\Omega_I := (\prod_{i \in I} \mathcal{X}_i, \prod_{i \in I} \mu_i)$, $x_I := (x_i)_{i \in I}$, and $x_{-i} := x_{[n] \setminus \{i\}}$. When $I = \emptyset$, $\Omega_\emptyset$ is the one-point probability space.

- **Decision trees:** A *deterministic decision tree* (DDT) $T$ computing $f : \mathcal{X} \to Z$ is a finite rooted directed tree in which each internal node $v$ is labeled by a coordinate $i_v \in [n]$, its outgoing arcs are in bijection with $\mathcal{X}_{i_v}$, each leaf $\ell$ is labeled by an output value $f(\ell) \in Z$, and coordinate labels along every root-to-leaf path are pairwise distinct. Let $Q_T(x) \subseteq [n]$ be the set of coordinates queried by $T$ on input $x \in \mathcal{X}$, let $E_i(T, x) := \mathbf{1}\{i \in Q_T(x)\}$ be the indicator that $T$ queries coordinate $i$ on $x$, and let $k_T := \max_{x \in \mathcal{X}} |Q_T(x)|$ be the *depth* (longest root-to-leaf path length) of $T$. The *revealment* (query probability) of coordinate $i$ is
  $$\delta_i(T) := \Pr_{x \sim \mu}[i \in Q_T(x)] = \mathbb{E}_{x \sim \mu}[E_i(T, x)],$$
  and the expected query cost is $\Delta(T) := \sum_{i=1}^n \delta_i(T) = \mathbb{E}[|Q_T(x)|] \le k_T$.
  A *(zero-error) randomized decision tree* (RDT) $\mathcal{T}$ computing $f$ is a probability distribution over DDTs $T$, each computing $f$; its depth is $k := \sup_{T \in \operatorname{supp}(\mathcal{T})} k_T$ (assumed finite when $k$ appears), its revealments are $\delta_i(\mathcal{T}) := \mathbb{E}_{T \sim \mathcal{T}}[\delta_i(T)]$, its expected cost is $\Delta(\mathcal{T}) := \sum_{i=1}^n \delta_i(\mathcal{T}) = \mathbb{E}_{T \sim \mathcal{T}}[\Delta(T)] \le k$, and its maximum revealment is $\delta_{\max}(\mathcal{T}) := \max_{i \in [n]} \delta_i(\mathcal{T})$. Let $\mathcal{V}_T \subseteq L^2(\Omega)$ denote the linear subspace of functions $f : \mathcal{X} \to \mathbb{R}$ that are constant on every leaf cylinder of $T$ (i.e., computable by some leaf-labeling of $T$).

- **Influences and variance:** Let $\Omega^{(i)}$ denote the distribution on pairs $(x, x^{(i)}) \in \mathcal{X} \times \mathcal{X}$ obtained by drawing $x \sim \mu$ and independently rerandomizing $x_i$ from $\mu_i$ to obtain $x^{(i)}$ (with $x^{(i)}_j = x_j$ for all $j \ne i$). For $\rho_1(z, z') := |z - z'|$ and $\rho_2(z, z') := \frac{1}{2}(z - z')^2$ on $\mathbb{R}$, the coordinate influences of $f : \Omega \to \mathbb{R}$ are
  $$\operatorname{Inf}_i^{\rho_1}(f) := \mathbb{E}_{(x, x^{(i)}) \sim \Omega^{(i)}}\big[|f(x) - f(x^{(i)})|\big], \qquad \operatorname{Inf}_i^{\rho_2}(f) := \mathbb{E}_{(x, x^{(i)}) \sim \Omega^{(i)}}\!\left[\frac{(f(x) - f(x^{(i)}))^2}{2}\right].$$
  Equivalently, $\operatorname{Inf}_i^{\rho_2}(f) = \mathbb{E}_{x_{-i}}[\operatorname{Var}_{x_i}[f(x) \mid x_{-i}]] = \mathbb{E}[(D_i f)^2]$, where $D_i f(x) := f(x) - \mathbb{E}_{x_i' \sim \mu_i}[f(x_{-i}, x_i')]$. Likewise, $\operatorname{Dev}^{\rho_2}[f] = \mathbb{E}_{x, y \sim \mu}[\frac{1}{2}(f(x) - f(y))^2] = \operatorname{Var}[f]$. For any DDT (or RDT) $T$ and any $g : \Omega \to \mathbb{R}$, we abbreviate the revealment-weighted $\rho_2$-influence sum by
  $$S(T, g) := \sum_{i=1}^n \delta_i(T)\,\operatorname{Inf}_i^{\rho_2}(g), \qquad R(T, f) := S(T, f).$$

We collect four short, self-contained lemmas used throughout the paper.

---

### Lemma 2.1 (Efron–Stein ANOVA Decomposition and Inequality)

Let $\Omega = (\prod_{i=1}^n \mathcal{X}_i, \prod_{i=1}^n \mu_i)$ be a finite product probability space. Every $f : \Omega \to \mathbb{R}$ admits a unique orthogonal decomposition $f = \sum_{S \subseteq [n]} f^{=S}$ in $L^2(\Omega)$ such that each $f^{=S}$ depends only on $x_S$ and satisfies $\mathbb{E}_{x_i}[f^{=S}(x) \mid x_{-i}] = 0$ whenever $i \in S$. Writing $W_S(f) := \|f^{=S}\|_2^2 = \mathbb{E}[(f^{=S})^2]$ and $W_r(f) := \sum_{|S|=r} W_S(f)$, we have:
$$\operatorname{Var}[f] = \sum_{\emptyset \ne S \subseteq [n]} W_S(f), \qquad \operatorname{Inf}_i^{\rho_2}(f) = \sum_{S \ni i} W_S(f), \qquad \operatorname{Var}[f] \le \sum_{i=1}^n \operatorname{Inf}_i^{\rho_2}(f).$$

**Proof.** For each $i \in [n]$, let $E_i^{\mathrm{avg}} f(x) := \mathbb{E}_{x_i' \sim \mu_i}[f(x_{-i}, x_i')]$ and $D_i := I - E_i^{\mathrm{avg}}$. Because $\mu$ is a product measure, the orthogonal projections $\{E_i^{\mathrm{avg}}, D_i\}_{i=1}^n$ commute pairwise and satisfy $E_i^{\mathrm{avg}} D_i = 0$ and $E_i^{\mathrm{avg}} + D_i = I$. Expanding $I = \prod_{i=1}^n (E_i^{\mathrm{avg}} + D_i)$ gives $f = \sum_{S \subseteq [n]} f^{=S}$ where $f^{=S} := (\prod_{i \in S} D_i)(\prod_{j \notin S} E_j^{\mathrm{avg}}) f$. If $S \ne S'$, pick $i \in S \triangle S'$; then $E_i^{\mathrm{avg}} D_i = 0$ forces $\langle f^{=S}, f^{=S'} \rangle = 0$. Since $f^{=\emptyset} = \mathbb{E}[f]$, $\operatorname{Var}[f] = \|f - f^{=\emptyset}\|_2^2 = \sum_{S \ne \emptyset} W_S(f)$. Since $D_i f = \sum_{S \ni i} f^{=S}$, orthogonality yields $\operatorname{Inf}_i^{\rho_2}(f) = \|D_i f\|_2^2 = \sum_{S \ni i} W_S(f)$. Summing over $i \in [n]$ gives $\sum_{i=1}^n \operatorname{Inf}_i^{\rho_2}(f) = \sum_{S \ne \emptyset} |S|\, W_S(f) \ge \sum_{S \ne \emptyset} W_S(f) = \operatorname{Var}[f]$. Uniqueness follows immediately from orthogonality: any decomposition with the stated properties satisfies $D_i(\cdot)$ preserving $S \ni i$ and killing $S \not\ni i$, forcing the $S$-component to equal $(\prod_{i \in S} D_i)(\prod_{j \notin S} E_j^{\mathrm{avg}}) f$. $\square$

---

### Lemma 2.2 ($L^1$-Covariance OSSS Inequality; OSSS §3.3 Eq. `(e:alt)`)

Let $S : \Omega \to [-1, 1]$ be computed by a DDT $T$, and let $G : \Omega \to \mathbb{R}$ be arbitrary. Then
$$\bigl|\operatorname{Cov}[S, G]\bigr| \le \sum_{i=1}^n \delta_i(T)\,\operatorname{Inf}_i^{\rho_1}(G),$$
where $\operatorname{Cov}[S, G] = \mathbb{E}[S(x)G(x)] - \mathbb{E}[S(x)]\mathbb{E}[G(x)]$.

**Proof.** Draw $x, y \sim \mu$ independently. Let $i_1, \dots, i_s$ be the sequence of coordinates queried by $T$ on $x$ (with $s = |Q_T(x)| \le k_T$), and set $i_t := \emptyset$ for $t > s$. For $0 \le t \le s$, let $J[t] := \{i_r : t < r \le s\}$, and define the hybrid input $u[t] \in \mathcal{X}$ agreeing with $x$ on $J[t]$ and with $y$ on $[n] \setminus J[t]$; set $u[t] := y$ for $t > s$.
Since $u[0]$ agrees with $x$ on $Q_T(x)$, we have $S(u[0]) = S(x)$. Moreover, conditioned on the leaf $\ell$ reached by $T$ on $x$, $x_{Q(\ell)}$ is fixed by $\ell$ while $y_{[n] \setminus Q(\ell)}$ has the exact product distribution $\mu_{[n] \setminus Q(\ell)}$, so $u[0]$ has marginal distribution $\mu$. Hence $\mathbb{E}[S(x) G(u[0])] = \mathbb{E}[S(u[0]) G(u[0])] = \mathbb{E}[S(x) G(x)]$. Since $u[s] = y$ is independent of $x$, $\mathbb{E}[S(x) G(u[s])] = \mathbb{E}[S(x)] \mathbb{E}[G(y)]$. Therefore, using $|S(x)| \le 1$ and the triangle inequality:
$$\bigl|\operatorname{Cov}[S, G]\bigr| = \bigl|\mathbb{E}\big[S(x)\big(G(u[0]) - G(u[s])\big)\big]\bigr| \le \mathbb{E}\big[|G(u[0]) - G(u[s])|\big] \le \sum_{t=1}^{k_T} \sum_{i=1}^n \mathbb{E}\big[|G(u[t-1]) - G(u[t])|\,\mathbf{1}_{\{i_t = i\}}\big].$$
Let $X_{t-1} := (x_{i_1}, \dots, x_{i_{(t-1) \wedge s}})$ be the query transcript before step $t$. Clearly $X_{t-1}$ determines $i_t$. By induction on $t$, conditional on $X_{t-1}$, the variables $y$ and $(x_j : j \notin \{i_1, \dots, i_{(t-1) \wedge s}\})$ are mutually independent with their original product marginals. On the event $\{i_t = i\}$, the remaining subtree $T_{X_{t-1}}$ depends only on $(x_j : j \notin \{i_1, \dots, i_{t-1}\})$, $u[t-1]$ takes $x_i$ in coordinate $i$ and $u[t]$ takes $y_i$ in coordinate $i$, and both share the same coordinates outside $i$ distributed as $\mu_{-i}$ (since replacing unqueried coordinates of $x$ outside $\{i_1, \dots, i_{t-1}\}$ by $y$ preserves the product measure $\mu_{-i}$). Thus conditional on $X_{t-1}$ with $i_t = i$, $(u[t-1], u[t])$ has distribution $\Omega^{(i)}$, giving
$$\mathbb{E}\big[|G(u[t-1]) - G(u[t])|\,\mathbf{1}_{\{i_t = i\}}\big] = \Pr[i_t = i]\,\operatorname{Inf}_i^{\rho_1}(G).$$
Summing over $t = 1, \dots, k_T$ and using $\sum_{t=1}^{k_T} \Pr[i_t = i] = \delta_i(T)$ completes the proof. $\square$

---

### Lemma 2.3 (Query-Event Invariance and Coordinate-Difference Support)

Let $T$ be a DDT computing $f : \Omega \to \mathbb{R}$, and let $i \in [n]$. For every pair $(x, x^{(i)}) \in \mathcal{X} \times \mathcal{X}$ differing in at most coordinate $i$:
1. $E_i(T, x) = E_i(T, x^{(i)})$ (the event that $T$ queries coordinate $i$ does not depend on $x_i$); and
2. $f(x) - f(x^{(i)}) = E_i(T, x)\bigl(f(x) - f(x^{(i)})\bigr)$.

**Proof.** Trace $T$ simultaneously on $x$ and $x^{(i)}$ starting at the root. Because $x_j = x^{(i)}_j$ for every $j \ne i$, the two executions follow the exact same sequence of nodes and arcs until either (a) both reach the same internal node labeled $i$, in which case $E_i(T, x) = E_i(T, x^{(i)}) = 1$, or (b) both reach the exact same leaf without ever encountering a node labeled $i$, in which case $E_i(T, x) = E_i(T, x^{(i)}) = 0$ and $f(x) = f(x^{(i)})$. Both claims follow immediately. $\square$

---

### Lemma 2.4 (Signed-Square Centering and Pointwise Inequalities)

Define $h : \mathbb{R} \to \mathbb{R}$ and $s : \mathbb{R} \to \{-1, 0, 1\}$ by
$$h(z) := z |z|, \qquad s(z) := \begin{cases} 1 & \text{if } z > 0, \\ 0 & \text{if } z = 0, \\ -1 & \text{if } z < 0. \end{cases}$$
Then:
1. For every real-valued random variable $X$ on a finite probability space, there exists a unique $m^* \in \mathbb{R}$ such that $\mathbb{E}[h(X - m^*)] = 0$.
2. For all $z \in \mathbb{R}$, $s(z)\,h(z) = z^2$.
3. For all $a, b \in \mathbb{R}$, $\bigl(s(b) - s(a)\bigr)\,h(b) \le 2(a - b)^2$.
4. For all $a, b \in \mathbb{R}$, $|h(a) - h(b)| \le |a - b|\bigl(|a| + |b|\bigr)$.

**Proof.**
1. The function $h(t) = t|t|$ is continuous and strictly increasing on $\mathbb{R}$ with $\lim_{t \to \pm\infty} h(t) = \pm\infty$. Hence $\Phi(m) := \mathbb{E}[h(X - m)]$ is continuous and strictly decreasing on $\mathbb{R}$ with $\lim_{m \to -\infty} \Phi(m) = +\infty$ and $\lim_{m \to +\infty} \Phi(m) = -\infty$. By the Intermediate Value Theorem and strict monotonicity, $\Phi$ has a unique zero $m^* \in \mathbb{R}$.
2. Direct check for $z > 0$ ($1 \cdot z^2$), $z = 0$ ($0 \cdot 0$), and $z < 0$ ($(-1)\cdot(-z^2)$).
3. If $b = 0$, the LHS is $0 \le 2a^2$. Because $(a, b) \mapsto (-a, -b)$ leaves both sides invariant ($s(-z) = -s(z)$ and $h(-z) = -h(z)$), assume $b > 0$, so $s(b) = 1$ and $h(b) = b^2$:
   - If $a > 0$: $s(b) - s(a) = 0$, LHS $= 0 \le 2(a - b)^2$.
   - If $a = 0$: $s(b) - s(a) = 1$, LHS $= b^2 \le 2b^2 = 2(a - b)^2$.
   - If $a < 0$: $s(b) - s(a) = 2$ and $b - a = b + |a| > b > 0$, so LHS $= 2b^2 < 2(b - a)^2 = 2(a - b)^2$.
4. If $a$ and $b$ have the same sign (or either is $0$), $|h(a) - h(b)| = |a^2 - b^2| = |a - b|(|a| + |b|)$. If $a$ and $b$ have strictly opposite signs, $|h(a) - h(b)| = a^2 + b^2 < (|a| + |b|)^2 = |a - b|(|a| + |b|)$. $\square$

---

## 3. Theorem 1 & Corollary 1: Asymptotic $O(\sqrt{k})$ and $O(\min(\Delta(\mathcal{T}), k\,\delta_{\max}(\mathcal{T})))$ Sharpening

### Theorem 1 (Sharpened Real-Valued OSSS Inequality)

Let $\Omega = (\prod_{i=1}^n \mathcal{X}_i, \prod_{i=1}^n \mu_i)$ be any finite $n$-wise product probability space, let $f : \Omega \to \mathbb{R}$, and let $\mathcal{T}$ be any zero-error RDT computing $f$ whose support consists of DDTs of depth at most $k$. Then:

- **(a) Exact small-depth bound ($k \le 2$):** If $k \in \{0, 1, 2\}$, then
  $$\operatorname{Var}[f] \le \sum_{i=1}^n \delta_i(\mathcal{T})\,\operatorname{Inf}_i^{\rho_2}(f).$$
- **(b) Asymptotic $O(\sqrt{k})$ bound ($k \ge 2$):** For every $k \ge 2$,
  $$\operatorname{Var}[f] \le 6\sqrt{k - 1}\sum_{i=1}^n \delta_i(\mathcal{T})\,\operatorname{Inf}_i^{\rho_2}(f).$$
- **(c) Depth-free expected-query and max-revealment bounds ($k \ge 1$):**
  $$\operatorname{Var}[f] \le 8\,\Delta(\mathcal{T})\sum_{i=1}^n \delta_i(\mathcal{T})\,\operatorname{Inf}_i^{\rho_2}(f), \qquad \operatorname{Var}[f] \le 8 k\,\delta_{\max}(\mathcal{T})\sum_{i=1}^n \delta_i(\mathcal{T})\,\operatorname{Inf}_i^{\rho_2}(f).$$
  *(Note: the $8\,\Delta(\mathcal{T})$ bound holds for every RDT $\mathcal{T}$ with finite $\Delta(\mathcal{T})$ without requiring any worst-case depth bound $k$.)*

### Corollary 1 (Sharpened Maximal $\rho_2$-Influence Bound)

Under the hypotheses of Theorem 1:
1. For every $k \ge 2$, there exists a coordinate $i \in [n]$ with
   $$\operatorname{Inf}_i^{\rho_2}(f) \ge \max\!\left(\frac{\operatorname{Var}[f]}{6\sqrt{k - 1}\,\Delta(\mathcal{T})},\; \frac{\operatorname{Var}[f]}{8\,\Delta(\mathcal{T})^2}\right) \ge \frac{\operatorname{Var}[f]}{6 k \sqrt{k - 1}}.$$
2. If $\Omega = (\mathcal{X}_0^n, \mu_0^n)$, $f$ is transitive (invariant under a transitive permutation group acting on $[n]$), and $\mathcal{T}$ is a depth-$k$ RDT computing $f$ (with $k \ge 2$ and $\Delta(\mathcal{T}) > 0$ for the second display), symmetrizing $\mathcal{T}$ preserves $R(\mathcal{T}_{\mathrm{sym}}, f) = R(\mathcal{T}, f)$ and yields $\delta_{\max}(\mathcal{T}_{\mathrm{sym}}) = \Delta(\mathcal{T})/n$, whence
   $$\operatorname{Var}[f] \le \frac{8 k\,\Delta(\mathcal{T})}{n}\sum_{i=1}^n \delta_i(\mathcal{T})\,\operatorname{Inf}_i^{\rho_2}(f), \qquad \max_{i \in [n]}\operatorname{Inf}_i^{\rho_2}(f) \ge \frac{\operatorname{Var}[f]}{\Delta(\mathcal{T})\cdot\min\!\big(6\sqrt{k-1},\, 8\Delta(\mathcal{T}),\, 8k\Delta(\mathcal{T})/n\big)}.$$
   In particular, whenever $k\,\Delta(\mathcal{T}) \le n$, the OSSS $\rho_2$-inequality holds with universal constant $8$.

---

### Proof of Theorem 1

**Proof of Part (a).** By linearity of $\delta_i(\mathcal{T}) = \mathbb{E}_{T \sim \mathcal{T}}[\delta_i(T)]$, it suffices to prove the inequality for every DDT $T$ of depth $k_T \le 2$ computing $f$. If $k_T = 0$, $f$ is constant and $0 \le 0$. If $k_T = 1$, $T$ queries a single coordinate $i_1$ with $\delta_{i_1}(T) = 1$, and $f$ depends only on $x_{i_1}$, so $\operatorname{Var}[f] = \operatorname{Inf}_{i_1}^{\rho_2}(f) = R(T, f)$. If $k_T = 2$, every child subtree of the root queries at most one variable, so $T$ is a 2-stage non-adaptive selector tree and Part (a) follows from Theorem 2(b) proved in Section 4. $\square$

**Proof of Part (b).** By linearity of $R(\mathcal{T}, f) = \mathbb{E}_{T \sim \mathcal{T}}[R(T, f)]$, it suffices to prove that for every integer $k \ge 2$ and every DDT $T$ of depth $k_T \le k$ computing $f$,
$$\operatorname{Var}[f] \le 6\sqrt{k - 1}\,R(T, f).$$
If $k_T = 0$, $f$ is constant and both sides vanish. If $k_T = 1$, Part (a) gives $\operatorname{Var}[f] = R(T, f) \le 6\sqrt{k - 1}\,R(T, f)$ since $6\sqrt{k - 1} \ge 6 > 1$. Assume therefore that $2 \le k_T \le k$.

**Step 1 (Heavy/light coordinate split).** Set the threshold
$$\tau := \frac{2}{3\sqrt{k - 1}} \in \left(0, \frac{2}{3}\right],$$
and partition $[n] = H \sqcup L$ into *heavy* and *light* coordinates:
$$H := \bigl\{i \in [n] : \delta_i(T) \ge \tau\bigr\}, \qquad L := \bigl\{i \in [n] : \delta_i(T) < \tau\bigr\}.$$
Write $R_H := \sum_{i \in H} \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f)$ and $R_L := \sum_{i \in L} \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f)$, so $R(T, f) = R_H + R_L$. Since $k_T \ge 2$, the root coordinate $i_{\mathrm{root}}$ of $T$ satisfies $\delta_{i_{\mathrm{root}}}(T) = 1 > \frac{2}{3} \ge \tau$, hence $i_{\mathrm{root}} \in H$. Consequently, every root-to-leaf path in $T$ queries $i_{\mathrm{root}} \in H$ and therefore queries **at most $k_T - 1 \le k - 1$** coordinates from $L$. That is,
$$\sum_{i \in L} E_i(T, x) \le k - 1 \qquad \text{for every } x \in \mathcal{X}. \tag{1}$$

If $L = \emptyset$, then $\delta_i(T) \ge \tau$ for all $i \in [n]$, so Lemma 2.1 (Efron–Stein) directly yields
$$\operatorname{Var}[f] \le \sum_{i=1}^n \operatorname{Inf}_i^{\rho_2}(f) \le \frac{1}{\tau}\sum_{i=1}^n \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f) = \frac{3}{2}\sqrt{k - 1}\,R(T, f) \le 6\sqrt{k - 1}\,R(T, f).$$
Assume henceforth that $L \ne \emptyset$.

**Step 2 (Marginalization over $H$ and signed-square centering).** Define $g_0 : \Omega_L \to \mathbb{R}$ by averaging $f$ over the heavy coordinates:
$$g_0(x_L) := \mathbb{E}_{x_H \sim \mu_H}\big[f(x_H, x_L)\big].$$
By Lemma 2.4(1), there exists a unique shift $m^* \in \mathbb{R}$ such that $\mathbb{E}_{x_L \sim \mu_L}[h(g_0(x_L) - m^*)] = 0$, where $h(z) = z|z|$. Replace $f$ by $\tilde{f} := f - m^*$ and set $g := g_0 - m^*$; note that $g(x_L) = \mathbb{E}_{x_H}[\tilde{f}(x_H, x_L)]$, $\mathbb{E}_{x_L}[h(g(x_L))] = 0$, and translating $f$ by $m^*$ leaves $\operatorname{Var}[f]$, $\operatorname{Inf}_i^{\rho_2}(f)$, and $R(T, f)$ unchanged. To lighten notation, write $f$ for $\tilde{f}$ below.

Set
$$V := \mathbb{E}_{x_L \sim \mu_L}\big[g(x_L)^2\big], \qquad \epsilon_1 := \mathbb{E}_{x \sim \mu}\big[\big(f(x_H, x_L) - g(x_L)\big)^2\big].$$
By the Law of Total Variance (conditioning on $x_L$),
$$\operatorname{Var}[f] = \operatorname{Var}_{x_L}[g(x_L)] + \mathbb{E}_{x_L}\big[\operatorname{Var}_{x_H}[f(x_H, x_L) \mid x_L]\big] = \operatorname{Var}_{x_L}[g(x_L)] + \epsilon_1 \le V + \epsilon_1. \tag{2}$$

**Step 3 (Efron–Stein bound on $\epsilon_1$).** For each fixed $x_L \in \mathcal{X}_L$, applying Lemma 2.1 (Efron–Stein) to the function $x_H \mapsto f(x_H, x_L)$ on $\Omega_H$ gives
$$\operatorname{Var}_{x_H}[f(x_H, x_L) \mid x_L] \le \sum_{i \in H} \mathbb{E}_{x_H}\big[\operatorname{Var}_{x_i}[f(x_H, x_L) \mid x_{H \setminus \{i\}}, x_L]\big].$$
Taking expectation over $x_L \sim \mu_L$ and using $\delta_i(T) \ge \tau$ for all $i \in H$ gives
$$\epsilon_1 \le \sum_{i \in H} \operatorname{Inf}_i^{\rho_2}(f) \le \frac{1}{\tau}\sum_{i \in H} \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f) = \frac{R_H}{\tau}. \tag{3}$$

**Step 4 (Restricted trees $T_{x_H}$ and averaged $L^1$-covariance OSSS on $\Omega_L$).** For each fixed $x_H \in \mathcal{X}_H$, define the restricted DDT $T_{x_H}$ on $\Omega_L$ by contracting every internal node of $T$ labeled by a coordinate $i \in H$ onto the unique child corresponding to $(x_H)_i$. Every remaining internal node of $T_{x_H}$ queries a coordinate in $L$ with distinct labels along every path, and for every $x_L \in \mathcal{X}_L$:
1. $T_{x_H}$ reaches the exact same leaf as $T$ reaches on $(x_H, x_L)$, so $T_{x_H}$ computes $f_{x_H}(x_L) := f(x_H, x_L)$ (and hence also $s \circ f_{x_H} : \Omega_L \to [-1, 1]$);
2. for every $i \in L$, $E_i(T_{x_H}, x_L) = E_i(T, (x_H, x_L))$, so averaging over $x_H \sim \mu_H$ recovers the exact unconditioned revealment:
   $$\mathbb{E}_{x_H \sim \mu_H}\big[\delta_i(T_{x_H})\big] = \mathbb{E}_{x_H \sim \mu_H}\mathbb{E}_{x_L \sim \mu_L}\big[E_i(T, (x_H, x_L))\big] = \delta_i(T) \qquad \forall i \in L.$$

Apply Lemma 2.2 on $\Omega_L$ to the $[-1, 1]$-valued function $S_{x_H} := s \circ f_{x_H}$ (computed by $T_{x_H}$) and the $x_H$-independent function $G := h \circ g : \Omega_L \to \mathbb{R}$. Because $\mathbb{E}_{x_L}[G(x_L)] = \mathbb{E}_{x_L}[h(g(x_L))] = 0$, the covariance reduces to $\operatorname{Cov}_{x_L}[S_{x_H}, G] = \mathbb{E}_{x_L}[s(f(x_H, x_L))\, h(g(x_L))]$, yielding
$$\mathbb{E}_{x_L}\big[s(f(x_H, x_L))\,h(g(x_L))\big] \le \sum_{i \in L} \delta_i(T_{x_H})\,\operatorname{Inf}_i^{\rho_1}(h \circ g).$$
Taking expectation over $x_H \sim \mu_H$ (using that $\operatorname{Inf}_i^{\rho_1}(h \circ g)$ does not depend on $x_H$) gives
$$\mathbb{E}_{x \sim \mu}\big[s(f(x))\,h(g(x_L))\big] \le \sum_{i \in L} \delta_i(T)\,\operatorname{Inf}_i^{\rho_1}(h \circ g). \tag{4}$$

By Lemma 2.4(2)–(3), pointwise for every $x = (x_H, x_L) \in \mathcal{X}$,
$$g(x_L)^2 - s(f(x))\,h(g(x_L)) = \big(s(g(x_L)) - s(f(x))\big)\,h(g(x_L)) \le 2\big(f(x) - g(x_L)\big)^2.$$
Taking expectation over $x \sim \mu$ and combining with (4) gives
$$V \le 2\epsilon_1 + \sum_{i \in L} \delta_i(T)\,\operatorname{Inf}_i^{\rho_1}(h \circ g). \tag{5}$$

**Step 5 (Bounding the light $L^1$-influence sum via Lemma 2.3 and double Cauchy–Schwarz).** Fix any $i \in L$. By Lemma 2.4(4) and the exchangeability of $(x_L, x_L^{(i)}) \sim \Omega_L^{(i)}$,
$$\begin{aligned}
\operatorname{Inf}_i^{\rho_1}(h \circ g)
&= \mathbb{E}_{(x_L, x_L^{(i)}) \sim \Omega_L^{(i)}}\big[\,|h(g(x_L)) - h(g(x_L^{(i)}))|\,\big] \\
&\le \mathbb{E}_{(x_L, x_L^{(i)}) \sim \Omega_L^{(i)}}\big[\,|g(x_L) - g(x_L^{(i)})|\,\big(|g(x_L)| + |g(x_L^{(i)})|\big)\,\big] \\
&= 2\,\mathbb{E}_{(x_L, x_L^{(i)}) \sim \Omega_L^{(i)}}\big[\,|g(x_L) - g(x_L^{(i)})|\cdot |g(x_L)|\,\big].
\end{aligned}$$
By definition of $g$, Lemma 2.3(2), and the triangle inequality, for every pair $(x_L, x_L^{(i)})$ differing only in coordinate $i \in L$,
$$|g(x_L) - g(x_L^{(i)})| = \Bigl|\mathbb{E}_{x_H}\big[E_i(T, (x_H, x_L))\,\big(f(x_H, x_L) - f(x_H, x_L^{(i)})\big)\big]\Bigr| \le \mathbb{E}_{x_H}\big[E_i(T, (x_H, x_L))\,|f(x_H, x_L) - f(x_H, x_L^{(i)})|\big].$$
Multiplying by $|g(x_L)|$ (which does not depend on $x_H$), taking expectation over $(x_L, x_L^{(i)}) \sim \Omega_L^{(i)}$, noting that drawing $x_H \sim \mu_H$ independently of $(x_L, x_L^{(i)}) \sim \Omega_L^{(i)}$ produces $(x, x^{(i)}) \sim \Omega^{(i)}$ (since $i \in L$), and applying Cauchy–Schwarz over $\Omega^{(i)}$ gives
$$\begin{aligned}
\operatorname{Inf}_i^{\rho_1}(h \circ g)
&\le 2\,\mathbb{E}_{(x, x^{(i)}) \sim \Omega^{(i)}}\big[\,|f(x) - f(x^{(i)})| \cdot E_i(T, x)\,|g(x_L)|\,\big] \\
&\le 2\sqrt{\mathbb{E}_{(x, x^{(i)})}\big[(f(x) - f(x^{(i)}))^2\big]} \cdot \sqrt{\mathbb{E}_{x \sim \mu}\big[E_i(T, x)\,g(x_L)^2\big]} \\
&= 2\sqrt{2}\,\sqrt{\operatorname{Inf}_i^{\rho_2}(f)} \cdot \sqrt{\mathbb{E}_{x \sim \mu}\big[E_i(T, x)\,g(x_L)^2\big]}.
\end{aligned}$$
Multiplying by $\delta_i(T)$, summing over $i \in L$, and applying Cauchy–Schwarz over $i \in L$ (splitting $\delta_i(T) = \sqrt{\delta_i(T)}\cdot\sqrt{\delta_i(T)}$) yields
$$\begin{aligned}
\sum_{i \in L} \delta_i(T)\,\operatorname{Inf}_i^{\rho_1}(h \circ g)
&\le 2\sqrt{2}\sqrt{\sum_{i \in L} \delta_i(T)\,\operatorname{Inf}_i^{\rho_2}(f)} \cdot \sqrt{\mathbb{E}_{x \sim \mu}\!\left[g(x_L)^2 \sum_{i \in L} \delta_i(T)\,E_i(T, x)\right]}.
\end{aligned}$$
Since $\delta_i(T) < \tau$ for every $i \in L$, (1) gives $\sum_{i \in L} \delta_i(T)\,E_i(T, x) \le \tau(k - 1)$ pointwise for every $x \in \mathcal{X}$. Hence
$$\sum_{i \in L} \delta_i(T)\,\operatorname{Inf}_i^{\rho_1}(h \circ g) \le 2\sqrt{2}\,\sqrt{\tau(k - 1)\,R_L\,V}. \tag{6}$$

**Step 6 (Balancing via AM–GM).** By AM–GM, for any $A, V \ge 0$,
$$2\sqrt{2}\,\sqrt{A V} = 2\sqrt{\frac{V}{3} \cdot 6A} \le \frac{1}{3}V + 6A.$$
Applying this with $A = \tau(k - 1)\,R_L$ in (5)–(6) gives
$$V \le 2\epsilon_1 + \frac{1}{3}V + 6\tau(k - 1)\,R_L \implies \frac{2}{3}V \le 2\epsilon_1 + 6\tau(k - 1)\,R_L \implies V \le 3\epsilon_1 + 9\tau(k - 1)\,R_L.$$
Substituting this and (3) into (2) yields
$$\operatorname{Var}[f] \le V + \epsilon_1 \le 4\epsilon_1 + 9\tau(k - 1)\,R_L \le \frac{4}{\tau}\,R_H + 9\tau(k - 1)\,R_L.$$
With our choice $\tau = \frac{2}{3\sqrt{k - 1}}$, both coefficients equal $6\sqrt{k - 1}$:
$$\frac{4}{\tau} = 6\sqrt{k - 1}, \qquad 9\tau(k - 1) = 6\sqrt{k - 1}.$$
Therefore $\operatorname{Var}[f] \le 6\sqrt{k - 1}\,(R_H + R_L) = 6\sqrt{k - 1}\,R(T, f)$. Averaging over $T \sim \mathcal{T}$ completes the proof of Part (b). $\square$

---

**Proof of Part (c).** Let $\mathcal{T}$ be any RDT computing $f$. By Lemma 2.4(1), shift $f$ by the unique $m^* \in \mathbb{R}$ such that $\mathbb{E}_{x \sim \mu}[h(f(x))] = 0$, and set $V := \mathbb{E}[f^2] \ge \operatorname{Var}[f]$. If $V = 0$, both inequalities are trivial ($0 \le 0$); assume $V > 0$.

For each $T \in \operatorname{supp}(\mathcal{T})$, applying Lemma 2.2 to $S = s \circ f$ (computed by $T$) and $G = h \circ f$ (with $\mathbb{E}[G] = 0$) gives
$$V = \mathbb{E}[s(f)\,h(f)] = \operatorname{Cov}[s \circ f, h \circ f] \le \sum_{i=1}^n \delta_i(T)\,\operatorname{Inf}_i^{\rho_1}(h \circ f).$$
Taking expectation over $T \sim \mathcal{T}$ (before applying Cauchy–Schwarz!) gives
$$V \le \sum_{i=1}^n \delta_i(\mathcal{T})\,\operatorname{Inf}_i^{\rho_1}(h \circ f). \tag{7}$$

- *Proof of $8\,\Delta(\mathcal{T})$:* By Lemma 2.4(4), exchangeability of $(x, x^{(i)})$, and Cauchy–Schwarz,
  $$\operatorname{Inf}_i^{\rho_1}(h \circ f) \le 2\,\mathbb{E}_{(x, x^{(i)})}\big[|f(x) - f(x^{(i)})|\cdot|f(x)|\big] \le 2\sqrt{2\operatorname{Inf}_i^{\rho_2}(f)}\,\sqrt{V}.$$
  Plugging into (7) and applying Cauchy–Schwarz over $i \in [n]$ gives
  $$V \le 2\sqrt{2 V}\sum_{i=1}^n \delta_i(\mathcal{T})\sqrt{\operatorname{Inf}_i^{\rho_2}(f)} \le 2\sqrt{2 V}\,\sqrt{\sum_{i=1}^n \delta_i(\mathcal{T})}\,\sqrt{\sum_{i=1}^n \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f)} = 2\sqrt{2 V\,\Delta(\mathcal{T})\,R(\mathcal{T}, f)}.$$
  Dividing by $\sqrt{V} > 0$ and squaring gives $\operatorname{Var}[f] \le V \le 8\,\Delta(\mathcal{T})\,R(\mathcal{T}, f)$.

- *Proof of $8 k\,\delta_{\max}(\mathcal{T})$:* Suppose every $T \in \operatorname{supp}(\mathcal{T})$ has depth $\le k$. For every $i \in [n]$ and every $T \in \operatorname{supp}(\mathcal{T})$, Lemma 2.3(2) gives $|f(x) - f(x^{(i)})| = E_i(T, x)\,|f(x) - f(x^{(i)})|$ identically. Averaging over $T \sim \mathcal{T}$ independent of $(x, x^{(i)}) \sim \Omega^{(i)}$ and applying Cauchy–Schwarz over $(T, x, x^{(i)})$ yields
  $$\begin{aligned}
  \operatorname{Inf}_i^{\rho_1}(h \circ f)
  &\le 2\,\mathbb{E}_{T \sim \mathcal{T}}\mathbb{E}_{(x, x^{(i)}) \sim \Omega^{(i)}}\big[|f(x) - f(x^{(i)})|\cdot E_i(T, x)\,|f(x)|\big] \\
  &\le 2\sqrt{2\operatorname{Inf}_i^{\rho_2}(f)}\,\sqrt{\mathbb{E}_{T \sim \mathcal{T},\,x \sim \mu}\big[E_i(T, x)\,f(x)^2\big]}.
  \end{aligned}$$
  Plugging into (7) and applying Cauchy–Schwarz over $i \in [n]$ gives
  $$V \le 2\sqrt{2}\,\sqrt{R(\mathcal{T}, f)}\,\sqrt{\mathbb{E}_{T \sim \mathcal{T},\,x \sim \mu}\!\left[f(x)^2 \sum_{i=1}^n \delta_i(\mathcal{T})\,E_i(T, x)\right]}.$$
  For every $T \in \operatorname{supp}(\mathcal{T})$ and every $x \in \mathcal{X}$, $\sum_{i=1}^n \delta_i(\mathcal{T})\,E_i(T, x) \le \delta_{\max}(\mathcal{T})\sum_{i=1}^n E_i(T, x) \le k\,\delta_{\max}(\mathcal{T})$. Hence $V \le 2\sqrt{2}\,\sqrt{k\,\delta_{\max}(\mathcal{T})\,R(\mathcal{T}, f)\,V}$, and dividing by $\sqrt{V} > 0$ and squaring gives $\operatorname{Var}[f] \le V \le 8 k\,\delta_{\max}(\mathcal{T})\,R(\mathcal{T}, f)$. $\square$

---

### Proof of Corollary 1

1. Since $\sum_{i=1}^n \delta_i(\mathcal{T})\operatorname{Inf}_i^{\rho_2}(f) \le \Delta(\mathcal{T})\max_{i \in [n]} \operatorname{Inf}_i^{\rho_2}(f)$ and $\Delta(\mathcal{T}) \le k$, Theorem 1(b) and 1(c) immediately yield the claimed lower bounds on $\max_{i \in [n]} \operatorname{Inf}_i^{\rho_2}(f)$ (when $\Delta(\mathcal{T}) = 0$, $f$ is constant and $\operatorname{Var}[f] = 0$).
2. Let $\Gamma \le S_n$ be a transitive group under which $f$ is invariant on $(\mathcal{X}_0^n, \mu_0^n)$. Given any depth-$k$ RDT $\mathcal{T}$ computing $f$, define the symmetrized RDT $\mathcal{T}_{\mathrm{sym}}$ that samples $\sigma \in \Gamma$ uniformly and $T \sim \mathcal{T}$, and executes $T$ with coordinate labels permuted by $\sigma$. Every tree in $\operatorname{supp}(\mathcal{T}_{\mathrm{sym}})$ computes $f \circ \sigma = f$, has depth $\le k$, and satisfies $\Delta(\mathcal{T}_{\mathrm{sym}}) = \Delta(\mathcal{T})$ and $\delta_i(\mathcal{T}_{\mathrm{sym}}) = \Delta(\mathcal{T})/n$ for all $i \in [n]$ by transitivity. Because transitivity on $(\mathcal{X}_0^n, \mu_0^n)$ makes $\operatorname{Inf}_i^{\rho_2}(f)$ constant in $i$, we also have $R(\mathcal{T}_{\mathrm{sym}}, f) = R(\mathcal{T}, f)$. Applying Theorem 1(b)–(c) to $\mathcal{T}_{\mathrm{sym}}$ yields both displayed inequalities. $\square$

---

## 4. Theorem 2: Exact Constant-$1$ and $O_d(1)$ Universal Regimes

We next establish four exact structural theorems isolating broad regimes where the universal constant is $1$ or $O_d(1)$, and identifying the exact algebraic mechanism governing the remaining gap between $O(1)$ and $O(\sqrt{k})$.

### Theorem 2 (Exact Constant-$1$ and Fixed-Degree Regimes)

Let $\Omega = (\prod_{i=1}^n \mathcal{X}_i, \prod_{i=1}^n \mu_i)$ be any finite product probability space.

- **(a) Ordered DDTs:** Say that DDTs $T_g, T_h$ on $\Omega$ are *co-ordered* if there is a global permutation $\pi$ of $[n]$ such that along every root-to-leaf path of $T_g$ and of $T_h$, the queried coordinates appear in strictly increasing $\pi$-order. For any co-ordered DDTs $T_g, T_h$ computing $g, h : \Omega \to \mathbb{R}$,
  $$\bigl(\operatorname{Cov}[g, h]\bigr)^2 \le S(T_g, h)\,S(T_h, g).$$
  In particular, every ordered DDT $T$ computing $f : \Omega \to \mathbb{R}$ satisfies $\operatorname{Var}[f] \le \sum_{i=1}^n \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f)$ with exact constant $1$.
- **(b) 2-Stage Non-Adaptive Selector Trees (and all Depth-$2$ DDTs):** Suppose a DDT $T$ computing $f : \Omega \to \mathbb{R}$ queries a root coordinate $i_0$ and, conditioned on $x_{i_0} = a$, queries a deterministic subset $S_a \subseteq [n] \setminus \{i_0\}$ independent of $x_{-i_0}$ (this includes every DDT of depth $1$ or $2$, and the depth-$0$ constant case is trivial). Then
  $$\operatorname{Var}[f] \le \sum_{i=1}^n \delta_i(T)\,\operatorname{Inf}_i^{\rho_2}(f).$$
- **(c) Fixed Efron–Stein Degree $d$:** If $f : \Omega \to \mathbb{R}$ has Efron–Stein degree at most $d \ge 1$ (i.e., $f^{=S} = 0$ for all $|S| > d$), then for every RDT $\mathcal{T}$ computing $f$,
  $$\operatorname{Var}[f] \le \left(\sum_{r=1}^d (r - 1)!\right)\sum_{i=1}^n \delta_i(\mathcal{T})\,\operatorname{Inf}_i^{\rho_2}(f).$$
  In particular, the constant is $1$ for $d = 1$, $2$ for $d = 2$ (which covers OSSS Figure 1), and $4$ for $d = 3$.
- **(d) Exact Pairwise Root Decomposition and 2-Branch Barrier:** Let $T$ be any DDT computing $f$ whose root queries coordinate $1$ with branch probabilities $p_a := \mu_1(a)$, subtrees $T_a$, subfunctions $f_a(x_{-1}) := f(a, x_{-1})$, and branch means $m_a := \mathbb{E}_{x_{-1}}[f_a]$. Then
  $$\operatorname{Var}[f] = \operatorname{Var}_a[m_a] + \sum_a p_a^2 \operatorname{Var}[f_a] + \sum_{a \ne b} p_a p_b \frac{\operatorname{Var}[f_a] + \operatorname{Var}[f_b]}{2},$$
  $$R(T, f) = \operatorname{Var}_a[m_a] + \sum_a p_a^2 R(T_a, f_a) + \sum_{a \ne b} p_a p_b \frac{\operatorname{Var}[f_a - f_b] + S(T_a, f_b) + S(T_b, f_a)}{2}.$$
  Consequently:
  1. If $T$ is a binary-root DDT with $p_0 = p_1 = \frac{1}{2}$ whose subtrees $T_0, T_1$ are separated or ordered (so $R(T_a, f_a) \ge \operatorname{Var}[f_a]$), then $\operatorname{Var}[f] \le 2\,R(T, f)$.
  2. If there exists a universal constant $C \ge 1$ such that $\operatorname{Var}[g] + \operatorname{Var}[h] \le C\big(\operatorname{Var}[g - h] + S(T_g, h) + S(T_h, g)\big)$ for all $(\Omega, T_g, g, T_h, h)$, then $\operatorname{Var}[f] \le C\,R(\mathcal{T}, f)$ holds universally with the same constant $C$.

---

### Proof of Theorem 2

**Proof of Part (a).** Relabel coordinates so that $\pi$ is the identity order $1 < 2 < \cdots < n$. We prove $|\operatorname{Cov}[g, h]| \le \sqrt{S(T_g, h)\,S(T_h, g)}$ by induction on $n \ge 0$. For $n = 0$, $g, h$ are constant and $0 \le 0$. For $n \ge 1$, write $p_a := \mu_1(a)$, $g_a(x_{-1}) := g(a, x_{-1})$, $h_a(x_{-1}) := h(a, x_{-1})$, $\bar{g}(x_{-1}) := \sum_a p_a g_a(x_{-1})$, and $\bar{h}(x_{-1}) := \sum_a p_a h_a(x_{-1})$. Because both trees query indices in strictly increasing order, coordinate $1$ can be queried *only* at the root of $T_g$ or $T_h$. There are three cases:

- *Case 1: Neither $T_g$ nor $T_h$ queries coordinate $1$.* Then $g, h$ do not depend on $x_1$, $T_g, T_h$ are co-ordered on $\Omega_{-1}$, and the result holds by the induction hypothesis.
- *Case 2: Both $T_g$ and $T_h$ query coordinate $1$ at their roots.* Then $\delta_1(T_g) = \delta_1(T_h) = 1$, and for each $a \in \mathcal{X}_1$ the child subtrees $T_{g, a}, T_{h, a}$ are co-ordered on $\Omega_{-1}$ computing $g_a, h_a$. By the Law of Total Covariance conditioned on $x_{-1}$ (writing $g - \mathbb{E}g = (g - \bar{g}) + (\bar{g} - \mathbb{E}g)$ and similarly for $h$, with cross terms vanishing because $\mathbb{E}_{x_1}[g - \bar{g} \mid x_{-1}] = 0$):
  $$\operatorname{Cov}[g, h] = \mathbb{E}_{x_{-1}}\big[\operatorname{Cov}_{x_1}[g, h \mid x_{-1}]\big] + \operatorname{Cov}_{x_{-1}}[\bar{g}, \bar{h}].$$
  By Cauchy–Schwarz, the first term satisfies
  $$\bigl|\mathbb{E}_{x_{-1}}[\operatorname{Cov}_{x_1}[g, h \mid x_{-1}]]\bigr| \le \sqrt{\mathbb{E}_{x_{-1}}[\operatorname{Var}_{x_1}[g \mid x_{-1}]]}\,\sqrt{\mathbb{E}_{x_{-1}}[\operatorname{Var}_{x_1}[h \mid x_{-1}]]} = \sqrt{\operatorname{Inf}_1^{\rho_2}(g)\,\operatorname{Inf}_1^{\rho_2}(h)}.$$
  For the second term, $\operatorname{Cov}_{x_{-1}}[\bar{g}, \bar{h}] = \sum_{a, b} p_a p_b \operatorname{Cov}_{x_{-1}}[g_a, h_b]$. Applying the triangle inequality, the induction hypothesis on $(T_{g, a}, g_a)$ and $(T_{h, b}, h_b)$, and Cauchy–Schwarz over $(a, b) \sim \mu_1 \times \mu_1$:
  $$\begin{aligned}
  \bigl|\operatorname{Cov}_{x_{-1}}[\bar{g}, \bar{h}]\bigr|
  &\le \sum_{a, b} p_a p_b \sqrt{S(T_{g, a}, h_b)\,S(T_{h, b}, g_a)} \\
  &\le \sqrt{\left(\sum_{a, b} p_a p_b S(T_{g, a}, h_b)\right)\left(\sum_{a, b} p_a p_b S(T_{h, b}, g_a)\right)} \\
  &= \sqrt{S_{>1}(T_g, h)\,S_{>1}(T_h, g)},
  \end{aligned}$$
  where we used $\sum_a p_a \delta_i(T_{g, a}) = \delta_i(T_g)$ and $\sum_b p_b \operatorname{Inf}_i^{\rho_2}(h_b) = \operatorname{Inf}_i^{\rho_2}(h)$ for all $i \ge 2$ to identify $\sum_{a, b} p_a p_b S(T_{g, a}, h_b) = \sum_{i=2}^n \delta_i(T_g)\operatorname{Inf}_i^{\rho_2}(h) =: S_{>1}(T_g, h)$, and symmetrically for $S_{>1}(T_h, g)$. Finally, applying $\sqrt{u_1 v_1} + \sqrt{u_2 v_2} \le \sqrt{(u_1 + u_2)(v_1 + v_2)}$ yields
  $$\bigl|\operatorname{Cov}[g, h]\bigr| \le \sqrt{\big(\operatorname{Inf}_1^{\rho_2}(h) + S_{>1}(T_g, h)\big)\big(\operatorname{Inf}_1^{\rho_2}(g) + S_{>1}(T_h, g)\big)} = \sqrt{S(T_g, h)\,S(T_h, g)}.$$
- *Case 3: Exactly one tree (say $T_g$) queries coordinate $1$ at its root.* Then $T_h$ never queries coordinate $1$, so $h$ does not depend on $x_1$ ($\operatorname{Inf}_1^{\rho_2}(h) = 0$ and $\delta_1(T_h) = 0$) and $T_h$ is an ordered DDT on $\Omega_{-1}$. Hence $\operatorname{Cov}[g, h] = \sum_a p_a \operatorname{Cov}_{x_{-1}}[g_a, h]$. Applying the induction hypothesis to $(T_{g, a}, g_a)$ and $(T_h, h)$ on $\Omega_{-1}$ and Cauchy–Schwarz over $a \sim \mu_1$ gives
  $$\bigl|\operatorname{Cov}[g, h]\bigr| \le \sum_a p_a \sqrt{S(T_{g, a}, h)\,S(T_h, g_a)} \le \sqrt{\left(\sum_a p_a S(T_{g, a}, h)\right)\left(\sum_a p_a S(T_h, g_a)\right)} = \sqrt{S(T_g, h)\,S(T_h, g)}.$$
Setting $g = h = f$ and $T_g = T_h = T$ gives $\operatorname{Var}[f] \le S(T, f)$. *(Remark: standard fixed-order DDTs for $\mathrm{Maj}_m$ ($m \ge 3$) and iterated $\mathrm{Maj}_3^{\circ d}$ are ordered but NOT separated in the sense of OSSS §3.5, so Part (a) strictly enlarges the known constant-$1$ class.)* $\square$

---

**Proof of Part (b).** Without loss of generality let $i_0 = 1$, $p_a := \mu_1(a)$, $f_a(x_{-1}) := f(a, x_{-1})$, and $\bar{f}(x_{-1}) := \sum_a p_a f_a(x_{-1})$. By the Law of Total Variance conditioned on $x_{-1}$,
$$\operatorname{Var}[f] = \mathbb{E}_{x_{-1}}\big[\operatorname{Var}_{x_1}[f \mid x_{-1}]\big] + \operatorname{Var}_{x_{-1}}[\bar{f}] = \operatorname{Inf}_1^{\rho_2}(f) + \operatorname{Var}_{x_{-1}}[\bar{f}].$$
Since $\delta_1(T) = 1$, it suffices to show $\operatorname{Var}_{x_{-1}}[\bar{f}] \le \sum_{i=2}^n \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f)$. Apply Lemma 2.1 to $\bar{f}$ and each $f_a$ on $\Omega_{-1}$: by linearity of the ANOVA projections, $\bar{f}^{=S} = \sum_a p_a f_a^{=S}$ for every nonempty $S \subseteq \{2, \dots, n\}$. Because $f_a$ depends only on coordinates in $S_a$, we have $f_a^{=S} = 0$ whenever $S \not\subseteq S_a$. By Cauchy–Schwarz over $a \sim \mu_1$, pointwise in $x_{-1}$ and then integrated over $\Omega_{-1}$:
$$\|\bar{f}^{=S}\|_2^2 = \mathbb{E}_{x_{-1}}\!\left[\left(\sum_{a : S \subseteq S_a} p_a f_a^{=S}(x_{-1})\right)^2\right] \le \Pr_a[S \subseteq S_a] \sum_a p_a \|f_a^{=S}\|_2^2.$$
For every nonempty $S \subseteq \{2, \dots, n\}$, picking any $j \in S$ gives $\Pr_a[S \subseteq S_a] \le \Pr_a[j \in S_a] = \delta_j(T) \le \sum_{i \in S} \delta_i(T)$. Summing over all nonempty $S \subseteq \{2, \dots, n\}$ gives
$$\operatorname{Var}_{x_{-1}}[\bar{f}] = \sum_{\emptyset \ne S \subseteq \{2,\dots,n\}} \|\bar{f}^{=S}\|_2^2 \le \sum_{\emptyset \ne S \subseteq \{2,\dots,n\}} \left(\sum_{i \in S} \delta_i(T)\right)\sum_a p_a \|f_a^{=S}\|_2^2 = \sum_{i=2}^n \delta_i(T)\sum_a p_a \operatorname{Inf}_i^{\rho_2}(f_a) = \sum_{i=2}^n \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f).$$
Adding $\operatorname{Inf}_1^{\rho_2}(f) = \delta_1(T)\operatorname{Inf}_1^{\rho_2}(f)$ completes the proof. $\square$

---

**Proof of Part (c).** By linearity it suffices to prove the bound for a DDT $T$ computing $f$. Let $f = \sum_{S \subseteq [n]} f^{=S}$ be the Efron–Stein ANOVA decomposition (Lemma 2.1), with $f^{=S} = 0$ for $|S| > d$. First we prove a general martingale second-moment bound for level-$r$ ANOVA components.

*Claim (Level-$r$ Decision-Tree Martingale Bound):* For every integer $r \ge 1$, every finite product probability space $\Omega$, every DDT $T$ on $\Omega$, and every family $\{g_S : |S| = r\}$ with each $g_S$ depending only on $x_S$ and satisfying $\mathbb{E}_{x_j}[g_S \mid x_{-j}] = 0$ for all $j \in S$, define the stopped sum
$$M_t^{(r)} := \sum_{\substack{|S| = r \\ S \subseteq \{i_1, \dots, i_{t \wedge s}\}}} g_S(x) \qquad (0 \le t \le k_T),$$
where $i_1, \dots, i_s$ is the query sequence of $T$ on $x$. Then
$$\mathbb{E}\big[(M_{k_T}^{(r)})^2\big] \le (r - 1)!\sum_{|S| = r} \Pr_{x \sim \mu}\big[Q_T(x) \cap S \neq \emptyset\big]\,\|g_S\|_2^2 \le (r - 1)!\sum_{|S| = r}\left(\sum_{j \in S} \delta_j(T)\right)\|g_S\|_2^2. \tag{8}$$

*Proof of Claim by induction on $r \ge 1$.* Let $\mathcal{G}_t := \sigma(x_{i_1}, \dots, x_{i_{t \wedge s}})$ be the query filtration of $T$. The $t$-th increment of $M^{(r)}$ is
$$d_t := M_t^{(r)} - M_{t-1}^{(r)} = \mathbf{1}_{\{t \le s\}}\sum_{\substack{|S| = r \\ i_t \in S \subseteq \{i_1, \dots, i_t\}}} g_S(x).$$
Conditioned on $\mathcal{G}_{t-1}$, the coordinate $i_t$ and past values $(x_{i_1}, \dots, x_{i_{t-1}})$ are fixed while $x_{i_t} \sim \mu_{i_t}$ is fresh and independent; since $i_t \in S$, $\mathbb{E}_{x_{i_t}}[g_S(x)] = 0$, so $\mathbb{E}[d_t \mid \mathcal{G}_{t-1}] = 0$. Thus $M_t^{(r)}$ is a martingale with orthogonal increments: $\mathbb{E}[(M_{k_T}^{(r)})^2] = \sum_{t=1}^{k_T} \mathbb{E}[d_t^2]$.

For $r = 1$, $d_t = \mathbf{1}_{\{t \le s\}} g_{\{i_t\}}(x_{i_t})$, so $\mathbb{E}[(M_{k_T}^{(1)})^2] = \sum_{i=1}^n \sum_{t=1}^{k_T} \Pr[i_t = i]\|g_{\{i\}}\|_2^2 = \sum_{i=1}^n \delta_i(T)\|g_{\{i\}}\|_2^2$, verifying (8) with $0! = 1$.

Now let $r \ge 2$ and assume the Claim holds for $r - 1$. Grouping $\sum_{t=1}^{k_T} \mathbb{E}[d_t^2]$ by $i = i_t \in [n]$:
$$\mathbb{E}\big[(M_{k_T}^{(r)})^2\big] = \sum_{i=1}^n \sum_{t=1}^{k_T} \mathbb{E}\!\left[\mathbf{1}_{\{i_t = i\}}\left(\sum_{\substack{U \subseteq \{i_1, \dots, i_{t-1}\} \\ |U| = r - 1}} g_{U \cup \{i\}}(x)\right)^2\right].$$
For each fixed $i \in [n]$, let $T_{< i}$ be the DDT on $\Omega_{-i}$ obtained from $T$ by turning every internal node labeled $i$ into a leaf. Because $T$ never reads $x_i$ before reaching a node labeled $i$, the queried set $Q_{T_{< i}}(x_{-i})$ depends only on $x_{-i}$ and coincides with $\{i_1, \dots, i_{t-1}\}$ on the event $\{i_t = i\}$. Moreover $\sum_{t=1}^{k_T} \mathbf{1}_{\{i_t = i\}} = E_i(T, x) \le 1$. Thus for each fixed $i \in [n]$ and each fixed value $a \in \mathcal{X}_i$,
$$\sum_{t=1}^{k_T} \mathbb{E}_{x_{-i}}\!\left[\mathbf{1}_{\{i_t = i\}}\left(\sum_{\substack{U \subseteq Q_{T_{< i}}(x_{-i}) \\ |U| = r - 1}} g_{U \cup \{i\}}(a, x_{-i})\right)^2\right] \le \mathbb{E}_{x_{-i}}\!\left[\left(\sum_{\substack{U \subseteq Q_{T_{< i}}(x_{-i}) \\ |U| = r - 1}} g^{(i, a)}_U(x_{-i})\right)^2\right],$$
where $g^{(i, a)}_U(x_{-i}) := g_{U \cup \{i\}}(a, x_{-i})$. For every $j \in U$, $\mathbb{E}_{x_j}[g^{(i, a)}_U \mid x_{-(i, j)}] = 0$ by the ANOVA property of $g_{U \cup \{i\}}$. Applying the induction hypothesis for $r - 1$ to $T_{< i}$ on $\Omega_{-i}$ and averaging over $a = x_i \sim \mu_i$ yields
$$\mathbb{E}\big[(M_{k_T}^{(r)})^2\big] \le (r - 2)!\sum_{i=1}^n \sum_{\substack{U \subseteq [n] \setminus \{i\} \\ |U| = r - 1}} \Pr_{x_{-i}}\big[Q_{T_{< i}}(x_{-i}) \cap U \neq \emptyset\big]\,\|g_{U \cup \{i\}}\|_2^2 = (r - 2)!\sum_{|S| = r}\mathbb{E}_{x \sim \mu}\!\left[\sum_{i \in S} \mathbf{1}\big\{Q_{T_{< i}}(x_{-i}) \cap (S \setminus \{i\}) \neq \emptyset\big\}\right]\|g_S\|_2^2.$$
Fix any $|S| = r$ and any $x \in \mathcal{X}$. If $Q_T(x) \cap S = \emptyset$, then $Q_{T_{< i}}(x_{-i}) = Q_T(x)$ misses $S \setminus \{i\}$ for every $i \in S$, so the inner sum is $0$. If $Q_T(x) \cap S \neq \emptyset$, let $u \in S$ be the unique coordinate of $S$ queried *first* by $T$ on $x$: then $Q_{T_{< u}}(x_{-u})$ stops before querying any coordinate of $S$ (contributing $0$), whereas for each of the $r - 1$ remaining elements $i \in S \setminus \{u\}$, $T$ queries $u$ strictly before querying $i$ (or never queries $i$), so $u \in Q_{T_{< i}}(x_{-i}) \cap (S \setminus \{i\})$ (contributing $1$). Hence pointwise for every $x \in \mathcal{X}$,
$$\sum_{i \in S} \mathbf{1}\big\{Q_{T_{< i}}(x_{-i}) \cap (S \setminus \{i\}) \neq \emptyset\big\} = (r - 1)\,\mathbf{1}\big\{Q_T(x) \cap S \neq \emptyset\big\}.$$
Multiplying by $(r - 2)!$ yields $(r - 1)!$, and the union bound $\Pr[Q_T(x) \cap S \neq \emptyset] \le \sum_{j \in S} \delta_j(T)$ completes the Claim.

*Completing the proof of Part (c):* For each $r \in \{1, \dots, d\}$, apply the Claim to $g_S = f^{=S}$ ($|S| = r$). Because $f$ is constant on every leaf cylinder $\ell$ of $T$, for every $S$ with $S \not\subseteq Q(\ell)$ some $j \in S \setminus Q(\ell)$ is free on $\ell$ so $\mathbb{E}[f^{=S} \mid \ell] = 0$, whereas for $S \subseteq Q(\ell)$, $f^{=S}$ is constant on $\ell$. Therefore
$$\mathbb{E}\big[(f - \mathbb{E}f)\,M_{k_T}^{(r)}\big] = \sum_{|S| = r} \mathbb{E}\big[f(x)\,f^{=S}(x)\,\mathbf{1}_{\{S \subseteq Q_T(x)\}}\big] = \sum_{|S| = r} \mathbb{E}\big[f(x)\,f^{=S}(x)\big] = \sum_{|S| = r} W_S(f) = W_r(f).$$
By Cauchy–Schwarz and (8), writing $R_r := \sum_{|S| = r} (\sum_{j \in S} \delta_j(T)) W_S(f)$, we obtain
$$W_r(f) \le \sqrt{\operatorname{Var}[f]}\,\sqrt{\mathbb{E}[(M_{k_T}^{(r)})^2]} \le \sqrt{\operatorname{Var}[f]}\,\sqrt{(r - 1)!\,R_r}.$$
Summing over $r = 1, \dots, d$, using $\sum_{r=1}^d W_r(f) = \operatorname{Var}[f]$ and $\sum_{r=1}^d R_r = R(T, f)$ (by Lemma 2.1), and applying Cauchy–Schwarz over $r = 1, \dots, d$:
$$\operatorname{Var}[f] = \sum_{r=1}^d W_r(f) \le \sqrt{\operatorname{Var}[f]}\sum_{r=1}^d \sqrt{(r - 1)!\,R_r} \le \sqrt{\operatorname{Var}[f]}\,\sqrt{\sum_{r=1}^d (r - 1)!}\,\sqrt{R(T, f)}.$$
Dividing by $\sqrt{\operatorname{Var}[f]}$ (trivial if $\operatorname{Var}[f] = 0$) and squaring gives $\operatorname{Var}[f] \le \big(\sum_{r=1}^d (r - 1)!\big)\,R(T, f)$. $\square$

---

**Proof of Part (d).** Let $p_a := \mu_1(a)$ (with $\sum_a p_a = 1$), $f_a(x_{-1}) := f(a, x_{-1})$, and $m_a := \mathbb{E}_{x_{-1}}[f_a]$. By the Law of Total Variance conditioned on $x_1$,
$$\operatorname{Var}[f] = \operatorname{Var}_a[m_a] + \sum_a p_a \operatorname{Var}[f_a] = \operatorname{Var}_a[m_a] + \sum_a p_a^2 \operatorname{Var}[f_a] + \sum_{a \ne b} p_a p_b \frac{\operatorname{Var}[f_a] + \operatorname{Var}[f_b]}{2},$$
using $\sum_{a, b} p_a p_b \frac{\operatorname{Var}[f_a] + \operatorname{Var}[f_b]}{2} = \sum_a p_a \operatorname{Var}[f_a]$. For $R(T, f)$, note $\delta_1(T) = 1$, $\delta_i(T) = \sum_a p_a \delta_i(T_a)$, and $\operatorname{Inf}_i^{\rho_2}(f) = \sum_b p_b \operatorname{Inf}_i^{\rho_2}(f_b)$ for $i \ge 2$, while
$$\operatorname{Inf}_1^{\rho_2}(f) = \frac{1}{2}\sum_{a, b} p_a p_b \mathbb{E}_{x_{-1}}\big[(f_a - f_b)^2\big] = \frac{1}{2}\sum_{a, b} p_a p_b \big((m_a - m_b)^2 + \operatorname{Var}[f_a - f_b]\big) = \operatorname{Var}_a[m_a] + \frac{1}{2}\sum_{a \ne b} p_a p_b \operatorname{Var}[f_a - f_b].$$
Expanding $\sum_{i=2}^n \delta_i(T)\operatorname{Inf}_i^{\rho_2}(f) = \sum_a p_a^2 R(T_a, f_a) + \sum_{a \ne b} p_a p_b S(T_a, f_b)$ and symmetrizing $(a, b) \leftrightarrow (b, a)$ gives the exact identity for $R(T, f)$.

1. If $p_0 = p_1 = \frac{1}{2}$ and $R(T_a, f_a) \ge \operatorname{Var}[f_a]$ for $a \in \{0, 1\}$, then $R(T, f) \ge \operatorname{Var}_a[m_a] + \frac{1}{4}\operatorname{Var}[f_0] + \frac{1}{4}\operatorname{Var}[f_1] \ge \frac{1}{2}\big(\operatorname{Var}_a[m_a] + \frac{1}{2}\operatorname{Var}[f_0] + \frac{1}{2}\operatorname{Var}[f_1]\big) = \frac{1}{2}\operatorname{Var}[f]$.
2. By induction on the depth $k_T$ of $T$: base case $k_T = 0$ is $0 \le 0$; in the inductive step, $\operatorname{Var}_a[m_a] \le C\operatorname{Var}_a[m_a]$, $\operatorname{Var}[f_a] \le C\,R(T_a, f_a)$ by IH, and each off-diagonal $(a, b)$ term satisfies $\frac{1}{2}(\operatorname{Var}[f_a] + \operatorname{Var}[f_b]) \le \frac{C}{2}(\operatorname{Var}[f_a - f_b] + S(T_a, f_b) + S(T_b, f_a))$ by hypothesis; summing yields $\operatorname{Var}[f] \le C\,R(T, f)$. $\square$

---

## 5. Theorem 3: Improved Explicit Lower Bounds and Refutation of Unconstrained Two-Function Projection

### Theorem 3 (Explicit Lower Bounds and Projection Barrier)

- **(a) Forward-vs-Reverse OR-Stopping Lower Bounds:** For every integer $m \ge 2$ and probability $p \in (0, 1)$, let $\Omega = (\{0, 1\}^{1+m}, \mathrm{Bern}(\frac{1}{2}) \times \mathrm{Bern}(p)^m)$ with coordinates $(x_0, y_0, \dots, y_{m-1})$, and let $T_m^{\mathrm{FR}}$ be the depth-$(m+1)$ DDT with $2m + 2$ leaves that queries $x_0$ at the root and then:
  - if $x_0 = 0$, queries $y_0, y_1, \dots, y_{m-1}$ in forward order, halting at the first $j$ with $y_j = 1$ (leaf $\ell^+_j$, output $a_j$) or at the all-zero leaf $\ell^+_m$ (output $a_m$);
  - if $x_0 = 1$, queries $y_{m-1}, y_{m-2}, \dots, y_0$ in reverse order, halting at the first $y_j = 1$ from the right (leaf $\ell^-_j$, output $a_{m - 1 - j}$) or at the all-zero leaf $\ell^-_m$ (output $a_m$).
  Then with the following explicit integer vectors $(a_0, \dots, a_m)$, the exact ratio $\operatorname{Var}[f]/R(T_m^{\mathrm{FR}}, f)$ satisfies:
  1. **Uniform $\{-1, 1\}^9$ ($m = 8, p = \frac{1}{2}$, 18 leaves):** $(a_0, \dots, a_8) = (0, -5, -8, -4, 24, 98, 236, 441, 1000)$ gives
     $$\frac{\operatorname{Var}[f]}{R(T_8^{\mathrm{FR}}, f)} > \frac{11706}{10000} = 1.1706 > \frac{24}{23} \approx 1.04348.$$
  2. **Uniform $\{-1, 1\}^{13}$ ($m = 12, p = \frac{1}{2}$, 26 leaves):** $(a_0, \dots, a_{12}) = (0, -3, -7, -11, -13, -6, 24, 131, 435, 1145, 2466, 4448, 10000)$ gives
     $$\frac{\operatorname{Var}[f]}{R(T_{12}^{\mathrm{FR}}, f)} > \frac{11774}{10000} = 1.1774.$$
  3. **Biased $\{0, 1\}^4$ ($m = 3, p = \frac{4}{5}$, 8 leaves):** $(a_0, \dots, a_3) = (0, 2, 30, 100)$ gives
     $$\frac{\operatorname{Var}[f]}{R(T_3^{\mathrm{FR}}, f)} > \frac{11327}{10000} = 1.1327.$$
  4. **Biased $\{0, 1\}^{41}$ ($m = 40, p = \frac{1}{5}$, 82 leaves):** $(a_0, \dots, a_{40}) = (0, 0, -1, -1, -2, -3, -3, -4, -5, -6, -6, -7, -7, -8, -8, -8, -7, -6, -4, -1, 5, 13, 25, 42, 69, 107, 161, 237, 342, 484, 670, 909, 1209, 1577, 2015, 2527, 3111, 3765, 4485, 5264, 10000)$ gives
     $$\frac{\operatorname{Var}[f]}{R(T_{40}^{\mathrm{FR}}, f)} > \frac{11844}{10000} = 1.1844.$$
  *(Note: by Theorem 2(d)(1), since both branches of $T_m^{\mathrm{FR}}$ are separated OR-trees, every leaf-labeling of $T_m^{\mathrm{FR}}$ satisfies $\operatorname{Var}[f]/R(T_m^{\mathrm{FR}}, f) \le 2$.)*

- **(b) Exact $\Theta(k)$ Refutation of Unconstrained Two-Function Projection:** For every integer $k \ge 1$, let $T_k$ be the read-once OR-tree of depth $k$ on uniform $\Omega = (\{-1, 1\}^k, \mu)$ that queries $x_1, \dots, x_k$ in order and halts at the first $x_i = 1$ (so $\delta_i(T_k) = 2^{-(i-1)}$ for $1 \le i \le k$). Let $\Pi_{T_k} h := \mathbb{E}[h \mid \mathcal{L}(T_k)]$ denote orthogonal projection onto $\mathcal{V}_{T_k}$. Then there exists an explicit $h : \{-1, 1\}^k \to \mathbb{R}$ and $g \in \mathcal{V}_{T_k}$ such that
  $$\frac{\operatorname{Var}[\Pi_{T_k} h]}{\sum_{i=1}^k \delta_i(T_k)\,\operatorname{Inf}_i^{\rho_2}(h)} \ge \frac{(\operatorname{Cov}[g, h])^2}{\operatorname{Var}[g]\sum_{i=1}^k \delta_i(T_k)\,\operatorname{Inf}_i^{\rho_2}(h)} > \frac{k}{4}.$$

---

### Proof of Theorem 3

**Proof of Part (a).** Set $q := 1 - p$. In $T_m^{\mathrm{FR}}$, the leaf probabilities are $\mu(\ell^+_j) = \frac{1}{2} q^j p$, $\mu(\ell^-_j) = \frac{1}{2} q^{m-1-j} p$ ($0 \le j \le m - 1$), and $\mu(\ell^+_m) = \mu(\ell^-_m) = \frac{1}{2} q^m$, which sum to $1$. By symmetry ($b_j := a_{m-1-j}$ on $\ell^-_j$ and $a_m$ on $\ell^-_m$), the two branches have identical marginal distributions, so
$$\mathbb{E}[f] = q^m a_m + \sum_{j=0}^{m-1} q^j p\,a_j, \qquad \operatorname{Var}[f] = q^m (a_m - \mathbb{E}[f])^2 + \sum_{j=0}^{m-1} q^j p\,(a_j - \mathbb{E}[f])^2.$$
The coordinate revealments are $\delta_0(T_m^{\mathrm{FR}}) = 1$ and $\delta_{y_r}(T_m^{\mathrm{FR}}) = \frac{1}{2}(q^r + q^{m-1-r})$ for $0 \le r \le m - 1$. The exact $\rho_2$-influences are:
- For $x_0$: resampling $x_0$ flips $x_0$ with probability $\frac{1}{2}$, so $\operatorname{Inf}_0^{\rho_2}(f) = \frac{1}{4}\mathbb{E}_y[(f(0, y) - f(1, y))^2]$. Partitioning $y \in \{0, 1\}^m$ by the leftmost $1$ (at $j_1$) and rightmost $1$ (at $j_2 \ge j_1$)—noting the all-zero input gives $f(0, \mathbf{0}) = f(1, \mathbf{0}) = a_m$—yields
  $$\operatorname{Inf}_0^{\rho_2}(f) = \frac{1}{4}\!\left[\sum_{j=0}^{m-1} p q^{m-1}(a_j - a_{m-1-j})^2 + \sum_{0 \le j_1 < j_2 \le m-1} p^2 q^{j_1 + m - 1 - j_2}(a_{j_1} - a_{m-1-j_2})^2\right].$$
- For $y_r$ ($0 \le r \le m - 1$): rerandomizing $y_r$ produces $(0, 1)$ or $(1, 0)$ with total probability $2 p q$, contributing $\frac{1}{2} \cdot 2 p q = p q$ times the squared jump when $y_r$ is changed from $1$ to $0$. On branch $x_0 = 0$ (weight $\frac{1}{2}$), $y_r$ is queried iff $y_0 = \cdots = y_{r-1} = 0$ (prob $q^r$); changing $y_r$ from $1$ to $0$ moves the output from $a_r$ to $a_s$ ($s > r$, conditional prob $q^{s-r-1} p$) or to $a_m$ (conditional prob $q^{m-1-r}$). On branch $x_0 = 1$ (weight $\frac{1}{2}$), reversing indices replaces $r$ by $m - 1 - r$. Thus
  $$\operatorname{Inf}_{y_r}^{\rho_2}(f) = \frac{1}{2} I_r + \frac{1}{2} I_{m-1-r}, \qquad I_r := p q^m (a_r - a_m)^2 + \sum_{s=r+1}^{m-1} p^2 q^s (a_r - a_s)^2.$$
Evaluating these closed-form rational expressions exactly over $\mathbb{Q}$ (as verified in `verify.py` Suite 5, including direct brute-force verification over all $2^9 = 512$ inputs for $m = 8$ and all $2^4 = 16$ inputs for $m = 3$) establishes all four rational lower bounds. $\square$

---

**Proof of Part (b).** On uniform $\{-1, 1\}^k$, every centered function $u \in L^2_0(\Omega)$ expands in the Walsh–Fourier basis $\{\chi_S : \emptyset \ne S \subseteq [k]\}$ as $u = \sum_{S \ne \emptyset} \hat{u}(S)\chi_S$. The weighted Laplacian $\mathcal{L}_{T_k} := \sum_{i=1}^k \delta_i(T_k) D_i$ acts diagonally on $L^2_0(\Omega)$ with strictly positive eigenvalues $\lambda_S := \sum_{i \in S} \delta_i(T_k) = \sum_{i \in S} 2^{-(i-1)} > 0$, so $\langle u, \mathcal{L}_{T_k} u \rangle = \sum_{i=1}^k \delta_i(T_k)\operatorname{Inf}_i^{\rho_2}(u) = \sum_{S \ne \emptyset} \lambda_S \hat{u}(S)^2$.

Let $g(x) := \prod_{i=1}^k \frac{1 - x_i}{2} = \mathbf{1}\{x = (-1, \dots, -1)\} \in \mathcal{V}_{T_k}$ (the indicator of the unique all-negative leaf of $T_k$), and let $g_0 := g - \mathbb{E}[g] \in \mathcal{V}_{T_k} \cap L^2_0(\Omega)$. Then $\operatorname{Var}[g] = \|g_0\|_2^2 = 2^{-k}(1 - 2^{-k}) < 2^{-k}$, and for every nonempty $S \subseteq [k]$, $\hat{g}_0(S) = (-1)^{|S|} 2^{-k}$, so $\hat{g}_0(S)^2 = 2^{-2k}$.

Define $h := \mathcal{L}_{T_k}^{-1} g_0 = \sum_{S \ne \emptyset} \lambda_S^{-1} \hat{g}_0(S)\chi_S \in L^2_0(\Omega)$. Then
$$\sum_{i=1}^k \delta_i(T_k)\,\operatorname{Inf}_i^{\rho_2}(h) = \langle h, \mathcal{L}_{T_k} h \rangle = \langle g_0, \mathcal{L}_{T_k}^{-1} g_0 \rangle = \sum_{\emptyset \ne S \subseteq [k]} \frac{2^{-2k}}{\lambda_S},$$
and $\operatorname{Cov}[g, h] = \langle g_0, h \rangle = \langle g_0, \mathcal{L}_{T_k}^{-1} g_0 \rangle$. Since $g_0 \in \mathcal{V}_{T_k}$ satisfies $\Pi_{T_k} g_0 = g_0$ and $\Pi_{T_k}$ is self-adjoint, Cauchy–Schwarz gives
$$\operatorname{Var}[\Pi_{T_k} h] = \|\Pi_{T_k} h\|_2^2 \ge \frac{\langle g_0, \Pi_{T_k} h \rangle^2}{\|g_0\|_2^2} = \frac{(\operatorname{Cov}[g, h])^2}{\operatorname{Var}[g]} = \frac{\langle g_0, \mathcal{L}_{T_k}^{-1} g_0 \rangle^2}{\operatorname{Var}[g]}.$$
Partition all nonempty subsets $S \subseteq [k]$ by their minimum element $j := \min(S) \in \{1, \dots, k\}$. For each fixed $j$, there are exactly $2^{k - j}$ subsets $S$ with $\min(S) = j$, and every such subset satisfies
$$\lambda_S = \sum_{i \in S} 2^{-(i-1)} \le \sum_{i=j}^k 2^{-(i-1)} = 2^{-(j-2)}\big(1 - 2^{-(k-j+1)}\big) < 2^{-(j-2)} = 4 \cdot 2^{-j},$$
whence $\lambda_S^{-1} > 2^j / 4$. Summing over $j = 1, \dots, k$ gives
$$\langle g_0, \mathcal{L}_{T_k}^{-1} g_0 \rangle = \sum_{j=1}^k \sum_{\substack{S \subseteq [k] \\ \min(S) = j}} \frac{2^{-2k}}{\lambda_S} > \sum_{j=1}^k 2^{k - j} \cdot \frac{2^j}{4} \cdot 2^{-2k} = \frac{k}{4}\cdot 2^{-k} > \frac{k}{4}\,\operatorname{Var}[g].$$
Dividing by $\langle h, \mathcal{L}_{T_k} h \rangle = \langle g_0, \mathcal{L}_{T_k}^{-1} g_0 \rangle$ yields
$$\frac{\operatorname{Var}[\Pi_{T_k} h]}{\sum_{i=1}^k \delta_i(T_k)\,\operatorname{Inf}_i^{\rho_2}(h)} \ge \frac{(\operatorname{Cov}[g, h])^2}{\operatorname{Var}[g]\sum_{i=1}^k \delta_i(T_k)\,\operatorname{Inf}_i^{\rho_2}(h)} = \frac{\langle g_0, \mathcal{L}_{T_k}^{-1} g_0 \rangle}{\operatorname{Var}[g]} > \frac{k}{4}. \qquad \square$$

---

## 6. Exact Verification Summary

The accompanying pure-stdlib verifier `verify.py` (using only exact `int` and `fractions.Fraction`, with zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, and zero `random`) independently checks six non-tautological suites:

1. **Suite 1 (Lemma 2.4 & Theorem 1 intermediate steps on exact mixed-alphabet DDTs & RDT):** Exhaustively checks pointwise Lemma 2.4(2)–(4) over a $41 \times 41$ rational grid, verifies every intermediate step of Lemma 2.3 and Theorem 1(b)–(c) (Law of Total Variance, Efron–Stein $\epsilon_1 \le R_H/\tau$, exact `Fraction` averaged $L^1$-covariance OSSS on $T_{x_H}$, Lemma 2.3 support, double Cauchy–Schwarz, $6\sqrt{k-1}$, $8\Delta(T)$, $8k\delta_{\max}(T)$, and Corollary 1) on four non-trivial DDTs (OSSS Figure 1, biased $k=5$ Forward-vs-Reverse with exact rational $\tau = 1/3$, mixed binary/ternary with a zero-probability atom, and unbalanced biased $k=5$), and checks a genuine 3-tree randomized $\mathrm{Maj}_3$ RDT.
2. **Suite 2 (Theorem 2(a)–(b): Ordered DDTs and Depth-$2$ / 2-Stage Non-Adaptive Trees):** Tests co-ordered pairs $(T_g, T_h)$ (including non-separated $\mathrm{Maj}_5$, asymmetric thresholds, variable-skipping ordered trees on biased $\{0, 1\}^5$, and non-uniform ternary ordered trees on $\{0, 1, 2\}^3$) checking $(\operatorname{Cov}[g, h])^2 \le S(T_g, h) S(T_h, g)$ and $\operatorname{Var}[f] \le R(T, f)$, and verifies biased 2-stage non-adaptive trees on $\{0, 1, 2\} \times \{0, 1\}^3$ and depth-$2$ DDTs on $\{0, 1, 2\} \times \{0, 1\}^2$.
3. **Suite 3 (Theorem 2(c): Level-$r$ Martingale & Fixed-Degree Bounds):** Verifies OSSS Figure 1's exact parameters ($\operatorname{Var}[f] = 3/2$, $\delta = (1, 3/4, 3/4)$, $\operatorname{Inf}^{\rho_2} = (1/8, 7/8, 7/8)$, $R = 23/16$, exact ANOVA degree $2$, and $\operatorname{Var}[f] \le 2 R$), and on a non-ordered biased depth-$4$ DDT on $\{0, 1\}^4$ independently computes all $16$ exact ANOVA components $f^{=S}$, verifies Lemma 2.1 orthogonality and identities, checks the exact pointwise combinatorial identity $\sum_{i \in S} \mathbf{1}\{Q_{T_{< i}} \cap (S \setminus \{i\}) \neq \emptyset\} = (r - 1)\mathbf{1}\{Q_T \cap S \neq \emptyset\}$ and exact martingale second-moment bound (8) for $r = 1, 2, 3, 4$, and verifies the degree-$4$ bound $\operatorname{Var}[f] \le 10 R$.
4. **Suite 4 (Theorem 2(d): Exact Root Decomposition & 2-Branch Barrier):** Verifies the exact root decomposition identities for $\operatorname{Var}[f]$ and $R(T, f)$ on a non-uniform ternary-root DDT over $\{0, 1, 2\} \times \{0, 1\}^3$ and checks $\operatorname{Var}[f] \le 2\,R(T, f)$ on a 2-branch uniform-root separated-subtree DDT.
5. **Suite 5 (Theorem 3(a)–(b): Lower Bound Witnesses & Projection Refutation):** Independently cross-checks the closed-form rational formulas for $T_m^{\mathrm{FR}}$ against full brute-force $2^{m+1}$-input enumeration for $m = 3$ ($p = 4/5$) and $m = 8$ ($p = 1/2$), verifies all four exact rational witnesses ($> 1.1327$, $> 1.1706$, $> 1.1774$, $> 1.1844$) alongside the $\le 2$ upper bound, and verifies Theorem 3(b) via exact Walsh–Fourier inversion of $\mathcal{L}_{T_k}$ on $\{-1, 1\}^k$ for $k = 1, \dots, 8$ plus direct $2^k$-input brute-force computation of $\operatorname{Var}[\Pi_{T_k} h]$ and $\langle h, \mathcal{L}_{T_k} h\rangle$ for $k = 1, \dots, 6$.
6. **Suite 6 (AST Purity Audit):** Parses `verify.py` via `ast` and verifies pure stdlib imports (`ast`, `fractions`, `itertools`, `pathlib`), zero `float`/`complex` literals or identifiers, zero `ast.Div`, zero negative `ast.Pow`, and zero `random`/`pow`.
