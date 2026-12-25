# Disproof of Michos Conjectures 2.9, 4.7, and 5.8 (*DMTCS* 12:3, 2010) — and Theorems 1.5, 1.6, and 1.7 of `arXiv:1011.1528v1`

**Claim settled:** **FALSE.** All three equivalent conjectures in Ioannis C. Michos, *On the support of the free Lie algebra: the Schützenberger problems* (*Discrete Math. Theor. Comput. Sci.*, **vol. 12:3**, 2010, pp. 1–28, `eid 11`, `doi:10.46298/dmtcs.521`; preprint `arXiv:0807.3519v1`) — Conjecture 2.9 (§2, p. 8), Conjecture 4.7 (§4, p. 19), and Conjecture 5.8 (§5, p. 25) — are **false** already at length $n = 8$ over the two-letter alphabet $A = \{a, b\}$.

The same explicit counterexample also refutes Michos's sequel preprint *On twin and anti-twin words in the support of the free Lie algebra* (`arXiv:1011.1528v1`, cited in the *DMTCS* 2010 *Note added in proof*, p. 26; published in *J. Algebraic Combin.* **36**(3):355–388, 2012, `doi:10.1007/s10801-011-0339-8`), specifically **Theorems 1.5, 1.6, and 1.7** (`arXiv:1011.1528v1`, p. 2). *(The paywalled Springer VoR of *J. Algebraic Combin.* 2012 itself was not inspected directly; all definitions in `arXiv:1011.1528v1` match *DMTCS* **12**:3, 2010 verbatim.)*

## 1. Counterexample ($n = 8$, $A = \{a, b\}$)

Consider the four binary words of length $n = 8$ and multi-degree $(6, 2)$:
$$\begin{aligned}
u &= \mathtt{aaabaaba} && (I(u) = \{4, 7\}), \\
v &= \mathtt{abaaabaa} && (I(v) = \{2, 6\}), \\
\tilde{v} &= \mathtt{aabaaaba} && (I(\tilde{v}) = \{3, 7\}), \\
\tilde{u} &= \mathtt{abaabaaa} && (I(\tilde{u}) = \{2, 5\}),
\end{aligned}$$
where $I(w) \subseteq [8]$ records the $1$-indexed positions of the letter $b$ in $w$ (so $\tau_8(I) = \{9 - i : i \in I\}$ corresponds to word reversal $w \mapsto \tilde{w}$).

None of these words is a single-letter power $c^8$ or a palindrome (since $\tilde{u} \neq u$ and $\tilde{v} \neq v$). Moreover, $u \neq v$ and $u \neq \tilde{v}$ (and $n = 8$ is even, so for the pair $(u, \tilde{v})$ we have $u \neq \widetilde{\tilde{v}} = v$).

## 2. Exact Refutation of Conjecture 2.9 (*DMTCS* p. 8) and `arXiv:1011.1528v1` Theorems 1.5–1.6

Applying the recursive formula for $l^*$ (*DMTCS* **12**:3, 2010, eq. (2.6), p. 4),
$$l^*(\epsilon) = 0, \qquad l^*(c) = c, \qquad l^*(xwy) = l^*(xw)\,y - l^*(wy)\,x \quad (x, y \in A,\; w \in A^*),$$
gives the exact same non-zero element of $\mathbb{Z}\langle a, b \rangle$ for $u$ and $v$, and its exact negation for $\tilde{v}$ and $\tilde{u}$:
$$\begin{aligned}
l^*(u) = l^*(v) &= -\,l^*(\tilde{v}) = -\,l^*(\tilde{u}) \\
&= 10\,\mathtt{abaaaaba} + 12\,\mathtt{abaaabaa} + 6\,\mathtt{abaabaaa} \\
&\quad - 10\,\mathtt{baaaaaba} - 12\,\mathtt{baaaabaa} - 6\,\mathtt{baaabaaa} \neq 0.
\end{aligned}$$

Equivalently, by the adjoint identity $(l^*(w), x) = (l(x), w)$ (*DMTCS* **12**:3, 2010, eq. (2.5), p. 4), for **all** $2^8 = 256$ binary words $x \in \{a, b\}^8$, the coefficient of $u$ in the left-normed Lie bracket $l(x)$ equals the coefficient of $v$ in $l(x)$ (and the negation of the coefficient of $\tilde{v}$): the only $6$ words $x \in \{a, b\}^8$ with non-zero coefficient are:

