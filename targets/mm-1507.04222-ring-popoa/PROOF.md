# Proof That $\mathrm{POPoA}$ on Ring Multicast Network Design Games Gets Arbitrarily Close to $2$

We prove Conjecture 4.3 of Mamageishvili and Mihalák (`arXiv:1507.04222v1`, §4 `ring_multicast.tex` L388–390): for every $\varepsilon \in (0, 1)$, there exists a finite multicast network design game $G$ on a ring with strictly positive edge costs such that the unique global minimizer $P$ of the Rosenthal potential $\Phi$ satisfies $\mathrm{cost}(P)/\mathrm{cost}(O) > 2 - \varepsilon$, where $O$ is the (unique) social optimum. Combined with Theorem 4.1 ($\mathrm{POPoA} \le 2$), this establishes $\sup_G \mathrm{POPoA}(G) = 2$.

Throughout, $H_r := \sum_{j=1}^r \frac{1}{j}$ for integers $r \ge 1$, $H_0 := 0$, and $\gamma := \lim_{r\to\infty}(H_r - \ln r) \in (\frac{1}{2}, 1)$ is the Euler–Mascheroni constant.

---

## 1. Model and Uncrossing Lemma

Consider a ring with $n + 1$ vertices $t, s_0, s_1, \dots, s_{n-1}$ in counter-clockwise order, $n$ players (player $j$ has source $s_j$ and common target $t$), and $n + 1$ edges $e_0 = \{t, s_0\}$, $e_i = \{s_{i-1}, s_i\}$ ($1 \le i \le n - 1$), $e_n = \{s_{n-1}, t\}$ with strictly positive costs $a_0, \dots, a_n > 0$. Each player $j$ chooses either the counter-clockwise path $L_j = \{e_0, \dots, e_j\}$ or the clockwise path $R_j = \{e_{j+1}, \dots, e_n\}$. The Rosenthal potential is
$$\Phi(Q) \;=\; \sum_{i=0}^n a_i H_{n_i(Q)},$$
where $n_i(Q)$ is the number of players using edge $e_i$. For each $k \in \{0, \dots, n\}$, let $P_k$ be the profile where players $0, \dots, k-1$ choose $L_j$ and players $k, \dots, n-1$ choose $R_j$ (so $e_k$ is the unique unused edge). Then
$$\Phi(P_k) \;=\; \sum_{i=0}^{k-1} a_i H_{k - i} + \sum_{i=k+1}^n a_i H_{i - k} \;=\; \sum_{i=0}^n a_i H_{|k - i|}, \qquad \mathrm{cost}(P_k) \;=\; \sum_{i \neq k} a_i.$$

**Lemma 1 (Structure of potential minimizers).** *If $a_i > 0$ for all $i \in \{0, \dots, n\}$, then every global minimizer of $\Phi$ equals $P_k$ for some $k \in \{0, \dots, n\}$.*

*Proof.* Let $Q$ be any profile. If there exist players $i < j$ such that player $i$ chooses $R_i$ and player $j$ chooses $L_j$, form $Q'$ by switching player $i$ to $L_i$ and player $j$ to $R_j$. For every edge $e \in \{e_0, \dots, e_i\}$ the net load change is $+1 - 1 = 0$; for every $e \in \{e_{j+1}, \dots, e_n\}$ it is $-1 + 1 = 0$; and for every $e \in \{e_{i+1}, \dots, e_j\}$ (nonempty since $i < j$) it is $-1 - 1 = -2$. Since $a_e > 0$ and $H_r$ is strictly increasing in $r$, $\Phi(Q') < \Phi(Q)$. Hence in any global minimizer of $\Phi$, the set of players choosing $L_j$ is a prefix $\{0, \dots, k-1\}$ for some $k \in \{0, \dots, n\}$, i.e., $Q = P_k$. $\square$

---

## 2. The Arcsine Equilibrium Measure and Its Discrete Harmonic Potential

Let $\mu$ denote the arcsine probability measure on $[0, 1]$ with density $\frac{1}{\pi\sqrt{t(1-t)}}$ on $(0, 1)$. Substituting $t = \sin^2 u$ gives the cumulative distribution function $\mu([0, x]) = \frac{2}{\pi}\arcsin\sqrt{x}$ for $x \in [0, 1]$.

