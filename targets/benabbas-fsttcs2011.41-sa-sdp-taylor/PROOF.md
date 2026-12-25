# Proof of Conjecture 5.12 (Benabbas–Chan–Georgiou–Magen, FSTTCS 2011)

## Theorem

Let $t = 2s$ ($s \in \mathbb{N}_0$) be any nonnegative even integer. There exists an explicit constant $\zeta_0(s) > 0$ such that for every $\zeta \in (0, \zeta_0(s))$ and every $\rho^2 \in [\zeta, \zeta + \zeta^3]$, the function
$$D_\zeta(x) := -(\arccos(\kappa_\zeta(x)))'\left(1 - \frac{2\rho^2}{1 + \kappa_\zeta(x)}\right)^{s}, \qquad \kappa_\zeta(x) := \zeta + (1 - \zeta)x,$$
has a convergent power series $D_\zeta(x) = \sum_{n=0}^\infty d_n x^n$ at $x = 0$ with $d_n > 0$ for all $n \ge 0$.

*(In particular, at the endpoint $\rho^2 = \zeta$, we have $d_n > 0$ for all $n \ge 0$, all $s \ge 0$, and all $\zeta \in (0, 1)$.)*

---

## Step 1: Normalization and Binomial Expansion

Assume $\zeta \in (0, \tfrac{1}{4})$ (if $s = 0$, the proof of Step 2 alone gives $d_n > 0$ for all $\zeta \in (0, 1)$ and $n \ge 0$). Set
$$r := \frac{1 - \zeta}{1 + \zeta} \in \left(\tfrac{3}{5}, 1\right), \qquad \delta := 1 - r = \frac{2\zeta}{1 + \zeta} \in \left(\tfrac{8}{5}\zeta, 2\zeta\right), \qquad q := \sqrt{\frac{\delta}{2}} = \sqrt{\frac{\zeta}{1 + \zeta}} \in \left(0, \tfrac{1}{2}\right).$$
Notice that $1 - q^2 = \frac{1}{1+\zeta} \in (\tfrac{4}{5}, 1)$ and $q^2 = \frac{\zeta}{1+\zeta} \in (\tfrac{4}{5}\zeta, \zeta)$.

Since $\kappa_\zeta'(x) = 1 - \zeta$, $1 - \kappa_\zeta(x) = (1 - \zeta)(1 - x)$, and $1 + \kappa_\zeta(x) = (1 + \zeta)(1 + rx)$, we have
$$-(\arccos(\kappa_\zeta(x)))' = \frac{1 - \zeta}{\sqrt{(1 - \zeta)(1 + \zeta)(1 - x)(1 + rx)}} = \sqrt{r}\,(1 - x)^{-1/2}(1 + rx)^{-1/2}.$$
Write $\rho^2 = \zeta + \alpha \zeta^3$ with $\alpha \in [0, 1]$, and define
$$\eta := \frac{2(\rho^2 - \zeta)}{1 + \zeta} = \frac{2\alpha\zeta^3}{1 + \zeta} = \alpha \zeta^2 \delta \in [0, \zeta^2 \delta].$$
Then $\frac{2\rho^2}{1 + \kappa_\zeta(x)} = \frac{\delta + \eta}{1 + rx}$, so
$$D_\zeta(x) = \sqrt{r}\,(1 - x)^{-1/2}(1 + rx)^{-1/2}\left(\left(1 - \frac{\delta}{1 + rx}\right) - \frac{\eta}{1 + rx}\right)^s = \sqrt{r}\left(F_0^{(s)}(x) + E(x)\right),$$
where for each integer $k \ge 0$,
$$F_0^{(k)}(x) := (1 - x)^{-1/2}(1 + rx)^{-1/2}\left(1 - \frac{\delta}{1 + rx}\right)^k = \sum_{n=0}^\infty a_n^{(k)}(\zeta)\, x^n,$$
and
$$E(x) := \sum_{m=1}^s \binom{s}{m} (-\eta)^m (1 + rx)^{-m} F_0^{(s-m)}(x) = \sum_{n=0}^\infty E_n x^n.$$
Since $F_0^{(k)}$ and $(1 + rx)^{-m}$ are analytic on $|x| < 1$ (as $r < 1$), $D_\zeta(x)$ is analytic on $|x| < 1$ and $d_n = \sqrt{r}\,(a_n^{(s)}(\zeta) + E_n)$.

---

## Step 2: Exact Hermite–Gaussian Integral Representation of $a_n^{(k)}(\zeta)$

