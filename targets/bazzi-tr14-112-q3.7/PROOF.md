# Affirmative Resolution of Bazzi's Question 3.7 (Sharp, Dimension-Free)

**Primary Source:** Louay Bazzi, *"Entropy of weight distributions of small-bias spaces and pseudobinomiality"*, `ECCC TR14-112` (August 23, 2014), §3 Question 3.7 (p. 13); *Chicago Journal of Theoretical Computer Science* 2015, Article 2 (`DOI:10.4086/cjtcs.2015.002`, July 10, 2015), §3 Question 3.7 (p. 16).

## Notation & Conventions

Let $n \ge 1$ be an integer, and let $\mu$ be a probability distribution on $\{0,1\}^n$ (addition is bitwise XOR over $\mathbb{F}_2^n$).
- For $z \in \{0,1\}^n$, $\chi_z(x) = (-1)^{\langle z, x \rangle} = (-1)^{\sum_{i=1}^n z_i x_i}$. The distribution $\mu$ is *$\delta$-biased* if $|\mathbb{E}_{x \sim \mu}[\chi_z(x)]| \le \delta$ for every $z \in \{0,1\}^n \setminus \{0\}$.
- For a nonempty subset $I \subseteq [n]$, $\mu_I$ denotes the marginal distribution on $\{0,1\}^I$: $\mu_I(y) = \sum_{x \in \{0,1\}^n : x_I = y} \mu(x)$. *(Note: Bazzi writes $I \subset [n]$ in Definitions 3.1 and 3.5 to mean nonempty $I \subseteq [n]$ including $I = [n]$, as established by the proof of Lemma 3.2, p. 15, which takes $I = \mathrm{supp}(z)$ for arbitrary nonzero $z \in \{0,1\}^n$. If $I = [n]$ were excluded, the uniform distribution on even-weight strings in $\{0,1\}^n$ for $n \ge 2$ would have $\mu_I = U_I$ on every proper subset $I \subsetneq [n]$—hence $0$-pseudobinomial in entropy on all proper subsets—yet $|\mathbb{E}_\mu[\chi_{1^n}]| = 1$.)*
- For a distribution $\nu$ on $\{0,1\}^k$ and $u \in \{0,1\}^k$, $(\sigma_u \nu)(y) = \nu(y + u)$, and $\overline{\sigma_u \nu}$ denotes its Hamming weight distribution on $[0:k]$: $\overline{\sigma_u \nu}(w) = \sum_{y \in \{0,1\}^k : |y| = w} \nu(y + u)$.
- $\mathrm{bin}_k(w) = \binom{k}{w} 2^{-k}$ for $w \in [0:k]$. Note $\mathrm{bin}_k(w) > 0$ for all $w \in [0:k]$.
- $H(p) = -\sum_{w=0}^k p(w) \lg p(w)$ is Shannon entropy in bits ($\lg = \log_2$, with convention $0 \lg 0 = 0$).
- $h_2(t) = -t \lg t - (1 - t) \lg(1 - t)$ is the binary entropy function on $[0, 1]$ (with $0 \lg 0 = 0$).
- $D_2(p \| q) = \sum_{w=0}^k p(w) \lg\frac{p(w)}{q(w)}$ is base-2 KL divergence (with $0 \lg \frac{0}{q} = 0$ for $q > 0$).
- $H_{\min}(\nu) = \min_{u \in \{0,1\}^k} H(\overline{\sigma_u \nu})$ and $H_{\mathrm{avg}}(\nu) = \mathbb{E}_{u \sim U_k}[H(\overline{\sigma_u \nu})]$.
- $\mu$ is *$\epsilon$-pseudobinomial in the entropy-sense* (Definition 3.5) if $H_{\min}(\mu_I) \ge H(\mathrm{bin}_{|I|}) - \epsilon$ for every nonempty $I \subseteq [n]$.

## Main Theorem

