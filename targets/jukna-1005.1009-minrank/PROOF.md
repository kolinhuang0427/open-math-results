# Settlement of All Three Section 9 Open Problems of Jukna & Schnitger (`arXiv:1005.1009v1`)

## Primary Source & Exact Statements

- **Primary Source:** Stasys Jukna and Georg Schnitger, *"Min-Rank Conjecture for Log-Depth Circuits"*, `ECCC TR09-008` (2009), `arXiv:1005.1009v1` (`main.tex`), *Journal of Computer and System Sciences* 77(6):1023–1038 (2011), `DOI:10.1016/j.jcss.2009.09.003`.
- **Verbatim Open Problems in Section 9 (`Conclusion and open problems`, `main.tex`, lines 1663–1694; compiled numbering under `\newtheorem{thm}{Theorem}[section]` and `\newtheorem{probl}[thm]{Problem}`):**
  1. **Problem 9.3 (`probl:gap`, `main.tex` lines 1663–1666):**
     > How large can the gap $\operatorname{mr}(A)/\max\{\operatorname{mr}_{\mathrm{col}}(A), \operatorname{mr}_{\mathrm{row}}(A)\}$ be?
     *(Previously, Lemma 8.4 `lem:gap` gave only $\Omega(\ln n)$ via $(n, r)$-code matrices.)*
  2. **Problem 9.4 (`main.tex` lines 1682–1685):**
     > Give a lower bound on $\omega(G_A)$ in terms of min-rank $\operatorname{mr}(A)$ of $A$.
     *(Posed with the goal of bounding $\mathrm{opt}(A) = \alpha(G_A) \le 2^n / \omega(G_A)$ toward Conjecture 2 `conj:goal`. Following the paper's TeX macro `\cl{G_A}` defined as `\omega(G_A)` at `main.tex` line 51, we write $\mathrm{cl}(G_A)$ below for the Cayley-graph clique number to distinguish it from the base-graph clique number $\omega(H)$.)*
  3. **Problem 9.5 (`main.tex` lines 1691–1694):**
     > If $A$ is an $r$-by-$n$ $(0, 1, \ast)$-matrix of min-rank $r$, is then $\mathrm{opt}(A) \le 2^{n - r}$?
     *(Eliminating the star-monotone chain requirement in Theorem 4.11 `thm:weak-row`.)*

### Summary of What Is Settled vs. What Remains Open

**What is established unconditionally here:**
1. **Theorem 1 (Complete Affirmative Settlement of Problem 9.5 & Unconditional Row Min-Rank Bound):** For **every** $r \times n$ $(0, 1, \ast)$-matrix $A$ with $\operatorname{mr}(A) = r$ (with no star-monotone restriction) and **every** consistent operator $G : \mathbb{F}_2^n \to \mathbb{F}_2^r$, the map $\Phi(x) = M' x + G(x)$ is **exactly uniform** on $\mathbb{F}_2^r$: every fiber $\Phi^{-1}(b)$ ($b \in \mathbb{F}_2^r$) has size **exactly $2^{n - r}$**. Consequently, $\mathrm{opt}(A) = 2^{n - r}$ (answering Problem 9.5 affirmatively), and for **every** $m \times n$ $(0, 1, \ast)$-matrix $A$,
   $$\mathrm{opt}(A) \;\le\; 2^{n - \operatorname{mr}_{\mathrm{row}}(A)},$$
   completely removing the star-monotone hypothesis of Theorem 4.11 (`thm:weak-row`). The identical character-sum proof yields exact fiber size $q^{n - r}$ over every finite field $\mathbb{F}_q$ (Remark 1.1).
2. **Theorem 2 (Complete Negative Settlement of Problem 9.4):** For **every** triangle-free graph $H$ on $n$ vertices with $|E(H)| \ge 1$, the symmetric $n \times n$ $(0, 1, \ast)$-matrix $A(H)$ (with $0$ on the diagonal, $1$ on $E(H)$, and $\ast$ on non-edges) has Cayley-graph clique number **$\mathrm{cl}(G_{A(H)}) = 4$ identically** (Lemma 2.1), while for every $n \ge 40^5$ there exists a triangle-free graph $H_n$ on $n$ vertices with **$\operatorname{mr}(A(H_n)) > \frac{1}{40} n^{1/5}$** (Lemma 2.2). Hence $\inf\{\mathrm{cl}(G_A) : \operatorname{mr}(A) \ge R\} \le 4$ for every $R \ge 1$: **no** unbounded function $f(\operatorname{mr}(A)) \to \infty$ can lower-bound $\mathrm{cl}(G_A)$, permanently ruling out the clique-number route $\mathrm{opt}(A) \le 2^n / \mathrm{cl}(G_A)$ to Conjecture 2 (`conj:goal`).
3. **Theorem 3 (Exponential Improvement & Near-Linear Resolution of Problem 9.3 `probl:gap`):**
   - *(Upper bound)* Every $m \times n$ $(0, 1, \ast)$-matrix $A$ with $\operatorname{mr}(A) \ge 2$ satisfies $\max\{\operatorname{mr}_{\mathrm{col}}(A), \operatorname{mr}_{\mathrm{row}}(A)\} \ge 2$, so the gap never exceeds $n / 2$.
   - *(Polynomial gap at minimal row/column min-rank $2$)* The triangle-free matrices $A(H_n)$ of Lemma 2.2 ($n \ge 40^5$) satisfy $\operatorname{mr}_{\mathrm{col}}(A(H_n)) = \operatorname{mr}_{\mathrm{row}}(A(H_n)) = 2$ and $\operatorname{mr}(A(H_n)) > \frac{1}{40} n^{1/5}$, giving a gap $> \frac{1}{80} n^{1/5} = \Omega(n^{1/5})$ (exponentially beating Lemma 8.4's $\Omega(\ln n)$).
   - *(Self-contained $\Omega(\sqrt{n}/\log n)$ & near-linear $\Omega(n/\log^2 n)$ gap)* For $H \sim G(n, 1/2)$ ($n \ge 64$), we prove self-containedly that there exists an $n$-vertex graph $H$ with $\operatorname{mr}_{\mathrm{col}}(A(H)) = \operatorname{mr}_{\mathrm{row}}(A(H)) \le 2 \log_2 n$ and $\operatorname{mr}(A(H)) > \frac{1}{4}\sqrt{n}$ (gap $> \frac{\sqrt{n}}{8 \log_2 n}$). Combining $\max\{\operatorname{mr}_{\mathrm{col}}(A(H)), \operatorname{mr}_{\mathrm{row}}(A(H))\} \le \omega(H) \le 2 \log_2 n$ with the exact relation $\operatorname{mr}(A(H)) \ge \operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) - 1$, the directed-to-undirected coupling $\overline{H} \subseteq D$ with $D \sim \mathcal{G}_{n, 1/\sqrt{2}}$, and Golovnev–Regev–Weinstein (`arXiv:1607.04842`, Theorem 2 `thm_mrk_gnp`: $\operatorname{minrk}_{\mathbb{F}_2}(\mathcal{G}_{n, 1/\sqrt{2}}) = \Omega(n / \log n)$ w.h.p.) yields a gap of **$\Omega(n / \log^2 n)$**, matching the universal $n/2$ upper bound up to a $\log^2 n$ factor.
4. **Proposition 4 (Collapse of the Single-Row Fourier LP Relaxation):** For the single-row-average Fourier LP $\mathrm{LP}(A) = \min\{\sum_u \mu(u) : \mu \ge 0,\ \mu(0)=1,\ \mu(W_i)=\mu(a_i+W_i)\ \forall i\}$, we have $\mathrm{LP}(I_r) = r + 1$ (and $\mathrm{LP}(I_r \mid \ast^T) = r + 1$) for every $r \ge 1$, refuting $\log_2 \mathrm{LP}(A) = \Omega(\operatorname{mr}(A))$.

**What is NOT established:**
- Conjecture 2 (`conj:goal`: $\exists \epsilon > 0$ such that $\mathrm{opt}(A) \le 2^{n - \epsilon \operatorname{mr}(A)}$ for all $m \times n$ $(0, 1, \ast)$-matrices $A$) and Conjecture 1 (`conj:gen`: linearization of depth-$2$ Boolean circuits) remain open.

---

## 1. Notation & Preliminaries

Following Sections 1, 4, and 5 of `arXiv:1005.1009v1`:
- For an $m \times n$ $(0, 1, \ast)$-matrix $A = (A_{i, j})$, let $S_i := \{j \in [n] : A_{i, j} = \ast\}$ be the set of star positions in row $i$, and let $a_i \in \mathbb{F}_2^n$ be row $i$ with all $\ast$'s replaced by $0$ (so the canonical completion $M' \in \mathbb{F}_2^{m \times n}$ has rows $a_1, \dots, a_m$).
- A *completion* $M \in \mathbb{F}_2^{m \times n}$ replaces each $\ast$ in $A$ by $0$ or $1$; $\operatorname{mr}(A) := \min_M \operatorname{rk}_{\mathbb{F}_2}(M)$.
- A set of $(0, 1, \ast)$-vectors is *independent* if no assignment of $0, 1$ to its $\ast$'s makes them linearly dependent over $\mathbb{F}_2$. The *row min-rank* $\operatorname{mr}_{\mathrm{row}}(A)$ (resp. *column min-rank* $\operatorname{mr}_{\mathrm{col}}(A)$) is the maximum number of independent rows (resp. columns) of $A$.
- An operator $G = (g_1, \dots, g_m) : \mathbb{F}_2^n \to \mathbb{F}_2^m$ is *consistent* with $A$ if each $g_i(x)$ depends only on the coordinates $x|_{S_i}$. A *solution* for $A$ is any set $L \subseteq \mathbb{F}_2^n$ such that $M x = G(x)$ for all $x \in L$ for some completion $M$ and consistent $G$; by Observation 1.3 (`Canonical completions`), $M$ may be taken to be the canonical completion $M'$, so $L \subseteq \{x \in \mathbb{F}_2^n : M' x = G'(x)\}$ for a consistent $G'$. Denote $\mathrm{opt}(A) := \max_L |L|$.
- By Theorem 5.2 (`thm:cayley`) and Remark 5.4 (`rem:cayley`), solutions for $A$ are precisely independent sets in the Cayley graph $G_A$ on $(\mathbb{F}_2^n, +)$ with generating set
  $$K_A \;=\; \bigcup_{i=1}^m K_i, \qquad K_i \;:=\; \big\{x \in \mathbb{F}_2^n : x|_{S_i} = \mathbf{0} \text{ and } \langle a_i, x \rangle = 1\big\}.$$
  Denote by $\mathrm{cl}(G_A)$ the clique number of $G_A$ (compiled as $\omega(G_A)$ in `arXiv:1005.1009v1` via `\cl{G_A}`), i.e. the maximum size of a set $C \subseteq \mathbb{F}_2^n$ with $x + y \in K_A$ for all distinct $x, y \in C$.

