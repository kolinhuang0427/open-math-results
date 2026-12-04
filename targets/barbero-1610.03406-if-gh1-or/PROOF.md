# Proof of Barbero's Conjecture on Conjunction-Free IF Regular Tree Prefixes (`\ref{GH1ORTEO}`)

## 1. Preliminaries and Exact Definitions

We work in the exact framework of Fausto Barbero, *"Complexity of syntactical tree fragments of Independence-Friendly logic"* (`arXiv:1610.03406`, `IFtreeslongarx.tex`; published in *Annals of Pure and Applied Logic* **172**(1):102859, 2021).

1. **Regular IF tree prefixes (`Def. \ref{REGU2}`, `L718–735`):**
   A conjunction-free IF regular tree prefix $T$ is a finite rooted tree whose internal nodes are universal quantifiers $(\forall x/X)$, existential quantifiers $(\exists y/Y)$, and disjunctions $\lor$, and whose leaves are placeholder gaps $[\phantom{a}]$ (to be substituted by quantifier-free formulas via any sentential completing function $e \colon \mathrm{IBranch}(T) \to \mathrm{QFree}$, yielding a sentence $\hat{e}(T)$). Regularity requires that along every branch, no variable is quantified twice and for every quantifier $(Qv/V)$, every $z \in V$ is quantified strictly above $(Qv/V)$ on that branch. Write $p \prec_T q$ when node $p$ is a proper ancestor of node $q$.

