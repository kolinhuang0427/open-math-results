# Exact Complexity of Validity for Modal Inclusion Logic (`VAL(MInc)` and `VAL(MInc_s)`)

## 1. Problem Statement and Main Results

From **Lauri Hella, Antti Kuusisto, Arne Meier, and Jonni Virtema**, *Model Checking and Validity in Propositional and Modal Inclusion Logics*, `arXiv:1609.06951v2` (*MFCS 2017*, `doi:10.4230/LIPIcs.MFCS.2017.32`; *Journal of Logic and Computation* **29**(5):605–630, 2019, `doi:10.1093/logcom/exz008`), Section 6 (Conclusion) and Tables 2 and 5:

> For the modal case we achieve a $\mathsf{coNEXPTIME}$ lower bound under lax as well as strict semantics. The upper bound is left open for further research. It is however easy to establish that, if closed under polynomial reductions, the complexities of $\mathrm{VAL}(\mathrm{MInc})$ and $\mathrm{VAL}(\mathrm{EMInc})$, and $\mathrm{VAL}(\mathrm{MInc}_s)$ and $\mathrm{VAL}(\mathrm{EMInc}_s)$ coincide, respectively, see Proposition 33 [numbered Theorem 33 in `arXiv:1609.06951v2`].

We completely settle the exact computational complexity of validity for **both** semantics—revealing an **exponential separation** between lax and strict semantics for modal inclusion logic:

- **Theorem 1 (Lax Semantics).** $\mathrm{VAL}(\mathrm{MInc})$ and $\mathrm{VAL}(\mathrm{EMInc})$ are **$\mathsf{coNEXPTIME}$-complete** (under polynomial-time many-one reductions; $\mathrm{VAL}(\mathrm{MInc})$ is $\mathsf{coNEXPTIME}$-hard under $\leq_{\mathrm{m}}^{\mathrm{log}}$).
- **Theorem 2 (Strict Upper Bound).** $\mathrm{VAL}(\mathrm{MInc}_s)$ and $\mathrm{VAL}(\mathrm{EMInc}_s)$ are in **$\mathsf{co\text{-}2NEXPTIME}$**.
- **Theorem 3 (Strict Lower Bound).** $\mathrm{VAL}(\mathrm{MInc}_s)$ and $\mathrm{VAL}(\mathrm{EMInc}_s)$ are **$\mathsf{co\text{-}2NEXPTIME}$-hard** under polynomial-time many-one reductions, hence **$\mathsf{co\text{-}2NEXPTIME}$-complete**.

In contrast to the propositional case—where $\mathrm{VAL}(\mathrm{PLInc})$ and $\mathrm{VAL}(\mathrm{PLInc}_s)$ coincide and are both $\mathsf{coNP}$-complete [Hella et al., 2019]—in the modal case strict semantics breaks union closure and singleton reduction even at modal depth $1$ (Remark 4.1 exhibits an explicit depth-$1$ formula $\Theta \in \mathrm{VAL}(\mathrm{MInc}) \setminus \mathrm{VAL}(\mathrm{MInc}_s)$) and elevates validity by an entire exponential from $\mathsf{coNEXPTIME}$-complete to $\mathsf{co\text{-}2NEXPTIME}$-complete.

**Scope Note.** This document settles $\mathrm{VAL}(\mathrm{MInc})$, $\mathrm{VAL}(\mathrm{EMInc})$, $\mathrm{VAL}(\mathrm{MInc}_s)$, and $\mathrm{VAL}(\mathrm{EMInc}_s)$ as posed in `arXiv:1609.06951v2`. It makes no claim regarding entailment $\mathrm{ENT}(\mathrm{MInc})$ or modal independence logic $\mathrm{VAL}(\mathrm{MLInd})$.

All core combinatorial lemmas, algorithms, separation witnesses, and finite-scale instantiations of our reductions are independently checked in exact zero-float integer arithmetic by [verify.py](verify.py).

---

## 2. Preliminaries and Notation

Fix a finite set of proposition symbols $\Phi$. Formulas of **modal inclusion logic** $\mathrm{MInc}(\Phi)$ (and $\mathrm{MInc}_s(\Phi)$, sharing the same syntax) are built in negation normal form by the grammar
$$\varphi ::= p \mid \neg p \mid \vec{p} \subseteq \vec{q} \mid (\varphi \land \varphi) \mid (\varphi \lor \varphi) \mid \Diamond \varphi \mid \Box \varphi,$$
where $p \in \Phi$ and $\vec{p} = (p_1, \dots, p_k)$, $\vec{q} = (q_1, \dots, q_k)$ are $k$-tuples of proposition symbols from $\Phi$ ($k \ge 1$). In **extended modal inclusion logic** $\mathrm{EMInc}(\Phi)$ ($\mathrm{EMInc}_s(\Phi)$), the tuples $\vec{p}, \vec{q}$ in $\vec{p} \subseteq \vec{q}$ may consist of arbitrary classical modal logic ($\mathrm{ML}$) formulas. The *modal depth* $\mathrm{md}(\varphi)$ is the maximum nesting depth of $\Box$ and $\Diamond$ in $\varphi$; $\mathrm{subOcc}(\varphi)$ denotes the set of all subformula occurrences in $\varphi$, and $\mathrm{subOcc}_\Box(\varphi)$ the set of $\Box$-prefixed occurrences. Following [Hella et al., 2019], we refer to $p$, $\neg p$, and $\vec{p} \subseteq \vec{q}$ collectively as *literals* when presenting the labeling algorithm.

A **Kripke $\Phi$-model** is a triple $\mathcal{K} = (W, R, V)$ with domain $W \neq \emptyset$, accessibility relation $R \subseteq W \times W$, and valuation $V : \Phi \to \mathcal{P}(W)$. A **team** is any subset $T \subseteq W$. For $w \in W$ and $T \subseteq W$, write $R[w] = \{v \in W \mid (w, v) \in R\}$ and $R[T] = \bigcup_{w \in T} R[w]$. For a $k$-tuple $\vec{p} = (p_1, \dots, p_k)$ and $w \in W$, define the truth-value vector $v(\vec{p})(w) \in \{0, 1\}^k$ by $v(\vec{p})(w)_i = 1 \iff w \in V(p_i)$.

Write $T [R] S$ if $\forall w \in T\,\exists v \in S\,((w, v) \in R)$ and $\forall v \in S\,\exists w \in T\,((w, v) \in R)$. Write $T [R]_s S$ if there exists a function $f : T \to W$ such that $(w, f(w)) \in R$ for all $w \in T$ and $S = f(T) = \{f(w) \mid w \in T\}$.

**Lax semantics** ($\mathcal{K}, T \models \varphi$) and **strict semantics** ($\mathcal{K}, T \models_s \varphi$) agree on literals, $\land$, and $\Box$, and differ on $\lor$ and $\Diamond$:
- $\mathcal{K}, T \models_{(\!s\!)} p \iff T \subseteq V(p)$; $\quad \mathcal{K}, T \models_{(\!s\!)} \neg p \iff T \cap V(p) = \emptyset$.
- $\mathcal{K}, T \models_{(\!s\!)} \vec{p} \subseteq \vec{q} \iff \forall w \in T\,\exists w' \in T\,\big(v(\vec{p})(w) = v(\vec{q})(w')\big)$.
- $\mathcal{K}, T \models_{(\!s\!)} \psi_1 \land \psi_2 \iff \mathcal{K}, T \models_{(\!s\!)} \psi_1 \text{ and } \mathcal{K}, T \models_{(\!s\!)} \psi_2$.
- $\mathcal{K}, T \models \psi_1 \lor \psi_2 \iff \exists T_1, T_2 \subseteq T\,(T = T_1 \cup T_2,\; \mathcal{K}, T_1 \models \psi_1,\; \mathcal{K}, T_2 \models \psi_2)$ (lax).
- $\mathcal{K}, T \models_s \psi_1 \lor \psi_2 \iff \exists T_1, T_2 \subseteq T\,(T = T_1 \sqcup T_2,\; \mathcal{K}, T_1 \models_s \psi_1,\; \mathcal{K}, T_2 \models_s \psi_2)$ (strict, disjoint union $\sqcup$).
- $\mathcal{K}, T \models \Diamond \psi \iff \exists S \subseteq W\,(T [R] S \text{ and } \mathcal{K}, S \models \psi)$ (lax).
- $\mathcal{K}, T \models_s \Diamond \psi \iff \exists S \subseteq W\,(T [R]_s S \text{ and } \mathcal{K}, S \models_s \psi)$ (strict).
- $\mathcal{K}, T \models_{(\!s\!)} \Box \psi \iff \mathcal{K}, R[T] \models_{(\!s\!)} \psi$.

For readability, when writing formulas intended for strict semantics we often denote disjunction and diamond by $\lor_s$ and $\Diamond_s$. Both semantics satisfy the **empty team property** ($\mathcal{K}, \emptyset \models_{(\!s\!)} \varphi$ for all $\mathcal{K}, \varphi$) and **flatness on $\mathrm{ML}$**: for every classical modal formula $\theta \in \mathrm{ML}$, $\mathcal{K}, T \models \theta \iff \mathcal{K}, T \models_s \theta \iff \forall w \in T\,(\mathcal{K}, w \models_{\mathrm{ML}} \theta)$. Lax semantics additionally satisfies **arbitrary union closure**: if $\mathcal{K}, T_i \models \varphi$ for all $i \in I$, then $\mathcal{K}, \bigcup_{i \in I} T_i \models \varphi$.

A formula $\varphi$ is **valid** under lax (resp. strict) semantics, written $\varphi \in \mathrm{VAL}(\mathrm{MInc})$ (resp. $\varphi \in \mathrm{VAL}(\mathrm{MInc}_s)$), if $\mathcal{K}, T \models \varphi$ (resp. $\mathcal{K}, T \models_s \varphi$) for every Kripke $\Phi$-model $\mathcal{K}$ and every team $T \subseteq W$.

We recall the equivalence of $\mathrm{MInc}$ and $\mathrm{EMInc}$ for validity [Hella et al., `arXiv:1609.06951v2`, Theorem 33]:

**Proposition 2.1 ([Hella et al., 2019]).** *For any complexity class $\mathcal{C}$ closed under polynomial-time many-one reductions, $\mathrm{VAL}(\mathrm{MInc})$ (resp. $\mathrm{VAL}(\mathrm{MInc}_s)$) is $\mathcal{C}$-complete if and only if $\mathrm{VAL}(\mathrm{EMInc})$ (resp. $\mathrm{VAL}(\mathrm{EMInc}_s)$) is $\mathcal{C}$-complete.*

*(For completeness: given $\varphi \in \mathrm{EMInc}$ of modal depth $k$ with classical parameters $\varphi_1, \dots, \varphi_m$ inside inclusion atoms, introducing fresh $p_1, \dots, p_m$ and setting $\varphi_{\mathrm{subst}} = \bigwedge_{0 \le i \le k} \Box^i \bigwedge_{j=1}^m (p_j \leftrightarrow \varphi_j)$ gives $\varphi^* = \varphi_{\mathrm{subst}}^\bot \lor (\varphi_{\mathrm{subst}} \land \varphi^+) \in \mathrm{MInc}$ with $\varphi \in \mathrm{VAL}(\mathrm{EMInc}_{(\!s\!)}) \iff \varphi^* \in \mathrm{VAL}(\mathrm{MInc}_{(\!s\!)})$; under strict semantics flatness of $\varphi_{\mathrm{subst}}$ uniquely forces the disjoint split $T = T_{\mathrm{bad}} \sqcup T_{\mathrm{good}}$.)*

---

## 3. Theorem 1: Lax `VAL(MInc)` and `VAL(EMInc)` are $\mathsf{coNEXPTIME}$-Complete

The $\mathsf{coNEXPTIME}$ lower bound is proved in [Hella et al., `arXiv:1609.06951v2`, Lemma 31]. By Proposition 2.1, it suffices to prove $\mathrm{VAL}(\mathrm{MInc}) \in \mathsf{coNEXPTIME}$, i.e., that non-validity of $\varphi \in \mathrm{MInc}(\Phi)$ is decidable in $\mathsf{NEXPTIME}$.

### 3.1. Reduction to Finite Tree Countermodels with Singleton Root Team

**Lemma 3.1 (Finite Tree Countermodel Reduction).** *If $\varphi \in \mathrm{MInc}(\Phi)$ has modal depth $d = \mathrm{md}(\varphi)$ and $\varphi \notin \mathrm{VAL}(\mathrm{MInc})$, then there exists a finite tree Kripke $\Phi$-model $\mathcal{T} = (W, R, V)$ of height at most $d$ with root $w_0 \in W$ such that $\mathcal{T}, \{w_0\} \not\models \varphi$.*

*Proof.* Let $\mathcal{K} = (W_0, R_0, V_0)$ and $T_0 \subseteq W_0$ satisfy $\mathcal{K}, T_0 \not\models \varphi$. By union closure of lax $\mathrm{MInc}$, if $\mathcal{K}, \{w\} \models \varphi$ for every $w \in T_0$ then $\mathcal{K}, T_0 \models \varphi$; hence there exists $r_0 \in T_0$ with $\mathcal{K}, \{r_0\} \not\models \varphi$.

Recall standard $k$-bisimulation $\sim_k$ between pointed Kripke $\Phi$-models: $w \sim_0 w'$ iff $w$ and $w'$ satisfy the same propositions in $\Phi$, and $w \sim_k w'$ ($k \ge 1$) iff $w \sim_0 w'$, $\forall v \in R[w]\,\exists v' \in R'[w']\,(v \sim_{k-1} v')$, and $\forall v' \in R'[w']\,\exists v \in R[w]\,(v \sim_{k-1} v')$. For teams $S, S'$, write $S \sim_k S'$ if $\forall w \in S\,\exists w' \in S'\,(w \sim_k w')$ and $\forall w' \in S'\,\exists w \in S\,(w \sim_k w')$.

