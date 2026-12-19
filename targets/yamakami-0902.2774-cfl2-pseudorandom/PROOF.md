# Non-Existence of $\mathrm{CFL}/n$-Pseudorandom Languages in $\mathrm{CFL}(2)$, $\mathrm{CFL}(k)/n$-Pseudorandom Languages in $\mathrm{CFL}(k+1)$, and Refutation of `IP_3` / `CFL(2)/n` Pseudorandomness (`arXiv:0902.2774v4`)

## Summary of Results

All definitions follow Tomoyuki Yamakami, *"Pseudorandom Generators Against Advised Context-Free Languages"*, `arXiv:0902.2774v4` (`PRG-CFL-posting-ver4-2015.tex`, Aug 24, 2015; published in *Theoretical Computer Science* **613**:1–27, Feb 2016, `doi:10.1016/j.tcs.2015.10.026`).

We establish the following exact, unconditional results:

1. **Theorem 1 (General Conjunctive-Closure Obstruction).** Let $\Sigma$ be any finite alphabet with $|\Sigma| \ge 2$, and let $\mathcal{C}$ be any family of languages over $\Sigma$ with $\Sigma^* \in \mathcal{C}$. Let $\mathcal{C}(2) := \{L_1 \cap L_2 \mid L_1, L_2 \in \mathcal{C}\}$. Then **no** language $L \in \mathcal{C}(2)$ is $\mathcal{C}$-pseudorandom. More quantitatively, for every $L = L_1 \cap L_2 \in \mathcal{C}(2)$ and **every** $n \in \mathbb{N}$,
   $$\max\bigl(\ell_{\Sigma^*}(n),\, \ell_{L_1}(n),\, \ell_{L_2}(n)\bigr) \ge \frac{1}{6},$$
   where $\ell_A(n) := \left|\frac{|(L \triangle A) \cap \Sigma^n|}{|\Sigma^n|} - \frac{1}{2}\right|$. The constant $\frac{1}{6}$ is sharp. Likewise, in the equivalent formulation of `Lemma \ref{dense-dense-lemma}`,
   $$\max\bigl(\ell''_{\Sigma^*}(n),\, \ell''_{L_1}(n),\, \ell''_{L_2}(n)\bigr) \ge \frac{1}{7}$$
   for every $n \in \mathbb{N}$, where $\ell''_A(n) := \frac{\bigl||L \cap A \cap \Sigma^n| - |\overline{L} \cap A \cap \Sigma^n|\bigr|}{|\Sigma^n|}$. The constant $\frac{1}{7}$ is sharp.

2. **Corollary 2 (Exact Negative Settlement of Open Questions 1 & 5, and Refutation of Theorem `\ref{CFL(2)-random-CFL/n}`).** Over every finite alphabet $\Sigma$ with $|\Sigma| \ge 2$ and for every integer $k \ge 1$:
   - No language in $\mathrm{CFL}(k+1)$ is $\mathrm{CFL}(k)$-pseudorandom (and hence none is $\mathrm{CFL}(k)/n$-pseudorandom).
   - No language in $\mathrm{CFL}(k+1)/n$ is $\mathrm{CFL}(k)/n$-pseudorandom.
   - In particular, **Open Question 1** (`L1986`) is answered **NO** (no $\mathrm{CFL}/n$-pseudorandom language exists in $\mathrm{CFL}(2)$ — not even a $\mathrm{CFL}$-pseudorandom one), **Open Question 5** (`L2007`) is answered **NO** for all $k \ge 2$ (no $\mathrm{CFL}(k)/n$-pseudorandom language exists in $\mathrm{CFL}(k+1)$ — not even a $\mathrm{CFL}(k)$-pseudorandom one), and **Theorem `\ref{CFL(2)-random-CFL/n}`** (`L1017–1019`, claiming $\mathrm{L} \cap \mathrm{CFL}(2)/n$ is $\mathrm{CFL}/n$-pseudorandom) is **FALSE**.

