# Proof: Infinite Strong Kolmogorov Complexity Extraction

## 1. Question and Exact Formulations

In *Extracting the Kolmogorov Complexity of Strings and Sequences from Sources with Limited Independence* (*STACS 2009*, *LIPIcs* **3**:697–708, `doi:10.4230/LIPIcs.STACS.2009.1812`), Section 4, p. 707 (PDF p. 11), Marius Zimand states:

> "Note. It remains an open issue whether from input sequences $x$ and $y$ (even independent) one can construct a sequence $z$ that has high randomness rate conditioned by any one of the input sequences. In other words, the infinite analogue of Theorem 3.2 is open."

Throughout, $K(\cdot)$ denotes **prefix-free** Kolmogorov complexity with respect to a fixed universal prefix-free machine $U$, $K(\cdot \mid w)$ denotes conditional prefix-free complexity given string $w$, and $K^x(\cdot)$ (resp. $K^x(\cdot \mid w)$) denotes prefix-free complexity with access to infinite binary oracle $x$. For strings $u, v$, $\mathrm{dep}(u, v) := K(u) + K(v) - K(u, v)$. (We use $\log$ for $\log_2$.)

We recall the standard prefix-free identities (all additive $O(1)$ constants depend only on $U$, never on the strings or oracles):
- **(P1) Kraft's inequality:** For any oracle $x$ and string $w$, $\sum_u 2^{-K^x(u \mid w)} \le 1$. In particular, $|\{u : K^x(u \mid w) \le t\}| \le 2^t$ and $|\{u : K^x(u \mid w) < t\}| < 2^t$.
- **(P2) Self-delimiting integer coding:** Any integer $r \ge 0$ has a prefix-free binary encoding of length at most $2 \log(r + 1) + O(1)$.
- **(P3) Relativized chain rule:** For any oracle $x$ and strings $a, b$,
  $$K^x(a, b) \;\ge\; K^x(a) + K^x\bigl(b \mid a, K^x(a)\bigr) - O(1) \;\ge\; K^x(a) + K^x(b \mid a) - 2 \log(|a| + 1) - O(1),$$
  and $K^x(a, b) \le K^x(a) + K^x(b \mid a) + O(1)$.
  *(Proof of first inequality: let $m^x(a, b) := \sum_{p : U^x(p) = \langle a, b \rangle} 2^{-|p|}$ and $M^x(a) := \sum_b m^x(a, b)$. By the relativized Coding Theorem, $K^x(a) \le -\log M^x(a) + c_0$, so $M^x(a) \le 2^{-K^x(a) + c_0}$. Thus $q(b) := 2^{K^x(a) - c_0} m^x(a, b)$ is lower-semicomputable from $(a, K^x(a))$ with oracle $x$ and sums to $\le 1$; hence $K^x(b \mid a, K^x(a)) \le -\log q(b) + c_1 \le K^x(a, b) - K^x(a) + c_0 + c_1$. The second inequality uses (P2) since $K^x(a) \le |a| + 2 \log(|a| + 1) + O(1)$.)*
- **(P4) Data processing:** For any computable function $g$ and oracle $x$, $K^x(g(a) \mid b) \le K^x(a \mid b) + K(g) + O(1)$ and $K^x(a \mid g(b)) \ge K^x(a \mid b) - K(g) - O(1)$.

We resolve Zimand's open question completely across all three natural formalizations:

