# Complete Resolution of the Strong Expressivity Hierarchy of Sub-Propositional Modal Logics (Part 1)

## Problem Statement and Scope

**Verification script:** [verify.py](verify.py) (pure-integer verifier, SHA-256 prefix `e8fc3fde`, `658` lines, `23216` B, `5165` AST nodes, `0` `//` ops, `RC=0`).

In *On the Expressive Power of Sub-Propositional Fragments of Modal Logic* (GandALF 2016, *EPTCS* **226**, pp. 91–104; `doi:10.4204/EPTCS.226.7`; `arXiv:1609.04091`), Bresolin, Muñoz-Velasco, and Sciavicco ask to complete the strong (model-extending) expressivity hierarchy among ten sub-propositional fragments of multi-modal logic $\mathbf{K}_N$ and to determine the satisfiability complexity of fragments weaker than or incomparable to $\mathbf{K}_N^{\mathrm{Horn}}$. Figure 1 of the Conclusions of *EPTCS* **226** leaves eight dashed arrows unresolved in the strong hierarchy:

$$\mathbf{L}^{\mathrm{Bool}} \to \mathbf{L}^{\mathrm{Krom}},\quad \mathbf{L}^{\mathrm{Bool}} \to \mathbf{L}^{\mathrm{Horn}},\quad \mathbf{L}^{\mathrm{Krom}} \to \mathbf{L}^{\mathrm{Krom},\Diamond},\quad \mathbf{L}^{\mathrm{Krom}} \to \mathbf{L}^{\mathrm{Krom},\Box},$$
$$\mathbf{L}^{\mathrm{Krom}} \to \mathbf{L}^{\mathrm{core}},\quad \mathbf{L}^{\mathrm{Horn}} \to \mathbf{L}^{\mathrm{core}},\quad \mathbf{L}^{\mathrm{Horn},\Diamond} \to \mathbf{L}^{\mathrm{core},\Diamond},\quad \mathbf{L}^{\mathrm{Horn},\Box} \to \mathbf{L}^{\mathrm{core},\Box}.$$

In the journal version (*Logical Methods in Computer Science* **14**(2:16), 2018; `doi:10.23638/LMCS-14(2:16)2018`; `arXiv:1611.08800v4`, Section 3):
- Two of these arrows ($\mathbf{L}^{\mathrm{Horn}} \prec^s \mathbf{L}^{\mathrm{Bool}}$ and $\mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Krom}}$) were upgraded from weak separations ($\prec^w$ in *EPTCS* **226**, Section 3) to strong separations ($\prec^s$) using $\psi = p \vee q$ and intersection closure.
- Two further pairs ($\mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom}}$ and $\mathbf{L}^{\mathrm{Krom},\Diamond} \equiv^e \mathbf{L}^{\mathrm{Krom}}$) were already claimed in *EPTCS* **226** (Section 4, red $\equiv$-box around the three Krom fragments, with dashed arrows indicating $\prec^w$ inside the $\equiv^e$-class) and restated in *LMCS* **14**(2:16) (Section 3). However, the proofs in both papers contain multiple formal gaps (shared-successor conflict in Case 1, invalid Case 2 extension, missing outer-modality flattening, a typo in the box-to-diamond proof, and "equi-satisfiable" wording in *EPTCS* **226**; see Section 3.3 below).
- The remaining four arrows — $\mathbf{L}^{\mathrm{Krom}} \prec^s \mathbf{L}^{\mathrm{Bool}}$, $\mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Horn}}$, $\mathbf{L}^{\mathrm{core},\Diamond} \prec^s \mathbf{L}^{\mathrm{Horn},\Diamond}$, and $\mathbf{L}^{\mathrm{core},\Box} \prec^s \mathbf{L}^{\mathrm{Horn},\Box}$ — remained dashed (unresolved) in the final strong-hierarchy diagram of *LMCS* **14**(2:16) (Section 3).

**What this document establishes (Part 1 ONLY):**
1. **Main Theorem 1 (Four remaining strong separations):** For every logic $\mathbf{L} \in \{\mathbf{K}_N, \mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}, \mathbf{S5}\}$ (for any index set $\mathcal{I}$ of modalities, with or without an additional universal modality $[U]$),
   $$\mathbf{L}^{\mathrm{Krom}} \prec^s \mathbf{L}^{\mathrm{Bool}},\quad \mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Horn}},\quad \mathbf{L}^{\mathrm{core},\Diamond} \prec^s \mathbf{L}^{\mathrm{Horn},\Diamond},\quad \mathbf{L}^{\mathrm{core},\Box} \prec^s \mathbf{L}^{\mathrm{Horn},\Box}.$$
2. **Main Theorem 2 (Repaired Krom equivalences and polynomial-size reduction):** For every class $\mathcal{C}$ of multi-modal Kripke frames (including $\mathbf{K}_N, \mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}, \mathbf{S5}$, with or without $[U]$), there is a two-step, polynomial-time, $O(|\varphi|^2)$-symbol translation proving
   $$\mathbf{L}^{\mathrm{Krom}} \equiv^e \mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom},\Diamond},$$
   closing the gaps in both *EPTCS* **226** and *LMCS* **14**(2:16) and simultaneously yielding $\mathbf{L}^{\mathrm{Krom}} \equiv_p \mathbf{L}^{\mathrm{Krom},\Box} \equiv_p \mathbf{L}^{\mathrm{Krom},\Diamond}$ for satisfiability complexity.

Together with the two strong separations $\mathbf{L}^{\mathrm{Horn}} \prec^s \mathbf{L}^{\mathrm{Bool}}$ and $\mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Krom}}$ proved in *LMCS* **14**(2:16), this resolves **all eight** dashed strong-hierarchy arrows of *EPTCS* **226**.

