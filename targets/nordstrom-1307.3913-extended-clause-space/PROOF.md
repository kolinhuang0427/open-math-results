# Clause-Space Lower Bounds for Extended 3-CNF Formulas: Unconditional Pebbling Lifting and Exact Tree-Like Equivalence

## 1. Problem Statement and Summary of Results

In Jakob Nordström, *"Pebble Games, Proof Complexity, and Time-Space Trade-offs"*, `arXiv:1307.3913v1` (*Logical Methods in Computer Science* **9**(3:15), 2013; `DOI:10.2168/LMCS-9(3:15)2013`), Section *"Some Open Problems Regarding Space"* (`LMCSsurvey.tex`, Eq. `eq:extended-version-of-clause`, ll. 7463–7484), any unsatisfiable CNF formula $F$ is converted into an equisatisfiable $3$-CNF formula $\widetilde{F}$ (its *extended version*) by replacing every wide clause $C = \ell_1 \lor \ell_2 \lor \dots \lor \ell_m \in F$ with $m > 3$ by the conjunction of $m + 2$ clauses of width at most $3$:
$$\widetilde{C} \;:=\; \bar{y}_{C, 0} \;\land\; \bigwedge_{i=1}^{m} (y_{C, i-1} \lor \ell_i \lor \bar{y}_{C, i}) \;\land\; y_{C, m},$$
where $y_{C, 0}, y_{C, 1}, \dots, y_{C, m}$ are fresh auxiliary variables unique to $C$. While the upper bound $\mathrm{Sp}(\widetilde{F}) \le \mathrm{Sp}(F) + O(1)$ is immediate (`LMCSsurvey.tex`, ll. 7496–7497), Nordström asks in `openproblem:clause-space-of-extended-version` (ll. 7518–7538):

> **Open Problem (`openproblem:clause-space-of-extended-version`).** Is it true that
> $$\mathrm{Sp}\!\left(\widetilde{\mathrm{Peb}_G[\oplus]}\right) \;\ge\; \mathrm{BW\text{-}Peb}(G)?$$
> In general, can we prove lower bounds on $\mathrm{Sp}(\widetilde{F})$ in terms of $\mathrm{Sp}(F)$, or are there counter-examples where the two measures differ asymptotically?

In the accompanying *Note Added in Proof* (`LMCSsurvey.tex`, ll. 8002–8029), Nordström highlights that Filmus–Lauria–Nordström–Thapen–Zehavi (`FLNTZ12`, *CCC 2012* / *SICOMP 2015*) proved $\mathrm{Sp}(F) = \mathrm{Sp}(\widetilde{F}) + O(1)$ only for **weight-constrained** CNF formulas (where every wide clause $\ell_1 \lor \dots \lor \ell_m$ is accompanied by all $\binom{m}{2}$ pairwise binary constraints $\bar{\ell}_i \lor \bar{\ell}_j$), which excludes $\mathrm{Peb}_G[\oplus]$ and general CNFs, and notes (ll. 8002–8004) that *"we still do not know of any time-space trade-offs for $3$-CNF formulas."*

In this work, we prove two main theorems that resolve the unconditional pebbling/trade-off lifting question for canonical $3$-CNFs $\widetilde{\mathrm{Peb}_G[\oplus_2]}$ (up to a square-root factor, for **every** bounded-in-degree DAG $G$ with **unrestricted out-degree** and **arbitrary literal orderings**) and establish exact preservation for tree-like clause space and length-bounded general clause space for **every** unsatisfiable CNF $F$:

1. **Theorem 1 (Head-Oriented Semantic Projection & Unconditional Degree-2 Lifting for $\widetilde{F[\oplus_2]}$ and $\widetilde{\mathrm{Peb}_G[\oplus_2]}$).**
   Let $F$ be any unsatisfiable $k$-CNF formula over variables $V$ admitting a *head orientation* $h : F \to V$ ($h(P) \in \mathrm{Vars}(P)$ for all $P \in F$) with maximum head-neighborhood size
   $$H_{\max} \;:=\; \max_{v \in V} \big|\mathrm{HeadNbr}_F(v)\big|, \qquad \mathrm{HeadNbr}_F(v) \;:=\; \{v\} \;\cup\; \bigcup_{\substack{P \in F \\ h(P) = v}} \mathrm{Vars}(P).$$
   (Writing $d_{\mathrm{head}} := \max_{v \in V} |\{P \in F : |P| \ge 2,\; h(P) = v\}|$ for the maximum non-unit head in-degree, since unit clauses add no variables beyond $\{v\}$ we always have $H_{\max} \le 1 + (k - 1) d_{\mathrm{head}}$.) Let $\widetilde{F[\oplus_2]}$ be the canonical extended $3$-CNF of $F[\oplus_2]$ (or its minimal $3$-CNF extension $\widetilde{F[\oplus_2]}_{\min}$) under **any arbitrary ordering of literals** in each wide clause. Then for every semantic (hence also syntactic) Resolution refutation $\widetilde{\pi}$ of $\widetilde{F[\oplus_2]}$ in clause space $s = \mathrm{Sp}(\widetilde{\pi})$ and length $L = L(\widetilde{\pi})$, there exists a syntactic Resolution refutation $\pi$ of $F$ making at most $L$ axiom downloads and having variable space
   $$\mathrm{VarSp}(\pi) \;\le\; 2 k H_{\max} \cdot s(s - 1) \;\le\; 2 k \big(1 + (k - 1) d_{\mathrm{head}}\big) \cdot s(s - 1).$$
   - **Corollary 1.1 (Unconditional Black-White Pebbling Lower Bound for All DAGs $G$).** For every DAG $G$ with unique sink $z$, maximum in-degree $\ell \ge 1$, and **arbitrary out-degree**, orienting every pebbling axiom $\bigvee_{u \in \mathrm{pred}_G(v)} \bar{u} \lor v$ to its head $v$, each source axiom $s$ to $s$, and the unit sink axiom $\bar{z}$ to $z$ yields $k = \ell + 1$, $d_{\mathrm{head}} = 1$, and $H_{\max} \le \ell + 1$, hence $\mathrm{VarSp}(\pi) \le 2(\ell + 1)^2 s(s - 1)$ and
     $$\mathrm{Sp}\!\left(\widetilde{\mathrm{Peb}_G[\oplus_2]}\right) \;>\; \sqrt{\frac{\mathrm{BW\text{-}Peb}(G) - 1}{2(\ell + 1)^2}} + \frac{1}{2} \;=\; \Omega\!\left(\frac{\sqrt{\mathrm{BW\text{-}Peb}(G)}}{\ell}\right).$$
     For standard fan-in-$2$ DAGs ($\ell = 2$):
     $$\mathrm{Sp}\!\left(\widetilde{\mathrm{Peb}_G[\oplus_2]}\right) \;>\; \sqrt{\frac{\mathrm{BW\text{-}Peb}(G) - 1}{18}} + \frac{1}{2} \;=\; \Omega\!\left(\sqrt{\mathrm{BW\text{-}Peb}(G)}\right).$$
     Previously, no non-constant lower bound on $\mathrm{Sp}(\widetilde{\mathrm{Peb}_G[\oplus_2]})$ was known for any DAG $G$.
   - **Corollary 1.2 (Lifting Non-Vacuous Length-Space Separations and Time-Space Trade-offs to Canonical $3$-CNFs).** Combining Theorem 1 with the `BN08`/`BN11` pebbling trade-off DAGs (`GT78`, `LT82`, `Nor11`/`CS80`) lifts the following **non-vacuous** length-space separations and polynomial / superpolynomial time-space trade-offs directly to the canonical $3$-CNFs $\widetilde{\mathrm{Peb}_{G_n}[\oplus_2]}$ (holding even for semantic Resolution):
     1. *Length-Space Separation (`LMCSsurvey.tex` `th:length-space-separation`, `GT78`):* $\widetilde{\mathrm{Peb}_{G_n}[\oplus_2]}$ has size $\Theta(n)$, linear length $O(n)$, and constant width $O(1)$, yet requires clause space $\Omega(\sqrt{n / \log n})$ unconditionally (and $\Omega(n / \log^2 n)$ for any polynomial-length refutation via Theorem 2(c)).
     2. *Quadratic Trade-off (`th:tradeoffs-informal-quadratic`, `LT82`):* refutable in constant clause space $O(1)$, while any semantic Resolution refutation in clause space $s = o(n^{1/4})$ requires length $\Omega((n / s^2)^2)$ (in particular $\Omega(n^2)$ at constant clause space $s = O(1)$).
     3. *Super-Constant Space Trade-off (`th:tradeoffs-informal-super-constant`, `Nor11`/`CS80`):* for any non-decreasing $f(n) = \omega(1)$ with $f(n) = o(n^{1/8 - \epsilon})$, refutable in clause space $O(f(n))$, while any semantic Resolution refutation in clause space $o((n / f(n)^2)^{1/6 - \epsilon})$ requires superpolynomial length (non-vacuous since $f(n) \ll (n / f(n)^2)^{1/6 - \epsilon}$ in this regime).
     4. *Robust Superpolynomial Trade-off (`th:robust-trade-off-LT-informal`, `LT82`):* refutable in clause space $O(\log^2 n)$, while any semantic Resolution refutation in clause space $o(\sqrt{n / \log n})$ requires superpolynomial length $n^{\Omega(\log \log n)}$ (non-vacuous since $O(\log^2 n) \ll o(\sqrt{n / \log n})$).

2. **Theorem 2 (Exact Tree-Like Clause-Space Preservation, Space-3 Equivalence, and Universal Length-Space Bound for All CNFs).**
   For **every** unsatisfiable CNF formula $F$ (arbitrary clause widths, no weight constraints, arbitrary literal orderings) with $\bot \notin F$:
   - **(a) Exact Tree-Like Equivalence:**
     $$\mathrm{TreeSp}(F) \;\le\; \mathrm{TreeSp}(\widetilde{F}) \;\le\; \mathrm{TreeSp}(F) + 2.$$
   - **(b) Exact Space-3 Characterization (Syntactic Resolution):**
     $$\mathrm{Sp}(F) = 3 \;\Longleftrightarrow\; \mathrm{Sp}(\widetilde{F}) = 3.$$
   - **(c) Universal Length-Space Lower Bound:** For every semantic (hence syntactic) Resolution refutation $\widetilde{\pi} = (\widetilde{\mathcal{C}}_0, \dots, \widetilde{\mathcal{C}}_\tau)$ of $\widetilde{F}$ in clause space $s = \mathrm{Sp}(\widetilde{\pi})$ and $\tau$ steps (with $\tau \le 2 L(\widetilde{\pi})$ for syntactic refutations without redundant erasures),
     $$\mathrm{Sp}(F) \;\le\; \mathrm{TreeSp}(F) \;\le\; \mathrm{TreeSp}(\widetilde{F}) \;\le\; s \lceil \log_2 \tau \rceil + 2.$$
     Consequently, no polynomial-length refutation of $\widetilde{F}$ can beat $\mathrm{Sp}(F)$ by more than an $O(\log |F|)$ factor (for $\widetilde{\mathrm{Peb}_{G_n}[\oplus_2]}$ on `GT78` graphs, every polynomial-length refutation requires clause space $\Omega(n / \log^2 n)$), and any asymptotic separation $\mathrm{Sp}(\widetilde{F}_n) = o(\mathrm{Sp}(F_n) / \log |F_n|)$ must rely on super-polynomial refutation length in $\widetilde{F}_n$.