**Lemma 2 (Constant logarithmic potential).** *Define $g(x) := \int_0^1 \ln|x - t|\,d\mu(t)$. Then $g(x) = -\ln 4$ for all $x \in [0, 1]$, and $g(x) > -\ln 4$ for all $x > 1$.*

*Proof.* First observe that $J := \int_0^{\pi/2}\ln\sin u\,du = -\frac{\pi}{2}\ln 2$: indeed, by $u \mapsto \frac{\pi}{2} - u$,
$$2J = \int_0^{\pi/2}(\ln\sin u + \ln\cos u)\,du = \int_0^{\pi/2}(\ln\sin 2u - \ln 2)\,du = \frac{1}{2}\int_0^\pi\ln\sin v\,dv - \frac{\pi}{2}\ln 2 = J - \frac{\pi}{2}\ln 2,$$
so $J = -\frac{\pi}{2}\ln 2$ (the integral converges absolutely since $\ln\sin u \sim \ln u$ as $u \to 0^+$). Consequently, for every real $\alpha$, by $2\pi$-periodicity of $|\sin(\cdot/2)|$,
$$\frac{1}{2\pi}\int_0^{2\pi}\ln|1 - e^{i\theta}|\,d\theta = \frac{1}{2\pi}\int_0^{2\pi}\ln\bigl(2|\sin(\theta/2)|\bigr)\,d\theta = \ln 2 + \frac{2}{\pi}J = 0.$$
Now take any $x \in [0, 1]$ and write $x = \frac{1 - \cos\phi}{2}$ ($\phi \in [0, \pi]$). Substituting $t = \frac{1 - \cos\theta}{2}$ ($\theta \in [0, \pi]$) yields $d\mu(t) = \frac{d\theta}{\pi}$ and
$$|x - t| = \frac{|\cos\theta - \cos\phi|}{2} = \frac{1}{4}\bigl|e^{i\theta} - e^{i\phi}\bigr|\,\bigl|e^{i\theta} - e^{-i\phi}\bigr| = \frac{1}{4}\bigl|1 - e^{i(\theta - \phi)}\bigr|\,\bigl|1 - e^{i(\theta + \phi)}\bigr|.$$
By evenness of $\cos$ in $\theta$ and $2\pi$-periodicity,
$$g(x) = -\ln 4 + \frac{1}{2\pi}\int_0^{2\pi}\ln\bigl|1 - e^{i(\theta - \phi)}\bigr|\,d\theta + \frac{1}{2\pi}\int_0^{2\pi}\ln\bigl|1 - e^{i(\theta + \phi)}\bigr|\,d\theta = -\ln 4.$$
Finally, for $x > 1$, we have $x - t > 1 - t > 0$ for all $t \in (0, 1)$, so $g(x) > g(1) = -\ln 4$. $\square$

For any integer $\ell \ge 1$, set $m := 2\ell$, $M := m + 1 = 2\ell + 1 \ge 3$, partition $[0, 1]$ into intervals $I_i := \bigl[\frac{i}{M}, \frac{i+1}{M}\bigr]$ with midpoints $x_k := \frac{k + 1/2}{M}$, and define the discretized arcsine weights
$$a_i := \mu(I_i) = \frac{2}{\pi}\!\left(\arcsin\sqrt{\frac{i+1}{M}} - \arcsin\sqrt{\frac{i}{M}}\right) \qquad (i = 0, \dots, m).$$
Clearly $a_i > 0$ and $\sum_{i=0}^m a_i = 1$.

**Lemma 3 (Uniform bound on $a_i$ and discrete potential $f(k)$).** *Define $f(k) := \sum_{i=0}^m a_i H_{|k - i|}$ for $k \in \{0, \dots, m + 1\}$, and $C_M := \ln M + \gamma - \ln 4$. Then:*
1. *$a_i \le \frac{1}{\sqrt{M}}$ for all $i \in \{0, \dots, m\}$.*
2. *$\bigl|f(k) - C_M\bigr| \le \frac{10 + 2\ln M}{\sqrt{M}}$ for all $k \in \{0, \dots, m\}$.*
3. *$f(m + 1) \ge C_M - \frac{6 + 2\ln M}{\sqrt{M}}$.*

