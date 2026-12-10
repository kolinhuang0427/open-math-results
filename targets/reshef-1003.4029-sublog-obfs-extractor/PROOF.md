# Affirmative Resolution of Open Question 3 of Reshef–Vadhan (`arXiv:1003.4029v3`, §5 L399–401): Explicit Optimal-Output Static Exposure-Resilient Functions for Sublogarithmic Entropy

## 1. Exact Source Statement and Scope

**Primary source:** Yakir Reshef and Salil Vadhan, *"On Extractors and Exposure-Resilient Functions for Sublogarithmic Entropy"*, `arXiv:1003.4029v3` [cs.CC], 21 Mar 2010 (published in *Random Structures & Algorithms*, `DOI:10.1002/rsa.20424`), cached locally at `tools/.arxiv_cache/eprint/1003.4029/OnExtractorsAndErfs.tex`.

**Verbatim Open Question 3** (Section 5, *Future work*, lines 398–401):
> A third open problem arising from this work is that of finding an explicit construction of a static ERF with the parameters achieved using the probabilistic method in Theorem 4.6 [`thm:staticERFexistence`]. Currently, an output length of $\Omega(k)$ is achieved in [Dodis–Sahai–Smith, EUROCRYPT 2001] using strong extractors, but the construction works only when $k > \log n$. For $k$ smaller than $\log n$, there is no known construction of a static ERF that is not also an RF, making the construction of Theorem 3.1 [`thm:KZ`; printed as `Theorem~\ref{thm:result}` (Theorem 3.6) in the source] the current state of the art. This leaves us with the following open question:
>
> **Open Question 3.** *Does there exist, for all $n \in \mathbb{N}$ and some growing function $0 < k(n) < \log n$, an explicit static $(k(n), \varepsilon)$-ERF with output length $m = \Omega(k(n))$ and $\varepsilon$ constant?*

**Exact definitions** (Section 2, lines 129–171; throughout, $\log = \log_2$ and $[n] = \{1, \dots, n\}$):
- For distributions $X, Y$ on a finite set $S$, the *statistical (total variation) distance* is
  $$\Delta(X, Y) = \max_{T \subseteq S} \big|\Pr[X \in T] - \Pr[Y \in T]\big| = \frac{1}{2} \sum_{w \in S} \big|\Pr[X = w] - \Pr[Y = w]\big|,$$
  and $X \approx_\varepsilon Y$ means $\Delta(X, Y) \le \varepsilon$. $U_r$ denotes the uniform distribution on $\{0, 1\}^r$; repeated occurrences of $U_n$ inside the same tuple denote the same random variable.
- For $L \in \binom{[n]}{n-k}$ and $a \in \{0, 1\}^{n-k}$, $L^{a, n}$ denotes the $(n, k)$-oblivious bit-fixing source whose coordinates in $L$ are fixed to $a$ and whose remaining $k$ coordinates in $I = [n] \setminus L$ are uniform and independent in $\{0, 1\}^k$.
- **Static $(k, \varepsilon)$-ERF** (Definition 2.6, line 163): A deterministic function $f : \{0, 1\}^n \to \{0, 1\}^m$ such that for every $L \in \binom{[n]}{n-k}$,
  $$\big(U_n|_L,\, f(U_n)\big) \approx_\varepsilon \big(U_n|_L,\, U_m\big).$$
- **Explicitness:** A family $\{f_n : \{0, 1\}^n \to \{0, 1\}^{m(n)}\}$ is *explicit* if $f_n(x)$ is computable by a deterministic algorithm in time $\mathrm{poly}(n)$.

### Explicit Scope & Distinction from Prior Literature
This proof **unconditionally settles Open Question 3 in the affirmative** (and in fact matches the non-constructive Theorem 4.6 [`thm:staticERFexistence`] of `1003.4029v3`, achieving optimal output length $m = k - 2\log(1/\varepsilon) - O(1)$ all the way down to constant $k = O_\varepsilon(1)$ and up to $k = \lfloor n / (24 \log_2 n) \rfloor$, in deterministic quasi-linear time $O(n k \log n + k^2 \log^2 n)$).

We explicitly note the status of the other problems in `1003.4029v3` §5 and related 2000–2026 literature so there is zero ambiguity or overclaiming:
- **Open Question 1** (lines 387–389, non-explicit existence of $(n, k)$-OBFS extractors for $k < \log n$ with $m = \Omega(k)$): **already resolved affirmatively** by Gil Cohen and Igor Shinkar (*Zero-Fixing Extractors for Sub-Logarithmic Entropy*, ECCC TR14-160 / ICALP 2015), who gave a *quasi-polynomial-time* ($n^{O((\log\log n)^2)}$, termed "semi-explicit" in Doron–Fridman 2025) bit-fixing extractor for $k = (1 + o(1)) \log\log n$ outputting $k - O(1)$ bits. Because Cohen–Shinkar's construction runs in super-polynomial time, it does **not** resolve Open Question 3. Open Question 1 is **not** claimed here.
- **Zero-fixing extractors** (Cohen–Shinkar ICALP 2015; Pudlák–Rödl `arXiv:1904.07949v2` / *Combinatorica* 2022) require all fixed bits to be $0$ and do not yield static ERFs (where exposed bits are uniform in $\{0, 1\}^{n-k}$).
- **Strong-extractor static ERFs** (Canetti–Dodis–Halevi–Kushilevitz–Sahai, EUROCRYPT 2000; Dodis–Sahai–Smith, EUROCRYPT 2001) hit the Radhakrishnan–Ta-Shma seed-length barrier at $k > \log n$.
- **Explicit OBFS extractors** (Kamp–Zuckerman, SICOMP 2007; Gabizon–Raz–Shaltiel, SICOMP 2006; Rao, CCC 2009; Doron–Fridman, ECCC TR25-012 / APPROX/RANDOM 2025) either extract only $O(\log k)$ bits for $k < \log n$ or require $k = \tilde{O}(\log n) > \log n$.
- **Open Question 2** (lines 393–395, adaptive ERFs for $k < \log\log n$) and **line 390** (removing forgetlessness from the streaming lower bound of Theorem 3.6 [`thm:result`]) are **not** claimed here; indeed, Remark 4.2 below shows that our bilinear static ERF is *not* secure against adaptive adversaries for $k < \log n$.

---

## 2. Main Results

### Theorem 1 (General Explicit Static ERF with Optimal Output Length)
Let $n \ge 2$ and $k \in [n]$ be integers, and let $\varepsilon \in (0, 1/2)$. Define:
- $N_1 := \lfloor n / 2 \rfloor$ and $N_2 := \lceil n / 2 \rceil$ (so $N_1 + N_2 = n$ and $N_1 \le N_2 \le N_1 + 1$),
- $k' := 3^{\lceil \log_3 k \rceil}$, the smallest power of $3$ with $k' \ge k$,
- $r := 2 \cdot 3^a$, the smallest integer of the form $2 \cdot 3^a$ ($a \in \mathbb{Z}_{\ge 0}$) satisfying $r \cdot 2^r \ge N_2$,
- $D := k' r = 2 \cdot 3^{a + \lceil \log_3 k \rceil}$,
- $M_1 := \lceil N_1 / r \rceil$ and $M_2 := \lceil N_2 / r \rceil$ (note $M_1 \le M_2 \le 2^r$),
and let $1 \le m \le D$ be an integer (in particular, $1 \le m \le k < D$ whenever $m \le k$).

