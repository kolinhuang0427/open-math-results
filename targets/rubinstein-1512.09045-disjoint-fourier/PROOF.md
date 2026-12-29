# Proof of Both Conjectures in Rubinstein–Safra (`arXiv:1512.09045v1`, Section 9)

**Result:** Both Conjecture 9.1 and Conjecture 9.2 (*Stronger variant*) of Aviad Rubinstein and Muli Safra, *"Boolean functions whose Fourier transform is concentrated on pairwise disjoint subsets of the input"* (`arXiv:1512.09045v1`, `arxiv.tex` lines 1566–1616) are **TRUE** with the explicit universal constant
$$K = 64{,}000{,}000.$$

In fact, we prove Conjecture 9.2 for all integers $m \ge 0$, $n \ge 0$, all partitions $(I_j)_{j=1}^n$ of $[m]$, all Boolean functions $f\colon \{\pm 1\}^m \to \{\pm 1\}$, and all $\epsilon \ge 0$ (and Conjecture 9.1 follows immediately by taking $g \in \{\mathrm{OR}, \mathrm{AND}\}$). Every step is completely elementary and self-contained (requiring neither hypercontractivity nor the Berry–Esseen theorem).

---

## 0. Setup, Conventions, and Edge Cases

We equip $\{\pm 1\}^m$ with the uniform distribution and recall $\|X - Y\|_2^2 = \mathrm{E}[(X - Y)^2]$.

**Conventions for $\mathrm{OR}$ and $\mathrm{AND}$:** For Boolean variables $u_1, \dots, u_n \in \{0, 1\}$, define $\mathrm{OR}_0(u_1, \dots, u_n) = 1 \iff \exists j \in [n]\,(u_j = 1)$ and $\mathrm{AND}_0(u_1, \dots, u_n) = 1 \iff \forall j \in [n]\,(u_j = 1)$. Under the bijection $\phi\colon \{0, 1\} \to \{\pm 1\}$ given by $\phi(t) = 1 - 2t$ (so $-1$ is `"true"` and $+1$ is `"false"`, matching `arxiv.tex` line 1486):
- $\phi(\mathrm{OR}_0(u_1, \dots, u_n)) = \mathrm{OR}_{-1}(\phi(u_1), \dots, \phi(u_n))$ (equals $-1$ iff some input is $-1$),
- $\phi(\mathrm{AND}_0(u_1, \dots, u_n)) = \mathrm{AND}_{-1}(\phi(u_1), \dots, \phi(u_n))$ (equals $-1$ iff all inputs are $-1$).

Notice also that under the opposite convention ($+1$ = `"true"`, $-1$ = `"false"`), $\phi(\mathrm{OR}_0(u)) = \mathrm{AND}_{+1}(\phi(u))$ and $\phi(\mathrm{AND}_0(u)) = \mathrm{OR}_{+1}(\phi(u))$. Thus constructing $H \in \{\mathrm{OR}_0(h_1, \dots, h_n), \mathrm{AND}_0(h_1, \dots, h_n)\}$ with $\mathrm{E}[(F - H)^2] \le K \delta$ (where $F = (1 - f)/2$ and $\delta = \epsilon/4$) establishes $\|f - (1 - 2H)\|_2^2 = 4\,\mathrm{E}[(F - H)^2] \le K\epsilon$ under *both* Boolean conventions simultaneously.

**Trivial edge cases:**
- If $n = 0$ (so $m = 0$), $f$ is constant, and equals either the empty $\mathrm{OR}$ or the empty $\mathrm{AND}$ with error $0 \le K\epsilon$.
- Fix
  $$\eta := \frac{1}{200}, \qquad \delta_0 := \frac{1}{128{,}000{,}000}, \qquad K := 64{,}000{,}000.$$
  If $\epsilon \ge 4\delta_0 = \frac{1}{32{,}000{,}000}$, let $c^* \in \{\pm 1\}$ be the majority value of $f$ (so $\Pr[f \ne c^*] \le 1/2$). Since both constant functions $+1$ and $-1$ are realized as $\mathrm{OR}_{-1}(h_1, \dots, h_n)$ (taking all $h_j \equiv +1$ or all $h_j \equiv -1$, for $n \ge 1$), we have
  $$\|f - c^*\|_2^2 = 4\Pr[f \ne c^*] \le 2 = 64{,}000{,}000 \cdot \frac{1}{32{,}000{,}000} \le K\epsilon.$$
- Henceforth assume $n \ge 1$ and $0 \le \delta := \epsilon/4 < \delta_0$.

*(Note: empty parts $I_j = \emptyset$ are permitted; then $\{\pm 1\}^{I_j}$ is a singleton space, $G_j \equiv 0$, $\Delta_j \equiv 0$, and $h_j$ is constant.)*

