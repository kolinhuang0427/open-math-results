# Proof: $L_{\mathrm{RCC5}}(\mathcal{TOP})$ and $L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ Are $\Pi^1_1$-Hard (Not Recursively Enumerable)

**Target:** `targets/lutz-cs0605064-rcc5-non-re/` — Carsten Lutz and Frank Wolter, *"Modal Logics of Topological Relations"*, `arXiv:cs/0605064v2` (`2006-06-22`; *LMCS* 2(2:5), 2006, `doi:10.2168/lmcs-2(2:5)2006`), §1 (ll. 300–303), §6 (ll. 3240–3242), §7 (ll. 3297–3301).

---

## Theorem

Let $n \ge 1$ be any integer, and let $\mathcal{S}$ be any class of concrete $\mathrm{RCC5}$-structures satisfying
$$\{\mathfrak{R}^5(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})\} \;\subseteq\; \mathcal{S} \;\subseteq\; \{\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}}) \mid \mathfrak{T} \in \mathcal{TOP}\}.$$
Then the modal logic $L_{\mathrm{RCC5}}(\mathcal{S})$ is **$\Pi^1_1$-hard**, and in particular **not recursively enumerable** (and not arithmetical).

As immediate special cases, **$L_{\mathrm{RCC5}}(\mathcal{TOP})$** and **$L_{\mathrm{RCC5}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$** (for every $n \ge 1$) are $\Pi^1_1$-hard and not recursively enumerable, refuting the authors' conjecture at ll. 3300–3301.

*(The same proof holds verbatim when regions are defined as non-empty regular open sets, cf. fn. 1, ll. 448–450.)*

---

## Proof

### 1. Topological Preliminaries (Arbitrary Suprema in $\mathfrak{T}_{\mathrm{reg}}$)

Let $\mathfrak{T} = (U, \mathbb{I})$ be any topological space, with closure $\mathbb{C}(X) = U \setminus \mathbb{I}(U \setminus X)$ and domain $\mathfrak{T}_{\mathrm{reg}} = \{r \subseteq U \mid r \neq \varnothing,\; \mathbb{C}\mathbb{I}(r) = r\}$. Recall that:
- $r \in \mathfrak{T}_{\mathrm{reg}} \implies \mathbb{I}(r) \neq \varnothing$ (otherwise $r = \mathbb{C}(\varnothing) = \varnothing$).
- For $r, s \in \mathfrak{T}_{\mathrm{reg}}$, $(r, s) \in \mathrm{dr}^{\mathfrak{T}} \iff \mathbb{I}(r) \cap \mathbb{I}(s) = \varnothing \iff \mathbb{I}(r) \cap s = \varnothing$.
  *(Indeed, $\mathbb{I}(r)$ is open, so $\mathbb{I}(r) \cap \mathbb{I}(s) = \varnothing \implies \mathbb{I}(r) \cap \mathbb{C}\mathbb{I}(s) = \varnothing \implies \mathbb{I}(r) \cap s = \varnothing$; the converse follows from $\mathbb{I}(s) \subseteq s$.)*
- For any non-empty $\mathcal{F} \subseteq \mathfrak{T}_{\mathrm{reg}}$, define
  $$\mathrm{Sup}(\mathcal{F}) := \mathbb{C}\Big(\bigcup_{x\in\mathcal{F}} x\Big).$$

#### Lemma 0
For every topological space $\mathfrak{T}$ and every non-empty $\mathcal{F} \subseteq \mathfrak{T}_{\mathrm{reg}}$, writing $S := \mathrm{Sup}(\mathcal{F})$:
1. $S \in \mathfrak{T}_{\mathrm{reg}}$, and $x \subseteq S$ for every $x \in \mathcal{F}$.
2. For any $t \in \mathfrak{T}_{\mathrm{reg}}$, if $x \subseteq t$ for all $x \in \mathcal{F}$, then $S \subseteq t$.
3. For any $t \in \mathfrak{T}_{\mathrm{reg}}$, if $t \mathrel{\mathrm{dr}} x$ for all $x \in \mathcal{F}$, then $t \mathrel{\mathrm{dr}} S$.
4. If $\mathcal{F} = \{x_1, \dots, x_k\}$ is finite, then $S = \bigcup_{j=1}^k x_j$.
5. If $r, x, t \in \mathfrak{T}_{\mathrm{reg}}$ satisfy $r \mathrel{\mathrm{dr}} x$ and $r \subsetneq t \subsetneq \mathrm{Sup}(\{r, x\})$, then $t \mathrel{\mathrm{po}} x$.
6. If $W \subseteq \mathfrak{T}_{\mathrm{reg}}$ consists of pairwise $\mathrm{dr}$ regions and $\varnothing \neq A \subseteq W$, then for every $x \in W$: $x \subseteq \mathrm{Sup}(A) \iff x \in A$, and $x \mathrel{\mathrm{dr}} \mathrm{Sup}(A) \iff x \notin A$.

*Proof.*
(1) Since $\mathcal{F} \neq \varnothing$ and each $x \in \mathcal{F}$ is non-empty, $S \neq \varnothing$. For every $x \in \mathcal{F}$, $\mathbb{I}(x) \subseteq x \subseteq S$ and $\mathbb{I}(x)$ is open, so $\mathbb{I}(x) \subseteq \mathbb{I}(S) \subseteq \mathbb{C}\mathbb{I}(S)$. Since $\mathbb{C}\mathbb{I}(S)$ is closed, $x = \mathbb{C}\mathbb{I}(x) \subseteq \mathbb{C}\mathbb{I}(S)$. Hence $\bigcup_{x\in\mathcal{F}} x \subseteq \mathbb{C}\mathbb{I}(S)$, and taking closures yields $S \subseteq \mathbb{C}\mathbb{I}(S)$. Conversely, $\mathbb{I}(S) \subseteq S$ and $S$ is closed, so $\mathbb{C}\mathbb{I}(S) \subseteq S$. Thus $\mathbb{C}\mathbb{I}(S) = S$. Clearly $x \subseteq S$ for all $x \in \mathcal{F}$.
(2) $\bigcup_{x\in\mathcal{F}} x \subseteq t$ and $t = \mathbb{C}\mathbb{I}(t)$ is closed, so $S = \mathbb{C}(\bigcup_{x\in\mathcal{F}} x) \subseteq t$.
(3) For all $x \in \mathcal{F}$, $t \mathrel{\mathrm{dr}} x$ implies $\mathbb{I}(t) \cap x = \varnothing$. Thus $\mathbb{I}(t) \cap \bigcup_{x\in\mathcal{F}} x = \varnothing$. Because $\mathbb{I}(t)$ is open, $\mathbb{I}(t) \cap S = \varnothing$, so $t \mathrel{\mathrm{dr}} S$.
(4) A finite union of closed sets is closed, so $\mathbb{C}(\bigcup_{j=1}^k x_j) = \bigcup_{j=1}^k x_j$.
(5) By (4), $r \subsetneq t \subsetneq r \cup x$. Let $V := \mathbb{I}(t) \setminus r$. Since $r$ is closed, $V$ is open. If $V = \varnothing$, then $\mathbb{I}(t) \subseteq r$, so $t = \mathbb{C}\mathbb{I}(t) \subseteq r$, contradicting $r \subsetneq t$. Hence $V$ is non-empty and contained in $x$. Since $x = \mathbb{C}\mathbb{I}(x)$ and $V$ is open, $V \cap \mathbb{I}(x) \neq \varnothing$ (otherwise $V \cap \mathbb{C}\mathbb{I}(x) = V \cap x = \varnothing$). Thus $\mathbb{I}(t) \cap \mathbb{I}(x) \neq \varnothing$. Moreover, $t \not\subseteq x$ (otherwise $r \subseteq x$, giving $\mathbb{I}(r) = \mathbb{I}(r)\cap\mathbb{I}(x) = \varnothing$, contradicting $r \in \mathfrak{T}_{\mathrm{reg}}$), and $x \not\subseteq t$ (otherwise $r \cup x \subseteq t$, contradicting $t \subsetneq r \cup x$). Hence $t \mathrel{\mathrm{po}} x$.
(6) If $x \in A$, then $x \subseteq \mathrm{Sup}(A)$ by (1). If $x \in W \setminus A$, then $x \mathrel{\mathrm{dr}} y$ for all $y \in A$, so $x \mathrel{\mathrm{dr}} \mathrm{Sup}(A)$ by (3), which also implies $x \not\subseteq \mathrm{Sup}(A)$ (since $\mathbb{I}(x) \neq \varnothing$). $\square$

*(Remark on regular open sets: if $\mathfrak{T}_{\mathrm{reg}}$ is replaced by non-empty regular open sets with $s \mathrel{\mathrm{dr}} t \iff s \cap t = \varnothing$, $s \mathrel{\mathrm{pp}} t \iff s \subsetneq t$, and $\mathrm{Sup}(\mathcal{F}) := \mathbb{I}\mathbb{C}(\bigcup_{x\in\mathcal{F}} x)$, then Lemma 0(1)–(6) hold by the same argument, replacing $r \cup x$ with $\mathbb{I}\mathbb{C}(r \cup x)$ in (4)–(5) and using $V := t \setminus \mathbb{C}(r)$.)*

---

### 2. Reduction from the Recurrent $\mathbb{N}\times\mathbb{N}$ Domino Problem

Recall that the *recurrent tiling problem* (Harel 1985) takes a finite tiling system $\mathcal{D} = (D, H, V)$ with $D = \{D_1, \dots, D_m\}$ ($m \ge 1$, distinguished domino $D_1 \in D$) and $H, V \subseteq D \times D$, and asks whether there exists a map $t : \mathbb{N} \times \mathbb{N} \to D$ such that:
1. $(t(u, v), t(u+1, v)) \in H$ and $(t(u, v), t(u, v+1)) \in V$ for all $u, v \in \mathbb{N}$; and
2. $\{u \in \mathbb{N} \mid t(u, 0) = D_1\}$ is infinite.

This problem is $\Sigma^1_1$-complete (so its complement is $\Pi^1_1$-complete). We construct computably an $\mathcal{L}_{\mathrm{RCC5}}$-formula $\Psi_{\mathcal{D}}$ such that for every class $\mathcal{S}$ with $\{\mathfrak{R}^5(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})\} \subseteq \mathcal{S} \subseteq \{\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}}) \mid \mathfrak{T} \in \mathcal{TOP}\}$:
$$\mathcal{D} \text{ has a recurrent } \mathbb{N}\times\mathbb{N} \text{ tiling} \iff \Psi_{\mathcal{D}} \text{ is satisfiable in } \mathcal{S} \iff \neg\Psi_{\mathcal{D}} \notin L_{\mathrm{RCC5}}(\mathcal{S}).$$

