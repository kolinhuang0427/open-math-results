# Exact Complexity of Validity and Entailment for Modal Independence Logic (`MLInd` and `EMLInd`)

**Target:** Open question in Miika Hannula, *"Validity and Entailment in Modal and Propositional Dependence Logics"*, `arXiv:1608.04301v5` / *Logical Methods in Computer Science* **15**(2:4), 2019 (`doi:10.23638/LMCS-15(2:4)2019`; extracted `tools/.arxiv_cache/eprint/1608.04301v5/entailmentLMCS3.tex`, Table `newresults` L1357, Corollary `\ref{sdkf}`, and Conclusion L1369):
> However, we leave determining the exact complexities of validity/entailment of $\mathrm{MLInd}$ and $\mathrm{MLInc}$ as an open problem.

*(Note: $\mathrm{MLInc}$ and $\mathrm{EMLInc}$ entailment were settled as $\mathsf{coNEXPTIME}$-complete in the companion target `hannula-1608.04301-entail-mlinc`; $\mathrm{VAL}(\mathrm{MInc})$ and $\mathrm{VAL}(\mathrm{MInc}_s)$ were settled in `hella-1609.06951-val-minc`. This document settles the remaining open row of Hannula 2019 Table 1: **validity and entailment for lax $\mathrm{MLInd}$ and $\mathrm{EMLInd}$**.)*

**Main Theorem.** Under standard (lax) team semantics, the validity and entailment problems for modal independence logic $\mathrm{MLInd}$ and extended modal independence logic $\mathrm{EMLInd}$ are all **$\mathsf{co\text{-}2NEXPTIME}$-complete** (under polynomial-time many-one reductions; $\mathrm{VAL}(\mathrm{MLInd}) \leq_{\mathrm{m}}^{\mathrm{log}} \mathrm{ENTAIL}(\mathrm{MLInd})$).

In contrast to $\mathrm{QPLInd}$ (whose validity and entailment are $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-complete [Hannula 2019, Theorem `\ref{sdfsdf}`]) and lax $\mathrm{MLInc}$ (whose validity and entailment are $\mathsf{coNEXPTIME}$-complete), adding modal operators to lax independence logic raises validity and entailment by a full exponential to $\mathsf{co\text{-}2NEXPTIME}$-complete — matching the strict modal inclusion jump — because lax $\mathrm{MLInd}$ can simultaneously force all $2^{2^N}$ subsets of $\{0,1\}^N$ via $\Diamond^{n+N+1}(\beta_r \land \mathrm{dep}(\vec{p}, v_1) \land (\mathrm{in\_bit} \oplus v_1))$ while simulating unary inclusion atoms via Galliani's translation under $\Box^3$ and verifying binary increment via $\Diamond^n((\vec{s} \perp_{p_\top} \vec{s}) \land \Box^N \psi_H)$.

---

## 1. Preliminaries and Notation

Following Hannula (`arXiv:1608.04301v5`, Section 2, `entailmentLMCS3.tex` L394–469):

- Fix a finite set of proposition variables $\Phi$. Formulas of **modal independence logic** $\mathrm{MLInd}(\Phi)$ are built in negation normal form by
  $$\varphi ::= p \mid \neg p \mid \vec{p} \perp_{\vec{r}} \vec{q} \mid (\varphi \land \varphi) \mid (\varphi \lor \varphi) \mid \Diamond \varphi \mid \Box \varphi,$$
  where $p \in \Phi$ and $\vec{r}, \vec{p}, \vec{q}$ are (possibly empty) finite tuples of variables from $\Phi$ (Hannula writes $\vec{p} \mathbin{\bot}_{\vec{r}} \vec{q}$ as $\vec{r} : \vec{p} \perp \vec{q}$ via `\indep{\tuple r}{\tuple p}{\tuple q}`). In **extended modal independence logic** $\mathrm{EMLInd}(\Phi)$, the entries of $\vec{r}, \vec{p}, \vec{q}$ may be arbitrary classical modal logic ($\mathrm{ML}$) formulas.
