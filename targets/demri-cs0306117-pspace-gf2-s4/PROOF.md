# Proof — A Natural `PSPACE` Fragment of $\mathsf{GF}^2$ Embedding $\mathrm{S4}$, $\mathrm{S4}_t$, $\mathrm{Grz}$, and $\mathrm{G}$

- **Target:** [TARGET.md](TARGET.md) — Stéphane Demri & Hans de Nivelle, *Deciding regular grammar logics with converse through first-order logic*, `arXiv:cs/0306117v2` (2004-02-16; *J. Logic, Lang. Inf.* **14**(3):289–329, 2005, `doi:10.1007/s10849-005-5788-9`), Section 6, Problem 2.
- **Status:** Complete self-contained proof (verified by target-local [verify.py](verify.py)).
- **Exact verifier:** [verify.py](verify.py) (AST-strict, zero-float, zero-division, stdlib-only; `ALL_CHECKS_PASSED`, `RC=0` under `PYTHONHASHSEED=1`).

> **Problem 2 (Demri & de Nivelle, `cs/0306117v2`, `demri-nivelle-submission2-tocl.tex` L3120–3124).** *"How to design a `PSPACE` fragment of $\mathsf{GF}^2$ in which the following modal logics can be naturally embedded: $\mathrm{S4}$, $\mathrm{S4}_t$ ($\mathrm{S4}$ with past-time operators), $\mathrm{Grz}$, and $\mathrm{G}$? (to quote a few modal logics in `PSPACE`, see e.g. Chagrov & Zakharyaschev 1997)."*

*(Conventions: $\mathsf{GF}^2$ is the equality-free guarded two-variable fragment of first-order logic over arbitrary relational structures — no transitivity or frame axioms are assumed on $R$. All references to `arXiv:cs/0306117v2` match the extracted source `demri-nivelle-submission2-tocl.tex`.)*

---

## 1. Definition of $\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}} \subseteq \mathsf{GF}^2$

Fix a relational signature consisting of one binary predicate $R$ and pairwise disjoint finite sets of unary predicates $\mathcal{P}$, $\mathcal{Q}^+$, and $\mathcal{Q}^-$. Write $\mathcal{Q} := \mathcal{Q}^+ \cup \mathcal{Q}^-$. (Predicates in $\mathcal{P}$ are *local propositions*; predicates in $\mathcal{Q}^+$ and $\mathcal{Q}^-$ are *forward-* and *backward-persistent* predicates, directly mirroring the automaton state predicates in Definition 3.2 of `cs/0306117v2`.)

Define the **positive-$\mathcal{Q}$ guarded-existential grammar** $\mathcal{E}(\mathcal{P}, \mathcal{Q})$ (formulas with one free variable $x$, using only variables $\{x, y\}$):
$$\alpha(x) \;\;::=\;\; \top \mid \perp \mid P(x) \mid \neg P(x) \mid q(x) \mid \alpha_1(x) \land \alpha_2(x) \mid \alpha_1(x) \lor \alpha_2(x) \mid \exists y\,(R(x,y) \land \alpha(y)) \mid \exists y\,(R(y,x) \land \alpha(y)),$$
where $P \in \mathcal{P}$ and $q \in \mathcal{Q}$. Note that $\mathcal{Q}$ occurs **strictly positively** inside $\mathcal{E}(\mathcal{P}, \mathcal{Q})$, and no universal quantifier appears inside $\mathcal{E}(\mathcal{P}, \mathcal{Q})$.

A sentence $\Phi$ belongs to **$\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$** iff it is a finite conjunction of:
1. **Root formula:** $\varphi_0(x_0)$ with $\varphi_0 \in \mathcal{E}(\mathcal{P}, \mathcal{Q})$ (interpreted at a distinguished element $x_0$, equivalently $\exists x_0\,\varphi_0(x_0)$).
2. **Persistence Horn clauses:**
   - $\forall x\,\forall y\,\bigl(R(x,y) \to (q(x) \to q(y))\bigr)$ for every $q \in \mathcal{Q}^+$,
   - $\forall x\,\forall y\,\bigl(R(x,y) \to (q(y) \to q(x))\bigr)$ for every $q \in \mathcal{Q}^-$.
3. **Local trigger rules:** $\forall x\,\bigl(q_i(x) \to \alpha_i(x)\bigr)$ with $q_i \in \mathcal{Q}$ and $\alpha_i \in \mathcal{E}(\mathcal{P}, \mathcal{Q})$.
4. **Strict-step trigger rules:**
   - $\forall x\,\forall y\,\bigl(R(x,y) \to (s_j(x) \to \beta_j(y))\bigr)$ with $s_j \in \mathcal{Q}^+$ and $\beta_j \in \mathcal{E}(\mathcal{P}, \mathcal{Q})$ (`strict_fwd`),
   - $\forall x\,\forall y\,\bigl(R(y,x) \to (s_j(x) \to \beta_j(y))\bigr)$ with $s_j \in \mathcal{Q}^-$ and $\beta_j \in \mathcal{E}(\mathcal{P}, \mathcal{Q})$ (`strict_bwd`).

subject to **acyclic stratification**: there exists a stratum function $\mathrm{str} : \mathcal{P} \cup \mathcal{Q} \to \{0, \dots, m\}$ such that for every rule (3) or (4) with left-hand trigger $u \in \mathcal{Q}$ and right-hand body $\rho$, every predicate $v \in \mathcal{P} \cup \mathcal{Q}$ occurring in $\rho$ satisfies $\mathrm{str}(v) < \mathrm{str}(u)$.

**Lemma 1 (Syntax & recognition).** *$\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}} \subseteq \mathsf{GF}^2$, and membership is decidable in linear time $O(|\Phi|)$.*

*Proof.* Every clause uses at most two variables $\{x, y\}$ and is strictly equality-free: every binary quantification is guarded by $R(x,y)$ or $R(y,x)$, every local trigger rule $\forall x\,(q_i(x) \to \alpha_i(x))$ is natively guarded by the unary atom $q_i(x)$ (matching Definition 3.2 of `cs/0306117v2`), and the root formula $\varphi_0(x_0)$ is an open guarded formula (equivalently guarded by a fresh unary root predicate $r_0(x_0)$ if a closed sentence $\exists x_0\,(r_0(x_0) \land \varphi_0(x_0))$ is desired, adding $r_0$ at top stratum). Positivity of $\mathcal{Q}$ and trigger typing are single syntactic passes, and existence of $\mathrm{str}$ is equivalent to acyclicity of the finite directed dependency graph $u \to v$, decidable in linear time by depth-first search. Note that $\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$ freely mixes `local`, `strict_fwd`, `strict_bwd`, $\mathcal{Q}^+$, and $\mathcal{Q}^-$ clauses within the same formula (it is *not* a disjoint union of modal images). $\square$