**Notation:** Write $i \oplus k := (i + k) \bmod 3$ for $i, k \in \{0,1,2\}$. Define the universal modalities
$$\Box_u \varphi := [\mathrm{eq}]\varphi \wedge [\mathrm{dr}]\varphi \wedge [\mathrm{po}]\varphi \wedge [\mathrm{pp}]\varphi \wedge [\mathrm{ppi}]\varphi, \qquad \Diamond_u \varphi := \neg\Box_u\neg\varphi.$$
(Since the five $\mathrm{RCC5}$ relations partition the Cartesian square of any structure's domain, $\mathfrak{M}, w \models \Box_u\varphi$ iff $\mathfrak{M}, v \models \varphi$ for all $v$ in $\mathfrak{M}$.)

**Propositional variables ($49 + m$ variables):**
- $a_{c,i}$ for $c \in \{1,2\}$, $i \in \{0,1,2\}$; write $a_c := \bigvee_{i=0}^2 a_{c,i}$.
- $z_1, z_2$, and $\mathrm{succ}_{c,i}$ for $c \in \{1,2\}$, $i \in \{0,1,2\}$; write $\mathrm{succ}_c := \bigvee_{i=0}^2 \mathrm{succ}_{c,i}$.
- $g$ (marks $x_u \in a_1$ with $t(u,0) = D_1$).
- $a_{3,i}$ ($i \in \{0,1,2\}$; write $a_3 := \bigvee_{i=0}^2 a_{3,i}$), $z_3$, and $\mathrm{succ}_{3,i}$ ($i \in \{0,1,2\}$) (witnessing infinitude of $g$).
- $d_{ij}$, $h_{ij}$, $v_{ij}$ for $(i,j) \in \{0,1,2\}^2$; write $d := \bigvee_{i,j} d_{ij}$.
- $D_1, \dots, D_m$.

Define $\chi$ as the conjunction of the following five groups of formulas:

1. **Disjoint atom sets ($\chi_{\mathrm{atoms}}$):**
   $$\bigwedge_{\alpha\neq\beta} \neg(\alpha \wedge \beta) \quad (\alpha,\beta \in \{a_{1,0},a_{1,1},a_{1,2},a_{2,0},a_{2,1},a_{2,2}\}),$$
   $$(a_1 \vee a_2) \to \big([\mathrm{pp}]\neg(a_1\vee a_2) \wedge [\mathrm{ppi}]\neg(a_1\vee a_2) \wedge [\mathrm{po}]\neg(a_1\vee a_2)\big).$$

2. **Exact $\mathbb{N}$-chains ($\chi_{\mathrm{nat}, c}$ for $c \in \{1,2\}$):**
   $$\Diamond_u z_c, \qquad z_c \to \big(a_{c,0} \wedge [\mathrm{dr}]\neg z_c \wedge [\mathrm{pp}]\neg\mathrm{succ}_{c,2}\big),$$
   $$\bigwedge_{i=0}^2 \Big(\mathrm{succ}_{c,i} \to \big(\langle\mathrm{ppi}\rangle a_{c,i} \wedge \langle\mathrm{ppi}\rangle a_{c,i\oplus 1} \wedge \neg\langle\mathrm{ppi}\rangle(\langle\mathrm{ppi}\rangle a_{c,i} \wedge \langle\mathrm{ppi}\rangle a_{c,i\oplus 1}) \wedge [\mathrm{po}]\neg\mathrm{succ}_{c,i}\big)\Big),$$
   $$\bigwedge_{i=0}^2 \big(a_{c,i} \to \langle\mathrm{pp}\rangle\mathrm{succ}_{c,i}\big), \qquad \bigwedge_{i=0}^2 \big((a_{c,i\oplus 1} \wedge \neg z_c) \to \langle\mathrm{pp}\rangle\mathrm{succ}_{c,i}\big),$$
   $$\big(\langle\mathrm{ppi}\rangle z_c \wedge [\mathrm{po}]\neg\mathrm{succ}_c \wedge [\mathrm{po}]\neg a_c\big) \to [\mathrm{dr}]\neg a_c.$$

3. **Infinitude of $g$ ($\chi_{\mathrm{inf}}$):**
   $$g \to a_1, \qquad \bigwedge_{i=0}^2 (a_{3,i} \to g), \qquad \bigwedge_{i\neq j} \neg(a_{3,i} \wedge a_{3,j}),$$
   $$\Diamond_u z_3, \qquad z_3 \to \big(a_{3,0} \wedge [\mathrm{pp}]\neg\mathrm{succ}_{3,2}\big),$$
   $$\bigwedge_{i=0}^2 \Big(\mathrm{succ}_{3,i} \to \big(\langle\mathrm{ppi}\rangle a_{3,i} \wedge \langle\mathrm{ppi}\rangle a_{3,i\oplus 1} \wedge \neg\langle\mathrm{ppi}\rangle(\langle\mathrm{ppi}\rangle a_{3,i} \wedge \langle\mathrm{ppi}\rangle a_{3,i\oplus 1}) \wedge [\mathrm{po}]\neg\mathrm{succ}_{3,i}\big)\Big),$$
   $$\bigwedge_{i=0}^2 \big(a_{3,i} \to \langle\mathrm{pp}\rangle\mathrm{succ}_{3,i}\big), \qquad \bigwedge_{i=0}^2 \big((a_{3,i\oplus 1} \wedge \neg z_3) \to \langle\mathrm{pp}\rangle\mathrm{succ}_{3,i}\big).$$

4. **Grid pairs and step triples ($\chi_{\mathrm{grid}}$):** For all $(i,j) \in \{0,1,2\}^2$:
   $$d_{ij} \leftrightarrow \big(\langle\mathrm{ppi}\rangle a_{1,i} \wedge \langle\mathrm{ppi}\rangle a_{2,j} \wedge \neg\langle\mathrm{ppi}\rangle(\langle\mathrm{ppi}\rangle a_{1,i} \wedge \langle\mathrm{ppi}\rangle a_{2,j})\big),$$
   $$h_{ij} \leftrightarrow \big(\langle\mathrm{ppi}\rangle\mathrm{succ}_{1,i} \wedge \langle\mathrm{ppi}\rangle a_{2,j} \wedge \neg\langle\mathrm{ppi}\rangle(\langle\mathrm{ppi}\rangle\mathrm{succ}_{1,i} \wedge \langle\mathrm{ppi}\rangle a_{2,j})\big),$$
   $$v_{ij} \leftrightarrow \big(\langle\mathrm{ppi}\rangle a_{1,i} \wedge \langle\mathrm{ppi}\rangle\mathrm{succ}_{2,j} \wedge \neg\langle\mathrm{ppi}\rangle(\langle\mathrm{ppi}\rangle a_{1,i} \wedge \langle\mathrm{ppi}\rangle\mathrm{succ}_{2,j})\big).$$

5. **Tiling and recurrence ($\chi_{\mathcal{D}}$):**
   $$d \to \bigvee_{p=1}^m \Big(D_p \wedge \bigwedge_{q\neq p} \neg D_q\Big),$$
   and for all $(i,j) \in \{0,1,2\}^2$ and $p \in \{1, \dots, m\}$:
   $$(d_{ij} \wedge D_p) \to \langle\mathrm{pp}\rangle\Big(h_{ij} \wedge \langle\mathrm{ppi}\rangle\Big(d_{i\oplus 1, j} \wedge \bigvee_{(D_p,D_q)\in H} D_q\Big)\Big),$$
   $$(d_{ij} \wedge D_p) \to \langle\mathrm{pp}\rangle\Big(v_{ij} \wedge \langle\mathrm{ppi}\rangle\Big(d_{i, j\oplus 1} \wedge \bigvee_{(D_p,D_q)\in V} D_q\Big)\Big),$$
   and for all $i \in \{0,1,2\}$:
   $$\big(d_{i,0} \wedge \langle\mathrm{ppi}\rangle z_2 \wedge \langle\mathrm{ppi}\rangle g\big) \to D_1.$$
   *(Empty disjunction denotes $\bot$; empty conjunction when $m=1$ denotes $\top$.)*

Set $\Psi_{\mathcal{D}} := \Box_u \chi$. Clearly $\mathcal{D} \mapsto \Psi_{\mathcal{D}}$ is computable in polynomial time (size $O(m^2 + |H| + |V|)$).

---

### 3. Helper Lemma on 2-Element Suprema and Functional Matchings

#### Lemma 1
Let $\mathfrak{T} \in \mathcal{TOP}$ and let $\mathfrak{M}$ be an $\mathcal{L}_{\mathrm{RCC5}}$-model over $\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}})$. Suppose $X, Y \subseteq \mathfrak{T}_{\mathrm{reg}}$ are disjoint subsets whose union $X \cup Y$ consists of pairwise $\mathrm{dr}$ regions.
1. A region $e \in \mathfrak{T}_{\mathrm{reg}}$ satisfies $\langle\mathrm{ppi}\rangle X \wedge \langle\mathrm{ppi}\rangle Y \wedge \neg\langle\mathrm{ppi}\rangle(\langle\mathrm{ppi}\rangle X \wedge \langle\mathrm{ppi}\rangle Y)$ iff $e = \mathrm{Sup}(\{x, y\})$ for some $x \in X, y \in Y$. Moreover, for any $x' \in X \cup Y$, $x' \subseteq e \iff x' \in \{x, y\}$, so $(x, y)$ is uniquely determined by $e$.
2. Suppose $E \subseteq \{\mathrm{Sup}(\{x, y\}) \mid x \in X, y \in Y\}$ satisfies $\forall e_1, e_2 \in E\;\neg(e_1 \mathrel{\mathrm{po}} e_2)$. Then the relation $\{(x, y) \in X \times Y \mid \mathrm{Sup}(\{x, y\}) \in E\}$ is a partial bijection between $X$ and $Y$ (each $x \in X$ and each $y \in Y$ lies in at most one $e \in E$).

