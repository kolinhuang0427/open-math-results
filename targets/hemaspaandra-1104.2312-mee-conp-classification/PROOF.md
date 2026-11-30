# $\Sigma_2^p$-Completeness of Minimum Equivalent Expression for Finite Clausal Constraint Languages (`MEE(\Gamma_{k-CNF})`, $k \ge 3$)

## 1. Problem Statement and Primary Source

- **Primary source:** Edith Hemaspaandra and Henning Schnoor, *"Minimization for Generalized Boolean Formulas"*, `arXiv:1104.2312v1` (`minimization_TR.tex`, submitted 2011-04-12; full version of *Proceedings of the Twenty-Second International Joint Conference on Artificial Intelligence (IJCAI 2011)*, Vol. 1, pp. 566–571, `DOI:10.5591/978-1-57735-516-8/IJCAI11-102`).
- **Exact definitions (`minimization_TR.tex` §3, lines 350–354, 385–400, 565, 703):**
  - A *constraint language* $\Gamma$ is a finite set of non-empty finitary Boolean relations.
  - A *$\Gamma$-clause* is an expression $R(x_1, \dots, x_r)$ where $R \in \Gamma$ has arity $r$ and $x_1, \dots, x_r$ are Boolean variables (not necessarily distinct; variable identification is explicitly allowed, e.g., lines 389, 565, 703).
  - A *$\Gamma$-formula* is a conjunction of $\Gamma$-clauses.
  - The decision problem $\mathrm{MEE}(\Gamma)$ asks: given a $\Gamma$-formula $\varphi$ and a natural number $K$, does there exist a $\Gamma$-formula $\psi$ with **at most $K$ clauses** such that $\psi \equiv \varphi$?
  - A relation $R$ of arity $r$ is *irreducible* (`L385–387`) if every conjunction of Boolean constraint clauses equivalent to $R(x_1,\dots,x_r)$ contains a clause of arity at least $r$. By Example 3.3(1) (`L395–400`), every disjunction of $r$ literals on $r$ distinct variables is irreducible.
  - The dual constraint language $\overline{\Gamma}$ is obtained by exchanging $0$ and $1$ in every tuple of every relation in $\Gamma$; by Proposition 3.1 (`L358–360`), $\mathrm{MEE}(\Gamma) \equiv_m^{\log} \mathrm{MEE}(\overline{\Gamma})$.
- **Verbatim open question (`minimization_TR.tex` §4, *Conclusion and Open Questions*, line 740; §6 in the *IJCAI 2011* proceedings):**

  > *"Open questions include the exact classification of the $\mathrm{coNP}$-hard cases. It is likely that most of them are $\mathrm{NP}$-hard as well. It would be very interesting to determine whether some of these are actually $\Sigma_2^p$-complete (this does not follow directly from the $\Sigma_2^p$-completeness of the minimization problem for CNF formulas [Uma01], since our constraint languages $\Gamma$ and bases $B$ are finite)."*

---

## 2. Main Results

For nonnegative integers $a, b$ with $a + b \ge 1$, let $R_{a,b}$ denote the $(a+b)$-ary clausal Boolean relation
$$R_{a,b}(x_1, \dots, x_a, y_1, \dots, y_b) \;\equiv\; (x_1 \lor \dots \lor x_a \lor \bar{y}_1 \lor \dots \lor \bar{y}_b).$$
A constraint language $\Gamma$ is *clausal* if every relation $R \in \Gamma$ is expressible (up to variable permutation) as $R_{a,b}$ for some $a, b$ (i.e., a single disjunction of literals). We say that $\Gamma$ *single-clause expresses* a relation $S(u_1, \dots, u_d)$ if there exists $R \in \Gamma$ of arity $r$ and a map $\pi : \{1,\dots,r\} \to \{1,\dots,d\}$ such that $R(u_{\pi(1)}, \dots, u_{\pi(r)}) \equiv S(u_1, \dots, u_d)$.

Define the two dual 3-relation irreducible ternary clausal constraint languages:
$$\Gamma_3^{\min} \;:=\; \{R_{2,1},\; R_{1,2},\; R_{0,3}\}, \qquad \overline{\Gamma_3^{\min}} \;=\; \{R_{1,2},\; R_{2,1},\; R_{3,0}\}.$$

### Theorem 1 ($\Sigma_2^p$-Completeness for Finite Clausal Constraint Languages)
Let $\Gamma$ be any finite clausal constraint language that single-clause expresses either $\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$ or $\overline{\Gamma_3^{\min}} = \{R_{1,2}, R_{2,1}, R_{3,0}\}$. Then $\mathrm{MEE}(\Gamma)$ is **$\Sigma_2^p$-complete** under linear-size logspace (hence polynomial-time) many-one reductions.

### Corollary 1 (Fixed-Width $k$-CNF and $k$-DNF Minimization, $k \ge 3$)
For every fixed integer $k \ge 3$, let $\Gamma_{k\text{-}\mathrm{CNF}} := \{R_{a,b} : a + b = k\}$ be the finite irreducible non-Schaefer constraint language of all $k$-literal clauses (classified as $\mathrm{coNP}$-hard in Hemaspaandra–Schnoor 2011). Then $\mathrm{MEE}(\Gamma_{k\text{-}\mathrm{CNF}})$—and equivalently, fixed-width $k$-DNF minimization by term count—is **$\Sigma_2^p$-complete** under logspace many-one reductions.

*Proof of Corollary 1 from Theorem 1:* For any $k \ge 3$, $\Gamma_{k\text{-}\mathrm{CNF}}$ is finite and clausal, and single-clause expresses $R_{2,1}, R_{1,2}, R_{0,3}$ via variable identification (repeating the final literal $k - 2$ times: e.g., $R_{2, k-2}(x, y, z, \dots, z) \equiv R_{2,1}(x, y, z)$, $R_{1, k-1}(x, y, z, \dots, z) \equiv R_{1,2}(x, y, z)$, and $R_{0, k}(x, y, z, \dots, z) \equiv R_{0,3}(x, y, z)$). Apply Theorem 1. $\square$

### Corollary 2 (0-Valid / 1-Valid Minimal Irreducible Languages with Tractable SAT)
For $\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$ (and dually $\overline{\Gamma_3^{\min}}$), every relation is irreducible (Example 3.3(1) of Hemaspaandra–Schnoor 2011) and $0$-valid (so $\mathrm{SAT}(\Gamma_3^{\min}) \in \mathrm{P}$ trivially via the all-$0$ assignment), yet $\mathrm{MEE}(\Gamma_3^{\min})$ is **$\Sigma_2^p$-complete** even without unit literals or constants.

> **Remark on scope and related literature.** This settles affirmatively and directly the flagship open question of Hemaspaandra–Schnoor (2011, line 740) for finite constraint languages $\Gamma$, bypassing the unbounded-width barrier of Umans (2001) via a width-$\le 3$ singleton-isolation gadget and a 4-term width-$3$ clause-splitting gadget whose lower bound holds even against arbitrary unbounded-width DNFs. For *unrestricted* full-basis propositional formulas $\{\top,\bot,\neg,\land,\lor\}$, Buchfuhrer–Umans (*JCSS* 2011) proved $\Sigma_2^p$-completeness under Turing reductions and Jaakkola (`arXiv:2610.34516v1`, Oct 2026) recently proved $\Sigma_2^p$-completeness under many-one reductions; non-clausal non-Schaefer constraint languages $\Gamma$ and restricted Post bases $B$ (such as $\{\land,\lor\}$ and $\{\mathrm{maj}\}$) remain open facets of the full classification.

---

## 3. Preliminary Lemmas

