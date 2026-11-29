# Resolution of de Graaf–Valiant (2002) §5: Exact Symmetric $\mathbb{Z}_m$-Degree for $(n/4, 3n/4)$, Refutation of $O(n^{1/\log_p m})$ Tightness, and Relativized Separation $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for All $m \ge 2$

## 1. Exact Primary-Source Statement and Summary of Results

**Primary source:** Mart de Graaf and Paul Valiant, *"Comparing $\mathsf{EQP}$ and $\mathsf{MOD}_{p^k}\mathsf{P}$ using Polynomial Degree Lower Bounds"*, `arXiv:quant-ph/0211179v1` (November 27, 2002), Section 5 (*Discussion and Open Problems*), `tools/.arxiv_cache/eprint/quant-ph_0211179/main.tex` lines 401–411:

> "We studied the degree of a polynomial $q:\mathbb{Z}_m^n\to\mathbb{Z}_m$, that for all $x\in\{0,1\}^n$ has $q(x)\neq 0$ if $|x|=n/4$, and $q(x)=0$ if $|x|=3n/4$. We have proven a linear lower bound when $m$ is a prime power, and an upper bound of $\mathcal{O}(n^{1/\log_p m})$, if $m$ is a squarefree composite with largest prime factor $p$. The former result implies a relativized separation of $\mathsf{EQP}$ from $\mathsf{MOD}_{p^k}\mathsf{P}$.
>
> A number of open questions are left by this research. First of all, can we prove that the upper bound of $\mathcal{O}(n^{1/\log_p m})$ is tight? And second, what can we say about general composite $m$, instead of *squarefree* composite $m$? Establishing a good lower bound in the latter case would show a relativized separation of $\mathsf{EQP}$ from $\mathsf{MOD}_m\mathsf{P}$ for all $m$."

### Formal Definitions (matching `main.tex` §§2–4)

- For any $n$ with $4 \mid n$, let $N := n/4 \ge 1$, and let $g_n$ denote the partial Boolean function on $\{0,1\}^n$ defined by $g_n(x) = 1$ if $|x| = N$ and $g_n(x) = 0$ if $|x| = 3N$, where $|x| = \sum_{i=1}^n x_i$.
- Following `main.tex` Definition 3 (L161–167), a multilinear polynomial $q \in \mathbb{Z}_m[x_1, \dots, x_n]$ *(one-sidedly) represents* a partial Boolean function $f$ over $\mathbb{Z}_m$ if for all $x \in \mathrm{dom}(f)$, $q(x) \equiv 0 \pmod m \iff f(x) = 0$. Denote by $\deg(f, m)$ the minimum degree of a polynomial representing $f$ over $\mathbb{Z}_m$, and by $\deg^{\mathrm{sym}}(f, m)$ the minimum degree of a *symmetric* polynomial representing $f$ over $\mathbb{Z}_m$.
- For any integer $m \ge 2$ with prime factorization $m = \prod_{i=1}^r p_i^{e_i}$ ($p_1 < \dots < p_r$ distinct primes, $e_i \ge 1$), let $r = \omega(m)$ be the number of distinct prime factors of $m$, $\mathrm{rad}(m) := \prod_{i=1}^r p_i$, and $\epsilon_2(m) := 2$ if $2 \mid m$ and $\epsilon_2(m) := 1$ if $2 \nmid m$. Write $v_p(k)$ for the $p$-adic valuation of a positive integer $k$ (the largest $v \ge 0$ with $p^v \mid k$).
- Following `main.tex` Definitions 1–2 (L116–130), $\mathsf{MOD}_m\mathsf{P}^A$ is the class of languages $L$ decided by a polynomial-time nondeterministic oracle Turing machine $M$ such that $x \in L \implies \#M^A(x) \not\equiv 0 \pmod m$ and $x \notin L \implies \#M^A(x) \equiv 0 \pmod m$; $\mathsf{EQP}^A$ is the class of languages decided by a polynomial-time exact quantum oracle machine accepting with probability $1$ on $x \in L$ and probability $0$ on $x \notin L$ (in the exact same model as de Graaf–Valiant Corollary 4, `main.tex` L259–289; moreover, we give an explicit finite algebraic gate realization depending only on $m$).

### Summary of Main Results and Explicit Scope

We settle both open problems in Section 5 of de Graaf–Valiant (2002):