*Proof.*
(1) ($\Rightarrow$) Pick $x \in X, y \in Y$ with $x \subsetneq e$ and $y \subsetneq e$. Set $u := \mathrm{Sup}(\{x, y\})$. By Lemma 0(1)–(2), $u \subseteq e$. Since $x \mathrel{\mathrm{dr}} y$, Lemma 0(6) gives $y \not\subseteq x$ and $x \not\subseteq y$, so $x \subsetneq u$ and $y \subsetneq u$. Thus $u$ satisfies $\langle\mathrm{ppi}\rangle X \wedge \langle\mathrm{ppi}\rangle Y$. If $u \subsetneq e$, then $e$ satisfies $\langle\mathrm{ppi}\rangle(\langle\mathrm{ppi}\rangle X \wedge \langle\mathrm{ppi}\rangle Y)$, contradiction. Hence $e = u = \mathrm{Sup}(\{x, y\})$.
($\Leftarrow$) Let $e = \mathrm{Sup}(\{x, y\})$ with $x \in X, y \in Y$. As above, $x \subsetneq e$ and $y \subsetneq e$. If $u \subsetneq e$ satisfied $\langle\mathrm{ppi}\rangle X \wedge \langle\mathrm{ppi}\rangle Y$, picking $x' \in X, y' \in Y$ with $x' \subsetneq u \subsetneq e$ and $y' \subsetneq u \subsetneq e$ gives $x', y' \in \{x, y\}$ by Lemma 0(6); since $X \cap Y = \varnothing$, $x' = x$ and $y' = y$, so $e = \mathrm{Sup}(\{x, y\}) \subseteq u$ by Lemma 0(2), contradicting $u \subsetneq e$. Uniqueness of $(x, y)$ follows from Lemma 0(6) and $X \cap Y = \varnothing$.
(2) If $e_1 = \mathrm{Sup}(\{x, y_1\})$ and $e_2 = \mathrm{Sup}(\{x, y_2\})$ lie in $E$ with $y_1 \neq y_2$, then $\mathbb{I}(e_1)\cap\mathbb{I}(e_2) \supseteq \mathbb{I}(x) \neq \varnothing$, while Lemma 0(6) gives $y_1 \not\subseteq e_2$ and $y_2 \not\subseteq e_1$, so $e_1 \not\subseteq e_2$ and $e_2 \not\subseteq e_1$. Hence $e_1 \mathrel{\mathrm{po}} e_2$, contradiction. The symmetric argument handles $e_1 = \mathrm{Sup}(\{x_1, y\})$ and $e_2 = \mathrm{Sup}(\{x_2, y\})$ with $x_1 \neq x_2$. $\square$

