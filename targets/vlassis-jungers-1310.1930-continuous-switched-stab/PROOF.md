# Proof of Vlassis–Jungers (2013/2014) Conjecture 1

We prove both assertions of the Conjecture in Section 4 (`\label{sec-scs}`, L329–331) of Nikos Vlassis and Raphaël M. Jungers, *"Polytopic uncertainty for linear systems: New and old complexity results"*, `arXiv:1310.1930v2` (*Systems & Control Letters* **67**, 2014, 9–13, `doi:10.1016/j.sysconle.2014.02.001`), thereby filling the sole remaining open entry (`Continuous-time / Stabilizability / Switched`) in `Table \ref{table-recap}`.

---

## 1. Setup and Main Theorem

Let $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ be an undirected simple graph on $n \ge 2$ vertices $\mathcal{V} = \{1, \dots, n\}$ with symmetric $0$-$1$ adjacency matrix $C \in \{0, 1\}^{n \times n}$ ($C_{ii} = 0$, columns $c_i$), and let $j$ be an integer with $2 \le j \le n$. Put
$$a := \frac{1}{j - 1} \in (0, 1].$$
Let $e_i \in \mathbb{R}^n$ be the $i$-th standard basis vector and $\mathbf{1}_n = (1, \dots, 1)^\top \in \mathbb{R}^n$. Following `Corollary \ref{cor-fcstabilizability}` (`eq-fcstabilizability`), define the $n$ rational Metzler matrices of size $(n+1) \times (n+1)$:
$$A_i := \begin{bmatrix} -I_n & e_i + c_i \\ e_i^\top & -a \end{bmatrix}, \qquad i = 1, \dots, n,$$
and let $P := \mathrm{conv}\{A_1, \dots, A_n\} = \{B_\pi : \pi \in \Delta_n\}$, where $\Delta_n := \{\pi \in \mathbb{R}_{\ge 0}^n : \mathbf{1}_n^\top \pi = 1\}$ and
$$B_\pi := \sum_{i=1}^n \pi_i A_i = \begin{bmatrix} -I_n & (I_n + C)\pi \\ \pi^\top & -a \end{bmatrix}.$$
Write the state as $x(t) = \begin{bmatrix} u(t) \\ z(t) \end{bmatrix} \in \mathbb{R}^n \times \mathbb{R}$, so the continuous-time switched system $\dot x(t) = B_{\pi(t)} x(t)$ reads
$$\dot u(t) = -u(t) + (I_n + C)\pi(t)\, z(t), \qquad \dot z(t) = \pi(t)^\top u(t) - a\, z(t). \tag{1}$$

Let $\alpha(\mathcal{G})$ denote the independence number of $\mathcal{G}$ (maximum cardinality of a subset $S \subseteq \mathcal{V}$ with $C_{kl} = 0$ for all $k, l \in S$).

**Theorem 1.** For every simple undirected graph $\mathcal{G}$ on $n \ge 2$ vertices and every integer $2 \le j \le n$, the following statements are equivalent:
1. $\alpha(\mathcal{G}) \ge j$.
2. The polytope $P$ is **fixed-uncertainty stabilizable**: there exists $A \in P$ that is Hurwitz (all eigenvalues have strictly negative real part), so $x(t) = e^{tA} x(0) \to 0$ as $t \to \infty$ for all $x(0) \in \mathbb{R}^{n+1}$.
3. The polytope $P$ is **switched-uncertainty stabilizable by a vertex-only periodic switching signal**: there exist a nonempty sequence of vertices $i_1, \dots, i_k \in \{1, \dots, n\}$ and a dwell time $\delta > 0$ such that the $k\delta$-periodic piecewise-constant signal cycling through $A_{i_1}, \dots, A_{i_k}$ (each held for duration $\delta$) drives $x(t) \to 0$ exponentially as $t \to \infty$ for all $x(0) \in \mathbb{R}^{n+1}$.
4. The polytope $P$ is **switched-uncertainty stabilizable**: there exists a Lebesgue-measurable switching signal $\sigma : \mathbb{R}_+ \to P$ such that the unique locally absolutely continuous (Carathéodory) solution of $\dot x(t) = \sigma(t) x(t)$ converges to $0$ as $t \to \infty$ for all $x(0) \in \mathbb{R}^{n+1}$.
5. For the single initial state $x(0) = e_{n+1} = (0, \dots, 0, 1)^\top$, there exists a locally absolutely continuous solution $x : [0, \infty) \to \mathbb{R}^{n+1}$ of the differential inclusion $\dot x(t) \in P x(t)$ (a.e. $t \ge 0$) with $\liminf_{t \to \infty} \|x(t)\|_1 = 0$.