*Proof.*
*(1)* The density $\rho(t) = \frac{1}{\pi\sqrt{t(1-t)}}$ is symmetric about $t = \frac{1}{2}$ and strictly decreasing on $(0, \frac{1}{2}]$ (hence strictly increasing on $[\frac{1}{2}, 1)$). Thus for every $i \in \{0, \dots, m\}$, $\mu(I_i) \le \mu(I_0) = \frac{2}{\pi}\arcsin\frac{1}{\sqrt{M}}$. (Check: if $i \le \ell - 1$, $I_i \subseteq (0, \frac{1}{2}]$ lies to the right of $I_0$; if $i \ge \ell + 1$, apply symmetry; for the middle interval $I_\ell = [\frac{\ell}{2\ell+1}, \frac{\ell+1}{2\ell+1}]$, since $\rho(t) \le \rho(\frac{1}{2} - \frac{1}{2M}) \le \rho(\frac{1}{M})$ for all $t \in I_\ell$ — as $\frac{1}{M} \le \frac{1}{3} \le \frac{\ell}{2\ell+1}$ for all $\ell \ge 1$ — we have $\mu(I_\ell) \le \mu(I_1) \le \mu(I_0)$.) By concavity of $\sin$ on $[0, \frac{\pi}{2}]$, $\sin u \ge \frac{2}{\pi} u$, so $\arcsin v \le \frac{\pi}{2}v$ for all $v \in [0, 1]$, giving $a_i \le a_0 \le \frac{1}{\sqrt{M}}$.

*(2) & (3)* First note that for every integer $r \ge 1$, the sequence $H_r - \ln r$ strictly decreases to $\gamma$ (since $\ln(1 + \frac{1}{r}) > \frac{1}{r+1}$) while $H_r - \ln(r + 1)$ strictly increases to $\gamma$ (since $\ln(1 + \frac{1}{r}) < \frac{1}{r}$), so
$$0 \;<\; H_r - \ln r - \gamma \;<\; \ln\!\Bigl(1 + \frac{1}{r}\Bigr) \;<\; \frac{1}{r}. \tag{1}$$
For any $k \in \{0, \dots, m + 1\}$, write
$$f(k) - \bigl(\ln M + \gamma + g(x_k)\bigr) = \sum_{\substack{0 \le i \le m \\ i \neq k}} \int_{I_i} \!\left[\bigl(H_{|k-i|} - \ln|k - i| - \gamma\bigr) + \ln\frac{|k - i|}{M|x_k - t|}\right]\!d\mu(t) \;-\; \mathbf{1}_{k \le m}\!\int_{I_k}\!\bigl(\ln(M|x_k - t|) + \gamma\bigr)\,d\mu(t). \tag{2}$$
- *Off-diagonal terms ($i \neq k$):* Set $r := |k - i| \ge 1$. For every $t \in I_i$, $M|x_k - t| \in [r - \frac{1}{2}, r + \frac{1}{2}]$, so $\frac{M|x_k - t|}{r} \in [1 - \frac{1}{2r}, 1 + \frac{1}{2r}]$. Using $\ln(1 + u) \le u$ for all $u > -1$:
  $$\ln\frac{r}{M|x_k - t|} \le \ln\frac{2r}{2r - 1} = \ln\!\Bigl(1 + \frac{1}{2r - 1}\Bigr) \le \frac{1}{2r - 1} \le \frac{1}{r}, \qquad -\ln\frac{r}{M|x_k - t|} \le \ln\!\Bigl(1 + \frac{1}{2r}\Bigr) \le \frac{1}{2r} < \frac{1}{r}.$$
  Combining with (1), each bracket in (2) has absolute value at most $\frac{2}{r}$. Set $R := \lfloor\sqrt{M}\rfloor \ge 1$. For each $r \in \{1, \dots, R\}$ there are at most $2$ indices $i$ with $|k - i| = r$, each with $a_i \le \frac{1}{\sqrt{M}}$, contributing at most $\frac{4}{\sqrt{M}}H_R \le \frac{4}{\sqrt{M}}(1 + \ln R) \le \frac{4 + 2\ln M}{\sqrt{M}}$ (since $H_R \le 1 + \int_1^R \frac{du}{u} = 1 + \ln R$ and $\ln R \le \frac{1}{2}\ln M$). The remaining terms with $|k - i| > R$ satisfy $|k - i| \ge R + 1 > \sqrt{M}$ and contribute at most $\frac{2}{\sqrt{M}}\sum_{i=0}^m a_i = \frac{2}{\sqrt{M}}$. Thus the entire off-diagonal sum has absolute value at most $\frac{6 + 2\ln M}{\sqrt{M}}$.