3. **Proposition 3 (Essentiality of the Head-Oriented Boundary Relation $\mathcal{T}^{(p_C)}_C$).**
   We exhibit explicit $3$-clause and $5$-clause configurations over $\widetilde{\mathrm{Peb}_G[\oplus_2]}$ on DAGs of out-degree $\Delta$ showing that the naive symmetric extension relation $\mathcal{T}^{\mathrm{free}}_C(\alpha, \beta_C) \equiv (C(\alpha) \implies \widetilde{C}'(\alpha, \beta_C))$ projects clauses over $\Omega(\Delta)$ vertices from $O(1)$ clauses, whereas placing the falsification boundary at an occurrence $p_C$ of the head vertex $h(C)$ eliminates the $\Delta$-dependence completely.

4. **Proposition 4 (Equivalence of Canonical and Minimal Extensions & Constant-Width Bound).**
   For every CNF $F$, $\mathrm{Sp}(\widetilde{F}_{\min}) \le \mathrm{Sp}(\widetilde{F}) \le \mathrm{Sp}(\widetilde{F}_{\min}) + 2$, and for every $k$-CNF $F$ ($k \ge 3$), $W(F \vdash \bot) \le (k - 1)(W(\widetilde{F} \vdash \bot) + 1) \le (k - 1)(\mathrm{Sp}(\widetilde{F}) + 3)$.

### Scope Honesty (What Is Not Established)

- **Square-root vs. linear factor in Part 1 (and exponential trade-offs):** Theorem 1 establishes $\mathrm{Sp}(\widetilde{\mathrm{Peb}_G[\oplus_2]}) = \Omega(\sqrt{\mathrm{BW\text{-}Peb}(G)})$ unconditionally for every fan-in-$2$ DAG $G$ (and $\Omega(\mathrm{BW\text{-}Peb}(G) / \log L)$ for length-$L$ refutations via Theorem 2(c)), rather than the exact linear inequality $\mathrm{Sp}(\widetilde{\mathrm{Peb}_G[\oplus_2]}) \ge \mathrm{BW\text{-}Peb}(G)$ (or $\Omega(\mathrm{BW\text{-}Peb}(G))$ independent of refutation length). Because of this square-root loss, `LMCSsurvey.tex` Theorem `th:tradeoffs-informal-exponential` (whose space upper bound is $c' n/\log n$, exceeding the square-root threshold $\Theta(\sqrt{n/\log n})$) is **not** lifted non-vacuously by Theorem 1 (matching Nordström's exact remark in `LMCSsurvey.tex` ll. 5222–5228 for $\mathrm{Res}(k)$). Closing the quadratic-to-linear gap for arbitrary-length refutations of $\widetilde{\mathrm{Peb}_G[\oplus_2]}$ remains open.
- **Length-independent general CNF equivalence (Part 2):** Theorem 2 settles Part 2 completely for tree-like clause space (within $+2$), for syntactic clause space $3$ (exact equivalence), and up to a $\log \tau$ factor for arbitrary CNFs of unbounded width. Whether there exists an unconditional (length-independent) lower bound $\mathrm{Sp}(\widetilde{F}) = \Omega(\mathrm{Sp}(F))$ for all non-weight-constrained, non-XOR-substituted CNFs $F$, or whether there exists a family $F_n$ with $\mathrm{Sp}(\widetilde{F}_n) = o(\mathrm{Sp}(F_n))$ (necessarily via either an $O(\log |F_n|)$ separation or super-polynomial length in $\widetilde{F}_n$), remains open.

---

## 2. Preliminaries and Exact Definitions

We follow the definitions and conventions of `LMCSsurvey.tex` (Section 2, Definitions `def:sequential-refutation`, `def:length-and-space`, `def:width-space`, `def:pebbling-contradiction`, `def:substitution-formula`, and Section 5).

### 2.1. Clauses, Resolution Configurations, and Space Measures

For a Boolean variable $x$, write $x^1 := x$ and $x^0 := \bar{x}$ (with $\overline{x^b} = x^{1-b}$). A *clause* $C$ is a finite set (disjunction) of literals containing no complementary pair $\{x, \bar{x}\}$ (tautological clauses are denoted $\top$ and omitted from configurations; the empty clause is denoted $\bot$). The width of $C$ is $W(C) := |C|$. A CNF formula $F$ is a finite set (conjunction) of clauses; it is a $k$-CNF if $W(C) \le k$ for all $C \in F$.

A **configuration** $\mathcal{C}$ is a finite set of clauses. A **syntactic Resolution refutation** of $F$ is a sequence $\pi = (\mathcal{C}_0, \mathcal{C}_1, \dots, \mathcal{C}_\tau)$ of configurations such that $\mathcal{C}_0 = \emptyset$, $\bot \in \mathcal{C}_\tau$, and for each $t \in \{1, \dots, \tau\}$, $\mathcal{C}_t$ is obtained from $\mathcal{C}_{t-1}$ by one of:
1. **Axiom Download:** $\mathcal{C}_t = \mathcal{C}_{t-1} \cup \{A\}$ for some $A \in F$.
2. **Inference (Resolution / Weakening):** $\mathcal{C}_t = \mathcal{C}_{t-1} \cup \{R\}$, where either $R = A \lor B$ is the resolvent of $A \lor x, B \lor \bar{x} \in \mathcal{C}_{t-1}$, or $R \supseteq C$ for some $C \in \mathcal{C}_{t-1}$ (weakening is admissible without changing minimum length, width, clause space, or variable space).
3. **Erasure:** $\mathcal{C}_t = \mathcal{C}_{t-1} \setminus \{C\}$ for some $C \in \mathcal{C}_{t-1}$.

In a **semantic Resolution refutation**, rule (2) is strengthened to allow adding any clause $R$ semantically implied by $\mathcal{C}_{t-1}$ (written $\mathcal{C}_{t-1} \models R$, meaning every truth assignment satisfying all clauses in $\mathcal{C}_{t-1}$ also satisfies $R$).

For a refutation $\pi = (\mathcal{C}_0, \dots, \mathcal{C}_\tau)$:
- The **length** $L(\pi)$ is the number of axiom downloads and inference steps in $\pi$ (note that after removing redundant erasures of clauses not in $\mathcal{C}_{t-1}$, the total step count satisfies $\tau \le 2 L(\pi)$).
- The **clause space** is $\mathrm{Sp}(\pi) := \max_{0 \le t \le \tau} |\mathcal{C}_t|$, and $\mathrm{Sp}(F) := \min_{\pi : F \vdash \bot} \mathrm{Sp}(\pi)$.
- The **variable space** is $\mathrm{VarSp}(\pi) := \max_{0 \le t \le \tau} |\mathrm{Vars}(\mathcal{C}_t)|$, where $\mathrm{Vars}(\mathcal{C}) := \bigcup_{C \in \mathcal{C}} \mathrm{Vars}(C)$.
- A syntactic refutation is **tree-like** if every clause occurrence is used as a premise of at most one inference step before being erased (equivalently, its derivation DAG $G_\pi$ is a tree); $\mathrm{TreeSp}(F)$ is the minimum clause space over all tree-like Resolution refutations of $F$.

### 2.2. Extended 3-CNF Versions $\widetilde{F}$ and $\widetilde{F}_{\min}$

Given a CNF formula $F$ and a fixed ordering $(\ell_1, \dots, \ell_m)$ of the literals of each *wide* clause $C \in F$ (meaning $m = |C| > 3$):
- The **canonical extended $3$-CNF** $\widetilde{F}$ (`LMCSsurvey.tex`, Eq. `eq:extended-version-of-clause`) keeps every clause of width $\le 3$ unchanged and replaces each wide clause $C = \ell_1 \lor \dots \lor \ell_m$ by
  $$\widetilde{C} := \big\{ \bar{y}_{C, 0}, \; (y_{C, 0} \lor \ell_1 \lor \bar{y}_{C, 1}), \; \dots, \; (y_{C, m-1} \lor \ell_m \lor \bar{y}_{C, m}), \; y_{C, m} \big\},$$
  over fresh auxiliary variables $Y_C := \{y_{C, 0}, \dots, y_{C, m}\}$ disjoint across distinct wide clauses $C$.
- The **reduced extended $3$-CNF** $\widetilde{F}'$ is obtained from $\widetilde{F}$ by applying the restriction $\rho_0$ setting $y_{C, 0} \mapsto 0$ and $y_{C, m} \mapsto 1$ for every wide clause $C$, replacing each wide clause $C$ by
  $$\widetilde{C}' := \big\{ (\ell_1 \lor \bar{y}_{C, 1}), \; (y_{C, 1} \lor \ell_2 \lor \bar{y}_{C, 2}), \; \dots, \; (y_{C, m-2} \lor \ell_{m-1} \lor \bar{y}_{C, m-1}), \; (y_{C, m-1} \lor \ell_m) \big\}$$
  over $Y'_C := \{y_{C, 1}, \dots, y_{C, m-1}\}$.
- The **minimal extended $3$-CNF** $\widetilde{F}_{\min}$ is obtained from $\widetilde{F}'$ by further substituting $y_{C, 1} := \ell_1$ and $y_{C, m-1} := \bar{\ell}_m$, replacing $C$ by
  $$\widetilde{C}_{\min} := \big\{ (\ell_1 \lor \ell_2 \lor \bar{y}_{C, 2}), \; (y_{C, 2} \lor \ell_3 \lor \bar{y}_{C, 3}), \; \dots, \; (y_{C, m-2} \lor \ell_{m-1} \lor \ell_m) \big\}$$
  over $Y^{\min}_C := \{y_{C, 2}, \dots, y_{C, m-2}\}$.

### 2.3. XOR-Substitutions and Pebbling Contradictions

For a CNF formula $F$ over variables $V$, let $V_2 := \{v_1, v_2 : v \in V\}$ be a doubled set of Boolean variables. For a literal $v^b$ ($v \in V, b \in \{0, 1\}$), define the signed XOR function
$$(v^b)[\oplus_2] \;:=\; \begin{cases} v_1 \oplus v_2 & \text{if } b = 1, \\ \neg(v_1 \oplus v_2) & \text{if } b = 0, \end{cases}$$
where $(v_1 \oplus v_2) = 1 \iff v_1 \neq v_2$. For a clause $P = \bigvee_{v^b \in P} v^b$ over $V$, its XOR-substitution $P[\oplus_2]$ is the CNF expansion of $\bigvee_{v^b \in P} (v^b)[\oplus_2]$ into $2^{|P|}$ clauses of width $2|P|$: each clause $C \in P[\oplus_2]$ chooses for every $v^b \in P$ one of the two pairs of literals over $\{v_1, v_2\}$ falsified when $(v^b)[\oplus_2] = 0$ (namely $(v_1 \lor v_2)$ or $(\bar{v}_1 \lor \bar{v}_2)$ when $b = 1$, and $(v_1 \lor \bar{v}_2)$ or $(\bar{v}_1 \lor v_2)$ when $b = 0$). Then $F[\oplus_2] := \bigcup_{P \in F} P[\oplus_2]$.

Let $G = (V, E)$ be a directed acyclic graph (DAG) with sources $S$, unique sink $z$, and maximum in-degree $\ell \ge 1$. For $v \in V$, let $\mathrm{pred}_G(v) := \{u \in V : (u, v) \in E\}$ (so $|\mathrm{pred}_G(v)| \le \ell$). The *pebbling contradiction* $\mathrm{Peb}_G$ (`LMCSsurvey.tex`, Def. `def:pebbling-contradiction`) consists of:
- source axioms $s$ for all $s \in S$;
- pebbling axioms $\bigvee_{u \in \mathrm{pred}_G(v)} \bar{u} \lor v$ for all $v \in V \setminus S$;
- sink axiom $\bar{z}$.

Its black-white pebbling price $\mathrm{BW\text{-}Peb}(G)$ (`LMCSsurvey.tex`, Def. 2.1, ll. 2020–2063) is the minimum number of simultaneous pebbles in a complete black-white pebbling starting from $(\emptyset, \emptyset)$ and ending at $(\{z\}, \emptyset)$. Recall Ben-Sasson's variable-space lower bound (`Ben09` / `BN11`, Theorem 2.11; `LMCSsurvey.tex`, Section 3): any syntactic Resolution refutation $\pi$ of $\mathrm{Peb}_G$ in variable space $\mathrm{VarSp}(\pi)$ making $A$ axiom downloads induces a complete black-white pebbling of $G$ in space at most $\mathrm{VarSp}(\pi) + 1$ (and visiting pebbling space at most $\mathrm{VarSp}(\pi)$) and time at most $O(A)$; in particular, $\mathrm{VarSp}(\pi) \ge \mathrm{BW\text{-}Peb}(G) - 1$.

---

## 3. Proof of Theorem 1: Head-Oriented Semantic Projection for $\widetilde{F[\oplus_2]}$

Let $F$ be an unsatisfiable $k$-CNF formula over $V$ ($k \ge 1$) with a head orientation $h : F \to V$ such that $h(P) \in \mathrm{Vars}(P)$ for all $P \in F$, and let $d_{\mathrm{head}} := \max_{v \in V} |\{P \in F : |P| \ge 2,\; h(P) = v\}|$ be the maximum non-unit head in-degree.

For each vertex $v \in V$, define its *head neighborhood* in $F$ by
$$\mathrm{HeadNbr}_F(v) \;:=\; \{v\} \;\cup\; \bigcup_{\substack{P \in F \\ h(P) = v}} \mathrm{Vars}(P), \qquad H_{\max} \;:=\; \max_{v \in V} \big|\mathrm{HeadNbr}_F(v)\big|,$$
and extend to subsets $U \subseteq V$ by $\mathrm{HeadNbr}_F(U) := \bigcup_{v \in U} \mathrm{HeadNbr}_F(v)$. Because unit clauses $\{v\}$ or $\{\bar{v}\}$ add no variables beyond $\{v\}$ and each non-unit $P \in F$ with $h(P) = v$ contains at most $k - 1$ variables other than $v$, we have for every $v \in V$ and $U \subseteq V$:
$$|\mathrm{HeadNbr}_F(v)| \;\le\; H_{\max} \;\le\; 1 + (k - 1) d_{\mathrm{head}}, \qquad |\mathrm{HeadNbr}_F(U)| \;\le\; H_{\max} \cdot |U|.$$
For $F = \mathrm{Peb}_G$ (maximum in-degree $\ell$, $k = \ell + 1$), setting $h(s) = s$, $h(\bar{z}) = z$, and $h(\bigvee_{u \in \mathrm{pred}_G(v)} \bar{u} \lor v) = v$ gives $d_{\mathrm{head}} = 1$ (even at the sink $z$, the second clause $\bar{z}$ is a unit clause with $\mathrm{Vars}(\bar{z}) = \{z\} \subseteq \{z\} \cup \mathrm{pred}_G(z)$), so $\mathrm{HeadNbr}_{\mathrm{Peb}_G}(v) = \{v\} \cup \mathrm{pred}_G(v)$ has size at most $H_{\max} \le \ell + 1$ **independently of the out-degree of $G$**.

### 3.1. Step 1: Reduction to $\widetilde{F[\oplus_2]}'$ (and Compatibility with $\widetilde{F[\oplus_2]}_{\min}$)

**Lemma 1 (Endpoint Restriction).** *Let $\widetilde{\pi} = (\widetilde{\mathcal{D}}_0, \dots, \widetilde{\mathcal{D}}_\tau)$ be any semantic Resolution refutation of $\widetilde{F[\oplus_2]}$ in clause space $s$ making $A$ axiom downloads. Applying the restriction $\rho_0$ ($y_{C, 0} \mapsto 0, y_{C, m} \mapsto 1$ for every wide clause $C \in F[\oplus_2]$) and dropping clauses that evaluate to $\top$ yields a semantic Resolution refutation $\widetilde{\pi}'$ of $\widetilde{F[\oplus_2]}'$ over $(V_2, Y')$ with clause space $\mathrm{Sp}(\widetilde{\pi}') \le s$ and at most $A$ axiom downloads.*

*Proof.* Every clause $D$ maps under $\rho_0$ either to $\top$ (dropped) or to a subclause $\rho_0(D) \subseteq D$ over $(V_2, Y')$, so $|\rho_0(\widetilde{\mathcal{D}}_t)| \le |\widetilde{\mathcal{D}}_t| \le s$. For axioms, $\rho_0(\bar{y}_{C, 0}) = \rho_0(y_{C, m}) = \top$ (no-op), and every other axiom $A \in \widetilde{F[\oplus_2]}$ maps to $\rho_0(A) \in \widetilde{F[\oplus_2]}'$. For any semantic inference $\widetilde{\mathcal{D}}_{t-1} \models D$ with $\rho_0(D) \neq \top$, any assignment $(\alpha, \beta')$ to $(V_2, Y')$ satisfying $\rho_0(\widetilde{\mathcal{D}}_{t-1})$ extends via $\rho_0$ to an assignment $(\alpha, \beta)$ satisfying all clauses of $\widetilde{\mathcal{D}}_{t-1}$ (both dropped and surviving), hence satisfying $D$, and thus $(\alpha, \beta')$ satisfies $\rho_0(D)$. Erasures remain erasures (or no-ops), and $\rho_0(\bot) = \bot \in \rho_0(\widetilde{\mathcal{D}}_\tau)$. $\square$

*Remark.* If we instead start from the minimal extension $\widetilde{F[\oplus_2]}_{\min}$, its auxiliary variable set $Y^{\min}_C = \{y_{C, 2}, \dots, y_{C, m-2}\}$ is a subset of $Y'_C = \{y_{C, 1}, \dots, y_{C, m-1}\}$, and all arguments in Sections 3.2–3.5 apply verbatim with $Y'_C$ replaced by $Y^{\min}_C$ and $\widetilde{C}'$ replaced by $\widetilde{C}_{\min}$.

### 3.2. Step 2: The Head-Oriented Semantic Relation $\mathcal{T}$

Let $\mathcal{W}$ be the set of wide clauses ($m = |C| \ge 4$) in $F[\oplus_2]$. Each $C \in \mathcal{W}$ belongs to $P_C[\oplus_2]$ for some original clause $P_C \in F$ (if $C$ belongs to $P[\oplus_2]$ for multiple $P \in F$, fix one choice $P_C \in F$). Let $v_C := h(P_C) \in \mathrm{Vars}(P_C)$ be the head variable of $P_C$. Since $v_C$ appears in $P_C$, both variables $(v_C)_1$ and $(v_C)_2$ appear in $C = (\ell_1 \lor \dots \lor \ell_m)$. Fix an index $p_C \in \{1, \dots, m\}$ such that the literal $\ell_{p_C}$ belongs to the head variable $v_C$ (i.e., $\mathrm{var}(\ell_{p_C}) \in \{(v_C)_1, (v_C)_2\}$).

For each wide clause $C = (\ell_1 \lor \dots \lor \ell_m) \in \mathcal{W}$, define the Boolean relation $\mathcal{T}_C$ on pairs $(\alpha, \beta_C) \in \{0, 1\}^{V_2} \times \{0, 1\}^{Y'_C}$ by:
$$\mathcal{T}_C(\alpha, \beta_C) \;=\; 1 \quad :\Longleftrightarrow \quad \begin{cases} (\alpha, \beta_C) \text{ satisfies every clause of } \widetilde{C}' & \text{if } C(\alpha) = 1, \\[4pt] \beta_C(y_{C, i}) = \mathbf{1}[i \ge p_C] \quad \forall i \in \{1, \dots, m - 1\} & \text{if } C(\alpha) = 0. \end{cases}$$
(Here $\mathbf{1}[i \ge p_C]$ equals $0$ for $i < p_C$ and $1$ for $i \ge p_C$.) Define the product relation over $Y' = \bigsqcup_{C \in \mathcal{W}} Y'_C$:
$$\mathcal{T}(\alpha, \beta) \;:=\; \bigwedge_{C \in \mathcal{W}} \mathcal{T}_C(\alpha, \beta_C).$$

For a wide clause $C = (\ell_1 \lor \dots \lor \ell_m) \in \mathcal{W}$ and $i \in \{1, \dots, m - 1\}$, write
$$\mathrm{Prefix}_i(C) := \ell_1 \lor \dots \lor \ell_i, \qquad \mathrm{Suffix}_i(C) := \ell_{i+1} \lor \dots \lor \ell_m.$$
Both $\mathrm{Prefix}_i(C)$ and $\mathrm{Suffix}_i(C)$ are nonempty because $1 \le i \le m - 1$.

**Lemma 2 (Structural Properties of $\mathcal{T}_C$).** *For every wide clause $C = (\ell_1 \lor \dots \lor \ell_m) \in \mathcal{W}$ and every truth assignment $\alpha \in \{0, 1\}^{V_2}$:*
1. *(Universal Satisfiability)* *There exists $\beta_C \in \{0, 1\}^{Y'_C}$ such that $\mathcal{T}_C(\alpha, \beta_C) = 1$.*
2. *(Exact Boundary Soundness)* *For every $\beta_C$ with $\mathcal{T}_C(\alpha, \beta_C) = 1$ and every clause $A \in \widetilde{C}'$, if $(\alpha, \beta_C)$ falsifies $A$, then $C(\alpha) = 0$.*
3. *(Exact Prefix/Suffix Characterizations for Non-Falsified Indices)*
   - *For every $i \in \{1, \dots, p_C - 1\}$:*
     - *If $\mathcal{T}_C(\alpha, \beta_C) = 1$ and $\beta_C(y_{C, i}) = 1$, then $\mathrm{Prefix}_i(C)(\alpha) = 1$ (and hence $C(\alpha) = 1$).*
     - *Conversely, if $\ell_r(\alpha) = 1$ for some $r \le i$, then the step assignment $\beta_C(y_{C, t}) := \mathbf{1}[t \ge r]$ satisfies $\mathcal{T}_C(\alpha, \beta_C) = 1$ and $\beta_C(y_{C, i}) = 1$.*
   - *For every $j \in \{p_C, \dots, m - 1\}$:*
     - *If $\mathcal{T}_C(\alpha, \beta_C) = 1$ and $\beta_C(y_{C, j}) = 0$, then $\mathrm{Suffix}_j(C)(\alpha) = 1$ (and hence $C(\alpha) = 1$).*
     - *Conversely, if $\ell_q(\alpha) = 1$ for some $q > j$, then $\beta_C(y_{C, t}) := \mathbf{1}[t \ge q]$ satisfies $\mathcal{T}_C(\alpha, \beta_C) = 1$ and $\beta_C(y_{C, j}) = 0$.*
4. *(Simultaneous Reconstruction with Free $1 \to 0$ Drop at $p_C$)* *Suppose $\ell_r(\alpha) = 1$ for some $1 \le r < p_C$ and $\ell_q(\alpha) = 1$ for some $p_C < q \le m$. Then the assignment*
   $$\beta^*_C(y_{C, t}) \;:=\; \begin{cases} 0 & \text{if } t < r \text{ or } p_C \le t < q, \\ 1 & \text{if } r \le t < p_C \text{ or } t \ge q \end{cases}$$
   *satisfies $\mathcal{T}_C(\alpha, \beta^*_C) = 1$, has $\beta^*_C(y_{C, i}) = 1$ for all $r \le i < p_C$, and has $\beta^*_C(y_{C, j}) = 0$ for all $p_C \le j < q$.*

*Proof.* Set $y_{C, 0} := 0$ and $y_{C, m} := 1$ so that every clause of $\widetilde{C}'$ has the uniform shape $(y_{C, t-1} \lor \ell_t \lor \bar{y}_{C, t})$ for $t = 1, \dots, m$.

*(1)* If $C(\alpha) = 0$, the assignment $\beta_C(y_{C, i}) = \mathbf{1}[i \ge p_C]$ satisfies $\mathcal{T}_C$ by definition. If $C(\alpha) = 1$, pick any $r \in \{1, \dots, m\}$ with $\ell_r(\alpha) = 1$ and set $\beta_C(y_{C, t}) := \mathbf{1}[t \ge r]$. For $t < r$, $y_{C, t} = 0$ (so $\bar{y}_{C, t} = 1$); for $t = r$, $\ell_r(\alpha) = 1$; for $t > r$, $y_{C, t-1} = 1$. Hence all clauses of $\widetilde{C}'$ are satisfied.

*(2)* Immediate from the definition of $\mathcal{T}_C$: if $C(\alpha) = 1$, then $\mathcal{T}_C(\alpha, \beta_C) = 1$ requires $(\alpha, \beta_C)$ to satisfy all clauses of $\widetilde{C}'$.

*(3)* Let $i < p_C$ and suppose $\mathcal{T}_C(\alpha, \beta_C) = 1$ and $\beta_C(y_{C, i}) = 1$. We cannot have $C(\alpha) = 0$, since $\mathcal{T}_C$ would force $\beta_C(y_{C, i}) = \mathbf{1}[i \ge p_C] = 0$. Hence $C(\alpha) = 1$, so $(\alpha, \beta_C)$ satisfies all clauses $(y_{C, t-1} \lor \ell_t \lor \bar{y}_{C, t})$ for $1 \le t \le i$. If $\ell_1(\alpha) = \dots = \ell_i(\alpha) = 0$, induction from $y_{C, 0} = 0$ yields $y_{C, 1} = \dots = y_{C, i} = 0$, contradicting $\beta_C(y_{C, i}) = 1$. Thus $\mathrm{Prefix}_i(C)(\alpha) = 1$. The converse holds by the step-assignment verification in (1) since $i \ge r$. The case $j \ge p_C$ is completely symmetric by downward induction from $y_{C, m} = 1$. (Note: for $\widetilde{C}_{\min}$, the exact same induction holds on $\{2, \dots, m-2\}$ because the boundary clauses are $(\ell_1 \lor \ell_2 \lor \bar{y}_{C, 2})$ and $(y_{C, m-2} \lor \ell_{m-1} \lor \ell_m)$.)

*(4)* Since $\ell_r(\alpha) = 1$, we have $C(\alpha) = 1$, so it suffices to check all clauses $(y_{C, t-1} \lor \ell_t \lor \bar{y}_{C, t})$ for $t = 1, \dots, m$:
- For $1 \le t < r$: $t < r \implies y_{C, t} = 0 \implies \bar{y}_{C, t} = 1$.
- For $t = r$: $\ell_r(\alpha) = 1$.
- For $r < t < p_C$: $r \le t - 1 < p_C \implies y_{C, t-1} = 1$.
- For $t = p_C$: since $r \le p_C - 1 < p_C$ and $p_C < q$, we have $y_{C, p_C - 1} = 1$ **and** $y_{C, p_C} = 0$ (a free $1 \to 0$ drop), so $(y_{C, p_C - 1} \lor \ell_{p_C} \lor \bar{y}_{C, p_C}) = (1 \lor \ell_{p_C} \lor 1) = 1$.
- For $p_C < t < q$: $p_C \le t < q \implies y_{C, t} = 0 \implies \bar{y}_{C, t} = 1$.
- For $t = q$: $\ell_q(\alpha) = 1$.
- For $q < t \le m$: $t - 1 \ge q \implies y_{C, t-1} = 1$.

Finally, $\beta^*_C(y_{C, i}) = 1$ for $r \le i < p_C$ and $\beta^*_C(y_{C, j}) = 0$ for $p_C \le j < q$ by definition. $\square$

### 3.3. Step 3: The Head-Oriented Resolution Projection $\mathrm{proj}_{\mathcal{T}}$

For any set of clauses $\widetilde{\mathcal{D}}$ over $(V_2, Y')$ and any clause $K = \bigvee_{v^b \in K} v^b$ over $V$, write
$$\widetilde{\mathcal{D}} \models_{\mathcal{T}} K[\oplus_2]$$
to mean that every assignment $(\alpha, \beta) \in \{0, 1\}^{V_2} \times \{0, 1\}^{Y'}$ satisfying $\mathcal{T}(\alpha, \beta) = 1$ and every clause $D \in \widetilde{\mathcal{D}}$ also satisfies $\bigvee_{v^b \in K} (v^b)[\oplus_2](\alpha) = 1$. We write $\widetilde{\mathcal{D}} \models_{\mathcal{T}}^{\mathrm{prec}} K[\oplus_2]$ (*precise implication*) if $\widetilde{\mathcal{D}} \models_{\mathcal{T}} K[\oplus_2]$ and $\widetilde{\mathcal{D}} \not\models_{\mathcal{T}} K'[\oplus_2]$ for every strict subclause $K' \subsetneq K$. Define the **head-oriented projection**:
$$\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}) \;:=\; \big\{ K \text{ over } V \;:\; \widetilde{\mathcal{D}} \models_{\mathcal{T}}^{\mathrm{prec}} K[\oplus_2] \big\}.$$

**Lemma 3 (Refutation Extraction via $\mathrm{proj}_{\mathcal{T}}$, cf. `LMCSsurvey.tex` Lemma `lem:projections-preserve-refutation`).** *Let $\widetilde{\pi}' = (\widetilde{\mathcal{D}}_0, \dots, \widetilde{\mathcal{D}}_\tau)$ be any semantic Resolution refutation of $\widetilde{F[\oplus_2]}'$ making $A$ axiom downloads, and set $\mathcal{C}_t := \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}_t)$. Then there exists a syntactic Resolution refutation $\pi$ of $F$ making at most $A$ axiom downloads such that*
$$\mathrm{VarSp}(\pi) \;\le\; \max_{1 \le t \le \tau} \big|\mathrm{Vars}(\mathcal{C}_{t-1} \cup \mathcal{C}_t)\big| \;\le\; 2 \max_{0 \le t \le \tau} |\mathrm{Vars}(\mathcal{C}_t)|.$$

*Proof.* We verify the four projection properties of `LMCSsurvey.tex` Definition `def:f-projection` and the transition construction of Lemma `lem:projections-preserve-refutation`:
1. **Nontriviality ($\mathcal{C}_0 = \emptyset$):** For any non-tautological clause $K$ over $V$, there exists $\alpha \in \{0, 1\}^{V_2}$ falsifying $K[\oplus_2]$. By Lemma 2(1), there exists $\beta \in \{0, 1\}^{Y'}$ with $\mathcal{T}(\alpha, \beta) = 1$, so $\emptyset \not\models_{\mathcal{T}} K[\oplus_2]$.
2. **Contradiction ($\bot \in \mathcal{C}_\tau$):** Since $\bot \in \widetilde{\mathcal{D}}_\tau$, $\widetilde{\mathcal{D}}_\tau$ is unsatisfiable, so $\widetilde{\mathcal{D}}_\tau \models_{\mathcal{T}}^{\mathrm{prec}} \bot[\oplus_2]$, hence $\bot \in \mathcal{C}_\tau$.
3. **Completeness & Monotonicity (Inferences and Erasures):** Whenever $\widetilde{\mathcal{D}} \models_{\mathcal{T}} K[\oplus_2]$, dropping literals from $K$ one by one yields a minimal subclause $K' \subseteq K$ with $K' \in \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})$, so $K$ is derivable from $\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})$ by weakening.
   - If $\widetilde{\mathcal{D}}_t = \widetilde{\mathcal{D}}_{t-1} \cup \{R\}$ is a semantic inference ($\widetilde{\mathcal{D}}_{t-1} \models R$), then $\mathcal{T} \land \widetilde{\mathcal{D}}_t \equiv \mathcal{T} \land \widetilde{\mathcal{D}}_{t-1}$, so $\mathcal{C}_t = \mathcal{C}_{t-1}$ (no-op).
   - If $\widetilde{\mathcal{D}}_t = \widetilde{\mathcal{D}}_{t-1} \setminus \{D\}$ is an erasure, then every $K \in \mathcal{C}_t$ satisfies $\widetilde{\mathcal{D}}_{t-1} \models_{\mathcal{T}} K[\oplus_2]$, hence is derivable from $\mathcal{C}_{t-1}$ by weakening; we derive all $K \in \mathcal{C}_t \setminus \mathcal{C}_{t-1}$ by weakening from $\mathcal{C}_{t-1}$ and then erase all clauses in $\mathcal{C}_{t-1} \setminus \mathcal{C}_t$. All intermediate variables lie in $\mathrm{Vars}(\mathcal{C}_{t-1} \cup \mathcal{C}_t)$.