---

## 2. Theorem 1: Affirmative Settlement of Problem 9.5 & Unconditional Row Min-Rank Bound

**Lemma 1.1 (Star-Free Odd-Sum Characterization; cf. Remark 4.1).**
*An $r \times n$ $(0, 1, \ast)$-matrix $A$ satisfies $\operatorname{mr}(A) = r$ if and only if for every nonempty subset $I \subseteq [r]$, there exists a column $j_I \in [n] \setminus \bigcup_{i \in I} S_i$ such that $\sum_{i \in I} (a_i)_{j_I} \equiv 1 \pmod 2$.*

*Proof.* ($\Rightarrow$) Suppose for contradiction that for some nonempty $I \subseteq [r]$, every column $j \in [n] \setminus \bigcup_{i \in I} S_i$ satisfies $\sum_{i \in I} (a_i)_j \equiv 0 \pmod 2$. Construct a completion $M = (m_{i, j}) \in \mathbb{F}_2^{r \times n}$ of $A$ column by column:
- If $j \notin \bigcup_{i \in I} S_i$, set $m_{i, j} := 0$ whenever $A_{i, j} = \ast$ (necessarily $i \notin I$) and $m_{i, j} := A_{i, j}$ otherwise; then $\sum_{i \in I} m_{i, j} = \sum_{i \in I} (a_i)_j \equiv 0 \pmod 2$.
- If $j \in \bigcup_{i \in I} S_i$, choose one index $i^* \in I$ with $A_{i^*, j} = \ast$, set $m_{i, j} := 0$ for every other star entry $A_{i, j} = \ast$ ($i \neq i^*$), and set $m_{i^*, j} := \sum_{i \in I \setminus \{i^*\}} m_{i, j} \pmod 2$; then $\sum_{i \in I} m_{i, j} \equiv 0 \pmod 2$.

Thus the rows $m_1, \dots, m_r$ of $M$ satisfy $\sum_{i \in I} m_i = \mathbf{0}$ with $I \neq \emptyset$, giving $\operatorname{rk}_{\mathbb{F}_2}(M) \le r - 1 < r = \operatorname{mr}(A)$, a contradiction.

($\Leftarrow$) In every completion $M$ of $A$ and every nonempty $I \subseteq [r]$, column $j_I$ has no stars in rows $i \in I$, so $\big(\sum_{i \in I} m_i\big)_{j_I} = \sum_{i \in I} (a_i)_{j_I} \equiv 1 \pmod 2$; hence $\sum_{i \in I} m_i \neq \mathbf{0}$ and $\operatorname{rk}_{\mathbb{F}_2}(M) = r$. $\square$

**Theorem 1 (Exact Equidistribution & Affirmative Resolution of Problem 9.5).**
*Let $A$ be any $r \times n$ $(0, 1, \ast)$-matrix with $\operatorname{mr}(A) = r$, let $M'$ be its canonical completion, and let $G = (g_1, \dots, g_r) : \mathbb{F}_2^n \to \mathbb{F}_2^r$ be any operator consistent with $A$. Define $\Phi(x) := M' x + G(x) \in \mathbb{F}_2^r$. Then for every $b \in \mathbb{F}_2^r$,*
$$\big|\{x \in \mathbb{F}_2^n : \Phi(x) = b\}\big| \;=\; 2^{n - r}.$$
*Consequently, $\mathrm{opt}(A) = 2^{n - r}$ (answering Problem 9.5 affirmatively), and for **every** $m \times n$ $(0, 1, \ast)$-matrix $A$ (without any star-monotone assumption),*
$$\mathrm{opt}(A) \;\le\; 2^{n - \operatorname{mr}_{\mathrm{row}}(A)}.$$

