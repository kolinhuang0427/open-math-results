# Decidability of Observational Equivalence for Safe Fourth-Order Idealized Algol

- **Target:** [TARGET.md](TARGET.md) — William Blum and C.-H. Luke Ong, *The Safe Lambda Calculus*, *Logical Methods in Computer Science* **5**(1:3), 2009, pp. 1–38 (`arXiv:0901.2399v3`, Section 5, p. 31).
- **Companion verification script:** [verify.py](verify.py).

## 1. Statement of Results

We settle the Section 5 open problem of William Blum and C.-H. Luke Ong (*The Safe Lambda Calculus*, *Logical Methods in Computer Science* **5**(1:3), 2009, pp. 1–38, `arXiv:0901.2399v3`, §5 p. 31) for standard finitary Idealized Algol ($\mathrm{IA}$) observational equivalence, and simultaneously refute unsafe-over-safe context conservativity for safe $\mathrm{IA}$ already at order $2$.

### Setting and Conventions

Let **finitary Idealized Algol** ($\mathrm{IA}$) denote Reynolds's call-by-name simply-typed $\lambda$-calculus over base types $\mathtt{com}$, $\mathtt{exp}$ (over a fixed finite value domain $D = \{0, \dots, d-1\}$ with $d \ge 2$), and $\mathtt{var}$ (all of type-theoretic order $0$, where $\mathrm{ord}(A_1, \dots, A_n, o) = 1 + \max_i \mathrm{ord}(A_i)$), equipped with the standard imperative primitives:
- ground constants $\mathtt{skip}, \Omega_{\mathtt{com}} : \mathtt{com}$ (and $\Omega_T := \lambda \vec{x}.\, \Omega_{\mathtt{com}} : T$ for any $\mathtt{com}$-returning type $T$) and $0, \dots, d-1 : \mathtt{exp}$;
- order-$1$ control and store constants $\mathtt{succ}, \mathtt{pred} : \mathtt{exp} \to \mathtt{exp}$, $\mathtt{seq}_{\mathtt{com}} : \mathtt{com} \to \mathtt{com} \to \mathtt{com}$, $\mathtt{seq}_{\mathtt{exp}} : \mathtt{com} \to \mathtt{exp} \to \mathtt{exp}$, $\mathtt{if}_{\mathtt{com}} : \mathtt{exp} \to \mathtt{com} \to \mathtt{com} \to \mathtt{com}$, $\mathtt{if}_{\mathtt{exp}} : \mathtt{exp} \to \mathtt{exp} \to \mathtt{exp} \to \mathtt{exp}$, $\mathtt{while} : \mathtt{exp} \to \mathtt{com} \to \mathtt{com}$, $\mathtt{deref} : \mathtt{var} \to \mathtt{exp}$, and $\mathtt{assign} : \mathtt{var} \to \mathtt{exp} \to \mathtt{com}$;
- local variable allocation $\mathtt{new}_{\mathtt{com}} : (\mathtt{var} \to \mathtt{com}) \to \mathtt{com}$ and $\mathtt{new}_{\mathtt{exp}} : (\mathtt{var} \to \mathtt{exp}) \to \mathtt{exp}$ (our proofs hold identically whether $\mathtt{new}$ is an order-$2$ constant or a primitive ground binder $\mathtt{new}\, x\, \mathtt{in}\, M$);
- bad-variable formation $\mathtt{mkvar} : (\mathtt{exp} \to \mathtt{com}) \to \mathtt{exp} \to \mathtt{var}$ (or finitary $\mathtt{mkvar}_d : \mathtt{com}^d \to \mathtt{exp} \to \mathtt{var}$), which is essential for Abramsky–McCusker's Full Abstraction Theorem;
- no higher-order recursion combinators $Y_A$.

A term-in-context $\Gamma \vdash_s M : T$ belongs to **safe $\mathrm{IA}_k$** if it is derivable in Blum–Ong's safe $\lambda$-calculus (`arXiv:0901.2399v3`, Definition 1.4, without requiring type homogeneity) augmented with the $\mathrm{IA}$ constants above, and its closure $\emptyset \vdash_s \lambda \Gamma.\, M : (\Gamma, T)$ has type order at most $k$ (equivalently, $\mathrm{ord}(T) \le k$ and $\mathrm{ord}(A) < k$ for every $(x : A) \in \Gamma$). We say $\Gamma \vdash_s M : T$ is **internal-order-$\le k$** if every type occurring in the typing derivation of $M$ has order at most $k$. By the weakening/subsumption rule `delta` and the abstraction rule `abs` (whose premise is an almost-safe judgement $\Gamma \vdash_{\mathrm{as}} M : T$ with empty remaining context $\mathrm{ord}(\emptyset) = \infty$), $\Gamma \vdash_s M : T \implies \emptyset \vdash_s \lambda \Gamma.\, M : (\Gamma, T)$, and in call-by-name $\mathrm{IA}$ observational equivalence is preserved by closing free variables; hence closed terms of order $\le 4$ are without loss of generality.

For two safe $\mathrm{IA}$ terms $M_1, M_2$ of the same type $T$:
- write $M_1 \simeq_{\mathrm{IA}} M_2$ for **standard $\mathrm{IA}$-observational equivalence** across all (possibly unsafe) $\mathrm{IA}$ contexts $C[\cdot]$: $C[M_1] \Downarrow \iff C[M_2] \Downarrow$. By Abramsky and McCusker's Full Abstraction Theorem for Idealized Algol with $\mathtt{mkvar}$ (*Linearity, Sharing and State*, 1997), $M_1 \simeq_{\mathrm{IA}} M_2$ holds if and only if their game-semantic denotations have identical sets of complete plays:
  $$
  M_1 \simeq_{\mathrm{IA}} M_2 \;\Longleftrightarrow\; \mathrm{comp}(\llbracket M_1 \rrbracket) = \mathrm{comp}(\llbracket M_2 \rrbracket).
  $$
- write $M_1 \simeq_{\mathrm{safe}\text{-}\mathrm{IA}} M_2$ for **safe-context observational equivalence** restricted to closed safe $\mathrm{IA}$ contexts $C_{\mathrm{safe}}[\cdot]$ only.

### Theorem 1 (Decidability of Observational Equivalence for Safe $\mathrm{IA}_4$)
*Observational equivalence $M_1 \simeq_{\mathrm{IA}} M_2$ is **decidable** for finitary **safe $\mathrm{IA}_4$** (and decidable in **elementary time** — exponential tower height at most $5$ — for $\beta$-normal or internal-order-$\le 4$ safe $\mathrm{IA}_4$ terms), both with and without $\mathtt{while}$, under either constant-$\mathtt{new}$ or binder-$\mathtt{new}$, and without type homogeneity. Specifically, every closed safe $\mathrm{IA}_4$ term $M : T$ effectively compiles into a real-time deterministic Visibly Pushdown Automaton (VPA) $\mathcal{A}(M)$ over an arena-determined call/return/internal alphabet partition $(\Sigma_{\mathrm{call}}, \Sigma_{\mathrm{ret}}, \Sigma_{\mathrm{int}})$ such that for any two closed safe $\mathrm{IA}_4$ terms $M_1, M_2 : T$:*
$$
M_1 \simeq_{\mathrm{IA}} M_2 \;\Longleftrightarrow\; \mathrm{comp}(\llbracket M_1 \rrbracket) = \mathrm{comp}(\llbracket M_2 \rrbracket) \;\Longleftrightarrow\; L(\mathcal{A}(M_1)) = L(\mathcal{A}(M_2)).
$$

### Theorem 2 (Non-Conservativity of Unsafe Contexts in Safe $\mathrm{IA}$ at Order $2$)
*For finitary safe $\mathrm{IA}$ (with $\mathtt{new}$ and finite domain size $d \ge 2$), adding unsafe contexts is **not** conservative over safe contexts, already for closed strictly-safe $\mathrm{IA}_2$ terms. Letting $T_2 := ((\mathtt{com}, \mathtt{com}) \to \mathtt{com}) \to \mathtt{com}$ and $\Omega_{T_2} := \lambda h^{(\mathtt{com}, \mathtt{com}) \to \mathtt{com}}.\, \Omega_{\mathtt{com}}$, the strictly safe order-$2$ term*
$$
M_1 \;=\; \lambda h^{(\mathtt{com}, \mathtt{com}) \to \mathtt{com}}.\; \mathtt{new}_{\mathtt{com}}\Big(\lambda x^{\mathtt{var}}.\; h(x := 1,\, \Omega_{\mathtt{com}});\; (\mathtt{if}\; !x = 1\; \mathtt{then}\; \mathtt{skip}\; \mathtt{else}\; \Omega_{\mathtt{com}});\; h(\Omega_{\mathtt{com}},\, x := 0);\; (\mathtt{if}\; !x = 0\; \mathtt{then}\; \mathtt{skip}\; \mathtt{else}\; \Omega_{\mathtt{com}})\Big)
$$
*satisfies $M_1 \simeq_{\mathrm{safe}\text{-}\mathrm{IA}} \Omega_{T_2}$, yet $M_1 \not\simeq_{\mathrm{IA}} \Omega_{T_2}$.*