Recall the physicists' Hermite polynomials $H_n(y) = (-1)^n e^{y^2} \frac{d^n}{dy^n} e^{-y^2}$ and the $L^2(\mathbb{R})$-normalized Hermite functions
$$\psi_n(y) := (2^n n! \sqrt{\pi})^{-1/2} e^{-y^2/2} H_n(y), \qquad \int_{-\infty}^\infty \psi_n(y)^2\,dy = 1.$$
Define the Gaussian moment $M_k := \int_0^\infty v^{2k} e^{-v^2}\,dv = \frac{1}{2}\Gamma(k + \tfrac{1}{2}) = \frac{\sqrt{\pi}}{2}(\tfrac{1}{2})_k$, where $(a)_j := a(a+1)\cdots(a+j-1)$ is the Pochhammer symbol (with $(a)_0 = 1$).

**Lemma 1 (Integral Representation).** For every integer $k \ge 0$, every $\zeta \in (0, 1)$, and every $n \ge 0$,
$$a_n^{(k)}(\zeta) = \frac{\sqrt{\pi}\, r^k}{M_k} \int_0^\infty w^{2k} e^{-(1 - q^2)w^2}\,\psi_n(qw)^2\,dw.$$
In particular, $a_n^{(k)}(\zeta) > 0$ for all $n, k \ge 0$ and $\zeta \in (0, 1)$.

*Proof.* First recall **Mehler's formula** (for $|x| < 1$ and $y \in \mathbb{R}$):
$$\sum_{n=0}^\infty \frac{H_n(y)^2}{2^n n!}\, x^n = \frac{1}{\sqrt{1 - x^2}} \exp\!\left(\frac{2y^2 x}{1 + x}\right). \tag{1}$$
*(Self-contained derivation of (1):)* Substitute the standard Fourier–Gaussian representation $H_n(y) = \frac{(-2i)^n}{\sqrt{\pi}} e^{y^2} \int_{-\infty}^\infty t^n e^{-t^2 + 2iyt}\,dt$ into both factors of $H_n(y)^2$, giving
$$\sum_{n=0}^\infty \frac{H_n(y)^2}{2^n n!} x^n = \frac{e^{2y^2}}{\pi} \iint_{\mathbb{R}^2} e^{-(t^2 + s^2) + 2iy(t + s) - 2xts}\,dt\,ds,$$
justified for $|x| < 1$ by Fubini/Tonelli since $\sum_{n=0}^\infty \frac{|2xts|^n}{n!} = e^{2|xts|} \le e^{|x|(t^2+s^2)}$ and $1 - |x| > 0$. Diagonalize via $u = \frac{t+s}{\sqrt{2}}$, $v = \frac{t-s}{\sqrt{2}}$ (Jacobian $1$, $t^2+s^2 = u^2+v^2$, $2ts = u^2-v^2$):
$$= \frac{e^{2y^2}}{\pi} \left(\int_{-\infty}^\infty e^{-(1+x)u^2 + 2\sqrt{2}\,iyu}\,du\right)\!\left(\int_{-\infty}^\infty e^{-(1-x)v^2}\,dv\right) = \frac{e^{2y^2}}{\sqrt{1 - x^2}} \exp\!\left(-\frac{2y^2}{1 + x}\right) = \frac{1}{\sqrt{1 - x^2}} \exp\!\left(\frac{2y^2 x}{1 + x}\right).$$
Multiplying both sides by $e^{-2y^2}$ gives
$$\frac{1}{\sqrt{1 - x^2}} \exp\!\left(-\frac{2y^2}{1 + x}\right) = e^{-2y^2} \sum_{n=0}^\infty \frac{H_n(y)^2}{2^n n!} x^n. \tag{2}$$