*Proof.* Replacing each $g_i$ by $g_i + b_i$ (which remains consistent with $A$), it suffices to prove that $L_{\mathrm{full}} := \{x \in \mathbb{F}_2^n : \langle a_i, x \rangle + g_i(x) = 0 \text{ for all } i \in [r]\}$ satisfies $|L_{\mathrm{full}}| = 2^{n - r}$. Since $\mathbf{1}[z = 0] = \frac{1 + (-1)^z}{2}$ for $z \in \mathbb{F}_2$, expanding the product over $i \in [r]$ yields
$$|L_{\mathrm{full}}| \;=\; \sum_{x \in \mathbb{F}_2^n} \prod_{i=1}^r \frac{1 + (-1)^{\langle a_i, x \rangle + g_i(x)}}{2} \;=\; \frac{1}{2^r} \sum_{I \subseteq [r]} \sum_{x \in \mathbb{F}_2^n} (-1)^{F_I(x)},$$
where $F_I(x) := \sum_{i \in I} \big(\langle a_i, x \rangle + g_i(x)\big) \in \mathbb{F}_2$.

- For $I = \emptyset$, $F_\emptyset(x) \equiv 0$, so the inner sum equals $2^n$.
- For every nonempty $I \subseteq [r]$, let $j := j_I \in [n] \setminus \bigcup_{i \in I} S_i$ be the column given by Lemma 1.1, so $\sum_{i \in I} (a_i)_j \equiv 1 \pmod 2$. For every $x \in \mathbb{F}_2^n$, let $e_j \in \mathbb{F}_2^n$ be the $j$-th standard basis vector. Because $j \notin S_i$ for every $i \in I$ and $g_i$ depends only on coordinates in $S_i$, we have $g_i(x + e_j) = g_i(x)$ for all $i \in I$. On the other hand,
  $$\sum_{i \in I} \langle a_i, x + e_j \rangle \;=\; \sum_{i \in I} \langle a_i, x \rangle + \sum_{i \in I} (a_i)_j \;\equiv\; \sum_{i \in I} \langle a_i, x \rangle + 1 \pmod 2.$$
  Therefore $F_I(x + e_j) = F_I(x) + 1 \pmod 2$, whence $(-1)^{F_I(x + e_j)} = -(-1)^{F_I(x)}$ for all $x \in \mathbb{F}_2^n$. Since $x \mapsto x + e_j$ is a fixed-point-free involution partitioning $\mathbb{F}_2^n$ into $2^{n-1}$ disjoint pairs $\{x, x + e_j\}$,
  $$\sum_{x \in \mathbb{F}_2^n} (-1)^{F_I(x)} \;=\; 0 \qquad \forall \emptyset \neq I \subseteq [r].$$

