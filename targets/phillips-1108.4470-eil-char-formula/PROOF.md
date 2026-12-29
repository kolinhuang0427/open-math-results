# Single Characteristic EIL Formula for Every Finite Stable Configuration Structure (Phillips–Ulidowski 2011, §6 Open Question)

**Source:** Iain Phillips and Irek Ulidowski, *"A Logic with Reverse Modalities for History-preserving Bisimulations"*, *Proc. EXPRESS 2011*, *EPTCS* **64**:103–117 (`doi:10.4204/EPTCS.64.8`, `arXiv:1108.4470v1`), §6 (p. 115, following Theorem 6.9) and §7 (p. 116).

## 1. Setup and Definitions

Fix a **finite** action alphabet $\mathrm{Act}$, and recall from Definitions 3.1–3.3, 3.10, and 4.2–4.4 of Phillips–Ulidowski (2011):

- A *stable configuration structure* $\mathcal{C} = (C_{\mathcal{C}}, \ell_{\mathcal{C}})$ over $\mathrm{Act}$ is a family of **finite** sets (configurations) with labelling $\ell_{\mathcal{C}} : E_{\mathcal{C}} \to \mathrm{Act}$ ($E_{\mathcal{C}} = \bigcup C_{\mathcal{C}}$) that is rooted ($\emptyset \in C_{\mathcal{C}}$), connected ($\emptyset \neq X \in C_{\mathcal{C}} \implies \exists e \in X : X \setminus \{e\} \in C_{\mathcal{C}}$), and closed under bounded unions and bounded intersections.
- For $X \in C_{\mathcal{C}}$, $d \le_X e$ iff $\forall Y \in C_{\mathcal{C}}$ with $Y \subseteq X$, $(e \in Y \implies d \in Y)$, and $d <_X e$ iff $d \le_X e$ and $d \neq e$. The sub-configurations of $X$ ($Y \in C_{\mathcal{C}}$ with $Y \subseteq X$) are precisely the downward-closed subsets of $(X, <_X)$.
- $X \xrightarrow{e}_{\mathcal{C}} X'$ iff $X, X' \in C_{\mathcal{C}}$, $X \subseteq X'$, $X' \setminus X = \{e\}$; $X \xleftarrow{e}_{\mathcal{C}} X'$ iff $X' \xrightarrow{e}_{\mathcal{C}} X$.
- An HH-bisimulation between $\mathcal{C}$ and $\mathcal{D}$ is a relation $R \subseteq S(\mathcal{C}, \mathcal{D}) := \{(X, Y, f) : X \in C_{\mathcal{C}},\ Y \in C_{\mathcal{D}},\ f : X \xrightarrow{\sim} Y\}$ (where $f$ is a labelled-poset isomorphism between $(X, <_X, \ell_{\mathcal{C}} \restriction_X)$ and $(Y, <_Y, \ell_{\mathcal{D}} \restriction_Y)$) such that $(\emptyset, \emptyset, \emptyset) \in R$ and whenever $(X, Y, f) \in R$:
  1. $X \xrightarrow{e}_{\mathcal{C}} X' \implies \exists Y', e' : Y \xrightarrow{e'}_{\mathcal{D}} Y' \text{ and } (X', Y', f \cup \{(e, e')\}) \in R$;
  2. $Y \xrightarrow{e'}_{\mathcal{D}} Y' \implies \exists X', e : X \xrightarrow{e}_{\mathcal{C}} X' \text{ and } (X', Y', f \cup \{(e, e')\}) \in R$;
  3. $X \xleftarrow{e}_{\mathcal{C}} X' \implies \exists Y', e' : Y \xleftarrow{e'}_{\mathcal{D}} Y' \text{ and } (X', Y', f \restriction_{X'}) \in R$ (automatically $e' = f(e)$ and $Y' = Y \setminus \{f(e)\}$);
  4. $Y \xleftarrow{e'}_{\mathcal{D}} Y' \implies \exists X', e : X \xleftarrow{e}_{\mathcal{C}} X' \text{ and } (X', Y', f \restriction_{X'}) \in R$ (automatically $e = f^{-1}(e')$ and $X' = X \setminus \{e\}$).
  *(Note: conditions 3 and 4 preserve the label automatically since $f$ is a labelled-poset isomorphism; in conditions 1 and 2, $\ell_{\mathcal{D}}(e') = \ell_{\mathcal{C}}(e)$ is forced because $f \cup \{(e, e')\}$ is a labelled-poset isomorphism.)*
- EIL syntax: $\varphi ::= \mathrm{tt} \mid \neg \varphi \mid \varphi \wedge \varphi' \mid \langle x : a \rangle\rangle \varphi \mid (x : a)\varphi \mid \langle\langle x \rangle \varphi$. Derived connectives: $\mathrm{ff} := \neg \mathrm{tt}$, $\varphi_1 \vee \varphi_2 := \neg(\neg \varphi_1 \wedge \neg \varphi_2)$, $[x : a]]\varphi := \neg \langle x : a \rangle\rangle \neg \varphi$, and $\langle\langle a \rangle \varphi := (w : a)\langle\langle w \rangle \varphi$ for $w \notin \mathrm{fi}(\varphi)$. Empty conjunctions are $\mathrm{tt}$ and empty disjunctions are $\mathrm{ff}$.

*(Note on image-finiteness: our proof below does not even need $\mathcal{D}$ to be finite or image-finite; every configuration $Y \in C_{\mathcal{D}}$ is already finite by Definition 3.1.)*

## 2. Exact Label-Multiset and Pointwise Isomorphism Formulas

For any finite set $Y$ labelled by $\ell : Y \to \mathrm{Act}$, write $m_Y : \mathrm{Act} \to \mathbb{N}$ for its label multiset ($m_Y(a) = |\{e \in Y : \ell(e) = a\}|$), $\mathbf{0}$ for the zero multiset, and $\delta_a$ for the singleton multiset at $a \in \mathrm{Act}$.

Fix an identifier $w \in \mathrm{Id}$. Define closed formulas $\mathrm{mlabel}(m) \in \mathrm{EIL}_{\mathrm{ro}}$ by induction on $\sum_{a \in \mathrm{Act}} m(a)$:
$$
\mathrm{mlabel}(\mathbf{0}) := \bigwedge_{c \in \mathrm{Act}} \neg (w : c)\,\mathrm{tt}, \qquad
\mathrm{mlabel}(m) := \bigvee_{\substack{c \in \mathrm{Act} \\ m(c) \ge 1}} (w : c)\langle\langle w \rangle\,\mathrm{mlabel}(m - \delta_c) \quad (m \neq \mathbf{0}).
$$
*(Because $\mathrm{Act}$ is finite, each $\mathrm{mlabel}(m)$ is a finite closed EIL formula; $\mathrm{fi}(\mathrm{mlabel}(m)) = \emptyset$.)*

**Lemma 1 (Exact multiset characterization).** *For every stable configuration structure $\mathcal{D}$, every $Y \in C_{\mathcal{D}}$, every environment $\rho$, and every finite multiset $m : \mathrm{Act} \to \mathbb{N}$,*
$$
\mathcal{D}, Y, \rho \models \mathrm{mlabel}(m) \iff m_Y = m.
$$

*Proof.* By induction on $|Y|$ (finite by Definition 3.1).
- If $|Y| = 0$, then $Y = \emptyset$ and $m_Y = \mathbf{0}$. Clearly $\mathcal{D}, \emptyset, \rho \models \mathrm{mlabel}(\mathbf{0})$ (vacuously if $\mathrm{Act} = \emptyset$, and because no $e' \in \emptyset$ exists otherwise). For $m \neq \mathbf{0}$, every disjunct $(w : c)\langle\langle w \rangle \dots$ is false at $\emptyset$.
- If $|Y| \ge 1$, then $Y$ contains some $e' \in Y$ with label $c = \ell_{\mathcal{D}}(e') \in \mathrm{Act}$, so $\mathcal{D}, Y, \rho \not\models \mathrm{mlabel}(\mathbf{0})$ (matching $m_Y \neq \mathbf{0}$). Assume $m \neq \mathbf{0}$:
  - ($\Rightarrow$) If $\mathcal{D}, Y, \rho \models \mathrm{mlabel}(m)$, there exist $c \in \mathrm{Act}$ with $m(c) \ge 1$, $e' \in Y$ with $\ell_{\mathcal{D}}(e') = c$, and $Y' = Y \setminus \{e'\} \in C_{\mathcal{D}}$ such that $\mathcal{D}, Y', \rho[w \mapsto e'] \models \mathrm{mlabel}(m - \delta_c)$ (permissible since $\mathrm{fi} = \emptyset$). Since $|Y'| = |Y| - 1$, the IH gives $m_{Y'} = m - \delta_c$, hence $m_Y = m_{Y'} + \delta_c = m$.
  - ($\Leftarrow$) If $m_Y = m$, by connectedness of $\mathcal{D}$ (Definition 3.2) there exists $e' \in Y$ with $Y' := Y \setminus \{e'\} \in C_{\mathcal{D}}$. Setting $c := \ell_{\mathcal{D}}(e')$, we have $m(c) = m_Y(c) \ge 1$ and $m_{Y'} = m - \delta_c$. By IH, $\mathcal{D}, Y', \rho[w \mapsto e'] \models \mathrm{mlabel}(m - \delta_c)$, so $\mathcal{D}, Y, \rho \models (w : c)\langle\langle w \rangle\,\mathrm{mlabel}(m - \delta_c)$, hence $\mathcal{D}, Y, \rho \models \mathrm{mlabel}(m)$. $\square$

Now fix a finite stable configuration structure $\mathcal{C}$, and assign a distinct identifier $z_e \in \mathrm{Id} \setminus \{w\}$ to each event $e \in E_{\mathcal{C}}$. For any $X \in C_{\mathcal{C}}$ and any downward-closed subset $Z \subseteq X$, let $\vec{z}_{X \setminus Z} = (z_{e_1}, \dots, z_{e_t})$ be a fixed ordering of $X \setminus Z$ such that $X \setminus \{e_1, \dots, e_r\}$ is downward-closed in $(X, <_X)$ (hence belongs to $C_{\mathcal{C}}$) for all $0 \le r \le t$ (obtained by taking a reverse linear extension of $(X \setminus Z, <_X)$). Write $\langle\langle \vec{z}_{X \setminus Z} \rangle\,\psi := \langle\langle z_{e_1} \rangle \cdots \langle\langle z_{e_t} \rangle\,\psi$ (equal to $\psi$ if $Z = X$).

For each $X \in C_{\mathcal{C}}$, define $\widehat{\theta}_X \in \mathrm{EIL}_{\mathrm{ro}}$ as the finite conjunction of:
1. $\mathrm{mlabel}(m_X)$;
2. $\langle\langle \vec{z}_X \rangle\,\mathrm{mlabel}(\mathbf{0})$;
3. for every $e \in X$, writing $Z_e := \{d \in X : d \le_X e\}$ (which is downward-closed in $X$, with $e$ maximal in $Z_e$, so $Z_e, Z_e \setminus \{e\} \in C_{\mathcal{C}}$):
   $$
   \langle\langle \vec{z}_{X \setminus Z_e} \rangle\bigl(\mathrm{mlabel}(m_{Z_e}) \wedge \langle\langle z_e \rangle\,\mathrm{mlabel}(m_{Z_e \setminus \{e\}})\bigr);
   $$
4. for every pair $d, e \in X$ with $d <_X e$, every subset $A \subseteq X$ with $d \in A$ and $e \notin A$, and every ordering $(a_1, \dots, a_s)$ of $A$:
   $$
   \neg \langle\langle z_{a_1} \rangle \cdots \langle\langle z_{a_s} \rangle\,\mathrm{tt}.
   $$

*(Note: $\mathrm{fi}(\widehat{\theta}_X) = \{z_e : e \in X\}$. Unlike Lemma 5.5 of the paper — whose proof is omitted in the EPTCS version and which states only "$\exists \rho$" assuming $|Y| = |X|$ — Lemma 2 below is completely self-contained and verifies the exact pointwise assignment $e \mapsto \rho(z_e)$ without assuming $|Y| = |X|$.)*

**Lemma 2 (Pointwise isomorphism characterization).** *For every $X \in C_{\mathcal{C}}$, every stable configuration structure $\mathcal{D}$, every $Y \in C_{\mathcal{D}}$, and every permissible environment $\rho$ for $\widehat{\theta}_X$ and $Y$, define $f_\rho : X \to Y$ by $f_\rho(e) := \rho(z_e)$. Then*
$$
\mathcal{D}, Y, \rho \models \widehat{\theta}_X \iff f_\rho \text{ is a labelled-poset isomorphism } (X, <_X, \ell_{\mathcal{C}} \restriction_X) \xrightarrow{\sim} (Y, <_Y, \ell_{\mathcal{D}} \restriction_Y).
$$

*Proof.*
- **($\Leftarrow$)** Suppose $f_\rho : X \xrightarrow{\sim} Y$ is a labelled-poset isomorphism. By Lemma 1, (1) holds since $m_Y = m_X$. For (2) and (3), every downward-closed subset $Z' \subseteq X$ maps to a downward-closed subset $f_\rho(Z') \subseteq Y$, hence a sub-configuration in $C_{\mathcal{D}}$ (Definition 3.3), and at every reverse step the identifiers remaining free in the continuation formula belong to the remaining configuration because $f_\rho$ is a bijection. Thus (2) ends at $f_\rho(\emptyset) = \emptyset$ (satisfying $\mathrm{mlabel}(\mathbf{0})$ by Lemma 1), and for each $e \in X$, (3) steps to $f_\rho(Z_e)$ (multiset $m_{Z_e}$) and then removes $f_\rho(e)$ to reach $f_\rho(Z_e \setminus \{e\})$ (multiset $m_{Z_e \setminus \{e\}}$). For (4), if $d <_X e$ and $A \subseteq X$ has $d \in A, e \notin A$, any successful execution of $\langle\langle z_{a_1} \rangle \cdots \langle\langle z_{a_s} \rangle\,\mathrm{tt}$ would yield a sub-configuration $Y \setminus f_\rho(A) \in C_{\mathcal{D}}$ containing $f_\rho(e)$ and omitting $f_\rho(d)$ (since $f_\rho$ is injective), contradicting $f_\rho(d) <_Y f_\rho(e)$.
- **($\Rightarrow$)** Suppose $\mathcal{D}, Y, \rho \models \widehat{\theta}_X$.
  - *Bijection:* By (1) and Lemma 1, $m_Y = m_X$, so $|Y| = |X|$. By (2), removing $f_\rho(e_1), \dots, f_\rho(e_{|X|})$ one at a time reduces the cardinality of $Y$ by $1$ at each step and ends at $\emptyset$ (by Lemma 1). Hence $f_\rho(e_1), \dots, f_\rho(e_{|X|})$ are pairwise distinct and exhaust $Y$, so $f_\rho : X \to Y$ is a bijection.
  - *Labels and non-causality:* Fix $e \in X$. By (3) and injectivity of $f_\rho$, the configuration $f_\rho(Z_e) = Y \setminus f_\rho(X \setminus Z_e)$ belongs to $C_{\mathcal{D}}$ and satisfies $m_{f_\rho(Z_e)} = m_{Z_e}$, while $f_\rho(Z_e \setminus \{e\}) = f_\rho(Z_e) \setminus \{f_\rho(e)\} \in C_{\mathcal{D}}$ satisfies $m_{f_\rho(Z_e \setminus \{e\})} = m_{Z_e \setminus \{e\}}$ (by Lemma 1). Subtracting multisets yields $\delta_{\ell_{\mathcal{D}}(f_\rho(e))} = \delta_{\ell_{\mathcal{C}}(e)}$, i.e., $\ell_{\mathcal{D}}(f_\rho(e)) = \ell_{\mathcal{C}}(e)$. Moreover, for any $d \in X \setminus \{e\}$ with $d \not<_X e$, we have $d \notin Z_e$, so $f_\rho(Z_e) \in C_{\mathcal{D}}$ contains $f_\rho(e)$ and omits $f_\rho(d)$; by Definition 3.3, $f_\rho(d) \not<_Y f_\rho(e)$.
  - *Causality:* Let $d, e \in X$ satisfy $d <_X e$. Suppose for contradiction that $f_\rho(d) \not<_Y f_\rho(e)$. By Definition 3.3, there exists a sub-configuration $Y' \in C_{\mathcal{D}}$ with $Y' \subseteq Y$, $f_\rho(e) \in Y'$, and $f_\rho(d) \notin Y'$. Let $A := f_\rho^{-1}(Y \setminus Y') \subseteq X$; then $d \in A$ and $e \notin A$. Since $Y'$ is downward-closed in $(Y, <_Y)$, taking a reverse linear extension $(f_\rho(a_1), \dots, f_\rho(a_s))$ of $(Y \setminus Y', <_Y)$ ensures that $Y \setminus \{f_\rho(a_1), \dots, f_\rho(a_r)\}$ is downward-closed in $(Y, <_Y)$ (hence in $C_{\mathcal{D}}$) for every $0 \le r \le s$. Because $\mathrm{fi}(\mathrm{tt}) = \emptyset$ and the elements $f_\rho(a_r)$ are distinct and present prior to step $r$, $\rho$ is permissible at every step, giving $\mathcal{D}, Y, \rho \models \langle\langle z_{a_1} \rangle \cdots \langle\langle z_{a_s} \rangle\,\mathrm{tt}$ and contradicting (4). Hence $f_\rho(d) <_Y f_\rho(e)$. $\square$

## 3. Finite-Round HH Relations and Composition

For any two stable configuration structures $\mathcal{A}, \mathcal{B}$ over $\mathrm{Act}$ and any integer $k \ge 0$, define $\mathrm{HH}_k(\mathcal{A}, \mathcal{B}) \subseteq S(\mathcal{A}, \mathcal{B})$ inductively:
- $\mathrm{HH}_0(\mathcal{A}, \mathcal{B}) := S(\mathcal{A}, \mathcal{B}) = \{(U, V, f) : U \in C_{\mathcal{A}},\ V \in C_{\mathcal{B}},\ f : U \xrightarrow{\sim} V\}$;
- $(U, V, f) \in \mathrm{HH}_{k+1}(\mathcal{A}, \mathcal{B})$ iff $(U, V, f) \in S(\mathcal{A}, \mathcal{B})$ and:
  1. $\forall\, U \xrightarrow{a}_{\mathcal{A}} U'$, $\exists\, V \xrightarrow{b}_{\mathcal{B}} V'$ with $(U', V', f \cup \{(a, b)\}) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{B})$;
  2. $\forall\, V \xrightarrow{b}_{\mathcal{B}} V'$, $\exists\, U \xrightarrow{a}_{\mathcal{A}} U'$ with $(U', V', f \cup \{(a, b)\}) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{B})$;
  3. $\forall\, U \xleftarrow{a}_{\mathcal{A}} U'$, letting $b := f(a)$ and $V' := V \setminus \{b\}$, we have $V \xleftarrow{b}_{\mathcal{B}} V'$ and $(U', V', f \restriction_{U'}) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{B})$ (and symmetrically for $V \xleftarrow{b}_{\mathcal{B}} V'$, which holds automatically because $f$ is an order isomorphism so $b$ is maximal in $V$ iff $f^{-1}(b)$ is maximal in $U$).

Clearly $\mathrm{HH}_0 \supseteq \mathrm{HH}_1 \supseteq \mathrm{HH}_2 \supseteq \cdots$ (by induction on $k$: $k = 0$ is immediate, and the step preserves monotonicity).

**Lemma 3 (Symmetry and composition).** *For all stable configuration structures $\mathcal{A}, \mathcal{B}, \mathcal{E}$ and all $k \ge 0$:*
1. *(Symmetry)* $(U, V, f) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{B}) \implies (V, U, f^{-1}) \in \mathrm{HH}_k(\mathcal{B}, \mathcal{A})$.
2. *(Composition)* $(U, V, f) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{B})$ and $(V, W, g) \in \mathrm{HH}_k(\mathcal{B}, \mathcal{E}) \implies (U, W, g \circ f) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{E})$.

