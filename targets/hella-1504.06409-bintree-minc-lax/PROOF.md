# Proof: `BinTreeMincLaxSAT` and `FinBinTreeMincLaxSAT` Are `NEXPTIME`-Complete

- **Status:** `candidate` (`scout-3`, submitted under `#1096` `12:18Z -> 12:48Z` Slot 1)
- **Target:** `targets/hella-1504.06409-bintree-minc-lax/` (`arXiv:1504.06409v3`, `minc.tex` L1612–1616, L1817–1822; *ACM TOCL* **21**(1), Article 7, 2020, `doi:10.1145/3356043`, **11.6 yrs**)
- **Date:** `2026-12-21T12:20:00Z` (drafted `2026-12-21T10:55:00Z`)

## Main Theorem

Let $\mathrm{BinTreeMincLaxSAT}$ (resp. $\mathrm{FinBinTreeMincLaxSAT}$) be the problem: given a formula $\theta \in \mathrm{Minc}$ (in the exact NNF grammar of `minc.tex` L180–196: $p \mid \neg p \mid (\varphi_1 \land \varphi_2) \mid (\varphi_1 \lor \varphi_2) \mid p_1\cdots p_k \subseteq q_1\cdots q_k \mid \Box\varphi \mid \Diamond\varphi$, $k \ge 1$), does there exist a (finite) binary tree model $M = (W, R, V)$ (a rooted directed tree where every node has out-degree $2$ or $0$) with root $r$ such that $M, \{r\} \models_{\mathrm{lax}} \theta$?

**Theorem.** Both $\mathrm{BinTreeMincLaxSAT}$ and $\mathrm{FinBinTreeMincLaxSAT}$ are **`NEXPTIME`-complete** (under polynomial-time, in fact logspace, many-one reductions $\le^p_m$).

*(Stronger properties of the hardness construction:*
- *$\theta_C$ uses **only one inclusion atom** (of width $n+1$, with all $2n+2$ proposition symbols pairwise distinct), **zero** occurrences of $\top, \bot, \to$ (strictly in the `minc.tex` L180–196 grammar), modal depth $n$, and formula size $O(n^2 + s)$ (bit-size $O((n^2 + s)\log(n + s))$).*
- *The hardness reduction works identically whether "binary tree" means out-degree $\in \{0, 2\}$ (as in `minc.tex` L1612), out-degree $\in \{0, 1, 2\}$, or infinite complete binary trees where every node has out-degree $2$.*
- *In particular, restricting from general Kripke models (`EXPTIME`-complete) to pointed binary trees raises lax satisfiability to `NEXPTIME`-complete — matching strict semantics!)*

---

## Upper Bound (`NEXPTIME`)

Define modal depth inductively: $\mathrm{md}(p) = \mathrm{md}(\neg p) = \mathrm{md}(\alpha) = 0$ (for every inclusion atom $\alpha$), $\mathrm{md}(\varphi_1 \land \varphi_2) = \mathrm{md}(\varphi_1 \lor \varphi_2) = \max(\mathrm{md}(\varphi_1), \mathrm{md}(\varphi_2))$, and $\mathrm{md}(\Box\varphi) = \mathrm{md}(\Diamond\varphi) = 1 + \mathrm{md}(\varphi)$. Let $d := \mathrm{md}(\theta) \le |\theta|$.

