# Refutation of Question `question:1p1` (`arXiv:1102.3151v2`, `multivalued-mscs-arxiv.tex` `L716–719`)

**Verdict:** **NO ($1 \in \mathfrak{P}_1$ is unconditionally meet-reducible).**

We construct an explicit minimal pair $(\mathbf{f}, \mathbf{g})$ in $\mathfrak{P}_1$ (`L660–675`) with **$\mathbf{f} > 1$**, **$\mathbf{g} > 1$**, and **$\mathbf{f} \oplus \mathbf{g} = 1$**, giving an unconditional negative answer to `Question~\ref{question:1p1}` (`L718`).

We provide **two** explicit total, single-valued constructions over $\{0, 1\}^*$:
- **Construction A (1-bit outputs `{0, 1}` with $\mathrm{EXP}$-decidable graphs):** Works even under the restriction to single-bit total functions with computably decidable graphs (cf. `Theorem 681` at `L681–707`).
- **Construction B (padded unary outputs with linear-time decidable graphs):** Works even under the restriction to total functions whose graphs are decidable in linear time $O(|x| + |u|)$ (cf. `Footnote L723`).

Both constructions rely on the alternating exponential tower $t_0 := 2$, $t_{k+1} := 2^{t_k}$ ($k \ge 0$), and work for **any** polynomial-time pairing function $\langle \cdot, \cdot \rangle \in \mathcal{P}_1$ whose projections $\pi_1, \pi_2$ are polynomial-time computable (`L141`, `L283`, `L660`).

---

## 1. Tower Preliminaries and Pairing Length Bounds

Define the fast-growing integer sequence $\{t_k\}_{k \ge 0}$ recursively by:
$$t_0 := 2, \qquad t_{k+1} := 2^{t_k} \quad (k \ge 0),$$
so $t_0 = 2, t_1 = 4, t_2 = 16, t_3 = 65536, t_4 = 2^{65536}, \dots$.

### Lemma 1 (Sublinear-time tower recognition)
Given any string $x \in \{0, 1\}^*$ of length $n = |x|$, one can decide whether $n \in \{t_k : k \ge 0\}$ (and if so, compute the exact index $k$ and parity $k \bmod 2$) in $O((\log n)^2) \subseteq O(n)$ deterministic time.

*Proof.* Compute $b := \lfloor \log_2 n \rfloor$ (for $n \ge 1$; if $n < 2$ output `False`). Initialize $\mathrm{cur} := 2$ and $k := 0$. While $\mathrm{cur} < n$: if $\mathrm{cur} > b$, halt and output `False` (since $2^{\mathrm{cur}} \ge 2^{b+1} > n$); otherwise replace $\mathrm{cur} \leftarrow 2^{\mathrm{cur}} \le n$ and increment $k \leftarrow k + 1$. When the loop exits, $\mathrm{cur} \le n$, so output `True` (with $k$) iff $\mathrm{cur} = n$. Every intermediate integer has at most $\lfloor \log_2 n \rfloor + 1$ bits, and at most $\log^* n + 1$ iterations occur, giving $O((\log n)^2)$ bit operations. $\square$

### Lemma 2 (Inverse polynomial bound on pairing projections)
Let $\langle \cdot, \cdot \rangle : \{0, 1\}^* \times \{0, 1\}^* \to \{0, 1\}^*$ be any polynomial-time pairing in $\mathcal{P}_1$ with polynomial-time computable projections $\pi_1, \pi_2 \in \mathcal{P}_1$ satisfying $\pi_1(\langle x, y \rangle) = x$ and $\pi_2(\langle x, y \rangle) = y$ for all $x, y \in \{0, 1\}^*$. Then there exist constants $C_0, d_0 \ge 1$ such that for all $x, y \in \{0, 1\}^*$,
$$|x| \le C_0(|\langle x, y \rangle| + 1)^{d_0} \qquad \text{and} \qquad |y| \le C_0(|\langle x, y \rangle| + 1)^{d_0}.$$
(For standard linear pairings such as bit-doubling $x \mapsto \tilde{x}01y$ or Cantor binary pairing, $|x| + |y| = O(|\langle x, y \rangle|)$.)

*Proof.* Because $\pi_1$ and $\pi_2$ run in polynomial time on input $z = \langle x, y \rangle$, their output lengths $|x| = |\pi_1(z)|$ and $|y| = |\pi_2(z)|$ are bounded by their respective running times, hence by a common polynomial $C_0(|z| + 1)^{d_0}$. $\square$

---

## 2. Construction B (Total, Single-Valued, Linear-Time Decidable Graphs)

Define two total, single-valued functions $f_{\mathrm{pad}}, g_{\mathrm{pad}} : \{0, 1\}^* \rightrightarrows \{0, 1\}^*$ by:
$$f_{\mathrm{pad}}(x) := \begin{cases} \{0^{2^{|x|}}\} & \text{if } |x| = t_{2i} \text{ for some } i \ge 0, \\ \{0\} & \text{otherwise,} \end{cases} \qquad g_{\mathrm{pad}}(y) := \begin{cases} \{0^{2^{|y|}}\} & \text{if } |y| = t_{2j+1} \text{ for some } j \ge 0, \\ \{0\} & \text{otherwise.} \end{cases}$$