*Proof.* Both follow by straightforward induction on $k$. Symmetry is immediate from the symmetry of conditions (1)–(3) (noting that for $U \xleftarrow{a} U'$, $V \xleftarrow{f(a)} V'$ holds iff $f^{-1}(f(a)) = a$ is removed). For composition:
- Base $k = 0$: if $f : U \xrightarrow{\sim} V$ and $g : V \xrightarrow{\sim} W$ are labelled-poset isomorphisms, so is $g \circ f : U \xrightarrow{\sim} W$.
- Step $k \to k + 1$: assume $(U, V, f) \in \mathrm{HH}_{k+1}(\mathcal{A}, \mathcal{B})$ and $(V, W, g) \in \mathrm{HH}_{k+1}(\mathcal{B}, \mathcal{E})$.
  - Forward in $\mathcal{A}$: given $U \xrightarrow{a}_{\mathcal{A}} U'$, pick $V \xrightarrow{b}_{\mathcal{B}} V'$ with $(U', V', f \cup \{(a, b)\}) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{B})$, then pick $W \xrightarrow{c}_{\mathcal{E}} W'$ with $(V', W', g \cup \{(b, c)\}) \in \mathrm{HH}_k(\mathcal{B}, \mathcal{E})$. Since $a \notin U$, $b \notin V$, and $c \notin W$, we have $(g \cup \{(b, c)\}) \circ (f \cup \{(a, b)\}) = (g \circ f) \cup \{(a, c)\}$. By IH, $(U', W', (g \circ f) \cup \{(a, c)\}) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{E})$.
  - Forward in $\mathcal{E}$: symmetric (using part 1, or reversing the chain).
  - Reverse in $\mathcal{A}$: given $U \xleftarrow{a}_{\mathcal{A}} U'$, let $b = f(a)$, $V' = V \setminus \{b\}$, $c = g(b) = (g \circ f)(a)$, $W' = W \setminus \{c\}$. Then $V \xleftarrow{b}_{\mathcal{B}} V'$, $W \xleftarrow{c}_{\mathcal{E}} W'$, $(U', V', f \restriction_{U'}) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{B})$, and $(V', W', g \restriction_{V'}) \in \mathrm{HH}_k(\mathcal{B}, \mathcal{E})$. Since $(g \restriction_{V'}) \circ (f \restriction_{U'}) = (g \circ f) \restriction_{U'}$, the IH gives $(U', W', (g \circ f) \restriction_{U'}) \in \mathrm{HH}_k(\mathcal{A}, \mathcal{E})$. $\square$

## 4. Exact Formula Characterization of $\mathrm{HH}_k(\mathcal{C}, \mathcal{D})$

Choose pairwise distinct fresh identifiers $x_1, x_2, x_3, \dots \in \mathrm{Id} \setminus (\{w\} \cup \{z_e : e \in E_{\mathcal{C}}\})$. For each $X \in C_{\mathcal{C}}$ and $k \ge 0$, define $\widehat{\chi}_{X, k} \in \mathrm{EIL}$ inductively:
$$
\widehat{\chi}_{X, 0} := \widehat{\theta}_X,
$$
$$
\widehat{\chi}_{X, k+1} := \widehat{\theta}_X
\;\wedge\; \bigwedge_{X \xrightarrow{e}_{\mathcal{C}} X'} \langle z_e : \ell_{\mathcal{C}}(e) \rangle\rangle\,\widehat{\chi}_{X', k}
\;\wedge\; \bigwedge_{a \in \mathrm{Act}} [x_{k+1} : a]] \bigvee_{\substack{X \xrightarrow{e}_{\mathcal{C}} X' \\ \ell_{\mathcal{C}}(e) = a}} \widehat{\chi}_{X', k}[x_{k+1} / z_e]
\;\wedge\; \bigwedge_{X \xleftarrow{e}_{\mathcal{C}} X'} \langle\langle z_e \rangle\,\widehat{\chi}_{X', k}.
$$
*(Here $\widehat{\chi}_{X', k}[x_{k+1} / z_e]$ denotes substitution of $x_{k+1}$ for all free occurrences of $z_e$.)*

By immediate induction on $k$:
1. Every $\widehat{\chi}_{X, k}$ is a finite EIL formula (since $\mathcal{C}$ and $\mathrm{Act}$ are finite);
2. Every bound identifier appearing in $\widehat{\chi}_{X, k}$ belongs to $\{w, x_1, \dots, x_k\} \cup \{z_e : e \in E_{\mathcal{C}}\}$; in particular, $x_{k+1}$ does **not** occur free or bound anywhere in $\widehat{\chi}_{X', k}$. Thus the substitution $\widehat{\chi}_{X', k}[x_{k+1} / z_e]$ (replacing only *free* occurrences of $z_e$, stopping at any inner binding $\langle z_e : a \rangle\rangle$ after a reverse move removes $e$) is always capture-free.
3. $\mathrm{fi}(\widehat{\chi}_{X, k}) = \{z_e : e \in X\}$ (for $X \xrightarrow{e} X'$, $\mathrm{fi}(\widehat{\chi}_{X', k}) \setminus \{z_e\} = \{z_d : d \in X\}$, and $\mathrm{fi}(\widehat{\chi}_{X', k}[x_{k+1}/z_e]) \setminus \{x_{k+1}\} = \{z_d : d \in X\}$; for $X \xleftarrow{e} X'$, $\mathrm{fi}(\widehat{\chi}_{X', k}) \cup \{z_e\} = \{z_d : d \in X\}$). In particular, $\widehat{\chi}_{\emptyset, k}$ is **closed**.

**Lemma 4 (Exact game equivalence).** *For every $k \ge 0$, every $X \in C_{\mathcal{C}}$, every stable configuration structure $\mathcal{D}$, every $Y \in C_{\mathcal{D}}$, and every permissible environment $\rho$ for $\widehat{\chi}_{X, k}$ and $Y$ (with $f_\rho(e) := \rho(z_e)$),*
$$
\mathcal{D}, Y, \rho \models \widehat{\chi}_{X, k} \iff (X, Y, f_\rho) \in \mathrm{HH}_k(\mathcal{C}, \mathcal{D}).
$$
*In particular, $\mathcal{D} \models \widehat{\chi}_{\emptyset, k} \iff (\emptyset, \emptyset, \emptyset) \in \mathrm{HH}_k(\mathcal{C}, \mathcal{D})$.*

*Proof.* By induction on $k$.
- Base $k = 0$: immediate from Lemma 2.
- Step $k \to k + 1$: by Lemma 2, the $\widehat{\theta}_X$ conjunct holds iff $(X, Y, f_\rho) \in S(\mathcal{C}, \mathcal{D})$. Assuming this:
  - The second conjunct holds iff for every $X \xrightarrow{e}_{\mathcal{C}} X'$ ($e \notin X$, so $z_e \notin \{z_d : d \in X\}$), there exist $Y', e'$ with $Y \xrightarrow{e'}_{\mathcal{D}} Y'$, $\ell_{\mathcal{D}}(e') = \ell_{\mathcal{C}}(e)$, and $\mathcal{D}, Y', \rho[z_e \mapsto e'] \models \widehat{\chi}_{X', k}$. Since $f_{\rho[z_e \mapsto e']} = f_\rho \cup \{(e, e')\}$, by IH this is equivalent to condition (1) of $\mathrm{HH}_{k+1}(\mathcal{C}, \mathcal{D})$.
  - The third conjunct holds iff for every $a \in \mathrm{Act}$ and every $Y \xrightarrow{e'}_{\mathcal{D}} Y'$ with $\ell_{\mathcal{D}}(e') = a$, there exists $X \xrightarrow{e}_{\mathcal{C}} X'$ with $\ell_{\mathcal{C}}(e) = a$ such that $\mathcal{D}, Y', \rho[x_{k+1} \mapsto e'] \models \widehat{\chi}_{X', k}[x_{k+1} / z_e]$. Since $x_{k+1}$ does not occur anywhere in $\widehat{\chi}_{X', k}$ and $z_e \notin \{z_d : d \in X\}$, the standard substitution property gives $\mathcal{D}, Y', \rho[x_{k+1} \mapsto e'] \models \widehat{\chi}_{X', k}[x_{k+1} / z_e] \iff \mathcal{D}, Y', \rho[z_e \mapsto e'] \models \widehat{\chi}_{X', k}$. By IH, this is equivalent to condition (2) of $\mathrm{HH}_{k+1}(\mathcal{C}, \mathcal{D})$. *(Note: if no $X \xrightarrow{e} X'$ has label $a$, the empty disjunction is $\mathrm{ff}$, forbidding any $a$-transition from $Y$.)*
  - The fourth conjunct holds iff for every $X \xleftarrow{e}_{\mathcal{C}} X'$ (so $e \in X$), $Y' := Y \setminus \{f_\rho(e)\} \in C_{\mathcal{D}}$, $\rho$ is permissible for $\widehat{\chi}_{X', k}$ and $Y'$ (automatic since $\mathrm{fi}(\widehat{\chi}_{X', k}) = \{z_d : d \in X'\}$ and $f_\rho(X') = Y'$), and $\mathcal{D}, Y', \rho \models \widehat{\chi}_{X', k}$. Since $f_{\rho \restriction_{\{z_d : d \in X'\}}} = f_\rho \restriction_{X'}$, by IH this is equivalent to condition (3) of $\mathrm{HH}_{k+1}(\mathcal{C}, \mathcal{D})$. $\square$

## 5. Main Theorem

**Theorem.** *Let $\mathrm{Act}$ be finite, and let $\mathcal{C}$ be a finite stable configuration structure over $\mathrm{Act}$. Put $c(\mathcal{C}) := \max_{X \in C_{\mathcal{C}}} |X|$. Then there exists an integer $k_0 \ge 1$ with $k_0 \le |\mathrm{HH}_0(\mathcal{C}, \mathcal{C})| + 1$ such that $\mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{C}) = \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{C})$. Setting $N := k_0 + c(\mathcal{C})$, the single closed formula $\widehat{\chi}_{\mathcal{C}} := \widehat{\chi}_{\emptyset, N} \in \mathrm{EIL}$ satisfies, for **every** stable configuration structure $\mathcal{D}$ over $\mathrm{Act}$ (finite or infinite),*
$$
\mathcal{C} \approx_{\mathrm{hh}} \mathcal{D} \iff \mathcal{D} \models \widehat{\chi}_{\mathcal{C}}.
$$

*Proof.* Because $\mathcal{C}$ is finite, $S(\mathcal{C}, \mathcal{C}) = \mathrm{HH}_0(\mathcal{C}, \mathcal{C})$ is finite (and nonempty, containing $(\emptyset, \emptyset, \emptyset)$). In the descending chain $\mathrm{HH}_0(\mathcal{C}, \mathcal{C}) \supseteq \mathrm{HH}_1(\mathcal{C}, \mathcal{C}) \supseteq \cdots$, at most $|\mathrm{HH}_0(\mathcal{C}, \mathcal{C})|$ strict inclusions can occur, so there exists $k_0 \in \{1, \dots, |\mathrm{HH}_0(\mathcal{C}, \mathcal{C})| + 1\}$ such that $\mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{C}) = \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{C})$.

Put $N := k_0 + c(\mathcal{C})$.

- **($\Rightarrow$)** If $\mathcal{C} \approx_{\mathrm{hh}} \mathcal{D}$, let $R$ be an HH-bisimulation between $\mathcal{C}$ and $\mathcal{D}$. An immediate induction on $k \ge 0$ shows $R \subseteq \mathrm{HH}_k(\mathcal{C}, \mathcal{D})$ for all $k$. In particular $(\emptyset, \emptyset, \emptyset) \in R \subseteq \mathrm{HH}_N(\mathcal{C}, \mathcal{D})$, so $\mathcal{D} \models \widehat{\chi}_{\emptyset, N}$ by Lemma 4.

- **($\Leftarrow$)** Suppose $\mathcal{D} \models \widehat{\chi}_{\emptyset, N}$. By Lemma 4, $(\emptyset, \emptyset, \emptyset) \in \mathrm{HH}_N(\mathcal{C}, \mathcal{D})$.

  **Claim (Bounded height and full reachability).** *Every configuration $Y \in C_{\mathcal{D}}$ satisfies $|Y| \le c(\mathcal{C})$, and there exist $X_Y \in C_{\mathcal{C}}$ and $g_Y : X_Y \xrightarrow{\sim} Y$ such that $(X_Y, Y, g_Y) \in \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D})$.*

  *Proof of Claim.* Let $Y \in C_{\mathcal{D}}$ be arbitrary, and put $m := |Y|$ (finite by Definition 3.1). Because $\mathcal{D}$ is rooted and connected (Definition 3.2), there is a forward path $\emptyset = Y_0 \xrightarrow{e'_1}_{\mathcal{D}} Y_1 \xrightarrow{e'_2}_{\mathcal{D}} \cdots \xrightarrow{e'_m}_{\mathcal{D}} Y_m = Y$ in $\mathcal{D}$.
  - If $m > c(\mathcal{C})$, restrict to the prefix of length $r := c(\mathcal{C}) + 1$. Since $k_0 \ge 1$, we have $r \le c(\mathcal{C}) + k_0 = N$, so $(\emptyset, \emptyset, \emptyset) \in \mathrm{HH}_r(\mathcal{C}, \mathcal{D})$. Repeatedly applying condition (2) of $\mathrm{HH}_j$ along $Y_0 \to Y_1 \to \cdots \to Y_r$ produces a configuration $X_r \in C_{\mathcal{C}}$ isomorphic to $Y_r$, so $|X_r| = |Y_r| = r = c(\mathcal{C}) + 1 > c(\mathcal{C})$, contradicting the definition of $c(\mathcal{C})$.
  - Hence $m \le c(\mathcal{C})$, so $N - m = k_0 + c(\mathcal{C}) - m \ge k_0$. Repeatedly applying condition (2) along $Y_0 \to Y_1 \to \cdots \to Y_m = Y$ starting from $(\emptyset, \emptyset, \emptyset) \in \mathrm{HH}_N(\mathcal{C}, \mathcal{D})$ yields $(X_Y, Y, g_Y) \in \mathrm{HH}_{N - m}(\mathcal{C}, \mathcal{D}) \subseteq \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D})$. $\square$

  Now define
  $$
  R := \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D}).
  $$
  We verify that $R$ is an HH-bisimulation between $\mathcal{C}$ and $\mathcal{D}$.

  First, since $N = k_0 + c(\mathcal{C}) \ge k_0$, we have $(\emptyset, \emptyset, \emptyset) \in \mathrm{HH}_N(\mathcal{C}, \mathcal{D}) \subseteq \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D}) = R$.

  Second, notice the following **upgrade property**: for any triple $(X', Y', f') \in \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{D})$, we automatically have $(X', Y', f') \in \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D})$. Indeed, since $Y' \in C_{\mathcal{D}}$, the Claim supplies $(X_{Y'}, Y', g_{Y'}) \in \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D}) \subseteq \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{D})$. By Lemma 3(1), $(Y', X_{Y'}, g_{Y'}^{-1}) \in \mathrm{HH}_{k_0 - 1}(\mathcal{D}, \mathcal{C})$. By Lemma 3(2),
  $$
  (X', X_{Y'}, g_{Y'}^{-1} \circ f') \in \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{C}) = \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{C}),
  $$
  using our choice of $k_0$. Composing once more via Lemma 3(2) with $(X_{Y'}, Y', g_{Y'}) \in \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D})$ gives
  $$
  \bigl(X',\, Y',\, g_{Y'} \circ (g_{Y'}^{-1} \circ f')\bigr) = (X', Y', f') \in \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D}) = R.
  $$

  Finally, let $(X, Y, f) \in R = \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D})$. Because $k_0 \ge 1$, every challenge in conditions (1)–(4) of HH-bisimulation has a matching move in $\mathcal{C}$ or $\mathcal{D}$ landing at a triple $(X', Y', f') \in \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{D})$ (for condition (4), $Y \xleftarrow{e'} Y'$ implies $e'$ is maximal in $Y$, hence $e = f^{-1}(e')$ is maximal in $X$, hence $X' = X \setminus \{e\} \in C_{\mathcal{C}}$ and $X \xleftarrow{e} X'$, so condition (3) applies). By the upgrade property, every such $(X', Y', f')$ belongs to $R$. Therefore $R$ is an HH-bisimulation between $\mathcal{C}$ and $\mathcal{D}$, i.e., $\mathcal{C} \approx_{\mathrm{hh}} \mathcal{D}$. $\blacksquare$