- A **Kripke $\Phi$-model** is $\mathcal{M} = (W, R, \pi)$ with $W \neq \emptyset$, $R \subseteq W \times W$, and $\pi : \Phi \to \mathcal{P}(W)$. A **team** is any subset $T \subseteq W$. Write $R[w] := \{v \in W \mid (w, v) \in R\}$, $R[T] := \bigcup_{w \in T} R[w]$, and $R\langle T \rangle := \{T' \subseteq R[T] \mid \forall w \in T\,\exists v \in T'\,((w, v) \in R)\}$ (equivalently $T [R] T'$).
- For a classical $\mathrm{ML}$ formula $\theta$ and $w \in W$, write $w_{\mathcal{M}}(\theta) = 1$ iff $\mathcal{M}, w \models_{\mathrm{ML}} \theta$ (and $0$ otherwise); extend coordinatewise to tuples $\vec{\theta}$ (with $w_{\mathcal{M}}(\emptyset) = ()$).
- **Lax team semantics** ($\mathcal{M}, T \models \varphi$):
  - $\mathcal{M}, T \models p \iff T \subseteq \pi(p)$; $\quad \mathcal{M}, T \models \neg p \iff T \cap \pi(p) = \emptyset$;
  - $\mathcal{M}, T \models \vec{p} \perp_{\vec{r}} \vec{q} \iff \forall w, w' \in T\;\big(w_{\mathcal{M}}(\vec{r}) = w'_{\mathcal{M}}(\vec{r}) \implies \exists w'' \in T\,(w''_{\mathcal{M}}(\vec{r}\vec{p}) = w_{\mathcal{M}}(\vec{r}\vec{p}) \land w''_{\mathcal{M}}(\vec{q}) = w'_{\mathcal{M}}(\vec{q}))\big)$;
  - $\mathcal{M}, T \models \varphi_1 \land \varphi_2 \iff \mathcal{M}, T \models \varphi_1$ and $\mathcal{M}, T \models \varphi_2$;
  - $\mathcal{M}, T \models \varphi_1 \lor \varphi_2 \iff \exists T_1, T_2 \subseteq T\,(T = T_1 \cup T_2,\; \mathcal{M}, T_1 \models \varphi_1,\; \mathcal{M}, T_2 \models \varphi_2)$;
  - $\mathcal{M}, T \models \Diamond \varphi_1 \iff \exists S \in R\langle T \rangle\,(\mathcal{M}, S \models \varphi_1)$;
  - $\mathcal{M}, T \models \Box \varphi_1 \iff \mathcal{M}, R[T] \models \varphi_1$.
- **Shorthand:** $\mathrm{dep}(\vec{p}, q) := (q \perp_{\vec{p}} q)$ expresses that $q$ is functionally determined by $\vec{p}$; $\mathrm{const}(\vec{s}) := (\vec{s} \perp_{p_\top} \vec{s})$ (on models where $p_\top = 1$ everywhere) expresses that all worlds in the team share the same truth assignment to $\vec{s}$.
- **Decision problems:**
  - $\mathrm{VAL}(\mathrm{MLInd})$: decide whether $\mathcal{M}, T \models \psi$ for every Kripke model $\mathcal{M}$ and team $T \subseteq W$.
  - $\mathrm{ENTAIL}(\mathrm{MLInd})$: given a finite set $\Sigma \cup \{\psi\}$, decide whether for every $\mathcal{M}$ and $T \subseteq W$, $\mathcal{M}, T \models \Sigma \implies \mathcal{M}, T \models \psi$.
  - Since $\mathcal{M}, \emptyset \models \chi$ for every $\chi \in \mathrm{EMLInd}$, restricting to nonempty teams defines the identical problems.
- **Size and depth:** Write $\mathrm{subOcc}(\chi)$ for the set of all subformula occurrences in $\chi$, $\mathrm{md}(\chi)$ for modal depth, $m_\Diamond(\chi)$ (resp. $m_\Box(\chi)$) for the number of $\Diamond$- (resp. $\Box$-) occurrences in $\chi$, and $|\chi|$ for the AST node count (counting each variable entry inside an independence atom as a node, so for any independence atom $\iota = (\vec{p} \perp_{\vec{r}} \vec{q})$ the number $\ell_\iota$ of distinct variables occurring in $\vec{r}, \vec{p}, \vec{q}$ satisfies $\ell_\iota \le |\iota|$). Note that for every classical $\theta \in \mathrm{ML}$, flatness holds: $\mathcal{M}, T \models \theta \iff \forall w \in T\,(\mathcal{M}, w \models_{\mathrm{ML}} \theta)$.
- **Witness trees:** Whenever $\mathcal{M}, T \models \chi$, there exists a witness family $(S_\alpha)_{\alpha \in \mathrm{subOcc}(\chi)}$ of teams $S_\alpha \subseteq W$ with $S_\chi = T$, $S_{\alpha_1} = S_{\alpha_2} = S_{\alpha_1 \land \alpha_2}$, $S_{\alpha_1 \lor \alpha_2} = S_{\alpha_1} \cup S_{\alpha_2}$, $S_{\Box \alpha_1}$ satisfying $S_{\alpha_1} = R[S_{\Box \alpha_1}]$, $S_{\Diamond \alpha_1}$ satisfying $S_{\alpha_1} \in R\langle S_{\Diamond \alpha_1} \rangle$, and $\mathcal{M}, S_\alpha \models \alpha$ for every literal or independence atom $\alpha$.

---

## 2. Upper Bound: `VAL(MLInd)` and `ENTAIL(MLInd)` are in $\mathsf{co\text{-}2NEXPTIME}$

### Lemma 1 (Finite Layered DAG Countermodel Reduction)

Let $\varphi, \psi \in \mathrm{MLInd}(\Phi)$ with $d := \max(\mathrm{md}(\varphi), \mathrm{md}(\psi))$. If $\varphi \not\models \psi$, then there exists a finite layered DAG Kripke $\Phi$-model $\mathcal{K} = (W, R, \pi)$ with $W = \bigsqcup_{t=0}^d L_t$, $T \subseteq L_0$, $R \subseteq \bigcup_{t=0}^{d-1} (L_t \times L_{t+1})$, every world in $W$ reachable from $T$, such that $\mathcal{K}, T \models \varphi$ and $\mathcal{K}, T \not\models \psi$.

*Proof.* Recall standard $k$-bisimulation $\sim_k$: $w \sim_0 w'$ iff $\forall p \in \Phi\,(w \in \pi(p) \iff w' \in \pi'(p))$, and for $k \ge 1$, $w \sim_k w'$ iff $w \sim_0 w'$, $\forall v \in R[w]\,\exists v' \in R'[w']\,(v \sim_{k-1} v')$, and $\forall v' \in R'[w']\,\exists v \in R[w]\,(v \sim_{k-1} v')$. For teams, $S \sim_k S'$ iff $\forall w \in S\,\exists w' \in S'\,(w \sim_k w')$ and $\forall w' \in S'\,\exists w \in S\,(w \sim_k w')$.

Structural induction on $\chi \in \mathrm{MLInd}(\Phi)$ with $\mathrm{md}(\chi) \le k$ shows $S \sim_k S' \implies (\mathcal{M}, S \models \chi \iff \mathcal{M}', S' \models \chi)$:
- *Literals $p, \neg p$ and independence atoms $\vec{p} \perp_{\vec{r}} \vec{q}$:* $S \sim_0 S'$ implies $\{w_{\mathcal{M}}(\vec{r}\vec{p}\vec{q}) \mid w \in S\} = \{w'_{\mathcal{M}'}(\vec{r}\vec{p}\vec{q}) \mid w' \in S'\}$, and satisfaction of $\vec{p} \perp_{\vec{r}} \vec{q}$ depends solely on this set of binary tuples.
- *$\chi_1 \land \chi_2$:* immediate from IH.
- *$\chi_1 \lor \chi_2$:* if $S = S_1 \cup S_2$ with $\mathcal{M}, S_j \models \chi_j$, put $S'_j := \{w' \in S' \mid \exists w \in S_j,\, w \sim_k w'\}$. Then $S' = S'_1 \cup S'_2$ and $S_j \sim_k S'_j$, so $\mathcal{M}', S'_j \models \chi_j$ by IH. The converse is symmetric.
- *$\Diamond \chi_1$:* if $U \in R\langle S \rangle$ with $\mathcal{M}, U \models \chi_1$, put $U' := \{v' \in R'[S'] \mid \exists v \in U,\, v \sim_{k-1} v'\}$. For each $w' \in S'$, pick $w \in S$ with $w \sim_k w'$, $v \in R[w] \cap U$, and $v' \in R'[w']$ with $v \sim_{k-1} v'$; then $v' \in R'[w'] \cap U'$, so $U' \in R'\langle S' \rangle$. For each $v \in U$, pick $w \in S$ with $(w, v) \in R$, $w' \in S'$ with $w \sim_k w'$, and $v' \in R'[w']$ with $v \sim_{k-1} v'$; then $v' \in U'$, so $U \sim_{k-1} U'$. By IH, $\mathcal{M}', U' \models \chi_1$. The converse is symmetric.
- *$\Box \chi_1$:* forth and back of $\sim_k$ yield $R[S] \sim_{k-1} R'[S']$, so IH applies at $k - 1$.

Now define $\mathbb{T}_0 := \mathcal{P}(\Phi)$ and $\mathbb{T}_k := \mathcal{P}(\Phi) \times \mathcal{P}(\mathbb{T}_{k-1})$ ($k \ge 1$). For a countermodel $(\mathcal{M}_0, T_0)$ with $\mathcal{M}_0, T_0 \models \varphi$ and $\mathcal{M}_0, T_0 \not\models \psi$, define $\mathrm{tp}_0(w) := \{p \in \Phi \mid w \in \pi_0(p)\}$ and $\mathrm{tp}_k(w) := (\mathrm{tp}_0(w), \{\mathrm{tp}_{k-1}(v) \mid v \in R_0[w]\})$. Form the finite layered canonical model $\mathcal{C}$ with layers $\widetilde{L}_t := \{t\} \times \mathbb{T}_{d-t}$ ($0 \le t \le d$), edges $((t, (\ell, Q)), (t+1, \tau')) \in R_{\mathcal{C}} \iff \tau' \in Q$ ($0 \le t < d$), and valuation $(t, \tau) \in \pi_{\mathcal{C}}(p) \iff p \in \ell(\tau)$. Induction on $d - t$ shows $(\mathcal{M}_0, w) \sim_{d-t} (\mathcal{C}, (t, \mathrm{tp}_{d-t}(w)))$. Setting $T := \{(0, \mathrm{tp}_d(w)) \mid w \in T_0\} \subseteq \widetilde{L}_0$, we have $T \sim_d T_0$, so $\mathcal{C}, T \models \varphi$ and $\mathcal{C}, T \not\models \psi$. Finally, restrict $\mathcal{C}$ to the worlds reachable from $T$ (putting $L_t := \widetilde{L}_t \cap R_{\mathcal{C}}^t[T]$); this leaves truth from $T$ unchanged and satisfies all conditions. $\square$

### Lemma 2 (Core-Absorption Characterization for Lax `MLInd`)

Fix any $\chi \in \mathrm{MLInd}(\Phi)$ of size $n = |\chi| \ge 1$. List all independence-atom occurrences in $\chi$ as $\iota_1, \dots, \iota_c$ ($c \le n$), where $\iota_j = (\vec{p}_j \perp_{\vec{r}_j} \vec{q}_j)$ and $\vec{u}_j$ lists the $\ell_j \le |\iota_j| \le n$ distinct variables occurring in $\vec{r}_j, \vec{p}_j, \vec{q}_j$.

A tuple $\vec{Q} = (Q_1, \dots, Q_c)$ is an **independence profile** for $\chi$ if each $Q_j \subseteq \{0, 1\}^{\ell_j}$ is *independent*: for all $a, b \in Q_j$ with $a|_{\vec{r}_j} = b|_{\vec{r}_j}$, there exists $e \in Q_j$ with $e|_{\vec{r}_j\vec{p}_j} = a|_{\vec{r}_j\vec{p}_j}$ and $e|_{\vec{q}_j} = b|_{\vec{q}_j}$. (Note $Q_j = \emptyset$ is independent.) The total number of independence profiles is
$$M(\chi) \;\le\; \prod_{j=1}^c 2^{2^{\ell_j}} \;\le\; 2^{n \cdot 2^n}$$
(with $M(\chi) = 1$ if $c = 0$).

For any finite Kripke $\Phi$-model $\mathcal{K} = (W, R, \pi)$ and profile $\vec{Q}$, define the **absorption sets** $\mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \alpha) \subseteq W$ bottom-up for $\alpha \in \mathrm{subOcc}(\chi)$:
- $\mathrm{Abs}(p) := \pi(p)$; $\quad \mathrm{Abs}(\neg p) := W \setminus \pi(p)$;
- $\mathrm{Abs}(\iota_j) := \{w \in W \mid w_{\mathcal{K}}(\vec{u}_j) \in Q_j\}$;
- $\mathrm{Abs}(\alpha_1 \land \alpha_2) := \mathrm{Abs}(\alpha_1) \cap \mathrm{Abs}(\alpha_2)$; $\quad \mathrm{Abs}(\alpha_1 \lor \alpha_2) := \mathrm{Abs}(\alpha_1) \cup \mathrm{Abs}(\alpha_2)$;
- $\mathrm{Abs}(\Box \alpha_1) := \{w \in W \mid R[w] \subseteq \mathrm{Abs}(\alpha_1)\}$; $\quad \mathrm{Abs}(\Diamond \alpha_1) := \{w \in W \mid R[w] \cap \mathrm{Abs}(\alpha_1) \neq \emptyset\}$.

Define the **core size bound** $K(\alpha)$ bottom-up: $K(p) = K(\neg p) := 0$; $K(\iota_j) := 2^{\ell_j}$; $K(\alpha_1 \land \alpha_2) = K(\alpha_1 \lor \alpha_2) := K(\alpha_1) + K(\alpha_2)$; $K(\Box \alpha_1) = K(\Diamond \alpha_1) := K(\alpha_1)$. Clearly $K(\chi) = \sum_{j=1}^c 2^{\ell_j} \le n \cdot 2^n$.

**Claim.** *For any finite Kripke $\Phi$-model $\mathcal{K} = (W, R, \pi)$ and team $T \subseteq W$, $\mathcal{K}, T \models \chi$ if and only if there exist an independence profile $\vec{Q}$ for $\chi$ and a family of subsets $(C_\alpha)_{\alpha \in \mathrm{subOcc}(\chi)}$ with $C_\alpha \subseteq W$ and $|C_\alpha| \le K(\alpha)$ such that (writing $A_\alpha := \mathrm{Abs}_{\mathcal{K}}(\vec{Q}; \alpha)$):*
1. $C_\chi \subseteq T \subseteq A_\chi$;
2. *Propositional literals $\alpha \in \{p, \neg p\}$:* $C_\alpha = \emptyset$;
3. *Independence atoms $\iota_j$:* $C_{\iota_j} \subseteq A_{\iota_j}$ and $Q_j \subseteq \{w_{\mathcal{K}}(\vec{u}_j) \mid w \in C_{\iota_j}\}$;
4. *$\alpha = \alpha_1 \land \alpha_2$ or $\alpha = \alpha_1 \lor \alpha_2$:* $C_{\alpha_1} \cup C_{\alpha_2} \subseteq C_\alpha \subseteq A_\alpha$;
5. *$\alpha = \Box \alpha_1$ or $\alpha = \Diamond \alpha_1$:* $C_\alpha \subseteq A_\alpha$ and $C_{\alpha_1} \subseteq R[C_\alpha]$.

*Proof.*
- **($\Rightarrow$)** Fix a witness family $(S_\alpha)_{\alpha \in \mathrm{subOcc}(\chi)}$ for $\mathcal{K}, T \models \chi$. For each $j \in \{1, \dots, c\}$, set $Q_j := \{w_{\mathcal{K}}(\vec{u}_j) \mid w \in S_{\iota_j}\}$; since $\mathcal{K}, S_{\iota_j} \models \iota_j$, $Q_j$ is independent. Construct $C_\alpha \subseteq S_\alpha$ bottom-up verifying $|C_\alpha| \le K(\alpha)$, $S_\alpha \subseteq A_\alpha$, and conditions (2)–(5):
  - *Literals $p, \neg p$:* set $C_\alpha := \emptyset$; clearly $S_\alpha \subseteq A_\alpha$.
  - *$\iota_j$:* for each $a \in Q_j$, pick one witness $w_a \in S_{\iota_j}$ with $w_a{}_{\mathcal{K}}(\vec{u}_j) = a$, and set $C_{\iota_j} := \{w_a \mid a \in Q_j\} \subseteq S_{\iota_j}$. Then $|C_{\iota_j}| = |Q_j| \le 2^{\ell_j} = K(\iota_j)$, $S_{\iota_j} \subseteq A_{\iota_j}$, and $Q_j = \{w_{\mathcal{K}}(\vec{u}_j) \mid w \in C_{\iota_j}\}$.
  - *$\alpha_1 \land \alpha_2$ and $\alpha_1 \lor \alpha_2$:* set $C_\alpha := C_{\alpha_1} \cup C_{\alpha_2} \subseteq S_{\alpha_1} \cup S_{\alpha_2} = S_\alpha$. Then $|C_\alpha| \le K(\alpha_1) + K(\alpha_2) = K(\alpha)$, and by IH $S_\alpha \subseteq A_\alpha$.
  - *$\Box \alpha_1$ and $\Diamond \alpha_1$:* since $C_{\alpha_1} \subseteq S_{\alpha_1} \subseteq R[S_\alpha]$, for each $v \in C_{\alpha_1}$ pick one predecessor $w_v \in S_\alpha$ with $(w_v, v) \in R$, and set $C_\alpha := \{w_v \mid v \in C_{\alpha_1}\} \subseteq S_\alpha$. Then $|C_\alpha| \le |C_{\alpha_1}| \le K(\alpha_1) = K(\alpha)$, $C_{\alpha_1} \subseteq R[C_\alpha]$, and $S_\alpha \subseteq A_\alpha$ (for $\Box$, $R[S_\alpha] = S_{\alpha_1} \subseteq A_{\alpha_1}$; for $\Diamond$, $S_{\alpha_1} \in R\langle S_\alpha \rangle$ implies $R[w] \cap S_{\alpha_1} \neq \emptyset$ for all $w \in S_\alpha$, hence $R[w] \cap A_{\alpha_1} \neq \emptyset$).
  Finally, $C_\chi \subseteq S_\chi = T \subseteq A_\chi$ gives (1).

- **($\Leftarrow$)** Given $(\vec{Q}, (C_\alpha))$ satisfying (1)–(5), prove by bottom-up structural induction on $\alpha \in \mathrm{subOcc}(\chi)$ that **for every team $S' \subseteq W$ with $C_\alpha \subseteq S' \subseteq A_\alpha$, we have $\mathcal{K}, S' \models \alpha$** (the Sandwich Property):
  - *Literals $p, \neg p$:* immediate from $S' \subseteq A_\alpha$.
  - *$\iota_j$:* from $C_{\iota_j} \subseteq S' \subseteq A_{\iota_j}$ and (3), we get $Q_j \subseteq \{w_{\mathcal{K}}(\vec{u}_j) \mid w \in C_{\iota_j}\} \subseteq \{w_{\mathcal{K}}(\vec{u}_j) \mid w \in S'\} \subseteq Q_j$, so $\{w_{\mathcal{K}}(\vec{u}_j) \mid w \in S'\} = Q_j$. Since $Q_j$ is independent, $\mathcal{K}, S' \models \iota_j$. (Works equally when $Q_j = \emptyset$, forcing $S' = \emptyset$.)
  - *$\alpha_1 \land \alpha_2$:* by (4), $C_{\alpha_r} \subseteq C_\alpha \subseteq S' \subseteq A_\alpha \subseteq A_{\alpha_r}$ for $r = 1, 2$; apply IH.
  - *$\alpha_1 \lor \alpha_2$:* set $S'_r := S' \cap A_{\alpha_r}$ ($r = 1, 2$). Since $S' \subseteq A_\alpha = A_{\alpha_1} \cup A_{\alpha_2}$, we have $S' = S'_1 \cup S'_2$. By (4) and the local condition $C_{\alpha_r} \subseteq A_{\alpha_r}$, we have $C_{\alpha_r} \subseteq S' \cap A_{\alpha_r} = S'_r \subseteq A_{\alpha_r}$; apply IH.
  - *$\Box \alpha_1$:* by (5), $C_{\alpha_1} \subseteq R[C_\alpha] \subseteq R[S'] \subseteq R[A_\alpha] \subseteq A_{\alpha_1}$; apply IH to $R[S']$.
  - *$\Diamond \alpha_1$:* set $U' := R[S'] \cap A_{\alpha_1}$. For every $w \in S' \subseteq A_\alpha$, $R[w] \cap A_{\alpha_1} \neq \emptyset$, so $R[w] \cap U' \neq \emptyset$; and $U' \subseteq R[S']$ by definition. Thus $U' \in R\langle S' \rangle$. Moreover, by (5) and the local condition $C_{\alpha_1} \subseteq A_{\alpha_1}$, $C_{\alpha_1} \subseteq R[C_\alpha] \cap A_{\alpha_1} \subseteq R[S'] \cap A_{\alpha_1} = U' \subseteq A_{\alpha_1}$. Apply IH to $U'$ to get $\mathcal{K}, U' \models \alpha_1$, hence $\mathcal{K}, S' \models \Diamond \alpha_1$.

  Taking $\alpha = \chi$ and $S' = T$ (via (1)) gives $\mathcal{K}, T \models \chi$. $\square$

### Lemma 3 (Double-Exponential Countermodel Bound for `MLInd` Entailment and Validity)

Let $\varphi, \psi \in \mathrm{MLInd}(\Phi)$ with $n := |\varphi| + |\psi| \ge 1$ and $d := \max(\mathrm{md}(\varphi), \mathrm{md}(\psi)) \le n$. If $\varphi \not\models \psi$, then there exists a finite layered DAG Kripke $\Phi$-model $\mathcal{K} = (W, R, \pi)$ and team $T \subseteq W$ such that $\mathcal{K}, T \models \varphi$, $\mathcal{K}, T \not\models \psi$, and
$$|W| \;\le\; 2^{4 n^2 \cdot 2^n} \;=\; 2^{2^{O(n)}}.$$

*Proof.* By Lemma 1, choose a finite layered DAG countermodel $(\mathcal{K}, T)$ ($W = \bigsqcup_{t=0}^d L_t$, $T \subseteq L_0$, $R \subseteq \bigcup_{t=0}^{d-1}(L_t \times L_{t+1})$, every world reachable from $T$, $\mathcal{K}, T \models \varphi$, $\mathcal{K}, T \not\models \psi$) minimizing **first** $|T|$, and subject to minimal $|T|$, minimizing $|R|$. Note $T \neq \emptyset$ (since $\mathcal{K}, \emptyset \models \psi$).

Fix a witness family $(S_\alpha^\varphi)_{\alpha \in \mathrm{subOcc}(\varphi)}$ for $\mathcal{K}, T \models \varphi$, with induced independence profile $\vec{Q}^\varphi$ and cores $(C_\alpha^\varphi)_{\alpha \in \mathrm{subOcc}(\varphi)}$ from Lemma 2($\Rightarrow$).

1. **Bound on $|T|$:** For every $w \in T \setminus C_\varphi^\varphi$, we have $C_\varphi^\varphi \subseteq T \setminus \{w\} \subseteq T \subseteq \mathrm{Abs}_{\mathcal{K}}(\vec{Q}^\varphi; \varphi)$, so Lemma 2's Sandwich Property gives $\mathcal{K}, T \setminus \{w\} \models \varphi$. Restricting $\mathcal{K}$ to worlds reachable from $T \setminus \{w\}$ yields a layered DAG with strictly smaller root team; by minimality of $|T|$ (and since the generated submodel agrees with $\mathcal{K}$ on $T \setminus \{w\}$), we obtain $\mathcal{K}, T \setminus \{w\} \models \psi$. By Lemma 2($\Rightarrow$), fix an independence profile $\vec{Q}^{(w)}$ and cores $(C_\beta^{(w)})$ witnessing $\mathcal{K}, T \setminus \{w\} \models \psi$. If $w \in \mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \psi)$, then $C_\psi^{(w)} \subseteq T \setminus \{w\} \subseteq T \subseteq \mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \psi)$, giving $\mathcal{K}, T \models \psi$ by the Sandwich Property — contradiction! Hence
   $$\mathrm{Abs}_{\mathcal{K}}(\vec{Q}^{(w)}; \psi) \cap T \;=\; T \setminus \{w\} \qquad \forall w \in T \setminus C_\varphi^\varphi.$$
   Thus $w \mapsto \vec{Q}^{(w)}$ is injective on $T \setminus C_\varphi^\varphi$, giving
   $$|T| \;\le\; |C_\varphi^\varphi| + M(\psi) \;\le\; |\varphi|\cdot 2^{|\varphi|} + 2^{|\psi|\cdot 2^{|\psi|}} \;\le\; n \cdot 2^n + 2^{n \cdot 2^n} \;\le\; 2^{n \cdot 2^n + 1}.$$
   *(For validity, take $\varphi = p_0 \lor \neg p_0$, giving $|C_\varphi^\varphi| = 0$ and $|T| \le M(\psi) \le 2^{n \cdot 2^n}$.)*

2. **Bound on out-degree $|R[u]|$:** Fix any $t \in \{0, \dots, d - 1\}$ and any $u \in L_t$. Define a set of **protected** outgoing edges $E_{\mathrm{keep}}(u) \subseteq R[u]$ needed to preserve $\mathcal{K}, T \models \varphi$:
   - For each $\alpha = \Box \alpha_1$ or $\alpha = \Diamond \alpha_1$ in $\mathrm{subOcc}(\varphi)$ at modal nesting depth $t$, and each $v' \in C_{\alpha_1}^\varphi$, choose one predecessor $u' \in S_\alpha^\varphi$ with $(u', v') \in R$; if $u' = u$, add $v'$ to $E_{\mathrm{keep}}(u)$.
   - For each $\alpha = \Diamond \alpha_1$ in $\mathrm{subOcc}(\varphi)$ at modal nesting depth $t$, if $u \in S_\alpha^\varphi$, choose one successor $v_u \in R[u] \cap S_{\alpha_1}^\varphi$ and add $v_u$ to $E_{\mathrm{keep}}(u)$.
   Since occurrences at modal depth $t$ have pairwise disjoint subtrees in $\varphi$, the first rule contributes at most $\sum_{\alpha \text{ at depth } t} K(\alpha) \le K(\varphi) \le |\varphi| \cdot 2^{|\varphi|}$ vertices, and the second contributes at most $m_\Diamond(\varphi) \le |\varphi|$ vertices; hence
   $$|E_{\mathrm{keep}}(u)| \;\le\; m_\Diamond(\varphi) + K(\varphi) \;\le\; n + n \cdot 2^n.$$

   Now take any $v \in R[u] \setminus E_{\mathrm{keep}}(u)$, set $e := (u, v)$, and form $\mathcal{K}_e := (W, R_e, \pi)$ with $R_e := R \setminus \{e\}$. Notice that the submodel induced on $\bigcup_{s=t+1}^d L_s$ is **identical** in $\mathcal{K}_e$ and $\mathcal{K}$ (call it $\mathcal{K}|_{\ge t+1}$), so $\mathrm{Abs}_{\mathcal{K}_e}(\vec{Q}; \gamma) \cap L_s = \mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}; \gamma) \cap L_s$ for every profile $\vec{Q}$ and every occurrence $\gamma$ at modal depth $s \ge t + 1$.

   *Verify $\mathcal{K}_e, T \models \varphi$:* For every occurrence $\alpha_1$ at depth $t + 1$, its subtree witness in $\mathcal{K}$ depends only on $\mathcal{K}|_{\ge t+1}$ and therefore remains a valid Core-Absorption witness in $\mathcal{K}_e$. For every depth-$t$ occurrence $\alpha = \Box \alpha_1$: the protected edges ensure $C_{\alpha_1}^\varphi \subseteq R_e[S_\alpha^\varphi] \subseteq R[S_\alpha^\varphi] = S_{\alpha_1}^\varphi \subseteq \mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^\varphi; \alpha_1)$, so the Sandwich Property in $\mathcal{K}_e$ yields $\mathcal{K}_e, R_e[S_\alpha^\varphi] \models \alpha_1$, hence $\mathcal{K}_e, S_\alpha^\varphi \models \Box \alpha_1$. For every depth-$t$ occurrence $\alpha = \Diamond \alpha_1$: put $U' := R_e[S_\alpha^\varphi] \cap S_{\alpha_1}^\varphi$. The second protection rule ensures $R_e[w] \cap U' \neq \emptyset$ for all $w \in S_\alpha^\varphi$ (hence $U' \in R_e\langle S_\alpha^\varphi \rangle$), and the first ensures $C_{\alpha_1}^\varphi \subseteq U' \subseteq S_{\alpha_1}^\varphi \subseteq \mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^\varphi; \alpha_1)$; the Sandwich Property in $\mathcal{K}_e$ yields $\mathcal{K}_e, U' \models \alpha_1$, hence $\mathcal{K}_e, S_\alpha^\varphi \models \Diamond \alpha_1$. All literals, independence atoms, $\land$, $\lor$ at depths $\le t$ and all modal operators at depths $< t$ are completely unaffected by removing $e$, so keeping the exact same teams $(S_\alpha^\varphi)$ above depth $t$ establishes $\mathcal{K}_e, T \models \varphi$.

   Restricting $\mathcal{K}_e$ to worlds reachable from $T$ yields a layered DAG with strictly fewer edges than $\mathcal{K}$; by minimality of $|R|$, we get $\mathcal{K}_e, T \models \psi$. Fix a witness family $(S_\beta^{(e)})$ for $\mathcal{K}_e, T \models \psi$ with independence profile $\vec{Q}^{(e)}$ (here $S_\beta^{(e)} \subseteq L_{\mathrm{dep}(\beta)}$ since $\mathcal{K}_e$ is layered with $T \subseteq L_0$). Define
   $$J^{(e)} \;:=\; \{\Box \beta_1 \in \mathrm{subOcc}_\Box(\psi) \text{ at modal depth } t \mid u \in S_{\Box \beta_1}^{(e)}\},$$
   $$\mathcal{I}(u, e) \;:=\; \bigcap_{\Box \beta_1 \in J^{(e)}} \Big(\mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^{(e)}; \beta_1) \cap L_{t+1}\Big)$$
   (with the empty intersection equal to $L_{t+1}$). We claim $\mathcal{I}(u, e) \cap R[u] = R[u] \setminus \{v\}$:
   - *($\supseteq$):* For any $v' \in R[u] \setminus \{v\}$, $(u, v') \in R_e$, so for every $\Box \beta_1 \in J^{(e)}$, $v' \in R_e[S_{\Box \beta_1}^{(e)}] = S_{\beta_1}^{(e)} \subseteq \mathrm{Abs}_{\mathcal{K}_e}(\vec{Q}^{(e)}; \beta_1) \cap L_{t+1} = \mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^{(e)}; \beta_1) \cap L_{t+1}$.
   - *($\subseteq$):* Suppose $v \in \mathcal{I}(u, e)$. Re-insert $e = (u, v)$ into $\mathcal{K}_e$ to recover $\mathcal{K}$:
     - For every $\Box \beta_1 \in J^{(e)}$, $R[S_{\Box \beta_1}^{(e)}] = S_{\beta_1}^{(e)} \cup \{v\}$ satisfies $C_{\beta_1}^{(e)} \subseteq S_{\beta_1}^{(e)} \subseteq R[S_{\Box \beta_1}^{(e)}] \subseteq \mathrm{Abs}_{\mathcal{K}|_{\ge t+1}}(\vec{Q}^{(e)}; \beta_1)$, so the Sandwich Property in $\mathcal{K}$ gives $\mathcal{K}, S_{\Box \beta_1}^{(e)} \models \Box \beta_1$.
     - For every depth-$t$ box occurrence $\Box \beta_1 \notin J^{(e)}$, $u \notin S_{\Box \beta_1}^{(e)}$, so $R[S_{\Box \beta_1}^{(e)}] = R_e[S_{\Box \beta_1}^{(e)}]$ is unchanged.
     - For every depth-$t$ diamond occurrence $\Diamond \beta_1$, $R_e \subseteq R$ implies $S_{\beta_1}^{(e)} \in R\langle S_{\Diamond \beta_1}^{(e)} \rangle$ still holds!
     - All other connectives at depths $\le t$ and modal operators at depths $< t$ are unchanged.
     Hence $\mathcal{K}, T \models \psi$, contradicting $\mathcal{K}, T \not\models \psi$!

   Because $\mathcal{I}(u, e)$ depends solely on $(J^{(e)}, \vec{Q}^{(e)})$ for fixed $u$ and $\mathcal{K}|_{\ge t+1}$, the map $v \mapsto (J^{(u,v)}, \vec{Q}^{(u,v)})$ is injective on $R[u] \setminus E_{\mathrm{keep}}(u)$. Therefore,
   $$|R[u]| \;\le\; |E_{\mathrm{keep}}(u)| + 2^{m_\Box(\psi)} \cdot M(\psi) \;\le\; (n + n \cdot 2^n) + 2^{n + n \cdot 2^n} \;\le\; 2^{n + n \cdot 2^n + 1}.$$