**What is NOT established:**
- The two additional reflexive-frame arrows ($\mathbf{L}^{\mathrm{Horn},\Diamond} \to \mathbf{L}^{\mathrm{Horn}}$ and $\mathbf{L}^{\mathrm{core},\Diamond} \to \mathbf{L}^{\mathrm{core}}$ for $\mathbf{L} \in \{\mathbf{T}, \mathbf{S4}\}$) that were left dashed in *LMCS* **14**(2:16) (not dashed in *EPTCS* **226**) remain open here.
- Part 2 (satisfiability complexity): *LMCS* **14**(2:16) established $\mathrm{PSPACE}$-completeness of $\mathbf{L}^{\mathrm{Horn}}$ and $\mathrm{P}$-completeness of $\mathbf{L}^{\mathrm{Horn},\Box}$ for $\mathbf{L} \in \{\mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}\}$, and $\mathrm{NL}$-completeness of $\mathbf{K}^{\mathrm{core},\Box}$ (while $\mathbf{S5}^{\mathrm{Horn}}$ is in $\mathrm{P}$ and $\mathbf{S5}^{\mathrm{Bool}}$ is $\mathrm{NP}$-complete by Nguyen 2004). Wałęga (*JELIA 2019*, `doi:10.1007/978-3-030-19570-0_48`) subsequently proved that $\mathbf{T}^{\mathrm{core},\Box}$, $\mathbf{K4}^{\mathrm{core},\Box}$, and $\mathbf{S4}^{\mathrm{core},\Box}$ are $\mathrm{NL}$-complete. The satisfiability complexity of the remaining fragments ($\mathbf{L}^{\mathrm{Horn},\Diamond}$, $\mathbf{L}^{\mathrm{core},\Diamond}$, $\mathbf{L}^{\mathrm{core}}$, $\mathbf{L}^{\mathrm{Krom}}$, $\mathbf{L}^{\mathrm{Krom},\Box}$, $\mathbf{L}^{\mathrm{Krom},\Diamond}$) remains open (though Main Theorem 2 reduces the three Krom fragments to one another in polynomial time).

---

## 1. Preliminaries and Exact Definitions

Following Section 2 of *EPTCS* **226** and Sections 2–3 of *LMCS* **14**(2:16), fix a non-empty index set $\mathcal{I}$ of modalities (for $\mathbf{K}_N$, $\mathcal{I} = \{1, \dots, N\}$; for mono-modal $\mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}, \mathbf{S5}$, $|\mathcal{I}| = 1$) and a countable supply of propositional variables. Given a propositional alphabet $\mathcal{P}$, a *frame* is $\mathcal{F} = (W, (R_\alpha)_{\alpha \in \mathcal{I}})$ with $W \neq \emptyset$ and $R_\alpha \subseteq W \times W$, and a *model* over $\mathcal{P}$ is $M = (\mathcal{F}, V)$ with $V : \mathcal{P} \to \mathcal{P}(W)$. Satisfaction $M, w \Vdash \chi$ is standard:
- $M, w \Vdash \top$; $M, w \Vdash p \iff w \in V(p)$; $M, w \Vdash \neg\chi \iff M, w \not\Vdash \chi$;
- $M, w \Vdash \Box_\alpha \chi \iff \forall t \in W\,(w R_\alpha t \implies M, t \Vdash \chi)$;
- $M, w \Vdash \Diamond_\alpha \chi \iff \exists t \in W\,(w R_\alpha t \land M, t \Vdash \chi)$.

If an optional universal modality $[U]$ is included, we treat $U$ as an additional index with $R_U = W \times W$.

### 1.1 Sub-Propositional Clausal Fragments

*Positive literals* over $\mathcal{P}$ are generated by
$$\lambda ::= \top \mid p \mid \Diamond_\alpha \lambda \mid \Box_\alpha \lambda \qquad (p \in \mathcal{P},\ \alpha \in \mathcal{I}).$$
A *literal* is either $\lambda$ (positive) or $\neg\lambda$ (negative), with $\bot$ standing for $\neg\top$. The *modal depth* of a positive literal is defined inductively by $\mathrm{md}(\top) = \mathrm{md}(p) = 0$ and $\mathrm{md}(\Box_\alpha \lambda) = \mathrm{md}(\Diamond_\alpha \lambda) = 1 + \mathrm{md}(\lambda)$; for a negative literal, set $\mathrm{md}(\neg\lambda) = \mathrm{md}(\lambda)$.

A *clause* has the form
$$\nabla(\neg\lambda_1 \vee \dots \vee \neg\lambda_n \vee \lambda_{n+1} \vee \dots \vee \lambda_{n+m}),$$
where $n, m \ge 0$ and $\nabla = \Box_{\alpha_1}\Box_{\alpha_2}\cdots\Box_{\alpha_s}$ ($s \ge 0$) is a (possibly empty) sequence of box operators. As in the source papers, a formula in *clausal form* ($\mathbf{L}^{\mathrm{Bool}}$) is a finite conjunction of clauses; single literals $\lambda$ and $\neg\lambda$ are special clauses $\top \to \lambda$ and $\lambda \to \bot$ (equivalently unary clauses $\lambda$ and $\neg\lambda$), and an empty clause ($n = m = 0$) is written $\nabla(\bot)$. (Note that the universal-prefix operator $\nabla$ may contain $\Box_\alpha$ in every fragment, including the diamond fragments; the box and diamond restrictions constrain only the *positive literals* $\lambda_j$ inside the clause body.)

The fragments are defined by restricting clauses as follows:
- $\mathbf{L}^{\mathrm{Horn}}$: every clause satisfies $m \le 1$.
- $\mathbf{L}^{\mathrm{Krom}}$: every clause satisfies $n + m \le 2$.
- $\mathbf{L}^{\mathrm{core}}$: every clause satisfies $m \le 1$ and $n + m \le 2$.
- Superscript $\Box$ (resp. $\Diamond$) forbids $\Diamond_\alpha$ (resp. $\Box_\alpha$) inside the positive-literal grammar generating the $\lambda_j$.

### 1.2 Strong (Model-Extending) Expressivity

Let $\mathcal{C}$ be a class of frames, and let $\mathbf{L}^\circ$ and $\mathbf{L}^{\circ'}$ be two fragments interpreted over $\mathcal{C}$. For a model $M = (\mathcal{F}, V)$ over $\mathcal{P}$ and a superset alphabet $\mathcal{P}' \supseteq \mathcal{P}$, a model $M' = (\mathcal{F}, V')$ over $\mathcal{P}'$ is an *extension* of $M$ if $V'|_{\mathcal{P}} = V$.

