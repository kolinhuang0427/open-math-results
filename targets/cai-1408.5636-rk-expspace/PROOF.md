# Negative Resolution of the Universal Prefix-Free $\mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$ Question

## 1. Main Results and Statement of the Problem

For a prefix-free Turing machine $U : \{0,1\}^* \rightharpoonup \{0,1\}^*$, the prefix-free Kolmogorov complexity of $x \in \{0,1\}^*$ is
$$K_U(x) := \min\{\, |p| : p \in \{0,1\}^*,\ U(p) = x \,\}$$
(with $\min \emptyset = \infty$), and the corresponding set of prefix-free Kolmogorov-random strings is
$$R_{K_U} := \{\, x \in \{0,1\}^* : K_U(x) \ge |x| \,\}.$$
A prefix-free machine $U$ is *universal* if for every prefix-free machine $M$ there is a prefix string $\pi_M \in \{0,1\}^*$ such that $U(\pi_M p) = M(p)$ for all $p \in \{0,1\}^*$ (which implies $K_U(x) \le K_M(x) + |\pi_M|$ for all $x$).

In Cai, Downey, Epstein, Lempp, and Miller (*Logical Methods in Computer Science*, **10**(3:15):1–24, 2014, §1 Footnote 1), following the discussion after Theorem 16 of Allender, Buhrman, and Koucký (*Ann. Pure Appl. Logic*, **138**(1–3):2–19, 2006), the authors pose the following open problem:

> *Does every universal prefix-free machine $U$ admit a computable set $A \in \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$?*

For plain Kolmogorov complexity $C_U$, the answer is positive (Allender–Buhrman–Koucký 2006, Theorem 16, via Kummer's truth-table completeness theorem for $R_{C_U}$). For prefix-free complexity, Allender, Friedman, and Gasarch (*Inf. Comput.* **222**:80–92, 2013) proved that the *intersection* over all universal prefix-free machines satisfies $\Delta^0_1 \cap \bigcap_U \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE}$ and $\Delta^0_1 \cap \bigcap_U \mathrm{NP}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$, where $\Delta^0_1$ denotes the class of computable (decidable) languages, and Cai et al. (2014) removed $\Delta^0_1 \cap$ from both inclusions.

We resolve the open question of Cai et al. (2014, §1 Footnote 1) in the **negative**, and in fact strengthen both computable inclusions of Allender–Friedman–Gasarch (2013) from an intersection over all universal prefix-free machines to a *single* universal prefix-free machine $U$:

**Theorem 1 (Main Theorem).** *There exists a universal prefix-free Turing machine $U$ such that*
$$\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE}.$$
*In particular, since $\mathrm{PSPACE} \subseteq \mathrm{EXPSPACE}$, there is no computable language $A \in \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$ for this machine $U$.*

**Theorem 2 (Simultaneous $\mathrm{NP}$/$\mathrm{PH}$ Bound for a Single Machine).** *There exists a single universal prefix-free Turing machine $U$ simultaneously satisfying*
$$\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE} \qquad \text{and} \qquad \Delta^0_1 \cap \mathrm{NP}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$$
*(and indeed $\Delta^0_1 \cap \mathrm{PH}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$).*

### Proof Overview

Allender, Friedman, and Gasarch (2013) fix a single decidable language $L \notin \mathrm{PSPACE}$ in advance and diagonalize against all $\mathrm{P}_{\mathrm{tt}}$-reductions $\gamma_e$ by pausing the stage construction to search for a witness $x$ on which a symmetric measure game disagrees with $L(x)$. When attempting to diagonalize against *all* computable languages simultaneously via an enumeration $(\varphi_i)_{i \ge 1}$ of partial computable functions, pausing the construction while waiting for $\varphi_i(x)$ to halt would stall whenever $\varphi_i$ is partial.

We overcome this obstruction by replacing the symmetric game with a **2-to-1 asymmetric finite responder game** $(\text{us} = \varepsilon_r,\ \text{opponent} = \varepsilon_r/2)$ inside a finite-injury priority construction:
1. We never block waiting for $\varphi_i$: at stage $s$, we dovetail $\varphi_i(x)[s]$ over all $x$ with index $\le s$ and start a game only when we can force $1 - \varphi_i(x)$ with budget $\varepsilon_r$ against opponent budget $\varepsilon_r/2$.
2. Because the adversary $V$ can cheat only by spending $> \varepsilon_r / 2$ measure on pairwise disjoint active query sets, our total measure spent across all cheated games is at most twice $V$'s total measure ($\le 2 \cdot \frac{1}{32} = \frac{1}{16}$), while non-cheated games contribute at most $\frac{1}{8}$. Hence our Kraft–Chaitin weight stays strictly below $\frac{3}{8} < 1$, and every requirement acts only finitely often.
3. If requirement $R_{e,i}$ permanently holds no active game after stage $s_1$ and $\varphi_i$ is total, we exploit the convergence of the total compressed weight $w(S) < \frac{7}{32} < \infty$: there is a finite stage $s_3 \ge s_1$ after which the remaining tail measure $w(S \setminus S_{s_3})$ ever added by $V$ *and* by all lower-priority requirements combined is at most $\varepsilon_r / 2$. At any later stage $t > s_3$ where $\varphi_i(x)[t]\downarrow = b$, failing to start a game gives $\neg W_{1-b}(S_t^{\mathrm{pre}}; \varepsilon_r, \varepsilon_r/2)$. By exact complementarity of our responder game, $W_b(S_t^{\mathrm{pre}}; \varepsilon_r/2, \varepsilon_r)$ holds; by a Pullback Lemma, absorbing the tail drift $\Delta \le \varepsilon_r/2$ yields $W_b(S_{s_3}; \varepsilon_r, \varepsilon_r)$ at the *fixed finite snapshot* $S_{s_3}$. By exclusivity of the symmetric game, $\varphi_i(x) = 1 \iff W_1(x, S_{s_3}, P_{<r}; \varepsilon_r, \varepsilon_r)$ for every $x \in \{0,1\}^*$, which is decided in deterministic $\mathrm{PSPACE}$ (or $\mathrm{EXPSPACE}$ for exponential-size poly-length query sets).

---

## 2. Preliminaries: Kraft–Chaitin Allocation and Reductions

### 2.1. Self-Contained Kraft–Chaitin (Machine Existence) Lemma

**Lemma 2.1 (Kraft–Chaitin Theorem).** *Let $(d_j, z_j)_{j \in J}$ (with $J = \{0, 1, \dots, N-1\}$ or $J = \mathbb{N}$) be a computably enumerable sequence of pairs in $\mathbb{N}_{\ge 1} \times \{0,1\}^*$ satisfying $\sum_{j \in J} 2^{-d_j} \le 1$. Then there exists a prefix-free machine $M_{\mathrm{KC}}$ whose domain is a prefix-free set $\{q_j : j \in J\}$ with $|q_j| = d_j$ and $M_{\mathrm{KC}}(q_j) = z_j$ for every $j \in J$.*

*Proof.* We allocate strings $q_j$ online while maintaining a finite set $\mathcal{F} \subseteq \{0,1\}^*$ of available prefixes ("free subtrees"), initialized to $\mathcal{F}_0 := \{\lambda\}$. We maintain two invariants after processing $j$ requests:
1. $\{q_0, \dots, q_{j-1}\} \cup \mathcal{F}_j$ is prefix-free and $\sum_{u \in \mathcal{F}_j} 2^{-|u|} = 1 - \sum_{i=0}^{j-1} 2^{-d_i}$;
2. the lengths $\{|u| : u \in \mathcal{F}_j\}$ are pairwise distinct.

