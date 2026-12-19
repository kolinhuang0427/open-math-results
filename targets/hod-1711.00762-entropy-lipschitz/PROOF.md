# Tight $\Theta(1/\sqrt{N})$ Lipschitz Bound for Spectral Entropy (`arXiv:1711.00762v1`, Open Problem 3)

## Target Statement

Primary source: Rani Hod, *Improved Lower Bounds for the Fourier Entropy/Influence Conjecture via Lexicographic Functions*, `arXiv:1711.00762v1` (`cs.CC`, `math.CO`, 2 November 2017), `FEI_lb.tex`.

For a Boolean function $f : \{0, 1\}^n \to \{-1, 1\}$ ($N = 2^n$) with Fourier coefficients $\hat{f}(S) = 2^{-n} \sum_{x \in \{0,1\}^n} f(x)(-1)^{x \cdot S}$, the *spectral entropy* (Fourier entropy) is
$$H[f] = \sum_{S \subseteq [n]} \hat{f}(S)^2 \log_2 \frac{1}{\hat{f}(S)^2}$$
(with the convention $0 \log_2(1/0) = 0$).

Lemma `lem:entropy-distance` (`FEI_lb.tex` L1268) proved $|H[f] - H[g]| \le 12n/\sqrt{N}$ whenever $f, g$ differ on a single input, and the Remark (L1345–1384) exhibited Niho's function showing $\max_{d_H(f,g)=1} |H[f] - H[g]| > \frac{8}{3\sqrt{N}}$ for $n \equiv 0 \pmod 4$, $n \ge 8$.

**Open Problem 3 (`FEI_lb.tex` L1421–1425).** *One remaining gap worth closing is the asymptotic behavior of the Lipschitz constant for the spectral entropy. Recall that Niho's function gave a lower bound of $\Omega(1/\sqrt{N})$, whereas the upper bound provided by Lemma `lem:entropy-distance` is $O(n/\sqrt{N})$. We believe the upper bound is not tight.*

## Main Results

**Theorem 1.** Let $n \ge 1$, $N = 2^n$, and let $f, g : \{0, 1\}^n \to \{-1, 1\}$ be Boolean functions differing on a single input $x_0 \in \{0, 1\}^n$. Then
$$|H[f] - H[g]| < \frac{9}{\sqrt{N}},$$
and for all $n \ge 2$,
$$|H[f] - H[g]| \le \frac{16}{e \ln 2 \cdot \sqrt{N}} + \frac{1}{N} < \frac{9}{\sqrt{N}}.$$
*(Note: $\frac{16}{e \ln 2} \approx 8.4918$. Combined with the Niho lower bound $> \frac{8}{3\sqrt{N}}$ for $n \equiv 0 \pmod 4$, $n \ge 8$, this settles the asymptotic Lipschitz constant as $\Theta(1/\sqrt{N})$, pinning the asymptotic constant inside $[\frac{8}{3}, \frac{16}{e\ln 2}] \approx [2.667, 8.492]$.)*

**Corollary 2.** For every $n \ge 1$ and all $f, g : \{0, 1\}^n \to \{-1, 1\}$ with $\epsilon = \Pr_{x \in \{0,1\}^n}[f(x) \ne g(x)]$,
$$|H[f] - H[g]| \le 9\epsilon\sqrt{N}$$
(with strict inequality whenever $f \ne g$, improving the corollary bound $< 12\epsilon n\sqrt{N}$ of `arXiv:1711.00762v1` L1343 by a factor of $\frac{4}{3} n$).

---

## Proof of Theorem 1

For $n = 1$ ($N = 2$), every Boolean function on $\{0, 1\}$ is either constant or $\pm x_1$ (a single Fourier coefficient of magnitude $1$), so $H[f] = H[g] = 0$ and the bound holds trivially. Assume henceforth $n \ge 2$ ($N \ge 4$).

### Step 1: Reduction to odd integers $a_S$

Shifting the domain by $x \mapsto x \oplus x_0$ multiplies each $\hat{f}(S)$ and $\hat{g}(S)$ by $(-1)^{x_0 \cdot S} \in \{-1, 1\}$, leaving $H[f]$ and $H[g]$ unchanged; so assume $x_0 = 0^n$. By symmetry between $f$ and $g$, it suffices to upper-bound $H[f] - H[g]$ assuming $f(0^n) = -1$ and $g(0^n) = +1$ (if $f(0^n) = +1, g(0^n) = -1$, replace both $f, g$ by $-f, -g$, which preserves $H[f]$ and $H[g]$).

