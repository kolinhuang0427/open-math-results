# Exact Sharp Price of Anarchy $\frac{9}{4}$ for Graph Coloring Games with Concave Payoff

We resolve the open problem in Kliemann, Shirazi Sheykhdarabadi, and Srivastav (`arXiv:1507.08249v2` / *J. Dynamics and Games* 4(1):41–58, 2017, §1 "Ongoing Work and Open Problems", `next.tex` L479–488), improving the upper bound on the Price of Anarchy (and the local parameter) for all nonnegative concave payoff functions from $3$ (and strictly beyond the conjectured $2.5$) to the **exact, sharp constant $\frac{9}{4} = 2.25$**. We also determine the exact supremum as a function of the maximizer location $\rho = \ell/k \in (\frac{1}{2}, 1)$ and resolve the tightness question (L498–502) for all prototype functions $f_\ell$ with $\rho \in (\frac{1}{2}, 1)$ via complete bipartite graphs ($K_{6, 6}$ for $\rho = \frac{3}{4}$).

## Preliminaries (Verbatim from `arXiv:1507.08249v2`)

Let $G = (V, E)$ be a finite simple undirected graph with $|E| \ge 1$ (if $E = \emptyset$ then $\mathrm{OPT} = 0$ is vacuous), and let $k \ge 2$ be an integer, with strategy set $[k] := \{1, \dots, k\}$. Let $f : [0, k] \to \mathbb{R}_{\ge 0}$ be a concave function with $f^* := \max_{i \in \{0, \dots, k-1\}} f(i) > 0$ (which implies $f(i) > 0$ for all $i \in \{1, \dots, k-1\}$ by concavity), and let $D^*(f) := \{i \in \{0, \dots, k-1\} : f(i) = f^*\}$.

For a coloring $c : V \to [k]$, player $v$'s payoff is $\pi_v(c) := \sum_{w \in N(v)} f(|c(v) - c(w)|)$, the social welfare is $W(c) := \sum_{v \in V} \pi_v(c) = 2 \sum_{\{u, w\} \in E} f(|c(u) - c(w)|)$, and $W_{\mathrm{OPT}} := \max_c W(c)$. A coloring $c$ is *stable* (a pure Nash equilibrium) if $\pi_v(c) \ge \max_{t \in [k]} \pi_v(c_{v \to t})$ for all $v \in V$. The *Price of Anarchy* is $\mathrm{PoA}(G, k, f) := \max_{c\text{ stable}} W_{\mathrm{OPT}} / W(c)$.

The *local parameter* is
$$\lambda(f, k) := \max_{m \ge 1} \max_{c_1, \dots, c_m \in [k]} \frac{m f^*}{\max_{t \in [k]} \sum_{i=1}^m f(|c_i - t|)}.$$
As proved in `1507.08249v2` (Remark L521–523 and Lemma L634–653), we have $\mathrm{PoA}(G, k, f) \le \lambda(f, k)$, and moreover if $\lambda_1, \dots, \lambda_k \in \mathbb{R}_{\ge 0}$ satisfy $\sum_{s=1}^k \lambda_s = \lambda$ and
$$\sum_{s=1}^k \lambda_s\, f(|s - p|) \;\ge\; f^* \qquad \text{for all } p \in [k], \tag{1}$$
then $\lambda(f, k) \le \lambda$. (Proof in two lines: for any $c_1, \dots, c_m \in [k]$, $\lambda \max_{t \in [k]} \sum_{i=1}^m f(|c_i - t|) \ge \sum_{s=1}^k \lambda_s \sum_{i=1}^m f(|c_i - s|) = \sum_{i=1}^m \sum_{s=1}^k \lambda_s f(|s - c_i|) \ge m f^*$.)

For each integer $\ell \in \{1, \dots, k - 2\}$, the prototype concave function $f_\ell : [0, k] \to \mathbb{R}_{\ge 0}$ is defined by
$$f_\ell(x) := \begin{cases} x / \ell & \text{if } 0 \le x \le \ell, \\ (k - x) / (k - \ell) & \text{if } \ell \le x \le k. \end{cases}$$
It satisfies $f_\ell^* = f_\ell(\ell) = 1$, $f_\ell(i) > 0$ for all $i \in \{1, \dots, k-1\}$, and by concavity of $g := f / f^*$ on $[0, k]$ (with $g(0), g(k) \ge 0$ and $g(\ell) = 1$), $g(x) \ge f_\ell(x)$ for all $x \in [0, k]$, whence $\lambda(f, k) = \lambda(g, k) \le \lambda(f_\ell, k)$ for every $\ell \in D^*(f) \setminus \{0, k-1\}$ (`1507.08249v2` Remark L883–886).