---

## 2. Linear-Time Embeddings of $\mathrm{S4}$, $\mathrm{S4}_t$, $\mathrm{G}$, and $\mathrm{Grz}$

Given a propositional (resp. tense) modal formula $\varphi$, convert $\varphi$ to negation normal form (NNF) in linear time (with at most $2|\varphi|$ distinct subformulas counting duals $\neg\psi$ in NNF). Introduce one predicate $P_p \in \mathcal{P}$ per propositional variable $p$. For each modal logic $L \in \{\mathrm{S4}, \mathrm{S4}_t, \mathrm{G}, \mathrm{Grz}\}$, define the translation $t_L(\chi)$ recursively (sharing predicate names across identical subformulas):

- $t_L(\top) = \top$, $t_L(\bot) = \bot$ (with $\mathrm{nnf}(\neg\top) = \bot$ and $\mathrm{nnf}(\neg\bot) = \top$), $t_L(p) = P_p(x)$, $t_L(\neg p) = \neg P_p(x)$, $t_L(\chi_1 \circ \chi_2) = t_L(\chi_1) \circ t_L(\chi_2)$ ($\circ \in \{\land, \lor\}$).
- **For $\mathrm{S4}$ and $\mathrm{S4}_t$:**
  - $t_L(\Box\psi) = q_\psi(x)$ with fresh $q_\psi \in \mathcal{Q}^+$ and `local` rule $q_\psi(x) \to t_L(\psi)$; $t_L(\Diamond\psi) = \exists y\,(R(x,y) \land t_L(\psi)(y))$.
  - (For $\mathrm{S4}_t$ only) $t_L(\Box^-\psi) = q^-_\psi(x)$ with fresh $q^-_\psi \in \mathcal{Q}^-$ and `local` rule $q^-_\psi(x) \to t_L(\psi)$; $t_L(\Diamond^-\psi) = \exists y\,(R(y,x) \land t_L(\psi)(y))$.
- **For $\mathrm{G}$ (Gödel–Löb):**
  - $t_{\mathrm{G}}(\Box\psi) = q_\psi(x)$ with fresh $q_\psi \in \mathcal{Q}^+$ and `strict_fwd` rule $R(x,y) \to (q_\psi(x) \to t_{\mathrm{G}}(\psi)(y))$.
  - $t_{\mathrm{G}}(\Diamond\psi) = \exists y\,\bigl(R(x,y) \land t_{\mathrm{G}}(\psi)(y) \land q_{\mathrm{nnf}(\neg\psi)}(y)\bigr)$ (maximal-$\psi$ witness).
- **For $\mathrm{Grz}$ (Grzegorczyk):**
  - $t_{\mathrm{Grz}}(\Box\psi) = q_\psi(x)$ with fresh $q_\psi \in \mathcal{Q}^+$ and **both** `local` rule $q_\psi(x) \to t_{\mathrm{Grz}}(\psi)(x)$ and `strict_fwd` rule $R(x,y) \to (q_\psi(x) \to t_{\mathrm{Grz}}(\psi)(y))$.
  - $t_{\mathrm{Grz}}(\Diamond\psi) = t_{\mathrm{Grz}}(\psi)(x) \lor \exists y\,\bigl(R(x,y) \land t_{\mathrm{Grz}}(\psi)(y) \land r_{\mathrm{nnf}(\neg\psi)}(y)\bigr)$, where $r_\theta \in \mathcal{Q}^+$ is a fresh predicate with **`strict_fwd` rule only**: $R(x,y) \to (r_\theta(x) \to t_{\mathrm{Grz}}(\theta)(y))$.

*(Note: In $\mathrm{G}$ and $\mathrm{Grz}$, whenever $q_{\mathrm{nnf}(\neg\psi)}$ or $r_{\mathrm{nnf}(\neg\psi)}$ is created, we simultaneously expand $\mathrm{nnf}(\neg\psi)$ recursively. Because every subformula has at most one NNF negation, the total number of distinct subformulas is at most $2|\varphi|$, keeping translation size and time $O(|\varphi|)$.)*

**Theorem 1 (Faithful linear-time embeddings).** *For every $L \in \{\mathrm{S4}, \mathrm{S4}_t, \mathrm{G}, \mathrm{Grz}\}$ and every formula $\varphi$ of $L$, the translated formula $\Phi_L(\varphi)$ lies in $\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$, has size $O(|\varphi|)$, and is satisfiable over arbitrary (unrestricted) first-order structures iff $\varphi$ is satisfiable in $L$.*

*Proof.*
*Syntax and stratification.* Define $\mathrm{size}(\psi)$ as the NNF syntax-tree size in which every literal $p$, $\neg p$, $\top$, $\bot$ has size $1$, binary connectives satisfy $\mathrm{size}(\psi_1 \circ \psi_2) = 1 + \mathrm{size}(\psi_1) + \mathrm{size}(\psi_2)$, and modal operators satisfy $\mathrm{size}(\heartsuit \psi) = 1 + \mathrm{size}(\psi)$ ($\heartsuit \in \{\Box, \Diamond, \Box^-, \Diamond^-\}$). Then $\mathrm{size}(\mathrm{nnf}(\neg\psi)) = \mathrm{size}(\psi)$ for every NNF formula $\psi$, and every proper subformula $\chi$ of $\psi$ has $\mathrm{size}(\chi) < \mathrm{size}(\psi)$. Every $q_\psi, q^-_\psi, r_\theta$ occurs only positively inside all $t_L(\cdot)$ bodies, and each rule's body references only predicates coming from strictly proper subformulas of $\psi$ (or their NNF negations, which share the exact same $\mathrm{size}$). Assigning $\mathrm{str}(P_p) = 0$ and $\mathrm{str}(q_\psi) = \mathrm{str}(q^-_\psi) = \mathrm{str}(r_\psi) = \mathrm{size}(\psi)$ strictly decreases along every rule edge.

