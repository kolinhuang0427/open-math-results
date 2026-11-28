# Proof: $\mathrm{REG} \setminus (\mathrm{REG} \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}) \neq \emptyset$ for Every Finite Groupoid $G$

## Target Statement

From Lautemann, McKenzie, Schwentick, and Vollmer, *"The Descriptive Complexity Approach to LOGCFL"* (`arXiv:cs/9809114v1`, Section 5, `a.tex` lines 1869–1873; later JCSS 62(4):629–652, 2001):

> "In the world without BIT, given the aperiodic transducer characterization of FO-translations, can we prove $\mathrm{REG} \setminus (\mathrm{REG} \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}) \neq \emptyset$ as easily as Lemma `dycknogo` implies $\mathrm{CFL} \setminus \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO} \neq \emptyset$?"

We prove the affirmative answer unconditionally:

**Theorem.** *For every fixed finite nonempty groupoid $G$, there exists a positive integer $p \ge 2$ such that the unary regular language*
$$A_p := \{ a^{kp} : k \ge 1 \} \subseteq \{a\}^+$$
*belongs to $\mathrm{REG} \setminus (\mathrm{REG} \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO})$ (and in fact $A_p \notin \mathcal{BC}(\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO})$).*

---

## Definitions and Setup (`cs/9809114v1` Section 2)

1. **Finite groupoid word problems (`a.tex` ll. 495–501):** A finite groupoid $(G, \cdot)$ is a finite nonempty set $G = (g_1, \dots, g_m)$ ($m = |G| \ge 1$) equipped with a binary operation $\cdot : G \times G \to G$ (not necessarily associative). For any nonempty word $w = z_1 \cdots z_n \in G^+$, let $\mathcal{T}_G(w) \subseteq G$ denote the set of all elements of $G$ obtainable by evaluating some legal binary parenthesization of $z_1 \cdots z_n$ under $\cdot$ (for $n = 1$, $\mathcal{T}_G(z_1) = \{z_1\}$). For each $S \subseteq G$,
   $$\mathcal{W}(S, G) := \{ w \in G^+ : \mathcal{T}_G(w) \cap S \neq \emptyset \}.$$

2. **The class $\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}$ (`a.tex` ll. 368–446, 502–515):** Over a finite input alphabet $\Sigma$, first-order formulas $\mathrm{FO}$ (without the $\mathrm{BIT}$ predicate) are built from unary position predicates $\{P_\sigma\}_{\sigma \in \Sigma}$, order/equality $\{<, =\}$, constants $\{\min, \max\}$, Boolean connectives, and first-order quantifiers $\{\exists, \forall\}$ over word positions $\{1, \dots, |w|\}$. A language $A \subseteq \Sigma^+$ lies in $\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}$ iff there exist a subset $S \subseteq G$ and $\mathrm{FO}$-formulas $\phi_1(x), \dots, \phi_{m-1}(x)$ with one free variable $x$, defining the length-preserving $\mathrm{FO}$-translation $f : \Sigma^+ \to G^+$ whose $i$-th output letter ($1 \le i \le |w|$) is
   $$f(w)_i = \begin{cases} g_1 & \text{if } w \models \phi_1(i), \\ g_r & \text{if } 2 \le r \le m - 1 \text{ and } w \models \phi_r(i) \wedge \bigwedge_{q=1}^{r-1} \neg\phi_q(i), \\ g_m & \text{if } w \models \bigwedge_{q=1}^{m-1} \neg\phi_q(i), \end{cases}$$
   such that for all $w \in \Sigma^+$, $w \in A \iff f(w) \in \mathcal{W}(S, G)$. (As in `a.tex` line 332, $\mathrm{REG}$ and $\mathrm{CFL}$ refer to the regular and to the $\epsilon$-free context-free languages respectively; in particular $A_p = \{a^{kp} : k \ge 1\} \in \mathrm{REG}$ is $\epsilon$-free.)

---

## Step 1: $\mathrm{FO}$-Translations on Unary Words Collapse to $u \cdot g^{n-2c} \cdot v$