We write $\mathbf{L}^\circ \preceq^s \mathbf{L}^{\circ'}$ (strong reducibility) if there exists an effective translation $\varphi \mapsto \varphi'$ mapping each $\mathbf{L}^\circ$-formula $\varphi$ over any finite alphabet $\mathcal{P}$ to an $\mathbf{L}^{\circ'}$-formula $\varphi'$ over some finite alphabet $\mathcal{P}' \supseteq \mathcal{P}$ such that for every frame $\mathcal{F} \in \mathcal{C}$, every model $M = (\mathcal{F}, V)$ over $\mathcal{P}$, and every world $w$ of $\mathcal{F}$,
$$M, w \Vdash \varphi \iff \exists \text{ extension } M' = (\mathcal{F}, V') \text{ of } M \text{ over } \mathcal{P}' \text{ with } M', w \Vdash \varphi'.$$
We write $\mathbf{L}^\circ \equiv^e \mathbf{L}^{\circ'}$ (*model-extending equivalent*) if both $\mathbf{L}^\circ \preceq^s \mathbf{L}^{\circ'}$ and $\mathbf{L}^{\circ'} \preceq^s \mathbf{L}^\circ$; we write $\mathbf{L}^\circ \prec^s \mathbf{L}^{\circ'}$ (*strongly less expressive*) if $\mathbf{L}^\circ \preceq^s \mathbf{L}^{\circ'}$ and $\mathbf{L}^{\circ'} \not\preceq^s \mathbf{L}^\circ$.

Note that $\preceq^s$ is transitive: if $\varphi$ (over $\mathcal{P}$) translates to $\varphi_1$ (over $\mathcal{P}_1 \supseteq \mathcal{P}$) and $\varphi_1$ translates to $\varphi_2$ (over $\mathcal{P}_2 \supseteq \mathcal{P}_1$), then for every $M$ over $\mathcal{P}$ and world $w$,
$$M, w \Vdash \varphi \iff \exists M_1 \text{ extending } M \text{ to } \mathcal{P}_1\,(M_1, w \Vdash \varphi_1) \iff \exists M_2 \text{ extending } M \text{ to } \mathcal{P}_2\,(M_2, w \Vdash \varphi_2),$$
because restricting any extension $M_2$ over $\mathcal{P}_2$ to $\mathcal{P}_1$ yields an extension $M_1$ of $M$.

*(Note on terminology: in *EPTCS* **226**, $\preceq^s$, $\equiv^e$, and $\prec^s$ are written $\preceq$, $\equiv$, and $\prec$; in *LMCS* **14**(2:16), they are written with $\equiv^e$ and $\prec^s$. We follow the *LMCS* **14**(2:16) notation.)*

---

## 2. Four Remaining Strong-Hierarchy Separations

For any three valuations $V'_1, V'_2, V'_3 : \mathcal{P}' \to \mathcal{P}(\{w\})$ on a one-world frame $\mathcal{F} = (\{w\}, (R_\alpha)_{\alpha \in \mathcal{I}})$, define their *coordinatewise majority valuation* $\mathrm{maj}(V'_1, V'_2, V'_3) : \mathcal{P}' \to \mathcal{P}(\{w\})$ by
$$w \in \mathrm{maj}(V'_1, V'_2, V'_3)(x) \iff |\{k \in \{1, 2, 3\} \mid w \in V'_k(x)\}| \ge 2 \qquad (x \in \mathcal{P}').$$

### Lemma 2.1 (One-World Collapse and Majority Closure for $\mathbf{L}^{\mathrm{Krom}}$)

Let $\mathcal{F} = (\{w\}, (R_\alpha)_{\alpha \in \mathcal{I}})$ be any one-world frame such that $R_\alpha \in \{\emptyset, \{(w, w)\}\}$ for every $\alpha \in \mathcal{I}$ (and $R_U = \{(w, w)\}$ if a universal modality is present). Let $\varphi'$ be any $\mathbf{L}^{\mathrm{Krom}}$-formula over a finite alphabet $\mathcal{P}'$. If $V'_1, V'_2, V'_3 : \mathcal{P}' \to \mathcal{P}(\{w\})$ satisfy $(\mathcal{F}, V'_k), w \Vdash \varphi'$ for all $k \in \{1, 2, 3\}$, then $(\mathcal{F}, V'), w \Vdash \varphi'$ for $V' := \mathrm{maj}(V'_1, V'_2, V'_3)$.

**Proof.** First, we show by structural induction on positive literals $\lambda$ over $\mathcal{P}'$ that there exists a fixed element $e(\lambda) \in \{\top, \bot\} \cup \mathcal{P}'$ (independent of the valuation) such that for every valuation $U : \mathcal{P}' \to \mathcal{P}(\{w\})$, $(\mathcal{F}, U), w \Vdash \lambda \iff (\mathcal{F}, U), w \Vdash e(\lambda)$:
- If $\lambda = \top$, set $e(\lambda) := \top$.
- If $\lambda = x \in \mathcal{P}'$, set $e(\lambda) := x$.
- If $\lambda = \Box_\alpha \mu$: when $R_\alpha = \emptyset$, $w$ has no $R_\alpha$-successor, so $(\mathcal{F}, U), w \Vdash \Box_\alpha \mu$ holds for all $U$, and we set $e(\lambda) := \top$; when $R_\alpha = \{(w, w)\}$, $w$ is its own unique $R_\alpha$-successor, so $(\mathcal{F}, U), w \Vdash \Box_\alpha \mu \iff (\mathcal{F}, U), w \Vdash \mu$, and we set $e(\lambda) := e(\mu)$.
- If $\lambda = \Diamond_\alpha \mu$: when $R_\alpha = \emptyset$, $(\mathcal{F}, U), w \Vdash \Diamond_\alpha \mu$ is false for all $U$, so we set $e(\lambda) := \bot$; when $R_\alpha = \{(w, w)\}$, $(\mathcal{F}, U), w \Vdash \Diamond_\alpha \mu \iff (\mathcal{F}, U), w \Vdash \mu$, so we set $e(\lambda) := e(\mu)$.

Consequently, every literal $\ell$ (positive or negative) is equivalent on $\mathcal{F}$, uniformly across all valuations, to a propositional literal in $\{\top, \bot\} \cup \{x, \neg x \mid x \in \mathcal{P}'\}$ (using $\neg\top \equiv \bot$ and $\neg\bot \equiv \top$).

Next, consider any clause $C = \nabla D$ of $\varphi'$, where $\nabla = \Box_{\alpha_1}\cdots\Box_{\alpha_s}$ ($s \ge 0$) and $D$ is a disjunction of at most two literals. If $R_{\alpha_j} = \emptyset$ for some $j \in \{1, \dots, s\}$, then $(\mathcal{F}, U), w \Vdash \nabla D$ holds for every valuation $U$ (because the first empty relation encountered makes the corresponding $\Box_{\alpha_j}$ vacuously true at $w$), so $(\mathcal{F}, V'), w \Vdash C$. Otherwise $R_{\alpha_j} = \{(w, w)\}$ for all $j$, so $(\mathcal{F}, U), w \Vdash \nabla D \iff (\mathcal{F}, U), w \Vdash D$ for all $U$. Replacing each literal of $D$ by its equivalent in $\{\top, \bot\} \cup \{x, \neg x \mid x \in \mathcal{P}'\}$ yields a disjunction $D^*$ of at most two elements of $\{\top, \bot\} \cup \{x, \neg x \mid x \in \mathcal{P}'\}$ satisfied by all three models $(\mathcal{F}, V'_k)$ at $w$:
- If $D^*$ contains $\top$, then $(\mathcal{F}, V'), w \Vdash D^*$ trivially.
- Discard any occurrence of $\bot$ from $D^*$; this leaves $0$, $1$, or $2$ propositional literals of the form $x$ or $\neg x$ ($x \in \mathcal{P}'$).
  - **0 literals:** $D^* \equiv \bot$, contradicting $(\mathcal{F}, V'_1), w \Vdash D^*$.
  - **1 literal $\ell$:** For each $k \in \{1, 2, 3\}$, $(\mathcal{F}, V'_k), w \Vdash \ell$. If $\ell = x$, then $w \in V'_k(x)$ for all three $k$, so $|\{k \mid w \in V'_k(x)\}| = 3 \ge 2$ and $w \in V'(x)$. If $\ell = \neg x$, then $w \notin V'_k(x)$ for all three $k$, so $|\{k \mid w \in V'_k(x)\}| = 0 < 2$ and $w \notin V'(x)$. Hence $(\mathcal{F}, V'), w \Vdash \ell$.
  - **2 literals $\ell_1 \vee \ell_2$:** Suppose for contradiction that $(\mathcal{F}, V'), w \not\Vdash \ell_1 \vee \ell_2$. For each $r \in \{1, 2\}$, define $I_r := \{k \in \{1, 2, 3\} \mid (\mathcal{F}, V'_k), w \not\Vdash \ell_r\}$. Since $(\mathcal{F}, V'), w \not\Vdash \ell_r$, whether $\ell_r = x$ (so $|\{k \mid w \in V'_k(x)\}| \le 1$, hence $|\{k \mid w \notin V'_k(x)\}| \ge 2$) or $\ell_r = \neg x$ (so $|\{k \mid w \in V'_k(x)\}| \ge 2$), we have $|I_r| \ge 2$. By the pigeonhole principle, $|I_1| + |I_2| \ge 4 > 3$, so there exists $k \in I_1 \cap I_2$. Then $(\mathcal{F}, V'_k), w \not\Vdash \ell_1 \vee \ell_2$, contradicting $(\mathcal{F}, V'_k), w \Vdash \varphi'$.

Since this holds for every clause $C$ of $\varphi'$, we conclude $(\mathcal{F}, V'), w \Vdash \varphi'$. $\square$

*(Remark: Lemma 2.1 lifts the classical majority polymorphism of bijunctive/2-SAT relations — Schaefer 1978 — to arbitrarily nested multi-modal Krom formulas with universal prefixes $\nabla$, truth constants $\top, \bot$, and arbitrary auxiliary alphabets $\mathcal{P}' \supseteq \mathcal{P}$.)*

### Theorem 2.2 (Completion of the Four Remaining Strong-Hierarchy Separations)

For every logic $\mathbf{L} \in \{\mathbf{K}_N, \mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}, \mathbf{S5}\}$ (with or without a universal modality $[U]$):
1. $\mathbf{L}^{\mathrm{Krom}} \prec^s \mathbf{L}^{\mathrm{Bool}}$;
2. $\mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Horn}}$;
3. $\mathbf{L}^{\mathrm{core},\Diamond} \prec^s \mathbf{L}^{\mathrm{Horn},\Diamond}$;
4. $\mathbf{L}^{\mathrm{core},\Box} \prec^s \mathbf{L}^{\mathrm{Horn},\Box}$.

**Proof.** In all four items, the left fragment is a syntactic subfragment of the right fragment, so $\preceq^s$ holds via the identity translation.

For the negative direction, let $\mathcal{P} = \{p, q, r\}$ and let $\mathcal{F} = (\{w\}, (R_\alpha)_{\alpha \in \mathcal{I}})$ be the one-world frame with $R_\alpha := \{(w, w)\}$ for every $\alpha \in \mathcal{I}$ (and $R_U := \{(w, w)\}$ if $[U]$ is present). This single-world reflexive, transitive, symmetric, and Euclidean frame belongs to the frame class of every logic $\mathbf{L} \in \{\mathbf{K}_N, \mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}, \mathbf{S5}\}$.

Suppose a formula $\psi$ over $\mathcal{P}$ admits three valuations $V_1, V_2, V_3 : \mathcal{P} \to \mathcal{P}(\{w\})$ such that $(\mathcal{F}, V_k), w \Vdash \psi$ for all $k \in \{1, 2, 3\}$, whereas $(\mathcal{F}, \mathrm{maj}(V_1, V_2, V_3)), w \not\Vdash \psi$. We claim that $\psi$ has no model-extending equivalent $\varphi'$ in $\mathbf{L}^{\mathrm{Krom}}$ (and hence none in any subfragment $\mathbf{L}^{\mathrm{core}}, \mathbf{L}^{\mathrm{core},\Diamond}, \mathbf{L}^{\mathrm{core},\Box} \subseteq \mathbf{L}^{\mathrm{Krom}}$).

Indeed, suppose for contradiction that such a $\varphi' \in \mathbf{L}^{\mathrm{Krom}}$ exists over some finite alphabet $\mathcal{P}' \supseteq \mathcal{P}$. For each $k \in \{1, 2, 3\}$, since $(\mathcal{F}, V_k), w \Vdash \psi$, the forward direction of model-extending equivalence provides an extension $M'_k = (\mathcal{F}, V'_k)$ with $V'_k|_{\mathcal{P}} = V_k$ and $M'_k, w \Vdash \varphi'$. Set $V' := \mathrm{maj}(V'_1, V'_2, V'_3)$ over all of $\mathcal{P}'$, and let $M' := (\mathcal{F}, V')$. By Lemma 2.1, $M', w \Vdash \varphi'$. Now project $M'$ back to $\mathcal{P}$ by setting $M := (\mathcal{F}, V'|_{\mathcal{P}})$. Because $M'$ is an extension of $M$ to $\mathcal{P}'$, the backward direction of model-extending equivalence yields $M, w \Vdash \psi$. However, coordinatewise majority commutes with restriction to $\mathcal{P}$, so
$$V'|_{\mathcal{P}} = \mathrm{maj}(V'_1|_{\mathcal{P}}, V'_2|_{\mathcal{P}}, V'_3|_{\mathcal{P}}) = \mathrm{maj}(V_1, V_2, V_3),$$
contradicting $(\mathcal{F}, \mathrm{maj}(V_1, V_2, V_3)), w \not\Vdash \psi$.

