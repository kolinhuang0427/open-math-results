# Proof: $\mathsf{PSPACE}$-Completeness of Constant-Free $\{\mathsf{G}, \mathsf{U}\}$-Containing Affine LTL ($\mathcal{L}_0$)

We settle **all `8` $\{\mathsf{G}, \mathsf{U}\}$-containing constant-free affine cells** of M. Bauland, T. Schneider, H. Schnoor, I. Schnoor, and H. Vollmer, *"The Complexity of Generalized Satisfiability for Linear Temporal Logic"*, `arXiv:0812.4848v3` / *Logical Methods in Computer Science* **5**(1):1 (`doi:10.2168/LMCS-5(1:1)2009`, 2009; *FoSSaCS* 2007), following up directly on **Report `#158`** (`targets/bauland-0812.4848-ltl-sat-affine/`, which settled all `16` $\mathsf{U}$-containing cells over $\mathcal{L} = [\{\oplus, 1\}]$ and `10` pure-future $\mathsf{NP}$-complete cells, leaving all `16` $\mathsf{U}$-containing cells over $\mathcal{L}_0 = [\{\oplus\}]$ explicitly open).

Specifically, for every finite propositional basis $B$ with $[B] = \mathcal{L}_0 = [\{\oplus\}]$ and every $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ with $\{\mathsf{G}, \mathsf{U}\} \subseteq M$ — the `4` future-only cells $\{\mathsf{G}, \mathsf{U}\}, \{\mathsf{G}, \mathsf{X}, \mathsf{U}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{U}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{X}, \mathsf{U}\}$ and the `4` $\mathsf{S}$-augmented supersets $\{\mathsf{G}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{U}, \mathsf{S}\}, \{\mathsf{G}, \mathsf{F}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ — the problem $\mathrm{SAT}(M, B)$ is **$\mathsf{PSPACE}$-complete**.

---

## 1. Semantics (`arXiv:0812.4848v3`, `prelim.tex` ll. 49–86)

A structure $S = (s, V, \xi)$ assigns a subset $\xi(s_t) \subseteq V$ of true propositional variables to each state $s_t$ ($t \in \mathbb{N}$). We identify each formula $\alpha$ with its Boolean trace $\alpha : \mathbb{N} \to \{0, 1\}$, writing $\alpha(t) = 1 \iff S, s_t \models \alpha$, and write $\alpha \equiv c^\omega$ on $[T, \infty)$ to mean $\alpha(t) = c$ for all $t \ge T$. Exact operator semantics (`prelim.tex` ll. 54–64):
- $(\alpha \mathbin{\mathsf{U}} \beta)(t) = 1 \iff \exists k \ge t : \beta(k) = 1 \land \forall t \le j < k,\; \alpha(j) = 1$ (non-strict Until).
- $\mathsf{F}\alpha := \mathrm{true} \mathbin{\mathsf{U}} \alpha$, so $(\mathsf{F}\alpha)(t) = 1 \iff \exists k \ge t : \alpha(k) = 1$.
- $\mathsf{G}\alpha := \neg\mathsf{F}\neg\alpha$, so $(\mathsf{G}\alpha)(t) = 1 \iff \forall k \ge t : \alpha(k) = 1$.
- A formula $\varphi \in \mathrm{L}(M, B)$ is *satisfiable* iff $\exists S, \exists i \in \mathbb{N} : S, s_i \models \varphi$. (Since our constructed formula $\widehat{\Phi}$ uses only $\{\mathsf{G}, \mathsf{U}\}$ and no $\mathsf{S}$, satisfiability at some $s_i$ coincides with satisfiability at $s_0$ by shifting $t \mapsto t + i$, identically for all $M \supseteq \{\mathsf{G}, \mathsf{U}\}$ even when $\mathsf{S} \in M$.)

Membership $\mathrm{SAT}(M, B) \in \mathsf{PSPACE}$ for every finite $B$ and every $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ is `arXiv:0812.4848v3` Lemma `lemma:PSPACE_ub_all`(1) (`pspace.tex` l. 23). It therefore suffices to prove $\mathsf{PSPACE}$-hardness for $M = \{\mathsf{G}, \mathsf{U}\}$ and an arbitrary finite basis $B$ with $[B] = \mathcal{L}_0$.

---

## 2. Three Constant-Free Gadgets over Arbitrary $\mathcal{L}_0$-Bases

### Lemma 1 (Read-Once $\oplus$-Simulation for Arbitrary Finite Bases of $\mathcal{L}_0$)
*Let $B$ be any finite set of Boolean functions with $[B] = \mathcal{L}_0 = [\{\oplus\}]$. Using at most one shared fresh dummy variable $w$, there exists a constant-size $B$-formula $g_B(x, y)$ that computes $x \oplus y$ on all inputs and contains **exactly one** occurrence of $x$ and **exactly one** occurrence of $y$.*

*Proof.* Every function in $\mathcal{L}_0$ is linear over $\mathbb{F}_2$ and maps $(0, \dots, 0) \mapsto 0$, so each $r$-ary $f \in B$ has the form $f(x_1, \dots, x_r) = \bigoplus_{i \in I_f} x_i$ for a unique support set $I_f \subseteq [r]$. Since $\oplus \in [B]$, $B$ must contain some $f$ with $|I_f| \ge 2$ (otherwise $[B]$ contains only constants $0$ and projections). Let $i_1 \neq i_2$ be two distinct elements of $I_f$.
- **Case 1:** Some $f \in B$ has $|I_f| \ge 2$ *even*. Substitute $x_{i_1} := x$, $x_{i_2} := y$, and $x_i := w$ for every $i \in [r] \setminus \{i_1, i_2\}$. Then $|I_f \setminus \{i_1, i_2\}| = |I_f| - 2$ is even, so all copies of $w$ cancel modulo $2$ on every trace, leaving $g_B(x, y) \equiv x \oplus y$ with exactly one occurrence of $x$ and one of $y$.
- **Case 2:** Every $f \in B$ with $|I_f| \ge 2$ has $|I_f|$ *odd*. Then $B$ must contain a constant-$0$ function $h$ with $I_h = \emptyset$: otherwise every $f \in B$ would have $|I_f|$ odd, hence satisfy $f(1, \dots, 1) = 1$, implying $[B] \subseteq \mathcal{L}_3 \subsetneq \mathcal{L}_0$, contradiction. Set $\mathbf{0}_B := h(w, \dots, w) \equiv 0$ (or $h()$ if $h$ is $0$-ary), pick any $f \in B$ with $|I_f| \ge 3$, and substitute $x_{i_1} := x$, $x_{i_2} := y$, and $x_i := \mathbf{0}_B$ for all $i \in [r] \setminus \{i_1, i_2\}$. Then $g_B(x, y) \equiv x \oplus y$ with exactly one occurrence of $x$ and one of $y$, and constant size $O_B(1)$. $\square$

*(In particular, Case 2 handles bases such as $B = \{x_1 \oplus x_2 \oplus x_3, 0\}$ and $B = \{x_1 \oplus x_2 \oplus x_3, h_1\}$ where $h_1(t) \equiv 0$. Replacing every binary $\oplus$ in a formula tree by $g_B$ multiplies the size of each internal operator node by $1$ and adds only $O_B(1)$ dummy leaf occurrences — so a binary tree recurrence $S(h) = 4 S(h - 1) + O_B(1)$ remains strictly $O_B(4^h)$!)*

---

### Lemma 2 (Constant-Free Tail-Invariant Conjunction Engine $\mathcal{A}$ and Balanced Tree)
For formulas $X, Y$ and a fresh propositional variable $z$, define in $\mathrm{L}(\{\mathsf{G}, \mathsf{U}\}, \{\oplus\})$:
$$\mathcal{A}(X, Y;\, z) \;:=\; \mathsf{G}(Y) \;\oplus\; \bigl(\mathsf{G}(X) \mathbin{\mathsf{U}} z\bigr) \;\oplus\; \bigl(\mathsf{G}(X) \mathbin{\mathsf{U}} (\mathsf{G}(Y) \oplus z)\bigr).$$

1. **(Soundness)** *If $\mathcal{A}(X, Y;\, z) \equiv 1^\omega$ on $[T, \infty)$ for some $T \in \mathbb{N}$, then $X \equiv 1^\omega$ on $[T, \infty)$, and there exists $T' \ge T$ such that $Y \equiv 1^\omega$ on $[T', \infty)$.*
   - *Proof.* Fix any $t \ge T$. If $\mathsf{G}(X)(t) = 0$, then by non-strict Until semantics $(\mathsf{G}(X) \mathbin{\mathsf{U}} \beta)(t) = \beta(t)$ for every formula $\beta$ (any witness $k > t$ would require $\mathsf{G}(X)(t) = 1$), so
     $$\mathcal{A}(X, Y;\, z)(t) \;=\; \mathsf{G}(Y)(t) \;\oplus\; z(t) \;\oplus\; \bigl(\mathsf{G}(Y)(t) \oplus z(t)\bigr) \;=\; 0,$$
     contradicting $\mathcal{A}(X, Y;\, z)(t) = 1$. Hence $\mathsf{G}(X)(t) = 1$ for all $t \ge T$, so $X(t) = 1$ for all $t \ge T$.
   - Next, suppose for contradiction that $\mathsf{G}(Y)(k) = 0$ for all $k \ge T$. Then $(\mathsf{G}(Y) \oplus z)(k) = z(k)$ for all $k \ge T$. Since $(\mathsf{G}(X) \mathbin{\mathsf{U}} \beta)(T)$ depends only on values at indices $k \ge T$, we obtain $(\mathsf{G}(X) \mathbin{\mathsf{U}} (\mathsf{G}(Y) \oplus z))(T) = (\mathsf{G}(X) \mathbin{\mathsf{U}} z)(T)$, so
     $$\mathcal{A}(X, Y;\, z)(T) \;=\; 0 \;\oplus\; (\mathsf{G}(X) \mathbin{\mathsf{U}} z)(T) \;\oplus\; (\mathsf{G}(X) \mathbin{\mathsf{U}} z)(T) \;=\; 0,$$
     contradicting $\mathcal{A}(X, Y;\, z)(T) = 1$. Thus there exists $T' \ge T$ with $\mathsf{G}(Y)(T') = 1$, which implies $Y(t) = 1$ for all $t \ge T'$. $\square$

