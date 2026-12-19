# Proof: $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$ and $\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$

**Resolves:** Two of the four explicitly listed open separations in Tomoyuki Yamakami, *"The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata"*, `arXiv:1007.3021v1` (*IJFCS* **21**(6):941–962, 2010, `doi:10.1142/s0129054110007659`), **Section 7 (*Brief Discussion*, lines 1182–1184)**:
1. **$\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$** (in fact, **$\mathrm{1\text{-}PLIN} \nsubseteq \mathrm{REG/Rn}$**), via $\mathrm{MAJ} := \{x \in \{0, 1\}^* : \#_1(x) > \#_0(x)\}$.
2. **$\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$** (in fact, **$\mathrm{CFL} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$**), via $\overline{\mathrm{Dup}} := \{0, 1\}^* \setminus \{ww : w \in \{0, 1\}^*\}$.

*(Scope note: Does NOT resolve the other two listed separations $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$ and $\mathrm{REG/Rn} \nsubseteq \mathrm{1\text{-}PLIN/lin}$, nor the parenthetical strengthening $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{CFL/Rn}$.)*

---

## 1. Theorem 1: $\mathrm{1\text{-}PLIN} \nsubseteq \mathrm{REG/Rn}$ (hence $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$)

Define $\mathrm{MAJ} := \{x \in \{0, 1\}^* : \#_1(x) > \#_0(x)\}$.

### Step 1.1: $\mathrm{MAJ} \in \mathrm{1\text{-}PLIN} \subseteq \mathrm{1\text{-}PLIN/lin}$
Recall from `arXiv:1007.3021v1` §2 (L441–463) that a language $L$ lies in $\mathrm{1\text{-}PLIN}$ if there exists a linear-time 1PTM $M$ with rational transition probabilities (and endmarkers $\cent, \dollar$) such that for every input $x$, $p_{\mathrm{acc}}(x) > 1/2$ if $x \in L$, and $p_{\mathrm{acc}}(x) \le 1/2$ (i.e., $p_{\mathrm{rej}}(x) \ge 1/2$) if $x \notin L$.

Construct the explicit $6$-state rational 1PFA (a special case of a linear-time 1PTM!) over $\{0, 1\}$ with state set $Q = \{q_+, q_-, q_c, q_{\mathrm{sink}}, q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, start state $q_c$, accepting set $F = \{q_{\mathrm{acc}}\}$, and transition probabilities in $\{0, \frac{1}{2}, 1\}$:
- On $\cent$: identity (all states remain in place with probability $1$).
- On $0$:
  - $q_+ \mapsto \frac{1}{2} q_+ + \frac{1}{2} q_{\mathrm{sink}}$; $\quad q_- \mapsto \frac{1}{2} q_- + \frac{1}{2} q_{\mathrm{sink}}$;
  - $q_c \mapsto \frac{1}{2} q_- + \frac{1}{2} q_c$; $\quad q_{\mathrm{sink}}, q_{\mathrm{acc}}, q_{\mathrm{rej}}$ stay put with probability $1$.
- On $1$:
  - $q_+ \mapsto \frac{1}{2} q_+ + \frac{1}{2} q_{\mathrm{sink}}$; $\quad q_- \mapsto \frac{1}{2} q_- + \frac{1}{2} q_{\mathrm{sink}}$;
  - $q_c \mapsto \frac{1}{2} q_+ + \frac{1}{2} q_c$; $\quad q_{\mathrm{sink}}, q_{\mathrm{acc}}, q_{\mathrm{rej}}$ stay put with probability $1$.
- On $\dollar$:
  - $q_+ \mapsto q_{\mathrm{acc}}$; $\quad q_- \mapsto q_{\mathrm{rej}}$; $\quad q_c, q_{\mathrm{sink}} \mapsto \frac{1}{2} q_{\mathrm{acc}} + \frac{1}{2} q_{\mathrm{rej}}$; $\quad q_{\mathrm{acc}}, q_{\mathrm{rej}}$ stay put with probability $1$.

Every transition row clearly sums to $1$ and uses only rational entries in $\{0, \frac{1}{2}, 1\}$. Let $(p_+(x), p_-(x), p_c(x), p_{\mathrm{sink}}(x), 0, 0)$ be the state distribution after reading $\cent x$. We claim by induction on $|x|$ that:
$$p_c(x) = 2^{-|x|} \qquad \text{and} \qquad p_+(x) - p_-(x) = 2^{-|x|} \big(\#_1(x) - \#_0(x)\big).$$
- *Base ($x = \lambda$):* $p_c(\lambda) = 1 = 2^0$ and $p_+(\lambda) - p_-(\lambda) = 0 = 2^0(0 - 0)$.
- *Step ($x \mapsto x b$, $b \in \{0, 1\}$):* $p_c(xb) = \frac{1}{2} p_c(x) = 2^{-(|x|+1)}$. If $b = 1$, then $p_+(xb) = \frac{1}{2} p_+(x) + \frac{1}{2} p_c(x)$ and $p_-(xb) = \frac{1}{2} p_-(x)$, so $p_+(xb) - p_-(xb) = \frac{1}{2}(p_+(x) - p_-(x) + p_c(x)) = 2^{-(|x|+1)}(\#_1(x) - \#_0(x) + 1)$. If $b = 0$, symmetrically $p_+(xb) - p_-(xb) = \frac{1}{2}(p_+(x) - p_-(x) - p_c(x)) = 2^{-(|x|+1)}(\#_1(x) - \#_0(x) - 1)$.

Since $p_+(x) + p_-(x) + p_c(x) + p_{\mathrm{sink}}(x) = 1$, upon reading $\dollar$ we obtain:
$$p_{\mathrm{acc}}(x) = p_+(x) + \frac{1}{2}\big(p_c(x) + p_{\mathrm{sink}}(x)\big) = p_+(x) + \frac{1}{2}\big(1 - p_+(x) - p_-(x)\big) = \frac{1}{2} + \frac{\#_1(x) - \#_0(x)}{2^{|x|+1}}.$$
Hence $p_{\mathrm{acc}}(x) > 1/2 \iff \#_1(x) > \#_0(x) \iff x \in \mathrm{MAJ}$, and $p_{\mathrm{acc}}(x) \le 1/2 \iff x \notin \mathrm{MAJ}$ (note also $x = \lambda$ gives $p_{\mathrm{acc}}(\lambda) = 1/2$, rejecting as required). Therefore $\mathrm{MAJ} \in \mathrm{1\text{-}PLIN} \subseteq \mathrm{1\text{-}PLIN/lin}$.

*(Remark: the exact same $6$-state 1PFA accepts $\mathrm{Equal} = \{x \in \{0, 1\}^* : \#_1(x) = \#_0(x)\}$ with probability exactly $1/2$, placing $\mathrm{Equal} \in \mathrm{1\text{-}C_=LIN}$.)*

### Step 1.2: $\mathrm{MAJ} \notin \mathrm{REG/Rn}$
Assume for contradiction that $\mathrm{MAJ} \in \mathrm{REG/Rn}$. By Yamakami's Yao-minimax characterization (`arXiv:1007.3021v1`, Lemma `\ref{minmax-average}`, L1097–1105), there exist a 1DFA $M = (Q, \{0, 1\} \times \Gamma, \delta, q_0, F)$ (with endmarkers $\cent, \dollar$), an advice alphabet $\Gamma$, and an error bound $\varepsilon \in [0, 1/2)$ such that for every probability ensemble $\{\mu_n\}_{n \in \mathbb{N}}$ over $\{0, 1\}^*$, there exists an advice function $h : \mathbb{N} \to \Gamma^*$ with $|h(n)| = n$ satisfying
$$\Pr_{x \sim \mu_n}\!\left[M\!\left(\left[\begin{smallmatrix} x \\ h(n) \end{smallmatrix}\right]\right) = \mathrm{MAJ}(x)\right] \ge 1 - \varepsilon \qquad \text{for all } n \in \mathbb{N}.$$

Let $w := |Q| \ge 1$ be the constant number of states of $M$. For every integer $n \ge 256$, set
$$k_n := \lceil n^{1/4} \rceil \ge 4, \qquad \delta_n := \frac{1}{k_n} \in (0, 1/4], \qquad \epsilon_n := 2\delta_n \in (0, 1/2].$$
Note that since $k_n \le n^{1/4} + 1 \le 2 n^{1/4}$, we have
$$\frac{1}{4 n \delta_n^2} = \frac{k_n^2}{4n} \le \frac{1}{\sqrt{n}}, \qquad \text{and} \qquad \epsilon_n = \frac{2}{k_n} \le \frac{2}{n^{1/4}}.$$
Let $X_{\delta}^n$ denote $n$ i.i.d. bits over $\{0, 1\}$ with $\Pr[X_i = 1] = \frac{1 + \delta}{2}$ (expectation $\delta$ when encoded in $\{-1, 1\}$ via $b \mapsto 2b - 1$). Define the balanced mixture ensemble
$$\mu_n := \frac{1}{2} X_{\epsilon_n}^n + \frac{1}{2} X_{-\epsilon_n}^n$$
(and set $\mu_n$ arbitrarily, e.g., uniform, for $n < 256$).

**Chebyshev tail bound.** Under $x \sim X_{\epsilon_n}^n$, the Hamming weight $S = \#_1(x)$ has mean $\mathbb{E}[S] = n(\frac{1}{2} + \delta_n)$ and variance $\mathrm{Var}(S) = n(\frac{1}{4} - \delta_n^2) \le \frac{n}{4}$. Hence
$$\Pr_{x \sim X_{\epsilon_n}^n}[x \notin \mathrm{MAJ}] = \Pr[S \le n/2] \le \Pr[|S - \mathbb{E}[S]| \ge n \delta_n] \le \frac{\mathrm{Var}(S)}{n^2 \delta_n^2} \le \frac{1}{4 n \delta_n^2} \le \frac{1}{\sqrt{n}}.$$
Symmetrically, under $x \sim X_{-\epsilon_n}^n$, $\mathbb{E}[S] = n(\frac{1}{2} - \delta_n)$ and $\mathrm{Var}(S) \le \frac{n}{4}$, so
$$\Pr_{x \sim X_{-\epsilon_n}^n}[x \in \mathrm{MAJ}] = \Pr[S > n/2] \le \Pr[|S - \mathbb{E}[S]| \ge n \delta_n] \le \frac{1}{4 n \delta_n^2} \le \frac{1}{\sqrt{n}}.$$

**Reduction to a width-$w$ read-once branching program.** Fix any $n \ge 256$ and the advice string $y := h(n) \in \Gamma^n$ provided by Lemma `\ref{minmax-average}`. Because $y$ is fixed, the function $B_n : \{0, 1\}^n \to \{0, 1\}$ defined by $B_n(x) := M(\left[\begin{smallmatrix} x \\ y \end{smallmatrix}\right])$ is computed by a deterministic layered read-once branching program (ROBP) of **length $n$** and **width $w = |Q|$**: layer $0$ starts at the unique state $\delta(q_0, \cent)$, layer $i \in \{1, \dots, n\}$ transitions via $f_i(q, b) := \delta(q, \left[\begin{smallmatrix} b \\ y_i \end{smallmatrix}\right])$, and layer $n$ outputs $1$ iff $\delta(q, \dollar) \in F$.

By Lemma `\ref{minmax-average}` and the union bound with the Chebyshev tail bounds:
$$\Pr_{x \sim X_{\epsilon_n}^n}[B_n(x) = 0] + \Pr_{x \sim X_{-\epsilon_n}^n}[B_n(x) = 1] \le 2\Pr_{x \sim \mu_n}[B_n(x) \neq \mathrm{MAJ}(x)] + \frac{2}{\sqrt{n}} \le 2\varepsilon + \frac{2}{\sqrt{n}}.$$
Therefore (since $\Pr_{X_{\epsilon_n}^n}[B_n = 1] = 1 - \Pr_{X_{\epsilon_n}^n}[B_n = 0]$),
$$\big|\mathbb{E}[B_n(X_{\epsilon_n}^n)] - \mathbb{E}[B_n(X_{-\epsilon_n}^n)]\big| \ge 1 - 2\varepsilon - \frac{2}{\sqrt{n}}. \tag{1}$$

**Coin Theorem upper bound on width-$w$ ROBPs.** By the triangle inequality, writing $g_n(x) := B_n(\overline{x})$ (where $\overline{x}_i = 1 - x_i$, so $g_n$ is also computed by a width-$w$, length-$n$ ROBP obtained by swapping the $0$- and $1$-edges of every node, and $g_n(X_{\epsilon_n}^n) \stackrel{d}{=} B_n(X_{-\epsilon_n}^n)$):
$$\big|\mathbb{E}[B_n(X_{\epsilon_n}^n)] - \mathbb{E}[B_n(X_{-\epsilon_n}^n)]\big| \le \big|\mathbb{E}[B_n(X_{\epsilon_n}^n)] - \mathbb{E}[B_n(X_0^n)]\big| + \big|\mathbb{E}[g_n(X_{\epsilon_n}^n)] - \mathbb{E}[g_n(X_0^n)]\big|. \tag{2}$$

We bound $|\mathbb{E}[B(X_\epsilon^n)] - \mathbb{E}[B(X_0^n)]|$ for any width-$w$, length-$n$ ROBP $B : \{0, 1\}^n \to \{0, 1\}$ and $\epsilon \in (0, 1/2]$:
- *Case $w = 1$:* $B$ is constant, so $|\mathbb{E}[B(X_\epsilon^n)] - \mathbb{E}[B(X_0^n)]| = 0$.
- *Case $w = 2$ (self-contained):* For $0 \le i \le n$ and $u \in \{0, 1\}$, let $p_i(u) := \Pr_{X_0^n}[\text{reach } u \text{ at layer } i]$ and $r_i(u) := \Pr_{X_\epsilon^n}[B \text{ accepts from } (i, u)]$, and set $\Delta_i := |r_i(1) - r_i(0)| \in [0, 1]$. By the standard hybrid argument,
  $$\mathbb{E}[B(X_\epsilon^n)] - \mathbb{E}[B(X_0^n)] = \sum_{i=1}^n \frac{\epsilon}{2} \sum_{u \in \{0, 1\}} p_{i-1}(u) \big(r_i(f_i(u, 1)) - r_i(f_i(u, 0))\big).$$
  Partition the layers $i \in \{1, \dots, n\}$ into three exhaustive types:
  - *Type A (at least one of $f_i(\cdot, 0), f_i(\cdot, 1)$ is constant):* The term at layer $i$ has magnitude at most $\frac{\epsilon}{2} \Delta_i$, and since the constant bit-transition contributes $0$ to $r_{i-1}(1) - r_{i-1}(0)$, we have $\Delta_{i-1} \le \frac{1 + \epsilon}{2} \Delta_i \le \frac{3}{4} \Delta_i$.
  - *Type B1 ($f_i(\cdot, 0) = f_i(\cdot, 1)$ are both bijections):* The term at layer $i$ is $0$, and $\Delta_{i-1} = \Delta_i$.
  - *Type B2 ($f_i(\cdot, 0) \neq f_i(\cdot, 1)$ are both bijections, i.e., one is $\mathrm{id}$ and one is $\mathrm{flip}$):* The term has magnitude $\frac{\epsilon}{2}|p_{i-1}(0) - p_{i-1}(1)|\Delta_i \le \frac{\epsilon}{2}\Delta_i$, $\Delta_{i-1} = \epsilon \Delta_i \le \Delta_i$, and importantly $p_i(0) = p_i(1) = \frac{1}{2}$ (which remains equal across all subsequent Type B1 and B2 layers until the next Type A layer!).

  Listing the Type A layers in decreasing order as $i_1 > i_2 > \dots > i_t$, we have $\Delta_{i_j} \le (\frac{3}{4})^{j-1}$ (as $\Delta_n \le 1$). Partitioning the non-Type-A layers into the $t + 1$ intervals — above $i_1$ (namely $(i_1, n]$, or all of $[1, n]$ when $t = 0$), between consecutive Type A layers ($(i_{j+1}, i_j)$ for $1 \le j < t$), and below $i_t$ (namely $[1, i_t)$ when $t \ge 1$) — at most one Type B2 layer in each interval has $p_{i-1}(0) \neq p_{i-1}(1)$ (with $\Delta_i$ non-increasing moving backward, so the active Type B2 layer in $(i_{j+1}, i_j)$ or $[1, i_t)$ has $\Delta_i \le \Delta_{i_j - 1} \le \frac{3}{4}\Delta_{i_j} \le \Delta_{i_j}$). Summing gives
  $$\big|\mathbb{E}[B(X_\epsilon^n)] - \mathbb{E}[B(X_0^n)]\big| \le \epsilon\!\left(\frac{1}{2} + \sum_{j=1}^t \left(\frac{1}{2} \Delta_{i_j} + \frac{1}{2} \Delta_{i_j}\right)\right) \le \epsilon\!\left(\frac{1}{2} + \sum_{j=1}^\infty \left(\frac{3}{4}\right)^{j-1}\right) = \frac{9}{2}\epsilon.$$
- *Case $w \ge 3$:* Apply **Steinberger's Coin Theorem** (John P. Steinberger, *"The Distinguishability of Product Distributions by Read-Once Branching Programs"*, *CCC 2013*, pp. 248–254; full version Corollary 1, quoted verbatim in Rohit Agrawal, *CJTCS* 2020, Art. 4 / `arXiv:1906.03743v2` `main.tex` L483–488; also cited directly for all $2 \le w \le \frac{\log n}{\log\log n}$ and biases $\delta = \epsilon/2 \in [0, 1/2]$ in Cohen–Ganor–Raz, *APPROX/RANDOM 2014*, LIPIcs **28**:618–629, Theorem 11, giving $|\mathbb{E}[f(X_{\epsilon_n}^n)] - \mathbb{E}[f(X_0^n)]| \le \delta_n (2\log n)^{w-2}(1 + o(1)) \to 0$): for every function $f : \{-1, 1\}^n \to \{-1, 1\}$ computed by a width-$w$, length-$n$ ROBP, every $\epsilon \in (0, 1)$, and every integer $r \ge 1$,
  $$\big|\mathbb{E}[f(X_\epsilon^n)] - \mathbb{E}[f(X_0^n)]\big| \le \epsilon r^{w-2} + (n + r^{w-2})(w - 2)\!\left(\frac{1}{2 - \epsilon}\right)^{r - 1}.$$
  Setting $f := 2B - 1$ (which halves the bound for $B$), $\epsilon = \epsilon_n \le \frac{2}{n^{1/4}} \le \frac{1}{2}$ (so $\frac{1}{2 - \epsilon_n} \le \frac{2}{3}$), and $r_n := \lceil 4 \log_2 n \rceil + 1$ (so $(\frac{2}{3})^{r_n - 1} \le (\frac{2}{3})^{4 \log_2 n} = (\frac{16}{81})^{\log_2 n} < (\frac{1}{4})^{\log_2 n} = n^{-2}$), we obtain
  $$\big|\mathbb{E}[B(X_{\epsilon_n}^n)] - \mathbb{E}[B(X_0^n)]\big| \le \frac{1}{2}\!\left(\frac{2 r_n^{w-2}}{n^{1/4}} + \frac{(n + r_n^{w-2})(w - 2)}{n^2}\right) \xrightarrow[n \to \infty]{} 0$$
  because $w$ is fixed and $r_n = O(\log n)$.

In all three cases ($w = 1$, $w = 2$, $w \ge 3$), combining (2) yields $\lim_{n \to \infty} |\mathbb{E}[B_n(X_{\epsilon_n}^n)] - \mathbb{E}[B_n(X_{-\epsilon_n}^n)]| = 0$. On the other hand, (1) yields a lower bound converging to $1 - 2\varepsilon > 0$ (since $\varepsilon < 1/2$), a contradiction!

Therefore $\mathrm{MAJ} \notin \mathrm{REG/Rn}$, proving **$\mathrm{1\text{-}PLIN} \nsubseteq \mathrm{REG/Rn}$** and hence **$\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$**. $\square$

---

## 2. Theorem 2: $\mathrm{CFL} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$ (hence $\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$)

Let $\mathrm{Dup} := \{ww : w \in \{0, 1\}^*\}$ and consider its complement $\overline{\mathrm{Dup}} := \{0, 1\}^* \setminus \mathrm{Dup}$.

### Step 2.1: $\overline{\mathrm{Dup}} \in \mathrm{CFL} \subseteq \mathrm{CFL/n}$
For each $b \in \{0, 1\}$, set $\bar{b} := 1 - b$ and define the context-free languages
$$A_b := \{s \, b \, m_1 : s, m_1 \in \{0, 1\}^*,\; |s| = |m_1|\}, \qquad B_b := \{m_2 \, \bar{b} \, t : m_2, t \in \{0, 1\}^*,\; |m_2| = |t|\}$$
(generated by $S_b \to 0 S_b 0 \mid 0 S_b 1 \mid 1 S_b 0 \mid 1 S_b 1 \mid b$ and $T_b \to 0 T_b 0 \mid 0 T_b 1 \mid 1 T_b 0 \mid 1 T_b 1 \mid \bar{b}$, respectively), and let $\mathrm{Odd} := \{x \in \{0, 1\}^* : |x| \text{ is odd}\} \in \mathrm{REG} \subseteq \mathrm{CFL}$.

We verify that $\overline{\mathrm{Dup}} = \mathrm{Odd} \cup A_0 B_0 \cup A_1 B_1$:
- **($\supseteq$):** Every string in $\mathrm{Odd}$ has odd length, so it cannot lie in $\mathrm{Dup}$. For any $x = s b m_1 m_2 \bar{b} t \in A_b B_b$ with $|s| = |m_1|$ and $|m_2| = |t|$, its total length is $(2|s| + 1) + (2|t| + 1) = 2k$ where $k := |s| + |t| + 1 \ge 1$. Its $(|s| + 1)$-st symbol is $b$, while its $(k + |s| + 1)$-st symbol lies at index $(2|s| + 1) + |m_2| + 1 = 2|s| + |t| + 2 = k + |s| + 1$ and equals $\bar{b} \neq b$. Hence $x \notin \mathrm{Dup}$.
- **($\subseteq$):** Let $x \in \overline{\mathrm{Dup}}$. If $|x|$ is odd, $x \in \mathrm{Odd}$. Otherwise $|x| = 2k$ for some $k \ge 1$ (since $\lambda \in \mathrm{Dup}$), and there exists $i \in \{1, \dots, k\}$ such that $x_i \neq x_{k+i}$. Put $b := x_i$ (so $x_{k+i} = \bar{b}$), $s := x_1 \cdots x_{i-1}$, $m_1 := x_{i+1} \cdots x_{2i-1}$, $m_2 := x_{2i} \cdots x_{k+i-1}$, and $t := x_{k+i+1} \cdots x_{2k}$. Note that $1 \le i \le k$ implies $2i - 1 \le k + i - 1$ (so $m_1$ and $m_2$ do not overlap and are well-defined possibly-empty substrings), $|s| = i - 1 = |m_1|$, and $|m_2| = k - i = |t|$. Thus $x = (s b m_1)(m_2 \bar{b} t) \in A_b B_b$.

Since $\mathrm{CFL}$ is closed under concatenation and finite union, $\overline{\mathrm{Dup}} \in \mathrm{CFL} \subseteq \mathrm{CFL/n}$.

### Step 2.2: $\overline{\mathrm{Dup}} \notin \mathrm{1\text{-}C_=LIN/lin}$
This is already proved verbatim in `arXiv:1007.3021v1`, Proof of Theorem `\ref{cequallin-vs-plin}` (L616–618, L631–643), via Lemma `\ref{cequallin-lemma}` (L624–626, L660–710) and Lemma `\ref{1C=LIN/lin-character}` (L648–651, whose folding-machine characterization cites `TYL04`). We reproduce the linear-algebraic argument completely (fixing the minor L670 phrasing so one representative $w$ is picked per basis vector):

Suppose for contradiction that $A := \overline{\mathrm{Dup}} \in \mathrm{1\text{-}C_=LIN/lin}$. By `arXiv:1007.3021v1` Lemma `\ref{1C=LIN/lin-character}` (L648), there exist a rational 1PFA $M = (Q, \Lambda, \nu_{\mathrm{ini}}, \{M_\sigma\}, F)$ (with $m := |Q| \ge 1$) and a length-preserving advice function $h : \mathbb{N} \to \Gamma^*$ such that for every $x \in \{0, 1\}^*$, $x \in A \iff \nu_{\mathrm{ini}} M_{\cent \left[\begin{smallmatrix} x \\ h(|x|) \end{smallmatrix}\right] \dollar} \xi_F^T = \frac{1}{2}$.

Choose an even integer $n = 2\ell \ge 2$ such that $2^\ell > m + 1$, write $h(n) = rs$ with $|r| = |s| = \ell$, and set $z := 1^\ell \in \{0, 1\}^\ell$. Consider
$$A_{n, z} := \{w \in \{0, 1\}^\ell : wz \in A\} = \{0, 1\}^\ell \setminus \{z\}.$$
Choose a maximal linearly independent subset $B \subseteq \{\nu_{\mathrm{ini}} M_{\cent \left[\begin{smallmatrix} w \\ r \end{smallmatrix}\right]} : w \in A_{n, z}\} \subseteq \mathbb{R}^m$, and for each vector in $B$ select one representative $w \in A_{n, z}$, forming a set $S \subseteq A_{n, z}$ with $|S| = |B| \le m$.

Since $|S \cup \{z\}| \le m + 1 < 2^\ell$, there exists a string $y \in \{0, 1\}^\ell \setminus (S \cup \{z\})$. Note $y \in A_{n, z}$, so $\nu_{\mathrm{ini}} M_{\cent \left[\begin{smallmatrix} y \\ r \end{smallmatrix}\right]} = \sum_{w \in S} \alpha_w \, \nu_{\mathrm{ini}} M_{\cent \left[\begin{smallmatrix} w \\ r \end{smallmatrix}\right]}$ for some scalars $\alpha_w \in \mathbb{R}$. Because every transition matrix is row-stochastic, the entry sum of every vector $\nu_{\mathrm{ini}} M_{\cent \left[\begin{smallmatrix} u \\ r \end{smallmatrix}\right]}$ equals $1$; summing coordinates on both sides yields $\sum_{w \in S} \alpha_w = 1$. Moreover, for every $w \in S$, since $y \notin S$, we have $w \neq y$, hence $wy \in \overline{\mathrm{Dup}} = A$ and $\nu_{\mathrm{ini}} M_{\cent \left[\begin{smallmatrix} w \\ r \end{smallmatrix}\right]} M_{\left[\begin{smallmatrix} y \\ s \end{smallmatrix}\right] \dollar} \xi_F^T = \frac{1}{2}$. Therefore,
$$p_{\mathrm{acc}}(yy) = \nu_{\mathrm{ini}} M_{\cent \left[\begin{smallmatrix} y \\ r \end{smallmatrix}\right]} M_{\left[\begin{smallmatrix} y \\ s \end{smallmatrix}\right] \dollar} \xi_F^T = \sum_{w \in S} \alpha_w \cdot \frac{1}{2} = \frac{1}{2},$$
forcing $yy \in A = \overline{\mathrm{Dup}}$, a contradiction!

Hence $\overline{\mathrm{Dup}} \in \mathrm{CFL} \setminus \mathrm{1\text{-}C_=LIN/lin}$, proving **$\mathrm{CFL} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$** and **$\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$**. $\square$

---

## 3. Remark: General Inclusion $\mathrm{1\text{-}C_=LIN/lin} \subseteq \mathrm{1\text{-}PLIN/lin}$

For completeness, we also record why $\mathrm{1\text{-}C_=LIN/lin} \subseteq \mathrm{1\text{-}PLIN/lin}$ (explaining why Theorem 2 is consistent with `arXiv:1007.3021v1` Theorem `\ref{cfl-vs-oneplin}`, while noting that `1007.3021v1` L751's proof of $\mathrm{IP}_* \notin \mathrm{1\text{-}PLIN/lin}$ inadvertently assumes an arbitrary $m$-subset $S \subseteq \{0, 1\}^\ell$ is $\mathbb{F}_2$-linearly independent — a gap our $\overline{\mathrm{Dup}}$ proof avoids completely!):

Given $A \in \mathrm{1\text{-}C_=LIN/lin}$ witnessed by a rational 1PFA $M$ (with common entry denominator $D \ge 2$) and advice $h$, for any $x \in \Sigma^n$, $p(x) := p_M(\left[\begin{smallmatrix} x \\ h(n) \end{smallmatrix}\right]) \in D^{-(n+2)}\mathbb{Z}$, so $(p(x) - \frac{1}{2})^2 \in \frac{1}{4 D^{2n+4}}\mathbb{Z}_{\ge 0}$. Folding a fair $\frac{1}{2}/\frac{1}{2}$ branch split into the $\cent$ transition (starting from a single initial state $\nu_{\mathrm{ini}} = e_{q_0}$), we mix: (i) weight $\frac{1}{2}$ running two independent copies of $M$ (applying $M_\cent \otimes M_\cent$ at $\cent$, accepting on disagreement, which yields probability $2p(x)(1-p(x)) = \frac{1}{2} - 2(p(x) - \frac{1}{2})^2$); and (ii) weight $\frac{1}{2}$ running a fresh-coin branch that stays alive with probability $D^{-2}$ on each of $\cent, x_1, \dots, x_n, \dollar$ (folding the final $D^{-2}$ factor and $+\frac{1}{8}$ acceptance bias into $\dollar$, outputting $\frac{1}{2}$ whenever not alive, which yields $\frac{1}{2} + \frac{1}{8 D^{2n+4}}$). This produces a rational 1PFA with acceptance probability
$$q_{\mathrm{comp}}(x) = \frac{1}{2}\cdot 2p(x)(1 - p(x)) + \frac{1}{2}\!\left(\frac{1}{2} + \frac{1}{8 D^{2n+4}}\right) = \frac{1}{2} + \frac{1}{16 D^{2n+4}} - \big(p(x) - \tfrac{1}{2}\big)^2,$$
which satisfies $q_{\mathrm{comp}}(x) = \frac{1}{2} + \frac{1}{16 D^{2n+4}} > \frac{1}{2}$ if $p(x) = \frac{1}{2}$ ($x \in A$), and $q_{\mathrm{comp}}(x) \le \frac{1}{2} - \frac{3}{16 D^{2n+4}} < \frac{1}{2}$ if $p(x) \neq \frac{1}{2}$ ($x \notin A$, since $|p(x) - \frac{1}{2}| \ge \frac{1}{2 D^{n+2}}$ whether $D$ is even or odd). (Similarly, $q(x) = \frac{1}{4} + \frac{1}{2}(p(x)^2 + (1-p(x))^2) = \frac{1}{2} + (p(x) - \frac{1}{2})^2$ puts $\overline{A} \in \mathrm{1\text{-}PLIN/lin}$.)