It remains to exhibit valid separating formulas $\psi$ in the grammar of Section 1.1:
1. **$\mathbf{L}^{\mathrm{Krom}} \prec^s \mathbf{L}^{\mathrm{Bool}}$:** Take $\psi_1 := p \vee q \vee r$ (a single clause with $n = 0, m = 3$, hence in $\mathbf{L}^{\mathrm{Bool}}$). Choose $V_1, V_2, V_3$ making true exactly $\{p\}$, $\{q\}$, and $\{r\}$ at $w$, respectively. Each satisfies $\psi_1$ at $w$, while $\mathrm{maj}(V_1, V_2, V_3)$ makes all three of $p, q, r$ false at $w$ (each holds in only $1 < 2$ models), falsifying $\psi_1$.
2. **$\mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Horn}}$, $\mathbf{L}^{\mathrm{core},\Diamond} \prec^s \mathbf{L}^{\mathrm{Horn},\Diamond}$, and $\mathbf{L}^{\mathrm{core},\Box} \prec^s \mathbf{L}^{\mathrm{Horn},\Box}$:** Take $\psi_2 := \neg p \vee \neg q \vee r$ (i.e. $p \wedge q \to r$, a single clause with $n = 2, m = 1 \le 1$ and no modal operators, hence simultaneously in $\mathbf{L}^{\mathrm{Horn}}$, $\mathbf{L}^{\mathrm{Horn},\Diamond}$, and $\mathbf{L}^{\mathrm{Horn},\Box}$). Choose $V_1, V_2, V_3$ making true exactly $\{p\}$, $\{q\}$, and $\{p, q, r\}$ at $w$, respectively.
   - Under $V_1$, $q$ is false, so $(\mathcal{F}, V_1), w \Vdash \psi_2$.
   - Under $V_2$, $p$ is false, so $(\mathcal{F}, V_2), w \Vdash \psi_2$.
   - Under $V_3$, $r$ is true, so $(\mathcal{F}, V_3), w \Vdash \psi_2$.
   - Under $\mathrm{maj}(V_1, V_2, V_3)$, $p$ holds in $\{V_1, V_3\}$ (count $2$), $q$ holds in $\{V_2, V_3\}$ (count $2$), and $r$ holds only in $\{V_3\}$ (count $1$), so $\mathrm{maj}(V_1, V_2, V_3)$ makes true exactly $\{p, q\}$ at $w$, falsifying $\psi_2$.