We also record the already-known cases from `1507.08249v2`:
- If $0 \in D^*(f)$ or $k-1 \in D^*(f)$, then $f$ is monotone on $[0, k-1]$, and $\lambda(f, k) \le 2$ (Theorem `splitting`).
- If $\ell \in D^*(f)$ satisfies $1 \le \ell \le \lfloor k/2 \rfloor$, then $\lambda(f, k) \le \lambda(f_\ell, k) \le 2$ (Theorem `left` for $\ell < \lceil k/2 \rceil$, and cyclic payoff for even $k$ with $\ell = k/2$).

For completeness, we note the two-line direct verification of $\lambda(f_\ell, k) \le 2$ when $1 \le \ell \le \lfloor k/2 \rfloor$: take $\lambda_{k'} = \lambda_{k' - \ell} = 1$ with $k' := \lceil k/2 \rceil$ (and if $k$ is even and $\ell = k/2$, take $\lambda_1 = \lambda_{k/2+1} = 1$ so $f_{k/2}(p-1) + f_{k/2}(|p - k/2 - 1|) = \frac{(p-1) + (k/2+1-p)}{k/2} = 1$ for $p \le k/2+1$ and $\frac{(k-p+1) + (p-k/2-1)}{k/2} = 1$ for $p \ge k/2+1$). Thus only the range $\lfloor k/2 \rfloor + 1 \le \ell \le k - 2$ (which forces $k \ge 4$) remains.

---

## Theorem 1 (Exact Upper Bound $6\rho - 4\rho^2 \le \frac{9}{4}$)

Let $k \ge 4$ be an integer, let $\ell \in \{\lfloor k/2 \rfloor + 1, \dots, k - 2\}$, and let $\rho := \ell / k \in (\frac{1}{2}, 1)$. Then
$$\lambda(f_\ell, k) \;\le\; 6\rho - 4\rho^2 \;=\; \frac{9}{4} - \Bigl(2\rho - \frac{3}{2}\Bigr)^2 \;\le\; \frac{9}{4}.$$
Consequently, for **every** integer $k \ge 2$, **every** finite simple graph $G$, and **every** concave function $f : [0, k] \to \mathbb{R}_{\ge 0}$ with $f^* > 0$,
$$\mathrm{PoA}(G, k, f) \;\le\; \lambda(f, k) \;\le\; \frac{9}{4} \;=\; 2.25.$$

### Proof

Define the rescaled continuous prototype $h_\rho : [0, 1] \to [0, 1]$ by
$$h_\rho(d) := \begin{cases} d / \rho & \text{if } 0 \le d \le \rho, \\ (1 - d) / (1 - \rho) & \text{if } \rho \le d \le 1, \end{cases}$$
so that $f_\ell(kd) = h_\rho(d)$ for all $d \in [0, 1]$.

**Step 1 (Continuous 4-point symmetric splitting).** Define four points in $(0, 1)$ and two positive weights by
$$s_1 := \frac{1 - \rho}{2}, \qquad s_2 := 1 - \rho, \qquad s_3 := \rho, \qquad s_4 := \frac{1 + \rho}{2},$$
$$w_1 := w_4 := 4\rho(1 - \rho), \qquad w_2 := w_3 := \rho(2\rho - 1).$$
Since $\frac{1}{2} < \rho < 1$, we have $w_1, w_2 > 0$, $0 < s_1 < s_2 < \frac{1}{2} < s_3 < s_4 < 1$, and
$$\sum_{i=1}^4 w_i \;=\; 2\bigl(4\rho(1 - \rho) + \rho(2\rho - 1)\bigr) \;=\; 2\rho(3 - 2\rho) \;=\; 6\rho - 4\rho^2 \;=\; \frac{9}{4} - \Bigl(2\rho - \frac{3}{2}\Bigr)^2 \;\le\; \frac{9}{4}.$$