**Theorem.** Let $n \ge 1$ and $\epsilon \ge 0$. Suppose $\mu$ is a probability distribution on $\{0,1\}^n$ such that $H_{\mathrm{avg}}(\mu_I) \ge H(\mathrm{bin}_{|I|}) - \epsilon$ for every nonempty $I \subseteq [n]$ (in particular, this holds whenever $\mu$ is $\epsilon$-pseudobinomial in the entropy-sense, since $H_{\min}(\mu_I) \le H_{\mathrm{avg}}(\mu_I)$). Then for every nonzero $z \in \{0,1\}^n$:
1. **(Exact sharp inequality):**
   $$1 - h_2\!\left(\frac{1 + |\mathbb{E}_{x \sim \mu}[\chi_z(x)]|}{2}\right) \le \epsilon.$$
2. **(Dimension-free closed form):**
   $$\left|\mathbb{E}_{x \sim \mu}[\chi_z(x)]\right| \le \min\!\left(1,\, \sqrt{(2 \ln 2)\,\epsilon}\right).$$
   Hence $\mu$ is $\delta$-biased with $\delta = \min\!\left(1, \sqrt{(2 \ln 2)\,\epsilon}\right)$, independent of $n$.
3. **(Exact sharpness):** For every $n \ge 1$ and every $\epsilon \in [0, 1]$, let $\delta^* \in [0, 1]$ be the unique solution to $1 - h_2\!\left(\frac{1 + \delta^*}{2}\right) = \epsilon$. The distribution $\mu(x) = 2^{-n}(1 + \delta^* (-1)^{x_1})$ is $\epsilon$-pseudobinomial in the entropy-sense and satisfies $\max_{z \neq 0} |\mathbb{E}_\mu[\chi_z]| = \delta^*$. Moreover, as $\epsilon \to 0^+$, $\delta^* / \sqrt{\epsilon} \to \sqrt{2 \ln 2}$.

**Corollary (Unconditional $L_1$-pseudobinomiality from entropy-sense).** Combining part (2) with Bazzi's Corollary 3.6(b), any distribution $\mu$ on $\{0,1\}^n$ that is $\epsilon$-pseudobinomial in the entropy-sense is $\sqrt{(2 \ln 2)\!\left(n \min(1, \sqrt{(2 \ln 2)\epsilon}) + \epsilon\right)}$-pseudobinomial in the $L_1$-sense, with no separate small-bias hypothesis.

## Complete Self-Contained Proof

Fix any nonzero $z \in \{0,1\}^n$, let $I = \{i \in [n] : z_i = 1\}$, let $k = |I| \in \{1, \dots, n\}$, and set $\nu := \mu_I$ on $\{0,1\}^k$. Write $\delta_z := \mathbb{E}_{x \sim \mu}[\chi_z(x)]$. Note that $\delta_z \in [-1, 1]$ and
$$\delta_z = \sum_{x \in \{0,1\}^n} \mu(x) (-1)^{|x_I|} = \sum_{y \in \{0,1\}^k} \left(\sum_{x : x_I = y} \mu(x)\right) (-1)^{|y|} = \sum_{y \in \{0,1\}^k} \nu(y) (-1)^{|y|}.$$

### Lemma 1 (Average entropy deficit equals average KL divergence; cf. Bazzi Lemma 4.2)
$$\mathbb{E}_{u \sim U_k}\!\left[D_2(\overline{\sigma_u \nu} \| \mathrm{bin}_k)\right] = H(\mathrm{bin}_k) - H_{\mathrm{avg}}(\nu).$$

*Proof.* For any distribution $p$ on $[0:k]$, since $\mathrm{bin}_k(w) = \binom{k}{w} 2^{-k} > 0$ for every $w \in [0:k]$ and $0 \lg 0 = 0$:
$$H(\mathrm{bin}_k) - H(p) = \sum_{w=0}^k p(w) \lg p(w) - \sum_{w=0}^k \mathrm{bin}_k(w) \lg \mathrm{bin}_k(w) = \sum_{w=0}^k p(w) \lg \frac{p(w)}{\mathrm{bin}_k(w)} + \sum_{w=0}^k \bigl(p(w) - \mathrm{bin}_k(w)\bigr) \lg \mathrm{bin}_k(w).$$
Set $p = \overline{\sigma_u \nu}$ and take the expectation over $u \sim U_k$. For every $w \in [0:k]$:
$$\mathbb{E}_{u \sim U_k}\!\left[\overline{\sigma_u \nu}(w)\right] = 2^{-k} \sum_{y \in \{0,1\}^k : |y| = w} \sum_{u \in \{0,1\}^k} \nu(y + u) = 2^{-k} \sum_{y \in \{0,1\}^k : |y| = w} \sum_{x \in \{0,1\}^k} \nu(x) = 2^{-k} \binom{k}{w} \cdot 1 = \mathrm{bin}_k(w),$$
using the bijection $u \mapsto x = y + u$ on $\{0,1\}^k$ and $\sum_x \nu(x) = 1$. Thus the second sum vanishes identically, yielding the claimed identity. $\square$

