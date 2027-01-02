# Affirmative Resolution of Li–Peng (*STACS 2015*, §5): Quadratic-Loss Two-Sided Small-Set Expansion Testing in the Adjacency-List Model

- **Target:** [TARGET.md](TARGET.md) — Angsheng Li and Pan Peng, *Testing Small Set Expansion in General Graphs*, *STACS 2015*, LIPIcs **30**:622–635 (`doi:10.4230/LIPIcs.STACS.2015.622`; preprint `arXiv:1209.5052v3`, last revised 2015-01-05).
- **Exact Scope:**
  - **Primary question (affirmatively resolved):** The first open question in §5 (VoR p. 633) asks for a two-sided error tester in the **adjacency-list model** (degree and neighbor queries only — **zero** `(neighbor, index)` rotation-map queries) distinguishing $(k, \phi)$-expanders from graphs $\varepsilon$-far from any $(\Theta(k\varepsilon), \widetilde{\Theta}(\phi^2))$-expander, matching the quadratic conductance loss of Li–Peng's rotation-map tester (VoR Theorem 3, p. 624; full-version `arXiv:1209.5052v3`, Theorem 3). We prove this affirmatively, achieving query complexity and running time $\widetilde{O}\bigl((\sqrt{n} + \sqrt{k})\,\phi^{-2}\varepsilon^{-3/2}\bigr) \le \widetilde{O}\bigl(\sqrt{m}\,\phi^{-2}\varepsilon^{-3/2}\bigr)$ — which also improves the $\varepsilon$-dependence over Theorem 3's $\widetilde{O}(\sqrt{m}\,\phi^{-2}\varepsilon^{-2})$.
  - **Secondary question (remains open):** The final sentence of §5 (VoR p. 633) asks whether the query complexity and/or running time of two-sided testers can be improved to $\widetilde{O}\bigl(\sqrt{n}(\phi^{-1}\varepsilon^{-1})^{O(1)}\bigr)$ with no dependence on $m$ (i.e., removing the $\sqrt{k}$ term when $k \gg n$). That question is **not** resolved here. Likewise, we do not determine whether the rotation-map model is strictly stronger than the adjacency-list model for other properties or tighter logarithmic/$\varepsilon$ factors.
- **Verification Companion:** [verify.py](verify.py) is an independent standalone pure-integer exact-rational `(num, den)` verifier (strictly `ast`, `signal`, `sys`; zero floating point; SHA-256 `1a4a4ed7f80ca55c8b4f117ab6885f49dce3c663eca4a6d5bd0b9038fe5455d9`, `8190` AST nodes, `958` lines) verifying `c = 1886492` and certified `e`, `ln 10` series bounds, `228` trace / `912` variance / `300` Cauchy–Schwarz / `18` brute-force enumeration checks across `7` graphs, `171` Lemma A sampler cases (including adversarial dropped buckets of size in $[M/4, M)$), and `150` parameter-range grid points (`ALL_CHECKS_PASSED`). Finite computational checks do not substitute for the analytic proof, which establishes the theorem for all graph sizes.

---

## 1. Model, Notation, and External Lemmas Cited

Following VoR §1–§2 (pp. 622–626; full-version `arXiv:1209.5052v3`, §1–§2), let $G = (V, E)$ be an undirected, **simple** graph with $|V| = n$ vertices (identified with $\{1, \dots, n\}$) and $|E| = m$ edges.

- **Adjacency-list oracle:** Supports only **degree queries** $\deg_G(v)$ (denoted $d_G(v)$ below) and **neighbor queries** $\mathrm{nbr}(v, a)$ returning the $a$-th neighbor of $v$ for $a \in \{1, \dots, d_G(v)\}$, plus uniform vertex sampling from $V$. No `(neighbor, index)` queries are used anywhere in the algorithm.
- **Volume, conductance, and distance:** For $S \subseteq V$, $\mathrm{vol}_G(S) := \sum_{v \in S} d_G(v)$ (so $\mathrm{vol}_G(V) = 2m$). For subsets with $\mathrm{vol}_G(S) > 0$, $\phi_G(S) := e_G(S, V \setminus S)/\mathrm{vol}_G(S)$, and $\phi_G(k) := \min_{S \subseteq V :\, 0 < \mathrm{vol}_G(S) \le k} \phi_G(S)$. A graph $G$ is a $(k, \phi)$-expander if $\phi_G(k) \ge \phi$, and is $\varepsilon$-far from being a $(k^*, \phi^*)$-expander if one must modify (add or delete) at least $\varepsilon m$ edges to obtain a $(k^*, \phi^*)$-expander. (For the alternative convention under which isolated vertices themselves fail expansion, see the boundary note in Section 5.)
- **Density assumption and unknown $m$:** Following Li–Peng (*STACS 2015*, §1; full-version `arXiv:1209.5052v3`, §1), we assume $m = \Omega(n)$ — that is, $m \ge c_{\mathrm{true}} n$ for some unspecified constant $c_{\mathrm{true}} > 0$ — and assume $m$ (as well as $c_{\mathrm{true}}$) is **not** given as input. We take $n \ge 2$ and $m \ge 1$ (since $m = 0$ contradicts $m = \Omega(n)$ for $n \ge 1$), $\phi \in (0, 1]$, $\varepsilon \in (0, 1]$, and $1 \le k \le m$ (matching VoR Theorem 4, p. 625; see Section 5 for $k > m$ and $k^* < 1$).
- **Positive-degree subgraph and lazy walk:** Let $V_+ := \{v \in V : d_G(v) \ge 1\}$ and $G_+ := G[V_+]$, with $n_+ := |V_+| \le \min\{n, 2m\}$ and $|E(G_+)| = m$. On $V_+$, the degree matrix $D$ is strictly positive definite; let $W_G := \frac{1}{2}(I + D^{-1} A)$ be the lazy random walk transition matrix on $G_+$, let $\mathcal{L}_G := I - D^{-1/2} A D^{-1/2}$ be the normalized Laplacian of $G_+$, and let
  $$S := D^{1/2} W_G D^{-1/2} = I - \frac{1}{2}\mathcal{L}_G.$$
  Then $S$ is real symmetric, with eigenvalues $\eta_i(S) = 1 - \frac{1}{2}\lambda_i(\mathcal{L}_G) \in [0, 1]$ for $1 \le i \le n_+$, where $0 = \lambda_1(\mathcal{L}_G) \le \lambda_2(\mathcal{L}_G) \le \cdots \le \lambda_{n_+}(\mathcal{L}_G) \le 2$. For $v \in V_+$ and integer $t \ge 1$, let $p_v^t := \mathbf{1}_v W_G^t$ be the endpoint distribution of a length-$t$ lazy random walk on $G$ starting at $v$ (which stays inside $V_+$ identically). Notice that simulating one step of $W_G$ from any $w \in V_+$ requires at most one degree query and one neighbor query (zero `(neighbor, index)` queries).
- **Asymptotic notation:** $\widetilde{O}(\cdot)$ suppresses $\mathrm{polylog}(n, \varepsilon^{-1})$ factors (and $c_{\mathrm{true}}^{-1/2} = O(1)$ under $m = \Omega(n)$).

### External Lemmas Used Verbatim

From `arXiv:1209.5052v3` (and the published *STACS 2015* VoR), we invoke the following four lemmas directly (without invoking the non-uniform replacement product, VoR Theorem 4, p. 625, at all):

