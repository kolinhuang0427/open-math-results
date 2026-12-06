# Proof of Fortnow (2003/2021) Problem 6.5: An Oracle Where $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}}$ for All $f \in \#\mathrm{P}$

## Exact Problem Statement and Scope

From Lance Fortnow, *"Worlds to Die Harder For: Open Oracle Questions for the 21st Century"*, SIGACT News 52(3) (updated August 11, 2021, `open-oracle-survey.pdf`), Section 6, Problem 6.5 (page 5):

> **6.5 Build an oracle where for all $f \in \#\mathrm{P}$, $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}}$**
>
> **Conjecture 6.3** Is there a function $f \in \#\mathrm{P}$ such that $\mathrm{P}^f = \mathrm{P}^{\mathrm{NP}}$?
> Even an $f$ such that $\mathrm{NP} \subseteq \mathrm{P}^f \subseteq \mathrm{PH}$ remains open.

### Summary of Results Established Here

1. **Main Theorem (Theorem 2 — Resolution of Fortnow Problem 6.5, strengthened to $\mathrm{GapP}$):**
   There exists a computable oracle $A \subseteq \{0,1\}^*$ such that for every function $f \in \mathrm{GapP}^A$ (and in particular every $f \in \#\mathrm{P}^A$),
   $$\mathrm{P}^{A, f} \neq \mathrm{P}^{\mathrm{NP}^A} \qquad \text{and equivalently} \qquad \mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^A}.$$
2. **Corollary 1 (Cohen generic oracles):**
   The same separation $\forall f \in \mathrm{GapP}^G,\; \mathrm{P}^{G,f} \neq \mathrm{P}^{\mathrm{NP}^G}$ (and $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^G}$) holds for every Cohen generic oracle $G$ (in fact, for every 1-generic oracle).
3. **Corollary 2 (Exact function-class collapse relative to $\mathrm{TQBF} \oplus G$):**
   There exists an oracle $B = \mathrm{TQBF} \oplus G$ such that (writing $\mathrm{FP}^B$ for polynomial-time computable functions $\{0,1\}^* \to \mathbb{Z}$ and $\mathrm{FP}_{\ge 0}^B$ for those valued in $\mathbb{N}$)
   $$\mathrm{GapP}^B \cap \mathrm{FP}^{\mathrm{NP}^B} = \mathrm{FP}^B \qquad \text{and} \qquad \#\mathrm{P}^B \cap \mathrm{FP}^{\mathrm{NP}^B} = \mathrm{FP}_{\ge 0}^B$$
   while $\mathrm{P}^B \neq \mathrm{NP}^B$.