---

### 4. Soundness: Recurrent Tiling $\implies$ Satisfiability in $\mathfrak{R}^5(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$

Suppose $t : \mathbb{N}\times\mathbb{N} \to D$ is a recurrent compatible tiling of $\mathcal{D}$, so $G := \{u \in \mathbb{N} \mid t(u, 0) = D_1\}$ is infinite. Enumerate $G$ in strictly increasing order as $u_0 < u_1 < u_2 < \cdots$.

Fix any $n \ge 1$. For each $k \in \mathbb{N}$, define the closed hyper-rectangles in $\mathbb{R}^n$:
$$w_{1,k} := [2k, 2k+1] \times [0,1]^{n-1}, \qquad w_{2,k} := [-2k-2, -2k-1] \times [0,1]^{n-1}$$
(for $n = 1$, simply $[2k, 2k+1]$ and $[-2k-2, -2k-1]$). All $w_{c,k}$ are non-empty regular closed sets in $\mathbb{R}^n$ and are pairwise disjoint (hence pairwise $\mathrm{dr}$). Define the model $\mathfrak{M}$ over $\mathfrak{R}^5(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})$ by:
- $a_{c,i}^{\mathfrak{M}} := \{w_{c,k} \mid k \in \mathbb{N},\; k \bmod 3 = i\}$ ($c \in \{1,2\}$, $i \in \{0,1,2\}$);
- $z_c^{\mathfrak{M}} := \{w_{c,0}\}$ ($c \in \{1,2\}$);
- $\mathrm{succ}_{c,i}^{\mathfrak{M}} := \{w_{c,k} \cup w_{c,k+1} \mid k \in \mathbb{N},\; k \bmod 3 = i\}$ ($c \in \{1,2\}$, $i \in \{0,1,2\}$);
- $g^{\mathfrak{M}} := \{w_{1,k} \mid k \in G\}$;
- $a_{3,i}^{\mathfrak{M}} := \{w_{1, u_r} \mid r \in \mathbb{N},\; r \bmod 3 = i\}$, $z_3^{\mathfrak{M}} := \{w_{1, u_0}\}$, $\mathrm{succ}_{3,i}^{\mathfrak{M}} := \{w_{1, u_r} \cup w_{1, u_{r+1}} \mid r \in \mathbb{N},\; r \bmod 3 = i\}$;
- $d_{ij}^{\mathfrak{M}} := \{w_{1,k} \cup w_{2,\ell} \mid k \bmod 3 = i,\; \ell \bmod 3 = j\}$;
- $h_{ij}^{\mathfrak{M}} := \{w_{1,k} \cup w_{1,k+1} \cup w_{2,\ell} \mid k \bmod 3 = i,\; \ell \bmod 3 = j\}$;
- $v_{ij}^{\mathfrak{M}} := \{w_{1,k} \cup w_{2,\ell} \cup w_{2,\ell+1} \mid k \bmod 3 = i,\; \ell \bmod 3 = j\}$;
- $D_p^{\mathfrak{M}} := \{w_{1,k} \cup w_{2,\ell} \mid t(k, \ell) = D_p\}$ ($1 \le p \le m$).

