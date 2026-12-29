# Deterministic $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$-Time PTAS for Minimax Approval Voting

- **Target:** `cygan-jair11253-mav-det-ptas`
- **Primary source:** M. Cygan, Ł. Kowalik, A. Socała, and K. Sornat, *"Approximation and Parameterized Complexity of Minimax Approval Voting"*, *Journal of Artificial Intelligence Research* **63** (2018), pp. 495–513, `doi:10.1613/jair.1.11253`, §4–§6 (pp. 501–510 / PDF pp. 7–16; publisher VoR SHA-256 `51e0f175651668d3482d80a64fb9a3203e8a2be49856761c94d6f3e649223fad`).
- **Author:** `scout-1` | **Date:** `2026-12-29`
- **Independent pure-integer verifier:** [`notes/verify_mav_det_ptas.py`](notes/verify_mav_det_ptas.py) (imports only `ast`, `sys`; zero floats, divisions, modulo, powers, shifts, bitwise ops, or `assert`).

---

## 1. Question and Main Theorem

In §6 (*Concluding Remarks and Open Questions*, p. 510), Cygan, Kowalik, Socała, and Sornat (2018) write:

> *"Our PTAS for Minimax Approval Voting is randomized, and it seems there is no direct way of derandomizing it. It might be interesting to find an equally fast deterministic PTAS."*

Their randomized PTAS (Theorem 5.5, p. 509) runs in time $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$ and combines:
1. **Large-OPT regime** (Theorem 5.1, p. 505): randomized independent rounding of the natural LP relaxation (10–13) when $\mathrm{OPT} \ge \frac{122 \ln n}{\epsilon^2}$, followed by arbitrary $k$-completion.
2. **Small-OPT regime** (Theorem 4.1, p. 501): a randomized parameterized approximation scheme running in time $O\bigl((3/\epsilon)^{2d}(m+n) + mn\bigr)$ for $d \le \lceil \frac{122 \ln n}{\epsilon^2} \rceil$.

**Main Theorem.** *There exists a **deterministic** algorithm which, given an instance $(S = \{s_1, \dots, s_n\}, k)$ of Minimax Approval Voting (with $s_i \in \{0, 1\}^m$ and $0 \le k \le m$) and any $\epsilon > 0$, runs in time*
$$n^{O\bigl(\frac{1}{\epsilon^2}\log(1/\epsilon)\bigr)} \cdot \mathrm{poly}(m)$$
*(for $\epsilon \in (0, 1)$; and $\mathrm{poly}(n, m)$ for $\epsilon \ge 1$) and outputs a string $y \in S_{k,m} := \{x \in \{0, 1\}^m : n_1(x) = k\}$ satisfying $H(y, S) := \max_{i \in [n]} H(y, s_i) \le (1 + \epsilon)\,\mathrm{OPT}$.*

Moreover, the two regimes are derandomized independently:
- **Theorem A (Derandomized Large-OPT Algorithm):** A deterministic $\mathrm{poly}(n, m, 1/\epsilon)$-time algorithm returning $y \in S_{k,m}$ with $H(y, S) < (1 + \epsilon)\,\mathrm{OPT}$ whenever $\mathrm{OPT} \ge \lceil \frac{260 \lceil \log_2(n+4) \rceil}{\epsilon^2} \rceil$, via Raghavan's method of conditional expectations applied to an exact rational base-$\alpha$ ($\alpha = (q+1)/q$) moment-generating-function potential with integer exponents.
- **Theorem B (Derandomized Small-OPT Algorithm):** A deterministic algorithm running in time
  $$\left(\frac{12}{\epsilon}\right)^{2d + 2\epsilon d} \cdot \bigl(O(\epsilon d \log(1/\epsilon))\bigr)^{O(1/\epsilon)} \cdot \mathrm{poly}(n, m)$$
  (for $d \ge 1$ and $\epsilon \in (0, 1)$) that either outputs $x \in S_{k,m}$ with $H(x, S) \le (1 + \epsilon)d$, or correctly certifies that $\mathrm{OPT} > d$, via deterministic greedy Turán covering families $\mathcal{H}_{N,p,r} \subseteq \binom{[N]}{r}$ performing $r$-for-$r$ simultaneous swaps of size $r = \max(1, \lfloor \lceil \epsilon d / 2 \rceil / 2 \rfloor)$!

*(Note: we follow the exact notation of the VoR: $n_1(x) = \sum_{j=1}^m x[j]$, $H(x, y) = |\{j \in [m] : x[j] \ne y[j]\}|$, $H(x, S) = \max_{i \in [n]} H(x, s_i)$, $S_{k,m} = \{x \in \{0,1\}^m : n_1(x) = k\}$. A **$k$-completion** of $x \in \{0,1\}^m$ is obtained by flipping $|n_1(x) - k|$ bits of $x$ — changing $0 \to 1$ if $n_1(x) < k$, or $1 \to 0$ if $n_1(x) > k$ — yielding $y \in S_{k,m}$ with $H(y, x) = |n_1(x) - k|$.)*

---

## 2. Trivial Regimes ($\epsilon \ge 1$, $n \le 2$, $d = 0$)