3. **Total size bound:** Since every world in $W$ is reachable from $T$ in at most $d \le n$ steps and $\max_u |R[u]| \ge 1$ (if $|R[u]| = 0$ for all $u$, then $|W| = |T| \le 2^{n \cdot 2^n + 1} \le 2^{4 n^2 \cdot 2^n}$),
   $$|W| \;\le\; |T| \cdot \sum_{t=0}^d (\max_u |R[u]|)^t \;\le\; (n + 1) \cdot 2^{n \cdot 2^n + 1} \cdot \bigl(2^{n + n \cdot 2^n + 1}\bigr)^n.$$
   The base-$2$ exponent is $\log_2(n + 1) + (n^2 + n) \cdot 2^n + n^2 + n + 1 \le 4 n^2 \cdot 2^n$ for every integer $n \ge 1$ (at $n = 1$: $1 + 2 \cdot 2 + 1 + 1 + 1 = 8 = 4 \cdot 1^2 \cdot 2$; for $n \ge 2$: $\log_2(n+1) + n^2 + n + 1 \le 2n^2 \le n^2 \cdot 2^n$ and $(n^2 + n) \cdot 2^n \le 2n^2 \cdot 2^n$). Thus $|W| \le 2^{4 n^2 \cdot 2^n}$. $\square$

