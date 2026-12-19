# Proof: Every $\mathsf{NL}$ Case of $\mathrm{QCSP}(\mathcal{C})$ on Partially Reflexive Cycles Is in $\mathsf{L}$

Resolves the first clause of the concluding conjecture in Florent Madelaine and Barnaby Martin, *"QCSP on partially reflexive cycles - the wavy line of tractability"*, `arXiv:1303.0041v1` (CSR 2013), §8 (`CSRcycles_final-ext.tex` L357):

> "Finally, we conjecture that none of the NL cases are NL-hard, and that most likely our dichotomy can be perfected to L/ Pspace-complete."

**Theorem.** For every partially reflexive cycle $\mathcal{C}$ placed in $\mathsf{NL}$ by `arXiv:1303.0041v1` — namely:
- $m = 3$: $\mathcal{C}_{001}$, $\mathcal{C}_{011}$, $\mathcal{C}_{111}$;
- $m = 4$: $\mathcal{C}_{0000}$, $\mathcal{C}_{0001}$, $\mathcal{C}_{0011}$, $\mathcal{C}_{0111}$;
- $m \ge 5$ even: $\mathcal{C}_{0^{2k}}$ and $\mathcal{C}_{0^{2k-1}1}$ ($k \ge 3$);
- $m \ge 5$ odd: $\mathcal{C}_{0^{2i}1}$ and $\mathcal{C}_{0^{2i-1}11}$ ($i \ge 2$);

the problem $\mathrm{QCSP}(\mathcal{C})$ lies in deterministic logspace $\mathsf{L}$. (In particular, assuming $\mathsf{L} \neq \mathsf{NL}$, none of these cases is $\mathsf{NL}$-hard.)

*(Scope note: this settles $\mathsf{L}$-membership of all $\mathsf{NL}$ cases unconditionally and self-containedly. It does not settle whether the remaining $\mathsf{NP}$-hard cycle cases in Propositions `prop:odds`, `prop:evens`, `prop:evens2` are $\mathsf{PSPACE}$-complete.)*

---

## Preliminaries & Equality Elimination in $\mathsf{L}$

An instance of $\mathrm{QCSP}(\mathcal{B})$ (for a fixed finite undirected graph $\mathcal{B} = (B, E)$ with $|B| \ge 2$, possibly with self-loops) is a prenex positive Horn sentence
$$\Phi = Q_1 z_1 \cdots Q_n z_n \, \phi,$$
where each $Q_r \in \{\exists, \forall\}$ and $\phi$ is a finite conjunction of binary edge atoms $E(u, v)$ and equality atoms $u = v$ over $\{z_1, \dots, z_n\}$. Write $U := \{z_r : Q_r = \forall\}$ and $Y := \{z_r : Q_r = \exists\}$. We view $\mathcal{B} \models \Phi$ as the standard two-player game between **Adversary** (assigning values in $B$ to $u \in U$) and **Prover** (assigning values in $B$ to $y \in Y$) in quantifier order $z_1, \dots, z_n$. Let $\mathcal{G}_\Phi$ denote the undirected graph on $\{z_1, \dots, z_n\}$ formed by the edge atoms $E(u, v)$ (allowing self-loops).

**Lemma 1 (Equality elimination in $\mathsf{L}$).** For any fixed graph $\mathcal{B}$ with $|B| \ge 2$, there is a deterministic logspace reduction transforming any instance $\Phi$ of $\mathrm{QCSP}(\mathcal{B})$ into either `FALSE` or an equality-free instance $\Phi'$ such that $\mathcal{B} \models \Phi \iff \mathcal{B} \models \Phi'$.

*Proof.* Consider the undirected equality graph $G_=$ on $\{z_1, \dots, z_n\}$ whose edges are the atoms $u = v$. By Reingold's theorem (`USTCON` $\in \mathsf{L}$, 2008), for every variable $z_r$ we can compute in logspace the minimum index $\mathrm{rep}(z_r) \in \{1, \dots, n\}$ reachable from $z_r$ in $G_=$.
- If some connected component of $G_=$ contains two distinct universal variables $z_a, z_b$, then $\mathcal{B} \models \Phi$ is false (since $|B| \ge 2$, Adversary assigns distinct values to $z_a, z_b$).
- If some component contains a universal variable $z_a$ with $\mathrm{rep}(z_a) < a$, then $z_{\mathrm{rep}(z_a)}$ is existential and precedes $z_a$, so $\mathcal{B} \models \Phi$ is false (after Prover plays $z_{\mathrm{rep}(z_a)}$, Adversary picks a different value for $z_a$).
- Otherwise, each component contains at most one universal variable, which (if present) is its minimum-index element. Every non-representative variable $z_b$ is existential and quantified after $z_{\mathrm{rep}(z_b)}$, so in any winning strategy Prover must assign $z_b = z_{\mathrm{rep}(z_b)}$. Replacing every variable $z$ in every edge atom $E(u, v)$ by $z_{\mathrm{rep}(z)}$, dropping all equality atoms, and dropping all non-representative quantifiers (preserving quantifier order) produces an equality-free sentence $\Phi'$ in logspace with $\mathcal{B} \models \Phi \iff \mathcal{B} \models \Phi'$. $\square$

Henceforth assume every input $\Phi$ is equality-free. Recall that $\mathsf{L}^{\mathsf{L}} = \mathsf{L}$ (logspace reductions compose in logspace).

---

## General Collapsibility & Blowup Lemma (Self-Contained)