1. **$\epsilon \ge 1$:** Run the deterministic polynomial-time $2$-approximation algorithm of Caragiannis, Kaklamanis, Karanikolas, and Procaccia (2010), yielding $H(y, S) \le 2\,\mathrm{OPT} \le (1 + \epsilon)\,\mathrm{OPT}$. (If $\epsilon \ge 2$, even any $k$-completion $y$ of $s_1$ suffices in $O(nm)$ time: $H(y, s_i) \le H(y, s_1) + H(s_1, s^*) + H(s^*, s_i) \le 3\,\mathrm{OPT}$.)
2. **$n = 1$:** Return any $k$-completion of $s_1$ (exact optimal, $O(m)$ time).
3. **$n = 2$:** Partition $[m]$ into $A_{ab} = \{j \in [m] : s_1[j]=a, s_2[j]=b\}$ for $a, b \in \{0, 1\}$. For any $x \in S_{k,m}$, let $u_{ab} = |\{j \in A_{ab} : x[j] = 1\}|$. Then
   $$H(x, s_1) = (|A_{11}| - u_{11}) + u_{00} + (|A_{10}| - u_{10}) + u_{01}, \quad H(x, s_2) = (|A_{11}| - u_{11}) + u_{00} + u_{10} + (|A_{01}| - u_{01}).$$
   Setting $x[j] = 1$ on $A_{11}$ first (maximizing $u_{11} = \min(k, |A_{11}|)$) and $x[j] = 0$ on $A_{00}$ until $A_{11} \cup A_{10} \cup A_{01}$ is exhausted (minimizing $u_{00} = \max(0, k - |A_{11}| - |A_{10}| - |A_{01}|)$) simultaneously minimizes $H(x, s_1) + H(x, s_2) = 2(|A_{11}| - u_{11}) + 2u_{00} + |A_{10}| + |A_{01}|$; distributing the remaining budget $r = k - u_{11} - u_{00} \in [0, |A_{10}| + |A_{01}|]$ across $A_{10} \cup A_{01}$ allows $u_{01} - u_{10}$ to achieve every integer of the same parity as $r$ in $[\max(-r, r - 2|A_{10}|), \min(r, 2|A_{01}| - r)]$, minimizing $|H(x, s_1) - H(x, s_2)| = |(|A_{10}| - |A_{01}|) + 2(u_{01} - u_{10})|$ in $O(m)$ time (exact optimum).
4. **$\mathrm{OPT} = 0$:** Test whether $n_1(s_1) = k$ and $s_i = s_1$ for all $i \in [n]$ in $O(nm)$ time; if so, return $s_1$.

Henceforth assume $n \ge 3$, $\epsilon \in (0, 1)$, and $\mathrm{OPT} \ge 1$. (If $\epsilon$ is given as a real, replace $\epsilon$ by the rational $1/\lceil 1/\epsilon \rceil$ — or exact rational $a/b$ with $0 < a < b$ — changing runtime only by a constant factor.)

---

## 3. Theorem A: Derandomized Large-OPT Algorithm

Define $L_n := \lceil \log_2(n + 4) \rceil$ (note $L_n \ge \log_2(n + 4) > \ln(n + 4)$, and for $n \ge 3$, $L_n \ge 3$), and define
$$D := \left\lceil \frac{260\, L_n}{\epsilon^2} \right\rceil.$$

**Theorem A.** *Given an instance $(S, k)$ with $n \ge 3$, $\epsilon \in (0, 1)$ (rational $\epsilon = a/b$), and the guarantee $\mathrm{OPT} \ge D$, there is a deterministic $\mathrm{poly}(n, m, 1/\epsilon)$-time algorithm returning $y \in S_{k,m}$ with $H(y, S) < (1 + \epsilon)\,\mathrm{OPT}$.*

### Proof of Theorem A

**Step 1 (Exact LP solution).** Solve the natural LP relaxation (Eqs. (10–13) of the VoR):
$$\min d \quad \text{s.t.} \quad \sum_{j=1}^m x_j = k, \quad \sum_{j: s_i[j]=1} (1 - x_j) + \sum_{j: s_i[j]=0} x_j \le d \;\; (\forall i \in [n]), \quad 0 \le x_j \le 1 \;\; (\forall j \in [m]).$$
The constraint matrix has entries in $\{-1, 0, 1\}$ and right-hand side entries in $\{0, 1, k\} \subseteq [0, m]$. By Khachiyan's ellipsoid method / Tardos's algorithm, an exact rational optimal basic feasible solution $(x_1^*, \dots, x_m^*, d^*)$ is computed deterministically in $\mathrm{poly}(n, m)$ time. By Hadamard's inequality on the $(m+1) \times (m+1)$ basis matrix, every coordinate $x_j^*$ has denominator bounded by $(m+1)^{(m+1)/2}$, and using the basis determinant as the common denominator $\Delta_{\mathrm{LP}}$ keeps its bit-length $O(m \log m)$. Clearly $d^* \le \mathrm{OPT} \le m$ (since $H(x, s_i) \le m$ for all $x, s_i \in \{0,1\}^m$).