*Soundness and completeness for $\mathrm{S4}$ and $\mathrm{S4}_t$.*
- ($\Rightarrow$) Any reflexive-transitive Kripke model $(W, R, V, w_0) \models \varphi$ directly satisfies $\Phi_L(\varphi)$ upon setting $P_p := V(p)$, $q_\psi := \{w : w \models \Box\psi\}$, and $q^-_\psi := \{w : w \models \Box^-\psi\}$.
- ($\Leftarrow$) Conversely, let $\mathcal{M} = (M, R, P, Q)$ satisfy $\Phi_L(\varphi)$ at $w_0 \in M$. Let $R^*$ be the reflexive-transitive closure of $R$ and define the Kripke model $(M, R^*, V)$ with $V(p) := P_p$. By induction on edge count, $q_\psi(u) \land R^*(u,v) \Rightarrow q_\psi(v)$ (and $q^-_\psi(v) \land R^*(u,v) \Rightarrow q^-_\psi(u)$). A straightforward structural induction on $\chi$ proves $u \models_{\mathcal{M}} t_L(\chi) \Rightarrow (M, R^*, V), u \models \chi$ (for $\Box\psi$, $q_\psi(u)$ gives $q_\psi(v)$ for all $R^*(u,v)$, hence $t_L(\psi)(v)$ by the `local` rule; for $\Diamond\psi$, any $R$-witness is an $R^*$-witness; past operators are symmetric). Thus $(M, R^*, V), w_0 \models \varphi$.

*Dual-exclusion sublemma for $\mathrm{G}$ and $\mathrm{Grz}$.* In any unrestricted model $\mathcal{M}$ of $\Phi_{\mathrm{G}}(\varphi)$ (resp. $\Phi_{\mathrm{Grz}}(\varphi)$), for every subformula $\chi$ in NNF and every $w \in M$, $\mathcal{M}$ cannot satisfy both $t_L(\chi)(w)$ and $t_L(\mathrm{nnf}(\neg\chi))(w)$.
- *Proof by structural induction on $\chi$:* Base ($p, \neg p$) is immediate; $\land/\lor$ follow by De Morgan and IH. For $\chi = \Box\psi$ ($\mathrm{nnf}(\neg\chi) = \Diamond\mathrm{nnf}(\neg\psi)$): in $\mathrm{G}$, $t_{\mathrm{G}}(\Box\psi) = q_\psi(w)$ and $t_{\mathrm{G}}(\Diamond\neg\psi) = \exists z\,(R(w,z) \land t_{\mathrm{G}}(\neg\psi)(z) \land q_\psi(z))$; `strict_fwd` on $R(w,z)$ forces $t_{\mathrm{G}}(\psi)(z)$, contradicting IH. In $\mathrm{Grz}$, $t_{\mathrm{Grz}}(\Box\psi) = q_\psi(w)$ enforces `local` $t_{\mathrm{Grz}}(\psi)(w)$ (contradicting the first disjunct of $t_{\mathrm{Grz}}(\Diamond\neg\psi)$ by IH) and `strict_fwd` $t_{\mathrm{Grz}}(\psi)(z)$ on every $R(w,z)$ (contradicting the second disjunct by IH). The dual case $\chi = \Diamond\psi$ is symmetric. $\square$