Define $\Phi : [0, 1] \to \mathbb{R}$ by $\Phi(x) := \sum_{i=1}^4 w_i\, h_\rho(|x - s_i|)$. We claim $\Phi(x) \ge 1$ for all $x \in [0, 1]$.

By symmetry ($s_4 = 1 - s_1$, $s_3 = 1 - s_2$, $w_4 = w_1$, $w_3 = w_2$), we have $\Phi(1 - x) = \Phi(x)$, so it suffices to check $x \in [0, \frac{1}{2}]$. On $[0, \frac{1}{2}]$:
- $|x - s_1| \le \max\{s_1, \frac{1}{2} - s_1\} = \frac{\rho}{2} < \rho$ (since $s_1 = \frac{1-\rho}{2} < \frac{1}{4} < \frac{\rho}{2}$), so $h_\rho(|x - s_1|)$ is affine on $[0, s_1]$ and on $[s_1, \frac{1}{2}]$.
- $|x - s_2| \le \max\{s_2, \frac{1}{2} - s_2\} < \frac{1}{2} < \rho$, so $h_\rho(|x - s_2|)$ is affine on $[0, s_2]$ and on $[s_2, \frac{1}{2}]$.
- $s_3 - x = \rho - x \in [\rho - \frac{1}{2}, \rho] \subseteq [0, \rho]$, so $h_\rho(|x - s_3|) = (\rho - x)/\rho$ is affine on all of $[0, \frac{1}{2}]$.
- $s_4 - x = \frac{1+\rho}{2} - x \in [\frac{\rho}{2}, \frac{1+\rho}{2}]$, which equals $\rho$ precisely at $x = \frac{1-\rho}{2} = s_1$. Thus $h_\rho(|x - s_4|)$ is affine on $[0, s_1]$ and on $[s_1, \frac{1}{2}]$.

Hence $\Phi$ is continuous and affine on each of the three closed subintervals $[0, s_1]$, $[s_1, s_2]$, and $[s_2, \frac{1}{2}]$. It therefore suffices to evaluate $\Phi$ at the four endpoints $0, s_1, s_2, \frac{1}{2}$:

1. **At $x = 0$:** The distances are $s_1 = \frac{1-\rho}{2} < \rho$, $s_2 = 1-\rho < \rho$, $s_3 = \rho$, and $s_4 = \frac{1+\rho}{2} > \rho$. Thus $h_\rho(s_4) = \frac{1 - (1+\rho)/2}{1-\rho} = \frac{1}{2}$, and
   $$\Phi(0) = 4\rho(1-\rho)\!\left(\frac{1-\rho}{2\rho} + \frac{1}{2}\right) + \rho(2\rho-1)\!\left(\frac{1-\rho}{\rho} + 1\right) = 4\rho(1-\rho)\cdot\frac{1}{2\rho} + \rho(2\rho-1)\cdot\frac{1}{\rho} = 2(1-\rho) + (2\rho - 1) = 1.$$

2. **At $x = s_1 = \frac{1-\rho}{2}$:** The distances are $0$, $s_2 - s_1 = \frac{1-\rho}{2} < \rho$, $s_3 - s_1 = \frac{3\rho-1}{2} < \rho$ (since $\rho < 1$), and $s_4 - s_1 = \rho$. Thus
   $$\Phi(s_1) = 0 + \rho(2\rho-1)\!\left(\frac{1-\rho}{2\rho} + \frac{3\rho-1}{2\rho}\right) + 4\rho(1-\rho)\cdot 1 = \rho(2\rho-1) + 4\rho(1-\rho) = 1 + (2\rho-1)(1-\rho) > 1.$$

3. **At $x = s_2 = 1 - \rho$:** The distances are $s_2 - s_1 = \frac{1-\rho}{2} < \rho$, $0$, $s_3 - s_2 = 2\rho - 1 < \rho$ (since $\rho < 1$), and $s_4 - s_2 = \frac{3\rho-1}{2} < \rho$. Thus
   $$\Phi(s_2) = 4\rho(1-\rho)\!\left(\frac{1-\rho}{2\rho} + \frac{3\rho-1}{2\rho}\right) + \rho(2\rho-1)\cdot\frac{2\rho-1}{\rho} = 4\rho(1-\rho) + (2\rho-1)^2 = 1.$$