- *Diagonal term ($i = k$, present only when $k \le m$):* On $I_k$, $M|x_k - t| \le \frac{1}{2} < 1$, so $-\ln(M|x_k - t|) > 0$. Also $\gamma a_k \le \frac{1}{\sqrt{M}}$ since $\gamma < 1$.
  - If $1 \le k \le m - 1$: on $I_k$, $\min(t, 1 - t) \ge \frac{1}{M}$ and $\max(t, 1 - t) \ge \frac{1}{2}$, so $\rho(t) \le \frac{\sqrt{2M}}{\pi}$. Putting $u = M(t - x_k) \in [-\frac{1}{2}, \frac{1}{2}]$,
    $$\int_{I_k}\bigl(-\ln(M|x_k - t|)\bigr)\,d\mu(t) \le \frac{\sqrt{2}}{\pi\sqrt{M}}\int_{-1/2}^{1/2}(-\ln|u|)\,du = \frac{\sqrt{2}(1 + \ln 2)}{\pi\sqrt{M}} < \frac{1}{\sqrt{M}}$$
    (since $1 + \ln 2 < 2$, $\sqrt{2}\cdot 2 < 3 < \pi$).
  - If $k \in \{0, m\}$: by symmetry $t \mapsto 1 - t$, assume $k = 0$. Since $M \ge 3$, every $t \in I_0 = [0, \frac{1}{M}]$ satisfies $1 - t \ge \frac{1}{2}$, so $\rho(t) \le \frac{\sqrt{2}}{\pi\sqrt{t}}$. Putting $v = Mt \in [0, 1]$,
    $$\int_{I_0}\bigl(-\ln(M|x_0 - t|)\bigr)\,d\mu(t) \le \frac{\sqrt{2}}{\pi\sqrt{M}}\int_0^1 \frac{-\ln|v - \frac{1}{2}|}{\sqrt{v}}\,dv.$$
    Split at $v = \frac{1}{4}$: on $[0, \frac{1}{4}]$, $-\ln|v - \frac{1}{2}| \le \ln 4 < 2$ and $\int_0^{1/4} v^{-1/2}\,dv = 1$, contributing $< 2$; on $[\frac{1}{4}, 1]$, $v^{-1/2} \le 2$ and $\int_{1/4}^1(-\ln|v - \frac{1}{2}|)\,dv = \int_{-1/4}^{1/2}(-\ln|u|)\,du = \frac{1}{4}(1 + \ln 4) + \frac{1}{2}(1 + \ln 2) = \frac{3}{4} + \ln 2 < 2$, contributing $< 4$. Thus the integral is $< 6$, and $\frac{6\sqrt{2}}{\pi} < 3$ (since $(6\sqrt{2})^2 = 72 < 81 < 9\pi^2$).
  In all cases $0 \le k \le m$, the diagonal term has absolute value at most $\frac{4}{\sqrt{M}}$.

Applying Lemma 2 ($g(x_k) = -\ln 4$ for $k \le m$, and $g(x_{m+1}) > -\ln 4$ since $x_{m+1} = 1 + \frac{1}{2M} > 1$) yields both (2) and (3). $\square$

---

## 3. Main Theorem ($\sup_G \mathrm{POPoA}(G) = 2$)

**Theorem 1.** *For every $\varepsilon \in (0, 1)$, there exists a finite ring multicast network design game $G$ with strictly positive edge costs $a_0, \dots, a_n > 0$ such that every potential-optimal Nash equilibrium $P$ satisfies $\mathrm{cost}(P)/\mathrm{cost}(O) > 2 - \varepsilon$.*