| $x$ | $(l(x), u)$ | $(l(x), v)$ | $(l(x), \tilde{v})$ | $(l(x), \tilde{u})$ |
| --- | ---: | ---: | ---: | ---: |
| `abaaaaba` | $10$ | $10$ | $-10$ | $-10$ |
| `abaaabaa` | $12$ | $12$ | $-12$ | $-12$ |
| `abaabaaa` | $6$ | $6$ | $-6$ | $-6$ |
| `baaaaaba` | $-10$ | $-10$ | $10$ | $10$ |
| `baaaabaa` | $-12$ | $-12$ | $12$ | $12$ |
| `baaabaaa` | $-6$ | $-6$ | $6$ | $6$ |

(All other $250$ words $x \in \{a, b\}^8$, as well as every word $x \in A^*$ of length $\neq 8$ or containing a letter outside $\{a, b\}$, have $(l(x), u) = (l(x), v) = (l(x), \tilde{v}) = 0$.)

Because the left-normed Lie brackets $\{l(x) : x \in A^*\}$ linearly generate the free Lie ring $\mathcal{L}_{\mathbb{Z}}(A)$ and the free Lie algebra $\mathcal{L}_K(A)$ over every commutative ring $K$ with unity (by induction on bracket depth using Jacobi's identity $[X, [Y, Z]] = [[X, Y], Z] - [[X, Z], Y]$ and antisymmetry), it follows that for **every** Lie polynomial $P \in \mathcal{L}_K(A)$ (for any commutative ring $K$ with unity, including $\mathbb{Z}$ and $\mathbb{Q}$):
$$(P, u) = (P, v) = -(P, \tilde{v}).$$
Moreover, taking $P = l(\mathtt{abaaabaa}) = [[[[[[[a, b], a], a], a], b], a], a]$ gives $(P, u) = (P, v) = 12 \neq 0$ (and $(P, \tilde{v}) = -12 \neq 0$), so $u$, $v$, and $\tilde{v}$ all lie in the support of $\mathcal{L}_{\mathbb{Z}}(A)$ and $\mathcal{L}_{\mathbb{Q}}(A)$ (indeed whenever $2 \cdot 1_K \neq 0$).

- Thus $(u, v)$ is a **twin** pair in the support with $l^*(u) = l^*(v) \neq 0$ and even length $n = 8$, yet $u \neq v$ — refuting **Conjecture 2.9(i)** and `arXiv:1011.1528v1` **Theorems 1.5 and 1.6(i)**.
- Likewise $(u, \tilde{v})$ is an **anti-twin** pair in the support with $l^*(u) = -l^*(\tilde{v}) \neq 0$ and even length $n = 8$, yet $u \neq \widetilde{\tilde{v}} = v$ — refuting **Conjecture 2.9(ii)** and `arXiv:1011.1528v1` **Theorems 1.5 and 1.6(ii)**.

*(Remark on the proof gap in `arXiv:1011.1528v1`: in Corollary 3.5, eq. (3.7), p. 9, Michos writes $P_{k+1} = (-1)^{k+1}(k+1)\lambda(uba^{l-1})$ for all $k < l$, omitting the $j = 0$ term $+\lambda(a^k b u)$ from the second sum of Proposition 3.4, p. 7, whenever $l = k + 1$. Consequently, §10 Case B(1), pp. 23–24, breaks when $k = m = l - 2$ and $n = m + 1$ — exactly the parameters of $(\tilde{u}, v) = (aba^2ba^3, aba^3ba^2)$ with $k = m = 1, l = 3, n = 2$, where the omitted $+\lambda(aba^3)$ term adds $-4\lambda(ba^4)$ to $-8\lambda(ba^4)$, yielding $-12\lambda(ba^4) = -P_2(\tilde{u})$.)*

## 3. Exact Refutation of Conjecture 4.7 (*DMTCS* p. 19) and `arXiv:1011.1528v1` Theorem 1.7

For the partition $\lambda = (6, 2) \vdash 8$, let $t_1 = (\{1,2,3,5,6,8\}, \{4,7\})$, $t_2 = (\{1,3,4,5,7,8\}, \{2,6\})$, and $t_3 = (\{1,2,4,5,6,8\}, \{3,7\}) = \tau_8 \cdot t_2$, where $\tau_8 = (1,8)(2,7)(3,6)(4,5)$. (Since $6 \neq 2$, the ordered and unordered $(6,2)$-tabloids are in canonical bijection.) Acting directly with the Dynkin operator $l_8 = (\mathbf{1} - \zeta_2)(\mathbf{1} - \zeta_3)\cdots(\mathbf{1} - \zeta_8) \in \mathbb{Z}\mathfrak{S}_8$ (*DMTCS* **12**:3, 2010, eq. (4.2), p. 15; [verify.py](verify.py) expands all $2^7 = 128$ signed permutations) yields:
$$\begin{aligned}
l_8 \cdot t_1 = l_8 \cdot t_2 = -\,l_8 \cdot t_3 &= -10\,t_{\{1,7\}} - 12\,t_{\{1,6\}} - 6\,t_{\{1,5\}} \\
&\quad + 10\,t_{\{2,7\}} + 12\,t_{\{2,6\}} + 6\,t_{\{2,5\}} \neq 0,
\end{aligned}$$
where $t_{\{i,j\}}$ denotes the $(6,2)$-tabloid whose size-$2$ block is $\{i,j\}$. Since $t_1 \neq t_2$, $t_1 \neq \tau_8 \cdot t_2 = t_3$, and $n = 8$ is even, both parts (i) and (ii) of **Conjecture 4.7** and `arXiv:1011.1528v1` **Theorem 1.7** are **false**.

## 4. Exact Refutation of Conjecture 5.8 (*DMTCS* p. 25)

Take $n = 8$, $s = 2 \le \lfloor 8/2 \rfloor = 4$, $I = \{4, 7\}$, $J = \{2, 6\}$, and $K = \tau_8(J) = \{3, 7\}$. Computing directly from Proposition 5.3 (*DMTCS* **12**:3, 2010, p. 21) gives:
$$p_8(I) = p_8(J) = -\,p_8(K) = -6\,x_5 - 12\,x_6 - 10\,x_7 \neq 0.$$
Since $I \neq J$, $I \neq \tau_8(J) = K$, and $n = 8$ is even, both parts (i) and (ii) of **Conjecture 5.8** are **false**. $\blacksquare$

## 5. Companion Witnesses (verified in [verify.py](verify.py))

- **Exhaustive check for $n \le 8$:** Over $\{a, b\}^n$, $n = 8$ is the smallest counterexample length, and the only counterexample classes at $n = 8$ are $\{u, v, \tilde{v}, \tilde{u}\}$ (multi-degree $(6,2)$) and its $a \leftrightarrow b$ image (multi-degree $(2,6)$).
- **Length $n = 9$:** $w_1 = \mathtt{abaaabaab}$ ($I = \{2, 6, 9\}$) and $w_2 = \mathtt{baaabaaba}$ ($I = \{1, 5, 8\}$) are anti-twin in $\mathcal{L}_{\mathbb{Z}}(\{a, b\})$ ($l^*(w_1) = -l^*(w_2) \neq 0$, $p_9(I_1) = -p_9(I_2) \neq 0$).
- **Length $n = 14$:** $a^5 b a^4 b a^3$ ($I = \{6, 11\}$) and $a^3 b a^5 b a^4$ ($I = \{4, 10\}$) are twin in $\mathcal{L}_{\mathbb{Z}}(\{a, b\})$, with $p_{14}(I) = p_{14}(J) = -70x_7 - 210x_8 - 315x_9 - 280x_{10} - 126x_{11} \neq 0$.
- **Length $n = 20$:** $a^7 b a^6 b a^5$ ($I = \{8, 15\}$) and $a^5 b a^7 b a^6$ ($I = \{6, 14\}$) have identical non-zero $p_{20}(I) = p_{20}(J) = -924x_9 - 3696x_{10} - 7560x_{11} - 10080x_{12} - 9240x_{13} - 5544x_{14} - 1716x_{15} \neq 0$.
*(These match the pattern $(a^{2m+1}ba^{2m}ba^{2m-1},\, a^{2m-1}ba^{2m+1}ba^{2m})$ for $m = 1, 2, 3$.)*

## Scope and Non-Claims

- **Disproved:** Conjectures 2.9 (p. 8), 4.7 (p. 19), and 5.8 (p. 25) of *DMTCS* **12**:3 (2010), and Theorems 1.5, 1.6, and 1.7 of `arXiv:1011.1528v1` (p. 2).
- **Sequel journal VoR scope:** The paywalled *J. Algebraic Combin.* **36**(3):355–388 (2012) VoR itself was not inspected directly; only `arXiv:1011.1528v1` (24 pp., matching *DMTCS* 2010 definitions verbatim) was verified.
- **Unaffected / not claimed:** Duchamp–Thibon's support theorem (Theorem 3.2) and Reduction Theorem 2.10 of *DMTCS* **12**:3 (2010) are unaffected, and no complete classification of twin or anti-twin word pairs is claimed.

## 6. Verification Command

Run from this directory:
```bash
python3 -B -W error -u verify.py
```
Expected: exit `0`, `AST_SELF_AUDIT=PASS`, checks `0–5` all `PASS`, final line `PASS`. Only `ast` is imported (pure-integer additive Pascal triangle; zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `math`, `eval`, `exec`, `compile`, or `__import__`).