We verify by structural induction on $\psi \in \mathrm{MInc}(\Phi)$ with $\mathrm{md}(\psi) \le k$ that $S \sim_k S' \implies (\mathcal{K}, S \models \psi \iff \mathcal{K}', S' \models \psi)$:
- *Literals and inclusion atoms:* $S \sim_0 S'$ implies $\{v(\vec{p})(w) \mid w \in S\} = \{v(\vec{p})(w') \mid w' \in S'\}$ for every tuple $\vec{p}$.
- *$\psi_1 \land \psi_2$:* immediate from the induction hypothesis.
- *$\psi_1 \lor \psi_2$:* if $S = S_1 \cup S_2$ with $\mathcal{K}, S_i \models \psi_i$, define $S'_i = \{w' \in S' \mid \exists w \in S_i,\, w \sim_k w'\}$ ($i = 1, 2$). Because lax disjunction allows overlap, $S' = S'_1 \cup S'_2$ and $S_i \sim_k S'_i$, so $\mathcal{K}', S'_i \models \psi_i$ by IH and $\mathcal{K}', S' \models \psi_1 \lor \psi_2$. The converse is symmetric.
- *$\Diamond \psi_1$:* if $S [R] U$ and $\mathcal{K}, U \models \psi_1$, define $U' = \{v' \in R'[S'] \mid \exists v \in U,\, v \sim_{k-1} v'\}$. For every $w' \in S'$, choose $w \in S$ with $w \sim_k w'$, $v \in R[w] \cap U$, and $v' \in R'[w']$ with $v \sim_{k-1} v'$; then $v' \in R'[w'] \cap U'$. Conversely, for every $v \in U$, choose $w \in S$ with $(w, v) \in R$, $w' \in S'$ with $w \sim_k w'$, and $v' \in R'[w']$ with $v \sim_{k-1} v'$; then $v' \in U'$. Hence $S' [R'] U'$ and $U \sim_{k-1} U'$, so $\mathcal{K}', S' \models \Diamond \psi_1$ by IH.
- *$\Box \psi_1$:* by forth and back of $\sim_k$, $R[S] \sim_{k-1} R'[S']$, so the claim follows from IH at $k - 1$.

Now form the finite layered $(\Phi, d)$-canonical model $\mathcal{C}(\Phi, d)$ whose nodes at layer $L_{d-k}$ ($0 \le k \le d$) are the finitely many $\sim_k$-types (defined formally in Section 4.1 below; its cardinality is finite, bounded by an iterated exponential of height $d+1$). The type map $\mathrm{tp}_d : W_0 \to L_0$ satisfies $r_0 \sim_d \mathrm{tp}_d(r_0)$. Finally, let $\mathcal{T} = (W, R, V)$ be the tree unraveling of $\mathcal{C}(\Phi, d)$ from $w_0 = (\mathrm{tp}_d(r_0))$ up to path length $d$. Since $\mathcal{C}(\Phi, d)$ is finite and layered of height $d$, $\mathcal{T}$ is a finite tree of height at most $d$, and the last-element projection $\pi : W \to W_{\mathcal{C}}$ satisfies $w_0 \sim_d \mathrm{tp}_d(r_0) \sim_d r_0$. By lax $d$-bisimulation invariance, $\mathcal{T}, \{w_0\} \not\models \varphi$. $\square$

### 3.2. Stage-Indexed Witness-Child Pruning on the Polynomial-Time Labeling Algorithm

Recall the lax model-checking labeling algorithm of [Hella et al., `arXiv:1609.06951v2`, Lemma 22]. Given a finite Kripke model $\mathcal{K} = (W, R, V)$, team $T \subseteq W$, and formula $\varphi \in \mathrm{MInc}(\Phi)$, let $\maxsub_{\mathcal{K}}(A, \psi)$ denote the unique maximum subteam of $A \subseteq W$ satisfying a literal $\psi$ (existing by union closure and computable in polynomial time). Define the sequence of labeling functions $f_i : \mathrm{subOcc}(\varphi) \to \mathcal{P}(W)$ ($i \ge 0$):
- **Base ($i = 0$):** $f_0(\psi) = W$ for all $\psi \in \mathrm{subOcc}(\varphi)$.
- **Odd $i \ge 1$ (bottom-up):**
  1. Literal $\psi$: $f_i(\psi) = \maxsub_{\mathcal{K}}(f_{i-1}(\psi), \psi)$.
  2. $f_i(\theta \land \gamma) = f_i(\theta) \cap f_i(\gamma)$.
  3. $f_i(\theta \lor \gamma) = f_i(\theta) \cup f_i(\gamma)$.
  4. $f_i(\Diamond \theta) = \{w \in f_{i-1}(\Diamond \theta) \mid R[w] \cap f_i(\theta) \neq \emptyset\}$.
  5. $f_i(\Box \theta) = \{w \in f_{i-1}(\Box \theta) \mid R[w] \subseteq f_i(\theta)\}$.
- **Even $i \ge 2$ (top-down):**
  1. $f_i(\varphi) = f_{i-1}(\varphi) \cap T$.
  2. For $\psi = \theta \land \gamma$: $f_i(\theta) = f_i(\gamma) = f_i(\psi)$.
  3. For $\psi = \theta \lor \gamma$: $f_i(\theta) = f_{i-1}(\theta) \cap f_i(\psi)$ and $f_i(\gamma) = f_{i-1}(\gamma) \cap f_i(\psi)$.
  4. For $\psi = \Diamond \theta$: $f_i(\theta) = f_{i-1}(\theta) \cap R[f_i(\psi)]$.
  5. For $\psi = \Box \theta$: $f_i(\theta) = f_{i-1}(\theta) \cap R[f_i(\psi)]$.

By [Hella et al., `arXiv:1609.06951v2`, Lemma 22], $f_0(\psi) \supseteq f_1(\psi) \supseteq \cdots$ stabilizes at a fixed point $f_\infty = f_j$ with $j \le 2 |W| |\varphi|$, computable in time $\mathrm{poly}(|W| + |\varphi|)$, and
$$\mathcal{K}, T \models \varphi \iff f_\infty(\varphi) = T.$$

**Lemma 3.2 (Stage-Indexed Witness-Child Pruning).** *Let $\mathcal{K} = (W, R, V)$ be a finite tree Kripke $\Phi$-model of height at most $d = \mathrm{md}(\varphi)$ rooted at $w_0$ such that $\mathcal{K}, \{w_0\} \not\models \varphi$. Let $m_\Box = |\mathrm{subOcc}_\Box(\varphi)|$. Then there exists an induced subtree submodel $\mathcal{K}' = (W', R', V') \subseteq \mathcal{K}$ containing $w_0$ such that*
$$|W'| \;\le\; \sum_{t=0}^{d} m_\Box^t \;\le\; (d + 1) \cdot \max(1, m_\Box)^d$$
*and $\mathcal{K}', \{w_0\} \not\models \varphi$.*

*Proof.* Run the labeling algorithm above on $(\mathcal{K}, \{w_0\}, \varphi)$ to obtain the decreasing sequence $f_0 \supseteq f_1 \supseteq \cdots \supseteq f_\infty$. Because $\mathcal{K}, \{w_0\} \not\models \varphi$, we have $w_0 \notin f_\infty(\varphi)$.

For every world $w \in W$ and every occurrence $\Box \theta \in \mathrm{subOcc}_\Box(\varphi)$ such that $w \notin f_\infty(\Box \theta)$, define its **elimination stage**
$$\mathrm{die}(w, \Box \theta) \;:=\; \min \{ i \ge 1 \mid w \notin f_i(\Box \theta) \}.$$
Whenever $i = \mathrm{die}(w, \Box \theta)$ is **odd**, we have $w \in f_{i-1}(\Box \theta) \setminus f_i(\Box \theta)$. By clause (5) of the odd-stage definition, $R[w] \not\subseteq f_i(\theta)$, so we may fix one **witness child**
$$v^*(w, \Box \theta) \in R[w] \setminus f_i(\theta).$$
(If $\mathrm{die}(w, \Box \theta)$ is even, or if $w \in f_\infty(\Box \theta)$, no witness child is required for $(w, \Box \theta)$.)

Construct the pruned subtree $W' \subseteq W$ top-down by depth $t = 0, 1, \dots, d$:
- $W'_0 := \{w_0\}$;
- For $t = 0, \dots, d - 1$,
  $$W'_{t+1} := \{ v^*(w, \Box \theta) \mid w \in W'_t,\; \Box \theta \in \mathrm{subOcc}_\Box(\varphi),\; w \notin f_\infty(\Box \theta),\; \mathrm{die}(w, \Box \theta) \text{ is odd} \}.$$
Set $W' := \bigcup_{t=0}^d W'_t$, $R' := R \cap (W' \times W')$, and $V'(p) := V(p) \cap W'$. Because $\mathcal{K}$ is a tree of height at most $d$, every node in $W'_t$ contributes at most $m_\Box$ children to $W'_{t+1}$, so $|W'_t| \le m_\Box^t$ and $|W'| \le \sum_{t=0}^d m_\Box^t \le (d + 1)\max(1, m_\Box)^d$.

Now run the same labeling algorithm on $(\mathcal{K}', \{w_0\}, \varphi)$ to obtain the sequence $f'_0 \supseteq f'_1 \supseteq \cdots \supseteq f'_\infty$.

**Claim.** *For every integer $i \ge 0$ and every $\psi \in \mathrm{subOcc}(\varphi)$,*
$$f'_i(\psi) \;\subseteq\; f_i(\psi) \cap W'.$$

*Proof of Claim.* By induction on $i \ge 0$.
- *Base ($i = 0$):* $f'_0(\psi) = W' = W \cap W' = f_0(\psi) \cap W'$.
- *Odd $i \ge 1$:* Assume $f'_{i-1}(\psi) \subseteq f_{i-1}(\psi) \cap W'$ for all $\psi$, and proceed by bottom-up structural induction on $\psi \in \mathrm{subOcc}(\varphi)$.
  1. *Literal $\psi$:* Let $S = f'_i(\psi) = \maxsub_{\mathcal{K}'}(f'_{i-1}(\psi), \psi)$. Since $S \subseteq f'_{i-1}(\psi) \subseteq f_{i-1}(\psi) \cap W'$ and $V'(p) = V(p) \cap W'$, we have $\mathcal{K}, S \models \psi$ (literal truth depends only on the valuations of worlds in $S$). By maximality of $\maxsub_{\mathcal{K}}(f_{i-1}(\psi), \psi) = f_i(\psi)$, it follows that $S \subseteq f_i(\psi) \cap W'$.
  2. *$\psi = \theta \land \gamma$:* $f'_i(\psi) = f'_i(\theta) \cap f'_i(\gamma) \subseteq (f_i(\theta) \cap W') \cap (f_i(\gamma) \cap W') = f_i(\psi) \cap W'$.
  3. *$\psi = \theta \lor \gamma$:* $f'_i(\psi) = f'_i(\theta) \cup f'_i(\gamma) \subseteq (f_i(\theta) \cap W') \cup (f_i(\gamma) \cap W') = f_i(\psi) \cap W'$.
  4. *$\psi = \Diamond \theta$:* If $w \in f'_i(\Diamond \theta)$, then $w \in f'_{i-1}(\Diamond \theta) \subseteq f_{i-1}(\Diamond \theta) \cap W'$ and there exists $v \in R'[w] \cap f'_i(\theta)$. Since $R' \subseteq R$ and $f'_i(\theta) \subseteq f_i(\theta) \cap W'$, we have $v \in R[w] \cap f_i(\theta)$, so $w \in f_i(\Diamond \theta) \cap W'$.
  5. *$\psi = \Box \theta$:* Let $w \in W' \setminus f_i(\Box \theta)$; we show $w \notin f'_i(\Box \theta)$.
     - If $w \notin f_{i-1}(\Box \theta)$, then by IH at $i - 1$ we have $w \notin f'_{i-1}(\Box \theta)$, and since $f'_i(\Box \theta) \subseteq f'_{i-1}(\Box \theta)$ we get $w \notin f'_i(\Box \theta)$.
     - Otherwise $w \in f_{i-1}(\Box \theta) \setminus f_i(\Box \theta)$. Because $f_0 \supseteq f_1 \supseteq \cdots$ is decreasing, $i = \mathrm{die}(w, \Box \theta)$ is odd. Moreover, $R[w] \not\subseteq f_i(\theta)$ implies $R[w] \neq \emptyset$, so $w$ cannot be a depth-$d$ leaf in $W'_d$ (where every node has empty successor set); thus $w \in W'_t$ for some $t \le d - 1$, guaranteeing that the witness child $v^* = v^*(w, \Box \theta) \in R[w] \setminus f_i(\theta)$ was included in $W'_{t+1} \subseteq W'$ and $(w, v^*) \in R'$. Because $v^* \in W' \setminus f_i(\theta)$, the structural IH on $\theta$ at stage $i$ gives $v^* \notin f'_i(\theta)$. Hence $R'[w] \not\subseteq f'_i(\theta)$, so $w \notin f'_i(\Box \theta)$.
- *Even $i \ge 2$:* Assume $f'_{i-1}(\psi) \subseteq f_{i-1}(\psi) \cap W'$ for all $\psi$, and proceed by top-down induction on $\psi \in \mathrm{subOcc}(\varphi)$.
  1. *$\psi = \varphi$:* Since $w_0 \in W'$, $f'_i(\varphi) = f'_{i-1}(\varphi) \cap \{w_0\} \subseteq (f_{i-1}(\varphi) \cap W') \cap \{w_0\} = f_i(\varphi) \cap W'$.
  2. *$\psi = \theta \land \gamma$:* $f'_i(\theta) = f'_i(\gamma) = f'_i(\psi) \subseteq f_i(\psi) \cap W' = f_i(\theta) \cap W' = f_i(\gamma) \cap W'$.
  3. *$\psi = \theta \lor \gamma$:* $f'_i(\theta) = f'_{i-1}(\theta) \cap f'_i(\psi) \subseteq (f_{i-1}(\theta) \cap W') \cap (f_i(\psi) \cap W') = f_i(\theta) \cap W'$, and analogously for $\gamma$.
  4. *$\psi = \Diamond \theta$ or $\Box \theta$:* Using $R' \subseteq R$ and the top-down IH $f'_i(\psi) \subseteq f_i(\psi) \cap W'$, we have $R'[f'_i(\psi)] \subseteq R[f_i(\psi)] \cap W'$, hence $f'_i(\theta) = f'_{i-1}(\theta) \cap R'[f'_i(\psi)] \subseteq (f_{i-1}(\theta) \cap W') \cap R[f_i(\psi)] = f_i(\theta) \cap W'$.

This completes the induction. Letting $N$ be sufficiently large that both $f_N = f_\infty$ and $f'_N = f'_\infty$, we obtain $f'_\infty(\varphi) \subseteq f_\infty(\varphi) \cap W'$. Since $w_0 \notin f_\infty(\varphi)$, we get $w_0 \notin f'_\infty(\varphi)$, so $\mathcal{K}', \{w_0\} \not\models \varphi$ by [Hella et al., `arXiv:1609.06951v2`, Lemma 22]. $\square$

### 3.3. Proof of Theorem 1

*Proof of Theorem 1.* Given $\varphi \in \mathrm{MInc}(\Phi)$ of size $n = |\varphi|$, we have $d \le n$ and $m_\Box \le n$. By Lemmas 3.1 and 3.2, $\varphi \notin \mathrm{VAL}(\mathrm{MInc})$ if and only if there exists a finite Kripke $\Phi$-model $\mathcal{K}' = (W', R', V')$ with $|W'| \le (n + 1)\max(1, n)^n = 2^{O(n \log n)}$ and $w_0 \in W'$ such that $\mathcal{K}', \{w_0\} \not\models \varphi$. A nondeterministic algorithm guesses $(\mathcal{K}', w_0)$ of size $2^{O(n \log n)}$ and verifies $\mathcal{K}', \{w_0\} \not\models \varphi$ in deterministic time $\mathrm{poly}(|W'| + n) = 2^{O(n \log n)}$ using [Hella et al., `arXiv:1609.06951v2`, Lemma 22]. Thus $\overline{\mathrm{VAL}(\mathrm{MInc})} \in \mathsf{NEXPTIME}$, so $\mathrm{VAL}(\mathrm{MInc}) \in \mathsf{coNEXPTIME}$. Combined with the $\mathsf{coNEXPTIME}$ lower bound of [Hella et al., `arXiv:1609.06951v2`, Lemma 31] and Proposition 2.1, both $\mathrm{VAL}(\mathrm{MInc})$ and $\mathrm{VAL}(\mathrm{EMInc})$ are $\mathsf{coNEXPTIME}$-complete. $\square$

---

## 4. Theorem 2: Strict `VAL(MInc_s)` and `VAL(EMInc_s)` are in $\mathsf{co\text{-}2NEXPTIME}$

Under strict semantics, tree unraveling **fails** to preserve countermodels: in [Hella et al., `arXiv:1609.06951v2`, Example 20], a team $\{w_1, w_2, w_3\}$ whose worlds share a single successor $s_2$ falsifies $\Box \gamma$ with $\gamma = (p \land (p \subseteq r)) \lor_s (q \land (q \subseteq r))$, whereas unraveling duplicates $s_2$ into three copies and makes $\Box \gamma$ true.

**Remark 4.1 (Explicit Separation $\mathrm{VAL}(\mathrm{MInc}_s) \subsetneq \mathrm{VAL}(\mathrm{MInc})$ at Modal Depth 1).** Set $\gamma = (p \land (p \subseteq r)) \lor (q \land (q \subseteq r))$, $\sigma = \Diamond(p \land q \land r) \land \Box\big((p \land \neg q \land \neg r) \lor (p \land q \land r) \lor (\neg p \land q \land \neg r)\big)$, and $\Theta = \sigma^\bot \lor (\sigma \land \Box \gamma)$. Under lax semantics, every world $w \models \sigma$ has a successor $s_2 \models p \land q \land r$ that can be placed in *both* disjuncts of $\gamma$, so $\{w\} \models \Box \gamma$; by union closure, $\Theta \in \mathrm{VAL}(\mathrm{MInc})$. Under strict semantics, the 4-world model $w_0 \to \{s_1, s_2, s_3\}$ with valuations $(1,0,0), (1,1,1), (0,1,0)$ for $(p, q, r)$ satisfies $w_0 \models \sigma$ yet $\{w_0\} \not\models_s \Box \gamma$ because the single world $s_2$ cannot enter both disjoint disjuncts; hence $\Theta \notin \mathrm{VAL}(\mathrm{MInc}_s)$.