*(Remark on equivalence of models: Condition (5) fails whenever $\alpha(\mathcal{G}) \le j - 1$, ruling out convergence to $0$ under every Lebesgue-measurable open-loop signal $\sigma : \mathbb{R}_+ \to P$, every piecewise-constant/vertex-only signal, every Carathéodory or Filippov solution of any state-feedback law, and even every switching signal allowed to depend on $x(0)$.)*

**Corollary 2 (Conjecture 1 of Vlassis–Jungers).** Deciding whether a continuous-time linear system with switching uncertainty over a given rational (or even integer) polytope of Metzler matrices is stabilizable is $\mathsf{NP}$-hard—both for switching signals taking values in the full polytope $P = \mathrm{conv}\{A_1, \dots, A_n\}$ and for piecewise-constant periodic switching signals restricted to the vertices $\{A_1, \dots, A_n\}$. Moreover, the construction in `Corollary \ref{cor-fcstabilizability}` (`eq-fcstabilizability`) is a valid polynomial-time reduction from `INDEPENDENT-SET`, and the set of matrices in `eq-fcstabilizability` is fixed-uncertainty stabilizable if and only if it is switched-uncertainty stabilizable.

---

## 2. Self-Contained Lemmas

### Lemma 1 (Motzkin–Straus lower bound for $I_n + C$)
If $\alpha(\mathcal{G}) \le j - 1$, then for every $f \in \mathbb{R}_{\ge 0}^n$,
$$Q(f) := f^\top (I_n + C) f - a (\mathbf{1}_n^\top f)^2 \ge 0.$$

**Proof.** If $f = 0$, then $Q(0) = 0$. Otherwise $s := \mathbf{1}_n^\top f > 0$, and setting $y := f/s \in \Delta_n$ gives $Q(f) = s^2\big(\varphi(y) - a\big)$, where $\varphi(y) := y^\top (I_n + C) y$. Since $\varphi$ is continuous and $\Delta_n$ is nonempty and compact, $\varphi$ attains its global minimum $m^* := \min_{y \in \Delta_n} \varphi(y)$. Among all minimizers in $\Delta_n$, choose $y^*$ minimizing the support size $|\mathrm{supp}(y^*)|$, where $\mathrm{supp}(y^*) := \{k \in \mathcal{V} : y^*_k > 0\}$.

Suppose for contradiction that $\mathrm{supp}(y^*)$ contains an edge $\{u, v\} \in \mathcal{E}$ (so $u \neq v$ and $C_{uv} = C_{vu} = 1$). For $\varepsilon \in [-y^*_u, y^*_v]$, define $y(\varepsilon) := y^* + \varepsilon(e_u - e_v)$. Then $y(\varepsilon) \in \Delta_n$ (its entries are nonnegative and $\mathbf{1}_n^\top y(\varepsilon) = \mathbf{1}_n^\top y^* = 1$). By symmetry of $I_n + C$,
$$\varphi(y(\varepsilon)) = \varphi(y^*) + 2\varepsilon (e_u - e_v)^\top (I_n + C) y^* + \varepsilon^2 (e_u - e_v)^\top (I_n + C)(e_u - e_v).$$
Because $C_{uu} = C_{vv} = 0$ and $C_{uv} = C_{vu} = 1$, the quadratic coefficient vanishes identically:
$$(e_u - e_v)^\top (I_n + C)(e_u - e_v) = (I_n + C)_{uu} - (I_n + C)_{uv} - (I_n + C)_{vu} + (I_n + C)_{vv} = 1 - 1 - 1 + 1 = 0.$$
Write $\gamma := (e_u - e_v)^\top (I_n + C) y^* \in \mathbb{R}$, so $\varphi(y(\varepsilon)) = m^* + 2\varepsilon \gamma$.
- If $\gamma \ge 0$, setting $\varepsilon = -y^*_u < 0$ gives $\varphi(y(-y^*_u)) = m^* - 2 y^*_u \gamma \le m^*$. By minimality of $m^*$, $y(-y^*_u)$ is also a global minimizer, yet $\mathrm{supp}(y(-y^*_u)) \subseteq \mathrm{supp}(y^*) \setminus \{u\}$ has strictly smaller size, a contradiction.
- If $\gamma < 0$, setting $\varepsilon = y^*_v > 0$ gives $\varphi(y(y^*_v)) = m^* + 2 y^*_v \gamma < m^*$, contradicting minimality of $m^*$.

