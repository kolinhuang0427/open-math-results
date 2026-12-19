# $\mathbf{NP}$-Completeness of Max-Min (and Min-Max) Expectation Selection for Variable $d$

## 1. Exact Problem Statement (`arXiv:cs/0110011v1` / *RSA* 2002)

Following Eppstein and Lueker (`tools/.arxiv_cache/eprint/cs_0110011/minx.tex`, §1 `L114–136`, `L140`, `L148–153`, `L176–184`, `L205–207`):
- Given integers $n \ge 1$, $d \ge 1$, and strictly increasing integers $l_0 < l_1 < \cdots < l_{d-1}$ encoded in **binary** (we also ensure $l_0 = 0 \ge 0$, satisfying eq. `(lipositive)`), each discrete random variable $Y$ supported on $\{l_0, \dots, l_{d-1}\}$ is specified by rational numbers $q_j = \Pr\{Y \ge l_j\} \in [0, 1]$ ($1 \le j \le d - 1$, ratios of integers) satisfying $1 = q_0 \ge q_1 \ge \cdots \ge q_{d-1} \ge 0$ (with $q_d := 0$).
- **Max-Min Expectation Subset Selection (decision version):** Given $n$ independent distributions $Y_1, \dots, Y_n$, an integer $k \in \{1, \dots, n\}$, and a rational threshold $T = a_T / b_T$ ($b_T \ge 1$), decide whether there exists $S \subseteq \{1, \dots, n\}$ with $|S| = k$ such that $\mathsf{E}[\min_{i \in S} Y_i] \ge T$.
- **Max-Min Expectation Binary Selection (decision version):** Given $2n$ independent distributions $Y_{i, s}$ ($1 \le i \le n$, $s \in \{0, 1\}$) and a rational threshold $T$, decide whether there exists $\chi : \{1, \dots, n\} \to \{0, 1\}$ such that $\mathsf{E}[\min_{i=1}^n Y_{i, \chi(i)}] \ge T$.

Recall summation by parts (`minx.tex` eq. `(partsexpt)`, `L206`): for independent $X_1, \dots, X_r$ taking values in $\{l_0, \dots, l_{d-1}\}$, since $\Pr\{\min_t X_t \ge l_j\} = \prod_{t=1}^r \Pr\{X_t \ge l_j\}$,
$$\mathsf{E}\!\left[\min_{t=1}^r X_t\right] \;=\; l_0 + \sum_{j=1}^{d-1} (l_j - l_{j-1}) \prod_{t=1}^r \Pr\{X_t \ge l_j\}.$$

---

## 2. Main Theorem

**Theorem 1.** *With variable $d$ (part of the input), both **max-min expectation subset selection** and **max-min expectation binary selection** are **$\mathbf{NP}$-complete**, even restricted to instances with $l_0 = 0$, strictly increasing binary integers $0 = l_0 < l_1 < \cdots < l_{d-1}$, and strictly positive atom probabilities $\Pr\{Y = l_j\} > 0$ for every random variable $Y$ and every $j \in \{0, \dots, d - 1\}$.*

### Proof of Membership in $\mathbf{NP}$

A certificate is a subset $S \subseteq \{1, \dots, n\}$ with $|S| = k$ (resp. a function $\chi : \{1, \dots, n\} \to \{0, 1\}$). Let $N$ be the total bit length of the input, with each input probability written $q_{i, j} = a_{i, j} / b_{i, j}$ ($0 \le a_{i, j} \le b_{i, j}$, $b_{i, j} \ge 1$) and $T = a_T / b_T$ ($b_T \ge 1$). For each $j \in \{1, \dots, d - 1\}$, set $A_j := \prod_{i \in S} a_{i, j}$ and $B_j := \prod_{i \in S} b_{i, j}$ (replacing $i \in S$ by $(i, \chi(i))$ for binary selection), and let $B := \prod_{j=1}^{d-1} B_j$. Then $\mathsf{E}[\min_{i \in S} Y_i] \ge T$ holds iff the exact integer inequality
$$b_T \left(l_0 B + \sum_{j=1}^{d-1} (l_j - l_{j-1}) A_j \prod_{r \ne j} B_r\right) \;\ge\; a_T B$$
holds. Since $\sum_{j=1}^{d-1} \sum_{i=1}^n \log_2 b_{i, j} \le N$ and $\sum_{j=1}^{d-1} \sum_{i=1}^n \log_2 \max(1, a_{i, j}) \le N$, we have $\log_2 B \le N$, $\log_2 |l_j - l_{j-1}| \le N + 1$, $\log_2(|a_T| + b_T) \le N + 1$, and $d \le N$. Every summand has bit length $O(N)$ and there are $d \le N$ summands, so the verifier computes both sides in deterministic polynomial time. $\square$