4. **Incremental Soundness (Axiom Downloads):** Suppose $\widetilde{\mathcal{D}}_t = \widetilde{\mathcal{D}}_{t-1} \cup \{A\}$ where $A \in \widetilde{F[\oplus_2]}'$ is either an original clause $A \in P[\oplus_2]$ of width $\le 3$ (with $P \in F$) or a clause $A \in \widetilde{C}'$ for some wide clause $C \in P[\oplus_2]$ (with $P \in F$). Let $K \in \mathcal{C}_t \setminus \mathcal{C}_{t-1}$ be any clause not derivable by weakening from $\mathcal{C}_{t-1}$. We claim that for every literal $v^b \in P \setminus K$,
   $$\widetilde{\mathcal{D}}_{t-1} \models_{\mathcal{T}} (v^{1-b} \lor K)[\oplus_2].$$
   Indeed, let $(\alpha, \beta)$ satisfy $\mathcal{T} \land \widetilde{\mathcal{D}}_{t-1}$ and falsify $K[\oplus_2]$. Since $\widetilde{\mathcal{D}}_{t-1} \cup \{A\} \models_{\mathcal{T}} K[\oplus_2]$, $(\alpha, \beta)$ must falsify $A$. If $A \in P[\oplus_2]$ has width $\le 3$, then $\alpha$ falsifies $A \in P[\oplus_2]$; if $A \in \widetilde{C}'$, then by Lemma 2(2), $\alpha$ falsifies $C \in P[\oplus_2]$. In either case, $\alpha$ falsifies a clause of $P[\oplus_2]$, which implies $(v^b)[\oplus_2](\alpha) = 0$ — i.e., $(v^{1-b})[\oplus_2](\alpha) = 1$ — for every literal $v^b \in P$. This proves the claim.

   By completeness, for every $v^b \in P \setminus K$ there exists $K'_{v^b} \in \mathcal{C}_{t-1}$ with $K'_{v^b} \subseteq (v^{1-b} \lor K)$. Since $K$ is not derivable by weakening from $\mathcal{C}_{t-1}$, we cannot have $K'_{v^b} \subseteq K$, so $v^{1-b} \in K'_{v^b}$ and hence $v \in \mathrm{Vars}(\mathcal{C}_{t-1})$. Meanwhile, for every $v^b \in P \cap K$ we have $v \in \mathrm{Vars}(K) \subseteq \mathrm{Vars}(\mathcal{C}_t)$. Therefore $\mathrm{Vars}(P) \subseteq \mathrm{Vars}(\mathcal{C}_{t-1} \cup \mathcal{C}_t)$.

   To transition from $\mathcal{C}_{t-1}$ to $\mathcal{C}_t$ in syntactic Resolution:
   - If every $K \in \mathcal{C}_t \setminus \mathcal{C}_{t-1}$ is derivable by weakening from $\mathcal{C}_{t-1}$, derive them by weakening and erase $\mathcal{C}_{t-1} \setminus \mathcal{C}_t$ (0 axiom downloads).
   - Otherwise, download the single axiom $P \in F$, derive by weakening all $K \in \mathcal{C}_t \setminus \mathcal{C}_{t-1}$ derivable from $\mathcal{C}_{t-1} \cup \{P\}$, and for every remaining $K \in \mathcal{C}_t \setminus \mathcal{C}_{t-1}$, weaken $K'_{v^b} \in \mathcal{C}_{t-1}$ to $v^{1-b} \lor K$ for each $v^b \in P \setminus K$ and resolve sequentially with $P$ to derive $K$; finally erase all clauses not in $\mathcal{C}_t$.

   Every intermediate clause has all its variables inside $\mathrm{Vars}(\mathcal{C}_{t-1} \cup \mathcal{C}_t)$, and at most one axiom $P \in F$ is downloaded per axiom download in $\widetilde{\pi}'$. $\square$

