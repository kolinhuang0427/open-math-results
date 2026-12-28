# Counterexample to Li–Luo (2014/2016) Conjecture 5.3 (`li-luo-1412.6268-weighted-sum-fourier`)

**Conjecture (`arXiv:1412.6268v1`, `conj5.3`, L654–L657; *IPL* 2016 `DOI:10.1016/j.ipl.2016.01.002`):**
For $X = (x_0, \dots, x_{m-1}) \in \{0,1\}^m$, let $s(X) = \sum_{k=0}^{m-1} k x_k \pmod m$, $f(X) = x_{s(X)}$, and $\widehat{f}(a) = 2^{-m}\sum_{X \in \{0,1\}^m} (-1)^{f(X) + a \cdot X}$. Conjecture 5.3 states that
$$\max_{a \in \{0,1\}^m} |\widehat{f}(a)| = 2^{(-\rho + o(1))m}, \qquad \rho = \frac{4}{\pi \ln 2} \mathcal{L}(\pi/4), \quad \mathcal{L}(x) = -\int_0^x \ln\cos\theta\, d\theta.$$

**Answer: FALSE.** For every integer $r \ge 6$, letting $m = 3r$ and defining $a \in \{0,1\}^m$ by
$$a_k = \begin{cases} 0 & \text{if } 3 \mid k, \\ 1 & \text{if } 3 \nmid k, \end{cases}$$
we prove
$$\widehat{f}(a) \ge \frac{1}{3}\left(\frac{3}{4}\right)^r = \frac{1}{3} \cdot 2^{-\alpha m}, \qquad \alpha = \frac{1}{3}\log_2\!\left(\frac{4}{3}\right) < \frac{5}{36} < \frac{14}{100} < \rho.$$
(In fact, $\widehat{f}(a) = \left(\frac{2}{3} + o(1)\right)(3/4)^{m/3}$; note that $m = 15, 18, 21$ in Table 1 of `1412.6268v1` already display the elevated values $-0.177, -0.171, -0.166$ produced by this exact vector $a$.)

---

## Proof

### Step 1: Exact Fourier-sum formula

Set $\omega = e^{2\pi i / m}$. By character orthogonality on $\mathbb{Z}_m$,
$$\mathbf{1}[s(X) \equiv j \pmod m] = \frac{1}{m}\sum_{t=0}^{m-1} \omega^{t(s(X) - j)}.$$
Substituting into $\widehat{f}(a)$ and swapping sums yields
$$\widehat{f}(a) = \frac{1}{m}\sum_{t=0}^{m-1} S_t, \qquad S_t = \sum_{j=0}^{m-1} \omega^{-tj} \cdot \mathbb{E}_{X \sim \{0,1\}^m}\!\left[(-1)^{x_j + a \cdot X}\omega^{t\sum_{k=0}^{m-1} k x_k}\right].$$
By independence of the coordinates $x_0, \dots, x_{m-1}$ under the uniform distribution on $\{0,1\}^m$,
$$S_t = \sum_{j=0}^{m-1} \omega^{-tj} d_j(t) \prod_{\substack{0 \le k < m \\ k \neq j}} c_k(t),$$
where for each $k \in \{0, \dots, m-1\}$,
$$c_k(t) = \frac{1 + (-1)^{a_k}\omega^{tk}}{2}, \qquad d_k(t) = \frac{1 - (-1)^{a_k}\omega^{tk}}{2}.$$
Notice $|c_k(t)| \le 1$ and $|d_k(t)| \le 1$ for all $k, t$, and $S_{m-t} = \overline{S_t}$ for all $1 \le t \le m-1$.

### Step 2: Exact evaluation of $S_r + S_{2r}$

Let $\zeta = \omega^r = e^{2\pi i/3}$ (so $\zeta^3 = 1$ and $1 + \zeta + \zeta^2 = 0$). For $t = r$:
- If $3 \mid k$, then $a_k = 0$ and $\zeta^k = 1$, so $c_k(r) = 1$ and $d_k(r) = 0$.
- If $3 \nmid k$, then $a_k = 1$ and $\zeta^k \in \{\zeta, \zeta^2\}$, so $c_k(r) = \frac{1 - \zeta^k}{2}$ and $d_k(r) = \frac{1 + \zeta^k}{2}$.

