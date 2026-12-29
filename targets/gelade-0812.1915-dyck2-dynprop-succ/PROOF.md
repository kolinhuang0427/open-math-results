# Proof: $D_k \in \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$ for all $k \ge 1$

## Target Statement

From Wouter Gelade, Marcel Marquardt, and Thomas Schwentick, *Dynamic Complexity of Formal Languages*, `arXiv:0812.1915v1` (`main.tex:3247–3248`; STACS 2009 / *ACM Trans. Comput. Logic* 13(3):19, 2012):

> We have seen that $D_1 \in \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$. Can it be shown that $D_2 \notin \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$?

**Answer: NO.** We prove that for **every** fixed $k \ge 1$, the $k$-bracket Dyck language $D_k$ belongs to $\mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$ — and moreover requires **no arbitrary precomputed initial auxiliary relations**: it is maintained by a fixed finite schema of updatable auxiliary relations (maximum arity $11$) with quantifier-free update formulas using only $=$, $<$, the input unary predicates $R_\sigma$, and the built-in functions $\mathcal{SUCC} = \{\mathrm{succ}, \mathrm{pre}, \mathrm{min}\}$ (no updatable functions; quantifier-free definable initialization eliminated via Lemma `lem:init`, matching the same restriction satisfied by Proposition `theo:dyckone` for $D_1$ in `0812.1915`).

---

## 1. Model and Signed-Offset Encoding

Let $n \ge 1$ be the universe size, $U = \{1, \dots, n\}$, and $\Sigma_k = \{(_1, )_1, \dots, (_k, )_k\}$. A word structure $W$ assigns at most one symbol $W(p) \in \Sigma_k$ to each $p \in U$ (otherwise $W(p) = \epsilon$), with canonical order $<$, $\mathrm{succ}(u) = \min(u+1, n)$, $\mathrm{pre}(u) = \max(u-1, 1)$, and constant $\mathrm{min} = 1$. Notice that $u = n \iff \mathrm{succ}(u) = u$ and $u = 1 \iff u = \mathrm{min}$.

We use two finite-domain-tagged encodings over $U$ (each finite tag is eliminated by replicating relations across the finitely many tag combinations):

1. **Positions $P_n := \{0, 1, \dots, n\}$:** encoded as $(\mathrm{flag}, u) \in \{0, 1\} \times U$, denoting $0$ if $\mathrm{flag} = 0$ (canonicalizing $u = \mathrm{min}$) and $u$ if $\mathrm{flag} = 1$. Clearly $=$, $<$, $\le$, and predecessor $p \mapsto p - 1$ (for $p \ge 1$: $(0, \mathrm{min})$ if $u = \mathrm{min}$, else $(1, \mathrm{pre}(u))$) are quantifier-free $\mathcal{SUCC}$-definable with nesting depth $\le 1$.

2. **Signed offsets $V_n := [-2n-2, 2n+2]$:** encoded as $(\mathrm{sign}, \mathrm{tag}, m) \in \{+1, -1\} \times \{0, 1, 2, 3, 4\} \times U$, where:
   - $\mathrm{tag} = 0$: $\mathrm{sign} \cdot (m - 1)$ (covers $[-(n-1), n-1]$; canonical $0$ is $(+1, 0, \mathrm{min})$),
   - $\mathrm{tag} = 1$: $\mathrm{sign} \cdot (2n - m)$ (covers $[n, 2n-1]$ and $[-(2n-1), -n]$, with $m = n$ giving $\pm n$ and $m = 1$ giving $\pm(2n-1)$),
   - $\mathrm{tag} = 2$: $\mathrm{sign} \cdot 2n$ (canonical $m = \mathrm{min}$),
   - $\mathrm{tag} = 3$: $\mathrm{sign} \cdot (2n+1)$ (canonical $m = \mathrm{min}$),
   - $\mathrm{tag} = 4$: $\mathrm{sign} \cdot (2n+2)$ (canonical $m = \mathrm{min}$, absorbing $\pm\infty$).

**Lemma 1 (Quantifier-free offset operations).** Every $v \in V_n$ has a unique canonical code (forbidding $(-1, 0, \mathrm{min})$). The negation $v \mapsto -v$ and the absorbing unit shifts
$$\mathrm{add}_1(v, \delta) := \begin{cases} v & \text{if } |v| = 2n+2 \text{ or } \delta = 0, \\ v + \delta & \text{if } |v| \le 2n+1 \text{ and } \delta \in \{-1, +1\} \end{cases}$$
are quantifier-free $\mathcal{SUCC}$-definable (case-splitting on $\mathrm{sign}, \mathrm{tag}$ and testing $\mathrm{succ}(m) = m$ or $m = \mathrm{min}$) with nesting depth $\le 1$, for all $n \ge 1$.