*Soundness and completeness for $\mathrm{G}$.*
- ($\Rightarrow$) By Segerberg's finite-model theorem (Chagrov & Zakharyaschev 1997), any $\mathrm{G}$-satisfiable $\varphi$ holds at the root $w_0$ of a finite strict (irreflexive, transitive) tree $(W, <)$. Set $q_\psi := \{w : w \models \Box\psi\}$. Every $\Diamond\psi$ true at $w$ holds at some $<$-maximal $\psi$-world $y > w$, which satisfies $\psi \land \Box\neg\psi$; hence $(W, <)$ satisfies $\Phi_{\mathrm{G}}(\varphi)$.
- ($\Leftarrow$) Given any (possibly infinite or cyclic) model $\mathcal{M} \models \Phi_{\mathrm{G}}(\varphi)$ at $w_0$, unravel $\mathcal{M}$ from $w_0$ into a tree $(T, E)$ with labeling $\pi : T \to M$: for each node $u$ and each $\Diamond\psi$ required at $u$, pick a witness $y \in M$ with $R(\pi(u), y)$, $y \models t_{\mathrm{G}}(\psi)$, and $y \models q_{\mathrm{nnf}(\neg\psi)}$, and attach a fresh child $v$ with $uEv$ and $\pi(v) = y$. Along any root-to-node path $u_0 E \cdots E u_k$, if edge $u_i E u_{i+1}$ was triggered by $\Diamond\psi$, then $\pi(u_{i+1}) \models q_{\mathrm{nnf}(\neg\psi)}$, so by persistence and `strict_fwd`, $\pi(u_j) \models t_{\mathrm{G}}(\mathrm{nnf}(\neg\psi))$ for all $j > i+1$. By the dual-exclusion sublemma, no later edge $u_\ell E u_{\ell+1}$ ($\ell \ge i+1$) can be triggered by the same $\Diamond\psi$ (since $\pi(u_{\ell+1}) \models t_{\mathrm{G}}(\psi)$). Hence every branch has length at most $|\varphi|$ and branching at most $|\varphi|$, so $(T, E)$ is finite and $(T, E^+)$ is a finite strict transitive tree (a $\mathrm{G}$-frame). Defining $V(p) := \{u : \pi(u) \models P_p\}$, structural induction yields $\pi(u) \models t_{\mathrm{G}}(\chi) \Rightarrow (T, E^+), u \models \chi$ (for $\Box\psi$, any $v$ with $u E^+ v$ has parent $v'$ with $u E^* v'$, so $\pi(v') \models q_\psi$ and `strict_fwd` gives $\pi(v) \models t_{\mathrm{G}}(\psi)$). Thus $(T, E^+), u_0 \models \varphi$.

*Soundness and completeness for $\mathrm{Grz}$.*
- ($\Rightarrow$) Every $\mathrm{Grz}$-satisfiable $\varphi$ holds at the root $w_0$ of a finite poset (reflexive, transitive, antisymmetric) $(W, \le)$. Let $<$ be its strict part ($x < y \iff x \le y \land x \neq y$). Set $q_\psi := \{w : (W,\le), w \models \Box\psi\}$ and $r_\theta := \{w : \forall y > w,\ (W,\le), y \models \theta\}$. Clearly `local` and `strict_fwd` hold for $q_\psi$, `strict_fwd` holds for $r_\theta$, and whenever $(W,\le), w \models \Diamond\psi$, either $(W,\le), w \models \psi$ (first disjunct) or there is a $<$-maximal $y > w$ with $(W,\le), y \models \psi$, which satisfies $r_{\mathrm{nnf}(\neg\psi)}(y)$ (second disjunct). Hence $(W, <)$ satisfies $\Phi_{\mathrm{Grz}}(\varphi)$.
- ($\Leftarrow$) Given any model $\mathcal{M} \models \Phi_{\mathrm{Grz}}(\varphi)$ at $w_0$, unravel into a tree $(T, E)$ expanding only $\Diamond\psi$ formulas whose first disjunct $t_{\mathrm{Grz}}(\psi)$ fails at $\pi(u)$, choosing the second disjunct $R(\pi(u), y) \land t_{\mathrm{Grz}}(\psi)(y) \land r_{\mathrm{nnf}(\neg\psi)}(y)$. Again, $r_{\mathrm{nnf}(\neg\psi)}$ persists along $E$ and forces $t_{\mathrm{Grz}}(\mathrm{nnf}(\neg\psi))$ on every strict descendant via `strict_fwd`; by the dual-exclusion sublemma, each $\Diamond\psi$ expands at most once per branch. Thus $(T, E)$ is finite and its reflexive-transitive closure $(T, E^*)$ is a finite poset (a $\mathrm{Grz}$-frame). Structural induction proves $\pi(u) \models t_{\mathrm{Grz}}(\chi) \Rightarrow (T, E^*), u \models \chi$: for $\Diamond\psi$, either $u$ itself satisfies $\psi$ ($u E^* u$) or a child $v$ does ($u E^* v$); for $\Box\psi$, `local` gives $\psi$ at $u$ and persistence + `strict_fwd` give $\psi$ at every strict descendant $v$. Thus $(T, E^*), u_0 \models \varphi$. $\square$

---

## 3. $\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$-Satisfiability Is in $\mathsf{PSPACE}$

**Theorem 2.** *Satisfiability of $\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$ sentences over arbitrary first-order structures is in $\mathsf{PSPACE}$.*

### Algorithm (`NPSPACE`)

Let $\Phi \in \mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$ have stratum function $\mathrm{str} : \mathcal{P} \cup \mathcal{Q} \to \{0, \dots, m\}$, and define $\max\mathrm{str}(S) := \max(\{-1\} \cup \{\mathrm{str}(q) : q \in S\})$ and $\mathrm{qstr}(\gamma) := \max(\{-1\} \cup \{\mathrm{str}(q) : q \in \mathcal{Q} \text{ occurs in } \gamma\})$.

Consider the recursive nondeterministic procedure $\mathrm{Solve}(S^+, S^-, t^+, t^-, d, \gamma, \mathrm{stack}, m^+, m^-)$, where:
- $S^+ \subseteq \mathcal{Q}^+$, $S^- \subseteq \mathcal{Q}^-$ are the persistence sets holding at the current world $w$;
- $t^+ \subseteq S^+$ is the set of forward-persistent triggers that must fire `strict_fwd` at $w$ (covering all incoming $R$-neighbors of $w$);
- $t^- \subseteq S^-$ is the set of backward-persistent triggers that must fire `strict_bwd` at $w$ (covering all outgoing $R$-neighbors of $w$);
- $d \in \{\mathrm{root}, +, -\}$ is the direction of the parent-to-$w$ edge ($R(p, w)$ for $+$, $R(w, p)$ for $-$);
- $\gamma \in \mathcal{E}(\mathcal{P}, \mathcal{Q})$ is the local demand at $w$;
- $\mathrm{stack}$ is the set of tuples $(S^+_a, S^-_a, t^+_a, t^-_a, \gamma_a)$ on the current constant-$(S^+, S^-, t^+, t^-, d)$ plateau;
- $m^+, m^- \in \{-1, 0, \dots, m\}$ are upper bounds on $\max\mathrm{str}(S^+)$ and $\max\mathrm{str}(S^-)$.

At the top level, nondeterministically guess $S^+ \subseteq \mathcal{Q}^+$, $S^- \subseteq \mathcal{Q}^-$, $t^+ \subseteq S^+$, $t^- \subseteq S^-$ and call $\mathrm{Solve}(S^+, S^-, t^+, t^-, \mathrm{root}, \varphi_0, \emptyset, m, m)$. Inside $\mathrm{Solve}$:
1. *(Loop block)* If $d \neq \mathrm{root}$ and $(S^+, S^-, t^+, t^-, \gamma) \in \mathrm{stack}$, accept immediately.
2. *(Local expansion)* Form the conjunction
   $$\Gamma \;:=\; \gamma \;\land\; \bigwedge_{\substack{\text{local } q \to \alpha \\ q \in S^+ \cup S^-}} \alpha \;\land\; \bigwedge_{\substack{\text{strict\_fwd } s \to \beta \\ s \in t^+}} \beta \;\land\; \bigwedge_{\substack{\text{strict\_bwd } s \to \beta \\ s \in t^-}} \beta.$$
   Nondeterministically guess a valuation $V : \mathcal{P} \to \{0,1\}$ and a choice of disjuncts making $\Gamma$ true under $(V, S^+ \cup S^-)$, yielding a finite set $G^+$ of forward witness formulas $\gamma_f$ and a finite set $G^-$ of backward witness formulas $\gamma_b$ (reject if no choice makes $\Gamma$ true).
3. *(Forward witnesses — sequential loop)* For each $\gamma_f \in G^+$:
   - Guess $S^+_2 \supseteq S^+$ with $\max\mathrm{str}(S^+_2) \le m^+$.
   - Set $m^-_2 := \min\bigl(m^-,\ \max(\mathrm{qstr}(\gamma_f),\ \max\mathrm{str}(S^+_2) - 1)\bigr)$.
   - Guess $S^-_2 \subseteq t^-$ with $\max\mathrm{str}(S^-_2) \le m^-_2$, $t^+_2$ with $S^+ \subseteq t^+_2 \subseteq S^+_2$, and $t^-_2 \subseteq S^-_2$.
   - Set $\mathrm{stack}_2 := \mathrm{stack} \cup \{(S^+, S^-, t^+, t^-, \gamma)\}$ if $(d, S^+_2, S^-_2, t^+_2, t^-_2) = (+, S^+, S^-, t^+, t^-)$, else $\emptyset$.
   - Recursively verify $\mathrm{Solve}(S^+_2, S^-_2, t^+_2, t^-_2, +, \gamma_f, \mathrm{stack}_2, m^+, m^-_2)$.
4. *(Backward witnesses — sequential loop)* Symmetrically, for each $\gamma_b \in G^-$:
   - Guess $S^-_2 \supseteq S^-$ with $\max\mathrm{str}(S^-_2) \le m^-$.
   - Set $m^+_2 := \min\bigl(m^+,\ \max(\mathrm{qstr}(\gamma_b),\ \max\mathrm{str}(S^-_2) - 1)\bigr)$.
   - Guess $S^+_2 \subseteq t^+$ with $\max\mathrm{str}(S^+_2) \le m^+_2$, $t^-_2$ with $S^- \subseteq t^-_2 \subseteq S^-_2$, and $t^+_2 \subseteq S^+_2$.
   - Set $\mathrm{stack}_2 := \mathrm{stack} \cup \{(S^+, S^-, t^+, t^-, \gamma)\}$ if $(d, S^+_2, S^-_2, t^+_2, t^-_2) = (-, S^+, S^-, t^+, t^-)$, else $\emptyset$.
   - Recursively verify $\mathrm{Solve}(S^+_2, S^-_2, t^+_2, t^-_2, -, \gamma_b, \mathrm{stack}_2, m^+_2, m^-)$.
5. Accept if all recursive calls accept.

### Proof of Correctness

**1. Soundness (Accept $\Rightarrow \Phi$ satisfiable).**
An accepting computation tree gives a finite directed graph $H = (W, E)$ whose nodes are the non-blocked calls (with root $w_0$ corresponding to the top-level call). For each unblocked call $u$ spawning a forward child $v$, add edge $(u, v)$; for a backward child $v$, add edge $(v, u)$. Whenever a call is loop-blocked at step (1) because its tuple $(S^+, S^-, t^+, t^-, \gamma)$ equals an ancestor $w_a \in \mathrm{stack}$ on the same constant plateau (say $d = +$), redirect the edge from its parent $p_b$ to $(p_b, w_a)$ (symmetrically $(w_a, p_b)$ for $d = -$). Assign $P(w)$ to the valuation $V$ guessed at $w$, and $Q(w) := S^+(w) \cup S^-(w)$.

Check every clause of $\Phi$:
- *Persistence:* On every forward edge $(u, v)$, step (3) enforces $S^+(u) \subseteq S^+(v)$ and $S^-(v) \subseteq t^-(u) \subseteq S^-(u)$; on a redirected plateau edge $(p_b, w_a)$, $(S^+, S^-)$ match identically. Backward edges are symmetric.
- *Local rules:* Enforced directly by $\Gamma$ at step (2) at every node $w \in W$.
- *`strict_fwd` rules:* For any forward edge $(u, v)$ created by step (3), $S^+(u) \subseteq t^+(v)$, so every `strict_fwd` rule triggered by $u$ was included in $\Gamma$ at $v$. For any backward edge $(v, u)$ created by step (4), $S^+(v) \subseteq t^+(u)$, so every `strict_fwd` rule triggered by $v$ was included in $\Gamma$ at $u$. On redirected plateau edges $(p_b, w_a)$, $S^+(p_b) = S^+(w_a)$ and $t^+(w_a) = t^+(w_b) \supseteq S^+(p_b)$.
- *`strict_bwd` rules:* Completely symmetric via $S^-_2 \subseteq t^-$ (step 3) and $S^- \subseteq t^-_2$ (step 4).
- *Root and witnesses:* At $w_0$, $\gamma = \varphi_0$ is satisfied by step (2). Every witness $\gamma_f$ (resp. $\gamma_b$) selected at $u$ is satisfied by its child $v$ (or by $w_a$, which was evaluated for the exact same $\gamma_a = \gamma_f$).

Hence $(W, E, P, Q)$ satisfies $\Phi$ at $w_0$.

**2. Completeness ($\Phi$ satisfiable $\Rightarrow$ Accept).**
Let $\mathcal{M} = (M, R, P, Q)$ satisfy $\Phi$ at $w_0$. Unravel $\mathcal{M}$ from $w_0$ into a witness tree $(T, E)$ with mapping $\pi : T \to M$, keeping the local valuations $P(u) := P(\pi(u))$ fixed: whenever a rule body $\rho$ (from `local`, `strict_fwd`, or `strict_bwd`), $\varphi_0$, or a nested existential subformula $\gamma(u)$ holds at $\pi(u)$ in $\mathcal{M}$, fix one satisfying disjunct choice (fixing the exact set of $\mathcal{Q}$-atoms and witness formulas $\gamma$ required by that choice), and for each witness $\gamma$ expand a fresh child $v$ in $(T, E)$ with $\pi(v) = y$, parent-to-$v$ direction $d(v) \in \{+, -\}$, and demand $\gamma(v) = \gamma$.

Because every $q \in \mathcal{Q}$ occurs **strictly positively** in $\varphi_0$ and in every rule body $\alpha_i, \beta_j$, define a monotone operator $F$ on triples $(A, Q^+, Q^-)$ — where $A \subseteq T$ is a set of *active* nodes (downward-closed from $w_0$) and $Q^\pm : A \to \mathcal{P}(\mathcal{Q}^\pm)$ — starting from $(A^0, Q^{+,0}, Q^{-,0}) := (\{w_0\}, \emptyset, \emptyset)$:
- *(Active demands)* At each $w \in A$, activate every $\mathcal{Q}$-atom and witness child $v \in T$ (setting $\gamma(v)$ active in $A$) required by the fixed choice of $\varphi_0$ (if $w = w_0$) or $\gamma(w)$.
- *(Active rules)* Whenever a trigger $q$ lies in $Q(a)$ for an active edge/node ($a \in A$ for `local`, $a \to b$ with $a, b \in A$ for `strict_fwd`, $b \to a$ with $a, b \in A$ for `strict_bwd`), activate every $\mathcal{Q}$-atom and witness child of $b$ required by the fixed choice of that rule's body at $b$.
- *(Persistence)* Across every active edge $a \to b$ ($a, b \in A$), propagate $Q^+(a) \subseteq Q^+(b)$ and $Q^-(b) \subseteq Q^-(a)$.

*(Note: because every fixed disjunct choice is true in $\mathcal{M}$, $(T, Q^+(\pi), Q^-(\pi))$ is a pre-fixed point of $F$!)* Let $(T_{\mathrm{lfp}}, Q^+_{\mathrm{lfp}}, Q^-_{\mathrm{lfp}}) := \bigsqcup_\lambda (A^\lambda, Q^{+,\lambda}, Q^{-,\lambda})$ be the **least fixed point** of $F$ (by Knaster–Tarski / transfinite ordinal iteration). Then $T_{\mathrm{lfp}} \subseteq T$, $Q^\pm_{\mathrm{lfp}}(u) \subseteq Q^\pm(\pi(u))$ for all $u \in T_{\mathrm{lfp}}$, and every node/edge in $T_{\mathrm{lfp}}$ satisfies $\Phi$ at $w_0$ with zero stray edges from inactive predicates in $Q(\pi) \setminus Q_{\mathrm{lfp}}$.

*Key Cap Claim.* For every non-root node $u \in T_{\mathrm{lfp}}$ with $d(u) = +$ (edge $p \to u$, demand $\gamma_u := \gamma(u)$), let $T_u$ be the set of nodes in $T_{\mathrm{lfp}}$ reachable from $u$ via zero or more forward ($d = +$) edges, and let $\widehat{T}_u$ be the full subtree of $T_{\mathrm{lfp}}$ rooted at $u$. Set
$$A_u \;:=\; \max\bigl(\mathrm{qstr}(\gamma_u),\ \max\mathrm{str}(Q^+_{\mathrm{lfp}}(u))\bigr), \qquad B_u \;:=\; \max\bigl(\mathrm{qstr}(\gamma_u),\ \max\mathrm{str}(Q^+_{\mathrm{lfp}}(u)) - 1\bigr).$$
(Note $B_u \le A_u$ and $A_u - 1 \le B_u$.) Then for all $v \in T_u$, $\max\mathrm{str}(Q^+_{\mathrm{lfp}}(v)) \le A_u$ and $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(v)) \le B_u$; and for all $z \in \widehat{T}_u \setminus T_u$, $\max\mathrm{str}(Q^+_{\mathrm{lfp}}(z)) \le B_u$ and $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(z)) \le B_u$. (Symmetrically for $d(u) = -$, swapping $+$ and $-$.)