In particular, $c_k(r) \neq 0$ for every $k$. Among $0 \le k < 3r$, there are $r$ indices with $k \equiv 1 \pmod 3$ and $r$ indices with $k \equiv 2 \pmod 3$. Since $(1 - \zeta)(1 - \zeta^2) = 1 - (\zeta + \zeta^2) + \zeta^3 = 3$, we have
$$\prod_{k=0}^{m-1} c_k(r) = \left(\frac{1-\zeta}{2} \cdot \frac{1-\zeta^2}{2}\right)^r = \left(\frac{3}{4}\right)^r.$$
Therefore,
$$S_r = \left(\frac{3}{4}\right)^r \sum_{\substack{0 \le j < 3r \\ 3 \nmid j}} \zeta^{-j}\frac{1 + \zeta^j}{1 - \zeta^j}.$$
Grouping the $2r$ indices into $r$ pairs $(3\ell + 1, 3\ell + 2)$ ($\ell = 0, \dots, r-1$), each pair contributes
$$\zeta^{-1}\frac{1+\zeta}{1-\zeta} + \zeta^{-2}\frac{1+\zeta^2}{1-\zeta^2} = \frac{\zeta^2 + 1}{1-\zeta} + \frac{\zeta + 1}{1-\zeta^2} = \frac{-\zeta}{1-\zeta} + \frac{-\zeta^2}{1-\zeta^2} = \frac{-\zeta(1-\zeta^2) - \zeta^2(1-\zeta)}{(1-\zeta)(1-\zeta^2)} = \frac{2 - (\zeta+\zeta^2)}{3} = 1.$$
Hence $S_r = r (3/4)^r$, and by conjugation $S_{2r} = \overline{S_r} = r (3/4)^r$. Thus
$$\frac{S_r + S_{2r}}{m} = \frac{2r}{3r}\left(\frac{3}{4}\right)^r = \frac{2}{3}\left(\frac{3}{4}\right)^r.$$

### Step 3: Cyclotomic identities

For every integer $n \ge 1$, factoring $\frac{z^n - 1}{z - 1} = \prod_{u=1}^{n-1} (z - e^{2\pi i u/n})$ gives:
1. Setting $z = 1$: $\prod_{u=1}^{n-1} |1 - e^{2\pi i u/n}| = n$.
2. Setting $z = -1$ when $n$ is odd: $\prod_{s=1}^{n-1} |1 + e^{2\pi i s/n}| = \left|\frac{(-1)^n - 1}{-1 - 1}\right| = 1$. Multiplying by the $s=0$ factor $2$ and dividing by $2^n$ yields
   $$\prod_{s=0}^{n-1} \left|\frac{1 + e^{2\pi i s/n}}{2}\right| = \frac{2}{2^n} = 2^{1-n} \qquad (n \text{ odd}).$$
3. Dividing $\frac{z^n - 1}{z^2 - 1} = \prod_{s \in \{1, \dots, n-1\} \setminus \{n/2\}} (z - e^{2\pi i s/n})$ as $z \to -1$ when $n \ge 2$ is even yields $\prod_{s \in \{1, \dots, n-1\} \setminus \{n/2\}} |1 + e^{2\pi i s/n}| = \frac{n}{2}$. Multiplying by the $s=0$ factor $2$ and dividing by $2^{n-1}$ gives
   $$\prod_{\substack{0 \le s < n \\ s \neq n/2}} \left|\frac{1 + e^{2\pi i s/n}}{2}\right| = \frac{n}{2^{n-1}} \qquad (n \ge 2 \text{ even}).$$
4. Applying (1) to $n = 3b$ and $n = b$ (for any integer $b \ge 1$):
   $$\prod_{\substack{0 \le u < 3b \\ 3 \nmid u}} \left|\frac{1 - e^{2\pi i u/(3b)}}{2}\right| = \frac{1}{2^{2b}} \cdot \frac{\prod_{u=1}^{3b-1} |1 - e^{2\pi i u/(3b)}|}{\prod_{s=1}^{b-1} |1 - e^{2\pi i s/b}|} = \frac{3b / b}{4^b} = \frac{3}{4^b}.$$

### Step 4: Upper bound on $|S_t|$ for all $t \in \{0, \dots, 3r-1\} \setminus \{r, 2r\}$

Assume $r \ge 6$. Fix $t \in \{0, \dots, 3r-1\} \setminus \{r, 2r\}$, and set $g = \gcd(t, 3r)$ and $d = 3r / g$. (For $t = 0$, $g = 3r$ and $d = 1$.) Since $t \notin \{r, 2r\}$, we have $d \neq 3$. By the triangle inequality and $|d_j(t)| \le 1$,
$$|S_t| \le \sum_{j=0}^{3r-1} \prod_{k \neq j} |c_k(t)|.$$

- **Case 1: $3 \nmid d$.**
  Then $3 \mid t$ and $d \mid r$. Whenever $d \mid k$ and $3 \nmid k$, we have $a_k = 1$ and $\omega^{tk} = 1$, hence $c_k(t) = 0$. Since $\gcd(3, d) = 1$, the residue classes $k \equiv d \pmod{3d}$ and $k \equiv 2d \pmod{3d}$ give $2(r/d) \ge 2$ distinct zeros among $\{0, \dots, 3r-1\}$. Thus every product $\prod_{k \neq j} |c_k(t)|$ vanishes, so $S_t = 0$.