Thus $S := \mathrm{supp}(y^*)$ is an independent set of $\mathcal{G}$, nonempty because $\mathbf{1}_n^\top y^* = 1$, so $1 \le |S| \le \alpha(\mathcal{G}) \le j - 1$. Since $C_{kl} = 0$ for all $k, l \in S$, Cauchy–Schwarz yields
$$m^* = \varphi(y^*) = \sum_{k \in S} (y^*_k)^2 \ge \frac{1}{|S|} \left(\sum_{k \in S} y^*_k\right)^2 = \frac{1}{|S|} \ge \frac{1}{\alpha(\mathcal{G})} \ge \frac{1}{j - 1} = a.$$
Hence for every $y \in \Delta_n$, $\varphi(y) - a \ge m^* - a \ge 0$, so $Q(f) = s^2(\varphi(y) - a) \ge 0$. $\square$

### Lemma 2 (Positivity and strict positivity of $z$)
Let $\pi : \mathbb{R}_+ \to \Delta_n$ be Lebesgue-measurable, and let $x = (u, z) : [0, \infty) \to \mathbb{R}^{n+1}$ be the unique locally absolutely continuous solution of $\dot x(t) = B_{\pi(t)} x(t)$ a.e. with initial state $x(0) = e_{n+1} = (0, \dots, 0, 1)^\top$. Then for all $t \ge 0$:
$$u(t) \ge 0 \text{ (entrywise)} \qquad \text{and} \qquad z(t) \ge e^{-a t} > 0.$$

**Proof.** Set $\tilde x(t) := e^t x(t)$. Then $\tilde x$ is the unique locally absolutely continuous solution of $\dot{\tilde x}(t) = (B_{\pi(t)} + I_{n+1}) \tilde x(t)$ a.e. with $\tilde x(0) = e_{n+1}$. Because $a = \frac{1}{j-1} \in (0, 1]$, the matrix
$$B_{\pi(t)} + I_{n+1} = \begin{bmatrix} 0 & (I_n + C)\pi(t) \\ \pi(t)^\top & 1 - a \end{bmatrix}$$
is entrywise nonnegative for every $t \ge 0$, and uniformly bounded on $\mathbb{R}_+$ (since $\Delta_n$ is compact). Consequently, the Picard iterates defined by $\tilde x^{(0)}(t) := e_{n+1}$ and
$$\tilde x^{(k+1)}(t) := e_{n+1} + \int_0^t (B_{\pi(r)} + I_{n+1}) \tilde x^{(k)}(r) \, dr \qquad (k \ge 0)$$
are entrywise nonnegative for all $k \ge 0$ and $t \ge 0$, and converge uniformly on every compact interval $[0, T]$ to the unique Carathéodory solution $\tilde x(t)$ (standard contraction/factorial bound: letting $M := \sup_{\pi \in \Delta_n} \|B_\pi + I_{n+1}\|_\infty < \infty$, $\|\tilde x^{(k+1)}(t) - \tilde x^{(k)}(t)\|_\infty \le \frac{(Mt)^{k+1}}{(k+1)!}$). Therefore $x(t) = e^{-t} \tilde x(t) \ge 0$ entrywise for all $t \ge 0$; in particular $u(t) \ge 0$ and $z(t) \ge 0$.

Now from the last row of (1), since $\pi(t) \ge 0$ and $u(t) \ge 0$, we have $\dot z(t) = \pi(t)^\top u(t) - a z(t) \ge -a z(t)$ for a.e. $t \ge 0$. Hence $\frac{d}{dt}\big(e^{a t} z(t)\big) = e^{a t} \pi(t)^\top u(t) \ge 0$ for a.e. $t \ge 0$. Since $t \mapsto e^{a t} z(t)$ is locally absolutely continuous, integrating from $0$ to $t$ yields $e^{a t} z(t) \ge z(0) = 1$, i.e., $z(t) \ge e^{-a t} > 0$ for all $t \ge 0$. $\square$

---

## 3. Proof of Theorem 1

The implications $(3) \Rightarrow (4) \Rightarrow (5)$ are immediate: a periodic piecewise-constant vertex switching signal takes values in $\{A_1, \dots, A_n\} \subseteq P$ and is Lebesgue-measurable, and every Carathéodory solution of $\dot x(t) = \sigma(t) x(t)$ with $\sigma(t) \in P$ is a locally absolutely continuous solution of $\dot x(t) \in P x(t)$ satisfying $\lim_{t\to\infty} \|x(t)\|_1 = 0$ (hence $\liminf_{t\to\infty} \|x(t)\|_1 = 0$).