Hence $|L_{\mathrm{full}}| = \frac{1}{2^r}(2^n + 0) = 2^{n - r}$. By Observation 1.3, every solution $L$ for $A$ satisfies $L \subseteq \{x : M' x = G'(x)\}$ for some consistent $G'$, giving $|L| \le 2^{n - r}$; conversely, $G \equiv \mathbf{0}$ yields the linear solution $\ker(M')$ of size $2^{n - \operatorname{rk}(M')} = 2^{n - r}$, so $\mathrm{opt}(A) = 2^{n - r}$. Finally, any $m \times n$ matrix $A$ with $\operatorname{mr}_{\mathrm{row}}(A) = r$ contains an $r \times n$ submatrix $A'$ of min-rank $r$, and adding rows can only restrict solutions, so $\mathrm{opt}(A) \le \mathrm{opt}(A') = 2^{n - r}$. $\square$

**Remark 1.1 (Extension to Arbitrary Finite Fields $\mathbb{F}_q$).** *The identical argument holds over any finite field $\mathbb{F}_q$: if $A \in (\mathbb{F}_q \cup \{\ast\})^{r \times n}$ has $\operatorname{mr}_{\mathbb{F}_q}(A) = r$, then for every nonzero $c \in \mathbb{F}_q^r \setminus \{\mathbf{0}\}$ with support $I = \operatorname{supp}(c)$, there exists $j_c \in [n] \setminus \bigcup_{i \in I} S_i$ with $\gamma := \sum_{i \in I} c_i A_{i, j_c} \neq 0 \in \mathbb{F}_q$. Letting $\chi : \mathbb{F}_q \to \mathbb{C}^\times$ be any nontrivial additive character, expanding $\prod_{i=1}^r \frac{1}{q}\sum_{c_i \in \mathbb{F}_q} \chi(c_i(\langle a_i, x \rangle - g_i(x)))$ and summing over $x_{j_c} \in \mathbb{F}_q$ produces $\sum_{t \in \mathbb{F}_q} \chi(\gamma t) = 0$ for every $c \neq \mathbf{0}$, so every fiber of $x \mapsto M' x - G(x)$ has size exactly $q^{n - r}$.*

---

## 3. Graph Partial Matrices $A(H)$ and Theorem 2 (Negative Settlement of Problem 9.4)

For any simple undirected graph $H = ([n], E)$, define the symmetric $n \times n$ $(0, 1, \ast)$-matrix $A(H)$ by
$$A(H)_{u, v} \;:=\; \begin{cases} 0 & \text{if } u = v, \\ 1 & \text{if } \{u, v\} \in E(H), \\ \ast & \text{if } u \neq v \text{ and } \{u, v\} \notin E(H). \end{cases}$$
Let $N_H(v) := \{u \in [n] : \{u, v\} \in E(H)\}$ and $N_H[v] := \{v\} \cup N_H(v)$. Then row $v$ of $A(H)$ has star set $S_v = [n] \setminus N_H[v]$ and canonical vector $a_v = \mathbf{1}_{N_H(v)}$, so its forbidden set in $G_{A(H)}$ is
$$K_v \;=\; \big\{x \in \mathbb{F}_2^n : \operatorname{supp}(x) \subseteq N_H[v] \;\text{ and }\; |\operatorname{supp}(x) \cap N_H(v)| \equiv 1 \pmod 2\big\}, \qquad K_{A(H)} = \bigcup_{v \in [n]} K_v.$$

**Lemma 2.1 (Universal Clique Ceiling for Triangle-Free Graphs).**
*For every triangle-free graph $H = ([n], E)$ with $|E| \ge 1$, the Cayley graph $G_{A(H)}$ has clique number $\mathrm{cl}(G_{A(H)}) = 4$ identically.*

*Proof.*
**Lower bound ($\mathrm{cl}(G_{A(H)}) \ge 4$):** Pick any edge $\{u, v\} \in E(H)$ and set $C_4 := \{\mathbf{0}, e_u, e_v, e_u + e_v\}$. Then $e_u \in K_v$, $e_v \in K_u$, and $e_u + e_v \in K_v$ (as $\operatorname{supp}(e_u + e_v) = \{u, v\} \subseteq N_H[v]$ and $\{u, v\} \cap N_H(v) = \{u\}$ has size $1$). Every pairwise sum of distinct elements of $C_4$ lies in $\{e_u, e_v, e_u + e_v\} \subseteq K_{A(H)}$, so $C_4$ is a $4$-clique in $G_{A(H)}$.

**Upper bound ($\mathrm{cl}(G_{A(H)}) \le 4$):** Suppose for contradiction that $C \subseteq \mathbb{F}_2^n$ is a clique in $G_{A(H)}$ with $|C| \ge 5$. For each unordered pair $\{x, y\} \in \binom{C}{2}$, choose a vertex $v(x, y) \in [n]$ such that $x + y \in K_{v(x, y)}$, and define $\phi(x, y) := (x + y)_{v(x, y)} \in \mathbb{F}_2$.

*Step 1 (Universal triangle parity identity).* Consider any triple $\{x, y, z\} \in \binom{C}{3}$, and put $a := x + y$, $b := y + z$, $c := x + z = a + b$, $v_1 := v(x, y)$, $v_2 := v(y, z)$, $v_3 := v(x, z)$. Because $\operatorname{supp}(a) \subseteq \{v_1\} \sqcup N_H(v_1)$, the Hamming weight $|a| = \sum_{u \in [n]} a_u$ satisfies $|\operatorname{supp}(a) \cap N_H(v_1)| = |a| - a_{v_1} \equiv |a| + a_{v_1} \pmod 2$. Since $a \in K_{v_1}$, we get $|a| + a_{v_1} \equiv 1 \pmod 2$, and likewise $|b| + b_{v_2} \equiv 1$ and $|c| + c_{v_3} \equiv 1 \pmod 2$. Because $a + b + c = \mathbf{0} \in \mathbb{F}_2^n$, we have $|a| + |b| + |c| \equiv 0 \pmod 2$. Summing the three congruences yields
$$\phi(x, y) + \phi(y, z) + \phi(x, z) \;=\; a_{v_1} + b_{v_2} + c_{v_3} \;\equiv\; 1 + 1 + 1 \;\equiv\; 1 \pmod 2. \tag{1}$$

*Step 2 (Pigeonhole extraction of an all-$1$ triangle).* Set $f(x, y) := 1 + \phi(x, y) \in \mathbb{F}_2$. By (1), $f(x, y) + f(y, z) + f(x, z) \equiv 0 \pmod 2$ for every triple $\{x, y, z\} \in \binom{C}{3}$. Fix $x_0 \in C$ and define $g : C \to \mathbb{F}_2$ by $g(x_0) := 0$ and $g(x) := f(x_0, x)$ for $x \neq x_0$; then $f(x, y) = g(x) + g(y)$ for all distinct $x, y \in C$ (directly if $x_0 \in \{x, y\}$, and via $f(x_0, x) + f(x_0, y) + f(x, y) = 0$ otherwise). Thus $\phi(x, y) = 1 \iff g(x) = g(y)$. Since $|C| \ge 5$, by the Pigeonhole Principle some value $b_0 \in \{0, 1\}$ occurs on at least three distinct elements $x, y, z \in C$, giving $a := x + y \in K_{v_1}$, $b := y + z \in K_{v_2}$, and $c := x + z = a + b \in K_{v_3}$ with
$$a_{v_1} \;=\; b_{v_2} \;=\; c_{v_3} \;=\; 1. \tag{2}$$

*Step 3 (Impossibility of (2) in a triangle-free graph).* We analyze whether $v_1, v_2, v_3$ are distinct:
- **Case 1 (Two of $v_1, v_2, v_3$ coincide):** By symmetry of $(a, b, c)$ (since $a + b + c = \mathbf{0}$), assume $v_1 = v_2 = v$. If $v_3 = v$, then $\sum_{u \in N_H(v)} (a_u + b_u + c_u) = 0$ contradicts $1 + 1 + 1 \equiv 1 \pmod 2$. Hence $v_3 = w \neq v$. Since $a, b \in K_v$, we have $\operatorname{supp}(c) = \operatorname{supp}(a + b) \subseteq N_H[v]$, and also $c_v = a_v + b_v = 1 + 1 = 0$. Since $c_w = 1$ and $w \neq v$, we have $w \in \operatorname{supp}(c) \subseteq N_H[v]$, so $\{v, w\} \in E(H)$. Because $H$ is triangle-free, $N_H(v) \cap N_H(w) = \emptyset$, so $\operatorname{supp}(c) \subseteq N_H[v] \cap N_H[w] = \{v, w\}$. Combined with $c_v = 0$ and $c_w = 1$, this forces $c = e_w$, giving $|\operatorname{supp}(c) \cap N_H(w)| = 0$, contradicting $c \in K_w$.
- **Case 2 ($v_1, v_2, v_3$ are pairwise distinct):** Consider the $3 \times 3$ matrix $B$ with rows $(a, b, c)$ restricted to columns $(v_1, v_2, v_3)$. By (2), all three diagonal entries of $B$ are $1$. Because $a + b + c = \mathbf{0}$, every column of $B$ has even sum, so each column $j \in \{1, 2, 3\}$ contains **exactly one** off-diagonal $1$ in some row $i_j \neq j$. Each off-diagonal $1$ in row $i$, column $j$ implies $v_j \in \operatorname{supp}(\text{row } i) \subseteq N_H[v_i]$ with $v_j \neq v_i$, hence $\{v_i, v_j\} \in E(H)$. Because $H$ is triangle-free, the three pairs $\{v_{i_1}, v_1\}, \{v_{i_2}, v_2\}, \{v_{i_3}, v_3\}$ cannot be all three pairs of $\{v_1, v_2, v_3\}$; by Pigeonhole, two columns select the same unordered pair. Relabeling $(a, v_1), (b, v_2), (c, v_3)$ symmetrically, assume columns $1$ and $2$ both select $\{v_1, v_2\}$ (so $b_{v_1} = a_{v_2} = 1$, $c_{v_1} = c_{v_2} = 0$, and $\{v_1, v_2\} \in E(H)$), and by swapping $(a, v_1) \leftrightarrow (b, v_2)$ if needed, assume column $3$ selects $\{v_2, v_3\}$ (so $b_{v_3} = 1$, $a_{v_3} = 0$, and $\{v_2, v_3\} \in E(H)$):
  $$B \;=\; \begin{pmatrix} a_{v_1} & a_{v_2} & a_{v_3} \\ b_{v_1} & b_{v_2} & b_{v_3} \\ c_{v_1} & c_{v_2} & c_{v_3} \end{pmatrix} \;=\; \begin{pmatrix} 1 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix}.$$
  Now compare $P := \operatorname{supp}(a) \cap N_H(v_1)$ and $Q := \operatorname{supp}(c) \cap N_H(v_3)$. First, $v_2 \in P$ (since $a_{v_2} = 1$ and $\{v_1, v_2\} \in E(H)$) while $v_2 \notin Q$ (since $c_{v_2} = 0$).
  - For any $w \in P \setminus \{v_2\}$: since $w \in N_H(v_1) \setminus \{v_2\}$, $\{v_1, v_2\} \in E(H)$, and $H$ is triangle-free, we have $w \notin N_H[v_2]$, hence $b_w = 0$. Since $a_w = 1$ and $c = a + b$, we get $c_w = 1$, so $w \in \operatorname{supp}(c) \subseteq N_H[v_3]$. Also $w \neq v_3$ (as $a_{v_3} = 0 \neq a_w$), so $w \in Q$.
  - Conversely, for any $u \in Q$: since $u \in N_H(v_3)$ and $u \neq v_2$ (as $c_{v_2} = 0 \neq c_u$), triangle-freeness on $\{v_2, v_3\} \in E(H)$ gives $u \notin N_H[v_2]$, hence $b_u = 0$. Since $c_u = 1$ and $a = b + c$, we get $a_u = 1$, so $u \in \operatorname{supp}(a) \subseteq N_H[v_1]$. Also $u \neq v_1$ (as $c_{v_1} = 0 \neq c_u$), so $u \in P \setminus \{v_2\}$.

  Therefore $P = \{v_2\} \sqcup Q$, whence $|P| = 1 + |Q|$. This contradicts $|P| \equiv 1 \pmod 2$ (from $a \in K_{v_1}$) and $|Q| \equiv 1 \pmod 2$ (from $c \in K_{v_3}$).

Both cases are impossible, so $\mathrm{cl}(G_{A(H)}) \le 4$. $\square$

**Lemma 2.2 (Polynomial Min-Rank on Triangle-Free Graphs).**
*For every integer $n \ge 40^5$, there exists a triangle-free graph $H$ on $n$ vertices with $|E(H)| \ge 1$ such that*
$$\operatorname{mr}(A(H)) \;>\; \frac{1}{40}\, n^{1/5}.$$

*Proof.* First observe two elementary facts for any completion $M \in \mathbb{F}_2^{n \times n}$ of $A(H)$ (so $M_{u, u} = 0$ for all $u \in [n]$, and $E(H) \subseteq E_1(M) := \{\{u, v\} \subseteq [n] : u \neq v,\ M_{u, v} = M_{v, u} = 1\}$) with $\operatorname{rk}_{\mathbb{F}_2}(M) \le r$:
1. **Clique bound $\omega(E_1(M)) \le r + 1$:** If $Q \subseteq [n]$ is a $k$-clique in $E_1(M)$, then the principal submatrix $M|_{Q \times Q}$ equals $J_k - I_k$ ($0$ on the diagonal, $1$ off-diagonal). For even $k$, $(J_k - I_k)^2 = (k - 2) J_k + I_k \equiv I_k \pmod 2$, so $\operatorname{rk}_{\mathbb{F}_2}(J_k - I_k) = k$; for odd $k \ge 1$, the leading $(k-1) \times (k-1)$ principal minor is $J_{k-1} - I_{k-1}$ of rank $k - 1$ (and all rows sum to $0$), so $\operatorname{rk}_{\mathbb{F}_2}(J_k - I_k) = k - 1$. In both cases $k - 1 \le \operatorname{rk}_{\mathbb{F}_2}(M) \le r$, so $\omega(E_1(M)) \le r + 1$.
2. **Turán non-edge bound:** Because $E_1(M)$ is $K_{r+2}$-free, Turán's Theorem gives $|E_1(M)| \le \left(1 - \frac{1}{r+1}\right)\frac{n^2}{2}$. Putting $Z(M) := \binom{[n]}{2} \setminus E_1(M)$, whenever $2(r + 1) \le n$ we have
   $$|Z(M)| \;=\; \binom{n}{2} - |E_1(M)| \;\ge\; \frac{n^2}{2(r + 1)} - \frac{n}{2} \;\ge\; \frac{n^2}{4(r + 1)}. \tag{3}$$

Now fix $n \ge 40^5$, set $p := n^{-3/5} \in (0, 1)$, set $r := \lfloor n^{1/5}/40 \rfloor \ge 1$, and sample $H_0 \sim G(n, p)$. Notice $r + 1 \le 2r \le \frac{1}{20} n^{1/5} < \frac{n}{2}$.
- **Triangle count $T$ in $H_0$:** $\mathbb{E}[T] = \binom{n}{3} p^3 < \frac{n^3}{6} n^{-9/5} = \frac{1}{6} n^{6/5}$, so by Markov's inequality $\Pr[T \ge n^{6/5}] \le \frac{1}{6}$.
- **Lower tail of $X_M := |E(H_0) \cap Z(M)|$:** For every matrix $M \in \mathbb{F}_2^{n \times n}$ of rank $\le r$ with zero diagonal, (3) gives $|Z(M)| \ge \frac{n^2}{4(n^{1/5}/20)} = 5\, n^{9/5}$, so $X_M \sim \mathrm{Bin}(|Z(M)|, p)$ has mean $\mu_M := |Z(M)| p \ge 5\, n^{6/5}$. By Markov's inequality applied to $2^{-X_M}$ and $1 - p/2 \le e^{-p/2}$,
  $$\Pr\big[X_M \le n^{6/5}\big] \;\le\; \Pr\big[X_M \le \mu_M / 2\big] \;\le\; 2^{\mu_M / 2}\,\mathbb{E}[2^{-X_M}] \;=\; 2^{\mu_M / 2}\left(1 - \frac{p}{2}\right)^{|Z(M)|} \;\le\; \exp\!\left(-\frac{1 - \ln 2}{2}\,\mu_M\right).$$
  Since $e > 1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} = \frac{65}{24} > \frac{27}{10}$ and $(27/10)^7 > 1046 > 1024 = 2^{10}$, we have $\ln 2 < \frac{7}{10}$, hence $\frac{1 - \ln 2}{2} > \frac{3}{20}$ and $\Pr[X_M \le n^{6/5}] \le \exp(-\frac{3}{4} n^{6/5})$.
- **Union bound over all rank-$\le r$ matrices:** Every $M \in \mathbb{F}_2^{n \times n}$ of rank $\le r$ factors as $M = U V$ with $U \in \mathbb{F}_2^{n \times r}, V \in \mathbb{F}_2^{r \times n}$, so there are at most $2^{2 n r} = \exp(2 (\ln 2) n r) < \exp\!\left(\frac{14}{10} \cdot \frac{1}{40} n^{6/5}\right) = \exp\!\left(\frac{7}{200} n^{6/5}\right)$ such matrices. Thus
  $$\Pr\big[\exists M \text{ with } \operatorname{rk}(M) \le r,\ M_{u, u} = 0,\ X_M \le n^{6/5}\big] \;<\; \exp\!\left(-\frac{143}{200}\, n^{6/5}\right) \;<\; e^{-2} \;<\; \frac{1}{6}$$
  (using $n^{6/5} \ge 40^6$ and $e > \frac{27}{10} \implies e^2 > 7 > 6$).

With probability $> 1 - \frac{1}{6} - \frac{1}{6} = \frac{2}{3} > 0$, $H_0$ simultaneously satisfies $T < n^{6/5}$ and $X_M > n^{6/5}$ for every rank-$\le r$ matrix $M$ with zero diagonal. Fix such an $H_0$ and form $H$ by deleting one edge from each triangle of $H_0$ (at most $T < n^{6/5}$ deleted edges). Then $H$ is triangle-free, and for every rank-$\le r$ matrix $M$ with zero diagonal, $|E(H) \cap Z(M)| \ge X_M - T > 0$, so $M$ does not complete $A(H)$. Taking $M = \mathbf{0}$ (which has $Z(\mathbf{0}) = \binom{[n]}{2}$) also guarantees $|E(H)| > 0$. Therefore $\operatorname{mr}(A(H)) \ge r + 1 > \frac{1}{40} n^{1/5}$. $\square$

**Theorem 2 (Complete Negative Settlement of Problem 9.4).**
*For every $n \ge 40^5$, there exists an $n \times n$ $(0, 1, \ast)$-matrix $A_n = A(H_n)$ satisfying $\mathrm{cl}(G_{A_n}) = 4$ and $\operatorname{mr}(A_n) > \frac{1}{40} n^{1/5}$. In particular, $\inf\{\mathrm{cl}(G_A) : \operatorname{mr}(A) \ge R\} \le 4$ for every integer $R \ge 1$; no unbounded function of $\operatorname{mr}(A)$ lower-bounds $\mathrm{cl}(G_A)$.*

*Proof.* Immediate from Lemmas 2.1 and 2.2. $\square$

---

## 4. Theorem 3: Exponential Improvement & Near-Linear Resolution of Problem 9.3 (`probl:gap`)

**Lemma 3.1 (Row and Column Min-Rank of $A(H)$).**
*For every graph $H = ([n], E)$, $\operatorname{mr}_{\mathrm{col}}(A(H)) = \operatorname{mr}_{\mathrm{row}}(A(H)) \le \omega(H)$ (with equality $\operatorname{mr}_{\mathrm{col}}(A(H)) = \operatorname{mr}_{\mathrm{row}}(A(H)) = 2$ whenever $H$ is triangle-free with $|E| \ge 1$).*

*Proof.* Because $A(H)$ is symmetric, $\operatorname{mr}_{\mathrm{row}}(A(H)) = \operatorname{mr}_{\mathrm{col}}(A(H))$. Let $J \subseteq [n]$ be any set of $|J| = \omega(H) + 1$ columns. Since $J$ is not a clique in $H$, there exist distinct $u, v \in J$ with $\{u, v\} \notin E(H)$. Check columns $u$ and $v$ in every row $w \in [n]$:
- if $w = u$, $(A(H)_{u, u}, A(H)_{u, v}) = (0, \ast)$ (set $\ast \mapsto 0$ so both entries are $0$);
- if $w = v$, $(A(H)_{v, u}, A(H)_{v, v}) = (\ast, 0)$ (set $\ast \mapsto 0$ so both entries are $0$);
- if $w \notin \{u, v\}$, both $A(H)_{w, u}$ and $A(H)_{w, v}$ lie in $\{1, \ast\}$ (set every $\ast \mapsto 1$ so both entries are $1$).

Thus columns $u$ and $v$ can be completed to identical $(0, 1)$-columns, so $\{u, v\}$ (and hence $J$) is dependent. Therefore $\operatorname{mr}_{\mathrm{col}}(A(H)) \le \omega(H)$. If $\{u, v\} \in E(H)$, the $2 \times 2$ principal submatrix on $\{u, v\}$ is $\bigl(\begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix}\bigr)$ (star-free, rank $2$), so $\operatorname{mr}_{\mathrm{col}}(A(H)) \ge 2$; when $H$ is triangle-free ($\omega(H) = 2$), equality $\operatorname{mr}_{\mathrm{col}}(A(H)) = \operatorname{mr}_{\mathrm{row}}(A(H)) = 2$ follows. $\square$