4. **At $x = \frac{1}{2}$:** The distances are $\frac{1}{2} - s_1 = s_4 - \frac{1}{2} = \frac{\rho}{2} < \rho$ and $\frac{1}{2} - s_2 = s_3 - \frac{1}{2} = \rho - \frac{1}{2} \in (0, \rho)$. Thus
   $$\Phi\!\left(\frac{1}{2}\right) = 2\cdot 4\rho(1-\rho)\cdot\frac{1}{2} + 2\cdot\rho(2\rho-1)\cdot\frac{2\rho-1}{2\rho} = 4\rho(1-\rho) + (2\rho-1)^2 = 1.$$

Since $\Phi \ge 1$ at all four endpoints, $\Phi(x) \ge 1$ for every $x \in [0, 1]$.

**Step 2 (Exact zero-loss discretization to $[k]$).** For each $i \in \{1, 2, 3, 4\}$, set
$$u_i := \frac{1}{2} + k s_i.$$
Explicitly, $u_1 = \frac{k - \ell + 1}{2}$, $u_2 = k - \ell + \frac{1}{2}$, $u_3 = \ell + \frac{1}{2}$, and $u_4 = \frac{k + \ell + 1}{2}$. Because $1 \le k - \ell$ and $\ell \le k - 1$, we have
$$1 \;\le\; u_1 \;<\; u_2 \;<\; u_3 \;<\; u_4 \;\le\; k.$$
For each $i \in \{1, 2, 3, 4\}$, let $a_i := \lfloor u_i \rfloor \in [k]$ and $\theta_i := u_i - a_i \in \{0, \frac{1}{2}\}$. Define the discrete splitting $\lambda_1, \dots, \lambda_k \ge 0$ by adding $(1 - \theta_i) w_i$ to $\lambda_{a_i}$ and (if $\theta_i > 0$, in which case $a_i + 1 \le k$ since $u_i \le k$) adding $\theta_i w_i$ to $\lambda_{a_i + 1}$.

Clearly $\lambda_s \ge 0$ for all $s \in [k]$ and $\sum_{s=1}^k \lambda_s = \sum_{i=1}^4 w_i = 6\rho - 4\rho^2 \le \frac{9}{4}$. (Moreover, at most $8$ entries $\lambda_s$ are nonzero.)

Now fix any $p \in [k]$, and set $x_p := (p - \frac{1}{2})/k \in [\frac{1}{2k}, 1 - \frac{1}{2k}] \subset [0, 1]$. For every $i \in \{1, 2, 3, 4\}$, we claim the **exact identity**
$$(1 - \theta_i)\, f_\ell(|a_i - p|) + \theta_i\, f_\ell(|a_i + 1 - p|) \;=\; f_\ell(|u_i - p|), \tag{2}$$
(with the second term interpreted as $0$ when $\theta_i = 0$). Indeed, if $\theta_i = 0$ then $u_i = a_i$ and (2) is immediate. If $\theta_i = \frac{1}{2}$, then since $p \in \mathbb{Z}$, either $p \le a_i$ or $p \ge a_i + 1$.
- If $p \le a_i$, then $|a_i - p| = a_i - p$, $|a_i + 1 - p| = (a_i - p) + 1$, and $|u_i - p| = (a_i - p) + \frac{1}{2}$. Because $d_0 := a_i - p$ and $d_0 + 1$ are consecutive integers in $\{0, \dots, k-1\}$ and the unique breakpoint $\ell$ of $f_\ell$ is an integer, either $d_0 + 1 \le \ell$ or $d_0 \ge \ell$; in both cases $f_\ell$ is affine on $[d_0, d_0 + 1]$, so $\frac{1}{2}(f_\ell(d_0) + f_\ell(d_0 + 1)) = f_\ell(d_0 + \frac{1}{2})$.
- If $p \ge a_i + 1$, then $|a_i - p| = (p - a_i - 1) + 1$, $|a_i + 1 - p| = p - a_i - 1$, and $|u_i - p| = (p - a_i - 1) + \frac{1}{2}$, and the identical argument on $[d_0, d_0 + 1]$ with $d_0 := p - a_i - 1$ gives (2).