We verify $\chi$ holds at every region $r \in \mathbb{R}^n_{\mathrm{reg}}$:
- **$\chi_{\mathrm{atoms}}$:** Clear because the $w_{c,k}$ are pairwise disjoint and $a_{c,i}^{\mathfrak{M}}$ partition them.
- **$\chi_{\mathrm{nat}, c}$:** $z_c^{\mathfrak{M}} = \{w_{c,0}\} \subseteq a_{c,0}^{\mathfrak{M}}$ is a singleton (so $z_c \to [\mathrm{dr}]\neg z_c$) and $w_{c,0}$ lies in no member of $\mathrm{succ}_{c,2}^{\mathfrak{M}}$. By Lemma 1(1) (and since $\mathrm{Sup}(\{w_{c,k}, w_{c,k+1}\}) = w_{c,k} \cup w_{c,k+1}$), every $e \in \mathrm{succ}_{c,i}^{\mathfrak{M}}$ satisfies the 2-element supremum condition; distinct members of $\mathrm{succ}_{c,i}^{\mathfrak{M}}$ have disjoint indices $\{k, k+1\} \cap \{k', k'+1\} = \varnothing$ (since $k \equiv k' \pmod 3$ and $k \neq k'$ implies $|k - k'| \ge 3$), so they are pairwise $\mathrm{dr}$ (hence $[\mathrm{po}]\neg\mathrm{succ}_{c,i}$ holds!). Every $w_{c,k}$ ($k \bmod 3 = i$) is strictly contained in $w_{c,k} \cup w_{c,k+1} \in \mathrm{succ}_{c,i}^{\mathfrak{M}}$, and every $w_{c,k}$ with $k \ge 1$ ($k \bmod 3 = i\oplus 1$) is strictly contained in $w_{c,k-1} \cup w_{c,k} \in \mathrm{succ}_{c,i}^{\mathfrak{M}}$.
  For the connectedness axiom, let $r \in \mathbb{R}^n_{\mathrm{reg}}$ satisfy $\langle\mathrm{ppi}\rangle z_c \wedge [\mathrm{po}]\neg\mathrm{succ}_c \wedge [\mathrm{po}]\neg a_c$. We prove by induction on $k \in \mathbb{N}$ that $w_{c,k} \subseteq r$. Base $k = 0$: $w_{c,0} \subsetneq r$. Step $k \to k+1$: assume $w_{c,k} \subseteq r$, and set $e_k := w_{c,k} \cup w_{c,k+1} \in \mathrm{succ}_c^{\mathfrak{M}}$. Since $w_{c,k} \subseteq r \cap e_k$, $\mathbb{I}(r)\cap\mathbb{I}(e_k) \supseteq \mathbb{I}(w_{c,k}) \neq \varnothing$, so $r$ is not $\mathrm{dr}$ from $e_k$. By $[\mathrm{po}]\neg\mathrm{succ}_c$, $r$ is not $\mathrm{po}$ with $e_k$. Nor can $r \subsetneq e_k$: if $k \ge 1$, then $w_{c,0}$ is disjoint from $e_k$, contradicting $w_{c,0} \subseteq r \subsetneq e_k$; if $k = 0$, then $w_{c,0} \subsetneq r \subsetneq w_{c,0} \cup w_{c,1}$ implies $r \mathrel{\mathrm{po}} w_{c,1}$ by Lemma 0(5), contradicting $[\mathrm{po}]\neg a_c$. Thus $e_k \subseteq r$, hence $w_{c,k+1} \subseteq r$. Therefore every $w_{c,k} \in a_c^{\mathfrak{M}}$ satisfies $w_{c,k} \subseteq r$ (so not $r \mathrel{\mathrm{dr}} w_{c,k}$), proving $r \models [\mathrm{dr}]\neg a_c$.
- **$\chi_{\mathrm{inf}}$:** Identical check along the strictly increasing sequence $u_0 < u_1 < u_2 < \cdots$, noting $a_3^{\mathfrak{M}} = g^{\mathfrak{M}} \subseteq a_1^{\mathfrak{M}}$ and distinct elements of $\mathrm{succ}_{3,i}^{\mathfrak{M}}$ are pairwise disjoint (hence $\mathrm{dr}$).
- **$\chi_{\mathrm{grid}}$:** For $d_{ij}$, apply Lemma 1(1) to $X = a_{1,i}^{\mathfrak{M}}$, $Y = a_{2,j}^{\mathfrak{M}}$. For $h_{ij}$, let $r \in \mathbb{R}^n_{\mathrm{reg}}$:
  - If $r = w_{1,k} \cup w_{1,k+1} \cup w_{2,\ell} \in h_{ij}^{\mathfrak{M}}$, then $e_k := w_{1,k}\cup w_{1,k+1} \in \mathrm{succ}_{1,i}^{\mathfrak{M}}$ and $w_{2,\ell} \in a_{2,j}^{\mathfrak{M}}$ satisfy $e_k \subsetneq r$ and $w_{2,\ell} \subsetneq r$. Any $s \subsetneq r$ containing some $e' = w_{1,k'}\cup w_{1,k'+1} \in \mathrm{succ}_{1,i}^{\mathfrak{M}}$ and $w_{2,\ell'} \in a_{2,j}^{\mathfrak{M}}$ must satisfy $\{w_{1,k'}, w_{1,k'+1}, w_{2,\ell'}\} \subseteq \{w_{1,k}, w_{1,k+1}, w_{2,\ell}\}$ by Lemma 0(6), forcing $k' = k$ and $\ell' = \ell$ (since $a_{1,i}^{\mathfrak{M}}, a_{1,i\oplus 1}^{\mathfrak{M}}, a_{2,j}^{\mathfrak{M}}$ are disjoint), hence $r \subseteq s$, contradiction.
  - Conversely, if $r \models \langle\mathrm{ppi}\rangle\mathrm{succ}_{1,i} \wedge \langle\mathrm{ppi}\rangle a_{2,j} \wedge \neg\langle\mathrm{ppi}\rangle(\langle\mathrm{ppi}\rangle\mathrm{succ}_{1,i} \wedge \langle\mathrm{ppi}\rangle a_{2,j})$, pick $e_k \in \mathrm{succ}_{1,i}^{\mathfrak{M}}$ and $w_{2,\ell} \in a_{2,j}^{\mathfrak{M}}$ strictly contained in $r$; then $s := e_k \cup w_{2,\ell} \subseteq r$ satisfies $\langle\mathrm{ppi}\rangle\mathrm{succ}_{1,i} \wedge \langle\mathrm{ppi}\rangle a_{2,j}$, forcing $r = s \in h_{ij}^{\mathfrak{M}}$.
  The check for $v_{ij}$ is completely symmetric.
- **$\chi_{\mathcal{D}}$:** Each $w_{1,k} \cup w_{2,\ell} \in d_{ij}^{\mathfrak{M}}$ lies in $D_p^{\mathfrak{M}}$ for the unique $D_p = t(k, \ell)$. Since $(D_p, t(k+1,\ell)) \in H$ and $(D_p, t(k,\ell+1)) \in V$, the matching formulas are witnessed by $w_{1,k}\cup w_{1,k+1}\cup w_{2,\ell} \in h_{ij}^{\mathfrak{M}}$ with $w_{1,k+1}\cup w_{2,\ell} \in d_{i\oplus 1, j}^{\mathfrak{M}}$ and $w_{1,k}\cup w_{2,\ell}\cup w_{2,\ell+1} \in v_{ij}^{\mathfrak{M}}$ with $w_{1,k}\cup w_{2,\ell+1} \in d_{i, j\oplus 1}^{\mathfrak{M}}$. Finally, if $w_{1,k}\cup w_{2,\ell} \in d_{i,0}^{\mathfrak{M}}$ satisfies $\langle\mathrm{ppi}\rangle z_2 \wedge \langle\mathrm{ppi}\rangle g$, then by Lemma 0(6), $\ell = 0$ and $k \in G$, so $t(k, 0) = D_1$, hence $w_{1,k}\cup w_{2,0} \in D_1^{\mathfrak{M}}$.

Thus $\mathfrak{M}, r \models \Psi_{\mathcal{D}}$ for every $r \in \mathbb{R}^n_{\mathrm{reg}}$, so $\Psi_{\mathcal{D}}$ is satisfiable in $\mathcal{S}$. $\square$

---

### 5. Completeness: Satisfiability in $\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}})$ $\implies$ Recurrent Tiling

Let $\mathfrak{T} \in \mathcal{TOP}$ and let $\mathfrak{M}$ be a model over $\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}})$ satisfying $\Psi_{\mathcal{D}} = \Box_u\chi$ globally.

