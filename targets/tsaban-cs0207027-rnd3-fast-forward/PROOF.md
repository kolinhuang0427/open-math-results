# Disproof of Tsaban (2002/2003) Conjecture 1 (`arXiv:cs/0207027v6`, $\mathrm{RND}_3$ Fast-Forward Permutations)

## 1. Statement and Exact Model

In Boaz Tsaban, *"Permutation graphs, fast forward permutations, and sampling the cycle structure of a permutation"*, `arXiv:cs/0207027v6` (*Journal of Algorithms* **47** (2003), 104–121, `DOI:10.1016/S0196-6774(03)00017-8`), the $l$-truncated Choose Cycle Lengths (CCL) process (`main.tex` L779–788, L912–918) sets $s_{-1} = 0$, generates partial sums $s_0 < s_1 < \dots$ with step sizes $a_k = s_k - s_{k-1} \in \{1, \dots, N - s_{k-1}\}$ (terminating if $s_k = N$, and forcing $s_{l-1} = N$ if it has not terminated after $l - 1$ steps), and returns the cycle-length sequence $(a_0, a_1, \dots)$. The fast-forward permutation oracle $\mathcal{F}'$ (`main.tex` L1160–1166) draws two independent uniform random permutations $P_k, P_{\tilde k} \in S_N$, builds the fast-forward permutation $\pi \in S_N$ coded by $(a_0, a_1, \dots)$, and answers queries $(x, m) \in \{0, \dots, N-1\} \times \mathbb{Z}$ with $P_k(\pi^m(P_k^{-1}(x)))$. Note that conjugation by $P_k$ preserves the multiset of cycle lengths of $\pi$.

Using the oracle $\mathrm{RND}_3$ (`main.tex` L1200–1205), the $k$-th random step ($0 \le k \le l - 2$, while $s_{k-1} < N$) takes the next unused entry $x_k = P_{\tilde k}(p_0 + k \bmod N)$ (so $x_0, x_1, \dots, x_{l-2}$ are distinct, drawn uniformly without replacement from $\{0, \dots, N-1\}$; all upper bounds below hold a fortiori if $x_k$ are i.i.d. uniform on $\{0, \dots, N-1\}$) and sets
$$r_k = x_k \bmod (N - s_{k-1}), \qquad a_k = r_k + 1, \qquad s_k = s_{k-1} + a_k.$$
(At $k = 0$, $s_{-1} = 0$ and $N - s_{-1} = N$, so $r_0 = x_0$ and $a_0 = x_0 + 1$. Note that the distribution of $(P_{\tilde k}(p_0 + k \bmod N))_{k=0}^{l-2}$ is independent of the starting offset $p_0 \in \{0, \dots, N-1\}$.)