*Proof.* Negation returns $(+1, 0, \mathrm{min})$ on $0$ and flips $\mathrm{sign}$ otherwise. On nonnegative values, $\mathrm{inc}_+(0, m)$ is $(+1, 1, m)$ if $\mathrm{succ}(m) = m$ (since $m = n$ and $2n - n = n$) else $(+1, 0, \mathrm{succ}(m))$; $\mathrm{inc}_+(1, m)$ is $(+1, 2, \mathrm{min})$ if $m = \mathrm{min}$ else $(+1, 1, \mathrm{pre}(m))$; $\mathrm{inc}_+(2, \cdot) = (+1, 3, \mathrm{min})$; $\mathrm{inc}_+(3, \cdot) = \mathrm{inc}_+(4, \cdot) = (+1, 4, \mathrm{min})$. For $\mathrm{dec}_+$: $\mathrm{dec}_+(0, \mathrm{min})$ is $(-1, 1, \mathrm{min})$ if $\mathrm{succ}(\mathrm{min}) = \mathrm{min}$ (i.e. $n = 1$, giving $-1$) else $(-1, 0, \mathrm{succ}(\mathrm{min}))$; for $m \neq \mathrm{min}$, $\mathrm{dec}_+(0, m) = (+1, 0, \mathrm{pre}(m))$; $\mathrm{dec}_+(1, m)$ is $(+1, 0, m)$ if $\mathrm{succ}(m) = m$ else $(+1, 1, \mathrm{succ}(m))$; $\mathrm{dec}_+(2, \cdot) = (+1, 1, \mathrm{min})$; $\mathrm{dec}_+(3, \cdot) = (+1, 2, \mathrm{min})$; $\mathrm{dec}_+(4, \cdot) = (+1, 4, \mathrm{min})$. On negative values, $\mathrm{inc}(v) = -\mathrm{dec}_+(-v)$ and $\mathrm{dec}(v) = -\mathrm{inc}_+(-v)$. Composing at most twice handles any small constant shift $\delta \in \{-2, -1, 0, +1, +2\}$ with nesting depth $\le 2$. $\square$

---

## 2. Levels, Reduced Bracket Stacks, and Three-Way Splitting

For a word structure $W$ of size $n$ and $u \in P_n$, define the prefix level
$$L(u) := \#\{p \in [1, u] : W(p) \text{ is opening}\} - \#\{p \in [1, u] : W(p) \text{ is closing}\},$$
so $L(0) = 0$. For $0 \le a \le b \le n$, define the interval minimum
$$\mu(a, b) := \min\{L(t) : a \le t \le b\},$$
and let $w(a, b] := W(a+1)\cdots W(b)$ (empty if $a = b$). Define:
- **Unmatched opening levels and types:** $\mathrm{Op}(a, b) := \{\ell \in \mathbb{Z} : \mu(a, b) < \ell \le L(b)\}$. For each $\ell \in \mathrm{Op}(a, b)$, let $\mathrm{op}_{a,b}(\ell) \in \{1, \dots, k\}$ be the bracket type at the **last** position $p \in [a+1, b]$ such that $L(p-1) = \ell - 1$ and $L(p) = \ell$.
- **Unmatched closing levels and types:** $\mathrm{Cl}(a, b) := \{\ell \in \mathbb{Z} : \mu(a, b) < \ell \le L(a)\}$. For each $\ell \in \mathrm{Cl}(a, b)$, let $\mathrm{cl}_{a,b}(\ell) \in \{1, \dots, k\}$ be the bracket type at the **first** position $q \in [a+1, b]$ such that $L(q-1) = \ell$ and $L(q) = \ell - 1$.
- **Internal consistency:** $\mathrm{NoFail}(a, b)$ holds iff scanning $w(a, b]$ left-to-right with an initially empty stack never pops an opening bracket of type $\tau$ when encountering a closing bracket of type $\tau' \neq \tau$ (closing brackets on an empty stack are ignored).