*Proof.* Fix $\varepsilon \in (0, 1)$. For $\ell \ge 1$ ($m = 2\ell$, $M = 2\ell + 1$), set
$$\delta_\ell := \frac{21 + 4\ln M}{\sqrt{M}} > 0.$$
Since $\frac{\ln M}{\sqrt{M}} \to 0$ as $M \to \infty$, choose $\ell \ge 2$ large enough that $\delta_\ell < \frac{1}{2}$, $\frac{1}{\sqrt{M}} < \frac{1}{4}$, and $\frac{M^{-1/2} + \delta_\ell}{1 + \delta_\ell} < \frac{\varepsilon}{2}$. Define the perturbed weights on $\{0, \dots, m\}$:
$$\tilde{a}_\ell := \frac{a_\ell + \delta_\ell}{1 + \delta_\ell}, \qquad \tilde{a}_i := \frac{a_i}{1 + \delta_\ell} \quad (i \in \{0, \dots, m\} \setminus \{\ell\}).$$
Then $\tilde{a}_i > 0$ for all $i \in \{0, \dots, m\}$, $\sum_{i=0}^m \tilde{a}_i = 1$, $\tilde{a}_\ell < \frac{\varepsilon}{2} < \frac{1}{2}$, and for $i \neq \ell$, $\tilde{a}_i \le a_i \le \frac{1}{\sqrt{M}} < \frac{1}{4}$.

Set $\tilde{f}(k) := \sum_{i=0}^m \tilde{a}_i H_{|k - i|}$. For every $k \in \{0, \dots, m + 1\} \setminus \{\ell\}$, we have $|k - \ell| \ge 1$, so $H_{|k - \ell|} \ge H_1 = 1$ (while $H_0 = 0$), and Lemma 3(2)–(3) gives $f(k) - f(\ell) \ge -\frac{16 + 4\ln M}{\sqrt{M}} > -\frac{20 + 4\ln M}{\sqrt{M}}$. Therefore:
$$\tilde{f}(k) - \tilde{f}(\ell) \;=\; \frac{\bigl(f(k) - f(\ell)\bigr) + \delta_\ell H_{|k - \ell|}}{1 + \delta_\ell} \;\ge\; \frac{-\frac{20 + 4\ln M}{\sqrt{M}} + \delta_\ell}{1 + \delta_\ell} \;=\; \frac{1}{(1 + \delta_\ell)\sqrt{M}} \;>\; 0. \tag{3}$$
Define $\eta := \frac{1}{2(1 + \delta_\ell)\sqrt{M}} > 0$ and $c := \tilde{f}(\ell) + \eta > 0$.

Now choose an integer $n > 2(m + 1)$ sufficiently large that
$$H_n > 4c, \qquad \frac{c}{H_n} < \frac{\varepsilon}{4}, \qquad \text{and} \qquad \frac{2(m + 1)}{n} < \frac{\eta}{2}. \tag{4}$$
Set $\tau := \frac{\eta}{10 n^2 H_n} > 0$, and define the strictly positive edge costs of the $(n + 1)$-edge ring $G$:
$$a_i := \tilde{a}_i \quad (0 \le i \le m), \qquad a_i := \tau \quad (m + 1 \le i \le n - 1), \qquad a_n := \frac{H_n - c}{H_n} = 1 - \frac{c}{H_n}.$$
Notice $\tau < \frac{\eta}{10 H_n} < \frac{1}{2} < \frac{3}{4} < a_n$ (using $\eta < \frac{1}{2}$ and $H_n > 4c$), and $\tilde{a}_i < \frac{1}{2} < \frac{3}{4} < a_n$ for all $i \le m$. Thus $a_n$ is the strictly largest edge cost, so $O := P_n$ is the **unique** social optimum, with cost
$$\mathrm{cost}(O) = \sum_{i=0}^{n-1} a_i = 1 + (n - m - 1)\tau < 1 + \frac{\eta}{10 n H_n} < 1 + \frac{\varepsilon}{8}. \tag{5}$$
(Here $\frac{\eta}{10 n H_n} < \frac{\varepsilon}{8}$ follows from $\frac{\eta}{1 + \delta_\ell} \le \frac{1}{2}\cdot\frac{\varepsilon}{2}$ and $n H_n > 1$.)

By Lemma 1, every global minimizer of $\Phi$ is $P_k$ for some $k \in \{0, \dots, n\}$. The contribution of the $\tau$-edges to $\Phi(P_k)$ lies in $\bigl[0,\, (n - m - 1)\tau H_n\bigr] \subseteq \bigl[0, \frac{\eta}{10}\bigr]$ for every $k \in \{0, \dots, n\}$. Write $\Psi(k) := \sum_{i=0}^m \tilde{a}_i H_{|k - i|} + a_n H_{n - k}$, so $\Psi(k) \le \Phi(P_k) \le \Psi(k) + \frac{\eta}{10}$. We compare $\Phi(P_k) - H_n$ against $k = \ell$:

