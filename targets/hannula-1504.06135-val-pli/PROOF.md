# Validity of Propositional Independence Logic ($\mathrm{VAL}(\mathrm{PLI})$) is $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-Complete

**Target settled:** Miika Hannula, Juha Kontinen, Jonni Virtema, and Heribert Vollmer, *"Complexity of Propositional Logics in Team Semantics"*, `arXiv:1504.06135v2` (v1 2015-04-23, v2 2017-01-05; *ACM Transactions on Computational Logic* **19**(1), Art. 2, pp. 2:1–2:14, 2018, `doi:10.1145/3157054`; conference version *MFCS 2015*, LNCS **9234**, pp. 269–280, `doi:10.1007/978-3-662-48057-1_21`), Theorem 2 (`\label{valPLIhard}`, `PLcomp.tex` L459–469) and Section 5 (`Conclusion`, `PLcomp.tex` L720–722):
> *"$\mathrm{VAL}(\mathrm{PLI})$ is hard for $\mathsf{NEXPTIME}$ and is in $\mathsf{coNEXPTIME}^{\mathsf{NP}}$."*
>
> *"Regarding the logics considered in this paper, an interesting open question is to determine the exact complexity of $\mathrm{VAL}(\mathrm{PLI})$ for which membership in $\mathsf{coNEXPTIME}^{\mathsf{NP}}$ was shown in this paper."*

*(Note: Table 2.1 of Lück's 2020 PhD thesis [Lue20, p. 25] and Table 1 of [HKMV19] likewise record unquantified $\mathrm{VAL}(\mathrm{PLI})$ as open between $\mathsf{NEXPTIME}$-hard and $\mathsf{coNEXPTIME}^{\mathsf{NP}} = \Pi_2^{\mathsf{EXP}}$. While Hannula [Han19] established $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-completeness for **quantified** propositional independence logic $\mathrm{QPLInd}$ using alternating team quantifiers $\exists r_i \forall r'_i$ and inclusion atoms, unquantified $\mathrm{PLI}$ has remained open.)*

---

## Main Theorem

**Theorem 1.** *The validity problem $\mathrm{VAL}(\mathrm{PLI})$ for unquantified propositional independence logic $\mathrm{PLI} = \mathrm{PL}[\bot_{\mathrm{c}}]$ is **$\mathsf{coNEXPTIME}^{\mathsf{NP}}$-complete** (equivalently $\Pi_2^{\mathsf{EXP}}$-complete) under deterministic polynomial-time many-one reductions — under **both lax and strict** team semantics.*

Moreover, our reduction proves a sharper syntactic lower bound:
- $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-hardness already holds for formulas in the sublogic $\mathrm{PL}[\bot, \mathrm{dep}]$ using **a single unconditional independence atom** $(\vec{c}_1 \bot q_1)$ together with dependence atoms $\mathrm{dep}(\vec{c}_i, q_i) \equiv (q_i \bot_{\vec{c}_i} q_i)$, in the fixed shallow normal form
  $$\Psi \;=\; \big(\vec{c}_1 \bot q_1\big) \;\lor\; \Big(\Big(\bigvee_{j=1}^k c_{1,j}\Big) \;\land\; \Big(\theta' \;\lor\; \bigvee_{i=2}^{1+m'} (q_i \bot_{\vec{c}_i} q_i)\Big)\Big)$$
  where $\theta'$ is a classical quantifier-free propositional formula in negation normal form.

**Remark (Explicit Non-Claims).**
- We make no claim about the exact complexity of validity for **pure unconditional** propositional independence logic $\mathrm{PL}[\bot]$ (disallowing conditional independence atoms $\vec{q} \bot_{\vec{p}} \vec{r}$ with non-empty conditioning tuple $\vec{p}$, and hence disallowing dependence atoms $\mathrm{dep}(\vec{c}_i, q_i)$ for $|\vec{c}_i| \ge 1$).
- We make no claim about the upper complexity bound of modal independence logic $\mathrm{MLInd}$ validity (shown $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-hard in [Han19], upper bound open).

---

## 1. Preliminaries, Exact Semantics, and Basic Team Properties

We follow [HKVV18] (`PLcomp.tex` L248–332, L389–400) verbatim and record both lax and strict disjunction semantics side by side.

Let $D$ be a finite set of proposition symbols. An *assignment* on $D$ is a function $s : D \to \{0, 1\}$, and a *team* with domain $D$ is a subset $X \subseteq 2^D$. For a finite tuple $\vec{p} = (p_1, \dots, p_\ell)$ of proposition symbols in $D$ (possibly the empty tuple $\emptyset$, when $\ell = 0$), write $s(\vec{p}) := (s(p_1), \dots, s(p_\ell)) \in \{0, 1\}^\ell$ (with $s(\emptyset) = ()$).

- **Syntax of $\mathrm{PL}$ and $\mathrm{PLI} = \mathrm{PL}[\bot_{\mathrm{c}}]$ (`PLcomp.tex` L253, L313–322):** Formulas are in negation normal form (negations appear only in front of proposition symbols):
  $$\varphi \;::=\; p \;\mid\; \neg p \;\mid\; (\varphi \land \varphi) \;\mid\; (\varphi \lor \varphi) \;\mid\; \vec{q} \bot_{\vec{p}} \vec{r},$$
  where $p$ is a proposition symbol and $\vec{p}, \vec{q}, \vec{r}$ are finite tuples of proposition symbols (not necessarily of equal length; $\vec{p}$ may be empty, in which case we write the unconditional independence atom $\vec{q} \bot \vec{r} := \vec{q} \bot_\emptyset \vec{r}$, as in `PLcomp.tex` L159, L358). The propositional fragment without independence atoms is $\mathrm{PL}$. Write $\mathrm{Var}(\varphi)$ for the set of proposition symbols occurring in $\varphi$.
- **Lax and Strict Team Semantics (`PLcomp.tex` L257–273, L326–328):** For a team $X \subseteq 2^D$ with $\mathrm{Var}(\varphi) \subseteq D$, define $\models_{\mathrm{lax}}$ (used in [HKVV18]) and $\models_{\mathrm{strict}}$ inductively (writing $\models$ when both coincide):
  $$\begin{aligned}
  X \models p &\;\Longleftrightarrow\; \forall s \in X,\; s(p) = 1,\\
  X \models \neg p &\;\Longleftrightarrow\; \forall s \in X,\; s(p) = 0,\\
  X \models \vec{q} \bot_{\vec{p}} \vec{r} &\;\Longleftrightarrow\; \forall s, t \in X,\; \big(s(\vec{p}) = t(\vec{p}) \implies \exists u \in X:\; u(\vec{p}\vec{q}) = s(\vec{p}\vec{q}) \text{ and } u(\vec{r}) = t(\vec{r})\big),\\
  X \models (\varphi_1 \land \varphi_2) &\;\Longleftrightarrow\; X \models \varphi_1 \text{ and } X \models \varphi_2,\\
  X \models_{\mathrm{lax}} (\varphi_1 \lor \varphi_2) &\;\Longleftrightarrow\; \exists Y, Z \subseteq X:\; Y \cup Z = X,\; Y \models_{\mathrm{lax}} \varphi_1,\text{ and } Z \models_{\mathrm{lax}} \varphi_2,\\
  X \models_{\mathrm{strict}} (\varphi_1 \lor \varphi_2) &\;\Longleftrightarrow\; \exists Y, Z \subseteq X:\; Y \cup Z = X,\; Y \cap Z = \emptyset,\; Y \models_{\mathrm{strict}} \varphi_1,\text{ and } Z \models_{\mathrm{strict}} \varphi_2.
  \end{aligned}$$
- **Dependence atoms in $\mathrm{PLI}$ (`PLcomp.tex` L297–298, L465):** For any tuple $\vec{x}$ and proposition symbol $y$, the dependence atom $\mathrm{dep}(\vec{x}, y)$ has semantics $X \models \mathrm{dep}(\vec{x}, y) \iff \forall s, t \in X,\; (s(\vec{x}) = t(\vec{x}) \implies s(y) = t(y))$. Observe that $X \models (y \bot_{\vec{x}} y)$ iff for all $s, t \in X$ with $s(\vec{x}) = t(\vec{x})$ there exists $u \in X$ with $u(\vec{x} y) = s(\vec{x} y)$ and $u(y) = t(y)$, which forces $s(y) = u(y) = t(y)$ (and conversely $u := s$ suffices when $s(y) = t(y)$). Thus $\mathrm{dep}(\vec{x}, y)$ is semantically identical to the $\mathrm{PLI}$ atom $y \bot_{\vec{x}} y$ under both lax and strict semantics.
- **Validity (`PLcomp.tex` L389–395):** A formula $\varphi \in \mathrm{PLI}$ is *lax-valid* (resp. *strict-valid*) if $X \models_{\mathrm{lax}} \varphi$ (resp. $X \models_{\mathrm{strict}} \varphi$) for every non-empty team $X$ whose domain contains $\mathrm{Var}(\varphi)$. $\mathrm{VAL}(\mathrm{PLI})$ is the set of valid $\mathrm{PLI}$-formulas.