---

## 2. Proof of Theorem 1

Fix a closed safe $\mathrm{IA}_4$ type $T = (A_1, \dots, A_r, o)$ with $\mathrm{ord}(A_i) \le 3$ and $o \in \{\mathtt{com}, \mathtt{exp}, \mathtt{var}\}$, so $\mathrm{ord}(T) \le 4$.

### Stage 1: Safe $\eta$-Long $\beta$-Normalization and Frame-State Isolation

Let $M : T$ be a closed safe $\mathrm{IA}_4$ term.

1. **Effective Long-Safe $\eta$-Long $\beta$-Normal Form:** Treating all $\mathrm{IA}$ primitives as higher-order constants of order $\le 2$ (without any recursion combinator $Y_A$), simultaneous safe $\beta_s$-reduction preserves safety (Blum–Ong, Lemma 1.18, built on single-redex Lemma 1.16), preserves exact call-by-name game-semantic denotation $\llbracket M \rrbracket$, and is strongly normalizing (Lemma 1.19). Under primitive binder-$\mathtt{new}$ ($\mathtt{new}\, x\, \mathtt{in}\, M$), order-$0$ variables may occur free inside $\mathtt{new}\, x\, \mathtt{in}\, M$, so $\to_{\beta_s}$ closes compatibly through $\mathtt{new}\, x\, \mathtt{in}\, [\cdot]$ using standard capture-avoiding $\alpha$-renaming of the bound order-$0$ variable $x$ (which preserves safety and denotation). Applying $\eta$-long expansion (Lemma 1.26 and Proposition 1.27) yields an effectively constructible **long-safe $\eta$-long $\beta$-normal form** $M^*$ of $M$ with $\llbracket M^* \rrbracket = \llbracket M \rrbracket$.
2. **Syntactic Block Decomposition:** Write $M^* = \lambda \vec{f}^3\, \vec{g}^2\, \vec{h}^1\, \vec{c}^0.\, B_0$, where $\vec{f}^3, \vec{g}^2, \vec{h}^1, \vec{c}^0$ partition the top-level parameters by order ($3, 2, 1, 0$). Because every variable in $M^*$ has order $\le 3$ and every constant has order $\le 2$, every non-root $\lambda$-abstraction in $M^*$ appears as an operand of either:
   - a parameter of order $3$ or $2$, giving finitely many **order-$2$ activation blocks** $G_1, \dots, G_a$ of shape $\lambda \vec{h}_G^1\, \vec{z}_G^0.\, B_{G_i}$ and finitely many **order-$1$ activation blocks** $H_1, \dots, H_b$ of shape $\lambda \vec{z}_H^0.\, B_{H_j}$; or
   - the local-state constant $\mathtt{new}_{\mathtt{com}} / \mathtt{new}_{\mathtt{exp}}$, giving an operand $\lambda y^{\mathtt{var}}.\, B$ — which is **not** an Opponent-invoked Level-$2$ activation $H_j$: it executes internally inside the enclosing activation with a fresh local cell $y := 0$ discarded upon block exit. Distinct syntactic $\mathtt{new}$ occurrences (including shadowed ones) occupy distinct slots in the enclosing block's store and are reset to $0$ upon *every* entry to that $\mathtt{new}$ expression — including each iteration of any enclosing $\mathtt{while}$ loop as well as each re-entry of an order-$0$ thunk or $\mathtt{mkvar}$ write/read branch; or
   - the bad-variable constant $\mathtt{mkvar} : (\mathtt{exp} \to \mathtt{com}) \to \mathtt{exp} \to \mathtt{var}$, whose first operand $\lambda v^{\mathtt{exp}}.\, C$ expands over the finite domain $D = \{0, \dots, d-1\}$ into $d$ order-$0$ write-thunks $C[0/v], \dots, C[(d-1)/v]$ — again **not** a Level-$2$ activation $H_j$, executing inside the enclosing activation upon the order-$0$ $O$-questions $\mathtt{write}_v$ (matching finitary $\mathtt{mkvar}_d : \mathtt{com}^d \to \mathtt{exp} \to \mathtt{var}$). Note that standard $\mathrm{IA}$ has no $\mathtt{new}_{\mathtt{var}}$; even if allowed, it would simply allocate fresh per order-$0$ $\mathtt{read}/\mathtt{write}_v$.