1. **For $k \in \{0, \dots, m + 1\}$:** Since $a_n H_{n-k} - H_n = -c - a_n(H_n - H_{n-k})$ and $0 \le H_n - H_{n-k} = \sum_{j=n-k+1}^n \frac{1}{j} \le \frac{k}{n - k} \le \frac{2(m+1)}{n} < \frac{\eta}{2}$ (using $n > 2(m+1)$ and (4)):
   - At $k = \ell$: $\Phi(P_\ell) - H_n \le \tilde{f}(\ell) - c + \frac{\eta}{10} = -\frac{9\eta}{10}$.
   - At $k \in \{0, \dots, m + 1\} \setminus \{\ell\}$: by (3), $\tilde{f}(k) - c = (\tilde{f}(k) - \tilde{f}(\ell)) - \eta \ge \eta$, so $\Phi(P_k) - H_n \ge \Psi(k) - H_n \ge \eta - a_n \cdot \frac{\eta}{2} > \frac{\eta}{2} > -\frac{9\eta}{10}$.
2. **For $k \in \{m + 2, \dots, n - 1\}$:** For every $k \in \{m + 2, \dots, n - 2\}$, the discrete second difference of $\Psi$ is
   $$\Psi(k + 1) - 2\Psi(k) + \Psi(k - 1) = \sum_{i=0}^m \tilde{a}_i\!\left(\frac{1}{k+1-i} - \frac{1}{k-i}\right) + a_n\!\left(\frac{1}{n-k+1} - \frac{1}{n-k}\right) < 0$$
   Since $h(r + 1) - 2h(r) + h(r - 1) = \frac{1}{r+1} - \frac{1}{r} < 0$ for all $r \ge 1$ (applied to $r = k - i \ge 2$ and to $r = n - k \ge 2$), $\Psi(k)$ is strictly discrete-concave on $\{m + 1, \dots, n - 1\}$, so its minimum on $\{m + 1, \dots, n - 1\}$ occurs at an endpoint:
   - At $k = m + 1$: $\Psi(m + 1) - H_n > \frac{\eta}{2} > 0$ (by case 1).
   - At $k = n - 1$: $\Psi(n - 1) - H_n = \sum_{i=0}^m \tilde{a}_i (H_{n-1-i} - H_n) + a_n H_1 \ge -\frac{2(m+1)}{n} + \frac{3}{4} > -\frac{\eta}{2} + \frac{3}{4} > \frac{1}{2} > 0$ (since $\eta < \frac{1}{2}$ and $n - 1 - i \ge n - (m+1) > \frac{n}{2}$).
   Thus $\Phi(P_k) - H_n \ge \Psi(k) - H_n > 0 > -\frac{9\eta}{10} \ge \Phi(P_\ell) - H_n$ for all $k \in \{m + 2, \dots, n - 1\}$.
3. **For $k = n$:** $\Phi(P_n) - H_n \ge \Psi(n) - H_n = \sum_{i=0}^m \tilde{a}_i (H_{n-i} - H_n) \ge -\frac{2m}{n} > -\frac{\eta}{2} > -\frac{9\eta}{10} \ge \Phi(P_\ell) - H_n$.

Hence $P_\ell$ is the **unique** global minimizer of $\Phi$ on $G$ (and therefore the unique potential-optimal Nash equilibrium). Finally, by (4), (5), and $\tilde{a}_\ell < \frac{\varepsilon}{2}$,
$$\mathrm{POPoA}(G) = \frac{\mathrm{cost}(P_\ell)}{\mathrm{cost}(O)} = 1 + \frac{a_n - \tilde{a}_\ell}{\mathrm{cost}(O)} = 1 + \frac{1 - \frac{c}{H_n} - \tilde{a}_\ell}{\mathrm{cost}(O)} > 1 + \frac{1 - \frac{3\varepsilon}{4}}{1 + \frac{\varepsilon}{8}} > 2 - \varepsilon,$$
since $(1 - \varepsilon)(1 + \frac{\varepsilon}{8}) = 1 - \frac{7\varepsilon}{8} - \frac{\varepsilon^2}{8} < 1 - \frac{3\varepsilon}{4}$. $\square$