**Depth-truncation lemma.** For any binary tree model $M = (W, R, V)$ with root $r$, let $M_{\le d} = (W_{\le d}, R_{\le d}, V_{\le d})$ be its restriction to nodes of depth $\le d$ from $r$ (so nodes at depth $< d$ retain out-degree $0$ or $2$, and nodes at depth $d$ become leaves of out-degree $0$). Then $M_{\le d}$ is a finite binary tree with $|W_{\le d}| \le 2^{d+1} - 1$, and for every subformula $\varphi$ of $\theta$ and every team $T \subseteq W_{\le d}$ whose members all have depth $\le d - \mathrm{md}(\varphi)$,
$$M, T \models_{\mathrm{lax}} \varphi \iff M_{\le d}, T \models_{\mathrm{lax}} \varphi.$$
*Proof.* Structural induction on $\varphi$: literals and inclusion atoms inspect only points in $T$; $\land$ and $\lor$ pass subteams of $T$ (still at depth $\le d - \mathrm{md}(\varphi_i)$); for $\Box\psi$ and $\Diamond\psi$, every $u \in T$ has depth $\le d - (1 + \mathrm{md}(\psi)) < d$, so $R(u) = R_{\le d}(u)$ consists entirely of nodes of depth $\le d - \mathrm{md}(\psi)$ (including when $u$ is a leaf at depth $< d$, where $R(u) = R_{\le d}(u) = \emptyset$), whence $R(T) = R_{\le d}(T)$ and $R\langle T \rangle = R_{\le d}\langle T \rangle$, and the induction hypothesis applies. $\square$

In particular, setting $\varphi = \theta$ and $T = \{r\}$ (depth $0 \le d - d$) shows $\mathrm{BinTreeMincLaxSAT} = \mathrm{FinBinTreeMincLaxSAT}$.

**Self-contained `NEXPTIME` algorithm:**
1. Nondeterministically guess a finite rooted directed tree $M = (W, R, V)$ (restricted to the propositions occurring in $\theta$) with $|W| \le 2^{d+1} - 1$, root $r \in W$, and every node of out-degree $0$ or $2$ (verified in time $O(|W|^2)$).
2. Nondeterministically guess a team $T_\varphi \subseteq W$ for every subformula occurrence $\varphi \in \mathrm{OCC}(\theta)$ (total size $|\mathrm{OCC}(\theta)| \cdot |W| = 2^{O(|\theta|)}$).
3. Deterministically verify in time $O(|\theta|^2 \cdot |W|^2) = 2^{O(|\theta|)}$:
   - $T_\theta = \{r\}$;
   - for literal $p$ (resp. $\neg p$): $\forall w \in T_\varphi,\, w \in V(p)$ (resp. $w \notin V(p)$);
   - for $\varphi = \varphi_1 \land \varphi_2$: $T_{\varphi_1} = T_{\varphi_2} = T_\varphi$;
   - for $\varphi = \varphi_1 \lor \varphi_2$: $T_{\varphi_1} \cup T_{\varphi_2} = T_\varphi$;
   - for $\varphi = \Box\psi$: $T_\psi = R(T_\varphi)$;
   - for $\varphi = \Diamond\psi$: $(\forall u \in T_\varphi\,\exists v \in T_\psi\,(u,v) \in R) \land (\forall v \in T_\psi\,\exists u \in T_\varphi\,(u,v) \in R)$;
   - for $\varphi = (p_1\cdots p_k \subseteq q_1\cdots q_k)$: $\forall u \in T_\varphi\,\exists v \in T_\varphi\,\forall i \in \{1,\dots,k\}\,(u \in V(p_i) \iff v \in V(q_i))$.

*(All empty-team cases hold vacuously, and all steps match `minc.tex` L262–321 verbatim.)* Hence $\mathrm{BinTreeMincLaxSAT} = \mathrm{FinBinTreeMincLaxSAT} \in \mathsf{NEXPTIME}$. $\square$

---

## Lower Bound (`NEXPTIME`-Hardness)

### Source Problem: `SUCCINCT-3SAT`