3. **Theorem 3 (Explicit Refutation of Proposition `\ref{IP-pseudorandom}` and of Yamakami's Explicit Generator $G$).** Let $\Sigma = \{0, 1\}$, and let $L_1 := A_0 \cup B_0$ and $L_1^+ := ((A_0 \cup B_0) \cap \Sigma^{\ge 8})\Sigma^2$, where $A_0, B_0$ are defined verbatim as in `Proposition \ref{IP-dtime}` (`L982–984`). We exhibit explicit real-time 1-way NPDAs with length-preserving advice proving $L_1, L_1^+ \in \mathrm{CFL}/n$. Then:
   - For every integer $n \ge 2$ and every $d \in \{0, 1, 2, 3\}$ (so every length $m = 4n + d \ge 8$),
     $$\frac{|(IP_3 \triangle L_1) \cap \Sigma^{4n+d}|}{2^{4n+d}} = \frac{(2^n + 1)^2}{2^{2n+2}}, \qquad \ell_{L_1}(4n+d) = \frac{2^{2n} - 2^{n+1} - 1}{2^{2n+2}} \ge \frac{7}{64},$$
     converging to $\frac{1}{4}$ as $m \to \infty$. Thus $IP_3$ is **not** $\mathrm{CFL}/n$-pseudorandom (**refuting Proposition `\ref{IP-pseudorandom}`**).
   - For every integer $n \ge 2$ and every $d \in \{0, 1, 2, 3\}$ (so every seed length $m = 4n + d + 1 \ge 9$), Yamakami's explicit generator $G : \Sigma^* \to \Sigma^*$ (`L754–785`) satisfies $\Pr_{x \in \Sigma^m}[\chi_{L_1^+}(G(x)) = 1] = 1$ while
     $$\Pr_{y \in \Sigma^{m+1}}[\chi_{L_1^+}(y) = 1] = 1 - \frac{(2^n - 1)^2}{2^{2n+2}},$$
     so $L_1^+ \in \mathrm{CFL}/n$ distinguishes $G$ from uniform with advantage
     $$\bigl|\Pr_{x \in \Sigma^m}[\chi_{L_1^+}(G(x)) = 1] - \Pr_{y \in \Sigma^{m+1}}[\chi_{L_1^+}(y) = 1]\bigr| = \frac{(2^n - 1)^2}{2^{2n+2}} \ge \frac{9}{64},$$
     converging to $\frac{1}{4}$ as $m \to \infty$. Thus Yamakami's explicit $G$ is **not** a pseudorandom generator against $\mathrm{CFL}/n$.

*(Scope remark: We do **not** claim to refute the purely existential statement of Theorem `\ref{generator-CFL}` — whether some almost 1-1 PRG against $\mathrm{CFL}/n$ exists in $\mathrm{FL} \cap \mathrm{CFLMV}^{(2)}/n$ — because the range of a function in $\mathrm{CFLMV}^{(2)}/n$ need not lie in $\mathrm{CFL}(2)/n$. We also note that Corollary `\ref{CFL(2)-vs-CFL/n}` itself, $\mathrm{CFL}(2) \nsubseteq \mathrm{CFL}/n$, remains true by independent proofs such as Suzuki `arXiv:1502.00367`, though Yamakami's proof of it via Theorem `\ref{CFL(2)-random-CFL/n}` fails.)*

---

## Section 1. Proof of Theorem 1

Fix a finite alphabet $\Sigma$ with $|\Sigma| \ge 2$, a family $\mathcal{C}$ of languages over $\Sigma$ containing $\Sigma^*$, and an arbitrary language $L \in \mathcal{C}(2)$. By definition of $\mathcal{C}(2)$, there exist $L_1, L_2 \in \mathcal{C}$ (over $\Sigma$) such that $L = L_1 \cap L_2$.

Fix any $n \in \mathbb{N}$ and put $N := |\Sigma^n| \ge 1$. Write
$$p := \frac{|L \cap \Sigma^n|}{N}, \qquad p_1 := \frac{|L_1 \cap \Sigma^n|}{N}, \qquad p_2 := \frac{|L_2 \cap \Sigma^n|}{N}.$$
Since $L = L_1 \cap L_2$, we have $L \subseteq L_1 \subseteq \Sigma^*$ and $L \subseteq L_2 \subseteq \Sigma^*$. Therefore:
- $L \triangle \Sigma^* = \Sigma^* \setminus L$, so
  $$d_0 := \frac{|(L \triangle \Sigma^*) \cap \Sigma^n|}{N} = 1 - p.$$
- $L \triangle L_1 = L_1 \setminus L$, so
  $$d_1 := \frac{|(L \triangle L_1) \cap \Sigma^n|}{N} = p_1 - p.$$
- $L \triangle L_2 = L_2 \setminus L$, so
  $$d_2 := \frac{|(L \triangle L_2) \cap \Sigma^n|}{N} = p_2 - p.$$

By inclusion–exclusion on $L_1 \cap \Sigma^n$ and $L_2 \cap \Sigma^n$ (using $(L_1 \cap L_2) \cap \Sigma^n = L \cap \Sigma^n$),
$$p_1 + p_2 - p = \frac{|L_1 \cap \Sigma^n| + |L_2 \cap \Sigma^n| - |L \cap \Sigma^n|}{N} = \frac{|(L_1 \cup L_2) \cap \Sigma^n|}{N} \le \frac{|\Sigma^n|}{N} = 1.$$
Hence
$$d_1 + d_2 - d_0 = (p_1 - p) + (p_2 - p) - (1 - p) = (p_1 + p_2 - p) - 1 \le 0.$$

Now let $\ell_0(n) := |d_0 - \frac{1}{2}| = \ell_{\Sigma^*}(n)$, $\ell_1(n) := |d_1 - \frac{1}{2}| = \ell_{L_1}(n)$, and $\ell_2(n) := |d_2 - \frac{1}{2}| = \ell_{L_2}(n)$. Then
$$\frac{1}{2} \le \frac{1}{2} - (d_1 + d_2 - d_0) = \left(d_0 - \frac{1}{2}\right) + \left(\frac{1}{2} - d_1\right) + \left(\frac{1}{2} - d_2\right) \le \ell_0(n) + \ell_1(n) + \ell_2(n).$$
Consequently,
$$\max\bigl(\ell_{\Sigma^*}(n),\, \ell_{L_1}(n),\, \ell_{L_2}(n)\bigr) \ge \frac{1}{6} \qquad \text{for every } n \in \mathbb{N}.$$

To conclude that $L$ is not $\mathcal{C}$-pseudorandom: suppose for contradiction that $\ell_{\Sigma^*}, \ell_{L_1}, \ell_{L_2}$ are all negligible. Since $\Sigma^*, L_1, L_2 \in \mathcal{C}$, applying the definition of negligibility (`L612`) with the positive integer-coefficient constant polynomial $P(n) \equiv 7$ yields positive integers $n_0, n_1, n_2 \in \mathbb{N}^+$ such that $\ell_{\Sigma^*}(n) \le \frac{1}{7}$ for all $n \ge n_0$, $\ell_{L_1}(n) \le \frac{1}{7}$ for all $n \ge n_1$, and $\ell_{L_2}(n) \le \frac{1}{7}$ for all $n \ge n_2$. Taking $n := \max(n_0, n_1, n_2)$ gives
$$\frac{1}{2} \le \ell_{\Sigma^*}(n) + \ell_{L_1}(n) + \ell_{L_2}(n) \le \frac{3}{7} < \frac{1}{2},$$
a contradiction.

*Sharpness of $\frac{1}{6}$:* Partition a set of size $N$ divisible by $3$ into three equal subsets $X, Y, Z$ of size $N/3$, and set $L_1 = X \cup Y$, $L_2 = Y \cup Z$, $L = L_1 \cap L_2 = Y$. Then $p = \frac{1}{3}$ and $p_1 = p_2 = \frac{2}{3}$, giving $d_0 = \frac{2}{3}$ and $d_1 = d_2 = \frac{1}{3}$, so $\ell_0 = \ell_1 = \ell_2 = \frac{1}{6}$.

*Bound in the `dense-dense` formulation (`Lemma \ref{dense-dense-lemma}`):* Define signed discrepancies
$$\delta_0 := \frac{|L \cap \Sigma^n| - |\overline{L} \cap \Sigma^n|}{N} = 2p - 1, \qquad \delta_i := \frac{|L \cap L_i \cap \Sigma^n| - |\overline{L} \cap L_i \cap \Sigma^n|}{N} = 2p - p_i \quad (i = 1, 2),$$
so that $\ell''_{\Sigma^*}(n) = |\delta_0|$ and $\ell''_{L_i}(n) = |\delta_i|$ ($i = 1, 2$). Using $p_1 + p_2 - p \le 1$ again,
$$\delta_1 + \delta_2 - \frac{3}{2}\delta_0 = (2p - p_1) + (2p - p_2) - \frac{3}{2}(2p - 1) = \frac{3}{2} - (p_1 + p_2 - p) \ge \frac{1}{2}.$$
Hence
$$\frac{1}{2} \le |\delta_1| + |\delta_2| + \frac{3}{2}|\delta_0| \le \frac{7}{2}\max\bigl(|\delta_0|, |\delta_1|, |\delta_2|\bigr),$$
giving $\max\bigl(\ell''_{\Sigma^*}(n), \ell''_{L_1}(n), \ell''_{L_2}(n)\bigr) \ge \frac{1}{7}$ for every $n \in \mathbb{N}$ (sharp at $p = \frac{3}{7}$, $p_1 = p_2 = \frac{5}{7}$, where $\delta_0 = -\frac{1}{7}$ and $\delta_1 = \delta_2 = \frac{1}{7}$ and $p_1 + p_2 - p = 1$). Applying negligibility with $P(n) \equiv 8$ yields a direct contradiction $\frac{1}{2} \le \frac{7}{2} \cdot \frac{1}{8} = \frac{7}{16} < \frac{1}{2}$. $\square$

*(Remark: Even if $L$ is only assumed to have $\ell_{\Sigma^*}(n) \to 0$, i.e., $p = \frac{1}{2} + o(1)$, the inequality $(p_1 - p) + (p_2 - p) \le 1 - p = \frac{1}{2} + o(1)$ immediately forces $\min(d_1, d_2) \le \frac{1}{4} + o(1)$, hence $\max(\ell_{L_1}(n), \ell_{L_2}(n)) \ge \frac{1}{4} - o(1)$.)*

---

## Section 2. Proof of Corollary 2

Let $\Sigma$ be any finite alphabet with $|\Sigma| \ge 2$, and let $k \ge 1$ be any integer.

1. **Inclusion $\mathrm{CFL}(k+1) \subseteq (\mathrm{CFL}(k))(2)$:** Every $L \in \mathrm{CFL}(k+1)$ over $\Sigma$ has the form $L = S_1 \cap S_2 \cap \cdots \cap S_{k+1}$ with $S_1, \dots, S_{k+1} \in \mathrm{CFL}$ over $\Sigma$. (If any $S_j$ were defined over a larger alphabet $\Sigma' \supset \Sigma$, replacing $S_j$ by $S_j \cap \Sigma^* \in \mathrm{CFL}$ leaves $L$ unchanged since $\mathrm{CFL}$ is closed under intersection with the regular language $\Sigma^*$.) Set
   $$L_1 := S_1 = S_1 \cap \underbrace{\Sigma^* \cap \cdots \cap \Sigma^*}_{k-1} \in \mathrm{CFL}(k), \qquad L_2 := S_2 \cap \cdots \cap S_{k+1} \in \mathrm{CFL}(k).$$
   Also $\Sigma^* = \Sigma^* \cap \cdots \cap \Sigma^* \in \mathrm{CFL}(k)$. Since $L = L_1 \cap L_2 \in (\mathrm{CFL}(k))(2)$, Theorem 1 shows that $L$ is not $\mathrm{CFL}(k)$-pseudorandom (and since $\mathrm{CFL}(k) \subseteq \mathrm{CFL}(k)/n$ via constant advice $h(n) = 0^n$ over $\Gamma = \{0\}$, $L$ is not $\mathrm{CFL}(k)/n$-pseudorandom either).

2. **Inclusion $\mathrm{CFL}(k+1)/n \subseteq (\mathrm{CFL}(k)/n)(2)$:** Every $L \in \mathrm{CFL}(k+1)/n$ over $\Sigma$ has the form
   $$L = \left\{x \in \Sigma^* \;\middle|\; \binom{x}{h(|x|)} \in S_1 \cap S_2 \cap \cdots \cap S_{k+1}\right\}$$
   for some finite advice alphabet $\Gamma$, length-preserving function $h : \mathbb{N} \to \Gamma^*$, and context-free languages $S_1, \dots, S_{k+1} \subseteq (\Sigma_\Gamma)^*$. Setting
   $$L_1 := \left\{x \in \Sigma^* \;\middle|\; \binom{x}{h(|x|)} \in S_1\right\}, \qquad L_2 := \left\{x \in \Sigma^* \;\middle|\; \binom{x}{h(|x|)} \in S_2 \cap \cdots \cap S_{k+1}\right\},$$
   we have $L_1 \in \mathrm{CFL}/n \subseteq \mathrm{CFL}(k)/n$, $L_2 \in \mathrm{CFL}(k)/n$, $\Sigma^* \in \mathrm{CFL}/n \subseteq \mathrm{CFL}(k)/n$, and $L = L_1 \cap L_2 \in (\mathrm{CFL}(k)/n)(2)$. By Theorem 1, $L$ is not $\mathrm{CFL}(k)/n$-pseudorandom.

Setting $k = 1$ answers Open Question 1 **NO** and refutes Theorem `\ref{CFL(2)-random-CFL/n}` (since $\mathrm{L} \cap \mathrm{CFL}(2)/n \subseteq \mathrm{CFL}(2)/n$). Setting any $k \ge 2$ answers Open Question 5 **NO**. $\square$

---

## Section 3. Explicit Refutation of Proposition `\ref{IP-pseudorandom}` and Explicit Generator $G$

Fix $\Sigma = \{0, 1\}$. Recall from `L743` and `L982–984`:
- $IP_3 = \{axyz \mid a \in \Sigma^{\le 3},\; x, y, z \in \Sigma^+,\; |x| = |z|,\; |y| = 2|x|,\; (xz) \odot y^R \equiv 1 \pmod 2\}$,
- $A_b = \{axyz \mid a \in \Sigma^{\le 3},\; y_1, y_2, z \in \Sigma^{|x|},\; |x| \ge 1,\; y = y_1 y_2,\; x \odot y_2^R \equiv b \pmod 2\}$ ($b \in \{0, 1\}$),
- $B_b = \{axyz \mid a \in \Sigma^{\le 3},\; y_1, y_2, z \in \Sigma^{|x|},\; |x| \ge 1,\; y = y_1 y_2,\; z \odot y_1^R \equiv b \pmod 2\}$ ($b \in \{0, 1\}$),
- $L_1 := A_0 \cup B_0$ and $L_1^+ := ((A_0 \cup B_0) \cap \Sigma^{\ge 8})\Sigma^2$.

### 3.1. Explicit Membership $L_1, L_1^+ \in \mathrm{CFL}/n$

Define the advice alphabet $\Theta = \{0, 1, 2, 3, 4\}$ and length-preserving advice function $h : \mathbb{N} \to \Theta^*$ by
$$h(m) := \begin{cases} 2^m & \text{if } 0 \le m \le 3, \\ 2^d 0^n 1^n 3^n 4^n & \text{if } m = 4n + d \text{ with } n \ge 1,\; d \in \{0, 1, 2, 3\}. \end{cases}$$
Clearly $|h(m)| = m$ for all $m \in \mathbb{N}$. We construct a real-time 1-way NPDA $M$ over $\Sigma_\Theta$ (with input endmarkers $\cent, \dollar$, stack alphabet $\{Z_0, 0, 1\}$, initial bottom marker $Z_0$, moving the input head strictly right on every step, and terminating in exactly $m + 2$ steps on every length-$m$ input):

- On $\cent$ (with stack $Z_0$): nondeterministically enter either `(A, 0)` or `(B, 0)` keeping $Z_0$.
- **Branch A** (accepts iff track-2 word is $2^d 0^n 1^n 3^n 4^n$ with $n \ge 1, d \in \{0,1,2,3\}$ and $x \odot y_2^R \equiv 0 \pmod 2$):
  - `(A, 0)` on $\binom{\sigma}{2}$: stay in `(A, 0)`, keep $Z_0$.
  - `(A, 0)` or `(A, 1)` on $\binom{\sigma}{0}$: enter `(A, 1)`, push $\sigma$ onto stack. (Reading $x = x_1 \cdots x_n$ pushes $x_1$, then $x_2$, ..., then $x_n$, leaving $x_n$ on top.)
  - `(A, 1)` or `(A, 2)` on $\binom{\sigma}{1}$: enter `(A, 2)`, keep stack unchanged.
  - `(A, 2)` on $\binom{\sigma}{3}$ (initialize parity $p = 0$), or `(A, 3, p)` on $\binom{\sigma}{3}$: pop top bit $\tau \in \{0, 1\}$ (reject if top is $Z_0$), set $p' := p \oplus (\tau \cdot \sigma)$, enter `(A, 3, p')`. (Reading $y_2 = y_{2,1} \cdots y_{2,n}$ pops $x_n, \dots, x_1$ and accumulates $\sum_{r=1}^n x_{n+1-r} y_{2,r} \equiv x \odot y_2^R \pmod 2$.)
  - `(A, 3, p)` or `(A, 4, p)` on $\binom{\sigma}{4}$: verify top of stack is $Z_0$ (reject otherwise), keep $Z_0$, enter `(A, 4, p)`.
  - `(A, 4, 0)` on $\dollar$ with top of stack $Z_0$: accept.
- **Branch B** (accepts iff track-2 word is $2^d 0^n 1^n 3^n 4^n$ with $n \ge 1, d \in \{0,1,2,3\}$ and $z \odot y_1^R \equiv 0 \pmod 2$):
  - `(B, 0)` on $\binom{\sigma}{2}$: stay in `(B, 0)`, keep $Z_0$.
  - `(B, 0)` or `(B, 1)` on $\binom{\sigma}{0}$: enter `(B, 1)`, keep $Z_0$.
  - `(B, 1)` or `(B, 2)` on $\binom{\sigma}{1}$: enter `(B, 2)`, push $\sigma$ onto stack. (Leaves $y_{1,n}$ on top.)
  - `(B, 2)` or `(B, 3)` on $\binom{\sigma}{3}$: enter `(B, 3)`, keep stack unchanged.
  - `(B, 3)` on $\binom{\sigma}{4}$ (initialize $p = 0$), or `(B, 4, p)` on $\binom{\sigma}{4}$: pop top bit $\tau \in \{0, 1\}$, set $p' := p \oplus (\tau \cdot \sigma)$, enter `(B, 4, p')`. (Computes $y_1^R \odot z \equiv z \odot y_1^R \pmod 2$.)
  - `(B, 4, 0)` on $\dollar$ with top of stack $Z_0$: accept.
- All unspecified transitions enter a rejecting sink state `q_rej` that leaves the stack unchanged (preserving $Z_0$ and bounded stack height), consumes the remaining input until $\dollar$, and halts rejecting.

For $m \le 3$, $h(m) = 2^m$ contains no `4`, so $M$ rejects all strings in $\Sigma^{\le 3}$, matching $L_1 \cap \Sigma^{\le 3} = \emptyset$. For $m = 4n + d$ ($n \ge 1$, $d \in \{0, 1, 2, 3\}$), every input $w \in \Sigma^m$ decomposes uniquely as $w = a x y_1 y_2 z$ with $|a| = d$ and $|x| = |y_1| = |y_2| = |z| = n$. Branch A accepts $\binom{w}{h(m)}$ iff $x \odot y_2^R \equiv 0 \pmod 2$ (i.e., $w \in A_0$), and Branch B accepts $\binom{w}{h(m)}$ iff $z \odot y_1^R \equiv 0 \pmod 2$ (i.e., $w \in B_0$). Hence $M$ accepts $\binom{w}{h(|w|)}$ iff $w \in L_1$, proving $L_1 \in \mathrm{CFL}/n$.

For $L_1^+$, use $\Theta^+ = \{0, 1, 2, 3, 4, 5\}$ and length-preserving advice
$$h^+(m) := \begin{cases} 2^m & \text{if } 0 \le m \le 9, \\ 2^d 0^n 1^n 3^n 4^n 5^2 & \text{if } m = 4n + d + 2 \text{ with } n \ge 2,\; d \in \{0, 1, 2, 3\}. \end{cases}$$
Modify $M$ to $M^+$ by replacing acceptance in `(X, 4, 0)` on $\dollar$ ($X \in \{A, B\}$) with two steps reading $\binom{\sigma}{5}$ (verifying top of stack is $Z_0$ and keeping $Z_0$): `(X, 4, p) -> (X, 5, p) -> (X, 6, p)`, accepting on $\dollar$ iff in `(X, 6, 0)` with top of stack $Z_0$. Then $M^+$ accepts $\binom{w}{h^+(|w|)}$ iff $w \in L_1^+$, proving $L_1^+ \in \mathrm{CFL}/n$. (Notice $M$ and $M^+$ are even strictly real-time and make only a single binary nondeterministic choice at $\cent$.)

### 3.2. Exact Cardinalities and Non-Negligible Bias

For any integer $n \ge 1$ and any pair $(u, v) \in \{0, 1\}^n \times \{0, 1\}^n$:
- If $u = 0^n$ ($1$ choice), then $u \odot v^R \equiv 0 \pmod 2$ for all $2^n$ choices of $v$.
- If $u \ne 0^n$ ($2^n - 1$ choices), the map $v \mapsto u \odot v^R \bmod 2$ is a surjective $\mathbb{F}_2$-linear functional, so it equals $0$ for $2^{n-1}$ choices of $v$ and $1$ for $2^{n-1}$ choices of $v$.

Therefore,
$$|\{(u, v) \in \{0, 1\}^n \times \{0, 1\}^n : u \odot v^R \equiv 0 \pmod 2\}| = 2^n + (2^n - 1) 2^{n-1} = 2^{n-1}(2^n + 1),$$
$$|\{(u, v) \in \{0, 1\}^n \times \{0, 1\}^n : u \odot v^R \equiv 1 \pmod 2\}| = (2^n - 1) 2^{n-1} = 2^{n-1}(2^n - 1).$$

For $w = a x y_1 y_2 z \in \{0, 1\}^{4n+d}$ ($n \ge 1$, $d \in \{0, 1, 2, 3\}$), the prefix $a \in \{0,1\}^d$, the pair $(x, y_2)$, and the pair $(z, y_1)$ occupy pairwise disjoint coordinates and are therefore independent. Since $(xz) \odot y^R = x \odot y_2^R + z \odot y_1^R$ (`L989`), we have on $\Sigma^{4n+d}$:
- $IP_3 = (A_0 \cap B_1) \cup (A_1 \cap B_0) \subseteq A_0 \cup B_0 = L_1$,
- $L_1 \triangle IP_3 = L_1 \setminus IP_3 = A_0 \cap B_0$,
- $\overline{L_1} = A_1 \cap B_1$.

Hence, for all $n \ge 1$ and $d \in \{0, 1, 2, 3\}$:
$$|A_0 \cap B_0 \cap \Sigma^{4n+d}| = 2^d \cdot 2^{2n-2}(2^n + 1)^2 = 2^{2n+d-2}(2^n + 1)^2,$$
$$|A_1 \cap B_1 \cap \Sigma^{4n+d}| = 2^d \cdot 2^{2n-2}(2^n - 1)^2 = 2^{2n+d-2}(2^n - 1)^2,$$
$$|IP_3 \cap \Sigma^{4n+d}| = 2^{2n+d-1}(2^{2n} - 1), \qquad |L_1 \cap \Sigma^{4n+d}| = 2^{4n+d} - 2^{2n+d-2}(2^n - 1)^2.$$

Dividing by $|\Sigma^{4n+d}| = 2^{4n+d}$:
1. **Refutation of `IP_3` pseudorandomness (`Proposition \ref{IP-pseudorandom}`):**
   $$\frac{dense(IP_3 \triangle L_1)(4n+d)}{2^{4n+d}} = \frac{(2^n + 1)^2}{2^{2n+2}}.$$
   For all $n \ge 2$, $(2^n + 1)^2 = 2^{2n} + 2^{n+1} + 1 < 2^{2n+1}$ (since $2^{n+1} + 1 < 2^{2n}$ for $n \ge 2$), so
   $$\ell_{L_1}(4n+d) = \left|\frac{(2^n + 1)^2}{2^{2n+2}} - \frac{1}{2}\right| = \frac{2^{2n} - 2^{n+1} - 1}{2^{2n+2}} = \frac{1}{4} - \frac{1}{2^{n+1}} - \frac{1}{2^{2n+2}}.$$
   This sequence is strictly increasing in $n$: at $n = 2$ it equals $\frac{16 - 8 - 1}{64} = \frac{7}{64}$, so $\ell_{L_1}(m) \ge \frac{7}{64}$ for **every** $m \ge 8$, and $\lim_{m \to \infty} \ell_{L_1}(m) = \frac{1}{4}$. Thus $\ell_{L_1}$ is not negligible (fails $P(m) \equiv 10$ for all $m \ge 8$), so $IP_3$ is not $\mathrm{CFL}/n$-pseudorandom.
   *(In the `dense-dense` formulation, $\ell''_{L_1}(4n+d) = \frac{||IP_3 \cap \Sigma^{4n+d}| - |A_0 \cap B_0 \cap \Sigma^{4n+d}||}{2^{4n+d}} = \frac{2^{2n} - 2^{n+1} - 3}{2^{2n+2}} \ge \frac{5}{64}$ for all $n \ge 2$, converging to $\frac{1}{4}$.)*

2. **Refutation of Yamakami's explicit generator $G$ (`L754–785`):**
   We verify directly from the definition of $G$ (`L755–784`) that for every seed length $m = 4n + d + 1 \ge 9$ ($n \ge 2$, $d \in \{0, 1, 2, 3\}$) and every $w = a x b y z e \in \Sigma^m$ (with $|a|=d$, $|x|=n$, $|b|=1$, $|y|=2n-1$, $|z|=n-1$, $|e|=2$), $G(w) \in IP^+ \cap \Sigma^{m+1}$ (indeed, writing $G(w) = a x' y' z' \hat{e}$ with $|x'| = |z'| = n$, $|y'| = 2n$, $|\hat{e}| = 2$):
   - Case 1 ($(xz)\odot y^R \equiv 1$): $x'=x, y'=by, z'=z\overline{b}$; then $(x'z')\odot (y')^R = (xz)\odot y^R + \overline{b}\cdot b \equiv 1 + 0 = 1$.
   - Case 2 ($b=1$, $(xz)\odot y^R \equiv 0$): $x'=x, y'=1y, z'=z1$; then $(x'z')\odot (y')^R = 0 + 1\cdot 1 = 1$.
   - Case 3a ($b=0$, $(xz)\odot y^R \equiv 0$, min $i\in[1,n-1]$ with $y_i=1$): $x'=x, y'=0y, z'=\tilde{z}_{[n-i]}0$. Since $(xz)_{2n-i} = z_{n-i}$ is paired with $(y^R)_{2n-i} = y_i = 1$ and the appended $0$s contribute $0 \cdot 0 = 0$, flipping $z_{n-i}$ changes parity $0 \mapsto 1$.
   - Case 3b ($b=0$, $(xz)\odot y^R \equiv 0$, min $i\in[n,2n-1]$ with $y_i=1$): $x'=\tilde{x}_{[2n-i]}, y'=0y, z'=z0$. Since $(xz)_{2n-i} = x_{2n-i}$ is paired with $(y^R)_{2n-i} = y_i = 1$ and the appended $0$s contribute $0 \cdot 0 = 0$, flipping $x_{2n-i}$ changes parity $0 \mapsto 1$.
   - Case 3c ($b=0$, $(xz)\odot y^R \equiv 0$, $y=0^{2n-1}$): $x'=x, y'=1y, z'=z1$; then $(x'z')\odot (y')^R = 0 + 1\cdot 1 = 1$.
   *(And for all $n \ge 2$, this agrees with `Claim \ref{property-of-G}(2)`, `rang(G) = IP^+`.)*

   Since $IP^+ \cap \Sigma^{m+1} = (IP_3 \cap \Sigma^{4n+d})\Sigma^2 \subseteq (L_1 \cap \Sigma^{4n+d})\Sigma^2 = L_1^+ \cap \Sigma^{m+1}$, we have
   $$\Pr_{x \in \Sigma^m}[\chi_{L_1^+}(G(x)) = 1] = 1.$$
   Meanwhile, for uniform $y \in \Sigma^{m+1}$, the last $2$ bits are ignored and the prefix lies in $L_1$ iff it is not in $A_1 \cap B_1$, so
   $$\Pr_{y \in \Sigma^{m+1}}[\chi_{L_1^+}(y) = 1] = 1 - \frac{|A_1 \cap B_1 \cap \Sigma^{4n+d}|}{2^{4n+d}} = 1 - \frac{(2^n - 1)^2}{2^{2n+2}}.$$
   Therefore, for every $m = 4n + d + 1 \ge 9$,
   $$\bigl|\Pr_{x \in \Sigma^m}[\chi_{L_1^+}(G(x)) = 1] - \Pr_{y \in \Sigma^{m+1}}[\chi_{L_1^+}(y) = 1]\bigr| = \frac{(2^n - 1)^2}{2^{2n+2}} \ge \frac{9}{64}$$
   (attained at $n = 2$, strictly increasing to $\frac{1}{4}$ as $m \to \infty$). Hence $L_1^+ \in \mathrm{CFL}/n$ breaks $G$ with non-negligible advantage $\ge \frac{9}{64}$ at every seed length $m \ge 9$. $\square$

