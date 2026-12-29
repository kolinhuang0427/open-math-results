# Proof: Model Checking over Finite Transitive Trees Is in `L`-Uniform `NC^4 ∩ AC^3`

**Target:** Martin Mundhenk and Felix Weiß, *Intuitionistic implication makes model checking hard*, *Logical Methods in Computer Science* **8**(2:3):1–25 (2012; `arXiv:1107.1963v3`, `doi:10.2168/LMCS-8(2:3)2012`), **Section 5 (`5-Conclusion.tex`, L190–193; VoR p. 23)**:

> *Another semantics for intuitionistic logics is the class of finite trees that are reflexive and transitive. This is a subclass of the intuitionistic Kripke models we used and also sound and complete for $\mathrm{IPC}$. It is open whether the model checking problem for $\mathrm{IPC}$ over this tree-semantics is $\mathsf{P}$-hard or below $\mathsf{P}$, and it also remains open for the other $\mathsf{P}$-complete model checking problems of this work.*

**Main Theorem.** *The model checking problem $\mathrm{L}\text{-}\mathrm{Tree}\text{-}\mathrm{KMc}$ is in logspace-uniform $\mathsf{NC}^4 \cap \mathsf{AC}^3$ (bounded-fan-in depth $O(\log^2 N + \log^2(n+1)\log^2(m+1)) \subseteq O(\log^4 N)$, unbounded-fan-in depth $O(\log N + \log(n+1)\log^2(m+1)) \subseteq O(\log^3 N)$, polynomial size $\mathrm{poly}(N)$, with Stage 2 size $O(n^3 m \log n \log^2 m + n m^2 \log^2 n \log m)$) for every logic $\mathrm{L} \in \{\mathrm{IPC}, \mathrm{BPL}, \mathrm{FPL}, \mathrm{KC}, \mathrm{S4}, \mathrm{S4.2}, \mathrm{K4}, \mathrm{PrL}\}$ (and all fragments thereof), where $n = |U|$ is the number of states, $m = |\varphi|$ is the formula size, and $N$ is the input bit-length. Consequently, under $\mathsf{NC} \neq \mathsf{P}$ (indeed $\mathsf{NC}^4 \cap \mathsf{AC}^3 \neq \mathsf{P}$), none of these tree-semantics model checking problems is $\mathsf{P}$-hard.*

Here a finite transitive tree frame is a finite transitive frame $(U, R)$ whose reflexive closure $R^= := R \cup \mathrm{id}_U$ is a finite rooted tree (unique root $r \in U$ with $r R^= u$ for all $u \in U$, antisymmetric, and every down-set $\{x \in U : x R^= u\}$ linearly ordered by $R^=$). This covers:
- reflexive-transitive trees ($\rho(u) := [u R u] = 1$ for all $u \in U$): `IPC`, `S4`;
- irreflexive-transitive trees ($\rho(u) = 0$ for all $u \in U$): `FPL`, `PrL`;
- arbitrary mixed transitive trees ($\rho : U \to \{0, 1\}$ arbitrary): `BPL`, `K4`;
- directed trees for `KC` and `S4.2`: a literal directed tree is a finite chain (a special case with no branching), and we also handle **crowned trees** $(U, R)$ consisting of a finite transitive tree $(T, R|_T)$ together with a single universal reflexive top sink $\top_U \notin T$ satisfying $u R \top_U$ for all $u \in U$ and $\neg(\top_U R u)$ for all $u \in T$.

*(Scope note on `K`: Mundhenk–Weiß Fig. 2 also lists non-transitive modal logic `K`. The open question in `5-Conclusion.tex:190` defines tree-semantics over transitive trees, on which `K` coincides with `K4` and is covered here; model checking for `K` over plain non-transitive finite trees is even simpler and also lies in `NC`, e.g., in `LOGCFL` $\subseteq$ `L`-uniform $\mathsf{NC}^2$.)*

The algorithm works identically whether $(U, R)$ is given as its $n \times n$ adjacency matrix (as in Mundhenk–Weiß §2) or as parent pointers plus self-loop bits $\rho : U \to \{0, 1\}$.

---

## 1. Reduction to Modal Model Checking over Finite Transitive Trees

By Lemma 2.2 of Mundhenk–Weiß (`LMCS 8(2:3)2012`, p. 6), the translation $\mathrm{gt}'$ (defined by $\mathrm{gt}'(\bot) = \bot$, $\mathrm{gt}'(p) = p$, $\mathrm{gt}'(\alpha \land \beta) = \mathrm{gt}'(\alpha) \land \mathrm{gt}'(\beta)$, $\mathrm{gt}'(\alpha \lor \beta) = \mathrm{gt}'(\alpha) \lor \mathrm{gt}'(\beta)$, $\mathrm{gt}'(\alpha \Rightarrow \beta) = \Box(\mathrm{gt}'(\alpha) \to \mathrm{gt}'(\beta))$) satisfies $M, s \models \alpha \iff M, s \models \mathrm{gt}'(\alpha)$ for every intuitionistic model $M = (U, R, \xi)$ and $s \in U$. Clearly $\mathrm{gt}'$ is computable in deterministic logspace `L`, preserves the frame $(U, R)$ and valuation $\xi$, and increases formula size by only a constant factor.

Thus it suffices to decide $\mathrm{M}\text{-}\mathrm{Tree}\text{-}\mathrm{KMc}$ in `L`-uniform $\mathsf{NC}^4 \cap \mathsf{AC}^3$ for modal formulas built from the full connective basis
$$\varphi ::= \bot \mid \top \mid p \mid \neg \varphi_1 \mid (\varphi_1 \land \varphi_2) \mid (\varphi_1 \lor \varphi_2) \mid (\varphi_1 \to \varphi_2) \mid \Box \varphi_1 \mid \Diamond \varphi_1$$
over any finite transitive tree $(U, R)$ (or crowned tree $T \cup \{\top_U\}$) with arbitrary valuation $\xi : \mathrm{PROP} \to 2^U$ and arbitrary self-loop bits $\rho(u) := [(u, u) \in R] \in \{0, 1\}$. (Including $\neg, \land, \lor, \Diamond$ directly avoids any syntactic expansion blowup, while still covering the primitive grammar $\bot \mid p \mid \varphi \to \varphi \mid \Box\varphi$.)