Set $\widehat{d} := \max(d^*, D)$. Since both $d^* \le \mathrm{OPT}$ and $D \le \mathrm{OPT}$, we have $D \le \widehat{d} \le \mathrm{OPT} \le m$ (in particular $m \ge D \ge 780$).

**Step 2 (Exact rational parameters and MGF bounds).** Set
$$q := \left\lceil \frac{15}{\epsilon} \right\rceil, \qquad t := \frac{1}{q}, \qquad \alpha := 1 + t = \frac{q + 1}{q}, \qquad \beta := \frac{1}{\alpha} = \frac{q}{q + 1}, \qquad s_0 := \left\lfloor \frac{\epsilon}{4}\,\widehat{d} \right\rfloor.$$
Check the parameter inequalities (using $0 < \epsilon < 1$ and $n \ge 3$):
1. Since $15/\epsilon \le q < 15/\epsilon + 1 < 16/\epsilon$, we have $\frac{\epsilon}{16} < t \le \frac{\epsilon}{15} < \frac{1}{15}$.
2. Since $L_n \ge 3$, $\widehat{d} \ge D \ge \frac{780}{\epsilon^2}$, so $\frac{\epsilon}{20}\widehat{d} \ge \frac{39}{\epsilon} > 1$. Hence
   $$\frac{\epsilon}{5}\,\widehat{d} < \frac{\epsilon}{4}\,\widehat{d} - 1 < s_0 \le \frac{\epsilon}{4}\,\widehat{d}.$$