Next, we prove for all $x \in (-1, 1)$ and all $k \ge 0$ that
$$F_0^{(k)}(x) = \frac{1}{\sqrt{r}\, M_k} \int_0^\infty v^{2k} e^{-(1 + \delta/r)v^2} \cdot \frac{1}{\sqrt{1 - x^2}} \exp\!\left(\frac{\delta v^2 x}{r(1 + x)}\right) dv. \tag{3}$$
*(Note $1 + \delta/r = 1/r$ since $r + \delta = 1$.)* Indeed, for real $x \in (-1, 1)$, let $A := 1 + rx > 0$ and expand $F_0^{(k)}(x)$ by the binomial theorem and the Gamma integral $A^{-j-1/2} = \frac{1}{\Gamma(j+1/2)} \int_0^\infty u^{j-1/2} e^{-Au}\,du$:
$$(1 + rx)^{-1/2}\left(1 - \frac{\delta}{1 + rx}\right)^k = \sum_{j=0}^k \binom{k}{j}(-\delta)^j A^{-j-1/2} = \frac{1}{\sqrt{\pi}} \int_0^\infty u^{-1/2} e^{-Au} \sum_{j=0}^k \binom{k}{j} \frac{(-\delta u)^j}{(\tfrac{1}{2})_j}\,du.$$
We claim that for every $z \ge 0$,
$$\sum_{j=0}^k \binom{k}{j} \frac{(-z)^j}{(\tfrac{1}{2})_j} = \frac{e^z}{M_k} \int_0^\infty v^{2k} e^{-v^2} \cos(2v\sqrt{z})\,dv. \tag{4}$$
Check (4) by expanding $\cos(2v\sqrt{z}) = \sum_{j=0}^\infty \frac{(-1)^j (4z)^j v^{2j}}{(2j)!}$ (term-by-term integration justified by Fubini/Tonelli since $\int_0^\infty v^{2k} e^{-v^2} \cosh(2v\sqrt{z})\,dv < \infty$):
$$\frac{1}{M_k} \int_0^\infty v^{2k} e^{-v^2} \cos(2v\sqrt{z})\,dv = \sum_{j=0}^\infty \frac{(k + \tfrac{1}{2})_j}{(2j)!}(-4z)^j = \sum_{j=0}^\infty \frac{(k + \tfrac{1}{2})_j}{(\tfrac{1}{2})_j\, j!}(-z)^j = {}_1F_1\!\left(k + \tfrac{1}{2};\, \tfrac{1}{2};\, -z\right),$$
using $(2j)! = 4^j (\tfrac{1}{2})_j j!$. By **Kummer's transformation** ${}_1F_1(b - a; b; -z) = e^{-z} {}_1F_1(a; b; z)$ with $a = -k$ and $b = \tfrac{1}{2}$,
$${}_1F_1\!\left(k + \tfrac{1}{2};\, \tfrac{1}{2};\, -z\right) = e^{-z} {}_1F_1\!\left(-k;\, \tfrac{1}{2};\, z\right) = e^{-z} \sum_{j=0}^k \binom{k}{j} \frac{(-z)^j}{(\tfrac{1}{2})_j},$$
since $\frac{(-k)_j}{j!} = (-1)^j \binom{k}{j}$. Multiplying by $e^z$ gives (4).

Substituting (4) with $z = \delta u$ into the $u$-integral, note that $e^{-Au} e^{\delta u} = e^{-(1 - \delta + rx)u} = e^{-r(1+x)u}$ (since $1 - \delta = r$). By Fubini's theorem (justified because $\int_0^\infty \int_0^\infty u^{-1/2} e^{-r(1+x)u} v^{2k} e^{-v^2}\,du\,dv < \infty$ for $x > -1$), we swap the integrals and evaluate the inner integral via $u = \tau^2$ ($u^{-1/2}\,du = 2\,d\tau$):
$$\frac{1}{\sqrt{\pi}} \int_0^\infty u^{-1/2} e^{-r(1+x)u} \cos(2v\sqrt{\delta u})\,du = \frac{2}{\sqrt{\pi}} \int_0^\infty e^{-r(1+x)\tau^2} \cos(2v\sqrt{\delta}\,\tau)\,d\tau = \frac{1}{\sqrt{r(1 + x)}} \exp\!\left(-\frac{\delta v^2}{r(1 + x)}\right).$$
Writing $-\frac{\delta v^2}{r(1+x)} = -\frac{\delta v^2}{r} + \frac{\delta v^2 x}{r(1+x)}$, noting $e^{-v^2} e^{-\delta v^2/r} = e^{-v^2/r}$, and multiplying by $(1 - x)^{-1/2}$ yields (3).

Finally, set $w := v / \sqrt{r}$ (so $v = \sqrt{r}\,w$, $dv = \sqrt{r}\,dw$, $v^{2k} = r^k w^{2k}$, and $\frac{\delta v^2}{r} = \delta w^2 = 2q^2 w^2$). Applying (1) with $y = qw$ inside (3):
$$F_0^{(k)}(x) = \frac{r^k}{M_k} \int_0^\infty w^{2k} e^{-w^2} \sum_{n=0}^\infty \frac{H_n(qw)^2}{2^n n!} x^n\,dw.$$
For any fixed $x \in (-1, 1)$, Fubini's theorem justifies exchanging sum and integral: replacing $x$ by $|x| \in [0, 1)$ gives nonnegative terms whose sum integrates to $F_0^{(k)}(|x|) < \infty$ by (3) (and for $x \in [0, 1)$ every term is nonnegative directly). Since $\frac{H_n(qw)^2}{2^n n!} e^{-q^2 w^2} = \sqrt{\pi}\,\psi_n(qw)^2$, extracting $[x^n]$ gives
$$a_n^{(k)}(\zeta) = \frac{\sqrt{\pi}\, r^k}{M_k} \int_0^\infty w^{2k} e^{-(1 - q^2)w^2}\,\psi_n(qw)^2\,dw.$$
Because $\psi_n(qw)$ is a nonzero real polynomial times a positive Gaussian and $q > 0$, we have $a_n^{(k)}(\zeta) > 0$ for all $n, k \ge 0$ and $\zeta \in (0, 1)$. $\square$

---

## Step 3: Self-Contained Wallis and Sonin-Energy Bounds on $\psi_n$

Let $W_m := \frac{(2m)!}{4^m (m!)^2} = \prod_{i=1}^m \frac{2i-1}{2i}$ ($W_0 = 1$).

