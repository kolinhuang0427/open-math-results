# Depth-Three Gate Lower Bounds and Exact Dimension Threshold for $k$-OV

## Scope and Primary Source

- **Primary source:** Nikolai Chukhin, *"Exhaustive Search Is Hard to Beat in Constant Depth for Hyperclique and Orthogonal Vectors"*, `arXiv:2611.06231v1` (`cs.CC`), Section 9 (`\section{Open Problems}\label{sec:open-problems}`), **Question 9.2** (`\label{ques:fixed-k-greater-depth}`, lines 21–26 of `sections/open_problems.tex`; numbered `9.2` in the compiled document via `\newtheorem{theorem}{Theorem}[section]` and `\newtheorem{question}[theorem]{Question}` in `macros.tex`).
- **Verbatim quoted statement (`sections/open_problems.tex`, lines 21–26):**
  > "Finally, for $2$-\problemabbr{OV}, depth-three circuits need $\Omega(n^2)$ wires in every dimension $d\geq(1+\eta)\log n$ (\Cref{thm:main-depth-three}). At every fixed depth, \Cref{thm:main-fixed-depth} gives $n^{k - \varepsilon}$ gates, but in polylogarithmic dimension whose power depends on $\varepsilon$ and $k$.
  >
  > **Question 9.2 (`ques:fixed-k-greater-depth`).** For every fixed $k\geq2$, $h\geq3$, and $\varepsilon>0$, is there a constant $c>0$ such that, for all sufficiently large $n$ and every dimension $d\geq\lceil c\log n\rceil$, depth-$h$ circuits for $k$-$\OV_{n,d}$ require $n^{k-\varepsilon}$ gates?"
- **Exact scope of this proof (honest scoping):**
  - **Completely settled ($h = 3$):** We prove an unconditional, elementary **$\Omega_k(n^k / (\log n)^k)$ gate lower bound** (in particular, $> n^{k - \varepsilon}$ gates for every $\varepsilon > 0$ and all sufficiently large $n$) for **all depth-$3$ De Morgan circuits** ($\Sigma_3$ and $\Pi_3$, as well as depth $\le 2$) computing $k$-$\OV_{n, d}$ for **every fixed $k \ge 2$**. This completely resolves the **$h = 3$ case of Question 9.2** for every $k \ge 2$, every $\varepsilon > 0$, and every $c > 0$ — in fact all the way down to **doubly-logarithmic dimension** $d \ge k\bigl(1 + \lceil \log(k \lceil k \log n \rceil) \rceil\bigr) = k \log \log n + O_k(1)$ (and constant dimension $d \ge 2k$ for top-OR $\Sigma_3$ circuits).
  - **Exact dimension threshold and separations:** We prove matching explicit upper bounds showing that $d = \Theta(\log \log n)$ is the **optimal dimension threshold** (up to constant factors) for depth-$3$ gate lower bounds on $k$-$\OV_{n, d}$: $\Pi_3$ circuits achieve $O_k(n (\log n)^{1/\log k}) = n^{1+o(1)}$ gates for $d \le \lfloor \log_k \log_k n \rfloor$ (and $O_k(n)$ gates at $d = 2k$, separating $\Sigma_3$ from $\Pi_3$ by $\Omega_k(n^{k-1}/(\log n)^k)$), while $\Sigma_4$ circuits achieve $n \cdot (\log n)^{O_k(1)} = n^{1+o(1)}$ gates at $d = k \log \log n + O_k(1)$ (separating depth $3$ from depth $4$).
  - **Still open ($h \ge 4$):** Question 9.2 for depths $h \ge 4$ in logarithmic dimension $d = \lceil c \log n \rceil$ remains open (structural obstructions for $h \ge 4$ are documented in `notes/attack-2-log.md`).
- **Comparison with prior work:** Strictly strengthens Chukhin's Theorem 1.5 (`thm:main-depth-three`, $\Omega_\eta(n^2)$ wires $\implies \Omega(n)$ gates for $k=2$ at $d \ge (1+\eta)\log n$) from wires to gates, from $k=2$ to all $k \ge 2$, and from $(1+\eta)\log n$ to $k \log \log n + O_k(1)$; removes the constant-bottom-fan-in / $d = \Omega(n^2)$ restrictions of Choudhury–Sreenivasaiah (`CS24`/`CS26`); and improves Haoxing Lin's depth-three bound (`arXiv:2608.08578v4`, Section 3.4, `thm:D`, $n^{ck}$ with $c < 1/4$ for sufficiently large $k$ at $d \ge C_{\mathrm{OV}} k \log n$) to exponent $k - o(1)$ for all $k \ge 2$ at $d = k \log \log n + O_k(1)$.

---

## 1. Preliminaries and Definitions

We follow Section 3 (`sections/preliminaries.tex`) of `arXiv:2611.06231v1` verbatim:
- $[n] := \{1, \dots, n\}$, and $\log$ denotes the base-$2$ logarithm.
- **Orthogonal Vectors ($k$-$\OV_{n, d}$):** For integers $k \ge 2$ and $n, d \ge 1$, an instance consists of $k$ lists $A_i = (a_{i, 1}, \dots, a_{i, n})$ ($i \in [k]$) of binary vectors $a_{i, j} \in \{0, 1\}^d$, and
  $$k\text{-}\OV_{n, d}(A_1, \dots, A_k) = 1 \;\Longleftrightarrow\; \exists (j_1, \dots, j_k) \in [n]^k \;\forall q \in [d] : \prod_{i=1}^k a_{i, j_i}[q] = 0.$$
  (List entries are indexed tuples; duplicate vectors within a list are permitted.)