Finally, $|u_i - p| = |(\frac{1}{2} + ks_i) - p| = k |s_i - x_p|$, so $f_\ell(|u_i - p|) = h_\rho(|x_p - s_i|)$. Summing (2) weighted by $w_i$ over $i = 1, 2, 3, 4$ and applying Step 1 yields
$$\sum_{s=1}^k \lambda_s\, f_\ell(|s - p|) \;=\; \sum_{i=1}^4 w_i\, h_\rho(|x_p - s_i|) \;=\; \Phi(x_p) \;\ge\; 1 \qquad \text{for all } p \in [k].$$
Thus $\lambda(f_\ell, k) \le 6\rho - 4\rho^2 \le \frac{9}{4}$. Combining with the known bound $\le 2$ for $\ell \le \lfloor k/2 \rfloor$ and $\ell = k-1$ completes the proof. $\square$

---

## Corollary 1 (Stronger Domain $[0, k-1]$)

Let $k \ge 4$, let $K := k - 1$, and let $f : [0, K] \to \mathbb{R}_{\ge 0}$ be concave with $f^* = \max_{i \in \{0, \dots, K\}} f(i) > 0$ and $f(i) > 0$ for all $i \in \{1, \dots, K\}$. For any $\ell \in D^*(f) \cap \{\lfloor K/2 \rfloor + 1, \dots, K - 1\}$, setting $\rho' := \ell / K \in (\frac{1}{2}, 1)$ and defining $f_\ell^{(K)}(x) := \min\{x/\ell,\, (K - x)/(K - \ell)\}$ on $[0, K]$, we have
$$\lambda(f, k) \;\le\; \lambda\bigl(f_\ell^{(K)}, k\bigr) \;\le\; 6\rho' - 4(\rho')^2 \;\le\; \frac{9}{4}.$$

### Proof

Set $u_i' := 1 + K s_i \in [1, k]$ for $i = 1, 2, 3, 4$ (with $s_i, w_i$ from Step 1 of Theorem 1 at $\rho = \rho'$). Since $K - \ell \ge 1$ and $\ell \le K - 1$, we have $u_1' = 1 + \frac{K-\ell}{2} \ge \frac{3}{2} > 1$ and $u_4' = 1 + \frac{K+\ell}{2} \le k - \frac{1}{2} < k$. Splitting each $w_i$ between $\lfloor u_i' \rfloor$ and $\lceil u_i' \rceil$ linearly gives $\lambda_1, \dots, \lambda_k \ge 0$ summing to $6\rho' - 4(\rho')^2 \le \frac{9}{4}$. Because $\ell$ and $p$ are integers and $u_i'$ has fractional part in $\{0, \frac{1}{2}\}$, the exact same zero-loss identity (2) holds for $f_\ell^{(K)}$ (with $x_p' := (p - 1)/K \in [0, 1]$), yielding
$$\sum_{s=1}^k \lambda_s\, f_\ell^{(K)}(|s - p|) \;=\; \Phi_{\rho'}(x_p') \;\ge\; 1 \qquad \text{for all } p \in [k]. \qquad \square$$

*(Note: if $\ell \in D^*(f)$ satisfies $\ell \le \lfloor K/2 \rfloor$ or $\ell = K$, we likewise have $\lambda(f, k) \le 2$: for $1 \le \ell \le \lfloor K/2 \rfloor$, take $\lambda_{k'} = \lambda_{k'-\ell} = 1$ with $k' := 1 + \lceil K/2 \rceil = \lfloor k/2 \rfloor + 1$ (so $1 \le k' - \ell < k' \le k$), giving $f_\ell^{(K)}(|k'-p|) + f_\ell^{(K)}(|k'-\ell-p|) \ge 1$ for all $p \in [k]$ — indeed, using $\ell \le K - \ell$: if $p \le k' - \ell$, then $d_1 = k'-p \ge \ell$ and $d_2 = k'-\ell-p = d_1 - \ell$, so either $d_2 \le \ell$ giving $\frac{K-d_1}{K-\ell} + \frac{d_2}{\ell} \ge \frac{K-d_1+d_2}{K-\ell} = 1$, or $d_2 > \ell$ giving $\frac{2K-d_1-d_2}{K-\ell} = \frac{2K-2k'+\ell+2p}{K-\ell} \ge \frac{2K-2\lceil K/2\rceil+\ell}{K-\ell} \ge \frac{K-1+\ell}{K-\ell} \ge 1$; if $k' - \ell < p \le k'$, then $d_1, d_2 \le \ell$ with $d_1 + d_2 = \ell$, giving $1$; if $p > k'$, then $d_1 = p - k'$, $d_2 = d_1 + \ell \le K$, so either $d_1 \le \ell$ giving $\frac{d_1}{\ell} + \frac{K-d_2}{K-\ell} \ge \frac{d_1+K-\ell-d_1}{K-\ell} = 1$, or $d_1 > \ell$ giving $\frac{2K-d_1-d_2}{K-\ell} = \frac{2K-2p+2k'-\ell}{K-\ell} \ge \frac{2\lceil K/2\rceil-\ell}{K-\ell} \ge 1$ since $p \le K+1$. For $\ell = K$, $f$ is non-decreasing on $[0, K]$ and $\lambda_1 = \lambda_k = 1$ gives $\frac{p-1}{K} + \frac{K+1-p}{K} = 1$.)*