Note that $\mathrm{op}_{a,b}$ and $\mathrm{cl}_{a,b}$ are well-defined independently of $\mathrm{NoFail}(a, b)$: because consecutive levels differ by at most $1$, any interval crossing from $\mu(a, b) < \ell$ to $L(b) \ge \ell$ has a unique last upward step $\ell-1 \to \ell$ (an opening bracket), and any interval crossing from $L(a) \ge \ell$ to $\mu(a, b) < \ell$ has a unique first downward step $\ell \to \ell-1$ (a closing bracket). Moreover, $\mathrm{op}_{a,b}(\ell)$ and $\mathrm{cl}_{a,b}(\ell)$ coincide with the bracket types left on the open and close stacks when reducing $w(a, b]$ under single-step cancellations $(_\tau )_{\tau'} \to \epsilon$ (ignoring type mismatch).

**Lemma 2 (Level Span).** Let $W$ have size $n$ with $m$ opening and $c$ closing brackets ($m + c \le n$). Then:
1. For all $t \in P_n$ and $0 \le a \le b \le n$, $L(t), \mu(a, b) \in [-c, m] \subseteq [-n, n]$.
2. Every $\ell \in \mathrm{Op}(a, b)$ lies in $[-n+2, n]$; every $\ell \in \mathrm{Cl}(a, b)$ lies in $[-n+1, n-1]$. In fact, $\mathrm{Op}(a, b) \cup \mathrm{Cl}(a, b) \subseteq [-c+1, m]$.
3. For all $t \in P_n$ and $\ell \in \mathrm{Op}(a, b) \cup \mathrm{Cl}(a, b)$, $|\ell - L(t)| \le n$; for all $\ell_1, \ell_2 \in \mathrm{Op}(a, b) \cup \mathrm{Cl}(a', b')$, $|\ell_1 - \ell_2| \le n - 1$.

*Proof.* (1) At most $m$ opens and $c$ closes occur in any prefix. (2) For an open at $p$, at most $c$ closes occur before $p$ so $L(p) = L(p-1)+1 \ge -c+1$, and $m \ge 1$ implies $c \le n-1$ so $L(p) \ge -n+2$; also $L(p) \le m \le n$. For a close at $q$, at most $c-1$ closes occur before $q$ so $L(q-1) \ge -c+1 \ge -n+1$, and $c \ge 1$ implies $m \le n-1$ so $L(q-1) \le m \le n-1$. (3) Follows immediately from (1)–(2) since $m + c \le n$. $\square$

**Lemma 3 (Dyck characterization).** $\mathrm{word}(W) \in D_k \iff L(n) = 0 \land \mu(0, n) \ge 0 \land \mathrm{NoFail}(0, n)$.

*Proof.* Standard stack characterization of the CFG $S \to SS \mid (_1 S)_1 \mid \cdots \mid (_k S)_k \mid \epsilon$: a left-to-right stack never underflows iff $\mu(0, n) \ge 0$, finishes empty iff $L(n) = 0$, and never encounters a mismatched closing bracket iff $\mathrm{NoFail}(0, n)$. $\square$

**Lemma 4 (Three-way atomic split).** Suppose $W'$ is obtained from $W$ by a single **atomic** change at $x \in U$: either inserting $\sigma \in \Sigma_k$ into an empty slot $W(x) = \epsilon$, or resetting an occupied slot $W(x) \in \Sigma_k$ to $W'(x) = \epsilon$. Let $\delta := (L'(x) - L'(x-1)) - (L(x) - L(x-1)) \in \{-1, +1\}$ be the level shift. Then:
- $L'(t) = L(t)$ for $t < x$, and $L'(t) = L(t) + \delta$ for $t \ge x$.
- For any $0 \le a \le b \le n$:
  - If $b < x$, $\mu'(a, b) = \mu(a, b)$ and $\mathrm{Op}'(a, b), \mathrm{Cl}'(a, b), \mathrm{NoFail}'(a, b)$ are unchanged.
  - If $x \le a$, $\mu'(a, b) = \mu(a, b) + \delta$, $\mathrm{Op}'(a, b) = \mathrm{Op}(a, b) + \delta$ (with $\mathrm{op}'_{a,b}(\ell + \delta) = \mathrm{op}_{a,b}(\ell)$), $\mathrm{Cl}'(a, b) = \mathrm{Cl}(a, b) + \delta$ (with $\mathrm{cl}'_{a,b}(\ell + \delta) = \mathrm{cl}_{a,b}(\ell)$), and $\mathrm{NoFail}'(a, b) = \mathrm{NoFail}(a, b)$.
  - If $a < x \le b$, writing $w'(a, b] = w(a, x-1] \cdot W'(x) \cdot w'(x, b]$:
    1. $\mu'(a, b) = \min(\mu(a, x-1), \mu'(x-1, x), \mu(x, b) + \delta)$, where $\mu'(x-1, x) = L(x-1) - 1$ if $W'(x)$ is closing and $L(x-1)$ otherwise.
    2. $\mathrm{Op}'(a, b)$ is the **disjoint** union of:
       - $O_L := \mathrm{Op}(a, x-1) \cap (-\infty, \min(\mu'(x-1, x), \mu(x, b) + \delta)]$ (types from $\mathrm{op}_{a,x-1}$),
       - $O_M := \mathrm{Op}'(x-1, x) \cap (-\infty, \mu(x, b) + \delta]$, where $\mathrm{Op}'(x-1, x) = \{L(x-1)+1\}$ (type $\tau$) if $W'(x) = (_\tau$, else $\emptyset$,
       - $O_R := \mathrm{Op}(x, b) + \delta$ (types from $\mathrm{op}_{x,b}(\ell - \delta)$).
    3. $\mathrm{Cl}'(a, b)$ is the **disjoint** union of:
       - $C_L := \mathrm{Cl}(a, x-1)$ (types from $\mathrm{cl}_{a,x-1}$),
       - $C_M := \mathrm{Cl}'(x-1, x) \cap (-\infty, \mu(a, x-1)]$, where $\mathrm{Cl}'(x-1, x) = \{L(x-1)\}$ (type $\tau$) if $W'(x) = )_\tau$, else $\emptyset$,
       - $C_R := (\mathrm{Cl}(x, b) + \delta) \cap (-\infty, \min(\mu(a, x-1), \mu'(x-1, x))]$ (types from $\mathrm{cl}_{x,b}(\ell - \delta)$).
    4. $\mathrm{NoFail}'(a, b)$ holds iff $\mathrm{NoFail}(a, x-1)$, $\mathrm{NoFail}(x, b)$, and no type mismatch occurs between $(\mathrm{Op}(a, x-1) \cup \mathrm{Op}'(x-1, x))$ and $(\mathrm{Cl}'(x-1, x) \cup (\mathrm{Cl}(x, b) + \delta))$ at any common level $\ell$.

*Proof.* (1) is immediate from $L'(t) = L(t)$ ($t < x$) and $L'(t) = L(t)+\delta$ ($t \ge x$). (2) The last upward step $\ell - 1 \to \ell$ in $(a, b]$ falls in $(x, b]$ iff $\mu'(x, b) < \ell \le L'(b)$ (giving $O_R$); otherwise $\ell \le \mu'(x, b)$, and it falls at $x$ iff $W'(x) = (_\tau$ and $\ell = L(x-1)+1$ (giving $O_M$); otherwise $\ell \le \min(\mu'(x-1, x), \mu'(x, b))$ and it falls in $(a, x-1]$ (giving $O_L$). Notice $O_L, O_M, O_R$ partition $(\mu'(a, b), L'(b)]$ because if $W'(x) = (_\tau$ then $\mu'(x-1, x) = L(x-1)$ and $\mathrm{Op}(a, x-1) \subseteq (-\infty, L(x-1)]$, while if $W'(x) = )_\tau$ then $\mu'(x-1, x) = L(x-1)-1$ and $O_M = \emptyset$, and if $W'(x) = \epsilon$ then $\mu'(x-1, x) = L(x-1)$ and $O_M = \emptyset$. (3) is completely symmetric using the first downward step $\ell \to \ell-1$ in $(a, b]$ (note $\mathrm{Cl}'(x, b) \subseteq (-\infty, L'(x)]$, and $L'(x) = L(x-1)-1$ when $W'(x) = )_\tau$, so $C_M$ and $C_R$ are disjoint). (4) In the left-to-right stack scan of $w(a, x-1] \cdot W'(x) \cdot w'(x, b]$, a mismatch occurs iff one occurs inside $w(a, x-1]$, inside $w'(x, b]$, or when an unmatched close of $W'(x)$ (at $L(x-1)$) pops the matching level of $\mathrm{Op}(a, x-1)$, or when an unmatched close of $w'(x, b]$ at level $\ell \in \mathrm{Cl}'(x, b)$ pops the matching level $\ell$ of $\mathrm{Op}(a, x-1) \cup \mathrm{Op}'(x-1, x)$ (since $\mathrm{Op}(a, x-1) \le L(x-1)$ and $\mathrm{Op}'(x-1, x) \subseteq \{L(x-1)+1\}$ are disjoint, and $\mathrm{Cl}'(x-1, x) \subseteq \{L(x-1)\}$ is disjoint from $\mathrm{Cl}'(x, b) \subseteq (-\infty, L'(x)]$ when $W'(x) = )_\tau$, while $\mathrm{Op}'(x-1, x) \cap \mathrm{Cl}'(x-1, x) = \emptyset$). $\square$

---

## 3. Schema and Quantifier-Free Update Program

Define the clamping function $\mathrm{cl}(z) := \max(-n-1, \min(n+1, z))$. For each $n \ge 1$, our $\mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$ program maintains the following finite schema of updatable auxiliary relations (replicated over the finite tag/flag values and $\tau \in \{1, \dots, k\}$; maximum universe arity $11$):

1. $\mathrm{MinLeq}(u_1, u_2, s_1; v_1, v_2, s_2)$ ($u_1 \le u_2, v_1 \le v_2 \in P_n$; $s_1, s_2 \in V_n$; arity $6$):
   $$\mathrm{cl}(\mu(u_1, u_2) + s_1) \le \mathrm{cl}(\mu(v_1, v_2) + s_2).$$
2. $\mathrm{OpType}_\tau(a, b; p, s_p)$ ($a \le b, p \in P_n$; $s_p \in V_n$; $\tau \in \{1, \dots, k\}$; arity $4$):
   $$L(p) + s_p \in \mathrm{Op}(a, b) \implies \mathrm{op}_{a,b}(L(p) + s_p) = \tau.$$
3. $\mathrm{ClType}_\tau(a, b; p, s_p)$ ($a \le b, p \in P_n$; $s_p \in V_n$; $\tau \in \{1, \dots, k\}$; arity $4$):
   $$L(p) + s_p \in \mathrm{Cl}(a, b) \implies \mathrm{cl}_{a,b}(L(p) + s_p) = \tau.$$
4. $\mathrm{NoFail}(a, b)$ ($a \le b \in P_n$; arity $2$): $\mathrm{NoFail}(a, b)$.
5. $\mathrm{Ok}(i_1, i_2; j_1, j_2; d; u_1, u_2, s_L; v_1, v_2, s_R)$ ($i_1 \le i_2, j_1 \le j_2, u_1 \le u_2, v_1 \le v_2 \in P_n$; $d, s_L, s_R \in V_n$; arity $11$):
   for every $\ell \in \mathrm{Op}(i_1, i_2)$ with $\ell \le \mathrm{cl}(\mu(u_1, u_2) + s_L)$, if $\ell + d \in \mathrm{Cl}(j_1, j_2)$ and $\ell + d \le \mathrm{cl}(\mu(v_1, v_2) + s_R)$, then $\mathrm{op}_{i_1,i_2}(\ell) = \mathrm{cl}_{j_1,j_2}(\ell + d)$.
6. $\mathrm{accept}$ (arity $0$): $\mathrm{word}(W) \in D_k$.

(Tuples violating $u_1 \le u_2$, etc., are stored as $\mathrm{true}$.)

### Initialization (no precomputation needed)

On the empty word $E_n$, $\mu(u_1, u_2) = 0$ identically, $\mathrm{Op} = \mathrm{Cl} = \emptyset$, and $\mathrm{NoFail} = \mathrm{accept} = \mathrm{true}$. Thus $\mathrm{OpType}_\tau, \mathrm{ClType}_\tau, \mathrm{NoFail}, \mathrm{Ok}, \mathrm{accept}$ initialize to $\mathrm{true}$, and $\mathrm{MinLeq}(u_1, u_2, s_1; v_1, v_2, s_2)$ initializes to $(u_1 \le u_2 \land v_1 \le v_2) \implies \mathrm{cl}(s_1) \le \mathrm{cl}(s_2)$. Since $|s| \ge n+1$ holds iff $\mathrm{tag} \ge 2$ or ($\mathrm{tag} = 1 \land m \neq \mathrm{succ}(m)$), this initialization formula $\beta_{\mathrm{MinLeq}}$ is quantifier-free in $\{=, <, \mathrm{min}, \mathrm{succ}\}$. By Lemma `lem:init` of `0812.1915`, this initialization requires no arbitrary precomputed initial auxiliary relations.

### Quantifier-Free Atomic Update Formulas

Let $W'$ result from an atomic change at $x \in U$ with shift $\delta \in \{-1, +1\}$ and new symbol $W'(x) \in \Sigma_k \cup \{\epsilon\}$. All queries below refer strictly to the **old** state $S$ (no circularity within a step).

**Key clamping lemma.** For any $\mu, \mu' \in [-n, n]$ with $\mu' = \mu + \delta$ ($\delta \in \{-1, 0, +1\}$) and any $s \in V_n$,
$$\mathrm{cl}(\mu' + s) = \mathrm{cl}(\mu + \mathrm{add}_1(s, \delta)).$$
Indeed, if $|s| \le 2n+1$ then $\mathrm{add}_1(s, \delta) = s + \delta$ exactly; if $s = 2n+2$ then both $\mu' + s \ge n+2$ and $\mu + s \ge n+2$ clamp to $n+1$; if $s = -2n-2$ both clamp to $-n-1$. Since $\mathrm{cl}$ is monotone, $\mathrm{cl}(\min(A, B)) = \min(\mathrm{cl}(A), \mathrm{cl}(B))$.

1. **Cap translation (`cap_to_prev`).** For any cap term $c = (u_1, u_2, s)$ in $W'$, define a cap term $\widehat{c}$ in $W$ by:
   $$\widehat{c} := \begin{cases} (u_1, u_2, s) & \text{if } u_2 < x, \\ (u_1, u_2, \mathrm{add}_1(s, \delta)) & \text{if } x \le u_1, \\ (u_1, x-1, s) & \text{if } u_1 < x \le u_2 \land \mathrm{MinLeq}(u_1, x-1, 0;\; x, u_2, \delta), \\ (x, u_2, \mathrm{add}_1(s, \delta)) & \text{otherwise.} \end{cases}$$
   By Lemma 4 and the clamping lemma, $\mathrm{cl}(\mu'(u_1, u_2) + s) = \mathrm{cl}(\mu(\widehat{c}))$ (writing $\mu(u, v, s) := \mu(u, v) + s$). Notice $\mathrm{MinLeq}'(c_1; c_2) \equiv \mathrm{MinLeq}(\widehat{c_1}; \widehat{c_2})$. Note that choosing the smaller of two old-state caps $c_1, c_2$ is simply $\mathrm{if}\ \mathrm{MinLeq}(c_1; c_2)\ \mathrm{then}\ c_1\ \mathrm{else}\ c_2$.

2. **Updating $\mathrm{OpType}_\tau(a, b; p, s_p)$ (and symmetrically $\mathrm{ClType}_\tau$).** Set $s_{\mathrm{old}} := \mathrm{add}_1(s_p, \delta)$ if $p \ge x$, else $s_p$. (Check: if $|s_p| \le 2n+1$, $L(p) + s_{\mathrm{old}} = L'(p) + s_p$ exactly; if $|s_p| = 2n+2$, both exceed $n$ in absolute value so neither lies in $[-n+1, n]$.)
   - If $b < x$: $\mathrm{OpType}_\tau(a, b; p, s_{\mathrm{old}})$.
   - If $x \le a$: $\mathrm{OpType}_\tau(a, b; p, \mathrm{add}_1(s_{\mathrm{old}}, -\delta))$. (If $|s_{\mathrm{old}}| = 2n+2$, both exceed $n$ in magnitude; if $s_p = \pm(2n+1)$ and $p \ge x$ with $\delta = \pm 1$, then $s_{\mathrm{old}} = \pm(2n+2)$ and $\mathrm{add}_1(s_{\mathrm{old}}, -\delta) = \pm(2n+2)$, still outside $[-n+1, n]$ since $|L'(p) + s_p| \ge (2n+1) - n = n+1 > n$.)
   - If $a < x \le b$: by Lemma 4(2) (since $\mu'(x, b) \in [-n, n] \subset (-n-1, n+1)$, comparing $\mathrm{cl}(L(p) + s_{\mathrm{old}})$ with $\mu'(x, b)$ via $\mathrm{MinLeq}(p, p, s_{\mathrm{old}};\; x, b, \delta)$ is exact; and if $W'(x) = (_\sigma$, then $L(x-1)+1 \in [-n+2, n] \subset (-n-1, n+1)$, so equality testing via two $\mathrm{MinLeq}$ calls is exact):
     - If $\neg \mathrm{MinLeq}(p, p, s_{\mathrm{old}};\; x, b, \delta)$: $\mathrm{OpType}_\tau(x, b; p, \mathrm{add}_1(s_{\mathrm{old}}, -\delta))$.
     - Else if $W'(x) = (_\sigma$ and $\mathrm{cl}(L(p) + s_{\mathrm{old}}) = \mathrm{cl}(L(x-1) + 1)$: return $[\sigma = \tau]$.
     - Else: $\mathrm{OpType}_\tau(a, x-1; p, s_{\mathrm{old}})$.
   (Note that if $s_p = \pm(2n+1)$, $p \ge x$, $\delta = \mp 1$, then $s_{\mathrm{old}} = \pm 2n$ and $L(p) \pm 2n$ lies outside $[-n+1, n]$ because $L'(p) = L(p) \mp 1 \in [-n, n]$ forces $L(p) \ge -n+1$ for $+$ and $L(p) \le n-1$ for $-$. The edge case $\mathrm{add}_1(s_{\mathrm{old}}, -\delta) = \pm 2n$ when $s_p = \pm(2n+1)$, $p < x$, $\delta = \pm 1$ also leaves $L(p) \pm 2n$ outside $\mathrm{Op}(a, b) \cup \mathrm{Cl}(a, b)$ by Lemma 2(2): if $\mathrm{Op}(a, b) \neq \emptyset$ then $m \ge 1$ so $L(p) \ge -(n-1)$ and $L(p)+2n \ge n+1 > n$, while $L(p) \le n$ gives $L(p)-2n \le -n < -n+2$; symmetrically if $\mathrm{Cl}(a, b) \neq \emptyset$ then $c \ge 1$ so $L(p) \in [-n, n-1]$ and $\ell \in [-n+1, n-1]$.)

   Symmetrically, for $\mathrm{ClType}_\tau(a, b; p, s_p)$ when $a < x \le b$:
   - If $\neg \mathrm{MinLeq}(p, p, s_{\mathrm{old}};\; a, x-1, 0)$: $\mathrm{ClType}_\tau(a, x-1; p, s_{\mathrm{old}})$.
   - Else if $W'(x) = )_\sigma$ and $\mathrm{cl}(L(p) + s_{\mathrm{old}}) = \mathrm{cl}(L(x-1))$: return $[\sigma = \tau]$.
   - Else: $\mathrm{ClType}_\tau(x, b; p, \mathrm{add}_1(s_{\mathrm{old}}, -\delta))$.

3. **Updating $\mathrm{Ok}(i_1, i_2; j_1, j_2; d; u_1, u_2, s_L; v_1, v_2, s_R)$.** Translate the two caps to old-state caps $\widehat{c_L} = \widehat{(u_1, u_2, s_L)}$ and $\widehat{c_R} = \widehat{(v_1, v_2, s_R)}$. By Lemma 4(2)–(3):
   - $\mathrm{Op}'(i_1, i_2) \cap (-\infty, \mathrm{cl}(\mu(\widehat{c_L}))]$ decomposes into at most $3$ pieces $(L_1, L_2, L_3)$:
     - a left interval piece $(i_1, x-1)$ with shift $s_\ell = 0$ and cap $\min(\widehat{c_L}, \mu_{\mathrm{mid}}, (x, i_2, \delta))$ (if $i_1 < x-1$; omitted if $i_2 < x$ uses $(i_1, i_2, 0, \widehat{c_L})$ directly),
     - a singleton middle piece $\mathrm{MID}(\sigma, x-1, +1)$ iff $i_1 < x \le i_2$, $W'(x) = (_\sigma$, $\mathrm{MinLeq}(x-1, x-1, +1;\; x, i_2, \delta)$, and $\mathrm{MinLeq}(x-1, x-1, +1;\; \widehat{c_L})$,
     - a right interval piece $(x, i_2)$ with shift $s_\ell = \delta$ and cap $\mathrm{add}_1(\widehat{c_L}, -\delta)$ (if $x < i_2$; omitted if $x \le i_1$ uses $(i_1, i_2, \delta, \mathrm{add}_1(\widehat{c_L}, -\delta))$ directly).
     Here $\mu_{\mathrm{mid}} := (x-1, x-1, -1)$ if $W'(x)$ is closing, else $(x-1, x-1, 0)$.
   - Symmetrically, $\mathrm{Cl}'(j_1, j_2) \cap (-\infty, \mathrm{cl}(\mu(\widehat{c_R}))]$ decomposes into at most $3$ pieces $(R_1, R_2, R_3)$:
     - a left interval piece $(j_1, x-1)$ with shift $s_r = 0$ and cap $\widehat{c_R}$ (if $j_1 < x-1$; if $j_2 < x$, use $(j_1, j_2, 0, \widehat{c_R})$ directly and omit the other two pieces),
     - a singleton middle piece $\mathrm{MID}(\sigma, x-1, 0)$ iff $j_1 < x \le j_2$, $W'(x) = )_\sigma$, $\mathrm{MinLeq}(x-1, x-1, 0;\; j_1, x-1, 0)$, and $\mathrm{MinLeq}(x-1, x-1, 0;\; \widehat{c_R})$,
     - a right interval piece $(x, j_2)$ with shift $s_r = \delta$ and cap $\mathrm{add}_1(\min(\widehat{c_R}, (j_1, x-1, 0), \mu_{\mathrm{mid}}), -\delta)$ (if $x < j_2$; if $x \le j_1$, use $(j_1, j_2, \delta, \mathrm{add}_1(\widehat{c_R}, -\delta))$ directly and omit the other two pieces).
     (Note: shifting a cap $(u, v, s)$ by $-\delta$ means $(u, v, \mathrm{add}_1(s, -\delta))$, which is exact on every level $\ell \in [-n, n]$ since both $\ell$ and $\ell + \delta$ lie in $[-n, n] \subset (-n-1, n+1)$.)

   Then $\mathrm{Ok}'$ is the conjunction over the $\le 9$ pairs $(L_\alpha, R_\beta)$ of $\mathrm{PairOk}(L_\alpha, R_\beta, d)$, defined strictly in the old state $S$:
   - **(Interval, Interval)** with shifts $s_\ell, s_r \in \{-1, 0, +1\}$ and caps $c_1, c_2$:
     $\mathrm{Ok}(a_1, b_1;\; a_2, b_2;\; \mathrm{add}_1(\mathrm{add}_1(d, s_\ell), -s_r);\; c_1;\; c_2)$.
     *(Exactness check:* if $|d| \le 2n$, then $d + s_\ell - s_r \in V_n$ is exact. If $|d| \ge 2n+1$, the resulting offset has magnitude $\ge 2n-1$. For $n \ge 2$, $2n-1 \ge n+1 > n-1$, so by Lemma 2(3) both $d$ and $d + s_\ell - s_r$ make $\mathrm{Ok}$ vacuously $\mathrm{true}$; for $n = 1$, no two nonempty subintervals of size $1$ produce distinct shifted brackets of difference $1$.)
   - **($\mathrm{MID}(\tau, p, s_p)$, Interval)** with $s_p \in \{0, 1\}$, $s_r \in \{-1, 0, 1\}$, cap $c_2$:
     let $s_{\mathrm{adj}} := \mathrm{add}_1(\mathrm{add}_1(d, s_p), -s_r)$; return $\mathrm{MinLeq}(p, p, s_{\mathrm{adj}};\; c_2) \implies \mathrm{ClType}_\tau(a_2, b_2;\; p, s_{\mathrm{adj}})$.
     *(Exactness check:* for $|d| \le 2n$ exact; for $|d| \ge 2n+1$, $|s_{\mathrm{adj}}| \ge 2n-1$, and for $n \ge 2$ we have $2n-1 > n \ge |\ell - L(p)|$ by Lemma 2(3), while for $n = 1$ no interval piece exists in $(0, 1]$ after splitting at $x = 1$.)
   - **(Interval, $\mathrm{MID}(\tau', q, s_q)$)** with $s_q = 0$, $s_\ell \in \{-1, 0, 1\}$, cap $c_1$:
     let $s_{\mathrm{adj}} := \mathrm{add}_1(\mathrm{add}_1(-d, s_q), -s_\ell)$; return $\mathrm{MinLeq}(q, q, s_{\mathrm{adj}};\; c_1) \implies \mathrm{OpType}_{\tau'}(a_1, b_1;\; q, s_{\mathrm{adj}})$.
     *(Exactness check:* $|s_{\mathrm{adj}}| \ge 2n > n$ when $|d| \ge 2n+1$.)
   - **($\mathrm{MID}(\tau, p, s_p)$, $\mathrm{MID}(\tau', q, s_q)$):**
     let $s_{\mathrm{adj}} := \mathrm{add}_1(\mathrm{add}_1(d, s_p), -s_q)$; return $\mathrm{cl}(L(p) + s_{\mathrm{adj}}) = \mathrm{cl}(L(q)) \implies \tau = \tau'$ (vacuous in fact since $W'(x)$ cannot be both opening and closing).

   Note that every call in $\mathrm{Ok}'$ queries only old-state relations with finite nesting depth $\le 2$ in $\mathrm{succ}, \mathrm{pre}$ (and branching on the finite tags of $d, s_L, s_R, \dots$ and $R_\sigma(x)$ yields a single fixed finite quantifier-free formula).

4. **Updating $\mathrm{NoFail}(a, b)$.** If $b < x$ or $x \le a$, keep $\mathrm{NoFail}(a, b)$. If $a < x \le b$, apply Lemma 4(4) using $\infty_{\mathrm{cap}} := (0, 0, +(2n+2))$:
   $$\mathrm{NoFail}(a, x-1) \land \mathrm{NoFail}(x, b) \land \mathrm{PairOk}(L_A, R_B, 0) \land \mathrm{PairOk}(L_A, R_M, 0) \land \mathrm{PairOk}(L_M, R_B, 0),$$
   where $L_A = (a, x-1, 0, \infty_{\mathrm{cap}})$ (if $a < x-1$), $R_B = (x, b, \delta, \infty_{\mathrm{cap}})$ (if $x < b$), $L_M = \mathrm{MID}(\sigma, x-1, +1)$ (if $W'(x) = (_\sigma$), and $R_M = \mathrm{MID}(\sigma, x-1, 0)$ (if $W'(x) = )_\sigma$).

5. **Updating $\mathrm{accept}$.** By Lemma 3, we want
   $$\mathrm{MinLeq}'(n, n, 0;\; 0, 0, 0) \land \mathrm{MinLeq}'(0, 0, 0;\; n, n, 0) \land \mathrm{MinLeq}'(0, 0, 0;\; 0, n, 0) \land \mathrm{NoFail}'(0, n).$$
   To avoid needing a built-in constant $\mathrm{max}$ for $n$, we extend the finite tag on every position argument in $P_n$ to $\mathrm{flag} \in \{0, 1, 2\}$, where `0` denotes the constant $0$, `1` denotes a universe element $u \in U$, and `2` denotes the constant $n$ (ignoring the dummy universe coordinate for tags `0` and `2`). All comparisons with `flag = 2` are quantifier-free in $\mathcal{SUCC}$:
   - $u < n \iff \mathrm{succ}(u) \neq u$ and $u = n \iff \mathrm{succ}(u) = u$ (for $u \in U$ with $\mathrm{flag} = 1$),
   - $n < u \iff \mathrm{false}$ and $u \le n \iff \mathrm{true}$,
   - $0 < n \iff \mathrm{true}$, $0 = n \iff \mathrm{false}$, $n < 0 \iff \mathrm{false}$, $n = n \iff \mathrm{true}$, and $n < n \iff \mathrm{false}$ (since $n \ge 1$),
   - $(n, n)$ stays $(n, n)$, $(x, n)$ splits cleanly with $x$ vs $n$,
   - crucially, the predecessor operation $p \mapsto p - 1$ is **only ever applied to the update parameter $x \in U$**, never to any endpoint variable with `flag = 2`,
   - and $\mathrm{accept}'$ substitutes the quantifier-free formulas $\phi^{\mathrm{MinLeq}'}$ and $\phi^{\mathrm{NoFail}'}$ into $\mathrm{MinLeq}'((2,\mathrm{min}),(2,\mathrm{min}),0;\;(0,\mathrm{min}),(0,\mathrm{min}),0) \land \mathrm{MinLeq}'((0,\mathrm{min}),(0,\mathrm{min}),0;\;(2,\mathrm{min}),(2,\mathrm{min}),0) \land \mathrm{MinLeq}'((0,\mathrm{min}),(0,\mathrm{min}),0;\;(0,\mathrm{min}),(2,\mathrm{min}),0) \land \mathrm{NoFail}'((0,\mathrm{min}),(2,\mathrm{min}))$.
   This eliminates $n$ completely using only $\mathrm{succ}, \mathrm{min}$ and the finite 3-valued flag. *(Note: in the source proof of Lemma `lem:init` at `main.tex:951`, the polarity of $I_0$ and $\neg I_0$ is harmlessly swapped; the intended formula is $(\neg I_0 \land \beta_R) \lor (I_0 \land R)$.)*

### Handling Non-Atomic Updates (Overwrites and Empty Resets)

For arbitrary updates $\mathrm{op}(x)$ in $\Delta_n$:
- If $\mathrm{op} = \mathrm{reset}$ and $W(x) = \epsilon$, or $\mathrm{op} = \mathrm{ins}_\sigma$ and $W(x) = \sigma$: leave every relation unchanged.
- If $\mathrm{op} = \mathrm{reset}$ and $W(x) = \tau$: apply the atomic formula $\phi^R_{\mathrm{reset}_\tau}(x; \bar y)$.
- If $\mathrm{op} = \mathrm{ins}_\sigma$ and $W(x) = \epsilon$: apply the atomic formula $\phi^R_{\mathrm{ins}_\sigma}(x; \bar y)$.
- If $\mathrm{op} = \mathrm{ins}_\sigma$ and $W(x) = \tau \neq \sigma$: apply the single finite quantifier-free formula obtained by syntactically substituting each relation atom $Q(\bar t)$ in $\phi^R_{\mathrm{ins}_\sigma}(x; \bar y)$ with $\phi^Q_{\mathrm{reset}_\tau}(x; \bar t)$ (guarded by $R_\tau(x)$). Since the schema and formulas are fixed and finite, this yields a single quantifier-free $\mathcal{SUCC}$-formula with nesting depth $\le 4$ before Lemma `lem:init` (at most $2$ per atomic step, $4$ after overwrite substitution) and $\le 5$ after applying Lemma `lem:init` (which adds one $\mathrm{succ}$ check inside $\beta_{\mathrm{MinLeq}}$), using no arbitrary precomputed initial auxiliary relations.

---

## 4. Induction and Conclusion

By induction on the length of any update sequence $\alpha \in \Delta_n^+$ starting from $E_n$:
- **Base case:** On $E_n$, the quantifier-free initialization establishes Invariants (1)–(6).
- **Inductive step:** Assuming Invariants (1)–(6) hold in state $S$ representing $W$, each atomic update formula computes Invariants (1)–(6) for $W'$ strictly from $S$ by Lemmas 1–4 and the clamping lemma. Composing $\phi_{\mathrm{reset}_\tau}$ followed by $\phi_{\mathrm{ins}_\sigma}$ computes the exact state after an overwrite $W(x) = \tau \mapsto \sigma$ in a single step, via the intermediate valid word structure $W_{\mathrm{mid}}$ with $W_{\mathrm{mid}}(x) = \epsilon$.

Hence for every $n \ge 1$ and every $\alpha \in \Delta_n^+$, $\alpha(E_n') \models \mathrm{accept} \iff \mathrm{word}(\alpha(E_n)) \in D_k$. Therefore:

**Theorem.** For every fixed integer $k \ge 1$, $\mathrm{Dyn}(D_k) \in \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$ (even without arbitrary precomputed initial auxiliary relations, using only the built-in functions $\mathcal{SUCC} = \{\mathrm{succ}, \mathrm{pre}, \mathrm{min}\}$, the canonical order $<$, and updatable auxiliary relations of maximum arity $11$ initialized via Lemma `lem:init`). In particular, $D_2 \in \mathrm{DynPROP}(\mathcal{SUCC}, \mathrm{Rel})$, answering the open question of `arXiv:0812.1915` (`main.tex:3247–3248`) in the negative. $\square$

---

## 5. Computational Verification

See [verify.py](verify.py), executed with `.venv/bin/python -B -W error -u targets/gelade-0812.1915-dyck2-dynprop-succ/verify.py` (exit 0, AST-pure with zero float literals, zero `float()`, zero `/`, stdlib-only imports):
- Exhaustive verification of the `SVal` encoding $[-2n-2, 2n+2]$ and `s_inc`/`s_dec`/`s_neg` for $n = 1, \dots, 12$, plus exhaustive verification of $\beta_{\mathrm{MinLeq}}$ over all canonical and non-canonical `SVal` pairs for $n = 1, \dots, 8$.
- Exhaustive verification using strict `SuccOracle` access (exposing only `min`, `succ`, `pre`; zero access to $n$/`max`), full 3-flag positions $\mathrm{flag} \in \{0, 1, 2\}$, and true `Lemma lem:init` ($I_0 = \mathrm{false}$ initially, including no-op first updates $\mathrm{reset}(x)$ on $E_n$) across all $n = 1$ ($25$ transitions, exhaustive over every tuple of all relations) and $n = 2$ ($250$ multi-step transitions plus all $80$ atomic and $120$ overwrite flat single-step oracle transitions, $k = 2$).
- Exhaustive verification of the Level Span and bracket-range lemma across all $5^n$ words for $n = 1, \dots, 5$.
- Adversarial boundary sequences (deep nesting, extreme shifts, open$\leftrightarrow$close overwrites, no-op step-1 resets) and $1{,}120$ randomized multi-step update sequences for $k \in \{2, 3\}$ and $n \in \{1, \dots, 7\}$ with 3-flag positions and true `Lemma lem:init`.
- Exhaustive length-3 overwrite check ($125$ words, $k = 2$) plus $120$ flat single-step oracle transitions ($n = 4, k = 2$, 3-flag `FlatOracle`).