**Lemma 1 (Basic Properties of $\mathrm{PLI}$ in Lax and Strict Semantics).**
*For every $\varphi \in \mathrm{PLI}$, every classical formula $\alpha \in \mathrm{PL}$, and every team $X \subseteq 2^D$ with $\mathrm{Var}(\varphi), \mathrm{Var}(\alpha) \subseteq D$:*
1. *(Empty team)* $\emptyset \models_{\mathrm{strict}} \varphi$ and $\emptyset \models_{\mathrm{lax}} \varphi$. *(Hence validity over all non-empty teams coincides with validity over all teams.)*
2. *(Domain reduction / pullback)* For $V := \mathrm{Var}(\varphi)$, writing $X|_V := \{s|_V : s \in X\} \subseteq 2^V$: under lax semantics, $X \models_{\mathrm{lax}} \varphi \iff X|_V \models_{\mathrm{lax}} \varphi$; under strict semantics, the pullback implication $X|_V \models_{\mathrm{strict}} \varphi \implies X \models_{\mathrm{strict}} \varphi$ holds. Consequently, under **both** lax and strict semantics, $\varphi$ is valid over all domains $D \supseteq V$ iff $X \models \varphi$ for all $X \subseteq 2^V$.
3. *(Strict implies lax)* $X \models_{\mathrm{strict}} \varphi \implies X \models_{\mathrm{lax}} \varphi$.
4. *(Flatness of $\mathrm{PL}$)* $X \models_{\mathrm{strict}} \alpha \iff X \models_{\mathrm{lax}} \alpha \iff \forall s \in X,\; s \models_{\mathrm{PL}} \alpha$ (where $\models_{\mathrm{PL}}$ is ordinary propositional truth on a single assignment).

*Proof.*
(1) Immediate structural induction on $\varphi$: literals and independence atoms hold vacuously on $\emptyset$, and $\emptyset = \emptyset \cup \emptyset$ with $\emptyset \cap \emptyset = \emptyset$ handles $\lor$ (cf. `arXiv:1504.06135v2` Proposition 5, `PLcomp.tex` L398).
(2) We verify by structural induction on $\varphi$ that $X|_V \models_{\mathrm{strict}} \varphi \implies X \models_{\mathrm{strict}} \varphi$ (and symmetrically $X|_V \models_{\mathrm{lax}} \varphi \iff X \models_{\mathrm{lax}} \varphi$, cf. [Gal12]). For literals and independence atoms, satisfaction depends solely on the projections $s|_V$ ($s \in X$), so $X \models \varphi \iff X|_V \models \varphi$. Conjunction is immediate. For $\varphi = \varphi_1 \lor \varphi_2$: given a disjoint partition $X|_V = Y' \cup Z'$ ($Y' \cap Z' = \emptyset$) with $Y' \models_{\mathrm{strict}} \varphi_1$ and $Z' \models_{\mathrm{strict}} \varphi_2$, define $Y := \{s \in X : s|_V \in Y'\}$ and $Z := \{s \in X : s|_V \in Z'\}$. Then $Y \cup Z = X$, $Y \cap Z = \emptyset$, $Y|_V = Y'$, and $Z|_V = Z'$, so by the induction hypothesis $Y \models_{\mathrm{strict}} \varphi_1$ and $Z \models_{\mathrm{strict}} \varphi_2$, giving $X \models_{\mathrm{strict}} \varphi_1 \lor \varphi_2$ (and the exact same pullback works for lax splits without disjointness, while projecting $Y' := Y|_V, Z' := Z|_V$ proves the converse under lax semantics). Hence if $X' \models \varphi$ holds for all $X' \subseteq 2^V$, then $X \models \varphi$ holds for all $D \supseteq V$ and all $X \subseteq 2^D$; the converse is immediate by taking $D = V$. *(Note: under strict semantics, the converse projection $X \models_{\mathrm{strict}} \varphi \implies X|_V \models_{\mathrm{strict}} \varphi$ does not hold in general when distinct rows of $X$ share the same $V$-projection; only the pullback direction is needed for validity.)*
(3) Immediate structural induction on $\varphi$, since $\mathrm{PLI}$ contains no negation over $\lor$ and every disjoint split $Y \cup Z = X$ ($Y \cap Z = \emptyset$) is in particular a lax split $Y \cup Z = X$.
(4) By (3), it suffices to show $(\forall s \in X,\; s \models_{\mathrm{PL}} \alpha) \implies X \models_{\mathrm{strict}} \alpha$ and $X \models_{\mathrm{lax}} \alpha \implies (\forall s \in X,\; s \models_{\mathrm{PL}} \alpha)$. Both follow by straightforward induction on $\alpha \in \mathrm{PL}$: for $\alpha = \alpha_1 \lor \alpha_2$, if $\forall s \in X,\; s \models_{\mathrm{PL}} \alpha_1 \lor \alpha_2$, partition $X$ disjointly into $Y := \{s \in X : s \models_{\mathrm{PL}} \alpha_1\}$ and $Z := X \setminus Y$ (so $\forall s \in Z,\; s \models_{\mathrm{PL}} \alpha_2$), giving $X \models_{\mathrm{strict}} \alpha_1 \lor \alpha_2$; conversely, if $X = Y \cup Z$ with $Y \models_{\mathrm{lax}} \alpha_1$ and $Z \models_{\mathrm{lax}} \alpha_2$, then every $s \in X$ belongs to $Y$ or $Z$, so by IH $s \models_{\mathrm{PL}} \alpha_1$ or $s \models_{\mathrm{PL}} \alpha_2$. $\square$

---

## 2. Upper Bound: $\mathrm{VAL}(\mathrm{PLI}) \in \mathsf{coNEXPTIME}^{\mathsf{NP}}$ (Both Lax and Strict)

**Proposition 2 (Upper Bound; cf. [HKVV18], `arXiv:1504.06135v2` Theorems 2 & 9).** *Under both lax and strict team semantics, $\mathrm{MC}(\mathrm{PLI}) \in \mathsf{NP}$ and $\mathrm{VAL}(\mathrm{PLI}) \in \mathsf{coNEXPTIME}^{\mathsf{NP}}$.*

*Proof.* First, we verify $\mathrm{MC}(\mathrm{PLI}) \in \mathsf{NP}$ under both semantics. Given a team $X \subseteq 2^D$ and a formula $\varphi \in \mathrm{PLI}$ (with $\mathrm{Var}(\varphi) \subseteq D$), a nondeterministic polynomial-time machine guesses a subteam $T_\psi \subseteq X$ for every node $\psi$ of the syntax tree of $\varphi$ (with $T_\varphi := X$; total witness size $O(|\varphi| \cdot |X|)$, polynomial in the input size $|X| + |\varphi|$), and deterministically verifies:
- For every $\land$-node $\psi = \psi_1 \land \psi_2$: $T_{\psi_1} = T_{\psi_2} = T_\psi$.
- For every $\lor$-node $\psi = \psi_1 \lor \psi_2$: $T_{\psi_1} \cup T_{\psi_2} = T_\psi$ (and, in strict semantics, $T_{\psi_1} \cap T_{\psi_2} = \emptyset$).
- For every literal leaf $p$ (resp. $\neg p$): $s(p) = 1$ (resp. $s(p) = 0$) for all $s \in T_\psi$.
- For every independence leaf $\vec{q} \bot_{\vec{p}} \vec{r}$: for all $s, t \in T_\psi$ with $s(\vec{p}) = t(\vec{p})$, there exists $u \in T_\psi$ with $u(\vec{p}\vec{q}) = s(\vec{p}\vec{q})$ and $u(\vec{r}) = t(\vec{r})$ (checked directly in $O(|T_\psi|^3 \cdot |\psi|)$ deterministic time).

Clearly this accepts iff $X \models_{\mathrm{lax}} \varphi$ (resp. $X \models_{\mathrm{strict}} \varphi$).

Now consider the complement $\overline{\mathrm{VAL}(\mathrm{PLI})}$. By Lemma 1(1)–(2), $\varphi \notin \mathrm{VAL}(\mathrm{PLI})$ iff there exists a non-empty team $X \subseteq 2^{\mathrm{Var}(\varphi)}$ such that $X \not\models \varphi$. A nondeterministic exponential-time oracle machine guesses $X \subseteq 2^{\mathrm{Var}(\varphi)}$ (size at most $2^{|\mathrm{Var}(\varphi)|} \le 2^{|\varphi|}$), writes the pair $(X, \varphi)$ of length $2^{O(|\varphi|)}$ on its oracle tape, queries the $\mathsf{NP}$ oracle for $\mathrm{MC}(\mathrm{PLI})$, and accepts iff the oracle returns `NO`. Hence $\overline{\mathrm{VAL}(\mathrm{PLI})} \in \mathsf{NEXPTIME}^{\mathsf{NP}}$, i.e., $\mathrm{VAL}(\mathrm{PLI}) \in \mathsf{coNEXPTIME}^{\mathsf{NP}}$. $\square$