- **Depth-$h$ De Morgan circuits:** A directed acyclic graph whose inputs are literals ($x_v, \neg x_v$) and constants ($0, 1$), whose non-input vertices (*gates*) compute unbounded fan-in $\mathsf{AND}$ or $\mathsf{OR}$, and in which every input-to-output path contains at most $h$ gates. The *gate size* $G(C)$ is the number of non-input gates. We refer to a depth-$3$ circuit whose output gate is an $\mathsf{OR}$ (resp. $\mathsf{AND}$) gate as a $\Sigma_3$ (resp. $\Pi_3$) circuit.
- **Projections and De Morgan duality:** A *projection* $\rho : \{0, 1\}^N \to \{0, 1\}^M$ maps each output coordinate to a literal of the input variables or a constant; it is a projection from $f$ to $g$ ($f \le_{\mathrm{proj}} g$) if $f(x) = g(\rho(x))$ for all $x \in \{0, 1\}^N$. Substituting $\rho$ into a De Morgan circuit for $g$ gives a circuit for $f$ with no larger depth, gate size, or wire size, and with the same output gate type. By De Morgan's laws, swapping $\mathsf{AND}$ and $\mathsf{OR}$ gates and negating all input literals and constants converts a depth-$h$ circuit for $f$ into a depth-$h$ circuit for $\neg f$ with the exact same gate size $G(C)$ and opposite output gate type.
- **Table function $H_{a, b, t}$:** For integers $a, b \ge 1$ and $t \ge 1$, let $H_{a, b, t} : \{0, 1\}^{a b t} \to \{0, 1\}$ on variables $(x_{u, j, r})_{u \in [a],\, j \in [b],\, r \in [t]}$ be defined by
  $$H_{a, b, t}(x) := \bigwedge_{u \in [a]} \bigvee_{j \in [b]} \bigwedge_{r \in [t]} x_{u, j, r}.$$
  Equivalently, $H_{a, b, t}(x) = 1$ iff every row $u \in [a]$ has an entry $(u, j)$ whose $t$ bits are all $1$, and $\neg H_{a, b, t}(x) = 1$ iff some row $u \in [a]$ *fails*, i.e., every column $j \in [b]$ of row $u$ contains some $r_j \in [t]$ with $x_{u, j, r_j} = 0$.

---

## 2. Main Results

**Theorem 1 (Depth-$3$ Gate Lower Bound for $k$-$\OV_{n, d}$, settling $h = 3$ of Question 9.2).**
Let $k \ge 2$ and $n \ge 2$ be integers.
1. **($\Sigma_3$ lower bound at constant and growing dimension):** Let $d \ge 2k$, set $t := \min\bigl(n, \lfloor d / k \rfloor\bigr) \ge 2$, and set $w := \bigl\lfloor (k \log n) / \log t \bigr\rfloor$. If $w \le n$, then every depth-$3$ De Morgan circuit $C$ with an $\mathsf{OR}$ output gate computing $k$-$\OV_{n, d}$ satisfies
   $$G(C) \;>\; \left(\frac{n}{w}\right)^k.$$
   In particular:
   - for every $d \ge 2k$ and every $n$ with $k \log n \le n$, $G(C) > \bigl(n / \lfloor k \log n \rfloor\bigr)^k = \Omega_k\bigl(n^k / (\log n)^k\bigr)$;
   - for $d \ge \lceil c \log n \rceil$ (any fixed $c > 0$) and all sufficiently large $n$, $G(C) = \Omega_k\bigl((n \log \log n / \log n)^k\bigr)$.
2. **($\Pi_3$ lower bound at doubly-logarithmic dimension):** Set $a := k \lceil k \log n \rceil$ and
   $$d_0(k, n) \;:=\; k \bigl(1 + \lceil \log a \rceil\bigr) \;=\; k \log \log n + O_k(1).$$
   If $n \ge 2a$ and $d \ge d_0(k, n)$, then every depth-$3$ De Morgan circuit $C$ with an $\mathsf{AND}$ output gate computing $k$-$\OV_{n, d}$ satisfies
   $$G(C) \;>\; \left\lfloor \frac{n}{a} \right\rfloor^k \;=\; \left\lfloor \frac{n}{k \lceil k \log n \rceil} \right\rfloor^k \;=\; \Omega_k\!\left(\frac{n^k}{(\log n)^k}\right).$$
3. **(All depth-$3$ circuits — $h = 3$ case of Question 9.2):** For every fixed $k \ge 2$, every $n \ge 2a$ (where $a = k \lceil k \log n \rceil$), and every dimension $d \ge d_0(k, n) = k \log \log n + O_k(1)$, every depth-$3$ De Morgan circuit $C$ computing $k$-$\OV_{n, d}$ satisfies
   $$G(C) \;>\; \left\lfloor \frac{n}{k \lceil k \log n \rceil} \right\rfloor^k.$$
   Consequently, for every fixed $k \ge 2$, every $\varepsilon > 0$, and every constant $c > 0$, all sufficiently large $n$ and every $d \ge \lceil c \log n \rceil$ (indeed every $d \ge d_0(k, n)$) require $G(C) > n^{k - \varepsilon}$ gates.

**Theorem 2 (Matching Upper Bounds: Optimality of $d = \Theta(\log \log n)$ and Depth Separations).**
For all integers $k \ge 2$ and $n, d \ge 1$:
1. **($\Pi_3$ upper bound):** $k$-$\OV_{n, d}$ is computed by a $\Pi_3$ circuit $C_{\Pi_3}$ with
   $$G(C_{\Pi_3}) \;\le\; 1 + k^{k^d} + k n (2^d - d - 1).$$
   Consequently:
   - Whenever $d \le \lfloor \log_k(\log_k n) \rfloor = \frac{\log \log n}{\log k} - O_k(1)$, we have $k^{k^d} \le n$ and $2^d \le (\log n)^{1 / \log k}$, so $G(C_{\Pi_3}) = O_k\bigl(n (\log n)^{1/\log k}\bigr) = n^{1 + o(1)}$. Thus the $d = \Theta(\log \log n)$ dimension threshold in Theorem 1(2)–(3) is **optimal up to constant factors**.
   - At constant dimension $d = 2k$, $G(C_{\Pi_3}) = O_k(n)$, giving an unconditional $\Sigma_3$ vs. $\Pi_3$ gate separation of $\Omega_k\bigl(n^{k-1} / (\log n)^k\bigr)$ for $k$-$\OV_{n, 2k}$.