Both hold at $j = 0$. At step $j$, since $\sum_{i=0}^j 2^{-d_i} \le 1$, Invariant 1 gives $\sum_{u \in \mathcal{F}_j} 2^{-|u|} \ge 2^{-d_j}$. If every $u \in \mathcal{F}_j$ had $|u| > d_j$, then by Invariant 2 and finiteness of $\mathcal{F}_j$,
$$\sum_{u \in \mathcal{F}_j} 2^{-|u|} < \sum_{k = d_j + 1}^{\infty} 2^{-k} = 2^{-d_j},$$
a contradiction. Thus $\{u \in \mathcal{F}_j : |u| \le d_j\}$ is nonempty. Let $u^*$ be its unique element of maximal length $|u^*| \le d_j$. Set
$$q_j := u^* 0^{d_j - |u^*|}, \qquad \mathcal{F}_{j+1} := (\mathcal{F}_j \setminus \{u^*\}) \cup \{\, u^* 0^t 1 : 0 \le t < d_j - |u^*| \,\}.$$
The strings $q_j$ and $u^* 0^t 1$ ($0 \le t < d_j - |u^*|$) are pairwise incomparable, extend $u^*$, and satisfy $2^{-d_j} + \sum_{t=0}^{d_j - |u^*| - 1} 2^{-(|u^*|+t+1)} = 2^{-|u^*|}$, preserving Invariant 1. The newly added strings have lengths $|u^*|+1, |u^*|+2, \dots, d_j$, which are pairwise distinct and disjoint from the lengths in $\mathcal{F}_j \setminus \{u^*\}$ by maximality of $|u^*| \le d_j$, preserving Invariant 2. Defining $M_{\mathrm{KC}}(q)$ to simulate the allocator until $q = q_j$ for some $j$ and then output $z_j$ yields the desired prefix-free machine. $\square$

### 2.2. Machine Architecture and Weight Function

Fix a standard universal prefix-free machine $V : \{0,1\}^* \rightharpoonup \{0,1\}^*$ (so for every prefix-free machine $M$ there is a prefix string $\pi_M$ with $V(\pi_M p) = M(p)$ for all $p$). Note that $\mathrm{dom}(V)$ is prefix-free, so $\sum_{p \in \mathrm{dom}(V)} 2^{-|p|} \le 1$ by Kraft's inequality.

Given a c.e. Kraft–Chaitin request set $\mathcal{R}_{\mathrm{KC}}$ containing only requests of the form $(|z| - 2, z)$ with $|z| \ge 6$ and total weight $\sum_{(d,z) \in \mathcal{R}_{\mathrm{KC}}} 2^{-d} \le 1$, let $M_{\mathrm{KC}}$ be the prefix-free machine given by Lemma 2.1, and define $U : \{0,1\}^* \rightharpoonup \{0,1\}^*$ by
$$U(0^5 p) := V(p), \qquad U(1 q) := M_{\mathrm{KC}}(q),$$
and $U(w) \uparrow$ for all $w$ beginning with neither $0^5$ nor $1$.

**Lemma 2.2 (Architecture Properties).** *For any such request set $\mathcal{R}_{\mathrm{KC}}$:*
1. *$U$ is a universal prefix-free Turing machine.*
2. *Every string $z \in \{0,1\}^{\le 5}$ belongs to $R_{K_U}$.*
3. *For $z \in \{0,1\}^{\ge 6}$, we have $z \notin R_{K_U}$ if and only if either there exists $p \in \mathrm{dom}(V)$ with $V(p) = z$ and $|p| \le |z| - 6$, or $(|z|-2, z) \in \mathcal{R}_{\mathrm{KC}}$.*
4. *Define the weight function $w(z) := 2^{-(|z|-1)}$ for $|z| \ge 6$, and $w(E) := \sum_{z \in E} w(z)$ for $E \subseteq \{0,1\}^{\ge 6}$. Then:*
   - *the set $S_V := \{z \in \{0,1\}^{\ge 6} : \exists p \in \mathrm{dom}(V),\ V(p) = z \text{ and } |p| \le |z|-6\}$ satisfies $w(S_V) \le \frac{1}{32}$;*
   - *if each $z$ appears at most once in $\mathcal{R}_{\mathrm{KC}}$ as $(|z|-2, z)$ and $S_{\mathrm{KC}} := \{z : (|z|-2, z) \in \mathcal{R}_{\mathrm{KC}}\}$, then the Kraft–Chaitin weight of $\mathcal{R}_{\mathrm{KC}}$ is $\sum_{(d,z) \in \mathcal{R}_{\mathrm{KC}}} 2^{-d} = 2 \cdot w(S_{\mathrm{KC}})$.*

*Proof.*
(1) The sets $0^5\{0,1\}^*$ and $1\{0,1\}^*$ are prefix-disjoint, and both $V$ and $M_{\mathrm{KC}}$ are prefix-free, so $U$ is prefix-free. For every prefix-free machine $M$, $U(0^5 \pi_M p) = V(\pi_M p) = M(p)$ for all $p$, so $U$ is universal. (Moreover, $p \mapsto 0^5 p$ gives a length-increasing, polynomial-time invertible many-one reduction from $\mathrm{dom}(V)$ to $\mathrm{dom}(U)$.)
(2) Every $0^5 p \in \mathrm{dom}(U)$ has length $5 + |p| \ge 5 \ge |z|$ for $|z| \le 5$, and $M_{\mathrm{KC}}$ outputs only strings of length $\ge 6$; hence $K_U(z) \ge |z|$ for all $|z| \le 5$.
(3) For $|z| \ge 6$, $K_U(z) < |z|$ holds iff either some $0^5 p$ with $5 + |p| \le |z| - 1$ satisfies $V(p) = z$, or some $1 q$ with $1 + |q| \le |z| - 1$ satisfies $M_{\mathrm{KC}}(q) = z$. Since every request in $\mathcal{R}_{\mathrm{KC}}$ has length $d = |z| - 2$, giving $|1q| = |z| - 1 < |z|$, this holds iff $z \in S_V \cup S_{\mathrm{KC}}$.
(4) For each $z \in S_V$, select one witness $p_z \in \mathrm{dom}(V)$ with $V(p_z) = z$ and $|p_z| \le |z| - 6$. Since $V$ is a partial function, the map $z \mapsto p_z$ is injective, so
$$w(S_V) = \sum_{z \in S_V} 2^{-(|z|-1)} \le \sum_{z \in S_V} 2^{-(|p_z|+5)} \le \frac{1}{32} \sum_{p \in \mathrm{dom}(V)} 2^{-|p|} \le \frac{1}{32}.$$
Finally, each $(|z|-2, z) \in \mathcal{R}_{\mathrm{KC}}$ contributes $2^{-(|z|-2)} = 2 \cdot 2^{-(|z|-1)} = 2 w(z)$. $\square$

### 2.3. Effective Enumerations

Fix a computable bijection $\langle \cdot, \cdot \rangle : \mathbb{N}_{\ge 1} \times \mathbb{N}_{\ge 1} \to \mathbb{N}_{\ge 1}$, and let $x^{(1)}, x^{(2)}, \dots$ be the length-lexicographic enumeration of $\{0,1\}^*$, writing $\mathrm{idx}(x^{(k)}) = k$.

Let $(\varphi_i)_{i \ge 1}$ be an effective enumeration of all partial computable functions $\{0,1\}^* \rightharpoonup \{0,1\}$ (identifying a decidable language $L \subseteq \{0,1\}^*$ with its total characteristic function).

Recall that a language $A$ lies in $\mathrm{P}_{\mathrm{tt}}^R$ if and only if there are deterministic polynomial-time computable functions $q$ and $r$ such that for every $x \in \{0,1\}^*$, $q(x)$ outputs a list of query strings $(q_1, \dots, q_m)$ and $x \in A \iff r(x, R(q_1), \dots, R(q_m)) = 1$ (equivalently, a polynomial-time machine outputs $(q_1, \dots, q_m)$ and a Boolean circuit $C$ evaluated on $(R(q_1), \dots, R(q_m))$). Let $(\gamma_e)_{e \ge 1} = ((q_e, r_e))_{e \ge 1}$ be an effective enumeration of clocked pairs of deterministic Turing machines with clock $p_e(n) := n^e + e$ such that every polynomial-time pair $(q, r)$ appears for some $e$ with $p_e(n)$ exceeding its running time on all inputs of length $n \ge 0$:
- On input $x \in \{0,1\}^n$, $q_e(x)$ runs for at most $p_e(n)$ steps to produce a tuple $(q_1, \dots, q_m)$ of query strings (defaulting to the empty tuple if the clock expires or the output is malformed); thus $m \le p_e(n)$ and $|q_j| \le p_e(n)$ for all $j$. Write $Q_e(x) := \{q_1, \dots, q_m\}$ for the set of distinct queries.
- For any answer tuple $\vec{a} \in \{0,1\}^m$, $r_e(x, \vec{a})$ runs for at most $p_e(n)$ steps and returns a bit in $\{0,1\}$ (defaulting to $0$ if the clock expires).