### Theorem 1 (Upper Bound)

$\mathrm{ENTAIL}(\mathrm{MLInd})$ and $\mathrm{VAL}(\mathrm{MLInd})$ are in $\mathsf{co\text{-}2NEXPTIME}$.

*Proof.* Given a finite instance $\Sigma \cup \{\psi\} \subseteq \mathrm{MLInd}(\Phi)$, put $\varphi := \bigwedge \Sigma$ if $\Sigma \neq \emptyset$ and $\varphi := p_0 \lor \neg p_0$ otherwise (for validity, $\Sigma = \emptyset$). Then $\Sigma \models \psi \iff \varphi \models \psi$, and $n := |\varphi| + |\psi|$ is linear in the input size. To decide non-entailment $\varphi \not\models \psi$ in $\mathsf{2NEXPTIME}$:
1. Nondeterministically guess an integer $1 \le m \le 2^{4 n^2 \cdot 2^n}$, a Kripke $\Phi$-model $\mathcal{K} = (\{1, \dots, m\}, R, \pi)$, a team $T \subseteq \{1, \dots, m\}$, an independence profile $\vec{Q}^\varphi$ for $\varphi$, and core sets $(C_\alpha^\varphi)_{\alpha \in \mathrm{subOcc}(\varphi)}$ with $|C_\alpha^\varphi| \le K(\alpha)$.
2. Deterministically verify in $\mathrm{poly}(m, n) = 2^{2^{O(n)}}$ time that $(\vec{Q}^\varphi, (C_\alpha^\varphi))$ satisfies conditions (1)–(5) of Lemma 2 for $(\mathcal{K}, T, \varphi)$ (checking independence of each $Q_j$ takes $O(|Q_j|^2 \cdot n) = O(n \cdot 4^n)$ time; computing all $\mathrm{Abs}$ sets and checking (1)–(5) including $C_{\alpha_1} \subseteq R[C_\alpha]$ takes $O(n \cdot m^2)$ time).
3. Deterministically enumerate **all** pairs $(\vec{Q}^\psi, (C_\beta^\psi)_{\beta \in \mathrm{subOcc}(\psi)})$ with $\vec{Q}^\psi$ an independence profile for $\psi$ and $|C_\beta^\psi| \le K(\beta)$, and accept iff **none** satisfies conditions (1)–(5) of Lemma 2 for $(\mathcal{K}, T, \psi)$.

The number of enumerated pairs is at most
$$M(\psi) \cdot \Bigl(\sum_{j=0}^{n \cdot 2^n} \binom{m}{j}\Bigr)^n \;\le\; 2^{n \cdot 2^n} \cdot (m + 1)^{n^2 \cdot 2^n} \;\le\; 2^{n \cdot 2^n} \cdot \bigl(2^{4n^2 \cdot 2^n + 1}\bigr)^{n^2 \cdot 2^n} \;=\; 2^{O(n^4 \cdot 2^{2n})} \;=\; 2^{2^{O(n)}},$$
and each check takes $\mathrm{poly}(m, n) = 2^{2^{O(n)}}$ time. Correctness follows immediately from Lemmas 2 and 3. Hence $\overline{\mathrm{ENTAIL}(\mathrm{MLInd})} \in \mathsf{2NEXPTIME}$, so $\mathrm{ENTAIL}(\mathrm{MLInd}), \mathrm{VAL}(\mathrm{MLInd}) \in \mathsf{co\text{-}2NEXPTIME}$. $\square$

---

## 3. Lower Bound: `VAL(MLInd)` and `ENTAIL(MLInd)` are $\mathsf{co\text{-}2NEXPTIME}$-Hard

We give a direct polynomial-time many-one reduction from the complement of the standard $\mathsf{2NEXPTIME}$-complete tiling problem $\mathrm{2EXP\text{-}TILING}$ to $\mathrm{VAL}(\mathrm{MLInd})$ (and hence to $\mathrm{ENTAIL}(\mathrm{MLInd})$).

### 3.1. Preliminaries: $\mathrm{2EXP\text{-}TILING}$ and Arity-1 Inclusion via Galliani's Translation