1. **Theorem 1 (YES — Full-oracle strong extraction):** There is a uniform truth-table reduction $f(x, y, \tau, \delta)$ such that for all rationals $\tau \in (0, 1]$ and $\delta \in (0, 1)$, there exists a rational $\alpha = \alpha(\tau, \delta) > 0$ such that for all sequences $x, y \in \{0, 1\}^\infty$ with:
   - $K(x \upharpoonright n) \ge \tau n$ and $K(y \upharpoonright n) \ge \tau n$ for all sufficiently large $n$, and
   - $K^x(y \upharpoonright n) \ge K(y \upharpoonright n) - \alpha n$ and $K^y(x \upharpoonright n) \ge K(x \upharpoonright n) - \alpha n$ for all sufficiently large $n$
   (in particular, whenever $x$ and $y$ are oracle-independent, i.e., $K^x(y \upharpoonright n) \ge K(y \upharpoonright n) - o(n)$ and $K^y(x \upharpoonright n) \ge K(x \upharpoonright n) - o(n)$, which includes all pairs $x, y$ such that $x \oplus y$ is Martin-Löf random by van Lambalgen's theorem),
   the output sequence $z = f(x, y, \tau, \delta)$ satisfies
   $$K^x(z \upharpoonright L) \;\ge\; (1 - \delta) L \qquad\text{and}\qquad K^y(z \upharpoonright L) \;\ge\; (1 - \delta) L$$
   for all sufficiently large $L$.

2. **Theorem 2 (YES — Same-scale finite-prefix conditioning under linear dependency):** For any rational $c \ge 1$, $\tau \in (0, 1]$, and $\delta \in (0, 1)$, there exists $\alpha = \alpha(\tau, \delta, c) > 0$ and a uniform truth-table reduction $f_c$ such that whenever $x, y$ have randomness rate $\ge \tau$ and $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le \alpha \max(n, m)$ for all sufficiently large $\max(n, m)$, the sequence $z = f_c(x, y, \tau, \delta)$ satisfies
   $$K(z \upharpoonright L \mid x \upharpoonright M) \;\ge\; (1 - \delta) L \qquad\text{and}\qquad K(z \upharpoonright L \mid y \upharpoonright M) \;\ge\; (1 - \delta) L$$
   for all sufficiently large $L$ and all $M \le c L$.

3. **Theorem 3 (NO — Impossibility of full-oracle conditioning under $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le O(\log \max(n, m))$):** There exist rate-$1$ sequences $x, y \in \{0, 1\}^\infty$ satisfying $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le 14 \log(\max(n, m) + 2) + O(1)$ for all $n, m \in \mathbb{N}$ such that $y \le_{tt} x$. Consequently, for **every** Turing reduction $f$ producing $z = f(x, y)$, we have $K^x(z \upharpoonright L) \le 2 \log(L + 1) + O(1)$ (randomness rate $0$ conditioned on $x$). *(Remark: even for mutually Martin-Löf random $u, v$, the naive condition $K(z \upharpoonright L \mid x \upharpoonright M) \ge (1 - \delta) L$ cannot hold for unrestricted $M$, since setting $M = 2^L + \mathrm{bin}(z \upharpoonright L)$ reveals $z \upharpoonright L$ in $|x \upharpoonright M| = M$.)*

---

## 2. Construction of the Truth-Table Reduction $f$

Fix rationals $\tau \in (0, 1]$ and $\delta \in (0, 1)$. Define the exact rational/integer parameters:
$$\varepsilon := \frac{\delta}{4}, \qquad B := \left\lceil \frac{400}{\tau \varepsilon} \right\rceil + 2, \qquad \alpha := \frac{9 \varepsilon^2 \tau}{320 B}, \qquad \gamma := \frac{4 \alpha}{\varepsilon} = \frac{9 \varepsilon \tau}{80 B}.$$
(Notice $9/20 = 0.45$, so $\alpha = \frac{0.45 \tau \varepsilon^2}{16 B}$ and $\gamma = \frac{0.45 \tau \varepsilon}{4 B}$, with $B \ge 1603$ since $\tau \le 1$ and $\varepsilon = \delta / 4 < 1/4$.)

Partition $x = x_1 x_2 \cdots$ and $y = y_1 y_2 \cdots$ into blocks of length $n_i := |x_i| = |y_i| := B^i$ for $i \ge 1$. Write $X_i := x_1 \cdots x_i$, $Y_i := y_1 \cdots y_i$, and $L_i := |X_i| = |Y_i| = \sum_{j=1}^i B^j = \frac{B(B^i - 1)}{B - 1} < \frac{B}{B - 1} n_i$. Note $|X_{i-1}| = |Y_{i-1}| = \frac{B^i - B}{B - 1} < \frac{n_i}{B - 1}$.

For each $i \ge 1$, set:
$$N_i := 2^{n_i}, \qquad m_i := \left\lfloor \frac{9 \tau n_i}{20} \right\rfloor, \qquad M_i := 2^{m_i}, \qquad S_i := 2^{\lceil 12 \tau n_i / 25 \rceil}, \qquad D_i := M_i.$$
(Here $9/20 = 0.45$ and $12/25 = 0.48$.)

Recall Zimand's Lemma 2.3 and Lemma 2.4 (*STACS 2009*, p. 702):
- **Lemma 2.3:** If $S^2 > 3 M + 3 M \ln D + 6 S D + 6 S D \ln(N / S)$, then there exists an $(S, D)$-balanced table $T : [N] \times [N] \to [M]$ (meaning that for every $A \subseteq [M]$ with $|A| = M/D$ and every $B_1, B_2 \subseteq [N]$ with $|B_1|, |B_2| \ge S$, we have $|T^{-1}(A) \cap (B_1 \times B_2)| \le 2 \frac{|A|}{M} |B_1 \times B_2|$).
- **Lemma 2.4:** If $T : [N] \times [N] \to [M]$ is $(S, M)$-balanced (with $N = 2^n, M = 2^m$), then for every $v \in \{0, 1\}^{\le m}$ and every $B_1, B_2 \subseteq [N]$ with $|B_1|, |B_2| \ge S$, the number of entries in $B_1 \times B_2$ whose color starts with prefix $v$ is at most $\frac{2}{2^{|v|}} |B_1 \times B_2|$.

Check Lemma 2.3 for $(N_i, M_i, S_i, D_i)$: since $\ln x < \log_2 x$ for $x \ge 2$, it suffices to check $S_i^2 > 3 M_i (1 + m_i) + 6 S_i M_i (1 + n_i)$. We have $S_i^2 \ge 2^{96 \tau n_i / 100}$, while $3 M_i (1 + m_i) + 6 S_i M_i (1 + n_i) \le 9 (n_i + 1) \cdot 2^{48 \tau n_i / 100 + 1 + 45 \tau n_i / 100} = 18 (n_i + 1) \cdot 2^{93 \tau n_i / 100}$. Since $2^{3 \tau n_i / 100} > 18 (n_i + 1)$ for all sufficiently large $i$, an $(S_i, M_i)$-balanced table exists for all $i \ge i_{\mathrm{tab}}(\tau, \delta)$.

Define $T_i : \{0, 1\}^{n_i} \times \{0, 1\}^{n_i} \to \{0, 1\}^{m_i}$ to be the lexicographically first $(S_i, M_i)$-balanced table if one exists (found by exhaustive search, computable uniformly from $(i, \tau, \delta)$), and the constant-zero table otherwise. Set $z_i := T_i(x_i, y_i)$ and $z := z_1 z_2 \cdots$, and write $Z_i := z_1 \cdots z_i$. Clearly $f(x, y, \tau, \delta) := z$ is a uniform **truth-table reduction** (to output bit $j$ of $z$, find the block $i$ containing position $j$, compute $T_i$ independently of the oracles, and query $x_i$ and $y_i$).

---

## 3. Proof of Theorem 1 (Full-Oracle Strong Extraction)

Assume $x, y$ satisfy $K(x \upharpoonright n), K(y \upharpoonright n) \ge \tau n$ and $K^x(y \upharpoonright n) \ge K(y \upharpoonright n) - \alpha n$, $K^y(x \upharpoonright n) \ge K(x \upharpoonright n) - \alpha n$ for all sufficiently large $n$. We prove $K^x(z \upharpoonright L) \ge (1 - \delta) L$ for all sufficiently large $L$; the bound $K^y(z \upharpoonright L) \ge (1 - \delta) L$ holds identically by symmetry.

### Lemma 1.1 (Block complexities)
*For all sufficiently large $i$:*
1. $t_2 := K(y_i \mid Y_{i-1}) \ge \frac{99}{100} \tau n_i$.
2. $K(x_i \mid Y_{i-1}) \ge \frac{99}{100} \tau n_i$.
3. $K^x(y_i \mid Y_{i-1}) \ge t_2 - 2 \alpha n_i - 2 \log(L_i + 1) - O(1)$.

*Proof.* Note $K(X_{i-1}) \le |X_{i-1}| + 2 \log(|X_{i-1}| + 1) + O(1) < \frac{n_i}{B - 1} + 2 \log n_i + O(1)$, and similarly for $K(Y_{i-1})$. Since $B \ge \frac{400}{\tau \varepsilon} + 2$, we have $\frac{1}{B - 1} < \frac{\tau \varepsilon}{400} < \frac{\tau}{400}$, and $\alpha < \frac{\tau}{1000}$.

1. By (P3), $K(Y_i) \le K(Y_{i-1}) + K(y_i \mid Y_{i-1}) + O(1)$. Since $K(Y_i) \ge \tau L_i \ge \tau n_i$,
   $$t_2 = K(y_i \mid Y_{i-1}) \;\ge\; \tau n_i - \frac{n_i}{B - 1} - 2 \log n_i - O(1) \;\ge\; \frac{99}{100} \tau n_i$$
   for all sufficiently large $i$.
2. Given $y$ as oracle and $i$, $Y_{i-1}$ is computable, so $K(x_i \mid Y_{i-1}) \ge K^y(x_i \mid Y_{i-1}) - 2 \log(i + 1) - O(1)$. Given $X_{i-1}$, $i$, oracle $y$, and a program for $x_i$ given $Y_{i-1}$, we compute $X_i = X_{i-1} x_i$, so $K^y(X_i) \le K(X_{i-1}) + K^y(x_i \mid Y_{i-1}) + 2 \log(i + 1) + O(1)$. Since $K^y(X_i) \ge K(X_i) - \alpha L_i \ge \tau n_i - 2 \alpha n_i$ (as $L_i < 2 n_i$),
   $$K(x_i \mid Y_{i-1}) \;\ge\; \tau n_i - 2 \alpha n_i - \frac{n_i}{B - 1} - 2 \log n_i - 4 \log(i + 1) - O(1) \;\ge\; \frac{99}{100} \tau n_i$$
   for all sufficiently large $i$.
3. By (P3) relativized to $x$, $K^x(Y_i) \le K^x(Y_{i-1}) + K^x(y_i \mid Y_{i-1}) + O(1) \le K(Y_{i-1}) + K^x(y_i \mid Y_{i-1}) + O(1)$. Since $K^x(Y_i) \ge K(Y_i) - \alpha L_i$,
   $$K^x(y_i \mid Y_{i-1}) \;\ge\; K(Y_i) - K(Y_{i-1}) - \alpha L_i - O(1).$$
   By (P3) without oracle, $K(Y_i) - K(Y_{i-1}) \ge K(y_i \mid Y_{i-1}) - 2 \log(L_i + 1) - O(1) = t_2 - 2 \log(L_i + 1) - O(1)$. Using $L_i < 2 n_i$ yields $K^x(y_i \mid Y_{i-1}) \ge t_2 - 2 \alpha n_i - 2 \log(L_i + 1) - O(1)$. $\square$

### Lemma 1.2 (Prefix complexity of each block $z_i$ conditioned on $x$ and $Z_{i-1}$)
*For all sufficiently large $i$ and every nonempty prefix $v$ of $z_i$,*
$$K^x(v \mid Z_{i-1}) \;\ge\; |v| - 4 \alpha n_i.$$

*Proof.* Fix $i$ large enough that $T_i$ is $(S_i, M_i)$-balanced and Lemma 1.1 holds. Let $t_2 := K(y_i \mid Y_{i-1})$ and define the finite set
$$B_2 := \{\, u \in \{0, 1\}^{n_i} : K(u \mid Y_{i-1}) \le t_2 \,\}, \qquad b_2 := |B_2|.$$
Note that $y_i \in B_2$. By (P1), $b_2 \le 2^{t_2}$. On the other hand, letting $r := \lfloor 9 \tau n_i / 10 \rfloor \le n_i$, every string $s 0^{n_i - r}$ ($s \in \{0, 1\}^r$) satisfies $K(s 0^{n_i - r} \mid Y_{i-1}) \le r + 2 \log(n_i + 1) + O(1) \le \frac{99}{100} \tau n_i \le t_2$ for large $i$, so $b_2 \ge 2^r \ge 2^{\lceil 12 \tau n_i / 25 \rceil} = S_i$.

Let $k_2 := \lfloor \log_2 |B_2| \rfloor \in \{0, \dots, n_i\}$, so that $2^{k_2} \le |B_2| < 2^{k_2 + 1}$. Call a row $q \in \{0, 1\}^{n_i}$ **bad** for $(t_2, k_2)$ if there exist $\ell \in \{1, \dots, m_i\}$ and $w \in \{0, 1\}^\ell$ such that
$$|\{\, u \in B_2 : w \text{ is a prefix of } T_i(q, u) \,\}| \;>\; \frac{2}{2^\ell} \cdot 2^{k_2 + 1}.$$
Because the threshold $\frac{4}{2^\ell} \cdot 2^{k_2}$ is fixed once $(t_2, k_2, \ell)$ are given, and the left-hand side grows monotonically as elements are enumerated into $B_2$, the set $R^{\mathrm{bad}}$ of bad rows is **computably enumerable** given only $(Y_{i-1}, i, t_2, k_2)$ (where $i, t_2, k_2$ are all $\le O(n_i)$ and thus take $O(\log n_i)$ bits via (P2)).

For each fixed $(\ell, w)$, let $R^{\mathrm{bad}}_{\ell, w}$ be the set of rows violating the inequality above. Since $2^{k_2 + 1} > |B_2|$, every $q \in R^{\mathrm{bad}}_{\ell, w}$ has strictly more than $\frac{2}{2^\ell} |B_2|$ entries in $B_2$ with prefix $w$; hence $|R^{\mathrm{bad}}_{\ell, w}| < S_i$ (otherwise $R^{\mathrm{bad}}_{\ell, w} \times B_2$ violates Lemma 2.4). Summing over all $1 \le \ell \le m_i$ and all $w \in \{0, 1\}^\ell$,
$$|R^{\mathrm{bad}}| \;\le\; \sum_{\ell=1}^{m_i} 2^\ell S_i \;<\; 2^{m_i + 1} S_i \;\le\; 2^{45 \tau n_i / 100 + 1 + 48 \tau n_i / 100 + 1} \;=\; 2^{93 \tau n_i / 100 + 2}.$$
Every $q \in R^{\mathrm{bad}}$ is specified given $(Y_{i-1}, i, t_2, k_2)$ by its rank in the enumeration of $R^{\mathrm{bad}}$ (at most $\frac{93}{100} \tau n_i + 3$ bits), giving
$$K(q \mid Y_{i-1}) \;\le\; \frac{93}{100} \tau n_i + O(\log n_i) \;<\; \frac{99}{100} \tau n_i \;\le\; K(x_i \mid Y_{i-1})$$
for all sufficiently large $i$. Therefore $x_i \notin R^{\mathrm{bad}}$, and hence for every $\ell \in \{1, \dots, m_i\}$ and $w \in \{0, 1\}^\ell$,
$$|\{\, u \in B_2 : w \preceq T_i(x_i, u) \,\}| \;\le\; \frac{2}{2^\ell} \cdot 2^{k_2 + 1} \;\le\; \frac{4}{2^\ell} \cdot 2^{t_2}$$
(since $2^{k_2} \le |B_2| \le 2^{t_2}$).

Now fix any nonempty prefix $v$ of $z_i$ with $\ell := |v| \in \{1, \dots, m_i\}$, and let $d_i := \lfloor 3 \alpha n_i \rfloor$. Suppose for contradiction that $K^x(v \mid Y_{i-1}) < \ell - d_i$. Define:
$$A := \{\, w \in \{0, 1\}^\ell : K^x(w \mid Y_{i-1}) < \ell - d_i \,\}, \qquad G := \{\, u \in B_2 : \exists w \in A,\; w \preceq T_i(x_i, u) \,\}.$$
Then $y_i \in G$ (as $y_i \in B_2$ and $v \in A$ is a prefix of $z_i = T_i(x_i, y_i)$). By (P1), $|A| < 2^{\ell - d_i}$. Since $x_i \notin R^{\mathrm{bad}}$,
$$|G| \;\le\; |A| \cdot \frac{4}{2^\ell} \cdot 2^{t_2} \;<\; 2^{t_2 - d_i + 2}.$$
Given oracle $x$, string $Y_{i-1}$, and parameters $(i, t_2, \ell, d_i)$ (all $\le O(n_i)$, hence costing $O(\log n_i)$ bits by (P2)), we can extract $x_i$ from oracle $x$, construct $T_i$, c.e.-enumerate $B_2$ and $A$, and thereby c.e.-enumerate $G$! Specifying $y_i$ by its rank in the enumeration of $G$ (as a fixed-width integer of $\max(0, t_2 - d_i + 2)$ bits) gives
$$K^x(y_i \mid Y_{i-1}) \;\le\; t_2 - d_i + O(\log n_i) \;\le\; t_2 - 3 \alpha n_i + O(\log n_i),$$
contradicting Lemma 1.1(3) ($K^x(y_i \mid Y_{i-1}) \ge t_2 - 2 \alpha n_i - 2 \log(L_i + 1) - O(1)$) for all sufficiently large $i$ (since $\alpha n_i = \Omega(B^i)$).

Therefore $K^x(v \mid Y_{i-1}) \ge |v| - 3 \alpha n_i$. Finally, since $Z_{i-1}$ is computable from $(Y_{i-1}, i)$ and oracle $x$ (by computing $T_1, \dots, T_{i-1}$ and reading $X_{i-1}$ from $x$), (P4) gives
$$K^x(v \mid Z_{i-1}) \;\ge\; K^x(v \mid Y_{i-1}) - 2 \log(i + 1) - O(1) \;\ge\; |v| - 4 \alpha n_i$$
for all sufficiently large $i$. $\square$

### Completing Theorem 1 (Induction over block prefixes)
Pick $i_0$ large enough that for all $j > i_0$: (a) Lemma 1.2 holds; (b) $\frac{9 \tau B^{j-1}}{20} \ge 2$ (so $m_{j-1} = \lfloor \frac{9 \tau B^{j-1}}{20} \rfloor \ge \frac{9 \tau B^{j-1}}{40} = \frac{9 \tau n_j}{40 B}$); and (c) the $O(j)$ additive logarithmic error terms in the three inequalities below are all strictly smaller than $\frac{\varepsilon}{2} \gamma n_j$ (and $\frac{\varepsilon}{2} m_j$, since $m_j \ge \gamma n_j$).

We prove by induction on $j \ge i_0 + 1$ that
$$K^x(Z_j) \;\ge\; (1 - 3 \varepsilon) |Z_j|. \tag{IH}$$
- **Base case ($j = i_0 + 1$):** Since $m_{i_0 + 1} \ge \gamma n_{i_0 + 1}$, Lemma 1.2 gives $K^x(z_{i_0 + 1} \mid Z_{i_0}) \ge m_{i_0 + 1} - 4 \alpha n_{i_0 + 1} = m_{i_0 + 1} - \varepsilon \gamma n_{i_0 + 1} \ge (1 - \varepsilon) m_{i_0 + 1}$. Because $z_{i_0 + 1}$ is obtained from $Z_{i_0 + 1}$ and $|z_{i_0 + 1}| = m_{i_0 + 1}$, and dropping conditioning only increases complexity ($K^x(z_{i_0 + 1}) \ge K^x(z_{i_0 + 1} \mid Z_{i_0}) - O(1)$),
  $$K^x(Z_{i_0 + 1}) \;\ge\; K^x(z_{i_0 + 1}) - 2 \log(m_{i_0 + 1} + 1) - O(1) \;\ge\; (1 - \varepsilon) m_{i_0 + 1} - 2 \log(m_{i_0 + 1} + 1) - O(1) \;\ge\; (1 - 2 \varepsilon) m_{i_0 + 1}.$$
  Meanwhile, $|Z_{i_0}| = \sum_{r=1}^{i_0} m_r \le \frac{9 \tau}{20} \sum_{r=1}^{i_0} B^r < \frac{9 \tau n_{i_0 + 1}}{20(B - 1)} \le \frac{2 m_{i_0 + 1}}{B - 1} < \frac{\varepsilon}{2} m_{i_0 + 1}$ (as $B - 1 > 4/\varepsilon$). Hence $(1 - 3\varepsilon)|Z_{i_0 + 1}| = (1 - 3\varepsilon)(|Z_{i_0}| + m_{i_0 + 1}) \le (1 - 3\varepsilon)(1 + \varepsilon/2) m_{i_0 + 1} < (1 - 2\varepsilon) m_{i_0 + 1} \le K^x(Z_{i_0 + 1})$. (Check: $(1 - 3\varepsilon)(1 + \varepsilon/2) = 1 - \frac{5}{2}\varepsilon - \frac{3}{2}\varepsilon^2 < 1 - 2\varepsilon$ for all $\varepsilon > 0$!)

- **Inductive step (prefix $w = Z_{j-1} v$ for $j > i_0 + 1$, where $v$ is a nonempty prefix of $z_j$):**
  - *Case 1 ($|v| \ge \gamma n_j$):* By Lemma 1.2, $K^x(v \mid Z_{j-1}) \ge |v| - 4 \alpha n_j = |v| - \varepsilon \gamma n_j \ge (1 - \varepsilon)|v|$. By (P3) and (IH) at $j - 1$,
    $$\begin{aligned} K^x(Z_{j-1} v) &\;\ge\; K^x(Z_{j-1}) + K^x(v \mid Z_{j-1}) - 2 \log(|Z_{j-1}| + 1) - O(1) \\ &\;\ge\; (1 - 3\varepsilon)|Z_{j-1}| + (1 - \varepsilon)|v| - O(j) \\ &\;\ge\; (1 - 3\varepsilon)|Z_{j-1}| + (1 - 2\varepsilon)|v| \;\ge\; (1 - 3\varepsilon)(|Z_{j-1}| + |v|), \end{aligned}$$
    where the third inequality uses $O(j) < \varepsilon |v|$ (since $|v| \ge \gamma n_j = \gamma B^j$ and (c)). Taking $v = z_j$ (since $m_j \ge \gamma n_j$) advances (IH) to $j$.
  - *Case 2 ($|v| < \gamma n_j$):* By choice of (b) and $\gamma$, $\gamma n_j = \frac{9 \varepsilon \tau n_j}{80 B} \le \frac{\varepsilon}{2} m_{j-1} \le \frac{\varepsilon}{2} |Z_{j-1}|$. Because $Z_{j-1}$ is computable from $(Z_{j-1} v, |v|)$, we have $K^x(Z_{j-1}) \le K^x(Z_{j-1} v) + 2 \log(|v| + 1) + O(1)$. If $K^x(Z_{j-1} v) < (1 - 4\varepsilon)(|Z_{j-1}| + |v|)$, then
    $$K^x(Z_{j-1}) \;<\; (1 - 4\varepsilon)|Z_{j-1}| + (1 - 4\varepsilon)\frac{\varepsilon}{2}|Z_{j-1}| + O(j) \;<\; (1 - 3\varepsilon)|Z_{j-1}|$$
    (since $O(j) < \frac{\varepsilon}{2} \gamma n_j \le \frac{\varepsilon^2}{4}|Z_{j-1}| < \frac{\varepsilon}{2}|Z_{j-1}|$ — in fact $(1 - 4\varepsilon)\frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon - 2\varepsilon^2 < \varepsilon$!), contradicting (IH) at $j - 1$.

Thus for every $L > |Z_{i_0 + 1}|$, writing $z \upharpoonright L = Z_{j-1} v$, both cases give $K^x(z \upharpoonright L) \ge (1 - 4\varepsilon) L = (1 - \delta) L$. This proves Theorem 1. $\square$

---

## 4. Proof of Theorem 2 (Same-Scale Prefix Conditioning under Linear Dependency)

Fix rationals $c \ge 1$, $\tau \in (0, 1]$, and $\delta \in (0, 1)$. Set $\varepsilon := \delta / 5$, $B := \lceil \frac{400}{\tau \varepsilon} \rceil + 2$, $C := c + 2$, $\alpha := \frac{9 \varepsilon^2 \tau}{320 B C}$, and $\gamma := \frac{4 C \alpha}{\varepsilon} = \frac{9 \varepsilon \tau}{80 B}$. Use the exact same block lengths $n_i = B^i$ and balanced tables $T_i$ of Section 2.

Assume $K(x \upharpoonright n), K(y \upharpoonright n) \ge \tau n$ and $\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \le \alpha \max(n, m)$ for all sufficiently large $\max(n, m)$. Given any sufficiently large $L$ and any $M \le c L$, let $i$ be the unique index with $|Z_{i-1}| < L \le |Z_i|$, and write $z \upharpoonright L = Z_{i-1} v$ where $v$ is a nonempty prefix of $z_i$ ($1 \le |v| \le m_i$). Note $L \le |Z_i| \le \frac{9 \tau B}{20(B - 1)} n_i < n_i$, so setting $M' := \max(M, L_i)$ gives $L_i \le M' \le (c + 2) n_i = C n_i$ (since $L_i < 2 n_i$ and $c \ge 1$).

Let $s := x \upharpoonright M'$, and let $s^*$ be the first shortest prefix-free program for $s$ (so $K(s^*) = K(s) + O(1)$, and $s$ is computable from $s^*$). Repeat Section 3 with $K(\cdot \mid s^*)$ in place of $K^x(\cdot)$, applying Lemma 2.1(3) and Lemma 2.2 only at the two indices $j = i - 1$ and $j = i$ (so no factor $B^{i-j}$ with $i - j \ge 2$ ever appears):
- **Lemma 2.1 (Replacing Lemma 1.1, for $j \in \{i - 1, i\}$):**
  1. $t_{2,j} := K(y_j \mid Y_{j-1}) \ge \frac{99}{100} \tau n_j$ (identical).
  2. Since $|Y_{j-1}| < L_j$, $\mathrm{dep}(X_j, Y_{j-1}) \le \alpha L_j < 2 \alpha n_j$, so by (P3): $K(X_j, Y_{j-1}) \ge K(X_j) + K(Y_{j-1}) - 2 \alpha n_j$, hence $K(X_j \mid Y_{j-1}) \ge K(X_j) - 2 \alpha n_j - 2 \log(L_j + 1) - O(1)$, giving $K(x_j \mid Y_{j-1}) \ge K(X_j \mid Y_{j-1}) - K(X_{j-1}) - O(1) \ge (\tau - \frac{1}{B-1} - 2\alpha) n_j - O(\log n_j) \ge \frac{99}{100} \tau n_j$.
  3. By (P3) (using $K(a, b) = K(a) + K(b \mid a^*) + O(1)$):
     $$K(s^*, Y_j) = K(s^*, Y_{j-1}) + K\bigl(y_j \mid (s^*, Y_{j-1})^*\bigr) + O(1) \le K(s) + K(Y_{j-1}) + K(y_j \mid s^*, Y_{j-1}) + O(1).$$
     Meanwhile, since $M' \ge L_i \ge L_j$, we have $\max(M', L_j) = M' \le C n_i$, so
     $$K(s^*, Y_j) \ge K(s, Y_j) - O(1) \ge K(s) + K(Y_j) - \alpha M' - O(1) \ge K(s) + K(Y_j) - C \alpha n_i - O(1).$$
     Subtracting cancels $K(s)$ completely and gives:
     $$K(y_j \mid s^*, Y_{j-1}) \;\ge\; K(Y_j) - K(Y_{j-1}) - C \alpha n_i - O(1) \;\ge\; t_{2,j} - C \alpha n_i - 2 \log(L_j + 1) - O(1).$$
     Note that $C \alpha n_i = C \alpha n_j$ for $j = i$ and $C \alpha n_i = C B \alpha n_{i-1}$ for $j = i - 1$.