---

## Theorem 2 (Exact Tightness of $6\rho - 4\rho^2$ and $\frac{9}{4}$)

1. **Exact tightness on $[0, k]$ for every rational $\rho \in (\frac{1}{2}, 1)$:** Let $\rho = a/b \in (\frac{1}{2}, 1)$ with integers $a, b$ satisfying $\frac{b}{2} < a < b$. For every integer $m \ge 1$, set $k := bm$, $\ell := am$ (so $\ell/k = \rho$), and $N := 2(3b - 2a)$. Let $G = K_{N, N}$ be the complete bipartite graph with $N$ vertices on each side. Then there is a stable $k$-coloring $c$ of $(K_{N, N}, k, f_\ell)$ such that
   $$\mathrm{PoA}(K_{N, N},\, bm,\, f_{am}) \;\ge\; \frac{W_{\mathrm{OPT}}}{W(c)} \;=\; \frac{2(3b - 2a)am}{b^2 m + 2a - b} \;=\; \frac{6\rho - 4\rho^2}{1 + \frac{2\rho - 1}{bm}} \;\xrightarrow{m \to \infty}\; 6\rho - 4\rho^2.$$
   (Equivalently, $\sup_{k : \ell/k = \rho} \lambda(f_\ell, k) = 6\rho - 4\rho^2$.)
   In particular, for $\rho = \frac{3}{4}$ (taking $n_1 = 1, n_2 = 2$ on the $12$-vertex graph $K_{6, 6}$ with $k = 8m$ and $\ell = 6m$),
   $$\mathrm{PoA}(K_{6, 6},\, 8m,\, f_{6m}) \;\ge\; \frac{36m}{16m + 1} \;\xrightarrow{m \to \infty}\; \frac{9}{4} \;=\; 2.25.$$

2. **Exact attainment at finite $k$ on $[0, k-1]$:** For every integer $m \ge 1$, set $k := 8m + 1$, $K := k - 1 = 8m$, $\ell := 6m$, and let $f_\ell^{(K)} : [0, K] \to \mathbb{R}_{\ge 0}$ be as in Corollary 1. On $K_{6, 6}$, assigning each side the color multiset $\{1,\, 2m+1,\, 2m+1,\, 6m+1,\, 6m+1,\, 8m+1\}$ yields an exact stable coloring $c$ with $\pi_v(c) = \frac{8}{3}$ for every $v \in V$ and $W_{\mathrm{OPT}} / W(c) = \frac{72}{32} = \frac{9}{4}$ exactly. (For any $\varepsilon > 0$, $f_\varepsilon := f_\ell^{(K)} + \varepsilon$ is strictly positive on $[0, K]$ and concave, with the identical stable coloring $c$ and $W_{\mathrm{OPT}}/W(c) = \frac{9(1+\varepsilon)}{4 + 9\varepsilon} \to \frac{9}{4}$ as $\varepsilon \to 0^+$.)

### Proof

**Part 1.** Set $n_1 := 2(b - a)$ and $n_2 := b$, so $2(n_1 + n_2) = 2(3b - 2a) = N$. On each side of $K_{N, N}$, assign the color multiset $M$ consisting of:
- $n_1$ vertices of color $c_1 := 1$,
- $n_2$ vertices of color $c_2 := (b - a)m$,
- $n_2$ vertices of color $c_3 := am + 1$,
- $n_1$ vertices of color $c_4 := bm$.