**Lemma 3.2 (Trivial Gap Ceiling & Haemers Graph Min-Rank Bridge).**
1. *For every $m \times n$ $(0, 1, \ast)$-matrix $A$, $\operatorname{mr}_{\mathrm{col}}(A) \le 1 \implies \operatorname{mr}(A) \le 1$. Hence whenever $\operatorname{mr}(A) \ge 2$, $\max\{\operatorname{mr}_{\mathrm{col}}(A), \operatorname{mr}_{\mathrm{row}}(A)\} \ge 2$ and $\operatorname{mr}(A) / \max\{\operatorname{mr}_{\mathrm{col}}(A), \operatorname{mr}_{\mathrm{row}}(A)\} \le n / 2$.*
2. *For every graph $H$ on $n$ vertices, let $\operatorname{minrk}_{\mathbb{F}_2}(\overline{H})$ be the standard Haemers $\mathbb{F}_2$-minrank of the complement $\overline{H}$ (minimum $\mathbb{F}_2$-rank of an $n \times n$ matrix $M'$ with $M'_{u, u} = 1$ for all $u$ and $M'_{u, v} = 0$ for all non-edges $\{u, v\} \notin E(\overline{H})$, i.e. all edges $\{u, v\} \in E(H)$). Then*
   $$\operatorname{mr}(A(H)) \;\ge\; \operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) - 1.$$