#### Lemma 1 (Frame-State Isolation)
*In the long-safe $\eta$-long $\beta$-normal form $M^*$ of any closed safe $\mathrm{IA}_4$ term:*
1. *Every $\mathtt{new}$-bound variable $x : \mathtt{var}$ has order $0$, so by Blum–Ong Lemma 1.6 ($\mathrm{ord}(v) \ge \mathrm{ord}(N)$ for every free variable $v$ of a safe subterm $N$), $x$ cannot occur free inside any activation block $G_i$ (order $2$) or $H_j$ (order $1$) within its scope. (Even under primitive binder-$\mathtt{new}$, $x$ is confined strictly to the ground-type body and order-$0$ operands of its declaring block.)*
2. *Every order-$2$ block $G_i$ (even if syntactically nested inside another order-$2$ block $G_{i'}$) has free variables only of order $\ge 2$, namely top-level parameters $\vec{f}^3, \vec{g}^2$ of $M^*$.*
3. *Every order-$1$ block $H_j$ has free variables only of order $\ge 1$: if $H_j$ occurs outside every $G_i$ (directly in $B_0$), its free variables lie among top-level $\vec{f}^3, \vec{g}^2, \vec{h}^1$; if $H_j$ occurs syntactically inside one or more order-$2$ blocks, let $G_i$ be the innermost enclosing order-$2$ block — by (2), $G_i$ contains no free order-$1$ variables, so $H_j$ **cannot** contain top-level $\vec{h}^1$ (nor any outer $G_{i'}$'s $\vec{h}_{G'}^1$) free, and its free variables lie strictly among top-level $\vec{f}^3, \vec{g}^2$ and $G_i$'s own order-$1$ parameters $\vec{h}_G^1$.*

*Consequently, every $\mathtt{new}$-allocated variable in a play $s \in \llbracket M^* \rrbracket$ belongs to a unique activation of $B_0$, $G_i$, or $H_j$ and can never be read or written by any other activation.* $\square$

---

### Stage 2: Arena-Defined Activations, Zero Thunk Reentrancy, and Local Boundedness

Consider the game arena $\mathcal{A}_T$ of $T = (A_1, \dots, A_r, o)$ ($\mathrm{ord}(T) \le 4$). Every question move in $\mathcal{A}_T$ sits at one of five levels:
- **Level $0$ ($O$, order $\mathrm{ord}(q_0) = \mathrm{ord}(T) \le 4$):** initial opening question $q_0$ of $T$ (single move `run` / `q` if $o \in \{\mathtt{com}, \mathtt{exp}\}$; one of `read` or `write_v` ($v \in D$) if $o = \mathtt{var}$).
- **Level $1$ ($P$, order $\le 3$):** $p_1 \to q_0$, invoking a top-level parameter $\vec{f}^3, \vec{g}^2, \vec{h}^1, \vec{c}^0$.
- **Level $2$ ($O$, order $\le 2$):** $q_2 \to p_1$ (order $0$: invoking an order-$0$ operand of $p_1$, including `read`/`write_v` of a $\mathtt{var}$ operand; order $1$: invoking an activation block $H_j$; order $2$: invoking an activation block $G_i$).
- **Level $3$ ($P$, order $\le 1$):** $p_3 \to q_2$, invoking $\vec{h}_G^1, \vec{z}_G^0$ of $G_i$ or $\vec{z}_H^0$ of $H_j$.
- **Level $4$ ($O$, order $0$):** $q_4 \to p_3$, invoking an order-$0$ operand of $\vec{h}_G^1$ (including `read`/`write_v` of a $\mathtt{var}$ operand). No Level-$5$ questions exist because $\mathrm{ord}(q_4) = 0$.

#### Purely Arena-Defined Ownership and Activation Stack
For any legal well-bracketed play $s = m_0 m_1 \cdots m_{n-1}$ in $\mathcal{A}_T$, define inductively the **activation owner** $\mathrm{owner}(m_t) \in \{0, \dots, t\}$ and the **activation stack** $\mathrm{ActStack}(s_{\le t})$ purely from $s$ (independent of $M_1, M_2$):
- $t = 0$: $\mathrm{owner}(m_0) = 0$, $\mathrm{ActStack} = [0]$.
- $m_t$ is a Level-$2$ $O$-question of order $\ge 1$: opens a new activation; $\mathrm{owner}(m_t) = t$ and push $t$ onto $\mathrm{ActStack}$.
- $m_t$ is an order-$0$ $O$-question (Level $2$ order $0$, or Level $4$) pointing to $p$: runs an order-$0$ thunk inside $\mathrm{owner}(p)$; $\mathrm{owner}(m_t) = \mathrm{owner}(p)$.
- $m_t$ is a $P$-question: $\mathrm{owner}(m_t) = \mathrm{owner}(m_{t-1})$ if $m_{t-1}$ is an $O$-question, or $\mathrm{owner}(\mathrm{ptr}(m_{t-1}))$ if $m_{t-1}$ is an $O$-answer.
- $m_t$ is an answer pointing to $q$: $\mathrm{owner}(m_t) = \mathrm{owner}(q)$; if $m_t$ is a $P$-answer to $q \in \mathrm{ActStack}$ (i.e., $q = 0$ or Level-$2$ order $\ge 1$), pop $q$ from $\mathrm{ActStack}$ (valid by well-bracketing).

For any activation $\alpha \in \{0\} \cup \{t \mid m_t \text{ is a Level-2 ord-}\ge 1\; O\text{-question}\}$, define its **local thread** $\mathrm{loc}(s, \alpha)$ as the subsequence of moves $m_t$ in $s$ with $\mathrm{owner}(m_t) = \alpha$ (retaining internal pointers among moves of $\alpha$ and the move names of external targets such as $q_0$ or an enclosing $q_2$).

#### Direct Proof of $P$-Incremental Justification for $\llbracket M^* \rrbracket$
Note that Blum–Ong prove $P$-incremental justification (`thm:safepcfpincr`) only for safe PCF (leaving safe $\mathrm{IA}$ unproved because of $\mathtt{var}$). For finitary safe $\mathrm{IA}_4$, Lemma 1 yields a direct proof that $\llbracket M^* \rrbracket$ is **$P$-incrementally justified**: let $s \in \llbracket M^* \rrbracket$, and suppose $P$ plays a $P$-question $p$ at step $t$ with $P$-view $v = \ulcorner s_{<t} \urcorner_P$. In $\mathcal{A}_T$, every non-initial $O$-question has order $\in \{0, 1, 2\}$, and every $P$-question $p$ points to the opening $O$-question of its declaring block in $v$:
1. *Level-$1$ call $p$ to top-level $\vec{f}^3$ ($\mathrm{ord}(p) = 3$) or $\vec{g}^2$ ($\mathrm{ord}(p) = 2$):* $\mathrm{ptr}(p) = q_0$. Every non-initial $O$-question in $\mathcal{A}_T$ has order $\le 2 \not> \mathrm{ord}(p)$, so $q_0$ is the unique (hence last) pending $O$-question in $v$ of order $> \mathrm{ord}(p)$.
2. *Level-$1$ call $p$ to top-level $\vec{h}^1$ ($\mathrm{ord}(p) = 1$):* $\mathrm{ptr}(p) = q_0$. By Lemma 1(2)–(3), top-level $\vec{h}^1$ cannot occur free inside any $G_i$ (nor inside any $H_j$ nested in a $G_i$), so no order-$2$ $O$-question $q_{G_i}$ occurs in $v$; every non-initial $O$-question in $v$ has order $\le 1 \not> 1$, leaving $q_0$ as the last pending $O$-question in $v$ of order $> 1$.
3. *Level-$3$ call $p$ to $\vec{h}_G^1$ of an order-$2$ block $G_i$ ($\mathrm{ord}(p) = 1$):* $\mathrm{ptr}(p) = q_{G_i}$ (order $2 > 1$). By Lemma 1(2)–(3), $\vec{h}_G^1$ occurs free only in $G_i$ and in order-$1$ blocks $H_j$ whose innermost enclosing order-$2$ block is $G_i$ (never in any nested $G_{i'}$). Thus every $O$-question after $q_{G_i}$ in $v$ has order $\le 1 \not> 1$, so $q_{G_i}$ is the last pending $O$-question in $v$ of order $> 1$.
4. *Order-$0$ call $p$ ($\mathrm{ord}(p) = 0$) to a parameter $\vec{c}^0$ of $B_0$, $\vec{z}_G^0$ of $G_i$, or $\vec{z}_H^0$ of $H_j$:* $\mathrm{ptr}(p)$ is the opening $O$-question $q_{\mathrm{blk}}$ of its declaring block ($q_0$, $q_{G_i}$, or $q_{H_j}$, each of order $\ge 1 > 0$, since a non-empty $\vec{c}^0$ implies $\mathrm{ord}(q_0) \ge 1$). By Lemma 1(1), order-$0$ variables cannot occur free inside any nested $G_{i'}$ or $H_{j'}$, so every $O$-question after $q_{\mathrm{blk}}$ in $v$ is an order-$0$ thunk (order $0 \not> 0$), leaving $q_{\mathrm{blk}}$ as the last pending $O$-question in $v$ of order $> 0$.

Together with Lemma 1 and straightforward induction on $t$:
- at every move $m_t$ of $s \in \llbracket M^* \rrbracket$, the runtime activation executing in $M^*$ is identically $\mathrm{owner}(m_t)$;
- each Level-$2$ ord-$\ge 1$ $O$-question $q_\alpha$ invokes a syntactic block $\ell(q_\alpha)$ determined solely by its justifier $p = \mathrm{ptr}(q_\alpha)$ within $\mathrm{loc}(s, \mathrm{owner}(p))$;
- $s \in \mathrm{comp}(\llbracket M^* \rrbracket)$ holds iff $s$ is a legal $P$-incrementally justified complete play in $\mathcal{A}_T$ such that for every activation $\alpha$ in $s$, $\mathrm{loc}(s, \alpha)$ is accepted by the deterministic local strategy of block $\ell(\alpha)$ (initialized with fresh local store $0$).

#### Lemma 2 (Zero Thunk Reentrancy, Bounded Local Depth, and Unique Visible Top-$P$-Question)
*Let $s$ be any legal play in $\mathcal{A}_T$, and let $\alpha$ be an activation.*
1. **No reentrant order-$0$ thunks:** *Suppose an order-$0$ $O$-question $q_{\mathrm{th}}$ (Level $2$ order $0$, or Level $4$) pointing to a pending $P$-question $p$ occurs in $s$. For every index $j$ strictly after $q_{\mathrm{th}}$ and before its matching $P$-answer $a_{q_{\mathrm{th}}}$ (so $q_{\mathrm{th}}$ remains unanswered at $j$):*
   - *if $m_j$ is a $P$-move, then $\ulcorner s_{\le j} \urcorner_O$ contains no move in the closed index interval $[p, q_{\mathrm{th}}]$;*
   - *if $m_j$ is an $O$-move, then $\ulcorner s_{\le j} \urcorner_P$ contains no move in the open index interval $(p, q_{\mathrm{th}})$.*

   *In particular, $p$ never appears in the $O$-view while $q_{\mathrm{th}}$ is pending, so no order-$0$ thunk of $p$ can be invoked reentrantly (directly or across nested activations) while $q_{\mathrm{th}}$ is pending.*

   *Proof:* Induction on $j > q_{\mathrm{th}}$ before $a_{q_{\mathrm{th}}}$:
   - *Base ($j = q_{\mathrm{th}} + 1$, $m_j$ is a $P$-move):* Since $j < a_{q_{\mathrm{th}}}$, $m_j$ cannot be $a_{q_{\mathrm{th}}}$, and by well-bracketing $m_j$ cannot answer any question opened before $q_{\mathrm{th}}$; thus $m_j$ is a $P$-question. Because $\mathrm{ord}(q_{\mathrm{th}}) = 0$, $m_j$ cannot point to $q_{\mathrm{th}}$. By $P$-visibility, $\mathrm{ptr}(m_j) \in \ulcorner s_{\le q_{\mathrm{th}}} \urcorner_P = \ulcorner s_{\le p} \urcorner_P \cdot q_{\mathrm{th}}$ and $\mathrm{ptr}(m_j)$ is an $O$-question strictly preceding $p$ (since $p$ is a $P$-move). Tracing $\ulcorner s_{\le j} \urcorner_O$ backward from $m_j$ jumps directly to $\mathrm{ptr}(m_j) < p$, skipping $[p, q_{\mathrm{th}}]$ entirely.
   - *Inductive step ($m_j$ is an $O$-move):* By IH on $j - 1$, $\mathrm{ptr}(m_j) \in \ulcorner s_{\le j-1} \urcorner_O$ lies either in $(q_{\mathrm{th}}, j)$ or strictly before $p$. Tracing $\ulcorner s_{\le j} \urcorner_P$ backward jumps from $m_j$ to $\mathrm{ptr}(m_j)$: if $\mathrm{ptr}(m_j) < p$, it skips $[p, q_{\mathrm{th}}]$; if $\mathrm{ptr}(m_j) \in (q_{\mathrm{th}}, j)$, then $\mathrm{ptr}(m_j)$ is a $P$-move whose predecessor is an $O$-move $m' \in [q_{\mathrm{th}}, j)$ — if $m' = q_{\mathrm{th}}$, $\ulcorner s_{\le q_{\mathrm{th}}} \urcorner_P$ jumps directly to $p$ (skipping $(p, q_{\mathrm{th}})$), and if $m' > q_{\mathrm{th}}$, IH on $m'$ skips $(p, q_{\mathrm{th}})$.
   - *Inductive step ($m_j$ is a $P$-move, $j > q_{\mathrm{th}} + 1$):* By well-bracketing (since $j < a_{q_{\mathrm{th}}}$), if $m_j$ is a $P$-answer then $\mathrm{ptr}(m_j) \in (q_{\mathrm{th}}, j)$, and if $m_j$ is a $P$-question then $\mathrm{ptr}(m_j) \in \ulcorner s_{\le j-1} \urcorner_P$ lies either in $(q_{\mathrm{th}}, j)$ or strictly before $p$ (cannot equal $p$ since $p$ is a $P$-move, cannot equal $q_{\mathrm{th}}$ since $\mathrm{ord}(q_{\mathrm{th}}) = 0$, and cannot lie in $(p, q_{\mathrm{th}})$ by IH on $j - 1$). Tracing $\ulcorner s_{\le j} \urcorner_O$ jumps from $m_j$ to $\mathrm{ptr}(m_j)$: if $\mathrm{ptr}(m_j) < p$, it skips $[p, q_{\mathrm{th}}]$; if $\mathrm{ptr}(m_j) \in (q_{\mathrm{th}}, j)$, the move immediately preceding $\mathrm{ptr}(m_j)$ is a $P$-move $m' \in (q_{\mathrm{th}}, j)$, and IH on $m'$ skips $[p, q_{\mathrm{th}}]$. $\square$

2. **Bounded local pending-call depth per activation:** Even in the presence of $\mathtt{while}$, a single activation $\alpha$ can emit a new pending $P$-question $p_2$ while an earlier $P$-question $p_1$ owned by $\alpha$ is still pending *only* while executing an order-$0$ operand $E$ of $p_1$ (iterations of $\mathtt{while}$ wait for the body's calls to return before looping back to the guard). Because $E$ has strictly smaller AST call-nesting depth than the call emitting $p_1$, and by (1) no operand $E$ can be entered reentrantly while pending, the number of simultaneously pending $P$-questions owned by $\alpha$ is bounded by the static syntactic call-nesting depth $D(M^*)$ of $M^*$.
3. **Unique visible pending $P$-question of $\mathrm{top}(\mathrm{ActStack})$:** Suppose $s$ satisfies Condition (1) below (every order-$0$ $O$-question points to a $P$-question owned by $\mathrm{top}(\mathrm{ActStack})$). Then at every $O$-turn (after a $P$-move $m_j$), there is **at most one** pending $P$-question owned by $\alpha = \mathrm{top}(\mathrm{ActStack})$ in $\ulcorner s_{\le j} \urcorner_O$ — namely the *most recently emitted* still-pending $P$-question of $\alpha$.
   *Proof:* Whenever $\alpha$ emits a new pending $P$-question $p_2$ while an earlier $p_1$ owned by $\alpha$ is still pending, $p_2$ is emitted inside an order-$0$ thunk $q_{\mathrm{th}} \to p_1$ which remains pending until after $p_2$ is answered. By (1), $p_1 \notin \ulcorner s_{\le j} \urcorner_O$ for every $P$-move $m_j$ until $a_{q_{\mathrm{th}}}$ closes $q_{\mathrm{th}}$ (and hence closes $p_2$ first by well-bracketing). $\square$

---

### Stage 3: Strictly Well-Nested Plays $\mathcal{WN}$ and the 2-Phase Un-Interleaving Theorem

Define a legal play $s$ in $\mathcal{A}_T$ to be **strictly well-nested** ($s \in \mathcal{WN}$) if every non-initial $O$-question $q$ in $s$ satisfies:
- **Condition (1):** if $\mathrm{ord}(q) = 0$, then $\mathrm{owner}(\mathrm{ptr}(q)) = \mathrm{top}(\mathrm{ActStack})$ at $q$;
- **Condition (2):** if $\mathrm{ord}(q) \ge 1$, then $\mathrm{owner}(\mathrm{ptr}(q)) = \mathrm{top}(\mathrm{ActStack})$ at $q$.

Note that in any well-bracketed legal play, answered $P$-questions vanish from subsequent $O$-views (an $O$-answer $a_p$ to $p$ is immediately followed by a $P$-move pointing strictly before $p$, erasing $p$ from the $O$-view); thus every $O$-question points to a *pending* $P$-question.

#### Theorem C (2-Phase Un-Interleaving Theorem)
*For every $P$-incrementally justified complete play $s$ in $\mathcal{A}_T$, there exists a complete play $s_{\mathrm{wn}} \in \mathcal{WN}$ with $|s_{\mathrm{wn}}| = |s|$ such that for **every** closed safe $\mathrm{IA}_4$ term $M : T$:*
$$
s \in \mathrm{comp}(\llbracket M \rrbracket) \;\Longleftrightarrow\; s_{\mathrm{wn}} \in \mathrm{comp}(\llbracket M \rrbracket).
$$
*Consequently, for any two closed safe $\mathrm{IA}_4$ terms $M_1, M_2 : T$:*
$$
\mathrm{comp}(\llbracket M_1 \rrbracket) = \mathrm{comp}(\llbracket M_2 \rrbracket) \;\Longleftrightarrow\; \mathrm{comp}(\llbracket M_1 \rrbracket) \cap \mathcal{WN} = \mathrm{comp}(\llbracket M_2 \rrbracket) \cap \mathcal{WN}.
$$

#### Proof
Call an $O$-question $q$ a *Cond-(1) violation* (resp. *Cond-(2) violation*) if $\mathrm{ord}(q) = 0$ (resp. $\mathrm{ord}(q) \ge 1$) and $\gamma := \mathrm{owner}(\mathrm{ptr}(q)) \neq \mathrm{top}(\mathrm{ActStack})$ at $q$. Since $p^* := \mathrm{ptr}(q)$ is pending at $q$, $\gamma$ lies strictly below $\mathrm{top}(\mathrm{ActStack})$: write $\mathrm{ActStack} = [\dots, \gamma, \alpha_1, \dots, \alpha_k]$ ($k \ge 1$), let $\alpha_1$ be the activation directly above $\gamma$, and set the excess depth $d(q) := k \ge 1$. Let $B(q) = [q \cdot W \cdot a_q]$ be the complete well-bracketed block from $q$ to its matching $P$-answer $a_q$ (strictly inside $[q_{\alpha_1} \cdots a_{\alpha_1}]$ by well-bracketing).

Apply the following two-phase rewrite to $s$:
- **Phase 1:** While any Cond-(1) violation exists, pick $q^*$ to be the **rightmost outermost** Cond-(1) violation (maximum index among Cond-(1) violations not strictly nested inside any other Cond-(1) violation), and relocate $B(q^*)$ to immediately after $a_{\alpha_1}$:
  $$
  U \cdot q_{\alpha_1} \cdot V_1 \cdot \underbrace{q^* \cdot W \cdot a^*}_{B(q^*)} \cdot V_2 \cdot a_{\alpha_1} \cdot Z \;\;\longmapsto\;\; U \cdot q_{\alpha_1} \cdot V_1 \cdot V_2 \cdot a_{\alpha_1} \cdot \underbrace{q^* \cdot W \cdot a^*}_{B(q^*)} \cdot Z.
  $$
- **Phase 2:** Once zero Cond-(1) violations remain, while any Cond-(2) violation exists, pick $q^*$ to be an **innermost** Cond-(2) violation (minimum span $|B(q^*)|$), and apply the same relocation of $B(q^*)$ to immediately after $a_{\alpha_1}$.

We verify all five invariants for one step $s \mapsto s'$:

1. **$p^* = \mathrm{ptr}(q^*)$ lies in $U$ (strictly before $q_{\alpha_1}$):**
   - In Phase 1, if $p^*$ occurred in $V_1$, then $\gamma$ was active inside $\alpha_1$ when $p^*$ was emitted, meaning $p^*$ was emitted inside an earlier pending Cond-(1) violation $q^{**}$ targeting $\gamma$; by well-bracketing $q^*$ would lie strictly inside $B(q^{**})$, contradicting that $q^*$ is *outermost*.
   - In Phase 2, zero Cond-(1) violations exist, so no move owned by $\gamma$ occurs between $q_{\alpha_1}$ and $a_{\alpha_1}$, hence $p^* \in U$.

2. **Alternation, well-bracketing, and zero cross-pointers between $B(q^*)$ and $q_{\alpha_1} V_1 V_2 a_{\alpha_1}$:**
   - $B(q^*)$ starts with $O$-move $q^*$ and ends with $P$-move $a^*$. Since $a^*$ and $a_{\alpha_1}$ are both $P$-moves, $V_2$ is non-empty and both starts and ends with $O$-moves; thus all three new seams alternate $P \to O$, and relocating a balanced block preserves exact well-bracketing.
   - *No move in $B(q^*)$ points into $q_{\alpha_1} V_1$:* Because $q^* \to p^* \in U$, the $P$-view at $q^*$ jumps directly to $p^* \in U$, so inductively no $P$-move in $B(q^*)$ points into $q_{\alpha_1} V_1$. For $O$-questions in $W$:
     - In Phase 1 ($\mathrm{ord}(q^*) = 0$), by Lemma 2(1) every $O$-view and $P$-view inside $B(q^*)$ skips $[p^*, q^*)$ (which contains $q_{\alpha_1} V_1$).
     - In Phase 2 ($\mathrm{ord}(q^*) \ge 1$), every order-$0$ $O$-question in $W$ satisfies Cond-(1) (zero Cond-(1) violations remain) and every order-$\ge 1$ $O$-question in $W$ satisfies Cond-(2) ($q^*$ is *innermost*), so both point to $\mathrm{top}(\mathrm{ActStack})$ inside $B(q^*)$, never into $q_{\alpha_1} V_1$.
   - *No move in $V_2 a_{\alpha_1} Z$ points into $B(q^*)$:* At $a^*$, $\ulcorner U q_{\alpha_1} V_1 q^* W a^* \urcorner_O$ jumps from $a^*$ to $q^*$ and then to the move preceding $q^*$, erasing $W$; meanwhile $q^*$ is answered (cannot enable later questions, and is skipped by the $P$-view of $\mathrm{first}(V_2)$), and no $O$-answer in $V_2$ can target $W$ by well-bracketing (every question in $W$ is already answered before $a^*$).

3. **Legality ($P$-/$O$-visibility and $P$-incremental justification) of $s'$:**
   - Prefix $U q_{\alpha_1} V_1$: unchanged.
   - $V_2 a_{\alpha_1}$: every $P$-view and $O$-view in $V_2 a_{\alpha_1}$ skipped $W$ (and only contained the closed non-enabling pair $q^* a^*$ in $O$-views), so deleting $B(q^*)$ preserves all visibilities and $P$-i.j.
   - $q^*$ at its relocated position after $a_{\alpha_1}$: we know $p^* \in U \cap \ulcorner U \cdot q_{\alpha_1} \cdot V_1 \urcorner_O$. Trace the backward $O$-view traversal of $\ulcorner U \cdot q_{\alpha_1} \cdot V_1 \urcorner_O$ until it first enters $U$. Could it jump directly from some $P$-move $p_v \in V_1$ to its justifier $u = \mathrm{ptr}(p_v) \in U$? Because $p_v$ occurs strictly inside the unanswered activation $[q_{\alpha_1} \cdots a_{\alpha_1}]$, well-bracketing precludes $p_v$ from answering any question in $U$; thus $p_v$ must be a $P$-question pointing to an $O$-question $u \in U$ of order $\ge 1$ that remains pending through $q^*$ (cannot be answered before $a_{\alpha_1}$ by well-bracketing), hence an activation $u \in \mathrm{ActStack}$ strictly below $\alpha_1$. Since $\alpha_1$ sits directly above $\gamma = \mathrm{owner}(p^*)$ on $\mathrm{ActStack}$, we have $u \le \gamma < p^*$, so jumping to $u$ would skip over $p^*$, contradicting $p^* \in \ulcorner U \cdot q_{\alpha_1} \cdot V_1 \urcorner_O$. Therefore the traversal must enter $U$ through the $O$-move $q_{\alpha_1}$ to $\mathrm{last}(U)$, yielding $\ulcorner U \cdot q_{\alpha_1} \cdot V_1 \urcorner_O \cap U = \ulcorner U \urcorner_O \ni p^*$. In $s'$, $\ulcorner U \cdot q_{\alpha_1} \cdot V_1 \cdot V_2 \cdot a_{\alpha_1} \urcorner_O = \ulcorner U \urcorner_O \cdot q_{\alpha_1} \cdot a_{\alpha_1} \ni p^*$, so $q^*$ is $O$-visible in $s'$.
   - Inside $B(q^*)$: all $P$-views begin with $\ulcorner \text{prefix up to } p^* \urcorner_P \cdot q^*$ (identical in $s$ and $s'$), preserving $P$-visibility and $P$-i.j. All $O$-views in $W$ either jump into $U$ (Phase 1, by Lemma 2(1)) or only target $P$-questions inside $W$ (Phase 2), hence remain $O$-visible in $s'$.
   - Suffix $Z$: $\ulcorner U q_{\alpha_1} V_1 V_2 a_{\alpha_1} B(q^*) \urcorner_O = \ulcorner U \urcorner_O \cdot q_{\alpha_1} \cdot a_{\alpha_1} \cdot q^* \cdot a^*$ contains the exact same pending $P$-questions as $\ulcorner U \urcorner_O \cdot q_{\alpha_1} \cdot a_{\alpha_1}$ in $s$, and $P$-views in $Z$ skip both $\alpha_1$ and $B(q^*)$.

4. **Exact preservation of $\mathrm{owner}$ and every local thread $\mathrm{loc}(s', \alpha) = \mathrm{loc}(s, \alpha)$ (Rightmost-Outermost Order-Preservation):**
   - Because $\mathrm{owner}$ of an $O$-move never depends on the immediately preceding move, and all three new seams consist of a $P$-move followed by an $O$-move, $\mathrm{owner}(m)$ is unchanged for every move $m$.
   - For every activation $\alpha$ strictly inside $B(q^*)$, or outside $B(q^*)$ with no move in $B(q^*)$, $\mathrm{loc}(s', \alpha) = \mathrm{loc}(s, \alpha)$ trivially.
   - *Order preservation across $V_2$ in Phase 1:* Suppose for contradiction there exist $m_1 \in B(q^*)$ and $m_2 \in V_2$ with $\mathrm{owner}(m_1) = \mathrm{owner}(m_2) = \gamma'$. Since $m_1 \in B(q^*)$ and all activations strictly above $\gamma$ are hidden from views inside $B(q^*)$ (Lemma 2(1)), $\gamma'$ lies at or below $\gamma$, hence strictly below $\alpha_1$. Because $m_2 \in V_2$ lies strictly inside $\alpha_1$ with $\mathrm{owner}(m_2) = \gamma'$ strictly below $\alpha_1$, $m_2$ must lie inside some Cond-(1) violation $q_2 \in V_2$ strictly to the right of $q^*$. Then the outermost Cond-(1) violation containing $q_2$ lies strictly to the right of $q^*$, contradicting that $q^*$ was the **rightmost outermost** Cond-(1) violation! Hence moving $B(q^*)$ over $V_2$ never crosses any move of the same owner, so $\mathrm{loc}(s', \alpha) = \mathrm{loc}(s, \alpha)$ identically for *every* activation $\alpha$.
   - *Order preservation in Phase 2:* Because zero Cond-(1) violations remain, $\mathrm{ActStack}$ keeps $q^*$ strictly above $\gamma$ throughout $B(q^*)$, so no move in $B(q^*)$ has owner $\gamma$ or below $\gamma$. Thus moving $B(q^*)$ over $V_2$ preserves $\mathrm{loc}(s', \alpha) = \mathrm{loc}(s, \alpha)$ identically for *every* activation $\alpha$.

   By Lemma 1, since every activation's block identity $\ell(\alpha)$ and local thread $\mathrm{loc}(s, \alpha)$ are preserved identically, $s \in \mathrm{comp}(\llbracket M \rrbracket) \iff s' \in \mathrm{comp}(\llbracket M \rrbracket)$ for every closed safe $\mathrm{IA}_4$ term $M : T$.

5. **Termination:**
   - In Phase 1, $\Phi_1(s) := \sum_{q \in \mathrm{Cond1}(s)} d(q) \in \mathbb{N}$ strictly decreases by at least $d(q^*) \ge 1$ at every step ($d(q^*)$ drops from $k \ge 1$ to $0$; any Cond-(1) violation inside $B(q^*)$ targeting an activation at or below $\gamma$ also drops by $k$; all other excess depths remain unchanged). Thus Phase 1 terminates in $\le |s|^2$ steps with $\Phi_1 = 0$.
   - In Phase 2, $\Phi_1 = 0$ is preserved and $\Phi_2(s) := \sum_{q \in \mathrm{Cond2}(s)} d(q) \in \mathbb{N}$ strictly decreases by $d(q^*) \ge 1$ at every step (since $q^*$ is innermost, no Cond-(2) violations lie inside $B(q^*)$). Thus Phase 2 terminates in $\le |s|^2$ steps at $s_{\mathrm{wn}} \in \mathcal{WN}$. $\blacksquare$

---

### Stage 4: Pointer Recoverability and Exact Deterministic VPA Compilation

#### Lemma 3 (Pointer Recoverability on $\mathcal{WN}$)
*On $P$-incrementally justified plays in $\mathcal{WN}$, every justification pointer is uniquely recoverable from the bare move sequence $\mathrm{bare}(s) \in \Sigma_T^*$. In particular, $\mathrm{bare}$ is injective on $\mathrm{comp}(\llbracket M \rrbracket) \cap \mathcal{WN}$ for every closed safe $\mathrm{IA}_4$ term $M : T$.*

*Proof:* Induction on prefix length $t$. Given $\mathrm{bare}(s_{\le t})$, all pointers on $s_{\le t}$ are uniquely recovered by IH, determining $\mathrm{owner}$, $\mathrm{ActStack}$, $\ulcorner s_{\le t} \urcorner_P$, and $\ulcorner s_{\le t} \urcorner_O$. For the next move $m_{t+1}$:
- if $m_{t+1}$ is an answer, well-bracketing determines $\mathrm{ptr}(m_{t+1})$ uniquely (last pending question);
- if $m_{t+1}$ is a $P$-question, $P$-incremental justification determines $\mathrm{ptr}(m_{t+1})$ uniquely (last pending $O$-question of strictly greater order in $\ulcorner s_{\le t} \urcorner_P$);
- if $m_{t+1}$ is an $O$-question, $s \in \mathcal{WN}$ requires $\mathrm{ptr}(m_{t+1})$ to be a pending $P$-question owned by $\mathrm{top}(\mathrm{ActStack})$ in $\ulcorner s_{\le t} \urcorner_O$, which is unique by Lemma 2(3). $\square$

#### Theorem D (Exact Deterministic VPA Compilation)
*Partition the finite arena move alphabet $\Sigma_T = \Sigma_{\mathrm{call}} \uplus \Sigma_{\mathrm{ret}} \uplus \Sigma_{\mathrm{int}}$ (depending solely on the type $T$) by:*
- $\Sigma_{\mathrm{call}} := \{ \text{Level-2 } O\text{-questions of order } 1 \text{ or } 2 \}$,
- $\Sigma_{\mathrm{ret}} := \{ \text{Level-2 } P\text{-answers matching } \Sigma_{\mathrm{call}} \}$,
- $\Sigma_{\mathrm{int}} := \Sigma_T \setminus (\Sigma_{\mathrm{call}} \cup \Sigma_{\mathrm{ret}})$ (including $q_0, a_0$, all Level-$1$ and Level-$3$ $P$-questions and $O$-answers, and all order-$0$ $O$-questions and their $P$-answers).

*For every closed safe $\mathrm{IA}_4$ term $M : T$, one can effectively construct a real-time deterministic Visibly Pushdown Automaton $\mathcal{A}(M) = (Q, q_{\mathrm{init}}, Q_{\mathrm{acc}}, \Gamma, \bot, \delta_{\mathrm{call}}, \delta_{\mathrm{ret}}, \delta_{\mathrm{int}})$ over $(\Sigma_{\mathrm{call}}, \Sigma_{\mathrm{ret}}, \Sigma_{\mathrm{int}})$ accepting exactly $\mathrm{bare}(\mathrm{comp}(\llbracket M \rrbracket) \cap \mathcal{WN})$.*

#### Construction and Correctness
For each syntactic block $B \in \{B_0, G_1, \dots, G_a, H_1, \dots, H_b\}$ of $M^*$, let $S_B$ be its finite local store space (assignments to all $\mathtt{new}$-variables declared in $B$, with distinct slots for distinct syntactic $\mathtt{new}$ occurrences, including shadowed ones, and reset to $0$ on every entry to each $\mathtt{new}$, giving $|S_B| \le |D|^{k_B}$). Any pure internal control-flow segment (local $\mathtt{assign}, \mathtt{deref}, \mathtt{if}$, and $\mathtt{while}$ loops without external calls) is resolved statically by deterministic graph reachability on $S_B \times \mathrm{PC}_B$ in $O(|S_B| \cdot |\mathrm{PC}_B|)$ time (detecting non-terminating internal loops as $\mathtt{DIV}$); $\mathtt{assign}/\mathtt{deref}$ on non-local $\mathtt{var}$-expressions (parameters, $\mathtt{mkvar}$, or calls returning $\mathtt{var}$) emit the corresponding $\mathtt{write}_v/\mathtt{read}$ external calls or branch directly to the expanded write/read thunks, while any $\mathtt{while}$ body *containing* an external call simply sets its continuation program counter $\mathrm{cont\_pc}$ to loop back to the $\mathtt{while}$ guard (without growing $\mathrm{lcs}$). This yields a finite deterministic transition function
$$
\mathrm{step}_B : S_B \times \mathrm{PC}_B \longrightarrow \{\mathtt{DIV}\} \;\cup\; (\{\mathtt{RET}\} \times S_B \times D_{\mathrm{ans}}) \;\cup\; (\{\mathtt{CALL}\} \times \Sigma_P \times \mathrm{Expose}_B \times (D_{\mathrm{ans}} \to \mathrm{PC}_B) \times S_B).
$$

By Lemma 2(2), every activation of $B$ has at most $D(M^*)$ simultaneously pending $P$-questions. Define the finite control states $Q$ (holding the *active* top activation frame) and the finite stack alphabet $\Gamma$ (holding suspended caller activation frames plus a dummy reject symbol $\gamma_{\mathrm{rej}}$ so $\delta_{\mathrm{call}}$ is strictly total) by:
$$
Q \;=\; \{q_{\mathrm{init}},\; q_{\mathrm{acc}},\; q_{\mathrm{rej}}\} \;\cup\; \big\{ (B,\; \sigma,\; \mathrm{lcs},\; \mathrm{ans\_q},\; \mathrm{pact}) \big\}, \qquad \Gamma \;=\; \{\gamma_{\mathrm{rej}}\} \;\cup\; \big\{ (B,\; \sigma,\; \mathrm{lcs}) \big\},
$$
where $\sigma \in S_B$, $\mathrm{lcs}$ is a tuple of length $\le D(M^*)$ of pending local $P$-call records $(p_{\mathrm{move}}, \mathrm{emap}, \mathrm{cpc}, \mathrm{saved\_q})$, $\mathrm{ans\_q} \in \Sigma_O \cup \{\mathtt{None}\}$, and $\mathrm{pact} \in \{\mathtt{None}\} \cup (\{\mathtt{RET}\} \times D_{\mathrm{ans}}) \cup \{(\mathtt{CALL}, p, \mathrm{emap}, \mathrm{cpc})\}$. Set $Q_{\mathrm{acc}} = \{q_{\mathrm{acc}}\}$. Whenever a transition below *rejects* to $q_{\mathrm{rej}}$, $\delta_{\mathrm{call}}$ pushes $\gamma_{\mathrm{rej}}$ (to satisfy Alur–Madhusudan's strict total call signature $\delta_{\mathrm{call}} : Q \times \Sigma_{\mathrm{call}} \to Q \times \Gamma$), $\delta_{\mathrm{ret}}$ stays in $q_{\mathrm{rej}}$ on both $\bot$ and every $\gamma \in \Gamma$ (popping $\gamma$), and $\delta_{\mathrm{int}}$ stays in $q_{\mathrm{rej}}$. The strict total VPA transition functions $(\delta_{\mathrm{call}}, \delta_{\mathrm{ret}}, \delta_{\mathrm{int}})$ are:

1. **Initial move ($q_0 \in \Sigma_{\mathrm{int}}$ from $q_{\mathrm{init}}$):** Run $\mathrm{step}_{B_0}(\sigma_{\mathrm{init}}, \mathrm{start}_{B_0}(q_0))$; if $\mathtt{DIV}$, reject to $q_{\mathrm{rej}}$, else enter $(B_0, \sigma', (), q_0, \mathrm{pact}') \in Q$ (stack remains $[\bot]$). Any non-initial input from $q_{\mathrm{init}}$, or any input from $q_{\mathrm{acc}}$ or $q_{\mathrm{rej}}$, rejects to $q_{\mathrm{rej}}$ (pushing $\gamma_{\mathrm{rej}}$ on $\Sigma_{\mathrm{call}}$).
2. **$P$-turn from $s = (B, \sigma, \mathrm{lcs}, \mathrm{ans\_q}, \mathrm{pact})$ with $\mathrm{pact} \neq \mathtt{None}$:**
   - If $\mathrm{pact} = (\mathtt{RET}, d_{\mathrm{ans}})$: let $m_{\mathrm{exp}}$ be the unique $P$-answer to $\mathrm{ans\_q}$ carrying $d_{\mathrm{ans}}$ (reject on $m \neq m_{\mathrm{exp}}$). On $m = m_{\mathrm{exp}}$:
     - if $\mathrm{ans\_q} = q_0$ ($m \in \Sigma_{\mathrm{int}}$): internal transition to $q_{\mathrm{acc}}$ (no stack pop; stack is $[\bot]$);
     - if $\mathrm{ans\_q} \in \Sigma_{\mathrm{call}}$ ($m \in \Sigma_{\mathrm{ret}}$): $\delta_{\mathrm{ret}}$ **pops** $(B_{\mathrm{c}}, \sigma_{\mathrm{c}}, \mathrm{lcs}_{\mathrm{c}}) \in \Gamma$ (rejecting if $\bot$ or $\gamma_{\mathrm{rej}}$) and transitions to $(B_{\mathrm{c}}, \sigma_{\mathrm{c}}, \mathrm{lcs}_{\mathrm{c}}, \mathtt{None}, \mathtt{None}) \in Q$;
     - if $\mathrm{ans\_q}$ is an order-$0$ $O$-question ($m \in \Sigma_{\mathrm{int}}$): internal transition to $(B, \sigma, \mathrm{lcs}, \mathtt{None}, \mathtt{None}) \in Q$.
   - If $\mathrm{pact} = (\mathtt{CALL}, p, \mathrm{emap}, \mathrm{cpc})$: on $m = p \in \Sigma_{\mathrm{int}}$, internal transition to $(B, \sigma, \mathrm{lcs} \cdot (p, \mathrm{emap}, \mathrm{cpc}, \mathrm{ans\_q}), \mathtt{None}, \mathtt{None}) \in Q$ (length $\le D(M^*)$ by Lemma 2(2)); reject on $m \neq p$.
3. **$O$-turn from $s = (B, \sigma, \mathrm{lcs}, \mathtt{None}, \mathtt{None})$:**
   - If $\mathrm{lcs} = ()$ (empty): reject to $q_{\mathrm{rej}}$ on every input (pushing $\gamma_{\mathrm{rej}}$ on $\Sigma_{\mathrm{call}}$).
   - Otherwise, let $(p_{\mathrm{top}}, \mathrm{emap}, \mathrm{cpc}, \mathrm{saved\_q})$ be the last entry of $\mathrm{lcs}$ (the unique visible pending $P$-question of $\mathrm{top}(\mathrm{ActStack})$ by Lemma 2(3)) and $\mathrm{lcs}'$ its prefix removing that last entry:
     - *Matching $O$-answer $m \in \Sigma_{\mathrm{int}}$ to $p_{\mathrm{top}}$ (with value $v$ if $\mathtt{exp}$/$\mathtt{read}$):* run $\mathrm{step}_B(\sigma, \mathrm{cpc}(v))$; on $\mathtt{DIV}$ reject to $q_{\mathrm{rej}}$, else internal transition to $(B, \sigma', \mathrm{lcs}', \mathrm{saved\_q}, \mathrm{pact}')$.
     - *Call $m \in \Sigma_{\mathrm{call}}$ enabled by $p_{\mathrm{top}}$ with $m \in \mathrm{dom}(\mathrm{emap})$ and target block $B' = \mathrm{emap}[m]$:* run $\mathrm{step}_{B'}(\sigma_{\mathrm{init}}, \mathrm{start}_{B'}(m))$; on $\mathtt{DIV}$ reject to $q_{\mathrm{rej}}$ (pushing $\gamma_{\mathrm{rej}}$), else $\delta_{\mathrm{call}}$ **pushes** $(B, \sigma, \mathrm{lcs}) \in \Gamma$ and enters $(B', \sigma', (), m, \mathrm{pact}') \in Q$.
     - *Order-$0$ $O$-question $m \in \Sigma_{\mathrm{int}}$ enabled by $p_{\mathrm{top}}$ with $m \in \mathrm{dom}(\mathrm{emap})$ and thunk entry $\mathrm{pc}_{\mathrm{th}} = \mathrm{emap}[m]$:* run $\mathrm{step}_B(\sigma, \mathrm{pc}_{\mathrm{th}})$; on $\mathtt{DIV}$ reject to $q_{\mathrm{rej}}$, else internal transition to $(B, \sigma', \mathrm{lcs}, m, \mathrm{pact}')$.
     - *Any other input $m$:* reject to $q_{\mathrm{rej}}$ (pushing $\gamma_{\mathrm{rej}}$ on $\Sigma_{\mathrm{call}}$).

**Correctness ($L(\mathcal{A}(M)) = \mathrm{bare}(\mathrm{comp}(\llbracket M \rrbracket) \cap \mathcal{WN})$):**
- *($\supseteq$):* For any $s \in \mathrm{comp}(\llbracket M \rrbracket) \cap \mathcal{WN}$, by Lemma 1 and Lemma 2(1)–(3) the active block, local store $\sigma$, pending local call stack $\mathrm{lcs}$, and suspended caller stack match the VPA's control state and stack at every prefix of $\mathrm{bare}(s)$; upon the final $P$-answer to $q_0$, all Level-$2$ calls have returned (stack is $[\bot]$), so $\mathcal{A}(M)$ enters $q_{\mathrm{acc}}$ and accepts $\mathrm{bare}(s)$.
- *($\subseteq$):* Conversely, any word $w \in L(\mathcal{A}(M))$ enters $q_{\mathrm{acc}}$ (a sink state, so $w$ ends immediately on the unique transition into $q_{\mathrm{acc}}$) with $\mathrm{ans\_q} = q_0$ and every pushed Level-$2$ call matched by a pop (stack $[\bot]$); reconstructing pointers step-by-step via Lemma 3 (every $O$-question points to $p_{\mathrm{top}}$, every $P$-question satisfies $P$-i.j., and every answer matches the last pending question) yields a legal complete play $s \in \mathrm{comp}(\llbracket M \rrbracket) \cap \mathcal{WN}$ with $\mathrm{bare}(s) = w$.

#### Decidability and Elementary-Time Bound
Given closed safe $\mathrm{IA}_4$ terms $M_1, M_2 : T$, construct $\mathcal{A}(M_1)$ and $\mathcal{A}(M_2)$ over the **shared** partition $(\Sigma_{\mathrm{call}}, \Sigma_{\mathrm{ret}}, \Sigma_{\mathrm{int}})$. By Alur and Madhusudan (*Visibly Pushdown Languages*, *STOC 2004* / *JACM* 56(3), 2009), deterministic VPAs over a shared call/return/internal partition are effectively closed under symmetric difference via the synchronous product VPA $\mathcal{A}_{\triangle}$ of size $O(|\mathcal{A}(M_1)| \cdot |\mathcal{A}(M_2)|)$, and emptiness of $\mathcal{A}_{\triangle}$ is decidable in $O(|\mathcal{A}_{\triangle}|^3)$ time. Combining Abramsky–McCusker Full Abstraction, Theorem C, Lemma 3, and Theorem D:
$$
M_1 \simeq_{\mathrm{IA}} M_2 \;\Longleftrightarrow\; \mathrm{comp}(\llbracket M_1 \rrbracket) = \mathrm{comp}(\llbracket M_2 \rrbracket) \;\Longleftrightarrow\; L(\mathcal{A}_{\triangle}) = \emptyset.
$$
For general safe $\mathrm{IA}_4$ terms (which may contain internal $\beta$-redexes of unbounded order), strong normalization of $\to_{\beta_s}$ (Blum–Ong Lemma 1.19) ensures effective construction of $M_1^*, M_2^*$, giving unconditional **decidability**. When $M_1, M_2$ are $\beta$-normal or internal-order-$\le 4$ safe $\mathrm{IA}_4$ terms, $\beta_s$-normalization terminates within an exponential tower of height $\le 4$ in $|M|$, and $|Q|, |\Gamma|$ are singly exponential in $|M^*|$ (since $|S_B| \le |D|^{k_B}$ and $|\mathrm{lcs}| \le D(M^*)$), yielding an **elementary time** decision procedure (exponential tower height at most $5$). $\blacksquare$

---

## 3. Proof of Theorem 2 (Non-Conservativity in Safe $\mathrm{IA}$ at Order $2$)

Fix any finite domain $D = \{0, \dots, d-1\}$ with $d \ge 2$, let $T_2 := ((\mathtt{com}, \mathtt{com}) \to \mathtt{com}) \to \mathtt{com}$, let $\Omega_{T_2} := \lambda h^{(\mathtt{com}, \mathtt{com}) \to \mathtt{com}}.\, \Omega_{\mathtt{com}} : T_2$, and consider the closed order-$2$ term $M_1 : T_2$:
$$
M_1 \;=\; \lambda h^{(\mathtt{com}, \mathtt{com}) \to \mathtt{com}}.\; \mathtt{new}_{\mathtt{com}}\Big(\lambda x^{\mathtt{var}}.\; h(x := 1,\, \Omega_{\mathtt{com}});\; (\mathtt{if}\; !x = 1\; \mathtt{then}\; \mathtt{skip}\; \mathtt{else}\; \Omega_{\mathtt{com}});\; h(\Omega_{\mathtt{com}},\, x := 0);\; (\mathtt{if}\; !x = 0\; \mathtt{then}\; \mathtt{skip}\; \mathtt{else}\; \Omega_{\mathtt{com}})\Big).
$$

1. **Strict safety:** Inside $\lambda x^{\mathtt{var}}.\, (\cdots)$ (order $1$), the sole free variable is $h$ of order $1 \ge 1$; every inner subterm has order $0$. Thus $M_1$ is strictly safe even when $\mathtt{new}_{\mathtt{com}} : (\mathtt{var} \to \mathtt{com}) \to \mathtt{com}$ is treated as an order-$2$ constant.
2. **$M_1 \not\simeq_{\mathrm{IA}} \Omega_{T_2}$:** The unsafe $\mathrm{IA}_2$ context
   $$
   C_{\mathrm{unsafe}}[\cdot] \;=\; \mathtt{new}_{\mathtt{com}}\Big(\lambda c^{\mathtt{var}}.\; [\cdot]\big(\lambda a^{\mathtt{com}}\, b^{\mathtt{com}}.\; \mathtt{if}\; !c = 0\; \mathtt{then}\; (c := 1;\, a)\; \mathtt{else}\; b\big)\Big)
   $$
   (unsafe because $c : \mathtt{var}$ of order $0$ occurs free inside $\lambda a\, b.\, \cdots$ of order $1$) uses only values $0, 1 \in D$ (valid for every $d \ge 2$) and yields $C_{\mathrm{unsafe}}[M_1] \Downarrow \mathtt{skip}$ whereas $C_{\mathrm{unsafe}}[\Omega_{T_2}] \Uparrow$.
3. **$M_1 \simeq_{\mathrm{safe}\text{-}\mathrm{IA}} \Omega_{T_2}$:** Let $C_{\mathrm{safe}}[\cdot]$ be any closed safe $\mathrm{IA}$ context of arbitrary order (even with $\mathtt{while}$, $\mathtt{mkvar}/\mathtt{mkvar}_d$, and binder-$\mathtt{new}$). Introduce a fresh constant $m_1 : T_2$ and apply safe $\beta_s$-normalization (Blum–Ong, Lemma 1.18 and Lemma 1.19) to the closed safe ground term $C_{\mathrm{safe}}[m_1] : \mathtt{com}$, obtaining a closed safe $\beta$-normal ground term $P[m_1] : \mathtt{com}$ with identical operational semantics when $m_1$ is replaced by $M_1$ or $\Omega_{T_2}$.

   In any closed $\beta$-normal ground term $P[m_1]$ of $\mathrm{IA}$, the only binders that can syntactically enclose an operand $H : (\mathtt{com}, \mathtt{com}) \to \mathtt{com}$ of an application $m_1\, H$ are $\mathtt{new}$, $\mathtt{mkvar}$, or an enclosing $m_1$'s argument abstraction $\lambda a\, b$ — **all** of which bind strictly order-$0$ variables ($\mathtt{var}$, $\mathtt{exp}$, or $\mathtt{com}$). By Blum–Ong Lemma 1.6 (`lem:ordfreevar`), no variable of order $0$ can occur free inside a safe subterm $H$ of order $1$. This holds whether $H$ is a syntactic $\lambda$-abstraction or a non-$\lambda$ order-$1$ head (such as $\mathtt{seq}_{\mathtt{com}}$ or a partially applied constant); moreover, substituting the closed deterministic term $M_1$ for any occurrences of $m_1$ inside $H$ preserves closedness and determinism. Hence every argument $H[M_1/m_1]$ supplied to $M_1$ at runtime is a **closed**, deterministic term of type $(\mathtt{com}, \mathtt{com}) \to \mathtt{com}$ with zero access to persistent state outside itself.

   Consequently, every invocation of $H[M_1/m_1](a, b)$ starts with a fresh local store, so its first external action on $(a, b)$ is identical on Call 1 ($H[M_1/m_1](x := 1, \Omega_{\mathtt{com}})$) and Call 2 ($H[M_1/m_1](\Omega_{\mathtt{com}}, x := 0)$):
   - if $H[M_1/m_1]$ first evaluates $a$, Call 2 evaluates $\Omega_{\mathtt{com}}$ and diverges;
   - if $H[M_1/m_1]$ first evaluates $b$, Call 1 evaluates $\Omega_{\mathtt{com}}$ and diverges;
   - if $H[M_1/m_1]$ evaluates neither $a$ nor $b$ (returns $\mathtt{skip}$ or diverges internally), Call 1 either diverges inside $H[M_1/m_1]$ or returns leaving $!x = 0 \neq 1$ (since $d \ge 2$), so $\mathtt{if}\; !x = 1$ diverges.

   Thus every runtime invocation of $M_1$ inside $C_{\mathrm{safe}}[M_1]$ diverges identically to $\Omega_{T_2}$, giving $C_{\mathrm{safe}}[M_1] \Downarrow \iff C_{\mathrm{safe}}[\Omega_{T_2}] \Downarrow$ for every closed safe $\mathrm{IA}$ context $C_{\mathrm{safe}}[\cdot]$. $\blacksquare$

---

## 4. Non-Claims and Scope Limits

1. **Standard $\mathrm{IA}$ vs. safe-context-only equivalence:** Theorem 1 proves decidability of standard $\mathrm{IA}$-observational equivalence $\simeq_{\mathrm{IA}}$ (all $\mathrm{IA}$ contexts, with $\mathtt{mkvar}$, matching Abramsky–McCusker's fully abstract game model and Murawski's *LICS 2003* / *TOCL 2005* setting). By Theorem 2, safe-context-only observational equivalence $\simeq_{\mathrm{safe}\text{-}\mathrm{IA}}$ strictly differs from $\simeq_{\mathrm{IA}}$ already at safe $\mathrm{IA}_2$; decidability of $\simeq_{\mathrm{safe}\text{-}\mathrm{IA}}$ at safe $\mathrm{IA}_4$ remains a distinct open problem.
2. **Pure safe STLC / PCF conservativity:** Theorem 2 refutes context conservativity specifically for finitary safe $\mathrm{IA}$ (using local ground state $\mathtt{new}$); Blum and Ong's conservativity question (`arXiv:0901.2399v3`, §5 p. 31) for pure safe simply-typed $\lambda$-calculus / safe PCF without mutable state is not settled here.
3. **Good-variable-only $\mathrm{IA}$ (without $\mathtt{mkvar}$):** Theorem 1 relies on Abramsky–McCusker Full Abstraction for standard $\mathrm{IA}$ with $\mathtt{mkvar}$; restricting contexts to good variables only (without $\mathtt{mkvar}$) is outside the scope of Theorem 1.
4. **Verification and formalization status:** Key lemmas, arena properties, 2-phase un-interleaving, VPA compilation, and the Theorem 2 separation are checked in exact arithmetic by [verify.py](verify.py). This proof has not been externally peer-reviewed and is not formalized in Lean 4.
