# Proof of Teh's Conjecture on Indispensable Irreducible Transformations of $\mathfrak{P}$

## Theorem 1 (Main Result)

Let $\Sigma = \{a < b < c\}$ and let $\mathfrak{P} = (\Sigma, R, \{abc\})$ be Salomaa's sound and complete Parikh rewriting system (`arXiv:1506.06476v1`, Section 6), where
$$R \;=\; \{(ac, ca)\} \;\cup\; \{(abxba, baxab) \mid x \in \Sigma^*\} \;\cup\; \{(bcxcb, cbxbc) \mid x \in \Sigma^*\}.$$
For every integer $n \ge 1$, let $M := 5n^2$ and define
$$w_n \;:=\; a^n b c b a^{M-1} c^n a b, \qquad w_n' \;:=\; b a^n c a^{n+1} b a^{M - n - 2} c^n b a,$$
$$S_n \;:=\; \{a^n b c b z b \mid z \in \{a, c\}^*,\; |z|_a = M,\; |z|_c = n\}.$$
Then:
1. $w_n \Rightarrow_{\mathfrak{P}} w_n'$ is an **irreducible transformation of exact order** $\mathrm{dist}_R(w_n, w_n') = n + 1$; and
2. **no** finite sequence of irreducible transformations of $\mathfrak{P}$ of order at most $n$ transforms $w_n$ into $w_n'$.

In particular, irreducible transformations of $\mathfrak{P}$ of arbitrarily large order (indeed, of every order $k \ge 2$) that cannot be expressed as a sequence of irreducible transformations of strictly lower order exist, proving the Conjecture of Teh (`arXiv:1506.06476v1`, Conclusions).

---

## 1. Gap-Count Vector and Exact Rule Table for $|w|_b = 3$

Note that every rewriting rule induced by $R$ preserves $|w|_a$, $|w|_b$, and $|w|_c$. Every word $w \in \Sigma^*$ with $|w|_b = 3$ decomposes uniquely as
$$w \;=\; z_0 b z_1 b z_2 b z_3 \qquad (z_0, z_1, z_2, z_3 \in \{a, c\}^*).$$
Label the three occurrences of $b$ from left to right as $b_1, b_2, b_3$, and define the *gap-count vector*
$$s(w) \;:=\; (\alpha_0, \alpha_1, \alpha_2, \alpha_3;\; \gamma_0, \gamma_1, \gamma_2, \gamma_3) \in \mathbb{Z}_{\ge 0}^8, \qquad \alpha_j := |z_j|_a,\;\; \gamma_j := |z_j|_c.$$

### Lemma 1 (Subword Count Formula and Complete Transition Table)
For any word $w = z_0 b z_1 b z_2 b z_3$ with $|w|_b = 3$:
1. The number of occurrences of $abc$ as a scattered subword of $w$ depends only on $s(w)$ and equals
   $$\Phi(s(w)) \;:=\; |w|_{abc} \;=\; \alpha_0(\gamma_1 + 2\gamma_2 + 3\gamma_3) + \alpha_1(\gamma_2 + 2\gamma_3) + \alpha_2 \gamma_3. \tag{1}$$