To obtain a finite countermodel bound under strict semantics without duplicating worlds, we **collapse** rather than unravel: p-morphisms reflect strict truth *backward*, hence preserve countermodels *forward*.

### 4.1. Layered Canonical Reflection Lemma

For a finite proposition set $\Phi$ and integer $d \ge 0$, define the finite **layered $(\Phi, d)$-canonical DAG** $\mathcal{C}(\Phi, d) = (W_{\mathcal{C}}, R_{\mathcal{C}}, V_{\mathcal{C}})$ with $W_{\mathcal{C}} = \bigsqcup_{t=0}^d L_t$ inductively from bottom ($t = d$) to top ($t = 0$):
- $L_d := \{ (d, \sigma) \mid \sigma \subseteq \Phi \}$, with $(d, \sigma) \in V_{\mathcal{C}}(p) \iff p \in \sigma$ and $R_{\mathcal{C}}[(d, \sigma)] = \emptyset$;
- For $k = 1, \dots, d$, $L_{d-k} := \{ (d - k, \sigma, A) \mid \sigma \subseteq \Phi,\; A \subseteq L_{d-k+1} \}$, with $(d-k, \sigma, A) \in V_{\mathcal{C}}(p) \iff p \in \sigma$ and $R_{\mathcal{C}}[(d-k, \sigma, A)] = A$.

For any Kripke $\Phi$-model $\mathcal{K} = (W, R, V)$ and $k \in \{0, \dots, d\}$, define $\mathrm{tp}_k : W \to L_{d-k}$ by $\mathrm{tp}_0(w) = (d, \{p \in \Phi \mid w \in V(p)\})$ and $\mathrm{tp}_k(w) = (d - k, \{p \in \Phi \mid w \in V(p)\}, \{\mathrm{tp}_{k-1}(v) \mid v \in R[w]\})$ for $k \ge 1$. Notice that for every $k \ge 1$ and $w \in W$,
$$R_{\mathcal{C}}[\mathrm{tp}_k(w)] \;=\; \mathrm{tp}_{k-1}(R[w]).$$

**Lemma 4.2 (Layered Canonical Reflection Lemma).** *For every Kripke $\Phi$-model $\mathcal{K} = (W, R, V)$, every $\psi \in \mathrm{MInc}_s(\Phi)$ with $\mathrm{md}(\psi) \le k \le d$, and every team $S \subseteq W$,*
$$\mathcal{C}(\Phi, d), \mathrm{tp}_k(S) \models_s \psi \;\implies\; \mathcal{K}, S \models_s \psi.$$
*Consequently, if $\varphi \notin \mathrm{VAL}(\mathrm{MInc}_s)$ with $d = \mathrm{md}(\varphi)$, then there exists a finite layered DAG countermodel $\mathcal{K}_0 = (W_0, R_0, V_0)$ with $W_0 = \bigsqcup_{t=0}^d L_t^0$, $R_0 \subseteq \bigcup_{t=0}^{d-1} (L_t^0 \times L_{t+1}^0)$, and initial team $T_0 \subseteq L_0^0$ such that every world in $W_0$ is reachable from $T_0$ and $\mathcal{K}_0, T_0 \not\models_s \varphi$.*

*Proof.* By structural induction on $\psi$ (with $\mathrm{md}(\psi) \le k$):
- *Literals and inclusion atoms:* $w$ and $\mathrm{tp}_k(w)$ have identical $\Phi$-valuations, so $\{v(\vec{p})(w) \mid w \in S\} = \{v(\vec{p})(u) \mid u \in \mathrm{tp}_k(S)\}$; the implication (indeed equivalence) is immediate.
- *$\psi_1 \land \psi_2$:* immediate from the induction hypothesis.
- *$\psi_1 \lor_s \psi_2$:* Suppose $\mathrm{tp}_k(S) = U_1 \sqcup U_2$ with $\mathcal{C}(\Phi, d), U_i \models_s \psi_i$. Define $S_i := \{w \in S \mid \mathrm{tp}_k(w) \in U_i\}$ ($i = 1, 2$). Because $U_1 \cap U_2 = \emptyset$ and $U_1 \cup U_2 = \mathrm{tp}_k(S)$, we have $S = S_1 \sqcup S_2$ and $\mathrm{tp}_k(S_i) = U_i$. By IH, $\mathcal{K}, S_i \models_s \psi_i$, so $\mathcal{K}, S \models_s \psi_1 \lor_s \psi_2$.
- *$\Box \psi_1$ ($\mathrm{md}(\psi_1) \le k - 1$):* By the p-morphism identity, $R_{\mathcal{C}}[\mathrm{tp}_k(S)] = \bigcup_{w \in S} \mathrm{tp}_{k-1}(R[w]) = \mathrm{tp}_{k-1}(R[S])$. Thus $\mathcal{C}(\Phi, d), \mathrm{tp}_{k-1}(R[S]) \models_s \psi_1$, so $\mathcal{K}, R[S] \models_s \psi_1$ by IH at $k - 1$, giving $\mathcal{K}, S \models_s \Box \psi_1$.
- *$\Diamond_s \psi_1$ ($\mathrm{md}(\psi_1) \le k - 1$):* Suppose $f^* : \mathrm{tp}_k(S) \to L_{d-k+1}$ satisfies $f^*(u) \in R_{\mathcal{C}}[u]$ for all $u \in \mathrm{tp}_k(S)$ and $\mathcal{C}(\Phi, d), f^*(\mathrm{tp}_k(S)) \models_s \psi_1$. For each $w \in S$, since $f^*(\mathrm{tp}_k(w)) \in R_{\mathcal{C}}[\mathrm{tp}_k(w)] = \mathrm{tp}_{k-1}(R[w])$, choose a world $f(w) \in R[w]$ such that $\mathrm{tp}_{k-1}(f(w)) = f^*(\mathrm{tp}_k(w))$. Then $\mathrm{tp}_{k-1}(f(S)) = f^*(\mathrm{tp}_k(S))$. By IH at $k - 1$, $\mathcal{K}, f(S) \models_s \psi_1$, giving $\mathcal{K}, S \models_s \Diamond_s \psi_1$.

For the consequence, if $\mathcal{K}, T \not\models_s \varphi$, the contrapositive at $k = d$ yields $\mathcal{C}(\Phi, d), \mathrm{tp}_d(T) \not\models_s \varphi$. Restricting $\mathcal{C}(\Phi, d)$ to the generated submodel of worlds reachable from $T_0 = \mathrm{tp}_d(T) \subseteq L_0$ yields the desired finite layered DAG countermodel $(\mathcal{K}_0, T_0)$. $\square$

### 4.2. Small-Core and Absorption Theorem for Strict `MInc_s`

Let $\varphi \in \mathrm{MInc}_s(\Phi)$, and let $\iota_1, \dots, \iota_c$ enumerate all inclusion-atom occurrences in $\varphi$, with arities $k_1, \dots, k_c$ respectively. For any $\psi \in \mathrm{subOcc}(\varphi)$, define the **core budget**
$$K(\psi) \;:=\; \sum_{\iota_i \text{ occurring in } \psi} 2^{k_i} \;\le\; |\varphi| \cdot 2^{|\varphi|}.$$

Given a Kripke $\Phi$-model $\mathcal{K} = (W, R, V)$ and a tuple $\vec{Q} = (Q_1, \dots, Q_c)$ of sets $Q_i \subseteq \{0, 1\}^{k_i}$, define the **absorption set** $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi) \subseteq W$ bottom-up for every $\psi \in \mathrm{subOcc}(\varphi)$:
- $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; p) := V(p)$, $\quad \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \neg p) := W \setminus V(p)$;
- For $\iota_i = (\vec{p} \subseteq \vec{q})$: $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \iota_i) := \{w \in W \mid v(\vec{p})(w) \in Q_i\}$;
- $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi_1 \land \psi_2) := \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi_1) \cap \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi_2)$;
- $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi_1 \lor_s \psi_2) := \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi_1) \cup \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi_2)$;
- $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \Box \psi_1) := \{w \in W \mid R[w] \subseteq \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi_1)\}$;
- $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \Diamond_s \psi_1) := \{w \in W \mid R[w] \cap \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi_1) \neq \emptyset\}$.

Notice that for fixed $\mathcal{K}$ and $\varphi$, the number of distinct tuples $\vec{Q}$—and hence the total number of possible absorption sets $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi)$—is at most
$$M(\varphi) \;:=\; \prod_{i=1}^c 2^{2^{k_i}} \;=\; 2^{\sum_{i=1}^c 2^{k_i}} \;\le\; 2^{|\varphi| \cdot 2^{|\varphi|}}.$$

A **witness tree** $\mathcal{W}$ for $\mathcal{K}, S \models_s \psi$ records, for each occurrence $\theta$ inside $\psi$, the evaluated team $S_\theta \subseteq W$ (with $S_\psi = S$), the disjoint split $(S_{\theta_1}, S_{\theta_2})$ at every $\lor_s$, and the choice function $f_\theta : S_\theta \to W$ at every $\Diamond_s$. Its associated **RHS-profile** is the tuple $\vec{Q}(\mathcal{W}) = (Q_1, \dots, Q_c)$ where $Q_i = \{v(\vec{q})(w) \mid w \in S_{\iota_i}\}$ for $\iota_i = (\vec{p} \subseteq \vec{q})$ inside $\psi$ (and $Q_i = \emptyset$ for $\iota_i$ outside $\psi$).

**Theorem 4.3 (Small-Core and Absorption Theorem).** *Let $\mathcal{K} = (W, R, V)$ be a Kripke $\Phi$-model, $S \subseteq W$, $\psi \in \mathrm{subOcc}(\varphi)$, and $\mathcal{W}$ be any witness tree for $\mathcal{K}, S \models_s \psi$ with RHS-profile $\vec{Q} = \vec{Q}(\mathcal{W})$. Then there exists a subset $\mathrm{Core}(\mathcal{W}) \subseteq S$ such that:*
1. *(Size bound)* $|\mathrm{Core}(\mathcal{W})| \le K(\psi)$;
2. *(Enclosure)* $\mathrm{Core}(\mathcal{W}) \subseteq S \subseteq \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi)$;
3. *(Sandwich property)* *For **every** team $S' \subseteq W$ satisfying $\mathrm{Core}(\mathcal{W}) \subseteq S' \subseteq \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi)$, we have $\mathcal{K}, S' \models_s \psi$.*

*Proof.* By structural induction on $\psi$ (abbreviating $A_\theta = \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \theta)$ and $C_\theta = \mathrm{Core}(\mathcal{W}_\theta)$):
- *Propositional literal ($p$ or $\neg p$):* Set $C_\psi = \emptyset$. Clearly $|C_\psi| = 0 = K(\psi)$, $S \subseteq A_\psi$, and every $S' \subseteq A_\psi$ satisfies $\psi$.
- *Inclusion atom $\iota_i = (\vec{p} \subseteq \vec{q})$ of arity $k_i$:* Here $Q_i = \{v(\vec{q})(w) \mid w \in S\}$. For each $\vec{b} \in Q_i$, choose one world $w_{\vec{b}} \in S$ with $v(\vec{q})(w_{\vec{b}}) = \vec{b}$, and set $C_{\iota_i} := \{w_{\vec{b}} \mid \vec{b} \in Q_i\} \subseteq S$ (note: if $S = \emptyset$, then $Q_i = C_{\iota_i} = A_{\iota_i} = \emptyset$). Then $|C_{\iota_i}| = |Q_i| \le 2^{k_i} = K(\iota_i)$. Because $\mathcal{K}, S \models_s \vec{p} \subseteq \vec{q}$, every $w \in S$ satisfies $v(\vec{p})(w) \in Q_i$, so $S \subseteq A_{\iota_i}$. For any $S'$ with $C_{\iota_i} \subseteq S' \subseteq A_{\iota_i}$ and any $w \in S'$, we have $v(\vec{p})(w) = \vec{b} \in Q_i$ and $w_{\vec{b}} \in C_{\iota_i} \subseteq S'$ with $v(\vec{q})(w_{\vec{b}}) = \vec{b}$; hence $\mathcal{K}, S' \models_s \iota_i$.
- *$\psi = \psi_1 \land \psi_2$:* Set $C_\psi := C_{\psi_1} \cup C_{\psi_2} \subseteq S$. Then $|C_\psi| \le K(\psi_1) + K(\psi_2) = K(\psi)$, $S \subseteq A_{\psi_1} \cap A_{\psi_2} = A_\psi$, and any $S'$ with $C_\psi \subseteq S' \subseteq A_\psi$ satisfies $C_{\psi_r} \subseteq S' \subseteq A_{\psi_r}$ ($r = 1, 2$), so $\mathcal{K}, S' \models_s \psi_1 \land \psi_2$ by IH.
- *$\psi = \psi_1 \lor_s \psi_2$:* Here $S = S_1 \sqcup S_2$ with $\mathcal{W}_r$ witnessing $\mathcal{K}, S_r \models_s \psi_r$. Since $C_{\psi_r} \subseteq S_r$, we have $C_{\psi_1} \cap C_{\psi_2} = \emptyset$. Set $C_\psi := C_{\psi_1} \sqcup C_{\psi_2} \subseteq S$. Then $|C_\psi| \le K(\psi_1) + K(\psi_2) = K(\psi)$ and $S = S_1 \cup S_2 \subseteq A_{\psi_1} \cup A_{\psi_2} = A_\psi$. Given $C_\psi \subseteq S' \subseteq A_\psi$, define
  $$S'_1 := C_{\psi_1} \cup \big((S' \setminus (C_{\psi_1} \cup C_{\psi_2})) \cap A_{\psi_1}\big), \qquad S'_2 := S' \setminus S'_1.$$
  Clearly $S' = S'_1 \sqcup S'_2$. Since $C_{\psi_1} \subseteq S_1 \subseteq A_{\psi_1}$, we have $C_{\psi_1} \subseteq S'_1 \subseteq A_{\psi_1}$. Since $C_{\psi_1} \cap C_{\psi_2} = \emptyset$, $C_{\psi_2} \cap S'_1 = \emptyset$, so $C_{\psi_2} \subseteq S'_2$; moreover, every $w \in S'_2$ is either in $C_{\psi_2} \subseteq A_{\psi_2}$ or in $S' \setminus A_{\psi_1} \subseteq A_{\psi_2}$. Thus $C_{\psi_2} \subseteq S'_2 \subseteq A_{\psi_2}$. By IH, $\mathcal{K}, S'_r \models_s \psi_r$, so $\mathcal{K}, S' \models_s \psi_1 \lor_s \psi_2$.
