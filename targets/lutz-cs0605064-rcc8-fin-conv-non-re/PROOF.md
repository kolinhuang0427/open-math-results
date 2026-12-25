# Non-Recursive Enumerability ($\Pi_1^0$-Completeness) of $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$

**Target:** Open problem of Carsten Lutz and Frank Wolter, *"Modal Logics of Topological Relations"*, `arXiv:cs/0605064v2` [cs.LO] (*Logical Methods in Computer Science* **2**(2:5):1–41, 2006; `doi:10.2168/lmcs-2(2:5)2006`), Section 7 (`lmcs.tex:2721–2723`):

> *"We leave it as an open problem whether the logics $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^{n},\mathbb{R}^{n}_{\mathrm{conv}})$, $n\geq 2$, are recursively enumerable."*

(Note: this problem is distinct from the paper's `RCC5` open problem at `lmcs.tex:300–303, 3240–3242, 3297–3301`.)

---

## Main Theorem

**Theorem.** *For every integer $n \ge 1$ (in particular, for every $n \ge 2$), the modal logic $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ of all finite substructures of $\mathfrak{R}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is **$\Pi_1^0$-complete** (co-recursively enumerable and undecidable). In particular, $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is **not recursively enumerable**.*

---

## Definitions (matching `lmcs.tex:445–505, 695–730`)

For $n \ge 1$, equip $\mathbb{R}^n$ with the standard Euclidean topology (interior $\mathbb{I}$, closure $\mathbb{C}$). Let $\mathbb{R}^n_{\mathrm{conv}}$ be the set of all non-empty **convex regular closed** subsets of $\mathbb{R}^n$ (i.e., $R \subseteq \mathbb{R}^n$ non-empty, convex, and satisfying $\mathbb{C}\mathbb{I}(R) = R$). For $s, t \in \mathbb{R}^n_{\mathrm{conv}}$, the eight RCC8 relations are:
- $(s, t) \in \mathtt{eq}^{\mathbb{R}^n} \iff s = t$;
- $(s, t) \in \mathtt{dc}^{\mathbb{R}^n} \iff s \cap t = \emptyset$;
- $(s, t) \in \mathtt{ec}^{\mathbb{R}^n} \iff \mathbb{I}(s) \cap \mathbb{I}(t) = \emptyset \land s \cap t \ne \emptyset$;
- $(s, t) \in \mathtt{po}^{\mathbb{R}^n} \iff \mathbb{I}(s) \cap \mathbb{I}(t) \ne \emptyset \land s \not\subseteq t \land t \not\subseteq s$;
- $(s, t) \in \mathtt{tpp}^{\mathbb{R}^n} \iff s \subseteq t \land s \not\subseteq \mathbb{I}(t) \land s \ne t$;
- $(s, t) \in \mathtt{ntpp}^{\mathbb{R}^n} \iff s \subseteq \mathbb{I}(t) \land s \ne t$;
- $(s, t) \in \mathtt{tppi}^{\mathbb{R}^n} \iff (t, s) \in \mathtt{tpp}^{\mathbb{R}^n}$;
- $(s, t) \in \mathtt{ntppi}^{\mathbb{R}^n} \iff (t, s) \in \mathtt{ntpp}^{\mathbb{R}^n}$.

These eight relations are mutually disjoint and jointly exhaustive on $\mathbb{R}^n_{\mathrm{conv}} \times \mathbb{R}^n_{\mathrm{conv}}$. A formula $\varphi \in \mathcal{L}_{\mathrm{RCC8}}$ belongs to $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ iff $\mathfrak{M}, s \models \varphi$ for every region model $\mathfrak{M} = (\mathfrak{R}(\mathbb{R}^n, \mathcal{U}), V)$ with $\mathcal{U} \subseteq \mathbb{R}^n_{\mathrm{conv}}$ finite and non-empty and every $s \in \mathcal{U}$. Equivalently, $\varphi \notin L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ iff $\neg \varphi$ is satisfiable in some finite substructure $\mathfrak{R}(\mathbb{R}^n, \mathcal{U})$ of $\mathfrak{R}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$.

*(Note: $\mathbb{R}^n_{\mathrm{conv}}$ contains unbounded sets such as halfspaces and $\mathbb{R}^n$ itself, as well as non-polyhedral sets such as closed balls and $\{ (x, y) \in \mathbb{R}^2 : x > 0,\, xy \ge 1 \}$. Lemma 1 handles all of them uniformly without any boundedness or polyhedrality assumption.)*

---

## Step 1: Elementary Convexity Facts

**Fact 1 (Regular closedness of full-dimensional closed convex sets).** *If $C \subseteq \mathbb{R}^n$ is closed, convex, and $\mathbb{I}(C) \ne \emptyset$, then $\mathbb{C}\mathbb{I}(C) = C$ (hence $C \in \mathbb{R}^n_{\mathrm{conv}}$).*

*Proof.* Since $C$ is closed, $\mathbb{C}\mathbb{I}(C) \subseteq \mathbb{C}(C) = C$. Conversely, fix $a \in \mathbb{I}(C)$ and $\varepsilon > 0$ with the open Euclidean ball $B(a, \varepsilon) \subseteq C$. For any $x \in C$ and any $t \in (0, 1)$, convexity gives $B((1 - t)x + ta,\, t\varepsilon) = (1 - t)x + t\,B(a, \varepsilon) \subseteq C$, so $(1 - t)x + ta \in \mathbb{I}(C)$. Letting $t \to 0^+$ yields $x \in \mathbb{C}\mathbb{I}(C)$. $\square$

**Fact 2 (Convexity of interiors).** *If $C \subseteq \mathbb{R}^n$ is convex, then $\mathbb{I}(C)$ is convex.*

*Proof.* If $x, y \in \mathbb{I}(C)$, pick $\varepsilon > 0$ with $B(x, \varepsilon) \subseteq C$ and $B(y, \varepsilon) \subseteq C$. For any $t \in [0, 1]$, convexity gives $B((1 - t)x + ty,\, \varepsilon) = (1 - t)B(x, \varepsilon) + t\,B(y, \varepsilon) \subseteq C$, so $(1 - t)x + ty \in \mathbb{I}(C)$. $\square$

**Fact 3 (Enclosing cross-polytope).** *If $U \subseteq \mathbb{R}^n$ is open and $v \in U$, then there exists a finite set $\Delta(v, U) \subseteq U$ of size $2n$ such that $v \in \mathbb{I}(\mathrm{conv}(\Delta(v, U)))$.*

*Proof.* Choose $\varepsilon > 0$ so that the closed $\ell_1$-ball $L_\varepsilon(v) := \{y \in \mathbb{R}^n : \sum_{d=1}^n |y_d - v_d| \le \varepsilon\}$ lies inside $U$ (possible since $U$ contains an open Euclidean ball $B(v, r)$, and $\|y - v\|_2 \le \|y - v\|_1$, so take $\varepsilon = r/2$). Set
$$\Delta(v, U) := \{v + \varepsilon e_d,\; v - \varepsilon e_d : d = 1, \dots, n\},$$
where $e_1, \dots, e_n$ is the standard basis of $\mathbb{R}^n$. Every $y \in L_\varepsilon(v)$ satisfies
$$y = \sum_{d=1}^n \frac{|y_d - v_d|}{\varepsilon}\big(v + \varepsilon\,\mathrm{sgn}(y_d - v_d)\,e_d\big) + \frac{\varepsilon - \|y - v\|_1}{2\varepsilon}(v + \varepsilon e_1) + \frac{\varepsilon - \|y - v\|_1}{2\varepsilon}(v - \varepsilon e_1),$$
a convex combination of elements of $\Delta(v, U)$ (all coefficients are $\ge 0$ and sum to $1$). Conversely, every point of $\Delta(v, U)$ lies in the convex set $L_\varepsilon(v)$, so $\mathrm{conv}(\Delta(v, U)) = L_\varepsilon(v) \subseteq U$. Its interior contains the open $\ell_1$-ball $\{y : \|y - v\|_1 < \varepsilon\}$, which contains $v$. $\square$

**Fact 4 (Interior witnesses).** *For any $R, R' \in \mathbb{R}^n_{\mathrm{conv}}$:*
1. *$\mathbb{I}(R) \ne \emptyset$ (otherwise $R = \mathbb{C}\mathbb{I}(R) = \emptyset$).*
2. *If $R \not\subseteq R'$, then $\mathbb{I}(R) \setminus R' \ne \emptyset$ (if $\mathbb{I}(R) \subseteq R'$, then $R = \mathbb{C}\mathbb{I}(R) \subseteq \mathbb{C}(R') = R'$, contradiction).*

---

## Step 2: Compact Convex Polytope Realization Lemma

*(Prior work context: related convex-polytope realizability and $\exists\mathbb{R}$/real-closed-field decidability results for finite RCC8 constraint networks appear in Davis, Gotts, and Cohn, *Constraints* **4**(3):241–280 (1999), Schaefer (2009), and Schockaert and Li, *Artificial Intelligence* **218**:74–105 (2015). Here we give a self-contained proof valid in every dimension $n \ge 1$ and for arbitrary unbounded/non-polyhedral regions in $\mathbb{R}^n_{\mathrm{conv}}$, and combine it with the undecidability result of Lutz–Wolter (2006) to settle `lmcs.tex:2721–2723`.)*

**Lemma 1.** *Let $n \ge 1$ and let $\mathcal{U} = \{R_1, \dots, R_m\} \subseteq \mathbb{R}^n_{\mathrm{conv}}$ be a finite set of pairwise distinct non-empty convex regular closed subsets of $\mathbb{R}^n$. Then there exist finite non-empty subsets $S_1, \dots, S_m \subseteq \mathbb{R}^n$ such that the compact convex polytopes $P_i := \mathrm{conv}(S_i)$ satisfy:*
1. *$P_i \subseteq R_i$ and $\mathbb{I}(P_i) \ne \emptyset$ (hence $P_i \in \mathbb{R}^n_{\mathrm{conv}}$) for every $i \in \{1, \dots, m\}$;*
2. *for all $i, j \in \{1, \dots, m\}$ and every RCC8 relation $\mathtt{r}$, $(P_i, P_j) \in \mathtt{r}^{\mathbb{R}^n} \iff (R_i, R_j) \in \mathtt{r}^{\mathbb{R}^n}$;*
3. *$P_1, \dots, P_m$ are pairwise distinct, and $R_i \mapsto P_i$ is an isomorphism from $\mathfrak{R}(\mathbb{R}^n, \mathcal{U})$ onto $\mathfrak{R}(\mathbb{R}^n, \{P_1, \dots, P_m\})$.*

*Proof.* Note that the directed graph $G$ on $\{1, \dots, m\}$ with edge $i \to j$ whenever $(R_i, R_j) \in \mathtt{tpp}^{\mathbb{R}^n} \cup \mathtt{ntpp}^{\mathbb{R}^n}$ is acyclic (since every edge implies the strict set inclusion $R_i \subsetneq R_j$). Hence there is a topological ordering $i_1, \dots, i_m$ of $\{1, \dots, m\}$ such that $i_a \to i_b$ implies $a < b$.

**Phase 1 (Seed witnesses).** Initialize $S_i^0 := \emptyset$ for each $i \in \{1, \dots, m\}$, and add points as follows (using Facts 3 and 4):
- For every $i \in \{1, \dots, m\}$: pick $a_i \in \mathbb{I}(R_i)$ and add $\Delta(a_i, \mathbb{I}(R_i))$ to $S_i^0$.
- For every unordered pair $\{i, j\}$ with $(R_i, R_j) \in \mathtt{ec}^{\mathbb{R}^n}$: pick $p_{ij} \in R_i \cap R_j$ and add $p_{ij}$ to both $S_i^0$ and $S_j^0$.
- For every unordered pair $\{i, j\}$ with $(R_i, R_j) \in \mathtt{po}^{\mathbb{R}^n}$: pick $u_{ij} \in \mathbb{I}(R_i) \cap \mathbb{I}(R_j)$, $q_{ij} \in \mathbb{I}(R_i) \setminus R_j$, and $q_{ji} \in \mathbb{I}(R_j) \setminus R_i$. Add $\Delta(u_{ij}, \mathbb{I}(R_i) \cap \mathbb{I}(R_j))$ to both $S_i^0$ and $S_j^0$ (valid since $\mathbb{I}(R_i) \cap \mathbb{I}(R_j)$ is open), add $q_{ij}$ to $S_i^0$, and add $q_{ji}$ to $S_j^0$.
- For every ordered pair $(i, j)$ with $(R_i, R_j) \in \mathtt{tpp}^{\mathbb{R}^n}$: pick $b_{ij} \in R_i \setminus \mathbb{I}(R_j)$ (which lies in $R_i \subseteq R_j$) and $w_{ij} \in \mathbb{I}(R_j) \setminus R_i$; add $b_{ij}$ to $S_i^0$ and add $w_{ij}$ to $S_j^0$.
- For every ordered pair $(i, j)$ with $(R_i, R_j) \in \mathtt{ntpp}^{\mathbb{R}^n}$: pick $w_{ij} \in \mathbb{I}(R_j) \setminus R_i$; add $w_{ij}$ to $S_j^0$.

Every $S_i^0$ is a finite non-empty subset of $R_i$.

**Phase 2 (Topological upward propagation).** For $b = 1, 2, \dots, m$, let $j := i_b$ and define
$$S_j := S_j^0 \;\cup\; \bigcup_{\substack{i :\, (R_i, R_j) \in \mathtt{tpp}^{\mathbb{R}^n}}} S_i \;\cup\; \bigcup_{\substack{i :\, (R_i, R_j) \in \mathtt{ntpp}^{\mathbb{R}^n}}} \bigcup_{v \in S_i} \Delta(v, \mathbb{I}(R_j)).$$
We verify by induction on $b$ that $S_j$ is a well-defined finite non-empty subset of $R_j$:
- Every $i$ with $(R_i, R_j) \in \mathtt{tpp}^{\mathbb{R}^n} \cup \mathtt{ntpp}^{\mathbb{R}^n}$ precedes $j$ in the topological order, so by the IH $S_i$ is already defined, finite, and satisfies $S_i \subseteq R_i$.
- For $(R_i, R_j) \in \mathtt{tpp}^{\mathbb{R}^n}$, we have $S_i \subseteq R_i \subseteq R_j$.
- For $(R_i, R_j) \in \mathtt{ntpp}^{\mathbb{R}^n}$, every $v \in S_i$ satisfies $v \in R_i \subseteq \mathbb{I}(R_j)$, so $\Delta(v, \mathbb{I}(R_j))$ exists by Fact 3 and is a finite subset of $\mathbb{I}(R_j) \subseteq R_j$.
- Since $S_j^0$ is a finite non-empty subset of $R_j$ and all unions are finite, $S_j$ is a finite non-empty subset of $R_j$.

Set $P_i := \mathrm{conv}(S_i)$ for each $i \in \{1, \dots, m\}$.

**Verification of (1).** Since $S_i$ is finite and non-empty, $P_i = \mathrm{conv}(S_i)$ is compact (hence closed), convex, and non-empty (being the continuous image of the compact standard simplex $\Delta^{|S_i|-1}$). Since $S_i \subseteq R_i$ and $R_i$ is convex, $P_i \subseteq R_i$ (and consequently $\mathbb{I}(P_i) \subseteq \mathbb{I}(R_i)$). Since $\Delta(a_i, \mathbb{I}(R_i)) \subseteq S_i^0 \subseteq S_i$, we have $a_i \in \mathbb{I}(\mathrm{conv}(\Delta(a_i, \mathbb{I}(R_i)))) \subseteq \mathbb{I}(P_i)$, so $\mathbb{I}(P_i) \ne \emptyset$. By Fact 1, $P_i \in \mathbb{R}^n_{\mathrm{conv}}$.

**Verification of (2).** Because the eight RCC8 relations are pairwise disjoint and jointly exhaustive on $\mathbb{R}^n_{\mathrm{conv}}$, it suffices to check that $(R_i, R_j) \in \mathtt{r}^{\mathbb{R}^n} \implies (P_i, P_j) \in \mathtt{r}^{\mathbb{R}^n}$ for every pair $(i, j) \in \{1, \dots, m\}^2$:
- **`eq`:** Since $R_1, \dots, R_m$ are distinct, $i = j$, hence $P_i = P_j$.
- **`dc`:** $P_i \cap P_j \subseteq R_i \cap R_j = \emptyset$.
- **`ec`:** $\mathbb{I}(P_i) \cap \mathbb{I}(P_j) \subseteq \mathbb{I}(R_i) \cap \mathbb{I}(R_j) = \emptyset$, and $p_{ij} \in S_i^0 \cap S_j^0 \subseteq P_i \cap P_j \ne \emptyset$.
- **`po`:** $\Delta(u_{ij}, \mathbb{I}(R_i) \cap \mathbb{I}(R_j)) \subseteq S_i^0 \cap S_j^0 \subseteq P_i \cap P_j$, so $u_{ij} \in \mathbb{I}(P_i) \cap \mathbb{I}(P_j) \ne \emptyset$. Also $q_{ij} \in S_i^0 \subseteq P_i$ while $q_{ij} \notin R_j \supseteq P_j$ (so $P_i \not\subseteq P_j$), and symmetrically $q_{ji} \in P_j \setminus P_i$ (so $P_j \not\subseteq P_i$).
- **`tpp`:** Phase 2 ensures $S_i \subseteq S_j$, so $P_i \subseteq P_j$. Also $b_{ij} \in S_i^0 \subseteq P_i$ while $b_{ij} \notin \mathbb{I}(R_j) \supseteq \mathbb{I}(P_j)$, so $P_i \not\subseteq \mathbb{I}(P_j)$. Finally $w_{ij} \in S_j^0 \subseteq P_j$ while $w_{ij} \notin R_i \supseteq P_i$, so $P_i \ne P_j$.
- **`ntpp`:** For every $v \in S_i$, Phase 2 places $\Delta(v, \mathbb{I}(R_j)) \subseteq S_j$, so $v \in \mathbb{I}(\mathrm{conv}(\Delta(v, \mathbb{I}(R_j)))) \subseteq \mathbb{I}(P_j)$. Since $\mathbb{I}(P_j)$ is convex (Fact 2), $P_i = \mathrm{conv}(S_i) \subseteq \mathbb{I}(P_j)$. Finally $w_{ij} \in S_j^0 \subseteq P_j$ while $w_{ij} \notin R_i \supseteq P_i$, so $P_i \ne P_j$.
- **`tppi`, `ntppi`:** Immediate by swapping $i$ and $j$ in the `tpp` and `ntpp` cases.

**Verification of (3).** For $i \ne j$, $(R_i, R_j) \notin \mathtt{eq}^{\mathbb{R}^n}$, so by (2) $(P_i, P_j) \notin \mathtt{eq}^{\mathbb{R}^n}$, i.e., $P_i \ne P_j$. Thus $R_i \mapsto P_i$ is a bijection preserving all eight RCC8 relations in both directions. $\square$

---

## Step 3: First-Order Definability over $(\mathbb{R}, +, \cdot, <, 0, 1)$

Fix $n \ge 1$. A *finite general region structure* $\mathfrak{R}$ on $\{1, \dots, m\}$ ($m \ge 1$) is a partition of $\{1, \dots, m\}^2$ into eight relations $\mathtt{r}^{\mathfrak{R}}$ satisfying the axioms of `lmcs.tex:543–565` (with $\mathtt{eq}^{\mathfrak{R}}$ being the identity on $\{1, \dots, m\}$).

For any such $\mathfrak{R}$ and any integer $K \ge 1$, introduce $mKn$ real variables $\vec p_i = (p_{i,1}, \dots, p_{i,K})$ ($1 \le i \le m$, each $p_{i,r} = (p_{i,r,1}, \dots, p_{i,r,n}) \in \mathbb{R}^n$) and define the following formulas in the first-order language $\mathcal{L}_{\mathrm{or}} = (+, \cdot, <, 0, 1)$ of ordered rings (writing $x = (x_1, \dots, x_n)$ and $y = (y_1, \dots, y_n)$):
$$\begin{aligned}
\mathrm{Mem}_K(x; \vec p_i) &:= \exists \lambda_1 \cdots \exists \lambda_K \left( \bigwedge_{r=1}^K \neg(\lambda_r < 0) \;\land\; \sum_{r=1}^K \lambda_r = 1 \;\land\; \bigwedge_{d=1}^n x_d = \sum_{r=1}^K \lambda_r p_{i,r,d} \right), \\
\mathrm{Int}_K(x; \vec p_i) &:= \exists \varepsilon \left( 0 < \varepsilon \;\land\; \forall y_1 \cdots \forall y_n \left( \sum_{d=1}^n (y_d - x_d)^2 < \varepsilon^2 \to \mathrm{Mem}_K(y; \vec p_i) \right) \right), \\
\mathrm{NonEmptyInt}_K(\vec p_i) &:= \exists x_1 \cdots \exists x_n \; \mathrm{Int}_K(x; \vec p_i).
\end{aligned}$$
For any real assignment to $\vec p_i$, setting $P_i := \mathrm{conv}(\{p_{i,1}, \dots, p_{i,K}\}) \subseteq \mathbb{R}^n$ (note repeated points do not change the convex hull), we have exact equivalence:
- $\mathrm{Mem}_K(x; \vec p_i)$ holds in $\mathbb{R}$ iff $x \in P_i$;
- $\mathrm{Int}_K(x; \vec p_i)$ holds in $\mathbb{R}$ iff $x \in \mathbb{I}(P_i)$;
- $\mathrm{NonEmptyInt}_K(\vec p_i)$ holds in $\mathbb{R}$ iff $\mathbb{I}(P_i) \ne \emptyset$ (in which case $P_i \in \mathbb{R}^n_{\mathrm{conv}}$ by Fact 1).

Now define the closed $\mathcal{L}_{\mathrm{or}}$-sentence
$$\Psi_{\mathfrak{R}, K} := \exists \vec p_1 \cdots \exists \vec p_m \left( \bigwedge_{i=1}^m \mathrm{NonEmptyInt}_K(\vec p_i) \;\land\; \bigwedge_{i=1}^m \bigwedge_{j=1}^m \Phi_{\mathfrak{R}(i, j)}(\vec p_i, \vec p_j) \right),$$
where $\mathfrak{R}(i, j)$ is the unique RCC8 relation with $(i, j) \in \mathtt{r}^{\mathfrak{R}}$ and $\Phi_{\mathtt{r}}(\vec p_i, \vec p_j)$ translates the exact definition of $\mathtt{r}^{\mathbb{R}^n}$:
- $\Phi_{\mathtt{eq}} := \forall x\,(\mathrm{Mem}_K(x; \vec p_i) \leftrightarrow \mathrm{Mem}_K(x; \vec p_j))$;
- $\Phi_{\mathtt{dc}} := \neg\exists x\,(\mathrm{Mem}_K(x; \vec p_i) \land \mathrm{Mem}_K(x; \vec p_j))$;
- $\Phi_{\mathtt{ec}} := \neg\exists x\,(\mathrm{Int}_K(x; \vec p_i) \land \mathrm{Int}_K(x; \vec p_j)) \land \exists x\,(\mathrm{Mem}_K(x; \vec p_i) \land \mathrm{Mem}_K(x; \vec p_j))$;
- $\Phi_{\mathtt{po}} := \exists x\,(\mathrm{Int}_K(x; \vec p_i) \land \mathrm{Int}_K(x; \vec p_j)) \land \exists x\,(\mathrm{Mem}_K(x; \vec p_i) \land \neg\mathrm{Mem}_K(x; \vec p_j)) \land \exists x\,(\mathrm{Mem}_K(x; \vec p_j) \land \neg\mathrm{Mem}_K(x; \vec p_i))$;
- $\Phi_{\mathtt{tpp}} := \forall x\,(\mathrm{Mem}_K(x; \vec p_i) \to \mathrm{Mem}_K(x; \vec p_j)) \land \exists x\,(\mathrm{Mem}_K(x; \vec p_i) \land \neg\mathrm{Int}_K(x; \vec p_j)) \land \exists x\,(\mathrm{Mem}_K(x; \vec p_j) \land \neg\mathrm{Mem}_K(x; \vec p_i))$;
- $\Phi_{\mathtt{ntpp}} := \forall x\,(\mathrm{Mem}_K(x; \vec p_i) \to \mathrm{Int}_K(x; \vec p_j)) \land \exists x\,(\mathrm{Mem}_K(x; \vec p_j) \land \neg\mathrm{Mem}_K(x; \vec p_i))$;
- $\Phi_{\mathtt{tppi}}(\vec p_i, \vec p_j) := \Phi_{\mathtt{tpp}}(\vec p_j, \vec p_i)$ and $\Phi_{\mathtt{ntppi}}(\vec p_i, \vec p_j) := \Phi_{\mathtt{ntpp}}(\vec p_j, \vec p_i)$.

(Every formula uses only the signature $(+, \cdot, <, 0, 1)$, with $y_d - x_d$ eliminated in standard fashion as $z_d$ with $z_d + x_d = y_d$, and $\varepsilon^2$ as $\varepsilon \cdot \varepsilon$.)

**Lemma 2.** *A finite general region structure $\mathfrak{R}$ on $\{1, \dots, m\}$ is isomorphic to a finite substructure of $\mathfrak{R}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ if and only if there exists an integer $K \ge 1$ such that $(\mathbb{R}, +, \cdot, <, 0, 1) \models \Psi_{\mathfrak{R}, K}$.*

*Proof.*
- *($\Leftarrow$)* A witnessing tuple $(\vec p_1, \dots, \vec p_m) \in (\mathbb{R}^n)^{mK}$ yields compact convex sets $P_i := \mathrm{conv}(\{p_{i,1}, \dots, p_{i,K}\}) \in \mathbb{R}^n_{\mathrm{conv}}$ (by $\mathrm{NonEmptyInt}_K$ and Fact 1) satisfying $(P_i, P_j) \in \mathfrak{R}(i, j)^{\mathbb{R}^n}$ for all $i, j$. In particular, $i \ne j$ implies $\mathfrak{R}(i, j) \ne \mathtt{eq}$, hence $P_i \ne P_j$. Thus $i \mapsto P_i$ is an isomorphism $\mathfrak{R} \cong \mathfrak{R}(\mathbb{R}^n, \{P_1, \dots, P_m\})$.
- *($\Rightarrow$)* Suppose $\mathfrak{R} \cong \mathfrak{R}(\mathbb{R}^n, \{R_1, \dots, R_m\})$ with distinct $R_i \in \mathbb{R}^n_{\mathrm{conv}}$. By Lemma 1, there exist finite non-empty sets $S_1, \dots, S_m \subseteq \mathbb{R}^n$ such that $P_i := \mathrm{conv}(S_i) \in \mathbb{R}^n_{\mathrm{conv}}$ realize the exact same pairwise RCC8 relations. Let $K := \max_{1 \le i \le m} |S_i| \ge 1$, and form each tuple $\vec p_i \in (\mathbb{R}^n)^K$ by listing $S_i$ and padding with copies of an arbitrary element of $S_i$. This leaves $\mathrm{conv}(\{p_{i,1}, \dots, p_{i,K}\}) = P_i$ unchanged, so $(\vec p_1, \dots, \vec p_m)$ witnesses $(\mathbb{R}, +, \cdot, <, 0, 1) \models \Psi_{\mathfrak{R}, K}$. $\square$

---

## Step 4: Completion of the Proof ($\Pi_1^0$-Completeness and Non-r.e.)

Fix any integer $n \ge 1$.

1. **$\Pi_1^0$ upper bound (co-r.e.):** Let $\varphi \in \mathcal{L}_{\mathrm{RCC8}}$ be given, with propositional variables among $p_1, \dots, p_v$. By Lemma 2, $\varphi \notin L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ iff there exist integers $m \ge 1$ and $K \ge 1$, a finite general region structure $\mathfrak{R}$ on $\{1, \dots, m\}$, a valuation $V : \{p_1, \dots, p_v\} \to \mathcal{P}(\{1, \dots, m\})$, and an element $s \in \{1, \dots, m\}$ such that:
   - $(\mathfrak{R}, V), s \models \neg \varphi$ (decidable in finite time by evaluating the modal formula on the finite model $(\mathfrak{R}, V)$), and
   - $(\mathbb{R}, +, \cdot, <, 0, 1) \models \Psi_{\mathfrak{R}, K}$ (decidable by Tarski–Seidenberg quantifier elimination; Tarski 1951).

   Since $(m, K, \mathfrak{R}, V, s)$ ranges over a computably enumerable domain and both conditions are decidable (and $\Psi_{\mathfrak{R}, K}$ is effectively constructible from $\mathfrak{R}, K, n$), the complement of $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is recursively enumerable ($\Sigma_1^0$). Hence $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}}) \in \Pi_1^0$.