For any oracle $R \subseteq \{0,1\}^*$, write $\gamma_e^R(x) := r_e(x, R(q_1), \dots, R(q_m)) \in \{0,1\}$.

---

## 3. The Asymmetric Responder Game

Fix a finite set $Y \subseteq \{0,1\}^{\ge 6}$ of playable query strings (with positive weights $w(q) = 2^{-(|q|-1)}$ for $q \in Y$) and a Boolean evaluation function $\mathrm{eval} : 2^Y \to \{0,1\}$. (Here $D \subseteq Y$ denotes the subset of $Y$ that has been compressed, i.e., removed from $R_{K_U}$.)

For $b \in \{0,1\}$, $D \subseteq Y$, and nonnegative real budgets $r_b, r_{1-b} \ge 0$, we define three mutually recursive predicates by backward induction on $|Y \setminus D|$:
- **$O_{1-b}(D, r_b, r_{1-b})$** (Player $b$, the *Responder*, wins when it is Opponent $(1-b)$'s turn either to stop immediately or to compress a nonempty subset):
  $$O_{1-b}(D, r_b, r_{1-b}) \;:\Longleftrightarrow\; \big(\mathrm{eval}(D) = b\big) \;\land\; \forall E \subseteq Y \setminus D,\ \Big(E \neq \emptyset \land w(E) \le r_{1-b} \implies R_b(D \cup E,\ r_b,\ r_{1-b} - w(E))\Big).$$
- **$R_b(D, r_b, r_{1-b})$** (Responder $b$ wins on $b$'s turn from board $D$):
  $$R_b(D, r_b, r_{1-b}) \;:\Longleftrightarrow\; \exists F \subseteq Y \setminus D,\ \Big(w(F) \le r_b \land O_{1-b}(D \cup F,\ r_b - w(F),\ r_{1-b})\Big).$$
- **$W_b(D, r_b, r_{1-b})$** (Responder $b$ wins against *any* initial move $E$, possibly empty, of Opponent $(1-b)$):
  $$W_b(D, r_b, r_{1-b}) \;:\Longleftrightarrow\; \forall E \subseteq Y \setminus D,\ \Big(w(E) \le r_{1-b} \implies R_b(D \cup E,\ r_b,\ r_{1-b} - w(E))\Big).$$

Observe that this recursion is well-founded: $R_b(D, \cdot, \cdot)$ calls $O_{1-b}(D \cup F, \cdot, \cdot)$ with $|Y \setminus (D \cup F)| \le |Y \setminus D|$, and $O_{1-b}(D', \cdot, \cdot)$ only calls $R_b(D' \cup E, \cdot, \cdot)$ for *nonempty* $E \subseteq Y \setminus D'$, strictly decreasing $|Y \setminus D'|$.

**Lemma 3.1 (Budget Monotonicity and Subadditivity).** *For every $b \in \{0,1\}$, every $D \subseteq Y$, and all $r_b, r'_b, r_{1-b}, r'_{1-b} \ge 0$:*
1. *(Monotonicity)* *If $r_b \le r'_b$ and $r_{1-b} \ge r'_{1-b}$, then each of $O_{1-b}$, $R_b$, and $W_b$ at $(D, r_b, r_{1-b})$ implies the corresponding predicate at $(D, r'_b, r'_{1-b})$.*
2. *(Subadditivity of $\neg R_b$)* *If $\neg R_b(D, r_b, r_{1-b})$ and $F \subseteq Y \setminus D$ satisfies $w(F) \le r_b$, then $\neg R_b(D \cup F,\ r_b - w(F),\ r_{1-b})$.*

*Proof.*
(1) Simultaneous backward induction on $|Y \setminus D|$: increasing $r_b$ enlarges the existential range $\{F : w(F) \le r_b\}$ in $R_b$, while decreasing $r_{1-b}$ shrinks the universal range $\{E : w(E) \le r_{1-b}\}$ in $O_{1-b}$ and $W_b$.
(2) Suppose to the contrary that $F' \subseteq Y \setminus (D \cup F)$ with $w(F') \le r_b - w(F)$ witnesses $R_b(D \cup F, r_b - w(F), r_{1-b})$, so $O_{1-b}(D \cup F \cup F', r_b - w(F) - w(F'), r_{1-b})$ holds. Since $F \cap F' = \emptyset$, the union $F \cup F' \subseteq Y \setminus D$ satisfies $w(F \cup F') = w(F) + w(F') \le r_b$ and witnesses $R_b(D, r_b, r_{1-b})$, a contradiction. $\square$

**Lemma 3.2 (Exact Determinacy: Exclusivity and Completeness).** *For every $D \subseteq Y$ and all $r_1, r_0 \ge 0$:*
$$W_1(D, r_1, r_0) \;\Longleftrightarrow\; \neg W_0(D, r_0, r_1).$$

*Proof.* We prove both directions by backward induction on $|Y \setminus D|$.

*Exclusivity ($\neg(W_1(D, r_1, r_0) \land W_0(D, r_0, r_1))$).* We first show by backward induction on $|Y \setminus D|$ that neither $(O_0(D, r_1, r_0) \land R_0(D, r_0, r_1))$ nor $(O_1(D, r_0, r_1) \land R_1(D, r_1, r_0))$ can hold. Assume $O_0(D, r_1, r_0)$ and $R_0(D, r_0, r_1)$ both hold. By $O_0$, $\mathrm{eval}(D) = 1$. By $R_0$, there is $E \subseteq Y \setminus D$ with $w(E) \le r_0$ such that $O_1(D \cup E, r_0 - w(E), r_1)$ holds, whence $\mathrm{eval}(D \cup E) = 0 \neq \mathrm{eval}(D)$. Thus $E \neq \emptyset$. Applying $O_0(D, r_1, r_0)$ to this nonempty $E$ gives $R_1(D \cup E, r_1, r_0 - w(E))$. Hence both $O_1$ and $R_1$ hold at $D \cup E$, where $|Y \setminus (D \cup E)| < |Y \setminus D|$, contradicting the induction hypothesis. The symmetric case ($O_1 \land R_1$) is identical.

Now suppose both $W_1(D, r_1, r_0)$ and $W_0(D, r_0, r_1)$ hold. Taking $E = \emptyset$ in $W_1$ gives $R_1(D, r_1, r_0)$, so there is $F \subseteq Y \setminus D$ with $w(F) \le r_1$ such that $O_0(D \cup F, r_1 - w(F), r_0)$ holds. Applying $W_0(D, r_0, r_1)$ to this same $F$ gives $R_0(D \cup F, r_0, r_1 - w(F))$, contradicting the claim above.

