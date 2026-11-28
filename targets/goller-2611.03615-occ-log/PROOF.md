# Proof: Depth-$O(\log\log n)$ Circuits of Size $O(\log n \log\log n)$ and Constant-Depth $O((\log n)^{1+\varepsilon})$-Size Circuits for $\textsl{Occ}_t$ and Sublinear-Size Regular Languages

- **Target:** `targets/goller-2611.03615-occ-log/`
- **Primary Source:** Stefan Göller and Amaldev Manuel, *"A Circuit Complexity Trichotomy For Regular Languages"*, `arXiv:2611.03615v1` (2026-11-02):
  - Circuit model: Section 2 (`2.tex`, Definition `D Circuit`, lines 215–265; complexity classes `SIZEDEPTH`, lines 349–360).
  - Sublinear-size characterization and transfer from $\textsl{Occ}_t$: Section 3 (`3.tex`, Theorem `T log main`, lines 1161–1182, proof lines 1481–1558, and Corollary in Section `S Corollaries`, lines 1703–1715).
  - Constant thresholds and $\textsl{Occ}_t$: Section 6 (`6.tex`, Proposition 6.3 / Friedman $(S,t)$-schemes, lines 22–78; Problem `Pro Occ`, lines 95–129; Lemma `L sort`, lines 139–179; Theorem `thm:occ-log2n`, lines 183–249; Theorem `T upper loglog`, lines 251–820).
  - Open problems: Section 8 (`8.tex`, *Size and depth tradeoffs*, lines 55–64; *Closing the logarithmic gap*, lines 42–53).

---

## 1. Exact Problem Statements and Summary of Results

We work strictly in the unbounded fan-in, non-uniform $\{\wedge,\vee\}$ circuit model of Definition `D Circuit` (`2.tex` L215–265), where an $n$-circuit over a finite non-empty alphabet $\Sigma$ is a finite DAG $C = (G, \prec, \lambda, out)$ with input gates $G_0$ (in-degree $0$, $\lambda(G_0) = [0, n-1] \times 2^\Sigma$), non-input gates $G_1 = G \setminus G_0$ ($\lambda(G_1) \subseteq \{\wedge,\vee\}$), wire set $\prec\ \subseteq G \times G$ (no parallel wires), and output bijection $out : [0, m-1] \to G_{out}$ where $G_{out} = \{g \in G_1 \mid \text{out-degree}(g) = 0\}$. Size is $|C| = |G_1|$ (non-input gates only; wires and input gates are free), and depth $\depth(C)$ is the length (number of wires) of a longest directed path from $G_0$ to $G_{out}$. Following `6.tex` L95–109, $\log$ denotes $\log_2$, binary strings $\bin_\ell(p) = b_0 \dots b_{\ell-1}$ are written **least significant bit first** ($p = \sum_{i=0}^{\ell-1} b_i 2^i$), and $<_{\mathrm{lex}}$ denotes right-to-left lexicographic order.

For fixed $t \in \mathbb{N}_{>0}$, Problem `Pro Occ` (`6.tex` L115–128) is:
- **INPUT:** A word $w \in \{0,1\}^n$ with $n \in \mathbb{N}_{>0}$ and $|w|_1 = t$.
- **OUTPUT:** $\bin_\ell(p_0)\cdots\bin_\ell(p_{t-1})$, where $\ell = \lceil \log(n+1) \rceil$ and $0 \le p_0 < p_1 < \dots < p_{t-1} < n$ are the positions of the occurrences of $1$ in $w$.

In Section 8 (`8.tex` L55–64), Göller and Manuel ask:
> *"Our constructions give two different bounds: circuits of size $O(\log^2 n)$ and constant depth, and circuits of size $O(\log n\log\log n)$ and depth $O((\log\log n)^2)$. Can the latter depth be reduced to $O(\log\log n)$, or even to a constant, while preserving the size bound? The stronger question is whether every regular language of sublinear circuit complexity admits circuits of size $O(\log n)$ and constant depth. Such a result would follow from corresponding circuits for $\textsl{Occ}_t$, for every fixed $t$."*

We establish two main theorems and their immediate consequences for all regular languages in $\SIZE(o(n))$:

- **Theorem 1 (Affirmative settlement of the $O(\log\log n)$-depth question, `8.tex` L59–60):** For every fixed $t \in \mathbb{N}_{>0}$, $\textsl{Occ}_t$ is computable by a circuit family of size $O(\log n \log\log n)$ and depth $O(\log\log n)$ (with a universal depth constant independent of $t$). Moreover, the proof is completely self-contained and removes the black-box dependence on Spielman's linear-time codes (`Spielman96`).
- **Corollary 1:** Every regular language $L \in \SIZE(o(n))$ belongs to $\SIZEDEPTH(O(\log n \log\log n), O(\log\log n))$, improving the depth bound in Theorem `T log main`(2) and Theorem `T Trichotomy` (asterisk footnote, `1.tex` L55–57) from $O((\log\log n)^2)$ to $O(\log\log n)$.
- **Theorem 2 (Arbitrarily-close-to-linear constant-depth tradeoff, improving `thm:occ-log2n`):** For $t = 1$, $\textsl{Occ}_1$ is computable by a circuit family of size $O(\log n)$ and depth $1$; for every fixed integer $t \ge 2$ and every constant integer $r \ge 1$, $\textsl{Occ}_t$ is computable by a circuit family of constant depth $O_{t,r}(1)$ and size $O_{t,r}\!\left((\log n)^{1 + \frac{t-1}{r+t-2}}\right)$. In particular, for every fixed $t \in \mathbb{N}_{>0}$ and every $\varepsilon > 0$, $\textsl{Occ}_t$ has circuits of size $O_{t,\varepsilon}((\log n)^{1+\varepsilon})$ and constant depth $O_{t,\varepsilon}(1)$.
- **Corollary 2:** For every $\varepsilon > 0$, every regular language $L \in \SIZE(o(n))$ belongs to $\SIZEDEPTH(O((\log n)^{1+\varepsilon}), O(1))$, improving the constant-depth size bound $O(\log^2 n)$ in Theorem `T log main`(1).

**Scope transparency (what remains open):** We do *not* resolve whether the depth of the $O(\log n \log\log n)$-size construction can be reduced further to $O(1)$, nor whether the $\log\log n$ size factor can be eliminated to obtain $\SIZE(O(\log n))$ (or $\SIZEDEPTH(O(\log n), O(1))$) for $\textsl{Occ}_t$ ($t \ge 2$) and all regular languages in $\SIZE(o(n))$ (`8.tex` L42–53 and L61–64).

---

## 2. Preliminaries: Dual-Rail Compilation into `D Circuit`

Because Definition `D Circuit` forbids explicit $\neg$-gates in $G_1$ and requires $\prec\ \subseteq G \times G$ to be a set (no parallel wires) with $G_{out} = \{g \in G_1 \mid \text{out-degree}(g) = 0\}$ in bijection with $[0, m-1]$, we record the exact dual-rail compilation lemma used throughout.

**Lemma 2.1 (Dual-rail De Morgan compilation).** Let $n \ge 1$ and let $\Sigma$ be a finite non-empty alphabet. Suppose a Boolean function $f : \Sigma^n \to \{0,1\}^m$ ($m \ge 1$) is computed by an acyclic unbounded fan-in DAG over $\{\wedge, \vee, \neg\}$ whose inputs are predicates $(i, \Gamma) \in [0,n-1] \times 2^\Sigma$ (including constants $0 = (0,\emptyset)$ and $1 = (0,\Sigma)$), with $S$ non-input $\{\wedge,\vee\}$-gates and maximum $\{\wedge,\vee\}$-depth $D$ (counting only $\{\wedge,\vee\}$-gates on any path, not $\neg$-gates). Then there exists a valid $n$-circuit $C = (G, \prec, \lambda, out)$ in the sense of Definition `D Circuit` computing $f$ with $|C| \le 2S + m$ and $\depth(C) \le D + 1$.

*Proof.* By structural induction on the DAG, maintain for every node $v$ two nodes $v^+, v^-$ computing $v$ and $\neg v$ respectively:
1. If $v$ is an input gate $(i, \Gamma) \in G_0$, set $v^+ = (i, \Gamma)$ and $v^- = (i, \Sigma \setminus \Gamma)$, both in $G_0$ (0 non-input gates, depth $0$).
2. If $v = \neg u$, set $v^+ = u^-$ and $v^- = u^+$ (0 non-input gates, no depth increase).
3. If $v = \bigvee_{u \in H} u$ (with $H \neq \emptyset$), let $H^+ = \{u^+ : u \in H\}$ and $H^- = \{u^- : u \in H\}$ (deduplicated as sets so $\prec\ \subseteq G \times G$ has no parallel wires), and create $v^+ = \bigvee_{g \in H^+} g$ and $v^- = \bigwedge_{g \in H^-} g$ (2 non-input gates, depth $\max_{u \in H} \depth(u^\pm) + 1$). Dually, if $v = \bigwedge_{u \in H} u$, create $v^+ = \bigwedge_{g \in H^+} g$ and $v^- = \bigvee_{g \in H^-} g$.
4. For each of the $m$ designated output nodes $o_0, \dots, o_{m-1}$, attach a fresh 1-input $\vee$-gate $g_r^{\mathrm{out}}$ with sole predecessor $o_r^+$, and set $out(r) = g_r^{\mathrm{out}}$.
5. Delete every non-input gate $g \in G_1$ that has no directed path to $\{g_0^{\mathrm{out}}, \dots, g_{m-1}^{\mathrm{out}}\}$ (keeping all input gates $G_0 = [0,n-1] \times 2^\Sigma$).