### Theorem 1 (`Question~\ref{question:1p1}` is false with linear-time decidable graphs)
1. **Total & Linear-Time Decidable Graphs:** Both $f_{\mathrm{pad}}$ and $g_{\mathrm{pad}}$ are total ($\dom = \{0,1\}^*$, hence nonzero in $\mathfrak{P}_1$), single-valued, and their graphs $\{(x, u) : u \in f_{\mathrm{pad}}(x)\}$ and $\{(y, v) : v \in g_{\mathrm{pad}}(y)\}$ are decidable in deterministic time $O(|x| + |u|)$ and $O(|y| + |v|)$, respectively.
2. **Hardness ($\mathbf{f}_{\mathrm{pad}} > 1$ and $\mathbf{g}_{\mathrm{pad}} > 1$):** Neither $f_{\mathrm{pad}}$ nor $g_{\mathrm{pad}}$ admits a polynomial-time computable choice function (`Prop~\ref{proppolytype1bottom}`, `L674`).
3. **Collapse at the Meet ($\mathbf{f}_{\mathrm{pad}} \oplus \mathbf{g}_{\mathrm{pad}} = 1$):** The meet $(f_{\mathrm{pad}} \oplus g_{\mathrm{pad}})(\langle x, y \rangle) = 0 f_{\mathrm{pad}}(x) \cup 1 g_{\mathrm{pad}}(y)$ (`L426`, `L604`) admits a polynomial-time computable choice function $I_{\mathrm{pad}} \in \mathcal{P}_1$, so $\mathbf{f}_{\mathrm{pad}} \oplus \mathbf{g}_{\mathrm{pad}} = 1$ in $\mathfrak{P}_1$.

*Proof.*
1. **Graph decidability:** Given $(x, u)$, run Lemma 1 on $|x|$ in $O(|x|)$ time. If $|x|$ is not an even tower $t_{2i}$, accept iff $u = 0$. If $|x| = t_{2i}$, check in $O(|u| + |x|)$ time that $|u| \ge 2$, $|u|$ is a power of $2$, $\log_2 |u| = |x|$ (via bit-length of $|u|$), and every symbol of $u$ is `0`. The case of $g_{\mathrm{pad}}$ is identical with odd $2j + 1$.
2. **No poly-time choice function:** Suppose $c \in \mathcal{P}_1$ computed a choice function for $f_{\mathrm{pad}}$ within time $C(|x| + 1)^d$ ($C, d \ge 1$). Choosing $i$ large enough that $2^{t_{2i}} > C(t_{2i} + 1)^d$, the unique valid output $0^{2^{t_{2i}}} \in f_{\mathrm{pad}}(0^{t_{2i}})$ has length exceeding $c$'s runtime bound, a contradiction. By `Prop~\ref{proppolytype1bottom}` (`L674`), since $1$ is the least element of $\mathfrak{P}_1 \setminus \{0\}$, $\mathbf{f}_{\mathrm{pad}} \neq 1$ gives $\mathbf{f}_{\mathrm{pad}} > 1$. The proof for $\mathbf{g}_{\mathrm{pad}} > 1$ on $0^{t_{2j+1}}$ is symmetric.
3. **Poly-time choice function for $f_{\mathrm{pad}} \oplus g_{\mathrm{pad}}$:** On any input $z = \langle x, y \rangle \in \dom(f_{\mathrm{pad}} \oplus g_{\mathrm{pad}})$, compute $x := \pi_1(z)$ and $y := \pi_2(z)$ in $\mathrm{poly}(|z|)$ time, and run Lemma 1 on $|x|$ and $|y|$:
   - If $|x|$ is not of the form $t_{2i}$, output `00` ($\in 0 f_{\mathrm{pad}}(x)$).
   - Else if $|y|$ is not of the form $t_{2j+1}$, output `10` ($\in 1 g_{\mathrm{pad}}(y)$).
   - Else $|x| = t_{2i}$ and $|y| = t_{2j+1}$ for integers $i, j \ge 0$ of distinct indices $2i \neq 2j + 1$:
     - If $2i < 2j + 1$, then $2i + 1 \le 2j + 1$, hence $2^{|x|} = 2^{t_{2i}} = t_{2i+1} \le t_{2j+1} = |y|$. By Lemma 2, $2^{|x|} \le |y| \le C_0(|z| + 1)^{d_0}$, so outputting $0 \, 0^{2^{|x|}} \in 0 f_{\mathrm{pad}}(x)$ takes $\mathrm{poly}(|z|)$ time.
     - If $2j + 1 < 2i$, then $2j + 2 \le 2i$, hence $2^{|y|} = 2^{t_{2j+1}} = t_{2j+2} \le t_{2i} = |x|$. By Lemma 2, $2^{|y|} \le |x| \le C_0(|z| + 1)^{d_0}$, so outputting $1 \, 0^{2^{|y|}} \in 1 g_{\mathrm{pad}}(y)$ takes $\mathrm{poly}(|z|)$ time.