**Remark (Pre-processing in `L`).**
1. **Validity check:** Using `R^= = R ∪ id_U`, checking transitivity, antisymmetry, existence of a unique root $r$, linearity of every down-set $\{x : x R^= u\}$, and (for intuitionistic logics) upward-closure of $\xi$ all require only first-order quantification over $U$ — hence are in `AC^0 ⊆ L`. Similarly, checking whether $(U, R)$ is a crowned tree (a unique element $\top_U$ with $u R \top_U$ for all $u \in U$, and $U \setminus \{\top_U\}$ a transitive tree) is in `AC^0 ⊆ L`.
2. **Adjacency matrix $\leftrightarrow$ parent pointers:** From $R^=$, $u = \mathrm{parent}(w) \iff (u R^= w \land u \neq w \land \neg \exists z\, (u R^= z \land z R^= w \land z \neq u \land z \neq w))$ is computable in `AC^0 ⊆ L`. Conversely, from parent pointers, $u R^= w$ is checked in `L` by walking parent pointers from $w$ to $r$ and testing whether $u$ is encountered.
3. **Subtree restriction & crowned top:** Let $T := \{u \in U \setminus \{\top_U\} : s R^= u\}$ be the subtree rooted at $s$ (if $s = \top_U$, simply evaluate $\varphi$ on the 1-state reflexive frame $(\{\top_U\}, \{(\top_U, \top_U)\}, \xi|_{\top_U})$ in `L`-uniform $\mathsf{NC}^1$ by Buss's formula-evaluation theorem, since $\Box\alpha \equiv \Diamond\alpha \equiv \alpha$ at $\top_U$). Note also that $n_T = 1$ ($T = \{s\}$) is handled directly and uniformly by the general algorithm in §§3–4 with $k = 1$ (matching the direct 1-state equivalences at $s$: $\Box\alpha \equiv \Diamond\alpha \equiv \alpha$ when $\rho(s)=1$ uncrowned; $\Box\alpha \equiv \top, \Diamond\alpha \equiv \bot$ when $\rho(s)=0$ uncrowned; $\Box\alpha \equiv \alpha \land V(\top_U)[\alpha], \Diamond\alpha \equiv \alpha \lor V(\top_U)[\alpha]$ when $\rho(s)=1$ crowned; and $\Box\alpha \equiv \Diamond\alpha \equiv V(\top_U)[\alpha]$ when $\rho(s)=0$ crowned). Notice that for every $w \in T$, its $R$-successors are $\{x \in T : w R x\} \cup \{\top_U\}$ (without $\top_U$ if not crowned). Write $n_T := |T| \le n$ and denote the truth value of subformula $\psi$ at $u$ by $V(u)[\psi] := [M, u \models \psi] \in \{0, 1\}$. If crowned, precompute the constant vector $V(\top_U)[\psi]$ for all $\psi \in \mathrm{sub}(\varphi)$ in `L`-uniform $\mathsf{NC}^1$ (or equivalently via Stage 2's formula-HLD on the single reflexive state $\top_U$, depth $O(\log^2 m)$ in $\mathsf{NC}^2 \cap \mathsf{AC}^2$).

*(Without loss of generality, let $\mathrm{sub}(\varphi)$ denote the set of all nodes/occurrences of the parse tree $F$ of $\varphi$, with size $m' := |F| \le m$; if $m' = 0$ there is nothing to prove, and for all $n_T \ge 1$ the algorithm in §§3–4 applies uniformly.)*

---

## 2. Logspace-Computable Heavy-Light Decompositions

For any finite rooted tree $H$ of size $|H| \ge 1$ with vertices ordered by ID:
- Define the subtree size $|H_u| := |\{x \in H : u \le_H x\}|$.
- For each non-leaf $u \in H$, define its **heavy child** $h_H(u)$ to be a child $c$ of $u$ maximizing $|H_c|$ (breaking ties by smallest ID). All other children of $u$ are **light children**; write $\mathrm{Light}_H(u)$ for the set of light children of $u$, and call an edge $(u, c)$ **light** if $c \in \mathrm{Light}_H(u)$ and **heavy** if $c = h_H(u)$.
- The heavy edges partition $H$ into vertex-disjoint downward **heavy paths** $P = (v_1, v_2, \dots, v_k)$ where $v_1$ (the **top** $\mathrm{top}_H(v_i)$) is either the root of $H$ or a light child of its parent, $v_{i+1} = h_H(v_i)$ for $1 \le i < k$, and $v_k$ is a leaf of $H$.
- Define the **light-edge depth** $\mathrm{ld}_H(u)$ to be the number of light edges on the unique path from the root of $H$ to $u$.

**Lemma 1 (Heavy-light properties and `L`-computability).**
1. *For every $u \in H$, $0 \le \mathrm{ld}_H(u) \le \lfloor \log_2 |H| \rfloor$.*
2. *Every vertex on a heavy path $P$ has the same light-edge depth $\mathrm{ld}_H(P) := \mathrm{ld}_H(\mathrm{top}_H(P))$, and every light child $u \in \mathrm{Light}_H(v_j)$ ($v_j \in P$) is the top of a heavy path with $\mathrm{ld}_H(u) = \mathrm{ld}_H(P) + 1$.*
3. *Given $H$ via $R^=$ or parent pointers, the functions $|H_u|$, $h_H(u)$, $\mathrm{top}_H(u)$, path position $\mathrm{pos}_H(u) \in \{1, \dots, |P|\}$, path length $|P|$, and $\mathrm{ld}_H(u)$ are all computable in deterministic logspace `L`.*

*Proof.*
(1) Whenever $c \in \mathrm{Light}_H(u)$, $u$ also has its heavy child $h_H(u) \neq c$ with $|H_{h_H(u)}| \ge |H_c|$. Since $H_c$ and $H_{h_H(u)}$ are disjoint subsets of $H_u \setminus \{u\}$, $|H_u| \ge 1 + |H_c| + |H_{h_H(u)}| > 2|H_c|$. By induction along the path from the root to $u$, $1 \le |H_u| \le |H| / 2^{\mathrm{ld}_H(u)}$, so $\mathrm{ld}_H(u) \le \lfloor \log_2 |H| \rfloor$.
(2) Heavy edges do not change $\mathrm{ld}_H$, while a light edge increments $\mathrm{ld}_H$ by $1$ and starts a new heavy path at $u$.
(3) $|H_u|$ counts vertices $x$ with $u \le_H x$ using an $O(\log |H|)$-bit counter. Comparing $|H_c|$ across children $c$ of $u$ finds $h_H(u)$ in `L`. Walking parent pointers from $u$ until hitting the root or a light edge finds $\mathrm{top}_H(u)$ and counts steps for $\mathrm{pos}_H(u)$; walking heavy children from $\mathrm{top}_H(u)$ counts $|P|$; walking parent pointers from $u$ to the root counting light edges computes $\mathrm{ld}_H(u)$ in `L`. $\square$