By construction, every remaining gate in $G_1$ has in-degree $\ge 1$, the gates of out-degree $0$ in $G_1$ are precisely $\{g_0^{\mathrm{out}}, \dots, g_{m-1}^{\mathrm{out}}\}$ (so $out$ is a bijection onto $G_{out}$), $\prec\ \subseteq G \times G$ is acyclic, $|G_1| \le 2S + m$, and $\depth(C) \le D + 1$. $\square$

---

## 3. Proof of Theorem 1: Size $O(\log n \log\log n)$ and Depth $O(\log\log n)$

Why did Göller and Manuel's construction (`T upper loglog`, `6.tex` L383–820) have depth $O((\log\log n)^2)$? At each level $i \in [1, k]$ ($k = \lceil \log \ell \rceil$) of the dyadic interval tree, after forming the $t^2$ candidate concatenations $u'_q u''_r \in \{0,1\}^{b_i}$ ($b_i = 2^i$), their circuit re-encoded $u'_q u''_r$ from scratch using Spielman's depth-$O(\log b_i) = O(i)$ encoder, causing depths to sum as $\sum_{i=1}^k O(i) = O(k^2) = O((\log\log n)^2)$.

We eliminate this factor of $k$ completely by constructing a family of **bottom-up recursive linear codes** $C_i : \{0,1\}^{2^i} \to \{0,1\}^{16 \cdot 2^i}$ of minimum relative Hamming distance $\ge 1/4$ such that $C_i(u' u'')$ is computed directly from $C_{i-1}(u')$ and $C_{i-1}(u'')$ in **constant depth $4$** and linear size $O(2^i)$. Each node of the dyadic tree maintains both the sorted strings $u_s$ and their codewords $c_s = C_i(u_s)$, reducing the depth increment per tree level from $O(i)$ to an absolute constant ($\le 10$, independent of $t$ and $i$).

### 3.1. Bottom-Up Constant-Depth Recursive Linear Codes