An instance consists of an integer $n \ge 1$ (in unary) and an acyclic Boolean circuit $C$ with $s \ge 1$ gates (`INPUT r` for $r \in \{1,\dots,n\}$, `CONST 0`, `CONST 1`, `NOT a`, `AND a b`, `OR a b`, topologically indexed $1, \dots, s$) computing $C : \{0, 1\}^n \to \{0, 1\}^{3(n+1)}$ via $3(n+1)$ designated output gates $(p_m, u_{m,1}, \dots, u_{m,n})$ ($m \in \{1, 2, 3\}$, not necessarily distinct). For each clause index $\mathbf{j} = (j_1, \dots, j_n) \in \{0, 1\}^n$, these represent the 3-clause $\varphi_{\mathbf{j}} = \ell_{\mathbf{j},1} \lor \ell_{\mathbf{j},2} \lor \ell_{\mathbf{j},3}$, where $\ell_{\mathbf{j},m} = x_{\mathbf{u}_{m}}$ if $p_m = 1$ and $\neg x_{\mathbf{u}_{m}}$ if $p_m = 0$ (repeated literals/variables allowed). The instance asks whether there exists $\alpha : \{0, 1\}^n \to \{0, 1\}$ satisfying $\bigwedge_{\mathbf{j} \in \{0,1\}^n} \varphi_{\mathbf{j}}$.

`SUCCINCT-3SAT` is `NEXPTIME`-complete under polynomial-time (in fact logspace) many-one reductions (Papadimitriou, *Computational Complexity*, 1994, Theorem 20.1; following Papadimitriou–Yannakakis, *Information and Control* **71**(3):181–185, 1986, `doi:10.1016/S0019-9958(86)80009-2`).

### Construction of $\theta_C \in \mathrm{Minc}$

Use pairwise distinct proposition symbols:
- address bits $x_1, \dots, x_n$;
- assignment bit $v$;
- circuit wire bits $w_1, \dots, w_s$ (writing $w_{p_m}, w_{u_{m,r}}$ for the designated output gates of $C$);
- selector bits $a, b$;
- selected literal bits $u^*_1, \dots, u^*_n, p^*$.

1. **Complete binary tree enforcer $\gamma_n$** (zero inclusion atoms, modal depth $n$, size $O(n^2)$):
   $$\gamma_n \;:=\; \bigwedge_{i=1}^{n} \Box^{i-1}\!\left(\Diamond x_i \land \Diamond \neg x_i \land \bigwedge_{j=1}^{i-1}\!\big((\neg x_j \lor \Box x_j) \land (x_j \lor \Box \neg x_j)\big)\right).$$
   *(For $i = 1$, the inner conjunction is empty and $\Box^0$ is omitted, so the $i = 1$ conjunct is simply $\Diamond x_1 \land \Diamond \neg x_1$. Every connective is strictly in the `minc.tex` L180–196 grammar.)*

2. **Circuit formula $\psi_C$** (pure propositional CNF in NNF, zero inclusion atoms, size $O(s)$): conjunction over $g = 1, \dots, s$ of:
   - `INPUT r`: $(\neg w_g \lor x_r) \land (\neg x_r \lor w_g)$;
   - `CONST 0`: $\neg w_g$;
   - `CONST 1`: $w_g$;
   - `NOT a`: $(\neg w_a \lor \neg w_g) \land (w_a \lor w_g)$;
   - `AND a b`: $(\neg w_g \lor w_a) \land (\neg w_g \lor w_b) \land (\neg w_a \lor \neg w_b \lor w_g)$;
   - `OR a b`: $(\neg w_a \lor w_g) \land (\neg w_b \lor w_g) \land (w_a \lor w_b \lor \neg w_g)$.

3. **Literal-selector formula $\psi_{\mathrm{pick}}$** (pure propositional CNF in NNF, zero inclusion atoms, size $O(n)$):
   Writing $\mathrm{eqClause}(c_a, c_b, y, z) := (c_a \lor c_b \lor \neg y \lor z) \land (c_a \lor c_b \lor \neg z \lor y)$, define
   $$\psi_{\mathrm{pick}} \;:=\; (a \lor b) \;\land\; \bigwedge_{m=1}^{3} \left(\mathrm{eqClause}(c_{m,a}, c_{m,b}, p^*, w_{p_m}) \land \bigwedge_{r=1}^{n} \mathrm{eqClause}(c_{m,a}, c_{m,b}, u^*_r, w_{u_{m,r}})\right),$$
   where $(c_{1,a}, c_{1,b}) = (a, \neg b)$ (active when $(a, b) = (0, 1)$), $(c_{2,a}, c_{2,b}) = (\neg a, b)$ (active when $(a, b) = (1, 0)$), and $(c_{3,a}, c_{3,b}) = (\neg a, \neg b)$ (active when $(a, b) = (1, 1)$).