- *$\psi = \Box \psi_1$:* Here $S_{\psi_1} = R[S]$ and $C_{\psi_1} \subseteq R[S]$. For each $v \in C_{\psi_1}$, choose one parent $w_v \in S$ with $(w_v, v) \in R$, and set $C_\psi := \{w_v \mid v \in C_{\psi_1}\} \subseteq S$. Then $|C_\psi| \le |C_{\psi_1}| \le K(\psi_1) = K(\psi)$, and $R[S] \subseteq A_{\psi_1}$ gives $S \subseteq A_\psi$. If $C_\psi \subseteq S' \subseteq A_\psi$, then $C_{\psi_1} \subseteq R[C_\psi] \subseteq R[S'] \subseteq A_{\psi_1}$, so $\mathcal{K}, R[S'] \models_s \psi_1$ by IH, hence $\mathcal{K}, S' \models_s \Box \psi_1$.
- *$\psi = \Diamond_s \psi_1$:* Here $f : S \to W$ satisfies $(w, f(w)) \in R$ and $S_{\psi_1} = f(S) \supseteq C_{\psi_1}$. For each $v \in C_{\psi_1}$, choose one preimage $w_v \in S$ with $f(w_v) = v$, and set $C_\psi := \{w_v \mid v \in C_{\psi_1}\} \subseteq S$. Because $f$ is a function, $v \mapsto w_v$ is **injective** from $C_{\psi_1}$ onto $C_\psi$, so $|C_\psi| = |C_{\psi_1}| \le K(\psi_1) = K(\psi)$. For every $w \in S$, $f(w) \in R[w] \cap f(S) \subseteq R[w] \cap A_{\psi_1}$, so $S \subseteq A_\psi$. Given $C_\psi \subseteq S' \subseteq A_\psi$, define $f' : S' \to W$ by setting $f'(w_v) := v$ for each $w_v \in C_\psi$ (well-defined by injectivity) and choosing any $f'(w) \in R[w] \cap A_{\psi_1}$ for each $w \in S' \setminus C_\psi$. Then $C_{\psi_1} = f'(C_\psi) \subseteq f'(S') \subseteq A_{\psi_1}$, so $\mathcal{K}, f'(S') \models_s \psi_1$ by IH, hence $\mathcal{K}, S' \models_s \Diamond_s \psi_1$. $\square$

### 4.3. Double-Exponential Countermodel Bound via Team- and Edge-Minimality

**Lemma 4.4 (Double-Exponential Countermodel Bound).** *If $\varphi \in \mathrm{MInc}_s(\Phi)$ has size $n = |\varphi| \ge 1$ and $\varphi \notin \mathrm{VAL}(\mathrm{MInc}_s)$, then there exists a finite layered DAG Kripke $\Phi$-model $\mathcal{K} = (W, R, V)$ and team $T \subseteq W$ such that $\mathcal{K}, T \not\models_s \varphi$ and*
$$|W| \;\le\; (n + 1) \cdot 2^{n \cdot 2^n + n(n + n \cdot 2^n)} \;\le\; 2^{4 n^2 \cdot 2^n} \;=\; 2^{2^{O(n)}}.$$

*Proof.* By Lemma 4.2, the set of finite layered DAG countermodels $(\mathcal{K}, T)$ with $W = \bigsqcup_{t=0}^d L_t$ ($d = \mathrm{md}(\varphi) \le n$), $T \subseteq L_0$, $R \subseteq \bigcup_{t=0}^{d-1} (L_t \times L_{t+1})$, and every world reachable from $T$ is non-empty. Choose a countermodel $(\mathcal{K}, T)$ from this class that minimizes first $|T|$, and subject to minimal $|T|$, minimizes $|R|$. Then:
1. *(Team minimality)* For every $w \in T$, $\mathcal{K}, T \setminus \{w\} \models_s \varphi$.
2. *(Edge minimality)* For every edge $e = (u, v) \in R$, letting $\mathcal{K}_e = (W, R \setminus \{e\}, V)$, we have $\mathcal{K}_e, T \models_s \varphi$. (Deleting unreachable worlds from $\mathcal{K}_e$ does not change truth from $T$.)

**Bound on $|T|$:** For each $w \in T$, fix a witness tree $\mathcal{W}^{(w)}$ for $\mathcal{K}, T \setminus \{w\} \models_s \varphi$ with RHS-profile $\vec{Q}^{(w)}$. By Theorem 4.3, $T \setminus \{w\} \subseteq \mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \varphi)$. If $w$ also belonged to $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \varphi)$, then $\mathrm{Core}(\mathcal{W}^{(w)}) \subseteq T \setminus \{w\} \subseteq T \subseteq \mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \varphi)$, whence Theorem 4.3(3) would imply $\mathcal{K}, T \models_s \varphi$, a contradiction. Therefore
$$\mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \varphi) \cap T \;=\; T \setminus \{w\} \qquad \text{for every } w \in T.$$
Consequently, the maps $w \mapsto \vec{Q}^{(w)}$ are injective, giving
$$|T| \;\le\; M(\varphi) \;\le\; 2^{n \cdot 2^n}.$$

**Bound on out-degree $|R[u]|$:** Fix any $u \in L_t$ ($0 \le t < d$) and any outgoing edge $e = (u, v) \in R$ (so $v \in L_{t+1}$). Fix a witness tree $\mathcal{W}^{(e)}$ for $\mathcal{K}_e, T \models_s \varphi$ with evaluated teams $(S_\psi^{(e)})_{\psi \in \mathrm{subOcc}(\varphi)}$ and RHS-profile $\vec{Q}^{(e)}$. Because $\mathcal{K}$ and $\mathcal{K}_e$ are layered DAGs with $T \subseteq L_0$, every occurrence $\psi \in \mathrm{subOcc}(\varphi)$ at modal nesting depth $s$ is evaluated on a team $S_\psi^{(e)} \subseteq L_s$. Moreover, the submodel $\mathcal{K}|_{\ge t+1}$ induced on $\bigcup_{r=t+1}^d L_r$ is **identical** in $\mathcal{K}_e$ and $\mathcal{K}$, since $e = (u, v)$ originates in $L_t$. Hence for every occurrence $\psi$ at modal nesting depth $s \ge t + 1$,
$$\mathrm{Abs}_{\mathcal{K}_e}(\vec{Q}^{(e)}; \psi) \cap L_s \;=\; \mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^{(e)}; \psi) \cap L_s.$$

Define the subset of depth-$t$ box occurrences active at $u$ and their common absorption set in $L_{t+1}$:
$$J^{(e)} \;:=\; \{ \Box \psi_1 \in \mathrm{subOcc}_\Box(\varphi) \text{ at modal depth } t \mid u \in S_{\Box \psi_1}^{(e)} \},$$
$$\mathcal{I}(u, e) \;:=\; \bigcap_{\Box \psi_1 \in J^{(e)}} \Big(\mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^{(e)}; \psi_1) \cap L_{t+1}\Big)$$
(with the empty intersection equal to $L_{t+1}$). We claim that
$$\mathcal{I}(u, e) \cap R[u] \;=\; R[u] \setminus \{v\}.$$
- *($\supseteq$):* For any $v' \in R[u] \setminus \{v\}$, the edge $(u, v')$ lies in $R_e = R \setminus \{e\}$. Hence for every $\Box \psi_1 \in J^{(e)}$, $v' \in R_e[S_{\Box \psi_1}^{(e)}] = S_{\psi_1}^{(e)} \subseteq \mathrm{Abs}_{\mathcal{K}_e}(\vec{Q}^{(e)}; \psi_1) \cap L_{t+1} = \mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^{(e)}; \psi_1) \cap L_{t+1}$, so $v' \in \mathcal{I}(u, e)$.
- *($\subseteq$):* Suppose for contradiction that $v \in \mathcal{I}(u, e)$. Consider re-inserting the single edge $e = (u, v)$ into $\mathcal{K}_e$ to recover $\mathcal{K}$:
  - For every $\Box \psi_1 \in J^{(e)}$, $R[S_{\Box \psi_1}^{(e)}] = R_e[S_{\Box \psi_1}^{(e)}] \cup \{v\} = S_{\psi_1}^{(e)} \cup \{v\}$, which satisfies $\mathrm{Core}(\mathcal{W}_{\psi_1}^{(e)}) \subseteq S_{\psi_1}^{(e)} \subseteq R[S_{\Box \psi_1}^{(e)}] \subseteq \mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^{(e)}; \psi_1)$. By Theorem 4.3(3) applied in $\mathcal{K}|_{\ge t+1} = \mathcal{K}_e|_{\ge t+1}$, we obtain $\mathcal{K}, R[S_{\Box \psi_1}^{(e)}] \models_s \psi_1$, hence $\mathcal{K}, S_{\Box \psi_1}^{(e)} \models_s \Box \psi_1$.
  - For every depth-$t$ box occurrence $\Box \psi_1 \notin J^{(e)}$, $u \notin S_{\Box \psi_1}^{(e)}$, so $R[S_{\Box \psi_1}^{(e)}] = R_e[S_{\Box \psi_1}^{(e)}]$ and $\mathcal{K}, S_{\Box \psi_1}^{(e)} \models_s \Box \psi_1$ still holds.
  - For every depth-$t$ diamond occurrence $\Diamond_s \psi_1$, the choice function $f$ of $\mathcal{W}^{(e)}$ uses only edges in $R_e \subseteq R$, so $\mathcal{K}, S_{\Diamond_s \psi_1}^{(e)} \models_s \Diamond_s \psi_1$ still holds.
  - All propositional literals, inclusion atoms, $\land$, and $\lor_s$ at depths $0, \dots, t$ do not depend on $R$, and no edge originating at depths $0, \dots, t - 1$ changed between $\mathcal{K}_e$ and $\mathcal{K}$.
  Propagating upward from depth $t$ to depth $0$ using the exact same splits and choice functions of $\mathcal{W}^{(e)}$ yields $\mathcal{K}, T \models_s \varphi$, contradicting $\mathcal{K}, T \not\models_s \varphi$.

Thus $\mathcal{I}(u, e) \cap R[u] = R[u] \setminus \{v\}$. Because $\mathcal{I}(u, e)$ depends solely on $(J^{(e)}, \vec{Q}^{(e)})$ for fixed $u$ and $\mathcal{K}|_{\ge t+1}$, the map $v \mapsto (J^{(u,v)}, \vec{Q}^{(u,v)})$ is injective on $R[u]$, whence
$$|R[u]| \;\le\; 2^{m_\Box} \cdot M(\varphi) \;\le\; 2^{n + n \cdot 2^n}.$$

Since every world in $W$ is reachable from $T$ in at most $d \le n$ steps,
$$|W| \;\le\; |T| \cdot \sum_{t=0}^d (\max_u |R[u]|)^t \;\le\; (n + 1) \cdot 2^{n \cdot 2^n} \cdot \big(2^{n + n \cdot 2^n}\big)^n \;\le\; 2^{4 n^2 \cdot 2^n}. \quad \square$$

### 4.4. Deterministic `2EXPTIME` Strict Model-Checking Verifier and Proof of Theorem 2

Although $\mathrm{MC}(\mathrm{MInc}_s)$ is $\mathsf{NP}$-complete in $|W| + |\varphi|$, guessing a countermodel of size $2^{2^{O(n)}}$ inside $\mathsf{2NEXPTIME}$ requires verifying $\mathcal{K}, T \not\models_s \varphi$ **deterministically** in time $2^{2^{O(n)}}$ (with no $\mathsf{NP}$ oracle). Theorem 4.3 provides exactly such a deterministic algorithm!

**Lemma 4.5 (Core-Absorption Characterization of Strict Model Checking).** *For any finite Kripke $\Phi$-model $\mathcal{K} = (W, R, V)$, team $T \subseteq W$, and formula $\varphi \in \mathrm{MInc}_s(\Phi)$, we have $\mathcal{K}, T \models_s \varphi$ if and only if there exist an RHS-profile $\vec{Q} = (Q_1, \dots, Q_c)$ ($Q_i \subseteq \{0, 1\}^{k_i}$) and a family of subsets $(C_\psi)_{\psi \in \mathrm{subOcc}(\varphi)}$ with $C_\psi \subseteq W$ and $|C_\psi| \le K(\psi)$ such that (abbreviating $A_\psi = \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \psi)$):*
1. $C_\varphi \subseteq T \subseteq A_\varphi$;
2. *For every propositional literal $\psi \in \{p, \neg p\}$:* $C_\psi = \emptyset$;
3. *For every inclusion atom $\iota_i = (\vec{p} \subseteq \vec{q})$:* $C_{\iota_i} \subseteq A_{\iota_i}$ and $Q_i \subseteq \{v(\vec{q})(w) \mid w \in C_{\iota_i}\}$;
4. *For every $\psi = \psi_1 \land \psi_2$:* $C_{\psi_1} \cup C_{\psi_2} \subseteq C_\psi \subseteq A_\psi$;
5. *For every $\psi = \psi_1 \lor_s \psi_2$:* $C_{\psi_1} \cap C_{\psi_2} = \emptyset$ and $C_{\psi_1} \cup C_{\psi_2} \subseteq C_\psi \subseteq A_\psi$;
6. *For every $\psi = \Box \psi_1$:* $C_\psi \subseteq A_\psi$ and $C_{\psi_1} \subseteq R[C_\psi]$;
7. *For every $\psi = \Diamond_s \psi_1$:* $C_\psi \subseteq A_\psi$ and there exists an injective map $g : C_{\psi_1} \hookrightarrow C_\psi$ such that $(g(v), v) \in R$ for all $v \in C_{\psi_1}$.

*Proof.* ($\Rightarrow$) Given a witness tree $\mathcal{W}$ for $\mathcal{K}, T \models_s \varphi$, set $\vec{Q} = \vec{Q}(\mathcal{W})$ and $C_\psi = \mathrm{Core}(\mathcal{W}_\psi)$ from the proof of Theorem 4.3. All seven conditions follow immediately from the inductive construction of $\mathrm{Core}$ in Theorem 4.3 (including injectivity of $v \mapsto w_v$ in the $\Diamond_s$ case).

($\Leftarrow$) Given $(\vec{Q}, (C_\psi))$ satisfying (1)–(7), we prove by bottom-up structural induction on $\psi \in \mathrm{subOcc}(\varphi)$ that for every $S' \subseteq W$ with $C_\psi \subseteq S' \subseteq A_\psi$, $\mathcal{K}, S' \models_s \psi$:
- *Propositional literal:* $S' \subseteq A_\psi \implies \mathcal{K}, S' \models_s \psi$.
- *Inclusion atom $\iota_i$:* For every $w \in S' \subseteq A_{\iota_i}$, $v(\vec{p})(w) \in Q_i \subseteq \{v(\vec{q})(w') \mid w' \in C_{\iota_i}\} \subseteq \{v(\vec{q})(w') \mid w' \in S'\}$.
- *$\psi_1 \land \psi_2$:* $C_{\psi_r} \subseteq C_\psi \subseteq S' \subseteq A_\psi \subseteq A_{\psi_r}$ ($r = 1, 2$), apply IH.
- *$\psi_1 \lor_s \psi_2$:* Define $S'_1 = C_{\psi_1} \cup ((S' \setminus (C_{\psi_1} \cup C_{\psi_2})) \cap A_{\psi_1})$ and $S'_2 = S' \setminus S'_1$. Because $C_{\psi_1} \cap C_{\psi_2} = \emptyset$ and $C_{\psi_r} \subseteq A_{\psi_r}$ (from the local conditions at $\psi_1, \psi_2$), $S' = S'_1 \sqcup S'_2$ with $C_{\psi_r} \subseteq S'_r \subseteq A_{\psi_r}$; apply IH.
- *$\Box \psi_1$:* $C_{\psi_1} \subseteq R[C_\psi] \subseteq R[S'] \subseteq R[A_\psi] \subseteq A_{\psi_1}$; apply IH to $R[S']$.
- *$\Diamond_s \psi_1$:* Given the injection $g : C_{\psi_1} \hookrightarrow C_\psi$ with $(g(v), v) \in R$, define $f' : S' \to W$ by $f'(g(v)) := v$ for each $v \in C_{\psi_1}$, and for each $w \in S' \setminus g(C_{\psi_1})$ pick any $f'(w) \in R[w] \cap A_{\psi_1}$ (non-empty because $w \in A_\psi$). Then $C_{\psi_1} = f'(g(C_{\psi_1})) \subseteq f'(S') \subseteq A_{\psi_1}$; apply IH to $f'(S')$.

Applying the claim to $\psi = \varphi$ and $S' = T$ (via condition (1)) yields $\mathcal{K}, T \models_s \varphi$. $\square$