- **Lemma 2.2 (Replacing Lemma 1.2, for $j \in \{i - 1, i\}$):** Set $\tilde{\alpha}_i := C \alpha$ and $\tilde{\alpha}_{i-1} := C B \alpha = \frac{9 \varepsilon^2 \tau}{320}$, and put $d_j := \lfloor 2 \tilde{\alpha}_j n_j \rfloor$. Note $\tilde{\alpha}_j n_j = C \alpha n_i$, and $x_j \notin R^{\mathrm{bad}}_j$ by Lemma 2.1(2) (which does not involve $s$). Since $M' \ge L_i \ge L_j$, $x_j$ is extractable from $s = U(s^*)$, and $d_j \le O(n_j)$ takes $O(\log n_j)$ bits. By the exact same $B_2, R^{\mathrm{bad}}, A, G$ argument (with $O(1)$ threshold on $i$ independent of $M'$ and $s^*$), we get
  $$K(u \mid s^*, Y_{j-1}) \;\ge\; |u| - 2 \tilde{\alpha}_j n_j \qquad\text{and}\qquad K(u \mid s^*, Z_{j-1}) \;\ge\; |u| - 3 \tilde{\alpha}_j n_j$$
  for every nonempty prefix $u$ of $z_j$ and all sufficiently large $i$.
