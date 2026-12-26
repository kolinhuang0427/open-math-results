# Proof: Every Isolated Cut-Point Language of a Nondeterministic Limit-Average Automaton Is $\omega$-Regular

**Result:** **YES** — for **both** $\liminf$ and $\limsup$ semantics.

This document resolves the open question stated in K. Chatterjee, L. Doyen, and T. A. Henzinger, *Expressiveness and Closure Properties for Quantitative Languages*, *Logical Methods in Computer Science* **6**(3:10), 2010, pp. 1–23 (§1 p. 3, §3.1 p. 10; `doi:10.2168/LMCS-6(3:10)2010`, `lmcs:1084`).

> **Disclaimer:** This proof and its accompanying pure-integer verification script [verify.py](verify.py) are **not externally peer-reviewed** and **not formalized in Lean 4**.

---

## 1. Main Theorem and Setup

**Theorem.** *Let $\mathcal{A} = \langle Q, q_I, \Sigma, \delta, \gamma \rangle$ be a finite total nondeterministic `LimAvg`-automaton with rational transition weights $\gamma : \delta \to \mathbb{Q}$, and let $\mathrm{mode} \in \{\liminf, \limsup\}$. For an infinite run $r = q_0 \sigma_1 q_1 \sigma_2 \cdots$ with weight sequence $v_i = \gamma(q_i, \sigma_{i+1}, q_{i+1})$, write*
$$\mathrm{LimAvg}^{\liminf}(v) := \liminf_{n \to \infty} \frac{1}{n} \sum_{i=0}^{n-1} v_i, \qquad \mathrm{LimAvg}^{\limsup}(v) := \limsup_{n \to \infty} \frac{1}{n} \sum_{i=0}^{n-1} v_i,$$
*and $L_{\mathcal{A}}^{\mathrm{mode}}(w) := \sup \{ \mathrm{LimAvg}^{\mathrm{mode}}(\gamma(r)) \mid r \text{ is a run of } \mathcal{A} \text{ over } w \}$ for $w \in \Sigma^\omega$. If $\eta \in \mathbb{R}$ is an isolated cut-point of $L_{\mathcal{A}}^{\mathrm{mode}}$ (i.e., there exists $\varepsilon > 0$ such that $|L_{\mathcal{A}}^{\mathrm{mode}}(w) - \eta| > \varepsilon$ for all $w \in \Sigma^\omega$), then the cut-point language*
$$L_{\ge \eta}^{\mathrm{mode}} := \bigl\{ w \in \Sigma^\omega \mid L_{\mathcal{A}}^{\mathrm{mode}}(w) \ge \eta \bigr\}$$
*is $\omega$-regular. Moreover, if a rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$ is given (in particular whenever $\eta \in \mathbb{Q}$), a nondeterministic Büchi automaton recognizing $L_{\ge \eta}^{\mathrm{mode}}$ is effectively computable.*

### 1.1. Trivial Cases and Exact Integer Normalization

