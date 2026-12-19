# Proof: $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$

**Resolves:** The third of the four explicitly listed open separations in Tomoyuki Yamakami, *"The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata"*, `arXiv:1007.3021v1` (*IJFCS* **21**(6):941–962, 2010, `doi:10.1142/s0129054110007659`), **Section 7 (*Brief Discussion*, `Yamakami-advice-posting.tex` lines 1182–1184)** (16.4 years old):

> **Theorem.** Let $\mathrm{Equal} := \{x \in \{0, 1\}^* : \#_1(x) = \#_0(x)\}$. Then $\mathrm{Equal} \in \mathrm{1\text{-}C_=LIN} \setminus \mathrm{REG/Rn}$. Consequently,
> $$\mathrm{1\text{-}C_=LIN} \nsubseteq \mathrm{REG/Rn} \qquad \text{and hence} \qquad \mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}.$$

*(The lower bound is completely self-contained, using only the Pigeonhole Principle, the triangle inequality, Jordan's inequality, Bernoulli's inequality, and Cauchy's integral formula on top of `arXiv:1007.3021v1` Lemma `\ref{minmax-average}`. Note: Report `#496` already settled `1-PLIN/lin ⊈ REG/Rn` and `CFL/n ⊈ 1-C_=LIN/lin`; this target leaves `REG/Rn ⊈ 1-PLIN/lin` and `1-PLIN/lin ⊈ CFL/Rn` open.)*

---

## 1. Upper Bound: $\mathrm{Equal} \in \mathrm{1\text{-}C_=LIN} \subseteq \mathrm{1\text{-}C_=LIN/lin}$

By `arXiv:1007.3021v1` §2 (L441–463) and Lemma `\ref{1C=LIN/lin-character}` (L648–651, citing `TYL04`), a language $A$ lies in $\mathrm{1\text{-}C_=LIN}$ if there exists a rational 1PFA $M$ (with endmarkers $\cent, \dollar$) such that for every input $x$, $p_{\mathrm{acc}}(x) = \frac{1}{2} \iff x \in A$.

Use the explicit $6$-state rational 1PFA over $\{0, 1\}$ with state set $Q = \{q_+, q_-, q_c, q_{\mathrm{sink}}, q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, start state $q_c$, accepting set $F = \{q_{\mathrm{acc}}\}$, and transition probabilities in $\{0, \frac{1}{2}, 1\}$:
- On $\cent$: identity on all states.
- On $0$: $q_+ \mapsto \frac{1}{2}q_+ + \frac{1}{2}q_{\mathrm{sink}}$; $q_- \mapsto \frac{1}{2}q_- + \frac{1}{2}q_{\mathrm{sink}}$; $q_c \mapsto \frac{1}{2}q_- + \frac{1}{2}q_c$; $q_{\mathrm{sink}}, q_{\mathrm{acc}}, q_{\mathrm{rej}}$ stay put.
- On $1$: $q_+ \mapsto \frac{1}{2}q_+ + \frac{1}{2}q_{\mathrm{sink}}$; $q_- \mapsto \frac{1}{2}q_- + \frac{1}{2}q_{\mathrm{sink}}$; $q_c \mapsto \frac{1}{2}q_+ + \frac{1}{2}q_c$; $q_{\mathrm{sink}}, q_{\mathrm{acc}}, q_{\mathrm{rej}}$ stay put.
- On $\dollar$: $q_+ \mapsto q_{\mathrm{acc}}$; $q_- \mapsto q_{\mathrm{rej}}$; $q_c, q_{\mathrm{sink}} \mapsto \frac{1}{2}q_{\mathrm{acc}} + \frac{1}{2}q_{\mathrm{rej}}$; $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ stay put.

Every row sums to $1$. By induction on $|x|$ (identical to Report `#496` Step 1.1), after reading $\cent x$ we have $p_c(x) = 2^{-|x|}$ and $p_+(x) - p_-(x) = 2^{-|x|}(\#_1(x) - \#_0(x))$, so since $p_+ + p_- + p_c + p_{\mathrm{sink}} = 1$, reading $\dollar$ yields
$$p_{\mathrm{acc}}(x) = p_+(x) + \frac{1}{2}\big(1 - p_+(x) - p_-(x)\big) = \frac{1}{2} + \frac{\#_1(x) - \#_0(x)}{2^{|x|+1}}.$$
Hence $p_{\mathrm{acc}}(x) = \frac{1}{2} \iff \#_1(x) = \#_0(x) \iff x \in \mathrm{Equal}$. (Even for the direct $\mathrm{1\text{-}C_=LIN}$ definition with fixed rational threshold $\frac{1}{2}$, this holds identically, including $x = \lambda$ where $p_{\mathrm{acc}}(\lambda) = \frac{1}{2}$.) Therefore $\mathrm{Equal} \in \mathrm{1\text{-}C_=LIN} \subseteq \mathrm{1\text{-}C_=LIN/lin}$.

---

## 2. Main Lemma: Fourier Contraction of Width-$w$ ROBPs

For any positive integers $w, n$ and any deterministic layered read-once branching program (ROBP) $B : \{0, 1\}^n \to \{0, 1\}$ of width $w$ — specified by a start state $q_{\mathrm{start}} \in [w]$, transition functions $f_j : [w] \times \{0, 1\} \to [w]$ for $j = 1, \dots, n$, and accepting set $F' \subseteq [w]$ — define its **weight-Fourier transform** at $\theta \in \mathbb{R}$ by
$$\Phi_B(\theta) := \frac{1}{2^n} \sum_{x \in \{0, 1\}^n} B(x) e^{i \theta \#_1(x)}.$$
Put $L := \mathrm{lcm}(1, 2, \dots, w)$, and define the distance to the lattice $\frac{2\pi}{L}\mathbb{Z}$ by
$$\mathrm{dist}\!\left(\theta, \tfrac{2\pi}{L}\mathbb{Z}\right) := \min_{k \in \mathbb{Z}} \left|\theta - \frac{2\pi k}{L}\right|.$$

> **Lemma (Pigeonhole Fourier Contraction).** For every integer $w \ge 1$, every integer $n \ge 2w$, every width-$w$ length-$n$ ROBP $B : \{0, 1\}^n \to \{0, 1\}$, every $\eta \in (0, \pi / L]$, and every $\theta \in \mathbb{R}$ satisfying $\mathrm{dist}(\theta, \frac{2\pi}{L}\mathbb{Z}) \ge \eta$,
> $$|\Phi_B(\theta)| \le \exp\!\left(-\frac{n \eta^2}{2^{w+1} w \pi^2}\right).$$

**Proof.** For each layer $j \in \{1, \dots, n\}$, define the $w \times w$ complex matrix $M_j(\theta)$ by
$$\big(M_j(\theta)\big)_{u, v} := \frac{1}{2}\Big(\mathbf{1}[f_j(u, 0) = v] + e^{i\theta} \mathbf{1}[f_j(u, 1) = v]\Big) \qquad (u, v \in [w]).$$
Expanding the matrix product shows that $\Phi_B(\theta) = e_{q_{\mathrm{start}}}^T M_1(\theta) \cdots M_n(\theta) \mathbf{1}_{F'}$, where $e_{q_{\mathrm{start}}}, \mathbf{1}_{F'} \in \{0, 1\}^w$ are the indicator vectors of $\{q_{\mathrm{start}}\}$ and $F'$.

Use the induced $\ell_\infty$ operator norm $\|A\|_{\infty} := \max_{a \in [w]} \sum_{u \in [w]} |A_{a, u}|$. It is submultiplicative: for any $A, C \in \mathbb{C}^{w \times w}$ and any $a \in [w]$,
$$\sum_{v \in [w]} \left|\sum_{u \in [w]} A_{a, u} C_{u, v}\right| \le \sum_{u \in [w]} |A_{a, u}| \sum_{v \in [w]} |C_{u, v}| \le \|A\|_{\infty} \|C\|_{\infty}.$$
Also $|\Phi_B(\theta)| = |\sum_{u \in F'} (M_1(\theta) \cdots M_n(\theta))_{q_{\mathrm{start}}, u}| \le \|M_1(\theta) \cdots M_n(\theta)\|_{\infty}$, and every single layer satisfies $\|M_j(\theta)\|_{\infty} \le 1$ (since each row is a sum of two entries of magnitude $\frac{1}{2}$, possibly landing in the same column where $|\frac{1 + e^{i\theta}}{2}| \le 1$).

Now fix any contiguous block of $w$ layers $r + 1, \dots, r + w$ (with $0 \le r \le n - w$), and set $T := M_{r+1}(\theta) \cdots M_{r+w}(\theta)$. For any $a, u \in [w]$, let $S_{a, u} \subseteq \{0, 1\}^w$ be the set of strings $y \in \{0, 1\}^w$ that carry state $a$ (after layer $r$) to state $u$ (after layer $r + w$) under $f_{r+1}, \dots, f_{r+w}$. Then $\{S_{a, u}\}_{u \in [w]}$ partitions $\{0, 1\}^w$ and
$$T_{a, u} = \frac{1}{2^w} \sum_{y \in S_{a, u}} e^{i \theta \#_1(y)}.$$

Fix any row $a \in [w]$. Consider the $w + 1$ distinct strings $y^{(s)} := 1^s 0^{w-s} \in \{0, 1\}^w$ ($s = 0, 1, \dots, w$), noting $\#_1(y^{(s)}) = s$. Since they map into the $w$-element set $[w]$, by the **Pigeonhole Principle** there exist $0 \le s_1 < s_2 \le w$ and a state $b \in [w]$ such that $y^{(s_1)}, y^{(s_2)} \in S_{a, b}$. Set $d := s_2 - s_1 \in \{1, 2, \dots, w\}$. Then
$$|e^{i s_1 \theta} + e^{i s_2 \theta}| = |e^{i s_1 \theta}(1 + e^{i d \theta})| = |e^{-i d\theta / 2} + e^{i d\theta / 2}| = 2 \left|\cos\!\left(\frac{d\theta}{2}\right)\right|.$$
Applying the triangle inequality to $T_{a, b}$ (isolating $y^{(s_1)}, y^{(s_2)}$) and to $T_{a, u}$ ($u \neq b$), and using $\sum_{u \in [w]} |S_{a, u}| = 2^w$, we obtain:
$$\sum_{u \in [w]} |T_{a, u}| \le \frac{1}{2^w}\!\left(2\left|\cos\!\left(\frac{d\theta}{2}\right)\right| + (|S_{a, b}| - 2) + \sum_{u \neq b} |S_{a, u}|\right) = 1 - \frac{1 - |\cos(d\theta / 2)|}{2^{w-1}}.$$

Because $d \in \{1, \dots, w\}$ divides $L = \mathrm{lcm}(1, \dots, w)$, for every integer $k \in \mathbb{Z}$ we have $k L / d \in \mathbb{Z}$, and therefore
$$\left|\frac{d\theta}{2} - k\pi\right| = \frac{d}{2} \left|\theta - \frac{2\pi (kL/d)}{L}\right| \ge \frac{d\eta}{2} \ge \frac{\eta}{2}.$$
Pick $k \in \mathbb{Z}$ such that $\phi := \frac{d\theta}{2} - k\pi \in [-\frac{\pi}{2}, \frac{\pi}{2}]$; then $\frac{\eta}{2} \le |\phi| \le \frac{\pi}{2}$. Using $\cos$ decreasing on $[0, \frac{\pi}{2}]$ and Jordan's inequality $\sin t \ge \frac{2}{\pi} t$ on $[0, \frac{\pi}{2}]$ (at $t = \frac{\eta}{4} \in (0, \frac{\pi}{4}]$):
$$1 - \left|\cos\!\left(\frac{d\theta}{2}\right)\right| = 1 - \cos(|\phi|) \ge 1 - \cos\!\left(\frac{\eta}{2}\right) = 2\sin^2\!\left(\frac{\eta}{4}\right) \ge 2\left(\frac{\eta}{2\pi}\right)^2 = \frac{\eta^2}{2\pi^2}.$$

Substituting yields, for every row $a \in [w]$,
$$\sum_{u \in [w]} |T_{a, u}| \le 1 - \frac{\eta^2}{2^w \pi^2} \le \exp\!\left(-\frac{\eta^2}{2^w \pi^2}\right),$$
so $\|T\|_{\infty} \le \exp(-\frac{\eta^2}{2^w \pi^2})$.

Partition $\{1, \dots, n\}$ into $\lfloor n / w \rfloor$ contiguous blocks of length $w$ and $n - w \lfloor n / w \rfloor$ leftover single layers (each with $\|\cdot\|_{\infty} \le 1$). Since $n \ge 2w$ implies $\lfloor n / w \rfloor > \frac{n}{w} - 1 \ge \frac{n}{2w}$, submultiplicativity gives
$$|\Phi_B(\theta)| \le \exp\!\left(-\frac{\lfloor n / w \rfloor \, \eta^2}{2^w \pi^2}\right) \le \exp\!\left(-\frac{n \eta^2}{2^{w+1} w \pi^2}\right). \qquad \square$$

---

## 3. Lower Bound: $\mathrm{Equal} \notin \mathrm{REG/Rn}$

Assume for contradiction that $\mathrm{Equal} \in \mathrm{REG/Rn}$. By Yamakami's Yao-minimax lemma (`arXiv:1007.3021v1`, Lemma `\ref{minmax-average}`, L1097–1105), there exist a 1DFA $M = (Q, \{0, 1\} \times \Gamma, \delta, q_0, F)$ (with endmarkers $\cent, \dollar$), an advice alphabet $\Gamma$, and an error bound $\varepsilon \in [0, 1/2)$ such that for every probability ensemble $\{\mu_n\}_{n \in \mathbb{N}}$ over $\{0, 1\}^*$, there exists a length-preserving advice function $h : \mathbb{N} \to \Gamma^*$ ($|h(n)| = n$) satisfying
$$\Pr_{x \sim \mu_n}\!\left[M\!\left(\left[\begin{smallmatrix} x \\ h(n) \end{smallmatrix}\right]\right) = \mathrm{Equal}(x)\right] \ge 1 - \varepsilon \qquad \text{for all } n \in \mathbb{N}.$$

Set $w := |Q| \ge 1$ and $L := \mathrm{lcm}(1, \dots, w) \ge 1$. For every even $n = 2m$, let $H_k := \{x \in \{0, 1\}^n : \#_1(x) = k\}$ denote the $k$-th Hamming slice (of size $\binom{n}{k}$). Define the ensemble $\{\mu_n\}_{n \in \mathbb{N}}$ by setting, for every even $n = 2m > 2L$,
$$\mu_n := \frac{1}{2} \mathrm{Unif}(H_m) + \frac{1}{2} \mathrm{Unif}(H_{m+L})$$
(and setting $\mu_n$ arbitrarily for odd $n$ and for $n \le 2L$).

Fix any sufficiently large even $n = 2m$ such that $m > L$, $n \ge 2w$, and $\eta_n := \frac{\log_2 n}{\sqrt{n}} < \frac{\pi}{L}$ (note $\eta_n \to 0$ as $n \to \infty$, so this holds for all sufficiently large even $n$). Fixing the advice string $y := h(n) \in \Gamma^n$, the function $B_n(x) := M(\left[\begin{smallmatrix} x \\ y \end{smallmatrix}\right])$ on $\{0, 1\}^n$ is computed by a width-$w$, length-$n$ ROBP (with $q_{\mathrm{start}} := \delta(q_0, \cent)$, $f_j(q, b) := \delta(q, \left[\begin{smallmatrix} b \\ y_j \end{smallmatrix}\right])$, and $F' := \{q \in Q : \delta(q, \dollar) \in F\}$).

Put $p_k := \mathbb{E}_{x \sim \mathrm{Unif}(H_k)}[B_n(x)] \in [0, 1]$. Because $\mathrm{Equal}(x) = 1$ for all $x \in H_m$ and $\mathrm{Equal}(x) = 0$ for all $x \in H_{m+L}$, Lemma `\ref{minmax-average}` gives
$$\frac{1}{2}(1 - p_m) + \frac{1}{2} p_{m+L} = \Pr_{x \sim \mu_n}[B_n(x) \neq \mathrm{Equal}(x)] \le \varepsilon,$$
hence
$$p_m - p_{m+L} \ge 1 - 2\varepsilon > 0. \tag{1}$$

On the other hand, we show $\lim_{m \to \infty} |p_m - p_{m+L}| = 0$ by Fourier inversion. Using $\frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i(j - k)\theta} \, d\theta = \mathbf{1}[j = k]$, we have for every $k \in \{0, \dots, n\}$:
$$\binom{n}{k} p_k = \sum_{x \in \{0, 1\}^n} B_n(x) \frac{1}{2\pi} \int_{-\pi}^{\pi} e^{i(\#_1(x) - k)\theta} \, d\theta = \frac{2^n}{2\pi} \int_{-\pi}^{\pi} e^{-i k \theta} \Phi_{B_n}(\theta) \, d\theta.$$
Subtracting $k = m + L$ from $k = m$ and dividing by $\binom{n}{m}$ yields
$$\left|p_m - \frac{\binom{n}{m+L}}{\binom{n}{m}} p_{m+L}\right| \le \frac{2^n}{\binom{n}{m}} \cdot \frac{1}{2\pi} \int_{-\pi}^{\pi} \big|1 - e^{-i L \theta}\big| \, |\Phi_{B_n}(\theta)| \, d\theta. \tag{2}$$

We bound the central binomial factor and the ratio $\binom{n}{m+L}/\binom{n}{m}$ elementarily:
- **Central binomial lower bound:** For every integer $m \ge 1$, $\binom{2m}{m} \ge \frac{4^m}{2\sqrt{m}}$ by induction: at $m = 1$, $\binom{2}{1} = 2 = \frac{4}{2\sqrt{1}}$; for $m \to m + 1$,
  $$\frac{\binom{2m+2}{m+1}/4^{m+1}}{\binom{2m}{m}/4^m} = \frac{2m + 1}{2m + 2} > \sqrt{\frac{m}{m + 1}},$$
  since $(2m + 1)^2(m + 1) = 4m^3 + 8m^2 + 5m + 1 > 4m^3 + 8m^2 + 4m = 4m(m + 1)^2$. Thus $\frac{2^n}{\binom{n}{m}} \le 2\sqrt{m} = \sqrt{2n}$.
- **Slice-size ratio:** Since $m > L$,
  $$1 \ge \frac{\binom{2m}{m+L}}{\binom{2m}{m}} = \prod_{j=1}^L \frac{m - j + 1}{m + j} \ge \left(\frac{m - L + 1}{m + L}\right)^L > \left(1 - \frac{2L}{m + L}\right)^L \ge 1 - \frac{2L^2}{m + L} > 1 - \frac{4L^2}{n},$$
  where the penultimate step is Bernoulli's inequality (applicable since $0 < \frac{2L}{m+L} < 1$). Because $p_{m+L} \in [0, 1]$,
  $$p_m - p_{m+L} \le \left|p_m - \frac{\binom{n}{m+L}}{\binom{n}{m}} p_{m+L}\right| + \frac{4L^2}{n}. \tag{3}$$

Now partition $[-\pi, \pi]$ into the **major arcs** $\mathcal{M} := \{\theta \in [-\pi, \pi] : \mathrm{dist}(\theta, \frac{2\pi}{L}\mathbb{Z}) < \eta_n\}$ and the **minor arcs** $\mathfrak{m} := [-\pi, \pi] \setminus \mathcal{M}$.
- **Major arcs $\mathcal{M}$:** Writing $\theta_r := \frac{2\pi r}{L}$ ($r = 0, 1, \dots, L - 1$) and $\mathrm{dist}_{2\pi}(\alpha, \beta) := \min_{k \in \mathbb{Z}} |\alpha - \beta - 2\pi k|$, note that $\mathrm{dist}(\theta, \frac{2\pi}{L}\mathbb{Z}) = \min_{0 \le r < L} \mathrm{dist}_{2\pi}(\theta, \theta_r)$. Since $\eta_n < \frac{\pi}{L}$, the sets $I_r := \{\theta \in [-\pi, \pi] : \mathrm{dist}_{2\pi}(\theta, \theta_r) < \eta_n\}$ are pairwise disjoint, each has Lebesgue measure $2\eta_n$, and on $I_r$ (choosing $k \in \mathbb{Z}$ with $|\theta - \theta_r - 2\pi k| = \mathrm{dist}_{2\pi}(\theta, \theta_r) < \eta_n$) we have
  $$|1 - e^{-iL\theta}| = |1 - e^{-iL(\theta - \theta_r - 2\pi k)}| = 2\left|\sin\!\left(\frac{L}{2}(\theta - \theta_r - 2\pi k)\right)\right| \le L \cdot \mathrm{dist}_{2\pi}(\theta, \theta_r) < L\eta_n.$$
  Since $|\Phi_{B_n}(\theta)| \le 1$ everywhere (as $|B_n(x) e^{i\theta\#_1(x)}| \le 1$),
  $$\frac{1}{2\pi} \int_{\mathcal{M}} |1 - e^{-iL\theta}| \, |\Phi_{B_n}(\theta)| \, d\theta \le \frac{1}{2\pi} \cdot L \cdot (2\eta_n) \cdot (L\eta_n) = \frac{L^2 \eta_n^2}{\pi} = \frac{L^2 (\log_2 n)^2}{\pi n}.$$
- **Minor arcs $\mathfrak{m}$:** Every $\theta \in \mathfrak{m}$ satisfies $\mathrm{dist}(\theta, \frac{2\pi}{L}\mathbb{Z}) \ge \eta_n$. Applying the Pigeonhole Fourier Contraction Lemma (with $\eta_n = \frac{\log_2 n}{\sqrt{n}}$, so $n \eta_n^2 = (\log_2 n)^2$), together with $|1 - e^{-iL\theta}| \le 2$ and $\mathrm{meas}(\mathfrak{m}) \le 2\pi$, gives
  $$\frac{1}{2\pi} \int_{\mathfrak{m}} |1 - e^{-iL\theta}| \, |\Phi_{B_n}(\theta)| \, d\theta \le 2 \exp\!\left(-\frac{(\log_2 n)^2}{2^{w+1} w \pi^2}\right).$$

Combining (2), (3), $\frac{2^n}{\binom{n}{m}} \le \sqrt{2n}$, and the major/minor arc bounds yields
$$p_m - p_{m+L} \le \frac{\sqrt{2}\, L^2 (\log_2 n)^2}{\pi \sqrt{n}} + 2\sqrt{2n} \exp\!\left(-\frac{(\log_2 n)^2}{2^{w+1} w \pi^2}\right) + \frac{4L^2}{n}.$$
Because $w$ and $L = \mathrm{lcm}(1, \dots, w)$ are fixed constants independent of $n$:
- $\frac{\sqrt{2}\, L^2 (\log_2 n)^2}{\pi \sqrt{n}} \to 0$ and $\frac{4L^2}{n} \to 0$;
- $\ln\!\big(2\sqrt{2n} \exp(-c_w (\log_2 n)^2)\big) = \frac{3}{2}\ln 2 + \frac{1}{2}\ln n - c_w (\log_2 n)^2 \to -\infty$ (where $c_w := \frac{1}{2^{w+1} w \pi^2} > 0$), so the second term also tends to $0$.

Thus $\limsup_{m \to \infty} (p_m - p_{m+L}) \le 0$, contradicting (1) ($p_m - p_{m+L} \ge 1 - 2\varepsilon > 0$)!

Therefore $\mathrm{Equal} \notin \mathrm{REG/Rn}$. Together with Section 1 ($\mathrm{Equal} \in \mathrm{1\text{-}C_=LIN}$), this proves **$\mathrm{1\text{-}C_=LIN} \nsubseteq \mathrm{REG/Rn}$** and **$\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$**. $\blacksquare$