Write $W_{c,i} := a_{c,i}^{\mathfrak{M}}$ and $W_c := \bigcup_{i=0}^2 W_{c,i}$ ($c \in \{1,2\}$). By $\chi_{\mathrm{atoms}}$, the six sets $W_{c,i}$ are pairwise disjoint, and $W_1 \cup W_2$ consists of pairwise $\mathrm{dr}$ regions in $\mathfrak{T}_{\mathrm{reg}}$.

#### Claim 1 (Exact $\mathbb{N}$-isomorphism of $W_1$ and $W_2$)
For each $c \in \{1, 2\}$, there is a bijection $k \mapsto w_{c,k}$ from $\mathbb{N}$ onto $W_c$ such that $w_{c,k} \in W_{c, k\bmod 3}$ for all $k \in \mathbb{N}$, $z_c^{\mathfrak{M}} = \{w_{c,0}\}$, and
$$\mathrm{succ}_{c,i}^{\mathfrak{M}} = \{\mathrm{Sup}(\{w_{c,k}, w_{c,k+1}\}) \mid k \in \mathbb{N},\; k \bmod 3 = i\} \qquad (i \in \{0,1,2\}).$$

*Proof.* Fix $c \in \{1, 2\}$. Since $\Diamond_u z_c$ holds, $z_c^{\mathfrak{M}} \neq \varnothing$. Because $z_c^{\mathfrak{M}} \subseteq W_{c,0} \subseteq W_c$, any two distinct elements of $z_c^{\mathfrak{M}}$ are $\mathrm{dr}$, which is forbidden by $z_c \to [\mathrm{dr}]\neg z_c$. Hence $z_c^{\mathfrak{M}} = \{w_{c,0}\}$ for a unique $w_{c,0} \in W_{c,0}$.

For each $i \in \{0,1,2\}$, applying Lemma 1(1)–(2) to $X = W_{c,i}$, $Y = W_{c,i\oplus 1}$, and $E = \mathrm{succ}_{c,i}^{\mathfrak{M}}$ shows that every $e \in \mathrm{succ}_{c,i}^{\mathfrak{M}}$ is uniquely of the form $\mathrm{Sup}(\{x, y\})$ with $(x, y) \in W_{c,i} \times W_{c,i\oplus 1}$, and defines a partial bijection $S_{c,i}$ from $W_{c,i}$ to $W_{c,i\oplus 1}$. By $a_{c,i} \to \langle\mathrm{pp}\rangle\mathrm{succ}_{c,i}$, $S_{c,i}$ is total on $W_{c,i}$ (since if $x \in W_{c,i}$ has $x \subsetneq e \in \mathrm{succ}_{c,i}^{\mathfrak{M}}$, then Lemma 0(6) forces $x$ to be the unique $W_{c,i}$-member of $e$). By $(a_{c,i\oplus 1} \wedge \neg z_c) \to \langle\mathrm{pp}\rangle\mathrm{succ}_{c,i}$, every $y \in W_{c,i\oplus 1} \setminus \{w_{c,0}\}$ lies in the range of $S_{c,i}$ (by Lemma 0(6) again). By $z_c \to [\mathrm{pp}]\neg\mathrm{succ}_{c,2}$, $w_{c,0}$ does not lie in the range of $S_{c,2}$.