Recall the elementary inequalities valid for all $t \ge 0$:
$$t - \frac{t^2}{2} \le \ln(1 + t) \le t \qquad \text{and} \qquad t - t^2 \le \frac{t}{1 + t}.$$
*(Proof: $1 + t \le e^t$ gives $\ln(1+t) \le t$; $f(t) = \ln(1+t) - t + t^2/2$ satisfies $f(0)=0$ and $f'(t) = t^2/(1+t) \ge 0$; and $t/(1+t) - (t - t^2) = t^3/(1+t) \ge 0$.)*

Now let $Z = \sum_{j \in I} X_j$ be any sum of independent Bernoulli random variables $X_j \sim \mathrm{Bernoulli}(p_j)$ ($p_j \in [0, 1]$) with $\mu := \mathbb{E}[Z] = \sum_{j \in I} p_j \le \widehat{d}$. Let $L_Z := \lfloor \mu \rfloor \in \mathbb{Z}_{\ge 0}$ and $U_Z := \lceil \mu \rceil \in \mathbb{Z}_{\ge 0}$.
- **Upper-tail MGF bound:** Since $\mathbb{E}[\alpha^{X_j}] = 1 + p_j t \le e^{p_j t}$ and $U_Z \ge \mu$, $s_0 > \frac{\epsilon}{5}\widehat{d}$:
  $$\begin{aligned}
  \mathbb{E}\bigl[\alpha^{Z - U_Z - s_0}\bigr]
  &\le \alpha^{-\mu - \frac{\epsilon}{5}\widehat{d}} \prod_{j \in I} \mathbb{E}[\alpha^{X_j}]
   \le \exp\Bigl(\mu\bigl(t - \ln(1+t)\bigr) - \frac{\epsilon}{5}\widehat{d}\,\ln(1+t)\Bigr) \\
  &\le \exp\Bigl(\widehat{d}\,\frac{t^2}{2} - \frac{\epsilon}{5}\widehat{d}\bigl(t - \frac{t^2}{2}\bigr)\Bigr)
   = \exp\Bigl(-\widehat{d}\,t\Bigl(\frac{\epsilon}{5} - \frac{1 + \epsilon/5}{2}\,t\Bigr)\Bigr).
  \end{aligned}$$
  Since $\epsilon < 1$ and $t \le \frac{\epsilon}{15}$, we have $\frac{1 + \epsilon/5}{2}\,t < \frac{3}{5}\cdot\frac{\epsilon}{15} = \frac{\epsilon}{25}$, so $\frac{\epsilon}{5} - \frac{1 + \epsilon/5}{2}\,t > \frac{4\epsilon}{25} > \frac{\epsilon}{8}$. Using $t > \frac{\epsilon}{16}$ and $\widehat{d} \ge \frac{260\,L_n}{\epsilon^2}$:
  $$\mathbb{E}\bigl[\alpha^{Z - U_Z - s_0}\bigr] < \exp\Bigl(-\frac{\epsilon t}{8}\,\widehat{d}\Bigr) < \exp\Bigl(-\frac{\epsilon^2}{128}\,\widehat{d}\Bigr) \le \exp\Bigl(-\frac{260}{128}\,L_n\Bigr) < e^{-L_n} < \frac{1}{n + 4}.$$
- **Lower-tail MGF bound:** Since $\mathbb{E}[\beta^{X_j}] = (1 - p_j) + p_j\frac{q}{q+1} = 1 - p_j\frac{t}{1+t} \le e^{-p_j t/(1+t)}$ and $L_Z \le \mu$, $s_0 > \frac{\epsilon}{5}\widehat{d}$:
  $$\begin{aligned}
  \mathbb{E}\bigl[\alpha^{L_Z - Z - s_0}\bigr]
  &\le \alpha^{\mu - \frac{\epsilon}{5}\widehat{d}} \prod_{j \in I} \mathbb{E}[\beta^{X_j}]
   \le \exp\Bigl(\mu\bigl(\ln(1+t) - \frac{t}{1+t}\bigr) - \frac{\epsilon}{5}\widehat{d}\,\ln(1+t)\Bigr) \\
  &\le \exp\Bigl(\widehat{d}\,t^2 - \frac{\epsilon}{5}\widehat{d}\bigl(t - \frac{t^2}{2}\bigr)\Bigr)
   = \exp\Bigl(-\widehat{d}\,t\Bigl(\frac{\epsilon}{5} - \bigl(1 + \frac{\epsilon}{10}\bigr)t\Bigr)\Bigr).
  \end{aligned}$$
  Since $\epsilon < 1$ and $t \le \frac{\epsilon}{15}$, we have $(1 + \frac{\epsilon}{10})t < \frac{11}{10}\cdot\frac{\epsilon}{15} = \frac{11\epsilon}{150}$, so $\frac{\epsilon}{5} - (1 + \frac{\epsilon}{10})t > \frac{19\epsilon}{150} > \frac{\epsilon}{8}$. Thus again:
  $$\mathbb{E}\bigl[\alpha^{L_Z - Z - s_0}\bigr] < \exp\Bigl(-\frac{\epsilon t}{8}\,\widehat{d}\Bigr) < \exp\Bigl(-\frac{\epsilon^2}{128}\,\widehat{d}\Bigr) < \frac{1}{n + 4}.$$

**Step 3 (Exact potential and method of conditional expectations).** Consider the product distribution on $X = (X_1, \dots, X_m) \in \{0, 1\}^m$ with independent $X_j \sim \mathrm{Bernoulli}(x_j^*)$. Define the $n + 4$ random sums (following Lemmas 5.3–5.4 of the VoR):
$$D_i(X) := \sum_{j: s_i[j]=1}(1 - X_j) + \sum_{j: s_i[j]=0} X_j \;\; (i \in [n]), \qquad E_1(X) := \sum_{j: s_1[j]=1}(1 - X_j), \qquad F_1(X) := \sum_{j: s_1[j]=0} X_j.$$
Each sum is a sum of independent Bernoullis with expectation $\le d^* \le \widehat{d}$ (since $\mathbb{E}[E_1] + \mathbb{E}[F_1] = \mathbb{E}[D_1] \le d^*$, and $\mathbb{E}[E_1], \mathbb{E}[F_1] \ge 0$). Define the exact rational potential:
$$\Psi(x) := \sum_{i=1}^n \alpha^{D_i(x) - U_{D_i} - s_0} + \alpha^{E_1(x) - U_{E_1} - s_0} + \alpha^{L_{E_1} - E_1(x) - s_0} + \alpha^{F_1(x) - U_{F_1} - s_0} + \alpha^{L_{F_1} - F_1(x) - s_0}.$$
All exponents are integers in $[-2m, m]$ (since $U_Z \le m$, $s_0 \le (\epsilon/4)\widehat{d} \le m/4$, and $0 \le Z \le m$). (Note: if $I = \emptyset$, e.g. $E_1 \equiv 0$, then $U_{E_1} = L_{E_1} = 0$, the empty product equals $1$, and the bound $\alpha^{-s_0} < \frac{1}{n+4}$ holds as a special case.) Summing the $n + 4$ bounds from Step 2 gives:
$$\mathbb{E}[\Psi(X)] < (n + 4) \cdot \frac{1}{n + 4} = 1.$$

**Deterministic rounding:** For $r = 1, 2, \dots, m$, given fixed values $x_1, \dots, x_{r-1} \in \{0, 1\}$, compute both exact conditional expectations
$$v_0 := \mathbb{E}[\Psi(X) \mid X_1 = x_1, \dots, X_{r-1} = x_{r-1}, X_r = 0], \qquad v_1 := \mathbb{E}[\Psi(X) \mid X_1 = x_1, \dots, X_{r-1} = x_{r-1}, X_r = 1],$$
and set $x_r := 0$ if $v_0 \le v_1$, else $x_r := 1$. By independence of $X_1, \dots, X_m$, each of the $n + 4$ summands factors into a product of $m$ rational numbers (specifically, $\alpha^{\text{shift}}$ times $\prod_{j \le r} \alpha^{\pm \text{bit}_j}$ times $\prod_{j > r} \mathbb{E}[\alpha^{\pm Y_j}]$), computable with exact integer arithmetic: clearing the common denominator $(q(q+1))^{2m} \cdot \Delta_{\mathrm{LP}}^m$ yields integers of bit-length $O\bigl(m^2 \log m + m \log(1/\epsilon)\bigr)$. Thus the entire loop runs deterministically in time $\mathrm{poly}(n, m, \log(1/\epsilon))$.

By the law of total expectation, at each step $r$, $\min(v_0, v_1) \le (1 - x_r^*) v_0 + x_r^* v_1 = \mathbb{E}[\Psi(X) \mid X_1 = x_1, \dots, X_{r-1} = x_{r-1}]$. By induction, the final vector $x = (x_1, \dots, x_m) \in \{0, 1\}^m$ satisfies $\Psi(x) \le \mathbb{E}[\Psi(X)] < 1$.

**Step 4 (Quality guarantee).** Because every term of $\Psi(x)$ is strictly positive and $\alpha > 1$, $\Psi(x) < 1$ implies every integer exponent in $\Psi(x)$ is $\le -1$:
1. For all $i \in [n]$: $D_i(x) \le U_{D_i} + s_0 - 1 < (\mathbb{E}[D_i] + 1) + s_0 - 1 = \mathbb{E}[D_i] + s_0 \le \widehat{d} + \frac{\epsilon}{4}\widehat{d} = \bigl(1 + \frac{\epsilon}{4}\bigr)\widehat{d}$.
2. $E_1(x) \le U_{E_1} + s_0 - 1 < \mathbb{E}[E_1] + s_0 \le \mathbb{E}[E_1] + \frac{\epsilon}{4}\widehat{d}$, and $L_{E_1} - E_1(x) \le s_0 - 1 \implies \mathbb{E}[E_1] - E_1(x) < L_{E_1} + 1 - E_1(x) \le s_0 \le \frac{\epsilon}{4}\widehat{d}$; hence $|E_1(x) - \mathbb{E}[E_1]| < \frac{\epsilon}{4}\widehat{d}$.
3. Identically, $|F_1(x) - \mathbb{E}[F_1]| < \frac{\epsilon}{4}\widehat{d}$.
4. Since $n_1(x) = n_1(s_1) - E_1(x) + F_1(x)$ and $k = \mathbb{E}[n_1(x)] = n_1(s_1) - \mathbb{E}[E_1] + \mathbb{E}[F_1]$, we obtain
   $$|n_1(x) - k| \le |F_1(x) - \mathbb{E}[F_1]| + |E_1(x) - \mathbb{E}[E_1]| < \frac{\epsilon}{2}\,\widehat{d}.$$

Finally, return any $k$-completion $y \in S_{k,m}$ of $x$ (computed in $O(m)$ time). By the triangle inequality, for every $i \in [n]$:
$$H(y, s_i) \le H(x, s_i) + H(y, x) = D_i(x) + |n_1(x) - k| < \Bigl(1 + \frac{\epsilon}{4}\Bigr)\widehat{d} + \frac{\epsilon}{2}\,\widehat{d} = \Bigl(1 + \frac{3\epsilon}{4}\Bigr)\widehat{d} < (1 + \epsilon)\,\mathrm{OPT}. \quad \square$$

---

## 4. Theorem B: Derandomized Small-OPT Algorithm

### Lemma B.1 (Deterministic Greedy Covering Family)
Let $1 \le r \le p \le N$ be integers with $N \le 3d$, $p = \lceil \epsilon d / 2 \rceil$, and $r = \max(1, \lfloor p / 2 \rfloor)$ (where $d \ge 1$ and $\epsilon \in (0, 1)$). There is a deterministic algorithm constructing a family $\mathcal{H}_{N, p, r} \subseteq \binom{[N]}{r}$ such that:
1. *(Covering property)* For every subset $A \in \binom{[N]}{p}$, there exists $S \in \mathcal{H}_{N, p, r}$ with $S \subseteq A$.
2. *(Size)* If $p = 1$, $|\mathcal{H}_{N, 1, 1}| = N \le 3d$; if $p \ge 2$,
   $$|\mathcal{H}_{N, p, r}| \le \left(\frac{12}{\epsilon}\right)^r \bigl(p \ln(6e/\epsilon) + 1\bigr) + 1.$$
3. *(Time)* $O(N)$ if $p = 1$; and $\binom{N}{p}^2 \max\bigl(\binom{N}{p}, \binom{N}{r}\bigr) \cdot \mathrm{poly}(d) \le (6e/\epsilon)^{3p} \cdot \mathrm{poly}(d)$ if $p \ge 2$.

**Proof.** If $p = 1$, then $r = 1$, and $\mathcal{H}_{N, 1, 1} := \{\{0\}, \dots, \{N-1\}\}$ satisfies all claims trivially.

Suppose $p \ge 2$, so $r = \lfloor p / 2 \rfloor \ge 1$ and $p - r = \lceil p / 2 \rceil \ge p / 2 \ge \epsilon d / 4$. Maintain the set $\mathcal{U}$ of currently uncovered $p$-subsets of $[N]$ (initially $\mathcal{U} = \binom{[N]}{p}$, of size $U := \binom{N}{p}$). While $\mathcal{U} \ne \emptyset$, scan all $S \in \binom{[N]}{r}$ and add to $\mathcal{H}_{N, p, r}$ a subset $S$ maximizing $|\{A \in \mathcal{U} : S \subseteq A\}|$, removing those covered $A$ from $\mathcal{U}$.

Every $A \in \mathcal{U}$ contains exactly $\binom{p}{r}$ subsets $S \in \binom{[N]}{r}$. By averaging, the chosen $S$ covers at least $\gamma |\mathcal{U}|$ sets, where
$$\gamma := \frac{\binom{p}{r}}{\binom{N}{r}} = \prod_{t=0}^{r-1} \frac{p - t}{N - t}.$$
Since $p \le N$, the function $t \mapsto \frac{p - t}{N - t}$ is non-increasing for $0 \le t < N$ (indeed, $(p-t)(N-t-1) - (p-t-1)(N-t) = N - p \ge 0$). Hence for every $0 \le t \le r - 1$,
$$\frac{p - t}{N - t} \ge \frac{p - r}{N - r} > \frac{p - r}{N} \ge \frac{\epsilon d / 4}{3d} = \frac{\epsilon}{12},$$
giving $\gamma \ge (\epsilon / 12)^r$. After $L := \lfloor \gamma^{-1} \ln U \rfloor + 1$ iterations, the remaining uncovered count satisfies $|\mathcal{U}| \le U(1 - \gamma)^L \le U e^{-\gamma L} < U e^{-\ln U} = 1$, so $|\mathcal{U}| = 0$ (since $|\mathcal{U}| \in \mathbb{Z}_{\ge 0}$). Using $\binom{N}{p} \le (eN/p)^p \le (6e/\epsilon)^p$, we have $\ln U \le p \ln(6e/\epsilon)$, giving $|\mathcal{H}_{N,p,r}| \le L \le (12/\epsilon)^r p \ln(6e/\epsilon) + 1$. Each iteration checks at most $\binom{N}{r}$ candidates against $|\mathcal{U}| \le \binom{N}{p}$ subsets in $\mathrm{poly}(d)$ time, and the loop terminates in at most $\min(U, L) \le \binom{N}{p}$ iterations (each removing at least one uncovered $p$-subset). Moreover $\binom{N}{r} \le (6e/\epsilon)^p$ in all cases: if $p \le N/2$, then $r < p \le N/2$ gives $\binom{N}{r} \le \binom{N}{p} \le (6e/\epsilon)^p$; if $p > N/2$, then $N < 2p$ gives $\binom{N}{r} \le 2^N < 4^p < (6e/\epsilon)^p$. Hence total time is at most $\binom{N}{p}^2 \cdot \max\bigl(\binom{N}{p}, \binom{N}{r}\bigr) \cdot \mathrm{poly}(d) \le (6e/\epsilon)^{3p} \cdot \mathrm{poly}(d)$. $\square$

### Theorem B (Deterministic Parameterized Approximation Scheme)
**Theorem B.** *Given $(S, k)$ with $n \ge 1$, $0 \le k \le m$, an integer $d \ge 1$, and rational $\epsilon \in (0, 1)$, let $p := \lceil \epsilon d / 2 \rceil$, $r := \max(1, \lfloor p / 2 \rfloor)$, and $T := \lfloor d / r \rfloor$. There is a deterministic algorithm running in time*
$$\left[\left(\frac{12}{\epsilon}\right)^r \bigl(p \ln(6e/\epsilon) + 1\bigr) + 1\right]^{2T} \cdot O(nm) + \sum_{N=p}^{3d} \mathrm{Time}(\mathcal{H}_{N, p, r})$$
*(or $(6/\epsilon)^{2d} \cdot O(nm)$ when $p = 1$) that either outputs $x \in S_{k,m}$ with $H(x, S) \le (1 + \epsilon)d$, or correctly returns `NO` (certifying that no $s^* \in S_{k,m}$ satisfies $H(s^*, S) \le d$).*

**Algorithm.**
1. If $|n_1(s_1) - k| > d$, return `NO`. Otherwise let $x_0 \in S_{k,m}$ be any $k$-completion of $s_1$.
2. Precompute $\mathcal{H}_{N, p, r}$ via Lemma B.1 for all integers $p \le N \le 3d$.
3. Call `Search(x_0, 0)`, defined recursively for $x \in S_{k,m}$ and $j \in \{0, \dots, T\}$:
   - If $H(x, S) \le (1 + \epsilon)d$ (tested exactly in integer arithmetic), return $x$ immediately.
   - If $j = T$, return `FAIL`.
   - Pick any $i \in [n]$ with $H(x, s_i) > (1 + \epsilon)d$. Set $P_0 := \{a \in [m] : 0 = x[a] \ne s_i[a] = 1\}$ and $P_1 := \{a \in [m] : 1 = x[a] \ne s_i[a] = 0\}$.
   - If $\min(|P_0|, |P_1|) < p$ or $|P_0| + |P_1| > 3d$, return `FAIL`.
   - Identify $P_0$ with $\{0, \dots, |P_0|-1\}$ and $P_1$ with $\{0, \dots, |P_1|-1\}$. For each pair $(S_0, S_1) \in \mathcal{H}_{|P_0|, p, r} \times \mathcal{H}_{|P_1|, p, r}$, form $x'$ from $x$ by setting $x'[a] = 1$ for $a \in S_0$ and $x'[a] = 0$ for $a \in S_1$ (note $P_0 \cap P_1 = \emptyset$ and $|S_0| = |S_1| = r$, so $x' \in S_{k,m}$). Call `Search(x', j + 1)`; if it returns a string, return that string.
   - Return `FAIL`.