We prove $(1) \Rightarrow (2)$, $(2) \Rightarrow (3)$, and $(5) \Rightarrow (1)$.

### $(1) \Rightarrow (2)$ (and hence also $(1) \Rightarrow (4)$ via constant signal)

Suppose $S \subseteq \mathcal{V}$ is an independent set of cardinality $k := |S| \ge j$. Define $\pi \in \Delta_n$ by $\pi_i = 1/k$ for $i \in S$ and $\pi_i = 0$ for $i \notin S$. Since $C_{il} = 0$ for all $i, l \in S$,
$$\pi^\top (I_n + C)\pi = \sum_{i \in S} \pi_i^2 = \frac{1}{k} \le \frac{1}{j} < \frac{1}{j - 1} = a.$$
We verify directly that $B_\pi$ is Hurwitz. Suppose $B_\pi \begin{bmatrix} u \\ z \end{bmatrix} = \lambda \begin{bmatrix} u \\ z \end{bmatrix}$ for some $\lambda \in \mathbb{C}$ with $\mathrm{Re}(\lambda) \ge 0$ and $(u, z) \in \mathbb{C}^n \times \mathbb{C} \setminus \{0\}$. Then $(1 + \lambda) u = (I_n + C)\pi z$. Since $\mathrm{Re}(1 + \lambda) \ge 1 > 0$, $1 + \lambda \neq 0$, so $u = \frac{z}{1+\lambda}(I_n + C)\pi$. If $z = 0$, then $u = 0$, a contradiction; thus $z \neq 0$. Substituting $u$ into the last row $\pi^\top u - a z = \lambda z$ and dividing by $z$ gives
$$\frac{\pi^\top (I_n + C)\pi}{1 + \lambda} = a + \lambda \iff \lambda^2 + (1 + a)\lambda + \big(a - \pi^\top(I_n + C)\pi\big) = 0.$$
Both coefficients $b := 1 + a > 0$ and $c := a - \pi^\top(I_n + C)\pi > 0$ are strictly positive real numbers. Hence every root $\lambda = \frac{-b \pm \sqrt{b^2 - 4c}}{2}$ has $\mathrm{Re}(\lambda) < 0$ (if $b^2 - 4c \ge 0$, then $\sqrt{b^2 - 4c} < b$; if $b^2 - 4c < 0$, then $\mathrm{Re}(\lambda) = -b/2 < 0$), contradicting $\mathrm{Re}(\lambda) \ge 0$. Thus $B_\pi \in P$ is Hurwitz, so $x(t) = e^{t B_\pi} x(0) \to 0$ exponentially for all $x(0) \in \mathbb{R}^{n+1}$.

### $(2) \Rightarrow (3)$ (actually $(1) \Rightarrow (3)$ via chattering through $S$)

*(Note: to prove $(2) \Rightarrow (3)$ directly, one can observe that $(2) \Rightarrow (1)$ follows from the fact that for any $A = B_\pi \in P$ that is Hurwitz, `Theorem \ref{np}` / `Corollary \ref{cor-fcstabilizability}` of `1310.1930v2` implies $\pi^\top(I_n+C)\pi < a$, hence $\alpha(\mathcal{G}) \ge j$ by Lemma 1! Indeed, let us prove $(2) \Rightarrow (1)$ directly in 2 lines so the proof is 100% self-contained: if $B_\pi$ is Hurwitz, then its real characteristic factor $p(\lambda) = \lambda^2 + (1+a)\lambda + (a - \pi^\top(I_n+C)\pi)$ has both roots in $\{\mathrm{Re}(\lambda) < 0\}$, because every root $\lambda$ of $p$ with $\lambda \neq -1$ gives a nonzero eigenvector $(u, z) = ((I_n+C)\pi, 1+\lambda)$ of $B_\pi$ [and $p(-1) = -\pi^\top(I_n+C)\pi \le -\sum_i \pi_i^2 \le -1/n < 0$, so $\lambda = -1$ is never a root]. Thus the constant term $a - \pi^\top(I_n+C)\pi = p(0)$ must be strictly positive, so $Q(\pi) < 0$, which by the contrapositive of Lemma 1 implies $\alpha(\mathcal{G}) \ge j$!)*

Now assume $(1)$ holds, and let $S = \{i_1, \dots, i_k\} \subseteq \mathcal{V}$ be an independent set of size $k \ge j$ with $\pi = \frac{1}{k}\mathbf{1}_S$, so $B_\pi = \frac{1}{k}\sum_{r=1}^k A_{i_r}$ is Hurwitz. (This covers both $(2) \Rightarrow (1) \Rightarrow (3)$.)