An instance of **$\mathrm{2EXP\text{-}TILING}$** is $\mathcal{T} = (C, H, V, w_0 \dots w_{n-1}, c_{\mathrm{blank}}, c_{\mathrm{fin}}, 1^n)$ with $n \ge 1$ (unary), $|C| \ge 2$, $H, V \subseteq C \times C$, and $w_0, \dots, w_{n-1}, c_{\mathrm{blank}}, c_{\mathrm{fin}} \in C$. Let $M := 2^{2^n} \ge 4 > n$. A valid $M \times M$ tiling is a map $\tau : \{0, \dots, M - 1\}^2 \to C$ such that:
1. $\tau(x, 0) = w_x$ for $0 \le x < n$, and $\tau(x, 0) = c_{\mathrm{blank}}$ for $n \le x < M$;
2. $\tau(M - 1, M - 1) = c_{\mathrm{fin}}$;
3. $(\tau(x, y), \tau(x + 1, y)) \in H$ for all $0 \le x < M - 1$, $0 \le y < M$;
4. $(\tau(x, y), \tau(x, y + 1)) \in V$ for all $0 \le x < M$, $0 \le y < M - 1$.

$\mathrm{2EXP\text{-}TILING}$ is $\mathsf{2NEXPTIME}$-complete (standard $3 \times 2$ window encoding of a $2^{2^{p(|x|)}}-2$-time nondeterministic single-tape Turing machine).

**Lemma 4 (Unary Presence Macro `in_team`).**
Let $q, v_1, v_2, u, p_\top$ be distinct propositional variables. Define the $\mathrm{MLInd}$ formula
$$\gamma_{\mathrm{in}}(q) \;:=\; \Box^3\Big((\neg u \land q) \;\lor\; \bigl((v_1 \oplus v_2) \land (u \oplus q)\bigr) \;\lor\; \bigl(((v_1 \leftrightarrow v_2) \lor (u \leftrightarrow q)) \land (u \lor \neg q) \land (u \perp_{p_\top} v_1 v_2)\bigr)\Big)$$
(where $a \oplus b := (a \land \neg b) \lor (\neg a \land b)$ and $a \leftrightarrow b := (a \land b) \lor (\neg a \land \neg b)$). Suppose $\mathcal{K} = (W, R, \pi)$ and a nonempty team $Z \subseteq W$ satisfy: every $w \in Z$ has $R^3[w]$ covering all $8$ truth assignments to $(v_1, v_2, u) \in \{0, 1\}^3$ while keeping $p_\top = 1$ and copying $q$'s value from $w$ to every element of $R^3[w]$. Then:
$$\mathcal{K}, Z \models \gamma_{\mathrm{in}}(q) \;\iff\; \exists w \in Z\,(w \in \pi(q)).$$

*Proof.* Put $X := R^3[Z]$. Since $Z \neq \emptyset$, for every $w \in Z$ and $(a_1, a_2, b) \in \{0, 1\}^3$, $X$ contains a world with $(q, v_1, v_2, u, p_\top) = (w(q), a_1, a_2, b, 1)$.
- *($\Leftarrow$)* Pick $w^* \in Z$ with $w^*(q) = 1$. Define $X_1 := \{x \in X \mid x(u) = 0,\, x(q) = 1\}$, $X_2 := \{x \in X \mid x(v_1) \neq x(v_2),\, x(u) \neq x(q)\}$, and $X_3 := \{x \in X \mid (x(v_1) = x(v_2) \lor x(u) = x(q)) \land (x(u) = 1 \lor x(q) = 0)\}$. Check $X = X_1 \cup X_2 \cup X_3$ on all four $(u, q)$ pairs: $(0, 1) \in X_1$; $(0, 0) \in X_3$; $(1, 1) \in X_3$; $(1, 0)$ lies in $X_3$ if $v_1 = v_2$ and in $X_2$ if $v_1 \neq v_2$. Clearly $X_1$ satisfies $\neg u \land q$ and $X_2$ satisfies $(v_1 \oplus v_2) \land (u \oplus q)$. For $X_3$: every tuple $(u, v_1, v_2)$ realized in $X_3$ has either $u = 1$ (and $w^*$ supplies $(u, v_1, v_2) = (1, a_1, a_2)$ in $X_3$ for **all** $(a_1, a_2) \in \{0, 1\}^2$!) or $u = 0$ (which implies $q = 0$, so some $w_0 \in Z$ has $w_0(q) = 0$ and supplies $(u, v_1, v_2) = (0, a_1, a_2)$ in $X_3$ for **all** $(a_1, a_2) \in \{0, 1\}^2$!). Hence the projection of $X_3$ onto $(u, v_1, v_2)$ is a Cartesian product $U_0 \times \{0, 1\}^2$ (with $U_0 = \{1\}$ or $\{0, 1\}$), so $X_3 \models u \perp_{p_\top} v_1 v_2$. Thus $\mathcal{K}, Z \models \gamma_{\mathrm{in}}(q)$.
- *($\Rightarrow$)* Suppose for contradiction that $w(q) = 0$ for every $w \in Z$. Since $Z \neq \emptyset$, pick any $w_0 \in Z$, and let $X = X_1 \cup X_2 \cup X_3$ witness $\gamma_{\mathrm{in}}(q)$. Consider the worlds $x_1, x_2 \in R^3[w_0] \subseteq X$ with $(v_1, v_2, u) = (0, 0, 1)$ and $(0, 1, 0)$, respectively (both having $q = 0$). Neither can enter $X_1$ (since $q = 0$). Also $x_1 \notin X_2$ (since $v_1 = v_2$) and $x_2 \notin X_2$ (since $u = q = 0$). Therefore $x_1, x_2 \in X_3$! Since $p_\top(x_1) = p_\top(x_2) = 1$, applying $u \perp_{p_\top} v_1 v_2$ yields $x_3 \in X_3$ with $(v_1, v_2, u) = (0, 1, 1)$ (and $q = 0$). However, $x_3$ violates $(v_1 \leftrightarrow v_2) \lor (u \leftrightarrow q)$, contradiction! $\square$

*(Remark: this is Galliani's 2012 translation of the unary inclusion atom $p_\top \subseteq q$, specialized and evaluated via a 3-layer binary tree of $(v_1, v_2, u)$.)*

### 3.2. Construction of the Reduction Formula $\Phi_{\mathcal{T}} \in \mathrm{MLInd}(\Phi)$

Given $\mathcal{T} = (C, H, V, w_0 \dots w_{n-1}, c_{\mathrm{blank}}, c_{\mathrm{fin}}, 1^n)$, set $N := n + 1$, $L := 1 + n + N = 2n + 2$, and total depth $D := L + 3 = 2n + 5$. Every vector $\vec{p} = (p_0, p_1, \dots, p_n) \in \{0, 1\}^N$ selects either bit $i$ of $x$ ($p_0 = 0$) or bit $i$ of $y$ ($p_0 = 1$), where $i(\vec{p}) := \sum_{j=1}^n p_j 2^{j-1} \in \{0, \dots, 2^n - 1\}$. Thus each subset $S \subseteq \{0, 1\}^N$ encodes a unique grid cell $(x(S), y(S)) \in \{0, \dots, M - 1\}^2$, and conversely each $(x, y) \in \{0, \dots, M - 1\}^2$ encodes a unique subset $S_{x, y} \subseteq \{0, 1\}^N$.

**Proposition set $\Phi$** ($O(n + |C|)$ variables):
- Role atoms: $\alpha, \beta_1, \beta_2, \beta$; constants: $p_\top, p_\bot$;
- Carry-stop index bits: $\vec{s} = (s_1, \dots, s_n)$;
- Address & membership bits: $\vec{p} = (p_0, p_1, \dots, p_n)$ and $\mathrm{in\_bit}$;
- Tile colors: $\mathrm{col}_c$ for $c \in C$;
- Galliani atoms: $v_1, v_2, u$.

**Flat abbreviations:**
- $\mathrm{oneOf}(a_1, \dots, a_m) := \big(\bigvee_{j=1}^m a_j\big) \land \bigwedge_{1 \le j < j' \le m} (\neg a_j \lor \neg a_{j'})$.
- Write $\mathrm{idx}(p_1 \dots p_n)$ vs. $\mathrm{idx}(s_1 \dots s_n)$ for the $n$-bit unsigned integers:
  $$\mathrm{lt}(\vec{p}', \vec{s}) := \bigvee_{j=1}^n \Big(\neg p_j \land s_j \land \bigwedge_{t=j+1}^n (p_t \leftrightarrow s_t)\Big), \qquad \mathrm{eq}(\vec{p}', \vec{s}) := \bigwedge_{j=1}^n (p_j \leftrightarrow s_j), \qquad \mathrm{gt}(\vec{p}', \vec{s}) := \mathrm{lt}(\vec{s}, \vec{p}'),$$
  where $\vec{p}' = (p_1, \dots, p_n)$. Their NNF negations $\overline{\mathrm{lt}}, \overline{\mathrm{eq}}, \overline{\mathrm{gt}}$ have size $O(n^2)$.
- For $a \in \{0, \dots, n - 1\}$, $\mathrm{eq\_addr}(a) := \bigwedge_{j=1}^n \mathrm{lit}_j(\mathrm{bit}_{j-1}(a))$ (with $\mathrm{lit}_j(1) = p_j$, $\mathrm{lit}_j(0) = \neg p_j$). For $k \in \{0, \dots, n - 1\}$, let $\mathrm{has1}(k) := \bigvee_{0 \le a < n,\, \mathrm{bit}_a(k) = 1} \mathrm{eq\_addr}(a)$ (and $\mathrm{has1}(0) := p_\bot$), with NNF negation $\overline{\mathrm{has1}}(k) := \bigwedge_{0 \le a < n,\, \mathrm{bit}_a(k) = 1} \neg\mathrm{eq\_addr}(a)$ (and $\overline{\mathrm{has1}}(0) := p_\top$). Each has size $O(n \log n)$.
- Define $\mathrm{copy}(Y) := \bigwedge_{y \in Y} \big((\neg y \lor \Box y) \land (y \lor \Box \neg y)\big)$.

**(A) Classical structure guard $\Phi_{\mathrm{struc}} \in \mathrm{ML}$ (size $O(n^2 + |C|^2)$):**
Conjunction of:
1. *(Depth $0$)* $\Diamond \alpha$, and for every $1 \le d \le D$: $\Box^d\big(p_\top \land \neg p_\bot \land \mathrm{oneOf}(\alpha, \beta_1, \beta_2) \land (\beta \leftrightarrow (\beta_1 \lor \beta_2))\big)$.
2. *(Depth $1$)* $\Box\big(\neg\beta \lor \mathrm{oneOf}(\{\mathrm{col}_c \mid c \in C\})\big)$.
3. *(Layers $1 \to 1 + n$, branching on $s_1, \dots, s_n$)* For $k = 0, \dots, n - 1$, letting $Y_k^s := \{\alpha, \beta_1, \beta_2, \beta, p_\top, p_\bot, s_1, \dots, s_k\}$:
   $$\Box^{1+k}\big(\Diamond s_{k+1} \land \Diamond \neg s_{k+1} \land \mathrm{copy}(Y_k^s)\big).$$
4. *(Layers $1 + n \to L$, branching on $p_0, \dots, p_n$)* For $k = 0, \dots, N - 1$, letting $Y_k^p := \{\alpha, \beta_1, \beta_2, \beta, p_\top, p_\bot, s_1, \dots, s_n, p_0, \dots, p_{k-1}\}$:
   $$\Box^{1+n+k}\big(\Diamond p_k \land \Diamond \neg p_k \land \mathrm{copy}(Y_k^p)\big).$$
