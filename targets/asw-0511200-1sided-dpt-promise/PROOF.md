# Refutation of the $2^{-\Omega(kt)}$ 1-Sided Error Direct Product Bound Under the $\{t-1, t\}$ Promise

*(Negative resolution of Ambainis–Špalek–de Wolf, `arXiv:quant-ph/0511200v2` §1.3 Remark 2, ll. 362–368; STOC 2006 / *Algorithmica* **55**(3):421–444, 2009.)*

## Theorem

Consider $k$ independent instances $x = (x^{(1)}, \dots, x^{(k)}) \in (\{0,1\}^n)^k$ of the promise problem $P_{n, t}$: each $x^{(r)}$ is promised to have Hamming weight $|x^{(r)}| \in \{t - 1, t\}$, and the goal is to output $y \in \{0,1\}^k$ with $y_r = 1 \iff |x^{(r)}| = t$. An algorithm has *1-sided error* (Footnote 2, l. 276) if $1$-bits in its output vector are always correct (i.e., whenever $|x^{(r)}| = t - 1$, $\Pr[y_r = 1] = 0$).

**Theorem.** *For every $\alpha \in (0, 1]$, every integer $k \ge 1$, and all integers $n, t$ satisfying $1 \le t \le n/2$ and $\alpha \sqrt{tn} \ge 32$, there exists an explicit quantum query algorithm $\mathcal{A}$ such that:*
1. *$\mathcal{A}$ makes at most $\frac{\alpha}{4} k \sqrt{tn}$ phase queries (hence at most $\frac{\alpha}{2} k \sqrt{tn}$ standard bit queries, even counting full ancilla uncomputation of controlled phase queries).*
2. *$\mathcal{A}$ has exact 1-sided error on every promised input: if $|x^{(r)}| = t - 1$, then $\Pr[y_r = 1] = 0$.*
3. *On every promised input $x \in (\{0,1\}^n)^k$ with $|x^{(r)}| \in \{t - 1, t\}$ for all $r$, $\mathcal{A}$ outputs the exact correct $k$-bit vector simultaneously with probability*
   $$\sigma \ge \Bigl(\frac{128 \alpha^4}{9 \cdot 484^2 \pi^4}\Bigr)^k = 2^{-O_\alpha(k)}.$$