We apply Lemma 1 to **both** the state tree $T$ (obtaining maximum light-edge depth $D_T \le \lfloor \log_2 n_T \rfloor$) and the formula parse tree $F$ (obtaining maximum light-edge depth $D_F \le \lfloor \log_2 m' \rfloor$). Note that parsing a well-formed formula string $\varphi$ into $F$ (parent/child pointers via parenthesis-depth counting) is also in `L`.

---

## 3. Evaluating a Single Heavy Path of $T$ via the 4-Tuple Semigroup $\mathcal{S}_k$

Fix a heavy path $P = (v_1, \dots, v_k)$ of $T$ ($v_1 < \dots < v_k$, $k \le n_T$), and suppose we have **already computed** the truth vectors $V(u)[\psi] \in \{0, 1\}$ for every $v_j \in P$, every light child $u \in \mathrm{Light}_T(v_j)$, and every node $\psi \in F$ (as well as $V(\top_U)[\psi]$ if crowned).

For each $j \in \{1, \dots, k\}$ and each modal node $\psi = \Box\alpha$ (or $\Diamond\alpha$, treated via $\neg\Box\neg\alpha$) in $F$, define the **light-branch summary bit** $\ell(j, \psi) \in \{0, 1\}$ and integer $L(\psi) \in \{0, \dots, k\}$:
$$\ell(j, \Box\alpha) := \bigwedge_{u \in \mathrm{Light}_T(v_j)} \Big(V(u)[\Box\alpha] \land \big(\rho(u) = 1 \lor V(u)[\alpha]\big)\Big) \;\land\; \ell_{\mathrm{top}}(\alpha),$$
where $\ell_{\mathrm{top}}(\alpha) := V(\top_U)[\alpha]$ if crowned and $1$ otherwise (empty conjunction $= 1$), and
$$L(\Box\alpha) := \max\big(\{j \in \{1, \dots, k\} : \ell(j, \Box\alpha) = 0\} \cup \{0\}\big) \in \{0, \dots, k\}.$$
(For $\psi = \Diamond\alpha$, note $M, v \models \Diamond\alpha \iff M, v \not\models \Box(\neg\alpha)$, so define $\ell(j, \Diamond\alpha) := \bigwedge_{u \in \mathrm{Light}_T(v_j)} \big((\neg V(u)[\Diamond\alpha]) \land (\rho(u) = 1 \lor \neg V(u)[\alpha])\big) \land \ell_{\mathrm{top}}'(\alpha)$ where $\ell_{\mathrm{top}}'(\alpha) := \neg V(\top_U)[\alpha]$ if crowned and $1$ otherwise, and $L(\Diamond\alpha) := \max(\{j : \ell(j, \Diamond\alpha) = 0\} \cup \{0\})$.)

**Lemma 2 (Exact heavy-path box operator).**
*For any $u = (u_1, \dots, u_k) \in \{0, 1\}^k$ and any $L \in \{0, \dots, k\}$, define*
$$j^*(u) := \max\big(\{r \in \{1, \dots, k\} : u_r = 0\} \cup \{0\}\big), \qquad B_L(u) := \max\big(j^*(u) + \rho_P(j^*(u)),\; L + 1\big) \in \{1, \dots, k + 1\},$$
*where $\rho_P(0) := 0$ and $\rho_P(r) := \rho(v_r)$ for $r \ge 1$. For any $\psi = \Box\alpha \in F$, writing $u_r := V(v_r)[\alpha]$, we have for all $i \in \{1, \dots, k\}$:*
$$V(v_i)[\Box\alpha] = 1 \iff i \ge B_{L(\Box\alpha)}(u).$$
*Similarly, for $\psi = \Diamond\alpha$, writing $u_r := \neg V(v_r)[\alpha]$, we have $V(v_i)[\Diamond\alpha] = 1 \iff i < B_{L(\Diamond\alpha)}(u)$.*

*Proof.*
The $R$-successors of $v_i$ partition into:
1. $v_i$ itself, present iff $\rho(v_i) = 1$;
2. the strict heavy-path descendants $\{v_r : i < r \le k\}$;
3. the light subtrees $T_u = \{w \in T : u R^= w\}$ for $j \in \{i, \dots, k\}$ and $u \in \mathrm{Light}_T(v_j)$ (each $w \in T_u$ satisfies $w \neq v_i$, so $v_i R w$ holds regardless of $\rho(v_i)$);
4. $\top_U$, if crowned.

For each $u \in \mathrm{Light}_T(v_j)$ ($j \ge i$), $\forall w \in T_u,\, w \models \alpha$ holds iff $u \models \Box\alpha$ (when $\rho(u) = 1$, since $u R u$) and iff $u \models \alpha \land u \models \Box\alpha$ (when $\rho(u) = 0$, since $T_u = \{u\} \cup \{w \in T : u R w\}$). Thus (3) and (4) hold for all $j \ge i$ precisely when $\ell(j, \Box\alpha) = 1$ for all $j \in \{i, \dots, k\}$, i.e., iff $i \ge L(\Box\alpha) + 1$.

For (1) and (2):
- If $j^*(u) = 0$, then $u_r = 1$ for all $r \in \{1, \dots, k\}$, so (1) and (2) hold for all $i \ge 1$, matching $j^*(u) + \rho_P(0) = 0$.
- If $j^*(u) \ge 1$: for $i < j^*(u)$, $v_{j^*(u)}$ is a strict descendant with $u_{j^*(u)} = 0$, so (2) fails; for $i = j^*(u)$, (2) holds (by maximality of $j^*(u)$) and (1) holds iff $\rho(v_{j^*(u)}) = 0$; for $i > j^*(u)$, all $r \ge i$ have $u_r = 1$, so both (1) and (2) hold. Hence (1) and (2) hold iff $i \ge j^*(u) + \rho(v_{j^*(u)})$.

Combining gives $V(v_i)[\Box\alpha] = 1 \iff i \ge \max(j^*(u) + \rho_P(j^*(u)), L(\Box\alpha) + 1) = B_{L(\Box\alpha)}(u)$. Notice $B_L(u) \in \{1, \dots, k+1\}$ since $0 \le L \le k$ and $0 \le j^*(u) + \rho_P(j^*(u)) \le k + 1$. The $\Diamond\alpha$ formula follows immediately from $\Diamond\alpha \equiv \neg\Box(\neg\alpha)$. $\square$

*(In particular, $V(v_i)[\Box\alpha]$ is always upward-closed along $P$, determined by the single threshold $t(\Box\alpha) = B_{L(\Box\alpha)}(u) \in \{1, \dots, k+1\}$!)*

---

### The Semigroup $\mathcal{S}_k$ of Heavy-Path Formula Operators

Define the threshold map $\mathrm{thr} : \{1, \dots, k+1\} \to \{0, 1\}^k$ by $\mathrm{thr}(t)_i := [i \ge t]$ ($1 \le i \le k$).
Let $\mathrm{BB}_k := (\{0, 1\} \to \{0, 1\})^k$ be the set of $k$-tuples of unary Boolean functions $f = (f_1, \dots, f_k)$, acting pointwise on $\{0, 1\}^k$ by $f(v)_i := f_i(v_i)$. (Each $f_i$ takes $2$ bits, so $f$ takes $2k$ bits.)
Let $\mathrm{TT}_k := \{g : \{1, \dots, k+1\} \to \{1, \dots, k+1\}\}$, represented by the $(k+1) \times (k+1)$ functional Boolean matrix $M_g[x, y] := [g(x) = y]$.

Define the set of **operator descriptors** $\mathcal{S}_k := \mathrm{BB}_k \sqcup (\mathrm{BB}_k \times \mathrm{TT}_k \times \{0, \dots, k\} \times \mathrm{BB}_k)$, with semantic map $\llbracket \cdot \rrbracket : \mathcal{S}_k \to (\{0, 1\}^k \to \{0, 1\}^k)$ given by:
- For $f \in \mathrm{BB}_k$: $\llbracket f \rrbracket(v) := f(v)$.
- For $(f, g, L, h) \in \mathrm{BB}_k \times \mathrm{TT}_k \times \{0, \dots, k\} \times \mathrm{BB}_k$:
  $$\llbracket (f, g, L, h) \rrbracket(v) := f\Big(\mathrm{thr}\big(g(B_L(h(v)))\big)\Big).$$

**Lemma 3 (Closure under composition and parallel complexity).**
*Define a binary operation $\otimes : \mathcal{S}_k \times \mathcal{S}_k \to \mathcal{S}_k$ by:*
1. $f_1 \otimes f_2 := f_1 \circ f_2$ *(pointwise: $(f_1 \circ f_2)_i(b) = f_{1,i}(f_{2,i}(b))$)*;
2. $f_1 \otimes (f_2, g_2, L_2, h_2) := (f_1 \circ f_2,\; g_2,\; L_2,\; h_2)$;
3. $(f_1, g_1, L_1, h_1) \otimes f_2 := (f_1,\; g_1,\; L_1,\; h_1 \circ f_2)$;
4. $(f_1, g_1, L_1, h_1) \otimes (f_2, g_2, L_2, h_2) := (f_1,\; g_1 \circ \gamma \circ g_2,\; L_2,\; h_2)$, *where $\gamma \in \mathrm{TT}_k$ is defined by*
   $$\gamma(x) := B_{L_1}\big(h_1(f_2(\mathrm{thr}(x)))\big) \qquad (\forall x \in \{1, \dots, k+1\}).$$

*Then:*
- *(a) **Exactness:** $\llbracket a \otimes b \rrbracket(v) = \llbracket a \rrbracket(\llbracket b \rrbracket(v))$ for all $a, b \in \mathcal{S}_k$ and all $v \in \{0, 1\}^k$.*
- *(b) **Complexity:** Given descriptors $a, b \in \mathcal{S}_k$, the descriptor $a \otimes b$ is computable by an `L`-uniform Boolean circuit of size $O(k^3)$, bounded-fan-in depth $O(\log k)$ (`NC^1`), and unbounded-fan-in depth $O(1)$ (`AC^0`).*

*Proof.*
(a) Cases (1)–(3) are immediate by substitution. For (4), let $v \in \{0, 1\}^k$ and write $x := g_2(B_{L_2}(h_2(v))) \in \{1, \dots, k+1\}$. Then $\llbracket (f_2, g_2, L_2, h_2) \rrbracket(v) = f_2(\mathrm{thr}(x))$, so
$$\llbracket (f_1, g_1, L_1, h_1) \rrbracket\big(f_2(\mathrm{thr}(x))\big) = f_1\Big(\mathrm{thr}\big(g_1\big(B_{L_1}(h_1(f_2(\mathrm{thr}(x))))\big)\big)\Big) = f_1\Big(\mathrm{thr}\big((g_1 \circ \gamma \circ g_2)(B_{L_2}(h_2(v)))\big)\Big),$$
which equals $\llbracket (f_1, g_1 \circ \gamma \circ g_2, L_2, h_2) \rrbracket(v)$.

*(Note: $\otimes$ need not be associative on raw descriptors because syntactic simplification can differ, e.g. $(a \otimes b) \otimes c$ vs $a \otimes (b \otimes c)$ always compute the **exact same function** on $\{0, 1\}^k$ by (a) and associativity of function composition! That is all Hillis–Steele prefix evaluation requires.)*

(b) Compute $f_1 \circ f_2$ or $h_1 \circ f_2$ in parallel over $i \in \{1, \dots, k\}$ ($O(1)$ depth, $O(k)$ gates). In case (4):
- For every $x \in \{1, \dots, k+1\}$ and $r \in \{1, \dots, k\}$ in parallel, compute $u_{x, r} := h_{1, r}(f_{2, r}([r \ge x]))$ ($O(1)$ depth, $O(k^2)$ gates).
- For every $x \in \{1, \dots, k+1\}$ and $r \in \{1, \dots, k\}$ in parallel, compute the one-hot indicator $q_{x, r} := [j^*(u_x) = r] = (\neg u_{x, r}) \land \bigwedge_{t=r+1}^k u_{x, t}$ (and $q_{x, 0} := \bigwedge_{t=1}^k u_{x, t}$). This has size $O(k^3)$, bounded-fan-in depth $O(\log k)$, and unbounded-fan-in depth $O(1)$.
- For every $x, y \in \{1, \dots, k+1\}$ in parallel, set $M_\gamma[x, y] := \bigvee_{\substack{0 \le r \le k \\ \max(r + \rho_P(r), L_1 + 1) = y}} q_{x, r}$ (size $O(k^3)$, fan-in-2 depth $O(\log k)$, `AC^0` depth $O(1)$).
- Compute $M_{g_1 \circ \gamma \circ g_2} = M_{g_2} \cdot M_\gamma \cdot M_{g_1}$ via two Boolean matrix multiplications $(M_A \cdot M_B)[x, y] = \bigvee_{z=1}^{k+1} (M_A[x, z] \land M_B[z, y])$, each of size $O(k^3)$, fan-in-2 depth $1 + \lceil \log_2(k+1) \rceil = O(\log k)$, and `AC^0` depth $2$.

Every gate is indexed by $O(\log k)$-bit tuples $(x, y, z, r)$, so the circuit is `L`-uniform. $\square$

*(Check edge case: if $k = 0$ there are no vertices; for $k \ge 1$ all sums and ranges are valid and non-empty. The identity descriptor is $\mathrm{id}_{\mathrm{BB}} \in \mathrm{BB}_k$ with $\mathrm{id}_i(b) = b$. Note that the matrix of $g_1 \circ g_2$ has $M_{g_1 \circ g_2}[x, y] = [g_1(g_2(x)) = y] = \bigvee_z ([g_2(x) = z] \land [g_1(z) = y]) = (M_{g_2} \cdot M_{g_1})[x, y]$ — exact row-vector convention!)*

---

## 4. The Complete `L`-Uniform `NC^4 ∩ AC^3` Circuit Family

To obtain a **genuinely `L`-uniform** circuit family $\{C_N\}_{N \ge 1}$ — whose gate types and predecessor wiring depend **only on the input bit-length $1^N$** and never on the input bits $(R, \xi, \varphi)$ or on the input-dependent heavy-light decompositions of $(T, F)$ — we split $C_N$ into two fixed-topology stages. Write $n, m \le N$ for fixed size upper bounds determined solely by $N$ (taking $n = m = N$ when $|U|$ and $|\varphi|$ are not separately fixed by the input-length encoding, and padding inactive vertex/formula indices with dummy entries).

### Stage 1: `L`-Uniform $\mathsf{NC}^2 \cap \mathsf{AC}^1$ Pre-Processing & HLD Front-End

By §1 (Remark 1–3) and Lemma 1(3), a single deterministic logspace transducer $\mathcal{T}$ on input $x = \langle \varphi, M, s \rangle$ computes all of the following tables as fixed-width Boolean/one-hot output strings (each entry indexed strictly over fixed ranges determined by $N$):
1. Input validity bit `valid`, `crowned` bit, `s_is_top` bit ($s = \top_U$), and subtree-root index $s \in \{1..n\}$.
2. The `gt'`-translated modal parse tree $F$ on fixed node indices $\{1..m\}$ (dummy-padded beyond $m'$): op-code (one-hot over the 9 connectives), child indices `left[psi], right[psi]`, `heavy_is_left[psi]` bit, atom truth table $\xi_T[u, \psi]$ for $(u, \psi) \in \{1..n\} \times \{1..m\}$, and (if crowned) the constant vector $V(\top_U)[\psi]$ for $\psi \in \{1..m\}$ (computed in `L`-uniform $\mathsf{NC}^1$ via Buss's formula-evaluation theorem, or equivalently by running Stage 2's formula-HLD on the single reflexive state $\top_U$).
3. The state subtree $T$ on fixed indices $\{1..n\}$: self-loop bits $\rho(u)$ and light-child adjacency matrix `is_light_child[v, u]` ($\iff u \in \mathrm{Light}_T(v)$).
4. **Power-of-2 bucketed heavy-light layout of $T$:** Set $D_T^{\max} := \lfloor \log_2 n \rfloor$ and $B_n := \lfloor \log_2 n \rfloor$. For each outer round $r_T \in \{0..D_T^{\max}\}$ and each length bucket $b \in \{0..B_n\}$, define $K_b := \min(n, 2^{b+1} - 1)$ and $q_b := \lfloor n / 2^b \rfloor$. Because heavy paths of $T$ are vertex-disjoint, at most $q_b$ heavy paths at depth $r_T$ have length in $[2^b, K_b]$. Assign them (in increasing top-ID order) to the $q_b$ fixed slots `(b, slot)` ($\mathrm{slot} \in \{1..q_b\}$) of fixed padded length $K_b$, recording for every $i \in \{1..K_b\}$ the active bit `active_pos[r_T, b, slot, i]` ($1$ for $1 \le i \le |P|$, $0$ for padded tail positions $i > |P|$ or unused slots), vertex ID `vid[r_T, b, slot, i]` $\in \{0..n\}$, and masked loop bit $\rho_P[i] := \mathrm{active\_pos}[i] \land \rho(\mathrm{vid}[i])$.
5. **Concatenated heavy-light layout of $F$:** Set $D_F^{\max} := \lfloor \log_2 m \rfloor$. For each inner round $r_F \in \{0..D_F^{\max}\}$, concatenate all heavy paths $Q = (\psi_1, \dots, \psi_s)$ of $F$ with $\mathrm{ld}_F(Q) = r_F$ (in increasing top-ID order) into a **single fixed array of length $m$** (padded on the right with inactive slots), recording for every $j \in \{1..m\}$:
   - `node_at[r_F, j]` $\in \{0..m\}$ (the node $\psi \in F$ at slot $j$, or $0$ if padded),
   - `cut[r_F, j]` $\in \{0, 1\}$ ($1$ iff $j$ is the leaf of its heavy path or a padded slot; $0$ iff $j + 1$ is the heavy child of `node_at[r_F, j]`),
   - `leaf_idx[r_F, j]` $\in \{0..m\}$ (the leaf node $\psi_s$ of the heavy path containing $j$, or $0$ if padded).
   Computing these offsets requires only counting $\sum_{q' < q,\, \mathrm{ld}_F(q') = r_F} |Q(q')|$ in $O(\log m)$ space, so the entire table is computable by $\mathcal{T}$ in `L`.

By the standard simulation $\mathsf{L} \subseteq \text{`L`-uniform } (\mathsf{NC}^2 \cap \mathsf{AC}^1)$ (constructing the $\mathrm{poly}(N)$-vertex configuration graph of $\mathcal{T}$ in `AC^0` and performing $O(\log N)$ repeated Boolean matrix squarings), Stage 1 computes all of the above wires with **input-independent wiring** depending solely on $1^N$, in bounded-fan-in depth $O(\log^2 N)$, unbounded-fan-in depth $O(\log N)$, and size $\mathrm{poly}(N)$.

### Stage 2: Fixed-Topology Oblivious Evaluation in $\mathsf{NC}^4 \cap \mathsf{AC}^3$

**Uniform padded descriptor encoding & masked box operator.** Within bucket $b$ (fixed slot length $K_b$), represent every operator $a \in \mathcal{S}_{K_b}$ uniformly as a fixed-width bit-tuple
$$a = (\mathrm{is\_T4},\; f,\; M_g,\; l_{\mathrm{bits}},\; h) \in \{0, 1\} \times \mathrm{BB}_{K_b} \times \{0, 1\}^{(K_b+1)^2} \times \{0, 1\}^{K_b+1} \times \mathrm{BB}_{K_b}$$
(bit-width $O(K_b^2)$; when `is_T4 = 0`, $(M_g, l_{\mathrm{bits}}, h)$ are dummy wires ignored by the output multiplexer). To ensure padded tail positions $r > |P|$ never corrupt thresholds, define the **masked box operator** $\widetilde{B}_L(u)$ by first setting
$$\tilde{u}_r := u_r \lor (\neg \mathrm{active\_pos}[r]) \qquad (1 \le r \le K_b),$$
computing $q_{x, r} := [j^*(\tilde{u}_x) = r]$ and $r_{\mathrm{bits}}[y] := \bigvee_{r : r + \rho_P(r) = y} q_{x, r}$ ($0 \le y \le K_b + 1$), and computing the one-hot vector for $\max(r', L + 1) \in \{1..K_b + 1\}$ directly from the dynamic one-hot wire $l_{\mathrm{bits}}[0..K_b]$ via
$$\big(r_{\mathrm{bits}}[y] \land \mathrm{prefix\_or}(l_{\mathrm{bits}})[y - 1]\big) \;\lor\; \big(l_{\mathrm{bits}}[y - 1] \land \mathrm{prefix\_or}(r_{\mathrm{bits}})[y]\big), \qquad \mathrm{prefix\_or}(a)[w] := \bigvee_{t=0}^w a[t].$$
*(Check exactness: masking sets $\tilde{u}_r = 1$ for all dummy $r > |P|$, and $\ell(j, \psi)$ is forced to $1$ for all dummy $j > |P|$ so $L(\psi) \le |P|$; hence $j^*(\tilde{u})$ and $\widetilde{B}_L(u)$ depend exclusively on the active coordinates $1..|P|$ and equal the exact unpadded threshold in $\{1..|P|+1\}$. Moreover, $\max(r', L + 1) = y$ iff either $r' = y$ and $L \le y - 1$, or $L = y - 1$ and $r' \le y$, matching the `prefix_or` formula identically in $O(K_b)$ gates, fan-in-2 depth $O(\log K_b)$, and `AC^0` depth $1$.)*

A single fixed-topology `op_compose` block computes all four composition cases of Lemma 3 in parallel (using $\widetilde{B}_{L_1}$ in Case 4) and selects the result via a constant-depth 4-to-1 multiplexer controlled by `(a.is_T4, b.is_T4)`: size $O(K_b^3)$, bounded-fan-in depth $O(\log K_b)$, unbounded-fan-in depth $O(1)$.

**Segmented suffix Hillis–Steele combination.** Define the segmented operator combination on $\mathcal{S}_{K_b} \times \{0, 1\}$ by
$$(a, c_a) \odot (b, c_b) := \begin{cases} (a,\; 1) & \text{if } c_a = 1, \\ (a \otimes b,\; c_b) & \text{if } c_a = 0, \end{cases}$$
implemented by a fixed `op_compose` block followed by a 2-to-1 multiplexer on $c_a$. Check semantic associativity of $\odot$: if $c_a = 1$, both $((a, c_a) \odot (b, c_b)) \odot (d, c_d)$ and $(a, c_a) \odot ((b, c_b) \odot (d, c_d))$ equal $(a, 1)$; if $c_a = 0, c_b = 1$, both equal $(a \otimes b, 1)$; if $c_a = c_b = 0$, both compute $((a \otimes b) \otimes d, c_d)$ vs $(a \otimes (b \otimes d), c_d)$, which define the identical function on $\{0, 1\}^{K_b}$ by Lemma 3(a).

**Fixed-topology evaluation loops.** Maintain a shared global truth table $V[1..n][1..m]$ initialized to $0$.

1. **Outer loop (fixed rounds $r_T = D_T^{\max}, D_T^{\max} - 1, \dots, 0$):**
   - **Pre-fetch light summaries (once per outer round):** For all $(u, \psi) \in \{1..n\} \times \{1..m\}$ in parallel, multiplex $V_{\mathrm{left}}[u, \psi] := \bigvee_{\alpha=1}^m ([\mathrm{left}[\psi] = \alpha] \land V[u, \alpha])$ (depth $O(\log m)$ in `NC`, $O(1)$ in `AC`, size $O(n m^2)$), and compute for every $(v, \psi) \in \{1..n\} \times \{1..m\}$ the light-branch summary $\hat{\ell}(v, \psi) := \bigwedge_{u=1}^n (\neg \mathrm{is\_light\_child}[v, u] \lor \mathrm{clause}(V[u, \psi], V_{\mathrm{left}}[u, \psi], \rho(u), \mathrm{op}[\psi])) \land \ell_{\mathrm{top}}(\psi)$ (depth $O(\log n)$ in `NC`, $O(1)$ in `AC`, size $O(n^2 m)$).
   - **Parallel across all fixed buckets $b \in \{0..B_n\}$ and fixed slots $\mathrm{slot} \in \{1..q_b\}$:**
     - Load slot atom vectors $\xi_P[i, \psi]$ and masked light summaries $\ell(i, \psi) := (\neg \mathrm{active\_pos}[i]) \lor \bigvee_{v=1}^n ([\mathrm{vid}[i] = v] \land \hat{\ell}(v, \psi))$ for all $(i, \psi) \in \{1..K_b\} \times \{1..m\}$ (depth $O(\log n)$ in `NC`, $O(1)$ in `AC`; since $\sum_{b=0}^{B_n} q_b K_b \le 2n(\lfloor \log_2 n \rfloor + 1) = O(n \log n)$, total size across all slots is $O(n^2 m \log n)$). Compute the one-hot vectors $l_{\mathrm{bits}}(\psi) \in \{0, 1\}^{K_b + 1}$ of $L(\psi)$ for all $\psi \in \{1..m\}$ (depth $O(\log K_b)$ in `NC`, $O(1)$ in `AC`, size $\sum_b q_b K_b^2 m = O(n^2 m)$).
     - Maintain a slot-local truth table $W[1..K_b][1..m]$ initialized to $0$.
     - **Inner loop (fixed rounds $r_F = D_F^{\max}, D_F^{\max} - 1, \dots, 0$):**
       - *Build fixed length-$m$ edge array (once per inner round, outside the prefix loop):* For every $j \in \{1..m\}$ in parallel, multiplex the op-code, `heavy_is_left`, light-child vector $U_j[1..K_b] = W[1..K_b, \lambda_{\psi}]$ (depth $O(\log m)$ in `NC`, $O(1)$ in `AC`, size $O(K_b m)$ per $j$, summed $O(n m^2 \log n)$ across all slots), and $l_{\mathrm{bits}}(\psi)$ for $\psi = \mathrm{node\_at}[r_F, j]$. Using a constant-depth op-code multiplexer, construct the uniform descriptor $e_j \in \mathcal{S}_{K_b}$:
         - $\neg\psi_{j+1}$: `BB` $(b \mapsto \neg b)_{i=1}^{K_b}$;
         - $\lambda \to \psi_{j+1}$ / $\psi_{j+1} \to \lambda$ / $\land$ / $\lor$: `BB` pointwise maps from $U_j$;
         - $\Box\psi_{j+1}$: `T4` $(\mathrm{id}_{\mathrm{BB}}, \mathrm{id}_{\mathrm{TT}}, l_{\mathrm{bits}}(\psi), \mathrm{id}_{\mathrm{BB}})$;
         - $\Diamond\psi_{j+1}$: `T4` $(\mathrm{neg}_{\mathrm{BB}}, \mathrm{id}_{\mathrm{TT}}, l_{\mathrm{bits}}(\psi), \mathrm{neg}_{\mathrm{BB}})$.
         Set $A^{(0)}[j] := (\mathrm{id}_{\mathrm{BB}}, 1)$ if `cut[r_F, j] = 1` else $(e_j, 0)$.
       - *Fixed-topology segmented suffix Hillis–Steele prefix:* For $t = 0, 1, \dots, \lceil \log_2 m \rceil - 1$, compute in parallel for all $j \in \{1..m\}$:
         $$A^{(t+1)}[j] := \begin{cases} A^{(t)}[j] \odot A^{(t)}[j + 2^t] & \text{if } j + 2^t \le m, \\ A^{(t)}[j] & \text{otherwise.} \end{cases}$$
         Because every heavy path $Q = (\psi_1, \dots, \psi_s)$ at depth $r_F$ occupies a contiguous interval $[a, a+s-1]$ with `cut = 0` on $[a, a+s-2]$ and `cut = 1` with $\mathrm{id}_{\mathrm{BB}}$ at $a + s - 1$, after $T_m := \lceil \log_2 m \rceil$ layers the operator component $E_j$ of $A^{(T_m)}[j]$ satisfies $\llbracket E_j \rrbracket = \llbracket e_j \rrbracket \circ \cdots \circ \llbracket e_{a+s-2} \rrbracket$ (and $\mathrm{id}_{\mathrm{BB}}$ at $j = a + s - 1$) with zero cross-path leakage!
       - *Apply & update $W$:* For every $j \in \{1..m\}$ in parallel, multiplex the leaf vector $v_{\mathrm{leaf}, j}[1..K_b] = \xi_P[1..K_b, \mathrm{leaf\_idx}[r_F, j]]$ (depth $O(\log m)$ in `NC`, $O(1)$ in `AC`, size $O(n m^2 \log n)$ total), evaluate $\mathrm{res}[j] := \llbracket E_j \rrbracket(v_{\mathrm{leaf}, j})$ via fixed-topology `op_apply` (depth $O(\log K_b)$ in `NC`, $O(1)$ in `AC`, size $O(n^2 m)$ total), and scatter $\mathrm{res}[j]$ into $W[1..K_b][1..m]$ at $\psi = \mathrm{node\_at}[r_F, j]$ (leaving entries not at depth $r_F$ unchanged; depth $O(\log m)$ in `NC`, $O(1)$ in `AC`, size $O(n m^2 \log n)$ total).
   - **Scatter completed slots into $V[1..n][1..m]$ (once per outer round):** For every $(v, \psi) \in \{1..n\} \times \{1..m\}$ in parallel, check if some active `(b, slot, i)` satisfies `vid[r_T, b, slot, i] == v` (unique by disjointness of heavy paths at depth $r_T$), and if so copy $W_{b,\mathrm{slot}}[i, \psi]$ into $V[v, \psi]$ (else preserve $V[v, \psi]$). Since there are $O(n \log n)$ triples `(b, slot, i)`, depth is $O(\log n)$ in `NC`, $O(1)$ in `AC`, and size is $O(n^2 m \log n)$.
2. **Output:** After round $r_T = 0$ completes, output `valid` $\land$ $\big( (\mathrm{s\_is\_top} \land V(\top_U)[\varphi_{\mathrm{root}}]) \lor (\neg \mathrm{s\_is\_top} \land \bigvee_{v=1}^n ([s = v] \land V[v, \varphi_{\mathrm{root}}])) \big)$.

### Correctness, Depth, Size, and Genuine `L`-Uniformity

- **Correctness:** Immediate by outer downward induction on $r_T = D_T^{\max}, \dots, 0$, inner downward induction on $r_F = D_F^{\max}, \dots, 0$, Lemma 2 (with `active_pos` masking on padded tail positions), Lemma 3(a), and semantic associativity of $\odot$. When round $r_T = 0$ completes, the root heavy path of $T$ (with top vertex $s$) has been written to $V$, so $V[s, \varphi_{\mathrm{root}}] = [M, s \models \varphi]$.
- **Depth bounds:**
  - Stage 1 (`L`-transducer via $\mathsf{L} \subseteq \text{`L`-uniform } (\mathsf{NC}^2 \cap \mathsf{AC}^1)$): bounded-fan-in depth $O(\log^2 N)$, unbounded-fan-in depth $O(\log N)$.
  - Stage 2: $O(\log n)$ outer rounds; each outer round executes $O(\log n + \log m)$ (`NC`) / $O(1)$ (`AC`) mux/light-summary work plus $O(\log m)$ inner rounds; each inner round executes $O(\log m)$ (`NC`) / $O(1)$ (`AC`) mux work plus $\lceil \log_2 m \rceil$ segmented Hillis–Steele prefix layers of depth $O(\log n)$ (`NC`) / $O(1)$ (`AC`) each.
  - **Total bounded-fan-in depth:**
    $$O(\log^2 N) + O(\log n) \cdot \Big(O(\log n + \log m) + O(\log m) \cdot O(\log n \cdot \log m)\Big) = O\big(\log^2 N + \log^2(n+1)\log^2(m+1)\big) \subseteq O(\log^4 N) \implies \mathbf{\mathsf{NC}^4}.$$
  - **Total unbounded-fan-in depth:**
    $$O(\log N) + O(\log n) \cdot \Big(O(1) + O(\log m) \cdot O(\log m)\Big) = O\big(\log N + \log(n+1)\log^2(m+1)\big) \subseteq O(\log^3 N) \implies \mathbf{\mathsf{AC}^3}.$$
- **Size bound:**
  - Across all buckets $b \in \{0..B_n\}$ in a single segmented prefix layer, the total size of all $m$ `op_compose` blocks per slot is
    $$\sum_{b=0}^{\lfloor \log_2 n \rfloor} q_b \cdot m \cdot O(K_b^3) \;\le\; m \sum_{b=0}^{\lfloor \log_2 n \rfloor} \frac{n}{2^b} \cdot O(2^{3b}) \;=\; O(n m) \sum_{b=0}^{\lfloor \log_2 n \rfloor} 4^b \;=\; O(n^3 m).$$
  - Multiplying by $\lceil \log_2 m \rceil$ prefix layers, $O(\log m)$ inner rounds, and $O(\log n)$ outer rounds yields total prefix size $O(n^3 m \log n \log^2 m)$. Combining with the $O(n m^2 \log^2 n \log m)$ inner-round muxes and $O(n^2 m \log^2 n + n m^2 \log n)$ outer-round muxes gives Stage 2 size $O(n^3 m \log n \log^2 m + n m^2 \log^2 n \log m)$, and Stage 1 + Stage 2 total size $\mathrm{poly}(N)$.
- **Genuine `L`-uniformity:** Every gate in Stage 1 and Stage 2 is addressed by an $O(\log N)$-bit tuple `(stage, r_T, b, slot, r_F, t, j, x, y, z, r)` whose index bounds ($D_T^{\max}, B_n, q_b, K_b, D_F^{\max}, \lceil \log_2 m \rceil, m, n$) and predecessor connections depend **strictly on $1^N$ alone** (with zero dependence on any input bit of $(R, \xi, \varphi)$ or on the input-dependent HLD). All index arithmetic runs in $O(\log N)$ deterministic space, so $\{C_N\}_{N \ge 1}$ is genuinely `L`-uniform in $\mathsf{NC}^4 \cap \mathsf{AC}^3$. $\square$

---

## 5. Simplified Pure-Threshold Specialization for `IPC` (and `BPL`/`FPL`)

For intuitionistic logics (`IPC`, `BPL`, `FPL`, and crowned `KC`), monotonicity of every subformula ($\forall u R w,\, u \models \psi \implies w \models \psi$) implies that on any heavy path $P = (v_1, \dots, v_k)$, **every** subformula $\psi \in F$ (not only $\Box$-formulas) is encoded by a single threshold $t(\psi) := \min(\{i \in \{1..k\} : v_i \models \psi\} \cup \{k+1\}) \in \{1, \dots, k+1\}$:
- $t(\bot) = k + 1$, $t(\top) = 1$, $t(p) = \min(\{i : p \in \xi(v_i)\} \cup \{k+1\})$;
- $t(\alpha \land \beta) = \max(t(\alpha), t(\beta))$, $t(\alpha \lor \beta) = \min(t(\alpha), t(\beta))$;
- $t(\alpha \Rightarrow \beta) = \max(t(\beta) - (1 - \rho_P(t(\beta) - 1)),\, L(\alpha \Rightarrow \beta) + 1)$ if $t(\alpha) < t(\beta)$, else $L(\alpha \Rightarrow \beta) + 1$,

where $L(\alpha \Rightarrow \beta)$ uses $\ell(j, \alpha \Rightarrow \beta) = \bigwedge_{u \in \mathrm{Light}_T(v_j)} \big(V(u)[\alpha \Rightarrow \beta] \land (\rho(u) = 1 \lor \neg V(u)[\alpha] \lor V(u)[\beta])\big) \land \ell_{\mathrm{top}}(\alpha \Rightarrow \beta)$, with $\ell_{\mathrm{top}}(\alpha \Rightarrow \beta) := \neg V(\top_U)[\alpha] \lor V(\top_U)[\beta]$ if crowned and $1$ otherwise. Here every edge operator along $Q$ lies directly in the smaller semigroup $\mathrm{TT}_k$ of maps $\{1, \dots, k+1\} \to \{1, \dots, k+1\}$ under ordinary composition (still giving `L`-uniform $\mathsf{NC}^4 \cap \mathsf{AC}^3$).

## 6. Verification Summary

[verify.py](verify.py) (zero floats, AST-clean, exit `0` under `.venv/bin/python -B -W error -u`) executes both the direct heavy-light evaluator AND the fixed-topology oblivious Stage 2 circuit (power-of-2 $T$-path bucketing with `active_pos`-masked $\widetilde{B}_L$, uniform `(is_T4, f, M_g, l_bits, h)` descriptors, and length-$m$ concatenated segmented suffix Hillis–Steele prefix `(a, cut_a) ⊙ (b, cut_b)`), verifying `0` mismatches against naive Kripke semantics across small/deep/unbalanced trees, all 4 $(n_T = 1, \rho(s), \mathrm{crowned})$ edge cases (including $n_T = 1, \rho(s) = 0$ crowned), mixed-$\rho$ light-child regressions, crowned trees (`KC`/`S4.2`), the `gt'` reduction, and the simplified `IPC`/`BPL`/`FPL` pure-threshold evaluator, plus exhaustive verification of Lemma 3(a) composition exactness.