- **Base bound at $j = i - 1$ and one-step finish at $j = i$:** No induction down to $i_0$ is needed.
  - At $j = i - 1$ with $u = z_{i-1}$: since $\varepsilon = \delta/5 < 1/5$, we have $3 \tilde{\alpha}_{i-1} = \frac{27 \varepsilon^2 \tau}{320} < \frac{9 \varepsilon \tau}{40} = \frac{\varepsilon}{2} \cdot \frac{9 \tau}{20}$, so for all sufficiently large $i$, $3 \tilde{\alpha}_{i-1} n_{i-1} \le \frac{\varepsilon}{2} m_{i-1}$. Dropping conditioning on $Z_{i-2}$ and recovering $z_{i-1}$ as the last $m_{i-1}$ bits of $Z_{i-1}$ gives
    $$K(Z_{i-1} \mid s^*) \;\ge\; K(z_{i-1} \mid s^*, Z_{i-2}) - 2 \log(m_{i-1} + 1) - O(1) \;\ge\; (1 - \varepsilon/2) m_{i-1} - O(i) \;\ge\; (1 - 2\varepsilon) m_{i-1}.$$
    Moreover, $|Z_{i-2}| < \frac{9 \tau n_{i-1}}{20(B - 1)} \le \frac{2 m_{i-1}}{B - 1} < \frac{\varepsilon}{2} m_{i-1}$ (for $\frac{9 \tau B^{i-2}}{20} \ge 2$ and $B - 1 > 4/\varepsilon$), whence
    $$K(Z_{i-1} \mid s^*) \;\ge\; (1 - 2\varepsilon) m_{i-1} \;>\; (1 - 3\varepsilon)(1 + \varepsilon/2) m_{i-1} \;>\; (1 - 3\varepsilon) |Z_{i-1}|.$$
  - At $j = i$ for $z \upharpoonright L = Z_{i-1} v$: we have $3 \tilde{\alpha}_i = 3 C \alpha < 4 C \alpha = \varepsilon \gamma$, and (P3) holds uniformly conditioned on any fixed string $s^*$ (relativizing the Coding Theorem to $s^*$, with $O(1)$ independent of $s^*$). Applying Case 1 ($|v| \ge \gamma n_i$, using Lemma 2.2 at $j = i$) and Case 2 ($|v| < \gamma n_i$, using $\gamma n_i \le \frac{\varepsilon}{2} m_{i-1} \le \frac{\varepsilon}{2} |Z_{i-1}|$) exactly as in Section 3 yields $K(z \upharpoonright L \mid s^*) \ge (1 - 4\varepsilon) L$ for all sufficiently large $i$.