Let $\mathcal{B} = (B, E)$ be a fixed finite graph, and let $S \subseteq U$ be a subset of universal variables of an equality-free sentence $\Phi$.
- Denote by $\Phi^{\exists}_S$ the sentence obtained from $\Phi$ by leaving all quantifiers of $S$ universal and changing every $u \in U \setminus S$ to $\exists$ (keeping the quantifier order unchanged).
- For $c \in B$, denote by $\Phi^c_S$ the sentence obtained from $\Phi$ by leaving all quantifiers of $S$ universal and substituting the constant $c$ for every $u \in U \setminus S$ (keeping the quantifier order unchanged; if an edge atom involves a constant, it becomes a unary constraint or constant check).

**Lemma 2 ($2$-collapsibility).**
1. *(Majority.)* If $\mathcal{B}$ admits a majority polymorphism $m : B^3 \to B$ (preserving $E$ and satisfying $m(x, x, y) = m(x, y, x) = m(y, x, x) = x$), then for every equality-free $\Phi$,
   $$\mathcal{B} \models \Phi \iff \forall S \subseteq U \text{ with } |S| \le 2,\;\; \mathcal{B} \models \Phi^{\exists}_S.$$
2. *(Idempotent Hubie operation.)* If $\mathcal{B}$ admits an idempotent ternary polymorphism $f : B^3 \to B$ and an element $c \in B$ such that each binary map $(u, v) \mapsto f(c, u, v)$, $(u, v) \mapsto f(u, c, v)$, and $(u, v) \mapsto f(u, v, c)$ is surjective onto $B$, then for every equality-free $\Phi$,
   $$\mathcal{B} \models \Phi \iff \forall S \subseteq U \text{ with } |S| \le 2,\;\; \mathcal{B} \models \Phi^c_S.$$

*Proof.* In both parts, $(\Rightarrow)$ is immediate (in (1), Prover may freely assign any $u \in U \setminus S$ since the original strategy handles all choices; in (2), Adversary simply fixes $u = c$ for all $u \in U \setminus S$).

For $(\Leftarrow)$, we prove by induction on $|U|$ that if $\mathcal{B} \models \Phi^{\exists}_T$ (resp. $\Phi^c_T$) for all $T \subseteq U$ of size $|U| - 1$ (when $|U| \ge 3$), then $\mathcal{B} \models \Phi$. Pick three distinct $u_1, u_2, u_3 \in U$. For each $i \in \{1, 2, 3\}$, let $\sigma^{(i)}$ be a winning strategy for Prover in $\Phi^{\exists}_{U \setminus \{u_i\}}$ (resp. $\Phi^c_{U \setminus \{u_i\}}$).
1. Given any assignment $\tau : U \to B$, for each $i \in \{1, 2, 3\}$ let $\alpha^{(i)}(\tau) : \{z_1, \dots, z_n\} \to B$ be the full play produced by $\sigma^{(i)}$ when Adversary plays $\tau|_{U \setminus \{u_i\}}$. Define Prover's strategy $\sigma$ for $\Phi$ by setting $\sigma_y(\tau) := m(\alpha^{(1)}_y(\tau), \alpha^{(2)}_y(\tau), \alpha^{(3)}_y(\tau))$ for each $y \in Y$. Since $\alpha^{(i)}_y(\tau)$ depends only on $\tau$ restricted to universals preceding $y$, $\sigma$ is a valid strategy. For every $u_j \in U$: if $j \notin \{1, 2, 3\}$, $m(\tau(u_j), \tau(u_j), \tau(u_j)) = \tau(u_j)$; if $j \in \{1, 2, 3\}$, $\alpha^{(i)}_{u_j}(\tau) = \tau(u_j)$ for the two indices $i \neq j$, so the majority identity gives $m(\alpha^{(1)}_{u_j}(\tau), \alpha^{(2)}_{u_j}(\tau), \alpha^{(3)}_{u_j}(\tau)) = \tau(u_j)$. Since $m$ preserves $E$ and each $\alpha^{(i)}(\tau)$ satisfies every atom $E(v, w)$, so does $\sigma(\tau)$.
2. By surjectivity, fix three choice functions $h_1, h_2, h_3 : B \to B^2$ such that for every $b \in B$:
   $$f(c,\, h_1(b)_1,\, h_1(b)_2) = b, \qquad f(h_2(b)_1,\, c,\, h_2(b)_2) = b, \qquad f(h_3(b)_1,\, h_3(b)_2,\, c) = b.$$
   Given any assignment $\tau : U \to B$, define $\tau^{(1)}, \tau^{(2)}, \tau^{(3)} : U \to B$ by:
   - $\tau^{(i)}(u_j) := \tau(u_j)$ for all $j \notin \{1, 2, 3\}$ and all $i \in \{1, 2, 3\}$;
   - $(\tau^{(1)}(u_1), \tau^{(2)}(u_1), \tau^{(3)}(u_1)) := (c, h_1(\tau(u_1))_1, h_1(\tau(u_1))_2)$;
   - $(\tau^{(1)}(u_2), \tau^{(2)}(u_2), \tau^{(3)}(u_2)) := (h_2(\tau(u_2))_1, c, h_2(\tau(u_2))_2)$;
   - $(\tau^{(1)}(u_3), \tau^{(2)}(u_3), \tau^{(3)}(u_3)) := (h_3(\tau(u_3))_1, h_3(\tau(u_3))_2, c)$.
   Let $\alpha^{(i)}(\tau)$ be the full play of $\sigma^{(i)}$ on $\tau^{(i)}|_{U \setminus \{u_i\}}$ (with $\alpha^{(i)}_{u_i}(\tau) = c$). Set $\sigma_y(\tau) := f(\alpha^{(1)}_y(\tau), \alpha^{(2)}_y(\tau), \alpha^{(3)}_y(\tau))$ for $y \in Y$. Notice that $\tau^{(i)}(u)$ depends only on $\tau(u)$ (for the same variable $u$), so $\sigma_y(\tau)$ depends only on $\tau$ restricted to universals preceding $y$. For every $u_j \in U$, $f(\alpha^{(1)}_{u_j}(\tau), \alpha^{(2)}_{u_j}(\tau), \alpha^{(3)}_{u_j}(\tau)) = \tau(u_j)$ (by idempotence when $j \notin \{1, 2, 3\}$, and by definition of $h_j$ when $j \in \{1, 2, 3\}$). Since $f$ preserves $E$, $\sigma(\tau)$ satisfies every atom $E(v, w)$. $\square$