1. **Theorem 1 (Exact Symmetric Degree Formula, Refutation of Open Problem 1, and General Composite Upper Bound):**
   For **every** integer $m = \prod_{i=1}^r p_i^{e_i} \ge 2$ (prime power, squarefree composite, or arbitrary composite) and **every** $n = 4N$ ($N \ge 1$), the exact symmetric representing degree of $g_n$ over $\mathbb{Z}_m$ is
   $$\deg^{\mathrm{sym}}(g_{4N}, m) \;=\; \min_{1 \le i \le r} p_i^{\max\big(0,\; v_{p_i}(2N) - e_i + 1\big)}.$$
   Consequently:
   - **(a) Universal $O(n^{1/r})$ upper bound for all composite $m$:** For every $m \ge 2$ with $r = \omega(m)$ distinct prime factors and every $n = 4N$,
     $$\deg(g_n, m) \;\le\; \deg^{\mathrm{sym}}(g_n, m) \;\le\; \max\!\left(1,\; \left(\frac{\epsilon_2(m)\cdot\mathrm{rad}(m)}{4m} \cdot n\right)^{1/r}\right) \;=\; O\!\left(n^{1/r}\right).$$
   - **(b) Unconditional refutation of Open Problem 1 for every squarefree composite $m$:** If $m = p_1 \cdots p_r$ is any squarefree composite ($r \ge 2$) with largest prime factor $p = p_r$, then $m = \prod_{i=1}^r p_i < p^r$, so $\log_p m < r$ and hence
     $$\frac{1}{r} \;<\; \frac{1}{\log_p m} \qquad \text{strictly for every squarefree composite } m.$$
     Thus de Graaf–Valiant's upper bound $O(n^{1/\log_p m})$ is **not tight** for *any* squarefree composite $m$ (e.g., for $m = 6$, $O(n^{1/2}) \ll O(n^{1/\log_3 6}) \approx O(n^{0.6131})$; for $m = 10$, $O(n^{1/2}) \ll O(n^{0.6990})$; for $m = 30$, $O(n^{1/3}) \ll O(n^{0.4732})$; for $m = 2p$ as $p \to \infty$, $O(n^{1/2})$ vs. $O(n^{1 - o(1)})$).
   - **(c) Exact tightness of $\Theta_m(n^{1/r})$ for symmetric polynomials:** For every $m \ge 2$, there exist infinitely many $n_T = 4N_T$ such that
     $$\left(\frac{\epsilon_2(m)}{4m} \cdot n_T\right)^{1/r} \;<\; \deg^{\mathrm{sym}}(g_{n_T}, m) \;\le\; \left(\frac{\epsilon_2(m)\cdot\mathrm{rad}(m)}{4m} \cdot n_T\right)^{1/r},$$
     so $\max_{n' \le n,\, 4 \mid n'} \deg^{\mathrm{sym}}(g_{n'}, m) = \Theta_m(n^{1/r})$ for every general composite $m$ (squarefree or not).

2. **Theorem 2 & Corollary 2.2 (Linear Non-Symmetric $\mathbb{Z}_m$-Degree Lower Bound and Relativized Separation $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for ALL $m \ge 2$):**
   For **every** integer $m = \prod_{j=1}^r p_j^{e_j} \ge 2$ (prime power, squarefree composite, or general composite), we construct an explicit $r$-block exact-Grover promise function $F_s$ on $n = \sum_{j=1}^r n_j = \Theta_m(2^s)$ Boolean variables (block $j$ has length $n_j = (2p_j + 2)p_j^{t_j}$ and promised weight $A_j = p_j^{t_j}$ vs. $B_j = (2p_j + 1)p_j^{t_j}$; $F_s = 1$ iff all $r$ blocks have weight $A_j$, $F_s = 0$ iff at least one block has weight $B_j$) and prove:
   - **Theorem 2:** Every (not necessarily symmetric!) one-sided representing polynomial $q \in \mathbb{Z}_m[x_1, \dots, x_n]$ for $F_s$ satisfies the linear lower bound
     $$\deg(F_s, m) \;>\; \min_{1 \le j \le r} \frac{p_j^{t_j}}{2 p_j^{e_j - 1} - 1} \;=\; \Omega_m(n).$$
   - **Corollary 2.2:** For **every** integer $m \ge 2$, there exists an oracle $A$ such that
     $$\mathsf{EQP}^A \;\not\subseteq\; \mathsf{MOD}_m\mathsf{P}^A,$$
     where the separating language $L_A \in \mathsf{EQP}^A$ is decided with exact probability $1$ using $2r$ quantum queries via virtual $(1/4, 3/4)$ Grover padding on $4 p_j^{t_j + 1}$ states per block.

3. **Explicit Open Scope Note:**
   While Theorem 1 settles Open Problem 1 completely (`NO` for every squarefree composite $m$) and extends the exact symmetric degree characterization to all general composite $m$, and Theorem 2 + Corollary 2.2 unconditionally achieve the relativized separation $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ sought in Open Problem 2 for every composite $m \ge 2$, proving a super-constant (or $\omega(\mathrm{polylog}\, n)$) *non-symmetric* degree lower bound specifically for the single-block function $g_n$ ($|x| = n/4$ vs. $|x| = 3n/4$) over composite $m$ — and deciding whether non-symmetric polynomials can beat $O(n^{1/r})$ for $g_n$ — remains open (directly parallel to the Barrington–Beigel–Rudich 1994 / Tardos–Barrington 1998 barrier for $\mathrm{OR}_n \pmod 6$).

---

## 2. Proof of Theorem 1: Exact Symmetric Degree and Refutation of Open Problem 1

Let $m = \prod_{i=1}^r p_i^{e_i} \ge 2$ and $n = 4N$ ($N \ge 1$). For each $i \in \{1, \dots, r\}$, set
$$k_i := \max\big(0,\; v_{p_i}(2N) - e_i + 1\big), \qquad d^*(N, m) := \min_{1 \le i \le r} p_i^{k_i}.$$
Note first that $d^*(N, m) \le n$: if $k_i = 0$ then $p_i^{k_i} = 1 \le 4N$; if $k_i \ge 1$ then $k_i \le v_{p_i}(2N)$ (since $e_i \ge 1$), so $p_i^{k_i} \mid 2N$ and hence $p_i^{k_i} \le 2N = n/2 < n$.

### Lemma 1.1 (Exact Prime-Power Binomial Periodicity)
Let $p$ be a prime, $e \ge 1$, $N \ge 1$, and $k := \max(0,\, v_p(2N) - e + 1)$. Then:
1. For every integer $j$ with $0 \le j < p^k$,
   $$\binom{3N}{j} \equiv \binom{N}{j} \pmod{p^e}.$$
2. For $j = p^k$,
   $$\binom{3N}{p^k} \not\equiv \binom{N}{p^k} \pmod{p^e}.$$

*Proof.*
- **Case $k = 0$:** Then $p^k = 1$ and $v_p(2N) \le e - 1 < e$. Part 1 only concerns $j = 0$, where $\binom{3N}{0} = 1 = \binom{N}{0}$. For Part 2 ($j = 1$), $\binom{3N}{1} - \binom{N}{1} = 2N$, and $v_p(2N) < e$ gives $2N \not\equiv 0 \pmod{p^e}$.
- **Case $k \ge 1$:** Write $3N = N + 2N$. By Vandermonde's identity, for every $j \ge 1$,
  $$\binom{3N}{j} - \binom{N}{j} \;=\; \sum_{a = 1}^{j} \binom{N}{j - a} \binom{2N}{a}. \tag{1}$$
  For every integer $a$ with $1 \le a < p^k$, we have $p^k \nmid a$, so $v_p(a) \le k - 1$. From the exact integer identity $a \binom{2N}{a} = 2N \binom{2N - 1}{a - 1}$, taking $p$-adic valuations gives
  $$v_p\!\left(\binom{2N}{a}\right) \;=\; v_p(2N) - v_p(a) + v_p\!\left(\binom{2N - 1}{a - 1}\right) \;\ge\; v_p(2N) - (k - 1) \;=\; e. \tag{2}$$
  1. If $0 \le j < p^k$, then every term $1 \le a \le j$ in $(1)$ satisfies $a < p^k$ and hence $p^e \mid \binom{2N}{a}$ by $(2)$. Thus $\binom{3N}{j} \equiv \binom{N}{j} \pmod{p^e}$.
  2. If $j = p^k$, every term $1 \le a \le p^k - 1$ in $(1)$ is divisible by $p^e$ by $(2)$, leaving only the $a = p^k$ term:
     $$\binom{3N}{p^k} - \binom{N}{p^k} \;\equiv\; \binom{2N}{p^k} \pmod{p^e}.$$
     By $p^k \binom{2N}{p^k} = 2N \binom{2N - 1}{p^k - 1}$, we have $v_p\!\left(\binom{2N}{p^k}\right) = v_p(2N) - k + v_p\!\left(\binom{2N - 1}{p^k - 1}\right) = (e - 1) + v_p\!\left(\binom{2N - 1}{p^k - 1}\right)$. Since $k = v_p(2N) - e + 1 \le v_p(2N)$, we have $p^k \mid 2N$, so the integer $2N - p^k \ge 0$ has its lowest $k$ base-$p$ digits all equal to $0$, whereas $p^k - 1$ has its lowest $k$ base-$p$ digits all equal to $p - 1$ and all higher digits equal to $0$. Therefore adding $(2N - p^k) + (p^k - 1) = 2N - 1$ in base $p$ produces **zero carries**. By Kummer's theorem (equivalently, Lucas's theorem), $p \nmid \binom{2N - 1}{p^k - 1}$, so $v_p\!\left(\binom{2N - 1}{p^k - 1}\right) = 0$. Hence $v_p\!\left(\binom{2N}{p^k}\right) = e - 1 < e$, proving $\binom{3N}{p^k} \not\equiv \binom{N}{p^k} \pmod{p^e}$. $\square$

### Proof of Theorem 1

1. **Exact formula $\deg^{\mathrm{sym}}(g_{4N}, m) = d^*(N, m)$:**
   - **Lower bound ($\ge$):** By Möbius inversion on $\{0, 1\}^n$ (which uses only integer signs $\pm 1$ and hence holds over any commutative ring $\mathbb{Z}_m$), every multilinear polynomial over $\mathbb{Z}_m$ is uniquely determined by its values on $\{0, 1\}^n$, so any symmetric multilinear polynomial $q \in \mathbb{Z}_m[x_1, \dots, x_n]$ of degree $d < d^*(N, m)$ has the form $q(x) = \sum_{j=0}^d c_j e_j(x) = \sum_{j=0}^d c_j \binom{|x|}{j} \pmod m$, where $e_j(x) = \sum_{|S|=j} \prod_{t \in S} x_t$. Since $d < p_i^{k_i}$ for every $i \in \{1, \dots, r\}$, Lemma 1.1(1) gives $\binom{3N}{j} \equiv \binom{N}{j} \pmod{p_i^{e_i}}$ for all $0 \le j \le d$ and all $i \in \{1, \dots, r\}$. Hence $q(x) \equiv q(y) \pmod{p_i^{e_i}}$ whenever $|x| = N$ and $|y| = 3N$, for every $i$. By the Chinese Remainder Theorem, $q(x) \equiv q(y) \pmod m$, so $q$ cannot satisfy $q(y) \equiv 0 \pmod m$ and $q(x) \not\equiv 0 \pmod m$. Thus $\deg^{\mathrm{sym}}(g_{4N}, m) \ge d^*(N, m)$.
   - **Upper bound ($\le$):** Choose $i^* \in \{1, \dots, r\}$ attaining $d := d^*(N, m) = p_{i^*}^{k_{i^*}} \le n$. Define the symmetric multilinear polynomial of degree $d$ over $\mathbb{Z}_m$:
     $$q(x_1, \dots, x_n) \;:=\; \frac{m}{p_{i^*}^{e_{i^*}}} \cdot \left(e_d(x_1, \dots, x_n) - \binom{3N}{d}\right) \bmod m \;\in\; \mathbb{Z}_m[x_1, \dots, x_n].$$
     Since $e_d(x) \in \mathbb{Z}[x_1, \dots, x_n]$ evaluates to $\binom{|x|}{d}$ on $\{0, 1\}^n$:
     - If $|x| = 3N$, then $e_d(x) - \binom{3N}{d} = 0$, so $q(x) \equiv 0 \pmod m$.
     - If $|x| = N$, then by Lemma 1.1(2), $p_{i^*}^{e_{i^*}} \nmid \left(\binom{N}{d} - \binom{3N}{d}\right)$. Multiplying by $m / p_{i^*}^{e_{i^*}}$, we have $m \nmid \frac{m}{p_{i^*}^{e_{i^*}}}\left(\binom{N}{d} - \binom{3N}{d}\right)$, so $q(x) \not\equiv 0 \pmod m$.
     Thus $\deg^{\mathrm{sym}}(g_{4N}, m) \le d^*(N, m)$.

2. **Proof of (a) — Universal $O(n^{1/r})$ bound:**
   If $k_i = 0$ for some $i \in \{1, \dots, r\}$, then $d^*(N, m) = 1$. Otherwise, $k_i = v_{p_i}(2N) - e_i + 1 \ge 1$ for every $i \in \{1, \dots, r\}$. Taking the product over all $i = 1, \dots, r$ and noting that $\prod_{i=1}^r p_i^{v_{p_i}(2N)} = \epsilon_2(m) \prod_{i=1}^r p_i^{v_{p_i}(N)} \le \epsilon_2(m) N$ and $\prod_{i=1}^r p_i^{e_i - 1} = m / \mathrm{rad}(m)$:
   $$\big(d^*(N, m)\big)^r \;\le\; \prod_{i=1}^r p_i^{k_i} \;=\; \frac{\epsilon_2(m) \prod_{i=1}^r p_i^{v_{p_i}(N)}}{m / \mathrm{rad}(m)} \;\le\; \frac{\epsilon_2(m)\cdot\mathrm{rad}(m)}{m} \cdot N \;=\; \frac{\epsilon_2(m)\cdot\mathrm{rad}(m)}{4m} \cdot n.$$
   Taking $r$-th roots yields $\deg(g_n, m) \le \deg^{\mathrm{sym}}(g_n, m) \le \max\!\left(1,\, \left(\frac{\epsilon_2(m)\cdot\mathrm{rad}(m)}{4m} n\right)^{1/r}\right) = O(n^{1/r})$.

3. **Proof of (b) — Strict refutation of de Graaf–Valiant Open Problem 1:**
   Let $m = p_1 \cdots p_r$ be any squarefree composite ($r \ge 2$, $p_1 < \dots < p_r = p$). Since $p_1 < p_r = p$ and $p_i \le p$ for all $i$,
   $$m \;=\; \prod_{i=1}^r p_i \;<\; p^r \quad\Longrightarrow\quad \log_p m < r \quad\Longrightarrow\quad \frac{1}{r} < \frac{1}{\log_p m}.$$
   Hence $\deg(g_n, m) = O(n^{1/r}) = o(n^{1/\log_p m})$ for every squarefree composite $m$, unconditionally refuting the tightness of $O(n^{1/\log_p m})$.

4. **Proof of (c) — Matching symmetric lower bound $\Omega_m(n^{1/r})$:**
   For every integer $T \ge 2$ and each $i \in \{1, \dots, r\}$, let $k_i := \lceil \log_{p_i} T \rceil \ge 1$, giving $T \le p_i^{k_i} < p_i T$. Set $v_i := k_i + e_i - 1 - \mathbf{1}[p_i = 2]$ (note $v_i \ge 0$ since $k_i \ge 1, e_i \ge 1$), $N_T := \prod_{i=1}^r p_i^{v_i}$, and $n_T := 4 N_T$. Then $v_{p_i}(2 N_T) - e_i + 1 = v_i + \mathbf{1}[p_i = 2] - e_i + 1 = k_i \ge 1$ for every $i$, so
   $$\deg^{\mathrm{sym}}(g_{n_T}, m) \;=\; \min_{1 \le i \le r} p_i^{k_i} \;\ge\; T,$$
   while
   $$n_T \;=\; 4 \prod_{i=1}^r p_i^{k_i + e_i - 1 - \mathbf{1}[p_i = 2]} \;=\; \frac{4m}{\epsilon_2(m)\cdot\mathrm{rad}(m)} \prod_{i=1}^r p_i^{k_i} \;<\; \frac{4m}{\epsilon_2(m)\cdot\mathrm{rad}(m)} \cdot \mathrm{rad}(m) \cdot T^r \;=\; \frac{4m}{\epsilon_2(m)} T^r.$$
   Hence $T > \left(\frac{\epsilon_2(m)}{4m} n_T\right)^{1/r}$, establishing $\left(\frac{\epsilon_2(m)}{4m} n_T\right)^{1/r} < \deg^{\mathrm{sym}}(g_{n_T}, m) \le \left(\frac{\epsilon_2(m)\cdot\mathrm{rad}(m)}{4m} n_T\right)^{1/r}$ for all $T \ge 2$ (and $n_T \to \infty$ as $T \to \infty$). $\blacksquare$

---

## 3. Proof of Theorem 2 and Corollary 2.2: Linear $\mathbb{Z}_m$-Degree Lower Bound and $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for All $m \ge 2$

Fix an arbitrary integer $m = \prod_{j=1}^r p_j^{e_j} \ge 2$ ($p_1 < \dots < p_r$ distinct primes, $e_j \ge 1$, $r \ge 1$).

### 3.1 Self-Contained Prime-Power Reduction and Single-Block Vanishing Lemma

For completeness, we include the exact proof of Beigel's prime-power degree reduction (`main.tex` Lemma `lem:ppk`, L184–206) and our single-block Lucas vanishing lemma.

#### Lemma 2.1 (Prime-Power to Prime Reduction — Beigel / de Graaf–Valiant `lem:ppk`)
Let $p$ be a prime and $e \ge 1$. If $h \in \mathbb{Z}_{p^e}[z_1, \dots, z_N]$ has degree $d$, then there exists a multilinear polynomial $\tilde{h} \in \mathbb{F}_p[z_1, \dots, z_N]$ of degree at most $d(2 p^{e - 1} - 1)$ such that for all $z \in \{0, 1\}^N$,
$$\tilde{h}(z) \equiv 0 \pmod p \;\iff\; h(z) \equiv 0 \pmod{p^e}.$$

*Proof.* Represent each coefficient $c_S \in \mathbb{Z}_{p^e}$ of $h$ by its integer representative $\tilde{c}_S \in \{0, 1, \dots, p^e - 1\}$, so $H(z) := \sum_S \tilde{c}_S \prod_{\ell \in S} z_\ell \in \mathbb{Z}_{\ge 0}$ (with empty product $= 1$ for $S = \emptyset$) satisfies $H(z) \equiv h(z) \pmod{p^e}$ on $\{0, 1\}^N$. Viewing $H(z)$ as a sum of $L = \sum_S \tilde{c}_S$ monomials $y_1(z), \dots, y_L(z) \in \{0, 1\}$ each of degree $\le d$, the $t$-th elementary symmetric polynomial $E_t(z) := e_t(y_1(z), \dots, y_L(z)) \in \mathbb{Z}[z_1, \dots, z_N]$ has degree $\le t d$ and satisfies $E_t(z) = \binom{H(z)}{t}$ for all $z \in \{0, 1\}^N$. Define over $\mathbb{F}_p$:
$$\tilde{h}(z) \;:=\; \sum_{i = 0}^{e - 1} E_{p^i}(z) \prod_{a = 0}^{i - 1} \Big(1 - E_{p^a}(z)^{p - 1}\Big) \bmod p$$
(reduced multilinearly via $z_\ell^2 = z_\ell$). The maximum degree occurs at $i = e - 1$:
$$\deg(\tilde{h}) \;\le\; d \cdot p^{e - 1} + \sum_{a = 0}^{e - 2} d \cdot p^a (p - 1) \;=\; d \cdot p^{e - 1} + d(p^{e - 1} - 1) \;=\; d(2 p^{e - 1} - 1).$$
By Lucas's theorem, for every integer $H \ge 0$, $H \equiv 0 \pmod{p^e}$ iff $\binom{H}{p^i} \equiv 0 \pmod p$ for all $0 \le i \le e - 1$. If $H(z) \equiv 0 \pmod{p^e}$, every term of $\tilde{h}(z)$ vanishes mod $p$. If $H(z) \not\equiv 0 \pmod{p^e}$, let $i_0 \in \{0, \dots, e - 1\}$ be the smallest $i$ with $\binom{H(z)}{p^i} \not\equiv 0 \pmod p$: all terms $i < i_0$ vanish because $E_{p^i}(z) \equiv 0$; all terms $i > i_0$ vanish because $1 - E_{p^{i_0}}(z)^{p - 1} \equiv 0 \pmod p$ by Fermat's Little Theorem; and the $i = i_0$ term equals $E_{p^{i_0}}(z) \cdot 1 \not\equiv 0 \pmod p$. $\square$

#### Lemma 2.2 (Single-Block Vanishing Lemma Over $\mathbb{Z}_{p^e}$)
Let $p \ge 2$ be any prime, $e \ge 1$, and $t \ge 0$ be integers. Set
$$n_p := (2p + 2) p^t, \qquad A_p := p^t, \qquad B_p := (2p + 1) p^t.$$
Suppose $h \in \mathbb{Z}_{p^e}[z_1, \dots, z_{n_p}]$ is any (not necessarily symmetric) multilinear polynomial of degree
$$d \;\le\; \frac{p^t}{2 p^{e - 1} - 1}$$
such that $h(y) \equiv 0 \pmod{p^e}$ for **all** $y \in \{0, 1\}^{n_p}$ with $|y| = B_p$. Then $h(x) \equiv 0 \pmod{p^e}$ for **all** $x \in \{0, 1\}^{n_p}$ with $|x| = A_p$.

*Proof.* By Lemma 2.1, there exists a multilinear polynomial $\tilde{h}(z) = \sum_{|S| \le D} c_S \prod_{\ell \in S} z_\ell \in \mathbb{F}_p[z_1, \dots, z_{n_p}]$ of degree $D \le d(2 p^{e - 1} - 1) \le p^t$ such that $\tilde{h}(z) \equiv 0 \pmod p \iff h(z) \equiv 0 \pmod{p^e}$ for all $z \in \{0, 1\}^{n_p}$. In particular, $\tilde{h}(y) \equiv 0 \pmod p$ for every $y \in \{0, 1\}^{n_p}$ with $|y| = B_p$.

Fix an arbitrary $x \in \{0, 1\}^{n_p}$ with $|x| = A_p = p^t$, and sum $\tilde{h}(y) \equiv 0 \pmod p$ over all $y \in \{0, 1\}^{n_p}$ such that $y \supseteq x$ (meaning $x_\ell = 1 \implies y_\ell = 1$) and $|y| = B_p$:
$$0 \;\equiv\; \sum_{\substack{y \supseteq x \\ |y| = B_p}} \tilde{h}(y) \;=\; \sum_{|S| \le D} c_S \cdot \Big|\big\{y \in \{0, 1\}^{n_p} : |y| = B_p,\; \mathrm{supp}(y) \supseteq \mathrm{supp}(x) \cup S\big\}\Big| \pmod p.$$
For each subset $S \subseteq [n_p]$ with $|S| \le D \le p^t$, let $u := |S \setminus \mathrm{supp}(x)| \in \{0, 1, \dots, p^t\}$. Note $|\mathrm{supp}(x) \cup S| = A_p + u \le 2 p^t < (2p + 1) p^t = B_p$. Choosing the remaining $B_p - (A_p + u)$ ones from the $n_p - (A_p + u)$ coordinates outside $\mathrm{supp}(x) \cup S$ gives exact count
$$\binom{n_p - A_p - u}{B_p - A_p - u} \;=\; \binom{n_p - A_p - u}{n_p - B_p} \;=\; \binom{(2p + 1) p^t - u}{p^t}.$$
Now evaluate $\binom{(2p + 1) p^t - u}{p^t} \bmod p$ via Lucas's theorem (valid for every prime $p \ge 2$, including $p = 2$ and $p = 3$):
- Since $p^t$ has only a single nonzero base-$p$ digit, namely digit $1$ at position $t$, Lucas's theorem gives
  $$\binom{K}{p^t} \;\equiv\; \left\lfloor \frac{K}{p^t} \right\rfloor \pmod p$$
  (the $t$-th base-$p$ digit of $K$) for every integer $K \ge 0$.
- For $u = 0$: $K = (2p + 1) p^t$, so $\lfloor K / p^t \rfloor = 2p + 1 \equiv 1 \pmod p$, giving $\binom{(2p + 1) p^t}{p^t} \equiv 1 \pmod p$.
- For $1 \le u \le p^t$: $2p \cdot p^t \le K = (2p + 1) p^t - u < (2p + 1) p^t$, so $\lfloor K / p^t \rfloor = 2p \equiv 0 \pmod p$, giving $\binom{(2p + 1) p^t - u}{p^t} \equiv 0 \pmod p$.

Since $u = 0 \iff S \subseteq \mathrm{supp}(x)$, every term with $S \not\subseteq \mathrm{supp}(x)$ vanishes modulo $p$, leaving
$$0 \;\equiv\; \sum_{\substack{S \subseteq \mathrm{supp}(x) \\ |S| \le D}} c_S \;=\; \tilde{h}(x) \pmod p.$$
By Lemma 2.1, $\tilde{h}(x) \equiv 0 \pmod p$ implies $h(x) \equiv 0 \pmod{p^e}$. Since $x$ with $|x| = A_p$ was arbitrary, the lemma follows. $\square$

### 3.2 Construction of $F_s$ and Proof of Theorem 2

For our fixed modulus $m = \prod_{j=1}^r p_j^{e_j} \ge 2$ and any scale parameter $s \ge 1$:
- For each $j \in \{1, \dots, r\}$, let $t_j(s) \ge 1$ be the least positive integer such that $p_j^{t_j(s)} \ge 2^s$ (so $2^s \le p_j^{t_j(s)} < p_j \cdot 2^s$), and set
  $$n_j := (2p_j + 2) p_j^{t_j(s)}, \qquad A_j := p_j^{t_j(s)}, \qquad B_j := (2p_j + 1) p_j^{t_j(s)}.$$
- Let $n := \sum_{j=1}^r n_j = \Theta_m(2^s)$. Define the partial Boolean function $F_s$ on $\prod_{j=1}^r \{0, 1\}^{n_j}$, with domain $\mathcal{D}_s := \big\{(x^{(1)}, \dots, x^{(r)}) : \forall j \in [r],\; |x^{(j)}| \in \{A_j, B_j\}\big\}$, by:
  $$F_s(x^{(1)}, \dots, x^{(r)}) := \begin{cases} 1 & \text{if } \forall j \in \{1, \dots, r\},\; |x^{(j)}| = A_j, \\ 0 & \text{if } \exists j \in \{1, \dots, r\},\; |x^{(j)}| = B_j. \end{cases}$$

#### Theorem 2 (Unconditional Linear $\mathbb{Z}_m$-Degree Lower Bound for Every $m \ge 2$)
Every (possibly non-symmetric) multilinear polynomial $q \in \mathbb{Z}_m[x^{(1)}, \dots, x^{(r)}]$ representing $F_s$ over $\mathbb{Z}_m$ satisfies
$$\deg(q) \;>\; \min_{1 \le j \le r} \frac{p_j^{t_j(s)}}{2 p_j^{e_j - 1} - 1} \;\ge\; \frac{2^s}{\max_{j} (2 p_j^{e_j - 1} - 1)} \;>\; \frac{n}{C'_m \cdot \max_{j} (2 p_j^{e_j - 1} - 1)} \;=\; \Omega_m(n),$$
where $C'_m := \sum_{j=1}^r (2p_j + 2)p_j$ (since $n = \sum_{j=1}^r (2p_j + 2)p_j^{t_j(s)} < C'_m \cdot 2^s$).

*Proof.* Suppose for contradiction that $q \in \mathbb{Z}_m[x^{(1)}, \dots, x^{(r)}]$ represents $F_s$ over $\mathbb{Z}_m$ with degree $d \le \min_{1 \le j \le r} \frac{p_j^{t_j(s)}}{2 p_j^{e_j - 1} - 1}$. Fix any YES-input $x = (x^{(1)}, \dots, x^{(r)}) \in \mathcal{D}_s$ (so $|x^{(j)}| = A_j$ for every $j \in \{1, \dots, r\}$).

For each $j \in \{1, \dots, r\}$, define the restricted polynomial in the $j$-th block variables $z \in \{0, 1\}^{n_j}$:
$$h_j(z) \;:=\; q\big(x^{(1)}, \dots, x^{(j - 1)},\, z,\, x^{(j + 1)}, \dots, x^{(r)}\big) \bmod p_j^{e_j} \;\in\; \mathbb{Z}_{p_j^{e_j}}[z_1, \dots, z_{n_j}].$$
Then $\deg(h_j) \le d \le \frac{p_j^{t_j(s)}}{2 p_j^{e_j - 1} - 1}$. Moreover, for every $y \in \{0, 1\}^{n_j}$ with $|y| = B_j$, the tuple $(x^{(1)}, \dots, y, \dots, x^{(r)})$ belongs to $\mathcal{D}_s$ and has $F_s = 0$, so $q(x^{(1)}, \dots, y, \dots, x^{(r)}) \equiv 0 \pmod m$, and hence $h_j(y) \equiv 0 \pmod{p_j^{e_j}}$. Applying Lemma 2.2 to $h_j$ on block $j$ yields $h_j(x^{(j)}) \equiv 0 \pmod{p_j^{e_j}}$, i.e.,
$$q(x^{(1)}, \dots, x^{(r)}) \;\equiv\; 0 \pmod{p_j^{e_j}}.$$
Since this holds for **every** $j \in \{1, \dots, r\}$, the Chinese Remainder Theorem gives $q(x^{(1)}, \dots, x^{(r)}) \equiv 0 \pmod m$, contradicting $F_s(x) = 1$ (which requires $q(x) \not\equiv 0 \pmod m$). $\blacksquare$

### 3.3 Proof of Corollary 2.2: Relativized Separation $\mathsf{EQP}^A \not\subseteq \mathsf{MOD}_m\mathsf{P}^A$ for All $m \ge 2$

#### Corollary 2.2
For **every** integer $m \ge 2$, there exists an oracle $A \subseteq \{0, 1\}^*$ such that
$$\mathsf{EQP}^A \;\not\subseteq\; \mathsf{MOD}_m\mathsf{P}^A.$$

*Proof.* Write $m = \prod_{j=1}^r p_j^{e_j}$ ($p_1 < \dots < p_r$, $e_j \ge 1$). Choose a constant integer $C_m \ge 2$ such that $2^{C_m} > 8 r \cdot (\max_j p_j)^2$, and for every scale $s \ge 1$ set $L(s) := 2s + C_m \ge 4$ (strictly increasing, so distinct scales occupy disjoint oracle lengths). Let $b_{\mathrm{blk}} := \lceil \log_2 r \rceil$ (with $b_{\mathrm{blk}} = 0$ if $r = 1$), so $r \le 2^{b_{\mathrm{blk}}} < 2r$ and $2^{C_m - b_{\mathrm{blk}}} > 4 (\max_j p_j)^2$. Hence for every $s \ge 1$ and $j \in \{1, \dots, r\}$,
$$n_j(s) \;=\; (2p_j + 2) p_j^{t_j(s)} \;<\; 4 p_j \cdot p_j^{t_j(s)} \;=\; \tilde{n}_j(s) \;<\; 4 p_j^2 \cdot 2^s \;<\; 2^{C_m - b_{\mathrm{blk}}} \cdot 2^s \;<\; 2^{2s + C_m - b_{\mathrm{blk}}} \;=\; 2^{L(s) - b_{\mathrm{blk}}}.$$
For each $s \ge 1$, $j \in \{1, \dots, r\}$, and $u \in \{0, \dots, 2^{L(s) - b_{\mathrm{blk}}} - 1\}$, let $\mathrm{enc}(s, j, u) \in \{0, 1\}^{L(s)}$ be the $b_{\mathrm{blk}}$-bit binary encoding of $j - 1$ concatenated with the $(L(s) - b_{\mathrm{blk}})$-bit binary encoding of $u$. Distinct $(s, j, u)$ map to distinct strings, and for $n_j(s) \le u < \tilde{n}_j(s)$, $\mathrm{enc}(s, j, u)$ is never of the form $\mathrm{enc}(s, j', u')$ with $0 \le u' < n_{j'}(s)$.