*Proof of Cap Claim (by induction on the iteration ordinal $\lambda$).* We prove simultaneously for every active node $w \in A^\lambda \cap \widehat{T}_u$:
1. $\mathrm{qstr}(\gamma(w)) \le B_u$;
2. if $w \in T_u$, then $\max\mathrm{str}(Q^{+,\lambda}(w)) \le A_u$ and $\max\mathrm{str}(Q^{-,\lambda}(w)) \le B_u$;
3. if $w \in \widehat{T}_u \setminus T_u$, then $\max\mathrm{str}(Q^{+,\lambda}(w)) \le B_u$ and $\max\mathrm{str}(Q^{-,\lambda}(w)) \le B_u$.

At $\lambda = 0$, $Q^{\pm,0} = \emptyset$ (so $-1 \le B_u \le A_u$), and if $u \in A^0$ (impossible since $u \neq w_0$) the base holds vacuously. At a successor step $\lambda \to \lambda + 1$ (and trivially at limit ordinals by taking unions):

- *Checking (1) for a newly activated node $w \in \widehat{T}_u$:* If $w = u$, $\mathrm{qstr}(\gamma(u)) = \mathrm{qstr}(\gamma_u) \le B_u$. Otherwise $w$ is a child of some $v \in A^\lambda \cap \widehat{T}_u$. If $\gamma(w)$ is a strict subformula of $\gamma(v)$ (covering arbitrarily nested `ef`/`eb` inside $\gamma_u$!), then $\mathrm{qstr}(\gamma(w)) \le \mathrm{qstr}(\gamma(v)) \le B_u$ by IH (1) on $v$. Otherwise $\gamma(w)$ is a subformula of a rule body $\rho$ fired at $v$ by some trigger $q_0$:
  - `local` at $v$: $q_0 \in Q^{\pm,\lambda}(v)$, so $\mathrm{str}(q_0) \le A_u$ (by IH (2)–(3)), hence by stratification $\mathrm{qstr}(\rho) \le A_u - 1 \le B_u$;
  - `strict_fwd` across an active edge $a \to v$: either $a \in A^\lambda \cap \widehat{T}_u$ (so $\mathrm{str}(q_0) \le A_u$ by IH (2)–(3)), or $v = u$ and $a = p$ (in which case $q_0 \in Q^+_{\mathrm{lfp}}(p) \subseteq Q^+_{\mathrm{lfp}}(u)$ by persistence along $p \to u$, so $\mathrm{str}(q_0) \le \max\mathrm{str}(Q^+_{\mathrm{lfp}}(u)) \le A_u$). In both cases $\mathrm{qstr}(\rho) \le A_u - 1 \le B_u$;
  - `strict_bwd` across an active edge $v \to b$: then $b \in A^\lambda \cap \widehat{T}_u$ (since $v \in T_u$ has only forward children $b \in T_u$, and if $v \in \widehat{T}_u \setminus T_u$ then $b$ is either a child of $v$ or $\mathrm{parent}(v) \in \widehat{T}_u$). Since $q_0 \in Q^{-,\lambda}(b)$, IH (2)–(3) gives $\mathrm{str}(q_0) \le B_u$, hence $\mathrm{qstr}(\rho) \le B_u - 1 < B_u$.
  In every case $\mathrm{qstr}(\gamma(w)) \le B_u$.