The baseline oracle $\mathcal{PFF}$ (`main.tex` L983–985) draws a uniformly random permutation $P \in S_N$ and answers $(x, m)$ with $P^m(x)$. A function $f(N)$ is *negligible* if $f(N) = O(1/N^\epsilon)$ for some $\epsilon > 0$ (`main.tex` L844–845). The distinguisher model used throughout Parts 1–3 (`main.tex` L504, `Theorem FvsPFF(4)` L1005–1007, `Theorem` L1168–1171) is the **information-theoretic distinguisher model** (arbitrary computation; at L1005–1007, *"any number of calls"* to the oracle), with advantage $|\Pr[D(\mathcal{PFF}) = 1] - \Pr[D(\mathcal{F}') = 1]|$.

**Conjecture 1 (`main.tex` L1200–1211).** With $l = \log N$ (natural log, cf. L927) and $\mathrm{RND}_3$, $\mathcal{F}'$ cannot be distinguished from $\mathcal{PFF}$ with a non-negligible advantage.

We disprove Conjecture 1 unconditionally with **constant $\Omega(1)$ advantage** for **every** integer $N \ge 2^{16}$ and **every** truncation cap $l$ with $\lfloor \ln N \rfloor \le l \le N$ (covering $l = \lfloor \ln N \rfloor$, $\lceil \ln N \rceil$, $\lfloor \log_2 N \rfloor$, $\lceil 4 \ln N \rceil$, and untruncated $\mathrm{RND}_3$ with $l = N$). Thus the refutation does **not** rely on the truncation artifact at $l = \log N$ (which separately causes $\Pr[R_N \le l] = 1$ under $\mathcal{F}'$ vs. $\to 1/2$ under $\mathcal{PFF}$); it refutes the modulo reduction $r_k = x_k \bmod x$ in $\mathrm{RND}_3$ itself.

*Model note.* Theorem 1 uses $N$ oracle queries, all with exponent $m = 1$ (valid under `Theorem FvsPFF(4)`'s unbounded-call model). Whether a distinguisher restricted simultaneously to $\mathrm{poly}(\log N)$ queries and $\mathrm{poly}(\log N)$-bit exponents $|m|$ can distinguish $\mathcal{F}'$ from $\mathcal{PFF}$ is **not** resolved here.

---

## 2. Main Theorem

**Theorem 1.** Let $D$ be the distinguisher that queries $(x, 1)$ for all $x \in \{0, \dots, N-1\}$ to reconstruct the oracle's permutation $P$, and outputs $1$ if and only if $P$ contains a cycle of length strictly greater than $N/2$. Then for every integer $N \ge 2^{16} = 65{,}536$ and every integer $l$ with $\lfloor \ln N \rfloor \le l \le N$ (under either without-replacement $P_{\tilde k}$ sampling or i.i.d. uniform $x_k$),
$$\Pr[D(\mathcal{PFF}) = 1] - \Pr[D(\mathcal{F}') = 1] > \frac{11}{500} > \frac{1}{50}.$$

In particular, the advantage of $D$ is $\Omega(1)$, hence non-negligible.

---

## 3. Exact Transition Bounds for $\mathrm{RND}_3$

Fix $N \ge 2^{16}$ and let $M := \lceil N/2 \rceil - 1$. For any integers $s, a$:
- $s \le M \iff s < N/2$;
- $a > N/2 \iff a \ge \lfloor N/2 \rfloor + 1$;
- $M + (\lfloor N/2 \rfloor + 1) = N$, so if $s > M$ then $N - s \le N - (M + 1) = \lfloor N/2 \rfloor \le N/2$, meaning no subsequent step (including a forced truncation step $s_{l-1} = N$) can ever produce a cycle of length $> N/2$.

**Lemma 1 (Exact preimage counts).** For any integer $s$ with $0 \le s \le M$ and any $a \in \{1, \dots, N - s\}$, let
$$m(s, a) := \#\{x \in \{0, \dots, N - 1\} : (x \bmod (N - s)) + 1 = a\}.$$
Then
$$m(s, a) = \begin{cases} 2 & \text{if } 1 \le a \le s, \\ 1 & \text{if } s < a \le N - s. \end{cases}$$
*Proof.* Since $s \le M < N/2$, we have $0 \le s < N - s$, so $N = 1 \cdot (N - s) + s$. Let $r = a - 1 \in \{0, \dots, N - s - 1\}$.
- If $r \in \{0, \dots, s - 1\}$ (empty when $s = 0$), the integers $x \in \{0, \dots, N - 1\}$ congruent to $r \pmod{N - s}$ are precisely $r$ and $r + (N - s)$: indeed $r + (N - s) \le (s - 1) + (N - s) = N - 1$, whereas $r + 2(N - s) \ge 2(N - s) > N$ and $r - (N - s) < 0$. Thus $m(s, a) = 2$.
- If $r \in \{s, \dots, N - s - 1\}$, then $r + (N - s) \ge s + (N - s) = N$ and $r - (N - s) < 0$, so the unique representative in $\{0, \dots, N - 1\}$ is $r$. Thus $m(s, a) = 1$. $\square$

Consequently, for any step $k \in \{0, \dots, l - 2\}$ and any history $H_k = (x_0, \dots, x_{k-1})$ with $s_{k-1} = s \le M$ (where $H_0 = \emptyset$ and $s_{-1} = 0$), and for every subset $A \subseteq \{1, \dots, N - s\}$:
- Under without-replacement sampling ($x_k$ uniform on $\{0, \dots, N - 1\} \setminus \{x_0, \dots, x_{k-1}\}$, of size $N - k$),
  $$\Pr[a_k \in A \mid H_k] \le \frac{\sum_{a \in A} m(s, a)}{N - k}.$$
- Under i.i.d. uniform sampling ($x_k$ uniform on $\{0, \dots, N - 1\}$, of size $N$), the same holds with denominator $N \ge N - k$, so the displayed inequality holds in **both** sampling models.

Let $K_0 := \lceil 2 \ln N \rceil$ and $k_{\max} := \min(l - 1, K_0)$. Define:
$$E_{\mathrm{early}} := \{\exists\, k \in \{0, \dots, k_{\max} - 1\} : s_{k-1} \le M \text{ and } a_k > N/2\}, \qquad E_{\mathrm{late}} := \{s_{k_{\max} - 1} \le M\}.$$
(Here $s_{k_{\max}-1}$ is the partial sum after steps $k = 0, \dots, k_{\max} - 1$; if the CCL process terminated early at some step $j < k_{\max}$, then $s_j = N > M$, so we treat $s_{k_{\max}-1} = N > M$ and neither $E_{\mathrm{late}}$ nor any step $k > j$ occurs.)

**Claim 1.** Every outcome of $\mathcal{F}'$ whose permutation has a cycle of length $> N/2$ lies in $E_{\mathrm{early}} \cup E_{\mathrm{late}}$.
*Proof.* Conjugation by $P_k$ preserves cycle lengths, so a cycle of length $> N/2$ exists iff some step $k$ yields $a_k > N/2$. Suppose $E_{\mathrm{late}}$ fails, so $s_{k_{\max}-1} > M$. No step $k \ge k_{\max}$ (including any forced truncation step $k = l - 1$ setting $s_{l-1} = N$, which can only occur if $k_{\max} = l - 1$) can yield $a_k > N/2$, because $N - s_{k_{\max}-1} \le \lfloor N/2 \rfloor \le N/2$. Thus $a_k > N/2$ for some $k \in \{0, \dots, k_{\max}-1\}$. Since $s_{k-1} > M$ would similarly force $a_k \le N - s_{k-1} \le N/2$, we must have $s_{k-1} \le M$, so $E_{\mathrm{early}}$ occurs. $\square$

**Lemma 2 (Numeric bounds and tail bound on $E_{\mathrm{late}}$).** For every integer $N \ge 2^{16} = 65{,}536$ and every integer $l$ with $\lfloor \ln N \rfloor \le l \le N$:
1. $\frac{6931}{10000} < \ln 2 < \frac{7}{10}$.
2. $K_0 = \lceil 2 \ln N \rceil$ satisfies $K_0 \ge 23$ and $K_0 + 1 \le N / 1000$.
3. $\Pr[E_{\mathrm{late}}] \le \frac{1}{1000}$.

*Proof.*
1. From $\ln 2 = -\ln(1 - \frac{1}{2}) = \sum_{j=1}^{\infty} \frac{1}{j 2^j} > \sum_{j=1}^{11} \frac{1}{j 2^j}$ and $\ln 2 = 2\sum_{j=0}^{\infty} \frac{1}{(2j+1) 3^{2j+1}} < 2\left(\frac{1}{3} + \frac{1}{81} + \frac{1}{1215} + \frac{1}{7 \cdot 3^7} \sum_{r=0}^{\infty} \frac{1}{9^r}\right) = 2\left(\frac{1}{3} + \frac{1}{81} + \frac{1}{1215} + \frac{1}{15309}\cdot\frac{9}{8}\right)$, exact rational arithmetic in `verify.py` (Suite 2) confirms $\frac{6931}{10000} < \ln 2 < \frac{7}{10}$.
2. For $N \ge 2^{16}$, item (1) gives $2 \ln N \ge 32 \ln 2 > 32 \cdot \frac{6931}{10000} = 22.1792$, so $K_0 = \lceil 2 \ln N \rceil \ge 23$. At $x = 2^{16}$, $2 \ln(2^{16}) = 32 \ln 2 < 32 \cdot \frac{7}{10} = 22.4$, so $\frac{2^{16}}{1000} - 2\ln(2^{16}) - 2 > 65.536 - 24.4 > 0$. Since $\frac{d}{dx}(\frac{x}{1000} - 2\ln x - 2) = \frac{1}{1000} - \frac{2}{x} > 0$ for all $x > 2000$, every $N \ge 2^{16}$ satisfies $\frac{N}{1000} > 2\ln N + 2 > \lceil 2\ln N \rceil + 1 = K_0 + 1$.
3. For any $k \in \{0, \dots, k_{\max} - 1\}$ and any history $H_k$ with $s = s_{k-1} \le M$, the event $s_k \le M$ is equivalent to $a_k \le M - s$ (empty if $s = M$). By Lemma 1,
   $$\sum_{a=1}^{M-s} m(s, a) = \min(s, M - s) + (M - s) = \min(M, 2(M - s)) \le M < \frac{N}{2}.$$
   Since $k < k_{\max} \le K_0$ and $K_0 < N/1000$ by (2), we have $\frac{N}{N - K_0} < \frac{1000}{999}$, so
   $$\Pr[s_k \le M \mid H_k] \le \frac{M}{N - k} < \frac{N}{2(N - K_0)} < \frac{500}{999} < \frac{501}{1000}.$$
   If $s_{k-1} > M$, then $s_k \le M$ is impossible since $s_k$ increases. By induction on $k = 0, \dots, k_{\max} - 1$,
   $$\Pr[E_{\mathrm{late}}] = \Pr[s_{k_{\max}-1} \le M] \le \left(\frac{501}{1000}\right)^{k_{\max}}.$$
   By (1), $\ln N \ge 16 \ln 2 > 16 \cdot \frac{6931}{10000} = 11.0896$, so $l \ge \lfloor \ln N \rfloor \ge 11$, and by (2), $K_0 \ge 23$. Hence $k_{\max} = \min(l - 1, K_0) \ge 10$, giving $\Pr[E_{\mathrm{late}}] \le (501/1000)^{10} < 1/1000$ (verified exactly in `verify.py` Suite 2: $501^{10} < 10^{27}$). $\square$

---

## 4. Exact Polynomial Super-Solution and Bernstein Certificate

Define the degree-$3$ polynomial
$$h(u) := \frac{67}{100} - \frac{22}{25} u - \frac{14}{5} u^2 + \frac{96}{25} u^3, \qquad H(u) := \int_u^{1/2} h(v)\,dv, \qquad \delta := \frac{1}{1000}.$$
Define the operator
$$(\mathcal{T} h)(u) := \left(\frac{1}{2} - u\right) + \int_u^{1/2} h(v)\,dv + \int_u^{\min(2u,\,1/2)} h(v)\,dv = \left(\frac{1}{2} - u\right) + 2H(u) - H(\min(2u, 1/2))$$
for $u \in [0, 1/2]$. Explicitly:
- on $[0, 1/4]$, $g_A(u) := h(u) - \delta - \left(\frac{1}{2} - u + 2H(u) - H(2u)\right)$ is a polynomial of degree $4$;
- on $[1/4, 1/2]$, since $H(1/2) = 0$, $g_B(u) := h(u) - \delta - \left(\frac{1}{2} - u + 2H(u)\right)$ is a polynomial of degree $4$.

**Lemma 3 (Bernstein positivity certificate).** For all $u \in [0, 1/2]$:
1. $0 \le h(u) \le \frac{67}{100} < 1$;
2. $h'(u) \le 0$ ($h$ is non-increasing on $[0, 1/2]$);
3. $(\mathcal{T} h)(u) \le h(u) - \frac{1}{1000}$.

*Proof.* Every polynomial $f(u)$ of degree $d$ on an interval $[a, b]$ admits the unique Bernstein representation $f(a + (b-a)t) = \sum_{i=0}^{d} \beta_i \binom{d}{i} t^i (1 - t)^{d - i}$ for $t \in [0, 1]$; if all $\beta_i \ge 0$, then $f \ge 0$ on $[a, b]$. Partition $[0, 1/2]$ into the $8$ subintervals $I_r = [\frac{r}{16}, \frac{r+1}{16}]$ ($r = 0, \dots, 7$). Exact rational arithmetic in `verify.py` (Suite 1) verifies that all Bernstein coefficients of:
- $h(u)$ on $I_0, \dots, I_7$,
- $-h'(u) = \frac{22}{25} + \frac{28}{5} u - \frac{288}{25} u^2$ on $I_0, \dots, I_7$,
- $g_A(u)$ on $I_0, I_1, I_2, I_3$ (covering $[0, 1/4]$), and
- $g_B(u)$ on $I_4, I_5, I_6, I_7$ (covering $[1/4, 1/2]$)

are non-negative. This establishes $h \ge 0$, $h' \le 0$ (hence $h(u) \le h(0) = \frac{67}{100} < 1$), and $h(u) - \delta - (\mathcal{T} h)(u) \ge 0$ on all of $[0, 1/2]$. $\square$

---

## 5. Proof of Theorem 1

### Upper bound under $\mathcal{F}'$

For each $k \in \{0, \dots, k_{\max}\}$ and each history $H_k = (x_0, \dots, x_{k-1})$ with $s_{k-1} \le M$, define
$$\Phi_k(H_k) := \Pr\!\left[\exists\, j \in \{k, \dots, k_{\max} - 1\} : s_{j-1} \le M \text{ and } a_j > N/2 \,\middle|\, H_k\right].$$
We prove by backward induction on $k = k_{\max}, k_{\max} - 1, \dots, 0$ that $\Phi_k(H_k) \le h(s_{k-1}/N)$ whenever $s_{k-1} \le M$.

- **Base case ($k = k_{\max}$):** The range $\{k_{\max}, \dots, k_{\max}-1\}$ is empty, so $\Phi_{k_{\max}}(H_{k_{\max}}) = 0 \le h(s_{k_{\max}-1}/N)$ by Lemma 3(1).
- **Inductive step ($0 \le k < k_{\max}$):** Fix $H_k$ with $s := s_{k-1} \le M$ and put $u := s/N \in [0, 1/2)$. Conditioning on step $k$:
  - If $a_k > N/2$ (i.e., $a_k \in \{\lfloor N/2 \rfloor + 1, \dots, N - s\}$), the event occurs immediately (probability $1$).
  - If $s_k = s + a_k \in \{s + 1, \dots, M\}$, then by the induction hypothesis the conditional probability that some later step $j \in \{k+1, \dots, k_{\max}-1\}$ satisfies $s_{j-1} \le M$ and $a_j > N/2$ is at most $h(s_k / N)$.
  - If $s_k > M$ and $a_k \le N/2$, no later step can succeed (since $N - s_k \le N/2$), so the conditional probability is $0$.

  Applying Lemma 1 and $h \ge 0$ gives
  $$\Phi_k(H_k) \le \frac{N}{N - k}\left(\frac{1}{N} \sum_{a = \lfloor N/2 \rfloor + 1}^{N - s} m(s, a) + \frac{1}{N} \sum_{t = s + 1}^{M} m(s, t - s)\, h(t/N)\right).$$
  1. **First sum:** Since $s \le M = \lceil N/2 \rceil - 1 \le \lfloor N/2 \rfloor$, every $a \ge \lfloor N/2 \rfloor + 1$ satisfies $a > s$, so Lemma 1 gives $m(s, a) = 1$. Hence
     $$\frac{1}{N} \sum_{a = \lfloor N/2 \rfloor + 1}^{N - s} m(s, a) = \frac{N - s - \lfloor N/2 \rfloor}{N} = \frac{\lceil N/2 \rceil - s}{N} \le \frac{\frac{N+1}{2} - s}{N} = \left(\frac{1}{2} - u\right) + \frac{1}{2N}.$$
  2. **Second sum:** By Lemma 1, for every $t \in \{s + 1, \dots, M\}$ we have $m(s, t - s) = 1 + \mathbf{1}[t \le 2s]$ (when $s = 0$, $\mathbf{1}[t \le 0] = 0$ for all $t \ge 1$). Because $h \ge 0$ and $h$ is non-increasing on $[0, 1/2]$ (Lemma 3(1)–(2)), each integer $t \in \{s+1, \dots, M\}$ satisfies $[(t-1)/N, t/N] \subseteq [u, 1/2]$ (as $t - 1 \ge s$ and $t \le M < N/2$) and therefore
     $$\frac{1}{N} h(t/N) \le \int_{(t-1)/N}^{t/N} h(v)\,dv.$$
     Moreover, whenever $t \in \{s+1, \dots, \min(2s, M)\}$, we have $[(t-1)/N, t/N] \subseteq [u, \min(2u, 1/2)]$. Summing over $t$ yields
     $$\frac{1}{N} \sum_{t = s + 1}^{M} m(s, t - s)\, h(t/N) \le \int_u^{1/2} h(v)\,dv + \int_u^{\min(2u,\,1/2)} h(v)\,dv.$$

  Combining (1) and (2), using $k < k_{\max} \le K_0$ and Lemma 3(3), we obtain
  $$\Phi_k(H_k) \le \frac{N}{N - K_0}\left((\mathcal{T} h)(u) + \frac{1}{2N}\right) \le \frac{N}{N - K_0}\left(h(u) - \frac{1}{1000} + \frac{1}{2N}\right) = h(u) + \frac{K_0 h(u) + \frac{1}{2} - \frac{N}{1000}}{N - K_0}.$$
  Since $h(u) \le 1$ (Lemma 3(1)) and $K_0 + 1 \le N/1000$ (Lemma 2(2)), the numerator is at most $K_0 + \frac{1}{2} - \frac{N}{1000} < 0$, so $\Phi_k(H_k) \le h(u)$. This completes the induction.

At $k = 0$ ($H_0 = \emptyset$, $s_{-1} = 0$), we get $\Pr[E_{\mathrm{early}}] = \Phi_0(\emptyset) \le h(0) = \frac{67}{100}$. By Claim 1 and Lemma 2(3),
$$\Pr[D(\mathcal{F}') = 1] \le \Pr[E_{\mathrm{early}}] + \Pr[E_{\mathrm{late}}] \le \frac{67}{100} + \frac{1}{1000} = \frac{671}{1000}.$$

### Lower bound under $\mathcal{PFF}$

A permutation $P \in S_N$ has at most one cycle of length strictly greater than $N/2$. For each $m \in \{\lfloor N/2 \rfloor + 1, \dots, N\}$, the number of permutations in $S_N$ containing an $m$-cycle is $\binom{N}{m}(m-1)!(N-m)! = N!/m$, so
$$\Pr[D(\mathcal{PFF}) = 1] = \sum_{m = \lfloor N/2 \rfloor + 1}^{N} \frac{1}{m} \ge \int_{\lfloor N/2 \rfloor + 1}^{N + 1} \frac{dx}{x} = \ln\!\left(\frac{N+1}{\lfloor N/2 \rfloor + 1}\right).$$
Since $\lfloor N/2 \rfloor + 1 \le \frac{N}{2} + 1 = \frac{N + 2}{2}$, we have
$$\frac{N + 1}{\lfloor N/2 \rfloor + 1} \ge \frac{2(N + 1)}{N + 2} = 2 \cdot \left(1 + \frac{1}{N + 1}\right)^{-1}.$$
Taking logarithms and using $\ln(1 + t) \le t$ for $t > 0$, Lemma 2(1), and $N \ge 2^{16} = 65{,}536$:
$$\Pr[D(\mathcal{PFF}) = 1] \ge \ln 2 - \frac{1}{N + 1} > \frac{6931}{10000} - \frac{1}{65537} > \frac{693}{1000}.$$

### Conclusion

For every integer $N \ge 2^{16}$ and every integer $l$ with $\lfloor \ln N \rfloor \le l \le N$,
$$\Pr[D(\mathcal{PFF}) = 1] - \Pr[D(\mathcal{F}') = 1] > \frac{693}{1000} - \frac{671}{1000} = \frac{22}{1000} = \frac{11}{500} > \frac{1}{50}. \quad \square$$

---

## 6. Verification

Run `.venv/bin/python -B -W error -u targets/tsaban-cs0207027-rnd3-fast-forward/verify.py`. All arithmetic is pure-stdlib exact `int`/`Fraction` (zero floats, zero `ast.Div` nodes, zero non-stdlib or floating-point imports; self-checked via `ast`). Suites 1–5 verify the Bernstein certificates, Lemma 2 numeric bounds, Lemma 1 preimage counts, Lemma 3 monotone discretization and exact step bound at $N = 2^{16}$, and exact enumeration of $S_N$ vs. $\mathrm{RND}_3$ (plus exact DP comparison against $h(0) = 67/100$ for $N = 60, 120, 200$).