*Proof.*
(1) Assume $\operatorname{mr}_{\mathrm{col}}(A) \le 1$. Partition $[n] = C_0 \sqcup C_1$, where $C_0$ consists of columns containing only $\{0, \ast\}$ and $C_1$ consists of columns containing at least one $1$. No two columns $u, v \in C_1$ can have $(A_{i, u}, A_{i, v}) \in \{(1, 0), (0, 1)\}$ in any row $i$, for otherwise every nonempty subset of $\{u, v\}$ has a star-free odd-sum row ($u$ and $v$ each contain a $1$, and row $i$ gives odd sum on $\{u, v\}$), making $\{u, v\}$ independent and contradicting $\operatorname{mr}_{\mathrm{col}}(A) \le 1$. Hence in every row $i$, all non-star entries in $C_1$ are either all $0$ (complete all stars in row $i$ to $0$, obtaining $\mathbf{0}$) or all $1$ (complete stars in $C_1$ to $1$ and stars in $C_0$ to $0$, obtaining $\mathbf{1}_{C_1}$). Every row of the resulting completion is either $\mathbf{0}$ or $\mathbf{1}_{C_1}$, so $\operatorname{mr}(A) \le 1$. Since $\operatorname{mr}(A) \le n$, whenever $\operatorname{mr}(A) \ge 2$ we have $\max\{\operatorname{mr}_{\mathrm{col}}(A), \operatorname{mr}_{\mathrm{row}}(A)\} \ge 2$ and ratio $\le n / 2$.