Define the symmetric matrix
$$P_L := \int_0^\infty e^{t B_\pi^\top} e^{t B_\pi} \, dt.$$
Because $B_\pi$ is Hurwitz, $\|e^{t B_\pi}\|_2$ decays exponentially as $t \to \infty$, so $P_L$ converges absolutely; for every $v \in \mathbb{R}^{n+1} \setminus \{0\}$, $v^\top P_L v = \int_0^\infty \|e^{t B_\pi} v\|_2^2 \, dt > 0$, so $P_L \succ 0$ (symmetric positive definite), and
$$B_\pi^\top P_L + P_L B_\pi = \int_0^\infty \frac{d}{dt}\big(e^{t B_\pi^\top} e^{t B_\pi}\big) \, dt = \lim_{t\to\infty} e^{t B_\pi^\top} e^{t B_\pi} - I_{n+1} = -I_{n+1}.$$
Let $K := \max_{i \in \mathcal{V}} \|A_i\|_2$ (note $K \ge 1$ because $(A_i)_{1,1} = -1$) and $c_1 := \|P_L\|_2 = \lambda_{\max}(P_L) > 0$, $c_0 := \lambda_{\min}(P_L) > 0$. Note $\|B_\pi\|_2 \le K$.

For any dwell time $\delta > 0$, let $T := k\delta$ and consider the $T$-periodic piecewise-constant vertex switching signal defined on $[0, T)$ by holding $A_{i_r}$ on $[(r-1)\delta, r\delta)$ for $r = 1, \dots, k$. Its monodromy matrix over one period is
$$M(\delta) := e^{\delta A_{i_k}} \cdots e^{\delta A_{i_2}} e^{\delta A_{i_1}} = I_{n+1} + k\delta B_\pi + R(\delta).$$
Assume $\delta \le \frac{1}{kK}$, so $kK\delta \le 1$. Expanding the product of the $k$ exponential series and grouping terms by total degree $m \ge 2$ via the multinomial theorem gives
$$\|R(\delta)\|_2 \le \sum_{m=2}^\infty \frac{(kK\delta)^m}{m!} = (kK\delta)^2 \sum_{r=0}^\infty \frac{(kK\delta)^r}{(r+2)!} \le (kK\delta)^2 e^{kK\delta} \le e (kK\delta)^2.$$
Also $\|I_{n+1} + k\delta B_\pi\|_2 \le 1 + kK\delta \le 2$. Expanding $M(\delta)^\top P_L M(\delta) - P_L$ yields
$$M(\delta)^\top P_L M(\delta) - P_L = k\delta(B_\pi^\top P_L + P_L B_\pi) + E(\delta) = -k\delta I_{n+1} + E(\delta),$$
where
$$E(\delta) = k^2 \delta^2 B_\pi^\top P_L B_\pi + R(\delta)^\top P_L (I_{n+1} + k\delta B_\pi) + (I_{n+1} + k\delta B_\pi)^\top P_L R(\delta) + R(\delta)^\top P_L R(\delta).$$
Since $kK\delta \le 1$, we obtain
$$\|E(\delta)\|_2 \le c_1 (kK\delta)^2 \big(1 + 4e + e^2\big).$$
Fix
$$\delta := \min\left\{\frac{1}{kK},\; \frac{1}{2 c_1 (1 + 4e + e^2) k K^2},\; \frac{c_1}{k}\right\} > 0.$$
Then $kK\delta \le 1$, $\|E(\delta)\|_2 \le \frac{k\delta}{2}$, and $\rho := 1 - \frac{k\delta}{2 c_1} \in [\frac{1}{2}, 1)$. For every $v \in \mathbb{R}^{n+1}$, using $v^\top P_L v \le c_1 \|v\|_2^2$,
$$v^\top M(\delta)^\top P_L M(\delta) v \le v^\top P_L v - \frac{k\delta}{2} \|v\|_2^2 \le \rho\, v^\top P_L v.$$
Hence for every integer $m \ge 0$ and every $x(0) \in \mathbb{R}^{n+1}$,
$$c_0 \|x(mT)\|_2^2 \le x(mT)^\top P_L x(mT) = (M(\delta)^m x(0))^\top P_L (M(\delta)^m x(0)) \le \rho^m c_1 \|x(0)\|_2^2.$$
For any $t \ge 0$, write $t = mT + r$ with $m = \lfloor t/T \rfloor$ and $r \in [0, T)$. On $[mT, mT + r]$, $\dot x(\tau) = A(\tau) x(\tau)$ with $\|A(\tau)\|_2 \le K$, so $\|x(t)\|_2 \le e^{r K} \|x(mT)\|_2 \le e^{TK} \|x(mT)\|_2 \le e \|x(mT)\|_2$ by Grönwall's inequality. Therefore
$$\|x(t)\|_2 \le e \sqrt{\frac{c_1}{c_0}}\, \rho^{\lfloor t/T \rfloor / 2}\, \|x(0)\|_2 \longrightarrow 0 \qquad (t \to \infty)$$
exponentially for every $x(0) \in \mathbb{R}^{n+1}$. This establishes $(3)$.

