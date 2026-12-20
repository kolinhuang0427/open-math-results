# Complete Resolution of Infinitude and Degrees of $\mathrm{sR}_\varphi$ for Kolmogorov Numberings (Teutsch 2007)

**Target:** Jason Teutsch, *"Noncomputable Spectral Sets"*, `arXiv:math/0701904` (Ph.D. dissertation, Indiana University, 2007), Chapter *Open problems* (`open.tex`, L132–136):

> *"For any numbering $\varphi$, let $\mathrm{sR}_\varphi := \{x : (\forall j < x)\: [\varphi_j(0) \neq x]\}$. What are the possible degrees for $\mathrm{sR}_\varphi$ when $\varphi$ is a Kolmogorov numbering? Can $\mathrm{sR}_\varphi$ be finite?"*

**Verdict (completely self-contained, zero external unproved theorems):**
1. **Theorem 1 (`Can sR_φ be finite?` — NO):** For **every** Gödel numbering $\varphi$ (and hence every Kolmogorov numbering), $\mathrm{sR}_\varphi$ is **infinite**. Moreover, for every Kolmogorov numbering $\varphi$, there exists an integer constant $d \ge 1$ such that $\mathrm{sR}_\varphi \cap [M, dM + d] \neq \emptyset$ for all $M \in \mathbb{N}$ (and more generally $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ for all $M \ge 0, k \ge 1$).
2. **Theorem 2 (Strong effective simplicity):** For **every** Kolmogorov numbering $\varphi$, $\mathrm{sR}_\varphi$ is co-c.e. and its complement $A := \overline{\mathrm{sR}_\varphi}$ is **strongly effectively simple** — there exists a total computable function $b : \mathbb{N} \to \mathbb{N}$ such that for all $e \in \mathbb{N}$,
   $$W_e \subseteq \mathrm{sR}_\varphi \implies W_e \subseteq \{0, 1, \dots, b(e)\}.$$
   In particular, $\mathrm{sR}_\varphi$ is immune (contains no infinite c.e. subset) and $A$ is simple.
3. **Theorem 3 (Exact Turing, $wtt$, and $Q$-degrees):** For **every** Kolmogorov numbering $\varphi$,
   $$\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}' \quad (\text{hence } \mathrm{sR}_\varphi \equiv_T \mathbf{0}' \text{ uniquely}), \qquad \text{and} \qquad \overline{\mathrm{sR}_\varphi} \equiv_Q K.$$
4. **Theorem 4 (Strict $m$-degree bounds):** For **every** Kolmogorov numbering $\varphi$, $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$ (neither computable nor $m$-complete).

*(Non-claim: We do not classify the exact truth-table ($\equiv_{tt}$), bounded truth-table ($\equiv_{btt}$), or individual many-one ($\equiv_m$) degrees realized across all Kolmogorov numberings $\varphi$ — in particular, whether $\mathrm{sR}_\varphi \equiv_{tt} \mathbf{0}'$ for every Kolmogorov numbering $\varphi$ is not claimed here.)*

---

## 1. Preliminaries & Conventions

Following Teutsch (`episode_IV.tex`, L841–847):
- Fix $\mathbb{N} = \{0, 1, 2, \dots\}$ and a standard computable pairing bijection $\langle \cdot, \cdot \rangle : \mathbb{N}^2 \to \mathbb{N}$.
- A **Gödel numbering** $\varphi = (\varphi_e)_{e \in \mathbb{N}}$ is a numbering of the partial computable (p.c.) functions such that for every p.c. function $\psi$, there exists a total computable function $f : \mathbb{N} \to \mathbb{N}$ satisfying $\varphi_{f(e)}(x) = \psi(\langle e, x \rangle)$ for all $e, x \in \mathbb{N}$ (meaning both sides converge to the same value or both diverge).
- A **Kolmogorov numbering** is a Gödel numbering for which every such translation function $f$ can be chosen **linearly bounded**, i.e., there exists a constant $c \in \mathbb{N}$ ($c \ge 1$) such that $f(e) \le c e + c$ for all $e \in \mathbb{N}$. *(Note: if the definition is written $f(e) \le c' e$ for all $e \ge 1$, then setting $c := \max(c', f(0), 1)$ yields $f(e) \le c e + c$ for all $e \in \mathbb{N}$, so the two conventions are equivalent.)*
- For any numbering $\varphi$, define
  $$\mathrm{sR}_\varphi := \{x \in \mathbb{N} : (\forall j < x)\,[\varphi_j(0) \neq x]\},$$
  where $\varphi_j(0) \neq x$ holds whenever either $\varphi_j(0)$ diverges or $\varphi_j(0)$ converges to a value distinct from $x$. Note that $0 \in \mathrm{sR}_\varphi$ vacuously (there is no $j < 0$). *(Remark: even under the convention $\mathbb{N} = \{1, 2, \dots\}$, Theorem 1 holds verbatim by replacing $\psi(\langle e, x \rangle) = 0$ at $x = 0$ with $\psi(\langle e, 0 \rangle)\uparrow$, keeping $\psi(\langle e, 1 \rangle) = e$.)*