*(Remark: `minx.tex` `L501–505` notes the same common-denominator bound for `q`.)*

---

### Proof of Part 1: $\mathbf{NP}$-Hardness of Max-Min Expectation Subset Selection (`CLIQUE` $\le_m^p$)

We reduce from `CLIQUE` (Garey & Johnson GT19, $\mathbf{NP}$-complete): given a simple undirected graph $G = (V, E)$ with $V = \{1, \dots, n\}$, $E = \{e_1, \dots, e_m\}$, and an integer $k$, decide whether $G$ contains a clique of size $k$.

- **Trivial cases:** If $k \le 0$ or $k > n$ or $m < \binom{k}{2}$, output a fixed constant-size NO instance ($n = 1, d = 1, l_0 = 0, k = 1, T = 1$). If $k = 1$ (with $n \ge 1$), output a fixed constant-size YES instance ($n = 1, d = 1, l_0 = 0, k = 1, T = 0$). Otherwise $2 \le k \le n$ and $m \ge \binom{k}{2} \ge 1$.
- **Construction ($2 \le k \le n$, $m \ge 1$):** Let $\Delta := \max_{v \in V} \deg_G(v) \ge 1$, and list the non-maximum-degree vertices as $U = \{v_1, \dots, v_s\} := \{v \in V : \deg_G(v) < \Delta\}$ ($0 \le s < n$). Set $d := 1 + m + s$. For each $j \in \{1, \dots, d - 1\}$, define a subset $A_j \subseteq V$ and a positive integer weight $c_j \ge 1$:
  - If $1 \le j \le m$: $A_j := e_j$ (so $|A_j| = 2$) and $c_j := 1$.
  - If $m + 1 \le j \le m + s$: write $r := j - m$, set $A_j := \{v_r\}$ (so $|A_j| = 1$) and $c_j := \Delta - \deg_G(v_r) \ge 1$.

  Define the support values and survival probabilities by
  $$l_0 := 0, \qquad l_j := l_{j-1} + c_j \cdot 3^{k j} \quad (1 \le j \le d - 1),$$
  $$q_{i, j} \;:=\; \Pr\{Y_i \ge l_j\} \;:=\; \begin{cases} \dfrac{2}{3^{j+1}} & \text{if } i \in A_j, \\[8pt] \dfrac{1}{3^j} & \text{if } i \notin A_j \end{cases} \qquad (1 \le i \le n,\; 1 \le j \le d - 1).$$
  Set $C := \sum_{j=1}^{d-1} c_j = m + \sum_{v \in V} (\Delta - \deg_G(v)) = n \Delta - m$, and set the rational threshold
  $$T \;:=\; C - \frac{k \Delta}{3} + \frac{k(k - 1)}{18} \;=\; \frac{18(n \Delta - m) - 6 k \Delta + k(k - 1)}{18}.$$

- **Validity & strictly positive support:** Since $c_j \ge 1$ and $3^{k j} > 0$, we have $0 = l_0 < l_1 < \cdots < l_{d-1}$. For every $i \in \{1, \dots, n\}$:
  - $\Pr\{Y_i = l_0\} = 1 - q_{i, 1} \ge 1 - \frac{1}{3} = \frac{2}{3} > 0$;
  - for each $1 \le j \le d - 2$, $\Pr\{Y_i = l_j\} = q_{i, j} - q_{i, j+1} \ge \frac{2}{3^{j+1}} - \frac{1}{3^{j+1}} = \frac{1}{3^{j+1}} > 0$;
  - $\Pr\{Y_i = l_{d-1}\} = q_{i, d-1} \ge \frac{2}{3^d} > 0$.
  Hence every $Y_i$ is a valid discrete distribution with strictly positive probability at all $d$ values $l_0, \dots, l_{d-1}$.

- **Polynomial size & runtime:** We have $d \le 1 + m + n \le 1 + \frac{n(n+1)}{2} = O(n^2)$ and $c_j \le \Delta < n$. Thus $l_{d-1} = \sum_{j=1}^{d-1} c_j 3^{kj} \le d \cdot n \cdot 3^{kd}$, so each binary integer $l_j$ takes $O(kd + \log n) = O(n^3)$ bits. Each rational $q_{i, j}$ has numerator $\le 2$ and denominator $\le 3^d$, taking $O(d) = O(n^2)$ bits. Both $T$ and all $n(d-1)$ probabilities are constructed in deterministic polynomial time ($O(n^5)$ total output bits).