*Proof of Theorem 2.* Let $n = |\varphi| \ge 1$. To decide $\varphi \notin \mathrm{VAL}(\mathrm{MInc}_s)$ in $\mathsf{2NEXPTIME}$, guess a Kripke $\Phi$-model $\mathcal{K} = (W, R, V)$ and team $T \subseteq W$ with $|W| \le 2^{4 n^2 \cdot 2^n}$ (sufficient by Lemma 4.4), and deterministically verify $\mathcal{K}, T \not\models_s \varphi$ by exhaustively testing all pairs $(\vec{Q}, (C_\psi))$ in Lemma 4.5 and accepting iff **none** satisfies conditions (1)–(7).

Let us count the deterministic runtime of this verification:
- There are at most $M(\varphi) \le 2^{n \cdot 2^n}$ profiles $\vec{Q}$.
- For each $\psi \in \mathrm{subOcc}(\varphi)$ (at most $n$ occurrences), $|C_\psi| \le K(\psi) \le n \cdot 2^n$, so the number of choices for the tuple $(C_\psi)$ is at most
  $$\Big(\sum_{j=0}^{n \cdot 2^n} \binom{|W|}{j}\Big)^n \;\le\; \big(|W| + 1\big)^{n^2 \cdot 2^n} \;\le\; \big(2^{4 n^2 \cdot 2^n + 1}\big)^{n^2 \cdot 2^n} \;=\; 2^{O(n^4 \cdot 2^{2n})}.$$
- For each candidate $(\vec{Q}, (C_\psi))$, computing all sets $A_\psi$ takes $\mathrm{poly}(|W|, n)$ time, checking conditions (1)–(6) takes $\mathrm{poly}(|W|, n)$ time, and checking condition (7) for each $\Diamond_s \psi_1$ is a maximum bipartite matching problem between $C_{\psi_1}$ and $C_\psi$ with edges $(v, w) \iff (w, v) \in R$, solvable deterministically in $O(|C_\psi| \cdot |C_{\psi_1}|^2) = \mathrm{poly}(|W|, n)$ time.

The total verification time is $2^{n \cdot 2^n} \cdot 2^{O(n^4 \cdot 2^{2n})} \cdot \mathrm{poly}(|W|, n) = 2^{2^{O(n)}}$. Thus $\overline{\mathrm{VAL}(\mathrm{MInc}_s)} \in \mathsf{2NEXPTIME}$, hence $\mathrm{VAL}(\mathrm{MInc}_s) \in \mathsf{co\text{-}2NEXPTIME}$, and by Proposition 2.1, $\mathrm{VAL}(\mathrm{EMInc}_s) \in \mathsf{co\text{-}2NEXPTIME}$. $\square$

---

## 5. Theorem 3: Strict `VAL(MInc_s)` and `VAL(EMInc_s)` are $\mathsf{co\text{-}2NEXPTIME}$-Hard

We prove $\mathsf{co\text{-}2NEXPTIME}$-hardness of $\mathrm{VAL}(\mathrm{MInc}_s)$ by a polynomial-time many-one reduction from the complement of the doubly-exponential square tiling problem $\mathrm{2EXP\text{-}TILING}$.

### 5.1. The $\mathsf{2NEXPTIME}$-Complete Problem `2EXP-TILING`

An instance of **$\mathrm{2EXP\text{-}TILING}$** is a tuple $\mathcal{T} = (C, H, V, w_0 \dots w_{n-1}, c_{\mathrm{blank}}, c_{\mathrm{fin}}, 1^n)$ where $n \ge 1$ (given in unary), $C$ is a finite set of tile colors ($|C| \ge 2$), $H, V \subseteq C \times C$ are horizontal and vertical compatibility relations, and $w_0, \dots, w_{n-1}, c_{\mathrm{blank}}, c_{\mathrm{fin}} \in C$. Let $M = 2^{2^n}$ (note $M \ge 4 > n$ for all $n \ge 1$). A **valid $M \times M$ tiling** of $\mathcal{T}$ is a map $\tau : \{0, \dots, M - 1\}^2 \to C$ satisfying:
1. *(Initial row)* $\tau(x, 0) = w_x$ for $0 \le x < n$, and $\tau(x, 0) = c_{\mathrm{blank}}$ for $n \le x < M$;
2. *(Final cell)* $\tau(M - 1, M - 1) = c_{\mathrm{fin}}$;
3. *(Horizontal compatibility)* $(\tau(x, y), \tau(x + 1, y)) \in H$ for all $0 \le x < M - 1$ and $0 \le y < M$;
4. *(Vertical compatibility)* $(\tau(x, y), \tau(x, y + 1)) \in V$ for all $0 \le x < M$ and $0 \le y < M - 1$.

**Proposition 5.1 (Standard).** *$\mathrm{2EXP\text{-}TILING}$ is $\mathsf{2NEXPTIME}$-complete.*

*Proof sketch.* Membership in $\mathsf{2NEXPTIME}$ is immediate (guess $\tau$ of size $M^2 \cdot \lceil \log_2 |C| \rceil$ and check (1)–(4)). For hardness, let $L \in \mathsf{2NEXPTIME}$ be decided by a single-tape nondeterministic Turing machine $\mathcal{M}$ running in time at most $2^{2^{p(|x|)}} - 2$ on inputs $x$ of length $m$ (with $p$ a polynomial, setting $n = p(m) \ge m$). Standard $3 \times 2$ window encoding of $\mathcal{M}$'s space-time tableau on the $2^{2^n} \times 2^{2^n}$ grid uses tile colors $C$ encoding tape symbols, head states, and left/right transition signals, with initial configuration $q_0 x_0, x_1, \dots, x_{m-1}, \sqcup, \dots, \sqcup$ on row $0$ (padded to length $n$ with $c_{\mathrm{blank}}$); once $\mathcal{M}$ enters $q_{\mathrm{acc}}$, the accepting state idles and sweeps right-and-up to place the dedicated tile $c_{\mathrm{fin}}$ at $(M - 1, M - 1)$. $\square$

### 5.2. Architecture of the Reduction Formula $\Phi_{\mathcal{T}}$

Given $\mathcal{T} = (C, H, V, w_0 \dots w_{n-1}, c_{\mathrm{blank}}, c_{\mathrm{fin}}, 1^n)$, set $N := n + 1$. Every address $\vec{p} = (p_0, p_1, \dots, p_n) \in \{0, 1\}^N$ selects either:
- the $i$-th bit of the **$x$-coordinate** when $p_0 = 0$, or
- the $i$-th bit of the **$y$-coordinate** when $p_0 = 1$,

where $i = \sum_{j=1}^n p_j \cdot 2^{j-1} \in \{0, \dots, 2^n - 1\}$. Thus any subset $S \subseteq \{0, 1\}^N$ encodes a unique grid cell $(x(S), y(S)) \in \{0, \dots, M - 1\}^2$ via
$$x(S) = \sum_{i=0}^{2^n - 1} \mathbf{1}[(0, \mathrm{bin}_n(i)) \in S] \cdot 2^i, \qquad y(S) = \sum_{i=0}^{2^n - 1} \mathbf{1}[(1, \mathrm{bin}_n(i)) \in S] \cdot 2^i.$$

**Proposition Set $\Phi$** (size $O(n + |C|)$):
- Role atoms: $\alpha, \beta_1, \beta_2, \beta$;
- Address and bit atoms: $p_0, p_1, \dots, p_n$, $\mathrm{in\_bit}$, constants $p_\top, p_\bot$;
- Leaf arithmetic helper atoms: $\mathrm{is\_zero}, \mathrm{is\_max}, \mathrm{aux}_x, \mathrm{aux}_y$, and $q_1, \dots, q_n, r_1, \dots, r_n$;
- Tile color atoms: $\mathrm{col}_c$ for each $c \in C$.

We use **two** copies $T_{\beta_1}, T_{\beta_2}$ of the $M^2$ grid cells at depth $N + 1$ alongside a single shared address anchor team $T_\alpha$ of size $2^N$. Having two distinct scopes $\beta_1, \beta_2$ lets our adjacency formulas distinguish the left cell $w_1 \in T_{\beta_1}$ from the right/upper cell $w_2 \in T_{\beta_2}$ even when both cells carry the **same** color $(c, c) \notin H$ or $(c, c) \notin V$.

The overall formula has the top-level guarded disjunction structure:
$$\Phi_{\mathcal{T}} \;:=\; \Phi_{\mathrm{struc}}^\bot \;\lor_s\; \Big(\Phi_{\mathrm{struc}} \;\land\; \big(\Theta_{\mathrm{miss}}^{(1)} \;\lor_s\; \Theta_{\mathrm{miss}}^{(2)} \;\lor_s\; \Theta_{\mathrm{bnd}} \;\lor_s\; \bigvee^{\lor_s}_{c_1 \neq c_2} \Theta_{\mathrm{dup}}^{(c_1, c_2)} \;\lor_s\; \bigvee^{\lor_s}_{(c_1, c_2) \notin H} \Theta_H^{(c_1, c_2)} \;\lor_s\; \bigvee^{\lor_s}_{(c_1, c_2) \notin V} \Theta_V^{(c_1, c_2)}\big)\Big),$$
where $\Phi_{\mathrm{struc}}$ is a classical flat $\mathrm{ML}$-formula (in NNF), $\Phi_{\mathrm{struc}}^\bot$ is the NNF of $\neg \Phi_{\mathrm{struc}}$, and each defect disjunct has the form $\Theta_\star = \Box^{N+1} \Psi_\star$. (If $H = C \times C$ or $V = C \times C$, the corresponding empty defect disjunction is omitted; since $|C| \ge 2$, the non-empty disjuncts $\Theta_{\mathrm{miss}}^{(1)}, \Theta_{\mathrm{miss}}^{(2)}, \Theta_{\mathrm{bnd}}$, and $\Theta_{\mathrm{dup}}^{(c_1, c_2)}$ always remain.) Notice the dual power of the top-level $\lor_s$ over the $3 + 3|C|^2 - |C| - |H| - |V|$ defect formulas:
- In **soundness** (arbitrary countermodel team $T$): $T_{\mathrm{good}} \not\models_s \bigvee^{\lor_s}_r \Theta_r$ immediately implies $T_{\mathrm{good}} \not\models_s \Theta_r$ for **every** $r$ (by placing all of $T_{\mathrm{good}}$ in the $r$-th disjunct and $\emptyset$ in the rest, via the empty team property).
- In **completeness** (singleton root team $\{r\}$): a disjoint partition of $\{r\}$ places $r$ into **exactly one** disjunct $\Theta_r$, so $\{r\} \models_s \bigvee^{\lor_s}_r \Theta_r \iff \exists r\,(\{r\} \models_s \Theta_r)$.

### 5.3. Exact Definitions of All Subformulas

Below, $a \to b$ abbreviates $\neg a \lor_s b$ on classical subformulas, and classical disjunctions/conjunctions of literals are flat.

#### (A) Classical Structure Guard $\Phi_{\mathrm{struc}}$ (size $O(N^3 + N|C|^2)$)
$\Phi_{\mathrm{struc}}$ is the conjunction of the following classical $\mathrm{ML}$ requirements (each guarded by $\Box^d$ for the appropriate depth $d \in \{0, \dots, 2N + 1\}$, so both $\Phi_{\mathrm{struc}}$ and $\Phi_{\mathrm{struc}}^\bot$ have polynomial NNF size):
1. *Depth $0$:* $\Diamond \alpha$, and for every $1 \le d \le 2N + 1$, $\Box^d\big(p_\top \land \neg p_\bot \land \mathrm{oneOf}(\alpha, \beta_1, \beta_2) \land (\beta \leftrightarrow (\beta_1 \lor \beta_2))\big)$.
2. *Depths $1 + k$ ($0 \le k < N$, building the $2^N$-leaf $\alpha$-tree down to depth $N + 1$):*
   - On $\alpha$-worlds: $\Diamond(\alpha \land p_k) \land \Diamond(\alpha \land \neg p_k) \land \Box \alpha \land \bigwedge_{j=0}^{k-1}\big((p_j \to \Box p_j) \land (\neg p_j \to \Box \neg p_j)\big)$.
   - On $\beta_1$-worlds: $\Box \beta_1$; on $\beta_2$-worlds: $\Box \beta_2$.
3. *Depth $N + 1$ (tile colors on $T_{\beta_1} \cup T_{\beta_2}$):* $\beta \to \mathrm{oneOf}(\{\mathrm{col}_c \mid c \in C\})$.
4. *Depths $N + 1 + k$ ($0 \le k < N$, propagating $\alpha$-addresses and building $2^N$-leaf binary trees under $\beta_1, \beta_2$):*
   - On $\alpha$-worlds: $\Diamond \alpha \land \Box \alpha \land \bigwedge_{j=0}^{N-1}\big((p_j \to \Box p_j) \land (\neg p_j \to \Box \neg p_j)\big)$.
   - On $\beta_1$-worlds: $\Diamond(\beta_1 \land p_k) \land \Diamond(\beta_1 \land \neg p_k) \land \Box \beta_1 \land \bigwedge_{j=0}^{k-1}\big((p_j \to \Box p_j) \land (\neg p_j \to \Box \neg p_j)\big)$.
   - On $\beta_2$-worlds: identical with $\beta_2$.
5. *Depth $2N + 1$ (leaf arithmetic definitions):*
   - $\mathrm{is\_zero} \leftrightarrow \bigwedge_{j=1}^n \neg p_j$, $\quad \mathrm{is\_max} \leftrightarrow \bigwedge_{j=1}^n p_j$;
   - $\mathrm{aux}_x \leftrightarrow (\alpha \land p_0 \land \mathrm{is\_zero})$, $\quad \mathrm{aux}_y \leftrightarrow (\alpha \land \neg p_0 \land \mathrm{is\_zero})$;
   - For each $j \in \{1, \dots, n\}$, letting $\mathrm{carry}_j := \bigwedge_{t=1}^{j-1} p_t$ (with $\mathrm{carry}_1 := p_\top$):
     $$q_j \leftrightarrow \big((\beta_1 \land \mathrm{in\_bit} \land \neg\mathrm{is\_max}) \to (p_j \oplus \mathrm{carry}_j)\big) \land \big(\neg(\beta_1 \land \mathrm{in\_bit} \land \neg\mathrm{is\_max}) \to p_j\big),$$
     $$r_j \leftrightarrow \big(\neg\mathrm{is\_max} \to (p_j \oplus \mathrm{carry}_j)\big) \land \big(\mathrm{is\_max} \to p_j\big).$$
     (Expanding each biconditional directly as $(a \land b) \lor (\neg a \land \neg b)$ keeps size $O(n^2)$ in NNF, so $(q_1, \dots, q_n)$ stores $\mathrm{inc}_n(p_1 \dots p_n)$ when $\beta_1 \land \mathrm{in\_bit} \land \neg\mathrm{is\_max}$ and $(p_1, \dots, p_n)$ otherwise, while $(r_1, \dots, r_n)$ stores $\mathrm{inc}_n(p_1 \dots p_n)$ when $\neg\mathrm{is\_max}$ and $(p_1, \dots, p_n)$ otherwise.)

#### (B) Missing-Cell & Anchor-Uniqueness Defects $\Psi_{\mathrm{miss}}^{(1)}, \Psi_{\mathrm{miss}}^{(2)}$
Write $\vec{p} = (p_0, p_1, \dots, p_n)$. Define:
$$\Psi_{\mathrm{miss}}^{(1)} \;:=\; \beta_2 \;\lor_s\; \Diamond_s^N\Big((\beta_1 \to \neg\mathrm{in\_bit}) \land (p_\top \vec{p} \subseteq \alpha \vec{p})\Big) \;\lor_s\; \Diamond_s^N\Big((\beta_1 \to \mathrm{in\_bit}) \land (p_\top \vec{p} \subseteq \alpha \vec{p})\Big),$$
$$\Psi_{\mathrm{miss}}^{(2)} \;:=\; \beta_1 \;\lor_s\; \Diamond_s^N\Big((\beta_2 \to \neg\mathrm{in\_bit}) \land (p_\top \vec{p} \subseteq \alpha \vec{p})\Big) \;\lor_s\; \Diamond_s^N\Big((\beta_2 \to \mathrm{in\_bit}) \land (p_\top \vec{p} \subseteq \alpha \vec{p})\Big).$$