2. Let $w \to_R w'$ be a single direct transformation (applying a symmetric rule $(u, v)$ or $(v, u)$ with $(u, v) \in R$ to a factor of $w$). Write $\Delta s := s(w') - s(w)$ and $\Delta := |w'|_{abc} - |w|_{abc} = \Phi(s(w')) - \Phi(s(w))$. Then exactly one of the following holds:
   - **Rule $R_3$** ($ac \leftrightarrow ca$): $\Delta s = (0,0,0,0;\, 0,0,0,0)$ and $\Delta = 0$.
   - **Rules $R_1$** ($abxba \leftrightarrow baxab$, acting on a pair $(b_i, b_j)$ with $1 \le i < j \le 3$; $\Delta \gamma = 0$):
     | Label | Pair & Direction | Precondition | $(\Delta\alpha_0, \Delta\alpha_1, \Delta\alpha_2, \Delta\alpha_3)$ | $\Delta$ |
     |---|---|---|---|---|
     | $R_{1a}$ | $(b_1, b_2)$, $abxba \to baxab$ | $\alpha_0 \ge 1, \alpha_2 \ge 1$ | $(-1, +2, -1, 0)$ | $-\gamma_1$ |
     | $R_{1b}$ | $(b_1, b_2)$, $baxab \to abxba$ | $\alpha_1 \ge 2$ | $(+1, -2, +1, 0)$ | $+\gamma_1$ |
     | $R_{1c}$ | $(b_2, b_3)$, $abxba \to baxab$ | $\alpha_1 \ge 1, \alpha_3 \ge 1$ | $(0, -1, +2, -1)$ | $-\gamma_2$ |
     | $R_{1d}$ | $(b_2, b_3)$, $baxab \to abxba$ | $\alpha_2 \ge 2$ | $(0, +1, -2, +1)$ | $+\gamma_2$ |
     | $R_{1e}$ | $(b_1, b_3)$, $abxba \to baxab$ | $\alpha_0 \ge 1, \alpha_3 \ge 1$ | $(-1, +1, +1, -1)$ | $-(\gamma_1 + \gamma_2)$ |
     | $R_{1f}$ | $(b_1, b_3)$, $baxab \to abxba$ | $\alpha_1 \ge 1, \alpha_2 \ge 1$ | $(+1, -1, -1, +1)$ | $+(\gamma_1 + \gamma_2)$ |
   - **Rules $R_2$** ($bcxcb \leftrightarrow cbxbc$, acting on a pair $(b_i, b_j)$ with $1 \le i < j \le 3$; $\Delta \alpha = 0$):
     | Label | Pair & Direction | Precondition | $(\Delta\gamma_0, \Delta\gamma_1, \Delta\gamma_2, \Delta\gamma_3)$ | $\Delta$ |
     |---|---|---|---|---|
     | $R_{2a}$ | $(b_1, b_2)$, $bcxcb \to cbxbc$ | $\gamma_1 \ge 2$ | $(+1, -2, +1, 0)$ | $+\alpha_1$ |
     | $R_{2b}$ | $(b_1, b_2)$, $cbxbc \to bcxcb$ | $\gamma_0 \ge 1, \gamma_2 \ge 1$ | $(-1, +2, -1, 0)$ | $-\alpha_1$ |
     | $R_{2c}$ | $(b_2, b_3)$, $bcxcb \to cbxbc$ | $\gamma_2 \ge 2$ | $(0, +1, -2, +1)$ | $+\alpha_2$ |
     | $R_{2d}$ | $(b_2, b_3)$, $cbxbc \to bcxcb$ | $\gamma_1 \ge 1, \gamma_3 \ge 1$ | $(0, -1, +2, -1)$ | $-\alpha_2$ |
     | $R_{2e}$ | $(b_1, b_3)$, $bcxcb \to cbxbc$ | $\gamma_1 \ge 1, \gamma_2 \ge 1$ | $(+1, -1, -1, +1)$ | $+(\alpha_1 + \alpha_2)$ |
     | $R_{2f}$ | $(b_1, b_3)$, $cbxbc \to bcxcb$ | $\gamma_0 \ge 1, \gamma_3 \ge 1$ | $(-1, +1, +1, -1)$ | $-(\alpha_1 + \alpha_2)$ |

**Proof.**
**(1)** Any scattered occurrence of $abc$ chooses a gap $z_j$ for $a$, a later $b_r$ ($r \in \{j+1, \dots, 3\}$), and a gap $z_\ell$ after $b_r$ ($\ell \in \{r, \dots, 3\}$) for $c$. For a fixed pair $(j, \ell)$ with $0 \le j < \ell \le 3$, there are exactly $\ell - j$ choices of $b_r$ with $j < r \le \ell$. Summing $\alpha_j \gamma_\ell (\ell - j)$ over $0 \le j < \ell \le 3$ gives (1).