5. *(Layers $L \to L + 3$, branching on Galliani variables $(g_1, g_2, g_3) = (v_1, v_2, u)$)* For $k = 0, 1, 2$, letting $Y_k^g := \{\alpha, \beta_1, \beta_2, \beta, p_\top, p_\bot, s_1, \dots, s_n, p_0, \dots, p_n, \mathrm{in\_bit}\} \cup \{g_1, \dots, g_k\}$:
   $$\Box^{L+k}\big(\Diamond g_{k+1} \land \Diamond \neg g_{k+1} \land \mathrm{copy}(Y_k^g)\big).$$

*(Note: $\Phi_{\mathrm{struc}}$ is a classical $\mathrm{ML}$ formula in NNF, and its NNF negation $\Phi_{\mathrm{struc}}^\bot$ also has size $O(n^2 + |C|^2)$.)*

**(B) Defect formulas $\Psi_\star$ (evaluated at depth $1$; put $\Theta_\star := \Box \Psi_\star$):**
1. *Missing-cell defects ($r \in \{1, 2\}$, writing $\bar{r} := 3 - r$):*
   $$\Psi_{\mathrm{miss}}^{(r)} \;:=\; \alpha \;\lor\; \beta_{\bar{r}} \;\lor\; \Diamond^{n+N+1}\bigl(\beta_r \land \mathrm{dep}(\vec{p}, v_1) \land (\mathrm{in\_bit} \oplus v_1)\bigr).$$
2. *Color-consistency defects ($c_1 \neq c_2 \in C$):*
   $$\Psi_{\mathrm{dup}}^{(c_1, c_2)} \;:=\; \beta \;\lor\; \Big(\Box^{n+N} \gamma_{\mathrm{in}}(\beta_1) \land \Box^{n+N} \gamma_{\mathrm{in}}(\beta_2) \land (\neg\beta_1 \lor \mathrm{col}_{c_1}) \land (\neg\beta_2 \lor \mathrm{col}_{c_2}) \land \Box^{n+N}\big(\alpha \lor \mathrm{dep}(\vec{p}, \mathrm{in\_bit})\big)\Big).$$
3. *Boundary defect:* Define flat $\mathrm{ML}$ formulas at depth $1$:
   $$\mathrm{is\_y0} := \Box^{n+N}(\neg p_0 \lor \neg\mathrm{in\_bit}), \qquad \mathrm{is\_fin} := \Box^{n+N}(\mathrm{in\_bit}),$$
   $$\mathrm{is\_x}(k) := \Box^{n+N}\Big(p_0 \lor \big((\mathrm{has1}(k) \land \mathrm{in\_bit}) \lor (\overline{\mathrm{has1}}(k) \land \neg\mathrm{in\_bit})\big)\Big),$$
   $$\mathrm{not\_x}(k) := \Diamond^{n+N}\Big(\neg p_0 \land \big((\mathrm{has1}(k) \land \neg\mathrm{in\_bit}) \lor (\overline{\mathrm{has1}}(k) \land \mathrm{in\_bit})\big)\Big),$$
   $$\theta_{\mathrm{bad\_bnd}} := \Big(\mathrm{is\_y0} \land \bigvee_{k=0}^{n-1}(\mathrm{is\_x}(k) \land \neg\mathrm{col}_{w_k})\Big) \;\lor\; \Big(\mathrm{is\_y0} \land \Big(\bigwedge_{k=0}^{n-1}\mathrm{not\_x}(k)\Big) \land \neg\mathrm{col}_{c_{\mathrm{blank}}}\Big) \;\lor\; \big(\mathrm{is\_fin} \land \neg\mathrm{col}_{c_{\mathrm{fin}}}\big),$$
   $$\Psi_{\mathrm{bnd}} \;:=\; \beta \;\lor\; \big(\Box^{n+N} \gamma_{\mathrm{in}}(\beta_1) \land (\neg\beta_1 \lor \theta_{\mathrm{bad\_bnd}})\big).$$