- Let $W_0, W_1, \dots$ be a fixed standard effective enumeration of all c.e. sets (with finite stage approximations $W_{e,0} \subseteq W_{e,1} \subseteq \cdots$ satisfying $\bigcup_{s \ge 0} W_{e,s} = W_e$), and let $K := \{e \in \mathbb{N} : \varphi_e^{\mathrm{std}}(e) \downarrow\}$ be the standard halting set (with computable enumeration $K_0 \subseteq K_1 \subseteq \cdots$, $\bigcup_{s \ge 0} K_s = K$). Here $\mathbf{0}'$ denotes the degree of $K$ (equivalently $\overline{K}$ under $\equiv_T$, $\equiv_{wtt}$, and $\equiv_{tt}$).
- Recall the standard reducibilities:
  - $X \le_{wtt} Y$ if $X = \Phi^Y$ for an oracle Turing machine $\Phi$ whose oracle queries on input $x$ are all bounded by $u(x)$ for some total computable function $u : \mathbb{N} \to \mathbb{N}$.
  - $X \le_Q Y$ if there is a total computable function $q : \mathbb{N} \to \mathbb{N}$ such that $x \in X \iff W_{q(x)} \subseteq Y$ for all $x \in \mathbb{N}$.
  - $X \le_m Y$ if there is a total computable function $h : \mathbb{N} \to \mathbb{N}$ such that $x \in X \iff h(x) \in Y$ for all $x \in \mathbb{N}$.

---

## 2. Theorem 1: Infinitude and Linear Gap Bound

**Theorem 1.**
1. *For every Gödel numbering $\varphi$, the set $\mathrm{sR}_\varphi$ is infinite.*
2. *For every Kolmogorov numbering $\varphi$, there exists a constant $d \ge 1$ such that for all integers $M \ge 0$ and $k \ge 1$,*
   $$\big|\mathrm{sR}_\varphi \cap [M, \, d(M + k)]\big| \ge k.$$
   *In particular (taking $k = 1$), $\mathrm{sR}_\varphi \cap [M, \, dM + d] \neq \emptyset$ for every $M \in \mathbb{N}$.*

### Proof

Define the partial computable function $\psi : \mathbb{N} \to \mathbb{N}$ on $z = \langle e, x \rangle$ by
$$\psi(\langle e, x \rangle) := \begin{cases} 0 & \text{if } x = 0, \\ e & \text{if } x = 1, \\ \uparrow & \text{otherwise.} \end{cases}$$
Since $\varphi$ is a Gödel numbering, there exists a total computable function $f : \mathbb{N} \to \mathbb{N}$ such that $\varphi_{f(e)}(x) = \psi(\langle e, x \rangle)$ for all $e, x \in \mathbb{N}$. For any distinct $e_1 \neq e_2$ in $\mathbb{N}$, we have $\varphi_{f(e_1)}(1) = e_1 \neq e_2 = \varphi_{f(e_2)}(1)$, so $f$ is **injective**. Moreover, $\varphi_{f(e)}(0) = 0$ for every $e \in \mathbb{N}$.