**(2)** Applying $ac \leftrightarrow ca$ does not cross any $b$, leaving $s(w)$ unchanged. For $abxba \to baxab$ applied to $(b_i, b_j)$ ($1 \le i < j \le 3$), the $a$ immediately before $b_i$ moves from $z_{i-1}$ to $z_i$ ($\Delta\alpha_{i-1} = -1, \Delta\alpha_i = +1$), and the $a$ immediately after $b_j$ moves from $z_j$ to $z_{j-1}$ ($\Delta\alpha_{j-1} = +1, \Delta\alpha_j = -1$); the counts $\gamma_0, \dots, \gamma_3$ are unchanged. Evaluating the resulting change $\Phi(s') - \Phi(s)$ (note that the two moved $a$'s only affect triples using $b_i$ or $b_j$, and directly substituting $\Delta\alpha$ into (1) gives $-\sum_{\ell = i}^{j-1} \gamma_\ell$):
- For $(i, j) = (1, 2)$: $\Delta = -(\gamma_1 + 2\gamma_2 + 3\gamma_3) + 2(\gamma_2 + 2\gamma_3) - \gamma_3 = -\gamma_1$.
- For $(i, j) = (2, 3)$: $\Delta = -(\gamma_2 + 2\gamma_3) + 2\gamma_3 = -\gamma_2$.
- For $(i, j) = (1, 3)$: $\Delta = -(\gamma_1 + 2\gamma_2 + 3\gamma_3) + (\gamma_2 + 2\gamma_3) + \gamma_3 = -(\gamma_1 + \gamma_2)$.
Reversing each rule negates both $\Delta\alpha$ and $\Delta$.

For $bcxcb \to cbxbc$ applied to $(b_i, b_j)$, the $c$ immediately after $b_i$ moves from $z_i$ to $z_{i-1}$ ($\Delta\gamma_{i-1} = +1, \Delta\gamma_i = -1$), and the $c$ immediately before $b_j$ moves from $z_{j-1}$ to $z_j$ ($\Delta\gamma_{j-1} = -1, \Delta\gamma_j = +1$); the counts $\alpha_0, \dots, \alpha_3$ are unchanged. Substituting $\Delta\gamma$ into (1):
- For $(i, j) = (1, 2)$: $\Delta = \alpha_0(1 - 2 + 1) + \alpha_1(+1) = +\alpha_1$.
- For $(i, j) = (2, 3)$: $\Delta = \alpha_0(0 + 2 - 4 + 3) + \alpha_1(-2 + 2) + \alpha_2(+1)$ — more carefully, $\Delta(\gamma_1 + 2\gamma_2 + 3\gamma_3) = 1 - 4 + 3 = 0$, $\Delta(\gamma_2 + 2\gamma_3) = -2 + 2 = 0$, $\Delta\gamma_3 = +1$, so $\Delta = +\alpha_2$.
- For $(i, j) = (1, 3)$: $\Delta(\gamma_1 + 2\gamma_2 + 3\gamma_3) = -1 - 2 + 3 = 0$, $\Delta(\gamma_2 + 2\gamma_3) = -1 + 2 = +1$, $\Delta\gamma_3 = +1$, so $\Delta = +\alpha_1 + \alpha_2$.
Reversing each rule negates both $\Delta\gamma$ and $\Delta$. $\blacksquare$

*(Note: in $\mathfrak{P}$, a transformation $w \Rightarrow_{\mathfrak{P}} w'$ holds iff $w$ can be rewritten to $w'$ by a sequence of direct $R$-steps with total counter change $\sum_{r=1}^d \Delta_r = 0$, i.e., $|w'|_{abc} = |w|_{abc}$ since $\mathfrak{P}$ is sound with respect to $\Psi_\Sigma$.)*

---

## 2. Invariance of $S_n$ Under Order-$\le n$ Transformations

Fix $n \ge 1$ and $M = 5n^2$, and write
$$s_0 \;:=\; (n, 0, M, 0;\; 0, 1, n, 0).$$
Observe that for any word $u \in \Sigma^*$ with $|u|_b = 3$, we have $u \in S_n$ if and only if $s(u) = s_0$ (since $\alpha_1 = \alpha_3 = \gamma_0 = \gamma_3 = 0$ and $\gamma_1 = 1$ force $u = a^n b c b z b$ with $z \in \{a,c\}^*$, $|z|_a = M$, $|z|_c = n$).

### Lemma 2 (Closure of $S_n$ Under Distance $\le n$)
Suppose $u \in S_n$ and $u \Rightarrow_{\mathfrak{P}} u'$ with $\mathrm{dist}_R(u, u') \le n$. Then $u' \in S_n$.