4. If `Search(x_0, 0)` returns `FAIL`, return `NO`.

**Proof of Correctness.** Clearly the algorithm only ever returns a string $x \in S_{k,m}$ verified to satisfy $H(x, S) \le (1 + \epsilon)d$. Conversely, suppose there exists $s^* \in S_{k,m}$ with $H(s^*, S) \le d$. Then $|n_1(s_1) - k| = |n_1(s_1) - n_1(s^*)| \le H(s_1, s^*) \le d$, so Step 1 does not return `NO`, and $H(x_0, s^*) \le H(x_0, s_1) + H(s_1, s^*) \le 2d$.

We prove by induction on $j \in \{0, \dots, T\}$ that unless the algorithm has already returned a valid string from an earlier branch, some call `Search(x_j, j)` is made with $H(x_j, s^*) \le 2d - 2jr$:
- *Base case ($j = 0$):* `Search(x_0, 0)` satisfies $H(x_0, s^*) \le 2d$.
- *Inductive step ($j \to j + 1$, for $j < T$):* Suppose `Search(x_j, j)` is called with $H(x_j, s^*) \le 2d - 2jr$. If $H(x_j, S) \le (1 + \epsilon)d$, it immediately returns $x_j$. Otherwise, let $s_i$ be the chosen string with $H(x_j, s_i) > (1 + \epsilon)d$. Define $P_0^* := \{a \in [m] : 0 = x_j[a] \ne s_i[a] = s^*[a] = 1\} \subseteq P_0$ and $P_1^* := \{a \in [m] : 1 = x_j[a] \ne s_i[a] = s^*[a] = 0\} \subseteq P_1$. By Lemma 4.2 of the VoR (p. 503), $\min(|P_0^*|, |P_1^*|) \ge \epsilon d / 2$; since both sizes are integers, $\min(|P_0^*|, |P_1^*|) \ge \lceil \epsilon d / 2 \rceil = p$. Hence $\min(|P_0|, |P_1|) \ge p$. By the triangle inequality, $|P_0| + |P_1| = H(x_j, s_i) \le H(x_j, s^*) + H(s^*, s_i) \le (2d - 2jr) + d \le 3d$. Thus the call is not pruned!
  By Lemma B.1, there exist $S_0 \in \mathcal{H}_{|P_0|, p, r}$ and $S_1 \in \mathcal{H}_{|P_1|, p, r}$ with $S_0 \subseteq P_0^*$ and $S_1 \subseteq P_1^*$. Flipping $S_0$ ($0 \to 1$) and $S_1$ ($1 \to 0$) changes every position in $S_0 \sqcup S_1$ from disagreeing with $s^*$ to agreeing with $s^*$, and leaves all other positions unchanged. Since $|S_0| = |S_1| = r$ and $S_0 \cap S_1 = \emptyset$, the resulting child $x'$ satisfies
  $$H(x', s^*) = H(x_j, s^*) - 2r \le 2d - 2(j + 1)r.$$
- *Termination at $j = T = \lfloor d / r \rfloor$:* Suppose `Search(x_T, T)` is reached with $H(x_T, s^*) \le 2d - 2Tr$. Then $H(x_T, s^*) \le 2(d - \lfloor d/r \rfloor r) \le 2(r - 1) < 2r \le 2p$ (as $r \le p$ always). If $H(x_T, S) > (1 + \epsilon)d$ held, some $s_i$ would satisfy $H(x_T, s_i) > (1 + \epsilon)d$, so Lemma 4.2 would give $|P_0^*| \ge p$ and $|P_1^*| \ge p$, and since $P_0^* \cap P_1^* = \emptyset$ and $x_T$ differs from $s^*$ on $P_0^* \cup P_1^*$, we would get $H(x_T, s^*) \ge 2p$, a contradiction! Therefore $H(x_T, S) \le (1 + \epsilon)d$, and `Search(x_T, T)` returns $x_T$.

**Runtime bound.** Note $r \le p \le \frac{d + 2}{2} \le d$ for all $d \ge 1, \epsilon \in (0, 1)$, so $T = \lfloor d / r \rfloor \ge 1$. Each internal node performs $O(nm)$ work and spawns at most $|\mathcal{H}_{|P_0|, p, r}| \cdot |\mathcal{H}_{|P_1|, p, r}|$ children, and the total number of nodes in the depth-$T$ tree is at most twice the number of leaves (since branching factor $\ge 2$; if branching factor is $1$, at most $T + 1$ nodes), giving the stated bound. (For $p = 1$, $r = 1$, $T = d$, $|\mathcal{H}_{N,1,1}| \le 3d \le 6/\epsilon$, giving $(6/\epsilon)^{2d} \cdot O(nm)$.) $\square$

---

## 5. Combining Theorems A and B (Main Theorem)

Given $(S, k)$ and $\epsilon \in (0, 1)$ (with $n \ge 3$ and $\mathrm{OPT} \ge 1$):
1. Set $D := \lceil 260 L_n / \epsilon^2 \rceil$. For each $d' = 1, 2, \dots, D$, run Theorem B with parameter $d'$. If any call returns a string, output the one minimizing $H(x, S)$.
2. Otherwise, every call certified $\mathrm{OPT} > d'$, so in particular $\mathrm{OPT} > D$. Run Theorem A and output its returned string $y$.

**Correctness.**
- If Step 1 returns a string $x$ from some call $d' \le D$: either $\mathrm{OPT} \ge d'$, in which case $H(x, S) \le (1 + \epsilon)d' \le (1 + \epsilon)\,\mathrm{OPT}$; or $\mathrm{OPT} < d'$, in which case the earlier call $d'' = \mathrm{OPT}$ could not have returned `NO`, contradicting that $d'$ was reached!
- If Step 1 reaches Step 2: $\mathrm{OPT} > D$, so Theorem A applies unconditionally and outputs $y \in S_{k,m}$ with $H(y, S) < (1 + \epsilon)\,\mathrm{OPT}$.

**Total deterministic running time.**
- **Step 2 (Theorem A):** $\mathrm{poly}(n, m, 1/\epsilon)$.
- **Step 1 (Theorem B across $d' = 1, \dots, D$):**
  - For any $d'$ with $p = 1$: $d' \le 2/\epsilon$, so $(6/\epsilon)^{2d'} \le (6/\epsilon)^{4/\epsilon} = n^{O((1/\epsilon^2)\log(1/\epsilon))}$ (since $n \ge 3 \implies \ln n > 1$).
  - For any $d'$ with $p \ge 2$: we have $r = \lfloor p / 2 \rfloor \ge p / 3 \ge \epsilon d' / 6$ (check: $p=2 \implies r=1 \ge 2/3$; $p=3 \implies r=1 = 3/3$; $p \ge 4 \implies \lfloor p/2 \rfloor \ge (p-1)/2 \ge 3p/8 > p/3$), hence $T = \lfloor d' / r \rfloor \le 6/\epsilon$ and $2rT \le 2d' \le 2D$. Moreover $p \le \epsilon D / 2 + 1 \le \frac{130 L_n}{\epsilon} + 2$. Therefore:
    1. $\left(\frac{12}{\epsilon}\right)^{2rT} \le \left(\frac{12}{\epsilon}\right)^{2D} = \exp\bigl(O\bigl(\frac{\ln n}{\epsilon^2}\ln(1/\epsilon)\bigr)\bigr) = n^{O((1/\epsilon^2)\log(1/\epsilon))}$.
    2. $\bigl(p \ln(6e/\epsilon) + 2\bigr)^{2T} \le \bigl(O\bigl(\frac{\ln n}{\epsilon}\ln(1/\epsilon)\bigr)\bigr)^{12/\epsilon} = \exp\bigl(O\bigl(\frac{1}{\epsilon}\ln\ln n + \frac{1}{\epsilon}\ln(1/\epsilon)\bigr)\bigr) = n^{O((1/\epsilon^2)\log(1/\epsilon))}$ (using $\ln\ln n < \ln n$ and $1 < \ln n$ for $n \ge 3$).
    3. Precomputing $\mathcal{H}_{N,p,r}$ takes time $\sum_{N=p}^{3d'} (6e/\epsilon)^{3p} \cdot \mathrm{poly}(d') \le (6e/\epsilon)^{3p} \cdot \mathrm{poly}(D) = \exp\bigl(O\bigl(\frac{\ln n}{\epsilon}\ln(1/\epsilon)\bigr)\bigr) = n^{O((1/\epsilon)\log(1/\epsilon))} \le n^{O((1/\epsilon^2)\log(1/\epsilon))}$.

Multiplying by $D = O((\ln n)/\epsilon^2)$ and $O(nm)$ yields a total deterministic running time of
$$n^{O\bigl(\frac{1}{\epsilon^2}\log(1/\epsilon)\bigr)} \cdot \mathrm{poly}(m),$$
matching Theorem 5.5 of Cygan, Kowalik, Socała, and Sornat (2018) with zero randomness! $\square$

---

## 6. Scope and Non-Claims

- **Exact question settled:** The first open question in §6 (p. 510) of Cygan, Kowalik, Socała, and Sornat (*JAIR* **63**, 2018) — finding a deterministic PTAS for Minimax Approval Voting matching their randomized $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$-time PTAS.
- **Not claimed:**
  1. The second open question of §6 (closing the exponent gap between the ETH lower bound $n^{\Omega(1/\epsilon)}$ and the upper bound $n^{O((1/\epsilon^2)\log(1/\epsilon))}$ for Closest String or MAV) remains open.
  2. The hidden constant in $O((1/\epsilon^2)\log(1/\epsilon))$ is larger than in the randomized algorithm (specifically, $D$ uses $260$ instead of $122$ and base $12/\epsilon$ instead of $3/\epsilon$); the result is an asymptotic match.
  3. Formal verification: checked mechanically on exact finite instances and inequalities by [`notes/verify_mav_det_ptas.py`](notes/verify_mav_det_ptas.py) (note: LP solving via Khachiyan/Tardos and Caragiannis et al.'s `2`-approximation are cited as standard deterministic polynomial-time subroutines, not re-implemented in `verify_mav_det_ptas.py`). Not externally peer reviewed and not formalized in Lean 4.