4. *Horizontal adjacency defects ($(c_1, c_2) \in C^2 \setminus H$):*
   $$\psi_H(\vec{p}, \vec{s}) \;:=\; \alpha \;\lor\; \Big((\neg p_0 \lor \mathrm{dep}(\vec{p}, \mathrm{in\_bit})) \land \big(p_0 \lor \overline{\mathrm{lt}}(\vec{p}', \vec{s}) \lor ((\neg\beta_1 \lor \mathrm{in\_bit}) \land (\neg\beta_2 \lor \neg\mathrm{in\_bit}))\big)$$
   $$\qquad\qquad\qquad \land\; \big(p_0 \lor \overline{\mathrm{eq}}(\vec{p}', \vec{s}) \lor ((\neg\beta_1 \lor \neg\mathrm{in\_bit}) \land (\neg\beta_2 \lor \mathrm{in\_bit}))\big) \land \big(p_0 \lor \overline{\mathrm{gt}}(\vec{p}', \vec{s}) \lor \mathrm{dep}(\vec{p}, \mathrm{in\_bit})\big)\Big),$$
   $$\Psi_H^{(c_1, c_2)} \;:=\; \beta \;\lor\; \Big((\neg\beta_1 \lor \mathrm{col}_{c_1}) \land (\neg\beta_2 \lor \mathrm{col}_{c_2}) \land \Diamond^n\big(\mathrm{const}(\vec{s}) \land \Box^N(\gamma_{\mathrm{in}}(\beta_1) \land \gamma_{\mathrm{in}}(\beta_2) \land \psi_H(\vec{p}, \vec{s}))\big)\Big).$$
5. *Vertical adjacency defects ($(c_1, c_2) \in C^2 \setminus V$):*
   $\psi_V(\vec{p}, \vec{s})$ and $\Psi_V^{(c_1, c_2)}$ are defined identically by swapping $p_0 \leftrightarrow \neg p_0$.

**(C) Top-level formula:**
$$\Phi_{\mathcal{T}} \;:=\; \Phi_{\mathrm{struc}}^\bot \;\lor\; \Big(\Phi_{\mathrm{struc}} \land \big(\Theta_{\mathrm{miss}}^{(1)} \lor \Theta_{\mathrm{miss}}^{(2)} \lor \Theta_{\mathrm{bnd}} \lor \bigvee_{c_1 \neq c_2} \Theta_{\mathrm{dup}}^{(c_1, c_2)} \lor \bigvee_{(c_1, c_2) \notin H} \Theta_H^{(c_1, c_2)} \lor \bigvee_{(c_1, c_2) \notin V} \Theta_V^{(c_1, c_2)}\big)\Big)$$
(omitting the $H$- or $V$-disjunction if empty; since $|C| \ge 2$, the remaining disjuncts are always nonempty).

**Size:** $|\Phi_{\mathrm{struc}}| = O(n^2 + |C|^2)$, $|\Psi_{\mathrm{miss}}^{(r)}| = O(n)$, $|\Psi_{\mathrm{bnd}}| = O(n^2 \log n + |C|)$, $|\Psi_{\mathrm{dup}}^{(c_1, c_2)}|, |\Psi_H^{(c_1, c_2)}|, |\Psi_V^{(c_1, c_2)}| = O(n^2)$, and there are $O(|C|^2)$ disjuncts; thus $|\Phi_{\mathcal{T}}| = O(n^2 |C|^2 + n^2 \log n) = \mathrm{poly}(|\mathcal{T}|)$, and $\Phi_{\mathcal{T}}$ is polynomial-time constructible from $\mathcal{T}$.

### 3.3. Soundness: $\Phi_{\mathcal{T}} \notin \mathrm{VAL}(\mathrm{MLInd}) \implies \mathcal{T}$ Has a Valid $M \times M$ Tiling

Suppose $\mathcal{K}, T \not\models \Phi_{\mathcal{T}}$ for some Kripke $\Phi$-model $\mathcal{K} = (W, R, \pi)$ and team $T \subseteq W$. Set $T_{\mathrm{good}} := \{w \in T \mid \mathcal{K}, w \models_{\mathrm{ML}} \Phi_{\mathrm{struc}}\}$ and $T_{\mathrm{bad}} := T \setminus T_{\mathrm{good}}$. By flatness, $\mathcal{K}, T_{\mathrm{bad}} \models \Phi_{\mathrm{struc}}^\bot$, so $\mathcal{K}, T_{\mathrm{good}} \not\models \Phi_{\mathrm{struc}} \land \bigvee_\star \Theta_\star$. In particular $T_{\mathrm{good}} \neq \emptyset$, and by placing all of $T_{\mathrm{good}}$ into any single disjunct $\Theta_\star$ (and $\emptyset$ into the others), we have $\mathcal{K}, T_{\mathrm{good}} \not\models \Theta_\star$ for **every** defect disjunct $\Theta_\star$.

Set $U := R[T_{\mathrm{good}}]$. By $\Phi_{\mathrm{struc}}$, $U$ partitions into $U = U_\alpha \sqcup U_{\beta_1} \sqcup U_{\beta_2}$ with $U_\alpha \neq \emptyset$ (from $\Diamond \alpha$); every $w \in U_{\beta_1} \cup U_{\beta_2}$ carries a unique tile color $\mathrm{col}(w) \in C$; every $w \in U$ has $R^n[w]$ covering all $\vec{s} \in \{0, 1\}^n$, every $y \in R^n[w]$ has $R^N[y]$ covering all $\vec{p} \in \{0, 1\}^N$ (preserving $\vec{s}$), and every $\ell \in R^{n+N}[w]$ has $R^3[\ell]$ covering all $(v_1, v_2, u) \in \{0, 1\}^3$ (preserving $\alpha, \beta_1, \beta_2, \beta, p_\top, p_\bot, \vec{s}, \vec{p}, \mathrm{in\_bit}$). Moreover, $\mathcal{K}, U \not\models \Psi_\star$ for every defect $\Psi_\star$.

**Claim (Full clean coverage of all $M^2$ cells).** *For every $r \in \{1, 2\}$ and every subset $S \subseteq \{0, 1\}^N$, there exists a world $w_S^{(r)} \in U_{\beta_r}$ such that every leaf $\ell \in R^{n+N}[w_S^{(r)}]$ satisfies $\ell(\mathrm{in\_bit}) = 1 \iff \ell(\vec{p}) \in S$.*

*Proof.* Split $U = U_\alpha \cup U_{\beta_{\bar{r}}} \cup U_{\beta_r}$. Since $U_\alpha \models \alpha$ and $U_{\beta_{\bar{r}}} \models \beta_{\bar{r}}$, from $\mathcal{K}, U \not\models \Psi_{\mathrm{miss}}^{(r)}$ we deduce
$$\mathcal{K}, U_{\beta_r} \;\not\models\; \Diamond^{n+N+1}\bigl(\beta_r \land \mathrm{dep}(\vec{p}, v_1) \land (\mathrm{in\_bit} \oplus v_1)\bigr).$$
In particular, $U_{\beta_r} \neq \emptyset$ (since $\emptyset$ satisfies $\Diamond^{n+N+1}(\dots)$). Let $g : \{0, 1\}^N \to \{0, 1\}$ be the indicator function $g(\vec{a}) = 1 \iff \vec{a} \in S$. Suppose for contradiction that no $w \in U_{\beta_r}$ is clean for $S$: then every $w \in U_{\beta_r}$ has some leaf $\ell_w \in R^{n+N}[w]$ with $\ell_w(\mathrm{in\_bit}) \neq g(\ell_w(\vec{p}))$. By layer 5 ($k = 0$), $\ell_w$ has a child $z_w \in R[\ell_w]$ with $z_w(v_1) = g(\ell_w(\vec{p}))$ and preserving $\beta_r = 1$, $\vec{p}$, and $\mathrm{in\_bit}$. Put $Z := \{z_w \mid w \in U_{\beta_r}\}$. Then $Z \in R^{n+N+1}\langle U_{\beta_r} \rangle$ (works on arbitrary shared-node DAGs and cyclic models alike!), $Z \models \beta_r$, $Z \models \mathrm{dep}(\vec{p}, v_1)$ (since $z_w(v_1) = g(z_w(\vec{p}))$ for all $w$), and $Z \models \mathrm{in\_bit} \oplus v_1$. This yields $\mathcal{K}, U_{\beta_r} \models \Diamond^{n+N+1}(\dots)$, contradiction! $\square$

For each $(x, y) \in \{0, \dots, M - 1\}^2$ and $r \in \{1, 2\}$, pick one clean witness $w_{x, y}^{(r)} \in U_{\beta_r}$ for $S_{x, y}$, and set $\tau(x, y) := \mathrm{col}(w_{x, y}^{(1)})$. Verify all four tiling conditions:
1. *(Agreement with $U_{\beta_2}$)* Suppose $c_2 := \mathrm{col}(w_{x, y}^{(2)}) \neq c_1 := \tau(x, y)$. Split $U = (U \setminus U_R) \cup U_R$ with $U_R := U_\alpha \cup \{w_{x, y}^{(1)}, w_{x, y}^{(2)}\}$ (so $U \setminus U_R \subseteq U_{\beta_1} \cup U_{\beta_2} \models \beta$). Since $w_{x, y}^{(1)}, w_{x, y}^{(2)} \in U_R$ and $R^{n+N}[U_R]$ is nonempty and satisfies the hypotheses of Lemma 4 (by $\Phi_{\mathrm{struc}}$), both $\Box^{n+N} \gamma_{\mathrm{in}}(\beta_1)$ and $\Box^{n+N} \gamma_{\mathrm{in}}(\beta_2)$ hold on $U_R$. Also $w_{x, y}^{(1)} \models \mathrm{col}_{c_1}$ and $w_{x, y}^{(2)} \models \mathrm{col}_{c_2}$. Finally, in $R^{n+N}[U_R]$, all $\alpha$-leaves satisfy $\alpha$, while all $\beta_1$- and $\beta_2$-leaves satisfy $\mathrm{in\_bit} = 1[\vec{p} \in S_{x, y}]$ (both witnesses are clean for $S_{x, y}$), hence satisfy $\mathrm{dep}(\vec{p}, \mathrm{in\_bit})$. Thus $\mathcal{K}, U \models \Psi_{\mathrm{dup}}^{(c_1, c_2)}$, contradiction! Therefore $\mathrm{col}(w_{x, y}^{(2)}) = \tau(x, y)$ for all $(x, y)$.
2. *(Boundary conditions)* If $\tau$ violates row $0$ or $(M - 1, M - 1)$ at some $(x, y)$, then by cleanness of $w_{x, y}^{(1)}$ for $S_{x, y}$ we have $w_{x, y}^{(1)} \models_{\mathrm{ML}} \theta_{\mathrm{bad\_bnd}}$. Taking $U_R := U_\alpha \cup \{w_{x, y}^{(1)}\}$ yields $\mathcal{K}, U \models \Psi_{\mathrm{bnd}}$ (using Lemma 4 for $\Box^{n+N} \gamma_{\mathrm{in}}(\beta_1)$), contradiction!
3. *(Horizontal compatibility)* Suppose $c_1 := \tau(x, y)$ and $c_2 := \tau(x + 1, y)$ satisfy $(c_1, c_2) \notin H$ ($0 \le x < M - 1$, $0 \le y < M$). Put $U_R := U_\alpha \cup \{w_{x, y}^{(1)}, w_{x+1, y}^{(2)}\}$ and let $s^* := \min\{i \in \{0, \dots, 2^n - 1\} \mid \mathrm{bit}_i(x) = 0\}$ (exists since $x < M - 1$). By $\Phi_{\mathrm{struc}}$, each $w \in U_R$ has a depth-$n$ descendant $y_w \in R^n[w]$ with $y_w(\vec{s}) = \mathrm{bin}_n(s^*)$. Put $Y := \{y_w \mid w \in U_R\} \in R^n\langle U_R \rangle$. Clearly $Y \models \mathrm{const}(\vec{s})$, and $R^N[Y]$ contains $\beta_1$-leaves, $\beta_2$-leaves (so $\gamma_{\mathrm{in}}(\beta_1)$ and $\gamma_{\mathrm{in}}(\beta_2)$ hold by Lemma 4), and $\alpha$-leaves. Split $R^N[Y]$ into its $\alpha$-leaves (satisfying $\alpha$) and its $(\beta_1 \cup \beta_2)$-leaves (all clean for $(x, y)$ if $\beta_1$, clean for $(x + 1, y)$ if $\beta_2$, and all with $\vec{s} = \mathrm{bin}_n(s^*)$). On the latter:
   - $p_0 = 1$ leaves agree on $\mathrm{in\_bit} = \mathrm{bit}_i(y)$, so $\neg p_0 \lor \mathrm{dep}(\vec{p}, \mathrm{in\_bit})$ holds (putting $p_0 = 0$ in $\neg p_0$ and $p_0 = 1$ in $\mathrm{dep}$);
   - $p_0 = 0, i < s^*$ leaves have $\mathrm{bit}_i(x) = 1$ (on $\beta_1$) and $\mathrm{bit}_i(x+1) = 0$ (on $\beta_2$);
   - $p_0 = 0, i = s^*$ leaves have $\mathrm{bit}_{s^*}(x) = 0$ (on $\beta_1$) and $\mathrm{bit}_{s^*}(x+1) = 1$ (on $\beta_2$);
   - $p_0 = 0, i > s^*$ leaves have $\mathrm{bit}_i(x) = \mathrm{bit}_i(x + 1)$, so $\mathrm{dep}(\vec{p}, \mathrm{in\_bit})$ holds.
   Thus $\mathcal{K}, U \models \Psi_H^{(c_1, c_2)}$, contradiction!
4. *(Vertical compatibility)* Identical to (3) using $\Psi_V^{(c_1, c_2)}$ and swapping $p_0 \leftrightarrow \neg p_0$.

Hence $\tau$ is a valid $M \times M$ tiling of $\mathcal{T}$.

### 3.4. Completeness: Valid $M \times M$ Tiling $\tau \implies \Phi_{\mathcal{T}} \notin \mathrm{VAL}(\mathrm{MLInd})$

Given a valid $M \times M$ tiling $\tau$, define the intended layered Kripke model $\mathcal{K}_\tau = (W_\tau, R_\tau, \pi_\tau)$ of depth $D = 2n + 5$ with root team $T := \{r\}$:
- *Depth $0$:* single root $r$.
- *Depth $1$:* $U_\tau = \{a_0\} \sqcup \{w_{x, y}^{(1)} \mid 0 \le x, y < M\} \sqcup \{w_{x, y}^{(2)} \mid 0 \le x, y < M\}$, where $a_0$ has $\alpha = 1$, each $w_{x, y}^{(r)}$ has $\beta_r = \beta = 1$ and $\mathrm{col}_{\tau(x, y)} = 1$ (and no other $\mathrm{col}_c$).
- *Depths $1 \to 1 + n$:* under each $w \in U_\tau$, attach a complete binary tree of height $n$ branching on $(s_1, \dots, s_n)$ (copying $\alpha, \beta_1, \beta_2, \beta, p_\top, p_\bot$).
- *Depths $1 + n \to L$:* under each depth-$(1+n)$ node, attach a complete binary tree of height $N$ branching on $(p_0, \dots, p_n)$ (copying $\alpha, \beta_1, \beta_2, \beta, p_\top, p_\bot, \vec{s}$). On every leaf $\ell$ descending from $w_{x, y}^{(r)}$, set $\ell(\mathrm{in\_bit}) = 1 \iff \ell(\vec{p}) \in S_{x, y}$ (and $\mathrm{in\_bit} = 0$ on $a_0$-leaves).
- *Depths $L \to L + 3$:* under every depth-$L$ leaf, attach a complete binary tree of height $3$ branching on $(v_1, v_2, u)$ (copying $\alpha, \beta_1, \beta_2, \beta, p_\top, p_\bot, \vec{s}, \vec{p}, \mathrm{in\_bit}$).
- Set $p_\top = 1, p_\bot = 0$ on all nodes at depths $1 \dots D$.

By construction, $\mathcal{K}_\tau, r \models_{\mathrm{ML}} \Phi_{\mathrm{struc}}$, so $r$ cannot satisfy $\Phi_{\mathrm{struc}}^\bot$. Since $\{r\}$ is a singleton, $\mathcal{K}_\tau, \{r\} \models \Phi_{\mathcal{T}}$ iff $\mathcal{K}_\tau, U_\tau \models \Psi_\star$ for some defect $\Psi_\star$. Check every defect fails on $U_\tau$:
1. *$\Psi_{\mathrm{miss}}^{(r)}$ ($r \in \{1, 2\}$):* In any lax cover $U_\tau = U_1 \cup U_2 \cup U_3$ with $U_1 \models \alpha$ and $U_2 \models \beta_{\bar{r}}$, every $w \in U_{\beta_r}$ has $\alpha = \beta_{\bar{r}} = 0$, so **$U_{\beta_r} \subseteq U_3$**. If $U_3 \models \Diamond^{n+N+1}(\beta_r \land \mathrm{dep}(\vec{p}, v_1) \land (\mathrm{in\_bit} \oplus v_1))$ via $Z \in R_\tau^{n+N+1}\langle U_3 \rangle$, then $Z \models \mathrm{dep}(\vec{p}, v_1)$ yields a function $g : \{0, 1\}^N \to \{0, 1\}$ with $z(v_1) = g(z(\vec{p}))$ for all $z \in Z$. Put $S := g^{-1}(1)$ and let $(x, y)$ be the cell encoded by $S$. Since $w_{x, y}^{(r)} \in U_{\beta_r} \subseteq U_3$, there exists $z \in Z \cap R_\tau^{n+N+1}[w_{x, y}^{(r)}]$; by construction, $z(\mathrm{in\_bit}) = 1[z(\vec{p}) \in S] = g(z(\vec{p})) = z(v_1)$, contradicting $Z \models \mathrm{in\_bit} \oplus v_1$!
2. *$\Psi_{\mathrm{dup}}^{(c_1, c_2)}$ ($c_1 \neq c_2$):* In any cover $U_\tau = U_L \cup U_R$ with $U_L \models \beta$, we have **$a_0 \in U_R$**, so $R_\tau^{n+N}[U_R] \neq \emptyset$. By Lemma 4, $\Box^{n+N}\gamma_{\mathrm{in}}(\beta_1)$ and $\Box^{n+N}\gamma_{\mathrm{in}}(\beta_2)$ force some $w_{x_1, y_1}^{(1)} \in U_R$ (with $\tau(x_1, y_1) = c_1$) and some $w_{x_2, y_2}^{(2)} \in U_R$ (with $\tau(x_2, y_2) = c_2$). In $R_\tau^{n+N}[U_R] = Z_1 \cup Z_2$ witnessing $\alpha \lor \mathrm{dep}(\vec{p}, \mathrm{in\_bit})$, all leaves of $w_{x_1, y_1}^{(1)}$ and $w_{x_2, y_2}^{(2)}$ have $\alpha = 0$, so **all of them must enter $Z_2$**! Thus $\mathrm{dep}(\vec{p}, \mathrm{in\_bit})$ forces $1[\vec{a} \in S_{x_1, y_1}] = 1[\vec{a} \in S_{x_2, y_2}]$ for all $\vec{a} \in \{0, 1\}^N$, hence $(x_1, y_1) = (x_2, y_2)$ and $c_1 = \tau(x_1, y_1) = c_2$, contradiction!
3. *$\Psi_{\mathrm{bnd}}$:* Again $a_0 \in U_R$ makes $R_\tau^{n+N}[U_R] \neq \emptyset$, so Lemma 4 forces some $w_{x, y}^{(1)} \in U_R$ satisfying $\theta_{\mathrm{bad\_bnd}}$, contradicting validity of $\tau$ on row $0$ and $(M - 1, M - 1)$.
4. *$\Psi_H^{(c_1, c_2)}$ ($(c_1, c_2) \notin H$):* Again $a_0 \in U_R$. Suppose $Y \in R_\tau^n\langle U_R \rangle$ witnesses $\mathrm{const}(\vec{s}) \land \Box^N(\gamma_{\mathrm{in}}(\beta_1) \land \gamma_{\mathrm{in}}(\beta_2) \land \psi_H(\vec{p}, \vec{s}))$. Since $a_0 \in U_R$, $Y \neq \emptyset$, so $Y \models \mathrm{const}(\vec{s})$ fixes a **single** $s^* \in \{0, \dots, 2^n - 1\}$ with $y(\vec{s}) = \mathrm{bin}_n(s^*)$ for all $y \in Y$. Since $R_\tau^N[Y] \neq \emptyset$, Lemma 4 forces some $y_1 \in Y$ descending from some $w_{x_1, y_1}^{(1)} \in U_R$ (color $c_1$) and some $y_2 \in Y$ descending from some $w_{x_2, y_2}^{(2)} \in U_R$ (color $c_2$). In $R_\tau^N[Y] \models \psi_H(\vec{p}, \vec{s})$, all leaves of $y_1$ and $y_2$ have $\alpha = 0$, so ALL of them must enter the conjunction! For every flat guard ($\neg p_0$, $p_0$, $\overline{\mathrm{lt}}$, $\overline{\mathrm{eq}}$, $\overline{\mathrm{gt}}$), every leaf failing that guard MUST enter the remaining branch:
   - for $p_0 = 1$: all $y_1, y_2$ leaves enter $\mathrm{dep}(\vec{p}, \mathrm{in\_bit})$, forcing $y_1 = y_2$;
   - for $p_0 = 0, i < s^*$: $\mathrm{bit}_i(x_1) = 1$ and $\mathrm{bit}_i(x_2) = 0$;
   - for $p_0 = 0, i = s^*$: $\mathrm{bit}_{s^*}(x_1) = 0$ and $\mathrm{bit}_{s^*}(x_2) = 1$;
   - for $p_0 = 0, i > s^*$: all $y_1, y_2$ leaves enter $\mathrm{dep}(\vec{p}, \mathrm{in\_bit})$, forcing $\mathrm{bit}_i(x_1) = \mathrm{bit}_i(x_2)$.
   Together these imply $x_1 < M - 1$ and $x_2 = x_1 + 1$! Hence $(c_1, c_2) = (\tau(x_1, y_1), \tau(x_1 + 1, y_1)) \in H$, contradicting $(c_1, c_2) \notin H$!
5. *$\Psi_V^{(c_1, c_2)}$ ($(c_1, c_2) \notin V$):* Identical to (4), swapping $p_0 \leftrightarrow \neg p_0$.

Hence $\mathcal{K}_\tau, \{r\} \not\models \Phi_{\mathcal{T}}$, so $\Phi_{\mathcal{T}} \notin \mathrm{VAL}(\mathrm{MLInd})$. $\square$

---

## 4. Extension to `EMLInd` and Proof of the Main Theorem

1. **$\mathrm{VAL}(\mathrm{MLInd})$ and $\mathrm{ENTAIL}(\mathrm{MLInd})$ are $\mathsf{co\text{-}2NEXPTIME}$-complete:** Theorem 1 gives membership in $\mathsf{co\text{-}2NEXPTIME}$. Section 3 gives $\mathsf{co\text{-}2NEXPTIME}$-hardness of $\mathrm{VAL}(\mathrm{MLInd})$ under $\leq_{\mathrm{m}}^{\mathrm{p}}$. Since $\psi \in \mathrm{VAL}(\mathrm{MLInd}) \iff \emptyset \models \psi$ (or $\{p_0 \lor \neg p_0\} \models \psi$ if $\Sigma \neq \emptyset$ is required), $\mathrm{ENTAIL}(\mathrm{MLInd})$ is also $\mathsf{co\text{-}2NEXPTIME}$-hard.
2. **$\mathrm{VAL}(\mathrm{EMLInd})$ and $\mathrm{ENTAIL}(\mathrm{EMLInd})$ are $\mathsf{co\text{-}2NEXPTIME}$-complete:** Hardness is immediate from $\mathrm{MLInd} \subseteq \mathrm{EMLInd}$. For membership, given a finite set $\Sigma \cup \{\psi\} \subseteq \mathrm{EMLInd}(\Phi)$, let $k := \max_{\chi \in \Sigma \cup \{\psi\}} \mathrm{md}(\chi)$, and list all distinct classical $\mathrm{ML}$ formulas occurring inside independence atoms of $\Sigma \cup \{\psi\}$ as $\theta_1, \dots, \theta_r$. If $r = 0$, the instance is already in $\mathrm{MLInd}$. Otherwise introduce fresh variables $q_1, \dots, q_r \notin \Phi$, let $\theta_j^\bot$ be the NNF of $\neg \theta_j$, and set
   $$\varphi_{\mathrm{subst}} \;:=\; \bigwedge_{i=0}^k \Box^i \bigwedge_{j=1}^r \bigl((\neg q_j \lor \theta_j) \land (q_j \lor \theta_j^\bot)\bigr) \;\in\; \mathrm{ML} \subseteq \mathrm{MLInd}$$
   (polynomial size $O(k \cdot r \cdot |\Sigma \cup \{\psi\}|)$). Replace each $\theta_j$ inside independence atoms with $q_j$ to obtain $\Sigma^+, \psi^+ \subseteq \mathrm{MLInd}(\Phi \cup \{q_1, \dots, q_r\})$. By flatness of $\mathrm{ML}$, $\mathcal{M}, T \models \varphi_{\mathrm{subst}}$ iff every world $w$ reachable from $T$ in at most $k$ steps satisfies $w_{\mathcal{M}}(q_j) = w_{\mathcal{M}}(\theta_j)$ for all $j$; whenever this holds, induction shows $\mathcal{M}, S \models \chi \iff \mathcal{M}, S \models \chi^+$ for every $\chi \in \Sigma \cup \{\psi\}$ and $S \subseteq T$ (and for every subformula at depth $i$ on $R^{\le i}[T]$). Therefore:
   - $\Sigma \models \psi \iff \Sigma^+ \cup \{\varphi_{\mathrm{subst}}\} \models \psi^+$ (in $\mathrm{ENTAIL}(\mathrm{MLInd})$),
   - $\psi \in \mathrm{VAL}(\mathrm{EMLInd}) \iff \varphi_{\mathrm{subst}}^\bot \lor (\varphi_{\mathrm{subst}} \land \psi^+) \in \mathrm{VAL}(\mathrm{MLInd})$ (since $\varphi_{\mathrm{subst}}$ is flat, partitioning $T = T_{\mathrm{bad}} \sqcup T_{\mathrm{good}}$ uniquely isolates the worlds satisfying $\varphi_{\mathrm{subst}}$).
   *(In the reverse direction, given any $\mathcal{M}, T$ over $\Phi$, expand $\mathcal{M}$ to $\mathcal{M}^*$ by setting $\pi^*(q_j) := \{w \in W \mid \mathcal{M}, w \models_{\mathrm{ML}} \theta_j\}$ so $\mathcal{M}^*, T \models \varphi_{\mathrm{subst}}$.)*

This completes the proof of the Main Theorem. $\square$

---

## 5. Scope Boundaries (What Is NOT Claimed)

- **Pure / unconditional independence fragment (`p⃗ ⊥_∅ q⃗` only):** Our hardness proof uses conditional atoms `dep(p⃗, q) = (q ⊥_{p⃗} q)` (matching Hannula 2019's definition of `MLInd`, `entailmentLMCS3.tex` L456–467). We do not claim whether the restricted unconditional-only fragment has the same lower bound.
- **Strict semantics (`MLInd_s`):** Excluded here (strict semantics lacks the lax $\Diamond$ rule of Lemma 2).
- **Restricted frame classes (`S4`, `S5`, trees):** Only general Kripke frames $\mathsf{K}$ (matching Hannula 2019) are claimed.
- **Verification status:** Written mathematical proof (not formally checked in Lean/Coq); [verify.py](verify.py) independently checks Lemma 2 (Core-Absorption + Sandwich Property vs. brute-force lax evaluator), Lemma 3 (team/edge minimality identities & size exponent), Lemma 4 (`γ_in` exhaustively on all $2^8$ teams), the full end-to-end $\Phi_{\mathcal{T}}$ reduction on a concrete $4 \times 4$ tiling (including all defect mutations and $\psi_H, \psi_V$ across all 256 cell pairs), and Section 4's $\varphi_{\mathrm{subst}}$ reduction in pure-stdlib zero-float arithmetic.