- *Checking (2)–(3) for a newly added predicate $q$ at $w \in A^\lambda \cap \widehat{T}_u$:*
  - *From $\gamma(w)$:* $\mathrm{str}(q) \le \mathrm{qstr}(\gamma(w)) \le B_u \le A_u$ by IH (1) on $w$.
  - *From a rule body $\rho$ firing at $w$:* by the exact same three subcases (`local`, `strict_fwd`, `strict_bwd`) as above, every predicate in $\rho$ has stratum $\le B_u \le A_u$.
  - *From $\mathcal{Q}^+$ persistence across an active edge $a \to w$:* if $w = u$ and $a = p$, then $q \in Q^+_{\mathrm{lfp}}(u)$, so $\mathrm{str}(q) \le \max\mathrm{str}(Q^+_{\mathrm{lfp}}(u)) \le A_u$; if $w \in T_u \setminus \{u\}$ and $a = \mathrm{parent}(w) \in T_u$, IH (2) on $a$ gives $\mathrm{str}(q) \le A_u$; if $a$ is a backward child of $w$ (so $d(a) = -$ and $a \in \widehat{T}_u \setminus T_u$), IH (3) on $a$ gives $\mathrm{str}(q) \le B_u \le A_u$; if $w \in \widehat{T}_u \setminus T_u$ and $d(w) = +$, then $a = \mathrm{parent}(w) \in \widehat{T}_u \setminus T_u$, so IH (3) on $a$ gives $\mathrm{str}(q) \le B_u$. (Note that $w \in \widehat{T}_u \setminus T_u$ with $d(w) = -$ has edge $w \to \mathrm{parent}(w)$, not $\mathrm{parent}(w) \to w$.)
  - *From $\mathcal{Q}^-$ persistence across an active edge $w \to b$:* since $p \to u$ is forward, $w$ can never be $u$ receiving from $p$; hence $b$ is always in $A^\lambda \cap \widehat{T}_u$ (either a forward child of $w$, or $\mathrm{parent}(w)$ when $d(w) = -$). By IH (2)–(3) on $b$, $\mathrm{str}(q) \le B_u$.