---

## Section 4. Exact Root-Cause Diagnosis in `arXiv:0902.2774v4`

For completeness, we pinpoint the exact logical flaws in `PRG-CFL-posting-ver4-2015.tex` that allowed Proposition `\ref{IP-pseudorandom}` and Theorem `\ref{CFL(2)-random-CFL/n}` to pass:

1. **Proof of `Lemma \ref{swapping-property}` Condition (4) (`L1531–1536`):** After establishing Conditions (1)–(3) for $\{A_e, B_e\}_{e \in \Delta}$, Yamakami defines $A'_e = \{(x, z) \in A_e \mid \forall d < e,\, (x, z) \notin A_d\}$ and $B'_e = \{y \in B_e \mid \forall d < e,\, y \notin B_d\}$ (with a minor typo `(x,z)\notin B_d` at `L1533`), and asserts without proof that Conditions (1)–(3) still hold. In fact, filtering $A_e$ and $B_e$ independently destroys **Condition (2)**: whenever a triple $(x, z, y) \in A_e \times B_e$ has $(x, z) \in A_{d_1}$ and $y \in B_{d_2}$ for distinct earlier indices $d_1, d_2 < e$ (with $y \notin B_{d_1}$ and $(x, z) \notin A_{d_2}$), it is removed from $A'_e \times B'_e$ and never placed in $A'_{d_1} \times B'_{d_1}$ or $A'_{d_2} \times B'_{d_2}$.