#### (C) Color-Consistency Defects $\Psi_{\mathrm{dup}}^{(c_1, c_2)}$ ($c_1 \neq c_2 \in C$)
Let $\mathrm{match}_\alpha := (p_\top, p_0, p_1, \dots, p_n \subseteq \alpha, p_0, p_1, \dots, p_n)$, $\mathrm{eq}_0 := (\alpha \lor_s \neg\mathrm{in\_bit}) \land \mathrm{match}_\alpha$, $\mathrm{eq}_1 := (\alpha \lor_s \mathrm{in\_bit}) \land \mathrm{match}_\alpha$, and $\psi_{\mathrm{eq}} := \mathrm{eq}_0 \lor_s \mathrm{eq}_1$. Define:
$$\Psi_{\mathrm{dup}}^{(c_1, c_2)} \;:=\; \beta \;\lor_s\; \Big((p_\top \subseteq \beta_1) \land (p_\top \subseteq \beta_2) \land (\beta_1 \to \mathrm{col}_{c_1}) \land (\beta_2 \to \mathrm{col}_{c_2}) \land \Box^N \psi_{\mathrm{eq}}\Big).$$

#### (D) Boundary Defect $\Psi_{\mathrm{bnd}}$
For each $i \in \{0, \dots, n - 1\}$, let $\mathrm{eq\_addr}(i) := \bigwedge_{j=1}^n \mathrm{lit}_j(\mathrm{bit}_{j-1}(i))$ (where $\mathrm{lit}_j(1) = p_j$, $\mathrm{lit}_j(0) = \neg p_j$). For each $k \in \{0, \dots, n - 1\}$, let $\mathrm{has1}(k) := \bigvee_{0 \le i < n,\,\mathrm{bit}_i(k)=1} \mathrm{eq\_addr}(i)$ (with $\mathrm{has1}(0) := p_\bot$ and $\overline{\mathrm{has1}}(0) := p_\top$, pure literals already forced false/true by $\Phi_{\mathrm{struc}}$; every $k < n$ has at most $\lfloor \log_2 n \rfloor + 1$ bits equal to $1$, so $|\mathrm{has1}(k)| = O(n \log n)$ and its NNF negation $\overline{\mathrm{has1}}(k) := \bigwedge_{0 \le i < n,\,\mathrm{bit}_i(k)=1} \neg\mathrm{eq\_addr}(i)$ for $k \ge 1$ also has size $O(n \log n)$). Define the flat $\mathrm{ML}$-formulas at depth $N + 1$:
$$\mathrm{is\_y0} := \Box^N(p_0 \to \neg\mathrm{in\_bit}), \qquad \mathrm{is\_fin} := \Box^N(\mathrm{in\_bit}),$$
$$\mathrm{is\_x}(k) := \Box^N\Big(\neg p_0 \to \big((\mathrm{has1}(k) \land \mathrm{in\_bit}) \lor (\overline{\mathrm{has1}}(k) \land \neg\mathrm{in\_bit})\big)\Big),$$
$$\mathrm{not\_x}(k) := \Diamond^N\Big(\neg p_0 \land \big((\mathrm{has1}(k) \land \neg\mathrm{in\_bit}) \lor (\overline{\mathrm{has1}}(k) \land \mathrm{in\_bit})\big)\Big),$$
$$\theta_{\mathrm{bad\_bnd}} := \Big(\mathrm{is\_y0} \land \bigvee_{k=0}^{n-1}(\mathrm{is\_x}(k) \land \neg\mathrm{col}_{w_k})\Big) \;\lor\; \Big(\mathrm{is\_y0} \land \Big(\bigwedge_{k=0}^{n-1}\mathrm{not\_x}(k)\Big) \land \neg\mathrm{col}_{c_{\mathrm{blank}}}\Big) \;\lor\; \big(\mathrm{is\_fin} \land \neg\mathrm{col}_{c_{\mathrm{fin}}}\big),$$
$$\Psi_{\mathrm{bnd}} \;:=\; \beta \;\lor_s\; \Big((p_\top \subseteq \beta_1) \land (\beta_1 \to \theta_{\mathrm{bad\_bnd}})\Big).$$

#### (E) Horizontal and Vertical Adjacency Defects $\Psi_H^{(c_1, c_2)}$, $\Psi_V^{(c_1, c_2)}$
To test $x_2 = x_1 + 1$ on $2^n$-bit unsigned integers $x_1, x_2 \in \{0, \dots, 2^{2^n} - 1\}$ in pure propositional $\mathrm{PLInc}_s$ at depth $2N + 1$, recall the exact bitwise characterization of binary increment: $x_2 = x_1 + 1$ holds if and only if the index set $\{0, \dots, 2^n - 1\}$ partitions into $P \sqcup S \sqcup E$ where:
- Every $i \in P$ has $(\mathrm{bit}_i(x_1), \mathrm{bit}_i(x_2)) = (1, 0)$ (the trailing $1$-prefix of $x_1$);
- Every $i \in S$ has $(\mathrm{bit}_i(x_1), \mathrm{bit}_i(x_2)) = (0, 1)$ (the single carry-stop bit $s^*$);
- Every $i \in E$ has $\mathrm{bit}_i(x_1) = \mathrm{bit}_i(x_2)$ (the unchanged high bits);
and the partition satisfies four conditions:
1. $0 \notin E$;
2. $\forall i \in P,\; i < 2^n - 1 \text{ and } i + 1 \in P \cup S$;
3. $\forall i \in E,\; i < 2^n - 1 \implies i + 1 \in E$;
4. $S \neq \emptyset$ and $|S| \le 1$.

*(Verification of equivalence:* If $x_2 = x_1 + 1$, let $s^* = \min\{i \mid \mathrm{bit}_i(x_1) = 0\}$; then $P = \{0, \dots, s^* - 1\}$, $S = \{s^*\}$, and $E = \{s^* + 1, \dots, 2^n - 1\}$ satisfy (1)–(4). Conversely, given (1)–(4), let $s^*$ be the unique element of $S$ (by (4)). By (1), $0 \in P \cup S$. If $0 \in S$ then $s^* = 0$ and no $i < s^*$ exists; if $0 \in P$, induction using (2) shows every $i \in \{0, \dots, s^* - 1\}$ lies in $P \cup S$, hence in $P$ since $s^*$ is the unique element of $S$. For every $i > s^*$, we have $i \notin S$ (since $|S| = 1$), and $i \notin P$ as well—for otherwise repeated application of (2) from $i$ would force $2^n - 1 \in P \cup S$, contradicting $2^n - 1 \notin P$ (by (2)) and $2^n - 1 > s^*$. Hence $P = \{0, \dots, s^* - 1\}$, $S = \{s^*\}$, and $E = \{s^* + 1, \dots, 2^n - 1\}$, which is equivalent to $x_2 = x_1 + 1$.)*

We encode conditions (1)–(4) directly in $\mathrm{PLInc}_s$ at depth $2N + 1$ using the single unique $y$-half world $s_2((1, 0^n))$ (flagged by $\mathrm{aux}_x$) to enforce $|S| \le 1$ on the $x$-half ($p_0 = 0$), and symmetrically $\mathrm{aux}_y = s_2((0, 0^n))$ on the $y$-half ($p_0 = 1$)! Define:
$$\mathrm{p\_side} := (\alpha \lor_s \beta_2 \lor_s \mathrm{in\_bit}) \land (\alpha \lor_s \beta_1 \lor_s \neg\mathrm{in\_bit}) \land \neg\mathrm{is\_max} \land \mathrm{match}_\alpha,$$
$$\mathrm{s\_side} := (\alpha \lor_s \beta_2 \lor_s \neg\mathrm{in\_bit}) \land (\alpha \lor_s \beta_1 \lor_s \mathrm{in\_bit}) \land \mathrm{match}_\alpha.$$

For **horizontal adjacency** ($y_1 = y_2$ and $x_2 = x_1 + 1$), define $\psi_H := \psi_{y\text{-eq}} \land \psi_{x\text{-inc}, 1} \land \psi_{x\text{-inc}, 2}$ where:
- $\psi_{y\text{-eq}} := \neg p_0 \lor_s \big(p_0 \land (\mathrm{eq}_0 \lor_s \mathrm{eq}_1)\big)$,
- $\psi_{x\text{-inc}, 1} := p_0 \lor_s \big(\neg p_0 \land (\psi_{PS}^x \lor_s \psi_E^x)\big)$, with
  $$\psi_{PS}^x := (p_\top, p_\bot \subseteq \beta_1, \mathrm{in\_bit}) \land (p_\top, p_\bot, \vec{q} \subseteq \alpha, p_0, p_1, \dots, p_n) \land (\mathrm{p\_side} \lor_s \mathrm{s\_side}),$$
  $$\psi_E^x := \neg\mathrm{is\_zero} \land (p_\top, p_\bot, \vec{r} \subseteq \alpha, p_0, p_1, \dots, p_n) \land (\mathrm{eq}_0 \lor_s \mathrm{eq}_1),$$
- $\psi_{x\text{-inc}, 2} := (p_0 \land \neg\mathrm{aux}_x) \lor_s \big(\neg p_0 \land (\mathrm{p\_side} \lor_s \mathrm{eq}_0 \lor_s \mathrm{eq}_1)\big) \lor_s \mathrm{s\_core}_x$, with
  $$\mathrm{s\_core}_x := (\mathrm{aux}_x \lor_s \neg p_0) \land (\mathrm{aux}_x \lor_s \alpha \lor_s \beta_2 \lor_s \neg\mathrm{in\_bit}) \land (\mathrm{aux}_x \lor_s \alpha \lor_s \beta_1 \lor_s \mathrm{in\_bit}) \land \mathrm{match}_\alpha$$
  $$\qquad\qquad \land \bigwedge_{j=1}^n \Big(\big((\mathrm{aux}_x \lor_s p_j) \land (p_\top \subseteq \mathrm{aux}_x)\big) \;\lor_s\; \big((\mathrm{aux}_x \lor_s \neg p_j) \land (p_\top \subseteq \mathrm{aux}_x)\big)\Big).$$

For each $(c_1, c_2) \in C^2 \setminus H$, set
$$\Psi_H^{(c_1, c_2)} \;:=\; \beta \;\lor_s\; \Big((p_\top \subseteq \beta_1) \land (p_\top \subseteq \beta_2) \land (\beta_1 \to \mathrm{col}_{c_1}) \land (\beta_2 \to \mathrm{col}_{c_2}) \land \Box^N \psi_H\Big).$$

For **vertical adjacency** ($x_1 = x_2$ and $y_2 = y_1 + 1$), $\psi_V$ and $\Psi_V^{(c_1, c_2)}$ ($(c_1, c_2) \in C^2 \setminus V$) are defined identically by swapping $p_0 \leftrightarrow \neg p_0$, replacing the constant $p_\bot$ by $p_\top$ in the second coordinate of $(p_\top, p_\top, \vec{q} \subseteq \alpha, \vec{p})$ and $(p_\top, p_\top, \vec{r} \subseteq \alpha, \vec{p})$, and replacing $\mathrm{aux}_x$ by $\mathrm{aux}_y$.

**Size bound:** $|\Phi_{\mathrm{struc}}| = O(N^3 + N|C|^2)$, each $\Psi_{\mathrm{miss}}^{(r)}$ has size $O(N)$, $\Psi_{\mathrm{bnd}}$ has size $O(n^2 \log n + |C|)$, each $\Psi_{\mathrm{dup}}^{(c_1, c_2)}, \Psi_H^{(c_1, c_2)}, \Psi_V^{(c_1, c_2)}$ has size $O(N^2)$, and there are $O(|C|^2)$ top-level disjuncts. Hence $|\Phi_{\mathcal{T}}| = O(N^3 + N^2 |C|^2) = \mathrm{poly}(|\mathcal{T}|)$, and $\Phi_{\mathcal{T}}$ is clearly polynomial-time computable from $\mathcal{T}$.

### 5.4. Soundness: $\Phi_{\mathcal{T}} \notin \mathrm{VAL}(\mathrm{MInc}_s) \implies \mathcal{T}$ Has a Valid $2^{2^n} \times 2^{2^n}$ Tiling

Suppose $\mathcal{K}, T \not\models_s \Phi_{\mathcal{T}}$. Partition $T = T_{\mathrm{bad}} \sqcup T_{\mathrm{good}}$ where $T_{\mathrm{good}} = \{w \in T \mid \mathcal{K}, w \models_{\mathrm{ML}} \Phi_{\mathrm{struc}}\}$. By flatness, $\mathcal{K}, T_{\mathrm{bad}} \models_s \Phi_{\mathrm{struc}}^\bot$, so $\mathcal{K}, T_{\mathrm{good}} \not\models_s \Phi_{\mathrm{struc}} \land \bigvee^{\lor_s}_r \Theta_r$. In particular, $T_{\mathrm{good}} \neq \emptyset$, and by placing all of $T_{\mathrm{good}}$ into any single disjunct $\Theta_r$ (and $\emptyset$ in all others), we obtain $\mathcal{K}, T_{\mathrm{good}} \not\models_s \Theta_r$ for **every** defect disjunct $\Theta_r$.

Let $U := R^{N+1}[T_{\mathrm{good}}]$. By $\Phi_{\mathrm{struc}}$, $U$ partitions into $U = T_\alpha \sqcup T_{\beta_1} \sqcup T_{\beta_2}$, where $T_\alpha$ contains at least one world $a_{\vec{p}}$ of address $\vec{p}$ for every $\vec{p} \in \{0, 1\}^N$ (and every $a \in T_\alpha$ has at least one depth-$N$ descendant, all sharing $a$'s address and $\alpha = 1$), and every $w \in T_{\beta_1} \cup T_{\beta_2}$ carries a unique tile color $\mathrm{col}(w) \in C$ and reaches depth-$N$ leaves covering all $\vec{p} \in \{0, 1\}^N$. Moreover, $U$ falsifies $\Psi_{\mathrm{miss}}^{(1)}, \Psi_{\mathrm{miss}}^{(2)}, \Psi_{\mathrm{bnd}}$, and all $\Psi_{\mathrm{dup}}^{(c_1, c_2)}, \Psi_H^{(c_1, c_2)}, \Psi_V^{(c_1, c_2)}$.

Because $\mathcal{K}$ is an arbitrary (not necessarily tree-like; possibly shared-node DAG or cyclic) countermodel, verifying strict $\Diamond_s^N$ requires constructing $N$ collision-free **single-valued** choice functions $f_1, \dots, f_N$ even when distinct $\beta_r$-worlds share intermediate descendants. We isolate this construction cleanly once:

**Uniform Backward-Reachability Choice Lemma.** *Fix $r \in \{1, 2\}$, any subset $A_\alpha \subseteq T_\alpha$, and any target leaf set $G \subseteq R^{2N+1}[T_{\mathrm{good}}] \cap V(\beta_r)$. Define the backward-reachability layers $G_N := G$ and, inductively for $k = N - 1, \dots, 0$, $G_k := \{u \in R^{N+1+k}[T_{\mathrm{good}}] \cap V(\beta_r) \mid R[u] \cap G_{k+1} \neq \emptyset\}$. Then $G_0 \cap T_{\beta_r}$ is precisely the set of $w \in T_{\beta_r}$ possessing at least one depth-$N$ descendant in $G$, and for any $B \subseteq G_0 \cap T_{\beta_r}$ there exist $N$ single-valued choice functions $f_1, \dots, f_N$ such that, setting $S_0 := A_\alpha \sqcup B$ and $S_{k+1} := f_{k+1}(S_k)$, we have $(u, f_{k+1}(u)) \in R$ for all $u \in S_k$, $S_N \cap V(\beta_r) \subseteq G$, and $S_N \cap V(\alpha)$ contains a leaf of address $\vec{p}(a)$ for every $a \in A_\alpha$.*

*Proof.* At each step $k \in \{0, \dots, N - 1\}$, let $A_k := R^{N+1+k}[T_{\mathrm{good}}] \cap V(\alpha)$. By $\Phi_{\mathrm{struc}}$ ($\mathrm{oneOf}(\alpha, \beta_1, \beta_2)$ and $\Box\alpha, \Box\beta_r$ at depths $N+1 \dots 2N+1$), $A_k$ and $G_k$ are **disjoint**; moreover every $u \in A_k$ has a successor in $A_{k+1}$ preserving its address $\vec{p}$, and every $u \in G_k$ has a successor in $G_{k+1}$. Define a single-valued function $f_{k+1} : A_k \sqcup G_k \to A_{k+1} \sqcup G_{k+1}$ by picking one successor $f_{k+1}(u) \in R[u] \cap A_{k+1}$ for each $u \in A_k$ and one successor $f_{k+1}(u) \in R[u] \cap G_{k+1}$ for each $u \in G_k$. (Even if $\mathcal{K}$ has shared intermediate nodes or cycles, $f_{k+1}$ is single-valued on $S_k \subseteq A_k \sqcup G_k$, and distinct steps $k \neq k'$ use independent functions $f_{k+1}, f_{k'+1}$.) By induction on $k = 0, \dots, N$, $S_k \subseteq A_k \sqcup G_k$ and every $a \in A_\alpha$ is mapped to an $\alpha$-leaf in $S_N$ with address $\vec{p}(a)$, while $S_N \cap V(\beta_r) \subseteq G_N = G$. $\square$