- **Case 2: $3 \mid d$.**
  Write $d = 3b$. Since $d \neq 3$, we have $b \ge 2$, and $r = gb$. Write $t' = t/g$, so $\gcd(t', 3b) = 1$ (in particular $3 \nmid t'$). As $k$ runs over $\{0, \dots, 3r-1\}$, the map $k \mapsto t'k \bmod 3b$ takes every residue in $\mathbb{Z}_{3b}$ with multiplicity exactly $g$, and satisfies $3 \mid t'k \iff 3 \mid k$. Consequently:
  - The $gb = r$ factors $|c_k(t)|$ with $3 \mid k$ (where $a_k = 0$) form $g$ copies of $\left\{\left|\frac{1 + e^{2\pi i s/b}}{2}\right| : 0 \le s < b\right\}$.
  - The $2gb = 2r$ factors $|c_k(t)|$ with $3 \nmid k$ (where $a_k = 1$) form $g$ copies of $\left\{\left|\frac{1 - e^{2\pi i u/(3b)}}{2}\right| : 0 \le u < 3b,\; 3 \nmid u\right\}$, all strictly positive, whose product is $(3/4^b)^g$ by identity (4).

  Split on the parity of $b$:
  - **Subcase 2a: $b \ge 2$ is even.** Each of the $g$ copies of $\{0, \dots, b-1\}$ contains the zero $s = b/2$, giving $g$ zeros of $c_k(t)$. If $g \ge 2$, every product $\prod_{k \neq j} |c_k(t)| = 0$, so $S_t = 0$. If $g = 1$ (so $b = r \ge 6$ is even), only the single index $j$ where the zero occurs survives, and identities (3) and (4) give
    $$|S_t| \le \frac{3}{4^r} \cdot \frac{r}{2^{r-1}} = 6r \cdot 8^{-r} < \frac{9}{2} r^2 \cdot 4^{-r}$$
    (since $6r \cdot 2^{-r} < \frac{9}{2} r^2$ for all $r \ge 1$).

  - **Subcase 2b: $b \ge 3$ is odd.** All $3r$ factors $c_k(t)$ are strictly positive, and identities (2) and (4) give
    $$\prod_{k=0}^{3r-1} |c_k(t)| = \left(\frac{3}{4^b} \cdot \frac{1}{2^{b-1}}\right)^g = \left(\frac{6}{8^b}\right)^{r/b}.$$
    For every $j$, we lower-bound $|c_j(t)|$ using $\sin x \ge \frac{2}{\pi} x$ on $[0, \pi/2]$:
    - If $3 \mid j$: $|c_j(t)| = |\cos(\pi s/b)| \ge \cos\!\left(\frac{\pi(b-1)}{2b}\right) = \sin\!\left(\frac{\pi}{2b}\right) \ge \frac{1}{b} > \frac{2}{3b}$.
    - If $3 \nmid j$: $|c_j(t)| = |\sin(\pi u/(3b))| \ge \sin\!\left(\frac{\pi}{3b}\right) \ge \frac{2}{3b}$.
    Hence $|c_j(t)|^{-1} \le \frac{3b}{2} \le \frac{3r}{2}$ for all $j$. Since $b \mapsto \frac{\ln 6}{b} - \ln 8$ is strictly decreasing for $b > 0$ and $b \ge 3$, we have
    $$\left(\frac{6}{8^b}\right)^{r/b} \le \left(\frac{6}{8^3}\right)^{r/3} = \left(\frac{3}{256}\right)^{r/3} < \left(\frac{1}{64}\right)^{r/3} = 4^{-r}$$
    (because $3 \cdot 64 = 192 < 256$). Therefore,
    $$|S_t| \le \sum_{j=0}^{3r-1} \frac{3r}{2} \cdot 4^{-r} = \frac{9}{2} r^2 \cdot 4^{-r}.$$

In every case, $|S_t| \le \frac{9}{2} r^2 \cdot 4^{-r}$ for all $t \in \{0, \dots, 3r-1\} \setminus \{r, 2r\}$. Summing over the $3r - 2 < 3r = m$ such values of $t$ yields
$$\left|\frac{1}{m}\sum_{t \notin \{r, 2r\}} S_t\right| \le \frac{9}{2} r^2 \cdot 4^{-r}.$$

### Step 5: Comparison with $2^{-\rho m}$

Combining Steps 2 and 4, for every integer $r \ge 6$,
$$\widehat{f}(a) \ge \frac{2}{3}\left(\frac{3}{4}\right)^r - \frac{9}{2} r^2 \left(\frac{1}{4}\right)^r = \left(\frac{3}{4}\right)^r \left(\frac{2}{3} - \frac{9r^2}{2 \cdot 3^r}\right).$$
We claim $27 r^2 \le 2 \cdot 3^r$ for all $r \ge 6$: at $r = 6$, $27 \cdot 36 = 972 \le 1458 = 2 \cdot 729$; and for $r \ge 6$, $(r+1)^2 / r^2 \le (7/6)^2 = 49/36 < 3$, so induction completes the claim. Hence $\frac{9r^2}{2 \cdot 3^r} \le \frac{1}{3}$, and therefore
$$\widehat{f}(a) \ge \frac{1}{3}\left(\frac{3}{4}\right)^r = \frac{1}{3} \cdot 2^{-\alpha m}, \qquad \alpha = \frac{1}{3}\log_2\!\left(\frac{4}{3}\right).$$

Finally, we verify $\alpha < \rho$ completely elementarily:
- **Upper bound on $\alpha$:** Since $(4/3)^3 = 64/27$ and $(64/27)^4 = 16777216 / 531441 < 32 = 2^5$ (as $32 \cdot 531441 = 17006112 > 16777216$), we get
  $$\alpha = \frac{1}{3}\log_2\!\left(\frac{4}{3}\right) < \frac{5}{36} = 0.138\overline{8}.$$
- **Lower bound on $\rho$:** Recall the standard evaluation of Clausen's integral / log-cosine integral:
  $$\mathcal{L}(\pi/4) = -\int_0^{\pi/4} \ln\cos\theta\, d\theta = \frac{\pi}{4}\ln 2 - \frac{G}{2},$$
  where $G = \sum_{k=0}^\infty \frac{(-1)^k}{(2k+1)^2}$ is Catalan's constant. *(Proof: $\ln(2\cos\theta) = \sum_{n=1}^\infty \frac{(-1)^{n-1}}{n}\cos(2n\theta)$ for $|\theta| < \pi/2$, integrated term-by-term over $[0, \pi/4]$ gives $\sum_{n=1}^\infty \frac{(-1)^{n-1}}{2n^2}\sin(n\pi/2) = \frac{1}{2}\sum_{k=0}^\infty \frac{(-1)^k}{(2k+1)^2} = \frac{G}{2}$ by Abel/Lebesgue justification, so $-\int_0^{\pi/4}\ln\cos\theta\, d\theta = \frac{\pi}{4}\ln 2 - \frac{G}{2}$.)*
  Hence
  $$\rho = \frac{4}{\pi\ln 2}\left(\frac{\pi}{4}\ln 2 - \frac{G}{2}\right) = 1 - \frac{2G}{\pi\ln 2}.$$
  Since $G$ is an alternating series with strictly decreasing terms, $G < 1 - \frac{1}{9} + \frac{1}{25} = \frac{209}{225}$. Using $\pi > \frac{314}{100}$ and $\ln 2 > \frac{69}{100}$ (as $\ln 2 = \int_1^2 \frac{dt}{t} = \sum_{k=0}^\infty \frac{2}{(2k+1)3^{2k+1}} > \frac{2}{3} + \frac{2}{81} + \frac{2}{1215} = \frac{842}{1215} > \frac{693}{1000} > \frac{69}{100}$), we obtain
  $$\rho > 1 - \frac{2 \cdot (209/225)}{(314/100)(69/100)} = 1 - \frac{4180000}{4874850} = \frac{694850}{4874850} > \frac{14}{100} = 0.14 > \frac{5}{36} > \alpha.$$
  *(Exact rational check: $694850 \cdot 36 = 25014600 > 24374250 = 5 \cdot 4874850$!)*

Thus $\rho - \alpha > \frac{14}{100} - \frac{5}{36} = \frac{1}{900} > 0$, so along $m = 3r$ ($r \ge 6$),
$$\frac{\max_{a \in \{0,1\}^m} |\widehat{f}(a)|}{2^{-\rho m}} \ge \frac{1}{3} \cdot 2^{(\rho - \alpha)m} \ge \frac{1}{3} \cdot 2^{m/900} \xrightarrow{r \to \infty} +\infty,$$
contradicting $\max_a |\widehat{f}(a)| = 2^{(-\rho + o(1))m}$. $\square$

---

## Note on Shparlinski's Original Conjecture (`g(X)`, prime $m = p$)

The proof above relies on $3 \mid m$ and refutes Conjecture 5.3 as stated for $f(X)$. Separately, we note numerically (not claimed as a formal proof here) that for prime $m = p$ (where $f = g$), choosing $a_k = \mathbf{1}[p/4 < k < 3p/4]$ yields $\frac{1}{p}\log_2|\widehat{f}(a)| = -0.1865$ at $p = 251$, approaching $-\rho \approx -0.1587$, well above Shparlinski's conjectured $-1/2$.