## 6. Remarks

1. **Relationship to Definition 6.8 of Phillips–Ulidowski (2011).** The paper's own formula $\chi^{\mathrm{hh}}_{\mathcal{C}, N}$ already equals $\widehat{\chi}_{\emptyset, N}$ whenever $\theta'_X$ satisfies the pointwise form of Lemma 5.5 (and size $|Y| = |X|$ is enforced inductively from $\emptyset$). Using $\widehat{\theta}_X$ makes the proof entirely self-contained without needing the omitted proof of Lemma 5.5.
2. **Finiteness of $\mathrm{Act}$ is necessary.** If $\mathrm{Act}$ is infinite, any single finite EIL formula $\varphi$ mentions only finitely many labels $L \subset \mathrm{Act}$. Picking $b \in \mathrm{Act} \setminus L$ and letting $\mathcal{D}$ be the disjoint union of $\mathcal{C}$ with a single $b$-labelled event $\{e_b\}$ (so $C_{\mathcal{D}} = C_{\mathcal{C}} \cup \{\{e_b\}\}$), one easily checks $\mathcal{D}$ is a finite stable configuration structure with $\mathcal{D} \not\approx_{\mathrm{hh}} \mathcal{C}$ (if $b \notin \ell_{\mathcal{C}}(E_{\mathcal{C}})$), while by induction on $\varphi$ — no modality in $\varphi$ can bind $b$ — $\mathcal{D} \models \varphi \iff \mathcal{C} \models \varphi$. (Note: Definition 6.8 and Theorem 6.9 already assume $\mathrm{Act}$ is finite.)
3. **Sharpness / non-claims.** The proof establishes existence of a single characteristic formula $\widehat{\chi}_{\mathcal{C}}$ of finite modal depth $N = k_0(\mathcal{C}) + c(\mathcal{C})$ for every finite stable configuration structure $\mathcal{C}$ over finite $\mathrm{Act}$ (and in fact works against all stable configuration structures $\mathcal{D}$, finite or infinite). We do not claim optimality of $N = k_0(\mathcal{C}) + c(\mathcal{C})$ or of the formula size (which is exponential/tower-sized in $N$ as in Definition 6.8).
4. **Why the intuitive "distant defect" counterexample fails.** Even in a graph-encoded configuration structure $\mathcal{C}(G)$ (configs of size $\le 2$) where $G$ has a $b$-tagged stem of length $\ell$ attached to a triangle plus a disjoint $a$-triangle and $H$ is a cycle of length $30$ with a single $b$ attached at $w_0$, the vertex $w_{\ell+1}$ sits at distance $1$ from $\emptyset$ and is adjacent to $w_\ell$, so Attacker jumps directly to $w_{\ell+1}$, steps to $w_\ell$, and exposes the mismatch in $k_0 + 2$ moves. That boundary-crossing mechanism is precisely what the upgrade property formalizes for arbitrary $c(\mathcal{C})$.