**Claim 1 (Automatic Uniqueness of $T_\alpha$).** *For every $\vec{p} \in \{0, 1\}^N$, $T_\alpha$ contains **exactly one** world $a_{\vec{p}}$ with address $\vec{p}$.*

*Proof.* Suppose some $\vec{p}^* \in \{0, 1\}^N$ had two distinct worlds $a, a' \in T_\alpha$. Set the uniform target leaf sets $G_M := \{\ell \in R^{2N+1}[T_{\mathrm{good}}] \cap V(\beta_1) \mid \ell \models \neg\mathrm{in\_bit} \land \vec{p}(\ell) = \vec{p}^*\}$ and $G_R := \{\ell \in R^{2N+1}[T_{\mathrm{good}}] \cap V(\beta_1) \mid \ell \models \mathrm{in\_bit} \land \vec{p}(\ell) = \vec{p}^*\}$. Partition $U = T_{\beta_2} \sqcup U_M \sqcup U_R$ by putting $A_\alpha^M := T_\alpha \setminus \{a'\}$ (containing $a$) and $B_M := \{w \in T_{\beta_1} \mid w \text{ reaches } G_M \text{ in } N \text{ steps}\}$ into $U_M$, and putting $A_\alpha^R := \{a'\}$ and $B_R := T_{\beta_1} \setminus B_M$ into $U_R$. Because $\Phi_{\mathrm{struc}}$ guarantees every $w \in T_{\beta_1}$ has a depth-$N$ leaf at address $\vec{p}^*$ (with either $\neg\mathrm{in\_bit}$ or $\mathrm{in\_bit}$), every $w \in B_R$ reaches $G_R$ in $N$ steps. Applying the Uniform Backward-Reachability Choice Lemma independently to $(A_\alpha^M, B_M, G_M)$ and $(A_\alpha^R, B_R, G_R)$ yields strict $\Diamond_s^N$-witnesses for both disjuncts: in $U_M$, every $\beta_1$-leaf in $S_N^M$ lies in $G_M$ (so $\neg\mathrm{in\_bit}$ holds and its address $\vec{p}^*$ matches $a$'s $\alpha$-leaf in $S_N^M$); in $U_R$, every $\beta_1$-leaf in $S_N^R$ lies in $G_R$ (so $\mathrm{in\_bit}$ holds and its address $\vec{p}^*$ matches $a'$'s $\alpha$-leaf in $S_N^R$). Thus $U \models_s \Psi_{\mathrm{miss}}^{(1)}$, contradiction! $\square$

**Claim 2 (Full Clean Coverage of All $M^2$ Cells).** *For every subset $S \subseteq \{0, 1\}^N$ and each $r \in \{1, 2\}$, there exists a **clean** witness world $w_S^{(r)} \in T_{\beta_r}$ such that: (i) for every $\vec{p} \in S$, every depth-$N$ leaf of $w_S^{(r)}$ at address $\vec{p}$ has $\mathrm{in\_bit} = 1$; and (ii) for every $\vec{p} \notin S$, every depth-$N$ leaf of $w_S^{(r)}$ at address $\vec{p}$ has $\mathrm{in\_bit} = 0$.*

*Proof.* For $r = 1$ (and identically for $r = 2$), for each $w \in T_{\beta_1}$ define $A(w) = \{\vec{p} \mid w \text{ has a depth-}N \text{ leaf } (\vec{p}, \mathrm{in\_bit} = 1)\}$ and $B(w) = \{\vec{p} \mid w \text{ has a depth-}N \text{ leaf } (\vec{p}, \mathrm{in\_bit} = 0)\}$. By $\Phi_{\mathrm{struc}}$, $A(w) \cup B(w) = \{0, 1\}^N$. Given $S \subseteq \{0, 1\}^N$, set $A_\alpha^M = \{a_{\vec{p}} \mid \vec{p} \in S\}$, $A_\alpha^R = \{a_{\vec{p}} \mid \vec{p} \notin S\}$, and the uniform target leaf sets $G_M := \{\ell \in R^{2N+1}[T_{\mathrm{good}}] \cap V(\beta_1) \mid \ell \models \neg\mathrm{in\_bit} \land \vec{p}(\ell) \in S\}$ and $G_R := \{\ell \in R^{2N+1}[T_{\mathrm{good}}] \cap V(\beta_1) \mid \ell \models \mathrm{in\_bit} \land \vec{p}(\ell) \in \bar{S}\}$. Notice that $w \in T_{\beta_1}$ reaches $G_M$ in $N$ steps iff $B(w) \cap S \neq \emptyset$, and reaches $G_R$ in $N$ steps iff $A(w) \cap \bar{S} \neq \emptyset$. If every $w \in T_{\beta_1}$ satisfied $B(w) \cap S \neq \emptyset$ or $A(w) \cap \bar{S} \neq \emptyset$, we could partition $T_{\beta_1} = B_M \sqcup B_R$ with $B_M$ reaching $G_M$ and $B_R$ reaching $G_R$, and the Uniform Backward-Reachability Choice Lemma applied to $(A_\alpha^M, B_M, G_M)$ and $(A_\alpha^R, B_R, G_R)$ would yield $U \models_s \Psi_{\mathrm{miss}}^{(1)}$, contradicting $U \not\models_s \Psi_{\mathrm{miss}}^{(1)}$. Hence there exists $w_S^{(1)} \in T_{\beta_1}$ with $B(w_S^{(1)}) \cap S = \emptyset$ and $A(w_S^{(1)}) \cap \bar{S} = \emptyset$. Thus $B(w_S^{(1)}) \subseteq \bar{S}$ and $A(w_S^{(1)}) \subseteq S$; since $A(w_S^{(1)}) \cup B(w_S^{(1)}) = \{0, 1\}^N = S \sqcup \bar{S}$, we obtain $A(w_S^{(1)}) = S$, $B(w_S^{(1)}) = \bar{S}$, and $A(w_S^{(1)}) \cap B(w_S^{(1)}) = \emptyset$. $\square$