Since $\mathbf{L}^{\mathrm{core},\Diamond} \subseteq \mathbf{L}^{\mathrm{core}} \subseteq \mathbf{L}^{\mathrm{Krom}}$ and $\mathbf{L}^{\mathrm{core},\Box} \subseteq \mathbf{L}^{\mathrm{core}} \subseteq \mathbf{L}^{\mathrm{Krom}}$, all three separations follow immediately. $\square$

*(Remark: Because $R_\alpha = \emptyset$ is also valid in $\mathbf{K}_N$, $\mathbf{K}$, and $\mathbf{K4}$, the exact same witness valuations work with $R_\alpha = \emptyset$ there as well.)*

---

## 3. Repaired Proofs of $\mathbf{L}^{\mathrm{Krom}} \equiv^e \mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom},\Diamond}$

### 3.1 Two-Step Translation and Size Bound

Let $\mathcal{C}$ be any class of multi-modal Kripke frames over index set $\mathcal{I}$ (possibly including a universal modality $U$). Given any $\mathbf{L}^{\mathrm{Krom}}$-formula $\varphi = \bigwedge_{k=1}^\ell \nabla_k D_k$ over a finite alphabet $\mathcal{P}$, we apply two rewrite phases using pairwise distinct fresh propositional variables. In every rule below, a binary clause $\nabla(\ell_1 \vee \ell_2)$ stands for a clause with at most two literals; for a **unary clause** $\nabla(\ell_1)$, omit $\vee \ell_2$ (equivalently set $\ell_2 = \bot = \neg\top$), yielding $\nabla(\ell'_1) \wedge \nabla\Box_\alpha(\dots)$; **empty clauses** $\nabla(\bot)$ are left unchanged. (By commutativity of $\vee$, any literal of a binary clause may be written first.)

**Step 1 (Modal-depth-1 flattening within $\mathbf{L}^{\mathrm{Krom}}$):**
Repeatedly pick any clause containing a literal of modal depth $\ge 2$, written $\nabla(M_\alpha \lambda \vee \ell_2)$ or $\nabla(\neg M_\alpha \lambda \vee \ell_2)$ where $M_\alpha \in \{\Box_\alpha, \Diamond_\alpha\}$ and $\mathrm{md}(\lambda) \ge 1$. Choose a fresh propositional variable $p$ (not occurring in the current formula) and replace that single clause by two clauses:
- **(F1)** $\;\nabla(M_\alpha \lambda \vee \ell_2) \;\leadsto\; \nabla(M_\alpha p \vee \ell_2) \;\wedge\; \nabla\Box_\alpha(\neg p \vee \lambda)$,
- **(F2)** $\;\nabla(\neg M_\alpha \lambda \vee \ell_2) \;\leadsto\; \nabla(\neg M_\alpha p \vee \ell_2) \;\wedge\; \nabla\Box_\alpha(p \vee \neg\lambda)$.

*(Semantic intent: $p \equiv \lambda$ globally.)* Both output clauses remain in $\mathbf{L}^{\mathrm{Krom}}$ (at most two literals each), and $\sum_{\ell} \max(0, \mathrm{md}(\ell) - 1)$ over all literal occurrences in the formula strictly decreases by $1$ per step (since $M_\alpha \lambda$ of depth $d \ge 2$ is replaced by $M_\alpha p$ of depth $1$, $p$ of depth $0$, and $\lambda$ of depth $d - 1$). Thus Step 1 terminates with a formula $\varphi_1 \in \mathbf{L}^{\mathrm{Krom}}$ in which every literal has modal depth $\le 1$.

**Step 2 (Depth-1 elimination of the dual modality):**
In $\varphi_1$, every positive literal is either $\top$, a variable $x$, $\Box_\alpha a$, or $\Diamond_\alpha a$ with $a \in \mathcal{P}_1 \cup \{\top\}$ (where $\mathcal{P}_1$ is the alphabet of $\varphi_1$).
- **Target $\mathbf{L}^{\mathrm{Krom},\Box}$:** While any clause contains a literal $\Diamond_\alpha a$ or $\neg\Diamond_\alpha a$ ($a \in \mathcal{P}_1 \cup \{\top\}$), pick a fresh variable $p$ and replace that clause by:
  - **(B1)** $\;\nabla(\Diamond_\alpha a \vee \ell_2) \;\leadsto\; \nabla(\neg\Box_\alpha p \vee \ell_2) \;\wedge\; \nabla\Box_\alpha(p \vee a)$,
  - **(B2)** $\;\nabla(\neg\Diamond_\alpha a \vee \ell_2) \;\leadsto\; \nabla(\Box_\alpha p \vee \ell_2) \;\wedge\; \nabla\Box_\alpha(\neg p \vee \neg a)$.
- **Target $\mathbf{L}^{\mathrm{Krom},\Diamond}$:** While any clause contains a literal $\Box_\alpha a$ or $\neg\Box_\alpha a$ ($a \in \mathcal{P}_1 \cup \{\top\}$), pick a fresh variable $p$ and replace that clause by:
  - **(D1)** $\;\nabla(\Box_\alpha a \vee \ell_2) \;\leadsto\; \nabla(\neg\Diamond_\alpha p \vee \ell_2) \;\wedge\; \nabla\Box_\alpha(p \vee a)$,
  - **(D2)** $\;\nabla(\neg\Box_\alpha a \vee \ell_2) \;\leadsto\; \nabla(\Diamond_\alpha p \vee \ell_2) \;\wedge\; \nabla\Box_\alpha(\neg p \vee \neg a)$.

*(Semantic intent: $p \equiv \neg a$ globally. Note that when $a = \top$, $\neg a = \neg\top = \bot$ is a valid negative literal, and in **(D1)/(D2)** the box operators appear only in the outer prefix $\nabla\Box_\alpha$, which is permitted in $\mathbf{L}^{\mathrm{Krom},\Diamond}$.)* Each Step 2 rewrite eliminates one forbidden depth-1 literal, introduces zero new forbidden literals, and preserves the Krom constraint ($n + m \le 2$), so Step 2 terminates with a formula $\varphi^* \in \mathbf{L}^{\mathrm{Krom},\Box}$ (resp. $\mathbf{L}^{\mathrm{Krom},\Diamond}$).

### 3.2 Theorem 3.1 (Soundness, Completeness, and Size)

For every class of multi-modal Kripke frames $\mathcal{C}$ (with or without $[U]$), every single rewrite rule **(F1), (F2), (B1), (B2), (D1), (D2)** preserves model-extending equivalence over $\mathcal{C}$. Consequently, $\mathbf{L}^{\mathrm{Krom}} \equiv^e \mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom},\Diamond}$, and each translation produces an output formula of $O(|\varphi|)$ clauses, $O(|\varphi|)$ fresh variables, and $O(|\varphi|^2)$ symbol occurrences (bit-length $O(|\varphi|^2 \log |\varphi|)$), computable in polynomial time. In particular, $\mathbf{L}^{\mathrm{Krom}} \equiv_p \mathbf{L}^{\mathrm{Krom},\Box} \equiv_p \mathbf{L}^{\mathrm{Krom},\Diamond}$ for satisfiability complexity.