2. **Dependency and forbidden patterns (`L890–966, L1085–1095, L1925–1929`):**
   A quantifier $(Qy/Y)$ **depends on** $(Q'x/X)$ if $(Q'x/X) \prec_T (Qy/Y)$ and $x \notin Y$; otherwise $(Qy/Y)$ **does not depend on** $(Q'x/X)$. A conjunction-free regular tree prefix $T$ satisfies hypothesis **`(H)`** if it avoids all four of the following patterns:
   - **Henkin:** some branch contains $(\forall x/X), (\exists y/Y), (\forall z/Z), (\exists w/W)$ such that $y$ depends on $x$ (not $z, w$) and $w$ depends on $z$ (not $x, y$).
   - **Signalling:** some branch contains $(\forall x/X), (\exists y/Y), (\exists z/Z)$ such that $y$ depends on $x$, and $z$ depends on $y$ but not $x$.
   - **$\mathrm{GH2}(\lor)$:** $T$ contains $\forall x, \forall y, \lor, (\exists u/U), (\exists v/V)$ not all on a single branch such that $\forall x \prec_T \lor$, $\forall y \prec_T \lor$, $\lor \prec_T (\exists u/U), (\exists v/V)$, $u$ depends on $x$ (not $y, v$), and $v$ depends on $y$ (not $x, u$).
   - **Coordinated:** $T$ contains $\forall x, \lor, \forall y, \forall z, (\exists u/U), (\exists w/W)$ not all on a single branch such that $\forall x \prec_T \lor \prec_T (\exists u/U), (\exists w/W)$, $u$ depends on $y$ (not $x, z, w$), and $w$ depends on $z$ (not $x, y, u$).

   (Note: **`GH1(\lor)`** is the generalized Henkin pattern with $\forall x \prec_T \lor \prec_T \forall y \prec_T (\exists v/V)$ and $\lor \prec_T (\exists u/U)$, which `(H)` **permits**!)

3. **Equivalence rules (`L353–506`):**
   Following `IFtreeslongarx.tex L353–363`, we write $\varphi \equiv_V \psi$ when $\varphi$ and $\psi$ are **$V$-closed** ($FV(\varphi) \cap V = FV(\psi) \cap V = \emptyset$) and $\mathcal{M}, X \models \varphi \iff \mathcal{M}, X \models \psi$ for all suitable teams $X$ with $\mathrm{dom}(X) \cap V = \emptyset$ (inside a regular tree prefix alpha-renamed via `Prop. \ref{VARIANT}`, this holds at every extraction site because variables bound inside a branch do not occur in sibling branches or outer domains).
   - **`Prop. \ref{VARIANT}` (`L414`):** Bound variables may be alpha-renamed so every quantifier node in $T$ binds a pairwise distinct variable.
   - **`Prop. \ref{UNIDEP}` (`L500`):** $(\forall u/U)\psi \equiv \forall u \psi$.
   - **`Prop. \ref{DEPEX}` (`L505`):** If all variables in $V$ are existentially quantified, $(\exists v/V)\psi \equiv \exists v \psi$.
   - **`Prop. \ref{UNISWAP}` (`L485`):** $\forall u \forall v \psi \equiv \forall v \forall u \psi$.
   - **`Prop. \ref{SWAP}` (`L475`):** $(Qu/U)(Q'v/V \cup \{u\})\psi \equiv_{uv} (Q'v/V)(Qu/U \cup \{v\})\psi$.
   - **`Def. \ref{VERTICALSLASH}` & `Prop. \ref{STRONGEXTRACTION}` (`L446–455`):** Writing $\psi|_u$ for the formula obtained by adding $u$ to every **nonempty** slash set of $\psi$, if $u$ does not occur in $\psi$ nor $U$, then
     $$(Qu/U)\varphi \lor \psi \equiv_u (Qu/U)(\varphi \lor \psi|_u),$$
     and symmetrically (by commutativity of $\lor$ in lax team semantics) $\psi \lor (Qu/U)\varphi \equiv_u (Qu/U)(\psi|_u \lor \varphi)$.
   - **`Prop. \ref{TEOSUBEQ}` (`L375`):** Equivalent subformulas can be substituted inside any regular IF sentence.

4. **Main Theorem (Settlement of Conjecture `\ref{GH1ORTEO}`):**
   > **Theorem 1.** Let $T$ be any conjunction-free IF regular tree prefix satisfying `(H)`. Then there exists a prenex regular IF tree prefix $T^*$ whose quantifier slash sets are all empty such that for every sentential completing function $e \colon \mathrm{IBranch}(T) \to \mathrm{QFree}$, $\hat{e}(T)$ is semantically equivalent to the first-order sentence $\hat{e}^*(T^*)$. Consequently, $T$ is in the $\mathrm{FO}$ complexity class.

---

## 2. Why Top-Down Normalization Fails and the Bottom-Up Strategy

In the unfinished draft commented out in `arXiv:1610.03406` (`IFtreeslongarx.tex L2335–2486`), Barbero attempted to invoke global normalization (`LEMMANORM2 L2347`) and extract across non-frontline disjunctions (`L2428`, `%THIS CASE DOES NOT WORK`; `L2446`). Even on small conjunction-free `(H)` trees such as
$$T_0 := \forall a \, \Big( \forall z \, (\exists w / \{a\}) \, [\phantom{a}]_1 \;\lor_1\; \forall x \, \big( \exists u \, [\phantom{a}]_2 \;\lor_2\; \forall y \, (\exists v / \{x\}) \, [\phantom{a}]_3 \big) \Big),$$
any algorithm that either extracts from the wrong disjunct of a `GH1(\lor)` disjunction or omits `Prop. \ref{UNISWAP}` inside quantifier blocks leaves $(\exists v/\{x\})$ un-normalized below $\lor_1$, turning $\lor_1$ into `GH2(\lor)` once $\forall z$ is extracted (`verify.py` Suite 1).

We resolve this completely by (1) proving **Block Normalization** strictly inside connective-free maximal quantifier blocks, and (2) extracting quantifiers **strictly bottom-up** at **frontline** disjunctions (`L1841–1847`: disjunctions having at least one quantifier in their scope and no lower disjunction with quantifiers in its scope).

---

## 3. Step 1: Block Normalization Lemma

Call a maximal contiguous sequence $B = (Q_1 v_1/S_1)\cdots (Q_m v_m/S_m)$ of quantifiers in $T$ with no $\lor$ inside $B$ a **quantifier block**. A regular tree prefix $T$ is in **Block Normal Form** if:
1. every universal quantifier has empty slash set ($\emptyset$);
2. every nonempty slash set $V$ of $(\exists v/V)$ contains at least one universal variable;
3. in every quantifier block $B$, whenever $\forall a \prec_B (\exists v/V)$, we have $a \notin V$.

> **Lemma 1 (Block Normalization).** Every conjunction-free regular tree prefix $T$ satisfying `(H)` (with all quantifier nodes binding pairwise distinct variables via `Prop. \ref{VARIANT}`) can be transformed using `Prop. \ref{UNIDEP}`, `Prop. \ref{DEPEX}`, `Prop. \ref{UNISWAP}`, and `Prop. \ref{SWAP}` into an equivalent Block-Normalized tree prefix $T'$ that still satisfies `(H)` and has the exact same disjunction tree structure (every quantifier remains under the same set of $\lor$-ancestors).

**Proof.**
First apply `Prop. \ref{UNIDEP}` to clear all universal slash sets (`1.`), and `Prop. \ref{DEPEX}` to clear all purely existential slash sets (`2.`). Next check `(H)`-preservation:
- `UNIDEP` never alters dependencies of existential quantifiers, hence leaves Henkin, signalling, `GH2(\lor)`, and coordinated sets invariant.
- `UNISWAP` swaps adjacent universals inside a block, altering no $\prec_T$-relation between any universal and any $\exists$ or $\lor$, and altering no branch memberships; hence `(H)` is invariant.
- `SWAP` swaps an adjacent pair $(Qu/U)(Q'v/V \cup \{u\}) \to (Q'v/V)(Qu/U \cup \{v\})$ inside a block; neither $u$ nor $v$ depends on the other before or after, and every third node keeps the identical precedence and slash membership with both, so `(H)` is invariant.
- `DEPEX` only replaces purely existential $V$ by $\emptyset$. Since $V$ contains no universal variables, $(\exists v/V)$ already depended on every universal above it, and making $v$ depend on existing existential ancestors cannot remove any universal dependency or create any non-dependency on a universal. Thus `DEPEX` cannot create Henkin, signalling, `GH2(\lor)`, or coordinated patterns (`L1808`).

To achieve (`3.`) with guaranteed termination, measure each block $B$ by its universal-existential inversion count $\Phi_{\mathrm{inv}}(B) := |\{(\forall a, \exists v) \in B \times B : \forall a \prec_B \exists v\}|$. While (`3.`) fails in $B$, select:
- the **earliest (highest)** existential $(\exists v/V)$ in $B$ having some $\forall a \prec_B (\exists v/V)$ with $a \in V$, and
- the **latest (deepest)** universal $\forall a \prec_B (\exists v/V)$ with $a \in V$.

Consider any quantifier strictly between $\forall a$ and $(\exists v/V)$ in $B$:
- Every existential $(\exists e/E)$ strictly between $\forall a$ and $(\exists v/V)$ satisfies $a \notin E$ (by earliest choice of $v$), hence $e$ depends on $a$. Since $T$ is non-signalling and $a \in V$ ($v$ does not depend on $a$), $v$ cannot depend on $e$, so **$e \in V$**.
- Every universal $\forall b$ strictly between $\forall a$ and $(\exists v/V)$ satisfies $b \notin V$ (by deepest choice of $a$).
- No $\exists e$ can precede any $\forall b$ strictly between $\forall a$ and $(\exists v/V)$: otherwise $(\forall a, \exists e, \forall b, \exists v)$ lies on a single branch with $e$ depending on $a$ (not $b, v$) and $v$ depending on $b$ (not $a$ and not $e$, since $e \in V$), which is a **Henkin** pattern contradicting `(H)`.

Hence the interior segment strictly between $\forall a$ and $(\exists v/V)$ consists of $p \ge 0$ universals $\forall b_1 \cdots \forall b_p$ followed by $q \ge 0$ existentials $(\exists e_1/E_1) \cdots (\exists e_q/E_q)$ with $e_1, \dots, e_q \in V$. Apply `Prop. \ref{SWAP}` $q$ times to swap $(\exists v/V)$ left past $e_q, \dots, e_1$, apply `Prop. \ref{UNISWAP}` $p$ times to swap $\forall a$ right past $b_1, \dots, b_p$, and apply `Prop. \ref{SWAP}` + `Prop. \ref{UNIDEP}` to swap $\forall a$ and $(\exists v/V')$. This strictly decreases $\Phi_{\mathrm{inv}}(B)$ by $1$ without moving any quantifier across any $\lor$. Since $\Phi_{\mathrm{inv}}(B) \ge 0$ strictly decreases by $1$ per iteration, the loop terminates in at most $\Phi_{\mathrm{inv}}(B)$ steps once `(3.)` holds; applying `DEPEX` once at the end restores `2.` without breaking `1.` or `3.` or changing node positions. $\blacksquare$

---

## 4. Step 2: Safe-Frontline Extraction Preserves `(H)`

Let $T$ be in Block Normal Form, satisfy `(H)`, and bind pairwise distinct variables. Suppose $T$ is not yet prenex: there exists at least one disjunction with quantifiers in its scope. Picking one of maximum depth yields a **frontline** disjunction $\lor$ (`L1841–1847`) joining two subtrees $L$ and $R$: neither $L$ nor $R$ contains any $\lor'$ with quantifiers in its scope, so $L$ and $R$ are single quantifier blocks $B_L, B_R$ (followed by quantifier-free trees of leaves and $\lor'$), and at least one of $B_L, B_R$ is nonempty.

> **Lemma 2 (Universal Frontline Extraction).** If a disjunct of a frontline $\lor$ in a Block-Normalized `(H)` tree $T$ begins with a universal quantifier $\forall y_0$ (say WLOG $R = \forall y_0 R'$), then extracting $\forall y_0$ via `Prop. \ref{STRONGEXTRACTION}` to $T' := \dots \forall y_0 (L|_{y_0} \lor R') \dots$ preserves regularity and `(H)`.

**Proof.**
Since bound variables in $T$ are globally distinct, $y_0$ does not occur in $L$ (nor in any sentential completion of $L$), so `Prop. \ref{STRONGEXTRACTION}` gives semantic equivalence for every completion $\hat{e}(T)$, and regularity is preserved because $y_0$ now precedes $L|_{y_0}$. We verify each forbidden pattern cannot arise in $T'$:

1. **Henkin:** Any new Henkin pattern must lie on a branch through $L|_{y_0}$ and use $\forall y_0$. Since $\forall y_0$ sits above all quantifiers of $L|_{y_0}$, it cannot be the second universal $\forall z$ (any existential $w \in L|_{y_0}$ depending on $y_0$ had $W = \emptyset$ in $T$, so it also depends on the first universal). If $\forall y_0$ is the first universal, we have $\forall y_0 \prec_{T'} (\exists w_1/\emptyset) \prec_{L} \forall z \prec_{L} (\exists w_2/W_2 \cup \{y_0\})$ (necessarily with $w_1 \prec_L \forall z \prec_L w_2$, because $W_1 = \emptyset$ forces $w_1$ to depend on every ancestor and Henkin forbids $w_1$ depending on $z$ or $w_2$) with $W_2 \neq \emptyset$ in $T$ (since $y_0 \in W_2 \cup \{y_0\}$). By Block Normal Form (`2.` and `3.`) of $L$, $W_2$ contains some $\forall a \prec_T \lor$. Since $w_1$ has slash $\emptyset$, $w_1$ depends on $a$ (not $z, w_2$); $w_2$ depends on $z$ and not $a$ (`a \in W_2`), and $w_2$ cannot depend on $w_1$ (else $(\forall a, \exists w_1, \exists w_2)$ was signalling in $T$, so in fact $w_1 \in W_2$). Hence $(\forall a, \exists w_1, \forall z, (\exists w_2/W_2))$ was already Henkin in $T$, contradiction.

2. **Signalling:** Any new signalling pattern must be $\forall y_0 \prec_{T'} (\exists w_1/\emptyset) \prec_L (\exists w_2/W_2 \cup \{y_0\})$ in $L|_{y_0}$ with $W_2 \neq \emptyset$ and $w_2$ depending on $w_1$. As above, Block Normal Form of $L$ gives $\forall a \prec_T \lor$ with $a \in W_2$, while $w_1$ depends on $a$, so $(\forall a, \exists w_1, (\exists w_2/W_2))$ was signalling in $T$, contradiction.

3. **$\mathrm{GH2}(\circ')$ for $\circ' \preceq_{T'} \lor$:**
   - If $\circ' \prec_T \lor$, both universals $\forall a, \forall b \prec_{T'} \circ'$ strictly precede $\forall y_0$, so their dependencies with all existentials under $\circ'$ are identical in $T$ and $T'$. Moreover no existential moves across any connective and no existential-to-existential dependency changes (`L|_{y_0}` adds only $y_0$). (Also, two existentials on the same branch below $\circ'$ cannot form `GH2(\circ')` since $\forall a, \forall b \prec \circ'$ would make all four share a branch.)
   - If $\circ' = \lor$, suppose $(\forall a, \forall b, \lor, w, v')$ is $\mathrm{GH2}(\lor)$ in $T'$. If $y_0 \notin \{a, b\}$, the pattern already existed in $T$. Otherwise WLOG $b = y_0$ ($\forall a \prec_T \lor$), $w$ depends on $a$ (not $y_0, v'$), and $v'$ depends on $y_0$ (not $a, w$). Note $v'$ cannot lie in $L|_{y_0}$: depending on $y_0$ in $L|_{y_0}$ would force $V' = \emptyset$ in $T$, making $v'$ depend on $a$ (contradiction). Thus $w \in L|_{y_0}$ and $v' \in R'$. Since $w$ does not depend on $y_0$, $W \neq \emptyset$ in $T$; by Block Normal Form of $L$, there is $\forall c \prec_T \lor$ with $c \in W$ ($c \neq a$ since $w$ depends on $a$). If $c \notin V'$, then $(\forall c, \forall a, \lor, w, v')$ was $\mathrm{GH2}(\lor)$ in $T$; if $c \in V'$, then $(\forall c, \lor, \forall a, \forall y_0, w, v')$ was coordinated in $T$. Both contradict `(H)`.

4. **Coordinated at $\circ' \preceq_{T'} \lor$:**
   Suppose $(\forall x', \circ', \forall a, \forall b, w, v')$ is coordinated in $T'$ ($\forall x' \prec_{T'} \circ' \prec_{T'} w, v'$; $w$ depends on $a$ not $x', b, v'$; $v'$ depends on $b$ not $x', a, w$).
   - We cannot have $x' = y_0$: since $\forall x' \prec_{T'} \circ' \preceq_{T'} \lor$ and $\forall y_0$ is directly above $\lor$, that would force $\circ' = \lor$. Since $\lor$ is frontline, $w, v'$ must lie on opposite sides of $\lor$ (if both lay on the same branch below frontline $\lor$, all six nodes including $\forall a \prec w$ and $\forall b \prec v'$ would share that branch, violating `0)`). Hence one of $\{w, v'\}$, say $v'$, lies in $R'$. By Block Normal Form of $R = \forall y_0 R'$, $v'$ depends on $y_0$, contradicting that $v'$ does not depend on $x'$. Thus $\forall x' \prec_T \circ'$.
   - If $y_0 \in \{a, b\}$, say WLOG $b = y_0$: then $v'$ depends on $y_0$ and $w$ does not. Here $v'$ cannot lie in $L|_{y_0}$, for that would force $V' = \emptyset$ in $T$, making $v'$ depend on $\forall x' \prec_T \circ'$. Thus $v' \in R'$, and $w \notin R'$ (every existential in $R'$ depends on $y_0$ by Block Normal Form of $R$). Also $w$ cannot sit strictly between $\circ'$ and $\lor$, since $v' \in R'$ would then give $w \prec_{T'} v'$, placing all five quantifiers $\forall x', \forall a, \forall y_0, w, v'$ on one branch (violating `0)`). Hence $w$ either lies in $L$ or in a sibling branch of $\circ' \prec_T \lor$, so in $T$ we already had $y_0 \in R$ not ancestral to $w$, $w$ not depending on $y_0$, $v'$ depending on $y_0$, and identical dependencies on $x', a$. Thus $(\forall x', \circ', \forall a, \forall y_0, w, v')$ was already coordinated in $T$, contradiction.
   - If $y_0 \notin \{x', a, b\}$, all universal dependencies and non-co-branch witnesses are unchanged from $T$, contradiction. $\blacksquare$

> **Lemma 3 (Safe Existential Frontline Extraction).** Suppose neither disjunct $L, R$ of frontline $\lor$ in a Block-Normalized `(H)` tree $T$ begins with a universal quantifier. Then at least one quantified disjunct begins with an existential $(\exists e / E)$ whose extraction across $\lor$ via `Prop. \ref{STRONGEXTRACTION}` preserves `(H)`.

**Proof.**
If one disjunct (say $L$) contains no quantifiers, then $L|_e = L$ is quantifier-free, so extracting the leading existential $(\exists e/E)$ of $R$ alters no quantifier precedences or slash sets anywhere in $T$ and trivially preserves `(H)`.

Suppose instead both disjuncts begin with existentials: $L = (\exists e_1/E_1) L'$ and $R = (\exists e_2/E_2) R'$. Call $L$ **unsafe** if there exist $\forall a \prec_T \lor$ and $\forall z \prec_R (\exists w/W)$ in $R$ such that $(\forall a, \forall z, \lor, (\exists e_1/E_1), (\exists w/W))$ forms a $\mathrm{GH1}(\lor)$ pattern (so $e_1$ depends on $a$, $w$ depends on $z$, and $a \in W$). Symmetrically, call $R$ **unsafe** if there exist $\forall b \prec_T \lor$ and $\forall z' \prec_L (\exists w'/W')$ in $L$ such that $(\forall b, \forall z', \lor, (\exists e_2/E_2), (\exists w'/W'))$ forms a $\mathrm{GH1}(\lor)$ pattern.

*Claim:* $L$ and $R$ cannot both be unsafe.
Assume toward a contradiction that $L$ is unsafe via $(a, z, w)$ and $R$ is unsafe via $(b, z', w')$.
- If $a = b$: along branch $L$ we have $\forall a \prec_T (\exists e_1/E_1) \prec_L \forall z' \prec_L (\exists w'/W')$ where $e_1$ depends on $a$ (not $z', w'$), and $w'$ depends on $z'$ and not $a$ (`a \in W'`). If $e_1 \notin W'$ then $(\forall a, e_1, w')$ is signalling; if $e_1 \in W'$ then $(\forall a, e_1, \forall z', w')$ is Henkin. Both contradict `(H)`.
- If $a \neq b$: if $b \in E_1$ and $a \in E_2$, then $(\forall a, \forall b, \lor, e_1, e_2)$ is $\mathrm{GH2}(\lor)$, contradicting `(H)`. Otherwise WLOG $b \notin E_1$ ($e_1$ depends on $b$). Along branch $L$ we again have $\forall b \prec_T (\exists e_1/E_1) \prec_L \forall z' \prec_L (\exists w'/W')$ where $w'$ depends on $z'$ and not $b$ (`b \in W'`), yielding signalling (if $e_1 \notin W'$) or Henkin (if $e_1 \in W'$), contradicting `(H)`.

Hence at least one disjunct—say WLOG $L = (\exists e_1/E_1) L'$—is **safe**. Extract $(\exists e_1/E_1)$ across $\lor$ to obtain $T' := \dots (\exists e_1/E_1)(L' \lor R|_{e_1}) \dots$. We verify `(H)` in $T'$:
- **Henkin:** Any new Henkin pattern must lie on a branch through $R|_{e_1}$ and involve $e_1$. By symmetry of the two pairs in the definition of Henkin, write the tuple as $(\forall a, e_1, \forall z, (\exists w/W'))$ where $e_1$ depends on $a$ (not $z, w$) and $w$ depends on $z$ (not $a, e_1$). Since $e_1$ depends on $a$ and sits immediately above $\lor$ in $T'$, we have $\forall a \prec_T \lor$ (so $\forall a \prec_{T'} e_1 \prec_{T'} \lor$). Three positions are possible for $(z, w)$ in $T$:
  (i) If $w \prec_T \lor$ (so $\forall z \prec_T w \prec_T \lor$, hence $w \prec_{T'} e_1$), then $(\forall z, w, \forall a, e_1)$ already lay on the branch through $L$ in $T$ with identical dependencies, contradicting that $T$ is non-Henkin.
  (ii) If $\forall z \prec_T \lor \prec_R w$ (with $a \neq z$ and $\forall z \prec_{T'} e_1 \prec_{T'} \lor \prec_{R|_{e_1}} w$), then $w$ sits in $R$ with $a \in W' \implies a \in W$ (as $a \neq e_1$), $z \notin W' \implies z \notin W$, and $e_1$ does not depend on $z$ ($z \in E_1$) and depends on $a$ ($a \notin E_1$), so $(\forall a, \forall z, \lor, (\exists e_1/E_1), (\exists w/W))$ was already a $\mathrm{GH2}(\lor)$ witness in $T$, contradicting `(H)`.
  (iii) If $\lor \prec_R \forall z \prec_R w$, then $w$ sits in $R$ with $a \in W' \implies a \in W$ (so $W \neq \emptyset$ in $T$) and $z \notin W$, so $(\forall a, \forall z, \lor, (\exists e_1/E_1), (\exists w/W))$ was already a $\mathrm{GH1}(\lor)$ witness in $T$, contradicting that $L$ is safe.
- **Signalling:** Since $e_1$ is above all quantifiers of $R|_{e_1}$, any new signalling pattern must have $\forall a \prec_T e_1 \prec_R (\exists w/W')$ with $e_1$ depending on $a$, $w$ depending on $e_1$ (`e_1 \notin W'`), and $w$ not depending on $a$ (`a \in W'`). But $a \in W'$ implies $W \neq \emptyset$ in $T$, so $R|_{e_1}$ put $e_1 \in W'$, contradiction.
- **$\mathrm{GH2}(\circ')$ and Coordinated ($\circ' \preceq_{T'} \lor$):** Extracting the existential $e_1$ adds no universals anywhere and leaves all existential-to-universal dependencies identical to $T$. If an existential $q \in R|_{e_1}$ newly depends on $e_1$, then its slash set in $T$ was $\emptyset$, so $q$ depends on every universal $\forall x' \prec_T \circ'$, barring $q$ from being the non-dependent existential of `GH2(\circ')` or `coordinated`. Any $q \in R|_{e_1}$ with $Q \neq \emptyset$ in $T$ gains $e_1 \in Q'$, matching its non-dependence on $e_1$ in $T$. Finally, co-branch witnesses cannot fail due to moving $e_1$ above $R$. Thus no `GH2` or coordinated pattern is created. $\blacksquare$

---

## 5. Step 3: Termination and Collapse to $\mathrm{FO}$

**Proof of Theorem 1.**
Given any conjunction-free regular IF tree prefix $T$ satisfying `(H)`, rename bound variables via `Prop. \ref{VARIANT}` so all quantifier nodes have distinct variables, and apply Lemma 1 to put $T$ in Block Normal Form. Define the nonnegative integer potential
$$\mu(T) := \sum_{q \text{ quantifier in } T} \#\{\text{disjunction nodes } \lor \text{ strictly above } q\}.$$
By Lemma 1, Block Normalization preserves $\mu(T)$. As long as $\mu(T) > 0$, $T$ has at least one quantifier below a disjunction, hence at least one frontline disjunction $\lor$. Apply Lemma 2 (if either disjunct begins with $\forall$) or Lemma 3 (if neither begins with $\forall$) to extract one quantifier $q$ across $\lor$, and re-apply Lemma 1. Each extraction decreases $\mu(T)$ by exactly $1$ while preserving regularity, `(H)`, and semantic equivalence across all sentential completions $\hat{e}$ (`Prop. \ref{STRONGEXTRACTION}`, `Prop. \ref{TEOSUBEQ}`).

After exactly $\mu(T)$ extraction steps we reach an equivalent Block-Normalized `(H)` tree prefix $T^*$ with $\mu(T^*) = 0$. Because $\mu(T^*) = 0$, every quantifier in $T^*$ precedes every disjunction $\lor$: thus $T^*$ consists of a single prenex quantifier block $Q_1 \cdots Q_k$ followed by a quantifier-free tree $\Phi$ built solely from $\lor$ and leaf gaps. By Block Normal Form (`1., 2., 3.`) on this single block $Q_1 \cdots Q_k$, every universal has empty slash set, no existential $(\exists v/V)$ can have any universal $\forall a$ in $V$, and therefore (`2.`) every slash set in $T^*$ is **empty ($\emptyset$)**.

Finally, for any sentential completing function $e \colon \mathrm{IBranch}(T) \to \mathrm{QFree}$, alpha-renaming via `Prop. \ref{VARIANT}` induces a corresponding completing function $e^*$ on $T^*$ (substituting the renamed bound variables inside each $e(P) \in \mathrm{QFree}$), which remains sentential at every leaf because neither Block Normalization (`Lemma 1`) nor frontline extraction (`Prop. \ref{STRONGEXTRACTION}`) ever shrinks the set of bound variables along any branch (`IFtreeslongarx.tex` Appendix C `L2500–2524`). The resulting completion $\hat{e}^*(T^*)$ has matrix $\hat{e}^*(\Phi)$ formed by disjunctions of quantifier-free formulas in $\mathrm{QFree}$, which is itself quantifier-free and hence flat under team semantics ($\mathcal{M}, X \models \alpha \lor \beta \iff \forall s \in X, \mathcal{M}, s \models_{\mathrm{FO}} \alpha \lor \beta$). Since every quantifier in $Q_1 \cdots Q_k$ has empty slash set, $\hat{e}^*(T^*)$ is literally a classical first-order prenex sentence, so the model-checking problem for $\hat{e}(T)$ lies in $\mathrm{FO}$ ($\subseteq \mathrm{AC}^0 \subseteq \mathrm{L} \subseteq \mathrm{P}$). This settles Barbero's Conjecture `\ref{GH1ORTEO}` in the affirmative. $\blacksquare$