### $(5) \Rightarrow (1)$ (Exact Lyapunov Invariant — Contrapositive)

We prove the contrapositive: suppose $\alpha(\mathcal{G}) \le j - 1$, and let $x = (u, z) : [0, \infty) \to \mathbb{R}^{n+1}$ be **any** locally absolutely continuous solution of $\dot x(t) \in P x(t)$ (a.e. $t \ge 0$) with $x(0) = e_{n+1} = (0, \dots, 0, 1)^\top$. We prove that **$\|x(t)\|_1 \ge 1$ for all $t \ge 0$**, contradicting $\liminf_{t\to\infty} \|x(t)\|_1 = 0$.

**Step 1 (Measurable representation).**
- In the case of a Lebesgue-measurable switching signal $\sigma : \mathbb{R}_+ \to P$ with $\dot x(t) = \sigma(t) x(t)$ a.e., the bottom row of $B_\pi$ is $(\pi_1, \dots, \pi_n, -a)$, so $\pi(t) := (\sigma(t)_{n+1,1}, \dots, \sigma(t)_{n+1,n})^\top \in \Delta_n$ is directly a coordinate projection of $\sigma(t)$, hence Lebesgue-measurable with $\sigma(t) = B_{\pi(t)}$ for all $t \ge 0$ (no selection theorem needed).
- In the more general differential-inclusion case $\dot x(t) \in P x(t) = \{B_\pi x(t) : \pi \in \Delta_n\}$ a.e., the function $F(t, \pi) := B_\pi x(t) - \dot x(t)$ is measurable in $t$, continuous in $\pi$ on the compact set $\Delta_n$, and satisfies $0 \in F(t, \Delta_n)$ for a.e. $t \ge 0$. By Filippov's measurable selection lemma, there exists a Lebesgue-measurable function $\pi : \mathbb{R}_+ \to \Delta_n$ such that $\dot x(t) = B_{\pi(t)} x(t)$ for a.e. $t \ge 0$.

In either case, $x$ is the unique locally absolutely continuous solution of (1) with measurable $\pi : \mathbb{R}_+ \to \Delta_n$ and $x(0) = e_{n+1}$. By Lemma 2, $u(t) \ge 0$ and $z(t) \ge e^{-a t} > 0$ for all $t \ge 0$.

**Step 2 (Auxiliary filtered state $f$).**
Define $f : [0, \infty) \to \mathbb{R}^n$ by
$$f(t) := e^{-t} \int_0^t e^{r} \pi(r)\, z(r)\, dr.$$
Since $r \mapsto e^r \pi(r) z(r)$ is measurable and locally bounded (hence locally integrable), $f$ is locally absolutely continuous on $[0, \infty)$, satisfies $f(0) = 0$ and $f(t) \ge 0$ entrywise for all $t \ge 0$ (as $\pi(r) \ge 0$ and $z(r) > 0$), and obeys
$$\dot f(t) = -f(t) + \pi(t)\, z(t) \qquad \text{for a.e. } t \ge 0. \tag{2}$$
From the first $n$ rows of (1), $\frac{d}{dt}\big(e^t u(t)\big) = e^t (I_n + C)\pi(t)\, z(t)$ a.e. with $u(0) = 0$. Integrating from $0$ to $t$, multiplying by $e^{-t}$, and pulling the constant matrix $I_n + C$ outside the integral gives
$$u(t) = e^{-t} \int_0^t e^r (I_n + C)\pi(r)\, z(r)\, dr = (I_n + C) f(t) \qquad \text{for all } t \ge 0. \tag{3}$$