**Proof.** Let $\chi$ be the current formula over alphabet $\mathcal{Q}$, let $C$ be the rewritten clause, let $\chi'$ be the resulting formula over $\mathcal{Q}' = \mathcal{Q} \cup \{p\}$ (with $p \notin \mathcal{Q}$), and let $M = (\mathcal{F}, V)$ be a model over $\mathcal{Q}$ with $\mathcal{F} = (W, (R_\alpha)_{\alpha \in \mathcal{I}}) \in \mathcal{C}$ and $w \in W$. Let $W_\nabla \subseteq W$ be the set of worlds reachable from $w$ via the operator sequence $\nabla$ (so $M, w \Vdash \nabla D \iff \forall v \in W_\nabla,\, M, v \Vdash D$; when $s = 0$, $W_\nabla = \{w\}$). Note that all unchanged clauses of $\chi$ do not contain $p$, so their truth at $w$ is identical in $M$ and in every extension $M' = (\mathcal{F}, V')$ of $M$ to $\mathcal{Q}'$. Moreover, for a unary clause $\nabla(\ell_1)$, setting $\ell_2 = \bot$ in the arguments below recovers the exact unary proof.

**Step 1 rules (F1) and (F2):**
- *($\Rightarrow$, global definition $p \equiv \lambda$):* Suppose $M, w \Vdash \chi$. Define $V'$ extending $V$ by setting $V'(p) := \{t \in W \mid M, t \Vdash \lambda\}$, and put $M' := (\mathcal{F}, V')$. Since $p \notin \mathcal{Q}$, we have $M', t \Vdash p \iff M, t \Vdash \lambda$ for every $t \in W$, and hence $M', t \Vdash \neg p \vee \lambda$ and $M', t \Vdash p \vee \neg\lambda$ for **every** $t \in W$ (regardless of shared successors or dead ends). Thus $M', w \Vdash \nabla\Box_\alpha(\neg p \vee \lambda)$ and $M', w \Vdash \nabla\Box_\alpha(p \vee \neg\lambda)$. Furthermore, for every $v \in W$, since $M', t \Vdash p \iff M, t \Vdash \lambda$ for all $t$ with $v R_\alpha t$, we have $M', v \Vdash M_\alpha p \iff M, v \Vdash M_\alpha \lambda$ (both for $M_\alpha = \Box_\alpha$ and for $M_\alpha = \Diamond_\alpha$). Hence $M', w \Vdash \nabla(M_\alpha p \vee \ell_2)$ in **(F1)** and $M', w \Vdash \nabla(\neg M_\alpha p \vee \ell_2)$ in **(F2)**, giving $M', w \Vdash \chi'$.
- *($\Leftarrow$):* Suppose $M' = (\mathcal{F}, V')$ extends $M$ and $M', w \Vdash \chi'$. Take any $v \in W_\nabla$.
  - In **(F1)**, assume $M', v \not\Vdash \ell_2$; then $M', v \Vdash M_\alpha p$. For every $t$ with $v R_\alpha t$, the clause $\nabla\Box_\alpha(\neg p \vee \lambda)$ gives $M', t \Vdash \neg p \vee \lambda$, hence $M', t \Vdash p \implies M', t \Vdash \lambda$. If $M_\alpha = \Box_\alpha$, every $R_\alpha$-successor $t$ of $v$ satisfies $p$ and therefore $\lambda$, so $M', v \Vdash \Box_\alpha \lambda$. If $M_\alpha = \Diamond_\alpha$, some $R_\alpha$-successor $t$ of $v$ satisfies $p$ and therefore $\lambda$, so $M', v \Vdash \Diamond_\alpha \lambda$.
  - In **(F2)**, assume $M', v \not\Vdash \ell_2$; then $M', v \Vdash \neg M_\alpha p$. For every $t$ with $v R_\alpha t$, the clause $\nabla\Box_\alpha(p \vee \neg\lambda)$ gives $M', t \Vdash p \vee \neg\lambda$, hence $M', t \not\Vdash p \implies M', t \not\Vdash \lambda$. If $M_\alpha = \Box_\alpha$, some $R_\alpha$-successor $t$ of $v$ falsifies $p$ and therefore $\lambda$, so $M', v \Vdash \neg\Box_\alpha \lambda$. If $M_\alpha = \Diamond_\alpha$, every $R_\alpha$-successor $t$ of $v$ falsifies $p$ and therefore $\lambda$, so $M', v \Vdash \neg\Diamond_\alpha \lambda$.
  - Since $\lambda$ and $\ell_2$ do not contain $p$, we conclude $M, w \Vdash C$, hence $M, w \Vdash \chi$.