Note that $1 \le c_2 < c_3 \le bm$ because $b - a \ge 1$, $2a - b \ge 1 \implies c_3 - c_2 = (2a - b)m + 1 \ge 2$, and $a \le b - 1 \implies c_3 \le (b-1)m + 1 \le bm$. (When $m = 1$ and $b - a = 1$, $c_2 = c_1 = 1$ and $c_3 = c_4 = bm$, which remains a valid multiset in $[k]$.)

Every vertex $v \in V(K_{N, N})$ sees the exact neighbor color multiset $M$, so its payoff upon choosing color $t \in [k]$ is
$$\Psi(t) := \sum_{j=1}^4 n_j\, f_\ell(|t - c_j|),$$
where $n_3 = n_2 = b$ and $n_4 = n_1 = 2(b - a)$. By symmetry ($c_4 + c_1 = k + 1$, $c_3 + c_2 = k + 1$, $n_4 = n_1$, $n_3 = n_2$), we have $\Psi(k + 1 - t) = \Psi(t)$. Thus it suffices to show that $\Psi(t)$ is constant on $[1, \lfloor (k+1)/2 \rfloor]$.

Define the continuous function
$$\Psi_0(x) := 2(1-\rho)\, h_\rho(x) + h_\rho(|x - (1-\rho)|) + h_\rho(|x - \rho|) + 2(1-\rho)\, h_\rho(1 - x)$$
for $x \in [0, 1]$. On $[0, \frac{1}{2}]$, its only possible breakpoints are $0$, $1 - \rho$, and $\frac{1}{2}$ (because $1 - x \ge \rho \iff x \le 1 - \rho$, $|x - \rho| = \rho - x \le \rho$, and $|x - (1 - \rho)| \le \frac{1}{2} < \rho$). Evaluating at these three points gives:
- At $x = 0$: $\Psi_0(0) = 0 + \frac{1-\rho}{\rho} + 1 + 0 = \frac{1}{\rho}$.
- At $x = 1 - \rho$: $\Psi_0(1 - \rho) = 2(1-\rho)\cdot\frac{1-\rho}{\rho} + 0 + \frac{2\rho-1}{\rho} + 2(1-\rho)\cdot 1 = \frac{2(1-\rho) + (2\rho-1)}{\rho} = \frac{1}{\rho}$.
- At $x = \frac{1}{2}$: $\Psi_0(\frac{1}{2}) = 4(1-\rho)\cdot\frac{1}{2\rho} + 2\cdot\frac{\rho - 1/2}{\rho} = \frac{2(1-\rho) + (2\rho - 1)}{\rho} = \frac{1}{\rho}$.

Therefore, $\Psi_0(x) = \frac{1}{\rho}$ identically for every $x \in [0, 1]$.

Now compare $\Psi(t)$ with $b\,\Psi_0(t/k)$ for any integer $t \in [1, \lfloor (k+1)/2 \rfloor]$, writing $(d_1, d_2, d_3, d_4) := (0, (b-a)m, am, bm)$ so that $f_\ell(|t - d_j|) = h_\rho(|t/k - d_j/k|)$. Since $2a \ge b + 1$, we have $\frac{k+1}{2} = \frac{bm+1}{2} \le am = \ell$ (as $2am - bm = (2a-b)m \ge 1$). Hence $1 \le t \le \ell$ and:
1. For $j = 1$: $c_1 = 1 = d_1 + 1$, and $0 \le t - 1 < t \le \ell$, so $f_\ell(|t - c_1|) = f_\ell(|t - d_1|) - \frac{1}{\ell}$.
2. For $j = 2$: $c_2 = d_2$, so $f_\ell(|t - c_2|) = f_\ell(|t - d_2|)$.
3. For $j = 3$: $c_3 = am + 1 = d_3 + 1$, and $t \ge 1 \implies 0 < am - t < am + 1 - t \le am = \ell$, so $f_\ell(|t - c_3|) = f_\ell(|t - d_3|) + \frac{1}{\ell}$.
4. For $j = 4$: $c_4 = d_4$, so $f_\ell(|t - c_4|) = f_\ell(|t - d_4|)$.