2. **($\Sigma_4$ upper bound and depth-$3$ vs. depth-$4$ separation):** $k$-$\OV_{n, d}$ is computed by a depth-$4$ ($\Sigma_4$) circuit $C_4$ with
   $$G(C_4) \;\le\; 1 + k^d + k (2^d - 1) + k n (2^d - d - 1).$$
   At $d = d_0(k, n) = k \log \log n + O_k(1)$, we have $G(C_4) = O_k\bigl(n (\log n)^k + (\log n)^{k \log k}\bigr) = n \cdot (\log n)^{O_k(1)}$, whereas every depth-$3$ circuit requires $\Omega_k\bigl(n^k / (\log n)^k\bigr)$ gates by Theorem 1(3).

---

## 3. Core Lower-Bound Machinery for the Table Function $H_{a, b, t}$

We include complete, self-contained proofs of the minterm-counting lemma (following Håstad–Jukna–Pudlák [HJP95] and Lin [`2608.08578v4`, Section 3.4, `lem:cnf-count-minterms`]) and a tightened gate-size form of the top-$\mathsf{OR}$ table lower bound that eliminates additive variable terms and sharpens the exponent from $t^w$ to $t^{w+1}$, which is essential for attaining $\Omega_k(n^k / (\log n)^k)$ with zero $\varepsilon$ loss.

For a finite variable set $V$ and a subset $U \subseteq V$, let $\mathbf{1}_U \in \{0, 1\}^V$ denote the assignment with $(\mathbf{1}_U)_v = 1 \iff v \in U$. A *minterm* of a Boolean function $f : \{0, 1\}^V \to \{0, 1\}$ is a set $U \subseteq V$ such that $f(\mathbf{1}_U) = 1$ and $f(\mathbf{1}_W) = 0$ for every proper subset $W \subsetneq U$.

**Lemma 1 (Counting Minterms of a CNF).**
*Let $F$ be a CNF formula over $V$ in which every clause contains at most $w$ distinct positive literals ($w \ge 1$). Then for every integer $s \ge 1$, $F$ has at most $w^s$ minterms of size $s$.*

*Proof.* Fix $s \ge 1$. For any subset $W \subseteq V$ with $|W| \le s$, let $M(W)$ denote the number of size-$s$ minterms $U$ of $F$ satisfying $W \subseteq U$. We show by downward induction on $|W| \in \{0, 1, \dots, s\}$ that $M(W) \le w^{s - |W|}$.
- **Base case ($|W| = s$):** The only candidate size-$s$ superset of $W$ is $W$ itself, so $M(W) \le 1 = w^0$.
- **Inductive step ($|W| < s$):** If $M(W) = 0$, the bound is trivial. Suppose $M(W) > 0$, so $W$ is a proper subset of some minterm $U$ of $F$. By definition of minterm, $F(\mathbf{1}_W) = 0$, so $F$ contains at least one clause $D$ with $D(\mathbf{1}_W) = 0$. Let $D^+ \subseteq V$ be the set of variables occurring positively in $D$, and $D^- \subseteq V$ the set of variables occurring negatively in $D$. Since $D(\mathbf{1}_W) = 0$, every $v \in D^+$ satisfies $v \notin W$, and every $v \in D^-$ satisfies $v \in W$. For any minterm $U \supseteq W$ counted by $M(W)$, every variable in $D^-$ still belongs to $U$, so all negative literals of $D$ remain $0$ under $\mathbf{1}_U$. Because $F(\mathbf{1}_U) = 1$ implies $D(\mathbf{1}_U) = 1$, $U$ must contain at least one variable $v \in D^+$. Therefore
  $$M(W) \;\le\; \sum_{v \in D^+} M(W \cup \{v\}).$$
  Since $D^+ \cap W = \emptyset$, each set $W \cup \{v\}$ has size $|W| + 1$, so by the induction hypothesis $M(W \cup \{v\}) \le w^{s - |W| - 1}$. Because $|D^+| \le w$, we obtain $M(W) \le w \cdot w^{s - |W| - 1} = w^{s - |W|}$.
Taking $W = \emptyset$ gives $M(\emptyset) \le w^s$. $\blacksquare$

**Lemma 2 (Tight Top-$\mathsf{OR}$ Gate Lower Bound for $H_{a, b, t}$).**
*Let $a, b \ge 1$ and $t \ge 2$ be integers, and let $C$ be any depth-$3$ De Morgan circuit with an $\mathsf{OR}$ output gate computing $H_{a, b, t}$. Then for every integer $w$ with $1 \le w \le b$,*
$$G(C) \;\ge\; \min\!\left\{\, t^{w+1},\; \left\lceil \left(\frac{b}{w}\right)^a \right\rceil \,\right\} + 1 \;>\; \min\!\left\{\, t^{w+1},\; \left(\frac{b}{w}\right)^a \,\right\}.$$

*Proof.* Let $g_{\mathrm{out}}$ be the $\mathsf{OR}$ output gate of $C$. We first put $C$ into a normal form without adding gates.