Then $g = f + 2 \cdot \mathbf{1}_{0^n}$, so $\hat{g}(S) = \hat{f}(S) + \frac{2}{N}$ for every $S \subseteq [n]$. Set
$$a_S = N \hat{f}(S) + 1 = N \hat{g}(S) - 1,$$
so $\hat{f}(S) = \frac{a_S - 1}{N}$ and $\hat{g}(S) = \frac{a_S + 1}{N}$. Since $N \hat{f}(S) = \sum_{x \in \{0,1\}^n} f(x)(-1)^{x \cdot S}$ is a sum of $N = 2^n$ (even) terms in $\{-1, 1\}$, each $N \hat{f}(S)$ is even and therefore every $a_S$ is an **odd integer**.

By Parseval's identity, $\sum_S (a_S - 1)^2 = \sum_S (a_S + 1)^2 = N^2$. Subtracting and adding these two equations yields
$$\sum_{S \subseteq [n]} a_S = 0 \qquad \text{and} \qquad \sum_{S \subseteq [n]} a_S^2 = N(N - 1). \tag{1}$$

### Step 2: Exact entropy-difference formula and remainder $e(a)$

Define $\varphi : \mathbb{R} \to \mathbb{R}$ by $\varphi(t) = 2 t^2 \log_2 |t|$ for $t \ne 0$ and $\varphi(0) = 0$, and define $\psi(a) = \varphi(a + 1) - \varphi(a - 1)$. Note that $\varphi$ is even, so $\psi$ is **odd** ($\psi(-a) = -\psi(a)$). Since $\sum_S \hat{f}(S)^2 = \sum_S \hat{g}(S)^2 = 1$,
$$H[f] = \sum_S \frac{(a_S - 1)^2}{N^2} \bigl(2n - 2\log_2|a_S - 1|\bigr) = 2n - \frac{1}{N^2} \sum_S \varphi(a_S - 1),$$
and similarly $H[g] = 2n - \frac{1}{N^2} \sum_S \varphi(a_S + 1)$. Hence
$$H[f] - H[g] = \frac{1}{N^2} \sum_{S \subseteq [n]} \psi(a_S). \tag{2}$$

For every odd integer $a \ge 1$, define the remainder
$$e(a) = \psi(a) - 8a \log_2 a - \frac{4a}{\ln 2}.$$
**Claim.** *We have $e(1) = 8 - \frac{4}{\ln 2} \in (0, 4)$, and for every real $a > 1$,*
$$e(a) = \frac{4}{\ln 2} \sum_{j=1}^\infty \frac{1}{j(4j^2 - 1)\, a^{2j - 1}}.$$
*In particular, $0 < e(a) < 1$ for every $a \ge 3$.*

*Proof of Claim.* At $a = 1$, $\psi(1) = \varphi(2) - \varphi(0) = 8$ and $8 \cdot 1 \cdot \log_2 1 = 0$, so $e(1) = 8 - \frac{4}{\ln 2}$. Since $\frac{1}{2} < \ln 2 < 1$ (as $e^{1/2} < 2 < e$), we have $4 < \frac{4}{\ln 2} < 8$, hence $0 < e(1) < 4$.

