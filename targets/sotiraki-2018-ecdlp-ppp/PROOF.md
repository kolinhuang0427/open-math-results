# Cyclic and Basis Elliptic-Curve Discrete Logarithm Lie in $\mathsf{PWPP} \subseteq \mathsf{PPP}$ (No Bijection or Factoring Required)

## Context & Problem Statement

From Sotiraki, Zampetakis, and Zirdelis, *"PPP-Completeness with Connections to Cryptography"*, [arXiv:1808.06407v1](https://arxiv.org/abs/1808.06407) (FOCS 2018), §1.4 Open Problem 1.5 (`op:ellipticCurves`) and §7 (`allArxiv.tex` L3096–3224):

> "**Open Problem 1.5:** *Is the discrete logarithm problem in $\mathsf{PPP}$ for general elliptic curves?*"
>
> "We note that it is not known if elliptic curves are general groups, and hence discrete logarithm over general elliptic curves is not known to belong in $\mathsf{PPP}$."

In §7 (`def:generalGroup`), the authors place $\mathsf{DLOG}$ in $\mathsf{PPP}$ only for cyclic groups equipped with a polynomial-size **bijection** $\mathcal{C}_{\mathrm{index}} : \mathcal{G} \to [\mathrm{ord}(\mathcal{G})]$ (`allArxiv.tex` L3128–3169: given a generator $g$ and target $y$, find $x$ with $g^x = y$ or certify an invalid group representation). Prior work (e.g., Hubáček–Václavek, `arXiv:2107.02617v2`, MFCS 2021) addressed general groupoids and $\mathbb{Z}_p^*$ (with the prime factorization of $p - 1$ in the input), without addressing elliptic curves.

**Key observation:** We do **not** need a contiguous bijection $E(\mathbb{F}_q) \to [N]$, nor the prime factorization of $N = \#E(\mathbb{F}_q)$, nor any restriction to prime order $N$ or odd characteristic. Combining standard compressed point encoding ($2q + 1$ codewords, valid in **all** characteristics including $p = 2, 3$), Hasse's bound ($16 N \ge 2^{\lceil \log_2(2q+1) \rceil + 1}$ for all $q \ge 16$), and constant-prime Pohlig–Hellman for $p \in \{2, 3, 5, 7, 11, 13\}$ places both **cyclic `EC-DLP`** (arbitrary prime or composite order $N$) and **basis `EC-DLP`** (arbitrary non-cyclic $E(\mathbb{F}_q) \cong \mathbb{Z}_{n_1} \oplus \mathbb{Z}_{n_2}$ given a basis) unconditionally in **$\mathsf{PWPP} \subseteq \mathsf{PPP}$** via a single `COLLISION` query.

*(Note: Let $\mathsf{COLLISION}$ denote the canonical $\mathsf{PWPP}$-complete problem [Jeřábek 2016; `SZZ18` §2.1; Hubáček–Václavek 2021]: given a Boolean circuit $C : \{0,1\}^{n+1} \to \{0,1\}^n$, find distinct $i_1, i_2 \in \{0,1\}^{n+1}$ with $C(i_1) = C(i_2)$. Since $\mathsf{PWPP} \subseteq \mathsf{PPP}$, every deterministic polynomial-time search-problem Karp reduction to $\mathsf{COLLISION}$ yields membership in both $\mathsf{PWPP}$ and $\mathsf{PPP}$.)*

---

## Definitions (Syntactic Problems)

Let $\mathbb{F}_q$ ($q = p^r$, $p$ prime, $r \ge 1$ in unary) be represented via an irreducible monic polynomial $h(T) \in \mathbb{F}_p[T]$ of degree $r$, so each $z = \sum_{j=0}^{r-1} z_j T^j \in \mathbb{F}_q$ ($z_j \in \{0, \dots, p-1\}$) has the canonical polynomial-time bijection $\mathrm{idx}(z) = \sum_{j=0}^{r-1} z_j p^j \in \{0, \dots, q-1\}$. Let $E/\mathbb{F}_q$ be a nonsingular elliptic curve in general Weierstrass form
$$y^2 + a_1 x y + a_3 y = x^3 + a_2 x^2 + a_4 x + a_6 \qquad (a_1, a_2, a_3, a_4, a_6 \in \mathbb{F}_q),$$
with discriminant $\Delta(E) \neq 0$. All syntactic input conditions ($p$ prime via AKS [2002], $h(T)$ irreducible of degree $r$ via Rabin's deterministic test, $\Delta(E) \neq 0$, point membership $G, Q, R_1, R_2 \in E(\mathbb{F}_q)$, and positive integers $n_1 \mid n_2$ with $n_1 n_2 = N = \#E(\mathbb{F}_q)$ and $n_1 R_1 = n_2 R_2 = \mathcal{O}$) are verified in deterministic $\mathrm{poly}(\log q)$ time; in particular, $N = \#E(\mathbb{F}_q)$ is always computed/verified deterministically via polynomial-time point counting (Schoof [1985, 1995], Menezes–Vanstone–Zuccherato [1993] for characteristics $2$ and $3$, and Pila [1990]), never blindly trusted from an untrusted input.

1. **$\mathsf{EC\text{-}DLOG}_{\mathrm{cyc}}$ (matching `SZZ18` `DLOG`):**
   - *Input:* $(\mathbb{F}_q, E, G, Q)$ with $G, Q \in E(\mathbb{F}_q)$ (and $N = \#E(\mathbb{F}_q)$ computed/verified deterministically in $\mathrm{poly}(\log q)$ time).
   - *Output:* Either (a) $x \in \{0, \dots, N-1\}$ with $x G = Q$, or (b) $k \in \{1, \dots, N-1\}$ with $k G = \mathcal{O}$ (certifying $\mathrm{ord}(G) < N$, hence $G$ does not generate $E(\mathbb{F}_q)$ — covering all non-cyclic curves automatically). *(In the promise case where $E(\mathbb{F}_q)$ is cyclic and $G$ generates $E(\mathbb{F}_q)$, only (a) can occur.)*

2. **$\mathsf{EC\text{-}DLOG}_{\mathrm{basis}}$ (non-cyclic curves with basis):**
   - *Input:* $(\mathbb{F}_q, E, n_1, n_2, R_1, R_2, Q)$ with positive integers $n_1 \mid n_2$, $n_1 n_2 = N = \#E(\mathbb{F}_q)$ ($n_1 = 1$ recovers the cyclic case), and $R_1, R_2, Q \in E(\mathbb{F}_q)$ with $n_1 R_1 = n_2 R_2 = \mathcal{O}$.
   - *Output:* Either (a) $(x_1, x_2) \in \{0, \dots, n_1-1\} \times \{0, \dots, n_2-1\}$ with $x_1 R_1 + x_2 R_2 = Q$, or (b) $(c_1, c_2) \in \{0, \dots, n_1-1\} \times \{0, \dots, n_2-1\} \setminus \{(0,0)\}$ with $c_1 R_1 + c_2 R_2 = \mathcal{O}$ (certifying $(R_1, R_2)$ is not a $\mathbb{Z}_{n_1} \oplus \mathbb{Z}_{n_2}$-basis of $E(\mathbb{F}_q)$).

3. **$\mathsf{EC\text{-}DLOG}_{\mathrm{sub}}$ (arbitrary subgroup given a basis):**
   - *Input:* $(\mathbb{F}_q, E, n_1, n_2, R_1, R_2, G, Q)$ as above, with $G, Q \in E(\mathbb{F}_q)$.
   - *Output:* Either (a) $x \in \{0, \dots, n_2 - 1\}$ with $x G = Q$, (b) coordinates $(g_1, g_2), (q_1, q_2) \in \mathbb{Z}_{n_1} \times \mathbb{Z}_{n_2}$ with $g_1 R_1 + g_2 R_2 = G$ and $q_1 R_1 + q_2 R_2 = Q$ for which the linear congruence system $x g_1 \equiv q_1 \pmod{n_1},\; x g_2 \equiv q_2 \pmod{n_2}$ has no integer solution (certifying in polynomial time that either $Q \notin \langle G \rangle$ or $(R_1, R_2)$ is not a $\mathbb{Z}_{n_1} \oplus \mathbb{Z}_{n_2}$-basis; when $(R_1, R_2)$ is a valid basis, this certifies $Q \notin \langle G \rangle$), or (c) a non-basis certificate $(c_1, c_2) \neq (0,0)$ with $c_1 R_1 + c_2 R_2 = \mathcal{O}$.

---

## Main Theorems

- **Theorem 1.** $\mathsf{EC\text{-}DLOG}_{\mathrm{cyc}} \in \mathsf{PWPP} \subseteq \mathsf{PPP}$ (deterministic polynomial-time search-problem Karp reduction to a single $\mathsf{COLLISION}$ query, requiring no index bijection, no factorization of $N$, and no randomness).
- **Theorem 2.** $\mathsf{EC\text{-}DLOG}_{\mathrm{basis}} \in \mathsf{PWPP} \subseteq \mathsf{PPP}$ (single $\mathsf{COLLISION}$ query), and $\mathsf{EC\text{-}DLOG}_{\mathrm{sub}} \in \mathsf{FP}^{\mathsf{PWPP}[2]}$ (two non-adaptive $\mathsf{COLLISION}$ queries followed by one deterministic linear congruence solve).

*(See §Scope & Honest Limitations below for the unadvised proper-subgroup case where $G$ generates a proper subgroup $\langle G \rangle \subsetneq E(\mathbb{F}_q)$ and no basis $(R_1, R_2)$ is given.)*

---

## Proofs

### Lemma 1 (Characteristic-free injective point compression)
Define $\mathrm{enc} : E(\mathbb{F}_q) \to \{0, 1, \dots, 2q\}$ by $\mathrm{enc}(\mathcal{O}) = 2q$ and, for an affine point $(x, y) \in E(\mathbb{F}_q)$,
$$\mathrm{enc}(x, y) = 2 \cdot \mathrm{idx}(x) + \sigma(x, y), \qquad \sigma(x, y) = \begin{cases} 1 & \text{if } \mathrm{idx}(-a_1 x - a_3 - y) < \mathrm{idx}(y), \\ 0 & \text{otherwise.} \end{cases}$$
Then $\mathrm{enc}$ is injective and computable in deterministic $\mathrm{poly}(\log q)$ time (requiring no square roots, in every characteristic $p \ge 2$).

*Proof.* For fixed $x \in \mathbb{F}_q$, the Weierstrass equation is a monic quadratic $Y^2 + A Y + B = 0$ over $\mathbb{F}_q$ with $A = a_1 x + a_3$ and $B = -(x^3 + a_2 x^2 + a_4 x + a_6)$. By Vieta's formulas, if $y$ is a root, the multiset of roots in $\mathbb{F}_q$ is $\{y, -A - y\}$. Clearly $\mathrm{enc}(x, y) \in \{0, \dots, 2q - 1\}$, so $\mathrm{enc}(P) = 2q \iff P = \mathcal{O}$. If $\mathrm{enc}(x_1, y_1) = \mathrm{enc}(x_2, y_2) < 2q$, then $\mathrm{idx}(x_1) = \mathrm{idx}(x_2)$ (so $x_1 = x_2$) and $\sigma(x_1, y_1) = \sigma(x_1, y_2)$. If $y_1 \neq y_2$, then $y_2 = -A - y_1$ and $y_1 = -A - y_2$; since $\mathrm{idx}$ is injective, one of $\mathrm{idx}(y_1) < \mathrm{idx}(y_2)$ or $\mathrm{idx}(y_2) < \mathrm{idx}(y_1)$ holds, giving $\{\sigma(x_1, y_1), \sigma(x_1, y_2)\} = \{0, 1\}$, contradiction. Thus $y_1 = y_2$. $\square$

### Lemma 2 (Uniform factor-2 shrinkage for all $q \ge 16$)
Let $n = \lceil \log_2(2q + 1) \rceil$. For every prime power $q \ge 16$ and every nonsingular elliptic curve $E/\mathbb{F}_q$ with $N = \#E(\mathbb{F}_q)$, we have
$$16 N \ge 2^{n+1}.$$

*Proof.* By Hasse's theorem, $N \ge q + 1 - 2\sqrt{q} = (\sqrt{q} - 1)^2$. Since $N$ is an integer, $N \ge \lceil (\sqrt{q} - 1)^2 \rceil$.
- If $16 \le q \le 31$: $2q + 1 \le 63 < 64 = 2^6$, so $n = 6$ and $2^{n+1} = 128$. Also $\sqrt{q} - 1 \ge 3$, so $N \ge 9$ and $16 N \ge 144 > 128$.
- If $32 \le q \le 63$: $2q + 1 \le 127 < 128 = 2^7$, so $n = 7$ and $2^{n+1} = 256$. Also $\sqrt{q} - 1 \ge \sqrt{32} - 1 > 4.6$ (since $5.6^2 = 31.36 < 32$), so $N \ge \lceil 4.6^2 \rceil = 22$ and $16 N \ge 352 > 256$.
- If $q \ge 64$: $\sqrt{q} \ge 8$, so $\sqrt{q} - 1 \ge \frac{7}{8}\sqrt{q}$, hence $N \ge \frac{49}{64} q$ and $16 N \ge \frac{49}{4} q$. On the other hand, $n = \lceil \log_2(2q + 1) \rceil$ implies $2^n < 2(2q + 1) = 4q + 2$, so $2^{n+1} < 8q + 4$. Since $\frac{49}{4} q - (8q + 4) = \frac{17}{4} q - 4 > 0$ for all $q \ge 1$, we get $16 N > 2^{n+1}$. $\square$

### Proof of Theorem 1 ($\mathsf{EC\text{-}DLOG}_{\mathrm{cyc}} \in \mathsf{PWPP} \subseteq \mathsf{PPP}$)

Let $(\mathbb{F}_q, E, G, Q)$ be a valid instance, and compute $N = \#E(\mathbb{F}_q)$ deterministically in $\mathrm{poly}(\log q)$ time via Schoof's algorithm [1985, 1995] / Menezes–Vanstone–Zuccherato [1993] / Pila [1990] (covering all finite fields $\mathbb{F}_{p^r}$, including characteristics $2$ and $3$). If $q < 16$, then $N \le 15 + 1 + 2\sqrt{15} < 25$ (including $N = 1$, where $x = 0$), so solve the instance directly in $O(1)$ time by enumerating $\{0, \dots, N-1\}$ (returning either $x$ with $xG = Q$, or by pigeonhole a witness $k \in \{1, \dots, N-1\}$ with $kG = \mathcal{O}$).

Assume $q \ge 16$, and set $n = \lceil \log_2(2q + 1) \rceil$. Define the deterministic polynomial-time circuit $C : \{0, 1\}^{n+1} \to \{0, 1\}^n$ as follows: interpret $i \in \{0, 1\}^{n+1}$ as an integer $i \in \{0, \dots, 2^{n+1} - 1\}$, compute the unique Euclidean division
$$i = b N + u \qquad \text{with } u \in \{0, \dots, N - 1\},$$
note that by Lemma 2 we have $i < 2^{n+1} \le 16 N$ so $b \in \{0, 1, \dots, 15\}$, and output the $n$-bit binary representation of
$$C(i) = \mathrm{enc}(u G + b Q) \in \{0, \dots, 2q\} \subseteq \{0, \dots, 2^n - 1\}$$
(computed via double-and-add on $E(\mathbb{F}_q)$).

Invoke $\mathsf{COLLISION}$ on $C$ to obtain distinct $i_1, i_2 \in \{0, \dots, 2^{n+1} - 1\}$ with $C(i_1) = C(i_2)$. Write $i_1 = b_1 N + u_1$ and $i_2 = b_2 N + u_2$. By Lemma 1, $u_1 G + b_1 Q = u_2 G + b_2 Q$, so
$$b Q = a G, \qquad \text{where } b = b_1 - b_2 \in \{-15, \dots, 15\}, \quad a = (u_2 - u_1) \bmod N.$$

- **Case 1 ($b = 0$):** Since $i_1 \neq i_2$ and $b_1 = b_2$, we have $u_1 \neq u_2$, so $k := |u_2 - u_1| \in \{1, \dots, N - 1\}$ satisfies $k G = \mathcal{O}$. Output $k$ (certifying $\mathrm{ord}(G) < N$).

- **Case 2 ($b \neq 0$):** Let $S_{13} = \{2, 3, 5, 7, 11, 13\}$. Repeatedly divide out every prime $p \in S_{13}$ from $N$ (in $O(\log N)$ deterministic divisions) to write
  $$N = m \cdot \prod_{p \in S_{13}} p^{e_p}, \qquad \gcd(m, 30030) = 1.$$
  Notice $1 \le |b| \le 15$, so every prime factor of $b$ lies in $S_{13}$ (note $14 = 2 \cdot 7$, $15 = 3 \cdot 5$). Hence $\gcd(b, m) = 1$. Compute $x_m \equiv a b^{-1} \pmod m$ via the Extended Euclidean Algorithm (with $x_m = 0$ if $m = 1$). Setting $P_0 = \prod_{p \in S_{13}} p^{e_p} = N / m$, we have $m (P_0 G) = N G = \mathcal{O}$ and $m (P_0 Q) = N Q = \mathcal{O}$, so
  $$b (P_0 (x_m G - Q)) = (b x_m - a)(P_0 G) = \mathcal{O}.$$
  Because $\gcd(b, m) = 1$ and $m$ annihilates $P_0(x_m G - Q)$, we obtain $P_0(x_m G - Q) = \mathcal{O}$.

  Next, for each $p \in S_{13}$ with $e_p \ge 1$, set $M_p = N / p^{e_p}$, $G_p = M_p G$, and $Q_p = M_p Q$ (both lying in the $p$-Sylow subgroup $E(\mathbb{F}_q)[p^\infty]$, which has exact cardinality $p^{e_p}$).
  - Check whether $H_p := p^{e_p - 1} G_p = (N / p) G$ equals $\mathcal{O}$. If so, output $k = N / p \in \{1, \dots, N - 1\}$ (certifying $\mathrm{ord}(G) < N$).
  - Otherwise $\mathrm{ord}(G_p) = p^{e_p} = |E(\mathbb{F}_q)[p^\infty]|$, so $\langle G_p \rangle = E(\mathbb{F}_q)[p^\infty]$ and hence $Q_p \in \langle G_p \rangle$ holds unconditionally (no failure branch can occur for the true group order $N = \#E(\mathbb{F}_q)$). Perform standard base-$p$ Pohlig–Hellman to recover the unique $x_p = \sum_{j=0}^{e_p - 1} d_j p^j \in \{0, \dots, p^{e_p} - 1\}$: starting with $R_0 = Q_p$, for $j = 0, \dots, e_p - 1$ compute $T_j = p^{e_p - 1 - j} R_j$ (which satisfies $p T_j = \mathcal{O}$ and $T_j = d_j H_p$) and test $d \in \{0, \dots, p - 1\}$ for $d H_p = T_j$ ($\le 13$ checks per digit, $O(\log^2 q)$ group operations total), updating $R_{j+1} = R_j - d_j p^j G_p$. After all $e_p$ steps, $R_{e_p} = Q_p - x_p G_p = \mathcal{O}$, i.e., $M_p(x_p G - Q) = \mathcal{O}$.

  Finally, the moduli $\{m\} \cup \{p^{e_p} : p \in S_{13},\, e_p \ge 1\}$ are pairwise coprime with product $N$. Use the Chinese Remainder Theorem to compute the unique $x \in \{0, \dots, N - 1\}$ with $x \equiv x_m \pmod m$ and $x \equiv x_p \pmod{p^{e_p}}$ for each $p \in S_{13}$ with $e_p \ge 1$. For every $d \in \{m\} \cup \{p^{e_p} : e_p \ge 1\}$, writing $x = x_d + t_d d$ gives $(N/d)(x G - Q) = t_d (N G) + (N/d)(x_d G - Q) = \mathcal{O}$. Since $\gcd(\{N/d\}) = 1$ (no prime divides all $N/d$), Bézout's identity yields $x G - Q = \mathcal{O}$, i.e., $x G = Q$. Output $x$. $\blacksquare$

*(Note: The deterministic polynomial-time post-processing maps any $\mathsf{COLLISION}$ witness to a valid solution of $\mathsf{EC\text{-}DLOG}_{\mathrm{cyc}}$, giving a deterministic polynomial-time search-problem Karp reduction to $\mathsf{COLLISION}$ [`SZZ18` §2.1], hence $\mathsf{EC\text{-}DLOG}_{\mathrm{cyc}} \in \mathsf{PWPP} \subseteq \mathsf{PPP}$. Note also that we never test primality of $m$ or factor $m$.)*

### Proof of Theorem 2 ($\mathsf{EC\text{-}DLOG}_{\mathrm{basis}} \in \mathsf{PWPP}$ and $\mathsf{EC\text{-}DLOG}_{\mathrm{sub}} \in \mathsf{FP}^{\mathsf{PWPP}[2]}$)

Given a valid instance $(\mathbb{F}_q, E, n_1, n_2, R_1, R_2, Q)$ with positive integers $n_1 \mid n_2$, $n_1 n_2 = N = \#E(\mathbb{F}_q)$ (verified by point counting; note $n_1 = 1$ recovers Theorem 1), and $n_1 R_1 = n_2 R_2 = \mathcal{O}$:
- For $q < 16$, enumerate $\{0, \dots, n_1 - 1\} \times \{0, \dots, n_2 - 1\}$ directly in $O(1)$ time (returning either $(x_1, x_2)$ with $x_1 R_1 + x_2 R_2 = Q$, or by pigeonhole on the homomorphism $\mathbb{Z}_{n_1} \oplus \mathbb{Z}_{n_2} \to E(\mathbb{F}_q)$ between sets of size $N$, a nonzero kernel witness $(c_1, c_2)$ with $c_1 R_1 + c_2 R_2 = \mathcal{O}$).
- For $q \ge 16$, let $n = \lceil \log_2(2q + 1) \rceil$. Define $C : \{0, 1\}^{n+1} \to \{0, 1\}^n$ by mixed-radix decoding of $i \in \{0, \dots, 2^{n+1}-1\} \subseteq \{0, \dots, 16 N - 1\}$:
  $$i = b N + v n_1 + u \qquad (u \in \{0,\dots,n_1-1\},\; v \in \{0,\dots,n_2-1\},\; b \in \{0,\dots,15\}),$$
  and outputting $C(i) = \mathrm{enc}(u R_1 + v R_2 + b Q)$.
- A $\mathsf{COLLISION}$ witness $i_1 \neq i_2$ yields $b Q = a_1 R_1 + a_2 R_2$ with $b = b_1 - b_2 \in \{-15, \dots, 15\}$, $a_1 = (u_2 - u_1) \bmod n_1$, $a_2 = (v_2 - v_1) \bmod n_2$.
  - **If $b = 0$:** Then $(a_1, a_2) \neq (0, 0)$ (since $i_1 \neq i_2$ and $b_1 = b_2$) and $a_1 R_1 + a_2 R_2 = \mathcal{O}$, certifying $(R_1, R_2)$ is not a basis.
  - **If $b \neq 0$:** Write $n_1 = m_1 \prod_{p \in S_{13}} p^{f_p}$ and $n_2 = m_2 \prod_{p \in S_{13}} p^{e_p}$ ($0 \le f_p \le e_p$, $\gcd(m_1, 30030) = \gcd(m_2, 30030) = 1$, $m_1 \mid m_2$). Set $P_0 = \prod_{p \in S_{13}} p^{e_p}$.
    - **Step A ($S_{13}$-primary checks & 2D Pohlig–Hellman, executed first):** For each $p \in S_{13}$ with $e_p \ge 1$, set $M_p = N / p^{f_p + e_p} = m_1 m_2 \prod_{\ell \in S_{13} \setminus \{p\}} \ell^{f_\ell + e_\ell}$, and put $R_1' = M_p R_1$, $R_2' = M_p R_2$, $Q' = M_p Q$. Since $N = n_1 n_2 = |E(\mathbb{F}_q)|$, the $p$-Sylow subgroup $E(\mathbb{F}_q)[p^\infty]$ has exact cardinality $p^{f_p + e_p}$, and $R_1', R_2', Q' \in E(\mathbb{F}_q)[p^\infty]$ with $p^{f_p} R_1' = p^{e_p} R_2' = \mathcal{O}$.
      - Check the $p$-torsion points $H_2 = p^{e_p - 1} R_2'$ and (if $f_p \ge 1$) $H_1 = p^{f_p - 1} R_1'$. If $f_p = 0$ and $H_2 = \mathcal{O}$, output $(0,\; M_p p^{e_p - 1} \bmod n_2)$, which is nonzero since $v_p(M_p p^{e_p - 1}) = e_p - 1 < e_p = v_p(n_2)$ and satisfies $(M_p p^{e_p - 1}) R_2 = H_2 = \mathcal{O}$. If $f_p \ge 1$, test all $(c_1, c_2) \in \{0, \dots, p-1\}^2 \setminus \{(0,0)\}$ for $c_1 H_1 + c_2 H_2 = \mathcal{O}$ (at most $168$ checks); if one matches, output $(c_1 M_p p^{f_p - 1} \bmod n_1,\; c_2 M_p p^{e_p - 1} \bmod n_2)$, which is nonzero because for whichever $c_i \in \{1, \dots, p-1\}$ is nonzero we have $v_p(c_1 M_p p^{f_p - 1}) = f_p - 1 < f_p = v_p(n_1)$ (or $v_p(c_2 M_p p^{e_p - 1}) = e_p - 1 < e_p = v_p(n_2)$), and satisfies $c_1 M_p p^{f_p - 1} R_1 + c_2 M_p p^{e_p - 1} R_2 = c_1 H_1 + c_2 H_2 = \mathcal{O}$.
      - Otherwise, the homomorphism $\psi : \mathbb{Z}_{p^{f_p}} \oplus \mathbb{Z}_{p^{e_p}} \to E(\mathbb{F}_q)[p^\infty]$, $(u, v) \mapsto u R_1' + v R_2'$, is injective (any nontrivial kernel contains an order-$p$ element $(c_1 p^{f_p - 1}, c_2 p^{e_p - 1})$, yielding $c_1 H_1 + c_2 H_2 = \mathcal{O}$, contradiction) and therefore an **isomorphism**, because $|\mathbb{Z}_{p^{f_p}} \oplus \mathbb{Z}_{p^{e_p}}| = p^{f_p + e_p} = |E(\mathbb{F}_q)[p^\infty]|$. Consequently — even if $(n_1, n_2)$ differs from the true invariant factors of $E(\mathbb{F}_q)$ at primes $\ge 17$ — we have $E(\mathbb{F}_q)[p^\infty] = \langle R_1', R_2' \rangle \cong \mathbb{Z}_{p^{f_p}} \oplus \mathbb{Z}_{p^{e_p}}$, so $p^{e_p} Q' = \mathcal{O}$ and $Q' \in \langle R_1', R_2' \rangle$ hold unconditionally.
      - Recover the unique $(x_{1, p} \bmod p^{f_p},\; x_{2, p} \bmod p^{e_p})$ in $e_p$ steps (2D base-$p$ Pohlig–Hellman): maintain $S_j = Q' - x_1^{(j)} R_1' - x_2^{(j)} R_2'$ with invariant $S_j = p^k y_1 R_1' + p^j y_2 R_2'$ where $k = \max(0, j - (e_p - f_p))$.
        - Compute $T_j = p^{e_p - 1 - j} S_j$. Note $p^{e_p - 1 - j} \cdot p^j = p^{e_p - 1}$.
        - If $j < e_p - f_p$, then $k = 0$ and $e_p - 1 - j \ge f_p$, so $p^{e_p - 1 - j} R_1' = \mathcal{O}$ and $T_j = d_2 H_2$ for a unique $d_2 \in \{0, \dots, p-1\}$ ($\le 13$ checks); update $S_{j+1} = S_j - d_2 p^j R_2'$ and $x_2^{(j+1)} = x_2^{(j)} + d_2 p^j$.
        - If $j \ge e_p - f_p$, then $e_p - 1 - j = f_p - 1 - k$, so $T_j = d_1 H_1 + d_2 H_2$ for a unique $(d_1, d_2) \in \{0, \dots, p-1\}^2$ ($\le 169$ checks); update $S_{j+1} = S_j - d_1 p^k R_1' - d_2 p^j R_2'$, $x_1^{(j+1)} = x_1^{(j)} + d_1 p^k$, $x_2^{(j+1)} = x_2^{(j)} + d_2 p^j$.
        - By the isomorphism $\psi$, a unique match exists at every step $j = 0, \dots, e_p - 1$, and after $j = e_p$ we obtain $S_{e_p} = Q' - x_{1, p} R_1' - x_{2, p} R_2' = \mathcal{O}$, i.e., $M_p(x_{1, p} R_1 + x_{2, p} R_2 - Q) = \mathcal{O}$.
    - **Step B ($S_{13}$-coprime part):** Compute $x_{1, m} \equiv a_1 b^{-1} \pmod{m_1}$ and $x_{2, m} \equiv a_2 b^{-1} \pmod{m_2}$ (with $x_{i, m} = 0$ if $m_i = 1$). Because Step A established $E(\mathbb{F}_q)[p^\infty] \cong \mathbb{Z}_{p^{f_p}} \oplus \mathbb{Z}_{p^{e_p}}$ for every $p \in S_{13}$, $P_0 = \prod_{p \in S_{13}} p^{e_p}$ annihilates the entire $S_{13}$-primary subgroup of $E(\mathbb{F}_q)$, so $\gcd(\mathrm{ord}(n_2 Q), 30030) = 1$ (where $n_2 = m_2 P_0$). On the other hand, from $b Q = a_1 R_1 + a_2 R_2$ and $n_1 \mid n_2$ we have $b(n_2 Q) = a_1 n_2 R_1 + a_2 n_2 R_2 = \mathcal{O}$. Since every prime factor of $b$ lies in $S_{13}$, this forces $m_2 P_0 Q = n_2 Q = \mathcal{O}$ unconditionally (even if $(n_1, n_2)$ disagrees with the true invariant factors at primes $\ge 17$). Since also $n_1 \mid m_1 P_0$ and $n_2 = m_2 P_0$, we have
      $$b \cdot P_0(x_{1, m} R_1 + x_{2, m} R_2 - Q) = (b x_{1, m} - a_1) P_0 R_1 + (b x_{2, m} - a_2) P_0 R_2 = \mathcal{O}$$
      and $m_2 \cdot P_0(x_{1, m} R_1 + x_{2, m} R_2 - Q) = \mathcal{O}$. As $\gcd(b, m_2) = 1$, this gives $P_0(x_{1, m} R_1 + x_{2, m} R_2 - Q) = \mathcal{O}$.
    - **Step C (CRT recombination):** Apply CRT to combine $(x_{1, m} \bmod m_1, \{x_{1, p} \bmod p^{f_p}\})$ into $x_1 \in \{0, \dots, n_1 - 1\}$, and $(x_{2, m} \bmod m_2, \{x_{2, p} \bmod p^{e_p}\})$ into $x_2 \in \{0, \dots, n_2 - 1\}$. Set $P = x_1 R_1 + x_2 R_2 - Q$. Then $P_0 P = \mathcal{O}$ (using $n_1 \mid m_1 P_0$, $n_2 = m_2 P_0$) and $M_p P = \mathcal{O}$ for every $p \in S_{13}$ with $e_p \ge 1$ (using $n_1 \mid M_p p^{f_p}$, $n_2 \mid M_p p^{e_p}$). Because no prime divides both $P_0$ and all $M_p$, we have $\gcd(\{P_0\} \cup \{M_p : e_p \ge 1\}) = 1$, so by Bézout's identity $P = \mathcal{O}$, i.e., $x_1 R_1 + x_2 R_2 = Q$. Output $(x_1, x_2)$.

Finally, for $\mathsf{EC\text{-}DLOG}_{\mathrm{sub}}$: make **two non-adaptive** $\mathsf{COLLISION}$ calls via $\mathsf{EC\text{-}DLOG}_{\mathrm{basis}}$ on $G$ and $Q$, obtaining either a non-basis certificate $(c_1, c_2)$ or coordinates $G = g_1 R_1 + g_2 R_2$ and $Q = q_1 R_1 + q_2 R_2$ in $\mathbb{Z}_{n_1} \times \mathbb{Z}_{n_2}$. Solve the linear congruence system $x g_1 \equiv q_1 \pmod{n_1} \;\wedge\; x g_2 \equiv q_2 \pmod{n_2}$ in deterministic $\mathrm{poly}(\log N)$ time by the Extended Euclidean Algorithm and generalized CRT: if a solution exists, the smallest nonnegative solution satisfies $x \in \{0, \dots, \mathrm{lcm}(n_1/\gcd(g_1, n_1), n_2/\gcd(g_2, n_2)) - 1\} \subseteq \{0, \dots, n_2 - 1\}$ (since $n_1 \mid n_2$) and $x G = Q$; if no integer solution exists, output $((g_1, g_2), (q_1, q_2))$, which certifies in polynomial time that either $Q \notin \langle G \rangle$ or $(R_1, R_2)$ is not a $\mathbb{Z}_{n_1} \oplus \mathbb{Z}_{n_2}$-basis (and hence $Q \notin \langle G \rangle$ whenever $(R_1, R_2)$ is a valid basis). $\blacksquare$

---

## Scope & Honest Limitations

1. **What this proves:**
   - Under `SZZ18`'s own `DLOG` convention (given a generator $G$ of a cyclic group $E(\mathbb{F}_q)$), **every** cyclic elliptic curve over **every** finite field $\mathbb{F}_q$ — prime **or** arbitrary composite order $N$, any characteristic $p \ge 2$ — lies in $\mathsf{PWPP} \subseteq \mathsf{PPP}$ (Theorem 1), completely removing the `generalGroup` contiguous-bijection barrier and requiring no factorization of $N$.
   - Over **every** non-cyclic elliptic curve $E(\mathbb{F}_q) \cong \mathbb{Z}_{n_1} \oplus \mathbb{Z}_{n_2}$ given a basis $(R_1, R_2, n_1, n_2)$, basis `EC-DLP` lies in $\mathsf{PWPP} \subseteq \mathsf{PPP}$ and arbitrary-subgroup `EC-DLP` ($Q \in \langle G \rangle$) lies in $\mathsf{FP}^{\mathsf{PWPP}[2]}$ (Theorem 2).
2. **What remains open (not claimed here):**
   - **Unadvised proper-subgroup `EC-DLP`:** When $G$ generates a proper subgroup $\langle G \rangle \subsetneq E(\mathbb{F}_q)$ of order $r < \sqrt{q}$ and **no** basis $(R_1, R_2)$ of $E(\mathbb{F}_q)$ is given in the input, placing `EC-DLP` into single-query $\mathsf{PPP}$ (deterministically, without randomness or basis advice) remains open. (Likewise, basis-free non-cyclic single-query `PPP` and collapsing $\mathsf{FP}^{\mathsf{PWPP}[2]}$ to single-query $\mathsf{PWPP}$/$\mathsf{PPP}$ are not shown here.)
   - **External polynomial-time point counting:** We invoke deterministic $\mathrm{poly}(\log q)$ point counting (Schoof [1985, 1995], Menezes–Vanstone–Zuccherato [1993], Pila [1990]) to compute/verify $N = \#E(\mathbb{F}_q)$.

## Verification

See `verify.py` (exact integer / finite-field arithmetic only, `0 float`, `0 ast.Div`, `-B -W error -u`):
- Exact integer Hasse margin check $16 N_{\mathrm{lb}}(q) \ge 2^{\lceil \log_2(2q+1) \rceil + 1}$ for **all** $16 \le q \le 10000$.
- Exhaustive injectivity check of $\mathrm{enc}$ on elliptic curves over $\mathbb{F}_p$ ($p$ odd), $\mathbb{F}_{2^5}$, $\mathbb{F}_{2^6}$ (characteristic $2$), and $\mathbb{F}_{3^3}$ (characteristic $3$) with nonzero $a_1, a_2, a_3, a_4, a_6$.
- Full Theorem 1 verification (including **adversarial** collisions for every $b \in \{-15, \dots, 15\}$, $b = 0$ non-generator certificates, and composite orders divisible by $2, 3, 5, 7, 11, 13$ and larger primes like $17, 19$).
- Full Theorem 2 verification on non-cyclic curves $\mathbb{Z}_{n_1} \oplus \mathbb{Z}_{n_2}$ (including $f_p < e_p$ and $p \in \{2, 3, 5, 7\}$) covering both $\mathsf{EC\text{-}DLOG}_{\mathrm{basis}}$ (all $b \in \{-15, \dots, 15\}$, non-basis certificates) and $\mathsf{EC\text{-}DLOG}_{\mathrm{sub}}$ (exact `xG = Q` and `Q ∉ ⟨G⟩` certificates).