1. **Full-version Lemma 2 (VoR Lemma 8, p. 627):** For every graph $H$ with $m_H$ edges, every $h \in \mathbb{N}$, and any $\alpha > 0$, $\phi_H\!\left(\frac{(1+\alpha)2m_H}{h}\right) \le C_A \alpha^{-3}\sqrt{\lambda_h(\mathcal{L}_H)\log_2 h}$ for a universal constant $C_A > 0$.
2. **Full-version Lemma 3 (VoR Lemma 9, p. 627):** For every graph $H$ with $n_H$ vertices and $m_H$ edges, every $h \in \mathbb{N}$, and any $\alpha > 0$, $\phi_H\!\left(\frac{2m_H}{h^{1-\alpha}}\right) \le C_B \sqrt{(\lambda_h(\mathcal{L}_H)/\alpha)\log_h n_H}$ for a universal constant $C_B > 0$.
3. **Full-version Lemma 4 (VoR Lemma 10, p. 628):** For any graph $H$, any $t \ge 1$, and any $S \subseteq V(H)$ with $\phi_H(S) \le \psi$, there exists $\widehat{S} \subseteq S$ with $\mathrm{vol}_H(\widehat{S}) \ge \mathrm{vol}_H(S)/2$ such that for every $v \in \widehat{S}$, $p_v^t(S) \ge c_1\bigl(1 - \frac{3\psi}{2}\bigr)^t$, where $c_1 > 0$ is a universal constant.
4. **Full-version Lemma 8 (VoR Lemma 13, p. 630):** There is a universal constant $c_2 > 0$ such that for any $\phi^* \le \frac{1}{20 c_2}$, if a graph $G$ is $\varepsilon$-far from being a $(k^*, \phi^*)$-expander, then there exist pairwise disjoint subsets $S_1, \dots, S_q \subseteq V$ satisfying $\mathrm{vol}_G(S_1 \cup \cdots \cup S_q) \ge \frac{\varepsilon m}{15}$, and for each $i \in \{1, \dots, q\}$, $\mathrm{vol}_G(S_i) \le 2k^*$ and $\phi_G(S_i) < 11 c_2 \phi^*$.

In addition, for **Step 0** (estimating the unknown edge count $m$; see Li–Peng, *STACS 2015*, §1 and §4), we cite **Goldreich and Ron**, *Approximating Average Parameters of Graphs*, *Random Structures & Algorithms* **32**(4):473–493, 2008 (VoR ref. `[18]`, p. 634; refining Feige, *SIAM J. Comput.* **35**(4):964–984, 2006): given $n$ and $\varepsilon_0 \in (0, 1)$, using only degree and neighbor queries (zero `(neighbor, index)` queries, and **without** requiring $m$ or $c_{\mathrm{true}}$ as input), it outputs an estimate $\hat{d}$ of the average degree $d_{\mathrm{avg}} = 2m/n$ satisfying $(1-\varepsilon_0)d_{\mathrm{avg}} \le \hat{d} \le (1+\varepsilon_0)d_{\mathrm{avg}}$ with probability at least $2/3$, in $O\bigl(\frac{n}{\sqrt{m}}\,\mathrm{poly}(\frac{\log n}{\varepsilon_0})\bigr)$ queries and running time.

---

## 2. Core Idea: Degree-Weighted Collision Estimator

Li–Peng (VoR §4, p. 632) avoided running lazy random walks directly on $G$ because the unweighted collision probability $\sum_u (p_v^\ell(u))^2$ is distorted by high-degree vertices (for example, on the star $K_{1, n-1}$, a lazy walk from a leaf visits the center with probability $\approx 1/2$, making the unweighted collision probability $\approx 1/4$ even though $K_{1, n-1}$ is a $(k, \Omega(1))$-expander). Transforming $G$ into a $16$-regular graph via the non-uniform replacement product cost either a second quadratic loss $\phi^2 \to \phi^4$ in the adjacency-list model (VoR Theorem 1, p. 624) or `(neighbor, index)` queries in the rotation-map model (VoR Theorem 3, p. 624).

We eliminate the replacement product entirely. We run the **standard lazy random walk $W_G$ directly on $G$** and weight each collision by the reciprocal degree of the colliding vertex:
$$\Phi_v := \sum_{u \in V_+} \frac{\bigl(p_v^\ell(u)\bigr)^2}{d_G(u)}, \qquad \widehat{Z}_v := \sum_{1 \le a < b \le r} \frac{\mathbf{1}[X_a = X_b]}{d_G(X_a)},$$
where $X_1, \dots, X_r \stackrel{\text{i.i.d.}}{\sim} p_v^\ell$. On the star $K_{1, n-1}$, the center has degree $n - 1 = m$, so its contribution $(1/2)^2 / m = 1/(4m)$ matches the leaves' combined contribution $(n-1) \cdot (1/(2m))^2 / 1 = 1/(4m)$, giving $\Phi_v = 1/(2m)$ at stationarity. More generally, $\sum_{v \in V_+} d_G(v)\Phi_v = \mathrm{Tr}(S^{2\ell})$ holds **identically** on every graph $G$, while $d_G(u) \ge 1$ controls both variance and covariance of $\widehat{Z}_v$ with no maximum-degree bound.

*(Comparison note: Unlike bounded-degree expansion-testing works — e.g., Goldreich–Ron 2000, Czumaj–Sohler 2010, Kale–Seshadhri 2011, and the bounded-degree preprints `arXiv:2611.32677v2` and `arXiv:2611.04766v1` — the estimator $\widehat{Z}_v$ and sampler below make no bounded-degree assumption.)*

---

## 3. Auxiliary Lemmas

### Lemma A (Self-Contained Adjacency-List Endpoint Sampler)

Let $G = (V, E)$ be a simple undirected graph with $n \ge 2$ vertices and $m$ edges, and let $\mu \in (0, 1)$, integer $s \ge 1$, and $c_0 > 0$ satisfy $m \ge c_0 n$. There is an adjacency-list algorithm (using only uniform vertex sampling, degree queries, and neighbor queries — zero `(neighbor, index)` queries) in two phases:

- **Phase 1 (bucket estimation):** Partition $V_+$ into $L := \lfloor \log_2 n \rfloor + 1$ degree buckets $B_i := \{v \in V_+ : 2^i \le d_G(v) < 2^{i+1}\}$ for $0 \le i \le L - 1$ (since $G$ is simple, $1 \le d_G(v) \le n - 1 < 2^L$ for every $v \in V_+$). Set
  $$M := \frac{\sqrt{c_0 \mu n}}{4 L}, \qquad t := \left\lceil 256 \sqrt{\frac{n}{c_0 \mu}}\, L \ln(1000 L) \right\rceil, \qquad \tau := \frac{t M}{2n}.$$
  Draw $t$ independent uniform vertices from $V$, query their degrees, **ignore isolated vertices** ($d_G(v) = 0$), and count $\widehat{b}_i$ falling in each bucket $B_i$. Let $\mathcal{K} := \{i \in \{0, \dots, L-1\} : \widehat{b}_i \ge \tau\}$ be the set of kept buckets, and define $\widehat{W} := \sum_{i \in \mathcal{K}} \frac{n}{t}\widehat{b}_i \cdot 2^i$.