By `Prop~\ref{proppolytype1bottom}` (`L674`), $I_{\mathrm{pad}} \in \mathcal{P}_1$ witnesses $\mathbf{f}_{\mathrm{pad}} \oplus \mathbf{g}_{\mathrm{pad}} = 1$, while by `Lemma~\ref{defoplus}` (`L426`), $\mathbf{f}_{\mathrm{pad}} \oplus \mathbf{g}_{\mathrm{pad}} = \inf_{\le_m^p}\{\mathbf{f}_{\mathrm{pad}}, \mathbf{g}_{\mathrm{pad}}\}$. Thus $1 \in \mathfrak{P}_1$ is not meet-irreducible. $\square$

---

## 3. Construction A (1-Bit Outputs `{0, 1}` with Computably Decidable Graphs)

To rule out the possibility that meet-reducibility relies on super-polynomial output lengths (cf. `Theorem 681` `L681–707`, which restricts to multivalued functions with computably decidable graphs), we give a second unconditional minimal pair $(f_1, g_1)$ whose values lie in $\{0, 1\}$.

Fix an effective enumeration $\{(T_r, c, m)\}_{i \in \mathbb{N}}$ via a computable bijection $i \leftrightarrow \langle r, c, m \rangle$, where $T_r$ is the $r$-th deterministic Turing transducer, $c \ge 1$ is a polynomial clock exponent, and $m \in \mathbb{N}$ is a padding parameter. For any string $x \in \{0, 1\}^*$, let $U_{\mathrm{sim}}(r, c, x, B)$ denote running a fixed universal Turing machine simulating $T_r(x)$ with clock $(|x| + 2)^c$ for at most $B$ universal simulation steps: if the simulation completes within $B$ universal steps and outputs $b \in \{0, 1\}$, $U_{\mathrm{sim}}$ returns $b$; otherwise it returns `TIMEOUT`.

Define total single-valued functions $f_1, g_1 : \{0, 1\}^* \to \{0, 1\}$ by:
- On $x$ with $|x| = t_{2i}$ (`i >= 0`), let $\langle r, c, m \rangle = i$ and set $b := U_{\mathrm{sim}}(r, c, x, 2^{|x|})$; define $f_1(x) := \{1 - b\}$ if $b \in \{0, 1\}$, and $\{0\}$ on `TIMEOUT`. On all other $x$, $f_1(x) := \{0\}$.
- On $y$ with $|y| = t_{2j+1}$ (`j >= 0`), let $\langle r, c, m \rangle = j$ and set $b := U_{\mathrm{sim}}(r, c, y, 2^{|y|})$; define $g_1(y) := \{1 - b\}$ if $b \in \{0, 1\}$, and $\{0\}$ on `TIMEOUT`. On all other $y$, $g_1(y) := \{0\}$.

### Theorem 2 (`Question~\ref{question:1p1}` is also false for 1-bit decidable-graph functions)
1. Both $f_1$ and $g_1$ are total, single-valued, $\{0,1\}$-valued, and have computably decidable graphs (in $\mathrm{DTIME}(2^{O(n)})$).
2. $\mathbf{f}_1 > 1$ and $\mathbf{g}_1 > 1$ unconditionally: for every polynomial-time function $h : \{0, 1\}^* \to \{0, 1\}$, let $(T_r, c)$ compute $h$ in at most $(|x| + 2)^c$ steps; since universal simulation overhead for fixed $T_r$ is polynomial in $(|x| + 2)^c$ (say $C_r (|x| + 2)^{2c}$ steps), choosing $m$ large enough so $i = \langle r, c, m \rangle$ satisfies $C_r (t_{2i} + 2)^{2c} < 2^{t_{2i}}$ guarantees $U_{\mathrm{sim}}$ returns $h(0^{t_{2i}})$ without `TIMEOUT`, so $f_1(0^{t_{2i}}) = \{1 - h(0^{t_{2i}})\} \neq \{h(0^{t_{2i}})\}$. Identically for $g_1$ at $0^{t_{2j+1}}$.
3. $\mathbf{f}_1 \oplus \mathbf{g}_1 = 1$: on input $z = \langle x, y \rangle$, the exact algorithm of Theorem 1(3) checks $|x| = t_{2i}$ and $|y| = t_{2j+1}$; when both hold, the smaller tower parameter $s \in \{|x|, |y|\}$ satisfies $2^s \le \max(|x|, |y|) \le C_0(|z| + 1)^{d_0}$, so executing the $2^s$-step clocked simulation $U_{\mathrm{sim}}$ takes $O(2^s \cdot \mathrm{poly}(s)) = \mathrm{poly}(|z|)$ time and computes the exact answer in $0 f_1(x) \cup 1 g_1(y)$. $\square$

*(Remark: Requiring **simultaneously** polynomial-time decidable graphs and polynomially length-bounded outputs places total search problems inside $\mathrm{FNP}$, where $\mathbf{a} > 1$ is equivalent to $\mathrm{P} \neq \mathrm{NP}$ and thus unprovable unconditionally by known barriers; Theorems 1 and 2 establish unconditional refutations in every unconditional setting covered by $\mathfrak{P}_1$.)*