**Proof.** Let $u = u_0 \to_R u_1 \to_R \dotsb \to_R u_d = u'$ be a sequence of direct $R$-transformations with $d = \mathrm{dist}_R(u, u') \le n$ and $\sum_{r=1}^d \Delta_r = 0$ (since $u \Rightarrow_{\mathfrak{P}} u'$ implies $|u'|_{abc} = |u|_{abc}$). Write $s(u_r) = (\alpha_0^{(r)}, \alpha_1^{(r)}, \alpha_2^{(r)}, \alpha_3^{(r)};\, \gamma_0^{(r)}, \gamma_1^{(r)}, \gamma_2^{(r)}, \gamma_3^{(r)})$ and $\Delta\gamma_3^{(r)} := \gamma_3^{(r)} - \gamma_3^{(r-1)}$.

**Step 1 (Forcing $\gamma_3^{(d)} = 0$).** By Lemma 1(2), every direct $R$-step changes each $\alpha_j$ by at most $2$ and preserves $\gamma_0 + \gamma_1 + \gamma_2 + \gamma_3 = n + 1$. Since $s(u_0) = s_0$ and $d \le n$, for every $0 \le r \le d$ we have:
$$0 \le \alpha_1^{(r)} \le 2d \le 2n, \qquad |\alpha_2^{(r)} - M| \le 2d \le 2n, \qquad 0 \le \gamma_1^{(r)} + \gamma_2^{(r)} \le n + 1 \le 2n.$$
Checking $|\Delta_r - M \Delta\gamma_3^{(r)}|$ for every rule in Lemma 1(2) at step $r$ (using the pre-step vector $s(u_{r-1})$):
- $R_3$: $\Delta\gamma_3^{(r)} = 0$ and $|\Delta_r| = 0$.
- $R_{1a}$–$R_{1f}$: $\Delta\gamma_3^{(r)} = 0$ and $|\Delta_r| \le \gamma_1^{(r-1)} + \gamma_2^{(r-1)} \le 2n \le 4n$.
- $R_{2a}, R_{2b}$: $\Delta\gamma_3^{(r)} = 0$ and $|\Delta_r| = \alpha_1^{(r-1)} \le 2n \le 4n$.
- $R_{2c}, R_{2d}$: $\Delta\gamma_3^{(r)} = \pm 1$ and $|\Delta_r - M \Delta\gamma_3^{(r)}| = |\alpha_2^{(r-1)} - M| \le 2n \le 4n$.
- $R_{2e}, R_{2f}$: $\Delta\gamma_3^{(r)} = \pm 1$ and $|\Delta_r - M \Delta\gamma_3^{(r)}| = |\alpha_1^{(r-1)} + \alpha_2^{(r-1)} - M| \le \alpha_1^{(r-1)} + |\alpha_2^{(r-1)} - M| \le 4n$.

Summing over $r = 1, \dots, d$ and using $\sum_{r=1}^d \Delta_r = 0$ and $\gamma_3^{(0)} = 0$,
$$M \cdot \gamma_3^{(d)} \;=\; \Bigl|\sum_{r=1}^d (\Delta_r - M \Delta\gamma_3^{(r)})\Bigr| \;\le\; 4 d n \;\le\; 4 n^2 \;<\; 5 n^2 \;=\; M.$$
Since $\gamma_3^{(d)} \in \mathbb{Z}_{\ge 0}$, this forces $\gamma_3^{(d)} = 0$.