**Reduction to an additive $\{0,1\}$-approximation:** Set $F := (1 - f)/2 \colon \{\pm 1\}^m \to \{0, 1\}$. Write $X = (X_1, \dots, X_n)$ where $X_j = (x_i)_{i \in I_j}$ are mutually independent and uniform on $\{\pm 1\}^{I_j}$. For every subset $S \subseteq [m]$ and every $j \in [n]$, independence gives $\mathrm{E}[\chi_S(X) \mid X_j] = \chi_S(X_j)$ if $S \subseteq I_j$ and $0$ otherwise. Because the blocks $I_1, \dots, I_n$ are pairwise disjoint and $n \ge 1$, the families $\{\emptyset\}$ and $\{S \subseteq I_j : S \ne \emptyset\}$ ($j \in [n]$) partition $\{S \subseteq [m] : \exists j,\, S \subseteq I_j\}$. Therefore, setting
$$g_j(X_j) := \mathrm{E}[f(X) \mid X_j] - \hat{f}(\emptyset) = \sum_{\emptyset \ne S \subseteq I_j} \hat{f}(S)\chi_S(X_j),$$
Parseval's identity yields
$$\mathrm{E}\!\left[\left(f(X) - \hat{f}(\emptyset) - \sum_{j=1}^n g_j(X_j)\right)^2\right] = \sum_{S : \forall j,\, S \not\subseteq I_j} \hat{f}^2(S) = 1 - \sum_{S : \exists j,\, S \subseteq I_j} \hat{f}^2(S) \le \epsilon.$$
Let $\mu_F := (1 - \hat{f}(\emptyset))/2 = \mathrm{E}[F]$, $G_j(X_j) := -g_j(X_j)/2 = \mathrm{E}[F \mid X_j] - \mu_F$, and
$$Z(X) := \mu_F + \sum_{j=1}^n G_j(X_j).$$
Then $G_1(X_1), \dots, G_n(X_n)$ are mutually independent with $\mathrm{E}[G_j] = 0$, $|G_j(X_j)| \le 1$, and
$$\mathrm{E}\!\left[(F(X) - Z(X))^2\right] \le \frac{\epsilon}{4} = \delta.$$
Writing $d(z) := \min(|z|, |z - 1|) = \mathrm{dist}(z, \{0, 1\})$, since $F(X) \in \{0, 1\}$ we have $d(Z(X))^2 \le (F(X) - Z(X))^2$ pointwise, so
$$\mathrm{E}\!\left[d(Z(X))^2\right] \le \delta.$$

We will construct functions $h_j \colon \{\pm 1\}^{|I_j|} \to \{0, 1\}$ and $H \in \{\mathrm{OR}_0(h_1,\dots,h_n), \mathrm{AND}_0(h_1,\dots,h_n)\}$ with $\mathrm{E}[(F - H)^2] \le K\delta$.

---

## 1. Two Swap Lemmas on Coordinate Jumps