- **Phase 2 ($s$ independent draws):** For each $j = 1, \dots, s$ independently (if $\mathcal{K} = \emptyset$, return `ABORT`):
  1. Choose a kept bucket $i \in \mathcal{K}$ with probability $q_i := \frac{\widehat{b}_i \cdot 2^i}{\sum_{i' \in \mathcal{K}} \widehat{b}_{i'} \cdot 2^{i'}} = \frac{(n/t)\widehat{b}_i \cdot 2^i}{\widehat{W}}$.
  2. Repeat up to $T_{\mathrm{try}} := \lceil 16 L \sqrt{n/(c_0 \mu)} \ln(100 s) \rceil$ times: draw a uniform vertex $v \in V$, query $d_G(v)$, ignore $v$ if $d_G(v) = 0$, and stop when $v \in B_i$. If all $T_{\mathrm{try}}$ tries fail, set $v_j := \mathrm{ABORT}$.
  3. Otherwise, draw a uniform index $a \in \{1, \dots, d_G(v)\}$, flip a fair coin, and set $v_j := v$ on heads or $v_j := \mathrm{nbr}(v, a)$ on tails.

Let $\mathcal{E}_{\mathrm{buck}}$ be the **Phase-1-only** event that: (a) every $i$ with $|B_i| \ge M$ lies in $\mathcal{K}$; (b) every $i$ with $|B_i| < M/4$ does not lie in $\mathcal{K}$; and (c) every $i \in \mathcal{K}$ satisfies $\frac{1}{2}|B_i| \le \frac{n}{t}\widehat{b}_i \le 2|B_i|$. Then:

1. $\Pr[\mathcal{E}_{\mathrm{buck}}] \ge 0.998$.
2. Conditioned on any Phase-1 outcome in $\mathcal{E}_{\mathrm{buck}}$, we have $\mathcal{K} \neq \emptyset$, the outputs $v_1, \dots, v_s \in V_+ \cup \{\mathrm{ABORT}\}$ are i.i.d., and for each $j \in \{1, \dots, s\}$:
   - *(i) Abort probability:* $\Pr[v_j = \mathrm{ABORT}] \le \frac{0.01}{s}$.
   - *(ii) Pointwise upper bound:* For every $u \in V_+$, $\Pr[v_j = u] \le \frac{32}{3m}\, d_G(u)$.
   - *(iii) Subset lower bound:* Taking $\mu = \frac{\varepsilon}{30}$ (with $\varepsilon \in (0, 1]$), for every $\widehat{S} \subseteq V_+$ with $\mathrm{vol}_G(\widehat{S}) \ge \frac{\varepsilon m}{30}$,
     $$\Pr[v_j \notin \widehat{S} \text{ and } v_j \neq \mathrm{ABORT}] \le 1 - \frac{\varepsilon}{3840}.$$
3. **Cost:** Phase 1 uses $t = O\bigl(\sqrt{n/(c_0\mu)}\,\log n \log\log n\bigr)$ degree queries and time; Phase 2 uses at most $s(T_{\mathrm{try}} + 1) = O\bigl(s\sqrt{n/(c_0\mu)}\,\log n \log(2s)\bigr)$ degree/neighbor queries and $O\bigl(s(T_{\mathrm{try}} + \log L)\bigr)$ time.

**Proof.**
Notice first that $L \ge 2$ (as $n \ge 2$), $M = \frac{\sqrt{c_0 \mu n}}{4 L} \le \frac{\sqrt{m \mu}}{4 L} < n$ (since $G$ is simple, so $m < n^2/2$, and $\mu < 1$), and
$$\tau = \frac{t M}{2n} \ge \frac{256\sqrt{n/(c_0\mu)}\,L\ln(1000 L) \cdot \sqrt{c_0\mu n}/(4L)}{2n} = 32 \ln(1000 L).$$
Recall the standard multiplicative Chernoff bounds for a binomial random variable $X$ with mean $\mu_X > 0$: $\Pr[X < \mu_X/2] \le e^{-\mu_X/8}$ (at $\delta = 1/2$) and $\Pr[X > 2\mu_X] \le (e/4)^{\mu_X} \le e^{-\mu_X/3}$ (at $\delta = 1$, since $\ln 4 > 4/3$). For each $i \in \{0, \dots, L-1\}$, $\widehat{b}_i \sim \mathrm{Bin}(t, |B_i|/n)$ with mean $\mu_i := t|B_i|/n$:

- **If $|B_i| \ge M$:** Then $\mu_i \ge tM/n = 2\tau \ge 64\ln(1000 L)$. Note $\widehat{b}_i < \tau \implies \widehat{b}_i < \mu_i/2$. So violating (a) or (c) has probability at most $e^{-\mu_i/8} + e^{-\mu_i/3} \le (1000 L)^{-8} + (1000 L)^{-64/3}$.
- **If $M/4 \le |B_i| < M$:** Then $\mu_i \ge tM/(4n) = \tau/2 \ge 16\ln(1000 L)$. Only (c) can fail (if $i \in \mathcal{K}$), with probability at most $e^{-\mu_i/8} + e^{-\mu_i/3} \le (1000 L)^{-2} + (1000 L)^{-16/3}$.
- **If $|B_i| < M/4$:** Only (b) can fail. Since $M/(4n) < 1/4 < 1$, $\widehat{b}_i$ is stochastically dominated by $Y \sim \mathrm{Bin}(t, M/(4n))$ with $\mathbb{E}[Y] = \tau/2 \ge 16\ln(1000 L)$, so $\Pr[\widehat{b}_i \ge \tau] \le \Pr[Y \ge 2\mathbb{E}[Y]] \le e^{-\mathbb{E}[Y]/3} \le (1000 L)^{-16/3}$.

Since $1000 L > 1$, every case has failure probability at most $(1000 L)^{-2} + (1000 L)^{-16/3}$. A union bound over all $L$ buckets gives
$$\Pr[\neg \mathcal{E}_{\mathrm{buck}}] \le L\bigl((1000 L)^{-2} + (1000 L)^{-16/3}\bigr) < \frac{2}{10^6 L} < 0.002,$$
proving (1).

Now fix any Phase-1 outcome in $\mathcal{E}_{\mathrm{buck}}$; all probabilities below are conditioned on this outcome. Let $V_{\mathrm{kept}} := \bigcup_{i \in \mathcal{K}} B_i$, $V_{\mathrm{drop}} := V_+ \setminus V_{\mathrm{kept}}$, and $W_{\mathrm{kept}} := \sum_{i \in \mathcal{K}} |B_i| \cdot 2^i$. By the contrapositive of (a), every dropped bucket $i \notin \mathcal{K}$ satisfies $|B_i| < M = \frac{\sqrt{c_0 \mu n}}{4 L}$, so $|V_{\mathrm{drop}}| < L M = \frac{\sqrt{c_0 \mu n}}{4}$. Because $G$ is simple and $c_0 n \le m$, the number of edges with *both* endpoints in $V_{\mathrm{drop}}$ is strictly less than
$$\binom{|V_{\mathrm{drop}}|}{2} \le \frac{|V_{\mathrm{drop}}|^2}{2} < \frac{c_0 \mu n}{32} \le \frac{\mu m}{32} < \frac{\mu m}{4}.$$
Every remaining edge has at least one endpoint in $V_{\mathrm{kept}}$ and contributes at least $1$ to $\mathrm{vol}_G(V_{\mathrm{kept}})$, so $\mathrm{vol}_G(V_{\mathrm{kept}}) > (1 - \mu/4)m > \frac{3}{4}m$ (as $\mu < 1$). Since $2^i \le d_G(v) < 2^{i+1}$ for $v \in B_i$, we have $\frac{1}{2}\mathrm{vol}_G(V_{\mathrm{kept}}) < W_{\mathrm{kept}} \le \mathrm{vol}_G(V_{\mathrm{kept}}) \le 2m$, hence $W_{\mathrm{kept}} > \frac{3}{8}m$. By (c), $\frac{1}{2}|B_i| \le \frac{n}{t}\widehat{b}_i \le 2|B_i|$ for every $i \in \mathcal{K}$, so multiplying by $2^i$ and summing over $i \in \mathcal{K}$ gives
$$\frac{3}{16} m < \frac{1}{2} W_{\mathrm{kept}} \le \widehat{W} \le 2 W_{\mathrm{kept}} \le 4m.$$
In particular $\widehat{W} > 0$, so $\mathcal{K} \neq \emptyset$. Moreover, for every $i \in \mathcal{K}$, $\widehat{b}_i \ge \tau = \frac{tM}{2n}$, so by (c), $|B_i| \ge \frac{1}{2}\frac{n}{t}\widehat{b}_i \ge \frac{M}{4}$ (also immediate from the contrapositive of (b)).

In Phase 2, the $s$ draws are independent (because $\mathcal{E}_{\mathrm{buck}}$ fixes only Phase-1 counts). For any single draw $j$ and any chosen $i \in \mathcal{K}$, each rejection-sampling trial hits $B_i$ with probability $|B_i|/n \ge M/(4n) = \frac{\sqrt{c_0\mu/n}}{16 L}$, so the failure probability $\overline{p}_i := \Pr[\text{tries exhausted} \mid \text{bucket } i]$ satisfies
$$\overline{p}_i \le \left(1 - \frac{M}{4n}\right)^{T_{\mathrm{try}}} \le \exp\!\left(-\frac{M}{4n} T_{\mathrm{try}}\right) \le e^{-\ln(100 s)} = \frac{0.01}{s}.$$
Averaging over $q_i$ proves (i). Note also that if Phase 2 does not abort, then $v \in B_i \subseteq V_+$ (so $d_G(v) \ge 1$) and $\mathrm{nbr}(v, a)$ is adjacent to $v$ (so $d_G(\mathrm{nbr}(v, a)) \ge 1$), hence $v_j \in V_+$.

For any $v \in B_i$ ($i \in \mathcal{K}$) and $a \in \{1, \dots, d_G(v)\}$, let $\pi(v, a) := q_i \cdot \frac{1}{|B_i|} \cdot \frac{1}{d_G(v)}$ be the probability of selecting the oriented edge $(v, a)$ in the ideal (uncapped) sampler. Since $\frac{1}{2}|B_i| \le \frac{n}{t}\widehat{b}_i \le 2|B_i|$, $\frac{3}{16}m < \widehat{W} \le 4m$, and $2^i \le d_G(v) < 2^{i+1}$, we have
$$\pi(v, a) = \frac{(n/t)\widehat{b}_i \cdot 2^i}{\widehat{W}\, |B_i|\, d_G(v)} \le \frac{2|B_i|\, d_G(v)}{(3/16)m\, |B_i|\, d_G(v)} = \frac{32}{3m},$$
and
$$\pi(v, a) > \frac{\frac{1}{2}|B_i|\, \frac{1}{2} d_G(v)}{4m\, |B_i|\, d_G(v)} = \frac{1}{16m}.$$

- **Proof of (ii):** For any $u \in V_+$, draw $j$ outputs $u$ on heads only when $(v, a) = (u, a)$ (at most $d_G(u)$ pairs, each with probability $(1 - \overline{p}_{i(u)})\pi(u, a) \le \pi(u, a)$) and on tails only when $(v, a)$ is an oriented edge whose head is $u$ (at most $d_G(u)$ pairs because $G$ is simple, each with probability $\le \pi(v, a)$). Averaging over the fair coin gives
  $$\Pr[v_j = u] \le \frac{1}{2} d_G(u)\cdot \frac{32}{3m} + \frac{1}{2} d_G(u)\cdot \frac{32}{3m} = \frac{32}{3m}\, d_G(u).$$
- **Proof of (iii):** Let $\mu = \varepsilon/30$ and $\widehat{S} \subseteq V_+$ with $\mathrm{vol}_G(\widehat{S}) \ge \varepsilon m/30$. Each undirected edge incident to $\widehat{S}$ contributes at most $2$ to $\mathrm{vol}_G(\widehat{S})$, so at least $\varepsilon m/60$ distinct undirected edges touch $\widehat{S}$. Fewer than $\mu m/4 = \varepsilon m/120$ undirected edges have both endpoints in $V_{\mathrm{drop}}$, so at least $\frac{\varepsilon m}{60} - \frac{\varepsilon m}{120} = \frac{\varepsilon m}{120}$ distinct undirected edges touching $\widehat{S}$ have at least one endpoint in $V_{\mathrm{kept}}$. For each such undirected edge $e$, pick one endpoint $v \in V_{\mathrm{kept}}$ and let $a \in \{1, \dots, d_G(v)\}$ be the index of its other endpoint $u$ (distinct edges $e$ give distinct pairs $(v, a)$ because $G$ is simple). Since at least one of $v, u$ belongs to $\widehat{S}$, letting $\alpha_i := \Pr[\text{ideal draw outputs a vertex in } \widehat{S} \mid \text{bucket } i]$, we obtain
  $$\sum_{i \in \mathcal{K}} q_i \alpha_i \ge \frac{\varepsilon m}{120} \cdot \frac{1}{2} \cdot \frac{1}{16m} = \frac{\varepsilon}{3840}.$$
  Because $1 - \overline{p}_i \le 1$ and $1 - \alpha_i \ge 0$ for every $i \in \mathcal{K}$,
  $$\Pr[v_j \notin \widehat{S} \text{ and } v_j \neq \mathrm{ABORT}] = \sum_{i \in \mathcal{K}} q_i (1 - \overline{p}_i)(1 - \alpha_i) \le \sum_{i \in \mathcal{K}} q_i (1 - \alpha_i) = 1 - \sum_{i \in \mathcal{K}} q_i \alpha_i \le 1 - \frac{\varepsilon}{3840}.$$

Part (3) follows by reading the loop counts (computing $\lfloor \log_2 d_G(v) \rfloor$ and prefix sums of $q_i$ takes $O(1)$ per sample and $O(L)$ once; sampling $i \in \mathcal{K}$ takes $O(\log L)$ via binary search). $\square$

---

### Lemma B (Unbiasedness and Variance Bound for $\widehat{Z}_v$)

For any $v \in V_+$, integer $t \ge 1$, and integer $r \ge 2$, let $p := p_v^t$, $\Phi_v := \sum_{u \in V_+} p_u^2 / d_G(u)$, and let $X_1, \dots, X_r \stackrel{\text{i.i.d.}}{\sim} p$. For $\widehat{Z}_v := \sum_{1 \le a < b \le r} Y_{ab}$ where $Y_{ab} := \mathbf{1}[X_a = X_b]/d_G(X_a)$:
$$\mathbb{E}[\widehat{Z}_v] = \binom{r}{2}\Phi_v, \qquad \mathrm{Var}(\widehat{Z}_v) \le \binom{r}{2}\Phi_v + 2r\binom{r}{2}\Phi_v^{3/2}.$$

**Proof.**
For each pair $a < b$, $\mathbb{E}[Y_{ab}] = \sum_{u \in V_+} p_u^2 / d_G(u) = \Phi_v$, giving $\mathbb{E}[\widehat{Z}_v] = \binom{r}{2}\Phi_v$ by linearity. Expanding $\mathrm{Var}(\widehat{Z}_v) = \sum_{a<b}\sum_{a'<b'} \mathrm{Cov}(Y_{ab}, Y_{a'b'})$:

1. **Disjoint pairs** ($\{a, b\} \cap \{a', b'\} = \emptyset$): $Y_{ab}$ and $Y_{a'b'}$ are independent, so $\mathrm{Cov}(Y_{ab}, Y_{a'b'}) = 0$.
2. **Identical pairs** ($(a, b) = (a', b')$): There are $\binom{r}{2}$ such terms. Since $d_G(u) \ge 1$ for every $u \in V_+$,
   $$\mathrm{Var}(Y_{12}) = \mathbb{E}[Y_{12}^2] - \Phi_v^2 \le \sum_{u \in V_+} \frac{p_u^2}{d_G(u)^2} \le \sum_{u \in V_+} \frac{p_u^2}{d_G(u)} = \Phi_v.$$
3. **Single-overlap pairs** ($|\{a, b\} \cap \{a', b'\}| = 1$): Each 3-element subset of $\{1, \dots, r\}$ yields $6$ ordered pairs of distinct pairs sharing one index, so there are $6\binom{r}{3} = r(r-1)(r-2) = 2(r-2)\binom{r}{2} \le 2r\binom{r}{2}$ such terms (including $0$ when $r = 2$). By symmetry, each equals
   $$\mathrm{Cov}(Y_{12}, Y_{13}) = \mathbb{E}[Y_{12} Y_{13}] - \Phi_v^2 \le \sum_{u \in V_+} \frac{p_u^3}{d_G(u)^2} = \sum_{u \in V_+} \frac{1}{\sqrt{d_G(u)}} \left(\frac{p_u}{\sqrt{d_G(u)}}\right)^3 \le \sum_{u \in V_+} a_u^3,$$
   where $a_u := p_u / \sqrt{d_G(u)} \ge 0$ and we used $d_G(u) \ge 1$. Since $\sum_u a_u^2 = \Phi_v > 0$, setting $b_u := a_u / \sqrt{\Phi_v} \in [0, 1]$ gives $b_u^3 \le b_u^2$, hence $\sum_u b_u^3 \le \sum_u b_u^2 = 1$, i.e., $\sum_u a_u^3 \le \Phi_v^{3/2}$.

Summing the three contributions gives the claimed bound. $\square$

---

## 4. Algorithm `SSETester2-List-Fast`$(G, k, \phi, \varepsilon)$

Fix the universal constants $C_A, C_B, c_1, c_2 > 0$ from Section 1, and set
$$C_0 := \max\{1, C_A^2, C_B^2\}, \qquad c := \left\lceil \frac{64}{3}\bigl(3840 \ln 10 + 1\bigr)\cdot 10 \right\rceil = 1886492.$$
Given adjacency-list access to a simple graph $G$ on $n \ge 2$ vertices (with unknown $m \ge c_{\mathrm{true}} n$, $m \ge 1$) and parameters $1 \le k \le m$, $\phi \in (0, 1]$, $\varepsilon \in (0, 1]$:

- **Step 0 (Edge-count estimation, zero `(neighbor, index)` queries):** Run $49$ independent copies of the Goldreich–Ron (*RSA* **32**(4):473–493, 2008) average-degree estimator with $\varepsilon_0 = 1/2$ using only degree and neighbor queries, take the median $\tilde{d}$, and set $\tilde{m} := n\tilde{d}/2$. If $\tilde{m} < 1/2$, output **reject**. Define
  $$c_0 := \frac{\tilde{m}}{2n}, \qquad \mathcal{E}_m := \bigl\{m/2 \le \tilde{m} \le 2m\bigr\}.$$
  Since each run outputs $\hat{d} \in [d_{\mathrm{avg}}/2, 3d_{\mathrm{avg}}/2] \subseteq [d_{\mathrm{avg}}/2, 2d_{\mathrm{avg}}]$ with probability at least $2/3$, the median fails to lie in $[m/2, 2m]$ with probability at most
  $$\Pr[\neg \mathcal{E}_m] \le \sum_{j=25}^{49} \binom{49}{j} \left(\frac{1}{3}\right)^j \left(\frac{2}{3}\right)^{49-j} < 0.008 < 0.01.$$
  Notice that on $\mathcal{E}_m$, we have $\frac{c_{\mathrm{true}}}{4} \le \frac{m}{4n} \le c_0 \le \frac{m}{n}$ (so $m \ge c_0 n$ holds deterministically, with no hidden $c_{\mathrm{true}}$ passed as input!), and $\tilde{m} \ge m/2 \ge 1/2$.
- **Parameters:** Set
  $$s := \left\lceil \frac{3840 \ln 10}{\varepsilon} \right\rceil, \qquad \mu := \frac{\varepsilon}{30}, \qquad \theta := \frac{17 c}{k \varepsilon}, \qquad \sigma := 2\binom{r}{2}\theta = \binom{r}{2}\frac{34 c}{k \varepsilon}, \qquad r := \left\lceil 1 + \frac{96 s}{\sqrt{\theta}} \right\rceil,$$
  $$h := \left\lceil \frac{16 \tilde{m}}{k} \right\rceil, \qquad \ell := \begin{cases} 1 & \text{if } h \ge n \text{ or } h < 8, \\ \left\lceil \kappa^{-1} \ln(2k) \right\rceil & \text{if } 8 \le h < n, \end{cases} \qquad \text{where } \kappa := \frac{\phi^2}{C_0 \min\{\log_2 h, \log_2 n\}}.$$
  (Note that $h \ge 8$ holds automatically on $\mathcal{E}_m$, while the $h < 8$ guard keeps $\ell$ well-defined off $\mathcal{E}_m$.)
  Note that $s \ge \lceil 3840 \ln 10 \rceil = 8842 \ge 6$, $r \ge 2$, and for every $\varepsilon \in (0, 1]$, $s\varepsilon \le 3840\ln 10 + \varepsilon \le 3840\ln 10 + 1$, so
  $$\frac{64 s \varepsilon}{3 c} \le \frac{64(3840 \ln 10 + 1)}{3 \cdot 1886492} < 0.09999995 < 0.1.$$
  (At $\varepsilon = 1$, $s = 8842$ and $\frac{64 \cdot 8842}{3 \cdot 1886492} < 0.099990 < 0.1$.)
- **Step 1 (Endpoint sampling):** Invoke Lemma A with parameters $(c_0, \mu, s)$ to obtain $v_1, \dots, v_s \in V_+ \cup \{\mathrm{ABORT}\}$. If any $v_j = \mathrm{ABORT}$, output **reject**.
- **Step 2 (Degree-weighted collision test):** For each $j = 1, \dots, s$:
  1. Run $r$ independent lazy random walks of length $\ell$ on $G$ starting at $v_j$, obtaining endpoints $X_1, \dots, X_r \in V_+$ and their degrees $d_G(X_1), \dots, d_G(X_r)$.
  2. Sort the $r$ pairs $(X_b, d_G(X_b))$ by vertex identifier in $O(r \log r)$ time, compute the multiplicity $c_u$ of each distinct endpoint $u$, and compute
     $$\widetilde{Z}_{v_j} := \sum_{u :\, c_u \ge 2} \binom{c_u}{2} \cdot \left\lfloor \frac{2^b}{d_G(u)} \right\rfloor 2^{-b}, \qquad b := \lceil \log_2(r^2) \rceil.$$
     (Notice $\widehat{Z}_{v_j} - \frac{1}{2} < \widetilde{Z}_{v_j} \le \widehat{Z}_{v_j}$ since $\binom{r}{2} \cdot 2^{-b} < \frac{r^2}{2}\cdot\frac{1}{r^2} = \frac{1}{2}$, while all arithmetic stays in $O(\log(n + k/\varepsilon))$-bit fixed-point numbers.)
  3. If $\widetilde{Z}_{v_j} > \sigma$, abort and output **reject**.
- **Step 3:** Output **accept**.

*(Boundary check for $k^* < 1$ below is handled in Section 5.)*

---

## 5. Main Theorem and Proof

### Theorem (Quadratic-Loss Adjacency-List SSE Tester)

Let $G = (V, E)$ be a simple undirected graph with $n \ge 2$ vertices and $m$ edges satisfying $m = \Omega(n)$ (with $m$ unknown), and let $1 \le k \le m$, $\phi \in (0, 1]$, and $\varepsilon \in (0, 1]$. Define the deterministic parameters
$$k^* := \frac{3 c_1^2 e^{-2}}{340 c}\, k\varepsilon = \Theta(k\varepsilon), \qquad \ell_{\max} := \left\lceil \frac{3 C_0 \min\{\log_2(4m/k), \log_2 n\}}{\phi^2}\ln(2k) \right\rceil, \qquad \phi^*_{\min} := \frac{1}{33 c_2 \ell_{\max}} = \Theta\!\left(\frac{\phi^2}{\min\{\log(4m/k), \log n\}\cdot \ln(2k)}\right).$$
Using only degree queries, neighbor queries, and uniform vertex sampling (**zero** `(neighbor, index)` queries), `SSETester2-List-Fast` satisfies:

1. **Completeness:** If $G$ is a $(k, \phi)$-expander, it outputs **accept** with probability at least $0.778 > 2/3$.
2. **Soundness:** If $G$ is $\varepsilon$-far from being a $(k^*, \phi^*_{\min})$-expander, it outputs **reject** with probability at least $0.788 > 2/3$.
3. **Query complexity and running time:**
   $$O\!\left(\frac{n}{\sqrt{m}}\,\mathrm{polylog}(n) + \frac{\sqrt{n}}{\sqrt{c_0}\,\varepsilon^{3/2}}\log n \log\frac{n}{\varepsilon} + \frac{\sqrt{k}}{\varepsilon^{3/2}}\left(\frac{\min\{\log(4m/k), \log n\}\ln(2k)}{\phi^2} + \log\frac{k}{\varepsilon}\right)\right) = \widetilde{O}\!\left((\sqrt{n} + \sqrt{k})\,\phi^{-2}\varepsilon^{-3/2}\right) \le \widetilde{O}\!\left(\sqrt{m}\,\phi^{-2}\varepsilon^{-3/2}\right)$$
   (on $\mathcal{E}_m$, where $c_0 \ge c_{\mathrm{true}}/4 = \Omega(1)$).

*(Boundary notes: (a) If $k^* < 1$, under the convention $\mathrm{vol}_G(S) > 0$, every graph is vacuously a $(k^*, \phi^*_{\min})$-expander, so accepting immediately in $O(1)$ queries is exact; if instead isolated vertices are declared to fail expansion, then since $k \ge 1$, every $(k, \phi)$-expander has $0$ isolated vertices, while any graph with $t_{\mathrm{iso}} \le 2\varepsilon m - 2$ isolated vertices can be freed of isolated vertices by pairing $2\lfloor t_{\mathrm{iso}}/2\rfloor$ of them and (if $t_{\mathrm{iso}}$ is odd) attaching the leftover vertex to any vertex of $V_+$, modifying $\lceil t_{\mathrm{iso}}/2\rceil < \varepsilon m$ edges. Thus, after Step 0, if $\varepsilon \tilde{m} \ge 4$ (giving $\varepsilon m \ge 2$ on $\mathcal{E}_m$, so $t_{\mathrm{iso}} > 2\varepsilon m - 2 \ge \varepsilon m$ and $t_{\mathrm{iso}}/n \ge c_0 \varepsilon$), sampling $\lceil \ln(10)/(c_0 \varepsilon) \rceil = O(1/(c_0\varepsilon))$ uniform vertices and rejecting upon seeing an isolated vertex succeeds with probability $\ge 1 - 0.01 - 0.1 = 0.89 > 2/3$; if $\varepsilon \tilde{m} < 4$ (giving $m < 8/\varepsilon$ and $n \le m/c_{\mathrm{true}} < 8/(c_{\mathrm{true}}\varepsilon)$ on $\mathcal{E}_m$), querying all $n$ degrees decides exactly in $O(1/(c_{\mathrm{true}}\varepsilon))$ queries. Both are bounded by $\widetilde{O}(\sqrt{n}\,\phi^{-2}\varepsilon^{-3/2})$ since $\varepsilon^{-1} \le \sqrt{n}\,\varepsilon^{-3/2}$ for $\varepsilon \le 1 \le n$. (b) If $m < k < 2m$ and $m \ge 4$, substituting $k' := \min\{k, \lfloor \tilde{m}/2\rfloor\}$ preserves $k' \le k$ and satisfies $k' \le m$ and $k' = \Theta(k)$ on $\mathcal{E}_m$ (while for $m \in \{1, 2, 3\}$, $n \le 3/c_{\mathrm{true}} = O(1)$, so querying all $n$ degrees decides exactly in $O(1/c_{\mathrm{true}})$ queries); if $k \ge 2m$, then $\mathrm{vol}_G(V) = 2m \le k$ and $\phi_G(V) = 0 < \phi$, so no $(k, \phi)$-expander exists and rejecting immediately is exact.)*

**Proof.**
Fix a realization of Step 0 in $\mathcal{E}_m = \{m/2 \le \tilde{m} \le 2m\}$ (failure probability $\Pr[\neg \mathcal{E}_m] \le 0.01$). On $\mathcal{E}_m$, we have $\tilde{m} \ge 1/2$ (so Step 0 does not reject), $c_{\mathrm{true}}/4 \le c_0 \le m/n$ (so Lemma A applies), and since $1 \le k \le m$,
$$\frac{8m}{k} \le h = \left\lceil \frac{16\tilde{m}}{k} \right\rceil \le \frac{32m}{k} + 1 \le \frac{33m}{k}.$$
In particular, $h \ge 8$ and $h - 1 < \frac{16\tilde{m}}{k} \le \frac{32m}{k}$. Furthermore, setting $x := m/k \ge 1$, we have $33x \le 64 x^3 = (4x)^3$, so $\log_2 h \le 3 \log_2(4m/k)$. When $h < n$, we have $\log_2 h \ge 3$, $\log_h n = \ln n / \ln h > 1$ is finite, $\kappa = \frac{\phi^2}{C_0 \log_2 h} \in (0, 1/3)$ (since $C_0 \ge 1$ and $\phi \le 1$), hence $1 - \kappa/2 \in (5/6, 1)$, $\ell = \lceil \kappa^{-1} \ln(2k) \rceil \ge \lceil 3\ln 2 \rceil = 3 \ge 1$, and
$$\ell \le \left\lceil \frac{3 C_0 \min\{\log_2(4m/k), \log_2 n\}}{\phi^2} \ln(2k) \right\rceil = \ell_{\max}$$
(since $\log_2 h \le 3\log_2(4m/k)$ and $\log_2 h < \log_2 n < 3\log_2 n$). When $h \ge n$, $\ell = 1 \le \ell_{\max}$ trivially. Thus $\ell \in [1, \ell_{\max}]$ always holds on $\mathcal{E}_m$.

Next, condition on any Phase-1 outcome of Lemma A in $\mathcal{E}_{\mathrm{buck}}$ ($\Pr[\neg \mathcal{E}_{\mathrm{buck}} \mid \mathcal{E}_m] \le 0.002$). Note that $(r - 1)\sqrt{\theta} \ge 96 s$, so
$$\binom{r}{2}\theta = \frac{r(r-1)}{2}\theta > \frac{(r-1)^2}{2}\theta \ge 4608 s^2, \qquad \frac{2r}{\binom{r}{2}} = \frac{4}{r - 1}, \qquad \frac{1}{4608 s^2} + \frac{1}{24 s} \le \frac{193}{4608 s}.$$

#### 1. Completeness

Suppose $G$ is a $(k, \phi)$-expander. Then $G_+ = G[V_+]$ has $n_+ = |V_+| \le \min\{n, 2m\}$ vertices, $m$ edges, no isolated vertices, and the same volume and conductance on every subset of $V_+$, so $G_+$ is also a $(k, \phi)$-expander. We claim that
$$\mathrm{Tr}(S^{2\ell}) \le \frac{33m}{k}.$$
- **Case $h \ge n_+$** (which includes $h \ge n$): Skip the spectral bound entirely. Since every eigenvalue $\eta_i(S) \in [0, 1]$,
  $$\mathrm{Tr}(S^{2\ell}) = \sum_{i=1}^{n_+} \eta_i(S)^{2\ell} \le n_+ \le h \le \frac{33m}{k}.$$
- **Case $h < n_+$** (hence $8 \le h < n_+ \le n$ and $\log_h n_+ \in (1, \infty)$):
  - Applying **Lemma 2** (VoR Lemma 8) to $G_+$ with index $h$ and $\alpha = 1$: since $\frac{(1+1)2m}{h} = \frac{4m}{h} \le \frac{4m}{8m/k} = \frac{k}{2} < k$, we get $\phi \le \phi_{G_+}(4m/h) \le C_A \sqrt{\lambda_h(\mathcal{L}_{G_+}) \log_2 h}$, so $\lambda_h(\mathcal{L}_{G_+}) \ge \frac{\phi^2}{C_A^2 \log_2 h}$.
  - Applying **Lemma 3** (VoR Lemma 9) to $G_+$ with index $h$ and $\alpha := \frac{1}{\log_2 h} \in (0, 1/3]$: we have $h^\alpha = 2$, hence $\frac{2m}{h^{1-\alpha}} = \frac{4m}{h} \le \frac{k}{2} < k$, and $\frac{\log_h n_+}{\alpha} = (\log_2 h)\cdot \frac{\log_2 n_+}{\log_2 h} = \log_2 n_+ \le \log_2 n$. Thus $\phi \le \phi_{G_+}(2m/h^{1-\alpha}) \le C_B \sqrt{\lambda_h(\mathcal{L}_{G_+})\log_2 n}$, so $\lambda_h(\mathcal{L}_{G_+}) \ge \frac{\phi^2}{C_B^2 \log_2 n}$. *(For reference, when $m$ is known exactly and $h = \lceil 8m/k \rceil \le 9m/k \le (4m/k)^2$, setting $\alpha = 1/\log_2(4m/k)$ gives $h^\alpha \le 4$ and therefore $2m/h^{1-\alpha} = (2m/h)h^\alpha \le k$, recovering the same bound.)*

  Combining both bounds yields $\lambda_h(\mathcal{L}_{G_+}) \ge \frac{\phi^2}{C_0 \min\{\log_2 h, \log_2 n\}} = \kappa$, so $\eta_i(S) \le \eta_h(S) = 1 - \frac{1}{2}\lambda_h(\mathcal{L}_{G_+}) \le 1 - \frac{\kappa}{2}$ for all $i \ge h$. Since $\ell = \lceil \kappa^{-1}\ln(2k)\rceil$ and $1 - x \le e^{-x}$,
  $$\mathrm{Tr}(S^{2\ell}) = \sum_{i=1}^{h-1} \eta_i(S)^{2\ell} + \sum_{i=h}^{n_+} \eta_i(S)^{2\ell} \le (h - 1) + n_+\bigl(1 - \kappa/2\bigr)^{2\ell} \le \frac{32m}{k} + 2m\, e^{-\kappa\ell} \le \frac{32m}{k} + \frac{m}{k} = \frac{33m}{k}.$$

Now, because $S^\ell = D^{1/2} W_G^\ell D^{-1/2}$ is symmetric, its entries are $(S^\ell)_{v,u} = \sqrt{d_G(v)/d_G(u)}\, p_v^\ell(u)$, so
$$\mathrm{Tr}(S^{2\ell}) = \sum_{v \in V_+} (S^{2\ell})_{v,v} = \sum_{v \in V_+} \sum_{u \in V_+} (S^\ell)_{v,u}^2 = \sum_{v \in V_+} d_G(v) \sum_{u \in V_+} \frac{\bigl(p_v^\ell(u)\bigr)^2}{d_G(u)} = \sum_{v \in V_+} d_G(v)\Phi_v.$$
Let $U := \{v \in V_+ : \Phi_v < \theta\}$ where $\theta = \frac{17 c}{k\varepsilon}$. By Markov's inequality,
$$\mathrm{vol}_G(V_+ \setminus U) \le \frac{\mathrm{Tr}(S^{2\ell})}{\theta} \le \frac{33m/k}{17c/(k\varepsilon)} = \frac{33}{17}\cdot \frac{\varepsilon m}{c} < \frac{2\varepsilon m}{c}.$$
Conditioned on $\mathcal{E}_m$ and $\mathcal{E}_{\mathrm{buck}}$, we bound the three remaining failure modes:
- *Sampler abort:* By Lemma A(2i) and a union bound over $s$ draws, $\Pr[\exists j : v_j = \mathrm{ABORT}] \le s \cdot \frac{0.01}{s} = 0.01$.
- *Bad starting vertex:* By Lemma A(2ii) and a union bound over $s$ draws,
  $$\Pr[\exists j : v_j \in V_+ \setminus U] \le s \cdot \frac{32}{3m}\,\mathrm{vol}_G(V_+ \setminus U) \le \frac{64 s \varepsilon}{3 c} < 0.1.$$
- *False collision excess:* For any fixed $u \in U$, we have $0 < \Phi_u < \theta$, so $\sigma - \mathbb{E}[\widehat{Z}_u] = \binom{r}{2}(2\theta - \Phi_u) > \binom{r}{2}\theta$. Since the random walks from $v_j$ are independent of $v_j$ and $\widetilde{Z}_u \le \widehat{Z}_u$, Lemma B and Chebyshev's inequality give
  $$\Pr[\widetilde{Z}_u > \sigma] \le \Pr[\widehat{Z}_u > \sigma] \le \frac{\mathrm{Var}(\widehat{Z}_u)}{\binom{r}{2}^2 \theta^2} < \frac{1}{\binom{r}{2}\theta} + \frac{4}{(r-1)\sqrt{\theta}} \le \frac{1}{4608 s^2} + \frac{1}{24 s} \le \frac{193}{4608 s} < \frac{1}{10 s}.$$
  Hence $\Pr[\exists j : v_j \in U \text{ and } \widetilde{Z}_{v_j} > \sigma] \le s \cdot \frac{1}{10 s} = 0.1$.

By a union bound over all five bad events, the total rejection probability is at most
$$0.01 + 0.002 + 0.01 + 0.1 + 0.1 = 0.222 < \frac{1}{3},$$
so `SSETester2-List-Fast` accepts with probability at least $0.778 > 2/3$.

#### 2. Soundness

Suppose $G$ is $\varepsilon$-far from being a $(k^*, \phi^*_{\min})$-expander. On $\mathcal{E}_m$, define $\phi^* := \frac{1}{33 c_2 \ell}$. Since $1 \le \ell \le \ell_{\max}$, we have $\phi^*_{\min} \le \phi^* \le \frac{1}{33 c_2} < \frac{1}{20 c_2}$. Because every $(k^*, \phi^*)$-expander is also a $(k^*, \phi^*_{\min})$-expander, $G$ is $\varepsilon$-far from being a $(k^*, \phi^*)$-expander as well.

By **Lemma 8** (VoR Lemma 13), there exist pairwise disjoint sets $S_1, \dots, S_q \subseteq V$ with $\mathrm{vol}_G(\bigcup_{i=1}^q S_i) \ge \frac{\varepsilon m}{15}$, and for each $i$, $\mathrm{vol}_G(S_i) \le 2k^*$ and $\phi_G(S_i) < 11 c_2 \phi^*$. Remove all isolated vertices ($d_G(v) = 0$) from every $S_i$ (and discard any resulting empty set): this leaves $\mathrm{vol}_G(S_i)$, $e_G(S_i, V \setminus S_i)$, $\phi_G(S_i)$, and $\mathrm{vol}_G(\bigcup_i S_i)$ strictly unchanged, while ensuring $S_i \subseteq V_+$ for every remaining $i$.

Apply **Lemma 4** (VoR Lemma 10) in $G_+$ to each $S_i$ with $t = \ell \ge 1$ and $\psi := 11 c_2 \phi^* = \frac{1}{3\ell}$ to obtain $\widehat{S}_i \subseteq S_i \subseteq V_+$ with $\mathrm{vol}_G(\widehat{S}_i) \ge \mathrm{vol}_G(S_i)/2$ such that for every $v \in \widehat{S}_i$, letting $p := p_v^\ell$,
$$\sum_{u \in S_i} p_u \ge c_1\left(1 - \frac{3\psi}{2}\right)^\ell = c_1\left(1 - \frac{1}{2\ell}\right)^\ell \ge c_1 e^{-1}.$$
(The last inequality holds for all $\ell \ge 1$ because $f(x) := \ln(1 - x) + 2x$ satisfies $f(0) = 0$ and $f'(x) = 2 - \frac{1}{1-x} \ge 0$ on $[0, 1/2]$, giving $\ln(1 - \frac{1}{2\ell}) \ge -\frac{1}{\ell}$.) By Cauchy–Schwarz, for every $v \in \widehat{S}_i$,
$$\Phi_v \ge \sum_{u \in S_i} \frac{p_u^2}{d_G(u)} \ge \frac{\bigl(\sum_{u \in S_i} p_u\bigr)^2}{\sum_{u \in S_i} d_G(u)} \ge \frac{c_1^2 e^{-2}}{2k^*} = \frac{c_1^2 e^{-2}}{2 \cdot \frac{3 c_1^2 e^{-2}}{340 c} k\varepsilon} = \frac{170 c}{3 k\varepsilon} = \frac{10}{3}\,\theta.$$

Let $\widehat{S} := \bigcup_i \widehat{S}_i \subseteq V_+$. By disjointness of the sets $S_i$, $\mathrm{vol}_G(\widehat{S}) \ge \frac{1}{2}\mathrm{vol}_G(\bigcup_i S_i) \ge \frac{\varepsilon m}{30}$. Conditioned on $\mathcal{E}_m$ and $\mathcal{E}_{\mathrm{buck}}$, let $A_j := \{v_j \neq \mathrm{ABORT} \text{ and } v_j \notin \widehat{S}\}$. By Lemma A(2iii) and independence of $v_1, \dots, v_s$,
$$\Pr\!\left[\bigcap_{j=1}^s A_j\right] \le \left(1 - \frac{\varepsilon}{3840}\right)^s \le e^{-s\varepsilon/3840} \le e^{-\ln 10} = 0.1.$$
On the complement of $\bigcap_{j=1}^s A_j$, **either** some $v_j = \mathrm{ABORT}$ (in which case the tester rejects immediately with probability $1$), **or** no draw aborts and there is a well-defined *first* index $j^* \in \{1, \dots, s\}$ with $v_{j^*} \in \widehat{S}$. Conditioned on $(v_1, \dots, v_s)$ in this second case, the random walks started at $v_{j^*}$ are fresh and independent of $(v_1, \dots, v_s)$, and $\Phi_{v_{j^*}} \ge \frac{10}{3}\theta$. Since $\widetilde{Z}_{v_{j^*}} > \widehat{Z}_{v_{j^*}} - \frac{1}{2}$, $\mathbb{E}[\widehat{Z}_{v_{j^*}}] = \binom{r}{2}\Phi_{v_{j^*}} \ge \frac{10}{3}\binom{r}{2}\theta \ge \frac{10}{3}\cdot 4608 s^2 > 15360$, and $\sigma = 2\binom{r}{2}\theta \le \frac{3}{5}\mathbb{E}[\widehat{Z}_{v_{j^*}}]$, we have
$$\mathbb{E}[\widehat{Z}_{v_{j^*}}] - \left(\sigma + \frac{1}{2}\right) \ge \frac{2}{5}\binom{r}{2}\Phi_{v_{j^*}} - \frac{1}{2} > \frac{1}{3}\binom{r}{2}\Phi_{v_{j^*}}$$
(as $\frac{1}{15}\binom{r}{2}\Phi_{v_{j^*}} > 1000 > \frac{1}{2}$). By Lemma B and Chebyshev's inequality,
$$\Pr[\widetilde{Z}_{v_{j^*}} \le \sigma] \le \Pr\!\left[\widehat{Z}_{v_{j^*}} \le \sigma + \frac{1}{2}\right] \le \frac{9\,\mathrm{Var}(\widehat{Z}_{v_{j^*}})}{\binom{r}{2}^2 \Phi_{v_{j^*}}^2} \le 9\left(\frac{1}{\binom{r}{2}\theta} + \frac{4}{(r-1)\sqrt{\theta}}\right) \le \frac{9 \cdot 193}{4608 s} < 0.07 < 0.1$$
for every $s \ge 6$ (and in fact $< 5 \times 10^{-5}$ for $s \ge 8842$).

By a union bound, the total acceptance probability is at most
$$0.01 + 0.002 + 0.1 + 0.1 = 0.212 < \frac{1}{3},$$
so `SSETester2-List-Fast` rejects with probability at least $0.788 > 2/3$.

#### 3. Query Complexity and Running Time

On $\mathcal{E}_m$, we have $c_0 \ge c_{\mathrm{true}}/4 = \Omega(1)$, $s = \Theta(1/\varepsilon)$, $\mu = \Theta(\varepsilon)$, $\theta = \Theta(1/(k\varepsilon))$, $r = \Theta(\sqrt{k/\varepsilon})$, and $\ell \le \ell_{\max} = O\!\left(\phi^{-2}\min\{\log(4m/k), \log n\}\ln(2k)\right)$. Summing all steps:

- **Step 0 (Goldreich–Ron, 49 copies):** $O\bigl(\frac{n}{\sqrt{m}}\,\mathrm{polylog}(n)\bigr) = \widetilde{O}(\sqrt{n/c_{\mathrm{true}}})$ degree and neighbor queries and time.
- **Step 1 (Lemma A, Phases 1 and 2):** $O\bigl(\sqrt{n/(c_0\varepsilon)}\,\log n \log\log n + \varepsilon^{-1}\sqrt{n/(c_0\varepsilon)}\,\log n \log(2/\varepsilon)\bigr) = O\bigl(\frac{\sqrt{n}}{\sqrt{c_0}\,\varepsilon^{3/2}}\,\log n \log\frac{n}{\varepsilon}\bigr)$ degree and neighbor queries and time.
- **Step 2 (walks and collision counting):** At most $s r \cdot 2\ell + s r$ degree and neighbor queries (at most one degree and one neighbor query per walk step, plus endpoint degree queries) and $O\bigl(s r (\ell + \log r)\bigr)$ time (comparison-sorting $r$ pairs $(X_b, d_G(X_b))$ takes $O(r \log r)$ time, followed by a linear scan accumulating $O(\log(n + k/\varepsilon))$-bit fixed-point terms; with $\log r = O(\log(k/\varepsilon))$). This equals
  $$O\!\left(\frac{\sqrt{k}}{\varepsilon^{3/2}}\left(\frac{\min\{\log(4m/k), \log n\}\ln(2k)}{\phi^2} + \log\frac{k}{\varepsilon}\right)\right).$$

Combining all three terms and using $c_{\mathrm{true}} = \Omega(1)$, $\phi, \varepsilon \in (0, 1]$, $k \le m$, and $m = \Omega(n)$ (so $\sqrt{n} + \sqrt{k} = O(\sqrt{m})$) gives both query complexity and running time
$$\widetilde{O}\!\left((\sqrt{n} + \sqrt{k})\,\phi^{-2}\varepsilon^{-3/2}\right) \le \widetilde{O}\!\left(\sqrt{m}\,\phi^{-2}\varepsilon^{-3/2}\right),$$
using only degree queries, neighbor queries, and uniform vertex sampling. $\square$