**Lemma 2 (Elementary Wallis Bounds).** For all integers $m \ge 0$,
$$\frac{1}{\sqrt{4m + 1}} \le W_m \le \frac{1}{\sqrt{2m + 1}}.$$

*Proof.* Both hold with equality at $m = 0$. For the inductive step $m \to m+1$, using $W_{m+1}^2 / W_m^2 = (2m+1)^2 / (2m+2)^2$:
- $(2m+1)^2(4m+5) - (2m+2)^2(4m+1) = 1 > 0$, so $W_{m+1}^2 \ge \frac{1}{4(m+1)+1}$;
- $(2m+1)^2(2m+3) - (2m+2)^2(2m+1) = -(2m+1) < 0$, so $W_{m+1}^2 \le \frac{1}{2(m+1)+1}$. $\square$

The normalized Hermite functions satisfy the harmonic-oscillator ODE
$$\psi_n''(y) + \omega_n(y)^2 \psi_n(y) = 0, \qquad \omega_n(y)^2 := 2n + 1 - y^2,$$
and the ladder identity $\psi_n'(y) = \sqrt{2n}\,\psi_{n-1}(y) - y\,\psi_n(y)$ ($n \ge 1$, with $\psi_0'(y) = -y\psi_0(y)$).

On $[0, \sqrt{n}]$ (where $\omega_n(y)^2 \ge n + 1 > 0$ and $\omega_n'(y) = -y/\omega_n(y) \le 0$), define the two Sonin energies:
$$F_n(y) := \omega_n(y)^2 \psi_n(y)^2 + \psi_n'(y)^2, \qquad E_n(y) := \psi_n(y)^2 + \frac{\psi_n'(y)^2}{\omega_n(y)^2} = \frac{F_n(y)}{\omega_n(y)^2}.$$
Differentiating and using $\psi_n'' = -\omega_n^2 \psi_n$ gives:
$$F_n'(y) = 2\omega_n \omega_n' \psi_n^2 = -2y\,\psi_n(y)^2 \le 0, \qquad E_n'(y) = -\frac{2\omega_n'}{\omega_n^3}\psi_n'(y)^2 = \frac{2y}{\omega_n(y)^4}\psi_n'(y)^2 \ge 0.$$
Hence on $[0, \sqrt{n}]$ (in fact on $[0, \sqrt{2n+1})$), $F_n(y) \le F_n(0)$ and $E_n(y) \ge E_n(0)$.

**Lemma 3 (Bounds on $E_n(0)$, $F_n(0)$, and $\psi_n$).** For all $n \ge 0$:
1. $E_n(0) \ge \frac{1}{4\sqrt{n+1}}$ and $F_n(0) \le \frac{2}{\sqrt{\pi}}\sqrt{n+1}$.
2. For all $n \ge 1$ and all $y \in [0, \sqrt{n}]$: $\psi_n(y)^2 \le \frac{2}{\sqrt{\pi}\sqrt{n+1}}$.
3. For all $n \ge 1$ and any interval $[a, b] \subseteq [0, \sqrt{n}]$ with $b - a \ge \frac{4}{\sqrt{n+1}}$:
   $$\int_a^b \psi_n(y)^2\,dy \ge \frac{b - a}{32\sqrt{n+1}}.$$

*Proof.*
(1) Recall $H_{2m}(0) = (-1)^m \frac{(2m)!}{m!}$ and $H_{2m+1}(0) = 0$.
- If $n = 2m$: $\psi_{2m}'(0) = 0$ and $\psi_{2m}(0)^2 = \frac{W_m}{\sqrt{\pi}}$, so $E_n(0) = \frac{W_m}{\sqrt{\pi}}$ and $F_n(0) = (4m+1)\frac{W_m}{\sqrt{\pi}}$. By Lemma 2, $E_n(0) \ge \frac{1}{\sqrt{\pi}\sqrt{2n+1}} \ge \frac{1}{\sqrt{2\pi}\sqrt{n+1}} > \frac{1}{4\sqrt{n+1}}$, and $F_n(0) \le \frac{2n+1}{\sqrt{\pi}\sqrt{n+1}} \le \frac{2}{\sqrt{\pi}}\sqrt{n+1}$.
- If $n = 2m+1$: $\psi_{2m+1}(0) = 0$ and $\psi_{2m+1}'(0)^2 = 2n\,\psi_{2m}(0)^2 = \frac{2n\,W_m}{\sqrt{\pi}}$, so $F_n(0) = \frac{2n\,W_m}{\sqrt{\pi}}$ and $E_n(0) = \frac{2n}{2n+1}\frac{W_m}{\sqrt{\pi}}$. Since $4m+1 = 2n-1 < 2n+1 \le 2(n+1)$ and $\frac{2n}{2n+1} \ge \frac{2}{3}$, Lemma 2 gives $E_n(0) \ge \frac{2}{3\sqrt{2\pi}\sqrt{n+1}} > \frac{1}{4\sqrt{n+1}}$ (as $18\pi < 57 < 64$), and since $2m+1 = n$, $F_n(0) \le \frac{2n}{\sqrt{\pi}\sqrt{n}} = \frac{2\sqrt{n}}{\sqrt{\pi}} \le \frac{2}{\sqrt{\pi}}\sqrt{n+1}$.