### 3.4. Step 4: Degree-2 Space-Respecting Bound for $\mathrm{proj}_{\mathcal{T}}$

For a clause $D$ over $(V_2, Y')$, we assign to every literal $\lambda \in D$ two subsets of $V$: its **witness set** $\mathrm{Wit}(\lambda)$ and its **active set** $\mathrm{Act}(\lambda)$:
- **Original literal** $\lambda \in \{x_1, \bar{x}_1, x_2, \bar{x}_2\}$ ($x \in V$):
  $$\mathrm{Wit}(\lambda) := \{x\}, \qquad \mathrm{Act}(\lambda) := \{x\}.$$
- **Case 1** ($\lambda = y_{C, i}$ with $1 \le i < p_C$):
  $$\mathrm{Wit}(\lambda) := \mathrm{Vars}_V(\mathrm{Prefix}_i(C)), \qquad \mathrm{Act}(\lambda) := \mathrm{Wit}(\lambda).$$
- **Case 2** ($\lambda = \bar{y}_{C, i}$ with $1 \le i < p_C$):
  $$\mathrm{Wit}(\lambda) := \mathrm{Vars}_V(\mathrm{Suffix}_i(C)), \qquad \mathrm{Act}(\lambda) := \mathrm{Vars}(P_C).$$
- **Case 3** ($\lambda = \bar{y}_{C, i}$ with $p_C \le i \le m - 1$):
  $$\mathrm{Wit}(\lambda) := \mathrm{Vars}_V(\mathrm{Suffix}_i(C)), \qquad \mathrm{Act}(\lambda) := \mathrm{Wit}(\lambda).$$
- **Case 4** ($\lambda = y_{C, i}$ with $p_C \le i \le m - 1$):
  $$\mathrm{Wit}(\lambda) := \mathrm{Vars}_V(\mathrm{Prefix}_i(C)), \qquad \mathrm{Act}(\lambda) := \mathrm{Vars}(P_C).$$

Here, for a disjunction $E$ of literals over $V_2$, $\mathrm{Vars}_V(E) := \{x \in V : x_1 \text{ or } x_2 \text{ occurs in } E\}$. For a clause $D$ and clause set $\widetilde{\mathcal{D}}$, set $\mathrm{Act}(D) := \bigcup_{\lambda \in D} \mathrm{Act}(\lambda)$ and $\mathrm{Act}(\widetilde{\mathcal{D}}) := \bigcup_{D \in \widetilde{\mathcal{D}}} \mathrm{Act}(D)$.

Observe the **crucial head-membership property**:
- In **Case 2** ($i < p_C$), $p_C \in \{i + 1, \dots, m\}$, so $\ell_{p_C}$ appears in $\mathrm{Suffix}_i(C)$, and therefore $v_C = h(P_C) \in \mathrm{Wit}(\lambda)$.
- In **Case 4** ($i \ge p_C$), $p_C \in \{1, \dots, i\}$, so $\ell_{p_C}$ appears in $\mathrm{Prefix}_i(C)$, and therefore $v_C = h(P_C) \in \mathrm{Wit}(\lambda)$.
- In **Cases 1, 3, and original literals**, $\mathrm{Act}(\lambda) = \mathrm{Wit}(\lambda)$.

Consequently, for **every** literal $\lambda$,
$$\mathrm{Act}(\lambda) \;\subseteq\; \mathrm{HeadNbr}_F\big(\mathrm{Wit}(\lambda)\big). \tag{$\star$}$$

**Lemma 4 (Active-Set Inclusion / Claim B).** *For every finite set of clauses $\widetilde{\mathcal{D}}$ over $(V_2, Y')$,*
$$\mathrm{Vars}\big(\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})\big) \;\subseteq\; \mathrm{Act}(\widetilde{\mathcal{D}}).$$

*Proof.* Suppose for contradiction that there exist $K \in \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})$ and $x^b \in K$ with $x \in V \setminus \mathrm{Act}(\widetilde{\mathcal{D}})$. By precision of $K$, $\widetilde{\mathcal{D}} \not\models_{\mathcal{T}} (K \setminus \{x^b\})[\oplus_2]$, so there exists an assignment $(\alpha, \beta)$ satisfying $\mathcal{T} \land \widetilde{\mathcal{D}}$ and falsifying $(K \setminus \{x^b\})[\oplus_2]$ (hence satisfying $(x^b)[\oplus_2]$).

Define $\alpha' \in \{0, 1\}^{V_2}$ by flipping the single bit $x_1$ and leaving $x_2$ and all other variables of $V_2$ unchanged. Then $(x^b)[\oplus_2](\alpha') = 1 - (x^b)[\oplus_2](\alpha) = 0$, so $\alpha'$ falsifies all of $K[\oplus_2]$. We construct $\beta' \in \{0, 1\}^{Y'}$ independently on each wide clause $C \in \mathcal{W}$ such that $\mathcal{T}_C(\alpha', \beta'_C) = 1$ and every literal $\lambda$ appearing in $\widetilde{\mathcal{D}}$ that was true under $(\alpha, \beta)$ remains true under $(\alpha', \beta')$:
- **Original literals:** Since $x \notin \mathrm{Act}(\widetilde{\mathcal{D}})$, neither $x_1$ nor $x_2$ appears directly in any clause of $\widetilde{\mathcal{D}}$, so all original literals in $\widetilde{\mathcal{D}}$ keep identical truth values under $\alpha'$.
- **Wide clauses $C \in \mathcal{W}$ with $x \notin \mathrm{Vars}(P_C)$:** Since $\alpha'$ agrees with $\alpha$ on all variables of $C$, set $\beta'_C := \beta_C$. Then $\mathcal{T}_C(\alpha', \beta'_C) = \mathcal{T}_C(\alpha, \beta_C) = 1$, and all literals over $Y'_C$ retain their values.
- **Wide clauses $C \in \mathcal{W}$ with $x \in \mathrm{Vars}(P_C)$:** Since $x \notin \mathrm{Act}(\widetilde{\mathcal{D}})$ and every Case 2 or Case 4 literal over $Y'_C$ has $\mathrm{Act}(\lambda) = \mathrm{Vars}(P_C) \ni x$, **no Case 2 literal ($\bar{y}_{C, i}, i < p_C$) and no Case 4 literal ($y_{C, i}, i \ge p_C$) over $Y'_C$ appears in $\widetilde{\mathcal{D}}$**. Thus every literal over $Y'_C$ appearing in $\widetilde{\mathcal{D}}$ is either Case 1 ($y_{C, i}$ with $i < p_C$ and $x \notin \mathrm{Vars}_V(\mathrm{Prefix}_i(C))$) or Case 3 ($\bar{y}_{C, j}$ with $j \ge p_C$ and $x \notin \mathrm{Vars}_V(\mathrm{Suffix}_j(C))$). Let
  $$I^+ := \big\{ i < p_C : y_{C, i} \text{ occurs in } \widetilde{\mathcal{D}} \text{ and } \beta_C(y_{C, i}) = 1 \big\}, \qquad J^- := \big\{ j \ge p_C : \bar{y}_{C, j} \text{ occurs in } \widetilde{\mathcal{D}} \text{ and } \beta_C(y_{C, j}) = 0 \big\}.$$
  - If $I^+ = J^- = \emptyset$, choose any $\beta'_C$ satisfying $\mathcal{T}_C(\alpha', \beta'_C) = 1$ (Lemma 2(1)).
  - If $I^+ \neq \emptyset$, let $i_0 := \min(I^+) < p_C$. By Lemma 2(3), $\mathrm{Prefix}_{i_0}(C)(\alpha) = 1$, so $\ell_r(\alpha) = 1$ for some $1 \le r \le i_0$. Since $x \notin \mathrm{Vars}_V(\mathrm{Prefix}_{i_0}(C))$, we also have $\ell_r(\alpha') = 1$. If $J^- = \emptyset$, set $\beta'_C(y_{C, t}) := \mathbf{1}[t \ge r]$; by Lemma 2(3), $\mathcal{T}_C(\alpha', \beta'_C) = 1$ and $\beta'_C(y_{C, i}) = 1$ for all $i \in I^+$ (since $i \ge i_0 \ge r$).
  - If $I^+ = \emptyset$ and $J^- \neq \emptyset$, let $j_0 := \max(J^-) \ge p_C$. By Lemma 2(3), $\ell_q(\alpha) = 1$ for some $j_0 < q \le m$, and since $x \notin \mathrm{Vars}_V(\mathrm{Suffix}_{j_0}(C))$ we have $\ell_q(\alpha') = 1$. Setting $\beta'_C(y_{C, t}) := \mathbf{1}[t \ge q]$ yields $\mathcal{T}_C(\alpha', \beta'_C) = 1$ and $\beta'_C(y_{C, j}) = 0$ for all $j \in J^-$ (since $j \le j_0 < q$).
  - If $I^+ \neq \emptyset$ and $J^- \neq \emptyset$, we have $1 \le r \le i_0 < p_C \le j_0 < q \le m$ with $\ell_r(\alpha') = 1$ and $\ell_q(\alpha') = 1$. Set $\beta'_C := \beta^*_C$ from Lemma 2(4). Then $\mathcal{T}_C(\alpha', \beta'_C) = 1$, $\beta'_C(y_{C, i}) = 1$ for all $i \in I^+$ (as $r \le i_0 \le i < p_C$), and $\beta'_C(y_{C, j}) = 0$ for all $j \in J^-$ (as $p_C \le j \le j_0 < q$).

Hence $(\alpha', \beta')$ satisfies $\mathcal{T} \land \widetilde{\mathcal{D}}$ and falsifies $K[\oplus_2]$, contradicting $\widetilde{\mathcal{D}} \models_{\mathcal{T}} K[\oplus_2]$. $\square$

**Lemma 5 (Quadratic Space-Respecting Bound / Claim A).** *For every set of clauses $\widetilde{\mathcal{D}}$ over $(V_2, Y')$ of size $|\widetilde{\mathcal{D}}| = s \ge 1$,*
$$\big|\mathrm{Vars}\big(\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})\big)\big| \;\le\; k \big(1 + (k - 1) d_{\mathrm{head}}\big) \cdot s(s - 1).$$

*Proof.* First reduce $\widetilde{\mathcal{D}}$ to a minimal subset $\widetilde{\mathcal{D}}' \subseteq \widetilde{\mathcal{D}}$ with the same projection: as long as there exists a clause $D \in \widetilde{\mathcal{D}}$ such that $\widetilde{\mathcal{D}} \setminus \{D\} \models_{\mathcal{T}} K[\oplus_2]$ for every $K \in \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})$, delete $D$. Deleting such a $D$ leaves $\mathrm{proj}_{\mathcal{T}}$ unchanged: every $K \in \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})$ remains implied by $\widetilde{\mathcal{D}} \setminus \{D\}$ and remains minimal (since $\widetilde{\mathcal{D}} \setminus \{D\} \subseteq \widetilde{\mathcal{D}}$), and conversely any $L \in \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}} \setminus \{D\})$ is implied by $\widetilde{\mathcal{D}}$, so it contains some $K \in \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})$ which is already implied by $\widetilde{\mathcal{D}} \setminus \{D\}$, forcing $L = K$.

Let $\widetilde{\mathcal{D}}' \subseteq \widetilde{\mathcal{D}}$ be the resulting reduced set of size $s' := |\widetilde{\mathcal{D}}'| \le s$. Then $\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}') = \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})$, and for **every** clause $D \in \widetilde{\mathcal{D}}'$, there exists a clause $K_D \in \mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}')$ such that
$$\widetilde{\mathcal{D}}' \setminus \{D\} \;\not\models_{\mathcal{T}}\; K_D[\oplus_2].$$