### Lemma 1 ($\Sigma_2^p$ Membership and Clausal-to-DNF Lower Bound Transfer)
1. For every finite constraint language $\Gamma$, $\mathrm{MEE}(\Gamma) \in \Sigma_2^p$.
2. Let $\Gamma$ be a finite clausal constraint language, and let $\varphi$ be a **satisfiable** $\Gamma$-formula on variable set $V = \mathrm{VAR}(\varphi)$, with dual DNF $D := \neg \varphi$ (where negating each clause of $\varphi$ yields a conjunction of literals). If $\psi$ is any $\Gamma$-formula (possibly introducing fresh variables outside $V$, repeating variables inside clauses, or containing tautological clauses) with $s$ clauses such that $\psi \equiv \varphi$, then there exists an unrestricted DNF formula $D'$ over $V$ with **at most $s$ terms** such that $D' \equiv D$.

*Proof.*
1. Let $r_{\max} = \max_{R \in \Gamma} \mathrm{arity}(R)$. Given $(\varphi, K)$, if $K \ge |\varphi|$ (the number of clauses in $\varphi$), immediately accept. Otherwise $K < |\varphi|$. Since any $\Gamma$-formula $\psi$ with at most $K$ clauses mentions at most $r_{\max} K$ variables outside $\mathrm{VAR}(\varphi)$, up to renaming those fresh variables into a canonical pool $\{w_1, \dots, w_{r_{\max} K}\}$, any witness $\psi$ has bit-length $O(K r_{\max} \log(|\mathrm{VAR}(\varphi)| + r_{\max} K)) = \mathrm{poly}(|\varphi|)$. Checking $\forall \alpha : (\mathrm{VAR}(\varphi) \cup \mathrm{VAR}(\psi)) \to \{0,1\},\; \psi(\alpha) = \varphi(\alpha)$ lies in $\mathrm{coNP}$. Hence $\mathrm{MEE}(\Gamma) \in \Sigma_2^p$.
2. Suppose $\Gamma$ is clausal and $\psi = \bigwedge_{c=1}^s C_c \equiv \varphi$, where each $C_c$ is a single disjunction of literals over $V \cup W$ ($W := \mathrm{VAR}(\psi) \setminus V$). Fix all variables $w \in W$ to $0$, obtaining $\psi|_{W=0} = \bigwedge_{c=1}^s (C_c|_{W=0})$. Since $\varphi$ does not depend on $W$ and $\psi \equiv \varphi$ on all assignments to $V \cup W$, we have $\psi|_{W=0} \equiv \varphi$ as Boolean functions on $V$.
   For each $c \in \{1, \dots, s\}$, simplify $C_c|_{W=0}$ by standard Boolean laws:
   - If $C_c|_{W=0}$ contains a literal $\bar{w}$ ($w \in W$, evaluated to $1$) or complementary literals $x, \bar{x}$ ($x \in V$), then $C_c|_{W=0} \equiv \top$; delete it.
   - Notice $C_c|_{W=0}$ cannot simplify to $\bot$ (the empty disjunction), because otherwise $\psi|_{W=0} \equiv \bot$, contradicting the hypothesis that $\varphi$ is satisfiable.
   - Otherwise, removing false literals $w \in W$ and duplicate occurrences of identical literals leaves a non-empty disjunction $\widetilde{C}_c$ of distinct literals over $V$.
   Negating $\bigwedge \widetilde{C}_c \equiv \varphi$ by De Morgan's law yields a DNF $D' := \bigvee \neg \widetilde{C}_c$ over $V$ with at most $s$ terms and $D' \equiv \neg \varphi = D$. $\square$

### Lemma 2 (Essential Implicant Criterion)
Let $D : \{0,1\}^N \to \{0,1\}$ be any Boolean function, and let $T = \ell_1 \land \dots \land \ell_d$ be a conjunction of literals on distinct variables $v_1, \dots, v_d$ such that $T \implies D$. Suppose there exists an assignment $p \in \{0,1\}^N$ satisfying:
1. $T(p) = 1$ (hence $D(p) = 1$), and
2. For every $a \in \{1, \dots, d\}$, the neighbor $p^{\oplus v_a}$ obtained by flipping coordinate $v_a$ satisfies $D(p^{\oplus v_a}) = 0$.

Then **every** implicant $T'$ of $D$ (of arbitrary width!) with $T'(p) = 1$ contains every literal $\ell_1, \dots, \ell_d$ (hence $T' \implies T$). Consequently, in any DNF $D' \equiv D$ of arbitrary width, there is a term $T' \in D'$ with $T'(p) = 1$ and $T' \implies T$.

*Proof.* Let $T'$ be any implicant of $D$ with $T'(p) = 1$. Suppose for contradiction that $T'$ omits the literal $\ell_a$ for some $a \in \{1, \dots, d\}$. Since $T'(p) = 1$, $T'$ cannot contain $\bar{\ell}_a$ either; thus $v_a$ does not appear in $T'$. Therefore $T'(p^{\oplus v_a}) = T'(p) = 1$. Since $T' \implies D$, this implies $D(p^{\oplus v_a}) = 1$, contradicting (2). Hence $T'$ contains all of $\ell_1, \dots, \ell_d$, so $T' \implies T$. Finally, since $D'(p) = D(p) = 1$, some term $T' \in D'$ must satisfy $T'(p) = 1$. $\square$

---

## 4. The Linear-Size Reduction from `3-DNF-QSAT_2`

Let `3-DNF-QSAT_2` be the canonical $\Sigma_2^p$-complete language consisting of all tuples $(\alpha, v, \Phi)$ where $\alpha = (\alpha_1, \dots, \alpha_p)$ ($p \ge 1$), $v = (v_1, \dots, v_q)$ ($q \ge 1$), and
$$\Phi(\alpha, v) \;=\; \bigvee_{j=1}^m (\ell_{j,1} \land \ell_{j,2} \land \ell_{j,3}) \qquad (m \ge 1)$$
is a $3$-DNF over $\{\alpha_1, \dots, \alpha_p, v_1, \dots, v_q\}$ such that
$$\exists \alpha \in \{0,1\}^p\;\; \forall v \in \{0,1\}^q\;\; \Phi(\alpha, v) = 1.$$
*(Equivalently, the complement of $\Pi_2\text{-}\mathrm{3SAT}$: $\neg \Phi$ is an arbitrary $3$-CNF, and $\exists \alpha \forall v\, \Phi(\alpha,v) = 1 \iff \neg(\forall \alpha \exists v\, \neg\Phi(\alpha,v) = 1)$.)*

### 4.1. Step 1: Guard-Chain Preprocessing ($\Phi \mapsto \Phi'$)

Introduce $3$ fresh existential variables $\beta_1, \beta_2, \beta_3$ (giving $P := p + 3$ existential variables indexed by $i \in [P] := \{1, \dots, p, \beta_1, \beta_2, \beta_3\}$), and introduce $1 + 3m$ fresh universal variables:
$$y_0, \qquad\text{and}\qquad x_j, x'_j, x''_j \quad (j = 1, \dots, m).$$
Define the preprocessed $3$-DNF $\Phi'(\alpha, \beta_1, \beta_2, \beta_3, v, y_0, x, x', x'')$ with $M := 1 + 4m$ terms $C_0, C_{1,1}, C_{1,2}, C_{1,3}, C_{1,4}, \dots, C_{m,4}$:
- Guard term ($r = 0$):
  $$C_0 \;:=\; (y_0 \land \beta_1 \land \beta_2).$$
- For each original term $j \in \{1, \dots, m\}$, four chained width-$3$ terms:
  $$C_{j,1} := (\bar{y}_0 \land x_j \land \ell_{j,1}), \quad C_{j,2} := (\bar{x}_j \land x'_j \land \ell_{j,2}), \quad C_{j,3} := (\bar{x}'_j \land x''_j \land \ell_{j,3}), \quad C_{j,4} := (\bar{y}_0 \land \bar{x}''_j \land \beta_3).$$

Notice that every single term $C_r = (L_{r,1}, L_{r,2}, L_{r,3})$ ($0 \le r < M$) contains **three distinct variables**, because $y_0, x_j, x'_j, x''_j, \beta_1, \beta_2, \beta_3$ are fresh and disjoint from $\alpha \cup v$.