(2) For $n \ge 1$ and $y \in [0, \sqrt{n}]$, $(n+1)\psi_n(y)^2 \le \omega_n(y)^2 \psi_n(y)^2 \le F_n(y) \le F_n(0) \le \frac{2}{\sqrt{\pi}}\sqrt{n+1}$. Divide by $n+1$.

(3) Integration by parts gives $\int_a^b \psi_n'(y)^2\,dy = [\psi_n\psi_n']_a^b - \int_a^b \psi_n\psi_n''\,dy = [\psi_n\psi_n']_a^b + \int_a^b \omega_n^2\psi_n^2\,dy$. Adding $\int_a^b \omega_n^2\psi_n^2\,dy$ to both sides:
$$2(2n+1)\int_a^b \psi_n(y)^2\,dy + |\psi_n(b)\psi_n'(b)| + |\psi_n(a)\psi_n'(a)| \ge \int_a^b F_n(y)\,dy = \int_a^b \omega_n(y)^2 E_n(y)\,dy \ge (b-a)(n+1)E_n(0).$$
By AM–GM, for any $y \in [a, b]$, $|\psi_n(y)\psi_n'(y)| \le \frac{\omega_n(y)^2\psi_n(y)^2 + \psi_n'(y)^2}{2\omega_n(y)} = \frac{F_n(y)}{2\omega_n(y)} \le \frac{F_n(0)}{2\sqrt{n+1}} = \frac{(2n+1)E_n(0)}{2\sqrt{n+1}}$. Rearranging and dividing by $2(2n+1)$ (using $\frac{n+1}{2n+1} \ge \frac{1}{2}$):
$$\int_a^b \psi_n(y)^2\,dy \ge \left(\frac{b-a}{4} - \frac{1}{2\sqrt{n+1}}\right) E_n(0).$$
Since $b - a \ge \frac{4}{\sqrt{n+1}}$, we have $\frac{1}{2\sqrt{n+1}} \le \frac{b-a}{8}$, so $\int_a^b \psi_n(y)^2\,dy \ge \frac{b-a}{8} E_n(0) \ge \frac{b-a}{32\sqrt{n+1}}$ by part (1). $\square$

---

## Step 4: Two-Sided Bounds on $a_n^{(k)}(\zeta)$

Assume $\zeta \in (0, \tfrac{1}{4})$ (so $r \in (\tfrac{3}{5}, 1)$, $q \in (0, \tfrac{1}{2})$, $1 - q^2 \in (\tfrac{4}{5}, 1)$, and $q^2 \in (\tfrac{4}{5}\zeta, \zeta)$).

**Lemma 4 (Upper Bound).** For all integers $0 \le k \le s$ and all $n \ge 0$,
$$0 < a_n^{(k)}(\zeta) \le \frac{A_s}{\sqrt{n+1}}, \qquad A_s := 2^{s+2} + 2(4(s+1))^s.$$

*Proof.* For $n = 0$, $a_0^{(k)}(\zeta) = [x^0] F_0^{(k)}(x) = (1 - \delta)^k = r^k \le 1 < A_s$. For $n \ge 1$, split the integral of Lemma 1 at $w_0 := \sqrt{n}/q$:
- On $[0, w_0]$: Lemma 3(2) gives $\sqrt{\pi}\,\psi_n(qw)^2 \le \frac{2}{\sqrt{n+1}}$. Since $r^k \le 1$ and $1 - q^2 > \tfrac{4}{5} > \tfrac{1}{2}$,
  $$\frac{r^k}{M_k} \int_0^{w_0} w^{2k} e^{-(1-q^2)w^2} \frac{2}{\sqrt{n+1}}\,dw \le \frac{2}{\sqrt{n+1}} (1 - q^2)^{-k-1/2} \le \frac{2^{k+2}}{\sqrt{n+1}}.$$