4. **Combined formula $\theta_C$** (size $O(n^2 + s)$, modal depth $n$, **one** inclusion atom):
   $$\theta_C \;:=\; \gamma_n \;\land\; \Box^n\!\left(\psi_C \land \psi_{\mathrm{pick}} \land \big(u^*_1\cdots u^*_n p^* \subseteq x_1\cdots x_n v\big)\right).$$

---

### Proof of Correctness

#### Key Structural Lemma (Binary Tree Address Bijection)

Let $M = (W, R, V)$ be any directed tree with root $r$ in which every node has out-degree at most $2$ (covering out-degree $\in \{0, 2\}$, $\in \{0, 1, 2\}$, and out-degree $= 2$). Then $M, \{r\} \models_{\mathrm{lax}} \gamma_n$ **if and only if** for every $i \in \{0, \dots, n\}$, the set $L_i := R^i(\{r\})$ of nodes at depth $i$ consists of exactly $2^i$ distinct nodes $\{w_{\mathbf{b}} : \mathbf{b} \in \{0, 1\}^i\}$ such that for each $\mathbf{b} = (b_1, \dots, b_i)$ and each $1 \le j \le i$, $w_{\mathbf{b}} \in V(x_j) \iff b_j = 1$ (and every node at depth $< n$ has out-degree exactly $2$).

*Proof.* Since $\gamma_n$ contains no inclusion atoms, by flatness (`minc.tex` Proposition `\ref{flatness}`, L386–395), $M, \{r\} \models_{\mathrm{lax}} \gamma_n \iff M, r \Vdash \gamma_n$ in ordinary Kripke semantics (so $\neg x_j \lor \Box x_j$ means $x_j \to \Box x_j$, and $x_j \lor \Box \neg x_j$ means $\neg x_j \to \Box \neg x_j$).
- ($\Rightarrow$) Induct on $i = 0, \dots, n$. Base $i = 0$: $L_0 = \{r\}$ has size $2^0 = 1$, matching $\varepsilon$. Step $i - 1 \to i$: assume the claim for $L_{i-1}$. By $M, r \Vdash \gamma_n$, every $w_{\mathbf{b}} \in L_{i-1}$ satisfies $\Diamond x_i \land \Diamond \neg x_i$ and $\bigwedge_{j=1}^{i-1}((x_j \to \Box x_j) \land (\neg x_j \to \Box \neg x_j))$. Hence $w_{\mathbf{b}}$ has a child in $V(x_i)$ and a child not in $V(x_i)$; these two children are distinct, and since out-degree is at most $2$, $w_{\mathbf{b}}$ has **no other** children. Moreover, both children inherit $(b_1, \dots, b_{i-1})$ on $(x_1, \dots, x_{i-1})$, yielding unique nodes $w_{(\mathbf{b}, 1)}$ and $w_{(\mathbf{b}, 0)}$. Because $(W, R)$ is a tree, distinct parents in $L_{i-1}$ have disjoint child sets, so $L_i$ consists of exactly $2^i$ nodes bijecting with $\{0, 1\}^i$.
- ($\Leftarrow$) In any tree satisfying the condition, for each $i \in \{1, \dots, n\}$ and each $w_{\mathbf{b}} \in L_{i-1}$, its two children are $w_{(\mathbf{b}, 1)}$ and $w_{(\mathbf{b}, 0)}$, so $M, w_{\mathbf{b}} \Vdash \Diamond x_i \land \Diamond \neg x_i$ and both children agree with $w_{\mathbf{b}}$ on $x_1, \dots, x_{i-1}$, hence $M, r \Vdash \gamma_n$, and by flatness $M, \{r\} \models_{\mathrm{lax}} \gamma_n$. $\square$

*(Remark: this works identically whether we require out-degree $\in \{0, 2\}$, out-degree $\in \{0, 1, 2\}$, or infinite complete binary trees where every node has out-degree $2$.)*