- **Exact expectation & correctness:** Let $S \subseteq V$ be any subset with $|S| = k$. Notice $q_{i, j} = 3^{-j} \cdot (2/3)^{\mathbf{1}_{i \in A_j}}$, so
  $$\prod_{i \in S} q_{i, j} \;=\; 3^{-k j} \cdot \left(\frac{2}{3}\right)^{|S \cap A_j|}.$$
  Multiplying by $l_j - l_{j-1} = c_j \cdot 3^{k j}$ and summing over $j = 1, \dots, d - 1$ yields
  $$\mathsf{E}\!\left[\min_{i \in S} Y_i\right] \;=\; \sum_{j=1}^{m} \left(\frac{2}{3}\right)^{|S \cap e_j|} \;+\; \sum_{r=1}^{s} \bigl(\Delta - \deg_G(v_r)\bigr) \left(\frac{2}{3}\right)^{|S \cap \{v_r\}|}.$$
  Using the exact elementary identities
  $$\left(\frac{2}{3}\right)^t = 1 - \frac{t}{3} + \frac{1}{9}\binom{t}{2} \quad (t \in \{0, 1, 2\}), \qquad \left(\frac{2}{3}\right)^t = 1 - \frac{t}{3} \quad (t \in \{0, 1\})$$
  (checked directly: $t = 0 \mapsto 1$, $t = 1 \mapsto \frac{2}{3}$, $t = 2 \mapsto 1 - \frac{2}{3} + \frac{1}{9} = \frac{4}{9}$), and noting that $\sum_{j=1}^m |S \cap e_j| = \sum_{i \in S} \deg_G(i)$, $\sum_{j=1}^m \binom{|S \cap e_j|}{2} = |E(G[S])|$ (since $|S \cap e_j| = 2 \iff e_j \subseteq S$), and $\sum_{r=1}^s (\Delta - \deg_G(v_r)) |S \cap \{v_r\}| = \sum_{i \in S} (\Delta - \deg_G(i))$ (vertices with $\deg_G(i) = \Delta$ contribute $0$), we obtain
  $$\mathsf{E}\!\left[\min_{i \in S} Y_i\right] \;=\; C - \frac{1}{3} \sum_{i \in S} \bigl(\deg_G(i) + (\Delta - \deg_G(i))\bigr) + \frac{1}{9}|E(G[S])| \;=\; C - \frac{k \Delta}{3} + \frac{1}{9}|E(G[S])|.$$
  Since $G$ is simple, $|E(G[S])| \le \binom{k}{2} = \frac{k(k - 1)}{2}$, with equality if and only if $S$ is a $k$-clique in $G$. Therefore $\mathsf{E}[\min_{i \in S} Y_i] \ge T$ if and only if $S$ is a $k$-clique in $G$. $\square$

---

### Proof of Part 2: $\mathbf{NP}$-Hardness of Max-Min Expectation Binary Selection (`MAX-CUT` $\le_m^p$)

We reduce from `MAX-CUT` (Karp 1972; Garey & Johnson ND16, $\mathbf{NP}$-complete): given a simple undirected graph $G = (V, E)$ with $V = \{1, \dots, n\}$, $E = \{e_1, \dots, e_m\}$, and an integer $K$, decide whether there exists $\chi : V \to \{0, 1\}$ with $|\mathrm{CUT}_G(\chi)| := |\{e = \{u, v\} \in E : \chi(u) \ne \chi(v)\}| \ge K$.

- **Trivial cases:** If $K \le 0$, output a fixed YES instance ($n = 1, d = 1, l_0 = 0, T = 0$); if $K > m$, output a fixed NO instance ($n = 1, d = 1, l_0 = 0, T = 1$).
- **Construction ($1 \le K \le m$, so $n \ge 2, m \ge 1$):** Set $d := 1 + 2m$ and define
  $$l_0 := 0, \qquad l_j := l_{j-1} + 3^{n j} \quad (1 \le j \le 2m).$$
  For each edge $e_r = \{u_r, v_r\} \in E$ ($1 \le r \le m$, fixing either ordering $(u_r, v_r)$), define levels $j_1 := 2r - 1$ and $j_2 := 2r$, and for every $i \in \{1, \dots, n\}$ and $s \in \{0, 1\}$ set:
  $$q_{i, s, j_1} \;:=\; \begin{cases} 2 / 3^{j_1 + 1} & \text{if } (i, s) \in \{(u_r, 0), (v_r, 1)\}, \\ 1 / 3^{j_1} & \text{otherwise,} \end{cases} \qquad q_{i, s, j_2} \;:=\; \begin{cases} 2 / 3^{j_2 + 1} & \text{if } (i, s) \in \{(u_r, 1), (v_r, 0)\}, \\ 1 / 3^{j_2} & \text{otherwise.} \end{cases}$$
  Set $T := \frac{12 m + K}{9}$.