- On $[w_0, \infty)$: write $w^{2k} e^{-(1-q^2)w^2} \le (w^{2k} e^{-w^2/4}) e^{-w^2/2}$ (valid since $1 - q^2 > \tfrac{3}{4}$). Using $\sup_{u \ge 0} u^k e^{-u/4} \le \max(1, (4k/e)^k)$ (with $u = w^2$) and $e^{-w^2/2} \le e^{-n/(2q^2)}$ on $[w_0, \infty)$, together with $\int_0^\infty \psi_n(qw)^2\,dw = \frac{1}{2q} \int_{-\infty}^\infty \psi_n(y)^2\,dy = \frac{1}{2q}$ and $M_k = \frac{\sqrt{\pi}}{2}(\tfrac{1}{2})_k$:
  $$\frac{\sqrt{\pi}\, r^k}{M_k} \int_{w_0}^\infty w^{2k} e^{-(1-q^2)w^2}\,\psi_n(qw)^2\,dw \le \frac{\max(1, (4k/e)^k)}{(\tfrac{1}{2})_k} \cdot \frac{e^{-n/(2q^2)}}{q}.$$
  Since $u e^{-u^2/2} \le e^{-1/2} < 1$ for all $u > 0$, taking $u = \sqrt{n}/q$ gives $\frac{e^{-n/(2q^2)}}{q} \le \frac{1}{\sqrt{n}} \le \frac{\sqrt{2}}{\sqrt{n+1}} \le \frac{2}{\sqrt{n+1}}$. Note that $\frac{\max(1, (4k/e)^k)}{(1/2)_k} \le (4(k+1))^k$ for all $k \ge 0$: for $k = 0$ and $k \ge 3$ we have $(\tfrac{1}{2})_k \ge 1$ and $4k/e < 4(k+1)$, while for $k = 1$ we have $\frac{4/e}{1/2} = \frac{8}{e} < 4 < 8 = (4\cdot 2)^1$ and for $k = 2$ we have $\frac{(8/e)^2}{3/4} < 12 < 144 = (4\cdot 3)^2$. Thus the tail is at most $\frac{2(4(k+1))^k}{\sqrt{n+1}}$.

Adding the two contributions and using monotonicity in $k \le s$ yields $a_n^{(k)}(\zeta) \le \frac{A_s}{\sqrt{n+1}}$. $\square$

**Lemma 5 (Lower Bound).** For every integer $s \ge 0$ and every $\zeta \in (0, \tfrac{1}{4})$, let
$$c_s := \frac{2(3/5)^s}{s!\cdot 15728640 \cdot 64^{2s}} > 0.$$
Then for every integer $n \ge 0$:
$$a_n^{(s)}(\zeta) \ge \begin{cases} c_s (n+1)^{-1/2} & \text{if } n + 1 \ge 64/q^2, \\ c_s\,\zeta\,(n+1)^{1/2} & \text{if } n + 1 < 64/q^2. \end{cases}$$

*Proof.* Set $c_{s,1} := \frac{2(3/5)^s}{s!}$. Since $r > \tfrac{3}{5}$, $M_s = \frac{\sqrt{\pi}}{2}(\tfrac{1}{2})_s \le \frac{\sqrt{\pi}}{2} s!$, and $1 - q^2 < 1$, Lemma 1 yields
$$a_n^{(s)}(\zeta) \ge c_{s,1} \int_0^\infty w^{2s} e^{-w^2}\,\psi_n(qw)^2\,dw.$$
Note $e^{-1} > \tfrac{1}{3}$.

- **Case 1: $n + 1 \ge 64/q^2$.** Since $q < \tfrac{1}{2}$, we have $n + 1 > 256$, so $q < \tfrac{1}{2} < \sqrt{n}$. Restrict to $w \in [\tfrac{1}{2}, 1]$, where $w^{2s} e^{-w^2} \ge 2^{-2s}/3$. Substituting $y = qw \in [q/2, q] \subseteq [0, \sqrt{n}]$ (with length $b - a = q/2 \ge 4/\sqrt{n+1}$), Lemma 3(3) gives
  $$a_n^{(s)}(\zeta) \ge \frac{c_{s,1}}{3\cdot 4^s} \cdot \frac{1}{q} \cdot \frac{q/2}{32\sqrt{n+1}} = \frac{c_{s,1}}{192\cdot 4^s \sqrt{n+1}} \ge \frac{c_s}{\sqrt{n+1}}.$$