**Honest scope:** This completely resolves Fortnow Problem 6.5 (providing a relativized counterexample to Conjecture 6.3, strengthened from $\#\mathrm{P}^A$ to $\mathrm{GapP}^A$). It does **not** resolve the unrelativized Conjectures 6.2–6.3 (checkability of $\mathrm{SAT}$ / existence of an unrelativized $f \in \#\mathrm{P}$ with $\mathrm{P}^f = \mathrm{P}^{\mathrm{NP}}$), nor the stronger relativized remark under Conjecture 6.3 asking whether an oracle $A$ rules out all $f \in \#\mathrm{P}^A$ with $\mathrm{NP}^A \subseteq \mathrm{P}^{A,f} \subseteq \mathrm{PH}^A$.

---

## 1. Preliminaries, Oracle Models, and Relativizing Reductions

### 1.1 Oracle Computation Models

Throughout, $\Sigma = \{0,1\}$ and an oracle is a subset $A \subseteq \{0,1\}^*$, identified with its characteristic function $A : \{0,1\}^* \to \{0,1\}$.

- **Relativized $\#\mathrm{P}^A$ and $\mathrm{GapP}^A$:** A function $f : \{0,1\}^* \to \mathbb{N}$ lies in $\#\mathrm{P}^A$ if there exists a polynomial-time nondeterministic oracle Turing machine (NTM) $N^A$ such that $f(z) = \#\mathrm{acc}(N^A(z))$ for all $z \in \{0,1\}^*$. A function $f : \{0,1\}^* \to \mathbb{Z}$ lies in $\mathrm{GapP}^A$ if there exists a polynomial-time NTM $N^A$ such that $f(z) = \mathrm{gap}(N^A(z)) := \#\mathrm{acc}(N^A(z)) - \#\mathrm{rej}(N^A(z))$ for all $z \in \{0,1\}^*$ (Fenner–Fortnow–Kurtz 1994). Note $\#\mathrm{P}^A \subseteq \mathrm{GapP}^A$: given any NTM $N^A$ computing $\#\mathrm{acc}(N^A)$, replace every rejecting halting state with a branch into one accepting and one rejecting leaf (net gap $0$), and every accepting halting state with two accepting leaves and one rejecting leaf (net gap $+1$).
- **Function-oracle model $\mathrm{P}^f$ and $\mathrm{P}^{A,f}$:** A deterministic polynomial-time oracle TM $M^{A, f}$ has a separate write-only query tape and read-only answer tape for the integer-valued oracle $f : \{0,1\}^* \to \mathbb{Z}$ (and a standard query tape for the decision oracle $A$). Querying $f(z)$ requires writing $z$ on the query tape (taking at least $|z|$ steps), after which the signed binary representation of $f(z)$ appears on the answer tape in one step and the query tape is cleared. Consequently, within $T$ steps $M^{A,f}$ makes at most $T$ oracle queries total, and every query string $u$ (to $A$) or $z$ (to $f$) has length at most $T$.
  - *Equivalence to the bit-graph oracle:* If $f \in \mathrm{GapP}^A$ is computed by an NTM $N^A$ running in time $p(|z|)$ with transition branching factor at most $b \ge 2$, then $|f(z)| \le b^{p(|z|)} < 2^{B(|z|)}$ where $B(m) := \lceil \log_2 b \rceil p(m) + 1 = O(p(m))$. Using the linear-time pairing $\langle z, 1^i \rangle := \mathrm{double}(z)\|\texttt{01}\|1^i$ (where $\mathrm{double}$ duplicates each bit `0 -> 00`, `1 -> 11`, so $|z|, i \le |\langle z, 1^i \rangle|$), the sign language $S_f := \{z : f(z) < 0\}$ and bit-graph language
    $$G_f := \bigl\{ \langle z, 1^i \rangle : z \in \{0,1\}^*,\; 0 \le i < B(|z|),\; \text{bit } i \text{ of } |f(z)| \text{ is } 1 \bigr\}$$
    lie in $\mathrm{P}^f$, and conversely $\mathrm{P}^{A, f} = \mathrm{P}^{A, G_f, S_f}$ (and $\mathrm{P}^f = \mathrm{P}^{G_f, S_f}$).

### 1.2 Equivalence of $\mathrm{P}^{A,f} \neq \mathrm{P}^{\mathrm{NP}^A}$ and $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^A}$

**Proposition 1.** *For every oracle $A \subseteq \{0,1\}^*$,*
$$\bigl(\forall f \in \#\mathrm{P}^A,\; \mathrm{P}^{A,f} \neq \mathrm{P}^{\mathrm{NP}^A}\bigr) \;\Longleftrightarrow\; \bigl(\forall f \in \#\mathrm{P}^A,\; \mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^A}\bigr),$$
*and the same equivalence holds with $\mathrm{GapP}^A$ in place of $\#\mathrm{P}^A$.*

*Proof.* ($\Rightarrow$) Suppose $f \in \#\mathrm{P}^A$ satisfies $\mathrm{P}^f = \mathrm{P}^{\mathrm{NP}^A}$. Since $A \in \mathrm{P}^A \subseteq \mathrm{P}^{\mathrm{NP}^A} = \mathrm{P}^f$, any polynomial-time machine with oracles $(A, f)$ can replace each query to $A$ by a polynomial-time subroutine with oracle $f$, giving $\mathrm{P}^{A,f} = \mathrm{P}^f = \mathrm{P}^{\mathrm{NP}^A}$.
($\Leftarrow$) Suppose $f \in \#\mathrm{P}^A$ satisfies $\mathrm{P}^{A,f} = \mathrm{P}^{\mathrm{NP}^A}$. Define $f'(0x) := A(x)$, $f'(1x) := f(x)$, and $f'(\varepsilon) := 0$. Then $f' \in \#\mathrm{P}^A$ (on $0x$, deterministically query $x \in A$ and accept iff $x \in A$; on $1x$, run the $\#\mathrm{P}^A$ machine for $f(x)$) and $\mathrm{P}^{f'} = \mathrm{P}^{A,f} = \mathrm{P}^{\mathrm{NP}^A}$. The identical argument works for $\mathrm{GapP}^A$. $\square$

### 1.3 Universal $\mathrm{NP}^A$-Complete Set $K^A$ and Reduction to $\mathrm{FP}^{K^A}$

For any binary string $s \in \{0,1\}^*$, let $\mathrm{double}(s)$ duplicate every bit (`0 -> 00`, `1 -> 11`). Define the pairing map
$$\langle e, u, 1^t \rangle := \mathrm{double}(e) \,\|\, \texttt{01} \,\|\, \mathrm{double}(u) \,\|\, \texttt{01} \,\|\, 1^t \qquad (e, u \in \{0,1\}^*,\; t \in \mathbb{N}).$$
This encoding is injective, linear-time decodable (scan pairs of bits until each `01` delimiter, then check that the suffix consists solely of `1`s), and satisfies
$$|\langle e, u, 1^t \rangle| = 2|e| + 2|u| + 4 + t \ge t.$$

Fix a standard encoding of nondeterministic oracle Turing machines $U_e$ ($e \in \{0,1\}^*$), where every $U_e$ starts with an empty oracle query tape (head at cell $0$) and moves its query-tape head by at most $1$ cell per step. Define the canonical universal $\mathrm{NP}^A$-complete language
$$K^A := \bigl\{ \langle e, u, 1^t \rangle : U_e^A(u) \text{ has an accepting computation path of length at most } t \bigr\}.$$
For every oracle $A$, $K^A \in \mathrm{NP}^A$ (a universal NTM simulates $U_e^A(u)$ for $t$ steps in time $\mathrm{poly}(|e|+|u|+t) = \mathrm{poly}(|\langle e,u,1^t\rangle|)$), and every $E \in \mathrm{NP}^A$ decided by some $U_e^A$ in time $p_E(|u|)$ polynomial-time many-one reduces to $K^A$ via $u \mapsto \langle e, u, 1^{p_E(|u|)} \rangle$. Thus $\mathrm{P}^{\mathrm{NP}^A} = \mathrm{P}^{K^A}$ and $\mathrm{FP}^{\mathrm{NP}^A} = \mathrm{FP}^{K^A}$.

Define the canonical unary $\mathrm{NP}^A$ test language
$$L^A := \bigl\{ 1^n : n \in \mathbb{N},\; \exists y \in \{0,1\}^n,\; y \in A \bigr\} \in \mathrm{NP}^A.$$

**Proposition 2.** *For every oracle $A$ and every $f \in \mathrm{GapP}^A$, if $\mathrm{P}^{A,f} = \mathrm{P}^{\mathrm{NP}^A}$, then:*
1. *$f \in \mathrm{FP}^{K^A}$, and*
2. *$L^A \in \mathrm{P}^{A,f}$.*

*Proof.* Since $L^A \in \mathrm{NP}^A \subseteq \mathrm{P}^{\mathrm{NP}^A} = \mathrm{P}^{A,f}$, (2) is immediate. For (1), since $f \in \mathrm{GapP}^A$, its sign language $S_f$ and bit-graph language $G_f$ (with polynomial bit-length bound $B(|z|)$) both belong to $\mathrm{P}^f \subseteq \mathrm{P}^{A,f} = \mathrm{P}^{\mathrm{NP}^A} = \mathrm{P}^{K^A}$. Let $R_S^{K^A}$ and $R_G^{K^A}$ be polynomial-time oracle DTMs deciding $S_f$ and $G_f$. On input $z$, a deterministic polynomial-time machine $Q^{K^A}(z)$ runs $R_S^{K^A}(z)$ to determine the sign and $R_G^{K^A}(\langle z, 1^i \rangle)$ for $i = 0, 1, \dots, B(|z|)-1$ to obtain all magnitude bits, and outputs the signed integer $f(z)$. Hence $f \in \mathrm{FP}^{K^A}$. $\square$

### 1.4 Explicitly Clocked Machine Enumerations

Observe that for any polynomial $c m^d + c$ ($c, d \ge 1$), choosing $a := \max(d, 2c, d + \lceil \log_2 c \rceil) \ge 1$ ensures $m^a + a \ge c m^d + c$ for **all** $m \ge 0$ (at $m=0$: $a \ge c$; at $m=1$: $1 + a \ge 2c$; at $m \ge 2$: $m^a + a \ge 2^{a-d} m^d + a \ge c m^d + c$). We therefore fix effective enumerations:
- $\{(N_i, p_i)\}_{i \ge 1}$ of all pairs $(N, p)$ where $N$ is a nondeterministic oracle TM and $p(m) = m^a + a$ ($a \ge 1$), where $N_i$ is explicitly clocked to halt in a **neutral** (neither accepting nor rejecting) timeout state if any computation path exceeds $p_i(|z|)$ steps. Every $f \in \mathrm{GapP}^A$ equals $\mathrm{gap}(N_i^A)$ for some $i \ge 1$ (take $a$ large enough that $p_i(|z|)$ strictly exceeds the runtime of $N^A(z)$ for all $z$, so the clock never triggers on $A$).
- $\{(Q_j, q_j)\}_{j \ge 1}$ of all pairs $(Q, q)$ where $Q$ is a deterministic oracle transducer querying $K^A$ and $q(m) = m^b + b$ ($b \ge 1$), explicitly clocked to halt after at most $q_j(|z|)$ steps and interpret its output tape as an integer in $\mathbb{Z}$ via a canonical encoding (defaulting to $0$ on timeout or blank tape). Every $f \in \mathrm{FP}^{K^A}$ equals $Q_j^{K^A}$ for some $j \ge 1$.
- $\{(M_k, r_k)\}_{k \ge 1}$ of all pairs $(M, r)$ where $M$ is a deterministic oracle TM with a decision oracle tape (for $A$) and a function oracle tape (for $f$) and $r(m) = m^c + c$ ($c \ge 1$), explicitly clocked to halt and output a bit in $\{0,1\}$ within $r_k(|x|)$ steps. Every language in $\mathrm{P}^{A, f}$ is decided by $M_k^{A, f}$ for some $k \ge 1$.

Note that for all $i, j, k \ge 1$ and all $m \ge 0$, $p_i, q_j, r_k$ are nondecreasing and satisfy $p_i(m) \ge 1$, $q_j(m) \ge 1$, $r_k(m) \ge m + 1$.

---

## 2. Core Combinatorial Theorem: Deterministic Collapse of $\deg_{\le d} \cap \mathrm{FP}^{\mathrm{NP}_w[q]}$

Let $V$ be a finite set of Boolean variables. A *literal* over $V$ is $x_v$ or $\neg x_v$ ($v \in V$); a *term* (conjunction) of *width* $k$ is a finite conjunction of $k$ literals (the empty conjunction of width $0$ evaluates identically to $1$); a *width-$w$ DNF* $\Phi = \bigvee_{j \in J} C_j$ is a finite disjunction of terms each of width at most $w$ (the empty disjunction with $J = \emptyset$ evaluates identically to $0$).

A *height-$q$ decision tree of width-$w$ DNFs* over $V$ is a finite rooted binary tree $T$ of height at most $q$ in which each leaf $\ell$ is labeled with a real number $\mathrm{val}(\ell) \in \mathbb{R}$, and each internal node $u$ is labeled with a width-$w$ DNF $\Phi_u$ over $V$ and has children $u^{(0)}, u^{(1)}$. On input $x \in \{0,1\}^V$, $T(x)$ follows $u^{(1)}$ if $\Phi_u(x) = 1$ and $u^{(0)}$ if $\Phi_u(x) = 0$, outputting $\mathrm{val}(\ell)$ at the reached leaf.

A *deterministic variable-query decision tree* $D$ over $V$ is a rooted binary tree whose internal nodes query single variables $x_v$ ($v \in V$) and whose leaves are labeled with real numbers; its *depth* is the maximum number of variables queried on any root-to-leaf path.

### Lemma 1 (Greedy Witness-Freezing)

*Let $T$ be a height-$\le q$ decision tree of width-$\le w$ DNFs over $V$ computing $f : \{0,1\}^V \to \mathbb{R}$. Then there exist a subset $K \subseteq V$ of size $|K| \le q w$, a partial assignment $\rho^* : K \to \{0,1\}$, and a constant $c \in \mathbb{R}$ such that $f(x) = c$ for every total assignment $x \in \{0,1\}^V$ extending $\rho^*$.*

*Proof.* Initialize $u_0$ as the root of $T$ and $\rho_0 : K_0 \to \{0,1\}$ as the empty partial assignment ($K_0 = \emptyset$). Inductively at step $t \ge 0$, if $u_t$ is a leaf, halt and set $(K, \rho^*, c) := (K_t, \rho_t, \mathrm{val}(u_t))$. Otherwise, let $\Phi_{u_t} = \bigvee_{j \in J} C_j$ be the width-$\le w$ DNF at $u_t$. Call a term $C_j$ *consistent* with $\rho_t$ if (i) $C_j$ does not contain complementary literals $x_v$ and $\neg x_v$ for any $v \in V$, and (ii) for every literal of $C_j$ whose variable $v \in K_t$, the value $\rho_t(v)$ satisfies that literal.

- **Case A:** Some term $C_j$ ($j \in J$) is consistent with $\rho_t$. Pick one such $C_j$, let $K_{t+1} := K_t \cup \mathrm{vars}(C_j)$, and extend $\rho_t$ to $\rho_{t+1} : K_{t+1} \to \{0,1\}$ by assigning each $v \in \mathrm{vars}(C_j) \setminus K_t$ the unique bit satisfying its literal in $C_j$. Then $|K_{t+1}| \le |K_t| + w$, and for every $x \in \{0,1\}^V$ extending $\rho_{t+1}$, we have $C_j(x) = 1$, hence $\Phi_{u_t}(x) = 1$. Set $u_{t+1} := u_t^{(1)}$.
- **Case B:** No term $C_j$ ($j \in J$) is consistent with $\rho_t$ (including when $J = \emptyset$). Then for every $x \in \{0,1\}^V$ extending $\rho_t$, every term $C_j$ either contains a contradictory literal pair or a literal falsified by $\rho_t$, so $C_j(x) = 0$ for all $j \in J$, hence $\Phi_{u_t}(x) = 0$. Set $K_{t+1} := K_t$, $\rho_{t+1} := \rho_t$, and $u_{t+1} := u_t^{(0)}$.

By induction on $t$, $|K_t| \le t w$, and for every $x \in \{0,1\}^V$ extending $\rho_t$ the evaluation path of $T$ on $x$ passes through $u_0, u_1, \dots, u_t$. Since $T$ has height at most $q$, the walk terminates at a leaf $u_{t^*}$ with $t^* \le q$, yielding $|K| = |K_{t^*}| \le q w$ and $f(x) = \mathrm{val}(u_{t^*}) = c$ for every $x$ extending $\rho^*$. $\square$

### Lemma 2 (Multilinear Degree Drop from a Constant Subcube)

*Let $f : \{0,1\}^V \to \mathbb{R}$ be representable as a multilinear polynomial of total degree at most $d$ ($d \ge 1$). Suppose there exist $K \subseteq V$, $\rho^* : K \to \{0,1\}$, and $c \in \mathbb{R}$ such that $f(x) = c$ for every $x \in \{0,1\}^V$ extending $\rho^*$. Then for **every** assignment $\alpha : K \to \{0,1\}$, the restricted function $f_\alpha : \{0,1\}^{V \setminus K} \to \mathbb{R}$ defined by $f_\alpha(y) := f(\alpha, y)$ is representable as a multilinear polynomial of total degree at most $d - 1$.*

*Proof.* First recall why the multilinear representation on $\{0,1\}^{V'}$ (for any finite set $V'$) is unique: if $\sum_{S \subseteq V'} a_S \prod_{v \in S} y_v = 0$ for all $y \in \{0,1\}^{V'}$ with not all $a_S$ zero, choose $S_0 \subseteq V'$ of minimum cardinality with $a_{S_0} \neq 0$, and evaluate at the indicator vector $y = \mathbf{1}_{S_0}$; every term with $S \not\subseteq S_0$ vanishes and every proper subset $S \subsetneq S_0$ has $a_S = 0$ by minimality, yielding $a_{S_0} = 0$, a contradiction.

Now let $V' := V \setminus K$, and write the multilinear polynomial of $f$ as
$$f(x) = \sum_{\substack{W \subseteq V \\ |W| \le d}} \hat{f}_W \prod_{v \in W} x_v.$$
Decomposing each $W \subseteq V$ uniquely as $W = R \cup S$ with $R = W \cap K$ and $S = W \cap V'$ gives
$$f(x_K, y) = \sum_{\substack{S \subseteq V' \\ |S| \le d}} p_S(x_K) \prod_{v \in S} y_v, \qquad p_S(x_K) := \sum_{\substack{R \subseteq K \\ |R| \le d - |S|}} \hat{f}_{R \cup S} \prod_{u \in R} x_u.$$
Observe that for every $S \subseteq V'$ with $|S| = d$, the constraint $|R| \le d - |S| = 0$ forces $R = \emptyset$, so $p_S(x_K) = \hat{f}_S$ is a **constant independent of $x_K$**.

Evaluating at $x_K = \rho^*$ gives
$$(p_\emptyset(\rho^*) - c) + \sum_{\substack{\emptyset \neq S \subseteq V' \\ |S| \le d}} p_S(\rho^*) \prod_{v \in S} y_v = f(\rho^*, y) - c = 0 \qquad \text{for all } y \in \{0,1\}^{V'}.$$
By uniqueness of multilinear polynomials on $\{0,1\}^{V'}$, we have $p_S(\rho^*) = 0$ for every nonempty $S \subseteq V'$ with $|S| \le d$. Since $d \ge 1$, every $S \subseteq V'$ with $|S| = d$ is nonempty, so $\hat{f}_S = p_S(\rho^*) = 0$ for all $S \subseteq V'$ with $|S| = d$. Consequently, for every $\alpha \in \{0,1\}^K$,
$$f_\alpha(y) = f(\alpha, y) = \sum_{\substack{S \subseteq V' \\ |S| \le d - 1}} p_S(\alpha) \prod_{v \in S} y_v$$
has total multilinear degree at most $d - 1$. $\square$

### Lemma 3 (Closure of DNF Decision Trees under Restriction)

*If $T$ is a height-$\le q$ decision tree of width-$\le w$ DNFs over $V$ computing $f : \{0,1\}^V \to \mathbb{R}$, and $\alpha : K \to \{0,1\}$ is any partial assignment ($K \subseteq V$), then the restricted tree $T_\alpha$ over $V \setminus K$—obtained by dropping from each DNF $\Phi_u$ every term containing a literal falsified by $\alpha$, and deleting from each remaining term all literals on variables in $K$—is a height-$\le q$ decision tree of width-$\le w$ DNFs over $V \setminus K$ computing $f_\alpha(y) = f(\alpha, y)$.*

*Proof.* Immediate: substituting $x_v = \alpha(v)$ for $v \in K$ into a conjunction $C$ of $\le w$ literals either falsifies $C$ (making $C$ identically $0$ on all extensions of $\alpha$) or satisfies every literal on $K$, leaving a conjunction of $\le w$ literals over $V \setminus K$ (possibly the empty conjunction of width $0$). The tree structure and height $\le q$ are unchanged. $\square$

### Theorem 1 (Deterministic Decision Tree Collapse)

*Let $V$ be a finite set and let $f : \{0,1\}^V \to \mathbb{R}$ be representable as a multilinear polynomial of total degree at most $d \in \mathbb{N}$ and computed by a height-$\le q$ decision tree $T$ of width-$\le w$ DNFs over $V$. Then $f$ is computed by a deterministic variable-query decision tree $D$ over $V$ of depth at most $d \cdot q \cdot w$.*

*Proof.* We proceed by induction on $d \ge 0$ (uniformly over all finite sets $V$).

- **Base case ($d = 0$):** $f$ is constant, so a single leaf of depth $0 = 0 \cdot q \cdot w$ computes $f$.
- **Inductive step ($d \ge 1$):** Apply Lemma 1 to $T$ to obtain $K \subseteq V$ with $|K| \le q w$, $\rho^* : K \to \{0,1\}$, and $c \in \mathbb{R}$ such that $f$ is identically $c$ on all extensions of $\rho^*$.
  - If $K = \emptyset$, then $f \equiv c$ on all of $\{0,1\}^V$, so a single leaf of depth $0 \le d q w$ computes $f$.
  - Otherwise, write $K = \{v_1, \dots, v_k\}$ with $1 \le k \le q w$. For every $\alpha \in \{0,1\}^K$, Lemma 2 implies that $f_\alpha : \{0,1\}^{V \setminus K} \to \mathbb{R}$ has multilinear degree at most $d - 1$, and Lemma 3 implies that $f_\alpha$ is computed by the height-$\le q$, width-$\le w$ DNF decision tree $T_\alpha$ over $V \setminus K$. By the induction hypothesis, for each $\alpha \in \{0,1\}^K$ there exists a deterministic variable-query decision tree $D_\alpha$ over $V \setminus K$ of depth at most $(d - 1) q w$ computing $f_\alpha$.

  Construct $D$ over $V$ as a complete binary tree of depth $k$ querying $v_1, \dots, v_k$ in order, attaching $D_\alpha$ at the leaf corresponding to $\alpha \in \{0,1\}^K$. Then $D$ computes $f$ identically on $\{0,1\}^V$, queries distinct variables along every root-to-leaf path, and has depth at most $k + (d - 1) q w \le q w + (d - 1) q w = d q w$. $\square$

*Remark (tightness and contrast with prior barriers).* When $w = 1$, $P(x) = \sum_{j=0}^{q-1} 2^j \mathrm{OR}_d(x^{(j)})$ on $m = d q$ variables satisfies $\deg(P) = d$, height $q$, width $1$, and $D(P) = d q = d q w$, so Theorem 1 is exact for $w = 1$. More broadly, prior probes observed that $\mathrm{OR}_{d(2^q-1)}$ can be separated by $\#\mathrm{P}_d \cap \mathrm{FP}^{\mathrm{NP}[q]}$, but only with exponential DNF width $w = 2^q - 1$; Theorem 1 shows that polynomial width $w = \mathrm{poly}(n)$ forces deterministic decision tree depth $\le d q w = \mathrm{poly}(n)$, completely independent of the image size (which can be $2^{\mathrm{poly}(n)}$) or coefficient signs.

---

## 3. Trace Representations of Clocked $\mathrm{GapP}^A$ and $\mathrm{FP}^{K^A}$ Machines

For any oracle $A \subseteq \{0,1\}^*$, let $X_u := A(u) \in \{0,1\}$ denote the Boolean variable for string $u \in \{0,1\}^*$.

### Lemma 4 (Multilinear Trace Polynomial for Clocked $\mathrm{GapP}^A$ / $\#\mathrm{P}^A$)

*Fix a clocked NTM $(N_i, p_i)$, an input $z \in \{0,1\}^*$, a finite partial oracle $\tau : D \to \{0,1\}$, and an integer $L \ge p_i(|z|)$ such that $D \subseteq \{0,1\}^{\le L}$. Let $V := \{0,1\}^{\le L} \setminus D$. Then:*
1. *For every total oracle $A \supseteq \tau$, $\mathrm{gap}(N_i^A(z))$ (and $\#\mathrm{acc}(N_i^A(z))$) depends only on $A|_V \in \{0,1\}^V$.*
2. *The function $a \mapsto \mathrm{gap}(N_i^{\tau \cup a}(z))$ on $\{0,1\}^V$ is a multilinear polynomial over $\mathbb{R}$ of total degree at most $p_i(|z|)$.*

*Proof.* Let $T := p_i(|z|) \le L$. Under the standard oracle Turing machine convention, query configurations transition deterministically to a `yes` or `no` state depending on the oracle bit (if a model allows simultaneous nondeterministic branching at a query step, record both the oracle answer and branch index in $\alpha_{t+1}$). Define an *execution trace* of $N_i(z)$ to be a finite sequence $\pi = (c_0, \alpha_1, c_1, \dots, \alpha_k, c_k)$ of length $k \le T$ starting from the initial configuration $c_0$ on input $z$, ending in a halting accepting or rejecting configuration $c_k$, where each transition $(c_t, \alpha_{t+1}, c_{t+1})$ either records a valid nondeterministic transition choice (if $c_t$ is non-query) or records a hypothetical oracle answer $a_{t+1} \in \{0,1\}$ to the query string $q_t$ on $c_t$'s query tape (if $c_t$ is a query configuration). Since $N_i$ runs for at most $T$ steps from a blank query tape, every queried string $q_t$ has $|q_t| \le T \le L$, so $q_t \in \{0,1\}^{\le L} = D \cup V$.

Call $\pi$ *self-consistent* if whenever two steps $t, t'$ query the same string $q_t = q_{t'}$, they record the same oracle answer $a_{t+1} = a_{t'+1}$. Let $Q(\pi) := \{(q_t, a_{t+1}) : c_t \text{ is a query configuration}\}$ be the deduplicated set of query-answer pairs along a self-consistent trace $\pi$; clearly $|Q(\pi)| \le k \le T$. For any oracle $A$, the accepting (resp. rejecting) computation paths of $N_i^A(z)$ are in exact bijection with the self-consistent accepting (resp. rejecting) traces $\pi$ satisfying $A(q) = a$ for all $(q, a) \in Q(\pi)$. Defining the indicator product
$$I_\pi(A) := \prod_{(q, a) \in Q(\pi)} \bigl(a X_q + (1 - a)(1 - X_q)\bigr),$$
each variable $X_q$ appears at most once in $I_\pi(A)$ (by deduplication and self-consistency), so $I_\pi(A)$ is a multilinear polynomial in $\{X_q : |q| \le L\}$ of total degree $|Q(\pi)| \le T$. Summing over the finite sets $\Pi_{\mathrm{acc}}$ and $\Pi_{\mathrm{rej}}$ of self-consistent accepting and rejecting traces yields
$$\mathrm{gap}(N_i^A(z)) = \sum_{\pi \in \Pi_{\mathrm{acc}}} I_\pi(A) - \sum_{\pi \in \Pi_{\mathrm{rej}}} I_\pi(A),$$
which depends only on $A \cap \{0,1\}^{\le L}$ and has total multilinear degree at most $T = p_i(|z|)$. Substituting the fixed constants $X_q = \tau(q) \in \{0,1\}$ for $q \in D$ preserves multilinearity and cannot increase total degree. $\square$

### Lemma 5 (Width-Bounded DNF Decision Tree for Clocked $\mathrm{FP}^{K^A}$)

*Fix a clocked transducer $(Q_j, q_j)$, an input $z \in \{0,1\}^*$, a finite partial oracle $\tau : D \to \{0,1\}$, and an integer $L \ge q_j(|z|)$ such that $D \subseteq \{0,1\}^{\le L}$. Let $V := \{0,1\}^{\le L} \setminus D$. Then:*
1. *For every total oracle $A \supseteq \tau$, $Q_j^{K^A}(z)$ depends only on $A|_V \in \{0,1\}^V$.*
2. *The function $a \mapsto Q_j^{K^{\tau \cup a}}(z)$ on $\{0,1\}^V$ is computed by a height-$\le q_j(|z|)$ decision tree of width-$\le q_j(|z|)$ DNFs over $V$.*

*Proof.* On input $z$, $Q_j^{K^A}(z)$ runs for at most $q := q_j(|z|)$ steps, hence makes at most $q$ adaptive queries to $K^A$, each query $y$ satisfying $|y| \le q \le L$. Unrolling $Q_j$'s deterministic transitions over the binary query answers yields a rooted binary tree $T$ of height at most $q$ whose leaves carry the integer outputs of $Q_j$ and whose internal nodes are labeled by fixed query strings $y$ with $|y| \le q$.

For each such string $y$:
- If $y$ is not a valid encoding $\langle e, u, 1^t \rangle$, then $[y \in K^A] \equiv 0$ (the empty DNF, width $0$).
- If $y = \langle e, u, 1^t \rangle$, then by Section 1.3 we have $t \le |y| \le q \le L$. By the exact self-consistent trace bijection of Lemma 4 applied to $U_e(u)$ with step bound $t$, every self-consistent accepting trace $\pi \in \Pi_{\mathrm{acc}}(U_e, u, t)$ has $|Q(\pi)| \le t \le q$ and queries only strings of length $\le t \le L$. Defining the conjunction $C_\pi(A) := \bigwedge_{(v, b) \in Q(\pi)} [X_v = b]$, we have
  $$[y \in K^A] = \bigvee_{\pi \in \Pi_{\mathrm{acc}}(U_e, u, t)} C_\pi(A),$$
  which is a DNF of width at most $t \le q$ over $\{X_v : |v| \le L\}$.

Substituting $X_v = \tau(v)$ for $v \in D$ (as in Lemma 3) yields a height-$\le q$ decision tree of width-$\le q$ DNFs over $V$ computing $a \mapsto Q_j^{K^{\tau \cup a}}(z)$ identically on $\{0,1\}^V$. $\square$

---

## 4. Main Oracle Construction and Proof of Theorem 2 & Corollary 1

### Theorem 2 (Resolution of Fortnow Problem 6.5)

*There exists a computable oracle $A \subseteq \{0,1\}^*$ such that for every $f \in \mathrm{GapP}^A$ (in particular, for every $f \in \#\mathrm{P}^A$),*
$$\mathrm{P}^{A, f} \neq \mathrm{P}^{\mathrm{NP}^A} \qquad \text{and} \qquad \mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^A}.$$

*Proof.* By Proposition 1 and Proposition 2, it suffices to construct a computable oracle $A$ such that for every triple of clocked machines $(N_i, Q_j, M_k)$ ($i, j, k \ge 1$), either
$$\exists z \in \{0,1\}^*,\; Q_j^{K^A}(z) \neq \mathrm{gap}(N_i^A(z)) \qquad \text{or} \qquad \exists n \in \mathbb{N},\; M_k^{A, \mathrm{gap}(N_i^A)}(1^n) \neq L^A(1^n).$$

Fix a computable bijection $s \mapsto (i_s, j_s, k_s)$ from $\mathbb{N}$ onto $\mathbb{N}_{\ge 1}^3$. We inductively build a strictly increasing sequence of integers $0 = L_0 < L_1 < L_2 < \dots$ and total prefixes $\tau_s : \{0,1\}^{\le L_s} \to \{0,1\}$ with $\tau_{s+1}$ extending $\tau_s$. Start with $L_0 := 0$ and $\tau_0(\varepsilon) := 0$.

#### Stage $s \ge 0$ (handling triple $(N_i, Q_j, M_k)$ with $i = i_s, j = j_s, k = k_s$)

Let $D_s := \{0,1\}^{\le L_s}$. Choose the least integer $n = n_s \in \mathbb{N}$ such that:
1. $n > L_s$, and
2. $r_k(n) \cdot p_i(r_k(n)) \cdot q_j(r_k(n))^2 < 2^n$.

Such an $n$ exists because the left-hand side of (2) is a polynomial in $n$ while the right-hand side is $2^n$. Set
$$L_{s+1} := \max\bigl(n,\; r_k(n),\; p_i(r_k(n)),\; q_j(r_k(n))\bigr), \qquad V := \{0,1\}^{\le L_{s+1}} \setminus D_s, \qquad B_n := \{0,1\}^n.$$
Note that $L_{s+1} \ge n > L_s$ (so $D_s \subsetneq \{0,1\}^{\le L_{s+1}}$ and $D_s \cup V = \{0,1\}^{\le L_{s+1}}$ is a disjoint union) and $B_n \subseteq V$ (since $L_s < n \le L_{s+1}$). Also $V$ is finite ($|V| \le 2^{L_{s+1}+1}$).

By Lemmas 4 and 5, for every $z \in \{0,1\}^{\le r_k(n)}$ and every total oracle $A \supseteq \tau_s$, both $\mathrm{gap}(N_i^A(z))$ and $Q_j^{K^A}(z)$ depend solely on $A|_V \in \{0,1\}^V$. We distinguish two exhaustive, effectively decidable cases:

- **Case 1:** *There exist $a \in \{0,1\}^V$ and $z \in \{0,1\}^{\le r_k(n)}$ such that $Q_j^{K^{\tau_s \cup a}}(z) \neq \mathrm{gap}(N_i^{\tau_s \cup a}(z))$.*

  Pick the lexicographically first such pair $(a, z)$ and define $\tau_{s+1} := \tau_s \cup a$ on $\{0,1\}^{\le L_{s+1}}$. Since $L_{s+1} \ge \max(p_i(|z|), q_j(|z|))$, Lemmas 4 and 5 guarantee that for **every** total oracle $A \supseteq \tau_{s+1}$,
  $$Q_j^{K^A}(z) = Q_j^{K^{\tau_{s+1}}}(z) \neq \mathrm{gap}(N_i^{\tau_{s+1}}(z)) = \mathrm{gap}(N_i^A(z)).$$

- **Case 2:** *For every $a \in \{0,1\}^V$ and every $z \in \{0,1\}^{\le r_k(n)}$, $Q_j^{K^{\tau_s \cup a}}(z) = \mathrm{gap}(N_i^{\tau_s \cup a}(z))$.*

  For each $z \in \{0,1\}^{\le r_k(n)}$, define $g_z : \{0,1\}^V \to \mathbb{Z}$ by $g_z(a) := \mathrm{gap}(N_i^{\tau_s \cup a}(z)) = Q_j^{K^{\tau_s \cup a}}(z)$. Since $|z| \le r_k(n)$ and $p_i, q_j$ are nondecreasing:
  - By Lemma 4, $g_z$ is a multilinear polynomial over $V$ of total degree at most $d := p_i(r_k(n))$.
  - By Lemma 5, $g_z$ is computed by a height-$\le q$ decision tree of width-$\le w$ DNFs over $V$, where $q = w := q_j(r_k(n))$.

  By **Theorem 1**, for every $z \in \{0,1\}^{\le r_k(n)}$, there exists a deterministic variable-query decision tree $D_z$ over $V$ of depth at most $d q w = p_i(r_k(n)) \cdot q_j(r_k(n))^2$ computing $g_z$ identically on $\{0,1\}^V$. (Indeed, the inductive proof of Theorem 1 constructs $D_z$ explicitly in finite time.)

  Now simulate the deterministic machine $M_k$ on input $1^n$, maintaining a partial assignment $\rho : R \to \{0\}$ on a growing subset $R \subseteq V$ (initially $R = \emptyset$), with the invariant that $\rho(u) = 0$ for all $u \in R$:
  - Whenever $M_k$ makes a direct query $u \in \{0,1\}^*$ to $A$: since $M_k(1^n)$ runs for at most $r_k(n)$ steps, $|u| \le r_k(n) \le L_{s+1}$, so $u \in D_s \cup V$. If $u \in D_s$, answer $\tau_s(u)$. Otherwise $u \in V$: add $u$ to $R$ with $\rho(u) := 0$ (if not already present) and answer $0$.
  - Whenever $M_k$ makes a function query $z \in \{0,1\}^*$ to $f$: since $|z| \le r_k(n)$, the tree $D_z$ exists. Walk down $D_z$ from its root to a leaf; at each internal node querying a variable $u \in V$, add $u$ to $R$ with $\rho(u) := 0$ (if not already present) and follow the $0$-branch. Upon reaching a leaf of $D_z$ labeled $v \in \mathbb{Z}$, return $v$ as the answer to $f(z)$.

  Let $b \in \{0,1\}$ be the output bit when $M_k(1^n)$ halts, and let $R \subseteq V$ be the final domain of $\rho$. Let $n_A$ and $n_f$ be the numbers of direct $A$-queries and $f$-queries made by $M_k(1^n)$; then $n_A + n_f \le r_k(n)$. Each direct query adds at most $1$ variable to $R$, and each $f$-query adds at most $d q w = p_i(r_k(n)) q_j(r_k(n))^2 \ge 1$ variables to $R$. Hence
  $$|R| \le n_A \cdot 1 + n_f \cdot p_i(r_k(n)) q_j(r_k(n))^2 \le r_k(n) \cdot p_i(r_k(n)) \cdot q_j(r_k(n))^2 < 2^n = |B_n|.$$

  **Invariance claim:** *For every total oracle $A$ extending $\tau_s \cup \rho$, $M_k^{A, \mathrm{gap}(N_i^A)}(1^n) = b$.*
  *Proof of claim.* Let $a := A|_V \in \{0,1\}^V$; then $a$ extends $\rho$. By induction on the execution steps of $M_k(1^n)$: every direct query $u$ made during the simulation satisfies $A(u) = \tau_s(u)$ (if $u \in D_s$) or $A(u) = a(u) = \rho(u) = 0$ (if $u \in V$, since $u \in R$), matching the simulated answer; every $f$-query $z$ has every variable $u \in V$ on its simulated root-to-leaf path in $D_z$ belonging to $R$ with $a(u) = \rho(u) = 0$, so $D_z(a)$ follows the exact same path and outputs the exact same value $v = D_z(a) = g_z(a) = \mathrm{gap}(N_i^A(z))$ (using Case 2 and Lemma 4). Hence $M_k^{A, \mathrm{gap}(N_i^A)}(1^n)$ executes the identical sequence of configurations and outputs $b$.

  We now complete $\tau_{s+1}$ on $\{0,1\}^{\le L_{s+1}} = D_s \cup V$ as an extension of $\tau_s \cup \rho$:
  - **Subcase 2a ($b = 1$):** Set $\tau_{s+1}(u) := 0$ for all $u \in V \setminus R$ (and $\tau_{s+1}(u) = \rho(u) = 0$ for $u \in R$, $\tau_{s+1}(u) = \tau_s(u)$ for $u \in D_s$). Then $\tau_{s+1}(y) = 0$ for **every** $y \in B_n$, so for every total oracle $A \supseteq \tau_{s+1}$ we have $A \cap B_n = \emptyset$, hence $L^A(1^n) = 0 \neq 1 = b = M_k^{A, \mathrm{gap}(N_i^A)}(1^n)$.
  - **Subcase 2b ($b = 0$):** Since $|R \cap B_n| \le |R| < |B_n|$, the set $B_n \setminus R$ is nonempty. Let $y^*$ be the lexicographically first string in $B_n \setminus R$. Define $\tau_{s+1}$ to extend $\tau_s \cup \rho$ by setting $\tau_{s+1}(y^*) := 1$ and $\tau_{s+1}(u) := 0$ for all $u \in V \setminus (R \cup \{y^*\})$. Then for every total oracle $A \supseteq \tau_{s+1}$ we have $y^* \in A \cap B_n$, hence $L^A(1^n) = 1 \neq 0 = b = M_k^{A, \mathrm{gap}(N_i^A)}(1^n)$.

#### Completion of the Construction

Define $A \subseteq \{0,1\}^*$ by $u \in A \iff \tau_s(u) = 1$ for any (equivalently all) $s$ with $L_s \ge |u|$. Because $L_0 < L_1 < \dots$ is strictly increasing and each stage $s$ performs a finite effective computation, $A$ is well-defined and computable, and $A$ extends $\tau_{s+1}$ for every $s \ge 0$.

Suppose for contradiction that there exists $f \in \mathrm{GapP}^A$ with $\mathrm{P}^{A, f} = \mathrm{P}^{\mathrm{NP}^A}$. By Section 1.4 and Proposition 2, there exist indices $i, j, k \ge 1$ such that $f = \mathrm{gap}(N_i^A)$, $Q_j^{K^A} = f$, and $M_k^{A, f}$ decides $L^A$. Let $s \in \mathbb{N}$ be the stage with $(i_s, j_s, k_s) = (i, j, k)$. Since $A \supseteq \tau_{s+1}$:
- If stage $s$ entered Case 1, then $\exists z$ with $Q_j^{K^A}(z) \neq \mathrm{gap}(N_i^A(z)) = f(z)$, contradiction.
- If stage $s$ entered Case 2, then $M_k^{A, f}(1^{n_s}) = M_k^{A, \mathrm{gap}(N_i^A)}(1^{n_s}) \neq L^A(1^{n_s})$, contradiction.

Thus $\mathrm{P}^{A, f} \neq \mathrm{P}^{\mathrm{NP}^A}$ for every $f \in \mathrm{GapP}^A$, and hence $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^A}$ by Proposition 1. $\square$

### Corollary 1 (Every Cohen Generic Oracle Solves Problem 6.5)

*For every 1-generic oracle $G \subseteq \{0,1\}^*$—and in particular every Cohen generic oracle $G$ in the sense of Blum–Impagliazzo (1987)—we have $\mathrm{P}^{G,f} \neq \mathrm{P}^{\mathrm{NP}^G}$ (and $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^G}$) for all $f \in \mathrm{GapP}^G$.*

*Proof.* Identify each finite binary string $\sigma$ of length $2^{L+1}-1$ with a total prefix $\sigma : \{0,1\}^{\le L} \to \{0,1\}$ (in length-lexicographic order). For each triple $(i, j, k) \in \mathbb{N}_{\ge 1}^3$, let $\mathcal{D}_{i,j,k}$ be the set of finite prefixes $\sigma$ (with domain $\{0,1\}^{\le L}$ for some $L$) for which either:
1. there exists $z \in \{0,1\}^*$ with $\max(p_i(|z|), q_j(|z|)) \le L$ and $Q_j^{K^\sigma}(z) \neq \mathrm{gap}(N_i^\sigma(z))$, or
2. there exists $n \in \mathbb{N}$ with $\max(n, r_k(n), p_i(r_k(n))) \le L$ and $M_k^{\sigma, \mathrm{gap}(N_i^\sigma)}(1^n) \neq L^\sigma(1^n)$.

Each $\mathcal{D}_{i,j,k}$ is clearly decidable (hence $\Sigma_1^0$) and upward-closed under prefix extension. Given any finite prefix $\tau$ (extended arbitrarily to a full length-level $\{0,1\}^{\le L_0}$), the exact stage construction of Theorem 2 produces a finite extension $\sigma \supseteq \tau$ in $\mathcal{D}_{i,j,k}$. Thus $\mathcal{D}_{i,j,k}$ is dense. Every 1-generic (hence every Cohen generic) oracle $G$ has a prefix in $\mathcal{D}_{i,j,k}$ for every $(i, j, k)$, so by Propositions 1–2, $\mathrm{P}^{G,f} \neq \mathrm{P}^{\mathrm{NP}^G}$ and $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^G}$ for all $f \in \mathrm{GapP}^G$. $\square$

---

## 5. Bonus Collapse Relative to $\mathrm{TQBF} \oplus G$

While Theorem 2 requires no unrelativized complexity assumption or PSPACE padding, combining Theorem 1 with $\mathrm{TQBF}$ yields a strictly stronger structural collapse of counting functions inside $\mathrm{FP}^{\mathrm{NP}}$.

### Corollary 2 (Exact Collapse $\mathrm{GapP}^B \cap \mathrm{FP}^{\mathrm{NP}^B} = \mathrm{FP}^B$)

*There exists an oracle $B = \mathrm{TQBF} \oplus G := \{0v : v \in \mathrm{TQBF}\} \cup \{1v : v \in G\}$ such that (with $\mathrm{FP}^B$ denoting polynomial-time computable functions $\{0,1\}^* \to \mathbb{Z}$ and $\mathrm{FP}_{\ge 0}^B$ those valued in $\mathbb{N}$):*
1. *$\mathrm{GapP}^B \cap \mathrm{FP}^{\mathrm{NP}^B} = \mathrm{FP}^B$ and $\#\mathrm{P}^B \cap \mathrm{FP}^{\mathrm{NP}^B} = \mathrm{FP}_{\ge 0}^B$, and*
2. *$\mathrm{P}^B \neq \mathrm{NP}^B$ (hence $\mathrm{P}^{B, f} \neq \mathrm{P}^{\mathrm{NP}^B}$ for all $f \in \mathrm{GapP}^B$).*

*Proof.* Note first the standard reverse inclusions $\mathrm{FP}^B \subseteq \mathrm{GapP}^B \cap \mathrm{FP}^{\mathrm{NP}^B}$ and $\mathrm{FP}_{\ge 0}^B \subseteq \#\mathrm{P}^B \cap \mathrm{FP}^{\mathrm{NP}^B}$: given $f \in \mathrm{FP}^B$, compute the sign $s \in \{-1, +1\}$ and binary expansion $|f(z)| = \sum_{m=0}^{k-1} b_m 2^m$ deterministically in polynomial time, then branch over $m \in \{0, \dots, k-1\}$, spawning $2^m$ accepting (if $s=+1$) or rejecting (if $s=-1$) leaves whenever $b_m = 1$ (and one accepting plus one rejecting leaf when $b_m = 0$, or simply rejecting when constructing a $\#\mathrm{P}^B$ machine for $f \in \mathrm{FP}_{\ge 0}^B$).

To obtain the forward inclusions together with $\mathrm{P}^B \neq \mathrm{NP}^B$, build $G \subseteq \{0,1\}^*$ in stages via finite prefixes $\tau_s : \{0,1\}^{\le L_s} \to \{0,1\}$ (starting from $L_0 := 0$, $\tau_0(\varepsilon) := 0$), interleaving:
- **Even stages** (for each clocked deterministic machine $M_k$ with clock $r_k$): standard Baker–Gill–Solovay diagonalization ensuring $M_k^{\mathrm{TQBF} \oplus G}$ does not decide $L^G := \{1^n : \exists y \in \{0,1\}^n,\; y \in G\} \in \mathrm{NP}^B$ (an NTM guesses $y \in \{0,1\}^n$ and queries $1y \in B$). Pick $n > L_s$ with $r_k(n) < 2^n$, simulate $M_k^{\mathrm{TQBF} \oplus G}(1^n)$ answering $0$ to all unfixed $G$-queries (and exact $\mathrm{TQBF}$ answers to $0v$-queries, $0$ to $\varepsilon$), freeze the $\le r_k(n)$ newly queried $G$-bits to $0$, and diagonalize on an unqueried $y^* \in \{0,1\}^n$ (setting $y^* \in G$ iff $M_k$ rejected, and setting all remaining unfixed bits up to length $L_{s+1} := \max(n, r_k(n))$ to $0$).
- **Odd stages** (for each pair $(N_i, Q_j)$ of clocked $\mathrm{GapP}$ and $\mathrm{FP}^{K}$ machines):
  - **Case 1:** There exist $z \in \{0,1\}^*$ and a total oracle $G' \supseteq \tau_s$ such that $Q_j^{K^{\mathrm{TQBF} \oplus G'}}(z) \neq \mathrm{gap}(N_i^{\mathrm{TQBF} \oplus G'}(z))$. Set $L_{s+1} := \max(L_s, p_i(|z|), q_j(|z|))$ and $\tau_{s+1} := G'|_{\{0,1\}^{\le L_{s+1}}}$. Then every $G \supseteq \tau_{s+1}$ satisfies $Q_j^{K^B}(z) \neq \mathrm{gap}(N_i^B(z))$.
  - **Case 2:** For **every** $z \in \{0,1\}^*$ and **every** total oracle $G' \supseteq \tau_s$,
    $$Q_j^{K^{\mathrm{TQBF} \oplus G'}}(z) = \mathrm{gap}(N_i^{\mathrm{TQBF} \oplus G'}(z)).$$
    Set $\tau_{s+1} := \tau_s$ ($L_{s+1} := L_s$).

Because every even stage strictly increases $L_{s+1} \ge n > L_s$, we have $\lim_{s \to \infty} L_s = \infty$, so $G := \bigcup_s \tau_s$ is a well-defined total oracle on $\{0,1\}^*$ and $B := \mathrm{TQBF} \oplus G$. Even stages guarantee $L^G \in \mathrm{NP}^B \setminus \mathrm{P}^B$, so $\mathrm{P}^B \neq \mathrm{NP}^B$.

To prove $\mathrm{GapP}^B \cap \mathrm{FP}^{\mathrm{NP}^B} \subseteq \mathrm{FP}^B$, let $f \in \mathrm{GapP}^B \cap \mathrm{FP}^{\mathrm{NP}^B} = \mathrm{GapP}^B \cap \mathrm{FP}^{K^B}$, witnessed by $(N_i, Q_j)$. The odd stage $s$ handling $(N_i, Q_j)$ must have taken Case 2. Hardcode the finite prefix $\tau_s : \{0,1\}^{\le L_s} \to \{0,1\}$ into the following polynomial-time algorithm with oracle $B = \mathrm{TQBF} \oplus G$:

On input $z \in \{0,1\}^*$, let $d := p_i(|z|)$ and $q := q_j(|z|)$. Since $\mathrm{TQBF}$ is fixed, for every $G' \supseteq \tau_s$, the function $g_z(G') := \mathrm{gap}(N_i^{\mathrm{TQBF} \oplus G'}(z)) = Q_j^{K^{\mathrm{TQBF} \oplus G'}}(z)$ on the finite unfixed $G$-variable set $V := \{0,1\}^{\le \max(L_s, d, q)} \setminus \{0,1\}^{\le L_s}$ is both a multilinear polynomial of degree $\le d$ (Lemma 4, with every $\mathrm{TQBF}$-query evaluated to its fixed constant) and computed by a height-$\le q$ tree of width-$\le q$ DNFs over $V$ (Lemma 5). Initialize the partial assignment $\alpha := \tau_s$ on $G$, and perform $d$ rounds ($r = 1, \dots, d$):

1. **Simulated greedy freezing via $\mathrm{TQBF}$:** Set $\rho := \alpha$. Simulate $Q_j(z)$ step by step (at most $q$ queries to $K$). When $Q_j$ queries $y$ ($|y| \le q$): if $y$ is not a valid encoding $\langle e, u, 1^t \rangle$, leave $\rho$ unchanged and feed answer $0$ to $Q_j$. Otherwise, write $y = \langle e, u, 1^t \rangle$ ($t \le |y| \le q$):
   - Encode each self-consistent accepting trace $\pi$ of $U_e^{\mathrm{TQBF} \oplus \cdot}(u)$ of length $\le t$ as a binary string of fixed length $M := t(|e|+2) \le q(q+2) = \mathrm{poly}(|z|)$ by recording at each step its transition index ($\le |e|$ bits) or guessed $G$-oracle bit ($1$ bit) and padding halting suffixes with $0$s.
   - Consider the language $S_{\mathrm{exist}}$ of tuples $\langle e, u, 1^t, \rho, \mathrm{pref} \rangle$ ($|\mathrm{pref}| \le M$) for which there exists a self-consistent accepting trace $\pi$ of $U_e^{\mathrm{TQBF} \oplus \cdot}(u)$ of length $\le t$ whose length-$M$ encoding extends $\mathrm{pref}$ and whose $G$-queries agree with $\rho$. Since $|\mathrm{dom}(\rho)| \le |\{0,1\}^{\le L_s}| + r q^2$ and every string in $\mathrm{dom}(\rho)$ has length $\le \max(L_s, q)$, the encoding length of $\rho$ is $\mathrm{poly}(|z|)$. Guessing $\pi$ and simulating $U_e(u)$ step-by-step—evaluating each $\mathrm{TQBF}$-query $0v$ ($|v| < t$) directly in deterministic space $O(t^2)$ and checking $G$-consistency against $\rho$—places $S_{\mathrm{exist}} \in \mathrm{NPSPACE} = \mathrm{PSPACE}$ (by Savitch's theorem). Hence $S_{\mathrm{exist}}$ polynomial-time many-one reduces to $\mathrm{TQBF}$.
   - Query $\mathrm{TQBF}$ on $\mathrm{pref} = \varepsilon$. If NO, leave $\rho$ unchanged and feed answer $0$ to $Q_j$. If YES, recover the lexicographically first length-$M$ consistent accepting trace $\pi$ bit-by-bit in $M$ adaptive queries to $\mathrm{TQBF}$, replay $\pi$ (using at most $t$ queries to $\mathrm{TQBF}$ for $0v$-queries) to extract all $\le t \le q$ pairs $(v, a)$ of $G$-queries along $\pi$, extend $\rho$ with them, and feed answer $1$ to $Q_j$.
2. **Real oracle query & degree drop:** Let $K_r := \mathrm{dom}(\rho) \setminus \mathrm{dom}(\alpha)$ ($|K_r| \le q^2$). Query the actual oracle $G$ (via $1v \in B$) on every $v \in K_r$, and extend $\alpha$ by setting $\alpha(v) := G(v)$ for all $v \in K_r$.

By Lemma 1, $\rho|_{K_r}$ fixes $g_z|_\alpha$ to a constant on all remaining variables in $V \setminus \mathrm{dom}(\alpha)$; hence by Lemma 2, substituting the real oracle values $\alpha|_{K_r} = G|_{K_r}$ reduces the multilinear degree of $g_z|_\alpha$ by at least $1$ whenever its degree is $\ge 1$ (and keeps it at $\le 0$ otherwise). After $d$ rounds, $g_z|_\alpha$ has degree $\le 0$, i.e., it is constant on all extensions of $\alpha$. In particular, letting $\alpha_0$ extend $\alpha$ by setting all strings outside $\mathrm{dom}(\alpha)$ to $0$, we have $f(z) = \mathrm{gap}(N_i^{\mathrm{TQBF} \oplus \alpha_0}(z))$.

3. **Degree-$0$ evaluation via $\mathrm{TQBF}$:** For the fixed machine $N_i$, evaluating the sign bit and each of the $O(p_i(|z|))$ binary magnitude bits of $\mathrm{gap}(N_i^{\mathrm{TQBF} \oplus \alpha_0}(z))$ from input $\langle z, \alpha, 1^b \rangle$ lies in $\mathrm{PSPACE}$ (depth-first traversal over all paths of length $\le p_i(|z|)$, reusing $O(p_i(|z|)^2)$ space for $\mathrm{TQBF}$-queries, looking up $G$-queries in $\alpha$ with default $0$, and maintaining two $O(p_i(|z|))$-bit counters). Reducing each bit query to $\mathrm{TQBF}$ computes $f(z)$ in deterministic polynomial time with oracle $B$. Thus $f \in \mathrm{FP}^B$ (and if $f \in \#\mathrm{P}^B$, then $f$ is nonnegative, so $f \in \mathrm{FP}_{\ge 0}^B$). $\square$

---

## 6. Exact Mechanical Verification

The companion zero-float verification script [verify.py](file:///home/antigravity/kolinhuang0427/open-math/targets/fortnow-2003-sharpp-pnp-oracle/verify.py) (exact `int` arithmetic only; AST-verified zero `float` and zero `ast.Div`) mechanically checks every finite building block of this proof:

- **Command:** `.venv/bin/python -W error -u targets/fortnow-2003-sharpp-pnp-oracle/verify.py`
- **Verified components:**
  1. Exact integer Möbius transform and **Lemma 2** (Degree-Drop Lemma) on a tight degree $3 \to 2$ signed instance ($m=6$) and $80$ signed degree-2 instances ($m=4$).
  2. Constructive **Lemma 1 + Lemma 3 + Theorem 1** decision-tree synthesis across tight width-1 witnesses ($m = 4, 6$), the width-2 Nisan–Szegedy witness ($m = 6$, depth $6 \le 8$), signed non-monotone adaptive width-2 trees ($m = 8, 10$), and corner-case DNFs (contradictory literal pairs, empty DNF, tautological empty term), verified exhaustively over all $2^m$ inputs.
  3. **Lemmas 4–5** trace-to-polynomial ($\#\mathrm{P}$ and $\mathrm{GapP}$) and trace-to-DNF identities on a concrete adaptive branching-factor-3 clocked NTM with duplicate oracle queries, verified across all $2^6 = 64$ oracles.
  4. End-to-end **Theorem 2** finite diagonalization stage (Case 1, Case 2a, Case 2b, both sparse and full-prefix completions) with mixed width-2 and width-1 adaptive DNF trees and multi-query $M^{A,f}$, exhaustively verified across all total extensions.
  5. Exact simulation of the $d$-round **Corollary 2** ($\mathrm{TQBF} \oplus G$) collapse algorithm across all $2^m$ oracles ($m = 6, 8, 10$).
  6. Injectivity, round-trip decoding, and length bounds ($t \le |\langle e, u, 1^t \rangle|$) of the explicit pairing map and exact integer stage clock inequalities $r_k(n) p_i(r_k(n)) q_j(r_k(n))^2 < 2^n$.
