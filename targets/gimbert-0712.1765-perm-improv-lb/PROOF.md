# Stretched-Exponential Lower Bound for Gimbert–Horn's Permutation-Improvement Algorithm

**Target:** H. Gimbert and F. Horn, *Solving Simple Stochastic Games with Few Random Vertices*, Logical Methods in Computer Science 5(2:9) (2009), pp. 1–17 (`doi:10.2168/LMCS-5(2:9)2009`, `arXiv:0712.1765`), Section 4.2 (p. 14) and Conclusion (p. 16).

**Verbatim open question:**
> *"On the other hand, we do not know any non-trivial lower bound on the number of loops in a run of the permutation-improvement algorithm: it may be polynomial."*

**Answer:** **No — it is not polynomial.** We construct an explicit, polynomial-bit-size family of normalized simple stochastic games $\{G_n\}_{n \ge 1}$ with $|V_R(G_n)| = 2n^2 + 16n + 5$, $|V(G_n)| = 2n^2 + 23n + 12$, and rational transition probabilities of bit-length $O(n)$ (total encoding size $\Theta(n^3)$) together with a live initial permutation $f_0$ such that **every** valid execution of Gimbert–Horn's Algorithm 2 (regardless of tie-breaking and regardless of which live self-consistent permutation is chosen on Line 6) performs **at least $9 \cdot 2^n - 8$ loop iterations** before terminating. In particular, the worst-case number of iterations is at least $2^{\Omega(\sqrt{|V_R|})} = 2^{\Omega(|G_n|^{1/3})}$.

*(Disclosure on parameters: we do not claim $2^{\Omega(|V_R|)}$; because the underlying Fearnley binary-counter MDP has $\Theta(n^2)$ edges from Max vertices, $|V_R(G_n)| = \Theta(n^2)$ and total input bit-size is $\Theta(n^3)$, yielding $2^{\Omega(\sqrt{|V_R|})}$ and $2^{\Omega(|G_n|^{1/3})}$.)*

---

## 1. Exact Reduction from Discounted MDP Policy Iteration to Algorithm 2