*Completeness ($\neg W_1(D, r_1, r_0) \implies W_0(D, r_0, r_1)$).* We first establish the auxiliary claim
$$(\dagger)\qquad \forall D \subseteq Y,\ \forall r_1, r_0 \ge 0,\quad \neg R_1(D, r_1, r_0) \implies R_0(D, r_0, r_1)$$
by backward induction on $|Y \setminus D|$. Assume $(\dagger)$ holds for all strict supersets of $D$, and suppose $\neg R_1(D, r_1, r_0)$. Consider the family
$$\mathcal{E} := \{\, E \subseteq Y \setminus D : w(E) \le r_0 \text{ and } \neg R_1(D \cup E,\ r_1,\ r_0 - w(E)) \,\}.$$
Since $\emptyset \in \mathcal{E}$ and $Y$ is finite, $\mathcal{E}$ has an element $E^*$ of maximal cardinality $|E^*|$. Set $D' := D \cup E^*$ and $r'_0 := r_0 - w(E^*) \ge 0$; note $\neg R_1(D', r_1, r'_0)$. We verify $O_1(D', r'_0, r_1)$:
1. Taking $F = \emptyset$ in $\neg R_1(D', r_1, r'_0)$ gives $\neg O_0(D', r_1, r'_0)$. Thus either $\mathrm{eval}(D') = 0$, or there is a nonempty $E' \subseteq Y \setminus D'$ with $w(E') \le r'_0$ and $\neg R_1(D' \cup E', r_1, r'_0 - w(E'))$. The latter would put $E^* \cup E' \in \mathcal{E}$ with $|E^* \cup E'| > |E^*|$, contradicting maximality of $E^*$. Therefore $\mathrm{eval}(D') = 0$.
2. Let $F \subseteq Y \setminus D'$ be nonempty with $w(F) \le r_1$. By Lemma 3.1(2) applied to $\neg R_1(D', r_1, r'_0)$, we have $\neg R_1(D' \cup F, r_1 - w(F), r'_0)$. Since $|Y \setminus (D' \cup F)| < |Y \setminus D'| \le |Y \setminus D|$, the induction hypothesis $(\dagger)$ yields $R_0(D' \cup F, r'_0, r_1 - w(F))$.

Thus $O_1(D', r'_0, r_1)$ holds, so $E^*$ witnesses $R_0(D, r_0, r_1)$, proving $(\dagger)$.

Finally, suppose $\neg W_1(D, r_1, r_0)$. Then there exists $E \subseteq Y \setminus D$ with $w(E) \le r_0$ such that $\neg R_1(D \cup E, r_1, r_0 - w(E))$. Let $F \subseteq Y \setminus D$ be any subset with $w(F) \le r_1$, and set $F' := F \setminus E \subseteq Y \setminus (D \cup E)$. Since $w(F') \le w(F) \le r_1$, Lemma 3.1(2) implies $\neg R_1(D \cup E \cup F', r_1 - w(F'), r_0 - w(E))$, whence $(\dagger)$ gives
$$R_0(D \cup E \cup F',\ r_0 - w(E),\ r_1 - w(F')).$$
Let $E'' \subseteq Y \setminus (D \cup E \cup F')$ with $w(E'') \le r_0 - w(E)$ witness this, so
$$O_1(D \cup E \cup F' \cup E'',\ r_0 - w(E) - w(E''),\ r_1 - w(F'))$$
holds. Set $\widetilde{E} := (E \setminus F) \cup E'' \subseteq Y \setminus (D \cup F)$. Then $(D \cup F) \cup \widetilde{E} = D \cup E \cup F' \cup E''$, $w(\widetilde{E}) = w(E \setminus F) + w(E'') \le w(E) + (r_0 - w(E)) = r_0$, $r_0 - w(\widetilde{E}) \ge r_0 - w(E) - w(E'')$, and $r_1 - w(F) \le r_1 - w(F')$. By Lemma 3.1(1), $O_1((D \cup F) \cup \widetilde{E}, r_0 - w(\widetilde{E}), r_1 - w(F))$ holds, so $\widetilde{E}$ witnesses $R_0(D \cup F, r_0, r_1 - w(F))$. Since $F$ was arbitrary, $W_0(D, r_0, r_1)$ holds. $\square$

### 3.1. Instantiation for a Query Instance and the Pullback Lemma

Given an index $e \ge 1$, input $x \in \{0,1\}^*$, a finite set $S \subseteq \{0,1\}^{\ge 6}$ (currently compressed strings), and a finite set $P \subseteq \{0,1\}^{\ge 6}$ (higher-priority protected strings), define the active query set
$$Y(e, x, S, P) := \{\, q \in Q_e(x) : |q| \ge 6,\ q \notin S,\ q \notin P \,\}.$$
For any $D \subseteq Y(e, x, S, P)$, let $\vec{a}_{S, D}$ be the answer vector for $(q_1, \dots, q_m) = q_e(x)$ given by $a_j = 0$ if $q_j \in S \cup D$ and $a_j = 1$ otherwise, and define $\mathrm{eval}_{e, x, S, P}(D) := r_e(x, \vec{a}_{S, D})$. Write $W_b(e, x, S, P; B_b, B_{1-b})$ for $W_b(\emptyset, B_b, B_{1-b})$ in this game (and similarly $R_b, O_{1-b}$).