1. **Every Gödel numbering:** Suppose for contradiction that $\mathrm{sR}_\varphi$ is finite. Since $0 \in \mathrm{sR}_\varphi$, there exists an integer $M \ge 1$ such that $\mathrm{sR}_\varphi \subseteq \{0, 1, \dots, M - 1\}$. Let
   $$S := \{f(0), f(1), \dots, f(M)\}, \qquad N := \max\big(M + 1, \, 1 + \max S\big).$$
   Then $S \subseteq \{0, 1, \dots, N - 1\}$ and $|S| = M + 1$ (by injectivity of $f$). Every $x \in \{M, M + 1, \dots, N - 1\}$ lies outside $\mathrm{sR}_\varphi$, so there exists an index $j_x < x < N$ such that $\varphi_{j_x}(0) = x$. Because each $\varphi_j$ is single-valued at $0$, distinct $x \neq x'$ yield distinct indices $j_x \neq j_{x'}$. Thus $T := \{j_x : M \le x < N\} \subseteq \{0, 1, \dots, N - 1\}$ has cardinality $|T| = N - M$.

   Every $j \in T$ satisfies $\varphi_j(0) \ge M \ge 1$, whereas every $j \in S$ satisfies $\varphi_j(0) = 0$. Therefore $S \cap T = \emptyset$, and hence
   $$N = |\{0, 1, \dots, N - 1\}| \ge |S \cup T| = |S| + |T| = (M + 1) + (N - M) = N + 1,$$
   a contradiction. Thus $\mathrm{sR}_\varphi$ is infinite.

2. **Linear gap bound for Kolmogorov numberings:** If $\varphi$ is a Kolmogorov numbering, choose $d \ge 1$ such that $f(e) \le d e + d$ for all $e \in \mathbb{N}$. Fix integers $M \ge 0$ and $k \ge 1$.
   - If $M = 0$, set $S := \{f(0), \dots, f(k - 1)\}$ (size $k$, all $\le d(k - 1) + d = dk$), and set $N := dk + 1$. Note that $0 \in \mathrm{sR}_\varphi$. For every $x \in \{1, \dots, N - 1\} \setminus \mathrm{sR}_\varphi$, there exists an index $j_x < x < N$ with $\varphi_{j_x}(0) = x \ge 1 > 0$, so $j_x \notin S$. Letting $r := |\{1, \dots, N - 1\} \setminus \mathrm{sR}_\varphi|$, the set $T$ of these $r$ distinct indices is disjoint from $S$ inside $\{0, \dots, N - 1\}$, so $k + r \le N = dk + 1$. Hence $|\mathrm{sR}_\varphi \cap [0, dk]| = N - r \ge k$.
   - If $M \ge 1$, set $S := \{f(0), f(1), \dots, f(M + k - 1)\}$ and $N := d(M + k) + 1$. Then $|S| = M + k$, every $j \in S$ satisfies $j \le d(M + k - 1) + d = d(M + k) = N - 1$, and $\varphi_j(0) = 0$. Let $r := |[M, N) \setminus \mathrm{sR}_\varphi|$. Each $x \in [M, N) \setminus \mathrm{sR}_\varphi$ has an index $j_x < x < N$ with $\varphi_{j_x}(0) = x \ge M \ge 1$, so the set $T$ of these $r$ distinct indices is contained in $\{0, \dots, N - 1\}$ and disjoint from $S$. Thus $(M + k) + r = |S| + |T| \le N$, so
     $$|\mathrm{sR}_\varphi \cap [M, d(M + k)]| = (N - M) - r \ge k.$$
   Setting $k = 1$ gives $\mathrm{sR}_\varphi \cap [M, dM + d] \neq \emptyset$ for all $M \in \mathbb{N}$. $\square$

*(Remark: If $\mathbb{N} = \{1, 2, \dots\}$ and we instead define $\psi(\langle e, 0 \rangle) \uparrow$ and $\psi(\langle e, 1 \rangle) = e$, then $\varphi_j(0)$ diverges for all $j \in S$ while $\varphi_j(0)$ converges for all $j \in T$, so $S \cap T = \emptyset$ holds without using $0 < M$.)*

---

## 3. Theorem 2: Strong Effective Simplicity