- **Case 2: $n + 1 < 64/q^2$.** Restrict to $w \in [\tfrac{1}{64}, \tfrac{1}{32}]$ (length $\tfrac{1}{64}$), where $w^{2s} e^{-w^2} \ge 64^{-2s}/3$. For every such $w$, we have $y = qw \in [\frac{q}{64}, \frac{q}{32}]$ and
  $$y \le \frac{q}{32} < \frac{1}{4\sqrt{n+1}} \le \frac{1}{2\sqrt{2n+1}}$$
  (since $2n+1 \le 4(n+1)$ for all $n \ge 0$). In particular, $y < \sqrt{2n+1}$, so $F_n(t) \le F_n(0)$ for all $t \in [0, y]$.
  - *Subcase 2a ($n = 2m$ even):* We have $\psi_n'(0) = 0$ and $F_n(0) = (2n+1)\psi_n(0)^2$. For all $t \in [0, y]$, $|\psi_n'(t)| \le \sqrt{F_n(0)} = \sqrt{2n+1}\,|\psi_n(0)|$. By the mean value theorem,
    $$|\psi_n(y) - \psi_n(0)| \le y\sqrt{2n+1}\,|\psi_n(0)| \le \tfrac{1}{2}|\psi_n(0)|,$$
    so $\psi_n(y)^2 \ge \tfrac{1}{4}\psi_n(0)^2 = \tfrac{1}{4}E_n(0) \ge \frac{1}{16\sqrt{n+1}}$ by Lemma 3(1). Integrating over $w \in [\tfrac{1}{64}, \tfrac{1}{32}]$ gives
    $$a_n^{(s)}(\zeta) \ge \frac{c_{s,1}}{3\cdot 64^{2s}} \cdot \frac{1}{64} \cdot \frac{1}{16\sqrt{n+1}} = \frac{c_{s,1}}{3072\cdot 64^{2s}\sqrt{n+1}}.$$
    Since $n + 1 < \frac{64}{q^2} = \frac{64(1+\zeta)}{\zeta} < \frac{80}{\zeta}$ (as $\zeta < \tfrac{1}{4}$), we have $\frac{1}{\sqrt{n+1}} > \frac{\zeta}{80}\sqrt{n+1}$, giving $a_n^{(s)}(\zeta) \ge \frac{c_{s,1}}{245760\cdot 64^{2s}}\zeta\sqrt{n+1} \ge c_s \zeta \sqrt{n+1}$.
  - *Subcase 2b ($n = 2m+1$ odd, so $n \ge 1$):* We have $\psi_n(0) = 0$ and $F_n(0) = \psi_n'(0)^2 = (2n+1)E_n(0)$. For all $t \in [0, y]$, $|\psi_n'(t)| \le \sqrt{F_n(0)} = |\psi_n'(0)|$, so $|\psi_n(t)| \le t|\psi_n'(0)|$ and therefore $|\psi_n''(t)| = (2n+1-t^2)|\psi_n(t)| \le (2n+1)t|\psi_n'(0)|$. Integrating from $0$ to $u \in [0, y]$:
    $$|\psi_n'(u) - \psi_n'(0)| \le \frac{2n+1}{2} u^2 |\psi_n'(0)| \le \frac{1}{8}|\psi_n'(0)| \le \tfrac{1}{2}|\psi_n'(0)|$$
    (since $u \le y \le \frac{1}{2\sqrt{2n+1}}$). Integrating once more from $0$ to $y$ gives $|\psi_n(y)| \ge \tfrac{1}{2}y|\psi_n'(0)|$. Using $y \ge q/64$, $2n+1 \ge n+1$, Lemma 3(1), and $q^2 > \frac{4}{5}\zeta$:
    $$\psi_n(y)^2 \ge \frac{y^2}{4}(2n+1)E_n(0) \ge \frac{q^2}{4\cdot 4096}(n+1)\frac{1}{4\sqrt{n+1}} = \frac{q^2\sqrt{n+1}}{65536} \ge \frac{4\zeta\sqrt{n+1}}{5\cdot 65536}.$$
    Integrating over $w \in [\tfrac{1}{64}, \tfrac{1}{32}]$ gives
    $$a_n^{(s)}(\zeta) \ge \frac{c_{s,1}}{3\cdot 64^{2s}} \cdot \frac{1}{64} \cdot \frac{4\zeta\sqrt{n+1}}{5\cdot 65536} = \frac{c_{s,1}}{15728640\cdot 64^{2s}}\,\zeta\sqrt{n+1} = c_s\,\zeta\sqrt{n+1}. \quad \square$$

---

## Step 5: Perturbation Bound for $\rho^2 \in [\zeta, \zeta + \zeta^3]$ and Conclusion

If $s = 0$, $E(x) = 0$ and Lemma 1 already gives $d_n = \sqrt{r}\,a_n^{(0)}(\zeta) > 0$ for all $n \ge 0$ and $\zeta \in (0, 1)$.

Assume $s \ge 1$ and $\zeta \in (0, \tfrac{1}{4})$. Recall $E(x) = \sum_{m=1}^s \binom{s}{m}(-\eta)^m (1+rx)^{-m} F_0^{(s-m)}(x)$, where $0 \le \eta \le \zeta^2\delta$ and $\delta \le 2\zeta$. Since $[x^j](1+rx)^{-m} = (-r)^j \binom{j+m-1}{m-1}$, Lemma 4 implies
$$|E_n| \le A_s \sum_{m=1}^s \binom{s}{m} \eta^m \sum_{j=0}^n \binom{j+m-1}{m-1} r^j (n - j + 1)^{-1/2}.$$
Note the elementary estimates $\binom{j+m-1}{m-1} \le (n+1)^{m-1}$ for $0 \le j \le n$ and $m \ge 1$ (indeed, $\binom{j+m-1}{m-1} = \prod_{i=1}^{m-1} \frac{j+i}{i} \le (j+1)^{m-1} \le (n+1)^{m-1}$), and $\sum_{i=1}^{L} i^{-1/2} \le 1 + \int_1^L u^{-1/2}\,du \le 2\sqrt{L}$ for all integers $L \ge 1$.