We restrict attention to *valid* oracles $A \subseteq \{0, 1\}^*$ satisfying, for every $s \ge 1$:
- every string of length $L(s)$ not of the form $\mathrm{enc}(s, j, u)$ ($1 \le j \le r$, $0 \le u < n_j(s)$) lies outside $A$, and every string of length $\notin \{L(s) : s \ge 1\}$ lies outside $A$;
- for every $j \in \{1, \dots, r\}$, the slice $x^{(j)}(s) \in \{0, 1\}^{n_j(s)}$ defined by $x^{(j)}(s)_u := A(\mathrm{enc}(s, j, u))$ satisfies $|x^{(j)}(s)| \in \{A_j(s), B_j(s)\}$.

For any valid oracle $A$, define the unary language
$$L_A \;:=\; \Big\{0^s : s \ge 1 \text{ and } F_s\big(x^{(1)}(s), \dots, x^{(r)}(s)\big) = 1\Big\} \;=\; \Big\{0^s : s \ge 1 \text{ and } \forall j \in [r],\; |x^{(j)}(s)| = A_j(s)\Big\}.$$

1. **Proof that $L_A \in \mathsf{EQP}^A$ for every valid oracle $A$:**
   On any input $w \notin \{0^s : s \ge 1\}$, the machine immediately rejects with probability $0$. On input $0^s$ ($s \ge 1$), our exact quantum algorithm loops over $j = 1, \dots, r$ sequentially on fresh registers:
   - Set $t_j := t_j(s)$, $n_j := (2p_j + 2)p_j^{t_j}$, $D_0 := (p_j - 1)p_j^{t_j}$, $D_1 := (p_j - 1)p_j^{t_j}$, and $\tilde{n}_j := n_j + D_0 + D_1 = 4 p_j^{t_j + 1}$.
   - Use an index register of $2 + (t_j + 1) b_j = O_m(s)$ qubits, where $b_j := \lceil \log_2 p_j \rceil$, whose *valid subspace* $\mathcal{H}_{\mathrm{val}}$ is spanned by computational basis states $|c, a_0, \dots, a_{t_j}\rangle$ with $(c, a_0, \dots, a_{t_j}) \in \mathrm{Val} := \{0, 1\}^2 \times \{0, \dots, p_j - 1\}^{t_j + 1}$ ($|\mathrm{Val}| = \tilde{n}_j$). Map $\mathrm{Val}$ bijectively onto $\{0, \dots, \tilde{n}_j - 1\}$ via $\phi_j(c, a_0, \dots, a_{t_j}) := c \cdot p_j^{t_j + 1} + \sum_{\ell = 0}^{t_j} a_\ell p_j^\ell$ (interpreting $c \in \{0, 1, 2, 3\}$; computable reversibly into a clean workspace register in $O_m(s^2)$ elementary classical reversible gates via Horner's rule).
   - **Exact uniform superposition $V_j$:** Fix once (depending only on the prime $p_j \mid m$, independent of $s$) the constant-size $2^{b_j} \times 2^{b_j}$ Householder reflection
     $$U_{p_j} \;:=\; I_{2^{b_j}} - \frac{2}{\|v\|_2^2} v v^T, \qquad v := e_0 - w, \qquad w := \frac{1}{\sqrt{p_j}}(\underbrace{1, \dots, 1}_{p_j}, \underbrace{0, \dots, 0}_{2^{b_j} - p_j})^T.$$
     Since $p_j \ge 2$, $\|w\|_2 = 1$ and $v \neq 0$ with $\|v\|_2^2 = 2 - 2/\sqrt{p_j} > 0$, so $U_{p_j}$ is real symmetric orthogonal ($U_{p_j}^\dagger = U_{p_j}$, $U_{p_j}^2 = I_{2^{b_j}}$), has all entries in $\mathbb{Q}(\sqrt{p_j})$ (matching de Graaf–Valiant's exact $\mathsf{EQP}$ model, cf. `main.tex` Corollary 4, L262–271, which runs exact $(1/4, 3/4)$ Grover on a search space of size $4p^r$), and maps $U_{p_j} |0^{b_j}\rangle = w$. Applying $V_j := H^{\otimes 2} \otimes U_{p_j}^{\otimes (t_j + 1)}$ to $|0\rangle^{\otimes (2 + (t_j+1)b_j)}$ prepares the exact uniform superposition $|s_j\rangle = \frac{1}{\sqrt{\tilde{n}_j}} \sum_{\mathbf{a} \in \mathrm{Val}} |\mathbf{a}\rangle \in \mathcal{H}_{\mathrm{val}}$ in $O_m(s)$ gates from a fixed finite algebraic gate set depending only on $m$.
   - **Virtual phase oracle $\tilde{O}_j$ ($1$ oracle call to $A$):** Keeping an oracle target ancilla permanently in $|-\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}$, reversibly compute the validity flag $\mathrm{valid}(\mathbf{a}) = [\mathbf{a} \in \mathrm{Val}]$, the integer $u = \phi_j(\mathbf{a})$ (when valid), and a query register holding $\mathrm{enc}(s, j, u)$ when valid (and the length-$1$ dummy string `0`, which satisfies $A(0) = 0$ since $L(s) \ge 4$, when invalid). Call the binary oracle $O_A$ once (yielding phase $(-1)^{A(\mathrm{enc}(s, j, u))}$ on valid states and $+1$ on invalid states), then apply a controlled phase flip $-1$ whenever $\mathrm{valid}(\mathbf{a}) = 1$ and $0 \le u < n_j + D_0$, and finally uncompute the query register, $u$, and $\mathrm{valid}(\mathbf{a})$. Because $A(\mathrm{enc}(s, j, u)) = 0$ for every $n_j \le u < \tilde{n}_j$ by validity of $A$, $\tilde{O}_j$ leaves all ancillas unentangled, acts as the identity on $\mathcal{H}_{\mathrm{val}}^\perp$, and applies $|\mathbf{a}\rangle \mapsto (-1)^{f_j(\phi_j(\mathbf{a}))} |\mathbf{a}\rangle$ on $\mathcal{H}_{\mathrm{val}}$, where
     $$f_j(u) := \begin{cases} 1 - A(\mathrm{enc}(s, j, u)) & \text{if } 0 \le u < n_j, \\ 1 & \text{if } n_j \le u < n_j + D_0, \\ 0 & \text{if } n_j + D_0 \le u < \tilde{n}_j. \end{cases}$$
     Let $M_j := \{u < \tilde{n}_j : f_j(u) = 1\}$ be the set of marked indices. By our padding choice:
     - if $|x^{(j)}(s)| = B_j = (2p_j + 1)p_j^{t_j}$, then $|M_j| = (n_j - B_j) + D_0 = p_j^{t_j} + (p_j - 1)p_j^{t_j} = p_j^{t_j + 1} = \frac{1}{4}\tilde{n}_j$;
     - if $|x^{(j)}(s)| = A_j = p_j^{t_j}$, then $|M_j| = (n_j - A_j) + D_0 = (2p_j + 1)p_j^{t_j} + (p_j - 1)p_j^{t_j} = 3 p_j^{t_j + 1} = \frac{3}{4}\tilde{n}_j$.
   - **Single exact Grover step:** Apply $G_j := V_j (2|0\rangle\langle 0| - I) V_j^\dagger \tilde{O}_j = (2|s_j\rangle\langle s_j| - I)\tilde{O}_j$ to $|s_j\rangle$ (where $2|0\rangle\langle 0| - I$ takes $O_m(s)$ elementary gates). Since $|s_j\rangle \in \mathcal{H}_{\mathrm{val}}$ and $\tilde{O}_j$ preserves $\mathcal{H}_{\mathrm{val}}$, $G_j|s_j\rangle$ remains strictly inside $\mathcal{H}_{\mathrm{val}}$. Writing $|M_j\rangle$ and $|U_j\rangle$ for the uniform superpositions over marked and unmarked states in $\mathcal{H}_{\mathrm{val}}$:
     - if $|M_j| = \frac{1}{4}\tilde{n}_j$ (i.e. $|x^{(j)}(s)| = B_j$): $|s_j\rangle = \frac{1}{2}|M_j\rangle + \frac{\sqrt{3}}{2}|U_j\rangle$, so $\langle s_j|\tilde{O}_j|s_j\rangle = \frac{1}{2}$ and $G_j|s_j\rangle = |M_j\rangle$;
     - if $|M_j| = \frac{3}{4}\tilde{n}_j$ (i.e. $|x^{(j)}(s)| = A_j$): $|s_j\rangle = \frac{\sqrt{3}}{2}|M_j\rangle + \frac{1}{2}|U_j\rangle$, so $\langle s_j|\tilde{O}_j|s_j\rangle = -\frac{1}{2}$ and $G_j|s_j\rangle = -|U_j\rangle$.
   - **Exact readout ($1$ further oracle call):** Reversibly compute $u = \phi_j(\mathbf{a})$ and $\mathrm{enc}(s, j, u)$, query $O_A$ once into a fresh readout ancilla $|b_j\rangle = |0\rangle$, flip $b_j \leftarrow b_j \oplus 1$ controlled on $0 \le u < n_j + D_0$ (producing $b_j = f_j(u)$ for every $u < \tilde{n}_j$, again using $A(\mathrm{enc}(s, j, u)) = 0$ for $n_j \le u < \tilde{n}_j$), and measure $b_j$. With probability $1$, $b_j = 0$ if $|x^{(j)}(s)| = A_j$, and $b_j = 1$ if $|x^{(j)}(s)| = B_j$.
   - After all $r$ blocks ($2r$ queries and $O_m(s^2)$ elementary gates total), accept iff $b_1 = b_2 = \dots = b_r = 0$. Acceptance probability is identically $1$ if $0^s \in L_A$ and identically $0$ if $0^s \notin L_A$. Thus $L_A \in \mathsf{EQP}^A$.

2. **Diagonalization showing $L_A \notin \mathsf{MOD}_m\mathsf{P}^A$:**
   Let $M_1, M_2, \dots$ be a standard enumeration of clocked polynomial-time nondeterministic oracle Turing machines, where $M_k$ runs in time at most $p_k(s)$ on inputs of length $s$. Build a valid oracle $A$ in stages $k = 1, 2, \dots$, maintaining an upper bound $R_{k - 1}$ ($R_0 := 0$) such that every oracle string of length $\le R_{k - 1}$ is fixed consistently with the validity promise, and no string of length $> R_{k - 1}$ is fixed yet:
   - At stage $k$, pick $s_k \ge 1$ large enough that $L(s_k) > R_{k - 1}$ AND
     $$p_k(s_k) \;\le\; \frac{2^{s_k}}{\max_{1 \le j \le r} (2 p_j^{e_j - 1} - 1)} \;\le\; \min_{1 \le j \le r} \frac{p_j^{t_j(s_k)}}{2 p_j^{e_j - 1} - 1}$$
     (such $s_k$ exists since $p_k(s)$ is polynomial in $s$ while $2^s$ is exponential).
   - Set $R_k := \max(L(s_k),\, p_k(s_k)) > R_{k - 1}$. Fix all unfixed oracle strings of length $\le R_k$ *other than* the $n(s_k) = \sum_{j=1}^r n_j(s_k)$ promise bits at length $L(s_k)$ in a canonical valid way: for every scale $s \neq s_k$ with $R_{k - 1} < L(s) \le R_k$, set $x^{(j)}(s)$ to have its first $B_j(s)$ bits equal to $1$ and the rest $0$; set all other unfixed strings of length $\le R_k$ to $0$.
   - Now every query made by $M_k^A(0^{s_k})$ (which has length $\le p_k(s_k) \le R_k$) outside the $n(s_k)$ variable bits $x = (x^{(1)}, \dots, x^{(r)})$ at length $L(s_k)$ receives a fixed constant answer. Each accepting nondeterministic computation path $\pi$ of $M_k(0^{s_k})$ queries at most $p_k(s_k)$ bits of $x$; reducing repeated queries via $x_i^2 = x_i$, $(1 - x_i)^2 = 1 - x_i$, and $x_i(1 - x_i) = 0$ on $\{0, 1\}$ yields a multilinear acceptance indicator $I_\pi(x) \in \{0\} \cup \big\{\prod_{\ell \in P_\pi} x_\ell \prod_{\ell' \in Z_\pi} (1 - x_{\ell'})\big\}$ of degree at most $p_k(s_k)$. Summing $I_\pi(x)$ over all accepting computation paths yields a multilinear polynomial $q(x) \in \mathbb{Z}_m[x]$ of degree $\le p_k(s_k)$ such that
     $$q(x) \;\equiv\; \#M_k^{A(x)}(0^{s_k}) \pmod m \qquad \forall x \in \mathcal{D}_{s_k}.$$
   - By Theorem 2, since $\deg(q) \le p_k(s_k) \le \min_{j} \frac{p_j^{t_j(s_k)}}{2 p_j^{e_j - 1} - 1}$, $q$ cannot represent $F_{s_k}$ over $\mathbb{Z}_m$. Hence there exists $x^* \in \mathcal{D}_{s_k}$ such that $M_k^{A(x^*)}(0^{s_k})$ disagrees with $F_{s_k}(x^*)$.
   - Fix the slice at length $L(s_k)$ to $x^*$ and proceed to stage $k + 1$.

   Since $R_k > R_{k-1}$ for all $k$ (so $R_k \to \infty$) and $L(s_{k'}) > R_k \ge p_k(s_k)$ for all $k' > k$, every string in $\{0, 1\}^*$ is eventually fixed without altering any string queried by earlier machines $M_k^A(0^{s_k})$. Therefore $A$ is valid at every scale $s \ge 1$ (so $L_A \in \mathsf{EQP}^A$), while every $\mathsf{MOD}_m\mathsf{P}$ machine $M_k^A$ fails on $0^{s_k}$ (so $L_A \notin \mathsf{MOD}_m\mathsf{P}^A$). $\blacksquare$

---

## 4. Mechanical Verification

All exact algebraic, number-theoretic, linear-algebraic, and exact rational quantum state-evolution claims in Theorems 1, 2, and Corollary 2.2 are verified with zero floating-point arithmetic (`int` and `fractions.Fraction` only, AST-audited) in [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/degraaf-0211179-eqp-modmp/verify.py).