**Lemma 3.3 (Pullback Lemma).** *Let $S \subseteq S' \subseteq \{0,1\}^{\ge 6}$ be finite sets such that $S' \cap P = S \cap P$, and let $\Delta := w(S' \setminus S)$. Then for every $e, x$, every $b \in \{0,1\}$, and all $B_b, B_{1-b} \ge 0$:*
$$W_b(e, x, S', P;\ B_b,\ B_{1-b}) \implies W_b(e, x, S, P;\ B_b + \Delta,\ B_{1-b}).$$

*Proof.* Let $Y := Y(e, x, S, P)$ and $Y' := Y(e, x, S', P)$. Since $S \subseteq S'$ and $S' \cap P = S \cap P$, we have $Y' = Y \setminus E_0$ where $E_0 := Y \cap (S' \setminus S)$ satisfies $w(E_0) \le w(S' \setminus S) = \Delta$. Moreover, for every $D' \subseteq Y'$, the sets $S' \cup D'$ and $S \cup E_0 \cup D'$ have the same intersection with $Q_e(x)$ (as any $q \in (S' \setminus S) \cap Q_e(x)$ has $|q| \ge 6$ and $q \notin P$, hence lies in $E_0$), and $Y' \setminus D' = Y \setminus (E_0 \cup D')$. Thus the predicates $O_{1-b}$ and $R_b$ at $(D', r_b, r_{1-b})$ in the $S'$-game coincide identically with those at $(E_0 \cup D', r_b, r_{1-b})$ in the $S$-game.

Assume $W_b(e, x, S', P; B_b, B_{1-b})$. To verify $W_b(e, x, S, P; B_b + \Delta, B_{1-b})$, take any $E_1 \subseteq Y$ with $w(E_1) \le B_{1-b}$, and let $E'_1 := E_1 \setminus E_0 \subseteq Y'$. Since $w(E'_1) \le w(E_1) \le B_{1-b}$, the hypothesis yields $R_b(E'_1, B_b, B_{1-b} - w(E'_1))$ in the $S'$-game, so there exists $F'_1 \subseteq Y' \setminus E'_1$ with $w(F'_1) \le B_b$ such that $O_{1-b}(E'_1 \cup F'_1, B_b - w(F'_1), B_{1-b} - w(E'_1))$ holds in the $S'$-game, and therefore
$$O_{1-b}(E_0 \cup E'_1 \cup F'_1,\ B_b - w(F'_1),\ B_{1-b} - w(E'_1))$$
holds in the $S$-game. Define $F_1 := (E_0 \setminus E_1) \cup F'_1 \subseteq Y \setminus E_1$. Then $E_1 \cup F_1 = E_0 \cup E'_1 \cup F'_1$, $w(F_1) = w(E_0 \setminus E_1) + w(F'_1) \le \Delta + w(F'_1) \le B_b + \Delta$, $(B_b + \Delta) - w(F_1) \ge B_b - w(F'_1)$, and $B_{1-b} - w(E_1) \le B_{1-b} - w(E'_1)$. By Lemma 3.1(1), $O_{1-b}(E_1 \cup F_1, (B_b + \Delta) - w(F_1), B_{1-b} - w(E_1))$ holds in the $S$-game, witnessing $R_b(E_1, B_b + \Delta, B_{1-b} - w(E_1))$. As $E_1$ was arbitrary, $W_b(e, x, S, P; B_b + \Delta, B_{1-b})$ holds. $\square$

**Lemma 3.4 (Deterministic Space Complexity of the Game).** *Fix $e \ge 1$, finite sets $S, P \subseteq \{0,1\}^{\ge 6}$, and an integer $k_0 \ge 1$ (so $\varepsilon = 2^{-k_0}$). Then the language*
$$L_{e, S, P, k_0} := \{\, x \in \{0,1\}^* : W_1(e, x, S, P;\ 2^{-k_0},\ 2^{-k_0}) \,\}$$
*belongs to $\mathrm{PSPACE}$.*

*Proof.* On input $x \in \{0,1\}^n$, compute $q_e(x) = (q_1, \dots, q_m)$ in deterministic time $p_e(n) = n^e + e$ (so $m \le p_e(n)$ and $|q_j| \le p_e(n)$) and extract the active list $Y = (y_1, \dots, y_\ell) = Y(e, x, S, P)$ ($\ell \le p_e(n)$) using the hardwired finite tables $S$ and $P$. Set
$$M := \max\big(\{k_0\} \cup \{|y_j| - 1 : 1 \le j \le \ell\}\big) \le k_0 + p_e(n) = O(n^e).$$
Scale all weights and budgets by $2^M$: each scaled weight $\widehat{w}(y_j) := 2^{M - (|y_j|-1)}$ and the scaled budget $\widehat{B} := 2^{M - k_0}$ are exact integers in $[1, 2^M]$, representable in $M + 1 = O(n^e)$ bits. Evaluate $W_1(\emptyset, \widehat{B}, \widehat{B})$ by direct recursive depth-first evaluation of the definitions of $W_1$, $R_1$, and $O_0$:
- Every call from $O_0$ to $R_1$ adds a nonempty subset $E \subseteq Y \setminus D$, strictly increasing $|D|$ by at least $1$. Since $|D| \le \ell$, the recursion stack depth is at most $2\ell + 2 \le 2 p_e(n) + 2$.
- Each stack frame stores the current subset $D$ ($\ell$ bits), the two scaled budgets $(r_1, r_0)$ ($2(M+1)$ bits), and the current loop subset $E$ or $F$ ($\ell$ bits), totaling $O(\ell + M) = O(n^e)$ bits.
- Evaluating $\mathrm{eval}(D) = r_e(x, \vec{a}_{S,D})$ takes $O(p_e(n))$ reusable workspace.

Hence the total deterministic space is $O(\ell(\ell + M) + p_e(n)) = O(n^{2e}) = \mathrm{poly}(n)$, so $L_{e, S, P, k_0} \in \mathrm{PSPACE}$. $\square$

---

## 4. Priority Construction of $U$ and Proof of Theorem 1

We construct the c.e. Kraft–Chaitin request set $\mathcal{R}_{\mathrm{KC}}$ (and hence the prefix-free universal machine $U$ via Lemma 2.2) in stages $s = 0, 1, 2, \dots$ to satisfy, for every $r = \langle e, i \rangle \ge 1$, the requirement
$$R_r = R_{e, i}:\qquad \big(\varphi_i \text{ is total and } \gamma_e^{R_{K_U}} = \varphi_i\big) \implies \varphi_i \in \mathrm{PSPACE}.$$

### 4.1. Stage Construction

We maintain a growing finite set $S \subseteq \{0,1\}^{\ge 6}$ of compressed strings, the c.e. request set $\mathcal{R}_{\mathrm{KC}}$, and for each $r \ge 1$:
- an injury counter $i_r \in \mathbb{N}$ (determining budget $\varepsilon_r := 2^{-r - i_r - 4}$),
- a protected set $X_r \subseteq \{0,1\}^{\ge 6}$,
- either no active game ($G_r = \mathrm{None}$, with $X_r = \emptyset$) or an active game $G_r = (x_r, Y_r, b^*_r, D_r, r_{\mathrm{us}}, r_{\mathrm{opp}})$ together with the snapshot $S_{\mathrm{start}}$ and $P_{<r}$ at the moment $G_r$ started (with $X_r = Y_r$).

**Stage $0$.** Set $S_0 := \emptyset$, $\mathcal{R}_{\mathrm{KC}, 0} := \emptyset$, and for all $r \ge 1$ set $i_r := 0$, $G_r := \mathrm{None}$, $X_r := \emptyset$.

**Stage $s \ge 1$.**
1. **Simulate $V$.** Simulate $V(p)$ for $s$ steps on all binary strings $p$ of length $\le s$. Let
   $$N_s := \{\, z \in \{0,1\}^{\ge 6} \setminus S_{s-1} : \exists p \in \{0,1\}^{\le \min(s, |z|-6)},\ V_s(p)\downarrow = z \,\},$$
   and set $S \leftarrow S_{s-1} \cup N_s$ (denote this intermediate set by $S_s^{\mathrm{pre}}$).
2. **Process requirements $r = 1, 2, \dots, s$ in increasing order.** For the current $r = \langle e, i \rangle$, let $\varepsilon_r := 2^{-r - i_r - 4}$ and $P_{<r} := \bigcup_{r' = 1}^{r-1} X_{r'}$.
   - **Branch 1 ($G_r \neq \mathrm{None}$).** Let $E := N_s \cap Y_r$.
     - *1a ($E = \emptyset$):* Do nothing and continue to $r + 1$.
     - *1b ($E \neq \emptyset$ and $w(E) > r_{\mathrm{opp}}$; $V$ cheated):* Destroy $G_r$ (set $G_r := \mathrm{None}$ and $X_r := \emptyset$, leaving $i_r$ **unchanged**). **Injure** all $r''$ with $r < r'' \le s$ (for each such $r''$, set $G_{r''} := \mathrm{None}$, $X_{r''} := \emptyset$, and increment $i_{r''} \leftarrow i_{r''} + 1$). Say *$R_r$ acts at stage $s$*, set $S_s := S$, and proceed immediately to stage $s + 1$.
     - *1c ($E \neq \emptyset$ and $w(E) \le r_{\mathrm{opp}}$; legal $V$-move):* Find the lexicographically least $F \subseteq Y_r \setminus (D_r \cup E)$ with $w(F) \le r_{\mathrm{us}}$ such that
       $$O_{1-b^*_r}(D_r \cup E \cup F,\ r_{\mathrm{us}} - w(F),\ r_{\mathrm{opp}} - w(E))$$
       holds in $G_r$'s game. For every $q \in F$, add $q$ to $S$ and enumerate $(|q|-2, q)$ into $\mathcal{R}_{\mathrm{KC}}$. Update $D_r \leftarrow D_r \cup E \cup F$, $r_{\mathrm{us}} \leftarrow r_{\mathrm{us}} - w(F)$, and $r_{\mathrm{opp}} \leftarrow r_{\mathrm{opp}} - w(E)$. Injure all $r''$ with $r < r'' \le s$, say *$R_r$ acts at stage $s$*, set $S_s := S$, and proceed immediately to stage $s + 1$.
   - **Branch 2 ($G_r = \mathrm{None}$).** Search in order $k = 1, 2, \dots, s$ for the least $k$ (with $x = x^{(k)}$) such that $\varphi_i(x)$ halts within $s$ steps with output $b \in \{0,1\}$ and
     $$W_{1-b}(e, x, S, P_{<r};\ \varepsilon_r,\ \varepsilon_r/2)$$
     holds.
     - *2a (no such $k \le s$):* Do nothing and continue to $r + 1$.
     - *2b (least such $k \le s$ found):* Set $x_r := x^{(k)}$, $b^*_r := 1 - b$, and $Y_r := Y(e, x_r, S, P_{<r})$. Find the lexicographically least $F_0 \subseteq Y_r$ with $w(F_0) \le \varepsilon_r$ such that $O_{1-b^*_r}(F_0,\ \varepsilon_r - w(F_0),\ \varepsilon_r / 2)$ holds in the game on $(e, x_r, S, P_{<r})$. For every $q \in F_0$, add $q$ to $S$ and enumerate $(|q|-2, q)$ into $\mathcal{R}_{\mathrm{KC}}$. Set $X_r := Y_r$ and install active game $G_r := (x_r, Y_r, b^*_r, F_0, \varepsilon_r - w(F_0), \varepsilon_r / 2)$. Injure all $r''$ with $r < r'' \le s$, say *$R_r$ acts at stage $s$*, set $S_s := S$, and proceed immediately to stage $s + 1$.
3. If no requirement acted at stage $s$, set $S_s := S$ and proceed to stage $s + 1$.

Note that every step at stage $s$ evaluates only finite games over finite query sets $Y_r$, so the construction is effective and $\mathcal{R}_{\mathrm{KC}}$ is computably enumerable.

### 4.2. Verification

Let $S := \bigcup_{s \ge 0} S_s$. We verify well-definedness, Kraft–Chaitin budget soundness, finite injury, and requirement satisfaction.

**Lemma 4.1 (Game Invariant and Disjointness).** *Throughout the construction:*
1. *(Well-definedness & Invariant)* *Whenever $G_r$ is active at the end of any stage $s$, (i) $D_r = S_s \cap Y_r$, (ii) $S_s \cap P_{<r} = S_{\mathrm{start}} \cap P_{<r}$, and (iii) $O_{1-b^*_r}(D_r, r_{\mathrm{us}}, r_{\mathrm{opp}})$ holds in $G_r$'s game. Consequently, the subsets $F_0$ in Branch 2b and $F$ in Branch 1c always exist, and no string is ever enumerated into $\mathcal{R}_{\mathrm{KC}}$ more than once.*
2. *(Disjointness of active sets)* *If $G_{r_1}$ and $G_{r_2}$ ($r_1 < r_2$) are simultaneously active at any point, then $Y_{r_1} \cap Y_{r_2} = \emptyset$.*
3. *(Disjointness of cheated $V$-sets)* *For each game $G$ that terminates in Branch 1b ($V$ cheated), let $C(G)$ be the set of all strings in $Y_G$ that entered $N_s$ at stages $s$ while $G$ was active (including the cheating stage). Then the sets $C(G)$ over all distinct cheated games $G$ are pairwise disjoint subsets of $S_V$, and each satisfies $w(C(G)) > \varepsilon_G / 2$.*

*Proof.*
(2) Whenever $G_{r_1}$ starts in Branch 2b, $R_{r_1}$ acts and destroys all active games $G_{r_2}$ with $r_1 < r_2 \le s$ (and no $r_2 > s$ has ever been visited yet, so $G_{r_2} = \mathrm{None}$ for all $r_2 > r_1$). Hence if $G_{r_1}$ and $G_{r_2}$ are simultaneously active, $G_{r_2}$ must have started strictly after $G_{r_1}$, at which time $Y_{r_1} = X_{r_1} \subseteq P_{<r_2}$, so $Y_{r_2} = Y(e_2, x_{r_2}, S, P_{<r_2})$ is disjoint from $Y_{r_1}$.

(1) By induction on stage $s$. At the stage $s_{\mathrm{start}}$ when $G_r$ is installed in Branch 2b, $W_{b^*_r}(\emptyset, \varepsilon_r, \varepsilon_r/2)$ holds; taking $E = \emptyset$ yields $R_{b^*_r}(\emptyset, \varepsilon_r, \varepsilon_r/2)$, so $F_0 \subseteq Y_r$ exists with $O_{1-b^*_r}(F_0, \varepsilon_r - w(F_0), \varepsilon_r/2)$. Since $Y_r$ is disjoint from $S_{\mathrm{start}}$ and $P_{<r}$, adding $F_0$ to $S$ yields $S_{s_{\mathrm{start}}} \cap Y_r = F_0 = D_r$, leaves $S \cap P_{<r}$ unchanged, and enumerates only strings not yet in $S$.

At any later stage $s > s_{\mathrm{start}}$ while $G_r$ survives: no $r' < r$ acts at stage $s$ (else $G_r$ would be destroyed, as $r \le s_{\mathrm{start}} < s$). In particular, for every $r' < r$ with active $G_{r'}$, we have $N_s \cap X_{r'} = \emptyset$ (else $R_{r'}$ would act in Branch 1b or 1c), so $N_s \cap P_{<r} = \emptyset$. Also no $r'' > r$ can compress any string in $Y_r \cup P_{<r}$ while $G_r$ is active, by (2) and exclusion of $P_{<r''} \supseteq X_r \cup P_{<r}$. When the loop reaches $r$, $E = N_s \cap Y_r$ is disjoint from $S_{s-1}$ and hence disjoint from $D_r = S_{s-1} \cap Y_r$. If $E = \emptyset$ (Branch 1a), nothing changes on $Y_r \cup P_{<r}$. If $E \neq \emptyset$ and $w(E) \le r_{\mathrm{opp}}$ (Branch 1c), then $O_{1-b^*_r}(D_r, r_{\mathrm{us}}, r_{\mathrm{opp}})$ gives $R_{b^*_r}(D_r \cup E, r_{\mathrm{us}}, r_{\mathrm{opp}} - w(E))$, so $F \subseteq Y_r \setminus (D_r \cup E)$ exists with $O_{1-b^*_r}(D_r \cup E \cup F, r_{\mathrm{us}} - w(F), r_{\mathrm{opp}} - w(E))$. Since $D_r \cup E = S_s^{\mathrm{pre}} \cap Y_r$, every $q \in F$ is outside $S_s^{\mathrm{pre}}$ (so never previously enumerated into $\mathcal{R}_{\mathrm{KC}}$), and updating $D_r \leftarrow D_r \cup E \cup F$ preserves (i)–(iii).

(3) Every $z \in C(G)$ belongs to $N_s \subseteq S_V$ for some stage $s$ while $G$ was active, and by definition of Branch 1b the total weight of $C(G)$ equals the cumulative $V$-spend in $G$, which strictly exceeds $\varepsilon_G / 2$. Suppose $z \in C(G) \cap C(G')$ for two cheated games $G \neq G'$. Since each string enters $N_s$ at most once (at a unique stage $s$, as $N_s \cap S_{s-1} = \emptyset$ and $N_s \subseteq S_s$), both $G$ and $G'$ must have been active at stage $s$, so $G$ and $G'$ belong to distinct requirements $r_1 < r_2$ and $z \in Y_{r_1} \cap Y_{r_2}$, contradicting (2). $\square$

**Lemma 4.2 (Kraft–Chaitin Budget Bound).** *The total weight of all strings compressed by our construction satisfies $w(S_{\mathrm{KC}}) < \frac{3}{16}$, so $\sum_{(d,z) \in \mathcal{R}_{\mathrm{KC}}} 2^{-d} = 2 w(S_{\mathrm{KC}}) < \frac{3}{8} < 1$. In particular, $U$ is a valid universal prefix-free machine, $\overline{R_{K_U}} = S$, and $w(S) < \frac{7}{32}$.*

*Proof.* Every string $q \in S_{\mathrm{KC}}$ is compressed during a unique game $G$ (installed for some requirement $r$ with injury count $i_r = k$ and budget $\varepsilon_G = 2^{-r-k-4}$), and our total spend $c_{\mathrm{us}}(G)$ during $G$ is at most $\varepsilon_G$. Partition all games $G$ ever started into two disjoint classes:
- **Cheated games** (destroyed in Branch 1b): By Lemma 4.1(3), the sets $C(G)$ are pairwise disjoint subsets of $S_V$, and each satisfies $c_{\mathrm{us}}(G) \le \varepsilon_G < 2 w(C(G))$. Using Lemma 2.2(4),
  $$\sum_{G\text{ cheated}} c_{\mathrm{us}}(G) \le 2 \sum_{G\text{ cheated}} w(C(G)) \le 2 w(S_V) \le 2 \cdot \frac{1}{32} = \frac{1}{16},$$
  with strict inequality $\sum_{G\text{ cheated}} c_{\mathrm{us}}(G) < \frac{1}{16}$ in all cases (if at least one cheated game occurs, the first inequality is strict because $c_{\mathrm{us}}(G) < 2 w(C(G))$ for each term; if no cheated game occurs, the sum is $0 < \frac{1}{16}$).
- **Non-cheated games** (either destroyed by a higher-priority injury or never destroyed): For each fixed pair $(r, k) \in \mathbb{N}_{\ge 1} \times \mathbb{N}$, at most **one** non-cheated game can ever be started by $R_r$ while $i_r = k$. Indeed, if $G$ is started by $R_r$ at stage $s_{\mathrm{start}} \ge r$ with $i_r = k$ and is not destroyed by $V$ cheating, then either $G$ survives forever (so $R_r$ starts no later game) or $G$ is destroyed at some stage $s > s_{\mathrm{start}} \ge r$ by some $r' < r$ acting, at which point $r' < r \le s$ so $i_r$ is immediately incremented from $k$ to $k+1$. Hence
  $$\sum_{G\text{ non-cheated}} c_{\mathrm{us}}(G) \le \sum_{r=1}^{\infty} \sum_{k=0}^{\infty} 2^{-r - k - 4} = 2^{-4} \cdot 1 \cdot 2 = \frac{1}{8}.$$

Summing the two classes gives $w(S_{\mathrm{KC}}) < \frac{1}{16} + \frac{1}{8} = \frac{3}{16}$, so $\sum_{(d,z) \in \mathcal{R}_{\mathrm{KC}}} 2^{-d} = 2 w(S_{\mathrm{KC}}) < \frac{3}{8} < 1$. By Lemmas 2.1 and 2.2, $U$ is a universal prefix-free machine, $\overline{R_{K_U}} = S_V \cup S_{\mathrm{KC}} = S$, and $w(S) \le w(S_V) + w(S_{\mathrm{KC}}) < \frac{1}{32} + \frac{3}{16} = \frac{7}{32}$. $\square$

**Lemma 4.3 (Finite Injury and Satisfaction of $R_r$).** *For every $r = \langle e, i \rangle \ge 1$, requirement $R_r$ acts at most finitely often and is satisfied.*

*Proof.* We induct on $r$. By the induction hypothesis, there is a stage $s_0 \ge r$ such that no requirement $r' < r$ acts at any stage $s > s_0$. Hence, from the end of stage $s_0$ onward (for all $s \ge s_0$):
- the injury counter $i_r$, the budget $\varepsilon_r = 2^{-r - i_r - 4}$, and the higher-priority protected set $P_{<r} = \bigcup_{r' < r} X_{r'}$ are permanently fixed;
- $S_s \cap P_{<r} = S_{s_0} \cap P_{<r} = S \cap P_{<r}$ (and $S_s^{\mathrm{pre}} \cap P_{<r} = S_{s_0} \cap P_{<r}$ for all $s > s_0$), since at every stage $s > s_0$ any string entering $N_s \cap X_{r'}$ for $r' < r$ would make $R_{r'}$ act, and no $r'' \ge r$ compresses strings in $P_{<r}$.

At stages $s > s_0$, $R_r$ is never injured, so any active game $G$ of $R_r$ can end only in Branch 1b ($V$ cheating), where $w(C(G)) > \varepsilon_r / 2$. By Lemma 4.1(3) and $w(S_V) \le \frac{1}{32}$, $R_r$ can suffer at most $\lfloor \frac{1}{16 \varepsilon_r} \rfloor$ cheated games after $s_0$. Within any single active game $G_r$, $R_r$ acts once when installed (Branch 2b) and at most $|Y_r|$ additional times in Branch 1c (since each legal $V$-move $E \subseteq Y_r \setminus D_r$ is nonempty and $Y_r$ is finite). Therefore $R_r$ acts only finitely many times in total. Let $s_1 \ge s_0$ be a stage such that no $r' \le r$ acts at any stage $s > s_1$.

There are two cases for the permanent state of $G_r$ at the end of every stage $s \ge s_1$:

**Case 1: $G_r = (x_r, Y_r, b^*_r, D_r, r_{\mathrm{us}}, r_{\mathrm{opp}})$ is permanently active at the end of every stage $s \ge s_1$.**
By Lemma 4.1(1), $D_r = S_s \cap Y_r$ for every $s \ge s_1$, so $D_r = S \cap Y_r = \overline{R_{K_U}} \cap Y_r$, and $S_{\mathrm{start}} \cap P_{<r} = S \cap P_{<r} = \overline{R_{K_U}} \cap P_{<r}$. Every $q \in Q_e(x_r)$ with $|q| \le 5$ lies in $R_{K_U}$ by Lemma 2.2(2), and every $q \in Q_e(x_r) \cap S_{\mathrm{start}}$ lies in $\overline{R_{K_U}}$. Therefore the oracle vector $\vec{a}_{S_{\mathrm{start}}, D_r}$ agrees with $R_{K_U}$ on all of $Q_e(x_r)$. Since $O_{1-b^*_r}(D_r, r_{\mathrm{us}}, r_{\mathrm{opp}})$ holds by Lemma 4.1(1), its first clause gives
$$\gamma_e^{R_{K_U}}(x_r) = \mathrm{eval}_{e, x_r, S_{\mathrm{start}}, P_{<r}}(D_r) = b^*_r = 1 - \varphi_i(x_r) \neq \varphi_i(x_r).$$
Thus $\gamma_e^{R_{K_U}} \neq \varphi_i$, and $R_r$ is satisfied.

**Case 2: $G_r = \mathrm{None}$ at the end of every stage $s \ge s_1$.**
Assume $\varphi_i$ is total (otherwise $R_r$ holds vacuously). By Lemma 4.2, $S = \bigcup_{s \ge 0} S_s$ has finite total weight $w(S) < \frac{7}{32} < \infty$. Since $S_0 \subseteq S_1 \subseteq \cdots$ is an increasing sequence of finite sets with union $S$, there exists a finite stage $s_3 \ge s_1$ such that
$$w(S \setminus S_{s_3}) \le \frac{\varepsilon_r}{2}.$$
Fix any string $x \in \{0,1\}^*$, and let $b := \varphi_i(x) \in \{0,1\}$, with halting time $t_0(x)$. Set $t := \max(s_3 + 1,\ t_0(x),\ \mathrm{idx}(x),\ r) > s_3$. At stage $t$:
- Because $t > s_3 \ge s_1 \ge s_0$, no $r' \le r$ acts at stage $t$, and $t - 1 \ge s_3$ ensures $S_{s_3} \subseteq S_{t-1} \subseteq S_{t-1} \cup N_t = S_t^{\mathrm{pre}} \subseteq S$; hence the inner loop reaches $r$ with $S = S_t^{\mathrm{pre}}$ (satisfying $S_{s_3} \subseteq S_t^{\mathrm{pre}} \subseteq S$ and $S_t^{\mathrm{pre}} \cap P_{<r} = S_{s_3} \cap P_{<r}$).
- Because $G_r = \mathrm{None}$, $\mathrm{idx}(x) \le t$, $\varphi_i(x)$ halts within $t$ steps with output $b$, and $R_r$ does not enter Branch 2b at stage $t$, we must have
  $$\neg W_{1-b}(e, x, S_t^{\mathrm{pre}}, P_{<r};\ \varepsilon_r,\ \varepsilon_r / 2).$$
- By Exact Determinacy (Lemma 3.2), this is equivalent to
  $$W_b(e, x, S_t^{\mathrm{pre}}, P_{<r};\ \varepsilon_r / 2,\ \varepsilon_r).$$
- Since $\Delta_t := w(S_t^{\mathrm{pre}} \setminus S_{s_3}) \le w(S \setminus S_{s_3}) \le \varepsilon_r / 2$, the Pullback Lemma (Lemma 3.3) and Budget Monotonicity (Lemma 3.1(1)) yield
  $$W_b(e, x, S_{s_3}, P_{<r};\ \varepsilon_r / 2 + \Delta_t,\ \varepsilon_r) \implies W_b(e, x, S_{s_3}, P_{<r};\ \varepsilon_r,\ \varepsilon_r).$$
- By Exclusivity in Lemma 3.2, $W_1(e, x, S_{s_3}, P_{<r}; \varepsilon_r, \varepsilon_r)$ and $W_0(e, x, S_{s_3}, P_{<r}; \varepsilon_r, \varepsilon_r)$ cannot both hold. Hence
  $$\varphi_i(x) = 1 \;\Longleftrightarrow\; W_1(e, x, S_{s_3}, P_{<r};\ \varepsilon_r,\ \varepsilon_r).$$

Since $e$, $S_{s_3}$, $P_{<r}$, and $k_0 := r + i_r + 4$ are fixed finite objects independent of $x$, Lemma 3.4 gives $\varphi_i \in \mathrm{PSPACE}$, so $R_r$ is satisfied. $\square$

*Proof of Theorem 1.* Take $U$ from the construction above. By Lemma 4.2, $U$ is a universal prefix-free Turing machine. Let $A \in \Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}}$. Choose $i \ge 1$ with $\varphi_i = \chi_A$ (total) and $e \ge 1$ with $\gamma_e^{R_{K_U}} = \chi_A$. By Lemma 4.3 applied to $r = \langle e, i \rangle$, requirement $R_{e,i}$ is satisfied, so $A \in \mathrm{PSPACE} \subseteq \mathrm{EXPSPACE}$. $\square$

---

## 5. Proof of Theorem 2 (Simultaneous $\mathrm{NP}^{R_{K_U}}$ and $\mathrm{PH}^{R_{K_U}}$ Bound)

*Proof of Theorem 2.* Let $(\alpha_e)_{e \ge 1}$ be an effective enumeration of all clocked alternating polynomial-time oracle Turing machines (clocked at both running time $p_e(n) = n^e + e$ and at most $e$ alternations — capturing $\mathrm{PH}^{R_{K_U}}$, and in particular $\mathrm{NP}^{R_{K_U}}$ and $\mathrm{P}^{R_{K_U}}$). On input $x \in \{0,1\}^n$, every query made by $\alpha_e$ along any computation path has length at most $p_e(n)$, so $\alpha_e^{R_{K_U}}(x)$ depends only on the finite query set
$$Q^{\mathrm{alt}}_e(x) := \{0,1\}^{\le p_e(n)}$$
of size $\ell \le 2^{p_e(n)+1} - 1$. For any finite sets $S, P \subseteq \{0,1\}^{\ge 6}$ and $D \subseteq Y := Q^{\mathrm{alt}}_e(x) \setminus (\{0,1\}^{\le 5} \cup S \cup P)$, define $\mathrm{eval}^{\mathrm{alt}}_{e, x, S, P}(D) := \alpha_e^{O(S,D)}(x) \in \{0,1\}$, where $O(S,D) := \{0,1\}^{\le p_e(n)} \setminus (S \cup D)$.

Interleave requirements $R^{\mathrm{tt}}_{e, i}$ (for $\mathrm{P}_{\mathrm{tt}}$-reductions $\gamma_e$) and $R^{\mathrm{alt}}_{e, i}$ (for $\mathrm{PH}$-machines $\alpha_e$) into a single priority list $(R_r)_{r \ge 1}$, and execute the exact same stage construction of Section 4.1. Every finite-game lemma (Lemmas 3.1–3.3) and every verification step (Lemmas 4.1–4.3) depends only on finiteness of $Y$ and computability of $\mathrm{eval}$, so both carry over verbatim, giving a single universal prefix-free machine $U$ for which every $R^{\mathrm{tt}}_{e, i}$ and $R^{\mathrm{alt}}_{e, i}$ is satisfied.

In Case 2 of Lemma 4.3 for $R^{\mathrm{alt}}_{e, i}$, $\varphi_i(x) = 1 \iff W_1^{\mathrm{alt}}(e, x, S_{s_3}, P_{<r}; 2^{-k_0}, 2^{-k_0})$. Running the exact same recursive depth-first algorithm of Lemma 3.4:
- $|Y| = \ell < 2^{p_e(n)+1}$ and $M = \max(k_0, p_e(n)-1) = O(n^e)$;
- recursion depth is at most $2\ell + 2 \le 2^{p_e(n)+2} + 2$, with $O(\ell + M) = 2^{O(n^e)}$ bits per stack frame;
- evaluating $\mathrm{eval}^{\mathrm{alt}}(D) = \alpha_e^{O(S_{s_3}, D)}(x)$ deterministically given $D$ takes space $O(p_e(n) + \ell) = 2^{O(n^e)}$.

Thus total deterministic space is $O(\ell(\ell + M)) = 2^{O(n^e)}$, placing $\varphi_i \in \mathrm{EXPSPACE}$. Consequently, $\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE}$ and $\Delta^0_1 \cap \mathrm{NP}^{R_{K_U}} \subseteq \Delta^0_1 \cap \mathrm{PH}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$ hold simultaneously for this single machine $U$. $\square$

---

## 6. Remarks

1. **Consistency with known lower bounds.** Theorem 1 is consistent with $\mathrm{BPP} \subseteq \mathrm{P}_{\mathrm{tt}}^{R_{K_U}}$ (Buhrman–Fortnow–Koucký–Loff 2010), since $\mathrm{BPP} \subseteq \mathrm{PSPACE}$. Theorem 2 is consistent with $\mathrm{PSPACE} \subseteq \mathrm{P}^{R_{K_U}}$ (Allender et al. 2006), $\mathrm{NEXP} \subseteq \mathrm{NP}^{R_{K_U}}$ (Allender–Buhrman–Koucký 2006), $\mathrm{EXP}^{\mathrm{NP}} \subseteq \mathrm{P}^{R_{K_U}}$ (Hirahara, STOC 2020), and $\mathrm{EXPH} \subseteq \mathrm{PH}^{R_{K_U}} \subseteq \mathrm{EXP}_{\mathrm{tt}}^{R_{K_U}}$ (Hirahara, ITCS 2020), as all of the left-hand classes ($\mathrm{PSPACE}, \mathrm{NEXP}, \mathrm{EXP}^{\mathrm{NP}}, \mathrm{EXPH}$) lie in $\mathrm{EXPSPACE}$. It is also consistent with Cai et al. (2014, Theorem 2.1), which constructs a *noncomputable* c.e. set $A \le_{\mathrm{tt}} R_{K_U}$ for every $U$: our Theorem 1 restricts strictly to computable languages $\Delta^0_1$.
2. **Contrast with plain complexity $C_U$.** The proof fails for plain Kolmogorov complexity $C_U$ at exactly one point: Kraft's inequality $\sum_{p \in \mathrm{dom}(V)} 2^{-|p|} \le 1$ fails when $V$ is not prefix-free, so $w(S_V)$ diverges and $V$ can cheat infinitely often — matching Allender–Buhrman–Koucký (2006, Theorem 16), where every universal plain machine $U$ admits computable sets in $\mathrm{P}_{\mathrm{dtt}}^{R_{C_U}} \setminus \mathrm{EXPSPACE}$.
3. **Padding consequence.** By a standard time-constructible padding argument, Theorem 1 implies that for our universal prefix-free machine $U$, no computable language $L$ and time-constructible bound $T(n) \ge n$ can have $L \le_{\mathrm{tt}}^{T(n)} R_{K_U}$ while $L \notin \mathrm{DSPACE}(T(n)^{O(1)})$: every polynomial- or time-constructible computable-time truth-table speedup from $R_{K_U}$ on computable languages is contained within deterministic polynomial space in the reduction's running time.

---

## Scope and Non-Claims

- **Scope:** Settles the exact open question of Cai, Downey, Epstein, Lempp, and Miller (*LMCS* **10**(3:15):1–24, 2014, §1 Footnote 1, p. 2) in the negative by constructing a single universal prefix-free Turing machine $U$ with $\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXPSPACE}$ (Theorem 1), and simultaneously $\Delta^0_1 \cap \mathrm{NP}^{R_{K_U}} \subseteq \Delta^0_1 \cap \mathrm{PH}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$ (Theorem 2).
- **Non-Claims:**
  - This writeup has **not** undergone external peer review and has **not** been formalized in Lean 4, Coq, Isabelle, or any other interactive proof assistant.
  - The companion exact-integer verification script tests finite instances of the Kraft–Chaitin allocator, responder-game determinacy and pullback lemmas, and finite-horizon priority simulations; finite checks do not substitute for the general proofs above.
  - The results apply strictly to computable languages $\Delta^0_1$ and prefix-free Kolmogorov complexity $K_U$; they do not claim any contradiction with plain Kolmogorov complexity $C_U$, noncomputable c.e. languages $A \le_{\mathrm{tt}} R_{K_U}$, or known lower bounds inside $\mathrm{EXPSPACE}$.