Because $W_{c,0}, W_{c,1}, W_{c,2}$ are pairwise disjoint, taking $S_c := S_{c,0} \cup S_{c,1} \cup S_{c,2}$ yields a **bijection** $S_c : W_c \to W_c \setminus \{w_{c,0}\}$ mapping $W_{c,i}$ onto $W_{c,i\oplus 1}$ (minus $\{w_{c,0}\}$ when $i = 2$).

Define $w_{c,k} := S_c^k(w_{c,0})$ for all $k \in \mathbb{N}$, and let $I_c := \{w_{c,k} : k \in \mathbb{N}\} \subseteq W_c$. Clearly $w_{c,k} \in W_{c, k\bmod 3}$. The elements $w_{c,k}$ are pairwise distinct: if $S_c^k(w_{c,0}) = S_c^\ell(w_{c,0})$ with $k < \ell$, applying injectivity of $S_c$ exactly $k$ times gives $w_{c,0} = S_c^{\ell-k}(w_{c,0}) \in \mathrm{ran}(S_c)$, a contradiction.

It remains to show $W_c = I_c$. Suppose for contradiction that $W_c \setminus I_c \neq \varnothing$, and pick $y \in W_c \setminus I_c$. Let $t := \mathrm{Sup}(I_c) \in \mathfrak{T}_{\mathrm{reg}}$ (Lemma 0(1)). We verify all three antecedents of the connectedness axiom at $t$:
- *$\langle\mathrm{ppi}\rangle z_c$:* Both $w_{c,0}$ and $w_{c,1}$ belong to $I_c$, so $w_{c,0}, w_{c,1} \subseteq t$. Since $w_{c,1} \not\subseteq w_{c,0}$ (Lemma 0(6)), we have $w_{c,0} \subsetneq t$, so $t \models \langle\mathrm{ppi}\rangle z_c$.
- *$[\mathrm{po}]\neg a_c$:* For every $x \in W_c$, Lemma 0(6) gives either $x \subseteq t$ (if $x \in I_c$) or $x \mathrel{\mathrm{dr}} t$ (if $x \notin I_c$). In neither case is $t \mathrel{\mathrm{po}} x$.
- *$[\mathrm{po}]\neg\mathrm{succ}_c$:* Take any $e = \mathrm{Sup}(\{x, S_c(x)\}) \in \mathrm{succ}_c^{\mathfrak{M}}$ ($x \in W_c$). Notice that $x \in I_c \iff S_c(x) \in I_c$: if $x = w_{c,k}$, then $S_c(x) = w_{c,k+1} \in I_c$; conversely, if $S_c(x) = w_{c,k}$, then $k \ge 1$ (since $w_{c,0} \notin \mathrm{ran}(S_c)$), so $S_c(x) = S_c(w_{c,k-1})$, and injectivity gives $x = w_{c,k-1} \in I_c$. If both $x, S_c(x) \in I_c$, then $e \subseteq t$ by Lemma 0(2). If both $x, S_c(x) \notin I_c$, then $t \mathrel{\mathrm{dr}} x$ and $t \mathrel{\mathrm{dr}} S_c(x)$ by Lemma 0(6), so $t \mathrel{\mathrm{dr}} e$ by Lemma 0(3). In neither case is $t \mathrel{\mathrm{po}} e$.

By the connectedness axiom, $t \models [\mathrm{dr}]\neg a_c$. Yet $y \in W_c \setminus I_c$ satisfies $t \mathrel{\mathrm{dr}} y$ (by Lemma 0(6) and symmetry of $\mathrm{dr}$) and $y \models a_c$, so $t \models \langle\mathrm{dr}\rangle a_c$, a contradiction.

Hence $W_c = I_c$, and the description of $\mathrm{succ}_{c,i}^{\mathfrak{M}}$ follows immediately from the definition of $S_c$. $\square$

#### Claim 2 ($g^{\mathfrak{M}}$ is infinite)
By $\chi_{\mathrm{inf}}$, the three sets $a_{3,0}^{\mathfrak{M}}, a_{3,1}^{\mathfrak{M}}, a_{3,2}^{\mathfrak{M}}$ are pairwise disjoint subsets of $g^{\mathfrak{M}} \subseteq W_1$, so their union consists of pairwise $\mathrm{dr}$ regions in $\mathfrak{T}_{\mathrm{reg}}$. By Lemma 1(1)–(2) and the totality/surjectivity/no-predecessor axioms of $\chi_{\mathrm{inf}}$, the union $S_3$ of the three relations induced by $\mathrm{succ}_{3,i}^{\mathfrak{M}}$ is a bijection from $A_3 := \bigcup_{i=0}^2 a_{3,i}^{\mathfrak{M}}$ onto $A_3 \setminus z_3^{\mathfrak{M}}$. Since $\Diamond_u z_3$ holds, pick any $u_0 \in z_3^{\mathfrak{M}} \subseteq A_3$. By the same injectivity argument as in Claim 1, the elements $S_3^r(u_0)$ ($r \in \mathbb{N}$) are pairwise distinct members of $A_3 \subseteq g^{\mathfrak{M}}$. Hence $g^{\mathfrak{M}}$ is infinite. $\square$