Fix $m \in \{1, \dots, s\}$ and bound $S_{n,m} := \eta^m \sum_{j=0}^n \binom{j+m-1}{m-1} r^j (n-j+1)^{-1/2}$:

- **Range A: $n + 1 \le 1/\delta$.** Using $r^j \le 1$, $\binom{j+m-1}{m-1} \le (n+1)^{m-1}$, and $\sum_{i=1}^{n+1} i^{-1/2} \le 2\sqrt{n+1}$:
  $$S_{n,m} \le 2\eta^m (n+1)^{m-1/2} \le 2\zeta^{2m}\delta\,\big(\delta(n+1)\big)^{m-1}\sqrt{n+1} \le 4\zeta^{2m+1}\sqrt{n+1} \le 4\zeta^3\sqrt{n+1},$$
  since $\delta \le 2\zeta$, $\delta(n+1) \le 1$, and $\zeta < 1$.

- **Range B: $n + 1 > 1/\delta$.** Split the sum at $j = \lfloor n/2 \rfloor$:
  - For $0 \le j \le \lfloor n/2 \rfloor$, we have $n - j + 1 \ge (n+1)/2$, so
    $$\sum_{j=0}^{\lfloor n/2 \rfloor} \binom{j+m-1}{m-1} r^j (n-j+1)^{-1/2} \le \frac{\sqrt{2}}{\sqrt{n+1}} \sum_{j=0}^\infty \binom{j+m-1}{m-1} r^j = \frac{\sqrt{2}}{(1-r)^m\sqrt{n+1}} = \frac{\sqrt{2}\,\delta^{-m}}{\sqrt{n+1}}.$$
    Multiplying by $\eta^m \le \zeta^{2m}\delta^m$ yields at most $\sqrt{2}\,\zeta^{2m}(n+1)^{-1/2} \le 2\zeta^2(n+1)^{-1/2}$.
  - For $\lfloor n/2 \rfloor < j \le n$, we have $r^j = (1-\delta)^j \le e^{-\delta j} \le e^{-\delta n/2}$. Since $\delta < 2\zeta < \tfrac{1}{2}$, Range B implies $n + 1 > 2$, hence $n \ge 2$ and $n \ge \tfrac{2}{3}(n+1) > \tfrac{1}{2}(n+1)$, so $e^{-\delta n/2} \le e^{-\delta(n+1)/4}$. Using $\binom{j+m-1}{m-1} \le (n+1)^{m-1}$, $\sum_{j=\lfloor n/2\rfloor+1}^n (n-j+1)^{-1/2} \le 2\sqrt{n+1}$, and $\sup_{u \ge 0} u^m e^{-u/4} = (4m/e)^m \le (4m)^m$ (with $u = \delta(n+1)$):
    $$\eta^m \sum_{j=\lfloor n/2\rfloor+1}^n \binom{j+m-1}{m-1} r^j (n-j+1)^{-1/2} \le 2\zeta^{2m}\frac{\big(\delta(n+1)\big)^m e^{-\delta(n+1)/4}}{\sqrt{n+1}} \le 2(4s)^s \zeta^2 (n+1)^{-1/2}.$$
  Adding both halves gives $S_{n,m} \le 4(4s)^s \zeta^2 (n+1)^{-1/2}$.

Define $C_s := 8\cdot 2^s (4s)^s A_s$. Summing over $m = 1, \dots, s$ (using $\sum_{m=1}^s \binom{s}{m} = 2^s - 1 < 2^s$) and noting that for $1/\delta < n+1 < 64/q^2$ we have $(n+1)^{-1/2} < \delta(n+1)^{1/2} \le 2\zeta(n+1)^{1/2}$:
$$|E_n| \le \begin{cases} C_s\,\zeta^3\,(n+1)^{1/2} & \text{if } n + 1 < 64/q^2, \\ C_s\,\zeta^2\,(n+1)^{-1/2} & \text{if } n + 1 \ge 64/q^2. \end{cases}$$
Comparing directly with Lemma 5, set
$$\zeta_0(s) := \min\!\left(\frac{1}{4},\; \sqrt{\frac{c_s}{2C_s}}\right) > 0.$$
Then for every $\zeta \in (0, \zeta_0(s))$, we have $C_s \zeta^2 < \tfrac{1}{2}c_s$, so in **both** regimes ($n+1 < 64/q^2$ and $n+1 \ge 64/q^2$) we obtain $|E_n| \le \tfrac{1}{2} a_n^{(s)}(\zeta)$. Consequently, for every $n \ge 0$,
$$d_n = \sqrt{r}\,\big(a_n^{(s)}(\zeta) + E_n\big) \ge \frac{\sqrt{r}}{2}\,a_n^{(s)}(\zeta) > 0. \qquad \square$$