### Lemma 2 (Parity data-processing lower bound on $D_2(p \| \mathrm{bin}_k)$)
For every $k \ge 1$, every $u \in \{0,1\}^k$, letting $p = \overline{\sigma_u \nu}$:
$$D_2(p \| \mathrm{bin}_k) \ge 1 - h_2\!\left(\frac{1 + |\delta_z|}{2}\right).$$

*Proof.* Partition $[0:k]$ into $E = \{w \in [0:k] : w \text{ even}\}$ and $O = \{w \in [0:k] : w \text{ odd}\}$. Since $k \ge 1$, $\sum_{w \in E} \binom{k}{w} - \sum_{w \in O} \binom{k}{w} = (1 - 1)^k = 0$ and $\sum_{w \in E} \binom{k}{w} + \sum_{w \in O} \binom{k}{w} = 2^k$, so $\mathrm{bin}_k(E) = \mathrm{bin}_k(O) = \frac{1}{2}$.

For any $u \in \{0,1\}^k$, substituting $x = y + u$ and using $|x + u| \equiv |x| + |u| \pmod 2$:
$$p(E) - p(O) = \sum_{w=0}^k (-1)^w \overline{\sigma_u \nu}(w) = \sum_{y \in \{0,1\}^k} \nu(y + u) (-1)^{|y|} = \sum_{x \in \{0,1\}^k} \nu(x) (-1)^{|x + u|} = (-1)^{|u|} \delta_z.$$
Since $p(E) + p(O) = 1$, we have $\{p(E), p(O)\} = \left\{\frac{1 + |\delta_z|}{2}, \frac{1 - |\delta_z|}{2}\right\}$.

Now let $\phi(t) := t \lg t$ for $t > 0$ and $\phi(0) := 0$. Then $\phi$ is continuous and convex on $[0, \infty)$ (since $\phi''(t) = \frac{1}{t \ln 2} > 0$ on $(0, \infty)$). Because $\{2\,\mathrm{bin}_k(w)\}_{w \in E}$ are strictly positive weights summing to $1$, Jensen's inequality gives:
$$\sum_{w \in E} p(w) \lg \frac{p(w)}{\mathrm{bin}_k(w)} = \frac{1}{2} \sum_{w \in E} \bigl(2\,\mathrm{bin}_k(w)\bigr)\, \phi\!\left(\frac{p(w)}{\mathrm{bin}_k(w)}\right) \ge \frac{1}{2}\,\phi\!\left(\sum_{w \in E} 2 p(w)\right) = \frac{1}{2}\,\phi(2 p(E)) = p(E) \lg(2 p(E)),$$
which holds equally when $p(E) = 0$ (both sides equal $0$, since $p(w) = 0$ for all $w \in E$). Identically on $O$:
$$\sum_{w \in O} p(w) \lg \frac{p(w)}{\mathrm{bin}_k(w)} \ge p(O) \lg(2 p(O)).$$
Summing the two bounds and using $p(E) + p(O) = 1$ and $h_2(1 - t) = h_2(t)$ yields:
$$D_2(p \| \mathrm{bin}_k) \ge p(E) \lg(2 p(E)) + p(O) \lg(2 p(O)) = 1 + p(E)\lg p(E) + p(O)\lg p(O) = 1 - h_2(p(E)) = 1 - h_2\!\left(\frac{1 + |\delta_z|}{2}\right). \qquad \square$$

### Lemma 3 (Quadratic lower bound on $1 - h_2((1+\delta)/2)$)
For every $\delta \in [-1, 1]$,
$$1 - h_2\!\left(\frac{1 + \delta}{2}\right) \ge \frac{\delta^2}{2 \ln 2}.$$