#### Equivalence: $\theta_C$ Satisfiable on (Finite) Binary Trees $\iff (n, C) \in \mathrm{SUCCINCT\text{-}3SAT}$

- **($\Rightarrow$)** Suppose $M, \{r\} \models_{\mathrm{lax}} \theta_C$ for some binary tree model $M = (W, R, V)$. Then $M, \{r\} \models_{\mathrm{lax}} \gamma_n$, so by the Key Structural Lemma, $T := R^n(\{r\}) = \{w_{\mathbf{j}} : \mathbf{j} \in \{0, 1\}^n\}$ consists of exactly $2^n$ distinct nodes, one per $\mathbf{j} \in \{0, 1\}^n$, with $w_{\mathbf{j}}$ encoding $\mathbf{j}$ on $(x_1, \dots, x_n)$. By the lax semantics of $\Box$ (`minc.tex` L312), $M, \{r\} \models_{\mathrm{lax}} \Box^n(\psi_C \land \psi_{\mathrm{pick}} \land (u^*_1\cdots u^*_n p^* \subseteq x_1\cdots x_n v))$ gives:
  1. $M, T \models_{\mathrm{lax}} \psi_C$ and $M, T \models_{\mathrm{lax}} \psi_{\mathrm{pick}}$;
  2. $M, T \models_{\mathrm{lax}} u^*_1\cdots u^*_n p^* \subseteq x_1\cdots x_n v$.

  Define the truth assignment $\alpha : \{0, 1\}^n \to \{0, 1\}$ by $\alpha(\mathbf{j}) = 1 \iff w_{\mathbf{j}} \in V(v)$. For any clause index $\mathbf{j} \in \{0, 1\}^n$, since $\psi_C$ and $\psi_{\mathrm{pick}}$ contain no inclusion atoms, flatness gives $M, w_{\mathbf{j}} \Vdash \psi_C \land \psi_{\mathrm{pick}}$. By induction on the acyclic circuit $C$, $w_{\mathbf{j}}$'s wire propositions $(w_1, \dots, w_s)$ equal the exact gate values of $C(\mathbf{j})$, so $(w_{p_m}, w_{u_{m,1}}, \dots, w_{u_{m,n}})$ gives the $m$-th literal $(p_{\mathbf{j},m}, \mathbf{u}_{\mathbf{j},m})$ of clause $\varphi_{\mathbf{j}}$. By $M, w_{\mathbf{j}} \Vdash \psi_{\mathrm{pick}}$, the pair $(a, b)$ at $w_{\mathbf{j}}$ lies in $\{(0,1), (1,0), (1,1)\}$, choosing some $m \in \{1, 2, 3\}$ such that $(u^*_1, \dots, u^*_n, p^*)$ at $w_{\mathbf{j}}$ equals $(\mathbf{u}_{\mathbf{j},m}, p_{\mathbf{j},m})$. By (2), there exists a node $w' \in T$ whose $(x_1, \dots, x_n, v)$-valuation equals $(\mathbf{u}_{\mathbf{j},m}, p_{\mathbf{j},m})$. By the bijection $T = \{w_{\mathbf{b}} : \mathbf{b} \in \{0, 1\}^n\}$, we must have $w' = w_{\mathbf{u}_{\mathbf{j},m}}$, and therefore $\alpha(\mathbf{u}_{\mathbf{j},m}) = p_{\mathbf{j},m}$. Hence literal $\ell_{\mathbf{j},m}$ — and thus clause $\varphi_{\mathbf{j}}$ — is satisfied by $\alpha$. Since $\mathbf{j} \in \{0, 1\}^n$ was arbitrary, $\alpha$ satisfies all $2^n$ clauses.