Let $\Sigma = \{a\}$, and let $f : \{a\}^+ \to G^+$ be any $\mathrm{FO}$-translation defined by $\phi_1(x), \dots, \phi_{m-1}(x)$ of quantifier depth at most $k$.

**Lemma 1 (Unary $\mathrm{FO}$-Translation Normal Form).** *There exist an integer $c \ge 1$, a symbol $g \in G$, and words $u, v \in G^c$ such that for every $n \ge 2c + 1$,*
$$f(a^n) = u \cdot g^{n - 2c} \cdot v.$$

*Proof.* Eliminating the constants $\min$ and $\max$ from each $\phi_j(x)$ (via $\mathrm{IsMin}(y) \equiv \neg\exists z (z < y)$ and $\mathrm{IsMax}(y) \equiv \neg\exists z (y < z)$; any atomic comparison involving up to two constants $\min, \max$ adds at most $3$ nested quantifiers) produces equivalent $\mathrm{FO}[<, =]$-formulas $\tilde{\phi}_1(x), \dots, \tilde{\phi}_{m-1}(x)$ over the unary signature $\langle P_a \rangle$ of quantifier depth at most $d := k + 3$.

For any $z \in \{a\}^*$, let $\Phi_z^d$ denote the set of $\mathrm{FO}[<, =]$-sentences of quantifier depth $\le d$ holding in $z$ (`cs/9809114v1` ll. 815–820). By the standard Ehrenfeucht–Fraïssé theorem for linear orders (`cs/9809114v1` ll. 924–929), setting $c := 2^d \ge 8$, we have $\Phi_{a^c}^d = \Phi_{a^{c+1}}^d$. By induction using `Lemma lem:concat` (`a.tex` ll. 836–839: $\Phi_x^d = \Phi_{x'}^d \land \Phi_y^d = \Phi_{y'}^d \implies \Phi_{xy}^d = \Phi_{x'y'}^d$), it follows that
$$\Phi_{a^r}^d = \Phi_{a^c}^d \quad \text{for all } r \ge c.$$
Moreover, for any $n \ge 1$ and $1 \le i \le n$, writing $a^n = a^{i-1} \cdot a \cdot a^{n-i}$, the truth value of each $\tilde{\phi}_j(i)$ in $a^n$ depends only on the pair $(\Phi_{a^{i-1}}^d, \Phi_{a^{n-i}}^d)$: indeed, if $\Phi_{a^{i-1}}^d = \Phi_{a^{i'-1}}^d$ and $\Phi_{a^{n-i}}^d = \Phi_{a^{n'-i'}}^d$, Duplicator wins the $d$-round Ehrenfeucht–Fraïssé game on $(a^n, i)$ vs $(a^{n'}, i')$ by mapping $i \mapsto i'$ and playing the winning strategies on the prefixes $a^{i-1}, a^{i'-1}$ and suffixes $a^{n-i}, a^{n'-i'}$ independently (as in `cs/9809114v1` ll. 841–849, 883–886).

Now take any $n \ge 2c + 1$:
- For $1 \le i \le c$, we have $n - i \ge c + 1 \ge c$, so $\Phi_{a^{n-i}}^d = \Phi_{a^c}^d$. Hence $f(a^n)_i = f(a^{2c+1})_i$, giving a fixed prefix $u = u_1 \cdots u_c \in G^c$ independent of $n$.
- For $n - c < i \le n$, write $i = n - s$ with $0 \le s < c$. Then $i - 1 = n - s - 1 \ge c + 1 \ge c$, so $\Phi_{a^{i-1}}^d = \Phi_{a^c}^d$. Hence $f(a^n)_{n-s} = f(a^{2c+1})_{(2c+1)-s}$, giving a fixed suffix $v = v_1 \cdots v_c \in G^c$ independent of $n$.
- For $c < i \le n - c$, both $i - 1 \ge c$ and $n - i \ge c$, so $(\Phi_{a^{i-1}}^d, \Phi_{a^{n-i}}^d) = (\Phi_{a^c}^d, \Phi_{a^c}^d)$. Thus every middle position outputs the same fixed symbol $g := f(a^{2c+1})_{c+1} \in G$.

Hence $f(a^n) = u \cdot g^{n-2c} \cdot v$ for all $n \ge 2c + 1$. $\square$

*(Remark: Equivalently, by Theorem `FO<->NFA` in `cs/9809114v1` ll. 851–982, $f$ is computed by a single-valued aperiodic finite transducer $M$, whose unique accepting run on $a^n$ has states $s_i = (\Phi_{a^i}^d, \Phi_{a^{n-i}}^d)$.)*

---

## Step 2: Uniform Periodicity Bound $D_G$ Depending Only on $G$

For any integer $D \ge 1$, define the family $\mathcal{P}_D$ of *ultimately $D$-periodic* subsets of $\mathbb{N}_{\ge 0}$:
$$\mathcal{P}_D := \{ X \subseteq \mathbb{N}_{\ge 0} : \exists N_X \in \mathbb{N}_{\ge 0},\; \forall z \ge N_X,\; (z \in X \iff z + D \in X) \}.$$

**Lemma 2 (Closure Properties of $\mathcal{P}_D$).** *For every $D \ge 1$, $\mathcal{P}_D$ contains all finite subsets of $\mathbb{N}_{\ge 0}$, is closed under finite Boolean operations ($\cup$, $\cap$, complement in $\mathbb{N}_{\ge 0}$), is closed under intersection with $\mathbb{N}_{\ge 1}$, and is closed under Minkowski sum $X + Y := \{x + y : x \in X,\, y \in Y\}$.*

*Proof.*
- Any finite set $X$ lies in $\mathcal{P}_D$ with $N_X = \max(X \cup \{0\}) + 1$.
- Finite unions, intersections, and complements preserve $\mathcal{P}_D$ using $N = \max_i N_{X_i}$; intersecting with $\mathbb{N}_{\ge 1}$ uses $\max(N_X, 1)$.
- For $X, Y \in \mathcal{P}_D$, set $N := N_X + N_Y + D$, and take any $z \ge N$.
  - ($\Rightarrow$) If $z = x + y$ with $x \in X, y \in Y$: either $x \ge N_X$, whence $x + D \in X$ and $z + D = (x + D) + y \in X + Y$; or $x < N_X$, whence $y = z - x > N - N_X = N_Y + D \ge N_Y$, so $y + D \in Y$ and $z + D = x + (y + D) \in X + Y$.
  - ($\Leftarrow$) If $z + D = x + y$ with $x \in X, y \in Y$: either $x \ge N_X + D$, whence $x - D \ge N_X$ and $x - D \in X$, so $z = (x - D) + y \in X + Y$; or $x < N_X + D$, whence $y = z + D - x > (N_X + N_Y + D) + D - (N_X + D) = N_Y + D$, so $y - D \ge N_Y$ and $y - D \in Y$, giving $z = x + (y - D) \in X + Y$. $\square$

Now fix the finite groupoid $G$ and any element $g \in G$. For each $a \in G$, define
$$R_a(g) := \{ \ell \ge 1 : a \in \mathcal{T}_G(g^\ell) \}.$$
Observe that $\{g^\ell : \ell \in R_a(g)\} = \mathcal{W}(\{a\}, G) \cap \{g\}^+$ is a context-free language over the **unary** alphabet $\{g\}$ (as $\mathcal{W}(\{a\}, G)$ is context-free and $\{g\}^+$ is regular). By Ginsburg–Rice (1962) / Parikh's Theorem (1966), every unary context-free language is regular, hence $R_a(g)$ is ultimately periodic.

Next, define two directed edge-labeled multigraphs on vertex set $G$ (depending solely on $G$ and $g$):
- In $\Gamma_L(G, g)$, for every pair $(b', a) \in G \times G$, place a directed edge $b' \to b' \cdot a$ labeled by the regular unary language $R_a(g) \subseteq \mathbb{N}_{\ge 1}$. For each $b_0, b \in G$, let $W_L(g; b_0, b) \subseteq \mathbb{N}_{\ge 0}$ denote the set of all sums $\ell_1 + \dots + \ell_q$ ($q \ge 0$) along directed walks $b_0 \xrightarrow{a_1} b_1 \cdots \xrightarrow{a_q} b_q = b$ in $\Gamma_L(G, g)$ with $\ell_r \in R_{a_r}(g)$ (the empty walk $q = 0$ gives $0 \in W_L(g; b_0, b_0)$).
- Symmetrically, in $\Gamma_R(G, g)$, place a directed edge $b' \to a \cdot b'$ labeled by $R_a(g)$ for every $(b', a) \in G \times G$, and let $W_R(g; b_0, b) \subseteq \mathbb{N}_{\ge 0}$ be the set of walk-weight sums from $b_0$ to $b$.

Because each edge label $\{g^\ell : \ell \in R_a(g)\}$ is a regular unary language, build an $\varepsilon$-NFA over $\{g\}$ with state set containing $G$, initial state $b_0$, and sole accepting state $b$ as follows: for each directed edge $e = (b', a)$ of $\Gamma_L(G, g)$, take a fresh pairwise-disjoint copy $A_e$ (disjoint from $G$ and from all other edge automata) of a finite automaton accepting $\{g^\ell : \ell \in R_a(g)\}$, add an $\varepsilon$-transition from vertex $b'$ to the start state of $A_e$, and add $\varepsilon$-transitions from every accepting state of $A_e$ to vertex $b' \cdot a$. Since $R_a(g) \subseteq \mathbb{N}_{\ge 1}$, no $A_e$ accepts $\epsilon$, so each traversal through $A_e$ consumes $\ell \in R_a(g)$ copies of $g$ without bypassing $b' \to b' \cdot a$ or leaking between distinct edges; hence this $\varepsilon$-NFA accepts $\{g^t : t \in W_L(g; b_0, b)\}$ (and symmetrically for $W_R(g; b_0, b)$). Therefore every $W_L(g; b_0, b)$ and $W_R(g; b_0, b)$ is a **regular** unary language, hence ultimately periodic.

For each $X \in \mathcal{F}_G$ in the finite collection
$$\mathcal{F}_G := \bigcup_{g \in G} \Big( \{R_a(g) : a \in G\} \cup \{W_L(g; b_0, b) : b_0, b \in G\} \cup \{W_R(g; b_0, b) : b_0, b \in G\} \Big),$$
choose an ultimate period $d_X \ge 1$ (e.g., $d_X = 1$ if $X$ is finite), and let $D_G := \operatorname{lcm}_{X \in \mathcal{F}_G} d_X \ge 1$.
Crucially, $D_G$ depends **only on the groupoid $G$** (and is independent of $S \subseteq G$, $c$, $u$, $v$, and the $\mathrm{FO}$-formulas $\phi_j$). Every set in $\mathcal{F}_G$ belongs to $\mathcal{P}_{D_G}$.

---

## Step 3: Exact Parse-Tree Decomposition of $u \cdot g^r \cdot v$

Fix $c \ge 1$, $g \in G$, and $u = u_1 \cdots u_c$, $v = v_1 \cdots v_c \in G^c$. For $1 \le i \le j \le c$, set the finite pure-boundary sets $U_{i, j} := \mathcal{T}_G(u_i \cdots u_j) \subseteq G$ and $V_{i, j} := \mathcal{T}_G(v_i \cdots v_j) \subseteq G$.

Define for $1 \le i, j \le c$ and $b \in G$:
$$\begin{aligned}
L(i, b) &:= \{ t \ge 0 : b \in \mathcal{T}_G(u_i \cdots u_c \cdot g^t) \}, \\
R'(j, b) &:= \{ t \ge 0 : b \in \mathcal{T}_G(g^t \cdot v_1 \cdots v_j) \}, \\
M(i, j, b) &:= \{ r \ge 1 : b \in \mathcal{T}_G(u_i \cdots u_c \cdot g^r \cdot v_1 \cdots v_j) \}.
\end{aligned}$$

**Lemma 3.** *For all $1 \le i, j \le c$ and $b \in G$, the sets $L(i, b)$, $R'(j, b)$, and $M(i, j, b)$ belong to $\mathcal{P}_{D_G}$.*

*Proof.*
1. **Left-spine sets $L(i, b)$ (by downward induction on $i = c, c-1, \dots, 1$):**
   For a fixed $i \in \{1, \dots, c\}$ and $b \in G$, define the *base set*
   $$S_i(b) := \big( \{0\} \text{ if } b \in U_{i,c} \text{ else } \emptyset \big) \;\cup\; \bigcup_{k=i}^{c-1} \bigcup_{a \in U_{i,k}} \bigcup_{b' \in G :\, a \cdot b' = b} L(k+1, b').$$
   By the downward induction hypothesis on $k + 1 > i$ and Lemma 2, $S_i(b) \in \mathcal{P}_{D_G}$ for every $b \in G$. We claim that for every $b \in G$,
   $$L(i, b) = \bigcup_{b_0 \in G} \big( S_i(b_0) + W_L(g; b_0, b) \big).$$
   - ($\subseteq$) Prove simultaneously for all $b \in G$ by inner induction on $t \ge 0$ that $t \in L(i, b)$ implies $t \in \bigcup_{b_0 \in G} (S_i(b_0) + W_L(g; b_0, b))$. If $t = 0$, then $b \in U_{i,c}$, so $0 \in S_i(b)$ and $0 \in W_L(g; b, b)$ (empty walk). If $t \ge 1$, any binary parse tree of $u_i \cdots u_c g^t$ evaluating to $b$ splits at its root into two nonempty factors:
     - *Case A:* The split occurs inside $u_i \cdots u_c$, at some $k \in \{i, \dots, c-1\}$. Then the left subtree parses $u_i \cdots u_k$ to some $a \in U_{i,k}$ and the right subtree parses $u_{k+1} \cdots u_c g^t$ to some $b'$ with $a \cdot b' = b$, so $t \in L(k+1, b') \subseteq S_i(b) \subseteq S_i(b) + W_L(g; b, b)$.
     - *Case B:* The split leaves $u_i \cdots u_c g^{t'}$ ($0 \le t' < t$) on the left evaluating to some $b' \in G$, and $g^{\ell}$ ($\ell = t - t' \ge 1$) on the right evaluating to some $a \in G$ with $b' \cdot a = b$ (hence $\ell \in R_a(g)$). By the inner induction hypothesis on $t' < t$, $t' \in S_i(b_0) + W_L(g; b_0, b')$ for some $b_0 \in G$. Appending the edge $b' \xrightarrow{a} b$ of weight $\ell \in R_a(g)$ gives $t = t' + \ell \in S_i(b_0) + W_L(g; b_0, b)$.
   - ($\supseteq$) Conversely, if $s \in S_i(b_0)$, then $s \in L(i, b_0)$ (for $s = 0$ by definition of $U_{i,c}$, and for $s \in L(k+1, b')$ by pairing $U_{i,k}$ on the left with $u_{k+1} \cdots u_c g^s$ on the right). Given any walk $b_0 \xrightarrow{a_1} b_1 \cdots \xrightarrow{a_q} b_q = b$ with $\ell_r \in R_{a_r}(g)$, repeatedly pairing the existing parse tree for $u_i \cdots u_c g^{s + \ell_1 + \dots + \ell_{r-1}}$ (value $b_{r-1}$) on the left with a parse tree for $g^{\ell_r}$ (value $a_r$) on the right produces a parse tree for $u_i \cdots u_c g^{s + \ell_1 + \dots + \ell_q}$ evaluating to $b_q = b$.

   Since every $S_i(b_0) \in \mathcal{P}_{D_G}$ and every $W_L(g; b_0, b) \in \mathcal{P}_{D_G}$, Lemma 2 yields $L(i, b) \in \mathcal{P}_{D_G}$.

2. **Right-spine sets $R'(j, b)$ (by upward induction on $j = 1, \dots, c$):**
   Symmetrically, setting
   $$S'_j(b) := \big( \{0\} \text{ if } b \in V_{1,j} \text{ else } \emptyset \big) \;\cup\; \bigcup_{k=2}^{j} \bigcup_{a \in V_{k,j}} \bigcup_{b' \in G :\, b' \cdot a = b} R'(k-1, b'),$$
   we obtain $R'(j, b) = \bigcup_{b_0 \in G} (S'_j(b_0) + W_R(g; b_0, b)) \in \mathcal{P}_{D_G}$.

3. **Middle-spanning sets $M(i, j, b)$ (by induction on $(c - i) + j$):**
   Every binary parse tree of $u_i \cdots u_c g^r v_1 \cdots v_j$ ($r \ge 1$) splits at its root either inside $u_i \cdots u_c$ (increasing $i$ to $k + 1$, decreasing $(c - i) + j$), inside $v_1 \cdots v_j$ (decreasing $j$ to $k - 1$, decreasing $(c - i) + j$), or within (or at either endpoint of) the $g^r$ block into $u_i \cdots u_c g^{r_1}$ and $g^{r_2} v_1 \cdots v_j$ with $r_1, r_2 \ge 0$ and $r_1 + r_2 = r$:
   $$\begin{aligned}
   M(i, j, b) = \mathbb{N}_{\ge 1} \cap \Bigg( &\bigcup_{k=i}^{c-1} \bigcup_{a \in U_{i,k},\, b':\, a \cdot b' = b} M(k+1, j, b') \\
   \cup\; &\bigcup_{k=2}^{j} \bigcup_{a \in V_{k,j},\, b':\, b' \cdot a = b} M(i, k-1, b') \\
   \cup\; &\bigcup_{b_1, b_2 \in G:\, b_1 \cdot b_2 = b} \big( L(i, b_1) + R'(j, b_2) \big) \Bigg).
   \end{aligned}$$
   By the induction hypothesis and Lemma 2, every $M(i, j, b) \in \mathcal{P}_{D_G}$. $\square$

---

## Step 4: Conclusion of the Separation

Let $p := D_G + 1 \ge 2$ (or any prime $p > D_G$). Clearly $A_p := \{a^{kp} : k \ge 1\} \in \mathrm{REG}$ (accepted by a $(p + 1)$-state DFA).

Suppose for contradiction that $A_p \in \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO}$. Then there exist $S \subseteq G$ and an $\mathrm{FO}$-translation $f : \{a\}^+ \to G^+$ such that $a^n \in A_p \iff f(a^n) \in \mathcal{W}(S, G)$ for all $n \ge 1$. By Lemma 1, there exist $c \ge 1$, $g \in G$, and $u, v \in G^c$ such that $f(a^n) = u \cdot g^{n - 2c} \cdot v$ for all $n \ge 2c + 1$. Consequently, for all $n \ge 2c + 1$,
$$a^n \in A_p \iff n - 2c \in \bigcup_{b \in S} M(1, c, b).$$
By Lemmas 2 and 3, $X := \bigcup_{b \in S} M(1, c, b) \in \mathcal{P}_{D_G}$, hence its translate $2c + X = \{2c + r : r \in X\}$ also belongs to $\mathcal{P}_{D_G}$. Since $\{n \ge 1 : a^n \in A_p\}$ agrees with $2c + X$ on all $n \ge 2c + 1$, we deduce $\{kp : k \ge 1\} \in \mathcal{P}_{D_G}$.

Thus there exists $N \ge 0$ such that for all $n \ge N$, $n \in \{kp : k \ge 1\} \iff n + D_G \in \{kp : k \ge 1\}$; in particular, for all $n \ge \max(N, 1)$, $p \mid n \iff p \mid (n + D_G)$. Choosing $n = kp \ge \max(N, p)$ forces $p \mid (kp + D_G)$, hence $p \mid D_G$, contradicting $1 \le D_G < p$. Therefore $A_p \in \mathrm{REG} \setminus (\mathrm{REG} \cap \mathcal{Q}_G^{\mathrm{un}}\mathrm{FO})$.

*(Note: Since Lemma 2 shows $\mathcal{P}_{D_G}$ is closed under all Boolean operations, the exact same argument shows $A_p \notin \mathcal{BC}(\mathcal{Q}_G^{\mathrm{un}}\mathrm{FO})$.)* $\blacksquare$