**Step 2 (Forcing $\gamma^{(d)} = (0, 1, n, 0)$).** Let $J_1 := \#R_{2a} - \#R_{2b}$, $J_2 := \#R_{2c} - \#R_{2d}$, and $J_3 := \#R_{2e} - \#R_{2f}$ be the net rule counts along $u_0 \to_R \dotsb \to_R u_d$. By Lemma 1(2) and $\gamma_0^{(0)} = \gamma_3^{(0)} = 0$, $\gamma_1^{(0)} = 1$:
$$\gamma_0^{(d)} = J_1 + J_3, \qquad \gamma_3^{(d)} = J_2 + J_3, \qquad \gamma_1^{(d)} = 1 - 2J_1 + J_2 - J_3.$$
From Step 1, $J_2 + J_3 = \gamma_3^{(d)} = 0$, so $J_2 = -J_3$ and hence
$$\gamma_1^{(d)} \;=\; 1 - 2J_1 - 2J_3 \;=\; 1 - 2\gamma_0^{(d)}.$$
Since $\gamma_0^{(d)} \ge 0$ and $\gamma_1^{(d)} \ge 0$ are integers, we must have $\gamma_0^{(d)} = 0$ and $\gamma_1^{(d)} = 1$. Since $\gamma_0^{(d)} + \gamma_1^{(d)} + \gamma_2^{(d)} + \gamma_3^{(d)} = n + 1$, it follows that $\gamma_2^{(d)} = n$, so $\gamma^{(d)} = (0, 1, n, 0)$.

**Step 3 (Forcing $\alpha^{(d)} = (n, 0, M, 0)$).** Let $K_1 := \#R_{1a} - \#R_{1b}$, $K_2 := \#R_{1d} - \#R_{1c}$, and $K_3 := \#R_{1e} - \#R_{1f}$ be the net $R_1$-rule counts along $u_0 \to_R \dotsb \to_R u_d$. Note that
$$|K_1| + |K_2| + |K_3| \;\le\; \#R_{1a} + \#R_{1b} + \#R_{1c} + \#R_{1d} + \#R_{1e} + \#R_{1f} \;\le\; d \;\le\; n. \tag{2}$$
By Lemma 1(2) and $\alpha^{(0)} = (n, 0, M, 0)$,
$$\alpha_0^{(d)} = n - K_1 - K_3, \qquad \alpha_1^{(d)} = 2K_1 + K_2 + K_3, \qquad \alpha_2^{(d)} = M - K_1 - 2K_2 + K_3, \qquad \alpha_3^{(d)} = K_2 - K_3.$$
Since $\alpha_0^{(d)} \ge 0$ and $\alpha_3^{(d)} \ge 0$, we have $K_1 + K_3 \le n$ and $K_2 - K_3 \ge 0$. Since $\gamma^{(d)} = (0, 1, n, 0) = \gamma^{(0)}$, equation (1) yields
$$0 \;=\; \Phi(s(u_d)) - \Phi(s_0) \;=\; (2n + 1)(\alpha_0^{(d)} - n) + n \alpha_1^{(d)}$$
$$=\; (2n + 1)(-K_1 - K_3) + n(2K_1 + K_2 + K_3) \;=\; n(K_2 - K_3) - (K_1 + K_3).$$
Thus $0 \le n(K_2 - K_3) = K_1 + K_3 \le n$. Since $K_2 - K_3 \in \mathbb{Z}$, we have $K_2 - K_3 \in \{0, 1\}$.
- If $K_2 - K_3 = 1$, then $K_2 = K_3 + 1$ and $K_1 + K_3 = n$, so $K_1 = n - K_3$. Adding gives $K_1 + K_2 = n + 1$, and by (2) and the triangle inequality,
  $$n \;\ge\; |K_1| + |K_2| + |K_3| \;\ge\; |K_1 + K_2| \;=\; n + 1,$$
  a contradiction.
- Therefore $K_2 - K_3 = 0$, so $K_2 = K_3$ and $K_1 = -K_3$. Substituting into $\alpha^{(d)}$ gives
  $$\alpha_0^{(d)} = n, \qquad \alpha_1^{(d)} = -2K_3 + K_3 + K_3 = 0, \qquad \alpha_2^{(d)} = M + K_3 - 2K_3 + K_3 = M, \qquad \alpha_3^{(d)} = 0.$$

Combining Steps 2 and 3, $s(u_d) = s_0$, so $u' = u_d \in S_n$. $\blacksquare$

---

## 3. Proof of Theorem 1

Fix $n \ge 1$ and $M = 5n^2$. Note $M - n - 2 = 5n^2 - n - 2 \ge 2 > 0$, so $w_n'$ is well-defined, and $s(w_n') = (0, 2n + 1, M - n - 2, 1;\, 0, 1, n, 0)$.