2. **$\Pi_1^0$ lower bound and non-r.e.:** By Theorem~\ref{trangleundec} (`lmcs.tex:4210–4222`), the $k$-triangle domino problem (given $\mathcal{D}$, does there exist $k \ge 1$ such that $\mathcal{D}$ tiles the $k$-triangle with $s_0$ at $(0, 0)$ and $f_0$ somewhere?) is a many-one reduction from the halting problem for single-tape Turing machines on the empty tape, hence $\Sigma_1^0$-hard (in fact $\Sigma_1^0$-complete). By Lemma~\ref{corrfin} (`lmcs.tex:2669–2684`) and $\mathbb{R}^n_{\mathrm{rect}} \subseteq \mathbb{R}^n_{\mathrm{conv}} \subseteq \mathbb{R}^n_{\mathrm{reg}}$, the computable map $\mathcal{D} \mapsto \neg \varphi_{\mathcal{D}}$ satisfies:
   $$\mathcal{D} \text{ does not tile any } k\text{-triangle } (k \ge 1) \iff \neg \varphi_{\mathcal{D}} \in L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}}).$$
   Thus $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is $\Pi_1^0$-hard (and in particular undecidable, as already stated in the Corollary following `Theorem~\ref{theo:undecfin}`, `lmcs.tex:2607–2614`).

3. **Conclusion:** Combining (1) and (2), $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is **$\Pi_1^0$-complete**. By Post's Theorem, if it were recursively enumerable ($\Sigma_1^0$), then being both $\Sigma_1^0$ and $\Pi_1^0$ it would be decidable, contradicting its undecidability (Corollary following `Theorem~\ref{theo:undecfin}`, `lmcs.tex:2607–2614`). Therefore, for every $n \ge 2$ (and $n = 1$ as well, where $\mathbb{R}^1_{\mathrm{conv}} = \mathbb{R}^1_{\mathrm{rect}}$ was already covered by `lmcs.tex:2700+`), $L_{\mathrm{RCC8}}^{\mathrm{fin}}(\mathbb{R}^n, \mathbb{R}^n_{\mathrm{conv}})$ is **not recursively enumerable**. $\square$