**Step 3 (Exact invariant $L(t)$).**
Set $s(t) := \mathbf{1}_n^\top f(t) \ge 0$ and
$$Q(f) := f^\top (I_n + C) f - a (\mathbf{1}_n^\top f)^2 = f^\top \big((I_n + C) - a \mathbf{1}_n \mathbf{1}_n^\top\big) f.$$
By Lemma 1 and $f(t) \ge 0$, we have $Q(f(t)) \ge 0$ for all $t \ge 0$. Define $L : [0, \infty) \to \mathbb{R}$ by
$$L(t) := s(t) + \frac{1}{a} z(t) - \frac{Q(f(t))}{2 a z(t)}.$$
On every compact interval $[0, T]$, $z(t) \ge e^{-aT} > 0$, while $f$ and $z$ are bounded and locally absolutely continuous. Since $(f, z) \mapsto \mathbf{1}_n^\top f + \frac{1}{a} z - \frac{Q(f)}{2az}$ is smooth (hence Lipschitz) on compact subsets of $\mathbb{R}^n \times (0, \infty)$, $L$ is locally absolutely continuous on $[0, \infty)$.

Compute $\dot L(t)$ for Lebesgue-a.e. $t \ge 0$ (dropping the argument $t$ for readability). Using $\mathbf{1}_n^\top \pi = 1$, (1), (2), and (3):
1. $\dot s = \mathbf{1}_n^\top(-f + \pi z) = -s + z$.
2. $\dot z = \pi^\top u - a z = \pi^\top (I_n + C) f - a z$.
3. Combining (1) and (2):
   $$\frac{d}{dt}\left(s + \frac{1}{a} z\right) = (-s + z) + \frac{1}{a}\big(\pi^\top(I_n + C) f - a z\big) = \frac{1}{a}\big(\pi^\top(I_n + C) f - a s\big).$$
4. Because $(I_n + C) - a \mathbf{1}_n \mathbf{1}_n^\top$ is symmetric, applying the product rule and $\mathbf{1}_n^\top \pi = 1$ gives:
   $$\begin{aligned}
   \dot Q &= 2\big((I_n + C) f - a s \mathbf{1}_n\big)^\top \dot f \\
          &= 2\big((I_n + C) f - a s \mathbf{1}_n\big)^\top (-f + \pi z) \\
          &= -2\big(f^\top (I_n + C) f - a s^2\big) + 2 z \big(\pi^\top (I_n + C) f - a s (\mathbf{1}_n^\top \pi)\big) \\
          &= -2 Q + 2 z \big(\pi^\top (I_n + C) f - a s\big).
   \end{aligned}$$
5. Since $z > 0$, solving item 4 yields $\pi^\top(I_n + C)f - a s = \frac{\dot Q + 2Q}{2z}$, so item 3 becomes
   $$\frac{d}{dt}\left(s + \frac{1}{a} z\right) = \frac{\dot Q + 2Q}{2 a z}.$$
6. By the quotient rule,
   $$\frac{d}{dt}\left(\frac{Q}{2 a z}\right) = \frac{\dot Q\, z - Q\, \dot z}{2 a z^2} = \frac{\dot Q}{2 a z} - \frac{Q\, \dot z}{2 a z^2}.$$
7. Subtracting item 6 from item 5 gives the exact identity
   $$\dot L = \frac{2 Q}{2 a z} + \frac{Q\, \dot z}{2 a z^2} = \frac{Q}{2 a z}\left(2 + \frac{\dot z}{z}\right) \qquad \text{for a.e. } t \ge 0. \tag{4}$$

Since $\dot z = \pi^\top u - a z$ and $\pi^\top u \ge 0$, we have $\frac{\dot z}{z} \ge -a$. Because $j \ge 2$, we have $a = \frac{1}{j-1} \in (0, 1]$, so
$$2 + \frac{\dot z}{z} \ge 2 - a \ge 1 > 0 \qquad \text{for a.e. } t \ge 0.$$
Together with $Q(f(t)) \ge 0$, $a > 0$, and $z(t) > 0$, identity (4) yields
$$\dot L(t) \ge \frac{(2 - a)\, Q(f(t))}{2 a z(t)} \ge 0 \qquad \text{for a.e. } t \ge 0.$$