*In particular, since $Q_2(T_t) = \Theta(\sqrt{tn})$ for $1 \le t \le n/2$ (Beals–Buhrman–Cleve–Mosca–de Wolf 2001), for every sufficiently small constant $\alpha' > 0$ there is a 1-sided error quantum algorithm using $\le \alpha' k Q_2(T_t)$ queries with success probability $2^{-O_{\alpha'}(k)}$ — refuting the $2^{-\Omega(kt)}$ bound for every $t = \omega(1)$.*

*(Note: replacing $\theta_{t-1}$ by $\theta_t$ in the measurement vector $|v\rangle$ below yields the symmetric counterexample when $0$-bits are required to be always correct.)*

---

## Proof

It suffices to construct a single-copy algorithm $\mathcal{A}_1$ on $x \in \{0,1\}^n$ ($|x| \in \{t-1, t\}$) making at most $\frac{\alpha}{4}\sqrt{tn}$ phase queries (at most $\frac{\alpha}{2}\sqrt{tn}$ standard queries), outputting $1$ with probability $0$ when $|x| = t - 1$, and outputting $1$ with probability
$$p_1 \ge \frac{128 \alpha^4}{9 \cdot 484^2 \pi^4}$$
when $|x| = t$. Running $\mathcal{A}_1$ independently on each of the $k$ coordinates immediately yields (1)–(3) with $\sigma \ge p_1^k$.

### Step 1: The 1-Qutrit Grover-Interference Algorithm

For any $x \in \{0,1\}^n$ of Hamming weight $w = |x| \in \{0, \dots, n\}$, let $\theta_w := \arcsin\sqrt{w/n} \in [0, \pi/2]$. Let $|s\rangle := n^{-1/2} \sum_{i=1}^n |i\rangle \in \mathbb{C}^n$, let $O_x^\pm |i\rangle := (-1)^{x_i} |i\rangle$ be the phase oracle, and let $G_x := (2|s\rangle\langle s| - I_n) O_x^\pm$ be the standard Grover iterate.

Recall the exact 2-dimensional invariant subspace of $G_x$ (for $1 \le w \le n - 1$, writing $|s_1\rangle := w^{-1/2} \sum_{x_i=1} |i\rangle$ and $|s_0\rangle := (n-w)^{-1/2} \sum_{x_i=0} |i\rangle$):
$$|s\rangle = \cos\theta_w |s_0\rangle + \sin\theta_w |s_1\rangle = \frac{1}{\sqrt{2}}\bigl(e^{i\theta_w}|\psi_+(x)\rangle + e^{-i\theta_w}|\psi_-(x)\rangle\bigr),$$
where $|\psi_\pm(x)\rangle := \frac{1}{\sqrt{2}}(|s_0\rangle \mp i |s_1\rangle)$ are orthonormal eigenvectors of $G_x$ with eigenvalues $e^{\pm 2i\theta_w}$. (Verify: $O_x^\pm |s_0\rangle = |s_0\rangle$, $O_x^\pm |s_1\rangle = -|s_1\rangle$, so in the $\{|s_0\rangle, |s_1\rangle\}$ basis, $G_x = \begin{pmatrix}\cos 2\theta_w & -\sin 2\theta_w \\ \sin 2\theta_w & \cos 2\theta_w\end{pmatrix}$, sending $|s_0\rangle \mp i|s_1\rangle \mapsto e^{\pm 2i\theta_w}(|s_0\rangle \mp i|s_1\rangle)$, and $e^{\pm i\theta_w}|\psi_\pm(x)\rangle$ remain orthonormal eigenvectors with the same eigenvalues $e^{\pm 2i\theta_w}$.) At $w = 0$, $O_x^\pm = I_n$ and $G_x |s\rangle = |s\rangle = e^{\pm 2i\theta_0}|s\rangle$ ($\theta_0 = 0$), so the formula below holds identically at $w = 0$ as well.

Fix any positive integer $m \le m_0 := \lfloor \frac{\alpha}{8}\sqrt{tn} \rfloor$ (to be chosen in Step 2). Algorithm $\mathcal{A}_1$ operates on a qutrit register $\mathbb{C}^3$ and an index register $\mathbb{C}^n$:
1. Prepare the state $\frac{1}{\sqrt{3}}(|0\rangle + |1\rangle + |2\rangle) \otimes |s\rangle$ ($0$ queries).
2. Apply controlled-$G_x^m$ conditioned on the qutrit being in $\{1, 2\}$, then apply controlled-$G_x^m$ conditioned on the qutrit being in $\{2\}$. This performs $2m \le \frac{\alpha}{4}\sqrt{tn}$ controlled calls to $O_x^\pm$. *(Each controlled call to $O_x^\pm$ uses $2$ standard queries with zero residual ancilla entanglement: query $x_i$ into a clean ancilla $|0\rangle$, apply a controlled-$Z$ gate on $(\text{ctrl}, \text{anc})$, and uncompute $x_i$ back to $|0\rangle$. Total: at most $4m \le \frac{\alpha}{2}\sqrt{tn}$ standard queries.)*
   The resulting state is
   $$|\Psi(x)\rangle = \frac{1}{\sqrt{2}} |u_+(\theta_w)\rangle \bigl(e^{i\theta_w}|\psi_+(x)\rangle\bigr) + \frac{1}{\sqrt{2}} |u_-(\theta_w)\rangle \bigl(e^{-i\theta_w}|\psi_-(x)\rangle\bigr),$$
   where $|u_\pm(\theta)\rangle := \frac{1}{\sqrt{3}}(1,\; e^{\pm 2im\theta},\; e^{\pm 4im\theta})^T \in \mathbb{C}^3$ (and at $w = 0$, $|u_+(\theta_0)\rangle = |u_-(\theta_0)\rangle = \frac{1}{\sqrt{3}}(1,1,1)^T$, giving $|\Psi(x)\rangle = |u_+(0)\rangle |s\rangle$).
3. Define the fixed unit vector (depending only on $n, t, m$ — independent of $x$!):
   $$|v_{t-1}\rangle := \frac{1}{\sqrt{2 + 4\cos^2(2m\theta_{t-1})}} \begin{pmatrix} 1 \\ -2\cos(2m\theta_{t-1}) \\ 1 \end{pmatrix} \in \mathbb{R}^3.$$
   Measure the qutrit register using the projective measurement $\{|v_{t-1}\rangle\langle v_{t-1}|,\; I_3 - |v_{t-1}\rangle\langle v_{t-1}|\}$, and output $1$ iff outcome $|v_{t-1}\rangle\langle v_{t-1}|$ occurs.

### Step 2: Exact Acceptance Formula and Exact Zero False Positives

For every $\theta \in \mathbb{R}$,
$$\langle v_{t-1} | u_\pm(\theta) \rangle = \frac{1 - 2\cos(2m\theta_{t-1}) e^{\pm 2im\theta} + e^{\pm 4im\theta}}{\sqrt{3(2 + 4\cos^2(2m\theta_{t-1}))}} = \frac{2 e^{\pm 2im\theta}\bigl(\cos(2m\theta) - \cos(2m\theta_{t-1})\bigr)}{\sqrt{6 + 12\cos^2(2m\theta_{t-1})}}.$$
Since $|\psi_+(x)\rangle \perp |\psi_-(x)\rangle$ are orthonormal for $w \ge 1$ (and at $w = 0$, $\langle v_{t-1} | u_+(0)\rangle$ has the same squared modulus), the exact acceptance probability on every $x \in \{0,1\}^n$ of weight $w = |x|$ is
$$\Pr[\mathcal{A}_1(x) = 1] = \frac{2\bigl(\cos(2m\theta_w) - \cos(2m\theta_{t-1})\bigr)^2}{3 + 6\cos^2(2m\theta_{t-1})} \ge \frac{2}{9}\bigl(\cos(2m\theta_w) - \cos(2m\theta_{t-1})\bigr)^2.$$
(The inequality uses $\cos^2(\cdot) \le 1 \implies 3 + 6\cos^2(\cdot) \le 9$.)
In particular, at $w = t - 1$, $\Pr[\mathcal{A}_1(x) = 1] = 0$ **identically** (exact 1-sided error, including $t = 1$ where $w = 0$).

### Step 3: Uniform Constant Lower Bound at $w = t$

Write $\Delta_+ := \theta_t + \theta_{t-1}$ and $\Delta_- := \theta_t - \theta_{t-1}$, so that
$$|\cos(2m\theta_t) - \cos(2m\theta_{t-1})| = 2 |\sin(m\Delta_+)| \cdot |\sin(m\Delta_-)|.$$
Since $\alpha \in (0, 1]$, $1 \le t \le n/2$, and $\alpha\sqrt{tn} \ge 32$, we have:
- $m_0 = \lfloor \frac{\alpha}{8}\sqrt{tn} \rfloor \ge 4$, and $m_0 > \frac{\alpha}{8}\sqrt{tn} - 1 \ge \frac{3\alpha}{32}\sqrt{tn}$, so every integer $m \in [\lceil m_0/2 \rceil, m_0]$ satisfies
  $$\frac{\alpha}{22}\sqrt{tn} < \frac{3\alpha}{64}\sqrt{tn} \le \frac{m_0}{2} \le m \le \frac{\alpha}{8}\sqrt{tn}.$$
- Because $0 \le \sqrt{(t-1)/n} < \sqrt{t/n} \le 1/\sqrt{2}$, we have $0 < \Delta_+ < 2\theta_t \le \pi/2$.
- On $[0, 1/\sqrt{2}]$, $(\arcsin u)' = (1 - u^2)^{-1/2} \in [1, \sqrt{2}]$. By the mean value theorem,
  $$\frac{1}{2\sqrt{tn}} < \frac{1}{\sqrt{n}(\sqrt{t} + \sqrt{t-1})} = \sqrt{\frac{t}{n}} - \sqrt{\frac{t-1}{n}} \le \Delta_- \le \sqrt{2}\Bigl(\sqrt{\frac{t}{n}} - \sqrt{\frac{t-1}{n}}\Bigr) \le \frac{\sqrt{2}}{\sqrt{tn}}.$$
- Consequently, for every $m \in [\lceil m_0/2 \rceil, m_0]$, we have $0 < m\Delta_- \le \frac{\alpha\sqrt{2}}{8} < \frac{\pi}{2}$, so using $\sin u \ge \frac{2}{\pi} u$ on $[0, \pi/2]$:
  $$\sin(m\Delta_-) \ge \frac{2}{\pi} m \Delta_- > \frac{2}{\pi} \cdot \frac{\alpha}{22}\sqrt{tn} \cdot \frac{1}{2\sqrt{tn}} = \frac{\alpha}{22\pi}.$$

We choose $m \in [\lceil m_0/2 \rceil, m_0]$ in two exhaustive cases:
- **Case 1 ($m_0 \Delta_+ \le \pi/2$):** Set $m := m_0$. Then $0 < m\Delta_+ \le \pi/2$, so $\sin(m\Delta_+) \ge \frac{2}{\pi} m\Delta_+$. Since $\arcsin u \ge u$ on $[0, 1]$, we have $\Delta_+ \ge \sqrt{t/n} + \sqrt{(t-1)/n}$, hence $\Delta_+ \Delta_- \ge (\sqrt{t/n}+\sqrt{(t-1)/n})(\sqrt{t/n}-\sqrt{(t-1)/n}) = \frac{1}{n}$. Therefore
  $$|\cos(2m\theta_t) - \cos(2m\theta_{t-1})| \ge \frac{8}{\pi^2} m^2 \Delta_+ \Delta_- > \frac{8}{\pi^2} \cdot \frac{\alpha^2 tn}{484} \cdot \frac{1}{n} = \frac{8\alpha^2}{484\pi^2},$$
  giving $\Pr[\mathcal{A}_1(x) = 1] \ge \frac{2}{9}\bigl(\frac{8\alpha^2}{484\pi^2}\bigr)^2 = \frac{128 \alpha^4}{9 \cdot 484^2 \pi^4}$.

- **Case 2 ($m_0 \Delta_+ > \pi/2$):** We claim some integer $m \in [\lceil m_0/2 \rceil, m_0]$ satisfies $m\Delta_+ \in \bigcup_{j \ge 0} [j\pi + \pi/4,\; j\pi + 3\pi/4]$ (hence $|\sin(m\Delta_+)| \ge 1/\sqrt{2}$).
  - If $\lceil m_0/2 \rceil \Delta_+ \le \pi/2$: let $m$ be the largest integer in $[\lceil m_0/2\rceil, m_0]$ with $m\Delta_+ \le \pi/2$. Then $m + 1 \le m_0$ and $(m+1)\Delta_+ > \pi/2$. Since $\Delta_+ < \pi/2$, either $m\Delta_+ \ge \pi/4$ (so $m\Delta_+ \in [\pi/4, \pi/2]$) or $m\Delta_+ < \pi/4$ (so $(m+1)\Delta_+ \in (\pi/2, 3\pi/4)$). In either case, one of $m, m+1 \in [\lceil m_0/2\rceil, m_0]$ works.
  - If $\lceil m_0/2 \rceil \Delta_+ > \pi/2$: suppose for contradiction no $m \in [\lceil m_0/2\rceil, m_0]$ hits any good interval $[j\pi + \pi/4, j\pi + 3\pi/4]$. Since the step size is $\Delta_+ < \pi/2$ (strictly less than the width $\pi/2$ of every good interval), the sequence $\{m\Delta_+\}_{m=\lceil m_0/2\rceil}^{m_0}$ cannot jump over any good interval, so it must stay entirely inside a single open bad interval $(j\pi - \pi/4, j\pi + \pi/4)$ for some integer $j \ge 1$. Then $\Delta_+ > \frac{j\pi - \pi/4}{\lceil m_0/2\rceil} \ge \frac{3\pi/4}{\lceil m_0/2\rceil}$. Because $m_0 \ge 4$, we have $\frac{\lfloor m_0/2\rfloor}{\lceil m_0/2\rceil} \ge \frac{2}{3}$, so the total span is
    $$(m_0 - \lceil m_0/2\rceil)\Delta_+ = \lfloor m_0/2\rfloor \Delta_+ > \frac{2}{3} \cdot \frac{3\pi}{4} = \frac{\pi}{2},$$
    contradicting confinement to an interval of width $\pi/2$.

  Picking such an $m \in [\lceil m_0/2\rceil, m_0]$ gives
  $$|\cos(2m\theta_t) - \cos(2m\theta_{t-1})| \ge 2 \cdot \frac{1}{\sqrt{2}} \cdot \frac{\alpha}{22\pi} = \frac{\alpha\sqrt{2}}{22\pi},$$
  hence $\Pr[\mathcal{A}_1(x) = 1] \ge \frac{2}{9} \cdot \frac{2\alpha^2}{484\pi^2} = \frac{4\alpha^2}{9 \cdot 484 \pi^2} > \frac{128 \alpha^4}{9 \cdot 484^2 \pi^4}$ (since $\alpha \le 1$ and $4 \cdot 484 \pi^2 > 128$).

In both cases, $\Pr[\mathcal{A}_1(x) = 1] \ge \frac{128 \alpha^4}{9 \cdot 484^2 \pi^4}$ uniformly for all valid $(n, t, \alpha)$. This completes the proof. $\square$