1. **Flattening consecutive $\mathsf{OR}$ gates at the output:** Replace the inputs to $g_{\mathrm{out}}$ by the set of all maximal non-$\mathsf{OR}$ nodes (inputs or $\mathsf{AND}$ gates of $C$) reachable from $g_{\mathrm{out}}$ along directed paths consisting solely of $\mathsf{OR}$ gates. This does not change the function computed at $g_{\mathrm{out}}$. Any constant $0$ wired to $g_{\mathrm{out}}$ may be dropped. No constant $1$, positive literal, or negative literal can remain wired to $g_{\mathrm{out}}$:
   - Constant $1$ or any negative literal $\neg x_{u, j, r}$ would force $C(0^{abt}) = 1$, contradicting $H_{a, b, t}(0^{abt}) = 0$.
   - Any positive literal $x_{u, j, r}$ would force $C(\mathbf{1}_{\{(u, j, r)\}}) = 1$; however, since $t \ge 2$, entry $(u, j)$ contains $t - 1 \ge 1$ zeros and every other entry in row $u$ is all-$0$, so $H_{a, b, t}(\mathbf{1}_{\{(u, j, r)\}}) = 0$.
   Let $\mathcal{U}$ be the deduplicated set of remaining $\mathsf{AND}$ gates feeding into $g_{\mathrm{out}}$; each $u \in \mathcal{U}$ is an original $\mathsf{AND}$ gate of $C$ of depth at most $2$ (since $g_{\mathrm{out}}$ has depth at most $3$ and $C$ is acyclic).

2. **Flattening consecutive $\mathsf{AND}$ gates at level $2$:** For each $u \in \mathcal{U}$, replace its inputs by the set of all maximal non-$\mathsf{AND}$ nodes reachable from $u$ along directed paths consisting solely of $\mathsf{AND}$ gates. Because $u$ has depth at most $2$ in $C$, every proper ancestor of $u$ has depth at most $1$; hence every non-input child of $u$ after flattening is an original depth-$1$ $\mathsf{OR}$ gate of $C$ (whose own inputs are literals and constants — i.e., a clause). Drop constant $1$ children of $u$; if $u$ has a constant $0$ child (or an empty $\mathsf{OR}$ child), then $u \equiv 0$ and we remove $u$ from $\mathcal{U}$. Let $\mathcal{C}_{\mathrm{bot}}$ be the set of all distinct original depth-$1$ $\mathsf{OR}$ gates of $C$ that remain as children of at least one $u \in \mathcal{U}$.

3. **Gate budget:** The output gate $g_{\mathrm{out}}$ is an $\mathsf{OR}$ gate not in $\mathcal{C}_{\mathrm{bot}}$ (by acyclicity of $C$), every $u \in \mathcal{U}$ is an $\mathsf{AND}$ gate, and every $c \in \mathcal{C}_{\mathrm{bot}}$ is an $\mathsf{OR}$ gate. Thus $\{g_{\mathrm{out}}\}$, $\mathcal{U}$, and $\mathcal{C}_{\mathrm{bot}}$ are pairwise disjoint subsets of the non-input gates of $C$, giving
   $$1 + |\mathcal{U}| + |\mathcal{C}_{\mathrm{bot}}| \;\le\; G(C).$$
   Moreover, $C = \bigvee_{u \in \mathcal{U}} F_u$, where each $F_u$ is a CNF whose clauses are either unit literals or gates $c \in \mathcal{C}_{\mathrm{bot}}$.

4. **Random restriction killing heavy clauses:** If $|\mathcal{C}_{\mathrm{bot}}| \ge t^{w+1}$, then $G(C) \ge 1 + |\mathcal{C}_{\mathrm{bot}}| \ge t^{w+1} + 1$ and we are done. Assume henceforth that $|\mathcal{C}_{\mathrm{bot}}| < t^{w+1}$.

   Construct a random restriction $\tau$ by choosing, independently and uniformly at random for each $(u, j) \in [a] \times [b]$, an index $r^*_{u, j} \in [t]$, leaving $y_{u, j} := x_{u, j, r^*_{u, j}}$ free and fixing $x_{u, j, r} := 1$ for all $r \in [t] \setminus \{r^*_{u, j}\}$. Under any such $\tau$, entry $(u, j)$ is all-$1$ iff $y_{u, j} = 1$, so
   $$H_{a, b, t}|_\tau(y) \;=\; H_{a, b, 1}(y) \;=\; \bigwedge_{u \in [a]} \bigvee_{j \in [b]} y_{u, j}.$$

   Call a clause $c \in \mathcal{C}_{\mathrm{bot}}$ *heavy* if it contains $p \ge w + 1$ distinct positive variables. For any heavy $c \in \mathcal{C}_{\mathrm{bot}}$:
   - If two distinct positive variables of $c$ lie in the same entry $(u, j)$, then at least one of them is fixed to $1$ by $\tau$, so $c|_\tau \equiv 1$ with probability $1$.
   - Otherwise, its $p$ positive variables lie in $p$ distinct entries, so they all remain free with probability $t^{-p} \le t^{-(w+1)}$; if any one is fixed to $1$, then $c|_\tau \equiv 1$.
   Thus $\Pr_\tau[c|_\tau \not\equiv 1] \le t^{-(w+1)}$ for every heavy $c \in \mathcal{C}_{\mathrm{bot}}$. By a union bound over all heavy clauses in $\mathcal{C}_{\mathrm{bot}}$,
   $$\Pr_\tau\!\bigl[\exists \text{ heavy } c \in \mathcal{C}_{\mathrm{bot}} : c|_\tau \not\equiv 1\bigr] \;\le\; |\mathcal{C}_{\mathrm{bot}}| \cdot t^{-(w+1)} \;<\; 1.$$
   Hence there exists a restriction $\tau$ under which $c|_\tau \equiv 1$ for every heavy $c \in \mathcal{C}_{\mathrm{bot}}$.