**Lemma 3.1 (Recursive constant-degree odd-XOR linear codes).** Set $\alpha = 16$ and $b_i = 2^i$, $M_i = \alpha b_i = 16 \cdot 2^i$ for all $i \in \mathbb{N}$. There exists a sequence of $\mathbb{F}_2$-linear maps $C_i : \{0,1\}^{b_i} \to \{0,1\}^{M_i}$ ($i \ge 0$) and $\mathbb{F}_2$-linear transition maps $\Psi_i : \{0,1\}^{M_{i-1}} \times \{0,1\}^{M_{i-1}} \to \{0,1\}^{M_i}$ ($i \ge 1$) such that for every $i \ge 0$:
1. *(Minimum distance)* For every nonzero $u \in \{0,1\}^{b_i} \setminus \{0^{b_i}\}$, the Hamming weight $|C_i(u)|_1 \ge \frac{1}{4} M_i = 4 b_i$.
2. *(Base case)* $C_0(0) = 0^{16}$ and $C_0(1) = 1^{16}$.
3. *(Bottom-up recursion)* For all $i \ge 1$ and all $u', u'' \in \{0,1\}^{b_{i-1}}$, $C_i(u' u'') = \Psi_i(C_{i-1}(u'), C_{i-1}(u''))$.
4. *(Constant-depth linear-size step)* Each output coordinate of $\Psi_i(c', c'')$ is the XOR of an odd number ($\le 9$) of distinct input coordinates of the concatenation $x = c' c'' \in \{0,1\}^{M_i}$. Consequently, given dual-rail inputs $(c', c'')$, the dual-rail outputs of $\Psi_i(c', c'')$ are computed by an $\{\wedge,\vee\}$-circuit of size at most $40 M_i = 640 b_i$ and depth at most $4$.

*Proof.* We construct $C_i$ by induction on $i \ge 0$.

**Base case ($i = 0$).** Define $C_0(0) = 0^{16}$ and $C_0(1) = 1^{16}$. This is $\mathbb{F}_2$-linear and $|C_0(1)|_1 = 16 \ge 4 = \frac{1}{4} M_0$.

**Induction step ($i - 1 \to i$, $i \ge 1$).** Assume $C_{i-1} : \{0,1\}^{b_{i-1}} \to \{0,1\}^{M_{i-1}}$ is $\mathbb{F}_2$-linear and every nonzero codeword of $C_{i-1}$ has Hamming weight $\ge \frac{1}{4} M_{i-1}$. Note $M_i = 2 M_{i-1} = 16 b_i$.

Define a random $\mathbb{F}_2$-linear map $\Psi : \{0,1\}^{M_i} \to \{0,1\}^{M_i}$ as follows: for each output coordinate $r \in [0, M_i - 1]$, sample $9$ indices $a_{r,1}, \dots, a_{r,9} \in [0, M_i - 1]$ uniformly and independently with replacement, and set
$$
\Psi(x)_r = \bigoplus_{s=1}^9 x_{a_{r,s}} \in \{0,1\}.
$$
Notice that cancelling repeated indices modulo $2$ yields a subset $S_r = \{j \in [0, M_i - 1] : |\{s \in [1,9] : a_{r,s} = j\}| \text{ is odd}\}$ of pairwise distinct indices with $|S_r| \in \{1, 3, 5, 7, 9\}$ and $\Psi(x)_r = \bigoplus_{j \in S_r} x_j$.

Fix any nonzero message $u = u' u'' \in \{0,1\}^{b_i} \setminus \{0^{b_i}\}$, and let $x = C_{i-1}(u') C_{i-1}(u'') \in \{0,1\}^{M_i}$. Since $u \neq 0^{b_i}$, at least one of $u', u''$ is nonzero; by the induction hypothesis, $|x|_1 = |C_{i-1}(u')|_1 + |C_{i-1}(u'')|_1 \ge \frac{1}{4} M_{i-1} = \frac{1}{8} M_i$. Thus the fractional Hamming weight $w = |x|_1 / M_i$ satisfies $w \in [\frac{1}{8}, 1]$.

For each $r \in [0, M_i - 1]$, let $Y_s = (-1)^{x_{a_{r,s}}} \in \{-1, +1\}$ for $s = 1, \dots, 9$. Since $a_{r,1}, \dots, a_{r,9}$ are i.i.d. uniform on $[0, M_i - 1]$, we have $\mathbb{E}[Y_s] = (1 - w)(+1) + w(-1) = 1 - 2w$, and hence
$$
\mathbb{E}\bigl[(-1)^{\Psi(x)_r}\bigr] = \prod_{s=1}^9 \mathbb{E}[Y_s] = (1 - 2w)^9.
$$
Therefore $p_w := \Pr[\Psi(x)_r = 1] = \frac{1 - (1 - 2w)^9}{2}$. We check both subintervals of $w \in [\frac{1}{8}, 1]$:
- If $w \in [\frac{1}{8}, \frac{1}{2}]$, then $0 \le 1 - 2w \le \frac{3}{4}$, so $(1 - 2w)^9 \le \left(\frac{3}{4}\right)^9 = \frac{19683}{262144} < \frac{1}{10}$ (as $196830 < 262144$), giving $p_w > \frac{1 - 1/10}{2} = \frac{9}{20}$.
- If $w \in (\frac{1}{2}, 1]$, then $1 - 2w < 0$; since $9$ is **odd**, $(1 - 2w)^9 < 0$, giving $p_w > \frac{1}{2} > \frac{9}{20}$.

Hence $p_w > \frac{9}{20}$ in all cases. Let $Z = |\Psi(x)|_1 = \sum_{r=0}^{M_i - 1} \Psi(x)_r$. Because the $M_i$ rows are sampled independently, $Z \sim \mathrm{Bin}(M_i, p_w)$. Applying Markov's inequality to the positive random variable $2^{-Z}$:
$$
\Pr\left[Z < \frac{1}{4} M_i\right]
= \Pr\left[2^{-Z} > 2^{-M_i / 4}\right]
\le \frac{\mathbb{E}[2^{-Z}]}{2^{-M_i / 4}}
= 2^{M_i / 4} \left(1 - p_w + \frac{p_w}{2}\right)^{M_i}
= \left(2 \left(1 - \frac{p_w}{2}\right)^4\right)^{M_i / 4}.
$$
Since $p_w > \frac{9}{20}$, we have $1 - \frac{p_w}{2} < \frac{31}{40}$, and
$$
2 \left(\frac{31}{40}\right)^4 = \frac{923521}{1280000} < \frac{3}{4} \qquad (\text{since } 923521 \cdot 4 = 3694084 < 3840000 = 1280000 \cdot 3).
$$
Recalling $M_i / 4 = 4 b_i$, we obtain
$$
\Pr\left[|\Psi(x)|_1 < \frac{1}{4} M_i\right] < \left(\frac{3}{4}\right)^{4 b_i} = \left(\frac{81}{256}\right)^{b_i} < \left(\frac{1}{3}\right)^{b_i} \qquad (\text{since } 81 \cdot 3 = 243 < 256).
$$
Taking a union bound over all $2^{b_i} - 1$ nonzero messages $u \in \{0,1\}^{b_i} \setminus \{0^{b_i}\}$ yields
$$
\Pr\left[\exists u \in \{0,1\}^{b_i} \setminus \{0^{b_i}\} : |\Psi(C_{i-1}(u') C_{i-1}(u''))|_1 < \frac{1}{4} M_i\right]
< (2^{b_i} - 1) \left(\frac{1}{3}\right)^{b_i} < \left(\frac{2}{3}\right)^{b_i} < 1.
$$
Thus there exists a deterministic choice $\Psi_i$ satisfying Properties (1) and (3) (linearity of $C_i = \Psi_i \circ (C_{i-1} \times C_{i-1})$ is immediate).

Finally, for Property (4): any $3$-bit XOR $y_1 \oplus y_2 \oplus y_3$ has a 4-term DNF and 4-clause CNF over $\{y_1, y_2, y_3, \neg y_1, \neg y_2, \neg y_3\}$, computable dual-rail in $10$ $\{\wedge,\vee\}$-gates and depth $2$ (a $2$-bit XOR uses $6$ dual-rail gates and depth $2$; a $1$-bit identity uses $0$ gates and depth $0$). For each $r \in [0, M_i - 1]$, since $|S_r| \le 9$ has pairwise distinct elements, partition $S_r$ into at most $3$ groups of size $\le 3$, compute each group's XOR dual-rail in depth $\le 2$, and XOR the $\le 3$ group parities dual-rail in depth $\le 2$. This uses at most $4 \cdot 10 = 40$ dual-rail $\{\wedge,\vee\}$-gates per coordinate ($40 M_i = 640 b_i$ gates total) and depth at most $4$, with no parallel wires. $\square$

---

### 3.2. Zero-Depth Alphabet Amplification and Depth-2 Membership Oracle

**Lemma 3.2 (Alphabet amplification from $C_i$).** Fix $t \in \mathbb{N}_{>0}$ and let $\kappa = \lceil \log_{4/3}(16 t) \rceil \in \mathbb{N}_{>0}$, so that $(3/4)^\kappa \le \frac{1}{16 t}$. Set $\Sigma_t = \{0,1\}^\kappa$ and $N_{b_i} = t b_i$. For every $i \in \mathbb{N}$, there exist coordinate indices $(i_{r,s})_{r \in [0, N_{b_i}-1],\, s \in [0, \kappa-1]}$ in $[0, M_i - 1]$ such that the $\mathbb{F}_2$-linear map $E_{b_i} : \{0,1\}^{b_i} \to \Sigma_t^{N_{b_i}}$ defined by
$$
(E_{b_i}(u))_r = \bigl((C_i(u))_{i_{r,0}}, \dots, (C_i(u))_{i_{r,\kappa-1}}\bigr) \in \{0,1\}^\kappa = \Sigma_t
$$
satisfies, for all distinct $u, v \in \{0,1\}^{b_i}$:
$$
\bigl|\{r \in [0, N_{b_i}-1] : (E_{b_i}(u))_r = (E_{b_i}(v))_r\}\bigr| < b_i = \frac{N_{b_i}}{t}.
$$

*Proof.* Sample all $i_{r,s} \in [0, M_i - 1]$ uniformly and independently. By linearity of $C_i$ (hence of $E_{b_i}$), it suffices to show that every nonzero $u \in \{0,1\}^{b_i} \setminus \{0^{b_i}\}$ has $|\{r : (E_{b_i}(u))_r = 0^\kappa\}| < b_i$. Fix $u \neq 0^{b_i}$. By Lemma 3.1(1), $|C_i(u)|_1 \ge \frac{1}{4} M_i$, so for each $r \in [0, N_{b_i}-1]$ independently,
$$
\Pr[(E_{b_i}(u))_r = 0^\kappa] = \left(1 - \frac{|C_i(u)|_1}{M_i}\right)^\kappa \le \left(\frac{3}{4}\right)^\kappa \le \frac{1}{16 t}.
$$
Using the elementary inequality $b! \ge (b/3)^b$ for all $b \ge 1$ (by induction: $(1 + 1/b)^b = \sum_{j=0}^b \binom{b}{j} b^{-j} \le 1 + 1 + \sum_{j=2}^b 2^{-(j-1)} < 3$), we have $\binom{t b_i}{b_i} \le \frac{(t b_i)^{b_i}}{b_i!} \le (3 t)^{b_i}$. Taking a union bound over all $\binom{t b_i}{b_i}$ subsets of size $b_i$:
$$
\Pr\bigl[|\{r : (E_{b_i}(u))_r = 0^\kappa\}| \ge b_i\bigr] \le \binom{t b_i}{b_i} \left(\frac{1}{16 t}\right)^{b_i} \le \left(\frac{3}{16}\right)^{b_i}.
$$
Taking a union bound over all $2^{b_i} - 1$ nonzero $u \in \{0,1\}^{b_i} \setminus \{0^{b_i}\}$ gives failure probability $< 2^{b_i} (3/16)^{b_i} = (3/8)^{b_i} < 1$. Hence the desired indices exist. $\square$

*(Remark: For concrete small $(b_i, t)$, any smaller $\kappa$ whose sampled indices satisfy $|\{r : (E_{b_i}(u))_r = 0^\kappa\}| < b_i$ for all $u \neq 0^{b_i}$ works identically in Lemma 3.3 and Theorem 1.)*

**Lemma 3.3 (Depth-2 membership oracle from a precomputed codeword).** Fix $t, n \in \mathbb{N}_{>0}$ with $n \ge t$, let $\ell = \lceil \log(n+1) \rceil$, and let $L = 2^k$ be the least power of two with $L \ge \ell$. Fix $i \in [0, k]$ and a dyadic interval $B = B_{i,j} = [j 2^i, (j+1) 2^i - 1]$ of length $b_i = 2^i$. Define the depth-1 input-layer predicates for each $r \in [0, N_{b_i}-1]$ and $\sigma \in \Sigma_t$:
$$
Z_{B,r,\sigma}(w) :\Longleftrightarrow \bigvee_{\substack{p \in [0, n-1] \\ (E_{b_i}(\bin_B(p)))_r = \sigma}} (w_p = 1)
$$
(taken as the constant input gate $(0, \emptyset)$ if the index set is empty). Then:
1. All $Z_{B,r,\sigma}(w)$ and their duals $\neg Z_{B,r,\sigma}(w)$ are realized using at most $2 N_{b_i} |\Sigma_t| = 2 t 2^\kappa b_i$ gates at depth $1$.
2. Given dual-rail wires carrying $c = C_i(u) \in \{0,1\}^{M_i}$ for any $u \in \{0,1\}^{b_i}$ (at depth $\le D$), the membership predicate
$$
\mathrm{Mem}_B(w, c) :\Longleftrightarrow \bigwedge_{(r, \sigma) \in \mathcal{A}_{i}} \left(Z_{B,r,\sigma}(w) \vee \bigvee_{s \in [0, \kappa-1]} \ell_{r,s,\sigma_s}(c)\right)
$$
— where $\ell_{r,s,0}(c) = c_{i_{r,s}}$, $\ell_{r,s,1}(c) = \neg c_{i_{r,s}}$, $\mathcal{A}_i$ retains only pairs $(r,\sigma)$ that are consistent whenever $i_{r,s_1} = i_{r,s_2}$ (i.e., $\sigma_{s_1} = \sigma_{s_2}$), and repeated literals in the inner OR are deduplicated — computes $[u \in \bin_B(P(w))]$ for all $w \in \{0,1\}^n$ with $|w|_1 = t$.
3. Computing $\mathrm{Mem}_B(w, c)$ and its dual $\neg \mathrm{Mem}_B(w, c)$ from $(Z_{B,r,\sigma}(w), c)$ adds at most $2 N_{b_i} |\Sigma_t| + 2 = O_t(b_i)$ gates and depth at most $2$ (i.e., total depth $\le \max(D, 1) + 2$).

*Proof.* For any $(r, \sigma) \notin \mathcal{A}_i$, there exist $s_1, s_2$ with $i_{r,s_1} = i_{r,s_2}$ and $\sigma_{s_1} \neq \sigma_{s_2}$, so $(E_{b_i}(u))_r = \sigma$ is impossible for every $u$; omitting such $(r, \sigma)$ preserves truth value. For $(r, \sigma) \in \mathcal{A}_i$, the inner disjunction evaluates to $0$ iff $Z_{B,r,\sigma}(w) = 0$ and $(C_i(u))_{i_{r,s}} = \sigma_s$ for all $s \in [0,\kappa-1]$, i.e., iff $(E_{b_i}(u))_r = \sigma$ and $Z_{B,r,\sigma}(w) = 0$. Thus $\mathrm{Mem}_B(w, c) = 1 \iff \forall r \in [0, N_{b_i}-1],\, Z_{B,r,(E_{b_i}(u))_r}(w) = 1$.

If $u \in \bin_B(P(w))$, pick $p_0 \in P(w)$ with $\bin_B(p_0) = u$; then $p_0$ witnesses $Z_{B,r,(E_{b_i}(u))_r}(w) = 1$ for every $r$, so $\mathrm{Mem}_B(w, c) = 1$. Conversely, if $u \notin \bin_B(P(w))$, then $u \neq \bin_B(p)$ for all $p \in P(w)$. By Lemma 3.2, each $p \in P(w)$ satisfies $|\{r : (E_{b_i}(u))_r = (E_{b_i}(\bin_B(p)))_r\}| < N_{b_i}/t$. Summing over the $t$ elements of $P(w)$ yields strictly fewer than $N_{b_i}$ coordinates, so some $r_0 \in [0, N_{b_i}-1]$ has $(E_{b_i}(u))_{r_0} \neq (E_{b_i}(\bin_B(p)))_{r_0}$ for all $p \in P(w)$, forcing $Z_{B,r_0,(E_{b_i}(u))_{r_0}}(w) = 0$ and hence $\mathrm{Mem}_B(w, c) = 0$. Size and depth bounds follow immediately from the two-layer OR-then-AND structure (dualized by Lemma 2.1). $\square$

---

### 3.3. Dyadic Tree Induction and Proof of Theorem 1

**Lemma 3.4 (Codeword-carrying dyadic tree circuits $C_{i,j}$).** Fix $t, n \in \mathbb{N}_{>0}$ with $n \ge t$, $\ell = \lceil \log(n+1) \rceil$, and $L = 2^k$ the least power of two with $L \ge \ell$. For every $i \in [0, k]$ and $0 \le j < L / 2^i$, there is a dual-rail $\{\wedge,\vee\}$-circuit $C_{i,j}$ outputting dual-rail wires for $(u_s, c_s, \chi_s)_{s \in [0, t-1]}$ with $u_s \in \{0,1\}^{b_i}$, $c_s \in \{0,1\}^{M_i}$, $\chi_s \in \{0,1\}$ such that for every $w \in \{0,1\}^n$ with $|w|_1 = t$ (writing $m = |\bin_{B_{i,j}}(P(w))| \in [1, t]$):
1. $\chi_0 = \dots = \chi_{m-1} = 1$ and $\chi_m = \dots = \chi_{t-1} = 0$,
2. $u_s = (\bin_{B_{i,j}}(P(w)))_s$ (the $s$-th element in right-to-left lexicographic order) for $s \in [0, m-1]$, and $u_s = 0^{b_i}$ for $s \in [m, t-1]$,
3. $c_s = C_i(u_s)$ for all $s \in [0, t-1]$.

Moreover, $|C_{i,j}| \in O_t(b_i \log(b_i + 1))$ and $\depth(C_{i,j}) \le 10 i + 2$.

*Proof.* By induction on $i \in [0, k]$.

**Base case ($i = 0$, $b_0 = 1$, $M_0 = 16$, $B_{0,j} = \{j\}$).** Compute dual-rail gates $z_a = \bigvee_{p \in [0,n-1],\, (\bin_L(p))_j = a} (w_p = 1)$ for $a \in \{0,1\}$ (depth $\le 1$, at most $4$ gates). Since $|P(w)| = t \ge 1$, at least one of $z_0, z_1$ holds. Set $\chi_0 = 1$ (input gate $(0, \{0,1\})$) and $u_0 = \neg z_0$. If $t \ge 2$, set $\chi_1 = u_1 = z_0 \wedge z_1$ (dual-rail: $2$ gates, depth $\le 2$). For $s \in [2, t-1]$, set $\chi_s = u_s = 0$ (input gate $(0, \emptyset)$). Since $C_0(0) = 0^{16}$ and $C_0(1) = 1^{16}$, wire $(c_s)_r := u_s$ for all $s \in [0, t-1]$ and $r \in [0, 15]$ (0 additional gates, 0 additional depth). All three invariants hold, $|C_{0,j}| \le 6$, and $\depth(C_{0,j}) \le 2$.

**Induction step ($i \in [1, k]$).** Let $B = B_{i,j} = B' \uplus B''$ where $B' = B_{i-1, 2j}$, $B'' = B_{i-1, 2j+1}$, $b_i = 2 b_{i-1}$, and $M_i = 2 M_{i-1}$. Let $(u'_q, c'_q, \chi'_q)_{q \in [0, t-1]}$ and $(u''_r, c''_r, \chi''_r)_{r \in [0, t-1]}$ be the dual-rail outputs of $C_{i-1, 2j}$ and $C_{i-1, 2j+1}$, each of depth $\le D_{i-1} := 10(i-1) + 2$.

1. **Input-layer table (depth $1$, size $O_t(b_i)$):** Compute dual-rail $Z_{B,r,\sigma}(w)$ for all $r \in [0, N_{b_i}-1], \sigma \in \Sigma_t$ (Lemma 3.3(1): $\le 2 t 2^\kappa b_i$ gates, depth $1 \le D_{i-1}$).
2. **Candidate codewords (depth $+4$, size $O_t(b_i)$):** For each $(q, r) \in [0, t-1]^2$, compute dual-rail $c_{q,r} = \Psi_i(c'_q, c''_r) \in \{0,1\}^{M_i}$. By induction invariant (3) and Lemma 3.1(3), $c_{q,r} = C_i(u'_q u''_r)$. By Lemma 3.1(4), this adds at most $t^2 \cdot 40 M_i = 640 t^2 b_i$ gates and increases depth by at most $4$ (to $\le D_{i-1} + 4$).
3. **Candidate validity flags (depth $+2$, size $O_t(b_i)$):** For each $(q, r) \in [0, t-1]^2$, compute dual-rail
   $$
   \beta_{q,r} = \mathrm{Mem}_B(w, c_{q,r}) \wedge \chi'_q \wedge \chi''_r
   $$
   by folding $\chi'_q$ and $\chi''_r$ directly into the outer AND gate of $\mathrm{Mem}_B(w, c_{q,r})$ from Lemma 3.3(2). By Lemma 3.3, $\beta_{q,r} = 1$ iff both $u'_q \in \bin_{B'}(P(w))$ and $u''_r \in \bin_{B''}(P(w))$ and $u'_q u''_r \in \bin_B(P(w))$. This adds at most $t^2 (2 t 2^\kappa b_i + 2)$ gates and increases depth by at most $2$ (to $\le D_{i-1} + 6$).
4. **Lexicographic rank selectors (depth $+2$, size $O_t(1)$):** Order $[0, t-1]^2$ right-to-left lexicographically: $(q', r') <_{\mathrm{lex}} (q, r)$ iff $r' < r$ or ($r' = r$ and $q' < q$). Because $B'$ holds the less significant bits and $B''$ holds the more significant bits, and $u'_0 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} u'_{m'-1}$ and $u''_0 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} u''_{m''-1}$ are strictly increasing, the surviving pairs $\{(q, r) : \beta_{q,r} = 1\}$ ordered by $<_{\mathrm{lex}}$ correspond exactly to $\bin_B(P(w))$ in right-to-left lexicographic order. Let $L(q, r) = \{(q', r') \in [0, t-1]^2 : (q', r') <_{\mathrm{lex}} (q, r)\}$. For each $(q, r) \in [0, t-1]^2$ and $s \in [0, t-1]$, compute dual-rail:
   $$
   S_{q,r}^s :\Longleftrightarrow \bigvee_{\substack{A \subseteq L(q,r) \\ |A| = s}} \left(\beta_{q,r} \wedge \bigwedge_{e \in A} \beta_e \wedge \bigwedge_{e \in L(q,r) \setminus A} \neg \beta_e\right)
   $$
   (taken as the constant input gate $(0, \emptyset)$ if $|L(q,r)| < s$, and directly as $\beta_{0,0}$ when $s = 0$ and $L(0,0) = \emptyset$). Each $S_{q,r}^s$ is a DNF over at most $t^2$ variables $\beta_{q',r'}$, so all $t^3$ selectors (dual-rail) add $O_t(1)$ gates and increase depth by at most $2$ (to $\le D_{i-1} + 8$).
5. **Multiplexing outputs and codewords (depth $+2$, size $O_t(b_i)$):** For each $s \in [0, t-1]$, compute dual-rail:
   $$
   \chi_s = \bigvee_{(q,r) \in [0,t-1]^2} S_{q,r}^s,
   $$
   $$
   (u_s)_h = \begin{cases}
   \bigvee_{(q,r)} \bigl(S_{q,r}^s \wedge (u'_q)_h\bigr) & \text{if } h \in [0, b_{i-1}-1], \\
   \bigvee_{(q,r)} \bigl(S_{q,r}^s \wedge (u''_r)_{h - b_{i-1}}\bigr) & \text{if } h \in [b_{i-1}, b_i-1],
   \end{cases}
   \qquad
   (c_s)_\mu = \bigvee_{(q,r)} \bigl(S_{q,r}^s \wedge (c_{q,r})_\mu\bigr) \quad (\mu \in [0, M_i - 1]).
   $$
   For $s < m$, a unique $(q_s, r_s)$ has $S_{q_s, r_s}^s = 1$, giving $\chi_s = 1$, $u_s = u'_{q_s} u''_{r_s} = (\bin_B(P(w)))_s$, and $c_s = c_{q_s, r_s} = C_i(u_s)$. For $s \ge m$, every $S_{q,r}^s = 0$, giving $\chi_s = 0$, $u_s = 0^{b_i}$, and $c_s = 0^{M_i} = C_i(0^{b_i})$ (by linearity of $C_i$). This step adds $O_t(b_i + M_i) = O_t(b_i)$ gates and increases depth by at most $2$ (to $\le D_{i-1} + 10 = 10 i + 2$).

**Size recurrence.** Letting $S_i = \max_{0 \le j < L / 2^i} |C_{i,j}|$, we have $S_0 \le 6$ and $S_i \le 2 S_{i-1} + A_1(t) \cdot 2^i + A_2(t)$ for constants $A_1(t), A_2(t)$ depending only on $t$. Unrolling gives
$$
S_i \le 6 \cdot 2^i + A_1(t) \cdot i 2^i + A_2(t)(2^i - 1) = O_t(b_i \log(b_i + 1)).
$$
**Depth bound.** By induction, $\depth(C_{i,j}) \le 10 i + 2$. $\square$

*Proof of Theorem 1.* If $n < t$, the promise $|w|_1 = t$ is vacuous; output $t \ell$ 1-input $\vee$-gates wired to $(0, \emptyset)$ (size $t\ell$, depth $1$). Otherwise $n \ge t$. Take the root circuit $C_{k,0}$ of Lemma 3.4 for $B_{k,0} = [0, L-1]$. Since $|P(w)| = t$ and $p \mapsto \bin_L(p)$ is injective on $[0, n-1]$, we have $m = t$ and $u_s = \bin_L(p_s)$ for all $s \in [0, t-1]$. Retain the first $\ell$ bits $(u_s)_0, \dots, (u_s)_{\ell-1}$ for each $s \in [0, t-1]$ (these are $\bin_\ell(p_s)$, since $p_s < n < 2^\ell$), attach $t\ell$ fresh 1-input $\vee$-gates as $G_{out}$, and prune all non-input gates not reaching $G_{out}$ (Lemma 2.1). Since $\ell \le L < 2\ell$ and $\ell = \lceil \log(n+1) \rceil$, we obtain:
- Size: $|C| \le |C_{k,0}| + t\ell = O_t(L \log(L+1)) = O_t(\log n \log\log n)$.
- Depth: $\depth(C) \le 10 k + 3 = 10 \lceil \log \lceil \log(n+1) \rceil \rceil + 3 = O(\log\log n)$. $\square$

---

## 4. Proof of Theorem 2: Constant-Depth Circuits of Size $O((\log n)^{1+\varepsilon})$

To improve the constant-depth construction of `thm:occ-log2n` (size $O(\log^2 n)$, depth $O(1)$) down to $O((\log n)^{1+\varepsilon})$ for every $\varepsilon > 0$, we generalize $\textsl{Occ}_t$ to an attribute-extraction promise problem and perform a constant-depth $r$-level recursion.

### 4.1. Attribute Extraction and Base Case ($r = 1$)

**Definition 4.1 ($\mathrm{Extract}_t(\Phi)$).** Fix $t, n, M \in \mathbb{N}_{>0}$ and any map $\Phi : [0, n-1] \to \{0,1\}^M$. Given $w \in \{0,1\}^n$ with $|w|_1 = t$, the promise problem $\mathrm{Extract}_t(\Phi)$ asks for dual-rail outputs $(u_s, \chi_s)_{s \in [0, t-1]}$ with $u_s \in \{0,1\}^M$ and $\chi_s \in \{0,1\}$ satisfying: letting $m = |\Phi(P(w))| \in [1, t]$, we have $\chi_0 = \dots = \chi_{m-1} = 1$, $\chi_m = \dots = \chi_{t-1} = 0$, $u_s = (\Phi(P(w)))_s$ (in right-to-left lexicographic order) for $s < m$, and $u_s = 0^M$ for $s \ge m$.

**Lemma 4.2 (Base case $r = 1$: size $O_t(M^2)$, depth $O(1)$).** Fix $t \in \mathbb{N}_{>0}$. There exist constants $C_{t,1}, D_{t,1} \in \mathbb{N}_{>0}$ such that for every $n, M \in \mathbb{N}_{>0}$ and every $\Phi : [0, n-1] \to \{0,1\}^M$, $\mathrm{Extract}_t(\Phi)$ is computable by a dual-rail $\{\wedge,\vee\}$-circuit of size at most $C_{t,1} M^2$ and depth at most $D_{t,1}$ (for $t = 1$, size $O(M)$ and depth $1$).

*Proof.* For $t = 1$, $m = 1$ always, $\chi_0 = 1$, and $(u_0)_h = \bigvee_{p : \Phi(p)_h = 1} (w_p = 1)$ ($O(M)$ gates, depth $1$).

For $t \ge 2$, let $U = \Phi([0, n-1]) \subseteq \{0,1\}^M$, so $|U| \le 2^M$. For each $m \in [1, t]$:
1. By Friedman's Theorem (`6.tex` Theorem `T Friedman`), if $|U| \ge m$ there exists a $(U, m)$-scheme $(A_0^{m,j}, \dots, A_{m-1}^{m,j})_{j \in J_m}$ of size $|J_m| = O_m(\max(1, \log |U|)) = O_t(M)$.
2. For each $j \in J_m$, define $P_{m,j} = \bigwedge_{a=0}^{m-1} \bigvee_{p : \Phi(p) \in A_a^{m,j}} (w_p = 1)$ (where any empty inner OR is wired to $(0,\emptyset)$; depth $2$, $O_t(1)$ gates per $j$). Then $T_m := \bigvee_{j \in J_m} P_{m,j}$ holds iff $|\Phi(P(w))| \ge m$ (if $|U| < m$, set $T_m := 0$). Thus $E_m := T_m \wedge \neg T_{m+1}$ (with $T_{t+1} := 0$) holds iff $|\Phi(P(w))| = m$, computed in $O_t(M)$ gates and depth $4$.
3. Fix any total order on $J_m$ and define unique selectors $U_{m,j} = P_{m,j} \wedge \bigwedge_{j' < j} \neg P_{m,j'}$ ($O_t(M)$ gates, depth $3$). When $E_m = 1$, a unique $j^* \in J_m$ has $U_{m,j^*} = 1$, and each bucket $A_a^{m,j^*}$ ($a \in [0, m-1]$) contains a unique element of $\Phi(P(w))$. Extract its $M$ bits by
   $$
   v^{(m)}_{a, h} = \bigvee_{j \in J_m} \left(U_{m,j} \wedge \bigvee_{\substack{p \in [0,n-1] \\ \Phi(p) \in A_a^{m,j},\, \Phi(p)_h = 1}} (w_p = 1)\right) \qquad (a \in [0, m-1],\, h \in [0, M-1]),
   $$
   costing $O_t(|J_m| M) = O_t(M^2)$ gates and depth $5$. Sort $v^{(m)}_0, \dots, v^{(m)}_{m-1}$ in right-to-left lexicographic order using `6.tex` Lemma `L sort` ($O_t(M)$ gates, constant depth), and pad entries $s \in [m, t-1]$ with $0^M$.
4. Finally, multiplex across $m \in [1, t]$ using $E_m$: $\chi_s = T_{s+1}$ and $(u_s)_h = \bigvee_{m=1}^t (E_m \wedge (v^{(m,\mathrm{sorted})}_s)_h)$ ($O_t(M)$ gates, depth $+2$).

Total size is $O_t(M^2)$ and total depth is an absolute constant $D_{t,1}$. $\square$

---

### 4.2. Block-ECC Joint Membership Oracle and Recursive Step ($r - 1 \to r$)

**Lemma 4.3 (Block code $E_b$ and constant-depth joint membership oracle $\mathrm{Mem}_T$).** Fix $t \ge 2$ and $b \in \mathbb{N}_{>0}$. Let $\kappa = \lceil \log_2(64 t) \rceil$, $\Sigma_t = \{0,1\}^\kappa$ (so $|\Sigma_t| \ge 64 t$), and $N_b = 2 t b$.
1. There exists a map $E_b : \{0,1\}^b \to \Sigma_t^{N_b}$ such that for all distinct $x, y \in \{0,1\}^b$, $|\{r \in [0, N_b - 1] : E_b(x)_r = E_b(y)_r\}| < b = \frac{N_b}{2 t}$.
2. Let $K \ge 1$, let $B_0, \dots, B_{K-1}$ be blocks of length $b$ partitioning $[0, K b - 1]$, and let $\Phi : [0, n-1] \to \{0,1\}^{Kb}$. For every nonempty subset $T = \{c_1 < \dots < c_m\} \subseteq [0, K-1]$ of size $m \in [1, t]$, there exist $R_m = (t+1) m b + 1$ tuples $(r_{j,1}, \dots, r_{j,m}) \in [0, N_b - 1]^m$ ($j \in [0, R_m - 1]$) such that, with depth-1 input gates
   $$
   Z_{T, j, \vec{\sigma}}(w) = \bigvee_{\substack{p \in [0,n-1] \\ \forall a \in [1,m],\, E_b(\Phi(p)_{B_{c_a}})_{r_{j,a}} = \sigma_a}} (w_p = 1) \qquad (\vec{\sigma} = (\sigma_1, \dots, \sigma_m) \in \Sigma_t^m)
   $$
   (taken as the constant input gate $(0, \emptyset)$ if the index set is empty), the predicate
   $$
   \mathrm{Mem}_T(w; e_1, \dots, e_m) :\Longleftrightarrow \bigwedge_{j=0}^{R_m - 1} \bigwedge_{\vec{\sigma} \in \Sigma_t^m} \Bigl(\bigl(\forall a \in [1,m],\, (e_a)_{r_{j,a}} = \sigma_a\bigr) \longrightarrow Z_{T, j, \vec{\sigma}}(w)\Bigr)
   $$
   decides whether $(v_1, \dots, v_m) \in \{(\Phi(p)_{B_{c_1}}, \dots, \Phi(p)_{B_{c_m}}) : p \in P(w)\}$ whenever $e_a = E_b(v_a)$ for all $a \in [1, m]$ and $|w|_1 = t$.
3. Computing all $Z_{T, j, \vec{\sigma}}(w)$ (dual-rail) takes $O_t(b)$ gates at depth $1$, and each evaluation of $\mathrm{Mem}_T(w; e_1, \dots, e_m)$ (dual-rail, sharing $Z_{T,j,\vec{\sigma}}$) takes $O_t(b)$ gates and depth $2$ above $(e_1, \dots, e_m)$.

*Proof.*
**(1)** Sample $E_b(x)_r \in \Sigma_t$ uniformly and independently for all $x \in \{0,1\}^b$ and $r \in [0, N_b - 1]$. For any distinct $x, y \in \{0,1\}^b$, using $\binom{2 t b}{b} \le (6 t)^b$ (from $b! \ge (b/3)^b$) and $|\Sigma_t| \ge 64 t$:
$$
\Pr\bigl[|\{r : E_b(x)_r = E_b(y)_r\}| \ge b\bigr] \le \binom{2 t b}{b} |\Sigma_t|^{-b} \le \left(\frac{6 t}{64 t}\right)^b = \left(\frac{3}{32}\right)^b.
$$
Taking a union bound over all $\binom{2^b}{2} < 4^b$ pairs $\{x, y\}$ gives failure probability $< 4^b (3/32)^b = (3/8)^b < 1$.

**(2)** Fix $T = \{c_1 < \dots < c_m\}$ and sample $(r_{j,1}, \dots, r_{j,m}) \in [0, N_b - 1]^m$ uniformly and independently for $j \in [0, R_m - 1]$. Completeness is immediate: if $p_0 \in P(w)$ has $\Phi(p_0)_{B_{c_a}} = v_a$ for all $a$, then $p_0$ witnesses $Z_{T, j, \vec{\sigma}}(w) = 1$ at the unique matching $\vec{\sigma}$ for every $j$.

For soundness, fix any ordered $t$-tuple $(\vec{q}_1, \dots, \vec{q}_t) \in (\{0,1\}^{mb})^t$ (representing a nonempty subset $Q = \{\vec{q}_1, \dots, \vec{q}_t\} \subseteq \{0,1\}^{mb}$ of size $\le t$) and any $\vec{v} = (v_1, \dots, v_m) \in \{0,1\}^{mb} \setminus Q$. For each $\vec{q} \in Q$, since $\vec{v} \neq \vec{q}$, some coordinate $a_0 \in [1, m]$ has $v_{a_0} \neq q_{a_0}$; by (1),
$$
\Pr\bigl[\forall a \in [1,m],\, E_b(v_a)_{r_{j,a}} = E_b(q_a)_{r_{j,a}}\bigr]
\le \Pr\bigl[E_b(v_{a_0})_{r_{j,a_0}} = E_b(q_{a_0})_{r_{j,a_0}}\bigr] < \frac{1}{2t}.
$$
By a union bound over the at most $t$ elements $\vec{q} \in Q$, the probability that probe $j$ fails to reject $\vec{v}$ is strictly less than $t \cdot \frac{1}{2t} = \frac{1}{2}$. Across $R_m = (t+1)mb + 1$ independent probes, the probability that $\vec{v}$ passes all probes is $< 2^{-R_m}$. Since there are $(2^{mb})^t \cdot 2^{mb} = 2^{(t+1)mb}$ pairs $((\vec{q}_1, \dots, \vec{q}_t), \vec{v})$, a union bound gives total failure probability $< 2^{(t+1)mb} \cdot 2^{-R_m} = \frac{1}{2} < 1$. Thus the desired deterministic probes exist.

**(3)** For fixed $T$, there are $R_m |\Sigma_t|^m \le ((t+1) t b + 1) |\Sigma_t|^t = O_t(b)$ pairs $(j, \vec{\sigma})$. For each $(j, \vec{\sigma})$, the implication $\bigl(\forall a,\, (e_a)_{r_{j,a}} = \sigma_a\bigr) \to Z_{T, j, \vec{\sigma}}(w)$ is a single OR gate of $Z_{T, j, \vec{\sigma}}(w)$ and the $m \kappa$ bit-mismatch literals of the $m$ distinct input vectors $e_1, \dots, e_m$ (all wire predecessors are distinct), followed by a single outer AND gate over $(j, \vec{\sigma})$. Dualizing adds $O_t(b)$ gates and depth $2$. $\square$

---

**Theorem 4.4 (Recursive constant-depth $\mathrm{Extract}_t(\Phi)$).** Fix $t \ge 2$ and an integer $r \ge 1$. Set
$$
\alpha_r = 1 + \frac{t - 1}{r + t - 2}.
$$
There exist constants $C_{t,r}, D_{t,r} \in \mathbb{N}_{>0}$ such that for every $n, M \in \mathbb{N}_{>0}$ and every $\Phi : [0, n-1] \to \{0,1\}^M$, $\mathrm{Extract}_t(\Phi)$ is computable by a dual-rail $\{\wedge,\vee\}$-circuit of size at most $C_{t,r} M^{\alpha_r}$ and depth at most $D_{t,r}$.

*Proof.* By induction on $r \ge 1$. The base case $r = 1$ ($\alpha_1 = 2$) is Lemma 4.2.

For $r \ge 2$, assume the claim holds for $r - 1$ with exponent $\alpha_{r-1} = 1 + \frac{t-1}{r + t - 3}$. Set
$$
\gamma_r = \frac{\alpha_{r-1} - 1}{\alpha_{r-1} + t - 2} = \frac{1}{r + t - 2} \in (0, 1).
$$
Verify directly:
$$
1 + (t - 1) \gamma_r = 1 + \frac{t - 1}{r + t - 2} = \alpha_r,
\qquad
\alpha_{r-1} - (\alpha_{r-1} - 1)\gamma_r = 1 + (\alpha_{r-1} - 1)(1 - \gamma_r) = 1 + \frac{t - 1}{r + t - 3} \cdot \frac{r + t - 3}{r + t - 2} = \alpha_r.
$$
Given $M \ge 1$ and $\Phi : [0, n-1] \to \{0,1\}^M$, set $K = \lceil M^{\gamma_r} \rceil$ and $b = \lceil M / K \rceil$. Note $1 \le K \le M$ (since $M^{\gamma_r} \le M$ for $M \ge 1$), $K \le 2 M^{\gamma_r}$, and $b \le M / K + 1 \le 2 M / K$. Pad $\Phi(p)$ with $Kb - M$ trailing zeros to length $Kb$, and partition $[0, Kb - 1]$ into $K$ blocks $B_0, \dots, B_{K-1}$ of length $b$. Let $E_b : \{0,1\}^b \to \Sigma_t^{N_b}$ be the block code of Lemma 4.3(1) ($N_b = 2tb$, $|\Sigma_t| = 2^\kappa$).

**Step 1 (Recursive block extraction).** For each $c \in [0, K-1]$, define $\Phi_c : [0, n-1] \to \{0,1\}^{M'}$ with $M' = (1 + 2\kappa t) b$ by $\Phi_c(p) = (\Phi(p)_{B_c}, E_b(\Phi(p)_{B_c}))$. Invoke the $(r-1)$-level circuit for $\mathrm{Extract}_t(\Phi_c)$ on all $K$ blocks in parallel. This yields, for each $c \in [0, K-1]$ and $s \in [0, t-1]$, dual-rail outputs $(u_{c,s}, e_{c,s}, \chi_{c,s})$ where $e_{c,s} = E_b(u_{c,s})$ whenever $\chi_{c,s} = 1$.
- Depth: $D_{t, r-1}$.
- Size: at most $K \cdot C_{t, r-1} \cdot ((1 + 2\kappa t) b)^{\alpha_{r-1}} \le C_{t, r-1} (2(1 + 2\kappa t))^{\alpha_{r-1}} M^{\alpha_{r-1}} K^{1 - \alpha_{r-1}} = O_{t,r}(M^{\alpha_r})$.

**Step 2 (Joint membership on all subsets $T \subseteq [0, K-1]$ of size $1 \le |T| \le t$).** For every nonempty subset $T = \{c_1 < \dots < c_m\} \subseteq [0, K-1]$ with $1 \le m \le t$, compute the shared depth-1 gates $Z_{T, j, \vec{\sigma}}(w)$ of Lemma 4.3(2), and for every tuple $\vec{s} = (s_1, \dots, s_m) \in [0, t-1]^m$ evaluate
$$
\beta_{T, \vec{s}} = \mathrm{Mem}_T(w; e_{c_1, s_1}, \dots, e_{c_m, s_m}) \wedge \bigwedge_{a=1}^m \chi_{c_a, s_a}.
$$
Then $\beta_{T, \vec{s}} = 1$ iff all $u_{c_a, s_a}$ are valid and $(u_{c_1, s_1}, \dots, u_{c_m, s_m}) \in \pi_T(\Phi(P(w)))$ (where $\pi_T$ denotes projection onto the blocks in $T$).
- Depth above Step 1: $+2$.
- Size: at most $\sum_{m=1}^t \binom{K}{m} \cdot t^m \cdot O_t(b) = O_t(K^t b) = O_t(K^{t-1} M) = O_t(M^{1 + (t-1)\gamma_r}) = O_t(M^{\alpha_r})$.

**Step 3 (Selecting a separating subset $S^* \subseteq [0, K-1]$ of size $\le t - 1$).** Let $\mathcal{S} = \{S \subseteq [0, K-1] : |S| \le t - 1\}$ (including $\emptyset$); note $|\mathcal{S}| \le t K^{t-1}$. Let $W = \Phi(P(w)) \subseteq \{0,1\}^{Kb}$ and $m^* = |W| \in [1, t]$.

*Claim:* $\max_{S \in \mathcal{S}} |\pi_S(W)| = m^*$.
*Proof of Claim:* Clearly $|\pi_S(W)| \le |W| = m^*$ for all $S$. Conversely, start with $S_0 = \emptyset$ ($|\pi_{S_0}(W)| = 1$); while $|\pi_{S_q}(W)| < m^*$, pick distinct $x, y \in W$ with $\pi_{S_q}(x) = \pi_{S_q}(y)$ and add a block $c \notin S_q$ where $x_{B_c} \neq y_{B_c}$, strictly increasing $|\pi_{S_{q+1}}(W)| \ge |\pi_{S_q}(W)| + 1$. After at most $m^* - 1 \le t - 1$ steps we obtain $S \in \mathcal{S}$ with $|\pi_S(W)| = m^*$. $\blacksquare$

For each $S \in \mathcal{S}$ and $v \in [1, t]$:
- If $S = \emptyset$, define $N_{\emptyset, 1} = G_{\emptyset, 1} = 1$ and $N_{\emptyset, v} = G_{\emptyset, v} = 0$ for $v \ge 2$.
- If $S \neq \emptyset$, $|\pi_S(W)| = \sum_{\vec{s} \in [0, t-1]^{|S|}} \beta_{S, \vec{s}}$ is the Hamming weight of at most $t^{t-1} = O_t(1)$ bits. Compute the exact-cardinality flags $N_{S, v} = [|\pi_S(W)| = v]$ and threshold flags $G_{S, v} = [|\pi_S(W)| \ge v]$ for all $v \in [1, t]$ in $O_t(1)$ gates and depth $2$ per $S$ (total $O_t(K^{t-1})$ gates).
- Compute $H_v = [m^* \ge v] = \bigvee_{S \in \mathcal{S}} G_{S, v}$ and $M_v = [m^* = v] = H_v \wedge \neg H_{v+1}$ ($H_{t+1} := 0$) in $O_t(K^{t-1})$ gates and depth $2$.
- Compute $\mathrm{Sep}_S = [|\pi_S(W)| = m^*] = \bigvee_{v=1}^t (M_v \wedge N_{S, v})$ ($O_t(K^{t-1})$ gates, depth $2$).
- Fix any total order $<$ on $\mathcal{S}$ and compute the unique selector $U_S = \mathrm{Sep}_S \wedge \bigwedge_{S' < S} \neg \mathrm{Sep}_{S'}$ ($O_t(K^{t-1})$ gates, depth $2$).

**Step 4 (Reconstructing and sorting $W$).** Let $S^* \in \mathcal{S}$ be the unique subset with $U_{S^*} = 1$. Since $|\pi_{S^*}(W)| = |W| = m^*$, each of the $m^*$ surviving tuples $\vec{s} \in \pi_{S^*}(W)$ uniquely identifies an element of $W$.
1. For each $S \in \mathcal{S}$, order $[0, t-1]^{|S|}$ lexicographically and compute, for each $d \in [0, t-1]$ and $\vec{s} \in [0, t-1]^{|S|}$, the rank indicator $\rho_{S, d, \vec{s}}$ that $\vec{s}$ is the $d$-th tuple satisfying $\beta_{S, \vec{s}} = 1$ (for $S = \emptyset$, set $\rho_{\emptyset, 0, ()} = 1$ and $\rho_{\emptyset, d, ()} = 0$ for $d \ge 1$). Cost: $O_t(|\mathcal{S}|) = O_t(K^{t-1})$ gates, depth $2$.
2. For each $S \in \mathcal{S}$, $d \in [0, t-1]$, $c \in [0, K-1]$, and $s_c \in [0, t-1]$, compute:
   $$
   A_{S, d, c, s_c} = \begin{cases}
   \bigvee_{\vec{s} : s_a = s_c} \rho_{S, d, \vec{s}} & \text{if } c \text{ is the } a\text{-th element of } S, \\
   \bigvee_{\vec{s} \in [0, t-1]^{|S|}} \bigl(\rho_{S, d, \vec{s}} \wedge \beta_{S \cup \{c\},\, \mathrm{ins}(\vec{s}, c, s_c)}\bigr) & \text{if } c \notin S,
   \end{cases}
   $$
   where $\mathrm{ins}(\vec{s}, c, s_c)$ inserts $s_c$ into $\vec{s}$ at the sorted position of $c$ in $S \cup \{c\}$ (note $|S \cup \{c\}| \le t$, so $\beta_{S \cup \{c\}, \cdot}$ was computed in Step 2!). Cost: $O_t(|\mathcal{S}| \cdot K) = O_t(K^t) \le O_t(K^{t-1} M) = O_t(M^{\alpha_r})$ gates, depth $2$.
3. Multiplex across $S \in \mathcal{S}$:
   $$
   B_{d, c, s_c} = \bigvee_{S \in \mathcal{S}} \bigl(U_S \wedge A_{S, d, c, s_c}\bigr) \qquad (d \in [0, t-1],\, c \in [0, K-1],\, s_c \in [0, t-1]).
   $$
   When $d < m^*$, $B_{d, c, s_c} = 1$ for the unique $s_c \in [0, t-1]$ matching the $c$-th block of the $d$-th element of $W$; when $d \ge m^*$, $B_{d, c, s_c} = 0$ for all $c, s_c$. Cost: $O_t(K \cdot |\mathcal{S}|) = O_t(K^t) = O_t(M^{\alpha_r})$ gates, depth $2$.
4. Read out all $M$ bits (dropping the $Kb - M$ padding bits) for each $d \in [0, t-1]$:
   $$
   (v_d)_{c b + h} = \bigvee_{s_c = 0}^{t-1} \bigl(B_{d, c, s_c} \wedge (u_{c, s_c})_h\bigr) \qquad (c b + h < M),
   $$
   and set validity flag $\tilde{\chi}_d = H_{d+1} = [m^* \ge d + 1]$. Cost: $O_t(M)$ gates, depth $2$.
5. Sort $(v_0, \dots, v_{t-1})$ so the $m^*$ valid strings appear first in right-to-left lexicographic order followed by $t - m^*$ dummy $0^M$ strings: define the strict total order on $[0, t-1]$ by
   $$
   P_{d_1, d_2} :\Longleftrightarrow \bigl(\tilde{\chi}_{d_1} \wedge \tilde{\chi}_{d_2} \wedge (v_{d_1} <_{\mathrm{lex}} v_{d_2})\bigr) \vee \bigl(\tilde{\chi}_{d_1} \wedge \neg \tilde{\chi}_{d_2}\bigr) \vee \bigl(\neg \tilde{\chi}_{d_1} \wedge \neg \tilde{\chi}_{d_2} \wedge [d_1 < d_2]\bigr).
   $$
   Because $v_0, \dots, v_{m^*-1}$ are pairwise distinct, $P$ is a strict total order. Applying `6.tex` Lemma `L sort` with $P_{d_1, d_2}$ produces the exact required outputs $(u_s, \chi_s)_{s \in [0, t-1]}$ ($\chi_s = \tilde{\chi}_s$) in $O_t(M)$ gates and constant depth $O(1)$.

Summing across Steps 1–4, total size is $O_{t,r}(M^{\alpha_r})$ and total depth is $D_{t,r} = D_{t, r-1} + O(1)$. $\square$

*Proof of Theorem 2.* Let $\ell = \lceil \log(n+1) \rceil$. For $t = 1$, the $\ell$ distinct $\vee$-gates $g_h = \bigvee_{p \in [0,n-1],\, \bin_{\ell,h}(p) = 1} (w_p = 1)$ ($h \in [0, \ell-1]$, each replaced by a $1$-input $\vee$-gate wired to $(0, \emptyset)$ if its index set is empty, e.g., when $n = 1$) directly form a valid $n$-circuit in the sense of Definition `D Circuit` with $G_{out} = \{g_0, \dots, g_{\ell-1}\}$, size $|G_1| = \ell = O(\log n)$, and depth $1$ (no Lemma 2.1 buffer layer needed). For $t \ge 2$ and $n < t$, output $t\ell$ distinct $1$-input $\vee$-gates wired to $(0, \emptyset)$ (size $t\ell$, depth $1$). For $t \ge 2$ and $n \ge t$, apply Theorem 4.4 to $M = \ell$ and $\Phi(p) = \bin_\ell(p)$: since $|P(w)| = t$ and $\bin_\ell$ is injective on $[0, n-1]$, we have $m^* = t$, and compiling to Definition `D Circuit` via Lemma 2.1 gives size $O_{t,r}((\log n)^{1 + \frac{t-1}{r+t-2}})$ and depth $O_{t,r}(1)$. Given any $\varepsilon > 0$ and $t \ge 2$, taking $r = \lceil (t-1)/\varepsilon \rceil$ gives $\frac{t-1}{r+t-2} \le \frac{t-1}{r} \le \varepsilon$, yielding size $O_{t,\varepsilon}((\log n)^{1+\varepsilon})$ and constant depth $O_{t,\varepsilon}(1)$. $\square$

---

## 5. Proofs of Corollaries 1 and 2: Transfer to All Regular Languages in $\SIZE(o(n))$

To make the transfer from Theorems 1 and 2 to all regular languages in $\SIZE(o(n))$ completely self-contained, we explicitly verify that the numerical predicates in $\{<, +\omega\}$ lie in $\mathrm{num}[O(m), O(1)]$ (as used in `3.tex` L1473–1477 and L1703–1715).

**Lemma 5.1 ($\{<, +, =\}$ in linear size and constant depth).** On $m$-bit LSB-first binary inputs $x, y \in \{0,1\}^m$:
1. The equality predicate $x = y$ and strict order predicate $x < y$ are computable in size $O(m)$ and depth $\le 4$.
2. For every fixed constant $j \in \mathbb{N}$, the successor predicate $x + j = y$ (exact integer addition without overflow modulo $2^m$) is computable in size $O_j(m)$ and constant depth $\le 7$.

*Proof.*
**(1)** Compute $e_r = (x_r \wedge y_r) \vee (\neg x_r \wedge \neg y_r)$ for each $r \in [0, m-1]$ ($O(m)$ gates, depth $2$). Then $(x = y) \equiv \bigwedge_{r=0}^{m-1} e_r$ (depth $3$), and
$$
(x < y) \equiv \bigvee_{k=0}^{m-1} \left(\neg x_k \wedge y_k \wedge \bigwedge_{r=k+1}^{m-1} e_r\right)
$$
uses $m$ unbounded fan-in AND gates and $1$ OR gate above $e_r$ (total size $O(m)$, depth $4$).

**(2)** If $j = 0$, this is equality from (1). For fixed $j \ge 1$, let $q = \lceil \log(j+1) \rceil \ge 1$. If $m \le q$, evaluate $x + j = y$ by a truth table of size $O_j(1)$ and depth $2$. If $m > q$, the low $q$ bits $x_{<q} = (x_0, \dots, x_{q-1})$ satisfy $0 \le \mathrm{val}(x_{<q}) + j < 2^q + 2^q = 2^{q+1}$, so adding $j$ to $x_{<q}$ produces $q$ sum bits $s_0, \dots, s_{q-1}$ and a single carry bit $c_q \in \{0,1\}$ into bit $q$; compute all $q + 1$ bits (dual-rail) by truth tables over $(x_0, \dots, x_{q-1})$ in $O_j(1)$ gates and depth $2$. Since bit $r$ of $j$ is $0$ for all $r \ge q$, the carry $c_k \in \{0,1\}$ into every position $k \in [q, m]$ is given exactly by
$$
c_k = c_q \wedge \bigwedge_{r=q}^{k-1} x_r \qquad (k \in [q, m]),
$$
computed dual-rail for all $k \in [q, m]$ in $2(m - q + 1)$ unbounded fan-in gates and depth $+1$ (depth $\le 3$). For each $k \in [q, m-1]$, compute $s_k = x_k \oplus c_k$ ($O(m)$ gates, depth $\le 5$). Finally, $x + j = y$ holds iff there is no carry out of bit $m-1$ ($\neg c_m$) and $s_k = y_k$ for all $k \in [0, m-1]$:
$$
(x + j = y) \equiv \neg c_m \wedge \bigwedge_{k=0}^{m-1} \bigl((s_k \vee \neg y_k) \wedge (\neg s_k \vee y_k)\bigr)
$$
(since $s_k$ and $\neg s_k$ have depth $\le 5$, each clause $(s_k \vee \neg y_k)$ and $(\neg s_k \vee y_k)$ has depth $\le 6$, and the single outer conjunction has depth $\le 7$; total size $O_j(m)$, and compiling to `D Circuit` via Lemma 2.1 yields depth $\le 8$). $\square$

*Proof of Corollaries 1 and 2.* Let $L \subseteq \Sigma^+$ be any regular language in $\SIZE(o(n))$. By Theorem `T log main` (`3.tex` L1161–1182, $(3) \Rightarrow (8)$), $L$ is defined by a sentence $\varphi \in \calL^1[\calB_{[<, +\omega]}, \Sigma, <, +\omega, \mathrm{mod}, \min, \max]$. Following `3.tex` L1481–1545 and L1703–1715 verbatim:
1. By Remark `remark:sentence-free`, $\varphi$ is a finite Boolean combination of atomic sentences (hardwired in constant size and depth $\le 1$) and formulas $\psi = Q x_0 \dots x_{k-1} [\phi_0(x_0), \dots, \phi_{k-1}(x_{k-1})]$, where $Q \in \calB_{[<, +\omega]}$ is $t$-bounded (defined by a fixed quantifier-free formula $\chi(x_0, \dots, x_{k-1})$ over $\{<, +\omega, =\}$).
2. Conditioning on the finite set $\Delta(C)$ of letter types over the constants $C$ in $\psi$, each unary subformula $\phi_i(x_i)$ has characteristic set $\phi_i^w = \bigcup_{j \in J} \{p \in o_{i,j}^w \mid w_p \in \Gamma_{i,j}\}$ for mutually exclusive, exhaustive numerical predicates $o_{i,j}$ (`3.tex` L1508–1517). For each fixed input length $n$, each position $p \in [0, n-1]$ satisfies a unique $o_{i, j(p)}$, so the characteristic bit $\mathbf{1}_{p \in \phi_i^w}$ is directly the input gate $(p, \Gamma_{i, j(p)}) \in G_0$ (and its negation is $(p, \Sigma \setminus \Gamma_{i, j(p)}) \in G_0$), with zero gates and zero depth.
3. $\psi$ holds on $w$ iff either (1) $\phi_i^w = \emptyset$ for some $i \in [0, k-1]$ (depth $2$, size $O(k)$), or (2) for every $i \in [0, k-1]$, $1 \le |\phi_i^w| < t$ and $\bar{v} \models \chi$ for all $\bar{v} \in \prod_{i=0}^{k-1} \phi_i^w$.
4. For each $i \in [0, k-1]$ and $r \in [1, t-1]$, exact cardinality $C_i^r := [|\phi_i^w| = r]$ is checked directly on the characteristic input gates $(p, \Gamma_{i, j(p)})$ via Friedman's $([0, n-1], r)$- and $([0, n-1], r+1)$-schemes (`6.tex` Proposition 6.3) in size $O(\log n)$ and depth $O(1)$.
5. For each cardinality tuple $(r_0, \dots, r_{k-1}) \in [1, t-1]^k$ (finitely many), apply the circuit of Theorem 1 (for Corollary 1) or Theorem 2 (for Corollary 2) to each characteristic input $\mathbf{1}_{\phi_i^w}$ to compute the $\ell$-bit binary positions of all $r_i$ elements of $\phi_i^w$, and evaluate $\chi(\bar{v})$ on each of the $\prod_{i=0}^{k-1} r_i \le (t-1)^k = O_\psi(1)$ tuples $\bar{v}$ using Lemma 5.1 (size $O(\log n)$ and constant depth per atomic predicate). Disjoining over all $(r_0, \dots, r_{k-1}) \in [1, t-1]^k$ guarded by $\bigwedge_{i=0}^{k-1} C_i^{r_i}$, taking the finite Boolean combination for $\varphi$, and compiling to `D Circuit` via Lemma 2.1 gives:
   - **Corollary 1:** $L \in \SIZEDEPTH(O(\log n \log\log n), O(\log\log n))$.
   - **Corollary 2:** $L \in \SIZEDEPTH(O((\log n)^{1+\varepsilon}), O(1))$ for every $\varepsilon > 0$. $\square$

*(Remark: The same argument immediately improves Theorem `T log main`(10) $\Rightarrow$ (2): every language—not necessarily regular—definable in $\calL^1[\calB_{\mathrm{num}[O(m\log m), O(\log m)]}, \Sigma, \mathrm{arb}]$ belongs to $\SIZEDEPTH(O(\log n \log\log n), O(\log\log n))$, and every language definable in $\calL^1[\calB_{\mathrm{num}[O(m^{1+\varepsilon}), O(1)]}, \Sigma, \mathrm{arb}]$ belongs to $\SIZEDEPTH(O((\log n)^{1+\varepsilon}), O(1))$.)*

---

## 6. Exact Verification Summary (`verify.py`)

The accompanying exact-arithmetic script `targets/goller-2611.03615-occ-log/verify.py` (zero floating-point arithmetic; prints `PASS`/`FAIL`) mechanically verifies all components of the proof:
1. **Suite 1 (Exact rational probabilistic bounds):** Verifies all inequalities in Lemmas 3.1, 3.2, and 4.3 using `fractions.Fraction` and `math.comb`.
2. **Suite 2 (Explicit bottom-up codes $C_i$ and amplified codes $E_{b_i}$):** Constructs explicit deterministic transition maps $\Psi_1, \Psi_2, \Psi_3$ ($b_i = 1, 2, 4, 8$) and exhaustively verifies $\min_{u \neq 0} |C_i(u)|_1 \ge \frac{1}{4} M_i$ and the exact agreement bound of Lemma 3.2 for $t \in \{2, 3, 4\}$.
3. **Suite 3 (Literal `D Circuit` construction & exhaustive simulation for Theorem 1):** Builds strict Definition `D Circuit` DAGs (only `AND`/`OR` in $G_1$, no parallel wires, verified acyclicity, exact `G_out`, exact $|G_1|$ and depth $\le 10k + 3$) and exhaustively simulates every valid $|w|_1 = t$ input for $(n, t) \in \{(1,1), (3,2), (8,2), (16,2), (32,2), (12,3), (16,3), (8,4)\}$.
4. **Suite 4 (Literal `D Circuit` construction & exhaustive simulation for Theorem 2):** Verifies the exact rational recursion for $\alpha_r, \gamma_r$ across $t \in [2, 6], r \in [1, 10]$, and builds/exhaustively simulates strict `D Circuit` level-$r=2$ constant-depth instances for $(n, t) \in \{(16,2), (32,2), (10,3)\}$.
5. **Suite 5 (Literal `D Circuit` for $<$, $+j$, and end-to-end regular language $L_3 = c^* a c^* b c^* a c^*$):** Exhaustively verifies `<` and `+j` ($j \in \{0,1,2,3,5\}$) on all $2^\ell \times 2^\ell$ LSB-first bit-string pairs ($\ell = 4, 5$) with depth $\le 8$, and builds an end-to-end `D Circuit` for $L_3$ verified exhaustively on all $3^6 = 729$ words in $\{a,b,c\}^6$.
6. **Suite 6 (Exact size/depth recurrences):** Checks the exact closed-form size and depth recurrences of Lemma 3.4 for $k = 0, \dots, 20$.