If $\Sigma = \emptyset$, then $\Sigma^\omega = \emptyset$ and $L_{\ge \eta}^{\mathrm{mode}} = \emptyset$ is $\omega$-regular (and its empty NBA is trivially computable). If $\min_{e \in \delta} \gamma(e) = \max_{e \in \delta} \gamma(e) = c_0$, then $L_{\mathcal{A}}^{\mathrm{mode}}(w) = c_0$ for all $w \in \Sigma^\omega$, so $L_{\ge \eta}^{\mathrm{mode}} \in \{\emptyset, \Sigma^\omega\}$ is $\omega$-regular (and for any rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$, isolation ensures $c_0 \ge \eta \iff c_0 \ge \eta'$).

Assume henceforth that $\Sigma \neq \emptyset$ and $\min_{e \in \delta} \gamma(e) < \max_{e \in \delta} \gamma(e)$. Choose a rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$ (or take the given one for effectiveness), and set $\delta' := \varepsilon - |\eta - \eta'| > 0$. For every $w \in \Sigma^\omega$:
- $L_{\mathcal{A}}^{\mathrm{mode}}(w) \ge \eta \implies L_{\mathcal{A}}^{\mathrm{mode}}(w) > \eta + \varepsilon \ge \eta' + \delta'$;
- $L_{\mathcal{A}}^{\mathrm{mode}}(w) < \eta \implies L_{\mathcal{A}}^{\mathrm{mode}}(w) < \eta - \varepsilon \le \eta' - \delta'$.

Hence $L_{\ge \eta}^{\mathrm{mode}} = L_{\ge \eta'}^{\mathrm{mode}}$ and $|L_{\mathcal{A}}^{\mathrm{mode}}(w) - \eta'| > \delta'$ for all $w \in \Sigma^\omega$. Choose a positive integer $D \in \mathbb{N}_+$ that is a common denominator of $\eta'$ and the finite set $\{\gamma(e) : e \in \delta\}$, and define integer weights and gap parameter:
$$c(e) := D\bigl(\gamma(e) - \eta'\bigr) \in \mathbb{Z}, \qquad W := \max_{e \in \delta} |c(e)|, \qquad c_+(e) := c(e) + W \in \{0, 1, \dots, 2W\},$$
$$\varepsilon_0 := \frac{D \delta'}{2} > 0.$$
Since $\gamma$ takes at least two distinct values, so does $c$, hence $W \ge 1$. For every infinite run $\rho$ and word $w \in \Sigma^\omega$,
$$L_c^{\mathrm{mode}}(w) = D\bigl(L_{\mathcal{A}}^{\mathrm{mode}}(w) - \eta'\bigr) \in [-W, W], \qquad L_{c_+}^{\mathrm{mode}}(w) = L_c^{\mathrm{mode}}(w) + W \in [0, 2W].$$
By isolation, for **all** $w \in \Sigma^\omega$:
$$|L_c^{\mathrm{mode}}(w)| > 2\varepsilon_0 \qquad \bigl(\text{equivalently } |L_{c_+}^{\mathrm{mode}}(w) - W| > 2\varepsilon_0\bigr),$$
and $L_{\ge \eta}^{\mathrm{mode}} = \{w \in \Sigma^\omega : L_c^{\mathrm{mode}}(w) > 2\varepsilon_0\} = \{w \in \Sigma^\omega : L_c^{\mathrm{mode}}(w) \ge 0\}$. Because $\Sigma^\omega \neq \emptyset$, picking any $w \in \Sigma^\omega$ yields $2\varepsilon_0 < |L_c^{\mathrm{mode}}(w)| \le W$, hence
$$0 < \varepsilon_0 < \frac{W}{2} \qquad \text{and} \qquad W - 2\varepsilon_0 > 0.$$

Let $Q_0 := |Q| \ge 1$ and $M := Q_0!$. For any finite run $\rho = q_0 e_1 q_1 \cdots e_\ell q_\ell$ ($\ell \ge 0$), write:
- $W(\rho) := \sum_{t=1}^{\ell} c(e_t)$ (net $c$-weight), $W_+(\rho) := \sum_{t=1}^{\ell} c_+(e_t) = W(\rho) + W\ell$ (net $c_+$-weight),
- $P(\rho) := \min_{0 \le j \le \ell} \sum_{t=1}^{j} c(e_t) \le 0$ (minimum prefix $c$-weight),
- $S(\rho) := \min_{0 \le i \le \ell} \sum_{t=i+1}^{\ell} c(e_t) \le 0$ (minimum suffix $c$-weight),
- $D(\rho) := \min_{0 \le i \le j \le \ell} \sum_{t=i+1}^{j} c(e_t) \le 0$ (minimum subsegment $c$-weight; $-D(\rho)$ is the maximum energy drop of $\rho$).

We have $D(\rho) \le P(\rho) \le 0$, $D(\rho) \le S(\rho) \le 0$, $D(\rho) \le W(\rho)$, and $D(\rho) \ge -W\ell$. For concatenated runs $\rho_1 \rho_2$:
$$W(\rho_1 \rho_2) = W(\rho_1) + W(\rho_2), \qquad D(\rho_1 \rho_2) = \min\bigl(D(\rho_1),\; D(\rho_2),\; S(\rho_1) + P(\rho_2)\bigr).$$
In particular, if $\rho = \rho_1 \rho_2 \cdots \rho_m \rho_{m+1}$ where $W(\rho_j) \ge 0$ for all $1 \le j \le m$ and $D(\rho_j) \ge -D_0$ for all $1 \le j \le m + 1$ (with $D_0 \ge 0$), then for any indices $i \le j'$ lying in pieces $a \le b$: if $a = b$ the subsegment sum is $\ge D(\rho_a) \ge -D_0$; if $a < b$, all intermediate pieces $a < t < b$ lie in $\{1, \dots, m\}$ and have $W(\rho_t) \ge 0$, so the subsegment sum is $\ge S(\rho_a) + 0 + P(\rho_b) \ge -2D_0$. Hence
$$D(\rho) \ge -2 D_0.$$

### 1.2. Transition Monoid, Linked Pairs, and the Candidate $\omega$-Regular Language $R$

Let $\mathcal{M} := \mathbb{B}^{Q \times Q}$ be the finite monoid of $Q \times Q$ Boolean matrices under Boolean matrix multiplication ($|\mathcal{M}| = 2^{Q_0^2}$), and let $h : \Sigma^* \to \mathcal{M}$ be the monoid morphism defined by
$$(p, q) \in h(x) \iff \exists \text{ run } p \xrightarrow{x} q \text{ in } \mathcal{A}$$
(with $h(\varepsilon) = I$, the identity matrix). For $p \in \Sigma^*$, set $S(p) := \{q \in Q : (q_I, q) \in h(p)\}$. Since $\delta$ is total, $S(p) \neq \emptyset$ for every $p \in \Sigma^*$. For $S \subseteq Q$ and $A \in \mathcal{M}$, write $SA := \{q' \in Q : \exists q \in S,\; (q, q') \in A\}$. Because finite prefixes contribute $0$ to both $\liminf$ and $\limsup$ averages and $S(p)$ is finite, $L_c^{\mathrm{mode}}(p w') = \max_{q \in S(p)} L_{c, q}^{\mathrm{mode}}(w')$ (where $L_{c, q}^{\mathrm{mode}}$ denotes the language starting from state $q$) depends only on $S(p)$ and $w'$.

Call $(S, E)$ a **linked pair** if $S = S(p)$ for some $p \in \Sigma^*$, $E = h(x)$ for some $x \in \Sigma^+$, $E^2 = E$, and $SE = S$. For each linked pair $(S, E)$, define the regular languages
$$P_S := \{p \in \Sigma^* : S(p) = S\} \subseteq \Sigma^*, \qquad L_E := \{x \in \Sigma^+ : h(x) = E\} \subseteq \Sigma^+$$
(note $\varepsilon \notin L_E$). For any $p \in \Sigma^*$ and $x \in \Sigma^+$, write $\mu_{\max}(S(p), x)$ (resp. $\mu_{\max}^+(S(p), x) = \mu_{\max}(S(p), x) + W$) for the maximum $c$-mean (resp. $c_+$-mean) of a simple $x$-cycle $q \xrightarrow{x^r} q$ with $1 \le r \le Q_0$ and $q \in \bigcup_{t \ge 0} S(p x^t)$. Such a cycle always exists by totality of $\delta$ and pigeonhole on the first $Q_0 + 1$ boundary states of any run on $p x^\omega$.

**Fact 1 (Exact value on ultimately periodic words).** *For all $p \in \Sigma^*$ and $x \in \Sigma^+$,*
$$L_c^{\liminf}(p x^\omega) = L_c^{\limsup}(p x^\omega) = \mu_{\max}(S(p), x).$$
*When $(S, E)$ is linked, $p \in P_S$, and $x \in L_E$, we have $S(p x^t) = S E^t = S$ for all $t \ge 0$, so every $x$-boundary state of every run on $p x^\omega$ lies in $S$.*

*Proof.* Reaching a state $q \in S(p x^t)$ attaining $\mu_{\max}(S(p), x)$ via $q_I \xrightarrow{p x^t} q$ and repeating its simple $x$-cycle forever gives an ultimately periodic run whose $\liminf$ and $\limsup$ both equal $\mu_{\max}(S(p), x)$. Conversely, for any infinite run $\rho$ on $p x^\omega$, maintain a stack of visited states at $x$-boundaries after $p$: whenever a state repeats, pop the resulting simple $x$-cycle (of length $r \in \{1, \dots, Q_0\}$ copies of $x$, starting at a state in $\bigcup_{t \ge 0} S(p x^t)$). At any prefix length $n = |p| + m|x| + s$ ($0 \le s < |x|$), at most $Q_0 - 1$ copies of $x$ remain on the stack, so the non-cycle steps contribute at most $2W(|p| + (Q_0 - 1)|x| + s) \le 2W(|p| + Q_0|x|)$ in $c_+$-weight, while the peeled cycles have total length $\le m|x|$ and each has $c_+$-mean $\le \mu_{\max}^+(S(p), x)$ (which is $\ge 0$). Hence
$$W_+(\rho[0..n]) \le 2W(|p| + Q_0|x|) + \mu_{\max}^+(S(p), x) \cdot m|x|.$$
Dividing by $n$ and taking $\limsup_{n \to \infty}$ yields $L_{c_+}^{\limsup}(p x^\omega) \le \mu_{\max}^+(S(p), x)$, so $L_c^{\liminf}(p x^\omega) \le L_c^{\limsup}(p x^\omega) \le \mu_{\max}(S(p), x)$. $\square$

Call a linked pair $(S, E)$ **good** if there exists $x \in L_E$ (and $p \in P_S$) with $L_c^{\mathrm{mode}}(p x^\omega) > 2\varepsilon_0$ (equivalently $\mu_{\max}(S, x) > 2\varepsilon_0$, which is independent of `mode` and of $p \in P_S$). Define
$$R := \bigcup_{(S, E) \text{ good}} P_S \cdot L_E^\omega.$$
Since there are finitely many linked pairs and $P_S \subseteq \Sigma^*$, $L_E \subseteq \Sigma^+$ are regular (recognized by the finite transition-monoid automaton for $h$), $R$ is $\omega$-regular.

---

## 2. Core Lemmas Common to Both Semantics (`liminf` and `limsup`)

### Lemma 1 (Idempotent Monochromaticity)

*Let $\mathrm{mode} \in \{\liminf, \limsup\}$, let $(S, E)$ be a linked pair with $p \in P_S$, and let $x, y \in L_E$. If $L_c^{\mathrm{mode}}(p x^\omega) > 2\varepsilon_0$, then $L_c^{\mathrm{mode}}(p y^\omega) > 2\varepsilon_0$.*

*Proof.* Suppose for contradiction that $L_c^{\mathrm{mode}}(p y^\omega) < -2\varepsilon_0$ (by isolation), i.e., $L_{c_+}^{\mathrm{mode}}(p y^\omega) < W - 2\varepsilon_0$. Choose an integer $N > \frac{4W(Q_0 + 2)}{\varepsilon_0}$ (since $\varepsilon_0 < W/2$ and $Q_0 \ge 1$, $N \ge 25$). For each $b \in \{1, \dots, N^2\}$, define the ultimately periodic word
$$w_b := p \bigl(x^{N M |y|} y^{b M |x|}\bigr)^\omega, \qquad \text{period } P_b := (N + b) M |x| |y|.$$

1. **Lower bound at $b = 1$:** By Fact 1, $\mu_{\max}^+(S, x) = L_{c_+}^{\mathrm{mode}}(p x^\omega) > W + 2\varepsilon_0$, so there exists a simple $x$-cycle $C' = (q' \xrightarrow{x^{r'}} q')$ with $q' \in S$, $1 \le r' \le Q_0$, and $c_+$-mean $> W + 2\varepsilon_0$. Since $(q', q') \in h(x^{r'}) = E^{r'} = E = h(y)$, there exists a finite run $q' \xrightarrow{y} q'$ (of $c_+$-weight $\ge 0$). Starting with $q_I \xrightarrow{p} q'$ and per period repeating $C'$ exactly $N M |y| / r' \in \mathbb{N}_+$ times (since $r' \mid M = Q_0!$) followed by $(q' \xrightarrow{y} q')$ repeated $M |x|$ times produces an ultimately periodic run on $w_1$ whose $\liminf$ and $\limsup$ both equal its period mean:
   $$> \frac{N}{N + 1}(W + 2\varepsilon_0) = W + 2\varepsilon_0 - \frac{W + 2\varepsilon_0}{N + 1} > W + 2\varepsilon_0 - \frac{2W}{N + 1} > W + \varepsilon_0$$
   (using $2\varepsilon_0 < W$ and $\frac{2W}{N+1} < \frac{\varepsilon_0}{2} < \varepsilon_0$). By isolation ($|L_{c_+}^{\mathrm{mode}}(w_1) - W| > 2\varepsilon_0$), we have $L_{c_+}^{\mathrm{mode}}(w_1) > W + 2\varepsilon_0$.

2. **Upper bound at $b = N^2$:** Let $\rho$ be any run on $w_{N^2}$ and let $n = |p| + k P_{N^2} + s$ with $k \ge 0$ and $0 \le s < P_{N^2}$. Because $S(p) = S$, $h(x) = h(y) = E$, and $SE = S$, every boundary between copies of $x$ and $y$ lies in $S$. By Fact 1, every simple $y$-cycle $q_a \xrightarrow{y^r} q_a$ ($q_a \in S$, $1 \le r \le Q_0$) has $c_+$-mean $\le \mu_{\max}^+(S, y) = L_{c_+}^{\mathrm{mode}}(p y^\omega) < W - 2\varepsilon_0$. Peeling simple $y$-cycles in each of the $k$ full $y$-blocks leaves at most $Q_0 - 1$ copies of $y$ per block, and in the partial period $s$ leaves at most $N M |x| |y| + (Q_0 - 1)|y|$ non-cycle steps plus $< |y|$ tail steps, while the peeled cycles have total length $\le k N^2 M |x| |y| + s \le n$. Since $W - 2\varepsilon_0 > 0$:
   $$W_+(\rho[0..n]) \le 2W|p| + (k + 1)\bigl(2W N M |x| |y| + 2W Q_0 |y|\bigr) + (W - 2\varepsilon_0) n.$$
   Dividing by $n \ge k(N + N^2)M|x||y|$ (for $k \ge 1$) and taking $\limsup_{n \to \infty}$ uniformly over all runs $\rho$:
   $$L_{c_+}^{\mathrm{mode}}(w_{N^2}) \le L_{c_+}^{\limsup}(w_{N^2}) \le W - 2\varepsilon_0 + \frac{2W}{N + 1} + \frac{2W Q_0}{(N + N^2)M|x|} < W - 2\varepsilon_0 + \frac{2W(Q_0 + 1)}{N} < W - \varepsilon_0.$$
   Hence $L_{c_+}^{\mathrm{mode}}(w_{N^2}) < W - 2\varepsilon_0$ by isolation.

3. **Cycle-insertion step ($b \to b + 1$, $1 \le b < N^2$):** Assume $L_{c_+}^{\mathrm{mode}}(w_b) > W + 2\varepsilon_0$, and choose a run $\rho$ on $w_b$ with $\mathrm{LimAvg}_{c_+}^{\mathrm{mode}}(\rho) > W + 2\varepsilon_0$. In each period $k \ge 0$, the $y$-block contains $b M |x| \ge Q_0$ copies of $y$, so by pigeonhole $\rho$ traverses a simple $y$-cycle $C_k$ of length $r_k \in \{1, \dots, Q_0\}$ (in copies of $y$) inside period $k$. Inserting $M |x| / r_k \in \mathbb{N}_+$ copies of $C_k$ at its start in period $k$ adds exact length $M |x| |y|$ and $c_+$-weight $\ge 0$ per period, yielding a run $\rho'$ on $w_{b+1}$.
   For any prefix length $n' = |p| + k P_{b+1} + s'$ ($0 \le s' < P_{b+1}$) of $\rho'$, collapsing all inserted segments in periods $0, \dots, k - 1$ (and in period $k$, collapsing to the insertion start if $n'$ falls inside the inserted segment, or collapsing the full insertion if $n'$ falls after it) yields a position $n \in [|p| + k P_b, |p| + (k + 1) P_b)$ of $\rho$ with $n' - n \le (k + 1) M |x| |y|$. Because every edge has $c_+(e) \ge 0$, even a partial prefix of an inserted segment has weight $\ge 0$, so $W_+(\rho'[0..n']) \ge W_+(\rho[0..n])$. Since $n \ge k P_b = k(N + b)M|x||y|$, for $k \ge 1$:
   $$\frac{n'}{n} \le \frac{N + b + 1}{N + b} + \frac{1}{k(N + b)}.$$
   - For $\mathrm{mode} = \liminf$, $n' \to \infty$ forces $k, n \to \infty$, yielding $\mathrm{LimAvg}_{c_+}^{\liminf}(\rho') \ge \frac{N+b}{N+b+1} \mathrm{LimAvg}_{c_+}^{\liminf}(\rho)$.
   - For $\mathrm{mode} = \limsup$, mapping a sequence $n_j \to \infty$ realizing $\limsup W_+(\rho[0..n_j])/n_j$ to the corresponding positions $n'_j$ in $\rho'$ (retaining all insertions up to and including period $k_j$ if $n_j$ is at or after its insertion point) yields $W_+(\rho'[0..n'_j]) \ge W_+(\rho[0..n_j])$ and $n'_j - n_j \le (k_j + 1)M|x||y|$, hence $\mathrm{LimAvg}_{c_+}^{\limsup}(\rho') \ge \frac{N+b}{N+b+1} \mathrm{LimAvg}_{c_+}^{\limsup}(\rho)$.

   In both modes (using $b \ge 1$ and $2\varepsilon_0 < W$):
   $$L_{c_+}^{\mathrm{mode}}(w_{b+1}) > \frac{N + b}{N + b + 1}(W + 2\varepsilon_0) > W + 2\varepsilon_0 - \frac{2W}{N + 2} > W + \varepsilon_0,$$
   so $L_{c_+}^{\mathrm{mode}}(w_{b+1}) > W + 2\varepsilon_0$ by isolation.

Inducting from $b = 1$ to $b = N^2$ contradicts (2). $\square$

### Proposition 1 ($L_{\ge \eta}^{\mathrm{mode}} \subseteq R$ for Both Modes)

*For $\mathrm{mode} \in \{\liminf, \limsup\}$, $L_{\ge \eta}^{\mathrm{mode}} \subseteq R$.*

*Proof.* Let $w \in L_{\ge \eta}^{\mathrm{mode}}$, so $L_{c_+}^{\limsup}(w) \ge L_{c_+}^{\mathrm{mode}}(w) > W + 2\varepsilon_0$. Pick $\varepsilon' > 0$ and a run $\rho$ on $w$ with $\limsup_{n \to \infty} W_+(\rho[0..n])/n > W + 2\varepsilon_0 + \varepsilon'$, and pick $0 < m_1 < m_2 < \cdots$ with $W_+(\rho[0..m_k])/m_k > W + 2\varepsilon_0 + \varepsilon'$. Thinning to constant $(S(w[0..m_k)), \rho_{m_k}) = (S, q)$ (so $q \in S$) and applying Infinite Ramsey's Theorem to the finite coloring $\{i, j\} \mapsto h(w[m_i..m_j)) \in \mathcal{M}$ ($i < j$) yields $i_1 < i_2 < \cdots$ with constant $E \in \mathcal{M}$. Then $E^2 = h(w[m_{i_1}..m_{i_2})) h(w[m_{i_2}..m_{i_3})) = h(w[m_{i_1}..m_{i_3})) = E$ and $SE = S(w[0..m_{i_1})) h(w[m_{i_1}..m_{i_2})) = S(w[0..m_{i_2})) = S$, so $(S, E)$ is linked. Setting $p := w[0..m_{i_1}) \in P_S$ and $x_t := w[m_{i_t}..m_{i_{t+1}}) \in L_E$ gives $w = p x_1 x_2 \cdots \in P_S \cdot L_E^\omega$. Choosing $t > 1$ with $2W m_{i_1} < \varepsilon' m_{i_t}$ and setting $y := w[m_{i_1}..m_{i_t}) = x_1 \cdots x_{t-1} \in L_E$, the length-$1$ simple $y$-cycle $\rho[m_{i_1}..m_{i_t}]$ ($q \xrightarrow{y} q$) has $c_+$-weight
$$W_+(\rho[0..m_{i_t}]) - W_+(\rho[0..m_{i_1}]) > (W + 2\varepsilon_0 + \varepsilon')m_{i_t} - 2W m_{i_1} > (W + 2\varepsilon_0)m_{i_t} > (W + 2\varepsilon_0)(m_{i_t} - m_{i_1}).$$
Hence $\mu_{\max}^+(S, y) > W + 2\varepsilon_0$, so $(S, E)$ is good and $w \in R$. $\square$

---

## 3. Complete Proof for `limsup` Semantics ($R \subseteq L_{\ge \eta}^{\limsup}$)

Assume $\eta$ is isolated for $L_{\mathcal{A}}^{\limsup}$, and let $w = p x_1 x_2 \cdots \in P_S \cdot L_E^\omega$ with $(S, E)$ good. For $u \in \Sigma^+$ and $(q_1, q_2) \in h(u)$, let $a_u^+(q_1, q_2) := \max \{W_+(\rho) : \rho : q_1 \xrightarrow{u} q_2\} / |u| \in [0, 2W]$. Set $\delta := \varepsilon_0 / 4$ and cover $[0, 2W]$ by finitely many intervals of length $\le \delta$. Color pairs $\{i, j\}$ ($1 \le i < j$) by the interval indices of $a_{y_{i, j}}^+(q_1, q_2)$ for all $(q_1, q_2) \in E$, where $y_{i, j} := x_i \cdots x_{j-1} \in L_E$. Infinite Ramsey's Theorem produces $i_1 < i_2 < \cdots$ and $A \in [0, 2W]^E$ with $|a_{y_{i_s, i_t}}^+(q_1, q_2) - A(q_1, q_2)| \le \delta$ for all $1 \le s < t$ and $(q_1, q_2) \in E$.

Pick $t_3 > 2$ with $|y_{i_2, i_{t_3}}| \ge \frac{2W}{\delta} |y_{i_1, i_2}|$, and put $u := y_{i_1, i_2}$, $v := y_{i_2, i_{t_3}}$ (so $uv = y_{i_1, i_{t_3}}$). For any $(q_a, q_b), (q_b, q_c) \in E$, concatenating any run $q_a \xrightarrow{u} q_b$ ($c_+$-weight $\ge 0$) with a maximum-weight run $q_b \xrightarrow{v} q_c$ gives
$$a_{uv}^+(q_a, q_c) \ge \frac{|v| a_v^+(q_b, q_c)}{|u| + |v|} = a_v^+(q_b, q_c) - \frac{|u|}{|u| + |v|} a_v^+(q_b, q_c) \ge a_v^+(q_b, q_c) - \frac{|u|}{|v|} \cdot 2W \ge a_v^+(q_b, q_c) - \delta,$$
so $A(q_a, q_c) \ge a_{uv}^+(q_a, q_c) - \delta \ge a_v^+(q_b, q_c) - 2\delta \ge A(q_b, q_c) - 3\delta$.

By Lemma 1 and Fact 1 on $z := y_{i_1, i_2} \in L_E$, there exists a simple $z$-cycle $q_0 \xrightarrow{z} q_1 \xrightarrow{z} \cdots \xrightarrow{z} q_r = q_0$ ($1 \le r \le Q_0$, $q_j \in S$, $(q_j, q_{j+1}) \in E$) with $\frac{1}{r} \sum_{j=0}^{r-1} a_z^+(q_j, q_{j+1}) > W + 2\varepsilon_0$, hence $\frac{1}{r} \sum_{j=0}^{r-1} A(q_j, q_{j+1}) > W + 2\varepsilon_0 - \delta$. For each $j$, if $r = 1$ then $A(q_{j+1}, q_{j+1}) = A(q_j, q_{j+1})$; if $r \ge 2$ then $(q_{j+1}, q_j) \in E^{r-1} = E$, so applying the inequality above to $(q_{j+1}, q_j, q_{j+1})$ gives $A(q_{j+1}, q_{j+1}) \ge A(q_j, q_{j+1}) - 3\delta$. Averaging over $j$ yields some $q^* \in S$ with $(q^*, q^*) \in E$ and $A(q^*, q^*) > W + 2\varepsilon_0 - 4\delta = W + \varepsilon_0$. Thus $z_k := y_{i_k, i_{k+1}} \in L_E$ satisfies $a_{z_k}^+(q^*, q^*) \ge A(q^*, q^*) - \delta > W + \frac{3}{4}\varepsilon_0$ for all $k \ge 1$. Setting $p' := p x_1 \cdots x_{i_1 - 1}$, we have $S(p') = S$ (equal to $S(p)$ if $i_1 = 1$, and $S E^{i_1 - 1} = S$ if $i_1 > 1$). Chaining a finite run $q_I \xrightarrow{p'} q^*$ with maximum-weight runs $q^* \xrightarrow{z_k} q^*$ ($k \ge 1$) produces an infinite run $\rho$ on $w$ with $W_+(\rho[0..n_k]) \ge (W + \frac{3}{4}\varepsilon_0)(n_k - |p'|)$ at $n_k := |p'| + |z_1 \cdots z_k| \to \infty$, hence $\mathrm{LimAvg}_{c_+}^{\limsup}(\rho) \ge W + \frac{3}{4}\varepsilon_0 > W$, so $w \in L_{\ge \eta}^{\limsup}$. Together with Proposition 1, $L_{\ge \eta}^{\limsup} = R$. $\square$

---

## 4. Complete Proof for `liminf` Semantics ($R \subseteq L_{\ge \eta}^{\liminf}$)

Assume henceforth that $\eta$ is isolated for $L_{\mathcal{A}}^{\liminf}$, so $|L_c^{\liminf}(w)| > 2\varepsilon_0$ for all $w \in \Sigma^\omega$ (with integer weights $c(e) \in \{-W, \dots, W\}$, $W \ge 1$, $0 < \varepsilon_0 < W/2$).

### 4.1. Multi-Idempotent Matrices

For any finite word $u \in \Sigma^+$ whose image $F := h(u) \in \mathcal{M}$ is idempotent ($F^2 = F$), define the set of **high-cycle states** of $u$:
$$G(u) := \Bigl\{ s \in Q : (s, s) \in F \text{ and } \exists\, r \in \{1, \dots, Q_0\},\; \exists \text{ cycle } s \xrightarrow{u^r} s \text{ with } W(s \xrightarrow{u^r} s) > r \varepsilon_0 |u| \Bigr\},$$
and let $D(u) \in \mathcal{M}$ be the diagonal Boolean matrix with $(s, s) \in D(u) \iff s \in G(u)$.

A **multi-idempotent decomposition** of a finite word $z \in \Sigma^+$ is a factorization
$$z = \alpha_0 \, u_1 \, \alpha_1 \, u_2 \, \alpha_2 \cdots u_m \, \alpha_m \qquad (m \ge 0,\; \alpha_j \in \Sigma^*,\; u_j \in \Sigma^+,\; F_j := h(u_j) = F_j^2).$$
Its associated **multi-idempotent Boolean matrix** is
$$M(z; u_1, \dots, u_m) := h(\alpha_0) \, F_1 D(u_1) F_1 \, h(\alpha_1) \, F_2 D(u_2) F_2 \, h(\alpha_2) \cdots F_m D(u_m) F_m \, h(\alpha_m) \in \mathcal{M}$$
(equal to $h(z)$ when $m = 0$). Note that $M(z; u_1, \dots, u_m) \subseteq h(z)$, and concatenating multi-idempotent decompositions of $z_1$ and $z_2$ yields a multi-idempotent decomposition of $z_1 z_2$ whose matrix is the exact Boolean product $M(z_1) \cdot M(z_2)$.

### 4.2. Lemma 2 (Multi-Idempotent Non-Nilpotency)

**Lemma 2.** *Let $(S, E)$ be a good linked pair ($p \in P_S$) under $\liminf$-isolation, and let $z = \alpha_0 u_1 \alpha_1 \cdots u_m \alpha_m \in L_E$ be any multi-idempotent decomposition of a word in $L_E$. Then the Boolean matrix $M := M(z; u_1, \dots, u_m)$ restricted to $S \times S$ is **not nilpotent** (in particular, $M \cap (S \times S) \neq \emptyset$).*

*Proof.* If $m = 0$, then $M = h(z) = E$. Since $S \neq \emptyset$ and $SE = S$, every $q \in S$ has a predecessor in $S$ under $E$; walking backwards $Q_0 + 1$ steps inside $S$ yields a cycle in $E \cap (S \times S)$, so $(E|_{S \times S})^k \neq \mathbf{0}$ for all $k \ge 1$.

Assume now $m \ge 1$, and suppose for contradiction that $(M|_{S \times S})^{Q_0} = \mathbf{0}$. For each $j \in \{1, \dots, m\}$, set $\beta_j := \varepsilon$ if $j < m$ and $\beta_m := \alpha_m$, and for each integer $k \ge 1$ define the $j$-th block
$$B_j(k) := \alpha_{j-1} u_j^k \beta_j.$$
For all $k_1, \dots, k_m \ge 1$, since $F_j^{k_j} = F_j$, we have $h(B_j(k_j)) = h(B_j(1))$ and
$$h\bigl(B_1(k_1) B_2(k_2) \cdots B_m(k_m)\bigr) = h(\alpha_0 u_1 \alpha_1 \cdots u_m \alpha_m) = h(z) = E.$$
Put $R_j := F_j h(\beta_j)$, so $h(B_j(1)) = h(\alpha_{j-1}) R_j$. For every $(q_1, q_2) \in h(B_j(1))$, define
$$\mu_j(q_1, q_2) := \max \Bigl\{ \frac{W(s \xrightarrow{u_j^r} s)}{r |u_j|} : s \in Q,\; 1 \le r \le Q_0,\; (q_1, s) \in h(\alpha_{j-1}) F_j,\; (s, s) \in F_j,\; (s, q_2) \in R_j \Bigr\}.$$
This maximum is taken over a nonempty finite set: since $h(B_j(Q_0 + 1)) = h(B_j(1))$, there is a run $q_1 \xrightarrow{\alpha_{j-1}} q' \xrightarrow{u_j^{Q_0 + 1}} q'' \xrightarrow{\beta_j} q_2$ with boundary states $s_0 = q', s_1, \dots, s_{Q_0 + 1} = q''$. By pigeonhole on $s_0, \dots, s_{Q_0}$, some $0 \le a < b \le Q_0$ satisfy $s_a = s_b =: s$. Put $r := b - a \in \{1, \dots, Q_0\}$; then $(s, s) \in F_j^r = F_j$, $(q', s) \in F_j$ (via $F_j^a = F_j$ if $a \ge 1$, or via $q' = s = s_b$ and $F_j^b = F_j$ if $a = 0$), and $(s, q'') \in F_j^{Q_0 + 1 - b} = F_j$ (since $b \le Q_0$), so $(q_1, s) \in h(\alpha_{j-1}) F_j$ and $(s, q_2) \in R_j$. Hence $\mu_j(q_1, q_2) \in [-W, W]$ is well-defined.

Let $\mathcal{Q}$ be the set of all infinite state sequences $\mathbf{q} = (q_0, q_1, q_2, \dots) \in Q^\omega$ such that $q_0 \in S$ and $(q_t, q_{t+1}) \in h(B_{(t \bmod m) + 1}(1))$ for all $t \ge 0$ (so $q_{\ell m} \in S$ for all $\ell \ge 0$, since $h(B_1(1)\cdots B_m(1)) = E$ and $SE = S$). For each $x \in (0, 1)$, set $r := 1/x > 1$ and define the geometric-block infinite word
$$w_r := p \prod_{t = 0}^{\infty} B_{(t \bmod m) + 1}\bigl(k_t(r)\bigr), \qquad k_t(r) := \max\Bigl(3 + Q_0,\; \Bigl\lfloor \frac{r^t}{|u_{(t \bmod m) + 1}|} \Bigr\rfloor\Bigr).$$
For $\mathbf{q} \in \mathcal{Q}$, $x \in (0, 1)$, and $N \ge 0$, define
$$A_N(\mathbf{q}, x) := (1 - x) \sum_{d = 0}^{N} \mu_{((N - d) \bmod m) + 1}(q_{N - d}, q_{N - d + 1}) \, x^d, \qquad g(x) := \sup_{\mathbf{q} \in \mathcal{Q}} \liminf_{N \to \infty} A_N(\mathbf{q}, x).$$

We establish four properties of $g(x)$ on $(0, 1)$:

1. **Exact identity $L_c^{\liminf}(w_{1/x}) = g(x)$ for every $x \in (0, 1)$:**
   Fix $x \in (0, 1)$ and $r = 1/x > 1$. Let $L_t := |B_{(t \bmod m) + 1}(k_t(r))|$ and $T_N := |p| + \sum_{t=0}^{N} L_t$. For all sufficiently large $t \ge t_0(r)$, $k_t(r) = \lfloor r^t / |u_j| \rfloor$, so $|L_t - r^t| \le C_0 := \max_j (|\alpha_{j-1}| + |\beta_j| + |u_j|)$. Hence $T_N = \frac{r^{N+1}}{r - 1} + O_r(N) = \frac{r^{N+1}}{r - 1}(1 + O_r(N r^{-N}))$.
   - *Upper bound ($\le$):* Let $\rho$ be any run on $w_r$, and let $\mathbf{q} \in \mathcal{Q}$ be its states at block boundaries. On block $t$ ($j = (t \bmod m) + 1$, $k = k_t(r)$), peel simple $u_j$-cycles (length $1 \le r_0 \le Q_0$ copies of $u_j$) from the $u_j^k$-segment between boundaries $s_0 = q'$ and $s_k = q''$. Every peeled cycle from boundary $a$ to $b$ ($0 \le a < b \le k$, $s_a = s_b = s$) satisfies $(s, s) \in F_j$, $(q', s) \in F_j$ (via $F_j^a$ if $a \ge 1$ or $F_j^b$ if $a = 0$), and $(s, q'') \in F_j$ (via $F_j^{k-b}$ if $b < k$ or $F_j^{k-a}$ if $b = k$), hence $(q_t, s) \in h(\alpha_{j-1})F_j$ and $(s, q_{t+1}) \in R_j$, so its $c$-mean is $\le \mu_j(q_t, q_{t+1})$. At most $|\alpha_{j-1}| + |\beta_j| + (Q_0 - 1)|u_j|$ steps remain unpeeled. Thus for all $t \ge t_0(r)$, the peeled length $P_t$ satisfies $|P_t - r^t| \le C_0'$ (independent of $t, r$), so block $t$ has $c$-weight $\le \mu_j(q_t, q_{t+1}) r^t + C_2$ for a uniform constant $C_2$ (and $O_r(1)$ for the finitely many $t < t_0(r)$). Summing over $0 \le t \le N$ and dividing by $T_N$ (using $|A_N(\mathbf{q}, x)| \le W$ and $\frac{r - 1}{r^{N+1}} r^{N - d} = (1 - x) x^d$):
     $$\frac{W(\rho[0..T_N])}{T_N} \le A_N(\mathbf{q}, x) + O_r(N r^{-N}).$$
     Taking $\liminf_{N \to \infty}$ yields $\mathrm{LimAvg}_c^{\liminf}(\rho) \le \liminf_{N \to \infty} W(\rho[0..T_N])/T_N \le \liminf_{N \to \infty} A_N(\mathbf{q}, x) \le g(x)$.
   - *Lower bound ($\ge$):* Conversely, given any $\mathbf{q} \in \mathcal{Q}$, build a run $\rho_{\mathbf{q}}$ on $w_r$ starting with $q_I \xrightarrow{p} q_0$: on each block $t$ ($j = (t \bmod m) + 1$, $k = k_t(r) \ge 3 + Q_0$), pick $s$ and a simple $u_j^{r_0}$-cycle $C$ ($1 \le r_0 \le Q_0$) realizing $\mu_j(q_t, q_{t+1})$. Set $d := \lfloor (k - 2) / r_0 \rfloor \ge 1$ and $b := k - 1 - d r_0 \in \{1, \dots, r_0\}$ (so $1 + d r_0 + b = k$). Concatenate a run $q_t \xrightarrow{\alpha_{j-1} u_j} s$ (valid since $(q_t, s) \in h(\alpha_{j-1})F_j$), $d$ copies of $C$, and a run $s \xrightarrow{u_j^b \beta_j} q_{t+1}$ (valid since $(s, q_{t+1}) \in R_j = F_j h(\beta_j) = F_j^b h(\beta_j)$). On the first $s' \in [0, L_t]$ steps of block $t$, the prefix $\alpha_{j-1} u_j$, the suffix $u_j^b \beta_j$, and any partial copy of $C$ have total length $O(1)$ (uniformly in $t, s', r$), so the weight earned is $\mu_j(q_t, q_{t+1}) s' + O(1)$. Therefore, at any intermediate position $T_{N-1} + s'$ ($0 \le s' \le L_N$, $N \ge 1$) inside block $N$:
     $$\frac{W(\rho_{\mathbf{q}}[0..T_{N-1} + s'])}{T_{N-1} + s'} = \frac{T_{N-1}}{T_{N-1} + s'} \cdot \frac{W(\rho_{\mathbf{q}}[0..T_{N-1}])}{T_{N-1}} + \frac{s'}{T_{N-1} + s'} \cdot \mu_j(q_N, q_{N+1}) + O_r(r^{-N}).$$
     Because this linear (convex) combination over $\theta = \frac{s'}{T_{N-1} + s'} \in [0, \frac{L_N}{T_N}]$ attains its minimum at an endpoint ($s' = 0$ or $s' = L_N$), we have
     $$\frac{W(\rho_{\mathbf{q}}[0..T_{N-1} + s'])}{T_{N-1} + s'} \ge \min\left(\frac{W(\rho_{\mathbf{q}}[0..T_{N-1}])}{T_{N-1}},\; \frac{W(\rho_{\mathbf{q}}[0..T_N])}{T_N}\right) - O_r(r^{-N}).$$
     Since $W(\rho_{\mathbf{q}}[0..T_N]) / T_N = A_N(\mathbf{q}, x) + O_r(N r^{-N})$, taking $\liminf$ over all $n \to \infty$ gives $\mathrm{LimAvg}_c^{\liminf}(\rho_{\mathbf{q}}) = \liminf_{N \to \infty} A_N(\mathbf{q}, x)$. Taking $\sup_{\mathbf{q} \in \mathcal{Q}}$ yields $L_c^{\liminf}(w_r) \ge g(x)$.

2. **Continuity of $g$ on $(0, 1)$:**
   For any $0 < x_1 < x_2 < 1$, any $\mathbf{q} \in \mathcal{Q}$, and any $N \ge 0$, using $|\mu_j| \le W$ and $|x_1^d - x_2^d| \le d (x_2 - x_1) x_2^{d-1}$:
   $$\bigl|A_N(\mathbf{q}, x_1) - A_N(\mathbf{q}, x_2)\bigr| \le W \sum_{d=0}^{\infty} \Bigl((x_2 - x_1) x_1^d + (1 - x_2) d(x_2 - x_1) x_2^{d-1}\Bigr) = W (x_2 - x_1) \left(\frac{1}{1 - x_1} + \frac{1}{1 - x_2}\right).$$
   Since this bound is uniform over $\mathbf{q} \in \mathcal{Q}$ and $N \ge 0$, $|g(x_1) - g(x_2)| \le \frac{2W |x_2 - x_1|}{1 - \max(x_1, x_2)}$, so $g$ is continuous on $(0, 1)$.

3. **Positive value near $x = 1$:**
   Set $C_{\mathrm{len}} := \max_j (|\alpha_{j-1}| + |\beta_j| + 2 Q_0 |u_j|)$ and pick an integer $K > \frac{2 W C_{\mathrm{len}}}{\varepsilon_0}$ with $K \ge (3 + Q_0)\max_j |u_j|$. Put $k_j := \lceil K / |u_j| \rceil$ ($j = 1, \dots, m$) and consider the ultimately periodic word $w_{\mathrm{per}} := p (B_1(k_1) \cdots B_m(k_m))^\omega$. Since $B_1(k_1) \cdots B_m(k_m) \in L_E$, Lemma 1 and Fact 1 yield a periodic run on $w_{\mathrm{per}}$ of period $P_{\mathrm{cyc}} \in \{1, \dots, Q_0\}$ copies of $B_1(k_1) \cdots B_m(k_m)$ with $c$-mean $> 2\varepsilon_0$. Let $\mathbf{q}^* \in \mathcal{Q}$ be its periodic sequence of block-boundary states (period $P := P_{\mathrm{cyc}} m$), and write $a_t := \mu_{(t \bmod m) + 1}(q_t^*, q_{t+1}^*)$. For each block $t$, its length is $\ge k_j |u_j| \ge K$, the peeled cycle length $P_t$ satisfies $|P_t - K| \le Q_0 |u_j|$ (since $K - (Q_0 - 1)|u_j| \le P_t < K + |u_j|$), and at most $|\alpha_{j-1}| + |\beta_j| + (Q_0 - 1)|u_j|$ steps remain unpeeled; hence the block run weight is at most $a_t K + W Q_0 |u_j| + W(|\alpha_{j-1}| + |\beta_j| + (Q_0 - 1)|u_j|) \le a_t K + W C_{\mathrm{len}}$ (regardless of the sign of $a_t$). Summing over one period $P$ gives $2\varepsilon_0 P K < K \sum_{t=0}^{P-1} a_t + P W C_{\mathrm{len}}$, so
   $$\frac{1}{P} \sum_{t = 0}^{P - 1} a_t > 2\varepsilon_0 - \frac{W C_{\mathrm{len}}}{K} > \frac{3}{2}\varepsilon_0.$$
   For this fixed periodic sequence $\mathbf{q}^*$, grouping indices $d = sP + j$ ($0 \le j < P$, $s \ge 0$) gives
   $$A_N(\mathbf{q}^*, x) = \frac{1 - x}{1 - x^P} \sum_{j = 0}^{P - 1} a_{(N - j) \bmod P} x^j + O(x^{N+1}).$$
   As $x \to 1^-$, $\frac{1 - x}{1 - x^P} x^j = \frac{x^j}{1 + x + \cdots + x^{P-1}} \to \frac{1}{P}$ for each $0 \le j < P$, so $\frac{1 - x}{1 - x^P} \sum_{j=0}^{P-1} a_{(N-j)\bmod P} x^j \to \frac{1}{P} \sum_{t=0}^{P-1} a_t > \frac{3}{2}\varepsilon_0$ uniformly in $N$. Choosing $x_1 \in (0, 1)$ sufficiently close to $1$ and letting $N \to \infty$ gives $g(x_1) \ge \liminf_{N \to \infty} A_N(\mathbf{q}^*, x_1) > \varepsilon_0$, hence $g(x_1) > 2\varepsilon_0$ by isolation.

4. **Negative value near $x = 0$:**
   Choose $x_0 \in (0, x_1)$ with $x_0 W < \varepsilon_0 / 2$. Let $\mathbf{q} \in \mathcal{Q}$ be arbitrary. For every $k \ge 0$, we claim there exists $t_k \in [k Q_0 m, (k + 1) Q_0 m)$ with $\mu_{(t_k \bmod m) + 1}(q_{t_k}, q_{t_k + 1}) \le \varepsilon_0$. Otherwise, for every $\ell \in [k Q_0, (k + 1) Q_0)$ and $j \in \{1, \dots, m\}$, setting $t = \ell m + (j - 1)$, there exists $s_t \in G(u_j)$ with $(q_t, s_t) \in h(\alpha_{j-1}) F_j$ and $(s_t, q_{t+1}) \in R_j$; multiplying across $j = 1, \dots, m$ yields $(q_{\ell m}, q_{(\ell + 1)m}) \in M$ for all $k Q_0 \le \ell < (k + 1) Q_0$. Since $q_{\ell m} \in S$ for all $\ell \ge 0$, we obtain $(q_{k Q_0 m}, q_{(k + 1) Q_0 m}) \in (M|_{S \times S})^{Q_0}$, contradicting $(M|_{S \times S})^{Q_0} = \mathbf{0}$.
   Evaluating at $t = t_k$:
   $$A_{t_k}(\mathbf{q}, x_0) \le (1 - x_0)\varepsilon_0 + (1 - x_0) W \sum_{d = 1}^{t_k} x_0^d \le (1 - x_0)\varepsilon_0 + x_0 W < \frac{3}{2}\varepsilon_0.$$
   Hence $\liminf_{N \to \infty} A_N(\mathbf{q}, x_0) \le \frac{3}{2}\varepsilon_0$ for every $\mathbf{q} \in \mathcal{Q}$, so $g(x_0) \le \frac{3}{2}\varepsilon_0 < 2\varepsilon_0$. By isolation, $g(x_0) < -2\varepsilon_0$.

By the Intermediate Value Theorem applied to the continuous function $g$ on $[x_0, x_1]$, there exists $x^* \in (x_0, x_1)$ with $L_c^{\liminf}(w_{1/x^*}) = g(x^*) = 0$, contradicting $|L_c^{\liminf}(w)| > 2\varepsilon_0$. $\square$

---

### 4.3. Lemma 3 (Factorization-Forest Multi-Idempotent Bounded-Drop Theorem)

Recall **Simon's Factorization Forest Theorem** (I. Simon, *Factorization forests of finite height*, *Theor. Comput. Sci.* **72**(1):65–94, 1990, Theorem 6.1; height sharpened to $3|\mathcal{M}| - 1$ by M. Kufleitner, *The height of factorization forests*, MFCS 2008, LNCS 5162, pp. 443–454): for any morphism $h : \Sigma^+ \to \mathcal{M}$ into a finite semigroup $\mathcal{M}$, every word $x \in \Sigma^+$ admits a factorization tree $T$ of height at most $H := 9|\mathcal{M}|$ (with leaves at height $0$), in which:
- every height-$0$ leaf is a single letter $\sigma \in \Sigma$;
- every internal node $x$ of height $d \ge 1$ is either **binary** ($x = x_1 x_2$, children of height $\le d - 1$) or **idempotent** ($x = x_1 x_2 \cdots x_k$, $k \ge 3$, children of height $\le d - 1$ satisfying $h(x_1) = \cdots = h(x_k) = F = F^2$).

**Lemma 3.** *Let $\mathcal{A} = \langle Q, q_I, \Sigma, \delta, c \rangle$ have integer weights $c(e) \in \{-W, \dots, W\}$ ($W \ge 1$) and fix $0 < \varepsilon_0 < W/2$. For every integer $d \ge 0$, there exist constants $\alpha_d > 0$ and $C_d > 0$ (depending only on $W, \varepsilon_0, d$, independent of $x$ and $|x|$) satisfying $\alpha_0 \ge \alpha_1 \ge \cdots$ and $C_0 \le C_1 \le \cdots$, such that for **every** word $x \in \Sigma^+$ admitting a factorization tree $T$ of height $\le d$, there exists a multi-idempotent decomposition of $x$ with matrix $\Phi(x) = M(x; w_1, \dots, w_r) \subseteq h(x)$ such that for **every** pair $(p, q) \in \Phi(x)$, there exists a finite run $\rho : p \xrightarrow{x} q$ satisfying:*
$$D(\rho) \ge -C_d \qquad \text{and} \qquad W(\rho) \ge \alpha_d |x| - C_d.$$

*Proof.* We proceed by induction on $d \ge 0$.

#### Base Case ($d = 0$)

Set $\alpha_0 := \varepsilon_0 / 2$ (note $0 < \alpha_0 < W/4$) and $C_0 := W + \alpha_0$ (note $C_0 > W$). For a leaf $x = \sigma \in \Sigma$ ($|x| = 1$), take the trivial decomposition ($r = 0$) with $\Phi(\sigma) = h(\sigma)$. Every $(p, q) \in h(\sigma)$ has a $1$-step run $\rho : p \xrightarrow{\sigma} q$ with $D(\rho) \ge -W \ge -C_0$ and $W(\rho) \ge -W = \alpha_0 |x| - C_0$.

#### Inductive Step ($d - 1 \to d$, $d \ge 1$)

Let $\alpha := \alpha_{d-1} \in (0, W/4)$ and $C := C_{d-1} > W$ be given by the induction hypothesis (which applies to all nodes of height $\le d - 1$ by monotonicity of $\alpha_0 \ge \cdots \ge \alpha_{d-1}$ and $C_0 \le \cdots \le C_{d-1}$). Define the following constants in strict non-circular order:
$$L_1 := \left\lceil \frac{2C}{\alpha} \right\rceil, \qquad M_1 := \left\lceil \frac{8 W L_1}{\varepsilon_0} \right\rceil, \qquad T_2 := \frac{4W}{\alpha}(M_1 + L_1),$$
$$U_{\max} := M_1 + T_2 + L_1, \qquad L_2 := \left\lceil \frac{8 W U_{\max}}{\alpha} \right\rceil + L_1, \qquad U_{\max}' := M_1 + T_2 + L_2,$$
$$D_{\mathrm{piece}} := \max\bigl(W U_{\max}',\; W U_{\max} + C\bigr), \qquad \alpha_d := \frac{\alpha}{8}, \qquad C_d := \max\bigl(2C,\; 2 D_{\mathrm{piece}},\; (W + \alpha_d) U_{\max}\bigr).$$
Immediately: $\alpha_d = \varepsilon_0 / (2 \cdot 8^d) \le \varepsilon_0 / 2$ and $\alpha_d < \alpha < W/4$; $C_d \ge 2C > C$; $L_1 \ge 9$; since $\varepsilon_0 < W/2$, $M_1 > 16 L_1 > 2 L_1$; and $L_2 > L_1$.

Let $x$ be a node of height $d$.

**Case 1 (Binary node: $x = x_1 x_2$ with $\mathrm{ht}(x_1), \mathrm{ht}(x_2) \le d - 1$).**
Apply the induction hypothesis to $x_1$ and $x_2$ to obtain multi-idempotent decompositions with matrices $\Phi(x_1)$ and $\Phi(x_2)$. Concatenating them yields a multi-idempotent decomposition of $x$ with matrix $\Phi(x) = \Phi(x_1) \Phi(x_2)$. For any $(p, q) \in \Phi(x)$, choose $r \in Q$ with $(p, r) \in \Phi(x_1)$ and $(r, q) \in \Phi(x_2)$, and concatenate witness runs $\rho_1 : p \xrightarrow{x_1} r$ and $\rho_2 : r \xrightarrow{x_2} q$. Then:
$$D(\rho_1 \rho_2) = \min\bigl(D(\rho_1),\; D(\rho_2),\; S(\rho_1) + P(\rho_2)\bigr) \ge -2C \ge -C_d,$$
$$W(\rho_1 \rho_2) = W(\rho_1) + W(\rho_2) \ge \alpha(|x_1| + |x_2|) - 2C \ge \alpha_d |x| - C_d.$$

**Case 2 (Idempotent node: $x = x_1 x_2 \cdots x_k$, $k \ge 3$, $\mathrm{ht}(x_i) \le d - 1$, $h(x_1) = \cdots = h(x_k) = F = F^2$).**
By the induction hypothesis, each child $x_i$ has a multi-idempotent decomposition with matrix $\Phi(x_i) \subseteq F$ such that every $(p, q) \in \Phi(x_i)$ has a witness run $\rho_i : p \xrightarrow{x_i} q$ with $D(\rho_i) \ge -C$ and $W(\rho_i) \ge \alpha |x_i| - C$. Whenever $|x_i| \ge L_1$, we have $\alpha |x_i| - C \ge \frac{\alpha}{2} |x_i|$.

Classify each child $x_i$ ($1 \le i \le k$) by its length:
- **TINY** if $|x_i| < L_1$,
- **MEDIUM** if $L_1 \le |x_i| < L_2$,
- **HUGE** if $|x_i| \ge L_2$.

We first establish the **4-Line Chunk Lemma** for any contiguous block $u = x_a x_{a+1} \cdots x_j$ ($1 \le a < j \le k$) whose endpoints $x_a, x_j$ are both TINY ($|x_a|, |x_j| < L_1$) and whose length satisfies $|u| \ge M_1$:
> Since $|x_a| + |x_j| < 2 L_1 < M_1 \le |u|$, necessarily $j \ge a + 2$, so $u_{\mathrm{mid}} := x_{a+1} \cdots x_{j-1}$ is nonempty; also $h(u) = F^{j - a + 1} = F = F^2$. Given any $(p, q) \in F D(u) F$, choose $s \in G(u)$ with $(p, s) \in F$ and $(s, q) \in F$. By definition of $G(u)$, $(s, s) \in F$ and there exists a cycle $s = q_0 \xrightarrow{u} q_1 \xrightarrow{u} \cdots \xrightarrow{u} q_r = s$ ($1 \le r \le Q_0$) of total weight $> r \varepsilon_0 |u|$. By averaging, some segment $\sigma : q_t \xrightarrow{u} q_{t+1}$ satisfies $W(\sigma) > \varepsilon_0 |u|$. Observe that $(s, q_t) \in F$ (for $t = 0$, $q_0 = s$ and $(s, s) \in F$; for $t \ge 1$, $F^t = F$) and $(q_{t+1}, s) \in F$ (for $t + 1 = r$, $q_r = s$ and $(s, s) \in F$; for $t + 1 < r$, $F^{r - t - 1} = F$). Split $\sigma$ as $q_t \xrightarrow{x_a} s_1 \xrightarrow{u_{\mathrm{mid}}} s_2 \xrightarrow{x_j} q_{t+1}$. Since $(q_t, s_1) \in h(x_a) = F$ and $(s_2, q_{t+1}) \in h(x_j) = F$, we have $(p, s_1) \in F^3 = F = h(x_a)$ and $(s_2, q) \in F^3 = F = h(x_j)$. Replacing the first and last segments by arbitrary runs $\rho_{\mathrm{first}} : p \xrightarrow{x_a} s_1$ and $\rho_{\mathrm{last}} : s_2 \xrightarrow{x_j} q$ shifts weight by at least $-2W(|x_a| + |x_j|) > -4W L_1$, yielding a run $\rho : p \xrightarrow{u} q$ with
> $$W(\rho) > \varepsilon_0 |u| - 4 W L_1 \ge \varepsilon_0 |u| - \frac{\varepsilon_0}{2} M_1 \ge \frac{\varepsilon_0}{2} |u| \ge \alpha_d |u|, \qquad D(\rho) \ge -W |u|.$$

Now partition $x_1 x_2 \cdots x_k$ greedily from left to right into contiguous pieces $P_1, P_2, \dots, P_m$ ($m \ge 0$) followed by at most one final remainder $R_{\mathrm{end}}$ (possibly empty), maintaining a cursor $i$ starting at $1$ and an initially empty pending remainder `rem`:
1. If $x_i$ is **HUGE** ($|x_i| \ge L_2$): emit one piece $P = \mathrm{rem} \cdot x_i$ with inductive product decomposition $\bigl(\prod_{x_t \in \mathrm{rem}} \Phi(x_t)\bigr) \Phi(x_i)$, clear `rem`, and set $i \leftarrow i + 1$.
2. If $x_i$ is **MEDIUM** ($L_1 \le |x_i| < L_2$): here `rem` is always empty; emit one piece $P = x_i$ with decomposition $\Phi(x_i)$, and set $i \leftarrow i + 1$.
3. If $x_i$ is **TINY** ($|x_i| < L_1$): here `rem` is always empty; set $a := i$ and scan $j = a + 1, a + 2, \dots$ while $j \le k$ and $x_j$ is not HUGE, tracking $S_{\mathrm{total}}(j) := \sum_{t=a}^j |x_t|$, $S_{\mathrm{med}}(j) := \sum_{a < t \le j,\; x_t\text{ MEDIUM}} |x_t|$, and $S_{\mathrm{tiny}}(j) := \sum_{a \le t \le j,\; x_t\text{ TINY}} |x_t|$. Stop at the **first** $j$ where one of two triggers fires:
   - **Trigger 1:** $x_j$ is TINY and $S_{\mathrm{total}}(j) \ge M_1$. Emit the single-idempotent piece $P = u := x_a \cdots x_j$ with multi-idempotent matrix $F D(u) F$ (valid since $h(u) = F = F^2$), and set $i \leftarrow j + 1$.
   - **Trigger 2:** $x_j$ is MEDIUM and $S_{\mathrm{med}}(j) \ge T_2$. Emit the piece $P = x_a \cdots x_j$ with inductive product decomposition $\Phi(x_a) \cdots \Phi(x_j)$, and set $i \leftarrow j + 1$.
   - **No trigger before the next HUGE child (or end $k + 1$):** Set `rem` $:= x_a \cdots x_{j-1}$ and set $i \leftarrow j$.

When the loop terminates ($i = k + 1$), if `rem` is nonempty, set $R_{\mathrm{end}} := \mathrm{rem}$ with inductive product decomposition $\prod_{x_t \in R_{\mathrm{end}}} \Phi(x_t)$. Note that `rem` is only assigned when advancing directly to a HUGE child or to $k + 1$, preserving the invariant that `rem` is empty upon entering Steps 2 and 3; and $i$ strictly increases on every iteration.

**Verification of piece bounds.** During any scan from a TINY child $x_a$, let $j' \in [a + 1, k + 1]$ be any index reached before either trigger has fired. Let $j_{\mathrm{last}} \in [a, j')$ be the last TINY index before $j'$: if $j_{\mathrm{last}} = a$, then $S_{\mathrm{tiny}}(j' - 1) = |x_a| < L_1 < M_1$; if $j_{\mathrm{last}} > a$, Trigger 1 did not fire at $j_{\mathrm{last}}$, so $S_{\mathrm{tiny}}(j' - 1) = S_{\mathrm{tiny}}(j_{\mathrm{last}}) \le S_{\mathrm{total}}(j_{\mathrm{last}}) < M_1$. Similarly, if any MEDIUM child appears in $(a, j')$, Trigger 2 did not fire at the last such index, so $S_{\mathrm{med}}(j' - 1) < T_2$ (and $0 < T_2$ if none appears). Therefore:
- **Trigger 1 piece $P = u = x_a \cdots x_j$:** $|u| = S_{\mathrm{tiny}}(j - 1) + |x_j| + S_{\mathrm{med}}(j - 1) < M_1 + L_1 + T_2 = U_{\max}$ and $|u| \ge M_1$. By the 4-Line Chunk Lemma, every $(p, q) \in F D(u) F$ admits a run $\rho_P$ with $W(\rho_P) \ge \alpha_d |P|$ and $D(\rho_P) \ge -W|u| > -W U_{\max} \ge -D_{\mathrm{piece}}$.
- **Trigger 2 piece $P = x_a \cdots x_j$:** Here $x_j$ is MEDIUM ($|x_j| < L_2$), so $|P| < M_1 + T_2 + L_2 = U_{\max}'$, $S_{\mathrm{med}}(j) \ge T_2$, and $S_{\mathrm{tiny}}(j) = S_{\mathrm{tiny}}(j - 1) < M_1 < \frac{\alpha}{4W} T_2 \le \frac{\alpha}{4W} S_{\mathrm{med}}(j)$. Since $\alpha < W/4$, $S_{\mathrm{tiny}}(j) < S_{\mathrm{med}}(j)$, hence $|P| = S_{\mathrm{med}}(j) + S_{\mathrm{tiny}}(j) < 2 S_{\mathrm{med}}(j)$. Concatenating inductive witness runs $\rho_t$ on each $x_t$ in $P$ (earning $\ge \frac{\alpha}{2}|x_t|$ on MEDIUM children and $\ge -W|x_t|$ on TINY children) gives
  $$W(\rho_P) \ge \frac{\alpha}{2} S_{\mathrm{med}}(j) - W S_{\mathrm{tiny}}(j) > \frac{\alpha}{4} S_{\mathrm{med}}(j) > \frac{\alpha}{8} |P| = \alpha_d |P|, \qquad D(\rho_P) \ge -W|P| > -W U_{\max}' \ge -D_{\mathrm{piece}}.$$
- **Standalone MEDIUM piece $P = x_i$:** The inductive witness run satisfies $W(\rho_P) \ge \frac{\alpha}{2}|P| > \alpha_d |P|$ and $D(\rho_P) \ge -C \ge -D_{\mathrm{piece}}$.
- **Pending remainder `rem` (or $R_{\mathrm{end}}$):** By the scan bound, $|\mathrm{rem}| < M_1 + T_2 < U_{\max}$, so any witness run $\rho_{\mathrm{rem}}$ for $\prod_{x_t \in \mathrm{rem}} \Phi(x_t)$ trivially satisfies $W(\rho_{\mathrm{rem}}) \ge -W|\mathrm{rem}| > -W U_{\max}$ and $D(\rho_{\mathrm{rem}}) \ge -W|\mathrm{rem}| > -W U_{\max}$ (also trivially true when `rem` is empty).
- **HUGE piece $P = \mathrm{rem} \cdot x_h$ ($|x_h| \ge L_2 > L_1$):** The inductive witness run $\rho_h$ on $x_h$ satisfies $D(\rho_h) \ge -C$ and $W(\rho_h) \ge \frac{\alpha}{2}|x_h| = \frac{\alpha}{4}|x_h| + \frac{\alpha}{4}|x_h| \ge \frac{\alpha}{4}|x_h| + 2W U_{\max}$. Concatenating $\rho_{\mathrm{rem}} \rho_h$ gives (using $\frac{\alpha}{4} < W$ and $|\mathrm{rem}| < U_{\max}$):
  $$W(\rho_{\mathrm{rem}} \rho_h) > \frac{\alpha}{4}|x_h| + W U_{\max} > \frac{\alpha}{4}(|x_h| + |\mathrm{rem}|) > \alpha_d |P|,$$
  $$D(\rho_{\mathrm{rem}} \rho_h) = \min\bigl(D(\rho_{\mathrm{rem}}),\; D(\rho_h),\; S(\rho_{\mathrm{rem}}) + P(\rho_h)\bigr) \ge -(W U_{\max} + C) \ge -D_{\mathrm{piece}}.$$

**Global concatenation.** Set $\Phi(x) := \Phi(P_1) \cdots \Phi(P_m) \Phi(R_{\mathrm{end}})$ (omitting $\Phi(R_{\mathrm{end}})$ if $R_{\mathrm{end}}$ is empty), which is a valid multi-idempotent matrix of $x$. For any $(p, q) \in \Phi(x)$, concatenating witness runs $\rho = \rho_{P_1} \cdots \rho_{P_m} \rho_{R_{\mathrm{end}}}$ yields:
- If $m \ge 1$, every $P_j$ ($1 \le j \le m$) has $W(\rho_{P_j}) \ge \alpha_d |P_j| > 0$ and $D(\rho_{P_j}) \ge -D_{\mathrm{piece}}$, while $R_{\mathrm{end}}$ has $D(\rho_{R_{\mathrm{end}}}) \ge -W U_{\max} \ge -D_{\mathrm{piece}}$ and $W(\rho_{R_{\mathrm{end}}}) \ge -W|R_{\mathrm{end}}|$; hence by §1.1,
  $$D(\rho) \ge -2 D_{\mathrm{piece}} \ge -C_d,$$
  $$W(\rho) \ge \alpha_d(|x| - |R_{\mathrm{end}}|) - W|R_{\mathrm{end}}| = \alpha_d |x| - (W + \alpha_d)|R_{\mathrm{end}}| > \alpha_d |x| - (W + \alpha_d) U_{\max} \ge \alpha_d |x| - C_d.$$
- If $m = 0$, then $x = R_{\mathrm{end}}$ satisfies $|x| < U_{\max}$, so $D(\rho) \ge -W U_{\max} \ge -D_{\mathrm{piece}} \ge -C_d$ and $W(\rho) \ge -W|x| = \alpha_d |x| - (W + \alpha_d)|x| > \alpha_d |x| - C_d$.

This completes the induction. $\square$

---

### 4.4. Proof of $R \subseteq L_{\ge \eta}^{\liminf}$, Effectiveness, and Bounded-Energy Corollary

Let $w \in R$, so $w = p x_1 x_2 \cdots$ with $(S, E)$ a good linked pair, $p \in P_S$, and $x_i \in L_E \subseteq \Sigma^+$ for all $i \ge 1$. Let $H := 9|\mathcal{M}|$ (Simon's Factorization Forest height bound for $\mathcal{M} = \mathbb{B}^{Q \times Q}$), and set $B := C_H$ from Lemma 3 (a finite constant depending only on $W, \varepsilon_0, |Q|$).

For every integer $k \ge 1$, set $v_k := x_1 x_2 \cdots x_k \in L_E$ (since $E^k = E$). By Simon's Factorization Forest Theorem, $v_k$ admits a factorization tree of height $\le H$ with respect to $h : \Sigma^+ \to \mathcal{M}$. By Lemma 3, there exists a multi-idempotent decomposition of $v_k$ with matrix $\Phi(v_k) \subseteq E$ such that every $(q_1, q_2) \in \Phi(v_k)$ admits a run $\rho : q_1 \xrightarrow{v_k} q_2$ with $D(\rho) \ge -B$. By Lemma 2, $\Phi(v_k)$ restricted to $S \times S$ is not nilpotent, and in particular is nonempty. Hence for every $k \ge 1$, there exists a finite run $\rho_k$ of $\mathcal{A}$ on $v_k$ starting at some state in $S$ such that every prefix $0 \le n \le |v_k|$ satisfies
$$W(\rho_k[0..n]) \ge D(\rho_k) \ge -B.$$

Form a rooted tree $\mathcal{T}_w$ with a virtual root whose children are the length-$0$ runs $(q)$ for $q \in S$, and whose remaining nodes are all finite runs $\rho$ of $\mathcal{A}$ over finite prefixes of $x_1 x_2 \cdots$ starting from some state in $S$ and satisfying the full subsegment energy-drop bound $D(\rho) \ge -B$ (equivalently, $W(\rho[i..j]) \ge -B$ for all $0 \le i \le j \le |\rho|$). Then $\mathcal{T}_w$ is prefix-closed (since any prefix $\rho'$ of $\rho$ satisfies $D(\rho') \ge D(\rho) \ge -B$), finitely branching (at most $|S|$ children at the root and at most $|Q|$ children at every other node), and infinite (since $\rho_k \in \mathcal{T}_w$ has length $|v_k| \ge k$ for every $k \ge 1$). By König's Lemma, $\mathcal{T}_w$ contains an infinite branch $\rho_\infty$ on $x_1 x_2 \cdots$ starting at some $q_0 \in S$ with $W(\rho_\infty[i..n]) \ge -B$ for all $0 \le i \le n$ (and in particular $W(\rho_\infty[0..n]) \ge -B$ for all $n \ge 0$). Prepending a finite run $q_I \xrightarrow{p} q_0$ yields an infinite run $\hat{\rho}$ of $\mathcal{A}$ on $w = p x_1 x_2 \cdots$ such that for all $n > |p|$,
$$\frac{W(\hat{\rho}[0..n])}{n} \ge \frac{-W|p| - B}{n} \xrightarrow{n \to \infty} 0.$$
Therefore $\mathrm{LimAvg}_c^{\liminf}(\hat{\rho}) \ge 0$, so $L_c^{\liminf}(w) \ge 0$, hence $L_c^{\liminf}(w) > 2\varepsilon_0$ by isolation, and thus $w \in L_{\ge \eta}^{\liminf}$.

Combining with Proposition 1 yields $L_{\ge \eta}^{\liminf} = R$, which is $\omega$-regular.

**Effectiveness.** When a rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$ is given, the integer weights $c(e) = D(\gamma(e) - \eta')$ are computable directly (without needing the exact value of $\varepsilon$). Every linked pair $(S, E)$ and a representative word $x_E \in L_E$ are computable by finite breadth-first search in $\mathcal{M}$. Since $S \neq \emptyset$ and $S E = S$, every simple $x_E$-cycle starting in $S$ stays inside $S$, and the finite directed graph $(S, E \cap (S \times S))$ contains at least one cycle (by walking backwards $Q_0 + 1$ steps in $S$); thus by Lemma 1 and Fact 1, goodness of $(S, E)$ is equivalent to $\mu_{\max}(S, x_E) > 0$, which is decided by computing maximum-weight $x_E$-runs between pairs in $E \cap (S \times S)$ via dynamic programming and running Karp's maximum-cycle-mean algorithm over the strongly connected components of the resulting finite weighted digraph on $S$. Taking the finite union over all good linked pairs yields an effectively computable nondeterministic Büchi automaton for $R = \bigcup_{(S, E) \text{ good}} P_S \cdot L_E^\omega$. $\blacksquare$

**Corollary (Bounded Energy Drop Characterization).** *Under $\liminf$-isolation with integer weights $c(e) = D(\gamma(e) - \eta')$, there exists a uniform finite bound $B = C_H$ such that $L_{\ge \eta}^{\liminf}$ coincides with the language of the finite-state nondeterministic automaton that runs $\mathcal{A}$ freely on a finite prefix and then enters the $B$-capped energy automaton $\mathcal{E}_B$ forever (maintaining energy in $\{0, \dots, B\}$ without dropping below $0$, capping upward transitions at $B$).*

*Proof.* Every $w \in L_{\ge \eta}^{\liminf} = R$ has a prefix $p$ and an infinite run $\rho_\infty$ on the suffix starting in $S(p)$ with $W(\rho_\infty[i..n]) \ge -B$ for all $0 \le i \le n$. Starting $\mathcal{E}_B$ at initial energy $e_0 = B$ after $p$, the energy never drops below $0$: if $n \ge 1$ were the first step with $e_{n-1} + c_n < 0$, letting $i \in \{0, \dots, n - 1\}$ be the last index prior to $n$ with $e_i = B$ (which exists since $e_0 = B$), no cap occurs on steps $i + 1, \dots, n - 1$, giving $e_{n-1} + c_n = B + W(\rho_\infty[i..n]) \ge B - B = 0$, a contradiction. Conversely, along any run $\hat{\rho}$ accepted by this automaton after a prefix $p$ with entry energy $e_0 \in \{0, \dots, B\}$ and transition weights $c_1, c_2, \dots$ in $\mathcal{E}_B$, the update rule $e_t = \min(B, e_{t-1} + c_t) \le e_{t-1} + c_t$ gives $0 \le e_{n - |p|} \le e_0 + W(\hat{\rho}[|p|..n]) \le B + W(\hat{\rho}[|p|..n])$ for all $n > |p|$, so $W(\hat{\rho}[0..n]) \ge -W|p| - B$, hence $L_c^{\liminf}(w) \ge 0$, and thus $w \in L_{\ge \eta}^{\liminf}$ by isolation. $\square$

---

## 5. Exact Pure-Integer Computational Verification

The standalone pure-integer script [verify.py](verify.py) imports only `ast` and uses strictly exact integer `+`, `-`, `*` and boolean operations (zero floats, complex numbers, division, floor division, modulo, exponentiation, bitwise, or shift operations). It validates:
1. Baseline paper-model checks: Theorem 3.5 deterministic SCC gap (`6` simple cycles, $\eta = 1/2$), Theorem 3.6 Boolean-weight reduction invariant (`31` nonempty binary words of length $\le 5$, `1,256` steps), and exact periodic-word bounds on $(a^p b^q)^\omega$ ($1 \le p, q \le 20$).
2. Exact integer-scaled Lemma 3 constants and Trigger-1 / Trigger-2 greedy partition bounds across heights $d = 1, 2, 3$ on `24` adversarial sequences mixing `TINY`, `MEDIUM`, and `HUGE` children.
3. Concrete 4-Line Trigger-1 Chunk Lemma on `32` words of length `128` across both a 2-state switching automaton ($F = J$) and a 3-state non-complete-idempotent automaton ($F \neq J$).
4. Bounded energy survival of $\mathcal{E}_B$ on isolated 2-state ($B = 2$) and 3-state ($B = 6$) switching automata, and explicit multi-idempotent nilpotency $M_{>0}(u_1 u_2 a; u_1, u_2) = \mathbf{0}$ on a non-isolated 3-state automaton.
5. Exact arithmetic verification of the `limsup`-vs-`liminf` isolation separation on $\max(L_a, L_b)$ at $\eta = 1/3$ across $k = 1..14$.

---

## 6. Scope and Non-Claims

- **Model scope:** The theorem applies exactly to the *LMCS* 2010 §2 (pp. 4–5) model: finite state set $Q$, finite alphabet $\Sigma$, total transition relation $\delta \subseteq Q \times \Sigma \times Q$, rational transition weights $\gamma : \delta \to \mathbb{Q}$, and $\sup$ over infinite runs, for both $\liminf$ and $\limsup$ definitions of $\mathrm{LimAvg}$.
- **Not claimed:** Real-valued weights $\gamma : \delta \to \mathbb{R}$, non-total automata (partial transitions), $\inf$-over-runs semantics, infinite-state or infinite-alphabet automata, and non-isolated cut-point languages (already shown not $\omega$-regular in Theorem 3.1) are outside scope.
- **Effective computability:** Constructing a nondeterministic Büchi automaton assumes a rational $\eta' \in (\eta - \varepsilon, \eta + \varepsilon)$ is provided (in particular whenever $\eta \in \mathbb{Q}$); for arbitrary uncomputable real $\eta$ without such a rational witness, the theorem proves existence ($\omega$-regularity) only.
- **Standard external theorems used:** Infinite Ramsey's Theorem, König's Lemma, and Simon's Factorization Forest Theorem (I. Simon, *Theor. Comput. Sci.* **72**(1):65–94, 1990, Theorem 6.1; sharpened to $3|\mathcal{M}| - 1$ by M. Kufleitner, MFCS 2008, LNCS 5162, pp. 443–454).
- **Complexity bounds:** No optimization of the finite energy bound $B = C_H$ (a tower of height $H = 9 \cdot 2^{|Q|^2}$) or of the resulting NBA state complexity is claimed.
- **Review status:** This proof and `verify.py` are **not externally peer-reviewed** and **not formalized in Lean 4**.