For any $a > 1$, let $u = 1/a \in (0, 1)$. Using $\ln(a \pm 1) = \ln a + \ln(1 \pm u)$ and $(1+u)^2 - (1-u)^2 = 4u$:
$$\begin{aligned}
e(a) &= \frac{2}{\ln 2}\Bigl[(a+1)^2\ln(a+1) - (a-1)^2\ln(a-1) - 4a\ln a - 2a\Bigr] \\
&= \frac{2a^2}{\ln 2}\Bigl[(1+u)^2\ln(1+u) - (1-u)^2\ln(1-u) - 2u\Bigr] \\
&= \frac{2a^2}{\ln 2}\Bigl[(1+u^2)\bigl(\ln(1+u)-\ln(1-u)\bigr) + 2u\bigl(\ln(1+u)+\ln(1-u)\bigr) - 2u\Bigr].
\end{aligned}$$
Substituting the absolutely convergent power series (for $|u| < 1$)
$$\ln(1+u) - \ln(1-u) = 2\sum_{j=0}^\infty \frac{u^{2j+1}}{2j+1}, \qquad \ln(1+u) + \ln(1-u) = -2\sum_{j=1}^\infty \frac{u^{2j}}{2j},$$
we obtain
$$(1+u^2)\bigl(\ln(1+u)-\ln(1-u)\bigr) + 2u\bigl(\ln(1+u)+\ln(1-u)\bigr) - 2u = 2\sum_{j=1}^\infty u^{2j+1}\left(\frac{1}{2j+1} + \frac{1}{2j-1} - \frac{1}{j}\right).$$
Since $\frac{1}{2j+1} + \frac{1}{2j-1} - \frac{1}{j} = \frac{4j}{4j^2 - 1} - \frac{1}{j} = \frac{1}{j(4j^2 - 1)}$ and $a^2 u^{2j+1} = a^{-(2j-1)}$, this gives
$$e(a) = \frac{4}{\ln 2} \sum_{j=1}^\infty \frac{1}{j(4j^2 - 1)\, a^{2j - 1}} > 0.$$
Finally, for $a \ge 3$, we have $a^{2j-1} \ge 3$ and $\frac{1}{j(4j^2 - 1)} \le \frac{1}{4j^2 - 1} = \frac{1}{2}\!\left(\frac{1}{2j-1} - \frac{1}{2j+1}\right)$ for every $j \ge 1$, so telescoping yields
$$e(a) \le \frac{4}{3\ln 2} \sum_{j=1}^\infty \frac{1}{2}\!\left(\frac{1}{2j-1} - \frac{1}{2j+1}\right) = \frac{2}{3\ln 2} < 1,$$
where the last inequality holds because $3\ln 2 = \ln 8 > 2 = \ln(e^2)$ (as $e < 2.72 \implies e^2 < 7.4 < 8$). $\square$

### Step 3: Cancellation of the $\log_2 \sqrt{N}$ term and pointwise upper bound

Since $\psi$ and $a \mapsto 8a\log_2|a| + \frac{4a}{\ln 2}$ are both odd, we have $\psi(a) = 8a\log_2|a| + \frac{4a}{\ln 2} + \operatorname{sgn}(a)\,e(|a|)$ for every odd integer $a$. Subtracting the linear term $\bigl(4n + \frac{4}{\ln 2}\bigr) a_S$ from each summand in (2) (valid by $\sum_S a_S = 0$ from (1)) and setting $t_S = a_S / \sqrt{N}$ (so $\log_2|a_S| - \frac{n}{2} = \log_2|t_S|$) gives
$$H[f] - H[g] = \frac{1}{N^2} \sum_{S \subseteq [n]} \left(\operatorname{sgn}(a_S)\, e(|a_S|) + \frac{8\sqrt{N}}{\ln 2}\, t_S \ln |t_S|\right). \tag{3}$$

Recall two elementary inequalities valid for all $s > 0$:
- $s \ln(1/s) \le \frac{1}{e}$ (the function $s \mapsto -s\ln s$ is strictly concave on $(0, \infty)$ with unique critical point $s = 1/e$, where its value is $1/e$);
- $s \ln s \le \frac{s^2}{e}$ (applying the preceding inequality to $1/s$ gives $\frac{1}{s}\ln s \le \frac{1}{e}$, and multiplying by $s^2 > 0$ yields $s\ln s \le \frac{s^2}{e}$).

We now bound each summand $r(a_S) := \operatorname{sgn}(a_S)\, e(|a_S|) + \frac{8\sqrt{N}}{\ln 2}\, t_S \ln |t_S|$ in (3) across the three exhaustive cases for odd $a_S$:
1. **$a_S = 1$:** $r(1) = e(1) + 8 \cdot 1 \cdot \log_2(1/\sqrt{N}) = e(1) - 4n < 4 - 4n \le 0$.
2. **$a_S \le -1$:** $\operatorname{sgn}(a_S) e(|a_S|) = -e(|a_S|) < 0$, and writing $s = -t_S > 0$, we have $t_S \ln|t_S| = s \ln(1/s) \le \frac{1}{e}$. Thus $r(a_S) < \frac{8\sqrt{N}}{e \ln 2}$.
3. **$a_S \ge 3$:** By the Claim, $e(a_S) < 1$, and $t_S \ln t_S \le \frac{t_S^2}{e}$. Thus $r(a_S) < 1 + \frac{8\sqrt{N}}{e \ln 2}\, t_S^2$.