**Blowup graph $G_S$.** For any fixed $S = \{s_1, \dots, s_p\} \subseteq U$ with $p \le 2$ (ordered $s_1 < \dots < s_p$ in the prefix), form a graph $G_S$ with partial pinning $\pi_S : P_S \to B$:
- For each variable $z_r$ ($1 \le r \le n$) and each tuple $\mathbf{a} \in B^{|\{j : s_j \le r\}|}$ specifying values for all variables in $S$ at or before position $r$, create a vertex $(r, \mathbf{a})$ in $G_S$.
- If $r = s_j \in S$, pin $(r, \mathbf{a})$ to the last entry $a_j$ of $\mathbf{a}$. (In the $\Phi^c_S$ case, also pin $(r, \mathbf{a})$ to $c$ whenever $z_r \in U \setminus S$.)
- For every edge atom $E(z_r, z_{r'})$ of $\Phi$ and every $\tau \in B^p$, add the undirected edge between $(r, \tau|_{\{j : s_j \le r\}})$ and $(r', \tau|_{\{j : s_j \le r'\}})$ (including self-loops if $r = r'$).

By direct correspondence between homomorphisms and winning strategies, $\mathcal{B} \models \Phi^{\exists}_S$ (resp. $\mathcal{B} \models \Phi^c_S$) **if and only if** there is a graph homomorphism $G_S \to \mathcal{B}$ extending $\pi_S$. Since $|B|$ is constant and $p \le 2$, $|V(G_S)| \le |B|^2 n$ and the graph $(G_S, \pi_S)$ is implicitly computable in $O(\log n)$ space (iterating over all $O(n^2)$ subsets $S$ with $|S| \le 2$).

---

## Case 1: The Single-Loop Paths $\mathcal{P}_{0^k 1}$ ($k \ge 1$)

Let $\mathcal{P}_{0^k 1}$ be the path on $\{0, 1, \dots, k\}$ with edge set $E_k := \{(u, v) : |u - v| = 1\} \cup \{(0, 0)\}$ (unique self-loop at vertex $0$).

### Lemma 3 (Majority polymorphism of $\mathcal{P}_{0^k 1}$)
For every $k \ge 1$, define $m : \{0, \dots, k\}^3 \to \{0, \dots, k\}$ by:
- if two arguments coincide, return that repeated value;
- if $x, y, z$ are all distinct and have the same parity, return $\operatorname{median}(x, y, z)$;
- if $x, y, z$ are all distinct and do not all have the same parity, let $q \in \{0, 1\}$ be the parity occurring twice and return $\min\{t \in \{x, y, z\} : t \equiv q \pmod 2\}$.

Then $m$ is a majority polymorphism of $\mathcal{P}_{0^k 1}$.

*Proof.* Clearly $m$ is symmetric and satisfies $m(x, x, y) = x$. Let $(a_1, b_1), (a_2, b_2), (a_3, b_3) \in E_k$, and set $u := m(a_1, a_2, a_3)$ and $v := m(b_1, b_2, b_3)$. Every edge of $E_k$ is either $(0, 0)$ (same parity) or satisfies $|a - b| = 1$ (opposite parity). Let $s := |\{i : (a_i, b_i) = (0, 0)\}|$.

- **$s \ge 2$:** By majority, $u = v = 0$ and $(0, 0) \in E_k$.
- **$s = 1$:** WLOG $(a_3, b_3) = (0, 0)$ and $|a_1 - b_1| = |a_2 - b_2| = 1$.
  - *If $a_1 = a_2$:* then $u = a_1$. If $b_1 = b_2$, then $v = b_1$ and $(u, v) \in E_k$. Otherwise $\{b_1, b_2\} = \{a_1 - 1, a_1 + 1\}$ (same parity, with $a_1 \ge 1$). If $0 \in \{b_1, b_2\}$, then $a_1 = 1$, $v = 0$, and $(1, 0) \in E_k$. Otherwise $0 < a_1 - 1 < a_1 + 1$ are distinct: whether $0 \equiv b_1 \pmod 2$ (median) or $0 \not\equiv b_1 \pmod 2$ (min of majority parity $\{b_1, b_2\}$), we get $v = a_1 - 1$, so $(u, v) = (a_1, a_1 - 1) \in E_k$.
  - *If $b_1 = b_2$:* symmetric to the previous subcase.
  - *If $a_1 \neq a_2$ and $b_1 \neq b_2$:*
    - If $0 \in \{a_1, a_2\}$, say $a_1 = 0$, then $u = 0$ and $b_1 = 1$. Then $b_3 = 0$, $b_1 = 1$. If $b_2 = 0$, then $v = 0$ and $(0, 0) \in E_k$. Otherwise $b_2 \ge 2$ (since $b_2 \neq b_1 = 1$): if $b_2$ is even, $v = \min(0, b_2) = 0$; if $b_2$ is odd, $v = \min(1, b_2) = 1$. Thus $v \in \{0, 1\}$, so $(u, v) \in E_k$.
    - If $0 \in \{b_1, b_2\}$: symmetric.
    - Otherwise $a_1, a_2, b_1, b_2 \ge 1$, so $a_1, a_2, 0$ are distinct and $b_1, b_2, 0$ are distinct.
      - If $a_1 \equiv a_2 \pmod 2$, WLOG $0 < a_1 < a_2$; then $b_1 \equiv b_2 \not\equiv a_1 \pmod 2$, and since $a_2 \ge a_1 + 2$, we have $b_1 \le a_1 + 1 \le a_2 - 1 \le b_2$, so $0 < b_1 < b_2$. Whether $0$ shares parity with $a_1, a_2$ (making $u = \operatorname{median}(0, a_1, a_2) = a_1$ and $v = \min(b_1, b_2) = b_1$) or with $b_1, b_2$ (making $u = \min(a_1, a_2) = a_1$ and $v = \operatorname{median}(0, b_1, b_2) = b_1$), we get $(u, v) = (a_1, b_1) \in E_k$.
      - If $a_1 \not\equiv a_2 \pmod 2$, WLOG $a_1$ is even and $a_2$ is odd; then $b_1$ is odd and $b_2$ is even. Thus $u = \min(0, a_1) = 0$ and $v = \min(0, b_2) = 0$, so $(u, v) = (0, 0) \in E_k$.
- **$s = 0$:** $|a_i - b_i| = 1$ for all $i \in \{1, 2, 3\}$.
  - *If two $a_i$ coincide,* WLOG $a_1 = a_2$: then $u = a_1$. If two $b_i$ coincide, either $v = b_1$ (if $b_1 = b_2$ or $b_1 = b_3$) or $v = b_2$ (if $b_2 = b_3$); in both cases $|u - v| = 1$. If $b_1, b_2, b_3$ are distinct, then $\{b_1, b_2\} = \{a_1 - 1, a_1 + 1\}$ (same parity). If $b_3 \equiv b_1 \pmod 2$, no integer of that parity lies strictly between $a_1 - 1$ and $a_1 + 1$, so $v = \operatorname{median}(a_1 - 1, a_1 + 1, b_3) \in \{a_1 - 1, a_1 + 1\}$; if $b_3 \not\equiv b_1 \pmod 2$, $v = \min(a_1 - 1, a_1 + 1) = a_1 - 1$. In both cases $|u - v| = 1$.
  - *If two $b_i$ coincide:* symmetric.
  - *If $a_1, a_2, a_3$ are distinct and $b_1, b_2, b_3$ are distinct:*
    - If $a_1 \equiv a_2 \equiv a_3 \pmod 2$, relabel so $a_1 < a_2 < a_3$. Then $u = a_2$, $b_1 \equiv b_2 \equiv b_3 \not\equiv a_1 \pmod 2$, and since $a_1 \le a_2 - 2$ and $a_3 \ge a_2 + 2$, we have $b_1 \le a_1 + 1 \le a_2 - 1 \le b_2 \le a_2 + 1 \le a_3 - 1 \le b_3$. Thus $v = \operatorname{median}(b_1, b_2, b_3) = b_2$ and $|u - v| = |a_2 - b_2| = 1$.
    - Otherwise, WLOG $a_1 < a_2$ share parity and $a_3$ has opposite parity. Then $b_1, b_2$ share the opposite parity and $b_3$ shares $a_1$'s parity. Since $a_1 \le a_2 - 2$, we have $b_1 \le a_1 + 1 \le a_2 - 1 \le b_2$, so $u = \min(a_1, a_2) = a_1$ and $v = \min(b_1, b_2) = b_1$, giving $|u - v| = |a_1 - b_1| = 1$. $\square$

### Lemma 4 (Walk characterization of $\mathrm{CSP}(\mathcal{P}_{0^k 1}^c)$ in $\mathsf{L}$)
Let $G = (V, E_G)$ be a finite undirected graph (allowing self-loops) and $\pi : X \to \{0, \dots, k\}$ a partial pinning ($X \subseteq V$). A homomorphism $h : G \to \mathcal{P}_{0^k 1}$ extending $\pi$ exists **if and only if** there are no $x_1, x_2 \in X$ (possibly $x_1 = x_2$) and no walk in $G$ from $x_1$ to $x_2$ of length $L$ satisfying either:
1. $L < |\pi(x_1) - \pi(x_2)|$, or
2. $L \le \pi(x_1) + \pi(x_2)$ and $L \not\equiv \pi(x_1) - \pi(x_2) \pmod 2$.

*Proof.* ($\Rightarrow$) If $h : G \to \mathcal{P}_{0^k 1}$ extends $\pi$, any walk of length $L$ in $G$ from $x_1$ to $x_2$ maps to a walk of length $L$ in $\mathcal{P}_{0^k 1}$ from $a = \pi(x_1)$ to $b = \pi(x_2)$. Along any step in $E_k$, the coordinate changes by $\pm 1$ unless it stays at $0$. Hence $L \ge |a - b|$; and if $L \not\equiv a - b \pmod 2$, the walk must use the self-loop $(0, 0)$ at least once, taking at least $a$ steps to reach $0$, at least $1$ step on $(0, 0)$, and at least $b$ steps to reach $b$, so $L \ge a + b + 1$.

($\Leftarrow$) Assume (1) and (2) fail for all walks between vertices of $X$. For each $v \in V$ and $p \in \{0, 1\}$, define
$$u_p(v) := \max\bigl\{\pi(x) - L : x \in X,\; \exists\text{ walk } x \leadsto v \text{ in } G \text{ of length } L \text{ with } \pi(x) - L \equiv p \pmod 2\bigr\}$$
(taking $\max \emptyset := -\infty$), and set
$$h(v) := \max\bigl(0,\; u_0(v),\; u_1(v)\bigr) \in \{0, \dots, k\}.$$
We verify that $h$ is a homomorphism extending $\pi$:
- **Range:** $\pi(x) - L \le k$, so $h(v) \in \{0, \dots, k\}$.
- **Extension ($h(x) = \pi(x)$ for $x \in X$):** The length-$0$ walk $x \leadsto x$ gives $u_{\pi(x) \bmod 2}(x) \ge \pi(x)$, so $h(x) \ge \pi(x)$. If $h(x) > \pi(x)$, then there exist $x' \in X$ and a walk $x' \leadsto x$ of length $L$ with $\pi(x') - L > \pi(x)$, so $L < \pi(x') - \pi(x) \le |\pi(x') - \pi(x)|$, contradicting (1). Thus $h(x) = \pi(x)$.
- **Edge preservation for any edge $vw \in E_G$ (including $v = w$):**
  - *Case A: $h(v) = h(w) = 0$.* Then $(0, 0) \in E_k$.
  - *Case B: $h(v) = 0$ and $h(w) > 0$ (symmetrically $h(w) = 0, h(v) > 0$).* Write $h(w) = u_p(w) = \pi(x) - L > 0$ for some walk $x \leadsto w$ of length $L$. Extending by the edge $wv$ gives a walk $x \leadsto v$ of length $L + 1$, so $0 = h(v) \ge u_{1-p}(v) \ge \pi(x) - (L + 1) = h(w) - 1$. Thus $h(w) \le 1$, so $h(w) = 1$, and $(0, 1) \in E_k$.
  - *Case C: $h(v) > 0$ and $h(w) > 0$.* Write $h(v) = u_p(v) = \pi(x_1) - L_1$ and $h(w) = u_q(w) = \pi(x_2) - L_2$. Extending $x_1 \leadsto v$ by $vw$ gives $h(w) \ge u_{1-p}(w) \ge h(v) - 1$, and symmetrically $h(v) \ge h(w) - 1$, so $|h(v) - h(w)| \le 1$. If $h(v) = h(w)$, then $p = q$ (since $u_p(v) \equiv p$ and $u_q(w) \equiv q \pmod 2$). Concatenating $x_1 \leadsto v$, the edge $vw$, and the reversed walk $w \leadsto x_2$ yields a walk from $x_1$ to $x_2$ of length $L := L_1 + 1 + L_2$. Then:
    $$L = (\pi(x_1) - h(v)) + 1 + (\pi(x_2) - h(w)) = \pi(x_1) + \pi(x_2) + 1 - 2h(v).$$
    Since $h(v) \ge 1$, we have $L \le \pi(x_1) + \pi(x_2) - 1 < \pi(x_1) + \pi(x_2)$. Moreover, $L \equiv \pi(x_1) + \pi(x_2) + 1 \equiv \pi(x_1) - \pi(x_2) + 1 \pmod 2$. This contradicts (2)! Hence $h(v) \neq h(w)$, so $|h(v) - h(w)| = 1$, and $(h(v), h(w)) \in E_k$. $\square$

*(Remark: when $v = w$ is a self-loop, Case C yields $h(v) = h(w) > 0$, contradicting (2) via the closed walk of length $2L_1 + 1 \le 2\pi(x_1) - 1$ at $x_1$. Thus self-loops are handled with zero extra cases!)*

**Corollary 5 ($\mathrm{QCSP}(\mathcal{P}_{0^k 1}) \in \mathsf{L}$ for all $k \ge 1$).**
Given an equality-free instance $\Phi$ of $\mathrm{QCSP}(\mathcal{P}_{0^k 1})$: if $U = \emptyset$, return `TRUE` (map all vertices to $0$). Otherwise, iterate over all $S \subseteq U$ with $|S| \in \{1, 2\}$ (if $|U| = 1$, just $S = U$), and for each implicit blowup $(G_S, \pi_S)$ check whether there exist pinned vertices $p, q \in P_S$ and a walk in $G_S$ of length $L \in \{0, \dots, 2k\}$ violating (1) or (2) of Lemma 4 (note $\pi_S(p) + \pi_S(q) \le 2k$ and $|\pi_S(p) - \pi_S(q)| \le k \le 2k$). Since $k$ is constant and $|V(G_S)| \le (k + 1)^2 n$, enumerating all walks of length $L \le 2k$ uses $O(k \log n) = O(\log n)$ space. By Lemmas 2(1), 3, and 4, this decides $\mathrm{QCSP}(\mathcal{P}_{0^k 1})$ in $\mathsf{L}$. $\square$

---

## Case 2: Reducing the Long $\mathsf{NL}$ Cycles to $\mathcal{P}_{0^k 1}$ and $\mathcal{K}_2$

Recall that if there are surjective graph homomorphisms $\mathcal{A} \twoheadrightarrow \mathcal{B}$, then $\mathcal{A} \models \Phi \implies \mathcal{B} \models \Phi$ for every positive Horn sentence $\Phi$ (Prover pushes a strategy forward along the homomorphism, while Adversary pulls any move back along a chosen right-inverse section). Also $\mathcal{A} \models \Phi \iff \mathcal{A}^t \models \Phi$ for every integer $t \ge 1$ (play coordinatewise).

### Lemma 6 (Explicit surjective homomorphisms)
For every integer $k \ge 2$, define $h : \{0, \dots, k\}^2 \to \{-k, \dots, k\}$ by
$$h(x, y) := \begin{cases} (-1)^{y - x + 1} x & \text{if } x \le y, \\ y + 1 & \text{if } x > y \text{ and } x - y \text{ is odd}, \\ -y & \text{if } x > y \text{ and } x - y \text{ is even}. \end{cases}$$
Then $h$ is a surjective homomorphism from $(\mathcal{P}_{0^k 1})^2$ onto the path $\mathcal{Q}_k$ on $\{-k, \dots, k\}$ with edges $\{|u - v| = 1\} \cup \{(0, 0)\}$.

*Proof.* **Surjectivity:** $h(t, t) = -t$ for $0 \le t \le k$, and $h(t, t - 1) = t$ for $1 \le t \le k$, hitting all of $\{-k, \dots, k\}$.

**Homomorphism:** Let $(x_1, y_1) \sim (x_2, y_2)$ in $(\mathcal{P}_{0^k 1})^2$, so $x_1 \sim x_2$ and $y_1 \sim y_2$ in $\mathcal{P}_{0^k 1}$ (loop at $0$).
- If $x_1 = x_2 = 0$, then $0 \le y_1, y_2$ implies $h(0, y_1) = h(0, y_2) = 0$, preserving the loop $(0, 0)$.
- If $y_1 = y_2 = 0$ and $|x_1 - x_2| = 1$, then $\{x_1, x_2\} = \{t, t+1\}$ for some $t \ge 0$; one has $h(\cdot, 0) = 0$ (even) and the other has $h(\cdot, 0) = 1$ (odd), so $|h(x_1, 0) - h(x_2, 0)| = 1$.
- Otherwise $|x_1 - x_2| = |y_1 - y_2| = 1$. Put $d_1 := x_1 - y_1$ and $d_2 := x_2 - y_2$. By symmetry assume $d_1 \le d_2$; since $(x_2 - x_1) - (y_2 - y_1) \in \{-2, 0, 2\}$, we have $d_2 - d_1 \in \{0, 2\}$ (so $d_1 \equiv d_2 \pmod 2$).
  - If $d_1 \le d_2 \le 0$: then $s := (-1)^{y_1 - x_1 + 1} = (-1)^{y_2 - x_2 + 1}$, so $|h(x_1, y_1) - h(x_2, y_2)| = |s(x_1 - x_2)| = 1$.
  - If $0 < d_1 \le d_2$: both use the same parity branch of $x > y$, so $|h(x_1, y_1) - h(x_2, y_2)| = |y_1 - y_2| = 1$.
  - If $d_1 \le 0 < d_2$: then $d_2 = d_1 + 2$, forcing $x_2 = x_1 + 1$ and $y_2 = y_1 - 1$. Either $(d_1, d_2) = (-1, 1)$, so $y_2 = x_1$, $h(x_1, y_1) = +x_1$, and $h(x_2, y_2) = y_2 + 1 = x_1 + 1$; or $(d_1, d_2) = (0, 2)$, so $y_2 = x_1 - 1$, $h(x_1, y_1) = -x_1$, and $h(x_2, y_2) = -y_2 = -x_1 + 1$. In both cases $|h(x_1, y_1) - h(x_2, y_2)| = 1$. $\square$

**Consequences (all $k \ge 2$):**
- **Even single-loop cycle $\mathcal{C}_{0^{2k-1}1}$ ($m = 2k$, vertices $\mathbb{Z}/2k\mathbb{Z}$, loop at $0$):** Reducing $h$ mod $2k$ gives $(\mathcal{P}_{0^k 1})^2 \twoheadrightarrow \mathcal{C}_{0^{2k-1}1}$ (surjective since $\{-k, \dots, k\}$ covers $\mathbb{Z}/2k\mathbb{Z}$), and $j \mapsto \min(j, 2k - j)$ gives $\mathcal{C}_{0^{2k-1}1} \twoheadrightarrow \mathcal{P}_{0^k 1}$. Thus $\mathrm{QCSP}(\mathcal{C}_{0^{2k-1}1}) = \mathrm{QCSP}(\mathcal{P}_{0^k 1}) \in \mathsf{L}$. (This also covers $\mathcal{C}_{0001}$ at $k = 2$.)
- **Odd one-loop and two-loop cycles $\mathcal{C}_{0^{2i}1}$ and $\mathcal{C}_{0^{2i-1}11}$ ($m = 2i + 1$, $i \ge 2$, vertices $\mathbb{Z}/(2i+1)\mathbb{Z}$, loop at $0$, and at $1$ for $e = 2$):** We have a chain of surjective homomorphisms
  $$(\mathcal{P}_{0^i 1})^2 \xrightarrow{\;h \bmod (2i+1)\;} \mathcal{C}_{0^{2i}1} \xrightarrow{\;\mathrm{id}\;} \mathcal{C}_{0^{2i-1}11} \xrightarrow{\;g\;} \mathcal{P}_{0^i 1},$$
  where $g(0) = g(1) = 0$, $g(j) = j - 1$ for $2 \le j \le i + 1$, and $g(j) = 2i + 1 - j$ for $i + 2 \le j \le 2i$. (Verify $g$: loops $(0,0),(1,1)$ and edge $(0,1)$ map to $(0,0)$; $(1,2)\mapsto(0,1)$; $(j,j+1)\mapsto(j-1,j)$ for $2\le j\le i$; $(i+1,i+2)\mapsto(i,i-1)$; $(j,j+1)\mapsto(2i+1-j,2i-j)$ for $i+2\le j\le 2i-1$; $(2i,0)\mapsto(1,0)$.) Thus $\mathrm{QCSP}(\mathcal{C}_{0^{2i}1}) = \mathrm{QCSP}(\mathcal{C}_{0^{2i-1}11}) = \mathrm{QCSP}(\mathcal{P}_{0^i 1}) \in \mathsf{L}$.
- **Even irreflexive cycles $\mathcal{C}_{0^{2k}}$ ($m = 2k$, $k \ge 2$, including $\mathcal{C}_{0000}$):** $(\mathcal{K}_2)^k$ is a disjoint union of $2^{k-1} \ge k$ edges (pairing $(b_0, \dots, b_{k-1})$ with $(1 - b_0, \dots, 1 - b_{k-1})$); mapping the $r$-th edge (indexed by $(b_1 \oplus b_0, \dots, b_{k-1} \oplus b_0) \in \{0, 1\}^{k-1}$ in binary) to $(2r, 2r + 1)$ if $r < k$ and to $(0, 1)$ otherwise gives a surjective homomorphism $(\mathcal{K}_2)^k \twoheadrightarrow \mathcal{C}_{0^{2k}}$, while $j \mapsto j \bmod 2$ gives $\mathcal{C}_{0^{2k}} \twoheadrightarrow \mathcal{K}_2$. Thus $\mathrm{QCSP}(\mathcal{C}_{0^{2k}}) = \mathrm{QCSP}(\mathcal{K}_2)$.
  On an equality-free instance $\Phi$, $\mathcal{K}_2 \models \Phi$ iff: (a) no universal variable $u$ is reachable in $\mathcal{G}_\Phi$ from any strictly earlier variable $z$ (existential or universal; otherwise, taking a path $z = w_0 - \dots - w_L = u$ of length $L \ge 1$, after $z$ is assigned, Adversary assigns $u := (z + L + 1) \bmod 2$, contradicting parity along the path), and (b) $\mathcal{G}_\Phi$ is bipartite (no $(v, 0)$ reaches $(v, 1)$ in $\mathcal{G}_\Phi \times \mathcal{K}_2$; in particular, no self-loops exist). Sufficiency: color components with $0$ universals arbitrarily (by (b)); in every component containing a universal variable, (a) ensures that component contains a unique universal variable $u$ which is also the minimum-index variable of the component, so after Adversary plays $u \in \{0, 1\}$, Prover extends $u$ to a proper $2$-coloring of the component (by (b)). Both (a) and (b) are `USTCON` queries, hence in $\mathsf{L}$ by Reingold (2008).

---

## Case 3: The Remaining Small Cycles ($\mathcal{C}_{111}, \mathcal{C}_{011}, \mathcal{C}_{001}, \mathcal{C}_{0011}, \mathcal{C}_{0111}$)

Assume $\Phi$ is equality-free (by Lemma 1).

- **$\mathcal{C}_{111}$:** Complete reflexive graph; every equality-free instance is `TRUE` ($\in \mathsf{L}$).
- **$\mathcal{C}_{011}$ and $\mathcal{C}_{001}$:** Each contains a looped vertex $w$ adjacent to all vertices of $\mathcal{C}$. Thus $\mathcal{C} \models \Phi$ iff no edge joins two universal variables (including self-loops): if so, Prover plays $w$ on every existential variable (even before universal variables!), satisfying every edge; otherwise Adversary assigns unlooped vertex $0$ to both endpoints (or the single looped variable), violating the edge since $(0, 0)$ is absent. Clearly in $\mathsf{AC}^0 \subseteq \mathsf{L}$.
- **$\mathcal{C}_{0011}$:** Vertices $\{0, 1, 2, 3\}$ in cyclic order, loops at $2$ and $3$. Note $N(0) = \{1, 3\} \subset \{1, 2, 3\} = N(2)$ and $N(1) = \{0, 2\} \subset \{0, 2, 3\} = N(3)$. Then $\mathcal{C}_{0011} \models \Phi$ iff:
  (i) no edge joins two universal variables (including self-loops);
  (ii) no edge joins an existential variable $y$ to a later universal variable $u$;
  (iii) every existential variable $y$ is adjacent to at most one earlier universal variable.
  *Necessity:* (i) fails if Adversary assigns $0$ to both endpoints (or to the single looped vertex); (ii) fails since Adversary picks $0$ against $y \in \{0, 2\}$ and $1$ against $y \in \{1, 3\}$; (iii) fails since if $u_1 \neq u_2$ precede $y$, Adversary plays $u_1 = 0, u_2 = 1$, leaving $N(0) \cap N(1) = \emptyset$.
  *Sufficiency:* If (i)–(iii) hold, Prover assigns each $y \in Y$ the value $3$ if $y$ has an earlier universal neighbor assigned $0$, and $2$ otherwise. Every edge between existentials lies in $\{2, 3\}$ (a reflexive $K_2$); every edge between an earlier universal $u$ and $y$ is satisfied because $0 \sim 3$, $1 \sim 2$, and both $2$ and $3$ are adjacent to $\{2, 3\}$. Conditions (i)–(iii) are in $\mathsf{AC}^0 \subseteq \mathsf{L}$.
- **$\mathcal{C}_{0111}$:** Vertices $\{0, 1, 2, 3\}$ in cyclic order, loops at $0, 1, 2$ and non-loop at $3$. (Note: `arXiv:1303.0041v1` Proposition `prop:C0111` already places $\mathrm{QCSP}(\mathcal{C}_{0111})$ in $\mathsf{L}$; we give a self-contained proof via Lemma 2(2).)
  Let $f : \{0, 1, 2, 3\}^3 \to \{0, 1, 2, 3\}$ be the ternary operation specified by the $64$-digit table (indexed by $16a + 4b + c$):
  `0000110121011101110111111111111121011111212221111101111121111113`.
  By direct inspection (mechanically checked on all $11^3 = 1{,}331$ edge triples in `verify.py`), $f$ is an idempotent polymorphism of $\mathcal{C}_{0111}$, and with source $c = 3$ each of $(u, v) \mapsto f(3, u, v)$, $f(u, 3, v)$, $f(u, v, 3)$ is surjective onto $\{0, 1, 2, 3\}$ (specifically: $f(3,0,2)=f(0,3,2)=f(0,0,3)=0$, $f(3,1,1)=f(1,3,1)=f(1,1,3)=1$, $f(3,2,0)=f(2,3,0)=f(2,2,3)=2$, and $f(3,3,3)=3$).
  By Lemma 2(2), $\mathrm{QCSP}(\mathcal{C}_{0111})$ reduces in logspace to verifying $\mathrm{CSP}(\mathcal{C}_{0111}^c)$ on the $O(n^2)$ implicit blowups $(G_S, \pi_S)$ ($|S| \le 2$, with $U \setminus S$ pinned to $3$).
  Finally, we decide $\mathrm{CSP}(\mathcal{C}_{0111}^c)$ on any finite graph $G = (V, E_G)$ with partial pinning $\pi : P \to \{0, 1, 2, 3\}$ in $\mathsf{L}$: let $V_a := \pi^{-1}(a)$ for $a \in \{0, 1, 2, 3\}$, and let $R := \{v \in V \setminus P : \exists w \in V_3,\; vw \in E_G\}$. A homomorphism $h : G \to \mathcal{C}_{0111}$ extending $\pi$ exists **if and only if**:
  (i) $\pi$ violates no edge of $G$ between two vertices of $P$ (including self-loops on $V_3$), and
  (ii) no connected component of $G[R]$ contains both a vertex adjacent to $V_0$ and a vertex adjacent to $V_2$.
  *Proof:* Since $N(3) = \{0, 2\}$, every $v \in R$ must map into $\{0, 2\}$, where no edge $(0, 2)$ exists in $\mathcal{C}_{0111}$; thus each connected component of $G[R]$ must be monochromatic (all $0$ or all $2$), and a neighbor in $V_0$ forbids $2$ (as $0 \not\sim 2$) while a neighbor in $V_2$ forbids $0$. This proves necessity. Conversely, if (i)–(ii) hold, color each component of $G[R]$ with $0$ if it has a neighbor in $V_0$ and $2$ otherwise (valid for self-loops since $0, 2$ are looped, and valid against $V_3, V_1$ since $\{0, 2\} \subseteq N(3) \cap N(1)$), and color every vertex $v \in V \setminus (P \cup R)$ with $1$ (valid since $v$ has no neighbor in $V_3$, and $\{0, 1, 2\} \subseteq N(1)$). Condition (i) is in $\mathsf{AC}^0$ and condition (ii) is checked by `USTCON` on the logspace-computable subgraph $G[R]$, hence in $\mathsf{L}$ by Reingold (2008). $\square$

---

## Combining All Cases

Every $\mathsf{NL}$ cycle in `arXiv:1303.0041v1` falls into Case 1/2 ($\mathcal{C}_{0^{2k}}$, $\mathcal{C}_{0^{2k-1}1}$, $\mathcal{C}_{0^{2i}1}$, $\mathcal{C}_{0^{2i-1}11}$) or Case 3 ($\mathcal{C}_{111}, \mathcal{C}_{011}, \mathcal{C}_{001}, \mathcal{C}_{0011}, \mathcal{C}_{0111}$). All belong to $\mathsf{L}$. $\square$

---

## Mechanical Verification

Executed via pure stdlib, zero-float script `verify.py` (`.venv/bin/python -B -W error -u targets/madelaine-1303.0041-nl-in-l/verify.py`):
- Exhaustively checks the $64$-entry idempotent Hubie polymorphism of $\mathcal{C}_{0111}$ on all $11^3 = 1{,}331$ edge triples and surjectivity in all three slots with $c = 3$.
- Exhaustively checks the majority polymorphism `pmaj_loop0` on $\mathcal{P}_{0^k 1}$ for $k = 1, \dots, 7$.
- Exhaustively checks all closed-form surjective homomorphisms: $(\mathcal{P}_{0^k 1})^2 \twoheadrightarrow \mathcal{C}_{0^{2k-1}1} \twoheadrightarrow \mathcal{P}_{0^k 1}$, $(\mathcal{P}_{0^i 1})^2 \twoheadrightarrow \mathcal{C}_{0^{2i}1} \xrightarrow{\mathrm{id}} \mathcal{C}_{0^{2i-1}11} \twoheadrightarrow \mathcal{P}_{0^i 1}$ for $k, i = 2, \dots, 10$, and $(\mathcal{K}_2)^k \twoheadrightarrow \mathcal{C}_{0^{2k}} \twoheadrightarrow \mathcal{K}_2$ for $k = 2, \dots, 5$.
- Tests every $\mathsf{L}$ decision algorithm (including equality elimination) against an independent exact minimax QCSP game solver across `1,830` randomized quantified sentences (covering $\mathcal{C}_{111}, \mathcal{C}_{011}, \mathcal{C}_{001}, \mathcal{C}_{0001}, \mathcal{C}_{0000}, \mathcal{C}_{0011}, \mathcal{C}_{0111}$, and $\mathcal{P}_{0^k 1}$ for $k = 1..4$) plus targeted edge cases (`0` mismatches).