*Proof.* Observe that for $\delta \in (-1, 1)$:
$$1 - h_2\!\left(\frac{1 + \delta}{2}\right) = \frac{1}{2\ln 2}\Bigl((1 + \delta)\ln(1 + \delta) + (1 - \delta)\ln(1 - \delta)\Bigr).$$
Define $g(\delta) := (1 + \delta)\ln(1 + \delta) + (1 - \delta)\ln(1 - \delta) - \delta^2$, extended continuously to $[-1, 1]$ with $0\ln 0 = 0$. Then $g(0) = 0$, $g'(\delta) = \ln(1 + \delta) - \ln(1 - \delta) - 2\delta$ so $g'(0) = 0$, and for all $\delta \in (-1, 1)$,
$$g''(\delta) = \frac{1}{1 + \delta} + \frac{1}{1 - \delta} - 2 = \frac{2}{1 - \delta^2} - 2 = \frac{2\delta^2}{1 - \delta^2} \ge 0.$$
Thus $g$ is convex on $[-1, 1]$ with $g(0) = g'(0) = 0$, so $g(\delta) \ge 0$ for all $\delta \in [-1, 1]$ (checking endpoints explicitly: $g(\pm 1) = 2\ln 2 - 1 > 0$). Dividing by $2 \ln 2 > 0$ completes the proof. $\square$