#### Claim 3 (Extraction of a recurrent compatible $\mathbb{N}\times\mathbb{N}$ tiling)
For all $(u, v) \in \mathbb{N}\times\mathbb{N}$, define
$$r_{u,v} := \mathrm{Sup}(\{w_{1,u}, w_{2,v}\}), \qquad \eta_{u,v} := \mathrm{Sup}(\{w_{1,u}, w_{1,u+1}, w_{2,v}\}), \qquad \nu_{u,v} := \mathrm{Sup}(\{w_{1,u}, w_{2,v}, w_{2,v+1}\}).$$
By Lemma 1(1) and Claim 1, for every $(i,j) \in \{0,1,2\}^2$,
$$d_{ij}^{\mathfrak{M}} = \{r_{u,v} \mid u\bmod 3 = i,\; v\bmod 3 = j\},$$
and by the same argument as in Section 4 (using Lemma 0(2), (6) and the disjointness of $W_{1,i}, W_{1,i\oplus 1}, W_{2,j}$, resp. $W_{1,i}, W_{2,j}, W_{2,j\oplus 1}$),
$$h_{ij}^{\mathfrak{M}} = \{\eta_{u,v} \mid u\bmod 3 = i,\; v\bmod 3 = j\}, \qquad v_{ij}^{\mathfrak{M}} = \{\nu_{u,v} \mid u\bmod 3 = i,\; v\bmod 3 = j\}.$$
By Lemma 0(6), for any $(u, v) \in \mathbb{N}\times\mathbb{N}$ with $(i,j) = (u\bmod 3, v\bmod 3)$, we have $\{x \in W_1 \cup W_2 \mid x \subseteq r_{u,v}\} = \{w_{1,u}, w_{2,v}\}$, $\{x \in W_1 \cup W_2 \mid x \subseteq \eta_{u',v'}\} = \{w_{1,u'}, w_{1,u'+1}, w_{2,v'}\}$, and $\{x \in W_1 \cup W_2 \mid x \subseteq \nu_{u',v'}\} = \{w_{1,u'}, w_{2,v'}, w_{2,v'+1}\}$. Therefore:
- If $r_{u,v} \subsetneq \eta_{u',v'}$ with $(u'\bmod 3, v'\bmod 3) = (i,j)$, then $w_{1,u} \in \{w_{1,u'}, w_{1,u'+1}\}$ forces $u' = u$ (since $w_{1,u}\in W_{1,i}$ and $w_{1,u'+1}\in W_{1,i\oplus 1}$) and $w_{2,v} = w_{2,v'}$ forces $v' = v$. Thus $\eta_{u,v}$ is the unique element of $h_{ij}^{\mathfrak{M}}$ strictly containing $r_{u,v}$.
- If $r_{u'',v''} \subsetneq \eta_{u,v}$ with $(u''\bmod 3, v''\bmod 3) = (i\oplus 1, j)$, then similarly $u'' = u+1$ and $v'' = v$. Thus $r_{u+1,v}$ is the unique element of $d_{i\oplus 1,j}^{\mathfrak{M}}$ strictly contained in $\eta_{u,v}$.
- Symmetrically, $\nu_{u,v}$ is the unique element of $v_{ij}^{\mathfrak{M}}$ strictly containing $r_{u,v}$, and $r_{u,v+1}$ is the unique element of $d_{i, j\oplus 1}^{\mathfrak{M}}$ strictly contained in $\nu_{u,v}$.

By the first axiom of $\chi_{\mathcal{D}}$, each $r_{u,v} \in d^{\mathfrak{M}}$ belongs to $D_p^{\mathfrak{M}}$ for a unique $p \in \{1,\dots,m\}$; define $t(u, v) := D_p$. For any $(u, v) \in \mathbb{N}\times\mathbb{N}$, letting $(i,j) = (u\bmod 3, v\bmod 3)$ and $D_p = t(u, v)$, the matching axioms of $\chi_{\mathcal{D}}$ at $r_{u,v}$ force $r_{u+1,v} \in \bigcup_{(D_p,D_q)\in H} D_q^{\mathfrak{M}}$ and $r_{u,v+1} \in \bigcup_{(D_p,D_q)\in V} D_q^{\mathfrak{M}}$, hence $(t(u,v), t(u+1,v)) \in H$ and $(t(u,v), t(u,v+1)) \in V$. (In particular, if the matching set is empty, the disjunction is $\bot$, contradiction.)

Finally, for every $u \in \mathbb{N}$ such that $w_{1,u} \in g^{\mathfrak{M}}$, let $i := u\bmod 3$. Then $r_{u,0} \in d_{i,0}^{\mathfrak{M}}$ strictly contains $w_{2,0} \in z_2^{\mathfrak{M}}$ and $w_{1,u} \in g^{\mathfrak{M}}$, so $r_{u,0}$ satisfies $d_{i,0} \wedge \langle\mathrm{ppi}\rangle z_2 \wedge \langle\mathrm{ppi}\rangle g$. The last axiom of $\chi_{\mathcal{D}}$ yields $r_{u,0} \in D_1^{\mathfrak{M}}$, i.e., $t(u, 0) = D_1$. By Claim 2, $g^{\mathfrak{M}}$ is infinite, so $\{u \in \mathbb{N} \mid t(u, 0) = D_1\}$ is infinite.

Thus $t$ is a recurrent compatible $\mathbb{N}\times\mathbb{N}$ tiling of $\mathcal{D}$. $\square$

---

### 6. Conclusion

Combining Sections 4 and 5, for every class $\mathcal{S}$ with $\{\mathfrak{R}^5(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{reg}})\} \subseteq \mathcal{S} \subseteq \{\mathfrak{R}^5(\mathfrak{T}, \mathfrak{T}_{\mathrm{reg}}) \mid \mathfrak{T} \in \mathcal{TOP}\}$, the map $\mathcal{D} \mapsto \neg\Psi_{\mathcal{D}}$ is a computable many-one reduction from the $\Pi^1_1$-complete complement of the recurrent $\mathbb{N}\times\mathbb{N}$ domino problem to $L_{\mathrm{RCC5}}(\mathcal{S})$. Hence $L_{\mathrm{RCC5}}(\mathcal{S})$ is $\Pi^1_1$-hard, and therefore not recursively enumerable (nor arithmetical). $\square$

---

## References

- C. Lutz and F. Wolter, *"Modal Logics of Topological Relations"*, *Logical Methods in Computer Science* 2(2), Paper 5 (2006), `doi:10.2168/lmcs-2(2:5)2006`, `arXiv:cs/0605064v2`.
- D. Harel, *"Recurring dominoes: making the highly undecidable highly understandable"*, *Ann. Discrete Math.* 24 (1985), 51–71.