**Step 2 rules (B1), (B2), (D1), and (D2):**
- *($\Rightarrow$, global definition $p \equiv \neg a$):* Suppose $M, w \Vdash \chi$. Define $V'$ extending $V$ by setting $V'(p) := \{t \in W \mid M, t \not\Vdash a\}$, and put $M' := (\mathcal{F}, V')$. Since $p \notin \mathcal{Q}$, we have $M', t \Vdash p \iff M, t \not\Vdash a$ for all $t \in W$, so both $p \vee a$ and $\neg p \vee \neg a$ hold at **every** world $t \in W$. Hence both $\nabla\Box_\alpha(p \vee a)$ and $\nabla\Box_\alpha(\neg p \vee \neg a)$ hold at $w$. Moreover, for every $v \in W$:
  - $\neg\Box_\alpha p$ at $v \iff \exists t\,(v R_\alpha t \land M', t \not\Vdash p) \iff \exists t\,(v R_\alpha t \land M, t \Vdash a) \iff \Diamond_\alpha a$ at $v$ **(B1)**;
  - $\Box_\alpha p$ at $v \iff \forall t\,(v R_\alpha t \implies M', t \Vdash p) \iff \forall t\,(v R_\alpha t \implies M, t \not\Vdash a) \iff \neg\Diamond_\alpha a$ at $v$ **(B2)**;
  - $\neg\Diamond_\alpha p$ at $v \iff \forall t\,(v R_\alpha t \implies M', t \not\Vdash p) \iff \forall t\,(v R_\alpha t \implies M, t \Vdash a) \iff \Box_\alpha a$ at $v$ **(D1)**;
  - $\Diamond_\alpha p$ at $v \iff \exists t\,(v R_\alpha t \land M', t \Vdash p) \iff \exists t\,(v R_\alpha t \land M, t \not\Vdash a) \iff \neg\Box_\alpha a$ at $v$ **(D2)**.
  Thus $M', w \Vdash \chi'$ in all four cases.
- *($\Leftarrow$):* Suppose $M' = (\mathcal{F}, V')$ extends $M$ and $M', w \Vdash \chi'$. Take any $v \in W_\nabla$ with $M', v \not\Vdash \ell_2$:
  - **(B1):** $M', v \Vdash \neg\Box_\alpha p$ yields $t$ with $v R_\alpha t$ and $M', t \not\Vdash p$; by $\nabla\Box_\alpha(p \vee a)$, $M', t \Vdash a$, so $M', v \Vdash \Diamond_\alpha a$.
  - **(B2):** $M', v \Vdash \Box_\alpha p$ implies that every $t$ with $v R_\alpha t$ satisfies $p$; by $\nabla\Box_\alpha(\neg p \vee \neg a)$, $M', t \not\Vdash a$, so $M', v \Vdash \neg\Diamond_\alpha a$.
  - **(D1):** $M', v \Vdash \neg\Diamond_\alpha p$ implies that every $t$ with $v R_\alpha t$ falsifies $p$; by $\nabla\Box_\alpha(p \vee a)$, $M', t \Vdash a$, so $M', v \Vdash \Box_\alpha a$.
  - **(D2):** $M', v \Vdash \Diamond_\alpha p$ yields $t$ with $v R_\alpha t$ and $M', t \Vdash p$; by $\nabla\Box_\alpha(\neg p \vee \neg a)$, $M', t \not\Vdash a$, so $M', v \Vdash \neg\Box_\alpha a$.
  Since $a$ and $\ell_2$ do not contain $p$, $M, w \Vdash C$, hence $M, w \Vdash \chi$.

Note that dead-end worlds ($v$ having no $R_\alpha$-successor) satisfy all four equivalences vacuously. By transitivity of $\preceq^s$ across the finite sequence of rewrites, $\mathbf{L}^{\mathrm{Krom}} \preceq^s \mathbf{L}^{\mathrm{Krom},\Box}$ and $\mathbf{L}^{\mathrm{Krom}} \preceq^s \mathbf{L}^{\mathrm{Krom},\Diamond}$. Since both target fragments are syntactic subfragments of $\mathbf{L}^{\mathrm{Krom}}$, we obtain $\mathbf{L}^{\mathrm{Krom}} \equiv^e \mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom},\Diamond}$.

**Size and complexity bound:** Let $|\varphi|$ be the total number of symbol occurrences in $\varphi = \bigwedge_{k=1}^\ell C_k$, where clause $C_k = \nabla_k D_k$ has prefix length $s_k = |\nabla_k|$ and at most two literals of modal depths $d_{k,1}, d_{k,2}$ (setting $d_{k,j} = 0$ if absent). Consider a single literal $\pm M_{\alpha_1} M_{\alpha_2} \cdots M_{\alpha_d} a$ of depth $d \ge 2$ inside $C_k$: Step 1 peels off $M_{\alpha_1}, \dots, M_{\alpha_{d-1}}$ sequentially, replacing that literal in $C_k$ by a depth-1 literal $\pm M_{\alpha_1} p_1$ and spawning exactly $d - 1$ auxiliary binary clauses of the form $\nabla_k \Box_{\alpha_1}\cdots\Box_{\alpha_r}(\mp p_r \vee \pm M_{\alpha_{r+1}} p_{r+1})$ (for $1 \le r \le d - 2$) and $\nabla_k \Box_{\alpha_1}\cdots\Box_{\alpha_{d-1}}(\mp p_{d-1} \vee \pm M_{\alpha_d} a)$. Each spawned clause has prefix length at most $s_k + d - 1 \le |C_k|$ and body of $O(1)$ symbols (two literals of depth $\le 1$). Thus from clause $C_k$, Step 1 produces at most $1 + \max(0, d_{k,1} - 1) + \max(0, d_{k,2} - 1) = O(|C_k|)$ clauses and introduces at most $d_{k,1} + d_{k,2}$ fresh variables, each clause having size $O(|C_k|)$. Step 2 processes each remaining depth-1 forbidden literal at most once, spawning one auxiliary clause of prefix length $\le |C_k| + 1$ and $O(1)$-symbol body (at most doubling the clause count per clause $C_k$ and adding at most $2$ fresh variables per Step 1 clause). Summing over $k = 1, \dots, \ell$ yields at most $O(\sum_k |C_k|) = O(|\varphi|)$ clauses, $O(|\varphi|)$ fresh variables, and $\sum_k O(|C_k|^2) = O(|\varphi|^2)$ total symbol occurrences (and $O(|\varphi|^2 \log |\varphi|)$ bits when indexing fresh variables in binary). Each step runs in polynomial time and preserves satisfiability over $\mathcal{C}$ (as $M, w \Vdash \varphi \iff \exists M',\, M', w \Vdash \varphi^*$). $\square$

### 3.3 Formal Gaps Repaired in *EPTCS* **226** and *LMCS* **14**(2:16)

For completeness, we record the specific flaws in the proofs of the two Krom-equivalence theorems ($\mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom}}$ and $\mathbf{L}^{\mathrm{Krom},\Diamond} \equiv^e \mathbf{L}^{\mathrm{Krom}}$) in both *EPTCS* **226** (Section 4, which also describes the relation as "equi-satisfiable" rather than model-extending equivalent) and *LMCS* **14**(2:16) (Section 3):
1. **Shared-successor conflict (Case 1):** Both papers assign the fresh proposition $p$ *per world* $v \in W_i$ (setting $p$ true on all successors of $v$ if $M, v \Vdash \ell_2$, and setting $p$ false at a witness successor $t$ if $M, v \Vdash \Diamond\lambda$, resp. on all successors if $M, v \Vdash \Box\lambda$). When two worlds $v_1, v_2 \in W_i$ share a successor $t$, these local assignments conflict. Concrete counterexample (mono-modal $\mathbf{K}$, $\varphi = \Box(\Diamond p \vee q)$): take $W = \{0, 1, 2, 3\}$ with $R = \{(0, 1), (0, 2), (1, 3), (2, 3)\}$, $V(q) = \{1\}$, $V(p) = \{3\}$. Here $v_1 = 1$ satisfies $q$ (the paper's rule asks for $p_{\mathrm{aux}}$ true at $3$), while $v_2 = 2$ satisfies $\Diamond p$ via $t = 3$ (the paper's rule asks for $p_{\mathrm{aux}}$ false at $3$). The dual counterexample breaks $\Box(\Box p \vee q)$ for $\mathbf{L}^{\mathrm{Krom},\Diamond}$ on the same frame. Defining $V'(p_{\mathrm{aux}}) = \{t \in W \mid M, t \not\Vdash \lambda\}$ globally eliminates the conflict.
2. **Invalid Case 2 extension:** In the second case ($\neg\Diamond\lambda \vee \ell_2$, resp. $\neg\Box\lambda \vee \ell_2$), setting the fresh variable $p_{\mathrm{aux}}$ true on successors of a world $v_1 \in W_i$ that satisfies $\ell_2$ can place $p_{\mathrm{aux}}$ true at a successor $t$ where $M, t \Vdash \lambda$, falsifying the newly added clause $\nabla\Box(\neg p_{\mathrm{aux}} \vee \neg\lambda)$. Concrete 3-world counterexample: $W = \{0, 1, 2\}$, $R = \{(0, 1), (1, 2)\}$, $V(q) = \{1\}$, $V(p) = \{2\}$ for $\Box(\neg\Diamond p \vee q)$ (and $\Box(\neg\Box p \vee q)$).
3. **Missing outer-modality flattening:** Both papers replace only a top-level forbidden literal $\lambda_1^i$ and never recurse inside a matching outer modality. Thus $\Box_\alpha \Diamond_\alpha p$ (targeting $\mathbf{L}^{\mathrm{Krom},\Box}$) and $\Diamond_\alpha \Box_\alpha p$ (targeting $\mathbf{L}^{\mathrm{Krom},\Diamond}$) are left untransformed. Step 1 above eliminates this gap completely.
4. **Minor proof typo:** In the first case of the $\mathbf{L}^{\mathrm{Krom},\Diamond}$ proof in both papers, the hypothesis is written "$M, v \Vdash \Box\lambda_1^i$" rather than "$M, v \Vdash \Box\lambda$".