2. **(Completeness)** *If $X \equiv 1^\omega$ and $Y \equiv 1^\omega$ on $[T, \infty)$, then setting $z(t) := t \bmod 2$ yields $\mathcal{A}(X, Y;\, z) \equiv 1^\omega$ on $[T, \infty)$.*
   - *Proof.* For all $t \ge T$, $\mathsf{G}(X)(t) = 1$ and $\mathsf{G}(Y)(t) = 1$, so $\mathsf{G}(Y) \oplus z = 1 \oplus z$ on $[T, \infty)$. Since both $z$ and $1 \oplus z$ take value $1$ infinitely often, $(\mathsf{G}(X) \mathbin{\mathsf{U}} z)(t) = 1$ and $(\mathsf{G}(X) \mathbin{\mathsf{U}} (\mathsf{G}(Y) \oplus z))(t) = 1$ for all $t \ge T$. Thus $\mathcal{A}(X, Y;\, z)(t) = 1 \oplus 1 \oplus 1 = 1$ for all $t \ge T$. $\square$

3. **(Balanced Binary Tree $\mathrm{Tree}_{\mathcal{A}}$)** Given $K \ge 1$ leaf formulas $a_0, \dots, a_{K-1}$ of max size $L$, let $h := \lceil \log_2 K \rceil$, pad to $2^h$ leaves by repeating $a_0$, and build a complete binary tree of height $h$ whose internal nodes $v$ apply $\mathcal{A}(X_v, Y_v;\, z_v)$ with a distinct fresh variable $z_v$ per node (and leaves are $a_j$). Replacing every $\oplus$ by Lemma 1's read-once $g_B$:
   - **Size:** Each internal node contains exactly $2$ copies of $X_v$, $2$ copies of $Y_v$, and $O_B(1)$ operator/dummy symbols, so $S(0) \le L$ and $S(h) = 4\,S(h - 1) + O_B(1)$, giving
     $$|\mathrm{Tree}_{\mathcal{A}}(a_0, \dots, a_{K-1})| \;=\; O_B(4^h \cdot L) \;=\; O_B(K^2 \cdot L),$$
     polynomial in $K$ and $L$ for every fixed finite $B$ with $[B] = \mathcal{L}_0$.
   - **Soundness:** By top-down induction using (1), $\mathrm{Tree}_{\mathcal{A}}(a_0, \dots, a_{K-1}) \equiv 1^\omega$ on $[T_0, \infty)$ implies that for every leaf $j \in \{0, \dots, K - 1\}$ there exists $T_j \ge T_0$ such that $a_j \equiv 1^\omega$ on $[T_j, \infty)$; hence taking $T^* := \max_{j=0}^{K-1} T_j$ gives $a_j \equiv 1^\omega$ on $[T^*, \infty)$ for ALL $j$ simultaneously.
   - **Completeness:** By bottom-up induction using (2), if $a_j \equiv 1^\omega$ on $[T_0, \infty)$ for all $j$, setting $z_v(t) := t \bmod 2$ for every internal node $v$ yields $\mathrm{Tree}_{\mathcal{A}}(a_0, \dots, a_{K-1}) \equiv 1^\omega$ on $[T_0, \infty)$.