Let $M = (S, (A_s)_{s \in S}, p, r, \gamma)$ be any finite maximizing discounted Markov decision process where:
- $S$ is finite, each $A_s$ is nonempty and finite,
- $p(s' \mid s, a) \in \mathbb{Q}_{\ge 0}$ satisfies $\sum_{s' \in S} p(s' \mid s, a) = 1$,
- $r(s, a) \in \mathbb{Q} \cap [r_{\min}, r_{\max}]$,
- $\gamma = 1 - \varepsilon$ with $\varepsilon = 1/D \in \mathbb{Q} \cap (0, 1)$, $D \in \mathbb{Z}_{\ge 2}$.

Let $C \in \mathbb{Q}$ satisfy $r'(s, a) := r(s, a) + C \ge 1$ for all $(s, a)$, let $R_{\mathrm{hi}} := r_{\max} + C$, and set
$$\lambda := \frac{1}{2 D R_{\mathrm{hi}}} \in \mathbb{Q}_{>0}.$$
Define a simple stochastic game $G(M) = (V, V_{\mathrm{Max}}, V_{\mathrm{Min}}, V_R, E, \delta, \odot, \otimes)$ as follows (fixing any distinguished action $(s_0, a_0)$):
- $V_{\mathrm{Max}} = S$, $V_{\mathrm{Min}} = \{w_{\min}\}$, $V_R = \{(s, a) : s \in S, a \in A_s\}$, plus sinks $\odot, \otimes$.
- For each $s \in S$: $E(s) = \{(s, a) : a \in A_s\}$.
- $E(w_{\min}) = \{(s_0, a_0), \odot\}$ (included solely so $V_{\mathrm{Min}} \neq \emptyset$; it has no incoming edges).
- For each $(s, a) \in V_R$:
  $$\delta((s, a))(\odot) = \lambda\, r'(s, a), \qquad \delta((s, a))(\otimes) = \varepsilon - \lambda\, r'(s, a), \qquad \delta((s, a))(s') = \gamma\, p(s' \mid s, a).$$

**Lemma 1 (Exact simulation of greedy all-switch policy iteration).**
1. *$G(M)$ is a valid normalized SSG.*
   For every $(s, a) \in V_R$, $\lambda r'(s, a) \ge \lambda > 0$, $\varepsilon - \lambda r'(s, a) \ge \varepsilon - \lambda R_{\mathrm{hi}} = \varepsilon/2 > 0$, and the outgoing probabilities sum to $\varepsilon + \gamma \sum_{s'} p(s' \mid s, a) = 1$. Hence every play from any $v \in V_{\mathrm{Max}} \cup V_R$ visits some $r \in V_R$ in at most $1$ step and reaches $\odot$ with probability at least $\lambda$ and $\otimes$ with probability at least $\varepsilon/2$ at the very next step. Therefore $\lambda \le \mathrm{val}(v) \le 1 - \varepsilon/2$ for all $v \in V_{\mathrm{Max}} \cup V_R$. For $w_{\min} \in V_{\mathrm{Min}}$, since $E(w_{\min}) = \{(s_0, a_0), \odot\}$ with $\mathrm{val}((s_0, a_0)) \le 1 - \varepsilon/2 < 1 = \mathrm{val}(\odot)$, we have $\mathrm{val}(w_{\min}) = \min(\mathrm{val}((s_0, a_0)), 1) = \mathrm{val}((s_0, a_0)) \in [\lambda, 1 - \varepsilon/2]$. Thus $\odot$ is the unique vertex with value $1$ and $\otimes$ is the unique vertex with value $0$.

2. *Every permutation $f : V_R \to \{1, \dots, k\}$ is live in $G(M)$ and in $G(M)[\sigma]$ for every positional Max strategy $\sigma$.*
   Since $W_f[k+1] = \{\odot\}$ and $\delta(r)(\odot) \ge \lambda > 0$ for every $r \in V_R$, Definition 3.3 of Gimbert–Horn (2009) holds immediately for every $f$.

3. *Exact strategy correspondence.*
   For every $s \in V_{\mathrm{Max}}$, all out-neighbors of $s$ lie in $V_R$. Thus in Definition 2.1 of Gimbert–Horn (2009), $s \in W_f[\max_{a \in A_s} f((s, a))]$, and the unique attracting strategy chooses $\sigma_f(s) = (s, \pi_f(s))$ where $\pi_f(s) = \arg\max_{a \in A_s} f((s, a))$. Moreover, for $w_{\min} \in V_{\mathrm{Min}}$, since $f((s_0, a_0)) < k+1 = f(\odot)$, we have $w_{\min} \in W_f[f((s_0, a_0))]$ and $\tau_f(w_{\min}) = (s_0, a_0)$.

4. *Exact affine value correspondence.*
   In $G(M)[\sigma_f]$, $w_{\min}$ has no incoming edges and chooses $(s_0, a_0)$ since $\mathrm{val}_{\sigma_f}((s_0, a_0)) < 1 = \mathrm{val}_{\sigma_f}(\odot)$. Thus $\phi_f = \mathrm{val}_{\sigma_f}$ everywhere, and on $V_{\mathrm{Max}}$ the vector $u(s) := \mathrm{val}_{\sigma_f}(s)$ is the unique fixed point of the $\gamma$-contraction
   $$u(s) = \lambda (r(s, \pi_f(s)) + C) + \gamma \sum_{s' \in S} p(s' \mid s, \pi_f(s))\, u(s').$$
   Since the policy value $V_\gamma^{\pi_f}$ of $M$ satisfies $V_\gamma^{\pi_f}(s) = r(s, \pi_f(s)) + \gamma \sum_{s'} p(s' \mid s, \pi_f(s)) V_\gamma^{\pi_f}(s')$, uniqueness of the fixed point gives, for all $s \in S$ and all $a \in A_s$:
   $$\mathrm{val}_{\sigma_f}(s) = \frac{\lambda C}{1 - \gamma} + \lambda V_\gamma^{\pi_f}(s), \qquad \mathrm{val}_{\sigma_f}((s, a)) = \frac{\lambda C}{1 - \gamma} + \lambda Q_\gamma^{\pi_f}(s, a),$$
   where $Q_\gamma^\pi(s, a) := r(s, a) + \gamma \sum_{s'} p(s' \mid s, a) V_\gamma^\pi(s')$.

5. *Tie-breaking-independent step equivalence.*
   Fix any permutation $f$ of $V_R$. In $G(M)[\sigma_f]$, every Max vertex has out-degree $1$ and $w_{\min}$ deterministically chooses $(s_0, a_0)$, so for every permutation $g$ of $V_R$, the $g$-value in $G(M)[\sigma_f]$ equals $\mathrm{val}_{\sigma_f}$. Hence $g$ is self-consistent in $G(M)[\sigma_f]$ iff
   $$\mathrm{val}_{\sigma_f}(g_1) \le \mathrm{val}_{\sigma_f}(g_2) \le \dots \le \mathrm{val}_{\sigma_f}(g_k).$$
   Therefore, if at step $t$ every $s \in S$ with $|A_s| \ge 2$ has a *strictly unique* maximizer $a^*_s = \arg\max_{a \in A_s} Q_\gamma^{\pi_f}(s, a)$, then because $\lambda > 0$:
   - Every valid permutation $g$ produced by Line 6 of Algorithm 2 satisfies $g((s, a^*_s)) > g((s, a))$ for all $a \neq a^*_s$, and thus uniquely determines $\pi_g(s) = a^*_s$ for every $s \in S$ (independent of all tie-breaking among different states or suboptimal actions).
   - If $\pi_g \neq \pi_f$, then $\sigma_f$ is not optimal in $G(M)$, so by Lemma 3.7 of Gimbert–Horn (2009), $f$ is not self-consistent in $G(M)$ and Algorithm 2 cannot terminate at step $t$.
   - Conversely, if $\pi_g = \pi_f$ and $f$ is self-consistent in $G(M)$, Algorithm 2 terminates at step $t$. $\square$

---

## 2. The Discounted Binary-Counter MDP $M_n$

Fix an integer $n \ge 1$. For $0 \le k \le n$, set $W_k := (10n + 4) 2^k$, and set
$$M := W_n = (10n + 4) 2^n, \qquad q := \frac{1}{M}, \qquad D := 16 (n + 1)^2 M^4, \qquad \varepsilon := \frac{1}{D}, \qquad \gamma := 1 - \varepsilon.$$
Following Fearnley (*ICALP 2010*, `arXiv:1003.3418`), define the MDP $M_n$ on $7n + 4$ states:
$$S = \{c_{n+1}, x, y\} \cup \{d_0, d_1, \dots, d_{2n}\} \cup \{b_i, g_i, f_i, c_i, r_i : 1 \le i \le n\}.$$
All actions are deterministic with reward $r(s, s')$ except $a_i$ at $b_i$:
- **Sink:** $c_{n+1} \xrightarrow{0} c_{n+1}$.
- **Anchors:** $x \xrightarrow{0} f_i$ ($1 \le i \le n$), $x \xrightarrow{-1} c_{n+1}$; and $y \xrightarrow{0} c_i$ ($1 \le i \le n+1$).
- **Deceleration lane:** $d_0 \xrightarrow{4n+1} x$, $d_0 \xrightarrow{4n+1} y$; and for $1 \le k \le 2n$: $d_k \xrightarrow{0} x$, $d_k \xrightarrow{0} y$, $d_k \xrightarrow{-1} d_{k-1}$.
- **Bit gadgets ($1 \le i \le n$):**
  - $b_i$: action $a_i$ with reward $0$ moving to $g_i$ with probability $q$ and staying at $b_i$ with probability $1 - q$; deterministic actions $b_i \xrightarrow{1} y$, $b_i \xrightarrow{0} x$, $b_i \xrightarrow{2k} d_k$ ($1 \le k \le 2i$), and $b_i \xrightarrow{4n+1} f_j$ ($i < j \le n$).
  - $g_i \xrightarrow{W_i} r_i$; $\; f_i \xrightarrow{-W_{i-1} - 4n} b_i$.
  - $c_i \xrightarrow{4n+1} f_i$, $c_i \xrightarrow{0} r_i$; $\; r_i \xrightarrow{-1} c_j$ ($i < j \le n+1$).

We apply Lemma 1 with $C := W_{n-1} + 4n + 1$ (since $r_{\min} = -W_{n-1} - 4n$ and $r_{\max} = W_n$, so $R_{\mathrm{hi}} = W_n + W_{n-1} + 4n + 1$) and distinguished action $(x, c_{n+1})$. Counting vertices and actions gives:
- $|V_{\mathrm{Max}}(G_n)| = 7n + 4$, $|V_{\mathrm{Min}}(G_n)| = 1$,
- $|V_R(G_n)| = 1 + 2(n+1) + 2 + 6n + \sum_{i=1}^n (n + i + 3) + 4n + \sum_{i=1}^n (n + 1 - i) = 2n^2 + 16n + 5$,
- $|V(G_n)| = |V_{\mathrm{Max}}| + |V_{\mathrm{Min}}| + |V_R| + 2 = 2n^2 + 23n + 12$.
Since $D = O(n^2 2^{4n})$ and $R_{\mathrm{hi}} = O(n 2^n)$, every transition probability has numerator and denominator bounded by $2 D R_{\mathrm{hi}} = 2^{O(n)}$, so the total bit-size of $G_n$ is $\Theta(n^3)$.

---

## 3. Policies, Closed-Form Values, and Perturbation Bound

For each subset $B \subseteq \{1, \dots, n\}$, define the base assignments on $\{c_{n+1}, x, y\} \cup \{g_k, f_k, c_k, r_k : 1 \le k \le n\}$:
- $\pi^B(c_{n+1}) = c_{n+1}$, $\pi^B(g_k) = r_k$, $\pi^B(f_k) = b_k$;
- $\pi^B(c_k) = f_k$ if $k \in B$, else $r_k$;
- $\pi^B(r_k) = c_{\min(B_{>k} \cup \{n+1\})}$, where $B_{>k} := \{m \in B : m > k\}$;
- $\pi^B(y) = c_{\min(B \cup \{n+1\})}$; $\pi^B(x) = f_{\min(B)}$ if $B \neq \emptyset$, else $c_{n+1}$.

Define the policies:
- **$\pi_j^B$** (for $0 \le j \le 2i+1$ when $B \neq \{1,\dots,n\}$ and $i := \min(\{1,\dots,n\} \setminus B)$, and for $0 \le j \le 2n$ when $B = \{1,\dots,n\}$): agrees with $\pi^B$ on base states; sets $\pi_j^B(d_k) = d_{k-1}$ for $1 \le k \le j$ and $y$ otherwise; sets $\pi_j^B(b_\ell) = a_\ell$ for $\ell \in B$, and for $\ell \notin B$ sets $y$ if $j = 0$, $d_{2\ell}$ if $j = 1$, and $d_{\min(j-1, 2\ell)}$ if $j \ge 2$.
- **$\pi_{R1}^B$** ($B \neq \{1,\dots,n\}$, $i = \min(\{1,\dots,n\} \setminus B)$): agrees with $\pi^B$ on base states; sets $d_k \mapsto d_{k-1}$ for $1 \le k \le \min(2i+2, 2n)$ and $y$ otherwise; sets $b_\ell \mapsto a_\ell$ for $\ell \in B \cup \{i\}$, and $b_\ell \mapsto d_{\min(2i+1, 2\ell)} = d_{2i+1}$ for $\ell > i$, $\ell \notin B$.
- **$\pi_{R2}^B$**: agrees with $\pi^B$ on base states except $c_i \mapsto f_i$ and $x \mapsto f_i$; sets $d_k \mapsto d_{k-1}$ for $1 \le k \le \min(2i+3, 2n)$ and $y$ otherwise; sets $b_\ell \mapsto a_\ell$ for $\ell \in B_{>i} \cup \{i\}$, $b_j \mapsto f_i$ for $1 \le j < i$, and $b_\ell \mapsto d_{2i+2}$ for $\ell > i$, $\ell \notin B$ (note that whenever such $\ell$ exists, $\ell \ge i+1$ so $2i+2 \le 2\ell \le 2n$).
- **$\pi_{R3}^B$**: agrees with $\pi^B$ on base states except $c_i \mapsto f_i$, $x \mapsto f_i$, $y \mapsto c_i$, and $r_j \mapsto c_i$ for $1 \le j < i$; sets $d_k \mapsto x$ for all $0 \le k \le 2n$; sets $b_\ell \mapsto a_\ell$ for $\ell \in B_{>i} \cup \{i\}$, $b_j \mapsto f_i$ for $1 \le j < i$, and $b_\ell \mapsto x$ for $\ell > i$, $\ell \notin B$.

Call this entire collection of policies $\mathcal{P}_n$. Notice every $\pi \in \mathcal{P}_n$ is **acyclic** on $S \setminus \{c_{n+1}\}$ except for the self-loops $(b_k, b_k)$ (exit probability $q = 1/M$) for $k$ with $\pi(b_k) = a_k$.

**Lemma 2 (Uniform discount perturbation bound).**
For every $\pi \in \mathcal{P}_n$, every $s \in S$, and every $a \in A_s$, letting $V_1^\pi$ and $Q_1^\pi$ denote the undiscounted ($\gamma = 1$) total-reward values (with $V_1^\pi(c_{n+1}) = 0$):
$$|V_\gamma^\pi(s) - V_1^\pi(s)| \le \frac{1}{16M}, \qquad |Q_\gamma^\pi(s, a) - Q_1^\pi(s, a)| \le \frac{1}{8M}.$$

*Proof.* Under any $\pi \in \mathcal{P}_n$, once the self-loops $(b_k, b_k)$ are collapsed, the transition graph on $S$ is a DAG ending at the sink $c_{n+1}$. Therefore a path from any $s \in S$ to $c_{n+1}$ executes at most $L := |S| - 1 = 7n + 3$ non-self-loop transitions, and at most $n$ states $b_k$ can execute self-loops, each for $G_k$ steps before exiting to $g_k$ with probability $q = 1/M$, where $\mathbb{P}(G_k = t) = (1 - q)^t q$ for $t \ge 0$ and $\mathbb{E}[G_k^2] = (1 - q)(2 - q)/q^2 \le 2M^2$. Thus the hitting time $\tau$ to $c_{n+1}$ satisfies $\tau \le L + \sum_{k=1}^n G_k$, and by Cauchy–Schwarz:
$$\mathbb{E}[\tau^2] \le (n + 1)\Big(L^2 + \sum_{k=1}^n \mathbb{E}[G_k^2]\Big) \le (n + 1)(L^2 + 2n M^2).$$
Since $M = (10n+4)2^n \ge 28n > 7n + 3 = L$, we have $L^2 < M^2$, so $\mathbb{E}[\tau(\tau - 1)/2] \le \frac{1}{2}\mathbb{E}[\tau^2] \le \frac{1}{2}(n+1)(2n+1)M^2 \le (n+1)^2 M^2$. Since every reward satisfies $|r(u, a)| \le M$ and $1 - \gamma^t \le t \varepsilon$ for all $t \ge 0$ (Bernoulli's inequality):
$$|V_1^\pi(s) - V_\gamma^\pi(s)| = \left|\mathbb{E}\!\left[\sum_{t=0}^{\tau - 1} (1 - \gamma^t) r(S_t, \pi(S_t))\right]\right| \le \varepsilon M \cdot \mathbb{E}\!\left[\frac{\tau(\tau - 1)}{2}\right] \le (n+1)^2 M^3 \varepsilon = \frac{1}{16M}.$$
(Here $c_{n+1}$ has reward $0$, so the sum stops at $\tau - 1$ identically.) Note also that $|V_1^\pi(s)| \le M - 1 < M$ for every $\pi \in \mathcal{P}_n$ and $s \in S$ (verified explicitly across all four phases in Section 4 below, using $V_1^\pi(f_k) \ge -W_{n-1} - 4n > -(M - 1)$ since $M = 2W_{n-1}$ and $W_{n-1} \ge 10n + 4 > 4n + 1$). Therefore
$$|Q_\gamma^\pi(s, a) - Q_1^\pi(s, a)| = \left|-\varepsilon \sum_{s'} p(s'|s,a) V_1^\pi(s') + \gamma \sum_{s'} p(s'|s,a) (V_\gamma^\pi(s') - V_1^\pi(s'))\right| \le \varepsilon M + \frac{1}{16M} \le \frac{1}{8M},$$
since $\varepsilon M = \frac{1}{16(n+1)^2 M^3} \le \frac{1}{16M}$. $\square$

**Consequence (integer quantization).** For every $\pi \in \mathcal{P}_n$, $V_1^\pi(b_k) = V_1^\pi(g_k)$ whenever $\pi(b_k) = a_k$, and all other transitions are deterministic with integer rewards; since the collapsed graph is a DAG ending at $V_1^\pi(c_{n+1}) = 0$, every $V_1^\pi(s)$ is an **integer**. Hence $Q_1^\pi(s, a) \in \mathbb{Z}$ for every $a \neq a_k$, and $Q_1^\pi(b_k, a_k) = (1 - q)V_1^\pi(b_k) + q V_1^\pi(g_k) \in \frac{1}{M}\mathbb{Z}$. Therefore **every nonzero gap** $Q_1^\pi(s, a) - Q_1^\pi(s, a') > 0$ is at least $1/M$, and by Lemma 2 implies
$$Q_\gamma^\pi(s, a) - Q_\gamma^\pi(s, a') \ge \frac{1}{M} - \frac{2}{8M} = \frac{3}{4M} > 0.$$
Thus to verify every single greedy transition under $\gamma$, it suffices to verify the exact $\gamma = 1$ strict maximizers **plus** resolve any $\gamma = 1$ ties directly under $\gamma$!

---

## 4. Exact Undiscounted Values and Transition Proof

Write $S(A) := \sum_{m \in A} W_{m-1}$ for any $A \subseteq \{1, \dots, n\}$. Recall $W_k = 2 W_{k-1}$ and $W_0 = 10n + 4$, so $S(\{1,\dots,k-1\}) = W_{k-1} - W_0 = W_{k-1} - (10n+4)$ for all $k \ge 1$ (with $S(\emptyset) = 0$). Also note $S(\{1,\dots,n\}) = W_n - W_0 = M - 10n - 4$.

### Phase A: $\pi_j^B \to \pi_{j+1}^B$ (and termination at $\pi_{2n}^{\{1,\dots,n\}}$)

For $\pi_j^B$ (with $B \subseteq \{1,\dots,n\}$), solving backwards along the DAG immediately yields:
- $V_1(c_{n+1}) = 0$; for $1 \le k \le n$: $V_1(r_k) = -1 + S(B_{>k})$;
  - if $k \in B$: $V_1(b_k) = V_1(g_k) = W_k - 1 + S(B_{>k})$, $V_1(f_k) = -W_{k-1} - 4n + V_1(b_k) = W_{k-1} - 4n - 1 + S(B_{>k})$, and $V_1(c_k) = (4n+1) + V_1(f_k) = W_{k-1} + S(B_{>k}) = S(B_{\ge k})$;
  - if $k \notin B$: $V_1(c_k) = V_1(r_k) = -1 + S(B_{>k})$.
- $V_1(y) = S(B)$, and $V_1(x) = S(B) - (4n+1)$ if $B \neq \emptyset$, else $-1$. Note $1 \le V_1(y) - V_1(x) \le 4n + 1$.
- $V_1(d_k) = V_1(y) + (4n+1) - k$ for $0 \le k \le j$, and $V_1(d_k) = V_1(y)$ for $j < k \le 2n$.
- For $\ell \notin B$: $V_1(b_\ell) = V_1(y) + 1$ if $j = 0$, $V_1(y) + 4\ell$ if $j = 1$, and $V_1(y) + 4n + 1 + \min(j-1, 2\ell)$ if $j \ge 2$.
  And $V_1(f_\ell) = -W_{\ell-1} - 4n + V_1(b_\ell) \le V_1(y) + 2n + 1 - W_{\ell-1}$.

Notice $|V_1(s)| \le \max(M - 1, S(B) + 4n + 1) = M - 1$ for all $s \in S$. (Upper bound: since $S(B) \le M - 10n - 4$, we have $S(B) + 4n + 1 \le M - 6n - 3 < M - 1$, and $V_1(b_k) = W_k - 1 + S(B_{>k}) \le W_k - 1 + (W_n - W_k) = M - 1$. Lower bound: $V_1(b_k), V_1(g_k), V_1(d_k), V_1(y) \ge 0$, $V_1(r_k), V_1(c_k) \ge -1$, $V_1(x) \ge -4n - 1$, and $V_1(f_k) = -W_{k-1} - 4n + V_1(b_k) \ge -W_{n-1} - 4n > -(M - 1)$.)

Check the unique strict $\gamma = 1$ maximizer at every decision state (for $0 \le j \le 2i + 1$ when $B \neq \{1,\dots,n\}$, and $0 \le j \le 2n$ when $B = \{1,\dots,n\}$):
1. **$x$:** $Q_1(x, f_m) = S(B_{\ge m}) - 4n - 1$ if $m \in B$ (strictly maximized at $m = \min B$, giving $S(B) - 4n - 1$), and $Q_1(x, f_m) = V_1(f_m) \le S(B) + 2n + 1 - W_{m-1} < S(B) - 4n - 1$ if $m \notin B$ (since $W_{m-1} \ge 10n+4 > 6n+2$). For $c_{n+1}$, $Q_1(x, c_{n+1}) = -1$, strictly winning iff $B = \emptyset$ (since $S(B) \ge W_0 = 10n+4 > 4n$). So $\arg\max = \pi^B(x)$.
2. **$y$:** $Q_1(y, c_m) = S(B_{\ge m})$ if $m \in B$ (strictly maximized at $\min B$, giving $S(B)$), $Q_1(y, c_m) = -1 + S(B_{>m}) < S(B)$ if $m \notin B$, and $Q_1(y, c_{n+1}) = 0$. So $\arg\max = \pi^B(y)$.
3. **$c_k$:** If $k \in B$, $Q_1(c_k, f_k) = W_{k-1} + S(B_{>k}) > -1 + S(B_{>k}) = Q_1(c_k, r_k)$. If $k \notin B$, $Q_1(c_k, f_k) = (4n+1) + V_1(f_k) \le S(B) + 6n + 2 - W_{k-1} = S(B_{<k}) + S(B_{>k}) + 6n + 2 - W_{k-1} \le S(B_{>k}) - W_0 + 6n + 2 = S(B_{>k}) - 4n - 2 < -1 + S(B_{>k}) = Q_1(c_k, r_k)$ (using $S(B_{<k}) \le W_{k-1} - W_0$). So $\arg\max = \pi^B(c_k)$.
4. **$r_k$:** $Q_1(r_k, c_m) = -1 + V_1(c_m)$, strictly maximized at $m = \min(B_{>k} \cup \{n+1\})$ by (2).
5. **$d_k$:** $Q_1(d_k, x) < Q_1(d_k, y)$ (gap $\ge 1$). For $k = 0$: $\arg\max = y$. For $1 \le k \le j$: $Q_1(d_k, d_{k-1}) = V_1(y) + 4n + 1 - k > V_1(y) = Q_1(d_k, y)$. For $k = j + 1$ (if $j < 2n$): $Q_1(d_{j+1}, d_j) = V_1(y) + 4n - j > V_1(y) = Q_1(d_{j+1}, y)$ (since $j \le 2n - 1$). For $k > j + 1$: $Q_1(d_k, d_{k-1}) = V_1(y) - 1 < V_1(y) = Q_1(d_k, y)$. Thus $d_k$ matches $\pi_{j+1}^B(d_k)$ for $j < 2n$, matches $\pi_{R1}^B(d_k)$ when $i = n$ (i.e., $B = \{1, \dots, n - 1\}$) and $j \in \{2n, 2n + 1\}$ (where all $d_1, \dots, d_{2n}$ go to $d_{k-1}$), and stays at $\pi_{2n}^{\{1,\dots,n\}}(d_k)$ when $B = \{1,\dots,n\}, j = 2n$.
6. **$b_k$ for $k \in B$:** $V_1(b_k) = W_k - 1 + S(B_{>k}) = S(B_{<k}) + W_k - 1 - S(B_{<k}) + S(B_{>k})$. Since $S(B) = S(B_{<k}) + W_{k-1} + S(B_{>k}) \le W_{k-1} - W_0 + W_{k-1} + S(B_{>k}) = W_k - W_0 + S(B_{>k})$, we get
   $$V_1(b_k) - V_1(y) \ge W_0 - 1 = 10n + 3.$$
   Meanwhile $Q_1(b_k, x) < Q_1(b_k, y) = V_1(y) + 1$, $Q_1(b_k, d_m) \le 2m + V_1(y) + 4n + 1 - m \le V_1(y) + 6n + 1 < V_1(b_k)$ (since $m \le 2n$), and for $m > k$: $Q_1(b_k, f_m) \le V_1(y) < V_1(b_k)$ (if $m \in B$) or $Q_1(b_k, f_m) \le V_1(y) + 6n + 2 - W_{m-1} < V_1(y) < V_1(b_k)$ (if $m \notin B$). Hence $\arg\max = a_k$.
7. **$b_\ell$ for $\ell \notin B$:** Notice for every $m > \ell$, $Q_1(b_\ell, f_m) \le V_1(y) < V_1(b_\ell)$ (if $m \in B$, since $V_1(c_m) = S(B_{\ge m}) \le S(B) = V_1(y)$) and $Q_1(b_\ell, f_m) \le V_1(y) + 6n + 2 - W_{m-1} < V_1(y) < V_1(b_\ell)$ (if $m \notin B$, since $W_{m-1} \ge W_1 = 20n + 8$). Also $Q_1(b_\ell, x) = V_1(x) < V_1(y) < Q_1(b_\ell, y) = V_1(y) + 1$.
   - Compare $d_1, \dots, d_{2\ell}$:
     - If $j = 0$: $Q_1(b_\ell, d_m) = V_1(y) + 2m$, strictly maximized at $m = 2\ell$ (giving $V_1(y) + 4\ell \ge V_1(y) + 4 > V_1(y) + 1$).
     - If $j \ge 1$: for $m \le \min(j, 2\ell)$, $Q_1(b_\ell, d_m) = V_1(y) + 4n + 1 + m$, strictly increasing in $m$; for $j < m \le 2\ell$, $Q_1(b_\ell, d_m) = V_1(y) + 2m \le V_1(y) + 4n < V_1(y) + 4n + 2$. Thus the unique maximizer among $d_1, \dots, d_{2\ell}, x, y$ is $d_{\min(j, 2\ell)}$, matching $\pi_{j+1}^B(b_\ell)$!
   - Compare $a_\ell$: $Q_1(b_\ell, a_\ell) = V_1(b_\ell) + q(V_1(g_\ell) - V_1(b_\ell))$. Since $V_1(g_\ell) = W_\ell - 1 + S(B_{>\ell}) \le M - 1 < M = 1/q$ and $V_1(b_\ell) \ge 0$, for **any** $\ell \notin B$ and **any** $j \le 2i$ with $j \le 2\ell$ (so $d_{\min(j, 2\ell)}$ achieves $Q_1(b_\ell, d_{\min(j, 2\ell)}) \ge V_1(b_\ell) + 1$: for $j = 0$, $4\ell - 1 \ge 3$; for $j = 1$, $(4n + 2) - 4\ell \ge 2$; for $j \ge 2$, $(4n+1+j) - (4n+1+(j-1)) = 1$, including the boundary case $\ell = i, j = 2i$), we have:
       $$Q_1(b_\ell, a_\ell) = V_1(b_\ell) + q(V_1(g_\ell) - V_1(b_\ell)) \le V_1(b_\ell) + \frac{M - 1}{M} < V_1(b_\ell) + 1 \le Q_1(b_\ell, d_{\min(j, 2\ell)}).$$
     - For $\ell = i$ at $j = 2i + 1$: there is no $d_{2i+1}$ edge from $b_i$, so the best non-$a_i$ action is $d_{2i}$ with value $V_1(b_i) = V_1(y) + 4n + 1 + 2i$. Meanwhile $V_1(g_i) = W_i - 1 + S(B_{>i})$ and $V_1(y) = W_{i-1} - W_0 + S(B_{>i})$, so
       $$V_1(g_i) - V_1(b_i) = W_{i-1} + W_0 - 4n - 2 - 2i = W_{i-1} + 6n + 2 - 2i > 0,$$
       hence $Q_1(b_i, a_i) > V_1(b_i) = Q_1(b_i, d_{2i})$ strictly! Thus $b_i$ switches to $a_i$!
     - For $\ell > i$, $\ell \notin B$ at $j = 2i + 1$: $j = 2i + 1 < 2(i+1) \le 2\ell$, so $b_\ell$ has $d_{2i+1}$ with value $V_1(b_\ell) + 1 > Q_1(b_\ell, a_\ell)$ and switches to $d_{2i+1}$!
     - For $B = \{1,\dots,n\}, j = 2n$: all $b_k$ have $k \in B$, so every state keeps its action — optimal!

This proves $\pi_j^B \to \pi_{j+1}^B$ for $0 \le j \le 2i$, $\pi_{2i+1}^B \to \pi_{R1}^B$, and $\pi_j^{\{1,\dots,n\}} \to \pi_{j+1}^{\{1,\dots,n\}}$ for $0 \le j < 2n$, ending at the optimal policy $\pi_{2n}^{\{1,\dots,n\}}$.

### Phase B: $\pi_{R1}^B \to \pi_{R2}^B$

Let $i = \min(\{1,\dots,n\} \setminus B)$ (so $\{1,\dots,i-1\} \subseteq B$). Set $U := S(B_{>i})$.
In $\pi_{R1}^B$, all base states $\{c_k, r_k, x, y\}$ and $\{b_k : k \neq i\}$ keep their $\pi^B$ actions, while $b_i \mapsto a_i$, $d_k \mapsto d_{k-1}$ for $1 \le k \le \min(2i+2, 2n)$, and $b_\ell \mapsto d_{2i+1}$ for $\ell > i, \ell \notin B$. Thus:
- $V_1(r_i) = -1 + U$, $V_1(b_i) = V_1(g_i) = W_i - 1 + U$, $V_1(f_i) = W_{i-1} - 4n - 1 + U$, $V_1(c_i) = -1 + U$.
- By backward induction on $j = i-1, i-2, \dots, 1$: since $i \notin B$, we have $\pi_{R1}^B(r_{i-1}) = \pi^B(r_{i-1}) = c_{\min(B_{>i} \cup \{n+1\})}$ (not $c_i$), so $V_1(r_{i-1}) = -1 + U$, $V_1(b_{i-1}) = W_{i-1} - 1 + U$, and $V_1(c_{i-1}) = W_{i-2} + U = W_{i-1} - W_{i-2} + U$; for $j \le i - 2$, $V_1(r_j) = -1 + V_1(c_{j+1}) = W_{i-1} - W_j - 1 + U$, $V_1(b_j) = W_j + V_1(r_j) = W_{i-1} - 1 + U$, and $V_1(c_j) = 1 - W_{j-1} + V_1(b_j) = W_{i-1} - W_{j-1} + U$. Thus for all $1 \le j < i$ (matching $\pi^B$ identically, since none of these states reaches $b_i$):
  $$V_1(b_j) = W_{i-1} - 1 + U, \qquad V_1(c_j) = W_{i-1} - W_{j-1} + U, \qquad V_1(r_j) = W_{i-1} - W_j - 1 + U.$$
- Notice $V_1(y) = S(B) = W_{i-1} - W_0 + U$ uniformly for both $i = 1$ (where $V_1(y) = U$) and $i > 1$ (where $V_1(y) = V_1(c_1) = W_{i-1} - W_0 + U$).
- And $V_1(x) = V_1(y) - (4n+1)$ if $i > 1$, else $-1 + U = V_1(y) - 1$ (if $B = \emptyset$) or $S(B_{>1}) - 4n - 1 = V_1(y) - (4n+1)$ (if $i = 1, B \neq \emptyset$). In all cases $V_1(x) \le V_1(y) - 1$.
- Also $|V_1(s)| \le M - 1$ for all $s \in S$: $V_1(b_j) = W_{i-1} - 1 + U < V_1(b_i) = W_i - 1 + U \le M - 1$, $V_1(b_k) \le M - 1$ for $k \in B_{>i}$, $V_1(b_\ell) \le V_1(y) + 6n + 1 = W_{i-1} - 4n - 3 + U < M - 1$ for $\ell > i, \ell \notin B$, $V_1(d_k) \le V_1(y) + 4n + 1 = W_{i-1} - 6n - 3 + U < M - 1$, and $V_1(s) \ge -W_{n-1} - 4n > -(M - 1)$ (since $V_1(b_k), V_1(g_k), V_1(d_k), V_1(y) \ge 0$, $V_1(r_k), V_1(c_k) \ge -1$, $V_1(x) \ge -4n - 1$, and $V_1(f_k) \ge -W_{k-1} - 4n$).
- Notice $Q_1(s, f_i) = V_1(f_i) = W_{i-1} - 4n - 1 + U$!
  - At **$x$**: $Q_1(x, f_i) = W_{i-1} - 4n - 1 + U > W_{i-1} - (10n+4) + U = V_1(y) > V_1(x)$ (and exceeds every $Q_1(x, f_m)$ for $m \neq i$, since for $m < i$, $V_1(f_m) = V_1(c_m) - (4n+1) = W_{i-1} - W_{m-1} - 4n - 1 + U < V_1(f_i)$; for $m > i, m \in B$, $V_1(f_m) \le U - 4n - 1 < V_1(f_i)$; for $m > i, m \notin B$, $V_1(f_m) \le V_1(y) + 2n + 1 - W_{m-1} < V_1(f_i)$). Thus $x \mapsto f_i$.
  - At **$c_i$**: $Q_1(c_i, f_i) = W_{i-1} + U > -1 + U = Q_1(c_i, r_i)$. Thus $c_i \mapsto f_i$.
  - At **$b_j$ ($1 \le j < i$)**: $Q_1(b_j, f_i) = (4n+1) + V_1(f_i) = W_{i-1} + U > W_{i-1} - 1 + U = V_1(b_j)$ (gap $+1$!). Meanwhile $Q_1(b_j, a_j) = V_1(b_j)$ (since $V_1(g_j) = V_1(b_j)$), $Q_1(b_j, f_m) = V_1(c_m) = W_{i-1} - W_{m-1} + U < V_1(b_j)$ for $j < m < i$, $Q_1(b_j, f_m) \le U < W_{i-1} + U$ for $m > i, m \in B$ (and $\le V_1(y) + 6n + 2 - W_{m-1} < V_1(y)$ for $m > i, m \notin B$), and $Q_1(b_j, y), Q_1(b_j, x), Q_1(b_j, d_m) \le V_1(y) + 6n + 1 = W_{i-1} - 4n - 3 + U < W_{i-1} + U$. Thus $b_j \mapsto f_i$.
  - At **$y$**: $Q_1(y, c_i) = -1 + U < U \le W_{i-1} - W_0 + U = V_1(y)$. So $y$ stays at $\pi^B(y)$.
  - At **$c_j$ ($j < i$)**: $Q_1(c_j, r_j) = W_{i-1} - W_j - 1 + U < W_{i-1} - W_{j-1} + U = V_1(c_j)$, so $c_j$ stays at $f_j$.
  - At **$r_j$ ($j < i$)**: $Q_1(r_j, c_i) = -2 + U < W_{i-1} - W_j - 1 + U = V_1(r_j)$ (at $j = i - 1$, $-2 + U < -1 + U$; for $j \le i - 2$, $W_{i-1} - W_j \ge W_j > 0$), so $r_j$ stays at $\pi^B(r_j)$.
  - At **$c_k, r_k$ ($k > i$)**: unchanged (values equal $S(B_{\ge k})$ or $-1 + S(B_{>k})$).
  - At **$b_i$**: $V_1(b_i) = W_i - 1 + U$ exceeds $Q_1(b_i, f_m) \le U$ ($m > i$) and $V_1(y) + 6n + 1 \le W_{i-1} + U$, so $b_i$ stays at $a_i$.
  - At **$b_k$ ($k \in B_{>i}$)**: $V_1(b_k) = W_k - 1 + S(B_{>k}) > V_1(y) + 6n + 1$ (since $V_1(y) \le W_{i-1} - W_0 + S(B_{>i}) \le W_{k-1} - W_0 + W_{k-1} + S(B_{>k}) = W_k - W_0 + S(B_{>k})$, giving $V_1(b_k) - V_1(y) \ge W_0 - 1 = 10n + 3 > 6n + 1$).
  - At **$d_k$**: since $V_1(x) < V_1(y)$, same calculation as Phase A advances $d_{\min(2i+3, 2n)}$ (if $2i + 3 \le 2n$; else all $d_k$ keep their actions).
  - At **$b_\ell$ ($\ell > i, \ell \notin B$)**: since $2i + 2 \le 2\ell \le 2n$, $b_\ell$ advances from $d_{2i+1}$ to $d_{2i+2}$ (strict gap $1$ over $d_{2i+1}$ and $> 0$ over $a_\ell$ since $V_1(g_\ell) \le M - 1$).

Thus $\pi_{R1}^B \to \pi_{R2}^B$.

### Phase C: $\pi_{R2}^B \to \pi_{R3}^B$

In $\pi_{R2}^B$, $c_i \mapsto f_i$, $x \mapsto f_i$, and $b_j \mapsto f_i$ ($1 \le j < i$). Thus:
- $V_1(r_i) = -1 + U$, $V_1(b_i) = W_i - 1 + U$, $V_1(f_i) = W_{i-1} - 4n - 1 + U$, $V_1(c_i) = W_{i-1} + U$.
- $V_1(x) = W_{i-1} - 4n - 1 + U$.
- For all $1 \le j < i$: $V_1(b_j) = W_{i-1} + U$, $V_1(f_j) = W_{i-1} - W_{j-1} - 4n + U$, $V_1(c_j) = W_{i-1} - W_{j-1} + 1 + U$.
- For $1 \le j < i$: since $\pi^B(r_j) = c_{j+1}$ if $j \le i - 2$ and $\pi^B(r_{i-1}) = c_{\min(B_{>i} \cup \{n+1\})}$ (because $i \notin B$!):
  - for $j = i - 1$: $V_1(r_{i-1}) = -1 + U$, $V_1(g_{i-1}) = W_{i-1} - 1 + U$;
  - for $1 \le j \le i - 2$: $V_1(r_j) = W_{i-1} - W_j + U$, $V_1(g_j) = W_{i-1} + U = V_1(b_j)$.
- $V_1(y) = W_{i-1} - W_0 + 1 + U$ (if $i > 1$), or $U$ (if $i = 1$). In both cases:
  $$V_1(x) - V_1(y) \ge (W_{i-1} - 4n - 1 + U) - (W_{i-1} - 10n - 3 + U) = 6n + 2.$$
  (For $i = 1$: $V_1(x) = W_0 - 4n - 1 + U = 6n + 3 + U = V_1(y) + 6n + 3$.)
- $|V_1(s)| \le M - 1$ for all $s \in S$. (Upper bound: $V_1(c_i) = W_{i-1} + U \le W_{i-1} + (W_n - W_i) = M - W_{i-1} < M - 1$, $V_1(b_i) = W_i - 1 + U \le M - 1$, $V_1(b_k) \le M - 1$, $V_1(d_k) \le V_1(y) + 4n + 1 \le W_{i-1} - 6n - 2 + U < M - 1$, and $V_1(b_\ell) \le V_1(y) + 6n + 1 \le W_{i-1} - 4n - 2 + U < M - 1$. Lower bound: $V_1(b_k), V_1(g_k), V_1(d_k), V_1(x), V_1(y) \ge 0$, $V_1(r_k), V_1(c_k) \ge -1$, and $V_1(f_k) \ge -W_{k-1} - 4n \ge -W_{n-1} - 4n > -(M - 1)$.)

Check every decision state (every gap is $\ge 1/M$ at $\gamma = 1$, **except** $b_j$ vs $a_j$ for $1 \le j \le i - 2$, which we resolve directly under $\gamma$!):
1. **$d_k$ ($0 \le k \le 2n$):** $Q_1(d_0, x) = V_1(x) + 4n + 1 > V_1(y) + 4n + 1 = Q_1(d_0, y)$. For $k \ge 1$: $Q_1(d_k, x) = V_1(x) \ge V_1(y) + 6n + 2$, whereas $Q_1(d_k, y) = V_1(y)$ and $Q_1(d_k, d_{k-1}) \le V_1(y) + 4n + 1 - k \le V_1(y) + 4n$. So $d_k \mapsto x$ for all $k$.
2. **$b_\ell$ ($\ell > i, \ell \notin B$):** $Q_1(b_\ell, x) = V_1(x) \ge V_1(y) + 6n + 2$. Meanwhile $Q_1(b_\ell, y) = V_1(y) + 1$, $Q_1(b_\ell, d_m) \le 2m + V_1(y) + 4n + 1 - m \le V_1(y) + 6n + 1$ (since $m \le 2n$), $Q_1(b_\ell, f_m) \le U < V_1(x)$ (for $m \in B_{>i}$), $Q_1(b_\ell, f_m) \le V_1(y) + 6n + 2 - W_{m-1} < V_1(y) < V_1(x)$ (for $m \notin B_{>i}$), and $Q_1(b_\ell, a_\ell) \le V_1(b_\ell) + \frac{M-1}{M} \le V_1(y) + 6n + 1 + \frac{M-1}{M} < V_1(x)$. So $b_\ell \mapsto x$.
3. **$y$:** $Q_1(y, c_i) = W_{i-1} + U$, strictly exceeding $Q_1(y, c_j) = W_{i-1} - W_{j-1} + 1 + U$ ($j < i$, gap $W_{j-1} - 1 \ge 10n+3$) and $Q_1(y, c_m) \le U$ ($m > i$, gap $\ge W_{i-1}$). So $y \mapsto c_i$.
4. **$r_j$ ($1 \le j < i$):** $Q_1(r_j, c_m) = -1 + V_1(c_m)$, strictly maximized at $m = i$ by (3). So $r_j \mapsto c_i$.
5. **$c_j$ ($1 \le j < i$):** For $j = i - 1$, $Q_1(c_{i-1}, f_{i-1}) = W_{i-1} - W_{i-2} + 1 + U = W_{i-2} + 1 + U > -1 + U = Q_1(c_{i-1}, r_{i-1})$. For $j \le i - 2$, $Q_1(c_j, f_j) = W_{i-1} - W_{j-1} + 1 + U > W_{i-1} - W_j + U = Q_1(c_j, r_j)$ (gap $W_{j-1} + 1$). So $c_j$ stays at $f_j$.
6. **$x, c_i, c_k, r_k$ ($k > i$), $b_i$, $b_k$ ($k \in B_{>i}$):**
   - $x$ stays at $f_i$ (beats $f_j$ for $j < i$ by $W_{j-1} - 1$, $f_m$ for $m > i$ by $\ge W_{i-1}$ or $W_{m-1}$).
   - $c_i$ stays at $f_i$ (gap $W_{i-1} + 1$).
   - $c_k, r_k$ ($k > i$) unchanged (same bounds as Phase A).
   - $b_i$: $V_1(b_i) = W_i - 1 + U$ strictly beats $V_1(x) + 4n + 1 = W_{i-1} + U$, $V_1(y) + 6n + 1$, and $Q_1(b_i, f_m) \le U$.
   - $b_k$ ($k \in B_{>i}$): $V_1(b_k) = W_k - 1 + S(B_{>k}) > W_{i-1} + U = V_1(x) + 4n + 1$ (since $W_{i-1} + S(B_{>i}) \le W_{k-1} + W_{k-1} - W_0 + S(B_{>k}) = W_k - W_0 + S(B_{>k})$, gap $\ge W_0 - 1 = 10n+3 > 4n+1$!).
7. **$b_j$ ($1 \le j < i$):** $Q_1(b_j, f_i) = W_{i-1} + U$ strictly beats $x$ (gap $4n+1$), $y$ (gap $W_0 - 2 \ge 10n+2$), $d_m$ ($m \le 2j < 2n$, value $\le 4j + V_1(y) + 4n + 1 \le V_1(y) + 8n - 3 < W_{i-1} + U$, since $V_1(y) \le W_{i-1} - 10n - 3 + U$), and $f_m$ ($j < m < i$ gives $W_{i-1} - W_{m-1} + 1 + U < W_{i-1} + U$; $m > i$ gives $\le U$ or $< V_1(y)$).
   - Against $a_j$ for $j = i - 1$: $V_1(g_{i-1}) = W_{i-1} - 1 + U = V_1(b_{i-1}) - 1$, so $Q_1(b_{i-1}, f_i) - Q_1(b_{i-1}, a_{i-1}) = q = 1/M$, hence $Q_\gamma(b_{i-1}, f_i) - Q_\gamma(b_{i-1}, a_{i-1}) \ge 3/(4M) > 0$.
   - Against $a_j$ for $1 \le j \le i - 2$: here $Q_1(b_j, f_i) = Q_1(b_j, a_j)$ ties at $\gamma = 1$, so we compare directly under $\gamma = 1 - \varepsilon$. In $\pi_{R2}^B$, $b_j$ and $b_{j+1}$ both take $f_i$, so $V_\gamma(b_j) = V_\gamma(b_{j+1})$, and the path from $g_j$ is $g_j \xrightarrow{W_j} r_j \xrightarrow{-1} c_{j+1} \xrightarrow{4n+1} f_{j+1} \xrightarrow{-W_j - 4n} b_{j+1}$. Expanding gives:
     $$V_\gamma(g_j) = W_j(1 - \gamma^3) - \gamma + \gamma^2(4n+1) - \gamma^3(4n) + \gamma^4 V_\gamma(b_j).$$
     Hence:
     $$Q_\gamma(b_j, f_i) - Q_\gamma(b_j, a_j) = V_\gamma(b_j) - \gamma(1-q)V_\gamma(b_j) - \gamma q V_\gamma(g_j) = \varepsilon(1-q)V_\gamma(b_j) + q\big(V_\gamma(b_j) - \gamma V_\gamma(g_j)\big),$$
     where
     $$V_\gamma(b_j) - \gamma V_\gamma(g_j) = \varepsilon\Big[(1+\gamma+\gamma^2+\gamma^3+\gamma^4) V_\gamma(b_j) - \gamma(1+\gamma+\gamma^2) W_j + \gamma^2 - 4n\gamma^3\Big].$$
     Since $n \ge 1$, $M \ge 28$, and $D = 16(n+1)^2 M^4 > 10^7$, we have $\gamma = 1 - \varepsilon > 99/100$, so $1 + \gamma + \gamma^2 + \gamma^3 + \gamma^4 > 4$ and $\gamma(1 + \gamma + \gamma^2) < 3$. Since $j \le i - 2$ and $U \ge 0$, $V_1(b_j) = W_{i-1} + U \ge 2 W_j$, and by Lemma 2, $V_\gamma(b_j) \ge 2W_j - 1$. Thus the bracket is at least
     $$4(2W_j - 1) - 3W_j - 4n = 5W_j - 4n - 4 > 0$$
     (since $W_j \ge 20n + 8$). Since $V_\gamma(b_j) > 0$ as well, $Q_\gamma(b_j, f_i) > Q_\gamma(b_j, a_j)$ strictly!

Thus $\pi_{R2}^B \to \pi_{R3}^B$.

### Phase D: $\pi_{R3}^B \to \pi_0^{B'}$ where $B' = (B \cup \{i\}) \setminus \{1,\dots,i-1\}$

In $\pi_{R3}^B$:
- $V_1(r_i) = -1 + U$, $V_1(b_i) = W_i - 1 + U$, $V_1(f_i) = W_{i-1} - 4n - 1 + U$, $V_1(c_i) = W_{i-1} + U$.
- $V_1(y) = V_1(c_i) = W_{i-1} + U = S(B')$, and $V_1(x) = V_1(f_i) = S(B') - (4n+1)$ (since $\min(B') = i$!).
- For $1 \le j < i$: $V_1(r_j) = -1 + V_1(c_i) = W_{i-1} - 1 + U$, $V_1(b_j) = V_1(c_i) = W_{i-1} + U$, $V_1(f_j) = W_{i-1} - W_{j-1} - 4n + U$, $V_1(c_j) = W_{i-1} - W_{j-1} + 1 + U$.
- $V_1(d_0) = V_1(x) + 4n + 1 = V_1(y)$, and for $1 \le k \le 2n$: $V_1(d_k) = V_1(x) = V_1(y) - (4n+1)$.
- For $\ell > i, \ell \notin B$: $V_1(b_\ell) = V_1(x) = V_1(y) - (4n+1)$.
- For $k > i$: $V_1(c_k), V_1(r_k), V_1(b_k)$ (for $k \in B_{>i}$) are identical to those in $\pi_0^{B'}$.
- Clearly $|V_1(s)| \le M - 1$ for all $s \in S$ (upper bound: $V_1(b_k) \le M - 1$, $V_1(c_i) = V_1(y) = W_{i-1} + U < M - 1$, $V_1(b_j) = V_1(y) < M - 1$, $V_1(d_k), V_1(b_\ell) \le V_1(y) < M - 1$; lower bound: $V_1(b_k), V_1(g_k), V_1(d_k), V_1(x), V_1(y) \ge 0$, $V_1(r_k), V_1(c_k) \ge -1$, and $V_1(f_k) \ge -W_{n-1} - 4n > -(M - 1)$).

Check every decision state at $\gamma = 1$ (every gap $\ge 1$):
1. **$d_k$ ($0 \le k \le 2n$):** $Q_1(d_k, y) - Q_1(d_k, x) = V_1(y) - V_1(x) = 4n+1$; for $k \ge 1$, $Q_1(d_k, d_{k-1}) \le V_1(y) - 1 < V_1(y)$. So $d_k \mapsto y$.
2. **$b_j$ ($1 \le j < i$):** $Q_1(b_j, y) = V_1(y) + 1$ strictly beats $f_i$ ($V_1(y)$), $x$ ($V_1(x)$), $d_m$ ($m \le 2j \le 2n - 2$, value $\le 4(n-1) + V_1(x) = V_1(y) - 5$), $f_m$ ($j < m < i$: $V_1(y) - W_{m-1} + 1 < V_1(y)$; $m > i$: $\le U < V_1(y)$ or $\le V_1(x) + 6n + 2 - W_{m-1} < V_1(y)$), and $a_j$ (since $V_1(g_j) = W_j + V_1(r_j) = W_j - 1 + V_1(y) \le M - 1$, so $Q_1(b_j, a_j) \le V_1(y) + \frac{M-1}{M} < V_1(y) + 1$). So $b_j \mapsto y$.
3. **$b_\ell$ ($\ell > i, \ell \notin B$):** $Q_1(b_\ell, y) = V_1(y) + 1$ strictly beats $x$ ($V_1(x)$), $d_m$ ($\le 4n + V_1(x) = V_1(y) - 1$), $f_m$ ($\le U < V_1(y)$ or $< V_1(y)$), and $a_\ell$ ($\le V_1(b_\ell) + \frac{M-1}{M} < V_1(x) + 1 < V_1(y)$). So $b_\ell \mapsto y$.
4. **$c_j$ ($1 \le j < i$):** $Q_1(c_j, r_j) = V_1(y) - 1 > V_1(y) - W_{j-1} + 1 = Q_1(c_j, f_j)$ (gap $W_{j-1} - 2 \ge 10n + 2$). So $c_j \mapsto r_j$.
5. **$x, y, c_i, r_j$ ($j < i$), $c_k, r_k$ ($k > i$), $b_k$ ($k \in B'$):**
   - $x$ stays at $f_i$ (gap $\ge W_0 - 1$ over $f_j$ for $j < i$, gap $\ge W_{i-1}$ over $m > i$);
   - $y$ stays at $c_i$ (gap $\ge W_0 - 1$ over $j < i$, $\ge W_{i-1}$ over $m > i$);
   - $c_i$ stays at $f_i$ (gap $W_{i-1} + 1$);
   - $r_j$ ($j < i$) stays at $c_i$ (same gap as $y$);
   - $c_k, r_k$ ($k > i$) unchanged;
   - $b_k$ ($k \in B'$): $V_1(b_k) = W_k - 1 + S(B'_{>k}) \ge V_1(y) + W_0 - 1 = V_1(y) + 10n + 3$, strictly exceeding $y$ ($V_1(y) + 1$), $x$, $d_m$ ($\le V_1(y) - 1$), and $f_m$ ($\le V_1(y)$).

Thus $\pi_{R3}^B \to \pi_0^{B'}$, matching $\pi_0^{B'}$ identically!

---

## 5. Main Theorem

**Theorem.** For every $n \ge 1$, consider the normalized SSG $G_n = G(M_n)$ (with $|V_R(G_n)| = 2n^2 + 16n + 5$, $|V(G_n)| = 2n^2 + 23n + 12$, and total encoding bit-size $\Theta(n^3)$) and any live initial permutation $f_0$ of $V_R(G_n)$ placing $\{(s, \pi_0^\emptyset(s)) : s \in S\}$ above all other random vertices. Then **every** execution of Gimbert–Horn's Algorithm 2 starting from $f_0$ (under arbitrary tie-breaking on Line 6) executes **at least $9 \cdot 2^n - 8$ loop iterations** before returning the optimal strategy $\sigma_{\pi_{2n}^{\{1,\dots,n\}}}$. In particular, the worst-case number of loop iterations is at least $2^{\Omega(\sqrt{|V_R|})} = 2^{\Omega(|G_n|^{1/3})}$, refuting polynomiality.

*Proof.* By Lemma 1 and Sections 3–4, Algorithm 2 traces the exact sequence of policies:
- For each subset $B \subsetneq \{1,\dots,n\}$ in standard binary-counter order (incrementing $B \mapsto B' = (B \cup \{i\}) \setminus \{1,\dots,i-1\}$ where $i = \min(\{1,\dots,n\} \setminus B)$):
  $$\pi_0^B \to \pi_1^B \to \dots \to \pi_{2i+1}^B \to \pi_{R1}^B \to \pi_{R2}^B \to \pi_{R3}^B \to \pi_0^{B'},$$
  which consists of $(2i + 1) + 4 = 2i + 5$ transitions.
- For the final subset $B = \{1,\dots,n\}$:
  $$\pi_0^{\{1,\dots,n\}} \to \pi_1^{\{1,\dots,n\}} \to \dots \to \pi_{2n}^{\{1,\dots,n\}},$$
  which consists of $2n$ transitions.

In binary counting from $0$ to $2^n - 1$, the index $i = \min(\{1,\dots,n\} \setminus B)$ equals $k$ ($1 \le k \le n$) for exactly $2^{n-k}$ subsets $B$ (those containing $\{1,\dots,k-1\}$ and omitting $k$). Hence the total number of transitions before reaching $\pi_{2n}^{\{1,\dots,n\}}$ is
$$\sum_{k=1}^n (2k + 5) 2^{n-k} + 2n = 2 \sum_{k=1}^n k 2^{n-k} + 5(2^n - 1) + 2n.$$
Using the identity $\sum_{k=1}^n k 2^{n-k} = 2^{n+1} - n - 2$ (checked by induction: for $n=1$, $1 = 4 - 1 - 2$; for $n \to n+1$, $2(2^{n+1}-n-2) + (n+1) = 2^{n+2} - (n+1) - 2$), this equals
$$2(2^{n+1} - n - 2) + 5(2^n - 1) + 2n = (4 + 5)2^n - 9 = 9 \cdot 2^n - 9.$$
Since none of the first $9 \cdot 2^n - 9$ policies is optimal, Lemma 1(5) guarantees Algorithm 2 cannot terminate before entering the iteration with strategy $\sigma_{\pi_{2n}^{\{1,\dots,n\}}}$. Including that iteration gives **at least $9 \cdot 2^n - 8$ loop iterations** unconditionally (for every valid choice of $g$ on Line 6). $\square$

---

## 6. Exact Verification

[`verify.py`](verify.py) (zero floats, zero `float` identifiers, zero `/` or `//`; exact `fractions.Fraction` arithmetic) verifies:
- **Suite 1:** Verbatim execution of Gimbert–Horn Algorithm 2 (with explicit `DetAtt` regions, liveness checks, Bellman checks in $G_n[\sigma_f]$, and exact normalization bounds) on $G_1, G_2, G_3$ under two opposite tie-breaking rules (`asc` and `desc`), confirming actual loop counts `11, 29, 65` (exceeding the lower bound `9 * 2^n - 8 = 10, 28, 64` by one final self-consistency check at $\sigma^*$), identical strategy trajectories, and strictly unique maximizers at every Max vertex at every step.
- **Suite 2:** Exact closed-form $V_1^\pi$ integer property ($\max |V_1^\pi| = M - 1$), perturbation bounds $|V_\gamma^\pi - V_1^\pi| \le \frac{1}{16M}$ and $|Q_\gamma^\pi - Q_1^\pi| \le \frac{1}{8M}$, exact affine shift identity on $G_n$, exact $\pi_{R2}^B$ algebraic identity for all $1 \le j \le i - 2$, exact vertex counts $|V_R| = 2n^2 + 16n + 5$ and $|V| = 2n^2 + 23n + 12$, and all $9 \cdot 2^n - 9$ strict transitions plus terminal optimality for $n = 1, 2, 3, 4$.
- **Suite 3:** Closed-form $V_1^\pi$ table and two-sided bound $|V_1^\pi(s)| \le M - 1$ verified across all $2^n$ subsets $B \subseteq \{1,\dots,n\}$ and all four phases ($\pi_j^B$, $\pi_{R1}^B$, $\pi_{R2}^B$, $\pi_{R3}^B$) for $n = 1, 2, 3, 4$.
- **Suite 4:** AST purity check (`0` float constants, `0` `float` names, `0` `Div`/`FloorDiv`).