#### Lemma 3 (Equivalence of Guard-Chain Preprocessing)
For every $\alpha \in \{0,1\}^p$ and $(\beta_1, \beta_2, \beta_3) \in \{0,1\}^3$:
$$\Big(\forall (v, y_0, x, x', x'')\;\; \Phi'(\alpha, \beta_1, \beta_2, \beta_3, v, y_0, x, x', x'') = 1\Big) \;\Longleftrightarrow\; \Big(\beta_1 = \beta_2 = \beta_3 = 1 \;\land\; \forall v \in \{0,1\}^q\;\; \Phi(\alpha, v) = 1\Big).$$
In particular, $\exists (\alpha, \beta)\; \forall (v, y_0, x, x', x'')\; \Phi' = 1 \iff \exists \alpha\; \forall v\; \Phi(\alpha, v) = 1$.

*Proof.*
- **($\Leftarrow$):** Assume $\beta_1 = \beta_2 = \beta_3 = 1$ and $\forall v\, \Phi(\alpha, v) = 1$. Fix any $(v, y_0, x, x', x'')$.
  - If $y_0 = 1$, then $C_0 = y_0 \beta_1 \beta_2 = 1$.
  - If $y_0 = 0$, since $\Phi(\alpha, v) = 1$, there exists $j \in [m]$ with $\ell_{j,1} = \ell_{j,2} = \ell_{j,3} = 1$. Examining $(x_j, x'_j, x''_j) \in \{0,1\}^3$:
    - if $x_j = 1$, then $C_{j,1} = 1$;
    - else if $x'_j = 1$, then $C_{j,2} = 1$;
    - else if $x''_j = 1$, then $C_{j,3} = 1$;
    - else $(x_j, x'_j, x''_j) = (0, 0, 0)$, so $C_{j,4} = \bar{y}_0 \bar{x}''_j \beta_3 = 1$.
  Thus $\Phi' = 1$ for all $(v, y_0, x, x', x'')$.
- **($\Rightarrow$):** Assume $\forall (v, y_0, x, x', x'')\, \Phi'(\alpha, \beta, v, y_0, x, x', x'') = 1$.
  1. Setting $y_0 = 1$ and $x_j = x'_j = x''_j = 1$ for all $j \in [m]$ falsifies every $C_{j,1}$ ($\bar{y}_0 = 0$), $C_{j,2}$ ($\bar{x}_j = 0$), $C_{j,3}$ ($\bar{x}'_j = 0$), and $C_{j,4}$ ($\bar{y}_0 = 0$). Hence $C_0 = 1$, forcing $\beta_1 = \beta_2 = 1$.
  2. Next, suppose for contradiction that $\beta_3 = 0$. Setting $y_0 = 0$ and $x_j = x'_j = x''_j = 0$ for all $j \in [m]$ falsifies $C_0$ ($y_0 = 0$), every $C_{j,1}$ ($x_j = 0$), every $C_{j,2}$ ($x'_j = 0$), every $C_{j,3}$ ($x''_j = 0$), and every $C_{j,4}$ ($\beta_3 = 0$), contradicting $\Phi' = 1$. Hence $\beta_3 = 1$.
  3. Finally, fix any $v \in \{0,1\}^q$ and suppose for contradiction $\Phi(\alpha, v) = 0$. For each $j \in [m]$, at least one of $\ell_{j,1}, \ell_{j,2}, \ell_{j,3}$ is $0$ at $(\alpha, v)$:
     - if $\ell_{j,1} = 0$, set $(x_j, x'_j, x''_j) = (1, 1, 1)$ (falsifying $C_{j,1}$ via $\ell_{j,1}=0$, $C_{j,2}$ via $\bar{x}_j=0$, $C_{j,3}$ via $\bar{x}'_j=0$, $C_{j,4}$ via $\bar{x}''_j=0$);
     - else if $\ell_{j,2} = 0$, set $(x_j, x'_j, x''_j) = (0, 1, 1)$ (falsifying $C_{j,1}$ via $x_j=0$, $C_{j,2}$ via $\ell_{j,2}=0$, $C_{j,3}$ via $\bar{x}'_j=0$, $C_{j,4}$ via $\bar{x}''_j=0$);
     - else $\ell_{j,3} = 0$, set $(x_j, x'_j, x''_j) = (0, 0, 1)$ (falsifying $C_{j,1}$ via $x_j=0$, $C_{j,2}$ via $x'_j=0$, $C_{j,3}$ via $\ell_{j,3}=0$, $C_{j,4}$ via $\bar{x}''_j=0$).
     Setting $y_0 = 0$ also falsifies $C_0$, so $\Phi' = 0$, contradiction. Thus $\forall v\, \Phi(\alpha, v) = 1$. $\square$

---

### 4.2. Step 2: Encoding into the 3-DNF $D$ and Dual $\Gamma_3^{\min}$-Formula $\varphi = \neg D$

Introduce the full variable set $V$ of size
$$N \;=\; 2 + 2P + q + 1 + 3m + 3M \;=\; 2p + q + 15m + 12$$
consisting of:
- Two target variables $t_1, t_2$ (defining the target cube $T^* := t_1 \land t_2$);
- $2P$ existential-encoding variables $z_{i, 0}, z_{i, 1}$ for each $i \in [P] = \{1, \dots, p, \beta_1, \beta_2, \beta_3\}$;
- The $q + 1 + 3m$ universal variables $v_1, \dots, v_q, y_0, x_1, x'_1, x''_1, \dots, x_m, x'_m, x''_m$;
- $3M$ clause-splitting universal variables $w_r, u_r, s_r$ for each $r \in \{0, \dots, M-1\}$.

**Negated-$z$ literal encoding:** For every literal $\ell$ appearing in $\Phi'$, define its encoding $e(\ell)$ over $V$ by:
- $e(\gamma_i) := \bar{z}_{i, 0}$ and $e(\bar{\gamma}_i) := \bar{z}_{i, 1}$ for every existential variable $\gamma_i \in \{\alpha_1, \dots, \alpha_p, \beta_1, \beta_2, \beta_3\}$;
- $e(\ell) := \ell$ for every universal literal $\ell$.

For an existential assignment $\gamma \in \{0,1\}^P$, define its dual-rail encoding $z(\gamma) \in \{0,1\}^{2P}$ by
$$z(\gamma)_{i, \gamma_i} = 1, \qquad z(\gamma)_{i, 1 - \gamma_i} = 0 \qquad (i \in [P]).$$
Observe that at $z = z(\gamma)$:
$$\bar{z}_{i, 0} = \gamma_i \qquad \text{and} \qquad \bar{z}_{i, 1} = \neg \gamma_i,$$
so every encoded literal $e(\ell)$ agrees with $\ell(\gamma, v, y_0, x, x', x'')$ on $z = z(\gamma)$. Crucially, at the all-ones vector $(z_{i,0}, z_{i,1}) = (1, 1)$, **every** existential literal $e(\gamma_i) = \bar{z}_{i,0}$ and $e(\bar{\gamma}_i) = \bar{z}_{i,1}$ evaluates to $0$.

Let $C_r = (L_{r,1}, L_{r,2}, L_{r,3})$ denote the $r$-th preprocessed clause of $\Phi'$ after applying $e(\cdot)$:
- $r = 0$: $C_0 = (y_0,\; \bar{z}_{\beta_1, 0},\; \bar{z}_{\beta_2, 0})$;
- $r = 1 + 4(j-1) + 0$: $C_{j,1} = (\bar{y}_0,\; x_j,\; e(\ell_{j,1}))$;
- $r = 1 + 4(j-1) + 1$: $C_{j,2} = (\bar{x}_j,\; x'_j,\; e(\ell_{j,2}))$;
- $r = 1 + 4(j-1) + 2$: $C_{j,3} = (\bar{x}'_j,\; x''_j,\; e(\ell_{j,3}))$;
- $r = 1 + 4(j-1) + 3$: $C_{j,4} = (\bar{y}_0,\; \bar{x}''_j,\; \bar{z}_{\beta_3, 0})$.

Now define the width-$\le 3$ DNF formula $D := D_0 \lor D_{\Phi'}$ with $5P + 4M = 5p + 16m + 19$ terms:
$$D_0 \;:=\; \bigvee_{i \in [P]} \Big[\; \underbrace{(z_{i,1} \bar{z}_{i,0} \bar{t}_2)}_{E_{i,1}} \;\lor\; \underbrace{(\bar{z}_{i,1} z_{i,0} \bar{t}_2)}_{E_{i,0}} \;\lor\; \underbrace{(\bar{z}_{i,0} \bar{z}_{i,1} t_2)}_{N_i} \;\lor\; \underbrace{(z_{i,1} t_1)}_{A_i} \;\lor\; \underbrace{(z_{i,0} t_1)}_{B_i} \;\Big],$$
$$D_{\Phi'} \;:=\; \bigvee_{r=0}^{M-1} \Big[\; \underbrace{(L_{r,1} w_r t_2)}_{Q_{r,1}} \;\lor\; \underbrace{(\bar{w}_r \bar{u}_r t_2)}_{Q_{r,2}} \;\lor\; \underbrace{(L_{r,2} u_r s_r)}_{Q_{r,3}} \;\lor\; \underbrace{(L_{r,3} u_r \bar{s}_r)}_{Q_{r,4}} \;\Big].$$
Set $\varphi := \neg D$ (by De Morgan's law) and set the target clause bound to
$$K \;:=\; 4P + 4M \;=\; 4p + 16m + 16.$$

#### Lemma 4 ($\Gamma_3^{\min}$-Realizability, $0$-Validity, and Logspace Computability)
1. Every term of $D$, as well as $T^* = t_1 \land t_2$, negates to a single $\Gamma_3^{\min}$-clause (using variable identification for the width-$2$ terms $A_i, B_i, T^*$), as tabulated below:

   | DNF Term | Negated CNF Clause | Relation in $\Gamma_3^{\min}$ |
   |---|---|---|
   | $E_{i,1} = z_{i,1}\bar{z}_{i,0}\bar{t}_2$ | $(\bar{z}_{i,1} \lor z_{i,0} \lor t_2)$ | $R_{2,1}(z_{i,0}, t_2, z_{i,1})$ |
   | $E_{i,0} = \bar{z}_{i,1} z_{i,0}\bar{t}_2$ | $(z_{i,1} \lor \bar{z}_{i,0} \lor t_2)$ | $R_{2,1}(z_{i,1}, t_2, z_{i,0})$ |
   | $N_i = \bar{z}_{i,0}\bar{z}_{i,1} t_2$ | $(z_{i,0} \lor z_{i,1} \lor \bar{t}_2)$ | $R_{2,1}(z_{i,0}, z_{i,1}, t_2)$ |
   | $A_i = z_{i,1} t_1$ (and $B_i = z_{i,0} t_1$, $T^* = t_1 t_2$) | $(\bar{z}_{i,1} \lor \bar{t}_1)$ | $R_{0,3}(z_{i,1}, t_1, t_1)$ |
   | $Q_{r,1} = L_{r,1} w_r t_2$ ($L_{r,1} = y_0$ for $r=0$; neg. for $r\ge 1$) | $(\bar{L}_{r,1} \lor \bar{w}_r \lor \bar{t}_2)$ | $R_{0,3}$ ($r=0$) or $R_{1,2}$ ($r\ge 1$) |
   | $Q_{r,2} = \bar{w}_r \bar{u}_r t_2$ | $(w_r \lor u_r \lor \bar{t}_2)$ | $R_{2,1}(w_r, u_r, t_2)$ |
   | $Q_{r,3} = L_{r,2} u_r s_r$ ($L_{r,2}$ pos. or neg.) | $(\bar{L}_{r,2} \lor \bar{u}_r \lor \bar{s}_r)$ | $R_{0,3}$ (pos. $L_{r,2}$) or $R_{1,2}$ (neg. $L_{r,2}$) |
   | $Q_{r,4} = L_{r,3} u_r \bar{s}_r$ ($L_{r,3}$ pos. or neg.) | $(\bar{L}_{r,3} \lor \bar{u}_r \lor s_r)$ | $R_{1,2}$ (pos. $L_{r,3}$) or $R_{2,1}$ (neg. $L_{r,3}$) |

2. Every term of $D$ contains at least one positive literal, so $D(\mathbf{0}) = 0$ and therefore $\varphi(\mathbf{0}) = 1$ (in particular, $\varphi$ is **always satisfiable**).
3. The mapping $(\alpha, v, \Phi) \mapsto (\varphi, K)$ has output size $O(p + q + m)$ and is computable in deterministic logarithmic space (each clause is generated from loop indices $i \in [P]$ or $j \in [m]$ using $O(\log(p+q+m))$ space). $\square$

---

## 5. Exact Lower Bound: Essential Core Terms and Mandatory Choice Points

Let $\mathcal{E}$ denote the set of $3P + 4M$ core terms:
$$\mathcal{E} \;:=\; \{E_{i,1}, E_{i,0}, N_i : i \in [P]\} \;\cup\; \{Q_{r,1}, Q_{r,2}, Q_{r,3}, Q_{r,4} : 0 \le r < M\}.$$

First record the **clause-silencing property** for $D_{\Phi'}$. Fix any assignment to all non-splitting variables $(t_1, t_2, z, v, y_0, x, x', x'')$ and any subset $F \subseteq V$ of variables to be flipped. For any clause $r' \in \{0, \dots, M-1\}$ that contains at least one literal $L_{r', a}$ ($a \in \{1, 2, 3\}$) which evaluates to $0$ and whose underlying variable does **not** belong to $F$, setting $(w_{r'}, u_{r'}, s_{r'})$ to:
- $(1, 0, 0)$ if $a = 1$ (making $Q_{r',1} = 0$ via $L_{r',1} = 0$, $Q_{r',2} = 0$ via $w_{r'} = 1$, $Q_{r',3} = Q_{r',4} = 0$ via $u_{r'} = 0$);
- $(0, 1, 1)$ if $a = 2$ (making $Q_{r',1} = 0$ via $w_{r'} = 0$, $Q_{r',2} = 0$ via $u_{r'} = 1$, $Q_{r',3} = 0$ via $L_{r',2} = 0$, $Q_{r',4} = 0$ via $s_{r'} = 1$);
- $(0, 1, 0)$ if $a = 3$ (making $Q_{r',1} = 0$ via $w_{r'} = 0$, $Q_{r',2} = 0$ via $u_{r'} = 1$, $Q_{r',3} = 0$ via $s_{r'} = 0$, $Q_{r',4} = 0$ via $L_{r',3} = 0$);

guarantees that all four terms $Q_{r',1}, Q_{r',2}, Q_{r',3}, Q_{r',4}$ evaluate to $0$ **both** at the assignment and after flipping any single variable $\xi \in F$ (even if $\xi = t_2$, since $w_{r'}, u_{r'}, s_{r'}, \mathrm{var}(L_{r',a}) \notin F$).

### Lemma 5 (Unconditional Essentiality of All $3P + 4M$ Core Terms)
Every term $T \in \mathcal{E}$ admits a private assignment $p(T) \in \{0,1\}^N$ satisfying Lemma 2 (i.e., $T(p(T)) = 1$ and $D(p(T)^{\oplus \xi}) = 0$ for every $\xi \in \mathrm{var}(T)$). In particular, the $3P + 4M$ private points $\{p(T) : T \in \mathcal{E}\}$ are pairwise distinct, and $T'(p(T)) = 0$ for every $T' \in \mathcal{E} \setminus \{T\}$.

*Proof.* We construct $p(T)$ explicitly in each case and check (i) $D_0$, (ii) the remaining terms of the same clause (if $T = Q_{r,c}$), and (iii) a silencing literal $L_{r', a} = 0$ with $\mathrm{var}(L_{r',a}) \notin F := \mathrm{var}(T)$ for every other clause $r'$. Note that when $t_1 = 0$:
- $A_k = B_k = 0$ for all $k \in [P]$;
- for any $k \in [P]$ with $(z_{k,0}, z_{k,1}) = (1,1)$, all three of $E_{k,1}, E_{k,0}, N_k$ are $0$ for **both** $t_2 = 0$ and $t_2 = 1$;
- for any $k \in [P]$ with $(z_{k,0}, z_{k,1}) \in \{(0,1), (1,0)\}$ and $t_2 = 1$, all three of $E_{k,1}, E_{k,0}, N_k$ are $0$.

**Case 1: $T \in \{E_{i,1}, E_{i,0}, N_i\}$ ($i \in [P]$), so $F = \{z_{i,0}, z_{i,1}, t_2\}$.**
Set $t_1 = 0$; set $(z_{i,0}, z_{i,1}, t_2)$ to $(0,1,0)$ for $E_{i,1}$, $(1,0,0)$ for $E_{i,0}$, and $(0,0,1)$ for $N_i$; set $(z_{k,0}, z_{k,1}) = (1,1)$ for all $k \in [P] \setminus \{i\}$; set $y_0 = 1$, $x_j = x'_j = x''_j = 1$ for all $j \in [m]$, and $v = \mathbf{0}$.
- *Check $D_0$:* For all $k \ne i$, $(z_{k,0}, z_{k,1}) = (1,1)$ and $t_1 = 0$ keep all $k$-terms $0$ under every flip in $F$. For index $i$:
  - $E_{i,1}$ at $(0,1,0)$: the three flips yield $(1,1,0), (0,0,0), (0,1,1)$, all falsifying $E_{i,1}, E_{i,0}, N_i$.
  - $E_{i,0}$ at $(1,0,0)$: the three flips yield $(0,0,0), (1,1,0), (1,0,1)$, all falsifying $E_{i,1}, E_{i,0}, N_i$.
  - $N_i$ at $(0,0,1)$: the three flips yield $(1,0,1), (0,1,1), (0,0,0)$, all falsifying $E_{i,1}, E_{i,0}, N_i$.
- *Silencing all $M$ clauses avoiding $F = \{z_{i,0}, z_{i,1}, t_2\}$:*
  - $C_0 = (y_0, \bar{z}_{\beta_1, 0}, \bar{z}_{\beta_2, 0})$: since $\beta_1 \ne \beta_2$, at least one $k \in \{\beta_1, \beta_2\}$ satisfies $k \ne i$, giving $\bar{z}_{k, 0} = 0$ with $z_{k,0} \notin F$.
  - For every $j \in [m]$: $C_{j,1}$ and $C_{j,4}$ have $\bar{y}_0 = 0$ ($y_0 \notin F$); $C_{j,2}$ has $\bar{x}_j = 0$ ($x_j \notin F$); $C_{j,3}$ has $\bar{x}'_j = 0$ ($x'_j \notin F$).

**Case 2: $T \in \{Q_{r,1}, Q_{r,2}, Q_{r,3}, Q_{r,4}\}$ for a clause $C_r = (L_{r,1}, L_{r,2}, L_{r,3})$ ($0 \le r < M$).**
In every subcase below, we set $t_1 = 0$, $t_2 = 1$, and choose the clause-$r$ variables so that $(L_{r,1}, L_{r,2}, L_{r,3})$ and $(w_r, u_r, s_r)$ take the exact target values:
- $Q_{r,1} = L_{r,1} w_r t_2$: $(L_{r,1}, L_{r,2}, L_{r,3}) = (1, 0, 0)$ and $(w_r, u_r, s_r) = (1, 1, 0)$;
- $Q_{r,2} = \bar{w}_r \bar{u}_r t_2$: $(L_{r,1}, L_{r,2}, L_{r,3}) = (0, 0, 0)$ and $(w_r, u_r, s_r) = (0, 0, 0)$;
- $Q_{r,3} = L_{r,2} u_r s_r$: $(L_{r,1}, L_{r,2}, L_{r,3}) = (0, 1, 0)$ and $(w_r, u_r, s_r) = (1, 1, 1)$;
- $Q_{r,4} = L_{r,3} u_r \bar{s}_r$: $(L_{r,1}, L_{r,2}, L_{r,3}) = (0, 0, 1)$ and $(w_r, u_r, s_r) = (1, 1, 0)$.

Since $L_{r,1}, L_{r,2}, L_{r,3}$ are on three distinct variables distinct from $\{w_r, u_r, s_r, t_2\}$, a direct check shows that in all four rows, $T = 1$, the other three $Q_{r, c'}$ ($c' \ne c$) are $0$, and flipping any single variable $\xi \in F = \mathrm{var}(T)$ falsifies all four of $Q_{r,1}, Q_{r,2}, Q_{r,3}, Q_{r,4}$. It remains to specify $(z, v, y_0, x, x', x'')$ in each of the five clause types so that: (a) $D_0 = 0$ at $p(T)$ and all three flips in $F$, and (b) every other clause $r' \ne r$ has a false literal whose variable is outside $F$.

- **Subcase 2a: $r = 0$, $C_0 = (y_0, \bar{z}_{\beta_1, 0}, \bar{z}_{\beta_2, 0})$.**
  Start from $(z_{k,0}, z_{k,1}) = (1, 1)$ for all $k \in [P]$, $x_j = x'_j = x''_j = 0$ for all $j \in [m]$, $v = \mathbf{0}$. Adjust only the single literal required to be $1$:
  - For $Q_{0,1}$ ($F = \{y_0, w_0, t_2\}$): set $y_0 = 1$. All $z = (1,1)$ keeps $D_0 = 0$ even when $t_2$ flips to $0$.
  - For $Q_{0,2}$ ($F = \{w_0, u_0, t_2\}$): set $y_0 = 0$. All $z = (1,1)$ keeps $D_0 = 0$ even when $t_2$ flips to $0$.
  - For $Q_{0,3}$ ($F = \{z_{\beta_1, 0}, u_0, s_0\}$): set $y_0 = 0$ and $z_{\beta_1, 0} = 0$ (keeping $z_{\beta_1, 1} = 1$). Since $t_2 = 1 \notin F$ and $(z_{\beta_1,0}, z_{\beta_1,1}) \in \{(0,1), (1,1)\}$, $D_0 = 0$ at $p$ and all flips in $F$.
  - For $Q_{0,4}$ ($F = \{z_{\beta_2, 0}, u_0, s_0\}$): set $y_0 = 0$ and $z_{\beta_2, 0} = 0$ (keeping $z_{\beta_2, 1} = 1$). Again $t_2 = 1 \notin F$, so $D_0 = 0$ at $p$ and all flips in $F$.
  - *Silencing all $r' \ge 1$:* Every $C_{j,1}$ has $x_j = 0$, $C_{j,2}$ has $x'_j = 0$, $C_{j,3}$ has $x''_j = 0$, and $C_{j,4}$ has $\bar{z}_{\beta_3, 0} = 0$ (since $z_{\beta_3, 0} = 1$ in all four rows). None of $\{x_j, x'_j, x''_j, z_{\beta_3, 0}\}$ lies in $F$.

- **Subcase 2b: $C_{j,1} = (\bar{y}_0, x_j, e(\ell_{j,1}))$ ($j \in [m]$).**
  Start from $(z_{k,0}, z_{k,1}) = (1,1)$ for all $k \in [P]$, $x_{j'} = x'_{j'} = x''_{j'} = 0$ for all $j' \ne j$, and $x'_j = x''_j = 0$. Set $y_0, x_j$, and $\mathrm{var}(e(\ell_{j,1}))$ to realize $(L_{r,1}, L_{r,2}, L_{r,3}) \in \{(1,0,0), (0,0,0), (0,1,0), (0,0,1)\}$. Note that if $e(\ell_{j,1}) = \bar{z}_{i, b}$ ($i \in \{1, \dots, p\}$):
  - For $Q_{r,1}, Q_{r,2}, Q_{r,3}$ we need $e(\ell_{j,1}) = 0$, which already holds at $(z_{i,0}, z_{i,1}) = (1,1)$ (so $z = (1,1)^P$, keeping $D_0 = 0$ even under $t_2$-flips!).
  - For $Q_{r,4}$ ($F = \{z_{i,b}, u_r, s_r\}$, so $t_2 = 1 \notin F$), set $z_{i,b} = 0$ (keeping $z_{i,1-b} = 1$), so $(z_{i,0}, z_{i,1}) \in \{(0,1), (1,0), (1,1)\}$ at $p$ and its flip, keeping $D_0 = 0$.
  - If $e(\ell_{j,1})$ is a $v$-literal, $z = (1,1)^P$ throughout, keeping $D_0 = 0$.
  - *Silencing all $r' \ne r$:* Note $F \subseteq \{y_0, x_j, \mathrm{var}(e(\ell_{j,1})), w_r, u_r, s_r, t_2\}$, and $\mathrm{var}(e(\ell_{j,1})) \notin \{z_{\beta_1, 0}, z_{\beta_3, 0}, x'_j, x''_j, x_{j'}, x'_{j'}, x''_{j'}\}$. Thus: $C_0$ is silenced by $\bar{z}_{\beta_1, 0} = 0$; every $C_{j',1..4}$ ($j' \ne j$) by $x_{j'} = 0, x'_{j'} = 0, x''_{j'} = 0, \bar{z}_{\beta_3, 0} = 0$; $C_{j,2}$ by $x'_j = 0$; $C_{j,3}$ by $x''_j = 0$; and $C_{j,4}$ by $\bar{z}_{\beta_3, 0} = 0$.

- **Subcase 2c: $C_{j,2} = (\bar{x}_j, x'_j, e(\ell_{j,2}))$ ($j \in [m]$).**
  Start from $(z_{k,0}, z_{k,1}) = (1,1)$ for all $k \in [P]$, $y_0 = 1$, $x_{j'} = x'_{j'} = x''_{j'} = 0$ for all $j' \ne j$, and $x''_j = 0$. Set $x_j, x'_j, \mathrm{var}(e(\ell_{j,2}))$ to realize the target tuple $(L_{r,1}, L_{r,2}, L_{r,3})$. As in Subcase 2b, $D_0 = 0$ at $p$ and all flips in $F \subseteq \{x_j, x'_j, \mathrm{var}(e(\ell_{j,2})), w_r, u_r, s_r, t_2\}$.
  - *Silencing all $r' \ne r$:* $C_0$ by $\bar{z}_{\beta_1, 0} = 0$; $C_{j',1..4}$ ($j' \ne j$) by $x_{j'}, x'_{j'}, x''_{j'}, \bar{z}_{\beta_3, 0}$; $C_{j,1}$ by $\bar{y}_0 = 0$; $C_{j,3}$ by $x''_j = 0$; and $C_{j,4}$ by $\bar{z}_{\beta_3, 0} = 0$. None of these variables is in $F$.

- **Subcase 2d: $C_{j,3} = (\bar{x}'_j, x''_j, e(\ell_{j,3}))$ ($j \in [m]$).**
  Start from $(z_{k,0}, z_{k,1}) = (1,1)$ for all $k \in [P]$, $y_0 = 1$, $x_j = 1$, and $x_{j'} = x'_{j'} = x''_{j'} = 0$ for all $j' \ne j$. Set $x'_j, x''_j, \mathrm{var}(e(\ell_{j,3}))$ to realize the target tuple. As above, $D_0 = 0$ at $p$ and all flips in $F \subseteq \{x'_j, x''_j, \mathrm{var}(e(\ell_{j,3})), w_r, u_r, s_r, t_2\}$.
  - *Silencing all $r' \ne r$:* $C_0$ by $\bar{z}_{\beta_1, 0} = 0$; $C_{j',1..4}$ ($j' \ne j$) by $x_{j'}, x'_{j'}, x''_{j'}, \bar{z}_{\beta_3, 0}$; $C_{j,1}$ by $\bar{y}_0 = 0$; $C_{j,2}$ by $\bar{x}_j = 0$; and $C_{j,4}$ by $\bar{z}_{\beta_3, 0} = 0$. None lies in $F$.

- **Subcase 2e: $C_{j,4} = (\bar{y}_0, \bar{x}''_j, \bar{z}_{\beta_3, 0})$ ($j \in [m]$).**
  - For $Q_{r,1} = \bar{y}_0 w_r t_2$ ($F = \{y_0, w_r, t_2\}$): set $(z_{k,0}, z_{k,1}) = (1,1)$ for all $k \in [P]$, $y_0 = 0$, $x_{j'} = x'_{j'} = x''_{j'} = 0$ for all $j' \ne j$, $x_j = 0, x'_j = 0, x''_j = 1$, and set $\mathrm{var}(e(\ell_{j,3}))$ so $e(\ell_{j,3}) = 0$ (already $0$ at $z = (1,1)^P$ if it is a $z$-literal, or set the $v$-variable if it is a $v$-literal). Since $z = (1,1)^P$, $D_0 = 0$ even under $t_2$-flips. Silencing $r' \ne r$ avoiding $F = \{y_0, w_r, t_2\}$: $C_0$ by $\bar{z}_{\beta_1, 0} = 0$; $C_{j',1..4}$ ($j' \ne j$) by $x_{j'}, x'_{j'}, x''_{j'}, \bar{z}_{\beta_3, 0}$; $C_{j,1}$ by $x_j = 0$; $C_{j,2}$ by $x'_j = 0$; and $C_{j,3}$ by $e(\ell_{j,3}) = 0$.
  - For $Q_{r,2}, Q_{r,3}, Q_{r,4}$ ($F \subseteq \{x''_j, z_{\beta_3, 0}, w_r, u_r, s_r, t_2\}$): set $y_0 = 1$, $x_{j'} = x'_{j'} = x''_{j'} = 1$ for all $j' \in [m]$ (except $x''_j = 0$ for $Q_{r,3}$), and $(z_{k,0}, z_{k,1}) = (1,1)$ for all $k \in [P]$ (except $z_{\beta_3, 0} = 0$ for $Q_{r,4}$, where $t_2 = 1 \notin F$). Then $D_0 = 0$ at $p$ and all flips in $F$. Silencing all $r' \ne r$ avoiding $F$: $C_0$ by $\bar{z}_{\beta_1, 0} = 0$ ($\beta_1 \ne \beta_3$); every $C_{j',1}$ and $C_{j',4}$ ($j' \ne j$) by $\bar{y}_0 = 0$ ($y_0 \notin F$); every $C_{j',2}$ (all $j'$) by $\bar{x}_{j'} = 0$; and every $C_{j',3}$ (all $j'$) by $\bar{x}'_{j'} = 0$.

In all cases, $p(T)$ satisfies Lemma 2. Since any other term $T' \in \mathcal{E} \setminus \{T\}$ cannot satisfy $T' \implies T$ (all terms in $\mathcal{E}$ are distinct width-$3$ cubes), $T'(p(T)) = 0$ for every $T' \in \mathcal{E} \setminus \{T\}$, so the $3P + 4M$ points $p(T)$ are pairwise distinct. $\square$

### Lemma 6 (Forced Disjoint Choice Terms on $q_1, \dots, q_P$)
For each $i \in [P]$, define the assignment $q_i \in \{0,1\}^N$ by:
- $t_1 = 1$, $t_2 = 0$;
- $(z_{i,0}, z_{i,1}) = (1, 1)$, and $(z_{k,0}, z_{k,1}) = (0, 0)$ for all $k \in [P] \setminus \{i\}$;
- all remaining variables (all $v_s, y_0, x_j, x'_j, x''_j, w_r, u_r, s_r$) equal to $0$.

Then for every $i \in [P]$:
1. $D(q_i) = 1$, while $T(q_i) = 0$ for every $T \in \mathcal{E}$.
2. Every implicant $R$ of $D$ (of arbitrary width) satisfying $R(q_i) = 1$ must contain the literal $t_1$ and at least one of the two literals $z_{i,0}, z_{i,1}$.
3. Consequently, no single implicant of $D$ can cover both $q_i$ and $q_{i'}$ for $i \ne i'$, and no term $T' \implies T$ with $T \in \mathcal{E}$ can cover any $q_i$.

*Proof.*
1. At $q_i$, $A_i = z_{i,1} t_1 = 1$, so $D(q_i) = 1$. On the other hand, for every $k \in [P]$, $(z_{k,0}, z_{k,1}) \in \{(0,0), (1,1)\}$, so $E_{k,1}(q_i) = E_{k,0}(q_i) = 0$; since $t_2 = 0$, $N_k(q_i) = Q_{r,1}(q_i) = Q_{r,2}(q_i) = 0$; and since $u_r = 0$, $Q_{r,3}(q_i) = Q_{r,4}(q_i) = 0$. Thus $T(q_i) = 0$ for all $T \in \mathcal{E}$.
2. Let $R$ be any implicant of $D$ with $R(q_i) = 1$.
   - Flipping $t_1 : 1 \to 0$ yields $q_i^{\oplus t_1}$, where $A_k = B_k = 0$ for all $k$, while all terms in $\mathcal{E}$ remain $0$ (as none contains $t_1$). Hence $D(q_i^{\oplus t_1}) = 0$, so $R$ must contain $t_1$.
   - Jointly flipping $(z_{i,0}, z_{i,1}) : (1,1) \to (0,0)$ yields $q_i'$, where $(z_{k,0}, z_{k,1}) = (0,0)$ for every $k \in [P]$, $t_2 = 0$, and $u_r = 0$ for all $r$. Every term in $D$ vanishes at $q_i'$, so $D(q_i') = 0$. If $R$ contained neither $z_{i,0}$ nor $z_{i,1}$ (note $R$ cannot contain $\bar{z}_{i,0}$ or $\bar{z}_{i,1}$ since $R(q_i) = 1$), then $R(q_i') = R(q_i) = 1$, contradicting $R \implies D$. Thus $R$ contains at least one of $z_{i,0}, z_{i,1}$.
3. For $i \ne i'$, $z_{i,0} = z_{i,1} = 0$ at $q_{i'}$, so any implicant $R$ covering $q_i$ (which contains $z_{i,0}$ or $z_{i,1}$) satisfies $R(q_{i'}) = 0$. By (1), any $T' \implies T \in \mathcal{E}$ satisfies $T'(q_i) \le T(q_i) = 0$. $\square$

---

## 6. Proof of Completeness, Soundness, and Theorem 1

### Lemma 7 (Exact Threshold $K = 4P + 4M$ vs. $K + 1$)
Let $\Phi(\alpha, v)$ be any `3-DNF-QSAT_2` instance and $(\varphi, K)$ be the output of Section 4 ($\varphi = \neg D$, $K = 4P + 4M$).
1. (**Completeness — YES $\implies$ size $K$ in $\Gamma_3^{\min}$:**) If $\exists \alpha \in \{0,1\}^p\; \forall v \in \{0,1\}^q\; \Phi(\alpha, v) = 1$, then there exists a $\Gamma_3^{\min}$-formula $\psi_{\mathrm{YES}}$ with **exactly $K$ clauses** such that $\psi_{\mathrm{YES}} \equiv \varphi$.
2. (**Soundness — size $\le K$ in *any* unrestricted DNF $\implies$ YES:**) Every unrestricted DNF $D' \equiv D$ on $V$ has $|D'| \ge K$. Moreover, if there exists an unrestricted DNF $D' \equiv D$ on $V$ with $|D'| = K$, then $\exists \alpha \in \{0,1\}^p\; \forall v \in \{0,1\}^q\; \Phi(\alpha, v) = 1$.
3. (**Exact NO Size:**) In every NO instance, the minimum size of an equivalent $\Gamma_3^{\min}$-formula (and of an equivalent unrestricted DNF for $D$) is **exactly $K + 1$**.

*Proof.*
1. **Completeness.** Suppose $\alpha \in \{0,1\}^p$ satisfies $\forall v\, \Phi(\alpha, v) = 1$. Extend $\alpha$ to $\gamma := (\alpha, 1, 1, 1) \in \{0,1\}^P$ (setting $\beta_1 = \beta_2 = \beta_3 = 1$). By Lemma 3, $\forall (v, y_0, x, x', x'')\, \Phi'(\gamma, v, y_0, x, x', x'') = 1$. Define the $K$-term $3$-DNF:
   $$D_{\mathrm{YES}} \;:=\; \bigvee_{T \in \mathcal{E}} T \;\lor\; \bigvee_{i \in [P]} (z_{i, 1 - \gamma_i} \land t_1).$$
   By Lemma 4(1), $\psi_{\mathrm{YES}} := \neg D_{\mathrm{YES}}$ is a $\Gamma_3^{\min}$-formula with $|\mathcal{E}| + P = (3P + 4M) + P = K$ clauses. Every term of $D_{\mathrm{YES}}$ is a term of $D$, so $D_{\mathrm{YES}} \implies D$. Conversely, to check $D \implies D_{\mathrm{YES}}$, the only terms of $D$ omitted from $D_{\mathrm{YES}}$ are the $P$ terms $z_{i, \gamma_i} \land t_1$ ($i \in [P]$). Let $\sigma \in \{0,1\}^N$ satisfy $z_{i, \gamma_i} = 1$ and $t_1 = 1$:
   - *Subcase $t_2 = 0$:* If $z_{i, 1-\gamma_i} = 0$, then $E_{i, \gamma_i}(\sigma) = 1$, so $D_{\mathrm{YES}}(\sigma) = 1$. If $z_{i, 1-\gamma_i} = 1$, then $(z_{i, 1-\gamma_i} t_1)(\sigma) = 1$, so $D_{\mathrm{YES}}(\sigma) = 1$.
   - *Subcase $t_2 = 1$:*
     - If some $k \in [P]$ has $z_{k, 1-\gamma_k} = 1$, then $(z_{k, 1-\gamma_k} t_1)(\sigma) = 1 \implies D_{\mathrm{YES}}(\sigma) = 1$.
     - If some $k \in [P]$ has $(z_{k, 0}, z_{k, 1}) = (0, 0)$, then $N_k(\sigma) = 1 \implies D_{\mathrm{YES}}(\sigma) = 1$.
     - Otherwise, for every $k \in [P]$, $z_{k, 1-\gamma_k} = 0$ and $z_{k, \gamma_k} = 1$, i.e., $z(\sigma) = z(\gamma)$. Since $\Phi'(\gamma, v, y_0, x, x', x'') = 1$ at $\sigma$, there exists $r \in \{0, \dots, M-1\}$ with $L_{r,1}(\sigma) = L_{r,2}(\sigma) = L_{r,3}(\sigma) = 1$. Examining $(w_r, u_r, s_r)$ at $\sigma$ (with $t_2 = 1$):
       - if $w_r = 1$, then $Q_{r,1}(\sigma) = 1$;
       - else if $u_r = 0$, then $Q_{r,2}(\sigma) = 1$;
       - else if $s_r = 1$, then $Q_{r,3}(\sigma) = 1$;
       - else $(w_r, u_r, s_r) = (0, 1, 0)$, so $Q_{r,4}(\sigma) = 1$.
       Hence $D_{\mathrm{YES}}(\sigma) = 1$.
   Therefore $D_{\mathrm{YES}} \equiv D$, so $\psi_{\mathrm{YES}} \equiv \varphi$.

2. **Soundness.** Let $D' \equiv D$ be any unrestricted DNF on $V$.
   - By Lemma 2 and Lemma 5, for each $T \in \mathcal{E}$ there exists a term $\widetilde{T} \in D'$ with $\widetilde{T}(p(T)) = 1$ and $\widetilde{T} \implies T$. Since $T'(p(T)) = 0$ for all $T' \in \mathcal{E} \setminus \{T\}$, the $3P + 4M$ terms $\{\widetilde{T} : T \in \mathcal{E}\} \subseteq D'$ are pairwise distinct.
   - By Lemma 6, for each $i \in [P]$ there exists a term $R_i \in D'$ with $R_i(q_i) = 1$, none of which can belong to $\{\widetilde{T} : T \in \mathcal{E}\}$, and all $P$ terms $R_1, \dots, R_P$ are pairwise distinct.
   Hence $|D'| \ge (3P + 4M) + P = K$.

   Now suppose $|D'| = K$. Then $D'$ contains **no other terms**:
   $$D' \;=\; \{\widetilde{T} : T \in \mathcal{E}\} \;\cup\; \{R_i : i \in [P]\}.$$
   For each $i \in [P]$, by Lemma 6(2), $R_i$ contains at least one of $\{z_{i,0}, z_{i,1}\}$. Define $\gamma_i \in \{0,1\}$ by:
   $$\gamma_i \;:=\; \begin{cases} 1 & \text{if } R_i \text{ contains the literal } z_{i,0}, \\ 0 & \text{otherwise (in which case } R_i \text{ must contain } z_{i,1}\text{).} \end{cases}$$
   Thus $R_i \implies z_{i, 1 - \gamma_i}$ for every $i \in [P]$.
   Now fix any universal assignment $(v, y_0, x, x', x'')$, and consider **any** choice of splitting bits $(w, u, s) \in \{0,1\}^{3M}$. Let $\sigma \in \{0,1\}^N$ be the assignment with $t_1 = 1$, $t_2 = 1$, $z = z(\gamma)$, and these universal and splitting bits.
   - First, $D(\sigma) = 1$: since $P \ge 3 \ge 1$, pick $i = 1$; at $z = z(\gamma)$, $z_{1, \gamma_1} = 1$, so $(z_{1, \gamma_1} t_1)(\sigma) = 1$, giving $D(\sigma) = 1$.
   - Since $D' \equiv D$, we have $D'(\sigma) = 1$. Check every term of $D'$ at $\sigma$:
     - For every $i \in [P]$: $\widetilde{E}_{i,1}(\sigma) \le E_{i,1}(\sigma) = 0$ and $\widetilde{E}_{i,0}(\sigma) \le E_{i,0}(\sigma) = 0$ (since $t_2 = 1$);
     - For every $i \in [P]$: $\widetilde{N}_i(\sigma) \le N_i(\sigma) = 0$ (since $z_{i, \gamma_i} = 1$);
     - For every $i \in [P]$: $R_i(\sigma) \le z_{i, 1 - \gamma_i}(\sigma) = 0$.
   - Therefore some term $\widetilde{Q}_{r, c}$ ($0 \le r < M$, $c \in \{1,2,3,4\}$) must satisfy $1 = \widetilde{Q}_{r,c}(\sigma) \le Q_{r,c}(\sigma)$.
   - Suppose for contradiction that $\Phi'(\gamma, v, y_0, x, x', x'') = 0$. Then every clause $C_r$ ($0 \le r < M$) has at least one false literal $L_{r, a} = 0$ at $(z(\gamma), v, y_0, x, x', x'')$. Applying the clause-silencing rule of Section 5 to **every** $r \in \{0, \dots, M-1\}$ chooses $(w_r, u_r, s_r)$ so that $Q_{r,1}(\sigma) = Q_{r,2}(\sigma) = Q_{r,3}(\sigma) = Q_{r,4}(\sigma) = 0$ simultaneously for all $r$, contradicting $Q_{r,c}(\sigma) = 1$!
   Hence $\forall (v, y_0, x, x', x'')\, \Phi'(\gamma, v, y_0, x, x', x'') = 1$. By Lemma 3, taking $\alpha := (\gamma_1, \dots, \gamma_p)$ gives $\forall v \in \{0,1\}^q\, \Phi(\alpha, v) = 1$.

3. **Exact NO size.** In a NO instance, $|D'| \ge K + 1$ by (2). Conversely, adding the single term $T^* = t_1 \land t_2$ to $\bigvee_{T \in \mathcal{E}} T \lor \bigvee_{i \in [P]} (z_{i,1} t_1)$ produces a $(K+1)$-term $3$-DNF equivalent to $D$ (each omitted term $z_{i,0} t_1$ is covered by $E_{i,0}$ when $t_2=0, z_{i,1}=0$, by $z_{i,1} t_1$ when $t_2=0, z_{i,1}=1$, and by $t_1 t_2$ when $t_2=1$), whose negation is a $(K+1)$-clause $\Gamma_3^{\min}$-formula by Lemma 4(1). $\square$

### Proof of Theorem 1
Let $\Gamma$ be any finite clausal constraint language. Membership $\mathrm{MEE}(\Gamma) \in \Sigma_2^p$ holds by Lemma 1(1). By Proposition 3.1 of Hemaspaandra–Schnoor (2011, `L358–360`), $\mathrm{MEE}(\Gamma) \equiv_m^{\log} \mathrm{MEE}(\overline{\Gamma})$, so assume without loss of generality that $\Gamma$ single-clause expresses $\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$.

Given a `3-DNF-QSAT_2` instance $(\alpha, v, \Phi)$, construct $(\varphi, K)$ in logspace via Section 4. By Lemma 4(1), each clause of $\varphi$ is a single $\Gamma_3^{\min}$-clause, hence expressible as a single $\Gamma$-clause (preserving clause count $5P + 4M$ and logspace computability).
- If $(\alpha, v, \Phi) \in \text{`3-DNF-QSAT_2`}$, then by Lemma 7(1) there is a $K$-clause $\Gamma_3^{\min}$-formula—hence a $K$-clause $\Gamma$-formula—equivalent to $\varphi$, so $(\varphi, K) \in \mathrm{MEE}(\Gamma)$.
- Conversely, if $(\varphi, K) \in \mathrm{MEE}(\Gamma)$, let $\psi$ be an equivalent $\Gamma$-formula with at most $K$ clauses. Since $\Gamma$ is clausal and $\varphi$ is satisfiable (Lemma 4(2)), Lemma 1(2) yields an unrestricted DNF $D' \equiv D$ on $V$ with at most $K$ terms. By Lemma 7(2), $(\alpha, v, \Phi) \in \text{`3-DNF-QSAT_2`}$.

Thus `3-DNF-QSAT_2` $\le_m^{\log} \mathrm{MEE}(\Gamma)$, proving that $\mathrm{MEE}(\Gamma)$ is $\Sigma_2^p$-complete. $\square$

---

## 7. Independent Exact Computational Verification (`verify.py`)

The accompanying exact zero-float Python/PySAT script [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/hemaspaandra-1104.2312-mee-conp-classification/verify.py) (verified AST-free of `float` constants and `ast.Div`) independently checks every component of the proof:
1. Irreducibility of $R_{2,1}, R_{1,2}, R_{0,3}, R_{3,0}$ via exhaustive truth-table verification.
2. Exact clause-type audit ($\Gamma_3^{\min} = \{R_{2,1}, R_{1,2}, R_{0,3}\}$ only, $0$-validity) and explicit construction & flip-testing of all $3P + 4M$ essential private points $p(T)$ and all $P$ choice points $q_i$ across 8 crafted edge-case `3-DNF-QSAT_2` instances (including repeated literals, contradictory literals, all-$\alpha$ clauses, multi-witness YES, and single-failing-$v$ NO instances) plus 50 deterministic random `3-DNF-QSAT_2` instances.
3. Exact Glucose3 SAT equivalence checks confirming $\psi_{\mathrm{YES}} \equiv \varphi$ (size $K$) on every YES witness, failure of all $2^P$ size-$K$ candidate covers on every NO instance, and $\psi_{\mathrm{NO}} \equiv \varphi$ (size $K + 1$) on every NO instance.
4. Exhaustive global width-$\le 3$ minimum-cover verification (enumerating all width-$\le 3$ prime implicants + exact CEGAR hitting-set loop) on 30-variable (`NO_m1`: $K=36$, exact min $= 37$) and 45-variable (`YES_m2_rep`: $K=52$, exact min $= 52$; `NO_m2_rep`: $K=52$, exact min $= 53$) instances, matching Theorem 1 and Lemma 7 exactly and printing `PASS`.