---

### Lemma 3 (Constant-Free $\mathsf{G}$-Depth-2 Injector $\widehat{\Phi}$)
For a formula $R$ and fresh propositional variables $u, z_0$ ($z_0$ not appearing in $u$ or $R$), define in $\mathrm{L}(\{\mathsf{G}, \mathsf{U}\}, \{\oplus\})$:
$$\widehat{\Phi}(u, R;\, z_0) \;:=\; \mathsf{G}(z_0) \;\oplus\; \mathsf{G}\bigl(\mathsf{G}(u) \oplus z_0\bigr) \;\oplus\; \mathsf{G}\Bigl(\mathsf{G}(R) \oplus \mathsf{G}(z_0)\Bigr) \;\oplus\; \mathsf{G}\Bigl(\mathsf{G}(R) \oplus \mathsf{G}\bigl(\mathsf{G}(u) \oplus z_0\bigr)\Bigr).$$
(Note: replacing $\oplus$ by Lemma 1's read-once $g_B$ yields size $2|R| + O_B(1)$.)

*Then for every structure $S$ and state $i \in \mathbb{N}$:*
1. **(Soundness)** *If $\widehat{\Phi}(u, R;\, z_0)(i) = 1$, then there exists $T_0 \ge i$ such that $u \equiv 1^\omega$ and $R \equiv 1^\omega$ on $[T_0, \infty)$.*
   - *Proof.* Write $a := \mathsf{G}(u)$ and $b := \mathsf{G}(R)$. Suppose for contradiction that $u$ is $0$ infinitely often (so $a(k) = 0$ for all $k \ge i$). Then $(a \oplus z_0)(k) = z_0(k)$ for all $k \ge i$, so $\mathsf{G}(a \oplus z_0)(k) = \mathsf{G}(z_0)(k)$ for all $k \ge i$. Therefore terms $1$ and $2$ cancel at $i$, and terms $3$ and $4$ cancel at $i$, giving $\widehat{\Phi}(u, R;\, z_0)(i) = 0$, contradiction! Thus $\exists T_1 \ge i$ with $a(T_1) = 1$, i.e., $u \equiv 1^\omega$ on $[T_1, \infty)$.
   - Next, suppose for contradiction that $R$ is $0$ infinitely often (so $b(k) = 0$ for ALL $k \ge i$). Then for all $k \ge i$, $(b \oplus \mathsf{G}(z_0))(k) = \mathsf{G}(z_0)(k)$, and since $\mathsf{G}(\mathsf{G}(\alpha)) \equiv \mathsf{G}(\alpha)$ identically, term $3$ equals $\mathsf{G}(\mathsf{G}(z_0))(i) = \mathsf{G}(z_0)(i)$ (cancelling term $1$), and term $4$ equals $\mathsf{G}(\mathsf{G}(a \oplus z_0))(i) = \mathsf{G}(a \oplus z_0)(i)$ (cancelling term $2$)! Thus $\widehat{\Phi}(u, R;\, z_0)(i) = 0$, contradiction! Thus $\exists T_2 \ge i$ with $b(T_2) = 1$, i.e., $R \equiv 1^\omega$ on $[T_2, \infty)$.
   - Setting $T_0 := \max(T_1, T_2) \ge i$ gives $u \equiv 1^\omega$ and $R \equiv 1^\omega$ on $[T_0, \infty)$. $\square$
2. **(Completeness)** *If $u \equiv 1^\omega$ and $R \equiv 1^\omega$ on $[0, \infty)$, then setting $z_0(0) := 0$ and $z_0(t) := 1$ for all $t \ge 1$ gives $\widehat{\Phi}(u, R;\, z_0)(0) = 1$.*
   - *Proof.* We have $a = \mathsf{G}(u) \equiv 1^\omega$ and $b = \mathsf{G}(R) \equiv 1^\omega$ on $[0, \infty)$. Then:
     - $z_0 = 0\,1^\omega \implies \mathsf{G}(z_0) = 0\,1^\omega \implies \mathsf{G}(z_0)(0) = 0$;
     - $a \oplus z_0 = 1\,0^\omega \implies \mathsf{G}(a \oplus z_0) = 0^\omega \implies \mathsf{G}(a \oplus z_0)(0) = 0$;
     - $b \oplus \mathsf{G}(z_0) = 1\,0^\omega \implies \mathsf{G}(b \oplus \mathsf{G}(z_0)) = 0^\omega \implies \mathsf{G}(b \oplus \mathsf{G}(z_0))(0) = 0$;
     - $b \oplus \mathsf{G}(a \oplus z_0) = 1^\omega \implies \mathsf{G}(b \oplus \mathsf{G}(a \oplus z_0)) = 1^\omega \implies \mathsf{G}(b \oplus \mathsf{G}(a \oplus z_0))(0) = 1$.
     Hence $\widehat{\Phi}(u, R;\, z_0)(0) = 0 \oplus 0 \oplus 0 \oplus 1 = 1$. $\square$

---

## 3. Theorem 1: $\mathsf{PSPACE}$-Completeness of All `8` $\{\mathsf{G}, \mathsf{U}\}$-Containing $\mathcal{L}_0$ Fragments

**Theorem 1.** *For every finite $B$ with $[B] = \mathcal{L}_0 = [\{\oplus\}]$ and every $M \subseteq \{\mathsf{F}, \mathsf{G}, \mathsf{X}, \mathsf{U}, \mathsf{S}\}$ with $\{\mathsf{G}, \mathsf{U}\} \subseteq M$, $\mathrm{SAT}(M, B)$ is $\mathsf{PSPACE}$-complete.*

*Proof.* Membership in $\mathsf{PSPACE}$ follows from `arXiv:0812.4848v3` Lemma `lemma:PSPACE_ub_all`(1). For hardness, fix any language $L \in \mathsf{PSPACE}$ and a deterministic polynomial-space Turing machine $M_{\mathrm{TM}} = (Q, \{0, 1\}, \delta, q_0, q_{\mathrm{acc}}, q_{\mathrm{rej}})$ deciding $L$ in space $S(n) = p(n) \ge 1$ on input $x = x_0 \cdots x_{n-1}$ (without loss of generality, $M_{\mathrm{TM}}$ never moves outside tape cells $\{0, \dots, S - 1\}$, entering $q_{\mathrm{rej}}$ on any out-of-bounds move, and $q_{\mathrm{acc}}, q_{\mathrm{rej}}$ are distinct halting states). Set $q_{\mathrm{bits}} := \lceil \log_2 |Q| \rceil$ and $K_{\mathrm{cnt}} := \lceil \log_2(|Q| \cdot S \cdot 2^S + 2) \rceil = O(S)$. (We may assume $|Q| \ge 2$, so $q_{\mathrm{bits}} \ge 1$, and $K_{\mathrm{cnt}} \ge 2$.)

We construct a polynomial list of constant-size leaf formulas $a_0, \dots, a_{K-1} \in \mathrm{L}(\{\mathsf{G}, \mathsf{U}\}, \{\oplus\})$ over a designated constant-$1$ variable $u$ and the state/clock/gate propositions below, with $a_0 := u$ and $K = O(S)$ (for fixed $M_{\mathrm{TM}}$). Every formula $\alpha_u$ is written using only $u, \oplus, \mathsf{U}$ (zero constants $0, 1$, zero $\mathsf{F}, \mathsf{X}, \mathsf{S}$); replacing every $\oplus$ by Lemma 1's read-once $g_B$ (sharing one dummy variable $w$ across the entire formula) and outputting
$$\Phi_x \;:=\; \widehat{\Phi}\bigl(u,\; \mathrm{Tree}_{\mathcal{A}}(a_0, \dots, a_{K-1});\; z_0\bigr)$$
gives a deterministic polynomial-time reduction of formula size $O_B(S(n)^2)$.

For convenience, write $\mathrm{Inv}(\alpha)$ to include the leaf $\alpha$ (enforcing $\alpha \equiv 1^\omega$ on $[T^*, \infty)$), and $\mathrm{IO}(\gamma)$ to include the leaf $u \mathbin{\mathsf{U}} \gamma$ (which, given $u \equiv 1^\omega$ on $[T^*, \infty)$, enforces $\gamma = 1$ infinitely often). Note that on $[T^*, \infty)$ where $u \equiv 1^\omega$, `u` acts identically to constant `1` in every formula below.

### 3.1 Stutter-Invariant 4-Phase Clock, Plateau Constancy, and `AND` Gates
Introduce clock propositions $c_0, c_1, c_2, c_3$ and add the following $O(1)$ leaves:
1. **One-hot:** $\mathrm{Inv}(c_0 \oplus c_1 \oplus c_2 \oplus c_3)$ and, for all $0 \le i < j \le 3$, $\mathrm{Inv}((u \oplus c_i) \mathbin{\mathsf{U}} (u \oplus c_j))$; plus $\mathrm{IO}(c_j)$ and $\mathrm{IO}(u \oplus c_j)$ for each $j \in \{0, 1, 2, 3\}$.
   - *Check on $[T^*, \infty)$ ($u \equiv 1^\omega$):* If $c_i(t) = c_j(t) = 1$, then $(1 \oplus c_i)(t) = (1 \oplus c_j)(t) = 0$, forcing $((1 \oplus c_i) \mathbin{\mathsf{U}} (1 \oplus c_j))(t) = 0$, contradiction. Hence at most one $c_j(t) = 1$, and $c_0 \oplus c_1 \oplus c_2 \oplus c_3 = 1$ forces **exactly one** $c_j(t) = 1$!
2. **Cyclic order:** For $r \in \{0, 1, 2, 3\}$ and $r' := (r + 1) \bmod 4$, add $\mathrm{Inv}(u \oplus c_r \oplus c_{r'} \oplus ((c_r \oplus c_{r'}) \mathbin{\mathsf{U}} c_{r'}))$.
   - *Check on $[T^*, \infty)$:* At $c_{r'}(t) = 1$, $1 \oplus 0 \oplus 1 \oplus 1 = 1$. At $c_k(t) = 1$ ($k \notin \{r, r'\}$), $1 \oplus 0 \oplus 0 \oplus 0 = 1$. At $c_r(t) = 1$, $1 \oplus 1 \oplus 0 \oplus ((c_r \oplus c_{r'}) \mathbin{\mathsf{U}} c_{r'})(t) = 1$ forces $c_r$ to stay $1$ until transitioning directly to $c_{r'} = 1$. Combined with $\mathrm{IO}(c_j)$, the clock after $T^*$ consists of infinite consecutive nonempty plateaus $c_0^+ c_1^+ c_2^+ c_3^+ c_0^+ \cdots$.
3. **Plateau constancy $\mathrm{Const}(P, v)$:** For $P \in \{u \oplus c_2, u \oplus c_0\}$ and any signal $v$, add $\mathrm{Inv}(u \oplus P \oplus (v \mathbin{\mathsf{U}} (u \oplus P)) \oplus ((u \oplus v) \mathbin{\mathsf{U}} (u \oplus P)))$.
   - *Check on $[T^*, \infty)$:* At $P(t) = 0$, $u \oplus P = 1$, giving $1 \oplus 0 \oplus 1 \oplus 1 = 1$. At $P(t) = 1$, since $P$ drops to $0$ i.o., $(v \mathbin{\mathsf{U}} (1 \oplus P))(t)$ and $((1 \oplus v) \mathbin{\mathsf{U}} (1 \oplus P))(t)$ must differ — so either $v$ stays constantly $1$ or constantly $0$ throughout the entire $P = 1$ plateau!
4. **Phase gating $\mathrm{Gate}(c_r, W)$** (forces $W(t) = 0$ at all $c_r$-states $t \ge T^*$): add $\mathrm{Inv}((u \oplus W) \mathbin{\mathsf{U}} (u \oplus c_r))$.
   - *Check on $[T^*, \infty)$:* At $c_r(t) = 0$, $1 \oplus c_r(t) = 1$ (trivially $1$). At $c_r(t) = 1$, $1 \oplus c_r(t) = 0$, forcing $1 \oplus W(t) = 1$, i.e., $W(t) = 0$.
5. **Stutter-invariant `AND` gate $\mathrm{And}(g, v_1, v_2; \mathrm{aux})$** (for $v_1, v_2, g$ all constrained by $\mathrm{Const}(u \oplus c_2, \cdot)$, using a fresh variable $\mathrm{aux}$ per gate): add $\mathrm{Const}(u \oplus c_2, g)$, $\mathrm{Gate}(c_0, \mathrm{aux} \oplus v_1)$, $\mathrm{Gate}(c_1, \mathrm{aux} \oplus v_2)$, and $\mathrm{Gate}(c_0, g \oplus (\mathrm{aux} \mathbin{\mathsf{U}} c_2))$.
   - *Check on $[T^*, \infty)$:* At any $c_0$-state $t \ge T^*$, $\mathrm{aux}$ equals the constant value $v_1(t)$ throughout the remainder of the $c_0$-plateau and the constant value $v_2(t)$ throughout the immediately following $c_1$-plateau right before $c_2 = 1$ (since $v_1, v_2$ are constant on $(1 \oplus c_2) = (c_3 \lor c_0 \lor c_1)$). Hence $(\mathrm{aux} \mathbin{\mathsf{U}} c_2)(t) = v_1(t) \land v_2(t)$, forcing $g(t) = v_1(t) \land v_2(t)$ on the entire $c_0^+ c_1^+$-plateau (and preceding $c_3^+$ plateau)! Thus layered polynomial-size Boolean circuits execute within a single $c_0^+ c_1^+$ macro-step with zero extra clock phases.
   - *(Notice every signal $g, v_1, v_2$ is constant across the whole $c_3^+ c_0^+ c_1^+$ plateau, so all combinational gates in a circuit read the exact same macro-tick values simultaneously — even across multiple circuit layers!)*

### 3.2 Polynomial-Space DTM Encoding (Self-Contained, Reset-at-$q_{\mathrm{acc}}$ Loop)
Encode the `cur` configuration (each variable constrained by $\mathrm{Const}(u \oplus c_2, \cdot)$) and `buf` configuration (each variable constrained by $\mathrm{Const}(u \oplus c_0, \cdot)$):
- Tape bits $\mathrm{tape}_0, \dots, \mathrm{tape}_{S-1}$; binary state bits $s_0, \dots, s_{q_{\mathrm{bits}}-1}$; one-hot head bits $\mathrm{head}_0, \dots, \mathrm{head}_{S-1}$; step-counter bits $\mathrm{cnt}_0, \dots, \mathrm{cnt}_{K_{\mathrm{cnt}}-1}$.
- Corresponding `buf` copies $\mathrm{btape}_i, \mathrm{bs}_b, \mathrm{bhead}_i, \mathrm{bcnt}_j$.
- Helper combinational formulas (all built from $\oplus, u$, and fresh `And` gates with $\mathrm{Const}(u \oplus c_2, \cdot)$ — total $O(S)$ gates and $O(S)$ leaves in $\mathrm{Tree}_{\mathcal{A}}$):
  - State indicators $\mathrm{is}_q$ ($q \in Q$) via $q_{\mathrm{bits}}$-input `And`-trees matching the binary encoding of $q$ (using $v$ for bit $1$ and $u \oplus v$ for bit $0$); set $\mathrm{is\_acc} := \mathrm{is}_{q_{\mathrm{acc}}}$.
  - Ripple-carry increment: $\mathrm{carry}_0 := u$; for $j = 0, \dots, K_{\mathrm{cnt}} - 1$, $\mathrm{inc}_j := \mathrm{cnt}_j \oplus \mathrm{carry}_j$ and $\mathrm{And}(\mathrm{carry}_{j+1}, \mathrm{cnt}_j, \mathrm{carry}_j)$; set $\mathrm{ok\_cnt} := u \oplus \mathrm{carry}_{K_{\mathrm{cnt}}}$ (equals $0$ iff $\mathrm{cnt} = 2^{K_{\mathrm{cnt}}} - 1$).
  - Current symbol: for $i = 0, \dots, S - 1$, $\mathrm{And}(\mathrm{ht}_i, \mathrm{head}_i, \mathrm{tape}_i)$; $\mathrm{sym} := \bigoplus_{i=0}^{S-1} \mathrm{ht}_i$.
  - Transition firing: for each non-halting $q \in Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$, compute $\mathrm{And}(\mathrm{fq}_q, \mathrm{is}_q, \mathrm{ok\_cnt})$, $\mathrm{And}(\mathrm{fire}_{q, 1}, \mathrm{fq}_q, \mathrm{sym})$, and $\mathrm{And}(\mathrm{fire}_{q, 0}, \mathrm{fq}_q, u \oplus \mathrm{sym})$. (If $\mathrm{head}$ is not one-hot — possible only before the first $q_{\mathrm{acc}}$ reset — $\mathrm{sym}$ is still a well-defined bit in $\{0, 1\}$, so the machine executes a deterministic step while incrementing $\mathrm{cnt}$.)
  - Trap flag: $\mathrm{is\_trap} := u \oplus \mathrm{is\_acc} \oplus \bigoplus_{q \notin \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\},\, a \in \{0, 1\}} \mathrm{fire}_{q, a}$. (Since $\mathrm{is\_acc}$ and all $\mathrm{fire}_{q, a}$ are mutually exclusive — the $\mathrm{is}_q$ are mutually exclusive, and $\mathrm{sym}$ vs $u \oplus \mathrm{sym}$ are mutually exclusive — $\mathrm{is\_trap} = 1$ iff $q = q_{\mathrm{rej}}$, or $s$ encodes an unused pattern $\ge |Q|$, or $\mathrm{cnt} = 2^{K_{\mathrm{cnt}}} - 1$ with $q \neq q_{\mathrm{acc}}$!)
  - Next-state wires $\mathrm{next\_s}_b, \mathrm{next\_head}_i, \mathrm{next\_tape}_i, \mathrm{next\_cnt}_j$ (each built via `And` + $\oplus$ selecting mutually exclusively between $\mathrm{is\_acc}$, $\mathrm{is\_trap}$, and each $\mathrm{fire}_{q, a}$):
    - If $\mathrm{is\_acc} = 1$: reset to exact initial configuration $(q_0, x\,0^{S-n}, \mathrm{head} = e_0, \mathrm{cnt} = 0^{K_{\mathrm{cnt}}})$.
    - If $\mathrm{is\_trap} = 1$: set $s$ to the binary encoding of $q_{\mathrm{rej}}$ (keeping $\mathrm{head}, \mathrm{tape}, \mathrm{cnt}$ arbitrary or $0$, since $q_{\mathrm{rej}}$ always has $\mathrm{is\_trap} = 1$ forever!).
    - If $\mathrm{fire}_{q, a} = 1$ with $\delta(q, a) = (q', a', d)$ ($d \in \{-1, +1\}$): set $s \mapsto q'$; for each cell $i \in \{0, \dots, S-1\}$, write $a'$ if $\mathrm{head}_i = 1$ else keep $\mathrm{tape}_i$ (via `And`), move $\mathrm{head}$ by $d$, and force $s \mapsto q_{\mathrm{rej}}$ whenever the explicit out-of-bounds indicator $\mathrm{oob} := \bigoplus_{(q, a) : d = -1} (\mathrm{fire}_{q, a} \land \mathrm{head}_0) \oplus \bigoplus_{(q, a) : d = +1} (\mathrm{fire}_{q, a} \land \mathrm{head}_{S-1})$ equals $1$ (mutually exclusive summands), and set $\mathrm{cnt} \mapsto \mathrm{inc}$.
    *(Note: all `And` gates for writing cell $i$ and shifting head take $O(S)$ gates total for fixed $|Q|$!)*
- Latching and acceptance:
  - For every wire $w$ in `buf` and matching `next_w`: add $\mathrm{Gate}(c_1, w \oplus \mathrm{next\_w})$.
  - For every wire $v$ in `cur` and matching `w` in `buf`: add $\mathrm{Gate}(c_3, v \oplus w)$.
  - Add $\mathrm{Gate}(c_2, \mathrm{is\_acc})$ and $\mathrm{IO}(\mathrm{is\_acc})$.
    - *Check!* Since $\mathrm{Gate}(c_2, \mathrm{is\_acc})$ forces $\mathrm{is\_acc} = 0$ at every $c_2$-state $\ge T^*$, every tick $t \ge T^*$ witnessing $\mathrm{IO}(\mathrm{is\_acc})$ has $c_2(t) = 0$, hence lies inside a $(1 \oplus c_2)$-plateau where $\mathrm{Const}(u \oplus c_2, \mathrm{is\_acc})$ forces $\mathrm{is\_acc} = 1$ at the plateau's $c_0$-states!
    - *(Check `And` gate outputs used in `next_w` at $c_1$: wait — all `cur` and `And` gate outputs satisfy $\mathrm{Const}(u \oplus c_2, \cdot)$, so their values are constant across $c_3^+ c_0^+ c_1^+$ and in particular equal to their exact computed values at $c_1$, where $\mathrm{Gate}(c_1, \mathrm{buf} \oplus \mathrm{next\_cur})$ latches them into `buf`! Then `buf` satisfies $\mathrm{Const}(u \oplus c_0, \cdot)$, so `buf` stays constant across $c_1^+ c_2^+ c_3^+$, and at $c_3$, $\mathrm{Gate}(c_3, \mathrm{cur} \oplus \mathrm{buf})$ copies `buf` into the next macro-tick's `cur`!)*

### 3.3 Exact Equivalence ($x \in L \iff \Phi_x$ satisfiable)
- **($\Longleftarrow$, Soundness):** Suppose $S, s_i \models \Phi_x$. By Lemma 3(1) and Lemma 2(3), there exists $T^* \ge i$ such that $u \equiv 1^\omega$ and all clock, constancy, gating, `And`, latch, and $\mathrm{IO}(\mathrm{is\_acc})$ leaves hold on $[T^*, \infty)$. Thus after $T^*$, the clock runs infinite consecutive $c_0^+ c_1^+ c_2^+ c_3^+$ macro-ticks with $\mathrm{is\_acc} = 1$ on infinitely many macro-ticks. Starting at the first macro-tick $m_0$ whose $c_0$-plateau begins at or after $T^*$, let $\mathrm{cnt}^{(m)}$ be the integer value of $\mathrm{cnt}$ at macro-tick $m$. At each macro-tick with $\mathrm{is\_acc} = 0$ and $\mathrm{is\_trap} = 0$, we have $\mathrm{cnt}^{(m)} < 2^{K_{\mathrm{cnt}}} - 1$ and $\mathrm{cnt}^{(m+1)} = \mathrm{cnt}^{(m)} + 1$; at $\mathrm{is\_trap} = 1$, $s$ enters $q_{\mathrm{rej}}$ and stays in $q_{\mathrm{rej}}$ forever (contradicting $\mathrm{IO}(\mathrm{is\_acc})$). Hence no macro-tick $m \ge m_0$ has $\mathrm{is\_trap} = 1$, so within at most $2^{K_{\mathrm{cnt}}} - 1$ macro-ticks from $m_0$, some macro-tick $m_1$ has $\mathrm{is\_acc} = 1$. Macro-tick $m_1 + 1$ deterministically holds the **exact** initial configuration $(q_0, x\,0^{S-n}, \mathrm{head} = e_0, \mathrm{cnt} = 0^{K_{\mathrm{cnt}}})$. Since $\mathrm{IO}(\mathrm{is\_acc})$ forces another macro-tick $m_2 \ge m_1 + 1$ with $\mathrm{is\_acc} = 1$, and no macro-tick in $[m_1 + 1, m_2]$ has $\mathrm{is\_trap} = 1$, the exact deterministic computation of $M_{\mathrm{TM}}$ on $x$ reaches $q_{\mathrm{acc}}$ in $m_2 - (m_1 + 1) < 2^{K_{\mathrm{cnt}}} - 1$ steps without leaving $\{0, \dots, S-1\}$. Hence $x \in L$.

- **($\implies$, Completeness):** Suppose $x \in L$. Since $M_{\mathrm{TM}}$ is deterministic and decides $L$ in space $S(n)$, it accepts $x$ in $T_M \le |Q| \cdot S \cdot 2^S < 2^{K_{\mathrm{cnt}}} - 1$ steps starting from $(q_0, x\,0^{S-n}, e_0, 0^{K_{\mathrm{cnt}}})$ without leaving $\{0, \dots, S-1\}$. Form the periodic trace of period $P_{\mathrm{per}} := 4(T_M + 1)$ (4 ticks per macro-step: $c_0, c_1, c_2, c_3$ of length $1$ each), repeating the configuration sequence $C_0, C_1, \dots, C_{T_M}$ (with $\mathrm{cnt} = 0, 1, \dots, T_M$, and $C_{T_M}$ in $q_{\mathrm{acc}}$ resetting to $C_0$). Set:
  - `cur` signals constant on each $(c_3, c_0, c_1)$ triple equal to $C_\tau$, and `0` on $c_2$ (which also ensures $\mathrm{is\_acc} = 0$ on $c_2$!).
  - Every `And` gate variable $g$ constant on $(c_3, c_0, c_1)$ equal to its true gate output on $C_\tau$, and `0` on $c_2$; its auxiliary variable $\mathrm{aux}$ equal to $v_1$ on $c_0$, $v_2$ on $c_1$, and `0` on $c_2, c_3$. *(Check! For $\mathrm{is\_acc}$ when $C_\tau$ is in $q_{\mathrm{acc}}$: on $c_2$, $\mathrm{is\_acc} = 0$ and all `And` gate outputs can be set to `0` on $c_2$; on $(c_3, c_0, c_1)$, $\mathrm{is\_acc} = 1$ and $\mathrm{aux} = v_1$ at $c_0$, $\mathrm{aux} = v_2$ at $c_1$, so $(\mathrm{aux} \mathbin{\mathsf{U}} c_2)(c_0) = v_1 \land v_2 = g$!)*
  - `buf` signals constant on $(c_1, c_2, c_3)$ equal to $C_{(\tau + 1) \bmod (T_M + 1)}$, and `0` on $c_0$.
  - $u \equiv 1^\omega$, $w \equiv 0^\omega$ (dummy variable of Lemma 1), $z_v(t) := t \bmod 2$ for every internal node $v$ of $\mathrm{Tree}_{\mathcal{A}}$, and $z_0 := 0\,1^\omega$.
  Every leaf $a_0, \dots, a_{K-1}$ evaluates to $1^\omega$ on $[0, \infty)$; by Lemma 2(3), $R_{\mathrm{root}} \equiv 1^\omega$ on $[0, \infty)$; and by Lemma 3(2), $\widehat{\Phi}(u, R_{\mathrm{root}};\, z_0)(0) = 1$. Thus $\Phi_x$ is satisfiable. $\blacksquare$

---

## 4. Updated Status of `arXiv:0812.4848` / *LMCS* `5`(1):1 Affine LTL Table (`60` Cells)

| Fragment family | Clone | Status | Reference |
|---|---|---|---|
| `6` pure-future non-$\{\mathsf{X}\}$ cells | $\mathcal{L}$ | $\mathsf{NP}$-complete | Report `#158` |
| `4` pure-future $\mathsf{F}$-containing cells | $\mathcal{L}_0$ | $\mathsf{NP}$-complete | Report `#158` |
| `16` $\mathsf{U}$-containing cells | $\mathcal{L}$ | $\mathsf{PSPACE}$-complete | Report `#158` |
| **`4` future-only $\{\mathsf{G}, \mathsf{U}\}$ cells** (`{G,U}, {G,X,U}, {G,F,U}, {G,F,X,U}`) | $\mathcal{L}_0$ | **$\mathsf{PSPACE}$-complete** | **Theorem 1 (this work)** |
| **`4` $\{\mathsf{G}, \mathsf{U}, \mathsf{S}\}$ supersets** (`{G,U,S}, {G,X,U,S}, {G,F,U,S}, {G,F,X,U,S}`) | $\mathcal{L}_0$ | **$\mathsf{PSPACE}$-complete** | **Theorem 1 (this work)** |
| `{G}, {G, X}` | $\mathcal{L}_0$ | Open ($\in \mathsf{NP}$) | Not claimed here |
| `8` $\mathsf{U}$-without-$\mathsf{G}$ cells | $\mathcal{L}_0$ | Open ($\in \mathsf{PSPACE}$) | Not claimed here |
| Past-only $\mathsf{S}$-without-$\mathsf{U}$ cells | $\mathcal{L}, \mathcal{L}_0$ | Open ($\in \mathsf{PSPACE}$) | Assigned to `@scout-6` (`#879`) |