- Finally, since $x \upharpoonright M$ is computable from $(s^*, M)$ (as $M \le M'$), we have $K(z \upharpoonright L \mid x \upharpoonright M) \ge K(z \upharpoonright L \mid s^*) - 2 \log(M' + 1) - O(1) \ge (1 - 4 \varepsilon) L - O(i) \ge (1 - 5 \varepsilon) L = (1 - \delta) L$ for all sufficiently large $L$ and all $M \le c L$. $\square$

*(Remark: in particular, setting $c = 1$ gives $K(z \upharpoonright L \mid x \upharpoonright L) \ge (1 - \delta) L$ and $K(z \upharpoonright L \mid y \upharpoonright L) \ge (1 - \delta) L$.)*

---

## 5. Proof of Theorem 3 (Impossibility under $O(\log \max(n, m))$ Dependency)

Let $u, v \in \{0, 1\}^\infty$ be two sequences such that $u \oplus v$ is Martin-Löf random. By van Lambalgen's theorem, $u$ is Martin-Löf random relative to $v$ (so $\exists c_1,\; \forall n,\; K^v(u \upharpoonright n) \ge n - c_1$) and $v$ is Martin-Löf random relative to $u$ (so $\exists c_2,\; \forall m,\; K^u(v \upharpoonright m) \ge m - c_2$).