1. **$w_n \Rightarrow_{\mathfrak{P}} w_n'$ with $\mathrm{dist}_R(w_n, w_n') = n + 1$:**
   Starting from $w_n = a^n b c b a^{M-1} c^n a b$, apply $R_{1a}$ ($abcba \to bacab$) $n$ times to the first two $b$'s:
   $$a^n b c b a^{M-1} c^n a b \;\overset{-1}{\rightarrow}_R\; a^{n-1} b a c a b a^{M-2} c^n a b \;\overset{-1}{\rightarrow}_R\; \dotsb \;\overset{-1}{\rightarrow}_R\; b a^n c a^n b a^{M-n-1} c^n a b.$$
   Then apply $R_{1d}$ ($baxab \to abxba$) once to the last two $b$'s (valid since $M - n - 1 \ge 3 \ge 1$ and $c^n$ lies strictly between the two $a$'s):
   $$b a^n c a^n b a^{M-n-1} c^n a b \;\overset{+n}{\rightarrow}_R\; b a^n c a^{n+1} b a^{M - n - 2} c^n b a \;=\; w_n'.$$
   The total counter change is $n(-1) + n = 0$ (indeed $\Phi(s_0) = n(2n+1) = (2n+1)n = \Phi(s(w_n'))$, and all pairwise counts match: $|w_n|_a = |w_n'|_a = M + n$, $|w_n|_b = |w_n'|_b = 3$, $|w_n|_c = |w_n'|_c = n + 1$, $|w_n|_{ab} = |w_n'|_{ab} = 3n + M$, $|w_n|_{bc} = |w_n'|_{bc} = 2n + 1$, so $w_n \Rightarrow_{\mathfrak{P}} w_n'$). Thus $\mathrm{dist}_R(w_n, w_n') \le n + 1$.

   Conversely, by Lemma 1(2), every direct $R$-step increases $\alpha_1$ by at most $2$. Since $\alpha_1(w_n) = 0$ and $\alpha_1(w_n') = 2n + 1$, any $R$-derivation from $w_n$ to $w_n'$ has length $d$ satisfying $2d \ge 2n + 1$, hence $d \ge n + 1$. Therefore $\mathrm{dist}_R(w_n, w_n') = n + 1$.

2. **Irreducibility of $w_n \Rightarrow_{\mathfrak{P}} w_n'$:**
   Suppose for contradiction that there exists $w'' \notin \{w_n, w_n'\}$ with $w_n \Rightarrow_{\mathfrak{P}} w'' \Rightarrow_{\mathfrak{P}} w_n'$ and $\mathrm{dist}_R(w_n, w'') + \mathrm{dist}_R(w'', w_n') = n + 1$. Then $1 \le \mathrm{dist}_R(w_n, w'') \le n$ and $\mathrm{dist}_R(w'', w_n') \le n$. By Lemma 2, $w'' \in S_n$, so $\alpha_1(w'') = 0$. Since each direct $R$-step increases $\alpha_1$ by at most $2$, $\alpha_1(w_n') = 2n + 1 \le 2\,\mathrm{dist}_R(w'', w_n') \le 2n$, a contradiction. Thus $w_n \overset{\mathrm{irr}}{\Rightarrow}_{\mathfrak{P}} w_n'$ has exact order $n + 1$.

3. **Unexpressibility via order $\le n$:**
   Suppose $w_n = v_0 \overset{\mathrm{irr}}{\Rightarrow}_{\mathfrak{P}} v_1 \overset{\mathrm{irr}}{\Rightarrow}_{\mathfrak{P}} \dotsb \overset{\mathrm{irr}}{\Rightarrow}_{\mathfrak{P}} v_k = w_n'$ is a sequence of irreducible transformations of $\mathfrak{P}$, each of order $\mathrm{dist}_R(v_{j-1}, v_j) \le n$. Since $v_0 = w_n \in S_n$, repeated application of Lemma 2 yields $v_j \in S_n$ for every $0 \le j \le k$. In particular $w_n' = v_k \in S_n$, contradicting $\alpha_1(w_n') = 2n + 1 \neq 0$.

Since $n \ge 1$ is arbitrary, irreducible transformations of $\mathfrak{P}$ of every order $n + 1 \ge 2$ exist that cannot be expressed as a sequence of irreducible transformations of lower order. $\blacksquare$