5. **Counting minterms:** Fix such a $\tau$. Dropping clauses that simplify to constant $1$ (and dropping any $F_u|_\tau$ that contains a clause simplifying to constant $0$), every remaining clause of every surviving CNF $F_u|_\tau$ is either a single literal (having $\le 1 \le w$ positive literals) or $c|_\tau$ for a non-heavy $c \in \mathcal{C}_{\mathrm{bot}}$ (fixing variables to $1$ cannot increase the number of positive literals, so it still has at most $w$ distinct positive literals).

   The restricted function $H_{a, b, 1}(y) = \bigvee_{u \in \mathcal{U}} F_u|_\tau(y)$ has $b^a$ minterms of size $a$, obtained by choosing one column $j(u) \in [b]$ in each row $u \in [a]$ and setting $U = \{(u, j(u)) : u \in [a]\}$. Each such $U$ is accepted by some $F_u|_\tau$. For every proper subset $W \subsetneq U$, some row has no $1$, so $H_{a, b, 1}(\mathbf{1}_W) = 0$ and hence $F_u|_\tau(\mathbf{1}_W) = 0$ (as $F_u|_\tau \le H_{a, b, 1}$ pointwise). Thus $U$ is also a size-$a$ minterm of $F_u|_\tau$. By Lemma 1, each $F_u|_\tau$ has at most $w^a$ size-$a$ minterms. Covering all $b^a$ minterms therefore requires
   $$b^a \;\le\; |\mathcal{U}| \cdot w^a \;\implies\; |\mathcal{U}| \;\ge\; \left\lceil \left(\frac{b}{w}\right)^a \right\rceil.$$
   Consequently $G(C) \ge 1 + |\mathcal{U}| \ge \lceil (b/w)^a \rceil + 1$. Combining the two cases completes the proof. $\blacksquare$

---

## 4. Direct Projections into $k$-$\OV_{n, d}$ and Proof of Theorem 1

We give two elementary depth-$0$ projections into $k$-$\OV_{n, d}$: one from $H_{k, n, t}$ (for $\Sigma_3$) and one from $\neg H_{a, k, t}$ (for $\Pi_3$).

**Lemma 3 (Projection for $\Sigma_3$).**
*For all integers $k \ge 2$, $n \ge 1$, $t \ge 1$, and $d \ge k t$, we have $H_{k, n, t} \le_{\mathrm{proj}} k\text{-}\OV_{n, d}$.*

*Proof.* Given an input $x = (x_{i, j, r})_{i \in [k],\, j \in [n],\, r \in [t]}$ to $H_{k, n, t}$, label the first $k t$ coordinates of $\{0, 1\}^d$ by pairs $(p, r) \in [k] \times [t]$, and label any remaining $d - k t$ coordinates by $q \in \{kt+1, \dots, d\}$. For each $i \in [k]$ and $j \in [n]$, define the $j$-th vector $a_{i, j} \in \{0, 1\}^d$ of list $A_i$ by
$$a_{i, j}[p, r] \;:=\; \begin{cases} \neg x_{i, j, r} & \text{if } p = i, \\ 1 & \text{if } p \ne i, \end{cases} \qquad\text{and}\qquad a_{i, j}[q] \;:=\; 0 \quad (q > kt).$$
Every output entry is a literal of $x$ or a constant, so this is a projection. For any tuple $(j_1, \dots, j_k) \in [n]^k$:
- on every padded coordinate $q > kt$, the coordinatewise product is $0^k = 0$;
- on coordinate $(p, r) \in [k] \times [t]$, the coordinatewise product is $1^{k-1} \cdot (\neg x_{p, j_p, r}) = \neg x_{p, j_p, r}$, which equals $0$ iff $x_{p, j_p, r} = 1$.

Hence $(j_1, \dots, j_k)$ is orthogonal iff $x_{p, j_p, r} = 1$ for all $p \in [k]$ and all $r \in [t]$. Therefore an orthogonal tuple exists iff for every $p \in [k]$ there exists $j_p \in [n]$ with $\bigwedge_{r \in [t]} x_{p, j_p, r} = 1$, i.e., iff $H_{k, n, t}(x) = 1$. $\blacksquare$

**Lemma 4 (Projection for $\Pi_3$ at Doubly-Logarithmic Dimension).**
*For all integers $k \ge 2$, $a \ge 1$, $t \ge 1$, $n \ge a t$, and $d \ge k(1 + \lceil \log a \rceil)$, we have $\neg H_{a, k, t} \le_{\mathrm{proj}} k\text{-}\OV_{n, d}$.*

*Proof.* Set $m := \lceil \log a \rceil \ge 0$, so every index $u \in \{0, 1, \dots, a - 1\}$ has a unique $m$-bit binary representation $(\mathrm{bit}_0(u), \dots, \mathrm{bit}_{m-1}(u)) \in \{0, 1\}^m$ (when $a = 1$, $m = 0$ and the agreement block below is empty). Reindex the rows of $H_{a, k, t}$ by $u \in \{0, \dots, a - 1\}$, so the input bits are $(x_{u, i, r})_{u \in \{0, \dots, a-1\},\, i \in [k],\, r \in [t]}$. Set $d_0 := k(1 + m) \le d$, and partition the first $d_0$ coordinates of $\{0, 1\}^d$ into:
- **Agreement block** ($k m$ coordinates indexed by $(p, q) \in [k] \times \{0, \dots, m - 1\}$);
- **Zero-check block** ($k$ coordinates indexed by $p \in [k]$).

For $p \in [k]$, let $p^+ := (p \bmod k) + 1 \in [k]$ be the cyclic successor of $p$; since $k \ge 2$, we have $p^+ \ne p$. For each $i \in [k]$ and each pair $(u, r) \in \{0, \dots, a - 1\} \times [t]$, define a vector $v^{(i)}(u, r) \in \{0, 1\}^d$ as follows:
1. On agreement coordinate $(p, q) \in [k] \times \{0, \dots, m - 1\}$:
   $$v^{(i)}(u, r)[p, q] \;:=\; \begin{cases} \mathrm{bit}_q(u) & \text{if } i = p, \\ 1 - \mathrm{bit}_q(u) & \text{if } i = p^+, \\ 1 & \text{if } i \notin \{p, p^+\}. \end{cases}$$