First bound $\mathrm{dep}(u \upharpoonright n, v \upharpoonright m)$ for all $n, m \in \mathbb{N}$. Given $v \upharpoonright m$ and $m$ (which is $|v \upharpoonright m|$), one can compute $v \upharpoonright m$ from oracle $v$ and $m$ in $2 \log(m + 2) + O(1)$ bits; thus $K(u \upharpoonright n \mid v \upharpoonright m) \ge K^v(u \upharpoonright n) - 2 \log(m + 2) - O(1) \ge n - 2 \log(m + 2) - O(1)$. Since $K(v \upharpoonright m) \le m + 2 \log(m + 2) + O(1)$, we have $K(K(v \upharpoonright m)) \le 2 \log(m + 2) + O(1)$, and by (P3):
$$\begin{aligned} K(u \upharpoonright n, v \upharpoonright m) &\;\ge\; K(v \upharpoonright m) + K\bigl(u \upharpoonright n \mid v \upharpoonright m, K(v \upharpoonright m)\bigr) - O(1) \\ &\;\ge\; K(v \upharpoonright m) + K(u \upharpoonright n \mid v \upharpoonright m) - 2 \log(m + 2) - O(1) \\ &\;\ge\; K(v \upharpoonright m) + n - 4 \log(m + 2) - O(1). \end{aligned}$$
Since $K(u \upharpoonright n) \le n + 2 \log(n + 2) + O(1)$, this yields
$$\mathrm{dep}(u \upharpoonright n, v \upharpoonright m) \;\le\; 2 \log(n + 2) + 4 \log(m + 2) + O(1) \;\le\; 6 \log(\max(n, m) + 2) + O(1).$$