Every case closes with zero exceptions (even when $\mathrm{qstr}(\gamma_u) = \max\mathrm{str}(Q^+_{\mathrm{lfp}}(u)) = -1$, where $A_u = B_u = -1$). $\square$

*(Cap inheritance along arbitrary root-to-$v$ paths.)* Along any root-to-$v$ path in $T_{\mathrm{lfp}}$, write $B_{u_i} := \max\bigl(\mathrm{qstr}(\gamma(u_i)),\ \max\mathrm{str}(Q^+_{\mathrm{lfp}}(u_i)) - 1\bigr)$ for each forward ancestor $u_i$ of $v$ ($d(u_i) = +$) and $B^-_{w_j} := \max\bigl(\mathrm{qstr}(\gamma(w_j)),\ \max\mathrm{str}(Q^-_{\mathrm{lfp}}(w_j)) - 1\bigr)$ for each backward ancestor $w_j$ of $v$ ($d(w_j) = -$). By induction on path depth using the updates in steps (3)–(4), the algorithm's cap variables at $v$ satisfy
$$m^-_v = \min\bigl(\{m\} \cup \{B_{u_i} : u_i \text{ forward ancestor of } v\}\bigr), \qquad m^+_v = \min\bigl(\{m\} \cup \{B^-_{w_j} : w_j \text{ backward ancestor of } v\}\bigr)$$
(with $S^+ = Q^+_{\mathrm{lfp}}$ and $S^- = Q^-_{\mathrm{lfp}}$). Because $v \in \widehat{T}_{u_i}$ for **every** forward ancestor $u_i$ of $v$ (regardless of any direction switches below $u_i$, including backward children of forward ancestors), applying the Key Cap Claim at every forward ancestor $u_i$ gives $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(v)) \le B_{u_i}$ for all $i$ (and trivially $\le m$), hence $\max\mathrm{str}(Q^-_{\mathrm{lfp}}(v)) \le m^-_v$. Symmetrically, $v \in \widehat{T}_{w_j}$ for every backward ancestor $w_j$ of $v$, yielding $\max\mathrm{str}(Q^+_{\mathrm{lfp}}(v)) \le m^+_v$. Thus every guessed set $S^+_2 = Q^+_{\mathrm{lfp}}(v)$ and $S^-_2 = Q^-_{\mathrm{lfp}}(v)$ satisfies both the $(m^+, m^-)$ cap and the trigger inclusions of steps (3)–(4).

Now set $S^\pm(u) := Q^\pm_{\mathrm{lfp}}(u)$, $t^+(u) := \bigcup_{v : (v,u) \in E} Q^+_{\mathrm{lfp}}(v) \subseteq S^+(u)$, and $t^-(u) := \bigcup_{v : (u,v) \in E} Q^-_{\mathrm{lfp}}(v) \subseteq S^-(u)$. By the Cap Claim and cap inheritance above, every transition along $(T, E)$ obeys the guessed inclusions and $(m^+, m^-)$ caps of steps (3)–(4), and stopping whenever $(S^+, S^-, t^+, t^-, \gamma)$ repeats on a constant plateau yields a valid **finite** accepting run of $\mathrm{Solve}$ (finiteness follows immediately from the $O(|\Phi|^3)$ call-depth bound proved next and finiteness of $\mathrm{Sub}(\Phi)$). $\square$

**3. Polynomial Space Bound (`NPSPACE = PSPACE`).**
Along any root-to-leaf call chain of $\mathrm{Solve}$, let $M := \max(m^+, m^-) \in \{-1, 0, \dots, m\}$ (at most $m + 2$ distinct values, with $m \le |\Phi|$). Notice $m^+$ and $m^-$ are both non-increasing along every recursive call, so $M$ is non-increasing and can strictly decrease at most $m + 1$ times.
- *If $M = -1$:* then $m^+ = m^- = -1$, so $S^+ = S^- = t^+ = t^- = \emptyset$ and no rules fire; every recursive step spawns a strict subformula of $\gamma$, giving depth at most $|\Phi|$.
- *For any fixed epoch $M \in \{0, \dots, m\}$:* partition the calls with $\max(m^+, m^-) = M$ by comparing $\mathrm{qstr}(\gamma)$ to $M$:
  - *Sub-phase A ($\mathrm{qstr}(\gamma) \ge M$):* At every call with $\max(m^+, m^-) = M$, every active trigger $q \in S^+ \cup S^-$ satisfies $\mathrm{str}(q) \le M$, so by stratification every rule body $\rho$ fired at step (2) satisfies $\mathrm{qstr}(\rho) \le M - 1$ (and every subformula of $\rho$ also has $\mathrm{qstr} \le M - 1$). Consequently, any recursive call whose demand $\gamma_2$ satisfies $\mathrm{qstr}(\gamma_2) \ge M$ must be a **strict subformula** of $\gamma$, strictly decreasing $|\gamma|$ across all directions ($+$ and $-$). Thus Sub-phase A lasts at most $|\Phi|$ steps total; moreover, once a call exits to $\mathrm{qstr}(\gamma) \le M - 1$, no subsequent call in epoch $M$ can ever return to $\mathrm{qstr}(\gamma) \ge M$.
  - *Sub-phase B ($\mathrm{qstr}(\gamma) \le M - 1$):* If $(m^+, m^-) = (M, M)$, the very next recursive call spawns $\gamma_2$ with $\mathrm{qstr}(\gamma_2) \le M - 1$ and $\max\mathrm{str}(S_2) - 1 \le M - 1$, immediately forcing $m^-_2 \le M - 1$ (in step 3) or $m^+_2 \le M - 1$ (in step 4), so $(M, M)$ lasts at most $1$ step in Sub-phase B. Once $\min(m^+, m^-) \le M - 1$ (say $m^+ = M, m^- \le M - 1$):
    - any **backward** step (4) immediately has $\mathrm{qstr}(\gamma_b) \le M - 1$ and $\max\mathrm{str}(S^-_2) - 1 \le m^- - 1 \le M - 2$, giving $m^+_2 \le \min(M, \max(M - 1, M - 2)) = M - 1$, which **strictly drops $M$** to at most $M - 1$;
    - along consecutive **forward** steps (3) (after at most $1$ initial entry into direction $d = +$ from $d = \mathrm{root}$ or $d = -$), $S^+$ and $t^+$ are non-decreasing ($S^+ \subseteq t^+_2 \subseteq S^+_2$) and $S^-$ and $t^-$ are non-increasing ($t^-_2 \subseteq S^-_2 \subseteq t^- \subseteq S^-$), permitting at most $2|\mathcal{Q}|$ strict changes of $(S^+, S^-, t^+, t^-)$ (at most $2|\mathcal{Q}| + 1$ constant plateaus), and step (1) blocks any repetition of $\gamma \in \mathrm{Sub}(\Phi)$ within each plateau (at most $|\Phi|$ steps per plateau). Hence at most $1 + (2|\mathcal{Q}| + 1)|\Phi|$ forward steps can occur before termination or a backward step strictly dropping $M$.
    (The case $m^- = M, m^+ \le M - 1$ is completely symmetric.)