### Proof of Main Theorem Parts (1)–(2)
By Lemma 1, hypothesis $H_{\mathrm{avg}}(\mu_I) \ge H(\mathrm{bin}_k) - \epsilon$, and Lemma 2 averaged over $u \sim U_k$:
$$1 - h_2\!\left(\frac{1 + |\delta_z|}{2}\right) \le \mathbb{E}_{u \sim U_k}\!\left[D_2(\overline{\sigma_u \nu} \| \mathrm{bin}_k)\right] = H(\mathrm{bin}_k) - H_{\mathrm{avg}}(\nu) \le \epsilon.$$
This proves (1). Combining (1) with Lemma 3 yields $\delta_z^2 / (2 \ln 2) \le \epsilon$, hence $|\delta_z| \le \sqrt{(2 \ln 2)\epsilon}$. Together with $|\delta_z| \le 1$, this proves (2). *(Remark: an alternative route via Pinsker's inequality $\|\overline{\sigma_u \nu} - \mathrm{bin}_k\|_1^2 \le (2\ln 2) D_2(\overline{\sigma_u \nu} \| \mathrm{bin}_k)$ and $|\delta_z| = |\sum_w (-1)^w (\overline{\sigma_u \nu}(w) - \mathrm{bin}_k(w))| \le \|\overline{\sigma_u \nu} - \mathrm{bin}_k\|_1$ gives (2) directly without Lemma 2 or Lemma 3; Lemma 2 gives the exact sharp inequality (1) as well.)*

### Proof of Sharpness — Part (3)
Let $n \ge 1$ and $\epsilon \in [0, 1]$. The function $\psi(\delta) := 1 - h_2((1+\delta)/2)$ is continuous and strictly increasing on $[0, 1]$ (since $\psi'(\delta) = \frac{1}{2\ln 2}\ln\frac{1+\delta}{1-\delta} > 0$ on $(0,1)$), with $\psi(0) = 0$ and $\psi(1) = 1$, so there is a unique $\delta^* \in [0, 1]$ with $\psi(\delta^*) = \epsilon$.

Define $\mu(x) := 2^{-n}(1 + \delta^* (-1)^{x_1})$ on $\{0,1\}^n$ (i.e., $X_1 \sim \mathrm{Bern}((1+\delta^*)/2)$ with $X_2, \dots, X_n$ independent uniform bits; note $\mu(x) \ge 0$ since $\delta^* \in [0,1]$, and $\sum_x \mu(x) = 1$).
- Clearly $\mathbb{E}_\mu[\chi_{e_1}] = \delta^*$ and $\mathbb{E}_\mu[\chi_z] = 0$ for all $z \notin \{0, e_1\}$, so $\max_{z \neq 0} |\mathbb{E}_\mu[\chi_z]| = \delta^*$.
- For any nonempty $I \subseteq [n]$ with $1 \notin I$, $\mu_I = U_I$, so $H_{\min}(\mu_I) = H(\mathrm{bin}_{|I|}) \ge H(\mathrm{bin}_{|I|}) - \epsilon$.
- For any nonempty $I \subseteq [n]$ with $1 \in I$, write $k = |I| \ge 1$ and assume WLOG $I = \{1, \dots, k\}$. For any $u \in \{0,1\}^k$, let $Y = X_I + u$. Then $Y_1 = X_1 \oplus u_1$ is independent of $(Y_2, \dots, Y_k) \sim U_{k-1}$. Let $S = \sum_{j=2}^k Y_j \sim \mathrm{bin}_{k-1}$ (with $S \equiv 0$ if $k=1$).
  - Flipping $u_2, \dots, u_k$ leaves the distribution of $(Y_1, S)$ unchanged.
  - Flipping $u_1$ replaces $Y_1 + S$ with $(1 - Y_1) + S$, which has the same distribution as $(1 - Y_1) + (k - 1 - S) = k - (Y_1 + S)$ (by symmetry of $\mathrm{bin}_{k-1}$), hence the **exact same** Shannon entropy.
  - Therefore $H(\overline{\sigma_u \mu_I})$ is independent of $u \in \{0,1\}^k$, so $H_{\min}(\mu_I) = H_{\mathrm{avg}}(\mu_I)$.
  - By Lemma 1, $H(\mathrm{bin}_k) - H_{\mathrm{avg}}(\mu_I) = \mathbb{E}_u[D_2(\overline{\sigma_u \mu_I} \| \mathrm{bin}_k)]$. For each $u$, let $P_u$ be the joint distribution of $(Y_1, S)$ and $Q = \mathrm{Bern}(1/2) \otimes \mathrm{bin}_{k-1}$. By the log-sum inequality (same Jensen argument on $\phi(t) = t\lg t$ applied to the fibers $\{(a, s) : a + s = w\}$),
    $$D_2(\overline{\sigma_u \mu_I} \| \mathrm{bin}_k) \le D_2(P_u \| Q) = D_2(\mathrm{Law}(Y_1) \| \mathrm{Bern}(1/2)) = 1 - h_2\!\left(\frac{1 + \delta^*}{2}\right) = \epsilon.$$
  - Hence $H_{\min}(\mu_I) = H_{\mathrm{avg}}(\mu_I) \ge H(\mathrm{bin}_k) - \epsilon$ for all nonempty $I \subseteq [n]$!
- Finally, since $\psi'(\delta) = \frac{1}{2\ln 2}\ln\frac{1+\delta}{1-\delta} = \frac{\delta}{\ln 2} + O(\delta^3)$ as $\delta \to 0^+$, integrating gives $\psi(\delta) = \frac{\delta^2}{2\ln 2}(1 + o(1))$, so $\delta^* / \sqrt{\epsilon} = \delta^* / \sqrt{\psi(\delta^*)} \to \sqrt{2 \ln 2}$ as $\epsilon \to 0^+$. $\square$

### Proof of Corollary
If $\mu$ is $\epsilon$-pseudobinomial in the entropy-sense, part (2) gives that $\mu$ is $\delta$-biased with $\delta = \min(1, \sqrt{(2\ln 2)\epsilon})$. Applying Bazzi's Corollary 3.6(b) directly yields that $\mu$ is $\sqrt{(2\ln 2)(n\delta + \epsilon)}$-pseudobinomial in the $L_1$-sense. $\square$

## What Is NOT Established
- This does **not** resolve the §7 sum-of-spaces conjectures (Conjectures 7.1–7.4 of Bazzi 2014/2015), nor does it construct explicit polynomial-size pseudobinomial sets (the motivating open problem of §1).
- Note that this proof requires the full-set subset $I = [n]$ (consistent with Bazzi's Lemma 3.2); it does not hold if $I$ is restricted to proper subsets $I \subsetneq [n]$ (as witnessed by the even-parity uniform distribution).
- This is a written mathematical proof with pure-exact interval-arithmetic verification (`verify.py`), not peer review and not yet formalized in Lean 4.