Let $X' = (X'_1, \dots, X'_n)$ be an independent copy of $X$ (uniform on $\{\pm 1\}^m$), and for each $j \in [n]$ define the symmetric jump random variable
$$\Delta_j := |G_j(X_j) - G_j(X'_j)|.$$
The variables $\Delta_1, \dots, \Delta_n$ are mutually independent.

### Lemma 1 (No Medium Jumps)
Let $M := \{\exists j \in [n] : \Delta_j \in (\eta, 7/8)\}$, and let $q_j := \Pr[\Delta_j \in (\eta, 7/8)]$. Then
$$\Pr[M] \le \frac{8}{\eta^2}\delta = 320{,}000\,\delta \qquad \text{and} \qquad \sum_{j=1}^n q_j \le \frac{16}{\eta^2}\delta = 640{,}000\,\delta.$$

*Proof.* On $M$, let $J := \min\{j \in [n] : \Delta_j \in (\eta, 7/8)\}$. Define $\Phi_1(X, X') = (Y, Y')$ to swap $X_J \leftrightarrow X'_J$ on $M$ (leaving all other coordinates unchanged) and to be the identity on $M^c$. Because $\Delta_k$ is invariant under swapping $X_J \leftrightarrow X'_J$ for every $k \in [n]$, $\Phi_1$ is a bijection (an involution) that maps $M$ onto $M$ and preserves $J$. Since $(X, X')$ is uniform on a finite set, $(Y, Y') \stackrel{d}{=} (X, X')$.

On $M$, we have $|Z(X) - Z(Y)| = |G_J(X_J) - G_J(X'_J)| = \Delta_J \in (\eta, 7/8)$. We claim $\max(d(Z(X)), d(Z(Y))) \ge \eta/2$. Otherwise, letting $b_X, b_Y \in \{0, 1\}$ realize $d(Z(X))$ and $d(Z(Y))$, the triangle inequality gives
$$\bigl|\Delta_J - |b_X - b_Y|\bigr| \le |Z(X) - b_X| + |Z(Y) - b_Y| < \eta.$$
If $b_X = b_Y$ this gives $\Delta_J < \eta$, while if $b_X \ne b_Y$ this gives $\Delta_J > 1 - \eta \ge 7/8$ (as $\eta = 1/200 \le 1/8$), both contradicting $\Delta_J \in (\eta, 7/8)$.

Thus $d(Z(X))^2 + d(Z(Y))^2 \ge \eta^2/4$ on $M$. Taking expectations and using $Y \stackrel{d}{=} X$ gives
$$\frac{\eta^2}{4}\Pr[M] \le \mathrm{E}\!\left[(d(Z(X))^2 + d(Z(Y))^2)\mathbf{1}_M\right] = 2\,\mathrm{E}\!\left[d(Z(X))^2 \mathbf{1}_M\right] \le 2\delta,$$
so $\Pr[M] \le \frac{8}{\eta^2}\delta = 320{,}000\,\delta$.

For the sum bound, note that for all $x \in [0, 1]$, since $e^x \ge 1 + x$ and $(1 - x/2)(1 + x) = 1 + x(1 - x)/2 \ge 1$, we have $1 - e^{-x} \ge x/2$. Writing $S_M := \sum_{j=1}^n q_j$, independence and $1 - q_j \le e^{-q_j}$ give $\Pr[M] = 1 - \prod_{j=1}^n (1 - q_j) \ge 1 - e^{-S_M}$. Because $\delta < \delta_0 = 1/128{,}000{,}000$, we have $\Pr[M] < 320{,}000 / 128{,}000{,}000 = 1/400 < 1/2 \le 1 - e^{-1}$, so $S_M < 1$ and hence $S_M/2 \le 1 - e^{-S_M} \le \Pr[M]$, yielding $\sum_{j=1}^n q_j \le 2\Pr[M] \le 640{,}000\,\delta$. $\square$

### Lemma 2 (At Most One Large Jump)
Let $p_j := \Pr[\Delta_j \ge 7/8]$, $A_j := \{\Delta_j \ge 7/8\}$, and $L := \{\exists i < j : A_i \cap A_j\}$. Then
$$\Pr[L] \le 256\,\delta.$$

*Proof.* On $L$, let $(I, J)$ be the lexicographically smallest pair with $1 \le I < J \le n$ and $\Delta_I, \Delta_J \ge 7/8$. For each $(a, b) \in \{0, 1\}^2$, define $\Phi_{a,b}(X, X') = (Y^{(a,b)}, Y'^{(a,b)})$ to swap $X_I \leftrightarrow X'_I$ if $a = 1$, and swap $X_J \leftrightarrow X'_J$ if $b = 1$ (and act as the identity on $L^c$). Because $I \ne J$ and all $\Delta_k$ are invariant under both swaps, each $\Phi_{a,b}$ is a measure-preserving involution fixing $L$ and $(I, J)$.

On $L$, set $d_1 := G_I(X'_I) - G_I(X_I)$ and $d_2 := G_J(X'_J) - G_J(X_J)$, so $|d_1|, |d_2| \ge 7/8$ and $Z(Y^{(a,b)}) = Z(X) + a d_1 + b d_2$. Checking all four sign combinations of $(d_1, d_2)$ gives
$$\max_{a,b \in \{0,1\}} Z(Y^{(a,b)}) - \min_{a,b \in \{0,1\}} Z(Y^{(a,b)}) = |d_1| + |d_2| \ge \frac{7}{4}.$$
On the other hand, $\{z \in \mathbb{R} : d(z) < 1/8\} = (-1/8, 1/8) \cup (7/8, 9/8) \subseteq (-1/8, 9/8)$ has diameter $5/4 < 7/4$. Hence at least one $(a, b) \in \{0, 1\}^2$ satisfies $d(Z(Y^{(a,b)})) \ge 1/8$, so $\sum_{a,b \in \{0,1\}} d(Z(Y^{(a,b)}))^2 \ge 1/64$ on $L$. Taking expectations and using $Y^{(a,b)} \stackrel{d}{=} X$ gives
$$\frac{1}{64}\Pr[L] \le \sum_{a,b \in \{0,1\}} \mathrm{E}\!\left[d(Z(Y^{(a,b)}))^2 \mathbf{1}_L\right] = 4\,\mathrm{E}\!\left[d(Z(X))^2 \mathbf{1}_L\right] \le 4\delta,$$
so $\Pr[L] \le 256\,\delta$. $\square$

### Lemma 3 (Dichotomy on Large Jumps)
Since $\delta < \delta_0$, we have $\Pr[L] \le 256\,\delta < 1/1000$. Consequently, at most one index $j \in [n]$ satisfies $p_j > 1/4$, and:
1. **(Case 1)** If there is a unique $j^* \in [n]$ with $p_{j^*} > 1/4$, then $\sum_{j \ne j^*} p_j \le 2048\,\delta$.
2. **(Case 2)** If $p_j \le 1/4$ for all $j \in [n]$, then
   $$\sum_{j=1}^n p_j \le 1, \qquad \prod_{j=1}^n (1 - p_j) > \frac{1}{8}, \qquad \sum_{1 \le i < j \le n} p_i p_j \le 2048\,\delta.$$

*Proof.* If two distinct indices $i, j$ had $p_i, p_j > 1/4$, independence would give $\Pr[L] \ge p_i p_j > 1/16 > 1/1000$, a contradiction.

In Case 1, independence gives $p_{j^*} \Pr[\bigcup_{j \ne j^*} A_j] = \Pr[A_{j^*} \cap \bigcup_{j \ne j^*} A_j] \le \Pr[L] \le 256\,\delta$, so $\Pr[\bigcup_{j \ne j^*} A_j] \le 1024\,\delta < 1/2$. As in Lemma 1 (since $1 - e^{-x} \ge x/2$ on $[0, 1]$ and $1 - e^{-1} > 1/2$), we obtain $\sum_{j \ne j^*} p_j \le 2\Pr[\bigcup_{j \ne j^*} A_j] \le 2048\,\delta$.

In Case 2, suppose for contradiction that $\sum_{j=1}^n p_j > 1$. Let $k$ be minimal with $\sum_{j=1}^k p_j \ge 1/2$. Because $p_k \le 1/4$, we have $\sum_{j=1}^k p_j \le 3/4$ and hence $\sum_{j=k+1}^n p_j > 1/4$. By independence of $(\bigcup_{j=1}^k A_j)$ and $(\bigcup_{j=k+1}^n A_j)$ and $1 - e^{-x} \ge x/2$ on $[0, 1]$,
$$\Pr[L] \ge \Bigl(1 - e^{-\sum_{j=1}^k p_j}\Bigr)\Bigl(1 - e^{-\sum_{j=k+1}^n p_j}\Bigr) \ge \bigl(1 - e^{-1/2}\bigr)\bigl(1 - e^{-1/4}\bigr) \ge \frac{1}{4}\cdot\frac{1}{8} = \frac{1}{32} > \frac{1}{1000},$$
a contradiction. Thus $\sum_{j=1}^n p_j \le 1$. Next, for every $x \in [0, 1/2]$, we have $e^{2x} \ge 1 + 2x$ and $(1 - x)(1 + 2x) = 1 + x(1 - 2x) \ge 1$, so $1 - x \ge e^{-2x}$. Hence for any non-negative numbers $r_1, \dots, r_n \in [0, 1/2]$ with $\sum_j r_j \le 1.005$,
$$\prod_{j=1}^n (1 - r_j) \ge e^{-2 \sum_{j=1}^n r_j} \ge e^{-2.01} > \frac{1}{8},$$
where the last inequality holds because $e < 2.72$ and $e^{0.01} < \frac{1}{1 - 0.01} = \frac{100}{99}$ (from $e^{-t} \ge 1 - t$), giving $e^{2.01} < (2.72)^2 \cdot \frac{100}{99} = \frac{739.84}{99} < 8$. In particular $\prod_{j=1}^n (1 - p_j) > 1/8$. Finally, the events $A_i \cap A_j \cap \bigcap_{k \ne i, j} A_k^c$ ($1 \le i < j \le n$) are pairwise disjoint subsets of $L$, each of probability $p_i p_j \prod_{k \ne i,j}(1 - p_k) \ge p_i p_j \prod_{k=1}^n(1 - p_k) > \frac{1}{8} p_i p_j$. Summing over $i < j$ yields $\frac{1}{8}\sum_{i < j} p_i p_j \le \Pr[L] \le 256\,\delta$, so $\sum_{i < j} p_i p_j \le 2048\,\delta$. $\square$

---

## 2. Elementary Fourth-Moment Concentration Lemma

### Lemma 4 (Small-Step Concentration Near $\{0, 1\}$)
Let $U_1, \dots, U_t$ ($t \ge 0$) be mutually independent real random variables with $\mathrm{E}[U_j] = 0$ and $|U_j| \le 4\eta = 1/50$. Let $c \in \mathbb{R}$, $S := c + \sum_{j=1}^t U_j$, and suppose $\mathrm{E}[d(S)^2] \le \delta'$ with $0 \le \delta' < \frac{1}{6{,}400{,}000}$. Then there exists $b \in \{0, 1\}$ such that
$$\mathrm{E}\!\left[(S - b)^2\right] \le 11\,\delta'.$$

*Proof.* Let $W := S - c = \sum_{j=1}^t U_j$ and $V := \mathrm{Var}(W) = \sum_{j=1}^t \mathrm{E}[U_j^2]$. For any prefix $W_k = \sum_{j=1}^k U_j$ ($0 \le k \le t$) with variance $V_k = \sum_{j=1}^k \mathrm{E}[U_j^2]$, independence and $\mathrm{E}[U_j] = 0$ eliminate all terms in $\mathrm{E}[W_k^4]$ containing an index of multiplicity $1$, giving
$$\mathrm{E}[W_k^4] = \sum_{j=1}^k \mathrm{E}[U_j^4] + 6 \sum_{1 \le i < j \le k} \mathrm{E}[U_i^2]\mathrm{E}[U_j^2] \le (4\eta)^2 V_k + 3 V_k^2 = \frac{1}{2500}V_k + 3 V_k^2.$$

**Step 4a: $V < v_0 := \frac{1}{100}$.** Suppose for contradiction that $V \ge v_0$, and let $k \in \{1, \dots, t\}$ be minimal with $V_k \ge v_0$. Since $\mathrm{E}[U_k^2] \le (4\eta)^2 = \frac{1}{2500}$, we have $v_0 \le V_k \le v_{\max} := \frac{1}{100} + \frac{1}{2500} = \frac{26}{2500}$. Hence
$$\mathrm{E}[W_k^4] \le m_4 := \frac{1}{2500} v_{\max} + 3 v_{\max}^2 = \frac{2054}{6{,}250{,}000} < 3.29 \times 10^{-4}.$$
Write $S = W_k + R$ where $R = c + \sum_{j=k+1}^t U_j$ is independent of $W_k$. We claim that for every $r \in \mathbb{R}$,
$$\Pr\!\left[d(W_k + r) \ge \frac{1}{80}\right] \ge p := \frac{1}{1000}.$$
Suppose to the contrary that some $r \in \mathbb{R}$ satisfies $\Pr[E^c] \le p$, where $E := E_0 \cup E_1$ with the disjoint events $E_0 := \{|W_k + r| < 1/80\}$ and $E_1 := \{|W_k + r - 1| < 1/80\}$. By replacing $(W_k, r)$ with $(-W_k, 1 - r)$ if necessary (which preserves $\mathrm{E}[W_k]=0$, $\mathrm{E}[W_k^2]=V_k$, $\mathrm{E}[W_k^4]$, and $d(W_k + r)$ while swapping $E_0$ and $E_1$), assume $\Pr[E_1] \le 1/2$. Then $\Pr[E_0] \ge 1 - p - \Pr[E_1] \ge 499/1000$.
- If $|r| > 3/10$, then on $E_0$ we have $|W_k| \ge |r| - |W_k + r| > 3/10 - 1/80 = 23/80$, so $V_k = \mathrm{E}[W_k^2] \ge \frac{499}{1000}\bigl(\frac{23}{80}\bigr)^2 > 0.041 > v_{\max} \ge V_k$, a contradiction. Thus $|r| \le 3/10$.
- On $E_1$, we have $W_k = (W_k + r - 1) + (1 - r) > -1/80 + 7/10 = 55/80 > 13/20$. By Markov's inequality on $W_k^4$,
  $$\Pr[E_1] \le \frac{m_4}{(13/20)^4} < 0.002, \quad \mathrm{E}[W_k^2 \mathbf{1}_{E_1}] \le \frac{m_4}{(13/20)^2} < 0.0008, \quad |\mathrm{E}[W_k \mathbf{1}_{E_1}]| \le \frac{m_4}{(13/20)^3} < 0.0012.$$
- On $E^c$, Cauchy–Schwarz gives
  $$\mathrm{E}[W_k^2 \mathbf{1}_{E^c}] \le \sqrt{m_4\, p} < 0.0006, \qquad |\mathrm{E}[W_k \mathbf{1}_{E^c}]| \le \sqrt{v_{\max}\, p} < 0.0033.$$
- Since $\mathrm{E}[W_k] = 0$, we have $|\mathrm{E}[W_k \mathbf{1}_{E_0}]| = |\mathrm{E}[W_k \mathbf{1}_{E_1}] + \mathrm{E}[W_k \mathbf{1}_{E^c}]| < 0.0045$. Moreover $\Pr[E_0] \ge 1 - p - \Pr[E_1] > 0.997$, and $|\mathrm{E}[(W_k + r)\mathbf{1}_{E_0}]| \le \frac{1}{80}\Pr[E_0]$. Therefore
  $$|r|\Pr[E_0] \le |\mathrm{E}[(W_k + r)\mathbf{1}_{E_0}]| + |\mathrm{E}[W_k \mathbf{1}_{E_0}]| \implies |r| < \frac{1}{80} + \frac{0.0045}{0.997} < 0.0171.$$
- On $E_0$, $|W_k| \le |W_k + r| + |r| < 0.0125 + 0.0171 = 0.0296$, so $\mathrm{E}[W_k^2 \mathbf{1}_{E_0}] \le (0.0296)^2 < 0.0009$.

Summing the three parts gives
$$V_k = \mathrm{E}[W_k^2 \mathbf{1}_{E_0}] + \mathrm{E}[W_k^2 \mathbf{1}_{E_1}] + \mathrm{E}[W_k^2 \mathbf{1}_{E^c}] < 0.0009 + 0.0008 + 0.0006 = 0.0023 < 0.01 = v_0 \le V_k,$$
a contradiction. *(All inequalities above are verified in exact rational arithmetic in `verify.py`.)*

Taking expectation over $R$ yields $\delta' \ge \mathrm{E}[d(S)^2] \ge p \cdot (1/80)^2 = \frac{1}{6{,}400{,}000}$, contradicting the hypothesis. Hence $V < 1/100$.

**Step 4b: Mean proximity and $L^2$ bound.** Let $b \in \{0, 1\}$ minimize $|c - b|$. By Chebyshev's inequality, $\Pr[|W| \le 3/16] \ge 1 - \frac{V}{(3/16)^2} > 1 - \frac{256}{900} > \frac{7}{10}$.
- If $c \in (1/4, 3/4)$, then on $\{|W| \le 3/16\}$ we have $S \in (1/16, 15/16)$, so $d(S) > 1/16$ and $\delta' > \frac{7}{10}\cdot\frac{1}{256} > \frac{1}{400}$, a contradiction.
- If $c < -1/4$, then on $\{|W| \le 3/16\}$ we have $S < -1/16$, so again $\delta' > \frac{1}{400}$, a contradiction.
- If $c > 5/4$, then on $\{|W| \le 3/16\}$ we have $S > 17/16$, so again $\delta' > \frac{1}{400}$, a contradiction.

Thus $|c - b| \le 1/4$. Now set $G := \{|W| \le 1/4\}$. By Chebyshev, $\Pr[G^c] \le 16 V < 4/25$, so $\Pr[G] > 21/25$. On $G$, $|S - b| \le |W| + |c - b| \le 1/2$, so $d(S) = |S - b|$. Completing the square gives
$$\delta' \ge \mathrm{E}[(W + c - b)^2 \mathbf{1}_G] = \Pr[G]\!\left(c - b + \frac{\mathrm{E}[W\mathbf{1}_G]}{\Pr[G]}\right)^2 + \mathrm{E}[W^2\mathbf{1}_G] - \frac{\mathrm{E}[W\mathbf{1}_G]^2}{\Pr[G]} \ge \mathrm{E}[W^2\mathbf{1}_G] - \frac{\mathrm{E}[W\mathbf{1}_G]^2}{\Pr[G]}.$$
Since $V < 1/100$, we have $\mathrm{E}[W^4] \le \left(\frac{1}{2500} + \frac{3}{100}\right) V = \frac{76}{2500}V$, so
$$\mathrm{E}[W^2 \mathbf{1}_{G^c}] \le \frac{\mathrm{E}[W^4]}{(1/4)^2} \le 16 \cdot \frac{76}{2500}V = \frac{304}{625}V, \qquad \mathrm{E}[W^2 \mathbf{1}_G] = V - \mathrm{E}[W^2 \mathbf{1}_{G^c}] \ge \frac{321}{625}V.$$
Since $\mathrm{E}[W] = 0$, Cauchy–Schwarz gives $\mathrm{E}[W\mathbf{1}_G]^2 = \mathrm{E}[W\mathbf{1}_{G^c}]^2 \le \mathrm{E}[W^2\mathbf{1}_{G^c}]\Pr[G^c] \le \frac{304}{625}\cdot\frac{4}{25}V$. Therefore
$$\delta' \ge \left(\frac{321}{625} - \frac{304 \cdot 4}{625 \cdot 21}\right)V = \frac{5525}{13125}V > \frac{2}{5}V,$$
so $V \le \frac{5}{2}\delta'$. Finally, using $(a + x)^2 \ge \frac{1}{2}x^2 - a^2$ (since $(a+x)^2 + a^2 - x^2/2 = 2(a + x/2)^2 \ge 0$),
$$\delta' \ge \mathrm{E}[(W + c - b)^2\mathbf{1}_G] \ge \frac{1}{2}(c - b)^2\Pr[G] - \mathrm{E}[W^2\mathbf{1}_G] \ge \frac{21}{50}(c - b)^2 - V,$$
giving $(c - b)^2 \le \frac{50}{21}(\delta' + V) \le \frac{50}{21}\cdot\frac{7}{2}\delta' = \frac{25}{3}\delta'$. Therefore
$$\mathrm{E}[(S - b)^2] = V + (c - b)^2 \le \left(\frac{5}{2} + \frac{25}{3}\right)\delta' = \frac{65}{6}\delta' < 11\,\delta'. \qquad \square$$

---

## 3. Completion of the Proof (Cases 1 and 2)

For each $j \in [n]$, choose a deterministic anchor $x_j^0 \in \{\pm 1\}^{I_j}$ minimizing $\Pr_{X_j}[|G_j(X_j) - G_j(x_j^0)| > \eta]$. By averaging over an independent copy $X'_j$, we have
$$\Pr_{X_j}\!\left[|G_j(X_j) - G_j(x_j^0)| > \eta\right] \le \Pr\!\left[\Delta_j > \eta\right] = p_j + q_j.$$

We apply Lemma 3 (recall $0 \le \delta < \delta_0 = 1/128{,}000{,}000$ and $\eta = 1/200$).

### Case 1: Unique $j^* \in [n]$ with $p_{j^*} > 1/4$
For each $j \ne j^*$, set $E_{0,j} := \{|G_j(X_j) - G_j(x_j^0)| \le \eta\}$ (nonempty since $x_j^0 \in E_{0,j}$), and let $E_{\mathrm{other}} := \bigcap_{j \ne j^*} E_{0,j}$ (if $n = 1$, $E_{\mathrm{other}}$ is the whole space). By the union bound, Lemma 1, and Lemma 3,
$$\Pr[E_{\mathrm{other}}^c] \le \sum_{j \ne j^*} (p_j + q_j) \le (640{,}000 + 2048)\delta = 642{,}048\,\delta < \frac{1}{2},$$
so $\Pr[E_{\mathrm{other}}] > 1/2$. For each $j \ne j^*$, let $m_j := \mathrm{E}[G_j(X_j) \mid E_{0,j}]$ and let $U_j$ have the conditional law of $G_j(X_j) - m_j$ given $E_{0,j}$ (mutually independent across $j \ne j^*$). Then $\mathrm{E}[U_j] = 0$ and $|U_j| \le 2\eta \le 4\eta$. Set
$$Z_{-j^*}(X_{-j^*}) := \mu_F + \sum_{j \ne j^*} G_j(X_j), \qquad S := \mu_F + \sum_{j \ne j^*} m_j + \sum_{j \ne j^*} U_j.$$
Then $S$ has the conditional law of $Z_{-j^*}(X_{-j^*})$ given $E_{\mathrm{other}}$.

By averaging over $X_{j^*}$, choose $x_{j^*}^0 \in \{\pm 1\}^{I_{j^*}}$ such that $\mathrm{E}_{X_{-j^*}}[d(G_{j^*}(x_{j^*}^0) + Z_{-j^*})^2] \le \delta$. Conditioning on $E_{\mathrm{other}}$ gives
$$\mathrm{E}\!\left[d(G_{j^*}(x_{j^*}^0) + S)^2\right] \le \frac{\delta}{\Pr[E_{\mathrm{other}}]} \le 2\delta < \frac{1}{6{,}400{,}000}.$$
By Lemma 4, there exists $b_0 \in \{0, 1\}$ such that $\mathrm{E}[(G_{j^*}(x_{j^*}^0) + S - b_0)^2] \le 22\delta$. Setting $c_0 := b_0 - G_{j^*}(x_{j^*}^0)$, we have $\mathrm{E}[(S - c_0)^2] \le 22\delta$.

Define $h_{j^*}(X_{j^*}) := \mathbf{1}[G_{j^*}(X_{j^*}) + c_0 \ge 1/2]$ and $h_j \equiv 0$ for all $j \ne j^*$, so $H := \mathrm{OR}_0(h_1, \dots, h_n) = h_{j^*}(X_{j^*})$. Whenever $|Z_{-j^*} - c_0| < 1/4$ and $|F(X) - Z(X)| < 1/4$, since $Z(X) = G_{j^*}(X_{j^*}) + Z_{-j^*}$, the triangle inequality gives $|F(X) - (G_{j^*}(X_{j^*}) + c_0)| < 1/2$; as $F(X) \in \{0, 1\}$, this forces $F(X) = h_{j^*}(X_{j^*})$. Therefore, by the union bound and Markov's inequality,
$$\mathrm{E}[(F - H)^2] = \Pr[F \ne h_{j^*}] \le \Pr[E_{\mathrm{other}}^c] + \Pr[E_{\mathrm{other}} \cap \{|Z_{-j^*} - c_0| \ge 1/4\}] + \Pr[|F - Z| \ge 1/4].$$
The middle term equals $\Pr[E_{\mathrm{other}}]\Pr[|S - c_0| \ge 1/4] \le 16\,\mathrm{E}[(S - c_0)^2] \le 352\delta$, and the last term is $\le 16\,\mathrm{E}[(F - Z)^2] \le 16\delta$. Hence
$$\mathrm{E}[(F - H)^2] \le (642{,}048 + 352 + 16)\delta = 642{,}416\,\delta \le K\delta.$$

### Case 2: $p_j \le 1/4$ for all $j \in [n]$
For each $j \in [n]$, define nested neighborhoods
$$E_{0,j}^{\mathrm{in}} := \{|G_j(X_j) - G_j(x_j^0)| \le \eta\} \subseteq E_{0,j} := \{|G_j(X_j) - G_j(x_j^0)| \le 2\eta\},$$
and let $E_0 := \bigcap_{j=1}^n E_{0,j}$. For every $j$, $r_j := \Pr[E_{0,j}^c] \le \Pr[(E_{0,j}^{\mathrm{in}})^c] \le p_j + q_j$. By Lemmas 1 and 3,
$$\sum_{j=1}^n q_j \le 640{,}000\,\delta < \frac{1}{200}, \qquad \sum_{j=1}^n r_j \le \sum_{j=1}^n p_j + \sum_{j=1}^n q_j \le 1.005, \qquad r_j \le \frac{1}{4} + \frac{1}{200} < \frac{1}{2}.$$
By the product lower bound proved in Lemma 3, $\Pr[E_0] = \prod_{j=1}^n (1 - r_j) > 1/8$.

For each $j \in [n]$, define $m_j := \mathrm{E}[G_j(X_j) \mid E_{0,j}]$, so $|m_j - G_j(x_j^0)| \le 2\eta$, and set $A_j(X_j) := G_j(X_j) - m_j$. Let $U_1, \dots, U_n$ be mutually independent random variables where $U_j$ has the conditional distribution of $A_j(X_j)$ given $E_{0,j}$. Then $\mathrm{E}[U_j] = 0$, and since both $G_j(X_j)$ and $m_j$ lie in $[G_j(x_j^0) - 2\eta, G_j(x_j^0) + 2\eta]$ on $E_{0,j}$, we have $|U_j| \le 4\eta = 1/50$. Set $c := \mu_F + \sum_{j=1}^n m_j$, $S := c + \sum_{j=1}^n U_j$, and for each $j \in [n]$, $S^{(-j)} := c + \sum_{i \ne j} U_i$.

Then $S$ has the conditional law of $Z(X)$ given $E_0$, so
$$\mathrm{E}\!\left[d(S)^2\right] \le \frac{\delta}{\Pr[E_0]} \le 8\delta < \frac{1}{6{,}400{,}000}.$$
By Lemma 4, there exists $b \in \{0, 1\}$ such that $\mathrm{E}[(S - b)^2] \le 88\delta$. Moreover, because the $U_i$ are independent and zero-mean, $\mathrm{E}[S^{(-j)}] = \mathrm{E}[S]$ and $\mathrm{Var}(S^{(-j)}) = \sum_{i \ne j} \mathrm{Var}(U_i) \le \mathrm{Var}(S)$, so
$$\mathrm{E}\!\left[(S^{(-j)} - b)^2\right] \le \mathrm{E}\!\left[(S - b)^2\right] \le 88\delta \qquad \text{for every } j \in [n].$$

**Symmetry reduction to $b = 0$:** If $b = 1$, replace $F$ by $\tilde{F} := 1 - F$ (which replaces $f$ by $-f$, $G_j$ by $-G_j$, $\mu_F$ by $1 - \mu_F$, $Z$ by $1 - Z$, $S$ by $1 - S$, leaving $\Delta_j$, $E_{0,j}^{\mathrm{in}}$, $E_{0,j}$, $p_j$, $q_j$, $r_j$, and $\delta$ unchanged, and replacing $b = 1$ by $\tilde{b} = 0$). If we obtain $\tilde{h}_j \colon \{\pm 1\}^{|I_j|} \to \{0, 1\}$ with $\mathrm{E}[(\tilde{F} - \mathrm{OR}_0(\tilde{h}_1, \dots, \tilde{h}_n))^2] \le K\delta$, then setting $h_j := 1 - \tilde{h}_j$ gives $\mathrm{AND}_0(h_1, \dots, h_n) = 1 - \mathrm{OR}_0(\tilde{h}_1, \dots, \tilde{h}_n)$ and $\mathrm{E}[(F - \mathrm{AND}_0(h_1, \dots, h_n))^2] \le K\delta$.

So assume $b = 0$. For each $j \in [n]$, partition $E_{0,j}^c$ into three disjoint events:
$$B_j^+ := \{A_j(X_j) \ge 3/4\}, \qquad B_j^- := \{A_j(X_j) \le -3/4\}, \qquad M_j := E_{0,j}^c \setminus (B_j^+ \cup B_j^-).$$
(Note $B_j^+ \cup B_j^- \subseteq E_{0,j}^c$ because $|A_j(X_j)| \le 4\eta = 1/50 < 3/4$ on $E_{0,j}$.)

We bound each bad event:
1. **Medium residuals $M_j$:** Whenever $X_j \in M_j$ and $X'_j \in E_{0,j}^{\mathrm{in}}$, we have $|G_j(X_j) - G_j(x_j^0)| > 2\eta$ and $|G_j(X'_j) - G_j(x_j^0)| \le \eta$, so $\Delta_j = |G_j(X_j) - G_j(X'_j)| > 2\eta - \eta = \eta$; also $\Delta_j \le |A_j(X_j)| + |m_j - G_j(x_j^0)| + |G_j(x_j^0) - G_j(X'_j)| < 3/4 + 2\eta + \eta = 3/4 + 3/200 < 7/8$. Thus $\Delta_j \in (\eta, 7/8)$. By independence and $\Pr[X'_j \in E_{0,j}^{\mathrm{in}}] \ge 1 - (p_j + q_j) > 1/2$, we get $\frac{1}{2}\Pr[M_j] \le q_j$, so by Lemma 1,
   $$\sum_{j=1}^n \Pr[M_j] \le 2\sum_{j=1}^n q_j \le 1{,}280{,}000\,\delta.$$
2. **Negative large residuals $B_j^-$:** Set $E_0^{(-j)} := \bigcap_{i \ne j} E_{0,i}$ and $Z^{(-j)} := \mu_F + m_j + \sum_{i \ne j} G_i(X_i)$, so $Z(X) = Z^{(-j)} + A_j(X_j)$ and $Z^{(-j)}$ conditioned on $E_0^{(-j)}$ has the law of $S^{(-j)}$. On $E_j^- := B_j^- \cap E_0^{(-j)} \cap \{|Z^{(-j)}| \le 1/4\}$, we have $Z(X) \le 1/4 - 3/4 = -1/2$, hence $d(Z(X))^2 \ge 1/4$. By independence, $\Pr[E_0^{(-j)}] \ge \Pr[E_0] > 1/8$, and Markov's inequality $\Pr[|S^{(-j)}| > 1/4] \le 16\,\mathrm{E}[(S^{(-j)})^2] \le 1408\delta < 1/2$, we get $\Pr[E_j^-] = \Pr[B_j^-]\Pr[E_0^{(-j)}]\Pr[|S^{(-j)}| \le 1/4] \ge \frac{1}{16}\Pr[B_j^-]$. Since the events $E_j^-$ are pairwise disjoint across $j$ (each has $j$ as the unique index outside $E_{0,i}$),
   $$\frac{1}{64}\sum_{j=1}^n \Pr[B_j^-] \le \sum_{j=1}^n \mathrm{E}\!\left[d(Z(X))^2 \mathbf{1}_{E_j^-}\right] \le \delta \implies \sum_{j=1}^n \Pr[B_j^-] \le 64\,\delta.$$
3. **Pairs of positive large residuals:** Since $B_j^+ \subseteq E_{0,j}^c$, we have $\Pr[B_j^+] \le r_j \le p_j + q_j$. Using Lemmas 1 and 3,
   $$\sum_{1 \le i < j \le n} \Pr[B_i^+ \cap B_j^+] \le \sum_{i < j} (p_i + q_i)(p_j + q_j) \le \sum_{i < j} p_i p_j + \Bigl(\sum_{i=1}^n p_i + \sum_{i=1}^n q_i\Bigr)\sum_{j=1}^n q_j \le 2048\delta + 2\cdot 640{,}000\delta = 1{,}282{,}048\,\delta.$$

Now define $h_j(X_j) := \mathbf{1}[A_j(X_j) \ge 3/4] = \mathbf{1}_{B_j^+}$ for each $j \in [n]$, and let $H := \mathrm{OR}_0(h_1, \dots, h_n)$. Set
$$E_{\mathrm{bad}} := \bigcup_{j=1}^n M_j \;\cup\; \bigcup_{j=1}^n B_j^- \;\cup\; \bigcup_{1 \le i < j \le n} (B_i^+ \cap B_j^+), \qquad E_j^+ := B_j^+ \cap E_0^{(-j)}.$$
Every sample point $X \in \{\pm 1\}^m$ belongs to $E_0$, or to some $E_j^+$, or to $E_{\mathrm{bad}}$ (if $X \notin E_0$ and no coordinate lies in $M_j \cup B_j^-$, then the nonempty set $\{j : X_j \in E_{0,j}^c\}$ consists solely of indices with $X_j \in B_j^+$, giving either a single $j$ with $X \in E_j^+$ or at least two indices with $X \in E_{\mathrm{bad}}$). Moreover $E_0, E_1^+, \dots, E_n^+$ are pairwise disjoint.

We bound $\mathrm{E}[(F - H)^2]$ on each piece:
- **On $E_{\mathrm{bad}}$:** $(F - H)^2 \le 1$, contributing at most
  $$\Pr[E_{\mathrm{bad}}] \le (1{,}280{,}000 + 64 + 1{,}282{,}048)\delta = 2{,}562{,}112\,\delta.$$
- **On $E_0$:** Here $H = 0$. If $|Z(X)| \le 1/4$ and $F(X) = 1$, then $(F - Z)^2 \ge 9/16 > 1/4$, so $(F - 0)^2 \le 4(F - Z)^2$. Meanwhile $\Pr[E_0 \cap \{|Z(X)| > 1/4\}] = \Pr[E_0]\Pr[|S| > 1/4] \le 16\,\mathrm{E}[S^2] \le 1408\delta$. Thus
  $$\mathrm{E}\!\left[(F - H)^2 \mathbf{1}_{E_0}\right] \le 4\,\mathrm{E}\!\left[(F - Z)^2 \mathbf{1}_{E_0}\right] + 1408\,\delta.$$
- **On $E_j^+$:** Here $H = 1$ and $Z(X) = Z^{(-j)} + A_j(X_j)$ with $A_j(X_j) \ge 3/4$. If $|Z^{(-j)}| \le 1/4$, then $Z(X) \ge 1/2$, so $F(X) = 0$ implies $(F - Z)^2 \ge 1/4$, hence $(F - 1)^2 \le 4(F - Z)^2$. Meanwhile, by independence,
  $$\Pr[E_j^+ \cap \{|Z^{(-j)}| > 1/4\}] = \Pr[B_j^+]\Pr[E_0^{(-j)}]\Pr[|S^{(-j)}| > 1/4] \le \Pr[B_j^+] \cdot 16\,\mathrm{E}[(S^{(-j)})^2] \le 1408\delta\,\Pr[B_j^+].$$
  Summing over $j \in [n]$ and using $\sum_{j=1}^n \Pr[B_j^+] \le \sum_{j=1}^n r_j \le 1.005$ gives
  $$\sum_{j=1}^n \mathrm{E}\!\left[(F - H)^2 \mathbf{1}_{E_j^+}\right] \le 4\sum_{j=1}^n \mathrm{E}\!\left[(F - Z)^2 \mathbf{1}_{E_j^+}\right] + 1416\,\delta.$$

Combining all three bounds and using pairwise disjointness of $E_0, E_1^+, \dots, E_n^+$ yields
$$\mathrm{E}\!\left[(F - H)^2\right] \le 4\,\mathrm{E}\!\left[(F - Z)^2\right] + (2{,}562{,}112 + 1408 + 1416)\delta \le 2{,}564{,}940\,\delta \le K\delta.$$

Multiplying by $4$, in every case we obtain Boolean functions $h_1, \dots, h_n$ such that either $\|f - \mathrm{OR}_j(h_j)\|_2^2 \le K\epsilon$ or $\|f - \mathrm{AND}_j(h_j)\|_2^2 \le K\epsilon$ with $K = 64{,}000{,}000$. This proves Conjecture 9.2 and, a fortiori, Conjecture 9.1. $\blacksquare$