(2) Let $M \in \mathbb{F}_2^{n \times n}$ be any completion of $A(H)$, and set $M' := M + J_n$ (where $J_n$ is the all-$1$ matrix of rank $1$). Then $M'_{u, u} = 0 + 1 = 1$ for all $u$, and $M'_{u, v} = 1 + 1 = 0$ for every $\{u, v\} \in E(H) = \binom{[n]}{2} \setminus E(\overline{H})$. Thus $M'$ represents $\overline{H}$, so $\operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) \le \operatorname{rk}_{\mathbb{F}_2}(M') \le \operatorname{rk}_{\mathbb{F}_2}(M) + 1$. Minimizing over $M$ gives $\operatorname{mr}(A(H)) \ge \operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) - 1$. $\square$

**Theorem 3 (Resolution of Problem 9.3 `probl:gap`).**
1. *(Polynomial gap at minimal nontrivial row/column min-rank $2$)* For every $n \ge 40^5$, the triangle-free matrix $A(H_n)$ of Lemma 2.2 satisfies $\operatorname{mr}_{\mathrm{col}}(A(H_n)) = \operatorname{mr}_{\mathrm{row}}(A(H_n)) = 2$ and
   $$\frac{\operatorname{mr}(A(H_n))}{\max\{\operatorname{mr}_{\mathrm{col}}(A(H_n)),\, \operatorname{mr}_{\mathrm{row}}(A(H_n))\}} \;>\; \frac{1}{80}\, n^{1/5} \;=\; \Omega\!\left(n^{1/5}\right).$$
2. *(Self-contained $\Omega(\sqrt{n}/\log n)$ gap)* For every integer $n \ge 64$, there exists an $n$-vertex graph $H$ with $\operatorname{mr}_{\mathrm{col}}(A(H)) = \operatorname{mr}_{\mathrm{row}}(A(H)) \le 2 \log_2 n$ and $\operatorname{mr}(A(H)) > \frac{1}{4}\sqrt{n}$, hence
   $$\frac{\operatorname{mr}(A(H))}{\max\{\operatorname{mr}_{\mathrm{col}}(A(H)),\, \operatorname{mr}_{\mathrm{row}}(A(H))\}} \;>\; \frac{\sqrt{n}}{8 \log_2 n}.$$
3. *(Near-linear $\Omega(n / \log^2 n)$ gap, tight up to $\log^2 n$)* For sufficiently large $n$, there exists an $n$-vertex graph $H$ satisfying
   $$\frac{\operatorname{mr}(A(H))}{\max\{\operatorname{mr}_{\mathrm{col}}(A(H)),\, \operatorname{mr}_{\mathrm{row}}(A(H))\}} \;=\; \Omega\!\left(\frac{n}{\log^2 n}\right),$$
   within a $\log^2 n$ factor of the universal $n/2$ upper bound of Lemma 3.2(1).

*Proof.*
(1) Immediate from Lemmas 2.2 and 3.1.

(2) Sample $H \sim G(n, 1/2)$ with $n \ge 64$.
- *Clique number:* Let $k := \lfloor 2 \log_2 n \rfloor + 1$ (so $k \ge 13$ and $2^{k/2} > n$). By union bound over $k$-subsets,
  $$\Pr[\omega(H) \ge k] \;\le\; \binom{n}{k} 2^{-\binom{k}{2}} \;<\; \frac{n^k}{k!}\, 2^{-k(k-1)/2} \;=\; \frac{2^{k/2}}{k!}\left(\frac{n}{2^{k/2}}\right)^k \;<\; \frac{2^{k/2}}{k!} \;\le\; \frac{1}{6},$$
  since $36 \cdot 2^k \le (k!)^2$ for all $k \ge 4$ (at $k = 4$, $36 \cdot 16 = 576 = (4!)^2$; advancing $k \to k + 1$ multiplies the LHS by $2$ and the RHS by $(k+1)^2 \ge 25 > 2$).
- *Min-rank:* Set $r := \lfloor \sqrt{n} / 4 \rfloor \ge 2$, so $r + 1 \le \frac{3}{2} r \le \frac{3}{8}\sqrt{n} < \frac{n}{2}$. For every $M \in \mathbb{F}_2^{n \times n}$ of rank $\le r$ with zero diagonal, (3) gives $|Z(M)| \ge \frac{n^2}{4(r + 1)} \ge \frac{n^2}{6 r} \ge \frac{2}{3} n^{3/2}$. Since $M$ completes $A(H)$ only if $E(H) \cap Z(M) = \emptyset$, and there are at most $2^{2 n r} \le 2^{\frac{1}{2} n^{3/2}}$ such matrices,
  $$\Pr[\operatorname{mr}(A(H)) \le r] \;\le\; 2^{\frac{1}{2} n^{3/2}} \cdot 2^{-\frac{2}{3} n^{3/2}} \;=\; 2^{-\frac{1}{6} n^{3/2}} \;\le\; 2^{-85} \;<\; \frac{1}{6}.$$

With probability $> \frac{2}{3} > 0$, both $\omega(H) \le k - 1 \le 2 \log_2 n$ and $\operatorname{mr}(A(H)) \ge r + 1 > \frac{\sqrt{n}}{4} \ge 2$ hold. By Lemma 3.2(1) and Lemma 3.1, $2 \le \max\{\operatorname{mr}_{\mathrm{col}}(A(H)), \operatorname{mr}_{\mathrm{row}}(A(H))\} \le \omega(H) \le 2 \log_2 n$ (so the denominator is strictly positive), yielding ratio $> \frac{\sqrt{n}}{8 \log_2 n}$.

(3) Sample a directed Erdős–Rényi random graph $D \sim \mathcal{G}_{n, p}$ on $[n]$ with constant arc probability $p := 1/\sqrt{2} \in (0, 1)$ (each ordered pair $(u, v)$ with $u \neq v$ included independently with probability $1/\sqrt{2}$). Define the undirected graph $\overline{H}$ on $[n]$ by including $\{u, v\} \in E(\overline{H})$ if and only if both directed arcs $(u, v)$ and $(v, u)$ belong to $D$, and let $H$ be the complement of $\overline{H}$. Each unordered pair $\{u, v\} \in \binom{[n]}{2}$ belongs to $E(\overline{H})$ independently with probability $(1/\sqrt{2})^2 = 1/2$, so both $\overline{H}$ and $H$ have the undirected Erdős–Rényi distribution $G(n, 1/2)$. Because every undirected edge $\{u, v\} \in E(\overline{H})$ has both arcs $(u, v), (v, u)$ in $D$, every non-arc $(u, v) \notin A(D)$ is a non-edge $\{u, v\} \notin E(\overline{H})$; hence every matrix $M' \in \mathbb{F}_2^{n \times n}$ representing $\overline{H}$ (i.e. $M'_{u, u} = 1$ for all $u$ and $M'_{u, v} = 0$ for $\{u, v\} \notin E(\overline{H})$) also represents $D$, giving $\operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) \ge \operatorname{minrk}_{\mathbb{F}_2}(D)$. By Golovnev, Regev, and Weinstein (`arXiv:1607.04842`, Theorem 2 `thm_mrk_gnp`, applied to directed $\mathcal{G}_{n, p}$ over $\mathbb{F} = \mathbb{F}_2$ with $p = 1/\sqrt{2}$, where $\log(1/p) = \frac{1}{2}$), $\operatorname{minrk}_{\mathbb{F}_2}(D) = \Omega(n / \log n)$ holds with probability $1 - o(1)$, while $\omega(H) \le 2 \log_2 n$ holds with probability $> \frac{5}{6}$ as proved in (2). By Lemmas 3.1 and 3.2(1)–(2), for sufficiently large $n$ there exists $H$ with $\operatorname{mr}(A(H)) \ge \operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) - 1 \ge \operatorname{minrk}_{\mathbb{F}_2}(D) - 1 = \Omega(n / \log n) \ge 2$ and $2 \le \max\{\operatorname{mr}_{\mathrm{col}}(A(H)), \operatorname{mr}_{\mathrm{row}}(A(H))\} \le 2 \log_2 n$, yielding gap $\Omega(n / \log^2 n)$. $\square$

---

## 5. Proposition 4: Collapse of the Single-Row Fourier LP Relaxation

For any $m \times n$ $(0, 1, \ast)$-matrix $A$ with row star-spaces $W_i := \operatorname{span}_{\mathbb{F}_2}\{e_j : j \in S_i\}$ ($|W_i| = 2^{|S_i|}$), consider the single-row-average Fourier linear program
$$\mathrm{LP}(A) \;:=\; \min\left\{\sum_{u \in \mathbb{F}_2^n} \mu(u) \;\middle|\; \mu \ge 0,\; \mu(\mathbf{0}) = 1,\; \sum_{u \in W_i} \mu(u) = \sum_{u \in a_i + W_i} \mu(u)\ \forall i \in [m]\right\}.$$
We first verify that $\mathrm{LP}(A) \le 2^n / \mathrm{opt}(A)$ holds for every $A$. Since $\mathbf{0} \notin K_A$, the singleton $\{\mathbf{0}\}$ is a solution, so $\mathrm{opt}(A) \ge 1$. Let $L \subseteq \mathbb{F}_2^n$ be any nonempty solution for $A$ (so $(L + L) \cap K_i = \emptyset$ for all $i \in [m]$ by Theorem 5.2), define $\widehat{\mathbf{1}_L}(u) := \sum_{x \in L} (-1)^{\langle u, x \rangle}$, and set $\mu(u) := \widehat{\mathbf{1}_L}(u)^2 / |L|^2 \ge 0$. Then $\mu(\mathbf{0}) = 1$, and Parseval's identity gives $\sum_{u \in \mathbb{F}_2^n} \mu(u) = |L|^{-2}\sum_{x, y \in L}\sum_{u \in \mathbb{F}_2^n} (-1)^{\langle u, x + y \rangle} = 2^n / |L|$. Moreover, for every $i \in [m]$ and $z \in \mathbb{F}_2^n$,
$$\mathbf{1}_{K_i}(z) \;=\; \mathbf{1}[z|_{S_i} = \mathbf{0}]\,\mathbf{1}[\langle a_i, z \rangle = 1] \;=\; \frac{1}{2 |W_i|}\sum_{u \in W_i}\!\Big((-1)^{\langle u, z \rangle} - (-1)^{\langle a_i + u, z \rangle}\Big).$$
Summing $\mathbf{1}_{K_i}(x + y)$ over $(x, y) \in L \times L$ and using $(L + L) \cap K_i = \emptyset$ yields
$$0 \;=\; \sum_{x, y \in L} \mathbf{1}_{K_i}(x + y) \;=\; \frac{1}{2 |W_i|}\left(\sum_{u \in W_i} \widehat{\mathbf{1}_L}(u)^2 - \sum_{u \in a_i + W_i} \widehat{\mathbf{1}_L}(u)^2\right),$$
so $\sum_{u \in W_i} \mu(u) = \sum_{u \in a_i + W_i} \mu(u)$ for every $i \in [m]$. Hence $\mu$ is feasible for $\mathrm{LP}(A)$, proving $\mathrm{LP}(A) \le 2^n / |L|$ for every nonempty solution $L$ and therefore $\mathrm{LP}(A) \le 2^n / \mathrm{opt}(A)$.

**Proposition 4.** *For every integer $r \ge 1$, both the $r \times r$ identity matrix $I_r$ and the $r \times (r + 1)$ matrix $(I_r \mid \ast^T)$ have $\operatorname{mr} = r$ and exact LP value $\mathrm{LP} = r + 1$. In particular, $\log_2 \mathrm{LP}(I_r) / \operatorname{mr}(I_r) = \frac{\log_2(r + 1)}{r} \to 0$, so $\log_2 \mathrm{LP}(A) = \Omega(\operatorname{mr}(A))$ is false.*

*Proof.* For $I_r$ ($W_i = \{\mathbf{0}\}$, $a_i = e_i$), the constraints are $\mu(\mathbf{0}) = 1$ and $\mu(e_i) = \mu(\mathbf{0}) = 1$ for all $i \in [r]$. Since $\mathbf{0}, e_1, \dots, e_r$ are pairwise distinct and $\mu \ge 0$, every feasible $\mu$ satisfies $\sum_u \mu(u) \ge \mu(\mathbf{0}) + \sum_{i=1}^r \mu(e_i) = r + 1$, attained by setting $\mu(\mathbf{0}) = \mu(e_1) = \dots = \mu(e_r) = 1$ and all other $\mu(u) = 0$. For $(I_r \mid \ast^T)$ ($W_i = \{\mathbf{0}, e_{r+1}\}$, $a_i + W_i = \{e_i, e_i + e_{r+1}\}$), the $r + 1$ sets $\{\mathbf{0}\}, a_1 + W_1, \dots, a_r + W_r$ are pairwise disjoint and each satisfies $\mu(a_i + W_i) = \mu(W_i) \ge \mu(\mathbf{0}) = 1$, giving $\sum_u \mu(u) \ge r + 1$, again attained by $\mu(\mathbf{0}) = \mu(e_1) = \dots = \mu(e_r) = 1$ and all other $\mu(u) = 0$. $\square$

---

## 6. Verification Receipt

Verified via `.venv/bin/python -u targets/jukna-1005.1009-minrank/verify.py` (pure Python stdlib, strictly zero floats / zero `math` or `random` imports; exit code `0`, final line `PASS`, UTC `2026-11-28T23:22:08Z`):

1. **`[1/7]` AST self-audit:** Verified `0` float literals and `0` `float`/`math`/`random`/`numpy`/`scipy`/`decimal`/`statistics`/`cmath` references across `verify.py`.
2. **`[2/7]` Theorem 1 (Problem 9.5 & Remark 1.1):** Verified Lemma 1.1 full row min-rank, strict non-star-monotonicity, exact uniform fiber size $2^{n-r}$, and exact vanishing of all $2^r - 1$ nonempty character sums $\sum_{x \in \mathbb{F}_2^n} (-1)^{F_I(x)} = 0$ across $6$ non-star-monotone $\mathbb{F}_2$ matrices (`cyc3_7`, `cyc3_7_dense`, `nonchain_3x6`, `cyc4_8`, `nonchain_4x7`, `overlap_4x8`) $\times$ $5$ nonlinear consistent operators $G$ each (pure `AND`, majority, and $3$ deterministic LCG truth tables), plus a non-star-monotone $3 \times 6$ $\mathbb{F}_3$ matrix over all $3^6 = 729$ inputs (all $27$ fibers have size exactly $27$).
3. **`[3/7]` Lemma 2.1 ($\mathrm{cl}(G_{A(H)}) = 4$):** Verified exact Cayley clique number $\mathrm{cl}(G_{A(H)}) = 4$ exhaustively on all $434$ nonempty triangle-free labeled graphs on $n \in \{2, 3, 4, 5\}$, on $5$ named triangle-free graphs ($K_{3,3}$, $C_7$, Möbius-$8$, Petersen $n = 10$, Grötzsch $n = 11$), and on $8$ deterministic maximal triangle-free graphs on $n \in \{10, 11, 12\}$; also directly verified identity (1) and the Step 3 impossibility of $a_{v_1} = b_{v_2} = c_{v_3} = 1$ over all valid $(a, b, c; v_1, v_2, v_3)$ triples on $C_5$ and $K_{3,3}$.
4. **`[4/7]` $\operatorname{rk}_{\mathbb{F}_2}(J_k - I_k)$, Lemma 3.1, and Grötzsch witness:** Verified $\operatorname{rk}_{\mathbb{F}_2}(J_k - I_k) = k$ (even $k$) / $k - 1$ (odd $k$) for all $k \in \{1, \dots, 30\}$; verified $\operatorname{mr}_{\mathrm{col}}(A(H)) \le \omega(H)$ on $K_3, K_4, C_5, K_{3,3}, \text{Möbius-}8$; and verified exhaustively over all $10$ orthogonal pairs in $\mathbb{F}_2^2 \times \mathbb{F}_2^2$ that the $n = 11$ triangle-free Grötzsch graph has $\operatorname{mr}(A(H)) \ge 3 > 2 = \operatorname{mr}_{\mathrm{col}}(A(H)) = \operatorname{mr}_{\mathrm{row}}(A(H))$ with $\mathrm{cl}(G_{A(H)}) = 4$.
5. **`[5/7]` Exact rational/integer inequalities (Lemma 2.2 & Theorem 3(2)):** Verified exact `Fraction` proofs of $e > 65/24 > 27/10$, $(27/10)^7 > 1024$ ($\ln 2 < 7/10$), $(27/10)^2 > 6$, Lemma 2.2 constants ($\frac{3}{4} - \frac{7}{200} = \frac{143}{200}$, $\frac{143}{200} \cdot 40^6 > 2$), Theorem 3(2) factorial induction $36 \cdot 2^k \le (k!)^2$ for $4 \le k \le 60$, and exact integer Turán/exponent bounds for all $64 \le n \le 500$.
6. **`[6/7]` Lemma 3.2(1)–(2):** Verified $\operatorname{mr}_{\mathrm{col}}(A) \le 1 \implies \operatorname{mr}(A) \le 1$ on $98$ deterministic $3 \times 4$ matrices with $\operatorname{mr}_{\mathrm{col}} \le 1$ (out of $300$ sampled) and verified exact $\operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) - 1 \le \operatorname{mr}(A(H)) \le \operatorname{minrk}_{\mathbb{F}_2}(\overline{H}) + 1$ across $25$ graphs on $n \in \{4, 5, 6\}$.
7. **`[7/7]` Proposition 4 (Fourier LP collapse):** Verified primal feasibility and disjoint-set dual lower-bound certificates proving $\mathrm{LP}(I_r) = \mathrm{LP}(I_r \mid \ast^T) = r + 1$ for all $1 \le r \le 10$.