Therefore each epoch $M \in \{0, \dots, m\}$ has call depth at most $|\Phi| + 2 + (2|\mathcal{Q}| + 1)|\Phi| = (2|\mathcal{Q}| + 2)|\Phi| + 2$ (and $M = -1$ has depth at most $|\Phi|$), so the total call depth is bounded by $(m + 2)\bigl((2|\mathcal{Q}| + 2)|\Phi| + 2\bigr) = O(|\Phi|^3)$. Each stack frame stores $(S^+, S^-, t^+, t^-, d, \gamma, m^+, m^-)$ in $O(|\Phi|)$ bits (checking step (1) by scanning the current plateau frames on the stack), and steps (3)–(4) iterate **sequentially** (reusing stack space across distinct witnesses in $G^+$ and $G^-$). Thus total nondeterministic space is polynomial in $|\Phi|$ ($\mathsf{NPSPACE} = \mathsf{PSPACE}$ by Savitch's theorem, 1970). $\square$

---

## 4. Boundary Sharpness Sketch: Why Acyclic Stratification Is Necessary

Dropping the acyclic stratification condition — keeping equality-free single-$R$ $\mathsf{GF}^2$ with $\mathcal{Q}^+ \cup \mathcal{Q}^-$ persistence, positive-$\mathcal{Q}$, and global local rules $\forall x\,\chi(x)$ — yields a fragment $\mathsf{GF}^2_{\mathrm{pers}}$ that is indicated (by the reduction sketch below; not proved in full here, as it is not needed for Problem 2) to be **`EXPTIME`-hard even on height-2 reflexive-transitive posets** (embedding $\mathrm{S4}_t + U$ and $\mathrm{Grz}_t + U$):

- Encode an alternating polynomial-space Turing machine ($2^n$-step binary counter + configuration) using 4 phases `ph_0 (X_even)`, `ph_1 (Y_even)`, `ph_2 (X_odd)`, `ph_3 (Y_odd)` and 4 families of **dual-bit** persistence predicates $(b^T, b^F)$: $q \subseteq \mathcal{Q}^+$ (`ph_0 → ph_1`), $r \subseteq \mathcal{Q}^-$ (`ph_1 ← ph_2`, applying $\exists$-move), $s \subseteq \mathcal{Q}^+$ (`ph_2 → ph_3`, spawning both $\forall$-branches `br ∈ {0,1}`), and $u \subseteq \mathcal{Q}^-$ (`ph_3 ← ph_0`, applying $\forall$-move).
- Each phase enforces $\bigwedge_i \neg(b_i^T \land b_i^F) \land (b_i^T \lor b_i^F)$ on its incoming dual-bit family while ignoring unrelated families. Any winning strategy tree unfolds onto a height-2 poset $X \to Y$; conversely, persistence + consistency forces every (even cyclic) model to contain a winning strategy tree.
- The resulting 4-phase dependency cycle is rejected by `check_gf2_mon_strat` with `('cycle', 'u', 'q')` in [verify.py](verify.py).

By contrast, one-way persistence ($\mathcal{Q}^+$ only) with global $\forall x$ stays in $\mathsf{PSPACE}$ (corresponding to $\mathrm{S4}_u$), while two-way persistence ($\mathcal{Q}^+ \cup \mathcal{Q}^-$) requires acyclic stratification ($\mathsf{GF}^2_{\mathrm{mon}\text{-}\mathrm{strat}}$).

---

## 5. Exact Verifier Output Summary

Running `PYTHONHASHSEED=1 .venv/bin/python -u verify.py` (`RC=0`, `ALL_CHECKS_PASSED`):
- `[PASS] 1`: AST strict zero-float / zero-div / stdlib-only.
- `[PASS] 2`: `EXPTIME` 4-phase cycle rejected by stratification: `('cycle', 'u', 'q')`.
- `[PASS] 3`: All `22` translator + `NPSPACE` checks exact across `S4` (`¬K, ¬T, ¬4` UNSAT; `¬Grz, ¬Lob, ◇□p∧¬□p` SAT), `S4_t` (`¬B_t, ¬T, ¬4, p∧□□^-¬p` UNSAT; `p∧□◇^-p` SAT), `G` (`¬K, ¬4, ¬Lob` UNSAT; `¬T, ◇p∧□¬◇p` SAT), and `Grz` (`¬K, ¬T, ¬4, ¬Grz` UNSAT; `¬Lob, ◇□p∧¬□p` SAT).
- `[PASS] 4`: Exact `Grz → G` correspondence verified on `384` frame–valuation–world checks (`4` formulas $\times$ `4` strict/reflexive 3-world frames $\times$ `8` valuations $\times$ `3` worlds).
- `[PASS] 5`: All `4` cap-stress mixed cases (`nested_eb_in_ef`, `root_ef_qm_forces_cap`, `s4t_mutual_zigzag`, `s4t_unsat_cap`) + explicit 3-world `S4_t` zigzag model verified.
- `[PASS] 6`: Sub-phase A/B `qstr` epoch regression (5-step `(3,3)->(3,-1)->(2,-1)` trace preserving `(2,-1)` on `+ -> -` switch with `qstr=2`) and `t`/`f` (`⊤`/`⊥`) translation/NNF checks across all 4 logics (`S4`, `S4_t`, `G`, `Grz`).

## References

- S. Demri and H. de Nivelle, *Deciding regular grammar logics with converse through first-order logic*, `arXiv:cs/0306117v2` (2004); *J. Logic, Lang. Inf.* **14**(3):289–329 (2005), `doi:10.1007/s10849-005-5788-9`.
- A. Chagrov and M. Zakharyaschev, *Modal Logic*, Oxford University Press (1997).
- W. J. Savitch, *Relationships between nondeterministic and deterministic tape complexities*, *J. Comput. System Sci.* **4**(2):177–192 (1970).