- **Validity & polynomial size:** Identically to Part 1, $0 = l_0 < l_1 < \cdots < l_{2m}$, and every distribution $Y_{i, s}$ satisfies $\Pr\{Y_{i, s} = l_0\} \ge \frac{2}{3}$, $\Pr\{Y_{i, s} = l_j\} \ge \frac{1}{3^{j+1}} > 0$ ($1 \le j \le 2m - 1$), and $\Pr\{Y_{i, s} = l_{2m}\} \ge \frac{2}{3^{2m+1}} > 0$. Since $d = 1 + 2m = O(n^2)$, each $l_j$ takes $O(nm) = O(n^3)$ bits in binary, each $q_{i, s, j}$ takes $O(m) = O(n^2)$ bits, and total output size is $O(n^5)$ bits, computable in deterministic polynomial time.
- **Exact expectation & correctness:** For any $\chi : V \to \{0, 1\}$ and any $j \in \{1, \dots, 2m\}$, the product of survival probabilities is $3^{-nj} (2/3)^{c_j(\chi)}$ where $c_j(\chi)$ counts how many of the two pairs assigned $2 / 3^{j+1}$ at level $j$ are selected by $\chi$. Since $u_r \ne v_r$ (as $G$ is simple), for each edge $e_r = \{u_r, v_r\}$:
  - $c_{2r - 1}(\chi) = \mathbf{1}_{\chi(u_r) = 0} + \mathbf{1}_{\chi(v_r) = 1}$ and $c_{2r}(\chi) = \mathbf{1}_{\chi(u_r) = 1} + \mathbf{1}_{\chi(v_r) = 0}$;
  - if $\chi(u_r) \ne \chi(v_r)$, then $\{c_{2r - 1}(\chi), c_{2r}(\chi)\} = \{0, 2\}$, contributing $(2/3)^0 + (2/3)^2 = 1 + \frac{4}{9} = \frac{13}{9}$;
  - if $\chi(u_r) = \chi(v_r)$, then $c_{2r - 1}(\chi) = c_{2r}(\chi) = 1$, contributing $(2/3)^1 + (2/3)^1 = \frac{12}{9}$.

  Summing over all $r = 1, \dots, m$ (after cancelling $3^{nj} \cdot 3^{-nj} = 1$ at every level) gives
  $$\mathsf{E}\!\left[\min_{i=1}^n Y_{i, \chi(i)}\right] \;=\; \frac{12 m + |\mathrm{CUT}_G(\chi)|}{9} \;=\; \frac{4}{3} m + \frac{1}{9}|\mathrm{CUT}_G(\chi)|.$$
  Hence $\mathsf{E}[\min_{i=1}^n Y_{i, \chi(i)}] \ge T = \frac{12m + K}{9} \iff |\mathrm{CUT}_G(\chi)| \ge K$. $\blacksquare$

---

## 3. Corollary 2: Min-Max Expectation Selection (Variable $d$)

**Corollary 2.** *For variable $d$, both **min-max expectation subset selection** ($\exists S,\, |S| = k,\, \mathsf{E}[\max_{i \in S} Y_i] \le T'$) and **min-max expectation binary selection** ($\exists \chi,\, \mathsf{E}[\max_{i=1}^n Y_{i, \chi(i)}] \le T'$) are **$\mathbf{NP}$-complete** (even with $l'_0 = 0$ and strictly positive atoms at all $d$ values).*

*Proof.* Following `minx.tex` `L148–153`, given a max-min instance $(l_0, \dots, l_{d-1}, \{Y\}, k, T)$ with $0 = l_0 < \cdots < l_{d-1}$, define $l'_j := l_{d-1} - l_{d-1-j}$ ($0 \le j \le d - 1$, so $0 = l'_0 < l'_1 < \cdots < l'_{d-1} = l_{d-1}$), let $Y' := l_{d-1} - Y$ (explicitly, for $1 \le j \le d - 1$, $\Pr\{Y' \ge l'_j\} = \Pr\{Y \le l_{d-1-j}\} = 1 - \Pr\{Y \ge l_{d-j}\} = 1 - q_{d-j}$, computed in polynomial time with exact rationals, preserving strictly positive atoms), and set $T' := l_{d-1} - T$. Then $\mathsf{E}[\max_t Y'_t] = l_{d-1} - \mathsf{E}[\min_t Y_t] \le T' \iff \mathsf{E}[\min_t Y_t] \ge T$. Membership in $\mathbf{NP}$ holds identically via $\mathsf{E}[\max_t Y'_t] = l'_{d-1} - \sum_{j=1}^{d-1}(l'_j - l'_{j-1})\prod_t \Pr\{Y'_t \le l'_{j-1}\}$. $\blacksquare$

*(Note: in our `MAX-CUT` binary reduction, `OPT ∈ [(25/18)m, (13/9)m]`, so even approximate max-min expectation binary selection does not have arbitrarily close hardness-free behavior; we leave constant-factor inapproximability vs. PTAS/FPTAS open as outside the exact complexity question posed in `cs/0110011`.)*