**Step 4 (Uniform lower bound).**
By the fundamental theorem of calculus for locally absolutely continuous functions, for every $t \ge 0$:
$$L(t) = L(0) + \int_0^t \dot L(r)\, dr \ge L(0) = 0 + \frac{1}{a}\cdot 1 - 0 = \frac{1}{a} = j - 1.$$
Since $Q(f(t)) \ge 0$ and $a, z(t) > 0$, dropping the nonpositive term $-\frac{Q(f(t))}{2az(t)}$ gives
$$s(t) + (j - 1) z(t) = s(t) + \frac{1}{a} z(t) \ge L(t) \ge j - 1 \qquad \text{for all } t \ge 0.$$
By (3), since $C \ge 0$ and $f(t) \ge 0$, we have $u(t) = (I_n + C) f(t) \ge f(t)$ entrywise, so $\mathbf{1}_n^\top u(t) \ge \mathbf{1}_n^\top f(t) = s(t) \ge 0$. Since $j - 1 \ge 1$,
$$(j - 1)\|x(t)\|_1 = (j - 1)\big(\mathbf{1}_n^\top u(t) + z(t)\big) \ge \mathbf{1}_n^\top u(t) + (j - 1) z(t) \ge s(t) + (j - 1) z(t) \ge j - 1.$$
Dividing by $j - 1 > 0$ yields
$$\|x(t)\|_1 \ge 1 \qquad \text{for all } t \ge 0.$$
Hence $\liminf_{t \to \infty} \|x(t)\|_1 \ge 1 > 0$, contradicting (5). This proves $(5) \Rightarrow (1)$ and completes the proof of Theorem 1. $\square$

---

## 4. Proof of Corollary 2

`INDEPENDENT-SET` (given a simple undirected graph $\mathcal{G}$ on $n$ vertices and an integer $j$ with $1 \le j \le n$, decide whether $\alpha(\mathcal{G}) \ge j$) is $\mathsf{NP}$-complete (Garey–Johnson 1979). Instances with $j = 1$ (or $n \le 1$) are decided in $O(1)$ time and mapped to fixed trivial instances (e.g., $\{-I_2\}$ for yes, $\{I_2\}$ for no). Given $(\mathcal{G}, j)$ with $2 \le j \le n$, constructing the $n$ rational Metzler $(n+1)\times(n+1)$ matrices $A_1, \dots, A_n$ in `eq-fcstabilizability` takes polynomial time ($O(n^3)$ bits, as every entry lies in $\{-1, 0, 1, -\frac{1}{j-1}\}$ with $j - 1 < n$). By Theorem 1, $(\mathcal{G}, j)$ is a yes-instance of `INDEPENDENT-SET` iff $\{A_1, \dots, A_n\}$ is fixed-uncertainty stabilizable (condition 2), iff it is switched-uncertainty stabilizable over $P = \mathrm{conv}\{A_1, \dots, A_n\}$ (condition 4), iff it is switched-uncertainty stabilizable by a vertex-only periodic piecewise-constant switching signal in $\{A_1, \dots, A_n\}$ (condition 3).

Moreover, if integer input matrices are required, replacing each $A_i$ by $\widehat A_i := (j - 1) A_i \in \{-(j-1), -1, 0, j-1\}^{(n+1)\times(n+1)}$ preserves Metzler structure and merely rescales time via $\tau = (j-1)t$, leaving conditions (2)–(5) unchanged. Hence deciding continuous-time stabilizability with switching uncertainty is $\mathsf{NP}$-hard in both the full-polytope and vertex-only formulations (and even when restricted to rational or integer Metzler matrices). $\square$

---

## 5. Exactness Remark

When $\alpha(\mathcal{G}) = j - 1$ and $S \subseteq \mathcal{V}$ is a maximum independent set, the uniform equilibrium $(f^*, z^*) = \big(\frac{1}{j} \mathbf{1}_S, \frac{j-1}{j}\big)$ (with $s^* = \frac{j-1}{j}$, $Q(f^*) = 0$) achieves **exact equality** $s^* + (j-1) z^* = L^* = j - 1$ under the constant control $\pi^* = \frac{1}{j-1} \mathbf{1}_S$. Intuitively, for any vector $f$ supported on $S$, $Q(f) = \sum_{i \in S} \big(f_i - \frac{s}{j-1}\big)^2$ is the variance across $S$; temporarily pulling $z(t)$ below $s(t)/(j-1)$ requires creating imbalance $Q(f) > 0$, which strictly increases $L(t)$ at rate $\ge \frac{2-a}{2az} Q(f)$ and prevents any net decay below $L(0) = j - 1$.

---

## 6. Verification Receipt

Pure-Python stdlib, zero-float, zero-`ast.Div`, zero-`math`, zero-`random` exact verifier [`verify.py`](verify.py) (uses `int`, `Fraction`, and exact integer interval arithmetic with scale $D = 10^{18}$). Run with `.venv/bin/python -B -W error -u targets/vlassis-jungers-1310.1930-continuous-switched-stab/verify.py`.