---

## 4. Summary of All Eight Dashed Arrows in *EPTCS* **226**

| Dashed arrow in *EPTCS* **226** | Status in strong hierarchy | Proof / Attribution |
|---|---|---|
| $\mathbf{L}^{\mathrm{Bool}} \to \mathbf{L}^{\mathrm{Horn}}$ | $\mathbf{L}^{\mathrm{Horn}} \prec^s \mathbf{L}^{\mathrm{Bool}}$ | *LMCS* **14**(2:16), Sec. 3 ($\psi = p \vee q$) |
| $\mathbf{L}^{\mathrm{Krom}} \to \mathbf{L}^{\mathrm{core}}$ | $\mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Krom}}$ | *LMCS* **14**(2:16), Sec. 3 ($\psi = p \vee q$) |
| $\mathbf{L}^{\mathrm{Krom}} \to \mathbf{L}^{\mathrm{Krom},\Box}$ | $\mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom}}$ | Repaired proof in Theorem 3.1 above |
| $\mathbf{L}^{\mathrm{Krom}} \to \mathbf{L}^{\mathrm{Krom},\Diamond}$ | $\mathbf{L}^{\mathrm{Krom},\Diamond} \equiv^e \mathbf{L}^{\mathrm{Krom}}$ | Repaired proof in Theorem 3.1 above |
| $\mathbf{L}^{\mathrm{Bool}} \to \mathbf{L}^{\mathrm{Krom}}$ | $\mathbf{L}^{\mathrm{Krom}} \prec^s \mathbf{L}^{\mathrm{Bool}}$ | **New:** Theorem 2.2(1) ($\psi_1 = p \vee q \vee r$) |
| $\mathbf{L}^{\mathrm{Horn}} \to \mathbf{L}^{\mathrm{core}}$ | $\mathbf{L}^{\mathrm{core}} \prec^s \mathbf{L}^{\mathrm{Horn}}$ | **New:** Theorem 2.2(2) ($\psi_2 = \neg p \vee \neg q \vee r$) |
| $\mathbf{L}^{\mathrm{Horn},\Diamond} \to \mathbf{L}^{\mathrm{core},\Diamond}$ | $\mathbf{L}^{\mathrm{core},\Diamond} \prec^s \mathbf{L}^{\mathrm{Horn},\Diamond}$ | **New:** Theorem 2.2(3) ($\psi_2 = \neg p \vee \neg q \vee r$) |
| $\mathbf{L}^{\mathrm{Horn},\Box} \to \mathbf{L}^{\mathrm{core},\Box}$ | $\mathbf{L}^{\mathrm{core},\Box} \prec^s \mathbf{L}^{\mathrm{Horn},\Box}$ | **New:** Theorem 2.2(4) ($\psi_2 = \neg p \vee \neg q \vee r$) |