2. **Proof of `Proposition \ref{IP-pseudorandom}` (`L1568–1581`):** Yamakami writes *"since all sets in $\{A_e \times B_e\}_{e \in \Delta_{j_0}}$ are mutually disjoint by Lemma `\ref{swapping-property}`(4), so are all sets in $\{S_e\}_{e \in \Delta_{j_0}}$"*, where $S_e = \{w \in S \cap \Sigma^{4n} \mid (pref_i(w), suf_{4n-i-j}(w)) \in A_e \text{ and } midd_{i,i+j}(w) \in B_e\}$. This implication is **false**: two indices $e_1 = (i_1, j_1, u_1, v_1)$ and $e_2 = (i_2, j_2, u_2, v_2)$ with $(i_1, j_1) \ne (i_2, j_2)$ induce *different* triples $(x, z, y)$ from the *same* string $w \in \Sigma^{4n}$, so $A_{e_1} \times B_{e_1}$ and $A_{e_2} \times B_{e_2}$ can be disjoint as sets of triples while $S_{e_1} \cap S_{e_2} \ne \emptyset$. This is precisely how $S = L_1 = A_0 \cup B_0$ defeats the argument: $A_0$ and $B_0$ individually have zero bias against $IP_3$, but their non-disjoint overlap $A_0 \cap B_0 \subseteq \overline{IP_3}$ produces the $\Theta(2^{4n})$ imbalance $|U_1| - |U_0| = \bigl(\frac{1}{4} - o(1)\bigr) 2^{4n}$.