**Theorem 2.** *Let $\varphi$ be any Kolmogorov numbering. Then $\mathrm{sR}_\varphi$ is co-c.e., infinite, and there exists a total computable function $b : \mathbb{N} \to \mathbb{N}$ such that for every $e \in \mathbb{N}$,*
$$W_e \subseteq \mathrm{sR}_\varphi \implies W_e \subseteq \{0, 1, \dots, b(e)\}.$$
*In particular, $A := \overline{\mathrm{sR}_\varphi}$ is strongly effectively simple (hence simple), and $\mathrm{sR}_\varphi$ is immune (contains no infinite c.e. subset).*

### Proof

The complement $A := \overline{\mathrm{sR}_\varphi} = \{x \in \mathbb{N} : (\exists j < x)(\exists s)\,[\varphi_{j,s}(0) \downarrow = x]\}$ is c.e., so $\mathrm{sR}_\varphi$ is co-c.e.; by Theorem 1(1), $\mathrm{sR}_\varphi$ is infinite.

Define the partial computable function $\theta : \mathbb{N} \to \mathbb{N}$ on $z = \langle i, y \rangle$ as follows: simulate the effective enumeration $W_{i,0} \subseteq W_{i,1} \subseteq \cdots$ until finding the first element $w \in W_i$ satisfying $w > i^2$ (breaking ties within the same stage by choosing the least such $w$); if found, output $w$ (independent of $y$); otherwise diverge.

Since $\varphi$ is a Kolmogorov numbering, there exist an integer constant $c \ge 1$ and a total computable function $g : \mathbb{N} \to \mathbb{N}$ such that $g(i) \le c i + c$ and $\varphi_{g(i)}(y) = \theta(\langle i, y \rangle)$ for all $i, y \in \mathbb{N}$.

By the Padding Lemma for the standard enumeration $(W_e)_{e \in \mathbb{N}}$, there exists a total computable function $p : \mathbb{N} \to \mathbb{N}$ such that for every $e \in \mathbb{N}$, $W_{p(e)} = W_e$ and $p(e) \ge 2c$. Define the total computable function $b(e) := p(e)^2$.

Note that for every integer $i \ge 2c$ (with $c \ge 1$), we have $c \le c i$, and therefore
$$g(i) \le c i + c \le 2 c i \le i^2.$$

Now fix any $e \in \mathbb{N}$ with $W_e \subseteq \mathrm{sR}_\varphi$, and set $i := p(e) \ge 2c$. Suppose for contradiction that there exists $w \in W_e = W_i$ with $w > b(e) = i^2$. Then the computation of $\theta(\langle i, 0 \rangle)$ halts and outputs some element $w^* \in W_i$ satisfying $w^* > i^2$. Hence
$$\varphi_{g(i)}(0) = \theta(\langle i, 0 \rangle) = w^* \qquad \text{and} \qquad g(i) \le i^2 < w^*,$$
which implies $w^* \notin \mathrm{sR}_\varphi$. This contradicts $w^* \in W_i = W_e \subseteq \mathrm{sR}_\varphi$. Therefore $W_e \subseteq \{0, 1, \dots, b(e)\}$.

In particular, every c.e. subset of $\mathrm{sR}_\varphi$ is finite (so $\mathrm{sR}_\varphi$ is immune), and since $A = \overline{\mathrm{sR}_\varphi}$ is c.e. and co-infinite with $\max W_e \le b(e)$ for all nonempty $W_e \subseteq \overline{A}$, $A$ is strongly effectively simple (hence simple). $\square$

---

## 4. Theorem 3: Exact Turing, $wtt$, and $Q$-Degrees

**Theorem 3.** *For every Kolmogorov numbering $\varphi$,*
$$\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}' \quad (\text{hence } \mathrm{sR}_\varphi \equiv_T \mathbf{0}'), \qquad \text{and} \qquad \overline{\mathrm{sR}_\varphi} \equiv_Q K.$$

### Proof

Let $A := \overline{\mathrm{sR}_\varphi}$ with computable enumeration $A_0 \subseteq A_1 \subseteq \cdots$ ($\bigcup_{s \ge 0} A_s = A$, each $A_s$ finite). Let $d \ge 1$ be the constant from Theorem 1(2) and $b : \mathbb{N} \to \mathbb{N}$ be the total computable bounding function from Theorem 2.