Substituting into (3) and using $|\{S : a_S \ge 3\}| \le N$, $|\{S : a_S \le -1\}| \le N$, and $\sum_{a_S \ge 3} t_S^2 \le \frac{1}{N} \sum_S a_S^2 = N - 1 < N$ (from (1)):
$$H[f] - H[g] \le \frac{1}{N^2}\left(N \cdot 1 + \frac{8\sqrt{N}}{e \ln 2} \sum_{a_S \le -1} 1 + \frac{8\sqrt{N}}{e \ln 2} \sum_{a_S \ge 3} t_S^2\right) < \frac{1}{N} + \frac{16}{e \ln 2 \cdot \sqrt{N}}.$$
For all $n \ge 2$ ($N \ge 4$), $\frac{1}{N} \le \frac{1}{2\sqrt{N}}$. Using $e > 2.718$ and $\ln 2 > 0.693$, we have $e\ln 2 > 1.883574$, so $8.5 \cdot e\ln 2 > 16.01 > 16$, giving $\frac{16}{e\ln 2} < 8.5$. Hence
$$H[f] - H[g] < \frac{8.5 + 0.5}{\sqrt{N}} = \frac{9}{\sqrt{N}}.$$
By symmetry between $f$ and $g$, $|H[f] - H[g]| < \frac{9}{\sqrt{N}}$. $\square$

---

## Proof of Corollary 2

Let $d = \epsilon N = |\{x \in \{0,1\}^n : f(x) \ne g(x)\}|$. If $d = 0$, then $|H[f] - H[g]| = 0$. If $d \ge 1$, form a sequence $f = f_0, f_1, \dots, f_d = g$ in which consecutive functions differ on a single input. By the triangle inequality and Theorem 1,
$$|H[f] - H[g]| \le \sum_{i=1}^d |H[f_{i-1}] - H[f_i]| < d \cdot \frac{9}{\sqrt{N}} = 9\epsilon\sqrt{N}. \qquad \square$$

## Remark on Constant Sharpness

Notice that the relaxation $\sup\{\mathbb{E}[u\log_2|u|] : \mathbb{E}[u] = 0, \mathbb{E}[u^2] \le 1\}$ is attained on a $2$-point distribution at $u \in \{-1/b, b\}$ ($b \approx 3.319$), giving $8 \sup \mathbb{E}[u\log_2|u|] = \max_{b>1} \frac{16 b \log_2 b}{1 + b^2} \approx 7.6491$. Even on $n = 3$ ($N = 8$), exhaustive search gives $\max_{d_H(f,g)=1} |H[f] - H[g]| \cdot \sqrt{8} \approx 6.2704$. Meanwhile, Hod's Niho construction gives $> \frac{8}{3\sqrt{N}} \approx \frac{2.6667}{\sqrt{N}}$ for infinitely many $n$ ($n \equiv 0 \pmod 4$). Thus the upper bound constant $\frac{16}{e\ln 2} \approx 8.4918$ is within $11\%$ of the relaxation optimum and within a factor $3.19$ of the Niho lower bound.

## Exact Verification

`verify.py` (pure Python stdlib using `decimal` at 50 digits of precision and `fractions.Fraction`, zero binary `float`) verifies:
1. All rational inequalities in the proof ($e^{1/2} < 2 < e$, $e^2 < 8$, $e\ln 2 > 1.883574$, $16/(e\ln 2) < 8.5$).
2. The exact formula (2) and the remainder series for $e(a)$ across odd $a \in \{1, 3, 5, \dots, 99\}$ to $10^{-40}$ accuracy, and $0 < e(a) < 1$ for $a \ge 3$.
3. Pointwise validity of the upper bound on $r(a)$ across odd $a \in [-199, 199]$ and $n \in \{2, 3, 4, 6, 8, 12\}$.
4. Exhaustive check over ALL Boolean functions differing in a single input on $n = 1, 2, 3$ (confirming $|H[f] - H[g]| < \frac{16}{e\ln 2\sqrt{N}} + \frac{1}{N} < \frac{9}{\sqrt{N}}$), plus Niho's spectrum for $n = 4, 8, 12, 16$.
5. Prints `PASS`.