*(A minor tuple-flattening notation discrepancy appears in `Claim \ref{T_e-S}` `L1655, L1659`, which writes $(x_1 y_2 z, x_2 y_1) \in A_e \times B_e$ instead of $((x_1, y_2 z), x_2 y_1) \in A_e \times B_e$, and `L1744` writes $2^{i+j-2n}$ for $2^{i+j-n}$; neither is needed for our refutation, which holds directly from the statements and definitions.)*

---

## Section 5. Verification

`verify.py` (pure Python stdlib, strictly zero-float, zero-`/`, zero-`random`, run with `.venv/bin/python -B -W error -u`) independently checks:
1. Exact NPDA simulation of $M$ against $L_1 = A_0 \cup B_0$ for all $w \in \{0, 1\}^m$, $m = 0, \dots, 12$ ($8{,}191$ strings) and of $M^+$ against $L_1^+ = ((A_0 \cup B_0) \cap \Sigma^{\ge 8})\Sigma^2$ for all $w \in \{0, 1\}^m$, $m = 0, \dots, 13$ ($16{,}383$ strings), confirming advice lengths $|h(m)| = m$ and $|h^+(m)| = m$, strictly real-time execution ($m+2$ steps), and exact `0`-mismatch agreement.
2. Exact verification of Yamakami's explicit generator $G$ (`L755–784`) on all seeds $w \in \{0, 1\}^m$, $m = 9, 10, 11, 12, 13$ ($15{,}872$ seeds, covering $n = 2$ with $d \in \{0,1,2,3\}$ and $n = 3$ with $d = 0$), confirming $G(w) \in IP^+ \cap \Sigma^{m+1} \subseteq L_1^+ \cap \Sigma^{m+1}$ on 100% of seeds, exact `Fraction` distinguishing advantage $\frac{(2^n-1)^2}{2^{2n+2}}$, and exact `Fraction` `IP_3` vs $L_1$ bias $\frac{2^{2n}-2^{n+1}-1}{2^{2n+2}}$ (and `dense-dense` bias $\frac{2^{2n}-2^{n+1}-3}{2^{2n+2}}$).
3. Exact algebraic check of the closed-form cardinalities for $n = 1..50$, verifying monotonicity $\ell_{L_1}(4n+d) \ge \frac{7}{64}$ and $\ell_{L_1^+}(G)(4n+d+1) \ge \frac{9}{64}$ for all $n \ge 2$.
4. Exhaustive check of Theorem 1's inequalities ($\max(\ell_0, \ell_1, \ell_2) \ge \frac{1}{6}$ and $\max(\ell''_0, \ell''_1, \ell''_2) \ge \frac{1}{7}$) over all integer triples $(|L|, |L_1|, |L_2|)$ for $N = 1, \dots, 21$ (plus exact tightness witnesses at $N = 3$ and $N = 7$).
5. Minimal concrete witness showing that Yamakami's `A'_e, B'_e` disjointification (`L1531–1536`) violates Condition (2) of `Lemma \ref{swapping-property}`.