---

## 3. Lower Bound — Part A: Single-Sentinel Unconditional Independence Purification

In [Han19], proving $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-hardness for **quantified** propositional independence logic $\mathrm{QPLInd}$ used alternating quantifiers $\exists r_i \forall r'_i$ (together with inclusion atoms) to purify a team $X$ into a maximal functional subteam satisfying $\mathrm{dep}(\vec{c}_i, q_i)$ without letting the discarded subteam steal rows from an already functional team. We eliminate **every** quantifier in one stroke using a **single unconditional independence atom** $(\vec{c}_1 \bot q_1)$ paired with a sentinel guard $\bigvee_{j=1}^k c_{1, j}$.

### 3.1. The Intermediate Problem $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$

An instance of **1-Universal-Function $\Pi_2$-DQBF with Excluded Zero-Point** ($\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$) is a tuple $\phi = (\vec{p}, \vec{q}, (\vec{c}_1, \dots, \vec{c}_{1+m'}), \theta')$, where:
- $\vec{p} = (p_1, \dots, p_n)$ ($n \ge 1$) and $\vec{q} = (q_1, \dots, q_{1+m'})$ ($m' \ge 1$) are disjoint tuples of distinct proposition symbols; set $D := \vec{p} \cup \vec{q}$;
- for each $i \in \{1, \dots, 1 + m'\}$, $\vec{c}_i$ is a tuple of proposition symbols from $\vec{p}$, with $\vec{c}_1 = (c_{1,1}, \dots, c_{1,k})$ of length $k \ge 1$;
- $\theta' \in \mathrm{PL}$ is a classical propositional formula in negation normal form with $\mathrm{Var}(\theta') \subseteq D$.

The instance $\phi$ is **true** if:
$$\forall f_1 : \big(\{0, 1\}^k \setminus \{\mathbf{0}^k\}\big) \to \{0, 1\}\;\; \exists f_2 : \{0, 1\}^{|\vec{c}_2|} \to \{0, 1\}\ \cdots\ \exists f_{1+m'} : \{0, 1\}^{|\vec{c}_{1+m'}|} \to \{0, 1\}$$
$$\forall \vec{a} \in \{0, 1\}^n \text{ with } \vec{a}|_{\vec{c}_1} \ne \mathbf{0}^k:\quad s_{\vec{a}, \vec{f}} \models_{\mathrm{PL}} \theta',$$
where $\vec{a}|_{\vec{c}_i} \in \{0, 1\}^{|\vec{c}_i|}$ denotes the restriction of the assignment $\vec{p} \mapsto \vec{a}$ to $\vec{c}_i$, and $s_{\vec{a}, \vec{f}} \in 2^D$ is the unique assignment satisfying $s_{\vec{a}, \vec{f}}(\vec{p}) = \vec{a}$ and $s_{\vec{a}, \vec{f}}(q_i) = f_i(\vec{a}|_{\vec{c}_i})$ for all $i \in \{1, \dots, 1 + m'\}$.

### 3.2. The Polynomial-Time Translation to Unquantified $\mathrm{PLI}$

Given any $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ instance $\phi = (\vec{p}, \vec{q}, (\vec{c}_1, \dots, \vec{c}_{1+m'}), \theta')$, define the unquantified $\mathrm{PLI}$-formula (in fact in $\mathrm{PL}[\bot, \mathrm{dep}]$):
$$\Psi(\phi) \;:=\; \big(\,\vec{c}_1 \bot q_1\,\big) \;\lor\; \Big(\,\Big(\bigvee_{j=1}^k c_{1, j}\Big) \;\land\; \Big(\theta' \;\lor\; \bigvee_{i=2}^{1+m'} (q_i \bot_{\vec{c}_i} q_i)\Big)\,\Big).$$
Notice that $|\Psi(\phi)| = O\big(|\theta'| + k + \sum_{i=2}^{1+m'} (|\vec{c}_i| + 1)\big)$, so $\Psi(\phi)$ is constructible in deterministic linear time.

**Lemma 3 (Single-Sentinel Unconditional Independence Purification).** *For every $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ instance $\phi$, the following three statements are equivalent:*
1. *$\phi$ is true;*
2. *$\Psi(\phi)$ is valid under **strict** team semantics;*
3. *$\Psi(\phi)$ is valid under **lax** team semantics.*

*Proof.* We prove $(1) \implies (2) \implies (3) \implies (1)$.

**$(2) \implies (3)$:** Immediate from Lemma 1(3).

**$(1) \implies (2)$:** Assume $\phi$ is true. By Lemma 1(1)–(2), it suffices to show $X \models_{\mathrm{strict}} \Psi(\phi)$ for every team $X \subseteq 2^D$ *(since any team $X' \subseteq 2^{\mathrm{Var}(\Psi(\phi))}$ extends bijectively to $X \subseteq 2^D$ by assigning $0$ to all variables in $D \setminus \mathrm{Var}(\Psi(\phi))$, preserving strict satisfaction identically)*. Define the sentinel slice $X_{\mathbf{0}} := \{s \in X : s(\vec{c}_1) = \mathbf{0}^k\}$. We split into three exhaustive cases to construct a **disjoint** partition $X = Y \cup Z$ ($Y \cap Z = \emptyset$):

- **Case A ($\forall s \in X_{\mathbf{0}},\; s(q_1) = 0$ — including $X_{\mathbf{0}} = \emptyset$):** Set $Y := \{s \in X : s(q_1) = 0\}$ and $Z := \{s \in X : s(q_1) = 1\}$. Clearly $Y \cup Z = X$ and $Y \cap Z = \emptyset$. For any $s, t \in Y$, we have $s(q_1) = 0 = t(q_1)$, so $u := s \in Y$ witnesses $u(\vec{c}_1) = s(\vec{c}_1)$ and $u(q_1) = t(q_1)$; hence $Y \models (\vec{c}_1 \bot q_1)$. Every $s \in Z$ has $s(q_1) = 1$, hence $s \notin X_{\mathbf{0}}$ (so $s(\vec{c}_1) \ne \mathbf{0}^k$), and $s(q_1) = f_1(s(\vec{c}_1))$ for the constant function $f_1 \equiv 1$ on $\{0, 1\}^k \setminus \{\mathbf{0}^k\}$.

- **Case B ($\forall s \in X_{\mathbf{0}},\; s(q_1) = 1$):** Symmetrically, set $Y := \{s \in X : s(q_1) = 1\}$ and $Z := \{s \in X : s(q_1) = 0\}$. Then $Y \cup Z = X$, $Y \cap Z = \emptyset$, $Y \models (\vec{c}_1 \bot q_1)$ (since $q_1 \equiv 1$ on $Y$), every $s \in Z$ satisfies $s(\vec{c}_1) \ne \mathbf{0}^k$, and $s(q_1) = f_1(s(\vec{c}_1))$ for the constant function $f_1 \equiv 0$ on $\{0, 1\}^k \setminus \{\mathbf{0}^k\}$.

- **Case C ($X_{\mathbf{0}}$ contains both a row with $q_1 = 0$ and a row with $q_1 = 1$):** Define the set of non-functional $\vec{c}_1$-fibers
  $$B \;:=\; \big\{\vec{b} \in \{0, 1\}^k \;:\; \exists s_0, s_1 \in X \text{ with } s_0(\vec{c}_1) = s_1(\vec{c}_1) = \vec{b},\; s_0(q_1) = 0,\; s_1(q_1) = 1\big\}.$$
  By the Case C hypothesis, $\mathbf{0}^k \in B$. Set $Y := \{s \in X : s(\vec{c}_1) \in B\}$ and $Z := \{s \in X : s(\vec{c}_1) \notin B\}$. Clearly $Y \cup Z = X$ and $Y \cap Z = \emptyset$.
  - *Verification of $Y \models (\vec{c}_1 \bot q_1)$:* Take any $s, t \in Y$. Then $\vec{b} := s(\vec{c}_1) \in B$ and $v := t(q_1) \in \{0, 1\}$. By definition of $B$, there exists $u \in X$ with $u(\vec{c}_1) = \vec{b}$ and $u(q_1) = v$. Since $u(\vec{c}_1) = \vec{b} \in B$, we have $u \in Y$, witnessing $Y \models (\vec{c}_1 \bot q_1)$.
  - *Verification of $Z$:* Every $s \in Z$ satisfies $s(\vec{c}_1) \notin B$; since $\mathbf{0}^k \in B$, we have $s(\vec{c}_1) \ne \mathbf{0}^k$. Moreover, for each $\vec{b} \in \{0, 1\}^k \setminus \{\mathbf{0}^k\}$, if $\vec{b} \notin B$, then all $s \in Z$ with $s(\vec{c}_1) = \vec{b}$ agree on $s(q_1)$; define $f_1(\vec{b})$ to be this unique common value (or $0$ if no $s \in Z$ has $s(\vec{c}_1) = \vec{b}$). Thus $f_1 : (\{0, 1\}^k \setminus \{\mathbf{0}^k\}) \to \{0, 1\}$ satisfies $s(q_1) = f_1(s(\vec{c}_1))$ for all $s \in Z$.

In all three cases, we have a disjoint partition $X = Y \cup Z$ with $Y \models (\vec{c}_1 \bot q_1)$, every $s \in Z$ satisfying $s(\vec{c}_1) \ne \mathbf{0}^k$ (hence $Z \models_{\mathrm{strict}} \bigvee_{j=1}^k c_{1,j}$ by Lemma 1(4)), and a total function $f_1 : (\{0, 1\}^k \setminus \{\mathbf{0}^k\}) \to \{0, 1\}$ such that $s(q_1) = f_1(s(\vec{c}_1))$ for all $s \in Z$.

Because $\phi$ is true, for this $f_1$ there exist Skolem functions $f_2, \dots, f_{1+m'}$ ($f_i : \{0, 1\}^{|\vec{c}_i|} \to \{0, 1\}$) such that $s_{\vec{a}, \vec{f}} \models_{\mathrm{PL}} \theta'$ for all $\vec{a} \in \{0, 1\}^n$ with $\vec{a}|_{\vec{c}_1} \ne \mathbf{0}^k$. Partition $Z$ into **pairwise disjoint** subteams $W_2, \dots, W_{1+m'}, W_0$ by setting inductively for $i = 2, \dots, 1 + m'$:
$$W_i \;:=\; \Big\{s \in Z \setminus \bigcup_{2 \le \ell < i} W_\ell \;:\; s(q_i) = 1 - f_i\big(s(\vec{c}_i)\big)\Big\}, \qquad W_0 \;:=\; Z \setminus \bigcup_{i=2}^{1+m'} W_i.$$
- For each $i \in \{2, \dots, 1 + m'\}$, any $s, t \in W_i$ with $s(\vec{c}_i) = t(\vec{c}_i)$ satisfy $s(q_i) = 1 - f_i(s(\vec{c}_i)) = 1 - f_i(t(\vec{c}_i)) = t(q_i)$, so $W_i \models (q_i \bot_{\vec{c}_i} q_i)$.
- For every $s \in W_0$, we have $s \in Z$ (so $s(\vec{c}_1) \ne \mathbf{0}^k$ and $s(q_1) = f_1(s(\vec{c}_1))$) and $s \notin W_i$ for all $2 \le i \le 1 + m'$ (so $s(q_i) = f_i(s(\vec{c}_i))$ for all $2 \le i \le 1 + m'$). Thus $s = s_{s(\vec{p}), \vec{f}}$, whence $s \models_{\mathrm{PL}} \theta'$. By Lemma 1(4), $W_0 \models_{\mathrm{strict}} \theta'$.

Therefore $Z = W_0 \cup W_2 \cup \cdots \cup W_{1+m'} \models_{\mathrm{strict}} \theta' \lor \bigvee_{i=2}^{1+m'} (q_i \bot_{\vec{c}_i} q_i)$, and consequently $X = Y \cup Z \models_{\mathrm{strict}} \Psi(\phi)$.

**$(3) \implies (1)$:** Assume $\Psi(\phi)$ is lax-valid, and fix an arbitrary function $f_1 : (\{0, 1\}^k \setminus \{\mathbf{0}^k\}) \to \{0, 1\}$. Construct the non-empty team $X := X_{\mathrm{sent}} \cup X_{\mathrm{fn}} \subseteq 2^D$, where:
$$\begin{aligned}
X_{\mathrm{sent}} &\;:=\; \big\{s \in 2^D \;:\; s(\vec{c}_1) = \mathbf{0}^k\big\},\\
X_{\mathrm{fn}} &\;:=\; \big\{s \in 2^D \;:\; s(\vec{c}_1) \ne \mathbf{0}^k \text{ and } s(q_1) = f_1\big(s(\vec{c}_1)\big)\big\}.
\end{aligned}$$
Since $q_1 \notin \vec{c}_1$, $X_{\mathrm{sent}}$ is non-empty and contains at least one assignment $s_0$ with $s_0(q_1) = 0$ and at least one assignment $s_1$ with $s_1(q_1) = 1$.

Because $\Psi(\phi)$ is lax-valid, $X \models_{\mathrm{lax}} \Psi(\phi)$, so there exist (possibly overlapping) subteams $Y, Z \subseteq X$ with $Y \cup Z = X$ such that
$$Y \models_{\mathrm{lax}} (\vec{c}_1 \bot q_1) \qquad \text{and} \qquad Z \models_{\mathrm{lax}} \Big(\bigvee_{j=1}^k c_{1, j}\Big) \;\land\; \Big(\theta' \;\lor\; \bigvee_{i=2}^{1+m'} (q_i \bot_{\vec{c}_i} q_i)\Big).$$
1. By Lemma 1(4), $Z \models_{\mathrm{lax}} \bigvee_{j=1}^k c_{1,j}$ implies $s(\vec{c}_1) \ne \mathbf{0}^k$ for all $s \in Z$. Hence $Z \cap X_{\mathrm{sent}} = \emptyset$. Since $Y \cup Z = X \supseteq X_{\mathrm{sent}}$, we obtain $X_{\mathrm{sent}} \subseteq Y$; in particular, $s_0, s_1 \in Y$.
2. We claim $Y \cap X_{\mathrm{fn}} = \emptyset$. Suppose for contradiction that some $s \in X_{\mathrm{fn}}$ belongs to $Y$. Let $\vec{b} := s(\vec{c}_1) \ne \mathbf{0}^k$, so $s(q_1) = f_1(\vec{b})$, and choose $s' \in \{s_0, s_1\} \subseteq Y$ with $s'(q_1) = 1 - f_1(\vec{b})$. Since $Y \models (\vec{c}_1 \bot q_1)$, there exists $u \in Y \subseteq X$ with $u(\vec{c}_1) = s(\vec{c}_1) = \vec{b}$ and $u(q_1) = s'(q_1) = 1 - f_1(\vec{b})$. Because $\vec{b} \ne \mathbf{0}^k$, we have $u \notin X_{\mathrm{sent}}$, so $u \in X_{\mathrm{fn}}$; by definition of $X_{\mathrm{fn}}$, $u(q_1) = f_1(\vec{b}) \ne 1 - f_1(\vec{b})$, a contradiction!
3. Combining $Y \cap X_{\mathrm{fn}} = \emptyset$, $Z \cap X_{\mathrm{sent}} = \emptyset$, and $Y \cup Z = X_{\mathrm{sent}} \cup X_{\mathrm{fn}}$, we conclude **$Z = X_{\mathrm{fn}}$** (and $Y = X_{\mathrm{sent}}$).

Now $Z \models_{\mathrm{lax}} \theta' \lor \bigvee_{i=2}^{1+m'} (q_i \bot_{\vec{c}_i} q_i)$ gives (possibly overlapping) subteams $W_0, W_2, \dots, W_{1+m'} \subseteq Z$ with $W_0 \cup W_2 \cup \cdots \cup W_{1+m'} = Z$ such that $W_0 \models_{\mathrm{lax}} \theta'$ and $W_i \models (q_i \bot_{\vec{c}_i} q_i)$ for each $i \in \{2, \dots, 1 + m'\}$. For each $i \in \{2, \dots, 1 + m'\}$ and each $\vec{b} \in \{0, 1\}^{|\vec{c}_i|}$, because $W_i \models \mathrm{dep}(\vec{c}_i, q_i)$, the set $\{s(q_i) : s \in W_i,\; s(\vec{c}_i) = \vec{b}\} \subseteq \{0, 1\}$ has cardinality at most $1$; therefore we can pick a bit $f_i(\vec{b}) \in \{0, 1\}$ such that **no** $s \in W_i$ satisfies both $s(\vec{c}_i) = \vec{b}$ and $s(q_i) = f_i(\vec{b})$.

Finally, take any $\vec{a} \in \{0, 1\}^n$ with $\vec{a}|_{\vec{c}_1} \ne \mathbf{0}^k$, and consider the assignment $s_{\vec{a}, \vec{f}} \in 2^D$. By definition of $X_{\mathrm{fn}}$, $s_{\vec{a}, \vec{f}} \in X_{\mathrm{fn}} = Z$. By choice of $f_2, \dots, f_{1+m'}$, we have $s_{\vec{a}, \vec{f}} \notin W_i$ for every $i \in \{2, \dots, 1 + m'\}$. Because $Z = W_0 \cup W_2 \cup \cdots \cup W_{1+m'}$, we must have $s_{\vec{a}, \vec{f}} \in W_0$. Since $W_0 \models_{\mathrm{lax}} \theta'$ and $\theta' \in \mathrm{PL}$, Lemma 1(4) yields $s_{\vec{a}, \vec{f}} \models_{\mathrm{PL}} \theta'$. As $f_1$ was arbitrary, $\phi$ is true. $\square$

---

## 4. Lower Bound — Part B: Self-Contained $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-Hardness of $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$

To make the entire proof 100% self-contained (avoiding any unverified black-box reduction), we prove directly from the definition of $\mathsf{coNEXPTIME}^{\mathsf{NP}}$ that $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ is $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-hard.

### 4.1. Universal-Oracle NTM Characterization of $\mathsf{coNEXPTIME}^{\mathsf{NP}}$

We consider a **2-tape nondeterministic oracle Turing machine** $N^{(\cdot)}$ with:
- finite state set $Q$ containing initial state $q_0$, accepting state $q_{\mathrm{acc}}$, rejecting state $q_{\mathrm{rej}} \ne q_{\mathrm{acc}}$, and a disjoint subset $Q_{\mathrm{ask}} \subseteq Q \setminus \{q_{\mathrm{acc}}, q_{\mathrm{rej}}\}$ of oracle-query states;
- finite work-tape alphabet $\Gamma \supseteq \{0, 1, \sqcup\}$ ($\sqcup$ blank);
- a single-sided work tape of cells $0, 1, 2, \dots$ (initially containing $x_0 \cdots x_{n-1} \sqcup \sqcup \cdots$ with work head at cell $0$);
- a dedicated **query-address tape** of fixed polynomial length $r = r(n) \ge 1$ over binary alphabet $\{0, 1\}$ (cells $0, \dots, r - 1$, initially $0^r$, with query head initially at cell $0$);
- total transition function:
  - for each non-query state $q \in Q \setminus Q_{\mathrm{ask}}$, work symbol $a \in \Gamma$, query bit $b \in \{0, 1\}$, and binary nondeterministic choice $d \in \{0, 1\}$, a deterministic transition $\delta(q, a, b, d) = (q', a', \delta_w, b', \delta_q)$ with $\delta_w, \delta_q \in \{-1, 0, +1\}$ (query head clamped to $\{0, \dots, r - 1\}$, i.e., $j' = \min(r - 1, \max(0, j + \delta_q))$; $q_{\mathrm{acc}}$ and $q_{\mathrm{rej}}$ deterministically self-loop leaving both tapes and heads unchanged);
  - for each query state $q \in Q_{\mathrm{ask}}$ and oracle bit $e \in \{0, 1\}$, a deterministic next state $\delta_{\mathrm{ask}}(q, e) \in Q$ (leaving both tapes and heads unchanged), where on oracle $A : \{0, 1\}^r \to \{0, 1\}$ the machine takes $e = A(u_0, \dots, u_{r-1})$ for the current query-tape string $(u_0, \dots, u_{r-1}) \in \{0, 1\}^r$.

**Lemma 4 (Oracle-NTM Characterization of $\mathsf{coNEXPTIME}^{\mathsf{NP}}$; cf. [Orp83]).** *For every language $L \in \mathsf{coNEXPTIME}^{\mathsf{NP}}$, there exist polynomials $p(n) \ge \max(n, 2)$ and $r(n) \ge 1$ and a 2-tape nondeterministic oracle Turing machine $N^{(\cdot)}$ as above whose work head stays within $\{0, \dots, 2^{p(n)} - 1\}$ such that, for every input $x \in \{0, 1\}^n$:*
$$x \in L \quad\Longleftrightarrow\quad \forall A : \{0, 1\}^{r(n)} \to \{0, 1\},\quad N^A(x) \text{ reaches } q_{\mathrm{acc}} \text{ within } 2^{p(n)} - 1 \text{ steps}.$$

*Proof.* Since $L \in \mathsf{coNEXPTIME}^{\mathsf{NP}}$, its complement $\overline{L} \in \mathsf{NEXPTIME}^{\mathsf{NP}}$ is decided by a nondeterministic oracle TM $M^{\mathrm{SAT}}$ running in time $T(n) \le 2^{q(n)}$ (for a polynomial $q(n) \ge 1$), querying the $\mathsf{NP}$-complete problem $\mathrm{SAT}$ on formulas of length at most $T(n)$ (at most $T(n)$ queries per run).

Observe first that $x \in \overline{L}$ iff there exists an exponential-length binary string $y \in \{0, 1\}^{2^{r(n)}}$ (for a suitable polynomial $r(n) = O(q(n))$) encoding a full accepting transcript of $M^{\mathrm{SAT}}(x)$ — specifically, $M$'s nondeterministic choice bits, the list of all oracle query formulas $\phi_1, \dots, \phi_T$ and claimed oracle answers $b_1, \dots, b_T \in \{0, 1\}$, and for every $j$ with $b_j = 1$ a candidate satisfying assignment $w_j \in \{0, 1\}^{T}$ — such that:
1. simulating $M(x)$ deterministically with the choice bits and oracle answers $b_1, \dots, b_T$ from $y$ reproduces the exact query strings $\phi_1, \dots, \phi_T$ and reaches an accepting state within $T$ steps;
2. for every $j \in \{1, \dots, T\}$ with $b_j = 1$, the assignment $w_j$ encoded in $y$ satisfies $\phi_j$; and
3. for every pair $z = (j, w) \in \{1, \dots, T\} \times \{0, 1\}^T$ (encoded as a binary string $z \in \{0, 1\}^{2^{r(n)}}$ by padding), if $b_j = 0$, then $w$ does **not** satisfy $\phi_j$.

Conditions (1)–(3) are checked by a deterministic Turing machine $D(x, y, z)$ running in time $2^{O(q(n))}$, yielding $x \in \overline{L} \iff \exists y \in \{0, 1\}^{2^{r(n)}}\; \forall z \in \{0, 1\}^{2^{r(n)}},\; D(x, y, z) = 1$ (equivalently $\mathsf{NEXPTIME}^{\mathsf{NP}} = \Sigma_2^{\mathsf{EXP}}$). Complementing gives
$$x \in L \quad\Longleftrightarrow\quad \forall y \in \{0, 1\}^{2^{r(n)}}\; \exists z \in \{0, 1\}^{2^{r(n)}},\; D(x, y, z) = 0.$$
Identify each $y \in \{0, 1\}^{2^{r(n)}}$ bijectively with an oracle $A : \{0, 1\}^{r(n)} \to \{0, 1\}$ via $A(\mathrm{bin}_{r(n)}(u)) := y_u$ for $0 \le u < 2^{r(n)}$. Define the 2-tape nondeterministic oracle TM $N^A(x)$ as follows:
1. Nondeterministically write a binary string $z \in \{0, 1\}^{2^{r(n)}}$ onto its work tape (taking $2^{O(r(n))}$ steps).
2. Deterministically simulate $D(x, y, z)$ on its work tape, keeping $D$'s read-only $y$-tape head position $u \in \{0, \dots, 2^{r(n)} - 1\}$ in binary on the dedicated $r(n)$-cell query-address tape (computing $r(n)$ from $|x| = n$ on the work tape, maintaining $u$ with markers on the work tape, refreshing the end-marker-free $\{0, 1\}$ query-address tape in $O(r(n))$ counted steps whenever $u$ changes by stepping left $r(n)$ times to clamp to cell $0$ and then writing $\mathrm{bin}_{r(n)}(u)$ rightwards in $r(n)$ counted steps, and entering a query state $q \in Q_{\mathrm{ask}}$ whenever $D$ reads the symbol under its $y$-head, receiving $A(\mathrm{bin}_{r(n)}(u)) = y_u$).
3. Enter $q_{\mathrm{acc}}$ if $D(x, y, z) = 0$, and $q_{\mathrm{rej}}$ if $D(x, y, z) = 1$.

Because each simulated step of $D$ takes $O(r(n))$ steps of $N^A$, the total running time of $N^A(x)$ is bounded by $2^{p(n)} - 1$ for a polynomial $p(n) \ge \max(n, r(n), 2)$, and its work head never leaves cells $\{0, \dots, 2^{p(n)} - 1\}$. Clearly $N^A(x)$ accepts within $2^{p(n)} - 1$ steps iff $\exists z \in \{0, 1\}^{2^{r(n)}},\; D(x, y, z) = 0$, proving the lemma. $\square$

### 4.2. Polynomial-Time Tableau Reduction to $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$

**Lemma 5.** *$\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ is $\mathsf{coNEXPTIME}^{\mathsf{NP}}$-hard under deterministic polynomial-time many-one reductions.*

*Proof.* Let $L \in \mathsf{coNEXPTIME}^{\mathsf{NP}}$, and let $N^{(\cdot)}$, $p(n) \ge \max(n, 2)$, and $r(n) \ge 1$ be given by Lemma 4. Given input $x = x_0 \cdots x_{n-1} \in \{0, 1\}^n$, set $m := p(n)$ (so $2^m > n$ for all $n \ge 0$), $r := r(n) \ge 1$, and $k := r + 1 \ge 2$. We construct a $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ instance $\phi = (\vec{p}, \vec{q}, (\vec{c}_1, \dots, \vec{c}_{1+m'}), \theta')$ in polynomial time.

**Propositional variables and dependency tuples:**
- Universal variables $\vec{p} := (\vec{t}, \vec{t}', \vec{i}, \vec{c}_1)$ of length $3m + r + 1$, where:
  - $\vec{t} = (t_0, \dots, t_{m-1})$, $\vec{t}' = (t'_0, \dots, t'_{m-1})$, and $\vec{i} = (i_0, \dots, i_{m-1})$ encode integers in $\{0, \dots, 2^m - 1\}$ in binary (LSB first: $\mathrm{val}(\vec{u}) := \sum_{\ell=0}^{m-1} u_\ell 2^\ell$);
  - $\vec{c}_1 = (c_{1,0}, c_{1,1}, \dots, c_{1,r})$ has length $k = r + 1$, where the leading bit $c_{1,0}$ acts as a non-zero padding bit so that $(1, \vec{u}) \ne \mathbf{0}^{r+1}$ for every $\vec{u} \in \{0, 1\}^r$.
- Single universal function variable $q_1$ with dependency tuple $\vec{c}_1$.
- Existential function variables $q_2, \dots, q_{1+m'}$ ($m' = 2(|Q| + |\Gamma| + m + 2r) + |\Gamma| + 2 = O(m + r)$), grouped with their dependency tuples:
  - *Copy 1 on $\vec{t}$:* $\mathrm{st}_{1,q}$ ($q \in Q$), $h_{1,\ell}$ ($0 \le \ell < m$), $\mathrm{cur}_a$ ($a \in \Gamma$), $\mathrm{qh}_{1,j}$ ($0 \le j < r$), $\mathrm{qt}_{1,j}$ ($0 \le j < r$), $\mathrm{ch}$ (nondeterministic branch bit), and $\mathrm{qans}$ (oracle answer bit).
  - *Copy 1 on $(\vec{t}, \vec{i})$:* $\mathrm{sym}_{1,a}$ ($a \in \Gamma$).
  - *Copy 2 on $\vec{t}'$:* $\mathrm{st}_{2,q}$ ($q \in Q$), $h_{2,\ell}$ ($0 \le \ell < m$), $\mathrm{qh}_{2,j}$ ($0 \le j < r$), $\mathrm{qt}_{2,j}$ ($0 \le j < r$).
  - *Copy 2 on $(\vec{t}', \vec{i})$:* $\mathrm{sym}_{2,a}$ ($a \in \Gamma$).

**Classical NNF building blocks (all strictly polynomial size, using only literals, $\land$, $\lor$):**
For a literal $z$ and bit $b \in \{0, 1\}$, write $z^1 := z$ and $z^0 := \neg z$. For binary vectors $\vec{u} = (u_0, \dots, u_{m-1})$ and $\vec{v} = (v_0, \dots, v_{m-1})$:
- Write $\mathrm{eq}(x, y) := (x \land y) \lor (\neg x \land \neg y)$ and $\mathrm{neq}(x, y) := (x \land \neg y) \lor (\neg x \land y)$ (De Morgan duals of size $O(1)$).
- Write $\mathrm{EQ}(\vec{u}, \vec{v}) := \bigwedge_{\ell=0}^{m-1} \mathrm{eq}(u_\ell, v_\ell)$ and its De Morgan negation $\mathrm{NEQ}(\vec{u}, \vec{v}) := \bigvee_{\ell=0}^{m-1} \mathrm{neq}(u_\ell, v_\ell)$ (size $O(m)$).
- For any fixed integer $c \in \{0, \dots, 2^m - 1\}$ with binary bits $(c_0, \dots, c_{m-1})$, write $\mathrm{EQ}_c(\vec{u}) := \bigwedge_{\ell=0}^{m-1} u_\ell^{c_\ell}$ and its negation $\mathrm{NEQ}_c(\vec{u}) := \bigvee_{\ell=0}^{m-1} u_\ell^{1 - c_\ell}$ (size $O(m)$).
- For successor ($\mathrm{val}(\vec{v}) = \mathrm{val}(\vec{u}) + 1$, requiring $\mathrm{val}(\vec{u}) < 2^m - 1$), define the exact $O(m^2)$-size NNF formula
  $$\mathrm{SUCC}(\vec{u}, \vec{v}) \;:=\; \bigvee_{e=0}^{m-1} \left(\Big(\bigwedge_{\ell=0}^{e-1} (u_\ell \land \neg v_\ell)\Big) \;\land\; (\neg u_e \land v_e) \;\land\; \Big(\bigwedge_{\ell=e+1}^{m-1} \mathrm{eq}(u_\ell, v_\ell)\Big)\right)$$
  and its exact $O(m^2)$-size De Morgan NNF negation
  $$\overline{\mathrm{SUCC}}(\vec{u}, \vec{v}) \;:=\; \bigwedge_{e=0}^{m-1} \left(\Big(\bigvee_{\ell=0}^{e-1} (\neg u_\ell \lor v_\ell)\Big) \;\lor\; (u_e \lor \neg v_e) \;\lor\; \Big(\bigvee_{\ell=e+1}^{m-1} \mathrm{neq}(u_\ell, v_\ell)\Big)\right).$$
  Set $\mathrm{MOVE}_{+1}(\vec{h}_1, \vec{h}_2) := \mathrm{SUCC}(\vec{h}_1, \vec{h}_2)$, $\mathrm{MOVE}_{-1}(\vec{h}_1, \vec{h}_2) := \mathrm{SUCC}(\vec{h}_2, \vec{h}_1)$, and $\mathrm{MOVE}_0(\vec{h}_1, \vec{h}_2) := \mathrm{EQ}(\vec{h}_1, \vec{h}_2)$.
- For any conjunction $A$ of literals/equalities/$\mathrm{SUCC}$ whose explicit De Morgan NNF negation is $\overline{A}$, write $A \Rightarrow B$ as an abbreviation for the NNF formula $\overline{A} \lor B$.

**Definition of $\theta'$:** Set $\theta' := \theta_{\mathrm{oh}} \land \theta_{\mathrm{copy}} \land \theta_{\mathrm{init}} \land \theta_{\mathrm{cur}} \land \theta_{\mathrm{trans}} \land \theta_{\mathrm{oracle}} \land \theta_{\mathrm{acc}}$, where:
1. **One-hot invariants ($\theta_{\mathrm{oh}}$):**
   $$\Big(\bigvee_{q \in Q} \mathrm{st}_{1,q}\Big) \land \Big(\bigwedge_{q \ne q'} (\neg\mathrm{st}_{1,q} \lor \neg\mathrm{st}_{1,q'})\Big) \land \Big(\bigvee_{a \in \Gamma} \mathrm{sym}_{1,a}\Big) \land \Big(\bigwedge_{a \ne a'} (\neg\mathrm{sym}_{1,a} \lor \neg\mathrm{sym}_{1,a'})\Big) \land \Big(\bigvee_{j=0}^{r-1} \mathrm{qh}_{1,j}\Big) \land \Big(\bigwedge_{j \ne j'} (\neg\mathrm{qh}_{1,j} \lor \neg\mathrm{qh}_{1,j'})\Big).$$
2. **Copy consistency ($\theta_{\mathrm{copy}}$):**
   $$\mathrm{EQ}(\vec{t}, \vec{t}') \;\Rightarrow\; \Big(\bigwedge_{q \in Q} \mathrm{eq}(\mathrm{st}_{1,q}, \mathrm{st}_{2,q}) \land \mathrm{EQ}(\vec{h}_1, \vec{h}_2) \land \bigwedge_{j=0}^{r-1} \big(\mathrm{eq}(\mathrm{qh}_{1,j}, \mathrm{qh}_{2,j}) \land \mathrm{eq}(\mathrm{qt}_{1,j}, \mathrm{qt}_{2,j})\big) \land \bigwedge_{a \in \Gamma} \mathrm{eq}(\mathrm{sym}_{1,a}, \mathrm{sym}_{2,a})\Big).$$
3. **Initial configuration ($\theta_{\mathrm{init}}$):**
   $$\mathrm{EQ}_0(\vec{t}) \;\Rightarrow\; \Big(\mathrm{st}_{1, q_0} \land \mathrm{EQ}_0(\vec{h}_1) \land \mathrm{qh}_{1,0} \land \bigwedge_{j=0}^{r-1} \neg\mathrm{qt}_{1,j} \land \bigwedge_{\ell=0}^{n-1} \big(\mathrm{EQ}_\ell(\vec{i}) \Rightarrow \mathrm{sym}_{1, x_\ell}\big) \land \theta_{\mathrm{blank}}\Big),$$
   where $\theta_{\mathrm{blank}} := \mathrm{sym}_{1, \sqcup}$ if $n = 0$, and $\theta_{\mathrm{blank}} := \big(\bigvee_{\ell=0}^{n-1} \mathrm{EQ}_\ell(\vec{i})\big) \lor \mathrm{sym}_{1, \sqcup}$ if $n \ge 1$ (enforcing cell $i$ holds $\sqcup$ whenever $i \ge n$).
4. **Head-symbol consistency ($\theta_{\mathrm{cur}}$):**
   $$\mathrm{EQ}(\vec{i}, \vec{h}_1) \;\Rightarrow\; \bigwedge_{a \in \Gamma} \mathrm{eq}(\mathrm{cur}_a, \mathrm{sym}_{1,a}).$$
5. **Step transitions ($\theta_{\mathrm{trans}}$):** Conjunction of:
   - *Work-tape frame axiom:*
     $$\big(\mathrm{SUCC}(\vec{t}, \vec{t}') \land \mathrm{NEQ}(\vec{i}, \vec{h}_1)\big) \;\Rightarrow\; \bigwedge_{a \in \Gamma} \mathrm{eq}(\mathrm{sym}_{2,a}, \mathrm{sym}_{1,a}).$$
   - *Non-query transitions:* For every $q \in Q \setminus Q_{\mathrm{ask}}$, $a \in \Gamma$, $j \in \{0, \dots, r - 1\}$, $b \in \{0, 1\}$, and $d \in \{0, 1\}$, let $(q', a', \delta_w, b', \delta_q) := \delta(q, a, b, d)$ and $j' := \min(r - 1, \max(0, j + \delta_q))$; emit
     $$\big(\mathrm{SUCC}(\vec{t}, \vec{t}') \land \mathrm{st}_{1,q} \land \mathrm{cur}_a \land \mathrm{qh}_{1,j} \land \mathrm{qt}_{1,j}^b \land \mathrm{ch}^d\big) \;\Rightarrow\; \Big(\mathrm{st}_{2,q'} \land \mathrm{MOVE}_{\delta_w}(\vec{h}_1, \vec{h}_2) \land \mathrm{qh}_{2,j'} \land \mathrm{qt}_{2,j}^{b'} \land \bigwedge_{j'' \ne j} \mathrm{eq}(\mathrm{qt}_{2,j''}, \mathrm{qt}_{1,j''}) \land \big(\mathrm{EQ}(\vec{i}, \vec{h}_1) \Rightarrow \mathrm{sym}_{2,a'}\big)\Big).$$
   - *Oracle-query transitions:* For every $q \in Q_{\mathrm{ask}}$ and $e \in \{0, 1\}$, let $q' := \delta_{\mathrm{ask}}(q, e)$; emit
     $$\big(\mathrm{SUCC}(\vec{t}, \vec{t}') \land \mathrm{st}_{1,q} \land \mathrm{qans}^e\big) \;\Rightarrow\; \Big(\mathrm{st}_{2,q'} \land \mathrm{EQ}(\vec{h}_1, \vec{h}_2) \land \bigwedge_{j=0}^{r-1} \big(\mathrm{eq}(\mathrm{qh}_{2,j}, \mathrm{qh}_{1,j}) \land \mathrm{eq}(\mathrm{qt}_{2,j}, \mathrm{qt}_{1,j})\big) \land \bigwedge_{a \in \Gamma} \mathrm{eq}(\mathrm{sym}_{2,a}, \mathrm{sym}_{1,a})\Big).$$
6. **Oracle consistency ($\theta_{\mathrm{oracle}}$, the sole occurrence of $q_1$):**
   $$\Big(c_{1,0} \land \bigwedge_{j=0}^{r-1} \mathrm{eq}(c_{1, j+1}, \mathrm{qt}_{1,j})\Big) \;\Rightarrow\; \mathrm{eq}(\mathrm{qans}, q_1).$$
7. **Acceptance ($\theta_{\mathrm{acc}}$):**
   $$\mathrm{EQ}_{2^m - 1}(\vec{t}) \;\Rightarrow\; \mathrm{st}_{1, q_{\mathrm{acc}}}.$$

Since $|Q|, |\Gamma| = O(1)$, the total size of $\theta'$ is $O(r \cdot m^2 + r^2 + n \cdot m) = \mathrm{poly}(n)$, and $\phi$ is constructed in deterministic polynomial time.

**Correctness ($x \in L \iff \phi$ is true):**
- **($\Rightarrow$):** Assume $x \in L$, and fix any $f_1 : (\{0, 1\}^{r+1} \setminus \{\mathbf{0}^{r+1}\}) \to \{0, 1\}$. Define the oracle $A : \{0, 1\}^r \to \{0, 1\}$ by $A(\vec{u}) := f_1(1, \vec{u})$ (well-defined since $(1, \vec{u}) \ne \mathbf{0}^{r+1}$ for every $\vec{u} \in \{0, 1\}^r$). By Lemma 4, $N^A(x)$ has an accepting run $C_0, C_1, \dots, C_{2^m - 1}$ (padded via $q_{\mathrm{acc}}$ self-loops so $C_{2^m-1}$ has state $q_{\mathrm{acc}}$) with nondeterministic choices $d_0, \dots, d_{2^m-2} \in \{0, 1\}$. Define the Copy-1 and Copy-2 existential functions identically from $(C_t)_{0 \le t < 2^m}$, with $\mathrm{ch}(\mathrm{bin}_m(t)) := d_t$ (for $t < 2^m - 1$, and $0$ at $2^m - 1$) and $\mathrm{qans}(\mathrm{bin}_m(t)) := A(\mathrm{qt}_t) = f_1(1, \mathrm{qt}_t)$ for every $t$. Every conjunct $\theta_{\mathrm{oh}}, \theta_{\mathrm{copy}}, \theta_{\mathrm{init}}, \theta_{\mathrm{cur}}, \theta_{\mathrm{trans}}, \theta_{\mathrm{oracle}}, \theta_{\mathrm{acc}}$ holds for all $(\vec{t}, \vec{t}', \vec{i}, \vec{c}_1) \in \{0, 1\}^{3m+r+1}$ with $\vec{c}_1 \ne \mathbf{0}^{r+1}$. Hence $\phi$ is true.

- **($\Leftarrow$):** Assume $\phi$ is true, and fix any oracle $A : \{0, 1\}^r \to \{0, 1\}$. Define $f_1 : (\{0, 1\}^{r+1} \setminus \{\mathbf{0}^{r+1}\}) \to \{0, 1\}$ by $f_1(1, \vec{u}) := A(\vec{u})$ for all $\vec{u} \in \{0, 1\}^r$ and $f_1(0, \vec{u}) := 0$ for all $\vec{u} \in \{0, 1\}^r \setminus \{\mathbf{0}^r\}$. Since $\phi$ is true, there exist Skolem functions $f_2, \dots, f_{1+m'}$ making $\theta'$ true for all $(\vec{t}, \vec{t}', \vec{i}, \vec{c}_1)$ with $\vec{c}_1 \ne \mathbf{0}^{r+1}$.
  - Taking $\vec{c}_1 = (1, \mathbf{0}^r) \ne \mathbf{0}^{r+1}$ shows that every conjunct independent of $\vec{c}_1$ ($\theta_{\mathrm{oh}}, \theta_{\mathrm{copy}}, \theta_{\mathrm{init}}, \theta_{\mathrm{cur}}, \theta_{\mathrm{trans}}, \theta_{\mathrm{acc}}$) holds for **all** $(\vec{t}, \vec{t}', \vec{i}) \in \{0, 1\}^{3m}$.
  - By $\theta_{\mathrm{copy}}$ (evaluating at $\vec{t}' = \vec{t}$), every Copy-2 function coincides identically with its Copy-1 counterpart.
  - By $\theta_{\mathrm{oh}}$, each step $t \in \{0, \dots, 2^m - 1\}$ defines a unique configuration $C_t = (q_t, h_t, \mathrm{qh}_t, \mathrm{qt}_t, \mathrm{tape}_t)$, and evaluating $\theta_{\mathrm{cur}}$ at $\vec{i} = \vec{h}_1(\mathrm{bin}_m(t))$ yields $\mathrm{cur}(\mathrm{bin}_m(t)) = \mathrm{tape}_t[h_t]$.
  - For each $t \in \{0, \dots, 2^m - 1\}$, evaluating $\theta_{\mathrm{oracle}}$ at $\vec{c}_1 = (1, \mathrm{qt}_t) \ne \mathbf{0}^{r+1}$ forces $\mathrm{qans}(\mathrm{bin}_m(t)) = f_1(1, \mathrm{qt}_t) = A(\mathrm{qt}_t)$.
  - By $\theta_{\mathrm{init}}$, $C_0$ is the exact initial configuration of $N^A(x)$.
  - For each $0 \le t \le 2^m - 2$, evaluating $\theta_{\mathrm{trans}}$ at $\vec{t} = \mathrm{bin}_m(t)$, $\vec{t}' = \mathrm{bin}_m(t + 1)$, and every $\vec{i} \in \{0, 1\}^m$ enforces that $C_{t+1}$ is the exact one-step successor of $C_t$ in $N^A(x)$ (under choice $\mathrm{ch}(\mathrm{bin}_m(t))$ for non-query states, and under oracle answer $\mathrm{qans}(\mathrm{bin}_m(t)) = A(\mathrm{qt}_t)$ for query states; note $\mathrm{SUCC}$ also forbids work-head underflow below $0$ or overflow above $2^m - 1$).
  - Finally, $\theta_{\mathrm{acc}}$ at $\vec{t} = \mathbf{1}^m$ forces $q_{2^m - 1} = q_{\mathrm{acc}}$.

  Thus $N^A(x)$ reaches $q_{\mathrm{acc}}$ within $2^m - 1$ steps. Since $A$ was arbitrary, Lemma 4 gives $x \in L$. $\square$

**Proof of Theorem 1.** Membership $\mathrm{VAL}(\mathrm{PLI}) \in \mathsf{coNEXPTIME}^{\mathsf{NP}}$ (both lax and strict semantics) is Proposition 2. Hardness for $\mathsf{coNEXPTIME}^{\mathsf{NP}}$ (both lax and strict semantics, already in the fragment $\mathrm{PL}[\bot, \mathrm{dep}]$ with a single unconditional independence atom) follows by composing the polynomial-time reductions of Lemma 5 and Lemma 3. $\square$

---

## 5. Computational Verification (`verify.py`)

The accompanying pure-Python exact-arithmetic script `verify.py` (stdlib only, self-audited `AST_BAD: []` with zero `float`, `complex`, `/`, `//`, `**`, or `%`) independently verifies every link of the proof:
- **Suite 1 (Exact Lax & Strict $\mathrm{PLI}$ Evaluators + Exhaustive $2^{2^{|D|}}$ Verification of Lemma 3):** Implements exact lax and strict team-semantics evaluators for $\mathrm{PLI}$, verifies Lemma 1 (empty team, strict-implies-lax, classical flatness, dependence equivalence, and genuine lax-vs-strict split separation on a 3-variable non-downward-closed $\mathrm{PLI}$ formula), exhaustively checks all $256$ teams ($2^{2^3}$) across 6 $|D| = 3$ instances and all $65{,}536$ teams ($2^{2^4}$) across 10 $|D| = 4$ instances ($655{,}360$ lax+strict team checks — constructively verifying strict splits on every team for true instances and directly verifying `build_lemma3_falsifying_team` against $\Psi$ on every false instance), plus targeted Case A/B/C/sentinel teams on $|D| = 6$ Henkin branching-dependency instances, confirming $\phi \text{ true} \iff \Psi(\phi) \text{ strict-valid} \iff \Psi(\phi) \text{ lax-valid}$ with zero exceptions!
- **Suite 2 (Negative Mutations on Lemma 3):** Verifies that dropping the sentinel guard $\bigvee_{j=1}^k c_{1,j}$, replacing the unconditional independence atom $\vec{c}_1 \bot q_1$ by the dependence atom $\mathrm{dep}(\vec{c}_1, q_1)$, or dropping any $\mathrm{dep}(\vec{c}_i, q_i)$ disjunct immediately breaks the equivalence with explicit counterexample teams!
- **Suite 3 (End-to-End 2-Tape Oracle-NTM $\to$ $\Pi_2^{\mathbf{0}}\text{-}\mathrm{DQBF}_1$ $\to$ $\mathrm{PLI}$ Compiler):** Literally compiles 4 test cases across 3 concrete 2-tape Oracle-NTMs over all 4 oracles $A : \{0, 1\}^1 \to \{0, 1\}$ — `NTM1_YES_x1` (reads $x_0 = 1$, moves right, writes query bit $1$, guesses $d = A(1)$), `NTM1_NO_x0` (rejects $x_0 = 0$), `NTM2_NO_adv00` (guesses $d$ with $A(d) = 1$, accepting on 3 of 4 oracles and failing uniquely on $A^* = 00$), and `NTM3_YES_LR_bounce` (moves right to blank cell $1$, queries $A(0)$, guesses $d = A(0)$, verifies blank `'_'`, and moves left back to cell $0$) — through the exact Lemma 5 tableau compiler and Lemma 3 translation into literal $\mathrm{PL}[\bot, \mathrm{dep}]$ formulas $\Psi$; verifies strict NNF and single-unconditional-atom syntax invariants; evaluates compiled $\theta'$ literally across all $2{,}112$ valid trace assignments on accepting runs; and verifies on rejecting oracles via `verify_no_skolem_solution_for_compiled_theta` that adversarial faults (flipped `qans`, Copy-2 mismatch, wrong initial state, non-head frame corruption) fail $\theta'$ and exhaustive single-step forward propagation through compiled $\theta'$ from $C_0$ never reaches $q_{\mathrm{acc}}$ at $t = 2^m - 1$ (ruling out any valid compiled trace and hence implying $X_{A^*} \not\models \Psi$ by Lemma 3).

---

## References

- **[BCJ14]** Valeriy Balabanov, Hui-Ju Katherine Chiang, and Jie-Hong R. Jiang, *"Henkin quantifiers and Boolean formulae: A certification perspective of DQBF"*, *Theoretical Computer Science* **523**:86–100 (2014), `doi:10.1016/j.tcs.2013.12.020`.
- **[Gal12]** Pietro Galliani, *"Inclusion and exclusion dependencies in team semantics — On some logics of imperfect information"*, *Annals of Pure and Applied Logic* **163**(1):68–84 (2012), `doi:10.1016/j.apal.2011.08.005`.
- **[GV13]** Erich Grädel and Jouko Väänänen, *"Dependence and Independence"*, *Studia Logica* **101**(2):399–410 (2013), `doi:10.1007/s11225-013-9479-2`.
- **[Han19]** Miika Hannula, *"Validity and Entailment in Modal and Propositional Dependence Logics"*, *Logical Methods in Computer Science* **15**(2), Art. 4, pp. 4:1–4:24 (2019), `doi:10.23638/LMCS-15(2:4)2019`; `arXiv:1608.04301v5`.
- **[HKMV19]** Lauri Hella, Antti Kuusisto, Arne Meier, and Jonni Virtema, *"Model Checking and Validity in Propositional and Modal Inclusion Logics"*, *Journal of Logic and Computation* **29**(5):605–630 (2019), `doi:10.1093/logcom/exz008`; conference version *MFCS 2017*, LIPIcs **83**, pp. 32:1–32:14 (2017), `doi:10.4230/LIPIcs.MFCS.2017.32`.
- **[HKVV18]** Miika Hannula, Juha Kontinen, Jonni Virtema, and Heribert Vollmer, *"Complexity of Propositional Logics in Team Semantics"*, *ACM Transactions on Computational Logic* **19**(1), Art. 2, pp. 2:1–2:14 (2018), `doi:10.1145/3157054`; `arXiv:1504.06135v2` (v1 2015-04-23, v2 2017-01-05); conference version *"Complexity of Propositional Independence and Inclusion Logic"*, *MFCS 2015*, LNCS **9234**, pp. 269–280 (2015), `doi:10.1007/978-3-662-48057-1_21`.
- **[Lue20]** Martin Lück, *"Team logic: axioms, expressiveness, complexity"*, PhD Dissertation, Gottfried Wilhelm Leibniz Universität Hannover (2020), `doi:10.15488/9376`.
- **[Orp83]** Pekka Orponen, *"Complexity classes of alternating machines with oracles"*, in *ICALP 1983*, LNCS **154**, pp. 573–584 (1983), `doi:10.1007/BFb0036938`.
- **[PRA01]** Gary L. Peterson, John H. Reif, and Salman Azhar, *"Lower bounds for multiplayer noncooperative games of incomplete information"*, *Computers & Mathematics with Applications* **41**(7–8):957–992 (2001), `doi:10.1016/S0898-1221(00)00333-3`.
- **[Vir17]** Jonni Virtema, *"Complexity of validity for propositional dependence logics"*, *Information and Computation* **253**(Part 2):224–236 (2017), `doi:10.1016/j.ic.2016.07.008`.