2. On zero-check coordinate $p \in [k]$:
   $$v^{(i)}(u, r)[p] \;:=\; \begin{cases} x_{u, i, r} & \text{if } i = p, \\ 1 & \text{if } i \ne p. \end{cases}$$
3. On any remaining padding coordinate $q' \in \{d_0 + 1, \dots, d\}$: $v^{(i)}(u, r)[q'] := 0$.

Construct list $A_i$ ($i \in [k]$) of length $n$ by placing the $a t$ vectors $\{v^{(i)}(u, r) : u \in \{0, \dots, a-1\}, r \in [t]\}$ in the first $a t$ positions, and repeating $v^{(i)}(0, 1)$ in the remaining $n - a t \ge 0$ positions. Every coordinate of every list vector is a constant or a variable $x_{u, i, r}$, so this defines a valid projection.

We verify that $k\text{-}\OV_{n, d}(A_1, \dots, A_k) = \neg H_{a, k, t}(x)$. Repeating $v^{(i)}(0, 1)$ does not change the set of vectors occurring in $A_i$, so an orthogonal tuple exists in $A_1 \times \dots \times A_k$ iff there exist $(u_1, r_1), \dots, (u_k, r_k) \in \{0, \dots, a - 1\} \times [t]$ such that $(v^{(1)}(u_1, r_1), \dots, v^{(k)}(u_k, r_k))$ is orthogonal. For such a tuple:
- On padding coordinates $q' > d_0$, the product is always $0$.
- On agreement coordinate $(p, q)$, because $p \ne p^+$, the coordinatewise product is $\mathrm{bit}_q(u_p) \cdot (1 - \mathrm{bit}_q(u_{p^+}))$, which equals $0$ iff $\mathrm{bit}_q(u_p) \le \mathrm{bit}_q(u_{p^+})$. Across all $p \in [k]$, these $k$ inequalities hold simultaneously iff
  $$\mathrm{bit}_q(u_1) \le \mathrm{bit}_q(u_2) \le \dots \le \mathrm{bit}_q(u_k) \le \mathrm{bit}_q(u_1) \;\Longleftrightarrow\; \mathrm{bit}_q(u_1) = \mathrm{bit}_q(u_2) = \dots = \mathrm{bit}_q(u_k).$$
  Holding for every $q \in \{0, \dots, m - 1\}$ is therefore equivalent to $u_1 = u_2 = \dots = u_k$ (for $a = 1$, $m = 0$ and $u_1 = \dots = u_k = 0$ holds automatically).
- On zero-check coordinate $p \in [k]$, the coordinatewise product is $1^{k-1} \cdot x_{u_p, p, r_p} = x_{u_p, p, r_p}$, which equals $0$ iff $x_{u_p, p, r_p} = 0$.

Therefore $(v^{(1)}(u_1, r_1), \dots, v^{(k)}(u_k, r_k))$ is orthogonal iff $u_1 = \dots = u_k =: u$ and $x_{u, i, r_i} = 0$ for every $i \in [k]$. Such a tuple exists iff some row $u \in \{0, \dots, a - 1\}$ has a zero in every column $i \in [k]$, which is precisely the condition $\neg H_{a, k, t}(x) = 1$. $\blacksquare$

### Proof of Theorem 1