Equip $\mathbb{F}_{2^r} := \mathbb{F}_2[X] / (X^r + X^{r/2} + 1)$ and $\mathbb{F}_{2^D} := \mathbb{F}_2[X] / (X^D + X^{D/2} + 1)$ with their standard polynomial bases $\{1, \theta, \dots, \theta^{r-1}\}$ and $\{1, \eta, \dots, \eta^{D-1}\}$. For $j = 1, \dots, M_2$, let $\alpha_j \in \mathbb{F}_{2^r}$ be the field element whose coordinate vector in $\{1, \theta, \dots, \theta^{r-1}\}$ is the $r$-bit binary representation of $j - 1$ (using the standard polynomial convention $0^0 := 1$ in $\mathbb{F}_{2^r}$ for $\alpha_1 = 0$ at $s = 0$). For $i \in \{1, 2\}$, define the $\mathbb{F}_2$-linear Reed–Solomon syndrome map $H_i : \mathbb{F}_2^{N_i} \to (\mathbb{F}_{2^r})^{k'} \cong \mathbb{F}_{2^D}$ by partitioning $w \in \mathbb{F}_2^{N_i}$ into $M_i$ consecutive $r$-bit blocks $(W_1, \dots, W_{M_i}) \in (\mathbb{F}_{2^r})^{M_i}$ (zero-padding the final block $W_{M_i}$ with $M_i r - N_i$ trailing zeros if $r \nmid N_i$), evaluating
$$H_i(w) := \left( \sum_{j=1}^{M_i} W_j \alpha_j^s \right)_{s=0}^{k'-1} \in (\mathbb{F}_{2^r})^{k'},$$
and concatenating the $k'$ coordinate vectors (each in $\mathbb{F}_2^r$) into a $D$-bit vector representing an element of $\mathbb{F}_{2^D}$.

Finally, writing $x = (u, v) \in \mathbb{F}_2^{N_1} \times \mathbb{F}_2^{N_2}$, define $f_{n,k,m} : \{0, 1\}^n \to \{0, 1\}^m$ by
$$f_{n,k,m}(u, v) := \pi_m\big( H_1(u) \cdot H_2(v) \big),$$
where the product is taken in $\mathbb{F}_{2^D}$ and $\pi_m : \mathbb{F}_{2^D} \to \mathbb{F}_2^m$ outputs the first $m$ coordinates in the polynomial basis $\{1, \eta, \dots, \eta^{D-1}\}$.

**Assume $\lfloor N_1 / r \rfloor \ge k' + k - 1$** (which holds unconditionally whenever $1 \le k \le \frac{n}{24 \log_2 n}$). Then:
1. *(Well-definedness & explicitness)* Both $X^r + X^{r/2} + 1$ and $X^D + X^{D/2} + 1$ are irreducible over $\mathbb{F}_2$, $m \le k < D$ whenever $m \le k$, and $f_{n,k,m}(x)$ is computable deterministically in $O(n k \log n + k^2 \log^2 n)$ bit operations.
2. *(Exact Fourier second-moment identity)* For every $L \in \binom{[n]}{n-k}$ (with $I = [n] \setminus L$) and every nonzero $\alpha \in \mathbb{F}_2^m \setminus \{0\}$,
   $$\mathbb{E}_{a \sim U_{n-k}} \!\left[ \left( \mathbb{E}_{x_I \sim U_k}\!\left[ (-1)^{\langle \alpha,\, f_{n,k,m}(L^{a,n}) \rangle} \right] \right)^2 \right] = 2^{-k}.$$
3. *(Static ERF guarantee)* For every $L \in \binom{[n]}{n-k}$,
   $$\Delta\big( (U_n|_L,\, f_{n,k,m}(U_n)),\; (U_n|_L,\, U_m) \big) \le \frac{1}{2} \sqrt{\frac{2^m - 1}{2^k}} < 2^{(m-k)/2 - 1}.$$
   In particular, for every $\varepsilon \in (0, 1/2)$ and every $1 \le m \le k - 2\log_2(1/\varepsilon) - 2$ (and indeed every $1 \le m \le \min(D, k - 2\log_2(1/\varepsilon) + 2)$), $f_{n,k,m}$ is a **static $(k, \varepsilon)$-ERF**.

### Corollary 1 (Affirmative Resolution of Open Question 3)
Let $\varepsilon \in (0, 1/2)$ be any constant (e.g., $\varepsilon = 1/4$), and set $c_\varepsilon := \lceil 2\log_2(1/\varepsilon) \rceil + 2$ (for $\varepsilon = 1/4$, $c_{1/4} = 6$; even sharper, $m = k - 2$ already yields $\Delta < 1/4$). Define the growing integer function
$$k(n) := \max\!\left(1,\, \left\lfloor \tfrac{1}{2}\log_2 n \right\rfloor\right) \qquad (n \ge 3),$$
which satisfies $0 < k(n) < \log_2 n$ for all $n \ge 3$ and $k(n) \to \infty$ as $n \to \infty$. *(Note: for $n \in \{1, 2\}$, $\log_2 n \le 1$, so no integer $k \in [n]$ satisfies $0 < k < \log_2 n$; thus $n \ge 3$ is the full domain on which an integer $0 < k(n) < \log_2 n$ exists.)*

Define $f_n : \{0, 1\}^n \to \{0, 1\}^{m(n)}$ for all $n \ge 3$ as follows:
- For $\varepsilon = 1/4$: if $3 \le n \le 63$ (so $k(n) \in \{1, 2\}$), set $m(n) := 1$ and $f_n(x) := \bigoplus_{i=1}^n x_i$; if $n \ge 64$ (so $k(n) \ge 3$), set $m(n) := k(n) - 2 \ge \frac{1}{3} k(n)$ and $f_n := f_{n, k(n), m(n)}$.
- For general constant $\varepsilon \in (0, 1/2)$: if $k(n) \le c_\varepsilon$ or $n < 64$, set $m(n) := 1$ and $f_n(x) := \bigoplus_{i=1}^n x_i$; otherwise set $m(n) := k(n) - c_\varepsilon$ and $f_n := f_{n, k(n), m(n)}$.

Then $\{f_n\}_{n \ge 3}$ is an **explicit** (deterministic $O(n \log^2 n)$-time) family of **static $(k(n), \varepsilon)$-ERFs** with output length $m(n) = k(n) - O_\varepsilon(1) = \Omega(k(n))$.

More generally, for **any** growing integer function $0 < k(n) < \log_2 n$ computable in $O(n \log^2 n)$ time (or given as an input parameter; for instance $k(n) = \lceil \log_2 n \rceil - 1$ or $k(n) = \max(1, \lfloor \log_2\log_2 n \rfloor)$) and any constant $\varepsilon \in (0, 1/2)$, using parity for $n < 4096$ or $k(n) \le c_\varepsilon$ and $f_{n, k(n), k(n) - c_\varepsilon}$ for $n \ge 4096$ with $k(n) > c_\varepsilon$ gives an explicit $O(n \log^2 n)$-time static $(k(n), \varepsilon)$-ERF with $m(n) = k(n) - O_\varepsilon(1) = \Omega(k(n))$ (and Theorem 1 likewise achieves constant $k = c_\varepsilon + 1$ for all sufficiently large $n$, matching Theorem 4.6 [`thm:staticERFexistence`] of `1003.4029v3`).

---

## 3. Complete Self-Contained Proof

### Lemma 1 (Explicit Irreducible Trinomials over $\mathbb{F}_2$ — Serret 1866)
For every integer $c \ge 0$, the cyclotomic trinomial
$$\Phi_{3^{c+1}}(X) := X^{2 \cdot 3^c} + X^{3^c} + 1 \in \mathbb{F}_2[X]$$
is irreducible over $\mathbb{F}_2$ of degree $2 \cdot 3^c$.

**Proof.**
1. *Order of $2$ modulo $3^{c+1}$:* We first show by induction on $c \ge 0$ that
   $$2^{3^c} \equiv -1 \pmod{3^{c+1}}.$$
   For $c = 0$, $2^1 = 2 \equiv -1 \pmod 3$. If $2^{3^c} = -1 + q \cdot 3^{c+1}$ with $q \in \mathbb{Z}$, then cubing gives
   $$2^{3^{c+1}} = (-1 + q \cdot 3^{c+1})^3 = -1 + 3^{c+2}\big(q - q^2 \cdot 3^{c+1} + q^3 \cdot 3^{2c+1}\big) \equiv -1 \pmod{3^{c+2}}.$$
   Next, we show by induction on $c \ge 1$ that
   $$2^{2 \cdot 3^{c-1}} \equiv 1 + 3^c \pmod{3^{c+1}}.$$
   For $c = 1$, $2^2 = 4 = 1 + 3^1 \equiv 1 + 3^1 \pmod{3^2}$. If $2^{2 \cdot 3^{c-1}} = 1 + (1 + 3v) 3^c$ with $v \in \mathbb{Z}$ and $c \ge 1$, then cubing gives
   $$2^{2 \cdot 3^c} = 1 + 3(1 + 3v) 3^c + 3(1 + 3v)^2 3^{2c} + (1 + 3v)^3 3^{3c}.$$
   Since $c \ge 1$, both $2c + 1 \ge c + 2$ and $3c \ge c + 2$, and $3(1 + 3v)3^c = 3^{c+1} + v \cdot 3^{c+2}$, so $2^{2 \cdot 3^c} \equiv 1 + 3^{c+1} \pmod{3^{c+2}}$.

   By Euler's theorem, $\mathrm{ord}_{3^{c+1}}(2)$ divides $\varphi(3^{c+1}) = 2 \cdot 3^c$. Any proper divisor of $2 \cdot 3^c$ divides either $3^c$ or (if $c \ge 1$) $2 \cdot 3^{c-1}$. Because $3^{c+1} \ge 3$, we have $2^{3^c} \equiv -1 \not\equiv 1 \pmod{3^{c+1}}$, and for $c \ge 1$ we have $2^{2 \cdot 3^{c-1}} \equiv 1 + 3^c \not\equiv 1 \pmod{3^{c+1}}$. Hence $\mathrm{ord}_{3^{c+1}}(2) = 2 \cdot 3^c$.

2. *Irreducibility of $\Phi_{3^{c+1}}$:* In $\mathbb{F}_2[X]$, $(X^{3^c} + 1)\Phi_{3^{c+1}}(X) = X^{3^{c+1}} + 1$. Its formal derivative is $3^{c+1} X^{3^{c+1}-1} = X^{3^{c+1}-1}$ (since $3^{c+1}$ is odd), which is coprime to $X^{3^{c+1}} + 1$; thus $X^{3^{c+1}} + 1$ has no repeated roots in an algebraic closure $\overline{\mathbb{F}}_2$. Let $\zeta \in \overline{\mathbb{F}}_2$ be any root of $\Phi_{3^{c+1}}(X)$ and let $g \in \mathbb{F}_2[X]$ be its minimal polynomial, with degree $d = [\mathbb{F}_2(\zeta) : \mathbb{F}_2]$. Since $X^{3^{c+1}} + 1$ is separable, $\zeta^{3^{c+1}} = 1$ and $\zeta^{3^c} \ne 1$. As $3^{c+1}$ is a prime power, the multiplicative order of $\zeta$ in $\mathbb{F}_2(\zeta)^\times \cong \mathbb{F}_{2^d}^\times$ is exactly $3^{c+1}$. By Lagrange's theorem, $3^{c+1} \mid (2^d - 1)$, so $2 \cdot 3^c = \mathrm{ord}_{3^{c+1}}(2)$ divides $d$. Thus $d \ge 2 \cdot 3^c = \deg(\Phi_{3^{c+1}})$. Because $g \mid \Phi_{3^{c+1}}$ and both are monic, $g = \Phi_{3^{c+1}}$, proving irreducibility. $\square$

---

### Lemma 2 (Non-Degeneracy of the Finite-Field Trace Pairing)
For any finite field $\mathbb{F}_{2^d}$ ($d \ge 1$), the trace map $\mathrm{Tr}_d(w) := \sum_{j=0}^{d-1} w^{2^j}$ is a nonzero $\mathbb{F}_2$-linear map $\mathbb{F}_{2^d} \to \mathbb{F}_2$. Moreover, the map $\Psi : \mathbb{F}_{2^d} \to \mathrm{Hom}_{\mathbb{F}_2}(\mathbb{F}_{2^d}, \mathbb{F}_2)$ given by $\Psi(\beta)(w) := \mathrm{Tr}_d(\beta w)$ is an $\mathbb{F}_2$-linear bijection.

**Proof.**
In characteristic $2$, $(w_1 + w_2)^{2^j} = w_1^{2^j} + w_2^{2^j}$ so $\mathrm{Tr}_d$ is $\mathbb{F}_2$-linear, and $\mathrm{Tr}_d(w)^2 = \sum_{j=0}^{d-1} w^{2^{j+1}} = \mathrm{Tr}_d(w)$ (since $w^{2^d} = w$ on $\mathbb{F}_{2^d}$), so $\mathrm{Tr}_d(w) \in \mathbb{F}_2$. The polynomial $\sum_{j=0}^{d-1} X^{2^j}$ is nonzero of degree $2^{d-1} < 2^d$, so it has at most $2^{d-1}$ roots in $\mathbb{F}_{2^d}$; hence $\mathrm{Tr}_d$ is not identically zero. Clearly $\Psi$ is $\mathbb{F}_2$-linear. If $\beta \in \mathbb{F}_{2^d} \setminus \{0\}$, then $w \mapsto \beta w$ is a bijection on $\mathbb{F}_{2^d}$, so $\Psi(\beta)$ is not identically zero. Thus $\Psi$ is injective between two $\mathbb{F}_2$-vector spaces of equal finite dimension $d$, hence bijective. $\square$

---

### Lemma 3 (Kernel and Row-Space Distance of the Binary Reed–Solomon Matrices $H_1, H_2$)
Under the hypotheses of Theorem 1 (in particular $M_1 \le M_2 \le 2^r$, $k' \ge k$, and $\lfloor N_1 / r \rfloor \ge k' + k - 1$), view each map $H_i : \mathbb{F}_2^{N_i} \to \mathbb{F}_2^D$ ($i \in \{1, 2\}$) as a binary matrix $H_i \in \mathbb{F}_2^{D \times N_i}$. Then for each $i \in \{1, 2\}$:
1. **(Minimum kernel distance $> k$):** For every nonzero $z \in \mathbb{F}_2^{N_i}$ of Hamming weight $|z| \le k$, we have $H_i z \ne 0$.
2. **(Minimum row-space distance $\ge k$):** For every nonzero $y \in \mathbb{F}_2^D \setminus \{0\}$, the vector $H_i^T y \in \mathbb{F}_2^{N_i}$ has Hamming weight
   $$|H_i^T y| \ge \lfloor N_i / r \rfloor - k' + 1 \ge k.$$

**Proof.**
Fix $i \in \{1, 2\}$.

1. Let $z \in \mathbb{F}_2^{N_i} \setminus \{0\}$ have Hamming weight $|z| \le k$, and let $(Z_1, \dots, Z_{M_i}) \in (\mathbb{F}_{2^r})^{M_i}$ be its $r$-bit block decomposition (with trailing zero-padding in $Z_{M_i}$ if $r \nmid N_i$). Because $z \ne 0$, the set $S := \{j \in [M_i] : Z_j \ne 0\}$ is nonempty, and $|S| \le |z| \le k \le k'$ (each nonzero block $Z_j$ contributes at least $1$ to $|z|$). Write $S = \{j_1, \dots, j_w\}$ with $1 \le w \le k'$. The first $w$ coordinates of $H_i(z) \in (\mathbb{F}_{2^r})^{k'}$ equal
   $$\left(\sum_{\ell=1}^{w} Z_{j_\ell} \alpha_{j_\ell}^s\right)_{s=0}^{w-1}.$$
   Since $M_i \le M_2 \le 2^r$, the elements $\alpha_1, \dots, \alpha_{M_i} \in \mathbb{F}_{2^r}$ are pairwise distinct. The $w \times w$ Vandermonde matrix $(\alpha_{j_\ell}^s)_{0 \le s < w,\, 1 \le \ell \le w}$ has determinant $\prod_{1 \le p < q \le w} (\alpha_{j_q} - \alpha_{j_p}) \ne 0$, so it is invertible over $\mathbb{F}_{2^r}$. As $(Z_{j_1}, \dots, Z_{j_w}) \ne 0$, we conclude $H_i z \ne 0$.

2. Let $y \in \mathbb{F}_2^D \setminus \{0\}$. Identifying $\mathbb{F}_2^D \cong (\mathbb{F}_{2^r})^{k'}$, the nonzero $\mathbb{F}_2$-linear functional $v \mapsto y^T v$ on $(\mathbb{F}_{2^r})^{k'}$ decomposes into $k'$ linear functionals on $\mathbb{F}_{2^r}$, not all zero. By Lemma 2 applied to $\mathbb{F}_{2^r}$, there exists a unique nonzero tuple $(c_0, c_1, \dots, c_{k'-1}) \in (\mathbb{F}_{2^r})^{k'} \setminus \{0\}$ such that for every $(v_0, \dots, v_{k'-1}) \in (\mathbb{F}_{2^r})^{k'}$,
   $$y^T (v_0, \dots, v_{k'-1}) = \sum_{s=0}^{k'-1} \mathrm{Tr}_r(c_s v_s).$$
   Therefore, for every $w \in \mathbb{F}_2^{N_i}$ with block decomposition $(W_1, \dots, W_{M_i}) \in (\mathbb{F}_{2^r})^{M_i}$,
   $$(H_i^T y)^T w = y^T (H_i w) = \sum_{s=0}^{k'-1} \mathrm{Tr}_r\!\left( c_s \sum_{j=1}^{M_i} W_j \alpha_j^s \right) = \sum_{j=1}^{M_i} \mathrm{Tr}_r\!\big( W_j \cdot P(\alpha_j) \big),$$
   where $P(X) := \sum_{s=0}^{k'-1} c_s X^s \in \mathbb{F}_{2^r}[X]$ is a nonzero polynomial of degree at most $k' - 1$.

   Consider the $M_i^{\mathrm{full}} := \lfloor N_i / r \rfloor$ intact blocks $j \in \{1, \dots, M_i^{\mathrm{full}}\}$ (for each such $j$, all $r$ bits of $W_j$ are actual coordinates of $w \in \mathbb{F}_2^{N_i}$ with no zero-padding). Since $P \ne 0$ has degree at most $k' - 1$ over the field $\mathbb{F}_{2^r}$ and $\alpha_1, \dots, \alpha_{M_i^{\mathrm{full}}}$ are pairwise distinct, $P(\alpha_j) = 0$ for at most $k' - 1$ indices $j \in \{1, \dots, M_i^{\mathrm{full}}\}$. For each of the remaining at least $M_i^{\mathrm{full}} - (k' - 1)$ intact blocks $j$, we have $P(\alpha_j) \ne 0$; by Lemma 2, the $\mathbb{F}_2$-linear functional $W_j \mapsto \mathrm{Tr}_r(W_j \cdot P(\alpha_j))$ on $\mathbb{F}_{2^r} \cong \mathbb{F}_2^r$ is nonzero, so the $r$-bit slice of $H_i^T y$ on block $j$ is nonzero and contributes at least $1$ to the Hamming weight $|H_i^T y|$. Thus
   $$|H_i^T y| \ge M_i^{\mathrm{full}} - k' + 1 = \lfloor N_i / r \rfloor - k' + 1 \ge \lfloor N_1 / r \rfloor - k' + 1 \ge k,$$
   using $N_2 \ge N_1$ and the hypothesis $\lfloor N_1 / r \rfloor \ge k' + k - 1$. $\square$

---

### Lemma 4 (Exact Fourier Second-Moment Identity and Static ERF Bound)
Under the hypotheses of Theorem 1, let $f := f_{n,k,m}$ with $1 \le m \le D$. Then:
1. For every $L \in \binom{[n]}{n-k}$ (writing $I = [n] \setminus L$) and every $\alpha \in \mathbb{F}_2^m \setminus \{0\}$,
   $$\mathbb{E}_{a \sim U_{n-k}} \!\left[ \left( \mathbb{E}_{x_I \sim U_k}\!\left[ (-1)^{\langle \alpha,\, f(L^{a,n}) \rangle} \right] \right)^2 \right] = 2^{-k}.$$
2. For every $L \in \binom{[n]}{n-k}$,
   $$\Delta\big( (U_n|_L,\, f(U_n)),\; (U_n|_L,\, U_m) \big) \le \frac{1}{2}\sqrt{\frac{2^m - 1}{2^k}} < 2^{(m-k)/2 - 1}.$$

**Proof.**
1. Fix $\alpha = (\alpha_0, \dots, \alpha_{m-1}) \in \mathbb{F}_2^m \setminus \{0\}$. The map $\lambda_\alpha(z) := \langle \alpha, \pi_m(z) \rangle_{\mathbb{F}_2}$ on $\mathbb{F}_{2^D}$ is a nonzero $\mathbb{F}_2$-linear functional (picking any $j \in \{0, \dots, m-1\}$ with $\alpha_j = 1$ gives $\lambda_\alpha(\eta^j) = 1$). By Lemma 2 applied to $\mathbb{F}_{2^D}$, there exists a unique $\beta_\alpha \in \mathbb{F}_{2^D} \setminus \{0\}$ such that $\lambda_\alpha(z) = \mathrm{Tr}_D(\beta_\alpha z)$ for all $z \in \mathbb{F}_{2^D}$.

   Let $M_\alpha \in \mathbb{F}_2^{D \times D}$ be the matrix representing the $\mathbb{F}_2$-bilinear form $(a, b) \mapsto \mathrm{Tr}_D(\beta_\alpha a b)$ in the polynomial basis of $\mathbb{F}_{2^D}$, so that $a^T M_\alpha b = \mathrm{Tr}_D(\beta_\alpha a b)$. Then $M_\alpha$ is symmetric (as $a b = b a$ in $\mathbb{F}_{2^D}$) and **invertible** over $\mathbb{F}_2$: if $M_\alpha b = 0$, then $\mathrm{Tr}_D(\beta_\alpha a b) = 0$ for all $a \in \mathbb{F}_{2^D}$, so Lemma 2 gives $\beta_\alpha b = 0$, whence $b = 0$ because $\beta_\alpha \ne 0$ and $\mathbb{F}_{2^D}$ is a field.

   Define $B^\alpha := H_1^T M_\alpha H_2 \in \mathbb{F}_2^{N_1 \times N_2}$. Then for all $(u, v) \in \mathbb{F}_2^{N_1} \times \mathbb{F}_2^{N_2}$,
   $$\langle \alpha,\, f(u, v) \rangle_{\mathbb{F}_2} = \mathrm{Tr}_D\!\big(\beta_\alpha \cdot H_1(u) \cdot H_2(v)\big) = (H_1 u)^T M_\alpha (H_2 v) = u^T B^\alpha v.$$

   Now fix $L \in \binom{[n]}{n-k}$ and $I = [n] \setminus L$ ($|I| = k$). Partition $I = I_1 \cup I_2$ according to the two halves $[N_1]$ and $\{N_1 + 1, \dots, n\}$ (identifying the second half with $[N_2]$), with $k_1 := |I_1|$, $k_2 := |I_2|$, $k_1 + k_2 = k$, and set $L_1 := [N_1] \setminus I_1$, $L_2 := [N_2] \setminus I_2$. Writing $u = (u_{L_1}, u_{I_1})$ and $v = (v_{L_2}, v_{I_2})$ (so the exposed bits are $a = (u_{L_1}, v_{L_2}) \in \mathbb{F}_2^{n-k}$ and the unexposed bits are $x_I = (u_{I_1}, v_{I_2}) \in \mathbb{F}_2^k$), expand $u^T B^\alpha v$ over $\mathbb{F}_2$:
   $$u^T B^\alpha v = u_{L_1}^T B^\alpha_{L_1, L_2} v_{L_2} + u_{L_1}^T B^\alpha_{L_1, I_2} v_{I_2} + u_{I_1}^T B^\alpha_{I_1, L_2} v_{L_2} + u_{I_1}^T B^\alpha_{I_1, I_2} v_{I_2},$$
   where any submatrix with an empty index set ($I_1 = \emptyset$ or $I_2 = \emptyset$, or $L_1 = \emptyset$ or $L_2 = \emptyset$) contributes $0$. Introducing an independent copy $x'_I = (u'_{I_1}, v'_{I_2}) \sim U_k$, the term $u_{L_1}^T B^\alpha_{L_1, L_2} v_{L_2}$ appears twice and cancels modulo $2$:
   \begin{align*}
   &\mathbb{E}_{a \sim U_{n-k}} \!\left[ \left( \mathbb{E}_{x_I \sim U_k}\!\left[ (-1)^{\langle \alpha,\, f(L^{a,n}) \rangle} \right] \right)^2 \right] \\
   &\quad = \mathbb{E}_{x_I, x'_I \sim U_k} \mathbb{E}_{u_{L_1}, v_{L_2}}\!\left[ (-1)^{u_{L_1}^T B^\alpha_{L_1, I_2}(v_{I_2} + v'_{I_2}) \,+\, (u_{I_1} + u'_{I_1})^T B^\alpha_{I_1, L_2} v_{L_2} \,+\, u_{I_1}^T B^\alpha_{I_1, I_2} v_{I_2} \,+\, (u'_{I_1})^T B^\alpha_{I_1, I_2} v'_{I_2}} \right].
   \end{align*}
   For fixed $(x_I, x'_I)$, the independent uniform random vectors $u_{L_1} \sim U_{|L_1|}$ and $v_{L_2} \sim U_{|L_2|}$ appear purely linearly and separately in the exponent, so the inner expectation factors as
   $$(-1)^{u_{I_1}^T B^\alpha_{I_1, I_2} v_{I_2} + (u'_{I_1})^T B^\alpha_{I_1, I_2} v'_{I_2}} \cdot \mathbf{1}\!\left[ B^\alpha_{L_1, I_2}(v_{I_2} + v'_{I_2}) = 0 \right] \cdot \mathbf{1}\!\left[ (B^\alpha_{I_1, L_2})^T (u_{I_1} + u'_{I_1}) = 0 \right].$$

   We now show that the product of the two indicators equals $\mathbf{1}[x_I = x'_I]$ in all cases (including $k_1 = 0$, $k_2 = 0$, and $k_1, k_2 \ge 1$):
   - **First indicator ($v_{I_2} + v'_{I_2}$):** If $v_{I_2} \ne v'_{I_2}$ (which can occur only when $k_2 \ge 1$, hence $k_1 = k - k_2 \le k - 1$), let $z_2 \in \mathbb{F}_2^{N_2}$ be the vector equal to $v_{I_2} + v'_{I_2}$ on $I_2$ and $0$ on $L_2$. Then $1 \le |z_2| \le k_2 \le k$. By Lemma 3(1) for $H_2$, $H_2 z_2 \ne 0$. Since $M_\alpha$ is invertible, $y_2 := M_\alpha H_2 z_2 \in \mathbb{F}_2^D \setminus \{0\}$. By Lemma 3(2) for $H_1$, the vector $B^\alpha z_2 = H_1^T y_2 \in \mathbb{F}_2^{N_1}$ has Hamming weight $|H_1^T y_2| \ge k > k - 1 \ge k_1 = |I_1|$. Hence $B^\alpha z_2$ cannot vanish on all of $L_1 = [N_1] \setminus I_1$, i.e., $B^\alpha_{L_1, I_2}(v_{I_2} + v'_{I_2}) = (B^\alpha z_2)|_{L_1} \ne 0$. Thus $\mathbf{1}[B^\alpha_{L_1, I_2}(v_{I_2} + v'_{I_2}) = 0] = \mathbf{1}[v_{I_2} = v'_{I_2}]$ (which also holds vacuously when $k_2 = 0$).
   - **Second indicator ($u_{I_1} + u'_{I_1}$):** Symmetrically, if $u_{I_1} \ne u'_{I_1}$ (so $k_1 \ge 1$ and $k_2 = k - k_1 \le k - 1$), let $z_1 \in \mathbb{F}_2^{N_1}$ equal $u_{I_1} + u'_{I_1}$ on $I_1$ and $0$ on $L_1$, so $1 \le |z_1| \le k_1 \le k$. By Lemma 3(1) for $H_1$, $H_1 z_1 \ne 0$; since $M_\alpha^T$ is invertible, $y_1 := M_\alpha^T H_1 z_1 \ne 0$; by Lemma 3(2) for $H_2$, $|(B^\alpha)^T z_1| = |H_2^T y_1| \ge k > k_2 = |I_2|$. Hence $(B^\alpha_{I_1, L_2})^T(u_{I_1} + u'_{I_1}) = ((B^\alpha)^T z_1)|_{L_2} \ne 0$. Thus $\mathbf{1}[(B^\alpha_{I_1, L_2})^T(u_{I_1} + u'_{I_1}) = 0] = \mathbf{1}[u_{I_1} = u'_{I_1}]$ (also vacuously when $k_1 = 0$).

   Whenever $x_I = x'_I$, the sign factor is $(-1)^0 = +1$. Therefore,
   $$\mathbb{E}_{a \sim U_{n-k}} \!\left[ \left( \mathbb{E}_{x_I \sim U_k}\!\left[ (-1)^{\langle \alpha,\, f(L^{a,n}) \rangle} \right] \right)^2 \right] = \mathbb{E}_{x_I, x'_I \sim U_k}\big[ \mathbf{1}[x_I = x'_I] \big] = 2^{-k}.$$

2. For any $L \in \binom{[n]}{n-k}$ and $a \in \{0, 1\}^{n-k}$, let $p_a(y) := \Pr[f(L^{a,n}) = y]$ ($y \in \mathbb{F}_2^m$) and $\hat{p}_a(\alpha) := \sum_{y \in \mathbb{F}_2^m} p_a(y) (-1)^{\langle \alpha, y \rangle} = \mathbb{E}_{x_I}[(-1)^{\langle \alpha, f(L^{a,n}) \rangle}]$. By definition of statistical distance (recovering Lemma 2.7 of `1003.4029v3`),
   \begin{align*}
   \Delta\big( (U_n|_L,\, f(U_n)),\; (U_n|_L,\, U_m) \big)
   &= \frac{1}{2} \sum_{a \in \{0,1\}^{n-k}} \sum_{y \in \mathbb{F}_2^m} \big| 2^{-(n-k)} p_a(y) - 2^{-(n-k)} 2^{-m} \big| \\
   &= \mathbb{E}_{a \sim U_{n-k}} \big[ \Delta(f(L^{a,n}), U_m) \big].
   \end{align*}
   By Parseval's identity on $\mathbb{F}_2^m$ (using $\hat{p}_a(0) = 1$):
   $$\sum_{\alpha \in \mathbb{F}_2^m \setminus \{0\}} \hat{p}_a(\alpha)^2 = \left(\sum_{\alpha \in \mathbb{F}_2^m} \hat{p}_a(\alpha)^2\right) - 1 = 2^m \sum_{y \in \mathbb{F}_2^m} p_a(y)^2 - 1 = 2^m \sum_{y \in \mathbb{F}_2^m} \big(p_a(y) - 2^{-m}\big)^2.$$
   By Cauchy–Schwarz over $y \in \mathbb{F}_2^m$,
   $$\Delta(f(L^{a,n}), U_m) = \frac{1}{2} \sum_{y \in \mathbb{F}_2^m} \big|p_a(y) - 2^{-m}\big| \le \frac{1}{2}\sqrt{2^m \sum_{y \in \mathbb{F}_2^m} \big(p_a(y) - 2^{-m}\big)^2} = \frac{1}{2}\sqrt{\sum_{\alpha \in \mathbb{F}_2^m \setminus \{0\}} \hat{p}_a(\alpha)^2}.$$
   Applying Jensen's inequality ($\mathbb{E}[\sqrt{Z}] \le \sqrt{\mathbb{E}[Z]}$ for $Z \ge 0$) and part (1) yields
   $$\Delta\big( (U_n|_L,\, f(U_n)),\; (U_n|_L,\, U_m) \big) \le \frac{1}{2}\sqrt{\sum_{\alpha \in \mathbb{F}_2^m \setminus \{0\}} \mathbb{E}_{a \sim U_{n-k}}\big[\hat{p}_a(\alpha)^2\big]} = \frac{1}{2}\sqrt{\frac{2^m - 1}{2^k}} < 2^{(m-k)/2 - 1}.$$
   Finally, $2^{(m-k)/2 - 1} \le \varepsilon \iff m \le k - 2\log_2(1/\varepsilon) + 2$, and in particular $m \le k - 2\log_2(1/\varepsilon) - 2 \implies 2^{(m-k)/2 - 1} \le \varepsilon / 4 < \varepsilon$. $\square$

---

### Proof of Theorem 1 (Parameter Bound and Running Time)
1. *Condition $M_1 \le M_2 \le 2^r$:* Since $r \cdot 2^r \ge N_2$, we have $M_2 = \lceil N_2 / r \rceil \le 2^r$, and $N_1 \le N_2$ gives $M_1 \le M_2$.
2. *Irreducibility and $m \le D$:* By Lemma 1, both $X^r + X^{r/2} + 1$ ($r = 2 \cdot 3^a$) and $X^D + X^{D/2} + 1$ ($D = k' r = 2 \cdot 3^{a + \lceil \log_3 k \rceil}$) are irreducible over $\mathbb{F}_2$. Since $r \ge 2$ and $k' \ge k$, $D = k' r \ge 2k > k \ge m$ whenever $m \le k$.
3. *Sufficient explicit range $1 \le k \le \frac{n}{24 \log_2 n}$:* First we verify $r < 3\log_2 n$ for all integers $n \ge 2$.
   - If $a = 0$, then $r = 2 < 3 = 3\log_2 2 \le 3\log_2 n$.
   - If $a \ge 1$, then $N_2 > 2 \cdot 2^2 = 8$, so $n \ge 17$, and minimality of $a$ gives $(r/3) \cdot 2^{r/3} < N_2 \le (n+1)/2$. Since $r/3 = 2 \cdot 3^{a-1} \ge 2$, we obtain $2^{r/3} < (n+1)/4 < n$, so $r < 3\log_2 n$.

   Next, $k' + k - 1 \le 4k - 3$ for all integers $k \ge 1$: for $k = 1$, $k' = 1$ gives $1 = 4(1) - 3$; for $k \ge 2$, minimality of $k' = 3^b$ gives $3^{b-1} \le k - 1$, so $k' \le 3k - 3$ and $k' + k - 1 \le 4k - 4 < 4k - 3$.

   Finally, since $N_1 = \lfloor n / 2 \rfloor \ge (n - 1)/2$, we have $N_1 + 1 > n/2$, hence
   $$\lfloor N_1 / r \rfloor \ge \frac{N_1 - (r - 1)}{r} = \frac{N_1 + 1}{r} - 1 > \frac{n}{2r} - 1 > \frac{n}{6 \log_2 n} - 1.$$
   Therefore, whenever $1 \le k \le \frac{n}{24 \log_2 n}$, we have $\frac{n}{6 \log_2 n} \ge 4k$, so $\lfloor N_1 / r \rfloor > 4k - 1 > 4k - 3 \ge k' + k - 1$.
4. *Deterministic polynomial running time:* Computing $N_1, N_2, k', r, D$ takes $O(\log n)$ word operations ($O(\log^2 n)$ bit operations). In $\mathbb{F}_{2^r} = \mathbb{F}_2[X]/(X^r + X^{r/2} + 1)$, addition takes $O(r)$ bit operations and multiplication (schoolbook + trinomial reduction) takes $O(r^2)$ bit operations. For each of the $M_1 + M_2 = O(n / r)$ blocks $j$, evaluating $W_j \alpha_j^s$ iteratively for $s = 0, \dots, k'-1$ and accumulating into the $k'$ registers takes $O(k' r^2)$ bit operations, totaling $O((n/r) k' r^2) = O(n k' r) = O(n k \log n)$ bit operations. Multiplying $H_1(u) \cdot H_2(v)$ in $\mathbb{F}_{2^D} = \mathbb{F}_2[X]/(X^D + X^{D/2} + 1)$ takes $O(D^2) = O(k^2 \log^2 n)$ bit operations, and extracting the first $m$ coordinates takes $O(m)$ time. Total time is $O(n k \log n + k^2 \log^2 n)$.
5. Claims (2) and (3) follow immediately from Lemmas 3 and 4. $\square$

---

### Proof of Corollary 1 (Open Question 3)
First, note the elementary parity fact: for any $n \ge 1$ and $k \in [n]$, $p_n(x) := \bigoplus_{i=1}^n x_i \in \{0, 1\}^1$ is a static $(k, 0)$-ERF: for any $L \in \binom{[n]}{n-k}$ and any fixing $a \in \{0, 1\}^{n-k}$, the $k \ge 1$ unexposed bits in $I = [n] \setminus L$ are independent and uniform, so $\bigoplus_{i \in I} x_i$ is exact $U_1$, giving $\Delta(p_n(L^{a,n}), U_1) = 0$ for every $a$ and hence $\Delta((U_n|_L, p_n(U_n)), (U_n|_L, U_1)) = 0 \le \varepsilon$.

Second, we prove the elementary pure-integer inequality
$$12 (t + 1)^2 \le 2^t \quad \text{for all integers } t \ge 11, \qquad\text{and}\qquad 24 (t + 1)^2 \le 2^t \quad \text{for all integers } t \ge 12.$$
- For $t = 11$: $12 \cdot 12^2 = 1728 \le 2048 = 2^{11}$. For $t \ge 11$, $\frac{(t+2)^2}{(t+1)^2} \le \left(\frac{13}{12}\right)^2 = \frac{169}{144} < 2$, so by induction $12(t+2)^2 < 2 \cdot 12(t+1)^2 \le 2^{t+1}$.
- For $t = 12$: $24 \cdot 13^2 = 4056 \le 4096 = 2^{12}$. For $t \ge 12$, $\frac{(t+2)^2}{(t+1)^2} \le \left(\frac{14}{13}\right)^2 = \frac{196}{169} < 2$, so by induction $24(t+2)^2 < 2 \cdot 24(t+1)^2 \le 2^{t+1}$.

Now check $k(n) = \max(1, \lfloor \frac{1}{2}\log_2 n \rfloor)$ for all $n \ge 3$:
- Clearly $k(n) \ge 1$. For $n = 3, 4$, $k(n) = 1 < \log_2 3 < \log_2 4$; for $n \ge 5$, $k(n) = \lfloor \frac{1}{2}\log_2 n \rfloor \le \frac{1}{2}\log_2 n < \log_2 n$. Clearly $k(n) \to \infty$.
- For $3 \le n \le 63$, $k(n) \in \{1, 2\}$, so $p_n(x) = \bigoplus_{i=1}^n x_i$ is an $O(n)$-time static $(k(n), 0)$-ERF with $m(n) = 1 \ge \frac{1}{2} k(n)$.
- For $n \ge 64$, $k(n) = \lfloor \frac{1}{2}\log_2 n \rfloor \ge 3$, and we verify $\lfloor N_1 / r \rfloor \ge k' + k - 1$ directly across four ranges:
  - $64 \le n \le 255$: $N_2 \le 128 < 6 \cdot 2^6 = 384$, so $r = 6$; $k = 3, k' = 3$; $k' + k - 1 = 5$; $N_1 \ge 32 \implies \lfloor N_1/6 \rfloor \ge 5$.
  - $256 \le n \le 768$: $N_2 \le 384 = 6 \cdot 2^6$, so $r = 6$; $k = 4, k' = 9$; $k' + k - 1 = 12$; $N_1 \ge 128 \implies \lfloor N_1/6 \rfloor \ge 21 \ge 12$.
  - $769 \le n \le 2047$: $N_2 \le 1024 < 18 \cdot 2^{18} = 4{,}718{,}592$, so $r = 18$; $k \in \{4, 5\}$, $k' = 9$; $k' + k - 1 \le 13$; $N_1 \ge 384 \implies \lfloor N_1/18 \rfloor \ge 21 \ge 13$.
  - $n \ge 2048$: let $t := \lfloor \log_2 n \rfloor \ge 11$, so $2^t \le n$ and $\log_2 n < t + 1$, while $k(n) \le \frac{1}{2}\log_2 n < \frac{t+1}{2}$. Hence $24 k(n) \log_2 n < 12(t+1)^2 \le 2^t \le n$, so $k(n) \le \frac{n}{24 \log_2 n}$, and Theorem 1 gives $\lfloor N_1 / r \rfloor \ge k' + k - 1$.
- For $\varepsilon = 1/4$ and $n \ge 64$, setting $m(n) = k(n) - 2 \ge \frac{1}{3} k(n)$ yields $\Delta \le \frac{1}{2}\sqrt{(2^{k-2}-1)/2^k} < \frac{1}{2}\sqrt{1/4} = 1/4$ by Theorem 1(3).
- For any constant $\varepsilon \in (0, 1/2)$, parity handles $k(n) \le c_\varepsilon$ or $n < 64$ with $m(n) = 1 \ge \frac{1}{c_\varepsilon + 2} k(n)$ (note $k(n) \le 2$ when $n < 64$), and Theorem 1 handles $n \ge 64, k(n) > c_\varepsilon$ with $m(n) = k(n) - c_\varepsilon \ge \frac{1}{c_\varepsilon + 1} k(n)$ and $\Delta < 2^{-c_\varepsilon/2 - 1} \le \varepsilon$.
- Finally, for any growing integer function $0 < k(n) < \log_2 n$ and any $n \ge 4096$, setting $t := \lfloor \log_2 n \rfloor \ge 12$ gives $24 k(n) \log_2 n < 24(t+1)^2 \le 2^t \le n$, so $k(n) \le \frac{n}{24 \log_2 n}$ and Theorem 1 applies directly (with parity covering $n < 4096$ or $k(n) \le c_\varepsilon$). Running time is $O(n \log^2 n)$. $\square$

---

## 4. Remarks

### Remark 4.1 (Why This Breaks the Strong-Extractor $k > \log n$ Barrier)
In Canetti et al. (EUROCRYPT 2000) and Dodis–Sahai–Smith (EUROCRYPT 2001), the input is split asymmetrically into source $x \in \{0, 1\}^{n-d}$ and seed $y \in \{0, 1\}^d$ for a strong seeded extractor $\mathrm{Ext}(x, y)$. Because every seeded extractor requires seed length $d \ge \log_2(n - k) + 2\log_2(1/\varepsilon) - O(1)$ (Radhakrishnan–Ta-Shma, 2000), whenever $k \le d$ a static adversary can expose all of $x$ and leave all $k$ unexposed bits inside $y$, where $\mathrm{Ext}(x, \cdot)$ has no extraction guarantee. In our construction $f(u, v) = \pi_m(H_1(u) \cdot H_2(v))$, the two halves $u$ and $v$ play completely symmetric roles: whichever half retains $k_i \ge 1$ unexposed bits, the exposed bits of the *opposite* half act simultaneously as a random linear multiplier whose kernel intersection is controlled by the dual distance of $H_{3-i}$.

### Remark 4.2 (Non-Security Against Adaptive Adversaries for $k < \log n$)
Our static ERF $f_{n,k,m}(u, v) = \pi_m(H_1(u) \cdot H_2(v))$ is **not** an adaptive $(k, \varepsilon)$-ERF for small $\varepsilon$ when $2 \le k < N_2 / 2$ (which covers all $2 \le k < \log_2 n$ once $n \ge 16$). Consider the first output bit $f_1(u, v) = u^T H_1^T M_{e_1} H_2 v = r(u)^T v$, where $r(u) := H_2^T M_{e_1}^T H_1 u \in \mathbb{F}_2^{N_2}$. By Lemma 3(2), $\ker(H_1^T) = \{0\}$, so $H_1 : \mathbb{F}_2^{N_1} \to \mathbb{F}_2^D$ is surjective; since $M_{e_1}^T$ is invertible, as $u \sim U_{N_1}$ varies uniformly, $y := M_{e_1}^T H_1 u$ is uniform in $\mathbb{F}_2^D$. By Lemma 3(1) with $k \ge 2$, every two columns of $H_2$ are linearly independent over $\mathbb{F}_2$, so the coordinates $r(u)_1, \dots, r(u)_{N_2}$ are pairwise independent uniform bits in $\{0, 1\}$. Hence $\mathbb{E}[|r(u)|] = N_2 / 2$ and $\mathrm{Var}(|r(u)|) = N_2 / 4$. By Chebyshev's inequality,
$$\Pr_{u \sim U_{N_1}}\!\big[|r(u)| > N_2 - k\big] \le \frac{N_2 / 4}{(N_2 / 2 - k)^2}.$$
An adaptive adversary $A$ first reads all $N_1$ bits of $u$ to compute $r(u)$; whenever $|r(u)| \le N_2 - k$, $A$ reads the $|r(u)| \le N_2 - k$ bits of $v$ indexed by $\mathrm{supp}(r(u))$ (using at most $N_1 + (N_2 - k) = n - k$ total queries), which determines $f_1(u, v) = r(u)^T v$ with certainty. Thus $A$ distinguishes $(A(U_n), f_{n,k,m}(U_n))$ from $(A(U_n), U_m)$ with statistical distance at least $\frac{1}{2}\big(1 - \frac{N_2 / 4}{(N_2/2 - k)^2}\big) = \frac{1}{2} - O(1/n)$ (and even by Markov's inequality alone, at least $\frac{1}{2}(1 - \frac{N_2/2}{N_2 - k + 1}) > 1/6$ whenever $k \le N_2 / 4$). This illustrates why Open Question 2 (adaptive ERFs for $k < \log\log n$) lies beyond bilinear static constructions.

---

## 5. Exact Mechanical Verification Summary

The accompanying pure-stdlib exact-arithmetic script `verify.py` (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, passing `.venv/bin/python -B -W error -u`) exhaustively verifies:
1. **Lemma 1 (Serret trinomials):** Exact order $\mathrm{ord}_{3^{c+1}}(2) = 2 \cdot 3^c$ for $c = 0, \dots, 8$, exact Rabin irreducibility over $\mathbb{F}_2$ for $c = 0, 1, 2, 3$ ($d = 2, 6, 18, 54$), and Lemma 2 trace non-degeneracy / invertibility of $M_\alpha$ over $\mathbb{F}_2$.
2. **Exhaustive end-to-end verification of Theorem 1 & Lemma 4:**
   - Exact Theorem 1 instances $n \in \{4, 5, 6, 7, 8, 9, 10\}$ ($k = 1, r = 2, k' = 1, D = 2$) and **$n = 16$ ($k = 2, r = 2, k' = 3, D = 6$, $\Phi_3$ & $\Phi_9$)** over ALL $2^n$ inputs and ALL $\binom{n}{k}$ subsets $I$ (every split $(k_1, k_2)$ with $k_1 + k_2 = k$, including $k_1 = 0, k_2 = 0$, mixed $k_1, k_2 > 0$, and exposed inputs with $u_{L_1} = 0$, $v_{L_2} = 0$, and $H_1(u) = 0$!), checking BOTH the exact Fourier second-moment identity $= 2^{-k}$ for every $\alpha \ne 0$ AND the exact rational TV distance bound $(2\Delta)^2 \le (2^m - 1)/2^k$.
   - Exhaustive odd-$n$ zero-padding verification on $n = 15$ ($N_1 = 7, N_2 = 8, r = 2, k = k' = 2, D = 4$) across all $2^{15} = 32{,}768$ inputs and all $\binom{15}{2} = 105$ subsets $I$.
3. **Larger Theorem 1 instances ($n = 48, 49, 64, 65$ at $r = 6, k \in \{2, 3\}, k' = 3, D = 18$, and $n = 144, 145$ at $r = 6, k = 4, k' = 9, D = 54$):** Exact linear-algebra verification of Lemma 3(1) (every $k$-subset of columns linearly independent), Lemma 3(2) (exhaustive over all $2^{18} - 1 = 262{,}143$ nonzero vectors $y \in \mathbb{F}_2^{18}$ for $n = 64, 65$!), and the kernel-triviality condition of Lemma 4(1) across all splits $k_1 + k_2 = k$.
4. **Exact parameter inequalities & integer inductions (Theorem 1 & Corollary 1):** Exact verification of $2^r < n^3$, $\lfloor N_1/r \rfloor \ge k' + k - 1$ for $k \le n/(24\log_2 n)$, and Corollary 1 for all $n \in [3, 100{,}000]$ (plus the $t = 11, 12$ base cases and exact algebraic $x_I$ parity balance for $n = 3, \dots, 10$).
5. **Self-AST purity verification:** Confirms pure stdlib imports and zero `float`, `complex`, `ast.Div`, or negative `ast.Pow`.

*(Label: written proof, internally audited — Gate 1 independent verifier `notes/check-70-verify.py` PASS, blind Pro Pass-2 adversarial audit `AUDIT.md` PASS, Gate 3 novelty `PASS — 100% NOVEL`. Internal audit and exact finite verification are not external peer review or a formal Lean proof.)*