**Upper bounds:** Since $A$ is c.e., $A \le_1 K$ (hence $A \le_Q K$, because $x \in A \iff \{h(x)\} \subseteq K$ where $h$ is a 1-reduction from $A$ to $K$). Likewise, $\mathrm{sR}_\varphi = \overline{A} \le_1 \overline{K} \le_{tt} K$, so $\mathrm{sR}_\varphi \le_{wtt} \mathbf{0}'$ and $\mathrm{sR}_\varphi \le_T \mathbf{0}'$.

**Lower bounds ($K \le_{wtt} A$ and $K \le_Q A$):** Since $A \equiv_{tt} \mathrm{sR}_\varphi$ (a single negation query), proving $K \le_{wtt} A$ yields $K \le_{wtt} \mathrm{sR}_\varphi$ (and hence $\mathbf{0}' \le_T \mathrm{sR}_\varphi$).

By the $s$-$m$-$n$ theorem, define a total computable binary function $h : \mathbb{N}^2 \to \mathbb{N}$ such that $W_{h(x, e)}$ is enumerated by the following deterministic procedure:
- Initialize $z_0 := b(e) + 1$ at stage $s = 0$.
- At stage $s = 0, 1, 2, \dots$:
  1. If $x \in K_s$: enumerate $z_s$ into $W_{h(x, e)}$ and **halt** (enumerate nothing further).
  2. Else if $z_s \in A_s$: set $z_{s+1} := \min\{z' \in \mathbb{N} : z' > z_s \text{ and } z' \notin A_s\}$ (well-defined because $A_s$ is finite) and proceed to stage $s + 1$.
  3. Else ($x \notin K_s$ and $z_s \notin A_s$): set $z_{s+1} := z_s$ and proceed to stage $s + 1$.

By the **Parameter Recursion Theorem** (Kleene/Smullyan), there exists a total computable function $r : \mathbb{N} \to \mathbb{N}$ such that $W_{r(x)} = W_{h(x, r(x))}$ for all $x \in \mathbb{N}$. *(Self-contained recall: by the $s$-$m$-$n$ theorem, pick a total computable $t(a, x)$ such that $W_{t(a, x)}$ simulates $\varphi_a^{\mathrm{std}}(x)$ and, if it converges to some $e$, enumerates $W_{h(x, e)}$; let $v$ be total computable such that $\varphi_{v(a)}^{\mathrm{std}}(x) := t(a, x)$ for all $a, x$. By the standard Recursion Theorem, pick $a_0$ with $\varphi_{a_0}^{\mathrm{std}} = \varphi_{v(a_0)}^{\mathrm{std}}$. Then $r(x) := t(a_0, x)$ is total computable and satisfies $\varphi_{a_0}^{\mathrm{std}}(x) = r(x)$, so $W_{r(x)} = W_{t(a_0, x)} = W_{h(x, r(x))}$ for all $x$.)*

For each $x \in \mathbb{N}$, define the total computable bounds
$$M(x) := b(r(x)) + 1 \ge 1, \qquad u(x) := d \cdot M(x) + d.$$
By Theorem 1(2) (with $k = 1$), the set $\overline{A} \cap [M(x), u(x)] = \mathrm{sR}_\varphi \cap [M(x), u(x)]$ is nonempty. Define
$$z^*(x) := \min\{y \in \mathbb{N} : y \ge M(x) \text{ and } y \in \overline{A}\},$$
so $M(x) \le z^*(x) \le u(x)$ and $[M(x), z^*(x)) \subseteq A$.

Write $(z_s)_{s \ge 0}$ for the sequence generated by the procedure defining $W_{h(x, r(x))}$ (for as long as it has not halted).

**Claim (Invariant).** *For every stage $s$ reached by $W_{h(x, r(x))}$, we have $M(x) \le z_s \le z^*(x) \le u(x)$.*
*Proof.* For $s = 0$, $z_0 = M(x) \le z^*(x) \le u(x)$. Assume the invariant holds at stage $s$, and suppose the procedure proceeds to stage $s + 1$. In branch (3), $z_{s+1} = z_s$. In branch (2), $z_s \in A_s \subseteq A$; since $z^*(x) \notin A$, we have $z_s < z^*(x)$. Because $z^*(x) \notin A \supseteq A_s$, the least $z' > z_s$ with $z' \notin A_s$ satisfies $z_s < z' \le z^*(x)$, preserving the invariant. $\triangleleft$

Now define the oracle Turing machine $\Phi^B(x)$ as follows:
- Initialize $z_0 := M(x)$.
- At stage $s = 0, 1, 2, \dots$:
  1. If $x \in K_s$: output `1` and halt.
  2. Else query $B(z_s)$. If $B(z_s) = 0$ (i.e., $z_s \notin B$): output `0` and halt.
  3. Else if $z_s \in A_s$: set $z_{s+1} := \min\{z' > z_s : z' \notin A_s\}$ and go to stage $s + 1$.
  4. Else: set $z_{s+1} := z_s$ and go to stage $s + 1$.

Notice that for every stage $s$ reached by $\Phi^A(x)$, the sequence $z_0, \dots, z_s$ coincides identically with that of $W_{h(x, r(x))}$. We verify correctness and the query bound for $B = A$:
- **Case 1 ($x \in K$):** Let $s_0 \ge 0$ be the least stage such that $x \in K_{s_0}$. Then $W_{h(x, r(x))}$ halts at stage $s_0$ and enumerates the single element $z_{s_0}$, so $W_{r(x)} = \{z_{s_0}\}$. By the Claim, $z_{s_0} \ge M(x) = b(r(x)) + 1 > b(r(x))$. By Theorem 2, $W_{r(x)} \not\subseteq \overline{A}$, so **$z_{s_0} \in A$**.
  Could $\Phi^A(x)$ output `0` at some stage $s < s_0$? If so, then $z_s \notin A$. Because $A_t \subseteq A$ for all $t \ge s$, we have $z_s \notin A_t$ for all $t \ge s$, so branch (2) of $W_{h(x, r(x))}$ never fires for any $t \in [s, s_0)$, giving $z_{s_0} = z_s \notin A$ — a contradiction. Thus $\Phi^A(x)$ reaches stage $s_0$, sees $x \in K_{s_0}$, and outputs `1`.
- **Case 2 ($x \notin K$):** Branch (1) never fires. Because $[M(x), z^*(x))$ is finite and contained in $A = \bigcup_{s \ge 0} A_s$, there exists a stage $s_1 \ge 0$ with $[M(x), z^*(x)) \subseteq A_{s_1}$. If $\Phi^A(x)$ has not already halted (with output `0`) before stage $s_1$, then at stage $s_1$:
  - if $z_{s_1} = z^*(x)$, then $A(z_{s_1}) = 0$, so $\Phi^A(x)$ outputs `0` at stage $s_1$;
  - if $z_{s_1} < z^*(x)$, then $z_{s_1} \in [M(x), z^*(x)) \subseteq A_{s_1}$, so branch (3) sets $z_{s_1+1} = \min\{z' > z_{s_1} : z' \notin A_{s_1}\} = z^*(x)$ (since $[z_{s_1}, z^*(x)) \subseteq A_{s_1}$ and $z^*(x) \notin A \supseteq A_{s_1}$), and at stage $s_1 + 1$ we have $A(z_{s_1+1}) = 0$, so $\Phi^A(x)$ outputs `0`.
- **Computable use bound:** By the Claim, every oracle query $z_s$ made by $\Phi^A(x)$ satisfies $z_s \le u(x)$ (and in fact $z_s \le u(x)$ holds for every oracle $B$, since the update of $z_s$ depends only on $A_s$). Thus $K \le_{wtt} A \equiv_{tt} \mathrm{sR}_\varphi$, proving $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$ and $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$.
- **$Q$-completeness of $A = \overline{\mathrm{sR}_\varphi}$:** Let $q : \mathbb{N} \to \mathbb{N}$ be a total computable function such that $W_{q(x)} := \{z_s : s \text{ reached by } W_{h(x, r(x))}\}$. Note that by the Claim, $W_{q(x)} \subseteq [M(x), u(x)]$ is **finite** for every $x \in \mathbb{N}$ (so $K \le_Q A$ holds under both the general and finite-set $Q_f$ conventions of $Q$-reducibility). If $x \in K$, let $s_0$ be as in Case 1: every $z_s$ with $s < s_0$ either equals $z_{s+1}$ or belongs to $A_s \subseteq A$, and $z_{s_0} \in A$ as proved above; by backward induction from $s_0$, $W_{q(x)} \subseteq A$. If $x \notin K$, then by the same argument as Case 2, $z_s$ reaches $z^*(x)$ by stage $s_1 + 1$, so $z^*(x) \in W_{q(x)} \setminus A$, hence $W_{q(x)} \not\subseteq A$. Thus $K \le_Q A$, and combined with $A \le_Q K$, we obtain $\overline{\mathrm{sR}_\varphi} \equiv_Q K$. $\square$

---

## 5. Theorem 4: Strict $m$-Degree Bounds

**Theorem 4.** *For every Kolmogorov numbering $\varphi$, we have $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$ (i.e., $\mathrm{sR}_\varphi$ is neither computable nor $m$-complete among co-c.e. sets).*

### Proof

1. **Not computable ($\mathbf{0} <_m \mathrm{sR}_\varphi$):** If $\mathrm{sR}_\varphi$ were computable, it would be an infinite c.e. subset of itself, contradicting Theorem 2 (immunity).
2. **Upper bound ($\mathrm{sR}_\varphi \le_m \overline{K}$):** Since $\mathrm{sR}_\varphi$ is co-c.e. (complement $A$ is c.e.) and $K$ is $m$-complete among c.e. sets, $A \le_m K$, hence $\mathrm{sR}_\varphi = \overline{A} \le_m \overline{K}$.
3. **Not $m$-complete ($\overline{K} \not\le_m \mathrm{sR}_\varphi$):** Suppose for contradiction that $\overline{K} \le_m \mathrm{sR}_\varphi$, equivalently $K \le_m A = \overline{\mathrm{sR}_\varphi}$ via a total computable function $h : \mathbb{N} \to \mathbb{N}$ (so $e \in K \iff h(e) \in A$ for all $e$). We recursively compute a sequence of finite sets $\emptyset = S_0 \subsetneq S_1 \subsetneq S_2 \subsetneq \cdots \subseteq \overline{A} = \mathrm{sR}_\varphi$:
   - Given the canonical index $d_k$ of the explicit finite set $S_k \subseteq \overline{A}$, apply the $s$-$m$-$n$ theorem to obtain a fixed total computable function $g(d, e)$ such that $\varphi_{g(d, e)}^{\mathrm{std}}(y) = 0$ if $h(e) \in D_d$ (where $D_d$ is the finite set with canonical index $d$) and diverges otherwise. By the Parameter Recursion Theorem, compute $m_k \in \mathbb{N}$ effectively from $d_k$ such that $\varphi_{m_k}^{\mathrm{std}} = \varphi_{g(d_k, m_k)}^{\mathrm{std}}$.
   - Then $m_k \in K \iff \varphi_{m_k}^{\mathrm{std}}(m_k) \downarrow \iff h(m_k) \in S_k$.
   - Could $h(m_k) \in S_k$? If so, then $m_k \in K$, hence $h(m_k) \in A$, contradicting $S_k \subseteq \overline{A}$.
   - Therefore $h(m_k) \notin S_k$ and $m_k \notin K$, which gives $h(m_k) \in \overline{A} = \mathrm{sR}_\varphi$. Set $S_{k+1} := S_k \cup \{h(m_k)\}$.

   Because $m_k$ is computed effectively from $S_k$ and $h(m_k) \notin S_k$ at every step, the union $S := \bigcup_{k \ge 0} S_k = \{h(m_k) : k \ge 0\}$ is an **infinite** c.e. subset of $\mathrm{sR}_\varphi$, contradicting Theorem 2 (immunity). $\square$

*(Remarks on Gödel generality, `kolmogorov.tex`, and prior literature:*
1. ***Generalization to every Gödel numbering:*** *Theorems 1(1), 2, 3, and 4 all hold for **every Gödel numbering** $\varphi$ — **only** the linear gap bound $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ in Theorem 1(2) relies on Kolmogorov linearity. Specifically, for any Gödel numbering $\varphi$:*
   - *(Strong effective simplicity)* *Define the p.c. function $\eta(\langle a, e, y \rangle)$ to simulate $\varphi_a(e)$ and, if it converges to $m$, output the first $w \in W_e$ with $w > m$ (least such $w$ at the earliest stage, independent of $y$; diverge otherwise). Pick total computable $s(a, e)$ with $\varphi_{s(a,e)}(y) = \eta(\langle a, e, y\rangle)$ and total computable $v(a)$ with $\varphi_{v(a)}(e) = s(a, e)$; Kleene's Recursion Theorem in $\varphi$ gives $a_0$ with $\varphi_{a_0} = \varphi_{v(a_0)}$. Setting $b(e) := r(e) := s(a_0, e)$, we have $\varphi_{a_0}(e) = r(e)$ and hence $\varphi_{r(e)}(0) = \eta(\langle a_0, e, 0\rangle)$, so if $W_e \subseteq \mathrm{sR}_\varphi$ contained $w > r(e)$, then $\varphi_{r(e)}(0) \downarrow = w^* \in W_e$ with $r(e) < w^*$, contradicting $w^* \in \mathrm{sR}_\varphi$.*
   - *(Computable gap bound & Theorems 3–4)* *With the injective total computable $f$ from Theorem 1(1), set $u(M) := \max(M, \max_{0 \le e \le M} f(e))$. For $M = 0$, $0 \in \mathrm{sR}_\varphi \cap [0, u(0)]$; for $M \ge 1$, the counting argument of Theorem 1(1) with $N := u(M) + 1$ gives $\mathrm{sR}_\varphi \cap [M, u(M)] \neq \emptyset$. Replacing $d \cdot M(x) + d$ by $u(M(x))$ in Theorem 3 yields $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$, $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$, $\overline{\mathrm{sR}_\varphi} \equiv_Q K$ (including $Q_f$), and Theorem 4 follows unchanged.*
2. ***Note on commented-out `kolmogorov.tex`:*** *In `arXiv:math/0701904v1`, `kolmogorov.tex` L11–83 is commented out; its numberings $\psi$ and $\nu$ satisfy $\psi_n(0) \le n$ and $\nu_n(0) \le n + 1$ whenever convergent. By Kleene's Recursion Theorem (choosing $e_0$ with $W_{e_0} = \{f(e_0) + 1\}$ or $\{f(e_0) + 2\}$), neither $\psi$ nor $\nu$ is a Gödel numbering — they are only $K$-acceptable, as explicitly observed by Stephan & Teutsch (*J. Symb. Logic* 77(1):291–307, 2012, Proposition 2.7).*
3. ***Relationship to prior literature:*** *Stephan & Teutsch (*Notre Dame J. Formal Logic* 49(2):107–125, 2008, §5 Theorem 5.2) define $R_{\varphi,s} := \{x : (\forall j)[s(j) < s(x) \implies \varphi_j(0) \neq x]\}$ (which equals $\mathrm{sR}_\varphi$ verbatim when $s = \mathrm{id}$) and prove $\overline{R_{\varphi,s}} \equiv_T K$ for every Gödel numbering $\varphi$ conditional on $s(R_{\varphi,s})$ being unbounded (via Arslanov's Completeness Criterion). Furthermore, under standard binary length $l$, $l(j) < l(x) \implies j < x$ implies $\mathrm{sR}_\varphi \subseteq R_\varphi := \{x : (\forall j)[l(j) < l(x) \implies \varphi_j(0) \neq x]\}$, so once Theorem 1(1) establishes infinitude of $\mathrm{sR}_\varphi$, strong effective simplicity (Thm. 2), $\overline{\mathrm{sR}_\varphi} \equiv_Q K$ (Gill & Morris, *JSL* 39:669–677, 1974), $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$ (Martin 1966; ST08 Thm. 5.2), and $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$ (Post 1944 / simplicity) also follow from known properties of $R_\varphi$. Theorems 1–4 give a self-contained proof of all four properties, with the unsubsumed contributions being (i) unconditional infinitude of $\mathrm{sR}_\varphi$ (answering "Can $\mathrm{sR}_\varphi$ be finite?" = NO), (ii) the linear gap bound for Kolmogorov numberings (Thm. 1(2)), and (iii) direct $wtt$-completeness $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$ (Thm. 3).)*