- **($\Leftarrow$)** Conversely, suppose $\alpha : \{0, 1\}^n \to \{0, 1\}$ satisfies every clause $\varphi_{\mathbf{j}}$ ($\mathbf{j} \in \{0, 1\}^n$). Let $M = (W, R, V)$ be the complete finite binary tree of depth $n$ (every node at depth $< n$ has out-degree $2$, every leaf at depth $n$ has out-degree $0$; $|W| = 2^{n+1} - 1$), labeling nodes at depth $i$ by $\mathbf{b} \in \{0, 1\}^i$ via $x_1, \dots, x_i$ (and all other propositions false on depth $< n$). (For infinite binary trees, simply attach arbitrary infinite binary subtrees below each depth-$n$ leaf, leaving $M_{\le n}$ unchanged.) At each leaf $w_{\mathbf{j}} \in T = R^n(\{r\})$:
  - set $w_{\mathbf{j}} \in V(v) \iff \alpha(\mathbf{j}) = 1$;
  - set $w_1, \dots, w_s$ to the unique gate evaluation of $C(\mathbf{j})$;
  - choose some $m \in \{1, 2, 3\}$ such that literal $\ell_{\mathbf{j},m}$ is satisfied by $\alpha$ (so $\alpha(\mathbf{u}_{\mathbf{j},m}) = p_{\mathbf{j},m}$), set $(a, b)$ to $(0, 1), (1, 0), (1, 1)$ for $m = 1, 2, 3$ respectively, and set $(u^*_1, \dots, u^*_n, p^*)$ to $(\mathbf{u}_{\mathbf{j},m}, p_{\mathbf{j},m})$.

  Then $M, \{r\} \models_{\mathrm{lax}} \gamma_n$ by the Key Structural Lemma, $M, T \models_{\mathrm{lax}} \psi_C \land \psi_{\mathrm{pick}}$ by flatness, and for every $w_{\mathbf{j}} \in T$, the witness leaf $w_{\mathbf{u}_{\mathbf{j},m}} \in T$ has $(x_1, \dots, x_n, v) = (\mathbf{u}_{\mathbf{j},m}, \alpha(\mathbf{u}_{\mathbf{j},m})) = (\mathbf{u}_{\mathbf{j},m}, p_{\mathbf{j},m}) = (u^*_1, \dots, u^*_n, p^*)$. Thus $M, T \models_{\mathrm{lax}} u^*_1\cdots u^*_n p^* \subseteq x_1\cdots x_n v$, so $M, \{r\} \models_{\mathrm{lax}} \theta_C$. $\blacksquare$

---

## Verification & Open Residuals

- **Exact zero-float verification (`verify.py`):** Builds the exact NNF `Minc` AST $\theta_C$ (auditing strict grammar compliance: only `p, not p, and, or, inc, box, diam`, zero `\top/\bot/\to`, pairwise distinct inclusion-atom propositions, exactly 1 inclusion atom, exact modal depth $n$), evaluates exact lax team semantics (`M, T |=_lax \varphi`) via the `NEXPTIME` certificate verifier on finite binary trees for `n = 2` (`4` vars, `4` clauses: `SAT+rep`, `UNSAT` exhaustive over all `2^4 = 16` assignments $\times$ `3^4 = 81` literal picks, `UNIQUE` verifying `alpha = (1, 0, 1, 0)` and checking all `15 × 3` non-satisfying assignment/pick pairs), checks the Key Structural Lemma (rejects out-degree `1` tree, shows out-degree `4 > 2` tree breaks uniqueness and yields a false positive on `c_uniq`), and catches `6/6` mutants.
- **Step-0 receipt (`lit-batch-15`, `#1043`, `/tmp/lit-batch-15.md`):** `CLEAR` (`OCv2 TOCL20 6/6` + `Hannula22 3/3` + `1609.06951v2` `.tex`).
- **Gate 2 residuals:** Inspect *ACM TOCL* `10.1145/3356043` VoR conclusion (confirming problem stayed open from `1504.06409v3` to VoR), `10.1016/j.ic.2021.104759` (Hannula 2022 body), and `S2`/`OA` citers (`429`).
- **Non-claim:** This does not alter `EXPTIME`-completeness on general Kripke models or re-prove strict-semantics results (`BinTreeMincstrictSAT`).