Summing over $j = 1, 2, 3, 4$ yields, for every integer $t \in [1, \lfloor (k+1)/2 \rfloor]$ (and hence by symmetry for every $t \in [k]$):
$$\Psi(t) \;=\; b\,\Psi_0\!\left(\frac{t}{k}\right) - \frac{n_1}{\ell} + \frac{n_3}{\ell} \;=\; \frac{b}{\rho} + \frac{b - 2(b - a)}{am} \;=\; \frac{b^2}{a} + \frac{2a - b}{am} \;=\; \frac{b^2 m + 2a - b}{am}.$$

In particular, every vertex in $K_{N, N}$ receives the maximum possible payoff $\max_{t \in [k]} \Psi(t)$, so $c$ is an exact pure Nash equilibrium with social welfare $W(c) = 2 N \cdot \frac{b^2 m + 2a - b}{am}$. Meanwhile, coloring one side of $K_{N, N}$ entirely with color $1$ and the other side entirely with color $\ell + 1 = am + 1$ puts every edge at distance $\ell$, so $W_{\mathrm{OPT}} = 2 N^2$. Since $N = 2(3b - 2a)$,
$$\mathrm{PoA}(K_{N, N},\, bm,\, f_{am}) \;\ge\; \frac{W_{\mathrm{OPT}}}{W(c)} \;=\; \frac{2 N^2}{2 N \cdot \frac{b^2 m + 2a - b}{am}} \;=\; \frac{2(3b - 2a)am}{b^2 m + 2a - b} \;=\; \frac{6\rho - 4\rho^2}{1 + \frac{2\rho - 1}{bm}} \;\xrightarrow{m \to \infty}\; 6\rho - 4\rho^2.$$
For $\rho = \frac{3}{4}$ ($a = 3, b = 4$), replacing $m$ by $2m$ makes all four multiplicities even, so halving them yields $n_1 = 1, n_2 = 2, N = 6$ ($K_{6, 6}$), $k = 8m$, $\ell = 6m$, colors $\{1, 2m, 2m, 6m+1, 6m+1, 8m\}$ on each side, constant payoff $\Psi(t) = \frac{16m+1}{6m}$, and $\mathrm{PoA}(K_{6, 6}, 8m, f_{6m}) \ge \frac{72}{12(16m+1)/(6m)} = \frac{36m}{16m+1} \nearrow \frac{9}{4}$.

Since $\Psi(t)$ is constant on $[k]$, the same multiset $M$ directly witnesses $\lambda(f_{am}, bm) \ge N / \Psi(1) = \frac{6\rho - 4\rho^2}{1 + (2\rho - 1)/(bm)} \to 6\rho - 4\rho^2$ as well.

**Part 2.** Set $k := 8m + 1$, $K := 8m$, $\ell := 6m$, and color each side of $K_{6, 6}$ with $\{1,\, 2m+1,\, 2m+1,\, 6m+1,\, 6m+1,\, 8m+1\}$. For any $t \in [k]$, writing $x := (t - 1)/K \in [0, 1]$, we have $f_\ell^{(K)}(|t - (1 + K c)|) = h_{3/4}(|x - c|)$ for $c \in \{0, \frac{1}{4}, \frac{3}{4}, 1\}$, so every vertex's payoff is identically
$$\sum_{c \in M} f_\ell^{(K)}(|t - c|) \;=\; 2\,\Psi_0(x)\Big|_{\rho = 3/4} \;=\; 2 \cdot \frac{4}{3} \;=\; \frac{8}{3}.$$
Hence the coloring is an exact pure Nash equilibrium with $W(c) = 2 \cdot 6 \cdot \frac{8}{3} = 32$, whereas coloring the two sides $1$ and $6m + 1$ gives $W_{\mathrm{OPT}} = 2 \cdot 36 \cdot 1 = 72$. Thus $\mathrm{PoA}(K_{6, 6}, 8m + 1, f_{6m}^{(8m)}) \ge \frac{72}{32} = \frac{9}{4}$ (and hence $= \frac{9}{4}$ by Corollary 1). Adding any $\varepsilon > 0$ preserves concavity, makes $f_\varepsilon > 0$ everywhere on $[0, K]$, preserves exact stability of the same coloring (constant shift $+6\varepsilon$ for every $t \in [k]$), and gives $W_{\mathrm{OPT}}/W(c) = \frac{72(1+\varepsilon)}{32 + 72\varepsilon} = \frac{9(1+\varepsilon)}{4 + 9\varepsilon} \to \frac{9}{4}$ as $\varepsilon \to 0^+$. $\square$