1. **($\Sigma_3$ bound):** Let $C$ be a depth-$3$ top-$\mathsf{OR}$ circuit computing $k$-$\OV_{n, d}$ with $d \ge 2k$, $t = \min(n, \lfloor d / k \rfloor) \ge 2$, and $w = \lfloor (k \log n) / \log t \rfloor \le n$. Note $w \ge 2$ since $t \le n$ and $k \ge 2$, so $1 \le w \le n$. By Lemma 3 (since $k t \le d$), $H_{k, n, t} \le_{\mathrm{proj}} k\text{-}\OV_{n, d}$, so substituting the projection into $C$ gives a depth-$3$ top-$\mathsf{OR}$ circuit $C'$ for $H_{k, n, t}$ with $G(C') \le G(C)$. Since $w + 1 > (k \log n) / \log t$, we have $t^{w+1} > n^k \ge (n / w)^k$. Applying Lemma 2 with $(a, b, t, w) = (k, n, t, w)$ gives
   $$G(C) \;\ge\; G(C') \;>\; \min\!\left\{\, t^{w+1},\; \left(\frac{n}{w}\right)^k \,\right\} \;=\; \left(\frac{n}{w}\right)^k.$$
   For $d \ge 2k$ we may take $t = 2$ (using the same projection into the first $2k \le d$ coordinates) to get $w = \lfloor k \log n \rfloor$ and $G(C) > (n / \lfloor k \log n \rfloor)^k$ whenever $k \log n \le n$. For $d \ge \lceil c \log n \rceil$ ($c > 0$ fixed) and sufficiently large $n$, $t = \lfloor d / k \rfloor = \Theta_{k, c}(\log n)$, so $\log t = \log \log n + O_{k, c}(1)$ and $(n / w)^k = \Omega_k((n \log \log n / \log n)^k)$.

2. **($\Pi_3$ bound):** Set $a := k \lceil k \log n \rceil$ and $t := \lfloor n / a \rfloor$. Since $n \ge 2a$, we have $t \ge 2$ and $a t \le n$. Since $k \ge 2$ and $n \ge 2$, $a \ge 4 > 1$, so $t \le n / a < n$ and hence $t^k < n^k$. By Bernoulli's inequality $(1 + x)^k \ge 1 + k x$ applied at $x = 1 / (k - 1)$,
   $$\left(\frac{k}{k - 1}\right)^k \;=\; \left(1 + \frac{1}{k - 1}\right)^k \;\ge\; 1 + \frac{k}{k - 1} \;=\; 2 + \frac{1}{k - 1} \;>\; 2.$$
   Raising both sides to the positive integer exponent $a / k = \lceil k \log n \rceil \ge k \log n$ yields
   $$\left(\frac{k}{k - 1}\right)^a \;=\; \left(\left(\frac{k}{k - 1}\right)^k\right)^{\lceil k \log n \rceil} \;>\; 2^{k \log n} \;=\; n^k \;>\; t^k.$$
   Now let $C$ be any depth-$3$ top-$\mathsf{AND}$ circuit computing $k$-$\OV_{n, d}$ with $d \ge d_0(k, n) = k(1 + \lceil \log a \rceil)$. By Lemma 4, $\neg H_{a, k, t} \le_{\mathrm{proj}} k\text{-}\OV_{n, d}$, yielding a depth-$3$ top-$\mathsf{AND}$ circuit $C_1$ for $\neg H_{a, k, t}$ with $G(C_1) \le G(C)$. Taking the De Morgan complement of $C_1$ yields a depth-$3$ top-$\mathsf{OR}$ circuit $C_2$ for $H_{a, k, t}$ with $G(C_2) = G(C_1) \le G(C)$. Applying Lemma 2 with parameters $(a, b, t, w) = (a, k, t, k - 1)$ (noting $1 \le k - 1 < k$ and $t \ge 2$) yields
   $$G(C) \;\ge\; G(C_2) \;>\; \min\!\left\{\, t^k,\; \left(\frac{k}{k - 1}\right)^a \,\right\} \;=\; t^k \;=\; \left\lfloor \frac{n}{a} \right\rfloor^k.$$

3. **(All depth-$3$ circuits):** Let $C$ be any depth-$3$ De Morgan circuit computing $k$-$\OV_{n, d}$ with $n \ge 2a$ and $d \ge d_0(k, n)$. Notice $d_0(k, n) = k(1 + \lceil \log a \rceil) \ge k(1 + \lceil \log 4 \rceil) = 3k > 2k$, and $k \log n \le a \le n / 2 < n$. A depth-$0$ circuit (a constant or single literal) cannot compute $k$-$\OV_{n, d}$ because $k$-$\OV_{n, d}$ is non-constant and depends on all $k n d \ge 2$ input variables (flipping a single coordinate of an all-$1$ instance where one tuple has a unique $0$ changes the output). Thus $C$ has an output gate, which is either an $\mathsf{OR}$ gate or an $\mathsf{AND}$ gate.
   - If the output gate is $\mathsf{OR}$, Part (1) with $t = 2$ gives $G(C) > (n / \lfloor k \log n \rfloor)^k \ge \lfloor n / a \rfloor^k$ (since $\lfloor k \log n \rfloor \le a$).
   - If the output gate is $\mathsf{AND}$, Part (2) gives $G(C) > \lfloor n / a \rfloor^k$.
   In both cases $G(C) > \lfloor n / (k \lceil k \log n \rceil) \rfloor^k$. Finally, for any fixed $k \ge 2$, $\varepsilon > 0$, and $c > 0$, we have $d_0(k, n) = k \log \log n + O_k(1) \le \lceil c \log n \rceil$ and $\lfloor n / (k \lceil k \log n \rceil) \rfloor^k > n^{k - \varepsilon}$ for all sufficiently large $n$. $\blacksquare$

---

## 5. Matching Upper Bounds and Proof of Theorem 2

Let $k \ge 2$ and $n, d \ge 1$, and write $\mathcal{F} := \{f : [d] \to [k]\}$ (so $|\mathcal{F}| = k^d$). For every $i \in [k]$, $j \in [n]$, and subset $S \subseteq [d]$, define
$$B_{i, j, S} \;:=\; \bigwedge_{\ell \in S} \neg a_{i, j}[\ell], \qquad\text{and}\qquad E_{i, S} \;:=\; \bigvee_{j = 1}^n B_{i, j, S}.$$
By convention, the empty conjunction is $B_{i, j, \emptyset} \equiv 1$, hence $E_{i, \emptyset} \equiv 1$ (since $n \ge 1$).

**Claim (Coordinate-Assignment Representation of $k$-$\OV_{n, d}$).**
$$k\text{-}\OV_{n, d}(A_1, \dots, A_k) \;=\; \bigvee_{f \in \mathcal{F}} \bigwedge_{i = 1}^k E_{i, f^{-1}(i)}.$$

*Proof of Claim.* If $(j_1, \dots, j_k) \in [n]^k$ is orthogonal, then for each $\ell \in [d]$ there exists $f(\ell) \in [k]$ with $a_{f(\ell), j_{f(\ell)}}[\ell] = 0$; for this $f \in \mathcal{F}$, every $i \in [k]$ satisfies $B_{i, j_i, f^{-1}(i)} = 1$ (vacuously if $f^{-1}(i) = \emptyset$), so $E_{i, f^{-1}(i)} = 1$ for all $i \in [k]$, making the right-hand side $1$. Conversely, if some $f \in \mathcal{F}$ satisfies $E_{i, f^{-1}(i)} = 1$ for every $i \in [k]$, then for each $i \in [k]$ we may pick $j_i \in [n]$ with $B_{i, j_i, f^{-1}(i)} = 1$ (picking $j_i = 1$ when $f^{-1}(i) = \emptyset$). Then for every $\ell \in [d]$, setting $i := f(\ell)$ gives $\ell \in f^{-1}(i)$ and hence $a_{i, j_i}[\ell] = 0$, so $(j_1, \dots, j_k)$ is orthogonal. $\blacksquare$

### Proof of Theorem 2

**Bottom-layer sharing:** For $|S| = 0$, $B_{i, j, \emptyset} \equiv 1$ requires $0$ gates; for $|S| = 1$ ($S = \{\ell\}$), $B_{i, j, \{\ell\}} = \neg a_{i, j}[\ell]$ is a literal and requires $0$ gates. Only subsets $S \subseteq [d]$ with $|S| \ge 2$ require a bottom $\mathsf{AND}$ gate, so computing all $B_{i, j, S}$ across $i \in [k], j \in [n], S \subseteq [d]$ uses exactly $k n (2^d - d - 1)$ bottom $\mathsf{AND}$ gates (depth $1$).

1. **($\Pi_3$ circuit $C_{\Pi_3}$):** Distributing the outer $\bigvee_{f \in \mathcal{F}}$ over $\bigwedge_{i \in [k]}$ in the Claim yields
   $$k\text{-}\OV_{n, d} \;=\; \bigwedge_{g : \mathcal{F} \to [k]} \bigvee_{f \in \mathcal{F}} E_{g(f), f^{-1}(g(f))}.$$
   If $f^{-1}(g(f)) = \emptyset$ for some $f \in \mathcal{F}$, then $E_{g(f), \emptyset} \equiv 1$ makes the disjunction for $g$ identically $1$, so it can be omitted from the outer $\bigwedge$. For every remaining $g : \mathcal{F} \to [k]$, expanding $E_{g(f), f^{-1}(g(f))} = \bigvee_{j=1}^n B_{g(f), j, f^{-1}(g(f))}$ and merging the two adjacent disjunctions gives a single level-$2$ $\mathsf{OR}$ gate
   $$D_g \;:=\; \bigvee_{f \in \mathcal{F}} \bigvee_{j = 1}^n B_{g(f), j, f^{-1}(g(f))},$$
   whose inputs are literals (when $|f^{-1}(g(f))| = 1$) and shared level-$1$ $\mathsf{AND}$ gates $B_{i, j, S}$ (when $|f^{-1}(g(f))| \ge 2$). Combining all remaining $D_g$ with one level-$3$ output $\mathsf{AND}$ gate produces a $\Pi_3$ circuit $C_{\Pi_3}$ of depth at most $3$ with
   $$G(C_{\Pi_3}) \;\le\; 1 + k^{k^d} + k n (2^d - d - 1).$$
   If $d \le \lfloor \log_k(\log_k n) \rfloor$, then $k^d \le \log_k n \implies k^{k^d} \le n$, and $2^d \le (\log_k n)^{1/\log k} \le (\log n)^{1/\log k}$ (since $k \ge 2$), whence $G(C_{\Pi_3}) \le 1 + n + k n (\log n)^{1/\log k} = O_k(n (\log n)^{1/\log k})$. At constant $d = 2k$, $G(C_{\Pi_3}) \le 1 + k^{k^{2k}} + k n 2^{2k} = O_k(n)$, whereas Theorem 1(1) gives $G(C) > (n / \lfloor k \log n \rfloor)^k$ for every $\Sigma_3$ circuit computing $k$-$\OV_{n, 2k}$.

2. **($\Sigma_4$ circuit $C_4$):** Computing $E_{i, S} = \bigvee_{j=1}^n B_{i, j, S}$ for all $i \in [k]$ and all nonempty $S \subseteq [d]$ uses $k(2^d - 1)$ level-$2$ $\mathsf{OR}$ gates (recall $E_{i, \emptyset} \equiv 1$ needs $0$ gates). Computing $A_f := \bigwedge_{i \in [k] : f^{-1}(i) \ne \emptyset} E_{i, f^{-1}(i)}$ for each $f \in \mathcal{F}$ uses at most $k^d$ level-$3$ $\mathsf{AND}$ gates, and one level-$4$ output $\mathsf{OR}$ gate computes $\bigvee_{f \in \mathcal{F}} A_f$. This gives a $\Sigma_4$ circuit $C_4$ of depth at most $4$ with
   $$G(C_4) \;\le\; 1 + k^d + k(2^d - 1) + k n (2^d - d - 1).$$
   At $d = d_0(k, n) = k(1 + \lceil \log(k \lceil k \log n \rceil) \rceil)$, we have $2^d \le 2^k \cdot (2 k \lceil k \log n \rceil)^k = O_k((\log n)^k)$ and $k^d = (2^d)^{\log k} = O_k((\log n)^{k \log k})$, giving $G(C_4) = O_k(n (\log n)^k + (\log n)^{k \log k}) = n \cdot (\log n)^{O_k(1)}$, while Theorem 1(3) shows every depth-$3$ circuit for $k$-$\OV_{n, d_0(k, n)}$ requires $\Omega_k(n^k / (\log n)^k)$ gates. $\blacksquare$

---

## 6. Verification

The accompanying exact-arithmetic script `verify.py` (zero floats, zero `/` division operators) independently checks:
1. Exhaustive truth-table equivalence of Lemma 3 ($H_{k, n, t} \le_{\mathrm{proj}} k\text{-}\OV_{n, d}$) across multiple $(k, n, t, d)$ including $k \in \{2, 3\}$ and padded dimensions $d > k t$.
2. Exhaustive truth-table equivalence of Lemma 4 ($\neg H_{a, k, t} \le_{\mathrm{proj}} k\text{-}\OV_{n, d}$) across multiple $(a, k, t, n, d)$ including $a = 1$ ($m = 0$), non-power-of-$2$ $a = 3$, $k \in \{2, 3\}$, padded lists $n > a t$, and padded dimensions $d > d_0$.
3. Explicit DAG construction, depth check, exact gate count, and exhaustive truth-table equivalence of both upper-bound circuits $C_{\Pi_3}$ and $C_4$ of Theorem 2 against direct brute-force evaluation of $k$-$\OV_{n, d}$.
4. Exhaustive verification of Lemma 1 on random and extremal CNFs and exact integer checks of Bernoulli's inequality $(k/(k-1))^k > 2$, $(k/(k-1))^a > n^k > t^k$, and the explicit finite-$n$ lower bounds of Theorem 1 for $k \in \{2, 3, 4, 5, 10\}$.