Fix any $D \in \widetilde{\mathcal{D}}'$, and choose an assignment $(\alpha, \beta)$ satisfying $\mathcal{T} \land (\widetilde{\mathcal{D}}' \setminus \{D\})$ and falsifying $K_D[\oplus_2]$. For each of the $s' - 1$ clauses $D' \in \widetilde{\mathcal{D}}' \setminus \{D\}$, fix one literal $\lambda_{D'} \in D'$ satisfied by $(\alpha, \beta)$. Define:
- $\mathcal{C}_{\min}(D) := \{ C' \in \mathcal{W} : \lambda_{D'} \text{ is an auxiliary literal over } Y'_{C'} \text{ for some } D' \in \widetilde{\mathcal{D}}' \setminus \{D\} \}$,
- $U_{\min}(D) := \{ x \in V : \lambda_{D'} \text{ is an original literal of } x \text{ for some } D' \} \;\cup\; \bigcup_{C' \in \mathcal{C}_{\min}(D)} \mathrm{Vars}(P_{C'})$.

Since $|\mathrm{Vars}(P_{C'})| \le k$ for every $C' \in \mathcal{W}$, we have $|\mathcal{C}_{\min}(D)| \le s' - 1$ and
$$|U_{\min}(D)| \;\le\; k(s' - 1).$$

**Claim:** *For every literal $\lambda \in D$, either $\lambda$ is an auxiliary literal over $Y'_C$ with $C \in \mathcal{C}_{\min}(D)$ (in which case $\mathrm{Act}(\lambda) \subseteq \mathrm{Vars}(P_C) \subseteq U_{\min}(D)$), or $\mathrm{Wit}(\lambda) \subseteq U_{\min}(D)$.*

*Proof of Claim.* Suppose for contradiction that $\lambda \in D$ violates the claim: either $\lambda$ is an original literal over some $x \in V \setminus U_{\min}(D)$, or $\lambda$ is an auxiliary literal over $Y'_C$ with $C \notin \mathcal{C}_{\min}(D)$ and there exists $x \in \mathrm{Wit}(\lambda) \setminus U_{\min}(D)$. We construct $(\alpha', \beta')$ from $(\alpha, \beta)$ by modifying $\alpha$ **only** on $\{x_1, x_2\}$ and modifying $\beta$ **only** outside $\mathcal{C}_{\min}(D)$:
- If $\lambda$ is an original literal over $x_1$ or $x_2$: set that single variable of $x$ to satisfy $\lambda$, and set the other variable of $x$ so that $(x^b)[\oplus_2](\alpha') = 0$ if $x^b \in K_D$ (possible because $\oplus_2$ is $1$-non-authoritarian: fixing one input leaves $x_1 \oplus x_2$ undetermined!). Keep $\beta'_{C'} := \beta_{C'}$ for all $C' \in \mathcal{C}_{\min}(D)$, and choose $\beta'_{C''}$ arbitrarily satisfying $\mathcal{T}_{C''}(\alpha', \beta'_{C''}) = 1$ for all $C'' \notin \mathcal{C}_{\min}(D)$ (Lemma 2(1)).
- If $\lambda = y_{C, i}$ ($1 \le i \le m - 1$) with $C \notin \mathcal{C}_{\min}(D)$ and $x \in \mathrm{Vars}_V(\mathrm{Prefix}_i(C)) \setminus U_{\min}(D)$: pick a literal $\ell_r$ of $\mathrm{Prefix}_i(C)$ ($1 \le r \le i$) over $x_1$ or $x_2$. Set that single variable of $x$ so that $\ell_r(\alpha') = 1$, and set the other variable of $x$ so that $(x^b)[\oplus_2](\alpha') = 0$ if $x^b \in K_D$. Set $\beta'_C(y_{C, t}) := \mathbf{1}[t \ge r]$. Since $\ell_r(\alpha') = 1$, we have $C(\alpha') = 1$, $\mathcal{T}_C(\alpha', \beta'_C) = 1$ (as verified in Lemma 2(1)), and $\beta'_C(y_{C, i}) = 1$ (since $i \ge r$), so $\lambda$ is satisfied! Keep $\beta'_{C'} := \beta_{C'}$ for all $C' \in \mathcal{C}_{\min}(D)$ (note $C' \neq C$), and choose any $\beta'_{C''}$ satisfying $\mathcal{T}_{C''}(\alpha', \beta'_{C''}) = 1$ for all $C'' \notin \mathcal{C}_{\min}(D) \cup \{C\}$.
- If $\lambda = \bar{y}_{C, i}$ ($1 \le i \le m - 1$) with $C \notin \mathcal{C}_{\min}(D)$ and $x \in \mathrm{Vars}_V(\mathrm{Suffix}_i(C)) \setminus U_{\min}(D)$: pick $\ell_r$ of $\mathrm{Suffix}_i(C)$ ($i + 1 \le r \le m$) over $x_1$ or $x_2$, set it so $\ell_r(\alpha') = 1$, set the other variable of $x$ to falsify $K_D[\oplus_2]$, and set $\beta'_C(y_{C, t}) := \mathbf{1}[t \ge r]$. Then $\mathcal{T}_C(\alpha', \beta'_C) = 1$ and $\beta'_C(y_{C, i}) = 0$ (since $i < r$), so $\bar{y}_{C, i}$ is satisfied! Keep $\beta'_{C'} := \beta_{C'}$ for $C' \in \mathcal{C}_{\min}(D)$ and re-choose $\beta'_{C''}$ for $C'' \notin \mathcal{C}_{\min}(D) \cup \{C\}$.

Now verify $(\alpha', \beta')$:
1. Since $x \notin U_{\min}(D)$, $\alpha'$ agrees with $\alpha$ on all variables of $U_{\min}(D)$ — hence on every original literal $\lambda_{D'}$ and on every wide clause $C' \in \mathcal{C}_{\min}(D)$. Since $\beta'_{C'} = \beta_{C'}$ for all $C' \in \mathcal{C}_{\min}(D)$, we have $\mathcal{T}_{C'}(\alpha', \beta'_{C'}) = \mathcal{T}_{C'}(\alpha, \beta_{C'}) = 1$ and $\lambda_{D'}(\alpha', \beta') = \lambda_{D'}(\alpha, \beta) = 1$ for every $D' \in \widetilde{\mathcal{D}}' \setminus \{D\}$.
2. By construction, $\mathcal{T}_{C''}(\alpha', \beta'_{C''}) = 1$ for all $C'' \notin \mathcal{C}_{\min}(D)$, and $\lambda(\alpha', \beta') = 1$ (so $D$ is satisfied).
3. On $K_D[\oplus_2]$: every vertex $v \in \mathrm{Vars}(K_D) \setminus \{x\}$ is untouched, and $x$ (if in $\mathrm{Vars}(K_D)$) falsifies $x^b[\oplus_2]$.

Thus $(\alpha', \beta')$ satisfies $\mathcal{T} \land \widetilde{\mathcal{D}}'$ and falsifies $K_D[\oplus_2]$, contradicting $\widetilde{\mathcal{D}}' \models_{\mathcal{T}} K_D[\oplus_2]$. This proves the Claim.

By the Claim together with ($\star$), for every literal $\lambda \in D$ we have $\mathrm{Act}(\lambda) \subseteq \mathrm{HeadNbr}_F(U_{\min}(D))$, so
$$|\mathrm{Act}(D)| \;\le\; \big|\mathrm{HeadNbr}_F(U_{\min}(D))\big| \;\le\; H_{\max} \cdot |U_{\min}(D)| \;\le\; k H_{\max} (s' - 1).$$
Finally, by Lemma 4 and a union bound over all $s' \le s$ clauses $D \in \widetilde{\mathcal{D}}'$,
$$\big|\mathrm{Vars}\big(\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})\big)\big| \;=\; \big|\mathrm{Vars}\big(\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}')\big)\big| \;\le\; |\mathrm{Act}(\widetilde{\mathcal{D}}')| \;\le\; \sum_{D \in \widetilde{\mathcal{D}}'} |\mathrm{Act}(D)| \;\le\; k H_{\max} \cdot s(s - 1). \quad \square$$

### 3.5. Step 5: Completing Theorem 1 and Corollaries 1.1–1.2

*Proof of Theorem 1.* Given any semantic Resolution refutation $\widetilde{\pi}$ of $\widetilde{F[\oplus_2]}$ in clause space $s$ and length $L$ (making $A \le L$ axiom downloads), Lemma 1 gives a semantic refutation $\widetilde{\pi}'$ of $\widetilde{F[\oplus_2]}'$ in clause space $\le s$ making at most $L$ axiom downloads. Applying Lemma 3 and Lemma 5 yields a syntactic Resolution refutation $\pi$ of $F$ making at most $L$ axiom downloads with
$$\mathrm{VarSp}(\pi) \;\le\; 2 \max_{0 \le t \le \tau} \big|\mathrm{Vars}(\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}_t))\big| \;\le\; 2 k H_{\max} \cdot s(s - 1) \;\le\; 2 k \big(1 + (k - 1) d_{\mathrm{head}}\big) \cdot s(s - 1). \quad \square$$

*Proof of Corollary 1.1.* For $F = \mathrm{Peb}_G$ on any DAG $G$ of maximum in-degree $\ell \ge 1$ and arbitrary out-degree, $k = \ell + 1$ and $H_{\max} \le \ell + 1$, so $2 k H_{\max} \le 2(\ell + 1)^2$. By Ben-Sasson (2009) / `BN11` (Theorem 2.11), every syntactic Resolution refutation $\pi$ of $\mathrm{Peb}_G$ satisfies $\mathrm{VarSp}(\pi) \ge \mathrm{BW\text{-}Peb}(G) - 1$. Thus $2(\ell + 1)^2 s(s - 1) \ge \mathrm{BW\text{-}Peb}(G) - 1$. Completing the square $(s - \frac{1}{2})^2 = s(s - 1) + \frac{1}{4} > s(s - 1)$ gives
$$s \;>\; \sqrt{\frac{\mathrm{BW\text{-}Peb}(G) - 1}{2(\ell + 1)^2}} + \frac{1}{2}.$$
Setting $\ell = 2$ gives $2(\ell + 1)^2 = 18$, hence $\mathrm{Sp}(\widetilde{\mathrm{Peb}_G[\oplus_2]}) > \sqrt{(\mathrm{BW\text{-}Peb}(G) - 1)/18} + \frac{1}{2} = \Omega(\sqrt{\mathrm{BW\text{-}Peb}(G)})$. $\square$

*Proof of Corollary 1.2.* Each of the four `BN08`/`BN11` / `LMCSsurvey.tex` theorems cited in Corollary 1.2 (`th:length-space-separation`, `th:tradeoffs-informal-quadratic`, `th:tradeoffs-informal-super-constant`, and `th:robust-trade-off-LT-informal`) proceeds via `th:generic-subst-thm` by lower-bounding the number of axiom downloads required by any syntactic Resolution refutation $\pi$ of $\mathrm{Peb}_{G_n}$ with variable space $\mathrm{VarSp}(\pi) \le S_{\mathrm{lb}}$ while admitting a Resolution refutation of $\mathrm{Peb}_{G_n}[\oplus_2]$ in clause space $S_{\mathrm{ub}}$. Upper bounds on $\mathrm{Peb}_{G_n}[\oplus_2]$ transfer to $\widetilde{\mathrm{Peb}_{G_n}[\oplus_2]}$ with $O(1)$ factor overhead in length and $+2$ additive overhead in clause space (deriving each wide axiom on demand in space $+2$). By Theorem 1 (with $k = 3, H_{\max} \le 3$, so $2 k H_{\max} \le 18$), any semantic Resolution refutation of $\widetilde{\mathrm{Peb}_{G_n}[\oplus_2]}$ in length $L$ and clause space $s \le \sqrt{S_{\mathrm{lb}} / 18}$ yields a syntactic Resolution refutation of $\mathrm{Peb}_{G_n}$ in variable space $\le S_{\mathrm{lb}}$ making at most $L$ axiom downloads, directly lifting the length lower bound. Non-vacuity ($S_{\mathrm{ub}} + 2 \ll \sqrt{S_{\mathrm{lb}} / 18}$) holds in all four regimes (mirroring the degree-$d$ $\mathrm{Res}(k)$ bullets in `LMCSsurvey.tex` with $d = 2$): (1) for `GT78`, $L = O(n)$ and $s = \Omega(\sqrt{n / \log n})$ unconditionally; (2) for `th:tradeoffs-informal-quadratic`, $S_{\mathrm{ub}} = O(1) \ll \sqrt{S_{\mathrm{lb}}} = o(n^{1/4})$; (3) for `th:tradeoffs-informal-super-constant`, $S_{\mathrm{ub}} = O(f(n))$ and $\sqrt{S_{\mathrm{lb}}} = \Theta((n / f(n)^2)^{1/6 - \epsilon})$, which satisfies $f(n) \ll \sqrt{S_{\mathrm{lb}}}$ whenever $f(n) = o(n^{1/8 - \epsilon})$; and (4) for `th:robust-trade-off-LT-informal`, $S_{\mathrm{ub}} = O(\log^2 n) \ll o(\sqrt{n / \log n}) = \sqrt{S_{\mathrm{lb}}}$. $\square$

---

## 4. Proof of Theorem 2: Exact Tree-Like Space Preservation and Universal Length-Space Bound

Let $F$ be **any** unsatisfiable CNF formula (arbitrary clause widths, no weight constraints, arbitrary literal orderings) with $\bot \notin F$.

### 4.1. Part (a): Exact Tree-Like Clause-Space Equivalence

Recall the exact decision-tree characterization of tree-like clause space (Esteban–Torán 2003). For any unsatisfiable CNF $H$ with $\bot \notin H$, $\mathrm{Search}(H)$ is the total search problem: given $\alpha \in \{0, 1\}^{\mathrm{Vars}(H)}$, output a clause $C \in H$ falsified by $\alpha$. The *Strahler number* (Horton–Strahler register number) $\mathrm{Strahler}(T)$ of a binary decision tree $T$ is defined inductively by $\mathrm{Strahler}(\text{leaf}) = 0$, and for an internal node $u$ with children $u_0, u_1$:
$$\mathrm{Strahler}(u) \;:=\; \begin{cases} \mathrm{Strahler}(u_0) + 1 & \text{if } \mathrm{Strahler}(u_0) = \mathrm{Strahler}(u_1), \\ \max\{\mathrm{Strahler}(u_0), \mathrm{Strahler}(u_1)\} & \text{if } \mathrm{Strahler}(u_0) \neq \mathrm{Strahler}(u_1). \end{cases}$$
Under the additive configuration rule of `def:sequential-refutation` (where inferring $R$ from $C_1, C_2$ holds $\{C_1, C_2, R\}$ simultaneously before erasing $C_1, C_2$), an easy induction on the tree shows that a binary Resolution tree $T$ with $\ge 1$ internal node has minimum tree-like clause space $\mathrm{TreeSp}(T) = \mathrm{Strahler}(T) + 2$, and the standard bijection between tree-like Resolution refutations and decision trees for $\mathrm{Search}(H)$ yields
$$\mathrm{TreeSp}(H) \;=\; \min_{T \text{ solves } \mathrm{Search}(H)} \mathrm{Strahler}(T) + 2.$$
Moreover, by the Prover–Delayer game of Pudlák–Impagliazzo (2000) / Esteban–Torán (2003), $\min_T \mathrm{Strahler}(T)$ equals the game value $\mathrm{PD}(H)$ (the minimax number of points scored by Delayer before a clause of $H$ is falsified, where on each variable query $v$ by Prover, Delayer either sets $v \in \{0, 1\}$ for $0$ points or delegates the choice of $v \in \{0, 1\}$ to Prover for $1$ point).

**Theorem 2(a).** *For every unsatisfiable CNF formula $F$ with $\bot \notin F$,*
$$\mathrm{TreeSp}(F) \;\le\; \mathrm{TreeSp}(\widetilde{F}) \;\le\; \mathrm{TreeSp}(F) + 2.$$
*(The exact same lower bound $\mathrm{TreeSp}(F) \le \mathrm{TreeSp}(\widetilde{F}_{\min})$ holds for the minimal extension $\widetilde{F}_{\min}$.)*

*Proof.*
**Upper bound ($\mathrm{TreeSp}(\widetilde{F}) \le \mathrm{TreeSp}(F) + 2$):** In any tree-like Resolution refutation $\pi$ of $F$ in clause space $s$, whenever $\pi$ downloads a wide axiom $C = \ell_1 \lor \dots \lor \ell_m \in F$ into a configuration $\mathcal{C}$ of size $r \le s - 1$, we can derive $C$ tree-like from $\widetilde{C}$ in place while holding $\mathcal{C}$ using at most $r + 3 \le s + 2$ clauses (start with $\bar{y}_{C, 0}$, iteratively download $(y_{C, i-1} \lor \ell_i \lor \bar{y}_{C, i})$, resolve to $(\ell_1 \lor \dots \lor \ell_i \lor \bar{y}_{C, i})$, erase the two premises, and finally resolve with $y_{C, m}$). Thus $\mathrm{TreeSp}(\widetilde{F}) \le \mathrm{TreeSp}(F) + 2$.

**Lower bound ($\mathrm{TreeSp}(F) \le \mathrm{TreeSp}(\widetilde{F})$):** By the exact Strahler identity above, it suffices to take **any** decision tree $\widetilde{T}$ solving $\mathrm{Search}(\widetilde{F})$ and construct a decision tree $T$ solving $\mathrm{Search}(F)$ with $\mathrm{Strahler}(T) \le \mathrm{Strahler}(\widetilde{T})$.

Let $\mathcal{W}(F)$ denote the set of wide clauses ($m_C = |C| > 3$) of $F$, each ordered as $C = (\ell_{C, 1}, \dots, \ell_{C, m_C})$. We define a recursive procedure $\mathrm{Convert}(u, \rho, I)$ taking:
- a node $u$ of $\widetilde{T}$ (with $s(u) := \mathrm{Strahler}(u)$),
- a partial truth assignment $\rho$ on $\mathrm{Vars}(F)$,
- a state map $I$ assigning to each $C \in \mathcal{W}(F)$ either:
  - `SAT`$(j)$ for some $j \in \{1, \dots, m_C\}$ with $\rho(\ell_{C, j}) = 1$, or
  - an interval $(a_C, b_C)$ with $1 \le a_C \le b_C \le m_C$ such that $\rho$ satisfies **no** literal of $C$ and $\rho(\ell_{C, r}) = 0$ for all $r \in \{1, \dots, a_C - 1\} \cup \{b_C + 1, \dots, m_C\}$.

Every pair $(\rho, I)$ induces a partial assignment $\widetilde{\rho} = \widetilde{\rho}(\rho, I)$ on $\mathrm{Vars}(\widetilde{F})$ extending $\rho$ by:
- if $I(C) = \text{SAT}(j)$, set $\widetilde{\rho}(y_{C, r}) := \mathbf{1}[r \ge j]$ for all $r \in \{0, \dots, m_C\}$;
- if $I(C) = (a_C, b_C)$, set $\widetilde{\rho}(y_{C, r}) := 0$ for $0 \le r < a_C$, $\widetilde{\rho}(y_{C, r}) := 1$ for $b_C \le r \le m_C$, and leave $y_{C, r}$ unassigned for $a_C \le r < b_C$.

**Invariant:** *Every assignment along the path from the root of $\widetilde{T}$ to $u$ is consistent with (contained in) $\widetilde{\rho}(\rho, I)$.*

At the root of $\widetilde{T}$, we invoke $\mathrm{Convert}(\mathrm{root}(\widetilde{T}), \emptyset, I_0)$ where $I_0(C) := (1, m_C)$ for every $C \in \mathcal{W}(F)$ (the invariant holds vacuously since the path is empty). Whenever $\rho$ is extended to $\rho' = \rho \cup \{x \mapsto b\}$, we define the updated state $I' = \mathrm{Update}(\rho', I)$ by changing $I(C) = (a_C, b_C)$ to $\text{SAT}(j)$ whenever $\rho'$ satisfies some literal $\ell_{C, j}$ of $C$ (and leaving $I(C)$ unchanged otherwise). Note crucially that because $\rho$ already falsified all $\ell_{C, r}$ outside $[a_C, b_C]$ and $x \notin \mathrm{dom}(\rho)$, any newly satisfied index $j$ must satisfy $a_C \le j \le b_C$; hence for $r < a_C \le j$ we have $\mathbf{1}[r \ge j] = 0 = \widetilde{\rho}(y_{C, r})$ and for $r \ge b_C \ge j$ we have $\mathbf{1}[r \ge j] = 1 = \widetilde{\rho}(y_{C, r})$, so **$\widetilde{\rho}(\rho', I')$ always extends $\widetilde{\rho}(\rho, I)$**.

We verify by structural induction on $u$ that $\mathrm{Convert}(u, \rho, I)$ returns a valid decision tree solving $\mathrm{Search}(F|_{\rho})$ with $\mathrm{Strahler}(\mathrm{Convert}(u, \rho, I)) \le s(u)$:

- **Base case ($u$ is a leaf of $\widetilde{T}$ labeled by a clause $D \in \widetilde{F}$):** By the invariant, $\widetilde{\rho}$ falsifies $D$.
  - If $D \in F$ (width $\le 3$), then $\rho$ falsifies $D$; return leaf $D$ (Strahler $0 = s(u)$).
  - If $D \in \widetilde{C}$ for some $C \in \mathcal{W}(F)$:
    - We cannot have $I(C) = \text{SAT}(j)$, because $\widetilde{\rho}$ satisfies every clause of $\widetilde{C}$ (as $\widetilde{\rho}(y_{C, 0}) = 0$, $\widetilde{\rho}(y_{C, m_C}) = 1$, and for $t < j, t = j, t > j$ the clause $(y_{C, t-1} \lor \ell_{C, t} \lor \bar{y}_{C, t})$ is satisfied by $\bar{y}_{C, t}, \ell_{C, j}, y_{C, t-1}$ respectively).
    - Thus $I(C) = (a_C, b_C)$ with $1 \le a_C \le b_C \le m_C$. Since $0 < a_C$ and $m_C \ge b_C$, $\widetilde{\rho}$ satisfies both $\bar{y}_{C, 0}$ and $y_{C, m_C}$, so $D$ must be $(y_{C, r-1} \lor \ell_{C, r} \lor \bar{y}_{C, r})$ for some $r \in \{1, \dots, m_C\}$. For $\widetilde{\rho}$ to falsify $D$, we must have $\widetilde{\rho}(y_{C, r-1}) = 0$ (hence $r - 1 < a_C$, i.e. $r \le a_C$), $\widetilde{\rho}(y_{C, r}) = 1$ (hence $r \ge b_C$), and $\rho(\ell_{C, r}) = 0$. Since $a_C \le b_C \le r \le a_C$, we obtain $a_C = b_C = r$. Because $\rho$ already falsifies all $\ell_{C, t}$ for $t \neq r$ and also falsifies $\ell_{C, r}$, **$\rho$ falsifies all of $C \in F$**. Return leaf $C$ (Strahler $0 = s(u)$).

- **Inductive case 1 ($u$ queries an original variable $x \in \mathrm{Vars}(F)$ with children $u_0, u_1$):**
  - If $x \in \mathrm{dom}(\rho)$, recurse directly on $\mathrm{Convert}(u_{\rho(x)}, \rho, I)$ (Strahler $\le s(u_{\rho(x)}) \le s(u)$).
  - If $x \notin \mathrm{dom}(\rho)$, query $x$ with $0$-branch $\mathrm{Convert}(u_0, \rho \cup \{x \mapsto 0\}, \mathrm{Update}(\rho \cup \{x \mapsto 0\}, I))$ and $1$-branch $\mathrm{Convert}(u_1, \rho \cup \{x \mapsto 1\}, \mathrm{Update}(\rho \cup \{x \mapsto 1\}, I))$. The invariant is preserved on both branches, and the Strahler number is at most $\mathrm{comb}(s(u_0), s(u_1)) = s(u)$.

- **Inductive case 2 ($u$ queries an auxiliary variable $y_{C, k}$ with children $u_0, u_1$, Strahler numbers $s_0 := s(u_0), s_1 := s(u_1)$):**
  - If $y_{C, k} \in \mathrm{dom}(\widetilde{\rho})$, let $b := \widetilde{\rho}(y_{C, k})$ and recurse directly on $\mathrm{Convert}(u_b, \rho, I)$ (Strahler $\le s_b \le s(u)$).
  - Otherwise $I(C) = (a_C, b_C)$ and $a_C \le k < b_C$.
    - **Subcase 2a ($s_0 \ge s_1$):** Iterate through $r = a_C, a_C + 1, \dots, k$ sequentially, maintaining $(\rho', I')$:
      - If $\ell_{C, r}$ is already falsified by $\rho'$, skip to $r + 1$.
      - If $\ell_{C, r}$ is already satisfied by $\rho'$ (possible only if $C$ contained complementary literals), set $I'(C) := \text{SAT}(r)$ (then $\widetilde{\rho}'(y_{C, k}) = 1$ since $r \le k$) and recurse on $\mathrm{Convert}(u_1, \rho', I')$.
      - Otherwise query the variable $x = \mathrm{var}(\ell_{C, r})$:
        - On the branch making $\ell_{C, r} = 1$: update $(\rho_{\text{true}}, I_{\text{true}})$ (in particular $I_{\text{true}}(C) = \text{SAT}(r)$, so $\widetilde{\rho}_{\text{true}}(y_{C, k}) = 1$) and recurse on $\mathrm{Convert}(u_1, \rho_{\text{true}}, I_{\text{true}})$, which has Strahler $\le s_1$.
        - On the branch making $\ell_{C, r} = 0$: update $(\rho_{\text{false}}, I_{\text{false}})$ and continue the loop to $r + 1$.
      - If the loop finishes past $k$ (so all $\ell_{C, a_C}, \dots, \ell_{C, k}$ are falsified by $\rho'$): set $I'(C) := (k + 1, b_C)$ (valid since $k + 1 \le b_C$, and extending $\widetilde{\rho}$ with $\widetilde{\rho}'(y_{C, t}) = 0$ for $a_C \le t \le k$, in particular $\widetilde{\rho}'(y_{C, k}) = 0$!), and recurse on $\mathrm{Convert}(u_0, \rho', I')$, which has Strahler $\le s_0$.

      *Strahler bound for Subcase 2a:* The loop produces a spine of $q \ge 0$ query nodes whose bottom exit has Strahler $\le s_0$ and whose side branches all have Strahler $\le s_1$.
      - If $q = 0$, the Strahler number is $\le s_0 \le s(u)$.
      - If $q \ge 1$ and $s_0 > s_1$, then at every spine node $\mathrm{comb}(\le s_0, \le s_1) \le s_0 = s(u)$ by bottom-up induction.
      - If $q \ge 1$ and $s_0 = s_1$, then the bottom spine node has Strahler $\le \mathrm{comb}(s_0, s_0) = s_0 + 1$, and every higher spine node has $\mathrm{comb}(\le s_0 + 1, \le s_0) \le s_0 + 1 = s(u)$.
    - **Subcase 2b ($s_1 > s_0$):** Completely symmetric, iterating through $r = k + 1, \dots, b_C$:
      - On any branch where $\ell_{C, r} = 1$, set $I_{\text{true}}(C) := \text{SAT}(r)$ (giving $\widetilde{\rho}_{\text{true}}(y_{C, k}) = 0$ since $k < r$) and recurse on $\mathrm{Convert}(u_0, \rho_{\text{true}}, I_{\text{true}})$ (Strahler $\le s_0 < s_1$).
      - If all $\ell_{C, k+1}, \dots, \ell_{C, b_C}$ are falsified, set $I'(C) := (a_C, k)$ (valid since $a_C \le k$, giving $\widetilde{\rho}'(y_{C, k}) = 1$) and recurse on $\mathrm{Convert}(u_1, \rho', I')$ (Strahler $\le s_1$).
      - Since $s_0 < s_1$, every spine node has Strahler $\le \mathrm{comb}(s_1, s_0) = s_1 = s(u)$.

This completes the induction and proves $\mathrm{TreeSp}(F) \le \mathrm{TreeSp}(\widetilde{F})$. (For $\widetilde{F}_{\min}$, simply note that each variable $y_{C, k}$ of $\widetilde{F}_{\min}$ satisfies $2 \le k \le m_C - 2$, and every leaf of $\widetilde{C}_{\min}$ is falsified by $\widetilde{\rho}$ only when $\rho$ falsifies all of $C$.) $\square$

### 4.2. Part (b): Exact Space-3 Characterization

**Theorem 2(b).** *For every unsatisfiable CNF formula $F$ with $\bot \notin F$, in syntactic Resolution clause space $\mathrm{Sp}$,*
$$\mathrm{Sp}(F) = 3 \;\Longleftrightarrow\; \mathrm{Sp}(\widetilde{F}) = 3.$$

*Proof.* First observe that for any unsatisfiable CNF $H$ with $\bot \notin H$, **$\mathrm{Sp}(H) = 3 \iff \mathrm{TreeSp}(H) = 3$** (equivalently, $H$ has a linear input Resolution refutation). Clearly $\mathrm{TreeSp}(H) = 3 \implies \mathrm{Sp}(H) = 3$ (as $\bot \notin H$ forces $\mathrm{Sp}(H) \ge 3$ under `def:sequential-refutation`). Conversely, let $\pi = (\mathcal{C}_0, \dots, \mathcal{C}_\tau)$ be a shortest syntactic Resolution refutation of $H$ without weakening in clause space $3$. Every resolution step adds a new non-tautological clause $R = A \lor B \notin \mathcal{C}_{t-1}$ from $\{C_1, C_2\} = \mathcal{C}_{t-1}$ where $C_1 = A \lor x$ and $C_2 = B \lor \bar{x}$, giving $\mathcal{C}_t = \{C_1, C_2, R\}$. To perform any subsequent resolution step (which requires two premises plus one free slot for the resolvent), at least one clause must first be erased. However, $C_1 = A \lor x$ and $R = A \lor B$ cannot resolve on any variable (since $x \notin A \cup B$ and no literal of $A$ can have its complement in $B$ without making $R$ tautological); symmetrically $C_2$ and $R$ cannot resolve, and resolving $C_1, C_2$ merely repeats $R$. Hence before the next productive resolution step, $\pi$ must erase down to a single clause and download an axiom $A' \in H$. By minimality of $\pi$, no derived clause is ever discarded unused after being produced, so every clause is used as a premise at most once before erasure — i.e., $\pi$ is a tree-like (in fact, linear input) refutation in space $3$.

Now we prove both directions of Theorem 2(b):
- ($\Leftarrow$) If $\mathrm{Sp}(\widetilde{F}) = 3$, then by the equivalence above $\mathrm{TreeSp}(\widetilde{F}) = 3$, so by Theorem 2(a), $3 \le \mathrm{Sp}(F) \le \mathrm{TreeSp}(F) \le \mathrm{TreeSp}(\widetilde{F}) = 3$, hence $\mathrm{Sp}(F) = 3$.
- ($\Rightarrow$) Suppose $\mathrm{Sp}(F) = 3$, so $F$ has a linear input refutation $C_0, C_1, \dots, C_r = \bot$ where $C_0 \in F$ and each $C_t$ is the resolvent of $C_{t-1}$ and an axiom $A_t \in F$. We simulate this refutation in $\widetilde{F}$ in **exact clause space $3$**:
  - At the start, if $C_0 \in F$ is a wide clause $\ell_1 \lor \dots \lor \ell_m$, reconstruct $C_0$ from $\widetilde{C}_0$ in space $3$ ($\{\bar{y}_0\} \to \{\ell_1 \lor \bar{y}_1\} \to \dots \to \{C_0\}$).
  - At step $t$, memory holds the single clause $\{C_{t-1}\}$. If $A_t \in F$ has width $\le 3$, download $A_t$, resolve with $C_{t-1}$ to get $C_t$ (space $3$), and erase $C_{t-1}, A_t$. If $A_t = \ell_1 \lor \dots \lor \ell_m$ is wide and resolves with $C_{t-1} = D \lor \bar{\ell}_j$ on $\ell_j$:
    1. Download $(y_{j-1} \lor \ell_j \lor \bar{y}_j)$ (space $2$), resolve with $D \lor \bar{\ell}_j$ on $\ell_j$ to get $D \lor y_{j-1} \lor \bar{y}_j$ (space $3$), and erase the two premises (space $1$).
    2. Sweep leftward for $i = j - 1, j - 2, \dots, 1$: download $(y_{i-1} \lor \ell_i \lor \bar{y}_i)$, resolve on $y_i$ (space $3$), erase premises (space $1$); then download $\bar{y}_0$, resolve on $y_0$ (space $3$), erase premises to obtain $\{D \lor \ell_1 \lor \dots \lor \ell_{j-1} \lor \bar{y}_j\}$ (space $1$).
    3. Sweep rightward for $i = j + 1, \dots, m$: download $(y_{i-1} \lor \ell_i \lor \bar{y}_i)$, resolve on $y_{i-1}$ (space $3$), erase premises (space $1$); finally download $y_m$, resolve on $y_m$ (space $3$), erase premises to obtain $\{D \lor \ell_1 \lor \dots \lor \ell_{j-1} \lor \ell_{j+1} \lor \dots \lor \ell_m\} = \{C_t\}$ (space $1$).
    (If $D$ already shares a literal with $\bar{\ell}_i$ for some $i \neq j$, that cannot occur because $C_t = D \lor (A_t \setminus \{\ell_j\})$ is non-tautological!)
  Thus $\mathrm{Sp}(\widetilde{F}) = 3$. $\square$

### 4.3. Part (c): Universal Savitch Length-Space Lower Bound

**Theorem 2(c).** *Let $F$ be any unsatisfiable CNF formula with $\bot \notin F$. For every semantic (hence syntactic) Resolution refutation $\widetilde{\pi} = (\widetilde{\mathcal{C}}_0, \dots, \widetilde{\mathcal{C}}_\tau)$ of $\widetilde{F}$ in clause space $s = \mathrm{Sp}(\widetilde{\pi})$ and $\tau \ge 1$ steps,*
$$\mathrm{Sp}(F) \;\le\; \mathrm{TreeSp}(F) \;\le\; \mathrm{TreeSp}(\widetilde{F}) \;\le\; s \lceil \log_2 \tau \rceil + 2.$$

*Proof.* By Theorem 2(a) and the exact identity $\mathrm{TreeSp}(\widetilde{F}) = \mathrm{PD}(\widetilde{F}) + 2$, it suffices to show that $\mathrm{PD}(\widetilde{F}) \le s \lceil \log_2 \tau \rceil$ (cf. Král 2004 / Torán–Wörz 2019; we give a direct self-contained proof that works verbatim even for semantic Resolution).

We prove by induction on $d \ge 0$ that for all indices $0 \le a < b \le \tau$ with $b - a \le 2^d$ and every current partial assignment $\rho$ on $\mathrm{Vars}(\widetilde{F})$ that **satisfies every clause in $\widetilde{\mathcal{C}}_a$** and **falsifies at least one clause in $\widetilde{\mathcal{C}}_b$**, Prover has a strategy from $\rho$ to reach a falsified axiom of $\widetilde{F}$ while letting Delayer score at most $s \cdot d$ additional points.

- **Base case ($d = 0$, so $b = a + 1$):** Every clause in $\widetilde{\mathcal{C}}_a$ is satisfied by $\rho$, while some clause $C \in \widetilde{\mathcal{C}}_{a+1}$ is falsified by $\rho$. Since $\widetilde{\mathcal{C}}_{a+1}$ follows from $\widetilde{\mathcal{C}}_a$ by one step:
  - Erasure ($\widetilde{\mathcal{C}}_{a+1} \subseteq \widetilde{\mathcal{C}}_a$) is impossible because $\rho$ satisfies every clause of $\widetilde{\mathcal{C}}_a$.
  - Semantic inference ($\widetilde{\mathcal{C}}_a \models C$) is impossible because any total assignment extending $\rho$ satisfies $\widetilde{\mathcal{C}}_a$ and falsifies $C$.
  - Therefore $C \in \widetilde{F}$ is a downloaded axiom falsified by $\rho$. The game ends immediately with $0 = s \cdot 0$ additional points.

- **Inductive step ($d \ge 1$, $b - a \le 2^d$):** If $b - a = 1$, the base case already ends with $0 \le s d$ points; thus we may assume $b - a \ge 2$. Let $m := \lfloor (a + b) / 2 \rfloor$, so $a < m < b$ strictly, $m - a \le 2^{d-1}$, and $b - m \le 2^{d-1}$. Let $\widetilde{\mathcal{C}}_m = \{C_1, \dots, C_r\}$ ($r \le s$). Prover evaluates $C_1, \dots, C_r$ sequentially:
  - For clause $C_j$: if $C_j$ is already satisfied by the current partial assignment, advance to $C_{j+1}$ ($0$ points). Otherwise, query the unassigned literals $\ell \in C_j$ one by one:
    - If Delayer sets $\ell = 1$ ($0$ points), $C_j$ is satisfied; advance to $C_{j+1}$.
    - If Delayer delegates $\mathrm{var}(\ell)$ to Prover ($1$ point), Prover sets $\ell = 1$; $C_j$ is satisfied; advance to $C_{j+1}$.
    - If Delayer sets $\ell = 0$ ($0$ points), continue to the next unassigned literal of $C_j$.
  - If all literals of some $C_j \in \widetilde{\mathcal{C}}_m$ become $0$, then $C_j \in \widetilde{\mathcal{C}}_m$ is falsified while Delayer scored at most $j - 1 \le s - 1 < s$ points in this evaluation; Prover stops evaluating $\widetilde{\mathcal{C}}_m$ and invokes the induction hypothesis on $[a, m]$ (total additional points $\le s + s(d - 1) = s d$).
  - Otherwise, every clause $C_1, \dots, C_r \in \widetilde{\mathcal{C}}_m$ is satisfied while Delayer scored at most $r \le s$ points (at most $1$ point per clause!); Prover invokes the induction hypothesis on $[m, b]$ (total additional points $\le s + s(d - 1) = s d$).

Applying the claim to $[0, \tau]$ with $\rho = \emptyset$ (vacuously satisfying $\widetilde{\mathcal{C}}_0 = \emptyset$ and falsifying $\bot \in \widetilde{\mathcal{C}}_\tau$) gives $\mathrm{PD}(\widetilde{F}) \le s \lceil \log_2 \tau \rceil$, completing the proof. $\square$

---

## 5. Proposition 3 (Necessity of Head Orientation) and Proposition 4

### 5.1. Proposition 3: Why Unoriented $\mathcal{T}^{\mathrm{free}}$ Fails on High-Fan-Out DAGs

Define the naive unoriented relation $\mathcal{T}^{\mathrm{free}}_C(\alpha, \beta_C) \equiv (C(\alpha) \implies \widetilde{C}'(\alpha, \beta_C))$ (leaving $\beta_C$ completely unconstrained when $C(\alpha) = 0$) and $\mathcal{T}^{\mathrm{free}} := \bigwedge_{C \in \mathcal{W}} \mathcal{T}^{\mathrm{free}}_C$. Although $\mathrm{proj}_{\mathcal{T}^{\mathrm{free}}}$ satisfies all four axioms of Lemma 3 (nontriviality, contradiction, completeness/monotonicity, and incremental soundness), it is **not** space-respecting independently of out-degree $\Delta$:

**Proposition 3.** *For every integer $t \ge 1$, there exist a fan-in-$2$ DAG $G$ of out-degree $t$, literal orderings of $\mathrm{Peb}_G[\oplus_2]$, and:*
1. *a $5$-clause configuration $\widetilde{\mathcal{D}}_5$ over $\mathrm{Vars}(\widetilde{\mathrm{Peb}_G[\oplus_2]}')$ such that $\big|\mathrm{Vars}(\mathrm{proj}_{\mathcal{T}^{\mathrm{free}}}(\widetilde{\mathcal{D}}_5))\big| \ge t$;*
2. *a $3$-clause configuration $\widetilde{\mathcal{D}}_3$ over $\mathrm{Vars}(\widetilde{\mathrm{Peb}_G[\oplus_2]}')$ such that $\big|\mathrm{Vars}(\mathrm{proj}_{\mathcal{T}^{\mathrm{free}}}(\widetilde{\mathcal{D}}_3))\big| \ge 2t$.*

*By contrast, under the head-oriented relation $\mathcal{T} = \bigwedge_C \mathcal{T}^{(p_C)}_C$ of Section 3.2, Lemma 5 forces $|\mathrm{Vars}(\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}_5))| \le 180$ (in fact $0$ on $\widetilde{\mathcal{D}}_5$!) and $|\mathrm{Vars}(\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}_3))| \le 54$ regardless of $t$.*

*Proof.*
*(1)* Let vertices $u, w$ be common parents of $t$ distinct children $v^{(1)}, \dots, v^{(t)}$. For each $r \in [t]$, order two of the pebbling clauses of $v^{(r)}$ as
$$C_r^{(0)} = (v^{(r)}_1, v^{(r)}_2, u_1, \bar{u}_2, w_1, \bar{w}_2), \qquad C_r^{(1)} = (\bar{v}^{(r)}_1, \bar{v}^{(r)}_2, u_1, \bar{u}_2, w_1, \bar{w}_2).$$
Set $\widetilde{\mathcal{D}}_5 := \{ \bar{u}_1, \; u_2, \; \bar{w}_1, \; w_2, \; D \}$ where $D := \bigvee_{r=1}^{t} (\bar{y}_{C_r^{(0)}, 2} \lor \bar{y}_{C_r^{(1)}, 2})$. Any $(\alpha, \beta)$ satisfying $\mathcal{T}^{\mathrm{free}} \land \widetilde{\mathcal{D}}_5$ has $u = (0, 1)$ and $w = (0, 1)$, falsifying $\mathrm{Suffix}_2(C_r^{(c)}) = (u_1 \lor \bar{u}_2 \lor w_1 \lor \bar{w}_2)$ for every $r \in [t]$ and $c \in \{0, 1\}$. Under $\mathcal{T}^{\mathrm{free}}$, $\bar{y}_{C_r^{(c)}, 2} = 1$ is then possible if and only if $C_r^{(c)}(\alpha) = 0$, i.e. $v^{(r)} = (c, c)$. Thus $\mathcal{T}^{\mathrm{free}} \land \widetilde{\mathcal{D}}_5$ is satisfied by $\alpha$ (for some $\beta$) iff $u=(0,1), w=(0,1)$ and $\exists r \in [t]$ with $v^{(r)}_1 \oplus v^{(r)}_2 = 0$. Hence $\bigvee_{r=1}^t \bar{v}^{(r)} \in \mathrm{proj}_{\mathcal{T}^{\mathrm{free}}}(\widetilde{\mathcal{D}}_5)$ (precision: flipping any single $v^{(r)}$ to $(0, 0)$ while keeping all other $v^{(r')} = (0, 1)$ satisfies $D$). Under $\mathcal{T}^{(p_C)}_C$, however, $p_C = 1 \le 2$, so every $\bar{y}_{C_r^{(c)}, 2}$ is Case 3 (zero Type-B behavior!), forcing $\bar{y}_{C_r^{(c)}, 2} = 0$ identically when $u=(0,1), w=(0,1)$, so $\mathcal{T} \land \widetilde{\mathcal{D}}_5 \models \bot$ and $\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}}_5) = \{\bot\}$ has $0$ variables!

*(2)* Let vertex $u$ have $t$ distinct children $v^{(1)}, \dots, v^{(t)}$ with distinct co-parents $w^{(1)}, \dots, w^{(t)}$. Order the four clauses of $v^{(r)}$ with $u$-part $(u_1 \lor \bar{u}_2)$ as $C_r^{(b, c)} = (v^{(r), c}_1, v^{(r), c}_2, w^{(r), b}_1, w^{(r), 1-b}_2, u_1, \bar{u}_2)$ for $(b, c) \in \{0, 1\}^2$, and set $\widetilde{\mathcal{D}}_3 := \{ \bar{u}_1, u_2, \bigvee_{r=1}^t \bigvee_{b, c \in \{0,1\}} \bar{y}_{C_r^{(b, c)}, 4} \}$. Under $\mathcal{T}^{\mathrm{free}}$, $u = (0, 1)$ falsifies all suffixes $(u_1 \lor \bar{u}_2)$, so $\widetilde{\mathcal{D}}_3$ forces $\bigvee_{r=1}^t (X_{w^{(r)}} = 1 \land X_{v^{(r)}} = 0)$, precisely projecting all $2^t$ clauses $\bigvee_{r=1}^t \ell_r$ ($\ell_r \in \{w^{(r)}, \bar{v}^{(r)}\}$) over $2t$ variables. Under $\mathcal{T}^{(p_C)}_C$, $p_C = 1 \le 4$ again eliminates Type-B behavior on $\bar{y}_{C_r^{(b, c)}, 4}$ completely. $\square$

### 5.2. Proposition 4: Minimal vs. Canonical Extensions and Constant-Width Lower Bound

**Proposition 4.** *For every unsatisfiable CNF formula $F$:*
1. $\mathrm{Sp}(\widetilde{F}_{\min}) \;\le\; \mathrm{Sp}(\widetilde{F}) \;\le\; \mathrm{Sp}(\widetilde{F}_{\min}) + 2.$
2. *If $F$ is a $k$-CNF ($k \ge 3$), then $W(F \vdash \bot) \;\le\; (k - 1)\big(W(\widetilde{F} \vdash \bot) + 1\big) \;\le\; (k - 1)\big(\mathrm{Sp}(\widetilde{F}) + 3\big)$.*

*Proof.*
*(1)* Applying the single-literal substitution $\sigma_{\min}$ setting $y_{C, 0} \mapsto 0$, $y_{C, m} \mapsto 1$, $y_{C, 1} \mapsto \ell_1$, $y_{C, m-1} \mapsto \bar{\ell}_m$ to any Resolution refutation $\widetilde{\pi}$ of $\widetilde{F}$ maps every clause to a single clause (or $\top$, dropped), every axiom of $\widetilde{C}$ to either $\top$ or an axiom of $\widetilde{C}_{\min}$, and every resolution step to a resolution step or weakening, preserving clause space $\le \mathrm{Sp}(\widetilde{\pi})$. Conversely, every clause of $\widetilde{C}_{\min}$ is derivable from $\widetilde{C}$ in space $3$ ($\bar{y}_0, (y_0 \lor \ell_1 \lor \bar{y}_1), (y_1 \lor \ell_2 \lor \bar{y}_2) \vdash (\ell_1 \lor \ell_2 \lor \bar{y}_2)$), adding at most $+2$ clauses to any refutation of $\widetilde{F}_{\min}$.

*(2)* Let $\widetilde{\pi}$ be a width-$w$ syntactic Resolution refutation of $\widetilde{F}$ (with $w \le \mathrm{Sp}(\widetilde{F}) + 2$ by Atserias–Dalmau 2008 since $\widetilde{F}$ is a $3$-CNF). First apply $\rho_0$ ($y_{C, 0} \mapsto 0, y_{C, m} \mapsto 1$) to obtain a width-$\le w$ refutation $\widetilde{\pi}'$ of $\widetilde{F}'$, in which every auxiliary variable $y_{C, i}$ satisfies $1 \le i \le m - 1 \le k - 1$. Next apply the Boolean substitution $\rho(y_{C, i}) := \ell_1 \lor \dots \lor \ell_i$ to every clause $D$ in $\widetilde{\pi}'$: each positive literal $y_{C, i}$ expands to a disjunction of $i \le k - 1$ literals, and each negative literal $\bar{y}_{C, i}$ expands to a term $\bar{\ell}_1 \land \dots \land \bar{\ell}_i$ of width $i \le k - 1$. Distributing $\lor$ over $\land$ turns $\rho(D)$ into a set of clauses $\mathrm{CNF}(\rho(D))$ in which every clause has width at most $(k - 1) W(D) \le (k - 1) w$ (each positive $y_{C, i}$ contributes $\le k - 1$ literals; each negative $\bar{y}_{C, i}$ and each original literal contributes $1$ literal). Every axiom of $\widetilde{C}'$ except $(y_{C, m-1} \lor \ell_m)$ becomes $\top$, while $(y_{C, m-1} \lor \ell_m)$ maps to $C \in F$.

For any resolution step $A \lor x, B \lor \bar{x} \vdash A \lor B$ in $\widetilde{\pi}'$ with $W(A \lor B) \le w$, let $E \in \mathrm{CNF}(\rho(A \lor B))$ be any non-tautological target clause (which picks one literal from each negated auxiliary term $\bar{y}_{C', j} \in A \cup B$ and includes all expanded positive literals and original literals of $A \cup B$). Using the same per-term choices on $A$ and $B$ yields $E_A \in \mathrm{CNF}(\rho(A))$ and $E_B \in \mathrm{CNF}(\rho(B))$ with $E_A \cup E_B = E$ and $W(E) \le (k - 1) W(A \lor B) \le (k - 1)w$:
- If $x \in \mathrm{Vars}(F)$ is an original variable: if $x \in E$ (either $x \in E_A$ or $x \in E_B$), then $E_A \cup \{x\} \subseteq E$ is non-tautological (since $E$ is non-tautological), lies in $\mathrm{CNF}(\rho(A \lor x))$, and derives $E$ by weakening; symmetrically, if $\bar{x} \in E$, then $E_B \cup \{\bar{x}\} \subseteq E$ lies in $\mathrm{CNF}(\rho(B \lor \bar{x}))$ and derives $E$ by weakening. Otherwise $x, \bar{x} \notin E$, so $E_A \cup \{x\} \in \mathrm{CNF}(\rho(A \lor x))$ and $E_B \cup \{\bar{x}\} \in \mathrm{CNF}(\rho(B \lor \bar{x}))$ are both non-tautological and resolve on $x$ directly to $E_A \cup E_B = E$ in width $\le (k - 1)w + 1 \le (k - 1)(w + 1)$.
- If $x = y_{C, i}$ ($1 \le i \le k - 1$): if $\bar{\ell}_r \in E$ ($= E_A \cup E_B$) for some $r \in \{1, \dots, i\}$, then $E_B \cup \{\bar{\ell}_r\} \subseteq E$ is non-tautological (since $E$ is non-tautological), lies in $\mathrm{CNF}(\rho(B \lor \bar{y}_{C, i}))$, and derives $E$ by weakening. Otherwise, $\bar{\ell}_r \notin E$ for **all** $r \in \{1, \dots, i\}$, so $E_A \cup \{\ell_1, \dots, \ell_i\} \in \mathrm{CNF}(\rho(A \lor y_{C, i}))$ is non-tautological and no $\bar{\ell}_{r'}$ lies in $E_B$. Resolving $E_A \cup \{\ell_1, \dots, \ell_i\}$ sequentially with $E_B \cup \{\bar{\ell}_r\} \in \mathrm{CNF}(\rho(B \lor \bar{y}_{C, i}))$ for every $r \in \{1, \dots, i\}$ with $\ell_r \notin E$ (skipping any $r$ with $\ell_r \in E$, since $\ell_r$ is already in $E$!) produces zero tautologies (as $E_A \cup E_B = E$ is non-tautological and every $\bar{\ell}_s \notin E$), keeps all intermediate clauses as subclauses of $E \cup \{\ell_1, \dots, \ell_i\}$ of width at most $(k - 1)w + i \le (k - 1)(w + 1)$, and ends at a subclause of $E$ (literally $E$ if at least one $\ell_r \notin E$, or $E_A \subseteq E$ if every $\ell_r \in E$), yielding $E$ by weakening.

Thus $W(F \vdash \bot) \le (k - 1)(w + 1) \le (k - 1)(\mathrm{Sp}(\widetilde{F}) + 3)$. $\square$

---

## 6. Verification Summary (`verify.py`)

The standalone, pure-stdlib, zero-float, zero-`ast.Div` verification script [`verify.py`](verify.py) independently checks:
1. **Suite 0 (AST Self-Audit):** Verifies pure stdlib imports, zero float literals/calls, and zero `ast.Div` operators.
2. **Suite 1 (Exhaustive Check of Lemma 2 on $\mathcal{T}_C$):** Exhaustively checks ALL $6! = 720$ literal orderings of width-$6$ $\mathrm{Peb}_G[\oplus_2]$ clauses, ALL $4! = 24$ orderings of width-$4$ clauses, and ALL $5! = 120$ orderings of width-$5$ clauses (for both $\widetilde{C}'$ and $\widetilde{C}_{\min}$), verifying universal satisfiability, exact boundary soundness, Case 1/Case 3 characterizations, and Lemma 2(4)'s free $1 \to 0$ drop reconstruction across every truth assignment $\alpha$ and cut pair $(i_0, j_0)$.
3. **Suite 2 (End-to-End Verification of Lemmas 4–5 and Proposition 3):** Computes exact truth-table projections $\mathrm{proj}_{\mathcal{T}}(\widetilde{\mathcal{D}})$ and $\mathrm{proj}_{\mathcal{T}^{\mathrm{free}}}(\widetilde{\mathcal{D}})$ on high-fan-out DAGs (verifying both the $5$-clause and $3$-clause counterexamples to $\mathcal{T}^{\mathrm{free}}$ and their exact neutralization under $\mathcal{T}$), and verifies Lemmas 4 and 5 across randomized clause configurations on fan-in-$2$ DAGs.
4. **Suite 3 (Constructive Verification of Theorem 2(a)–(b)):** Runs exact minimum-Strahler DP on $\widetilde{F}_{\min}$ and $\widetilde{F}$ for `Peb_ch2[XOR2]`, a 4-variable wide MUS with full Nordström extension (`f_full_test`), and $25$ random wide MUSes, executes the constructive converter $\mathrm{Convert}(u, \rho, I)$, and exhaustively verifies on all $2^n$ assignments that the output decision tree solves $\mathrm{Search}(F)$ with $\mathrm{Strahler}(T) \le \mathrm{Strahler}(\widetilde{T})$; also verifies the exact zero-overhead Space-3 simulation of Theorem 2(b) on wide linear-input refutations.
5. **Suite 4 (Exhaustive Minimax Verification of Theorem 2(c)):** Executes Prover's Savitch midpoint strategy on concrete configurational Resolution refutations of extended $3$-CNFs and exhaustively maximizes over all Delayer strategies to verify $\mathrm{PD}(\widetilde{F}) \le s \lceil \log_2 \tau \rceil$.
6. **Suite 5 (Verification of Proposition 4):** Syntactically checks the literal-substitution reduction $\widetilde{F} \to \widetilde{F}_{\min}$ for $m = 4, 5, 6$ and all five edge cases (including tautology avoidance on $A = (5), B = (\bar{1}, \bar{2})$ and $\ell_r \in E_A \setminus E_B$ skipping) of the width-bounded expansion $\rho$.