For each grid cell $(x, y) \in \{0, \dots, M - 1\}^2$, let $S_{x, y} \subseteq \{0, 1\}^N$ be its binary encoding, pick one clean witness $w_{x, y}^{(1)} \in T_{\beta_1}$ and one clean witness $w_{x, y}^{(2)} \in T_{\beta_2}$ from Claim 2, and define
$$\tau(x, y) \;:=\; \mathrm{col}(w_{x, y}^{(1)}) \;\in\; C.$$
We verify that $\tau$ is a valid $M \times M$ tiling of $\mathcal{T}$:
1. *(Agreement with $T_{\beta_2}$)* Suppose $\mathrm{col}(w_{x, y}^{(2)}) = c_2 \neq c_1 = \tau(x, y)$. Partition $U = U_L \sqcup U_R$ with $U_R = T_\alpha \cup \{w_{x, y}^{(1)}, w_{x, y}^{(2)}\}$ and $U_L = U \setminus U_R \subseteq T_{\beta_1} \cup T_{\beta_2}$. Since both witnesses are clean for the same $S_{x, y}$, partitioning $Z = R^N[U_R]$ into $Z_0 = \{v \in Z \mid \vec{p}(v) \notin S_{x,y}\}$ and $Z_1 = \{v \in Z \mid \vec{p}(v) \in S_{x,y}\}$ satisfies $\psi_{\mathrm{eq}}$ (even if $a_{\vec{p}}$ or $w_{x,y}^{(r)}$ has multiple duplicate clean leaves at $\vec{p}$), giving $U \models_s \Psi_{\mathrm{dup}}^{(c_1, c_2)}$, contradiction! Thus $\mathrm{col}(w_{x, y}^{(2)}) = \tau(x, y)$ for all $(x, y)$.
2. *(Boundary conditions)* Suppose $\tau$ violates row $0$ or the final cell $(M - 1, M - 1)$ at some $(x, y)$. Because $w_{x, y}^{(1)}$ is clean for $S_{x, y}$, we have $w_{x, y}^{(1)} \models_{\mathrm{ML}} \theta_{\mathrm{bad\_bnd}}$. Setting $U_R = T_\alpha \cup \{w_{x, y}^{(1)}\}$ and $U_L = U \setminus U_R \subseteq T_{\beta_1} \cup T_{\beta_2}$ yields $U \models_s \Psi_{\mathrm{bnd}}$, contradiction!
3. *(Horizontal compatibility)* Suppose $c_1 = \tau(x, y)$ and $c_2 = \tau(x + 1, y)$ satisfy $(c_1, c_2) \notin H$ for some $0 \le x < M - 1$ and $0 \le y < M$. Set $U_R = T_\alpha \cup \{w_{x, y}^{(1)}, w_{x+1, y}^{(2)}\}$ and $U_L = U \setminus U_R \subseteq T_{\beta_1} \cup T_{\beta_2}$, and consider $Z = R^N[U_R]$. Since $w_{x, y}^{(1)}$ and $w_{x+1, y}^{(2)}$ are clean with the same $y$ and $x_2 = x_1 + 1$:
   - Let $s^* = \min\{i \in \{0, \dots, 2^n - 1\} \mid \mathrm{bit}_i(x) = 0\}$, $P = \{0, \dots, s^* - 1\}$, $S = \{s^*\}$, $E = \{s^* + 1, \dots, 2^n - 1\}$.
   - $\psi_{y\text{-eq}}$ holds by sending $Z|_{p_0 = 0}$ to $\neg p_0$ and splitting $Z|_{p_0 = 1}$ by $\mathrm{bit}_i(y) \in \{0, 1\}$ into $\mathrm{eq}_0 \sqcup \mathrm{eq}_1$.
   - $\psi_{x\text{-inc}, 1}$ holds by sending $Z|_{p_0 = 1}$ to $p_0$, sending $Z|_{p_0 = 0, i \in P}$ to $\mathrm{p\_side}$ and $Z|_{p_0 = 0, i = s^*}$ to $\mathrm{s\_side}$ (inside $\psi_{PS}^x$: $(p_\top, p_\bot \subseteq \beta_1, \mathrm{in\_bit})$ is witnessed by $w_{x, y}^{(1)}$'s leaf at $(0, s^*)$, and $(p_\top, p_\bot, \vec{q} \subseteq \alpha, \vec{p})$ holds because $i \in P \implies i + 1 \in P \cup \{s^*\}$), and sending $Z|_{p_0 = 0, i \in E}$ to $\psi_E^x$ (split by $\mathrm{bit}_i(x) = \mathrm{bit}_i(x+1)$ into $\mathrm{eq}_0 \sqcup \mathrm{eq}_1$, with $0 \notin E$ and $i \in E, i < 2^n - 1 \implies i + 1 \in E$).
   - $\psi_{x\text{-inc}, 2}$ holds by sending all of $Z|_{p_0 = 1} \setminus Z|_{\mathrm{aux}_x}$ to $(p_0 \land \neg\mathrm{aux}_x)$, sending $Z|_{p_0 = 0, i \neq s^*}$ to $\neg p_0 \land (\mathrm{p\_side} \lor_s \mathrm{eq}_0 \lor_s \mathrm{eq}_1)$, and sending $Z|_{\mathrm{aux}_x} \cup Z|_{p_0 = 0, i = s^*}$ to $\mathrm{s\_core}_x$. Note that $Z|_{\mathrm{aux}_x}$ (all depth-$N$ leaves of $a_{(1, 0^n)}$) is non-empty by $\Phi_{\mathrm{struc}}$, self-matches $\mathrm{match}_\alpha$ (having $\alpha = 1$), and every non-$\mathrm{aux}_x$ world in $\mathrm{s\_core}_x$ shares the exact single index $s^*$, so for each $j \in \{1, \dots, n\}$, placing the entire $\mathrm{s\_core}_x$ team into the disjunct matching $\mathrm{bit}_{j-1}(s^*)$ and $\emptyset$ into the other satisfies $\mathrm{s\_core}_x$!
   Hence $U \models_s \Psi_H^{(c_1, c_2)}$, contradiction!
4. *(Vertical compatibility)* Identical to (3) using $\Psi_V^{(c_1, c_2)}$ and $\mathrm{aux}_y$.

Therefore $\tau$ is a valid $M \times M$ tiling of $\mathcal{T}$.

### 5.5. Completeness: Valid $2^{2^n} \times 2^{2^n}$ Tiling $\tau \implies \Phi_{\mathcal{T}} \notin \mathrm{VAL}(\mathrm{MInc}_s)$

Given a valid $M \times M$ tiling $\tau$, construct the intended finite Kripke model $\mathcal{K}_\tau = (W_\tau, R_\tau, V_\tau)$ of depth $2N + 1$ with singleton initial team $T = \{r\}$:
- *Depth $0$:* Root world $r$.
- *Depths $1 \to N + 1$:*
  - An $\alpha$-branch: a complete binary tree of height $N$ branching on $p_0, \dots, p_n$, yielding **exactly $2^N$ worlds** $T_\alpha = \{a_{\vec{p}} \mid \vec{p} \in \{0, 1\}^N\}$ at depth $N + 1$.
  - A $\beta_1$-branch and a $\beta_2$-branch: chains of length $N$ fanning out at depth $N + 1$ to $T_{\beta_1} = \{w_{x, y}^{(1)} \mid 0 \le x, y < M\}$ and $T_{\beta_2} = \{w_{x, y}^{(2)} \mid 0 \le x, y < M\}$, where both $w_{x, y}^{(1)}$ and $w_{x, y}^{(2)}$ satisfy $\mathrm{col}_{\tau(x, y)}$ (and no other $\mathrm{col}_c$).
- *Depths $N + 1 \to 2N + 1$:*
  - Below each $a_{\vec{p}} \in T_\alpha$: a single $N$-step chain down to **exactly one** leaf $s_2(\vec{p})$ at depth $2N + 1$ with $\alpha = 1$ and address $\vec{p}$. (In particular, $\mathrm{aux}_x$ holds on **the unique leaf** $s_2((1, 0^n))$ and $\mathrm{aux}_y$ holds on **the unique leaf** $s_2((0, 0^n))$.)
  - Below each $w_{x, y}^{(r)} \in T_{\beta_r}$ ($r \in \{1, 2\}$): a complete binary tree of height $N$ branching on $p_0, \dots, p_n$, with **exactly one** leaf $\ell_{x, y}^{(r)}(\vec{p})$ per $\vec{p} \in \{0, 1\}^N$, having $\mathrm{in\_bit} = 1 \iff \vec{p} \in S_{x, y}$.
- At depths $1 \dots 2N + 1$, assign $p_\top, p_\bot, \beta, \mathrm{is\_zero}, \mathrm{is\_max}, \mathrm{aux}_x, \mathrm{aux}_y, \vec{q}, \vec{r}$ by their exact definitions in $\Phi_{\mathrm{struc}}$.

By construction, $\mathcal{K}_\tau, r \models_{\mathrm{ML}} \Phi_{\mathrm{struc}}$, so $r$ cannot enter $\Phi_{\mathrm{struc}}^\bot$. Because $\{r\}$ is a singleton, $\mathcal{K}_\tau, \{r\} \models_s \Phi_{\mathcal{T}}$ holds iff $U_\tau = R_\tau^{N+1}[\{r\}] = T_\alpha \sqcup T_{\beta_1} \sqcup T_{\beta_2}$ satisfies at least one defect formula $\Psi_\star$. We verify that $U_\tau$ falsifies every single one:
1. *$\Psi_{\mathrm{miss}}^{(1)}$ (and symmetrically $\Psi_{\mathrm{miss}}^{(2)}$):* Suppose $U_\tau = U_L \sqcup U_M \sqcup U_R$ witnesses $\Psi_{\mathrm{miss}}^{(1)}$. Since $\beta_2$ is false on $T_\alpha \cup T_{\beta_1}$, all of $T_\alpha$ is partitioned into $U_M^\alpha \sqcup U_R^\alpha$. Let $S = \{\vec{p} \mid a_{\vec{p}} \in U_M^\alpha\}$; since $|T_\alpha| = 2^N$, $U_R^\alpha = \{a_{\vec{p}} \mid \vec{p} \notin S\}$. Let $(x, y)$ be the cell encoded by $S$. The world $w_{x, y}^{(1)} \in T_{\beta_1}$ must enter either $U_M$ or $U_R$:
   - If $w_{x, y}^{(1)} \in U_M$, any leaf it selects under $\Diamond_s^N$ must satisfy $\neg\mathrm{in\_bit}$ (so its address $\vec{p} \notin S$) and match some $\alpha$-leaf in $U_M$ (forcing $\vec{p} \in S$, since $\beta_2$-leaves have $\alpha = 0$), impossible!
   - If $w_{x, y}^{(1)} \in U_R$, any leaf it selects must satisfy $\mathrm{in\_bit}$ (so $\vec{p} \in S$) and match some $\alpha$-leaf in $U_R$ (forcing $\vec{p} \notin S$), impossible!
2. *$\Psi_{\mathrm{bnd}}$:* In any split $U_\tau = U_L \sqcup U_R$ with $U_L \models_s \beta$, all of $T_\alpha$ enters $U_R$ (so $U_R \neq \emptyset$). Then $p_\top \subseteq \beta_1$ forces some $w_{x, y}^{(1)} \in U_R \cap T_{\beta_1}$, which must satisfy $\theta_{\mathrm{bad\_bnd}}$, contradicting validity of $\tau$ on row $0$ and $(M - 1, M - 1)$.
3. *$\Psi_{\mathrm{dup}}^{(c_1, c_2)}$ ($c_1 \neq c_2$):* Suppose $U_\tau = U_L \sqcup U_R$ witnesses $\Psi_{\mathrm{dup}}^{(c_1, c_2)}$. Then $T_\alpha \subseteq U_R$, and $(p_\top \subseteq \beta_1) \land (p_\top \subseteq \beta_2)$ forces $W_1 = U_R \cap T_{\beta_1} \neq \emptyset$ (all color $c_1$) and $W_2 = U_R \cap T_{\beta_2} \neq \emptyset$ (all color $c_2$). Pick any $w_{x_1, y_1}^{(1)} \in W_1$ and $w_{x_2, y_2}^{(2)} \in W_2$. In $Z = R_\tau^N[U_R] = Z_0 \sqcup Z_1$ witnessing $\psi_{\mathrm{eq}}$, for each $\vec{p} \in \{0, 1\}^N$ there is a **unique** $\alpha$-leaf $s_2(\vec{p}) \in Z$; whichever of $Z_0$ or $Z_1$ receives $s_2(\vec{p})$ must receive both $\ell_{x_1, y_1}^{(1)}(\vec{p})$ and $\ell_{x_2, y_2}^{(2)}(\vec{p})$ (by $\mathrm{match}_\alpha$), forcing $\mathrm{in\_bit}$ to agree at every $\vec{p}$. Hence $(x_1, y_1) = (x_2, y_2)$, so $c_1 = \tau(x_1, y_1) = c_2$, contradicting $c_1 \neq c_2$.
4. *$\Psi_H^{(c_1, c_2)}$ ($(c_1, c_2) \notin H$) and symmetrically $\Psi_V^{(c_1, c_2)}$ ($(c_1, c_2) \notin V$):* Suppose $U_\tau = U_L \sqcup U_R$ witnesses $\Psi_H^{(c_1, c_2)}$. Again $T_\alpha \subseteq U_R$, $W_1 = U_R \cap T_{\beta_1} \neq \emptyset$ (all color $c_1$), and $W_2 = U_R \cap T_{\beta_2} \neq \emptyset$ (all color $c_2$), with $Z = R_\tau^N[U_R] \models_s \psi_H$. Pick any $w_{x_1, y_1}^{(1)} \in W_1$ and $w_{x_2, y_2}^{(2)} \in W_2$.
   - From $\psi_{y\text{-eq}}$: all $p_0 = 1$ worlds enter $\mathrm{eq}_0 \lor_s \mathrm{eq}_1$. Since $s_2((1, i))$ is unique for each $i$, every $w \in W_1$ and $w' \in W_2$ have the exact same $y$-bit at every $i$, so $y_1 = y_2$.
   - From $\psi_{x\text{-inc}, 1}$: all $p_0 = 0$ worlds are partitioned into $\mathrm{p\_side} \sqcup \mathrm{s\_side} \sqcup \mathrm{eq}_0 \sqcup \mathrm{eq}_1$. Let $P, S, E_0, E_1 \subseteq \{0, \dots, 2^n - 1\}$ be the sets of indices $i$ whose **unique** $\alpha$-leaf $s_2((0, i))$ enters $\mathrm{p\_side}, \mathrm{s\_side}, \mathrm{eq}_0, \mathrm{eq}_1$, respectively, and let $E = E_0 \sqcup E_1$. By $\mathrm{match}_\alpha$ inside each of the four buckets, for every $i$, all $\beta_1$-leaves and $\beta_2$-leaves at $(0, i)$ MUST enter the exact same bucket as $s_2((0, i))$. Therefore:
     - $i \in P \implies \mathrm{bit}_i(x_1) = 1, \mathrm{bit}_i(x_2) = 0, i < 2^n - 1$;
     - $i \in S \implies \mathrm{bit}_i(x_1) = 0, \mathrm{bit}_i(x_2) = 1$;
     - $i \in E \implies \mathrm{bit}_i(x_1) = \mathrm{bit}_i(x_2)$ and $i \neq 0$ (by $\neg\mathrm{is\_zero}$).
     Furthermore, $(p_\top, p_\bot \subseteq \beta_1, \mathrm{in\_bit})$ inside $\psi_{PS}^x$ forces some $\beta_1$-leaf in $P \cup S$ with $\mathrm{in\_bit} = 0$, which can only lie in $S$, so $S \neq \emptyset$. For every $i \in P$, the leaf $\ell_{x_1, y_1}^{(1)}((0, i))$ has $\beta_1 = 1$, $\mathrm{in\_bit} = 1$, $\neg\mathrm{is\_max}$, hence $\vec{q} = i + 1$; then $(p_\top, p_\bot, \vec{q} \subseteq \alpha, \vec{p})$ inside $\psi_{PS}^x$ forces $s_2((0, i + 1)) \in \psi_{PS}^x$, i.e., $i + 1 \in P \cup S$. Similarly, $(p_\top, p_\bot, \vec{r} \subseteq \alpha, \vec{p})$ inside $\psi_E^x$ forces $i + 1 \in E$ for all $i \in E$ with $i < 2^n - 1$.
   - From $\psi_{x\text{-inc}, 2}$: the unique leaf $s_2((1, 0^n))$ (the sole world satisfying $\mathrm{aux}_x$) cannot enter $(p_0 \land \neg\mathrm{aux}_x)$ or $\neg p_0 \land (\dots)$, so it **must** enter $\mathrm{s\_core}_x$; conversely, all other $p_0 = 1$ worlds cannot enter $\neg p_0 \land (\dots)$ or $\mathrm{s\_core}_x$ (failing $\mathrm{aux}_x \lor \neg p_0$). Every $i \in S$ has $\beta_1$-leaf $(\mathrm{in\_bit} = 0)$ and $\beta_2$-leaf $(\mathrm{in\_bit} = 1)$, which cannot enter the same bucket of $\mathrm{p\_side} \sqcup \mathrm{eq}_0 \sqcup \mathrm{eq}_1$; because $s_2((0, i))$ is unique and $\mathrm{match}_\alpha$ holds in all four buckets, $s_2((0, i))$ and its $\beta_1, \beta_2$ leaves MUST enter $\mathrm{s\_core}_x$ for **every** $i \in S$! Now for each bit $j \in \{1, \dots, n\}$, in the disjoint split $\big((\mathrm{aux}_x \lor_s p_j) \land (p_\top \subseteq \mathrm{aux}_x)\big) \lor_s \big((\mathrm{aux}_x \lor_s \neg p_j) \land (p_\top \subseteq \mathrm{aux}_x)\big)$ of $\mathrm{s\_core}_x$, the **unique** $\mathrm{aux}_x$-world $s_2((1, 0^n))$ enters exactly one side, forcing the other side to be **empty** (by $p_\top \subseteq \mathrm{aux}_x$)! Thus every $i \in S$ shares the same bit $\mathrm{bit}_{j-1}(i)$ for every $j \in \{1, \dots, n\}$, proving $|S| \le 1$.
   - By the bitwise increment characterization (conditions (1)–(4)), $x_2 = x_1 + 1$! Combined with $y_1 = y_2$, $(c_1, c_2) = (\tau(x_1, y_1), \tau(x_1 + 1, y_1)) \in H$, contradicting $(c_1, c_2) \notin H$!

Hence $\mathcal{K}_\tau, \{r\} \not\models_s \Phi_{\mathcal{T}}$, so $\Phi_{\mathcal{T}} \notin \mathrm{VAL}(\mathrm{MInc}_s)$. Together with Section 5.4, Proposition 5.1, Theorem 2, and Proposition 2.1, this completes the proof of Theorem 3. $\square$

---

## 6. Computational Verification Summary

The self-contained zero-float Python verification script [verify.py](verify.py) runs five exhaustive exact-arithmetic test suites:
1. **Suite 1 (Lax Labeling Algorithm & Stage-Indexed Witness-Child Pruning):** Cross-checks the polynomial-time labeling algorithm against a literal brute-force lax semantics evaluator on 40 random models/formulas, and verifies the exact stage-by-stage invariant $f'_i(\psi) \subseteq f_i(\psi) \cap W'$ and size bound $|W'| \le \sum_{t=0}^d m_\Box^t$ across 60 high-branching tree countermodels.
2. **Suite 2 (Strict vs Lax Separation & P-Morphism Reflection):** Verifies $\Theta \in \mathrm{VAL}(\mathrm{MInc}) \setminus \mathrm{VAL}(\mathrm{MInc}_s)$ (exhaustively over all $2^8 = 256$ successor valuation subsets for lax validity), reproduces the strict tree-unraveling failure of Example 20, and verifies the Layered Canonical Reflection Lemma across 60 random cyclic/DAG Kripke models.
3. **Suite 3 (Strict Small-Core & Absorption + Deterministic Bipartite-Matching Verifier):** Cross-checks Lemma 4.5's deterministic Core+Absorption verifier (with exact bipartite matching for $\Diamond_s$) against a literal brute-force strict semantics evaluator on 120 random $(\mathcal{K}, T, \varphi)$ instances (including empty teams and dead ends), verifies the Sandwich Property over all 354 intermediate teams, and verifies the team-minimal and edge-minimal absorption-set isolation identities $\mathrm{Abs}(\mathcal{W}^{(w)}) \cap T = T \setminus \{w\}$ and $\mathcal{I}(u, e) \cap R[u] = R[u] \setminus \{v\}$.
4. **Suite 4 (Strict $2^{2^N}$ Forcing & Pure-Propositional Binary Increment $\psi_{\mathrm{inc}}$):** Verifies $\Psi_{\mathrm{miss}}^{(1)}$ for $N = 2$ (full 16 cells falsifies, all 16 single omissions satisfy, all 4 duplicate-$a_{\vec{p}}$ perturbations satisfy, and all 16 dirty-world perturbations still detect omissions); verifies $\psi_{\mathrm{inc}}$ on all $16 \times 16 = 256$ pairs $(x_1, x_2)$ for $n = 2$ (accepting **only** the 15 pairs $(x, x + 1)$); and verifies multi-world $W_1 / W_2$ resistance across all $15 \times 15 = 225$ non-empty subset pairs for $n = 1$.
5. **Suite 5 (End-to-End `2EXP-TILING` Reduction, Shared-DAG Strict $\Diamond_s^2$, & Multi-Bit `has1(k)` Boundary Check):** Verifies combined $\psi_H, \psi_V, \psi_{\mathrm{eq}}$ across all $16 \times 16 = 256$ cell pairs (12/12 horizontal, 12/12 vertical, 16/16 equal), verifies soundness under duplicate $s_2(\vec{p})$ leaves, constructs the full 6-layer Kripke countermodel $\mathcal{K}_\tau$ ($|W| = 244$) for a concrete valid $4 \times 4$ tiling (with forbidden same-tile horizontal and vertical pairs), confirms $\mathcal{K}_\tau, \{r\} \not\models_s \Phi_{\mathcal{T}}$, confirms that all 9 injected tiling defect mutations force satisfaction of $\Phi_{\mathcal{T}}$, tests the Uniform Backward-Reachability Choice Lemma directly via literal strict `eval_strict_literal` on an explicit shared-intermediate-node DAG for $\Diamond_s^2$, and verifies the verbatim §5.3(D) `has1(k)` / `is_x(k)` / `not_x(k)` formulas across $n \in \{1, 2, 3\}$.

---

## 7. References

1. Lauri Hella, Antti Kuusisto, Arne Meier, and Jonni Virtema, *Model Checking and Validity in Propositional and Modal Inclusion Logics*, *Journal of Logic and Computation* **29**(5):605–630, 2019, `doi:10.1093/logcom/exz008` (conference version: *MFCS 2017*, LIPIcs vol. 83, pp. 32:1–32:14, `doi:10.4230/LIPIcs.MFCS.2017.32`; preprint `arXiv:1609.06951v2`).
2. Miika Hannula, *Validity and Entailment in Modal and Propositional Dependence Logics*, *Logical Methods in Computer Science* **15**(2:4), 2019, `doi:10.23638/LMCS-15(2:4)2019` (`arXiv:1608.04301v5`).
3. Martin Lück, *Canonical Models and the Complexity of Modal Team Logic*, *Logical Methods in Computer Science* **15**(2:2), 2019, `doi:10.23638/LMCS-15(2:2)2019` (`arXiv:1709.05253v5`), and *Team Logic: Axioms, Expressiveness, Complexity*, PhD thesis, Leibniz Universität Hannover, 2020, `doi:10.15488/9376`.
4. Aleksi Anttila, Matilda Häggblom, and Fan Yang, *Axiomatizing Modal Inclusion Logic and Its Variants*, *Archive for Mathematical Logic* **64**(5–6):755–793, 2025, `doi:10.1007/s00153-024-00957-y` (`arXiv:2312.02285v3`).