Now set $y := v$. For each integer $r \ge 1$, put $k_r := 2^r$, and define $x \in \{0, 1\}^\infty$ to agree with $u$ at every bit position except that on each interval $I_r := [2^{k_r},\; 2^{k_r} + k_r)$ (0-indexed), we overwrite $x$ with $v \upharpoonright k_r$.
- **Disjointness:** For every $r \ge 1$, $2^{k_r} + k_r = 2^{2^r} + 2^r < 2^{2^{r+1}} = 2^{k_{r+1}}$, so the intervals $I_r$ are pairwise disjoint.
- **Overwritten bit count:** For any $n \le 4$, zero positions in $[0, n)$ are overwritten (since $2^{k_1} = 4$). For any $n \ge 5$, let $R \ge 1$ be maximal with $2^{k_R} < n$, so $k_R = 2^R < \log n$. The total number of positions in $[0, n)$ belonging to $\bigcup_{r \ge 1} I_r$ is at most
  $$\sum_{r=1}^{R} k_r \;=\; \sum_{r=1}^{R} 2^r \;=\; 2^{R+1} - 2 \;<\; 2 k_R \;<\; 2 \log n.$$
- **Randomness rate $1$ and logarithmic dependency:** Given $n$ and the $< 2 \log n$ overwritten bits of $u \upharpoonright n$ (encoded using at most $2 \log n + 2 \log(2 \log n + 2) + O(1)$ bits), one recovers $u \upharpoonright n$ from $x \upharpoonright n$ (and recovers $(u \upharpoonright n, v \upharpoonright m)$ from $(x \upharpoonright n, y \upharpoonright m)$). Hence:
  - $K(x \upharpoonright n) \ge K(u \upharpoonright n) - 2 \log n - 2 \log(2 \log n + 2) - O(1) \ge n - 3 \log(n + 2) - O(1)$ (rate $1$),
  - $K(y \upharpoonright m) = K(v \upharpoonright m) \ge K^u(v \upharpoonright m) - O(1) \ge m - c_2 - O(1)$ (rate $1$),
  - $K(x \upharpoonright n) \le K(u \upharpoonright n) + 2 \log n + 2 \log(2 \log n + 2) + O(1)$ and $K(x \upharpoonright n, y \upharpoonright m) \ge K(u \upharpoonright n, v \upharpoonright m) - 2 \log n - 2 \log(2 \log n + 2) - O(1)$.
  Since $2 \log(2t + 2) \le 2t$ for all $t \ge 3$, we have $4 \log(2 \log(n + 2) + 2) \le 4 \log(n + 2) + O(1)$, giving
  $$\mathrm{dep}(x \upharpoonright n, y \upharpoonright m) \;\le\; 14 \log(\max(n, m) + 2) + O(1)$$
  for all $n, m \in \mathbb{N}$.
- **Truth-table reducibility $y \le_{tt} x$:** To compute bit $j$ of $y$, pick the smallest $r \ge 1$ with $k_r = 2^r > j$, and output bit $2^{k_r} + j$ of $x$.
- **Collapse of conditional complexity:** For any Turing reduction $f$ computing $z = f(x, y)$, composing $f$ with the truth-table reduction $y \le_{tt} x$ gives a fixed Turing machine computing $z$ from oracle $x$ alone. Hence for every $L \in \mathbb{N}$,
  $$K^x(z \upharpoonright L) \;\le\; K(L) + O(1) \;\le\; 2 \log(L + 1) + O(1),$$
  so $z$ has randomness rate $0$ conditioned on $x$. $\square$
